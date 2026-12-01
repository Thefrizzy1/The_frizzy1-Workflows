"""Builds MiniMax H3 Ultimate v2.5.0 from v2.4.0:
  * newer LightX2V turbo LoRAs where they tested well: --fl2v v1.2 (fl2v turbo 8-step v1.2) and --ref2v v1.0 (ref2v turbo 4-step v1.0)
  * App mode (linearData): the First / Last frame loaders + the settings people change
  * clearer labels for the frame / size maths
Inside the node nothing else changes.
  python make_v2_5.py --fl2v v1.0|v1.2 --ref2v v0.1|v1.0     (run in this folder; reads source/..._v2.4.0.json)
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from sgedit import SG
from patch import swap_file, set_note, note_text

ap = argparse.ArgumentParser()
ap.add_argument("--fl2v", choices=["v1.0", "v1.2"], required=True)
ap.add_argument("--ref2v", choices=["v0.1", "v1.0"], required=True)
a = ap.parse_args()
VER = "2.5.0"
w = json.load(open(os.path.join(HERE, "The_frizzy1_minimax-h3-ultimate-12gb_v2.4.0.json"), encoding="utf-8-sig"))
LX = "https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/"
SW = []
if a.fl2v == "v1.2":
    SW.append(("minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors", "minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors"))
if a.ref2v == "v1.0":
    SW.append(("minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors", "minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"))
for old, new in SW:
    print(old, "->", new, swap_file(w, old, new, LX + new), "places")

g = SG(w, name="MiniMax H3 (Ultimate)")
g.relabel("seconds", "Length (s) (24 fps; rounded up to 17k + 5 frames: 5 s = 124)")
g.relabel("megapixels", "Megapixels (0.4 = 864x480 at 16:9, 0.9 = 1280x736; sides x32)")
g.relabel("aspect", "Aspect ratio (T2V / R2V; a first frame keeps its own shape)")
g.check()
H = g.host["id"]
w.setdefault("extra", {})["linearData"] = {"inputs": [[13, "image"], [14, "image"], [H, "mode"], [H, "prompt"], [H, "seconds"],
                                                      [H, "aspect"], [H, "megapixels"], [H, "turbo"], [H, "seed"], [H, "full_hd"]],
                                           "outputs": [82]}
t = note_text(w, "How to use")
t = t.replace("## How to use - MiniMax H3 Ultimate v2.4.0", f"## How to use - MiniMax H3 Ultimate v{VER}")
names = {"v1.2": "fl2v turbo 8-step v1.2", "v1.0": "ref2v turbo 4-step v1.0"}
if SW:
    t = t.replace("- **Turbo** = 8 steps (FL2VA) / 4 steps (Ref2VA) with the turbo LoRAs; off = 20 steps.",
                  "- **Turbo** = 8 steps (FL2VA) / 4 steps (Ref2VA) with the turbo LoRAs (v2.5.0: the newer LightX2V "
                  + " and ".join(names[x] for x in (a.fl2v, a.ref2v) if x in ("v1.2", "v1.0")) + "); off = 20 steps.")
t = t.replace("- **Prompt**, **Length (s)** (turned into a valid H3 frame count, 5 s = 124 frames), **Aspect ratio**, **Seed**.",
              "- **Prompt**, **Length (s)** (H3 runs at 24 fps and wants 17k + 5 frames: 3 s = 73, 5 s = 124, 10 s = 243), **Aspect ratio**, **Seed**.")
set_note(w, "How to use", f"How to use · v{VER}", t)
d = note_text(w, "Downloads")
for old, new in SW:
    d = d.replace(f"https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/{old}", LX + new).replace(old, new)
set_note(w, "Downloads", "Downloads", d)
dst = os.path.join(UP, f"The_frizzy1_minimax-h3-ultimate-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst))
