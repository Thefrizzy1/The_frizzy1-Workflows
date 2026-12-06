"""Screenshot a workflow file in the local ComfyUI frontend (headless Chrome, no extra installs).

    python scripts/shot.py <workflow.json> <out.png> [--size 2400x1350] [--url http://127.0.0.1:8188]

Starts Chrome headless with a throwaway profile, opens ComfyUI, loads the workflow with the frontend's own
loader, fits the view, closes any dialog, clears the red "missing model" outlines, hides the issues card and the
job queue panel, and saves a PNG. Needs a running ComfyUI and the `websocket-client`
package (pip install websocket-client)."""
import argparse, base64, json, os, shutil, subprocess, sys, tempfile, time, urllib.request

import websocket

CHROMES = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
           r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
           "/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workflow")
    ap.add_argument("out")
    ap.add_argument("--size", default="2400x1350")
    ap.add_argument("--url", default="http://127.0.0.1:8188")
    ap.add_argument("--port", type=int, default=9333)
    ap.add_argument("--wait", type=float, default=4.0, help="seconds to let the canvas settle after loading")
    a = ap.parse_args()
    w, h = (int(x) for x in a.size.split("x"))
    chrome = next((c for c in CHROMES if os.path.exists(c)), None) or sys.exit("no Chrome / Edge found")
    prof = tempfile.mkdtemp(prefix="frizzy-shot-")
    p = subprocess.Popen([chrome, "--headless=new", f"--remote-debugging-port={a.port}", f"--user-data-dir={prof}",
                          f"--window-size={w},{h}", "--hide-scrollbars", "--no-first-run", "about:blank"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                tabs = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{a.port}/json").read())
                tab = next(t for t in tabs if t.get("type") == "page")
                break
            except Exception:
                time.sleep(0.2)
        ws = websocket.create_connection(tab["webSocketDebuggerUrl"], timeout=120)
        n = [0]

        def call(method, **params):
            n[0] += 1
            ws.send(json.dumps({"id": n[0], "method": method, "params": params}))
            while True:
                m = json.loads(ws.recv())
                if m.get("id") == n[0]:
                    if "error" in m:
                        raise RuntimeError(f"{method}: {m['error']}")
                    return m.get("result", {})

        def js(expr):
            r = call("Runtime.evaluate", expression=expr, awaitPromise=True, returnByValue=True)
            if r.get("exceptionDetails"):
                raise RuntimeError(json.dumps(r["exceptionDetails"])[:800])
            return r.get("result", {}).get("value")

        call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=False)
        call("Page.navigate", url=a.url)
        for _ in range(120):  # wait for the frontend app
            time.sleep(0.5)
            try:
                if js("!!(window.app && window.app.graph && window.app.canvas)"):
                    break
            except Exception:
                pass
        else:
            sys.exit("ComfyUI frontend did not load")
        time.sleep(2)
        graph = json.load(open(a.workflow, encoding="utf-8-sig"))
        js(f"window.app.loadGraphData({json.dumps(graph)}, true, true, {json.dumps(os.path.basename(a.workflow))})")
        time.sleep(1.5)
        # close dialogs (missing models etc.) and fit the whole graph in view
        js("""(() => { document.querySelectorAll('.p-dialog-close-button, .p-dialog-header-close').forEach(b => b.click());
                 document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape'})); })()""")
        js("""(async () => { try { await window.app.extensionManager.command.execute('Comfy.Canvas.FitView'); }
                 catch (e) { const c = window.app.canvas; c.ds.fitToBounds && c.ds.fitToBounds(window.app.graph.getBoundingBox ?
                 window.app.graph.getBoundingBox() : [0, 0, 1000, 1000]); } window.app.canvas.setDirty(true, true); })()""")
        time.sleep(a.wait)
        js("""(() => { document.querySelectorAll('.p-dialog-close-button, .p-dialog-header-close, .p-toast-close-button')
                 .forEach(b => b.click()); })()""")
        # no red error outlines: a model this PC keeps in a sub-folder counts as "missing" and marks its node red.
        # Also hide the "N issues found" card and the job queue panel, which sit on top of the canvas.
        js("""(() => { const walk = g => { for (const n of (g.nodes || g._nodes || [])) { n.has_errors = false;
                     if (n.subgraph) walk(n.subgraph); } }; walk(window.app.graph);
                 for (const e of document.querySelectorAll('[class*="pointer-events-auto"]')) {
                     const t = (e.textContent || '').trim();
                     if (t.startsWith('Job Queue') || t.includes('issues found') || /^[0-9]+ running/.test(t)) e.style.display = 'none'; }
                 window.app.canvas.setDirty(true, true); })()""")
        time.sleep(0.8)
        if js("(() => { let r = 0; const walk = g => { for (const n of (g.nodes || g._nodes || [])) { r += n.has_errors ? 1 : 0;"
              " if (n.subgraph) walk(n.subgraph); } }; walk(window.app.graph); return r; })()"):
            sys.exit("a node is still marked red (has_errors): not saving the screenshot")
        # the graph's bounding box on screen (nodes + groups), so the picture shows the canvas only
        box = js("""(() => { const c = window.app.canvas, ds = c.ds, g = window.app.graph; let b = [1e9, 1e9, -1e9, -1e9];
            const add = (x, y, w, h) => { b = [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x + w), Math.max(b[3], y + h)]; };
            for (const n of g._nodes || g.nodes) add(n.pos[0], n.pos[1] - 30, n.size[0], n.size[1] + 30);
            for (const gr of (g._groups || g.groups || [])) add(gr.pos ? gr.pos[0] : gr._pos[0], gr.pos ? gr.pos[1] : gr._pos[1],
                gr.size ? gr.size[0] : gr._size[0], gr.size ? gr.size[1] : gr._size[1]);
            const r = c.canvas.getBoundingClientRect();
            return [r.left + (b[0] + ds.offset[0]) * ds.scale, r.top + (b[1] + ds.offset[1]) * ds.scale,
                    r.left + (b[2] + ds.offset[0]) * ds.scale, r.top + (b[3] + ds.offset[1]) * ds.scale]; })()""")
        png = base64.b64decode(call("Page.captureScreenshot", format="png")["data"])
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        open(a.out, "wb").write(png)
        if box:
            from PIL import Image
            im = Image.open(a.out)
            m = 24
            l, t, r, b = (max(0, int(box[0]) - m), max(0, int(box[1]) - m), min(im.width, int(box[2]) + m), min(im.height, int(box[3]) + m))
            im.crop((l, t, r, b)).save(a.out, optimize=True)
        print("wrote", a.out, os.path.getsize(a.out), "bytes")
        ws.close()
    finally:
        p.terminate()
        try:
            p.wait(10)
        except Exception:
            p.kill()
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    main()
