"""Builds the v2.1.0 files from the v2.0.0 ones (text to image, edit, area edit):
  * a new setting on the big node, "Sampler": euler (what MiniMax's own scheduler does) or lcm (a viewer's tip,
    adds fresh noise every step). Both run the 6 steps on the model's own sigma grid (ComfyUI maps "simple" onto it).
  * the model and text encoder defaults: int8 ConvRot (what the ComfyUI templates load since 0.47) or the 12 GB
    W4A8 + NVFP4 files, chosen with --files.
Inside the node nothing else changes.
  python make_v2_1.py --files int8|w4a8       (run in this folder; reads ./*_v2.0.0.json, writes ../*_v2.1.0.json)
"""
import argparse, copy, json, os, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
NS = uuid.UUID("6d1f4a52-6a3b-4c39-9a0e-3e1d2b7f0a11")
uid = lambda s: str(uuid.uuid5(NS, s))
HF = "https://huggingface.co/Comfy-Org/MiniMax-H3-Image/resolve/main/"

FILES = {
    "int8": {"unet": ("minimax_h3_image_pruned_int8_convrot.safetensors", "H3 Image model, int8 ConvRot (21.0 GB)"),
             "te": ("qwen3vl_32b_minimax_h3_int8_convrot.safetensors", "H3 text encoder, Qwen3-VL 32B int8 ConvRot (27.1 GB)")},
    "w4a8": {"unet": ("minimax_h3_image_pruned_w4a8.safetensors", "H3 Image model, W4A8 (12.5 GB)"),
             "te": ("qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "H3 text encoder, Qwen3-VL 32B NVFP4 (15.7 GB)")},
}
DIRS = {"unet": "diffusion_models", "te": "text_encoders"}
KINDS = ["t2i", "edit", "area-edit"]
SAMPLER_LABEL = "Sampler (euler = MiniMax's own, lcm = new noise each step)"


def build(kind, files, version):
    src = os.path.join(HERE, f"The_frizzy1_h3-image-12gb-{kind}_v2.0.0.json")
    w = json.load(open(src, encoding="utf-8-sig"))
    # v2.0.0 edit files carry a double-encoded middle dot ("Â·"); store the real character
    w = json.loads(json.dumps(w, ensure_ascii=False).replace("Â·", "·"))
    sg = w["definitions"]["subgraphs"][0]
    outer = next(n for n in w["nodes"] if n["type"] == sg["id"])
    ks = next(n for n in sg["nodes"] if n["type"] == "KSampler")

    # 1. new subgraph input "sampler", right after "seed"
    names = [i["name"] for i in sg["inputs"]]
    at = names.index("seed") + 1
    for l in sg["links"]:
        if l["origin_id"] == -10 and l["origin_slot"] >= at:
            l["origin_slot"] += 1
    sg["state"]["lastLinkId"] += 1
    lid = sg["state"]["lastLinkId"]
    slot = next(i for i, e in enumerate(ks["inputs"]) if e["name"] == "sampler_name")
    ks["inputs"][slot]["link"] = lid
    sg["links"].append({"id": lid, "origin_id": -10, "origin_slot": at, "target_id": ks["id"], "target_slot": slot, "type": "COMBO"})
    sg["inputs"].insert(at, {"id": uid(f"{kind}-sampler"), "name": "sampler", "type": "COMBO", "linkIds": [lid],
                             "label": SAMPLER_LABEL, "pos": [0, 0]})
    outer["inputs"].insert(at, {"label": SAMPLER_LABEL, "localized_name": "sampler", "name": "sampler", "type": "COMBO",
                                "link": None, "widget": {"name": "sampler"}})
    # outer widget values follow the widget inputs in order
    wi = [e["name"] for e in outer["inputs"] if "widget" in e]
    vals = outer["widgets_values"]
    vals.insert(wi.index("sampler"), "euler")

    # 2. model files
    for key, (fname, title) in files.items():
        old = {"unet": ("minimax_h3_image_pruned_w4a8.safetensors",), "te": ("qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",)}[key]
        for i, v in enumerate(vals):
            if v in old:
                vals[i] = fname
        loader = next(n for n in sg["nodes"] if n["type"] == ("UNETLoader" if key == "unet" else "CLIPLoader"))
        loader["widgets_values"][0] = fname
        loader["title"] = title
        for pm in (loader.get("properties", {}).get("models") or []):
            pm.update(name=fname, url=HF + DIRS[key] + "/" + fname)
    for m in (outer.get("properties", {}).get("models") or []):
        for key, (fname, _t) in files.items():
            if m["directory"] == DIRS[key]:
                m.update(name=fname, url=HF + DIRS[key] + "/" + fname)

    # 3. App mode: show the sampler next to the seed
    ld = w.get("extra", {}).get("linearData")
    if ld:
        ins = ld["inputs"]
        k = next((i for i, x in enumerate(ins) if x[1] == "seed"), len(ins) - 1)
        ins.insert(k + 1, [outer["id"], "sampler"])

    # 4. the notes: version, the new Sampler setting, the 3060 / ComfyUI 0.47 facts
    dot = "·"
    for n in w["nodes"]:
        if n["type"] != "MarkdownNote":
            continue
        t = n["widgets_values"][0]
        if n.get("title", "").startswith("How to use"):
            n["title"] = f"How to use {dot} v{version}"
            t = t.replace(f"How to use {dot} v2.0.0", f"How to use {dot} v{version}")
            lines = t.split("\n")
            i = next(j for j, s in enumerate(lines) if "**Seed**" in s)
            ind = lines[i][: len(lines[i]) - len(lines[i].lstrip())]
            sam = ("**Sampler**: `euler` (default) is what MiniMax's own code does. `lcm` adds fresh noise "
                   "at every step: same time, a different picture from the same seed. Both run the model's own 6-step curve.")
            if lines[i].lstrip().startswith("- "):
                lines.insert(i + 1, ind + "- " + sam)
            else:  # numbered list (text to image): keep the numbering, add it to the seed line
                lines[i] += " " + sam
            t = "\n".join(lines)
            t = t.replace("**Tested on:** RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.45.3.",
                          "**Tested on:** RTX 3060 12 GB · 32 GB RAM. v2.0.0 on ComfyUI 0.45.3 (the table); "
                          "v2.1.0 on ComfyUI 0.47.0: 54 to 57 s with the models unloaded first, 36 to 37 s for a new seed.")
        t = t.replace("Not verified on a real 12 GB card.", "Ran on an RTX 3060 12 GB (32 GB RAM): whole card 11.3 to 11.5 GiB.")
        t = t.replace("**Run on ComfyUI 0.45.3.**", "**Run on ComfyUI 0.47.0** (v2.0.0 on 0.45.3).")
        n["widgets_values"][0] = t
    dst = os.path.join(UP, f"The_frizzy1_h3-image-12gb-{kind}_v{version}.json")
    json.dump(w, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", os.path.basename(dst))
    return dst


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--files", choices=FILES, required=True)
    ap.add_argument("--version", default="2.1.0")
    a = ap.parse_args()
    for k in KINDS:
        build(k, FILES[a.files], a.version)
