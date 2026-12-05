"""Builds pi-H3 1.5 DWD (2 or 4 steps) · 12 GB v1.0.0, from ../../pi-h3-12gb/source/make_v1_1.py (pi-H3 v1.1.0).
Same one node, same RelayVSR 2x switch and "Megapixels = the size you get" rule; only the pi-H3 1.5 parts differ:
- the pi-H3 1.5 DWD adapters (Lakonik, 2 Dec 2026): pi_h3_1_5_2step / 4step_dwd_adapter_int8_convrot.safetensors
- the 1.5 schedule from ComfyUI-piFlow's pi-H3-1_5-DWD workflow (commit f259c78): pi-Flow Scheduler min_raw_t 0,
  max_raw_t 1.0 and final_step_size_scale 0.5 for both 2 and 4 steps (1.0 used 0.93 / 0.96 and 0.6). Everything else in
  that workflow is the same as the 1.0 one: euler, MiniMaxH3SigmaShift 12 / 3, BasicGuider (CFG 1), DWD Decode.
- a default prompt in MiniMax's own prompt format (Lakonik: 1.5 is more sensitive to the prompt).
Needs the ComfyUI-piFlow node pack (no node changes for 1.5: the pack's commits after 4355cc4 only add workflows).
  python make_v1.py      (run in this folder; writes ../The_frizzy1_pi-h3-1.5-dwd-12gb_v1.0.0.json)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
sys.path.insert(0, os.path.join(UP, "..", "pi-h3-12gb", "source"))   # lib.py + object_info.json (ComfyUI 0.47 + piFlow)
import lib
lib.CORE_VER = "0.47.0"
from lib import Graph
from onenode import wrap

VER = "1.0.0"
MEAS = json.load(open(os.path.join(HERE, "measured_v1.json"), encoding="utf-8")) if os.path.exists(os.path.join(HERE, "measured_v1.json")) else {}
M = lambda k, d="(not run yet)": MEAS.get(k, d)
C = "https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/"
FILES = {
    "unet": ("minimax_h3_fl2va_pruned_int8_convrot.safetensors", C + "diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors", "diffusion_models"),
    "adapter": ("pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors", "https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors", "loras"),
    "te": ("qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", C + "text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "text_encoders"),
    "vvae": ("minimax_h3_video_vae_int8_convrot.safetensors", C + "vae/minimax_h3_video_vae_int8_convrot.safetensors", "vae"),
    "avae": ("minimax_h3_audio_vae_fp32.safetensors", C + "vae/minimax_h3_audio_vae_fp32.safetensors", "vae"),
    "vsr": ("relayvsr_x2_lightx2v_int8_convrot.safetensors", "https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors", "diffusion_models"),
    "vsrvae": ("relayvsr_flash_vae_x2_fp32.safetensors", "https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors", "vae"),
}
PROMPT = ("integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium tracking shot at night frames a young "
          "woman in a bright yellow raincoat walking along a rainy city street, pink and blue neon signs reflecting on the wet "
          "pavement. The camera tracks beside her at slow speed as her boots splash through shallow puddles. She stops, tilts "
          "her head back to look up at the falling rain, and a slow smile spreads across her face. The camera pushes in with "
          "small amplitude at slow speed toward her face as raindrops land on her hood.\n\n"
          "overall_soundscape: Steady rain patters on the pavement and on her hood while distant city traffic hums. Her "
          "footsteps splash through the puddles and stop.\n\n"
          "non_diegetic_music: N/A")
FRAMES = "max(5, round(a * 24)) + (5 - (max(5, round(a * 24)) % 17)) % 17"
F = lambda k: FILES[k][0]

g = Graph(FILES)
N = g.node
# left: the two pictures
start = N("LoadImage", (-700, 0), (520, 560), ["example.png", "image"], title="Start frame (only with Use the start frame)")
end = N("LoadImage", (-700, 620), (520, 560), ["example.png", "image"], title="End frame (only with Use an end frame)")
# 1 · settings
x = 0
prompt = N("PrimitiveStringMultiline", (x, 0), (420, 240), [PROMPT], title="Prompt (detailed, MiniMax's format, English)")
use_s = N("PrimitiveBoolean", (x, 290), (420, 80), [False], title="Use the start frame (off = text to video)")
use_e = N("PrimitiveBoolean", (x, 420), (420, 80), [False], title="Use an end frame")
sec = N("PrimitiveFloat", (x, 550), (420, 80), [5.0], title="Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)")
mp = N("PrimitiveFloat", (x, 680), (420, 80), [0.4], title="Megapixels = the size you get (0.4 = 864x480, 0.9 = 1280x736)")
res = N("ResolutionSelector", (x, 810), (420, 130), ["16:9 (Widescreen)", 0.4, 32],
        title="Aspect ratio + megapixels → size (x32)", megapixels=(mp, 0))
steps = N("PrimitiveInt", (x, 990), (420, 80), [2, "fixed"], title="Steps (2 = the 2-step 1.5 adapter; 4 needs the 4-step file)")
sparse = N("PrimitiveBoolean", (x, 1120), (420, 80), [False], title="Sparse attention (Sol, a few s faster, can lose detail)")
seed = N("PrimitiveInt", (x, 1250), (420, 80), [42, "fixed"], title="Seed (new number = new video)")
up = N("PrimitiveBoolean", (x, 1380), (420, 80), [False], title="Upscale with RelayVSR 2x (Megapixels stays the size you get)")
# 2 · models
x = 500
unet = N("UNETLoader", (x, 0), (420, 110), [F("unet"), "default"], title="H3 FL2VA model, int8 (21 GB)", models=["unet"])
adapter = N("Load LakonLab Adapter", (x, 160), (420, 110), [F("adapter"), 1.0], title="pi-H3 1.5 DWD adapter (2.2 GB)",
            models=["adapter"], model=(unet, 0))
clip = N("CLIPLoader", (x, 320), (420, 130), [F("te"), "minimax", "default"], title="H3 text encoder (Qwen3-VL 32B NVFP4)", models=["te"])
vvae = N("VAELoader", (x, 500), (420, 80), [F("vvae")], title="H3 video VAE (encodes the start / end frame)", models=["vvae"])
avae = N("VAELoader", (x, 630), (420, 80), [F("avae")], title="H3 audio VAE", models=["avae"])
shift = N("MiniMaxH3SigmaShift", (x, 760), (420, 100), [12.0, 3.0], title="Shift video 12 / audio 3", model=(adapter, 0))
sol = N("BlockSparseAttention", (x, 910), (420, 260), ["sol-attn", 1.0, 0.0, 1.0, "0, 1", 12288, 0, "exact_kv_and_rows", False],
        title="Sol sparse attention (only with the switch on)", model=(shift, 0))
msw = N("ComfySwitchNode", (x, 1220), (420, 100), [False], title="Dense or sparse attention", on_false=(shift, 0), on_true=(sol, 0),
        switch=(sparse, 0))
# 3 · frames, size, length
x = 1000
sc = N("ImageScaleToTotalPixels", (x, 0), (420, 130), ["lanczos", 0.4, 32], title="Start frame → megapixels, shape kept (x32)",
       image=(start, 0), megapixels=(mp, 0))
gs = N("GetImageSize", (x, 180), (420, 90), None, title="Its size", image=(sc, 0))
wsw = N("ComfySwitchNode", (x, 320), (420, 100), [False], title="Width: start frame or aspect ratio", on_false=(res, 0), on_true=(gs, 0),
        switch=(use_s, 0))
hsw = N("ComfySwitchNode", (x, 470), (420, 100), [False], title="Height: start frame or aspect ratio", on_false=(res, 1), on_true=(gs, 1),
        switch=(use_s, 0))
DRAFT = "ceil(a / 64) * 32 if b else a"
dw = N("ComfyMathExpression", (x + 460, 0), (420, 140), [DRAFT], title="Width H3 makes (RelayVSR: half, rounded up to x32)",
       values__a=(wsw, 0), values__b=(up, 0))
dh = N("ComfyMathExpression", (x + 460, 190), (420, 140), [DRAFT], title="Height H3 makes (RelayVSR: half, rounded up to x32)",
       values__a=(hsw, 0), values__b=(up, 0))
scd = N("ImageScale", (x + 460, 380), (420, 150), ["lanczos", 864, 480, "center"],
        title="Start frame → the size H3 makes (centre crop, no stretching)", image=(sc, 0), width=(dw, 1), height=(dh, 1))
first = N("ComfySwitchNode", (x, 620), (420, 100), [False], title="Start frame on/off", on_true=(scd, 0), switch=(use_s, 0))
endsc = N("ImageScale", (x, 770), (420, 150), ["lanczos", 864, 480, "center"], title="End frame → the size H3 makes",
          image=(end, 0), width=(dw, 1), height=(dh, 1))
last = N("ComfySwitchNode", (x, 970), (420, 100), [False], title="End frame on/off", on_true=(endsc, 0), switch=(use_e, 0))
frames = N("ComfyMathExpression", (x, 1120), (420, 140), [FRAMES], title="Seconds → frames (24 fps, 17k + 5)", values__a=(sec, 0))
# 4 · sample + decode
x = 1500
i2v = N("MiniMaxH3ImageToVideo", (x, 0), (420, 260), ["", 864, 480, 124], title="Prompt + frames → conditioning + empty video",
        clip=(clip, 0), vae=(vvae, 0), first_frame=(first, 0), last_frame=(last, 0), prompt=(prompt, 0),
        width=(dw, 1), height=(dh, 1), length=(frames, 1))
noise = N("RandomNoise", (x, 310), (420, 100), [42, "fixed"], title="Noise", noise_seed=(seed, 0))
ks = N("KSamplerSelect", (x, 460), (420, 80), ["euler"], title="Sampler euler")
sch = N("pi-Flow Scheduler", (x, 590), (420, 160), [2, 0.0, 1.0, 0.5], title="pi-Flow schedule (1.5: max_raw_t 1.0, final step 0.5)",
        model=(msw, 0), steps=(steps, 0))
gd = N("BasicGuider", (x, 800), (420, 80), None, title="Guider (CFG 1, no negative)", model=(msw, 0), conditioning=(i2v, 0))
sca = N("SamplerCustomAdvanced", (x, 930), (420, 120), None, title="Sample", noise=(noise, 0), guider=(gd, 0), sampler=(ks, 0),
        sigmas=(sch, 0), latent_image=(i2v, 1))
x = 2000
dwd = N("DWD Decode", (x, 0), (420, 80), None, title="DWD: pixels straight from the model (no VAE decode)", samples=(sca, 0))
adec = N("VAEDecodeAudio", (x, 130), (420, 100), None, title="Latent → sound", samples=(sca, 0), vae=(avae, 0))
# 5 · Upscale with RelayVSR 2x (behind a lazy switch: only loads and runs when the switch is on)
x = 2500
vsr = N("UNETLoader", (x, 0), (420, 110), [F("vsr"), "default"], title="RelayVSR 2x model (int8)", models=["vsr"])
vsrvae = N("VAELoader", (x, 160), (420, 80), [F("vsrvae")], title="RelayVSR 2x decoder", models=["vsrvae"])
rc = N("RelayVSRConditioning", (x, 290), (420, 90), None, title="Frames → VSR conditioning", model=(vsr, 0), images=(dwd, 0))
k = N("KSampler", (x, 430), (420, 280), [0, "fixed", 1, 1.0, "euler", "simple", 1.0], title="VSR sampler (1 step, CFG 1)",
      model=(vsr, 0), positive=(rc, 0), negative=(rc, 0), latent_image=(rc, 1))
vd = N("VSRDecode", (x, 760), (420, 100), [1.0], title="VSR decode (detail 1 = full)", vae=(vsrvae, 0), samples=(k, 0), images=(dwd, 0))
fit = N("ImageScale", (x, 910), (420, 150), ["lanczos", 1280, 736, "center"],
        title="2x frames → your Megapixels size (centre crop, at most 32 px)", image=(vd, 0), width=(wsw, 0), height=(hsw, 0))
pick = N("ComfySwitchNode", (x, 1110), (420, 100), [False], title="Frames that get saved: H3's, or RelayVSR 2x",
         on_false=(dwd, 0), on_true=(fit, 0), switch=(up, 0))
cv = N("CreateVideo", (2000, 280), (420, 160), [24, "auto", "sRGB", "auto", "none"], title="Frames + sound → video (24 fps)",
       images=(pick, 0), audio=(adec, 0))
save = N("SaveVideo", (720, 0), (700, 640), ["pi-H3-1.5/video", "auto", "auto", "auto"], title="Result (saved to output/pi-H3-1.5)", video=(cv, 0))

HOWTO = f"""## How to use · v{VER}

**What it does:** MiniMax H3 video with sound in **2 or 4 steps** with Lakonik's **pi-H3 1.5** DWD adapter: text to video, or from a start frame, an end frame or both. The adapter predicts the video frames directly at the last step, so there is no VAE decode. pi-H3 1.5 (2 Dec 2026) is the update of the adapters in my pi-H3 workflow: Lakonik says it stays closer to the start frame and flickers less, but needs **detailed prompts**.

**Needs the ComfyUI-piFlow node pack** (Lakonik): install it with the ComfyUI Manager or `git clone https://github.com/Lakonik/ComfyUI-piFlow` into `custom_nodes`, then restart ComfyUI. No newer version is needed for 1.5.

**One node.** Every setting is on the big **pi-H3 1.5 DWD** node. The pictures go in on the left, the video comes out on the right.

1. **Prompt**: write it in MiniMax's own format (the default shows it): `integrated_multimodal_description: [Shot 1] ...` (style, shot, who, what happens, how the camera moves), then `overall_soundscape: ...` and `non_diegetic_music: ...` (or N/A). With a start frame, the first line is `For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.` Guide: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md . Lakonik: short prompts can come out worse than with pi-H3 1.0. English, no negative prompt.
2. **Use the start frame** (off = text to video) and **Use an end frame**: load the pictures on the left first. The video takes the start frame's shape; the end frame is centre-cropped to the same size.
3. **Seconds** (5): H3 runs at 24 fps and wants 17k + 5 frames, so the node rounds up: 5 s = 124 frames, 10 s = 243. Every time below is a 5 s clip.
4. **Aspect ratio** (text to video) + **Megapixels = the size of the video you get** (sides on a 32 px grid): 0.4 = 864x480, 0.9 = 1280x736 at 16:9. With a start frame only Megapixels counts.
5. **Upscale with RelayVSR 2x** (off): on = H3 makes the video at half the width and height and RelayVSR doubles it, so Megapixels is still the size you get. 0.9 = 1280x736 from a 640x384 draft, 3.5 = 2560x1440 from a 1280x736 draft. The half size is rounded up to H3's 32 px grid and the doubled video is centre-cropped back (at most 32 px). Needs the two RelayVSR files.
6. **Steps** (2): must match the adapter file. 2 = the 2-step 1.5 file (fastest). For 4 steps download `pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors`, pick it in **pi-H3 1.5 adapter** and set Steps to 4. pi-H3 1.5 uses the same schedule for 2 and 4 steps.
7. **Sparse attention**: ComfyUI's built-in Sol attention. Saves a few seconds; Lakonik says it visibly degrades pi-H3 videos. Off by default.
8. **Seed**: fixed. Type a new number for another take.
9. **Model files**: H3 FL2VA model, pi-H3 1.5 adapter, text encoder, video and audio VAE, RelayVSR 2x model + decoder. Point them at your own folders if ComfyUI shows them red. The pi-H3 1.0 adapters do not belong here (other schedule): use my pi-H3 workflow for those.
10. **Run**. The video lands in `output/pi-H3-1.5/`.

**My RTX 3060 times** (12 GB, 32 GB RAM, ComfyUI 0.47.0 with --use-ck-attention, 5 s, the same prompt for 1.5 and 1.0, models on a SATA hard disk). Warm = the run straight after a first run with the same settings, so the models, the adapter and the prompt are already loaded.

| Settings | You get | pi-H3 1.5, warm | pi-H3 1.0, warm |
|---|---|---|---|
| 2 steps, 0.4 | 864x480 | {M('p15_2_04_warm')} | {M('p10_2_04_warm')} |
| 4 steps, 0.4 | 864x480 | {M('p15_4_04_warm')} | {M('p10_4_04_warm')} |
| 4 steps, 0.9, RelayVSR 2x | 1280x736 | {M('p15_4_09_vsr_warm')} | {M('p10_4_09_vsr_warm')} |
| 4 steps, start frame, 0.9, RelayVSR 2x | 960x960 | {M('p15_4_start09_vsr_warm')} | {M('p10_4_start09_vsr_warm')} |
| 4 steps, 3.5, RelayVSR 2x | 2560x1440 | {M('p15_4_35_vsr_warm')} | |

The 1.5 and 1.0 adapter files have the same tensors (names, shapes, types), so a step costs the same: the rows without RelayVSR show it. With RelayVSR, H3 (20 GB), RelayVSR (4.9 GB) and the text encoder (15 GB) don't fit in 32 GB of RAM together, so on a hard disk those times depend on what is still in RAM, not on 1.5 or 1.0 (the README has every run). From an NVMe SSD pi-H3 v1.1.0 did 2 steps at 864x480 in 57.7 s and 4 steps at 1280x736 with RelayVSR in 68.9 s (5 Dec, one run each, not warm back to back).

**Tips:** ComfyUI checks every loader before it runs, also the RelayVSR ones with the switch off: download the two RelayVSR files or point those loaders at any file you have in that folder. Load only one adapter: with both the 2- and the 4-step loaders in one graph ComfyUI loads both and a 2-step run takes twice as long. Out of memory or very slow: close other apps and keep 32 GB of RAM.

**All modes, references, Full HD and no custom nodes:** my MiniMax H3 Ultimate workflow: https://github.com/Thefrizzy1/The_frizzy1-Workflows/tree/main/workflows/minimax/h3-ultimate-12gb
"""
DL = """## Downloads + requirements

| Folder | File (click = download) | Size |
|---|---|---|
| `diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| `loras/` | [pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |
| `diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) (Upscale; or point the loader at any file) | 5.2 GB |
| `vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) (Upscale; or point the loader at any file) | 0.13 GB |

For 4 steps: [pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors) (2.2 GB, `loras/`).

**Custom nodes:** [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) (Lakonik, Apache-2.0): Load LakonLab Adapter, pi-Flow Scheduler, DWD Decode. Everything else is core ComfyUI 0.47.

**Licence:** MiniMax H3 Community License (H3 and the pi-H3 adapters); it does not cover use in the EU, the UK, South Korea or the USA. RelayVSR: Apache-2.0. Workflow: MIT, by the_frizzy1.
"""
howto = N("MarkdownNote", (-1500, 0), (700, 1300), [HOWTO], title=f"How to use · v{VER}")
dl = N("MarkdownNote", (-1500, 1360), (700, 700), [DL], title="Downloads + requirements")
# custom pack nodes: not core
for n in g.nodes:
    if n["type"] in ("pi-Flow Scheduler", "Load LakonLab Adapter", "DWD Decode"):
        n["properties"].pop("cnr_id", None); n["properties"].pop("ver", None)
        n["properties"]["aux_id"] = "Lakonik/ComfyUI-piFlow"
for gr, (t, ids, col, wd) in enumerate([
        ("1 · Settings (shown on the node outside)", [prompt, up], "#3f789e", 460),
        ("2 · Models + the pi-H3 adapter", [unet, msw], "#335", 460),
        ("3 · Frames, size (Megapixels = the size you get) and length", [sc, frames], "#3f5159", 920),
        ("4 · 2 or 4 steps (pi-H3 1.5) + DWD decode", [i2v, cv], "#a1309b", 960),
        ("5 · Upscale with RelayVSR 2x (only loads and runs when switched on)", [vsr, pick], "#8AA", 460)]):
    x0 = min(n["pos"][0] for n in ids) - 20
    g.group(t, [x0, -60, wd, 1560], col)
w = g.dump(None)
w["links"] = g.links
outside = {start["id"], end["id"], save["id"], howto["id"], dl["id"]}
main_ids = [n["id"] for n in g.nodes if n["id"] not in outside]
S = [(prompt["id"], 0, "value", "prompt", "Prompt (detailed, MiniMax's format, English)"),
     (use_s["id"], 0, "value", "use_start", "Use the start frame (off = text to video)"),
     (use_e["id"], 0, "value", "use_end", "Use an end frame"),
     (sec["id"], 0, "value", "seconds", "Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)"),
     (res["id"], 0, "aspect_ratio", "aspect", "Aspect ratio (text to video; a start frame keeps its shape)"),
     (mp["id"], 0, "value", "megapixels", "Megapixels = the size you get (0.4 = 864x480, 0.9 = 1280x736; x32)"),
     (up["id"], 0, "value", "upscale", "Upscale with RelayVSR 2x (Megapixels stays the size you get)"),
     (steps["id"], 0, "value", "steps", "Steps (2 or 4, must match the 1.5 adapter file)"),
     (sparse["id"], 0, "value", "sparse", "Sparse attention (Sol, a few s faster)"),
     (seed["id"], 0, "value", "seed", "Seed (new number = new video)"),
     (unet["id"], 0, "unet_name", "model", "H3 FL2VA model"),
     (adapter["id"], 0, "adapter_name", "adapter", "pi-H3 1.5 adapter (2-step or 4-step file)"),
     (clip["id"], 0, "clip_name", "text_encoder", "Text encoder"),
     (vvae["id"], 0, "vae_name", "video_vae", "Video VAE"),
     (avae["id"], 0, "vae_name", "audio_vae", "Audio VAE"),
     (vsr["id"], 0, "unet_name", "vsr_model", "RelayVSR 2x model (Upscale)"),
     (vsrvae["id"], 0, "vae_name", "vsr_vae", "RelayVSR 2x decoder (Upscale)")]
hosts = [dict(key="main", title="pi-H3 1.5 DWD (2 or 4 steps)", ids=main_ids, settings=S,
              names={(start["id"], 0): ("start_frame", "Start frame"), (end["id"], 0): ("end_frame", "End frame"),
                     (cv["id"], 0): ("video", "Video with sound")})]
layout = {start["id"]: [-700, 0, 520, 560], end["id"]: [-700, 620, 520, 560], "main": [0, 0, 620, 1000],
          save["id"]: [700, 0, 700, 640], howto["id"]: [-1500, 0, 700, 1300], dl["id"]: [-1500, 1360, 700, 700]}
out, hid = wrap(w, hosts, layout, {"inputs": [(start["id"], "image"), (end["id"], "image")] + [("main", s[3]) for s in S[:10]],
                                   "outputs": [save["id"]]}, "pi-h3-1.5-dwd-12gb-v1")
dst = os.path.join(UP, f"The_frizzy1_pi-h3-1.5-dwd-12gb_v{VER}.json")
json.dump(out, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), hid)
