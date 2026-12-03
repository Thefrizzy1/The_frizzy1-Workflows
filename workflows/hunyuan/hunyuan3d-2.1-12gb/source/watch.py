"""Watch one queued ComfyUI job: peak GPU memory (nvidia-smi, whole card) and ComfyUI RAM (working set)
while it runs, then ComfyUI's own run time from /history. Appends a JSON line to lab_results.jsonl.
usage: python watch.py <prompt_id> <label>"""
import json, os, subprocess, sys, time, urllib.request

URL = "http://127.0.0.1:8188"
HERE = os.path.dirname(os.path.abspath(__file__))


def get(p):
    return json.loads(urllib.request.urlopen(URL + p, timeout=30).read())


def comfy_pid():
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*ComfyUI\\main.py*' -and $_.Name -eq 'python.exe' }).ProcessId"],
                         capture_output=True, text=True).stdout.split()
    return int(out[0]) if out else None


pid_q, label = sys.argv[1], sys.argv[2]
pid = comfy_pid()
peak_gpu = peak_ram = 0
running = False
while True:
    try:
        h = get(f"/history/{pid_q}")
        if pid_q in h:
            break
        q = get("/queue")
        running = any(x[1] == pid_q for x in q.get("queue_running", []))
    except Exception:
        pass
    if running:  # only sample while this job is the one running
        try:
            g = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                               capture_output=True, text=True).stdout.strip()
            peak_gpu = max(peak_gpu, int(g))
            m = subprocess.run(["powershell", "-NoProfile", "-Command", f"(Get-Process -Id {pid}).WorkingSet64"],
                               capture_output=True, text=True).stdout.strip()
            peak_ram = max(peak_ram, int(m))
        except Exception:
            pass
    time.sleep(1)
st = h[pid_q]["status"]
msgs = st.get("messages", [])
ts = {m[0]: m[1].get("timestamp") for m in msgs if isinstance(m[1], dict)}
end = ts.get("execution_success") or ts.get("execution_error")
run_s = round((end - ts["execution_start"]) / 1000, 1) if end and ts.get("execution_start") else None
files = [os.path.join(o.get("subfolder", ""), o["filename"]) for out in h[pid_q].get("outputs", {}).values()
         for k in ("images", "audio", "gifs", "videos", "3d", "mesh", "result") for o in out.get(k, []) if isinstance(o, dict) and "filename" in o]
err = json.dumps([m for m in msgs if m[0] == "execution_error"])[:1500] if st.get("status_str") != "success" else None
row = {"outputs_raw": json.dumps(h[pid_q].get("outputs", {}))[:3000], "label": label, "prompt_id": pid_q, "status": st.get("status_str"), "run_s": run_s, "peak_gpu_mib": peak_gpu,
       "peak_comfy_ram_gib": round(peak_ram / 2**30, 2), "files": files, "error": err,
       "argv": get("/system_stats")["system"]["argv"], "comfyui": get("/system_stats")["system"].get("comfyui_version"),
       "when": time.strftime("%Y-%m-%d %H:%M:%S")}
with open(os.path.join(HERE, "lab_results.jsonl"), "a") as f:
    f.write(json.dumps(row) + "\n")
print(json.dumps(row))
