"""Builds pi-H3 2-step · 12 GB v1.0.0: MiniMax H3 FL2VA + the pi-H3 DWD adapter (Lakonik), text / first frame / last frame
to video with sound in 2 steps, the video predicted directly by the DWD head (no VAE decode). One node with every setting;
an optional RelayVSR 2x node (bypassed). Needs the ComfyUI-piFlow node pack.
Recipe from ComfyUI-piFlow's pi-H3-DWD workflow: euler, pi-Flow Scheduler (min_raw_t 0, max_raw_t 0.93 for 2 steps /
0.96 for 4, final_step_size_scale 0.6), MiniMaxH3SigmaShift 12 / 3, BasicGuider (CFG 1).
Only ONE adapter loader: with both the 2- and 4-step loaders in one graph the 2-step run took 95 s instead of 47 s (RTX 3060).
  python make_v1.py        (run in this folder; writes ../The_frizzy1_pi-h3-12gb_v1.0.0.json)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
import lib
lib.CORE_VER = "0.47.0"
from lib import Graph
from onenode import wrap

VER = "1.0.0"
C = "https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/"
FILES = {
    "unet": ("minimax_h3_fl2va_pruned_int8_convrot.safetensors", C + "diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors", "diffusion_models"),
    "adapter": ("pi_h3_2step_dwd_adapter_int8_convrot.safetensors", "https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_2step_dwd_adapter_int8_convrot.safetensors", "loras"),
    "te": ("qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", C + "text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "text_encoders"),
    "vvae": ("minimax_h3_video_vae_int8_convrot.safetensors", C + "vae/minimax_h3_video_vae_int8_convrot.safetensors", "vae"),
    "avae": ("minimax_h3_audio_vae_fp32.safetensors", C + "vae/minimax_h3_audio_vae_fp32.safetensors", "vae"),
    "vsr": ("relayvsr_x2_lightx2v_int8_convrot.safetensors", "https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors", "diffusion_models"),
    "vsrvae": ("relayvsr_flash_vae_x2_fp32.safetensors", "https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors", "vae"),
}
PROMPT = ("A woman in a yellow raincoat walks along a rainy city street at night, neon reflections on the wet pavement, "
          "the camera tracks beside her. She stops, looks up at the sky and smiles. "
          "Audio: steady rain, distant traffic, her footsteps splashing.")
FRAMES = "max(5, round(a * 24)) + (5 - (max(5, round(a * 24)) % 17)) % 17"
F = lambda k: FILES[k][0]

g = Graph(FILES)
N = g.node
# left: the two pictures
start = N("LoadImage", (-700, 0), (520, 560), ["example.png", "image"], title="Start frame (only with Use the start frame)")
end = N("LoadImage", (-700, 620), (520, 560), ["example.png", "image"], title="End frame (only with Use an end frame)")
# 1 · settings
x = 0
prompt = N("PrimitiveStringMultiline", (x, 0), (420, 240), [PROMPT], title="Prompt (what happens + sound, English)")
use_s = N("PrimitiveBoolean", (x, 290), (420, 80), [False], title="Use the start frame (off = text to video)")
use_e = N("PrimitiveBoolean", (x, 420), (420, 80), [False], title="Use an end frame")
sec = N("PrimitiveFloat", (x, 550), (420, 80), [5.0], title="Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)")
mp = N("PrimitiveFloat", (x, 680), (420, 80), [0.4], title="Megapixels (0.4 = 864x480, 0.9 = 1280x736)")
res = N("ResolutionSelector", (x, 810), (420, 130), ["16:9 (Widescreen)", 0.4, 32],
        title="Aspect ratio + megapixels → size (x32)", megapixels=(mp, 0))
steps = N("PrimitiveInt", (x, 990), (420, 80), [2, "fixed"], title="Steps (2 = the 2-step adapter; 4 needs the 4-step file)")
sparse = N("PrimitiveBoolean", (x, 1120), (420, 80), [False], title="Sparse attention (Sol, a few s faster, can lose detail)")
seed = N("PrimitiveInt", (x, 1250), (420, 80), [42, "fixed"], title="Seed (new number = new video)")
# 2 · models
x = 500
unet = N("UNETLoader", (x, 0), (420, 110), [F("unet"), "default"], title="H3 FL2VA model, int8 (21 GB)", models=["unet"])
adapter = N("Load LakonLab Adapter", (x, 160), (420, 110), [F("adapter"), 1.0], title="pi-H3 DWD adapter (2.2 GB)",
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
first = N("ComfySwitchNode", (x, 620), (420, 100), [False], title="Start frame on/off", on_true=(sc, 0), switch=(use_s, 0))
endsc = N("ImageScale", (x, 770), (420, 150), ["lanczos", 864, 480, "center"], title="End frame → the video size",
          image=(end, 0), width=(wsw, 0), height=(hsw, 0))
last = N("ComfySwitchNode", (x, 970), (420, 100), [False], title="End frame on/off", on_true=(endsc, 0), switch=(use_e, 0))
frames = N("ComfyMathExpression", (x, 1120), (420, 140), [FRAMES], title="Seconds → frames (24 fps, 17k + 5)", values__a=(sec, 0))
mrt = N("ComfyMathExpression", (x, 1310), (420, 140), ["0.96 if a > 2 else 0.93"], title="max_raw_t (2 steps 0.93, 4 steps 0.96)",
        values__a=(steps, 0))
# 4 · sample + decode
x = 1500
i2v = N("MiniMaxH3ImageToVideo", (x, 0), (420, 260), ["", 864, 480, 124], title="Prompt + frames → conditioning + empty video",
        clip=(clip, 0), vae=(vvae, 0), first_frame=(first, 0), last_frame=(last, 0), prompt=(prompt, 0),
        width=(wsw, 0), height=(hsw, 0), length=(frames, 1))
noise = N("RandomNoise", (x, 310), (420, 100), [42, "fixed"], title="Noise", noise_seed=(seed, 0))
ks = N("KSamplerSelect", (x, 460), (420, 80), ["euler"], title="Sampler euler")
sch = N("pi-Flow Scheduler", (x, 590), (420, 160), [2, 0.0, 0.93, 0.6], title="pi-Flow schedule (the adapter's recipe)",
        model=(msw, 0), steps=(steps, 0), max_raw_t=(mrt, 0))
gd = N("BasicGuider", (x, 800), (420, 80), None, title="Guider (CFG 1, no negative)", model=(msw, 0), conditioning=(i2v, 0))
sca = N("SamplerCustomAdvanced", (x, 930), (420, 120), None, title="Sample", noise=(noise, 0), guider=(gd, 0), sampler=(ks, 0),
        sigmas=(sch, 0), latent_image=(i2v, 1))
x = 2000
dwd = N("DWD Decode", (x, 0), (420, 80), None, title="DWD: pixels straight from the model (no VAE decode)", samples=(sca, 0))
adec = N("VAEDecodeAudio", (x, 130), (420, 100), None, title="Latent → sound", samples=(sca, 0), vae=(avae, 0))
cv = N("CreateVideo", (x, 280), (420, 160), [24, "auto", "sRGB", "auto", "none"], title="Frames + sound → video (24 fps)",
       images=(dwd, 0), audio=(adec, 0))
save = N("SaveVideo", (720, 0), (700, 640), ["pi-H3/video", "auto", "auto", "auto"], title="Result (saved to output/pi-H3)", video=(cv, 0))
# 5 · optional RelayVSR 2x (its own bypassed node outside)
x = 2600
vsr = N("UNETLoader", (x, 0), (420, 110), [F("vsr"), "default"], title="RelayVSR 2x model (int8)", models=["vsr"])
vsrvae = N("VAELoader", (x, 160), (420, 80), [F("vsrvae")], title="RelayVSR 2x decoder", models=["vsrvae"])
rc = N("RelayVSRConditioning", (x, 290), (420, 90), None, title="Frames → VSR conditioning", model=(vsr, 0), images=(dwd, 0))
k = N("KSampler", (x, 430), (420, 280), [0, "fixed", 1, 1.0, "euler", "simple", 1.0], title="VSR sampler (1 step, CFG 1)",
      model=(vsr, 0), positive=(rc, 0), negative=(rc, 0), latent_image=(rc, 1))
vd = N("VSRDecode", (x, 760), (420, 100), [1.0], title="VSR decode (detail 1 = full)", vae=(vsrvae, 0), samples=(k, 0), images=(dwd, 0))
cv2 = N("CreateVideo", (x, 910), (420, 160), [24, "auto", "sRGB", "auto", "none"], title="2x frames + sound → video",
        images=(vd, 0), audio=(adec, 0))
save2 = N("SaveVideo", (x, 1120), (420, 400), ["pi-H3/video-2x", "auto", "auto", "auto"], title="2x result", video=(cv2, 0))

HOWTO = f"""## How to use · v{VER}

**What it does:** MiniMax H3 video with sound in **2 steps** with Lakonik's pi-H3 DWD adapter: text to video, or from a start frame, an end frame or both. The adapter predicts the video frames directly at the last step, so there is no VAE decode. On an RTX 3060: a 5 s 864x480 clip in about 45 s, 1280x736 in about 2 min.

**Needs the ComfyUI-piFlow node pack** (Lakonik): install it with the ComfyUI Manager or `git clone https://github.com/Lakonik/ComfyUI-piFlow` into `custom_nodes`, then restart ComfyUI.

**One node.** Every setting is on the big **pi-H3 (2 steps)** node. The pictures go in on the left, the video comes out on the right.

1. **Prompt**: what happens, how the camera moves, and the sound. English, no negative prompt.
2. **Use the start frame** (off = text to video) and **Use an end frame**: load the pictures on the left first. The start frame keeps its shape; the end frame is fitted to the same size.
3. **Seconds** (5): H3 runs at 24 fps and wants 17k + 5 frames, so the node rounds up: 5 s = 124 frames, 10 s = 243.
4. **Aspect ratio** + **Megapixels** (0.4): the size for text to video, sides on a 32 px grid (0.4 = 864x480, 0.9 = 1280x736 at 16:9). With a start frame only Megapixels counts.
5. **Steps** (2): the adapter file decides. For 4 steps download `pi_h3_4step_dwd_adapter_int8_convrot.safetensors`, pick it in **pi-H3 adapter** and set Steps to 4 (slower: 109 to 120 s at 0.4 MP on the 3060).
6. **Sparse attention**: ComfyUI's built-in Sol attention. Saves a few seconds; its authors say it can lose detail. Off by default.
7. **Seed**: fixed. Type a new number for another take.
8. **Run**. The video lands in `output/pi-H3/`.

**2x upscale** (optional): the grey **RelayVSR 2x** node is bypassed. Download its two files, select it, press **Ctrl+B**. It saves a second video at twice the width and height (+25 s at 0.4 MP, +50 s at 1280x736 on the 3060).

Load only one adapter: with both the 2- and the 4-step loaders in one graph, ComfyUI loaded both and a 2-step run took twice as long.
"""
DL = """## Downloads + requirements

| Folder | File (click = download) | Size |
|---|---|---|
| `diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| `loras/` | [pi_h3_2step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_2step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |

Optional: the 4-step adapter [pi_h3_4step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_4step_dwd_adapter_int8_convrot.safetensors) (2.2 GB, `loras/`); for the 2x node [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) (5.2 GB, `diffusion_models/`) and [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) (0.13 GB, `vae/`).

**Custom nodes:** [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) (Lakonik, Apache-2.0): Load LakonLab Adapter, pi-Flow Scheduler, DWD Decode. Everything else is core ComfyUI 0.47.

**Licence:** MiniMax H3 Community License (H3 and the pi-H3 adapters); it does not cover use in the EU, the UK, South Korea or the USA. RelayVSR: Apache-2.0. Workflow: MIT, by the_frizzy1.
"""
howto = N("MarkdownNote", (-1500, 0), (700, 1100), [HOWTO], title=f"How to use · v{VER}")
dl = N("MarkdownNote", (-1500, 1160), (700, 700), [DL], title="Downloads + requirements")
# custom pack nodes: not core
for n in g.nodes:
    if n["type"] in ("pi-Flow Scheduler", "Load LakonLab Adapter", "DWD Decode"):
        n["properties"].pop("cnr_id", None); n["properties"].pop("ver", None)
        n["properties"]["aux_id"] = "Lakonik/ComfyUI-piFlow"
for gr, (t, ids, col) in enumerate([
        ("1 · Settings (shown on the node outside)", [prompt, seed], "#3f789e"),
        ("2 · Models + the pi-H3 adapter", [unet, msw], "#335"),
        ("3 · Frames, size and length", [sc, mrt], "#3f5159"),
        ("4 · 2 steps + DWD decode", [i2v, cv], "#a1309b")]):
    x0 = min(n["pos"][0] for n in ids) - 20
    g.group(t, [x0, -60, 960 if gr == 3 else 460, 1560], col)
w = g.dump(None)
w["links"] = g.links
up_ids = [vsr["id"], vsrvae["id"], rc["id"], k["id"], vd["id"], cv2["id"], save2["id"]]
outside = {start["id"], end["id"], save["id"], howto["id"], dl["id"]}
main_ids = [n["id"] for n in g.nodes if n["id"] not in outside and n["id"] not in up_ids]
S = [(prompt["id"], 0, "value", "prompt", "Prompt (what happens + sound, English)"),
     (use_s["id"], 0, "value", "use_start", "Use the start frame (off = text to video)"),
     (use_e["id"], 0, "value", "use_end", "Use an end frame"),
     (sec["id"], 0, "value", "seconds", "Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)"),
     (res["id"], 0, "aspect_ratio", "aspect", "Aspect ratio (text to video; a start frame keeps its shape)"),
     (mp["id"], 0, "value", "megapixels", "Megapixels (0.4 = 864x480, 0.9 = 1280x736; x32)"),
     (steps["id"], 0, "value", "steps", "Steps (2; 4 needs the 4-step adapter file)"),
     (sparse["id"], 0, "value", "sparse", "Sparse attention (Sol, a few s faster)"),
     (seed["id"], 0, "value", "seed", "Seed (new number = new video)"),
     (unet["id"], 0, "unet_name", "model", "H3 FL2VA model"),
     (adapter["id"], 0, "adapter_name", "adapter", "pi-H3 adapter (2-step or 4-step file)"),
     (clip["id"], 0, "clip_name", "text_encoder", "Text encoder"),
     (vvae["id"], 0, "vae_name", "video_vae", "Video VAE"),
     (avae["id"], 0, "vae_name", "audio_vae", "Audio VAE")]
hosts = [dict(key="main", title="pi-H3 (2 steps)", ids=main_ids, settings=S,
              names={(start["id"], 0): ("start_frame", "Start frame"), (end["id"], 0): ("end_frame", "End frame"),
                     (cv["id"], 0): ("video", "Video with sound"), (dwd["id"], 0): ("frames", "Frames"),
                     (adec["id"], 0): ("audio", "Sound")}),
         dict(key="up", title="2x upscale with RelayVSR (bypassed: select + Ctrl+B to use)", ids=up_ids, mode=4,
              color=("#333", "#444"),
              settings=[(vsr["id"], 0, "unet_name", "vsr_model", "RelayVSR 2x model"),
                        (vsrvae["id"], 0, "vae_name", "vsr_vae", "RelayVSR 2x decoder")],
              names={(dwd["id"], 0): ("frames", "Frames"), (adec["id"], 0): ("audio", "Sound")})]
layout = {start["id"]: [-700, 0, 520, 560], end["id"]: [-700, 620, 520, 560], "main": [0, 0, 620, 900],
          save["id"]: [700, 0, 700, 640], "up": [700, 720, 520, 200], howto["id"]: [-1500, 0, 700, 1100], dl["id"]: [-1500, 1160, 700, 700]}
out, hid = wrap(w, hosts, layout, {"inputs": [(start["id"], "image"), (end["id"], "image")] + [("main", s[3]) for s in S[:9]],
                                   "outputs": [save["id"]]}, "pi-h3-12gb-v1")
dst = os.path.join(UP, f"The_frizzy1_pi-h3-12gb_v{VER}.json")
json.dump(out, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), hid)
