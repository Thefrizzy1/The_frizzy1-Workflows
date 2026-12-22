"""Builds MiniMax H3 Ultimate v2.7.0 from v2.6.0 (source/..._v2.6.0.json):
  * a Speed dropdown in place of the Turbo switch: MiniMax turbo (default, exactly v2.6.0's Turbo on) / Pika Flex
    (6 steps) / Pika Flex Turbo (4 steps) / none (20 steps, v2.6.0's Turbo off). Picking Pika sets up the Pika LoRA
    for the mode's H3 model (FL2VA or Ref2VA), Pika's sigma list or steps, shift and the lcm sampler, from my Pika H3
    Flex v2.1.0 files. Pika replaces the turbo LoRA, it doesn't stack. See speed.py.
  * The Pika files only load when picked (lazy switches); core nodes only.
  * Notes: the Speed line, the Pika files in Downloads, NVMe times from measured_v2_7.json.
Run in this folder:  python make_v2_7.py   (writes ../The_frizzy1_minimax-h3-ultimate-12gb_v2.7.0.json)
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from sgedit import SG
from patch import set_note, note_text
from speed import add_speed, LABEL

VER = "2.7.0"
PREV = "The_frizzy1_minimax-h3-ultimate-12gb_v2.6.0.json"
SRC = next(p for p in (os.path.join(HERE, PREV), os.path.join(UP, PREV)) if os.path.exists(p))
w = json.load(open(SRC, encoding="utf-8"))
MP = os.path.join(HERE, "measured_v2_7.json")
MEAS = json.load(open(MP, encoding="utf-8")) if os.path.exists(MP) else {}
NT = "not tested yet"
M = lambda k: MEAS.get(k, NT)

g = SG(w, name="MiniMax H3 (Ultimate)")
add_speed(w, g, ["turbo", "pika", "pikat", "none"], "turbo", 5200)
g.relabel("lora_1", "Your LoRA 1 (on top of the Speed LoRA)")
g.check()

h = note_text(w, "How to use")
h = h.replace("MiniMax H3 Ultimate v2.6.0", f"MiniMax H3 Ultimate v{VER}")
h = re.sub(r"New in v2\.6\.0:[^\n]*", "New in v" + VER + ": a **Speed** dropdown in place of the Turbo switch: MiniMax turbo "
           "(as before), **Pika Flex** or **Pika Flex Turbo** (Pika's LoRAs, set up by themselves), or none.", h)
speed = ("- **Speed** (picks the LoRA and sets up its steps, schedule and sampler by itself; only the files of your choice load):\n"
         f"  - **{LABEL['turbo']}** (default): the LightX2V turbo LoRAs (fl2v 8-step v1.2, ref2v 4-step v1.0), as before.\n"
         f"  - **{LABEL['pika']}**: Pika's Flex LoRA for the mode's H3 model (FL2VA or Ref2VA), Pika's own 6-step sigma list, lcm.\n"
         f"  - **{LABEL['pikat']}**: the Pika Flex Turbo lite LoRAs, 4 steps, shift 6 (FL2VA) / 12 (Ref2VA), lcm.\n"
         f"  - **{LABEL['none']}**: no LoRA.\n"
         "  Pika replaces the turbo LoRA (it doesn't stack). " + M("pika_modes_note"))
h = re.sub(r"- \*\*Turbo\*\*:[^\n]*", lambda _: speed, h)
h = h.replace("on the chosen H3 model on top of the turbo LoRA", "on the chosen H3 model on top of the Speed LoRA")
h = h.replace("point the red Ref2VA, LoRA,", "point the red Ref2VA, LoRA, Pika LoRA,")
# times: the NVMe tables of v2.7.0 replace v2.6.0's
start = h.index("**My RTX 3060 times**")
end = h.index("**Faster or less VRAM:**")
h = h[:start] + M("howto_tables") + "\n\n" + h[end:]
h = re.sub(r"\*\*Faster or less VRAM:\*\*[^\n]*", "**Faster:** my **pi-H3** workflow has a beta with everything in this one "
           "plus pi-H3 (2 or 4 steps) as a Speed choice; it needs one node pack, ComfyUI-piFlow: "
           "https://github.com/Thefrizzy1/The_frizzy1-Workflows/tree/main/workflows/minimax/pi-h3-12gb", h)
h = re.sub(r"\*\*Tested on:\*\*[^\n]*", "**Tested on:** RTX 3060 12 GB, Ryzen 5 5600X, 32 GB DDR4, ComfyUI 0.47.0 "
           f"(--use-ck-attention), models on an NVMe SSD, v{VER} on {MEAS.get('date', '7 Dec 2026')}.", h)
h = h.replace("- Keep the models on an SSD: with the files on a hard disk a 720p run took 554.7 s instead of 403.0 s.\n", "")
set_note(w, "How to use", f"How to use · v{VER}", h)

d = note_text(w, "Downloads")
row = "| all | `loras/` | [minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors]"
i = d.index(row)
j = d.index("\n", i)
pika = "\n".join([
    "| Speed Pika Flex | `loras/` | [pika_h3_flex_fl2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors) | 2.0 GB |",
    "| Speed Pika Flex | `loras/` | [pika_h3_flex_ref2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors) | 2.0 GB |",
    "| Speed Pika Flex Turbo | `loras/` | [pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors) | 0.31 GB |",
    "| Speed Pika Flex Turbo | `loras/` | [pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors) | 0.31 GB |"])
if "pika_h3_flex_fl2va" not in d:
    d = d[:j + 1] + pika + "\n" + d[j + 1:]
set_note(w, "Downloads", "Downloads", d)
dst = os.path.join(UP, f"The_frizzy1_minimax-h3-ultimate-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), "nodes inside:", len(g.s["nodes"]), "widgets:", g.widget_names())
