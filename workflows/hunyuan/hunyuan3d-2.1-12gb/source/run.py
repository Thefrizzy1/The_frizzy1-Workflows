"""Convert the shipped one-node workflow with comfy-cli, fix CustomCombo index (comfy-cli drops it), apply settings, queue, watch.
usage: python run.py <workflow.json> <label> [--free] [--image f] [--quality i] [--detail i] [--faces i] [--seed n] [--rembg 0/1] [--api-out f]"""
import json, os, subprocess, sys, time, urllib.request, uuid
URL = "http://127.0.0.1:8188"; HERE = os.path.dirname(os.path.abspath(__file__))
a = sys.argv; wf, label = a[1], a[2]
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
def post(p, d):
    r = urllib.request.Request(URL + p, json.dumps(d).encode(), {"Content-Type": "application/json"})
    try: return json.loads(urllib.request.urlopen(r).read() or b"{}")
    except urllib.error.HTTPError as e: return {"http_error": e.code, "body": e.read().decode()[:3000]}
if "--free" in a:
    post("/free", {"unload_models": True, "free_memory": True}); time.sleep(5)
out = subprocess.run(["comfy", "run", "--workflow", wf, "--json", "--print-prompt"], capture_output=True, text=True, encoding="utf-8",
                     errors="replace", env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}).stdout
ev = [json.loads(l) for l in out.splitlines() if l.strip().startswith("{")]
api = next((e["prompt"] for e in ev if e.get("type") == "prompt_preview"), None)
if not api: print(out[-3000:]); sys.exit(1)
ui = json.load(open(wf, encoding="utf-8"))
sg = ui["definitions"]["subgraphs"][0]
combos = {n.get("title"): n for n in sg["nodes"] if n["type"] == "CustomCombo"}
colors = {n.get("title"): n["widgets_values"][-1] for n in sg["nodes"] if n["type"] in ("ImageCropToMask", "RenderMesh")}  # comfy-cli drops socketless COLOR widgets
want = {"Quality": opt("--quality"), "Mesh detail": opt("--detail"), "Faces": opt("--faces")}
for k, n in api.items():
    t = n.get("_meta", {}).get("title", "")
    if n["class_type"] == "CustomCombo":
        opts = combos[t]["widgets_values"][2:-1]
        if want.get(t) is not None: n["inputs"]["choice"] = opts[int(want[t])]
        n["inputs"]["index"] = opts.index(n["inputs"]["choice"])
    if t in colors: n["inputs"]["background"] = colors[t]
    if n["class_type"] == "LoadImage" and opt("--image"): n["inputs"]["image"] = opt("--image")
    if n["class_type"] == "PrimitiveInt" and t.startswith("Seed") and opt("--seed"): n["inputs"]["value"] = int(opt("--seed"))
    if n["class_type"] == "PrimitiveBoolean" and t.startswith("Remove") and opt("--rembg"): n["inputs"]["value"] = opt("--rembg") == "1"
    if n["class_type"] in ("SaveGLB", "SaveImage"): n["inputs"]["filename_prefix"] = n["inputs"]["filename_prefix"] + "_" + label
for s in [a[i + 1] for i, x in enumerate(a) if x == "--set"]:  # --set ClassType.input=value
    lhs, val = s.split("="); ct, key = lhs.split(".")
    for n in api.values():
        if n["class_type"] == ct: n["inputs"][key] = json.loads(val)
if opt("--api-out"): json.dump(api, open(opt("--api-out"), "w"), indent=1)
r = post("/prompt", {"prompt": api, "client_id": str(uuid.uuid4())})
if not r.get("prompt_id"): print(json.dumps(r)[:3000]); sys.exit(1)
subprocess.run([sys.executable, os.path.join(HERE, "watch.py"), r["prompt_id"], label])
