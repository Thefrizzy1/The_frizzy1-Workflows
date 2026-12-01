"""Builds H3 Relight v1.1.0 from v1.0.1:
  * one node: the Light text box moves onto the H3 Relight node (it was a separate node on the left)
  * the LightX2V ref2v turbo LoRA v1.0 (--turbo old keeps v0.1)
  * App mode (linearData): video, sphere, light text, seconds, short side, full HD, seed
  * clearer labels for the frame / size maths
  python make_v1_1.py [--turbo old|new]   (run in this folder; reads source/..._v1.0.1.json, writes ../..._v1.1.0.json)
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from sgedit import SG, wi, oo
from patch import swap_file, set_note, note_text

ap = argparse.ArgumentParser()
ap.add_argument("--turbo", choices=["old", "new"], default="new")
a = ap.parse_args()
VER = "1.1.0"
w = json.load(open(os.path.join(HERE, "The_frizzy1_h3-relight-12gb_v1.0.1.json"), encoding="utf-8-sig"))
TURBO_NEW = ("minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors",
             "https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors")
TURBO_OLD = "minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors"
if a.turbo == "new":
    print("turbo", swap_file(w, TURBO_OLD, *TURBO_NEW), "places")

g = SG(w, name="H3 Relight")
top = {n["id"]: n for n in w["nodes"]}
light = top[3]
# 1. the light text box goes inside the node
idx = next(i for i, x in enumerate(g.s["inputs"]) if x["name"] == "string_b")
targets = [(l["target_id"], g.N[l["target_id"]]["inputs"][l["target_slot"]]["name"])
           for l in g.s["links"] if l["origin_id"] == -10 and l["origin_slot"] == idx]
p = g.add("PrimitiveStringMultiline", "Light text (master prompt)", [40, -400], [wi("value", "STRING")],
          [oo("STRING", "STRING")], [light["widgets_values"][0]], (420, 300))
for t, tn in targets:
    g.link(p, 0, t, tn, "STRING")
g.s["inputs"].pop(idx)
g._shift(idx + 1, -1)
if "widget" in g.host["inputs"][idx]:                    # it was also a (linked) widget: drop its value
    del g.host["widgets_values"][g.widget_names().index("string_b")]
hin = g.host["inputs"].pop(idx)
w["links"] = [l for l in w["links"] if l[0] != hin["link"]]
w["nodes"] = [n for n in w["nodes"] if n["id"] != 3]
for i, x in enumerate(g.host["inputs"]):                 # host input slots moved up by one: fix top-level link slots
    if x.get("link") is not None:
        for l in w["links"]:
            if l[0] == x["link"]:
                l[4] = i
g.add_widget("light_text", "Light text (the preset's master prompt)", "STRING", light["widgets_values"][0], p, "value",
             after="ref_images.ref_image_0")
g.relabel("seconds", "Seconds (0 = whole clip up to 15 s; 24 fps, rounded down to 17k + 5 frames; long clip: up to 60)")
g.relabel("short_side", "Short side (480 / 736; the clip's shape is kept, x32)")
g.relabel("turbo_lora", "Turbo LoRA (ref2v, 4-6 steps)")
g.check()
H = g.host["id"]
w.setdefault("extra", {})["linearData"] = {"inputs": [[1, "video"], [2, "image"], [H, "light_text"], [H, "direction"],
                                                      [H, "seconds"], [H, "short_side"], [H, "full_hd"], [H, "seed"]],
                                           "outputs": [115]}
t = note_text(w, "How to use")
t = t.replace("## How to use\n", f"## How to use · v{VER}\n", 1)
t = t.replace("3. **Light text**: paste that preset's master prompt", "3. **Light text** (on the node): paste that preset's master prompt")
t = t.replace("**Inputs (left)**", "**Inputs** (the video and the sphere on the left, everything else on the node)")
t = t.replace("- **Seconds**: 0 = the whole clip (up to 15 s, 362 frames).",
              "- **Seconds**: 0 = the whole clip (up to 15 s, 362 frames). H3 runs at 24 fps on a 17k + 5 frame grid, so the node rounds down: 5 s = 124 frames, 10 s = 243.")
set_note(w, "How to use", f"How to use · v{VER}", t)
if a.turbo == "new":
    d = note_text(w, "Downloads")
    d = d.replace(f"[{TURBO_OLD}](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/{TURBO_OLD})",
                  f"[{TURBO_NEW[0]}]({TURBO_NEW[1]}) (from lightx2v/Minimax-h3-Turbo)")
    set_note(w, "Downloads", "Downloads", d)
dst = os.path.join(UP, f"The_frizzy1_h3-relight-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), g.widget_names())
