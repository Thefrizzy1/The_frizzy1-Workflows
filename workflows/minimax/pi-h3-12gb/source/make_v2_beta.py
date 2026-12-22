"""Builds pi-H3 v2.0.0-beta: MiniMax H3 Ultimate v2.6.0 (every mode, Upscale, RIFE, Sol, your LoRAs) with one Speed
dropdown in place of its Turbo switch: pi-H3 4 steps (default) / pi-H3 2 steps / MiniMax turbo / Pika Flex /
Pika Flex Turbo / none. See ../../h3-ultimate-12gb/source/speed.py for what each choice sets up.
Needs ComfyUI-piFlow (pi-H3 adapter loader, pi-Flow schedule, DWD Decode); everything else is core nodes.
Times come from measured_v2_beta.json when it exists; rows not run yet say "not tested yet".
Run in this folder:  python make_v2_beta.py   (writes ../The_frizzy1_pi-h3-12gb_v2.0.0-beta.json)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
MINI = os.path.dirname(UP)
sys.path.insert(0, os.path.join(MINI, "pika-h3-flex-i2v-12gb", "source"))
sys.path.insert(0, os.path.join(MINI, "h3-ultimate-12gb", "source"))
from sgedit import SG
from patch import set_note
from speed import add_speed, LABEL

VER = "2.0.0-beta"
NAME = "pi-H3 beta: every H3 mode"
ULT = "The_frizzy1_minimax-h3-ultimate-12gb_v2.6.0.json"
SRC = next(p for p in (os.path.join(MINI, "h3-ultimate-12gb", ULT), os.path.join(MINI, "h3-ultimate-12gb", "source", ULT))
           if os.path.exists(p))
w = json.load(open(SRC, encoding="utf-8"))
MP = os.path.join(HERE, "measured_v2_beta.json")
MEAS = json.load(open(MP, encoding="utf-8")) if os.path.exists(MP) else {}
NT = "not tested yet"
M = lambda k: MEAS.get(k, NT)

g = SG(w, name="MiniMax H3 (Ultimate)")
s = g.s
KEYS = ["pi4", "pi2", "turbo", "pika", "pikat", "none"]
add_speed(w, g, KEYS, "pi4", 5200)

# the pi-H3 default prompt (MiniMax's detailed format; the adapters were distilled on prompts like it)
pi = json.load(open(os.path.join(UP, "The_frizzy1_pi-h3-12gb_v1.2.0.json"), encoding="utf-8"))
PROMPT = next(n for n in pi["nodes"] if n["id"] == 51)["widgets_values"][0]
g.set_value("prompt", PROMPT)
g.N[9]["widgets_values"] = [PROMPT]
s["name"] = NAME
g.host["title"] = NAME
for n in w["nodes"]:
    if n["type"] == "SaveVideo":
        n["widgets_values"][0] = "video/pi-H3_beta"
        n["title"] = "Result (saved to output/video/pi-H3_beta)"
g.relabel("lora_1", "Your LoRA 1 (on top of the Speed LoRA / adapter)")
g.check()

ROWS = [("T2V, Megapixels 0.9, RelayVSR 2x (640x384 draft)", "1280x736", "t2v_09_vsr"),
        ("T2V, Megapixels 0.4, Upscale Off", "864x480", "t2v_04_off"),
        ("I2V (a square start frame), 0.9, RelayVSR 2x", "960x960", "i2v_09_vsr"),
        ("I2V (a square start frame), 0.4, Upscale Off", "640x640", "i2v_04_off"),
        ("Last frame, 0.9, RelayVSR 2x", "1280x736", "last_09_vsr"),
        ("First + last frame (16:9 first frame), 0.9, RelayVSR 2x", "1312x736", "flf_09_vsr"),
        ("R2V, 2 reference pictures (pi-H3: beta)", "1280x736", "r2v_09_vsr"),
        ("Multiframe, 3 guide frames (pi-H3: beta)", "1280x736", "multi_09_vsr"),
        ("ControlNet (pose) (pi-H3: beta)", "1280x736", "cn_09_vsr"),
        ("Extend a 5 s clip", "1280x736", "ext_09_vsr")]
SPEEDS = [("pi4", "pi-H3 4 steps"), ("pi2", "pi-H3 2 steps"), ("turbo", "MiniMax turbo"), ("pika", "Pika Flex"),
          ("pikat", "Pika Flex Turbo")]
TABLE = "| Run | You get | " + " | ".join(n for _, n in SPEEDS) + " |\n|---|---|" + "---|" * len(SPEEDS) + "\n" + "\n".join(
    f"| {r} | {o} | " + " | ".join(M(f"{k}_{key}") for k, _ in SPEEDS) + " |" for r, o, key in ROWS)
TIMES_HEAD = MEAS.get("times_head", f"**{NT}** = not run yet; the tests run after this beta goes up.")
TIMES_NOTES = ("\n\n" + MEAS["times_notes"]) if MEAS.get("times_notes") else ""

HOWTO = f"""## How to use - pi-H3 v{VER}

**Beta.** Every MiniMax H3 mode of my Ultimate workflow, with the **pi-H3** adapter as the default speed: a 5 s clip in 4 (or 2) steps. **Needs one node pack: ComfyUI-piFlow** (https://github.com/Lakonik/ComfyUI-piFlow). Want no custom nodes at all? Use **MiniMax H3 Ultimate**. The simple, tested pi-H3 workflow is v1.2.0, in the same folder.

**Start here:** the **Inputs, modes and output** note beside the inputs says which input each mode needs (Ctrl+B switches one on) and what you get.

**Speed** (the new dropdown; it replaces Ultimate's Turbo switch and sets everything up by itself):
- **{LABEL['pi4']}** (default) / **{LABEL['pi2']}**: Lakonik's pi-H3 1.5 DWD adapter on the H3 model, its own schedule, and the frames come straight from the model (DWD, no VAE decode). Made for the FL2VA model; on R2V, Multiframe and ControlNet (Ref2VA model) it is **beta**.
- **{LABEL['turbo']}**: exactly Ultimate's Turbo.
- **{LABEL['pika']}** / **{LABEL['pikat']}**: Pika's Flex LoRAs with their own schedule (lcm), on FL2VA and Ref2VA.
- **{LABEL['none']}**: no LoRA, 20 steps.

**Every other setting** is Ultimate's: Mode, Prompt (pi-H3 likes MiniMax's detailed format, see the default), Length (s), Aspect ratio, Megapixels = the size you get, Seed, Guide 1-3 at (s), **Upscale** (Off / RelayVSR 2x / Full HD), **Frame interpolation 2x** (RIFE, beta), Sparse attention, the model files and **Your LoRA 1 / 2** (strength 0 = off).

**My RTX 3060 times** (12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0 with --use-ck-attention, models on an NVMe SSD, 5 s clips, frontend export). {TIMES_HEAD}

{TABLE}{TIMES_NOTES}

**Tips**
- Only want some choices? ComfyUI still checks every loader: point a red loader at any file you have in that folder. It never loads unless your Mode, Speed, Upscale or Frame interpolation uses it.
- Out of memory: go back to 0.4 MP, close other apps, keep 32 GB of RAM.

Double-click the node to see every step."""

DL = """## Downloads - put each file in the ComfyUI folder shown

**Node pack:** ComfyUI-piFlow (https://github.com/Lakonik/ComfyUI-piFlow), install it with the ComfyUI Manager.

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| all | `diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| R2V, Multiframe, ControlNet | `diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| all | `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| all | `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| all | `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |
| pi-H3 4 steps | `loras/` | [pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| pi-H3 2 steps | `loras/` | [pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| MiniMax turbo | `loras/` | [minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors) | 2.1 GB |
| MiniMax turbo | `loras/` | [minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors) | 2.0 GB |
| Pika Flex | `loras/` | [pika_h3_flex_fl2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors) | 2.0 GB |
| Pika Flex | `loras/` | [pika_h3_flex_ref2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors) | 2.0 GB |
| Pika Flex Turbo | `loras/` | [pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors) | 0.31 GB |
| Pika Flex Turbo | `loras/` | [pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors) | 0.31 GB |
| ControlNet mode | `model_patches/` | [minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) | 2.3 GB |
| ControlNet mode | `checkpoints/` | [sdpose_wholebody_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) | 1.9 GB |
| ControlNet mode | `diffusion_models/` | [rt_detr_v4-x-hgnet_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/diffusion_models/rt_detr_v4-x-hgnet_fp16.safetensors) | 0.1 GB |
| Upscale: RelayVSR 2x | `diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) | 5.2 GB |
| Upscale: RelayVSR 2x | `vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) | 0.13 GB |
| Upscale: Full HD | `latent_upscale_models/` | [minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors](https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K/resolve/main/latent_upsampler/minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors) | 0.7 GB |
| Upscale: Full HD | `loras/` | [minimax_h3_open_regenerate_2k_r128_comfyui_bf16_swiglu_fixed.safetensors](https://huggingface.co/DrakenZA/Open-H3-Regenerate-2K-ComfyUI/resolve/main/minimax_h3_open_regenerate_2k_r128_comfyui_bf16_swiglu_fixed.safetensors) | 2.0 GB |
| Frame interpolation | `frame_interpolation/` | [rife_v4.25.safetensors](https://huggingface.co/Comfy-Org/frame_interpolation/resolve/main/frame_interpolation/rife_v4.25.safetensors) | 0.02 GB |

_Tested on: RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.47.0._"""

set_note(w, "How to use", f"How to use · v{VER}", HOWTO)
set_note(w, "Downloads", "Downloads", DL)
for n in w["nodes"]:
    if n["type"] == "MarkdownNote" and n.get("title") == "Inputs, modes and output":
        n["widgets_values"][0] = n["widgets_values"][0].replace("video/H3_ultimate_00001_.mp4", "video/pi-H3_beta_00001_.mp4")
dst = os.path.join(UP, f"The_frizzy1_pi-h3-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), "nodes inside:", len(s["nodes"]), "widgets:", g.widget_names())
