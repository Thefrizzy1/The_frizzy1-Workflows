"""Builds H3 Singularity Swap v2.0.0 from v1.0.1: the 89-node graph becomes one node with every setting on it
(the video + photo loaders on the left, the save on the right). Inside, the v1.0.1 nodes, links, values and groups stay.
  python make_v2.py [--turbo FILE]     (run in this folder; reads source/..._v1.0.1.json, writes ../..._v2.0.0.json)
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from onenode import wrap

ap = argparse.ArgumentParser()
ap.add_argument("--turbo", default="minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors")
ap.add_argument("--turbo-url", default="https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors")
ap.add_argument("--version", default="2.0.0")
a = ap.parse_args()
VER = a.version

w = json.load(open(os.path.join(HERE, "The_frizzy1_h3-singularity-swap-12gb_v1.0.1.json"), encoding="utf-8-sig"))
N = {n["id"]: n for n in w["nodes"]}
N[21]["widgets_values"][0] = a.turbo
for m in N[21].get("properties", {}).get("models", []) or []:
    m.update(name=a.turbo, url=a.turbo_url)

outside = {1, 2, 79, 92, 93}
inner = [n["id"] for n in w["nodes"] if n["id"] not in outside]
LBL = {3: "Who to replace (the biggest one is taken)", 4: "Describe the new person (one line, can stay empty)",
       5: "Realism prompt", 6: "Seconds (0 = whole clip, 15 s at most; 24 fps, rounded down to 17k + 5 frames)",
       7: "Short side (480 / 736; the clip's shape is kept, x32)", 8: "Steps", 9: "Seed",
       10: "Lip-sync to the sound (on for talking, off for music)", 11: "Motion reference size (long side)"}
settings = [(3, 0, "value", "who", LBL[3]), (4, 0, "value", "describe", LBL[4]), (6, 0, "value", "seconds", LBL[6]),
            (7, 0, "value", "short_side", LBL[7]), (10, 0, "value", "lipsync", LBL[10]), (8, 0, "value", "steps", LBL[8]),
            (9, 0, "value", "seed", LBL[9]), (5, 0, "value", "realism", LBL[5]), (11, 0, "value", "motion_ref", LBL[11]),
            (20, 0, "unet_name", "model", "H3 model (Singularity ref2va)"),
            (21, 0, "lora_name", "turbo_lora", "ref2v turbo LoRA"),
            (24, 0, "clip_name", "text_encoder", "H3 text encoder"),
            (25, 0, "vae_name", "video_vae", "Video VAE"), (26, 0, "vae_name", "audio_vae", "Audio VAE"),
            (27, 0, "ckpt_name", "sam", "SAM 3.1"), (12, 0, "clip_name", "describer", "Describer (Qwen3-VL 8B)")]
for g in w["groups"]:
    if g["title"].startswith("1 ·"):
        g["title"] = "1 · Settings (shown on the node outside)"

HOWTO = f"""## How to use · v{VER}

**What it does:** one person in your video becomes the person in one photo, in a single H3 pass over the whole clip (up to 15 s). Same moves, camera and sound. Singularity V2 (MiniMax H3 Ref2VA finetune) + ref2v turbo LoRA, 6 steps, a SAM 3.1 mask and a grey-figure motion reference; Qwen3-VL 8B writes the shot line.

**One node.** Every setting is on the big **H3 Singularity Swap** node. The video and the photo go in on the left, the result comes out on the right. Double-click the node's title bar to see the inside (the v1.0.1 groups).

1. **Your video (24 fps)** (left).
2. **Person photo** (left): their face, big and sharp.
3. On the node:
   - **Who to replace**: a short word for SAM (`person`, `woman in red`). The biggest one is taken.
   - **Describe the new person**: one line, can stay empty.
   - **Seconds** (0 = whole clip, 15 s at most). H3 runs at 24 fps on a 17k + 5 frame grid: the node rounds down (5 s = 124 frames, 10 s = 243, 15 s = 362).
   - **Short side** (480): the size; the clip's shape is kept, sides on a 32 px grid (480 → 864x480 for 16:9). 736 is the bigger option.
   - **Lip-sync**: on for talking, off for music.
   - **Steps** (6), **Seed** (42), **Realism prompt**, **Motion reference size** (512): fine as they are.
   - **Model files**: the files from the Downloads note.
4. Press **Run**. **Result** saves to `output/H3 simple swap/`.

Mask, grey figure and prompt idea from OPENjutsu. Needs 2 custom node packs: comfyui-h3-oneclick-swap (H3PeopleMask, H3GreyMannequins) and ComfyUI-Fantastic-MiniMaxH3-PromptBuilder (MiniMaxH3FantasticVideoEditLatent). SAM 3.1 and the rest are core.
"""
for n in w["nodes"]:
    if n["type"] == "MarkdownNote" and n["title"].startswith("How to use"):
        n["title"] = f"How to use · v{VER}"; n["widgets_values"] = [HOWTO]

hosts = [dict(key="main", title="H3 Singularity Swap", ids=inner, settings=settings,
              names={(1, 0): ("video", "Your video (24 fps)"), (2, 0): ("photo", "Person photo"),
                     (78, 0): ("video_out", "Swapped video with sound")})]
layout = {1: [-700, 0, 520, 600], 2: [-700, 660, 520, 560], "main": [0, 0, 640, 1000], 79: [720, 0, 700, 640],
          92: [-1500, 0, 700, 1000], 93: [-1500, 1060, 700, 900]}
out, hid = wrap(w, hosts, layout, {"inputs": [(1, "file"), (2, "image")] + [("main", s[3]) for s in settings[:7]],
                                   "outputs": [79]}, "h3-singularity-swap-v2")
dst = os.path.join(UP, f"The_frizzy1_h3-singularity-swap-12gb_v{VER}.json")
json.dump(out, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), hid)
