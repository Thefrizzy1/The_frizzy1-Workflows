"""Queue one API prompt on the local ComfyUI, time it, sample peak GPU memory and ComfyUI RAM.
usage: python bench.py <api.json> <label> [key=value ...]   (key = node_id.input, value parsed as JSON if possible)
       --free   unload models first (cold run)
Appends one JSON line to results.jsonl next to this script."""
import json, sys, time, threading, subprocess, urllib.request, os, uuid

URL = "http://127.0.0.1:8188"
HERE = os.path.dirname(os.path.abspath(__file__))


def post(path, data):
    r = urllib.request.Request(URL + path, json.dumps(data).encode(), {"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(r).read() or b"{}")


def get(path):
    return json.loads(urllib.request.urlopen(URL + path).read())


def comfy_pid():
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*ComfyUI\\main.py*' -and $_.Name -eq 'python.exe' }).ProcessId"],
                         capture_output=True, text=True).stdout.split()
    return int(out[0]) if out else None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    cold = "--free" in sys.argv
    api = json.load(open(args[0]))
    label = args[1]
    sets = {}
    for kv in args[2:]:
        k, v = kv.split("=", 1)
        nid, inp = k.split(".", 1)
        try:
            v = json.loads(v)
        except Exception:
            pass
        api[nid]["inputs"][inp] = v
        sets[k] = v
    if cold:
        post("/free", {"unload_models": True, "free_memory": True})
        time.sleep(5)
    pid = comfy_pid()
    peak = {"gpu": 0, "ram": 0}
    stop = threading.Event()

    def sampler():
        import ctypes
        while not stop.is_set():
            try:
                g = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                                   capture_output=True, text=True).stdout.strip()
                peak["gpu"] = max(peak["gpu"], int(g))
                if pid:
                    m = subprocess.run(["powershell", "-NoProfile", "-Command", f"(Get-Process -Id {pid}).WorkingSet64"],
                                       capture_output=True, text=True).stdout.strip()
                    peak["ram"] = max(peak["ram"], int(m))
            except Exception:
                pass
            time.sleep(1)

    t = threading.Thread(target=sampler, daemon=True)
    t.start()
    t0 = time.time()
    pr = post("/prompt", {"prompt": api, "client_id": str(uuid.uuid4())})
    if "prompt_id" not in pr:
        stop.set()
        print(json.dumps(pr)[:2000])
        sys.exit(1)
    pidq = pr["prompt_id"]
    # wait for our job to start (others may be ahead in the queue)
    started = None
    while True:
        h = get(f"/history/{pidq}")
        if pidq in h:
            break
        q = get("/queue")
        if started is None and any(x[1] == pidq for x in q.get("queue_running", [])):
            started = time.time()
        time.sleep(1)
    end = time.time()
    stop.set()
    st = h[pidq]["status"]
    msgs = st.get("messages", [])
    ts = {m[0]: m[1].get("timestamp") for m in msgs if isinstance(m[1], dict)}
    run_s = None
    if ts.get("execution_start") and (ts.get("execution_success") or ts.get("execution_error")):
        run_s = round(((ts.get("execution_success") or ts.get("execution_error")) - ts["execution_start"]) / 1000, 1)
    files = []
    for nid, o in h[pidq].get("outputs", {}).items():
        for im in o.get("images", []):
            files.append(os.path.join(im.get("subfolder", ""), im["filename"]))
    err = None
    if st.get("status_str") != "success":
        err = [m for m in msgs if m[0] == "execution_error"]
        err = json.dumps(err)[:1500]
    row = {"label": label, "cold": cold, "sets": sets, "status": st.get("status_str"), "run_s": run_s,
           "wall_s": round(end - (started or t0), 1), "peak_gpu_mib": peak["gpu"], "peak_comfy_ram_gib": round(peak["ram"] / 2**30, 2),
           "files": files, "error": err, "argv": get("/system_stats")["system"]["argv"], "when": time.strftime("%Y-%m-%d %H:%M:%S")}
    with open(os.path.join(HERE, "results.jsonl"), "a") as f:
        f.write(json.dumps(row) + "\n")
    print(json.dumps(row))


if __name__ == "__main__":
    main()
