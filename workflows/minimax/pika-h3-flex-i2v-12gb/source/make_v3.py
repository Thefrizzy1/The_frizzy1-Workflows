"""Builds Pika H3 Flex v3.0.0: my MiniMax H3 Ultimate graph (v2.6.0: every mode, Upscale Off / RelayVSR 2x / Full HD,
Frame interpolation 2x, Sol, your LoRAs) with Pika's sampling in place of the MiniMax turbo LoRA. One Speed dropdown:
  Pika Flex (6 steps, default): pika_h3_flex_fl2va_v1 / pika_h3_flex_ref2va_v1 by mode, Pika's 6-step sigma list, lcm
  Pika Flex Turbo (4 steps):    the Pika Flex Turbo lite LoRAs, shift 6 (FL2VA) / 12 (Ref2VA), 4 steps simple, lcm
Settings from my Pika v2.1.0 files (now in this folder). The same nodes as the Pika choices of Ultimate v2.7.0
(../../h3-ultimate-12gb/source/speed.py). Replaces the two v2.1.0 files (I2V and R2V). Core nodes only.
The notes come from Ultimate v2.7.0's, rewritten for Pika; times from measured_v3.json.
Run in this folder:  python make_v3.py   (writes ../The_frizzy1_pika-h3-flex-12gb_v3.0.0.json)
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
MINI = os.path.dirname(UP)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(MINI, "h3-ultimate-12gb", "source"))
from sgedit import SG
from patch import set_note, note_text
from speed import add_speed, LABEL

VER = "3.0.0"
NAME = "Pika H3 Flex (every H3 mode)"
U = os.path.join(MINI, "h3-ultimate-12gb")
PREV = "The_frizzy1_minimax-h3-ultimate-12gb_v2.6.0.json"
SRC = next(p for p in (os.path.join(U, "source", PREV), os.path.join(U, PREV)) if os.path.exists(p))
U7 = json.load(open(os.path.join(U, "The_frizzy1_minimax-h3-ultimate-12gb_v2.7.0.json"), encoding="utf-8"))
w = json.load(open(SRC, encoding="utf-8"))
MP = os.path.join(HERE, "measured_v3.json")
MEAS = json.load(open(MP, encoding="utf-8")) if os.path.exists(MP) else {}
NT = "not tested yet"
M = lambda k: MEAS.get(k, NT)
PIKA_FL = "pika_h3_flex_fl2va_v1_bf16.safetensors"

g = SG(w, name="MiniMax H3 (Ultimate)")
add_speed(w, g, ["pika", "pikat"], "pika", 5200)
# your LoRA loaders: point them at a file every Pika user has (strength 0 = never opened)
for k in ("lora_1", "lora_2"):
    g.set_value(k, PIKA_FL)
pika_entry = next(m for m in g.host["properties"]["models"] if m["name"] == PIKA_FL)
for nid in (38, 39):
    g.N[nid]["widgets_values"][0] = PIKA_FL
    g.N[nid].setdefault("properties", {})["models"] = [dict(pika_entry)]
    if "widgets_values_named" in g.N[nid]:
        g.N[nid]["widgets_values_named"]["lora_name"] = PIKA_FL
g.relabel("lora_1", "Your LoRA 1 (on top of the Pika LoRA)")
g.relabel("speed", "Speed (Pika LoRA, steps)")
g.s["name"] = NAME
g.host["title"] = NAME
for n in w["nodes"]:
    if n["type"] == "SaveVideo":
        n["widgets_values"][0] = "video/Pika_H3_Flex"
        n["title"] = "Result (saved to output/video/Pika_H3_Flex)"
        n.get("widgets_values_named", {})["filename_prefix"] = "video/Pika_H3_Flex"
# the host's named copy of its widget values (the frontend loads widgets_values; keep the copy in step)
if "widgets_values_named" in g.host:
    g.host["widgets_values_named"] = dict(zip(g.widget_names(), g.host["widgets_values"]))
g.check()

h = note_text(U7, "How to use")
h = h.replace("How to use - MiniMax H3 Ultimate v2.7.0", f"How to use - Pika H3 Flex v{VER}")
h = re.sub(r"\*\*What it does:\*\*[^\n]*", "**What it does:** Pika's **Flex** LoRAs on every local MiniMax H3 mode, picked "
           "from the **Mode** dropdown: my MiniMax H3 Ultimate workflow with Pika's sampling in place of the turbo LoRA. Video "
           "with sound. Core ComfyUI nodes only (ComfyUI 0.47 or newer). New in v" + VER + ": one workflow for every mode "
           "(v2.1.0 was two files, I2V and R2V), with Upscale (RelayVSR 2x at half size, or Full HD) and Frame interpolation.", h)
i = h.index("- **Speed**")
j = h.index("- **Seed**")
speed = ("- **Speed**: picks the Pika LoRA for the mode's H3 model (FL2VA or Ref2VA) and sets up its steps and sampler by itself:\n"
         f"  - **{LABEL['pika']}** (default): Pika's official Flex LoRA, Pika's own 6-step sigma list, lcm, CFG 1.\n"
         f"  - **{LABEL['pikat']}**: the Pika Flex Turbo lite LoRAs, 4 steps, shift 6 (FL2VA) / 12 (Ref2VA), lcm.\n"
         "  " + M("pika_modes_note") + "\n")
h = h[:i] + speed + h[j:]
h = h.replace("on the chosen H3 model on top of the Speed LoRA", "on the chosen H3 model on top of the Pika LoRA")
h = h.replace("point the red Ref2VA, LoRA, Pika LoRA,", "point the red Ref2VA, Pika LoRA,")
# times: from the paragraph after the settings list up to the "Faster" line (v2.7.0's tables -> Pika's)
start = h.index("\n\n", h.index("- **Your LoRA 1 / 2")) + 2
end = h.index("**Faster:**")
h = h[:start] + M("howto_tables") + "\n\n" + h[end:]
h = re.sub(r"\*\*Faster:\*\*[^\n]*", "**Every Speed in one workflow:** MiniMax H3 Ultimate v2.7.0 has these two Pika choices "
           "next to the MiniMax turbo LoRA: https://github.com/Thefrizzy1/The_frizzy1-Workflows/tree/main/workflows/minimax/h3-ultimate-12gb", h)
h = re.sub(r"v2\.7\.0 on ([0-9]+ Dec 2026)", f"v{VER} on \\1", h)
set_note(w, "How to use", f"How to use · v{VER}", h)
d = note_text(U7, "Downloads")
d = "\n".join(l for l in d.split("\n") if "_turbo_8step_" not in l and "minimax_h3_ref2v_turbo" not in l)
set_note(w, "Downloads", "Downloads", d)
for n in w["nodes"]:
    if n["type"] == "MarkdownNote" and n.get("title") == "Inputs, modes and output":
        n["widgets_values"][0] = n["widgets_values"][0].replace("video/H3_ultimate_00001_.mp4", "video/Pika_H3_Flex_00001_.mp4")
dst = os.path.join(UP, f"The_frizzy1_pika-h3-flex-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), "nodes inside:", len(g.s["nodes"]), "widgets:", g.widget_names())
