"""Builds H3 Character Swap v1.2.0 from v1.1.1:
  * the newer LoRAs: Character Swap v1.5 (the LoRA card's recommended file) and the LightX2V ref2v turbo v1.0
  * App mode (linearData): video, character, who, seconds, megapixels, turbo, seed
  * clearer labels for the frame / size maths
Inside the node nothing else changes.
  python make_v1_2.py      (run in this folder; reads source/..._v1.1.1.json, writes ../..._v1.2.0.json)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from sgedit import SG
from patch import swap_file, set_note, note_text

VER = "1.2.0"
w = json.load(open(os.path.join(HERE, "The_frizzy1_h3-character-swap-12gb_v1.1.1.json"), encoding="utf-8-sig"))
SWAPS = [
    ("h3_character_swap_pro4500_1000.safetensors", "h3_character_swap_v1.5.safetensors",
     "https://huggingface.co/akatz-ai/MiniMax-H3-Character-Swap-LoRA/resolve/main/h3_character_swap_v1.5.safetensors"),
    ("minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors", "minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors",
     "https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"),
]
for old, new, url in SWAPS:
    print(old, "->", new, swap_file(w, old, new, url), "places")
g = SG(w, 0)
g.relabel("seconds", "Seconds (0 = whole clip in 5.2 s passes; 24 fps)")
g.relabel("megapixels", "Megapixels (0.4 = 864x480 at 16:9; the clip's shape is kept, x32)")
g.relabel("turbo_lora", "Turbo LoRA (4 steps)")
g.check()
H = g.host["id"]
w.setdefault("extra", {})["linearData"] = {"inputs": [[1, "video"], [2, "image"], [H, "who"], [H, "seconds"], [H, "megapixels"],
                                                      [H, "turbo"], [H, "keep_sound"], [H, "seed"]], "outputs": [58]}
t = note_text(w, "How to use")
t = t.replace("## How to use\n", f"## How to use · v{VER}\n", 1)
t = t.replace("MiniMax H3 Ref2VA + the Character Swap LoRA,", "MiniMax H3 Ref2VA + the Character Swap LoRA v1.5 + the ref2v turbo LoRA v1.0,")
t = t.replace("- **Megapixels** (0.4): the time knob.", "- **Megapixels** (0.4): the time knob. The clip's shape is kept, sides on a 32 px grid (0.4 = 864x480 for 16:9).")
set_note(w, "How to use", f"How to use · v{VER}", t)
d = note_text(w, "Downloads")
for old, new, url in SWAPS:
    d = d.replace(old, new)
d = d.replace("https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors", SWAPS[1][2])
d = d.replace("| Turbo (4 steps) | `loras/` |", "| Turbo (4 steps, from [lightx2v/Minimax-h3-Turbo](https://huggingface.co/lightx2v/Minimax-h3-Turbo)) | `loras/` |")
d = d.replace("_Tested on: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.39.2._", "_Tested on: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.39.2; v1.2.0 on ComfyUI 0.47.0._")
set_note(w, "Downloads", "Downloads", d)
dst = os.path.join(UP, f"The_frizzy1_h3-character-swap-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst))
