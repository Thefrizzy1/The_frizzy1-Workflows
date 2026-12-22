"""v2.1.0 -> v2.1.1: only the notes change (full folder names, a broken arrow, one clearer line). Same nodes and settings."""
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__)); B = "The_frizzy1_h3-image-12gb-%s_v%s.json"
for k in ("t2i", "edit", "area-edit"):
    src = os.path.join(H, "..", B % (k, "2.1.0")); src = src if os.path.exists(src) else os.path.join(H, B % (k, "2.1.0"))
    out = os.path.join(H, "..", B % (k, "2.1.1")); assert not os.path.exists(out), out
    w = json.load(open(src, encoding="utf-8")); old = copy.deepcopy(w)
    for n in w["nodes"]:
        if n["type"] != "MarkdownNote": continue
        t = n["widgets_values"][0]; n["title"] = n["title"].replace("v2.1.0", "v2.1.1")
        t = t.replace("## How to use · v2.1.0", "## How to use · v2.1.1").replace("â†’", "→").replace(" (the same nodes as v1.0.0)", "")
        if "Downloads" in n["title"]:
            a = "Click the file name to download it. Put each file in the folder shown (inside `ComfyUI/models/`)."; assert a in t
            t = t.replace(a, """1. Click a file name to download it. You don't need an account.
2. Put it in the folder in its row and don't rename it.
3. Press **R** in ComfyUI, or restart it. If **Model**, **Text encoder** or **VAE** on the node is still red, click it and pick the file.""")
            t = t.replace("| Folder | File", "| Put it in | File")
            for f in ("diffusion_models", "text_encoders", "vae"): assert "| `%s/` |" % f in t; t = t.replace("| `%s/` |" % f, "| `ComfyUI/models/%s/` |" % f)
        n["widgets_values"] = [t]
        if k == "area-edit" and "Downloads" in n["title"]: n["pos"][1] = 950   # its title bar sat on top of the note above it
    f = lambda d: ([n for n in d["nodes"] if "Note" not in n["type"]], d["links"], d["definitions"]); assert f(w) == f(old)
    json.dump(w, open(out, "w", encoding="utf-8"), indent=2, ensure_ascii=False); print("ok", k)
