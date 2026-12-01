"""Builds Pika H3 Flex R2V (references to video) v2.1.0: one or two reference pictures + a prompt -> video with sound.
Recipe from ComfyUI's built-in template `video_pika_h3_flex_ref2va`: MiniMax H3 Ref2VA int8 + Pika Flex Ref2VA LoRA,
Pika's 6-step sigma list, lcm, CFG 1, reference size 'match'.
Turbo switch: the community Pika Flex Turbo ref2va lite LoRA (4 steps, simple, shift 12 / 3 as its card says for Ref2VA).
On the RTX 3060 (0.4 MP, 5 s, models loaded): 126 s with 6 steps, 91 s with Turbo.
  python make_r2v.py      (run in this folder; writes ../The_frizzy1_pika-h3-flex-r2v-12gb_v2.1.0.json)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import lib
lib.CORE_VER = "0.47.0"
from lib import Graph
from onenode import wrap

VER = "2.1.0"
C = "https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/"
FILES = {
    "unet": ("minimax_h3_ref2va_pruned_int8_convrot.safetensors", C + "diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors", "diffusion_models"),
    "te": ("qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", C + "text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "text_encoders"),
    "vvae": ("minimax_h3_video_vae_int8_convrot.safetensors", C + "vae/minimax_h3_video_vae_int8_convrot.safetensors", "vae"),
    "avae": ("minimax_h3_audio_vae_fp32.safetensors", C + "vae/minimax_h3_audio_vae_fp32.safetensors", "vae"),
    "flex": ("pika_h3_flex_ref2va_v1_bf16.safetensors", C + "loras/pika_h3_flex_ref2va_v1_bf16.safetensors", "loras"),
    "turbo": ("pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors",
              "https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors", "loras"),
}
PROMPT = open(os.path.join(HERE, "r2v_default_prompt.txt"), encoding="utf-8").read()   # the template's own prompt for its two pictures
FRAMES = "max(5, round(a * 24)) + (5 - (max(5, round(a * 24)) % 17)) % 17"
SIGMAS = "1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0"
F = lambda k: FILES[k][0]

g = Graph(FILES)
N = g.node
pic1 = N("LoadImage", (-700, 0), (520, 560), ["ref_pilot_profile.png", "image"], title="Picture 1 (reference)")
pic2 = N("LoadImage", (-700, 620), (520, 560), ["ref_subject_station.png", "image"], title="Picture 2 (only with Use Picture 2)")
x = 0
prompt = N("PrimitiveStringMultiline", (x, 0), (420, 300), [PROMPT], title="Prompt (name the pictures as <Picture 1>, <Picture 2>)")
use2 = N("PrimitiveBoolean", (x, 350), (420, 80), [True], title="Use Picture 2")
sec = N("PrimitiveFloat", (x, 480), (420, 80), [5.0], title="Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)")
mp = N("PrimitiveFloat", (x, 610), (420, 80), [0.4], title="Megapixels (0.4 = 864x480)")
res = N("ResolutionSelector", (x, 740), (420, 130), ["16:9 (Widescreen)", 0.4, 32], title="Aspect ratio + megapixels → size (x32)",
        megapixels=(mp, 0))
turbo = N("PrimitiveBoolean", (x, 920), (420, 80), [False], title="Turbo (4 steps instead of 6, faster)")
seed = N("PrimitiveInt", (x, 1050), (420, 80), [24112026, "fixed"], title="Seed (new number = new video)")
x = 500
unet = N("UNETLoader", (x, 0), (420, 110), [F("unet"), "default"], title="H3 Ref2VA model, int8 (21 GB)", models=["unet"])
clip = N("CLIPLoader", (x, 160), (420, 130), [F("te"), "minimax", "default"], title="H3 text encoder (Qwen3-VL 32B NVFP4)", models=["te"])
vvae = N("VAELoader", (x, 340), (420, 80), [F("vvae")], title="H3 video VAE", models=["vvae"])
avae = N("VAELoader", (x, 470), (420, 80), [F("avae")], title="H3 audio VAE", models=["avae"])
flex = N("LoraLoaderModelOnly", (x, 600), (420, 110), [F("flex"), 1.0], title="Pika Flex Ref2VA LoRA (official, 6 steps)",
         models=["flex"], model=(unet, 0))
tl = N("LoraLoaderModelOnly", (x, 760), (420, 110), [F("turbo"), 1.0], title="Pika Flex Turbo ref2va lite LoRA (4 steps)",
       models=["turbo"], model=(unet, 0))
tshift = N("MiniMaxH3SigmaShift", (x, 920), (420, 100), [12.0, 3.0], title="Turbo shift (video 12, audio 3)", model=(tl, 0))
msw = N("ComfySwitchNode", (x, 1070), (420, 100), [False], title="Model: Turbo or official", on_false=(flex, 0), on_true=(tshift, 0),
        switch=(turbo, 0))
x = 1000
p2 = N("ComfySwitchNode", (x, 0), (420, 100), [False], title="Picture 2 on/off", on_true=(pic2, 0), switch=(use2, 0))
frames = N("ComfyMathExpression", (x, 150), (420, 140), [FRAMES], title="Seconds → frames (24 fps, 17k + 5)", values__a=(sec, 0))
r2v = N("MiniMaxH3ReferenceToVideo", (x, 340), (420, 300), ["", 864, 480, 124, "match"], title="Prompt + pictures → conditioning + empty video",
        clip=(clip, 0), prompt=(prompt, 0), width=(res, 0), height=(res, 1), length=(frames, 1), vae=(vvae, 0), audio_vae=(avae, 0),
        ref_images__ref_image_0=(pic1, 0), ref_images__ref_image_1=(p2, 0))
x = 1500
noise = N("RandomNoise", (x, 0), (420, 100), [24112026, "fixed"], title="Noise", noise_seed=(seed, 0))
ks = N("KSamplerSelect", (x, 150), (420, 80), ["lcm"], title="Sampler lcm (fresh noise each step)")
man = N("ManualSigmas", (x, 280), (420, 100), [SIGMAS], title="Pika 6-step schedule (official)")
bs = N("BasicScheduler", (x, 430), (420, 130), ["simple", 4, 1.0], title="Turbo schedule (4 steps, simple)", model=(tshift, 0))
ssw = N("ComfySwitchNode", (x, 610), (420, 100), [False], title="Schedule: Turbo or official", on_false=(man, 0), on_true=(bs, 0),
        switch=(turbo, 0))
gd = N("BasicGuider", (x, 760), (420, 80), None, title="Guider (CFG 1, no negative)", model=(msw, 0), conditioning=(r2v, 0))
sca = N("SamplerCustomAdvanced", (x, 890), (420, 120), None, title="Sample", noise=(noise, 0), guider=(gd, 0), sampler=(ks, 0),
        sigmas=(ssw, 0), latent_image=(r2v, 1))
x = 2000
vd = N("VAEDecode", (x, 0), (420, 80), None, title="Latent → frames", samples=(sca, 0), vae=(vvae, 0))
ad = N("VAEDecodeAudio", (x, 130), (420, 100), None, title="Latent → sound", samples=(sca, 0), vae=(avae, 0))
cv = N("CreateVideo", (x, 280), (420, 160), [24, "auto", "sRGB", "auto", "none"], title="Frames + sound → video (24 fps)",
       images=(vd, 0), audio=(ad, 0))
save = N("SaveVideo", (720, 0), (700, 640), ["Pika-H3-Flex/r2v", "auto", "auto", "auto"], title="Result (saved to output/Pika-H3-Flex)",
         video=(cv, 0))
HOWTO = f"""## How to use · v{VER}

**What it does:** one or two reference pictures + a prompt → a video with sound using Pika H3 Flex on MiniMax H3 Ref2VA, on the 12 GB files. The pictures say who or what is in the video (a character, a place, a product); the prompt says what happens. Core ComfyUI nodes only.

**One node.** Every setting is on the big **Pika H3 Flex (references to video)** node. The pictures go in on the left, the video comes out on the right.

1. **Picture 1** and **Picture 2** (left): the defaults are the two pictures of ComfyUI's own Pika ref2va template, [ref_pilot_profile.png](https://raw.githubusercontent.com/Comfy-Org/workflow_templates/refs/heads/main/input/ref_pilot_profile.png) and [ref_subject_station.png](https://raw.githubusercontent.com/Comfy-Org/workflow_templates/refs/heads/main/input/ref_subject_station.png); the default prompt is the template's prompt for them. Save both into `ComfyUI/input/` (or open that template once) for the first Run, or load your own.
2. **Use Picture 2**: on by default. Off = one reference; Picture 2 must still point to a file that exists.
3. On the node:
   - **Prompt**: name the pictures as `<Picture 1>` and `<Picture 2>`. Pika's format works best: `subject_definitions:` (who is in which picture, what must stay), then `summary:` (what happens, the camera), then `overall_soundscape:`.
   - **Seconds** (5): H3 runs at 24 fps on a 17k + 5 frame grid, so the node rounds up: 5 s = 124 frames, 10 s = 243.
   - **Aspect ratio** + **Megapixels** (0.4): the video size, sides on a 32 px grid (0.4 = 864x480 at 16:9).
   - **Turbo**: off = Pika's official 6 steps; on = the community Turbo ref2va lite LoRA at 4 steps (about 28 % faster on the RTX 3060, nearly the same shot).
   - **Seed**: fixed. Type a new number for another take.
4. Press **Run**. The video lands in `output/Pika-H3-Flex/`.

**Tested on:** RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.47.0: 126 s (6 steps) and 91 s (Turbo) for a 5 s 864x480 clip with two references, models loaded.
"""
DL = """## Downloads + requirements

| Folder | File (click = download) | Size |
|---|---|---|
| `diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |
| `loras/` | [pika_h3_flex_ref2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors) | 2.0 GB |
| `loras/` | [pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors) | 0.31 GB |

The Turbo LoRA is needed even with Turbo off: ComfyUI checks every loader before it runs. No custom nodes (core ComfyUI 0.47).

**Licence:** MiniMax H3 Community License (H3 and the Pika LoRAs); it does not cover use in the EU, the UK, South Korea or the USA. Workflow: MIT, by the_frizzy1.
"""
howto = N("MarkdownNote", (-1500, 0), (700, 1000), [HOWTO], title=f"How to use · v{VER}")
dl = N("MarkdownNote", (-1500, 1060), (700, 620), [DL], title="Downloads + requirements")
g.group("1 · Settings (shown on the node outside)", [-20, -60, 460, 1220], "#3f789e")
g.group("2 · Models + LoRAs", [480, -60, 460, 1260], "#335")
g.group("3 · Pictures, frames + prompt", [980, -60, 460, 720], "#a1309b")
g.group("4 · Sampling (6 Pika steps, or 4 with Turbo)", [1480, -60, 460, 1100], "#b06634")
g.group("5 · Decode", [1980, -60, 460, 520], "#b58b2a")
w = g.dump(None)
outside = {pic1["id"], pic2["id"], save["id"], howto["id"], dl["id"]}
ids = [n["id"] for n in g.nodes if n["id"] not in outside]
S = [(prompt["id"], 0, "value", "prompt", "Prompt (name the pictures as <Picture 1>, <Picture 2>)"),
     (use2["id"], 0, "value", "use_picture_2", "Use Picture 2"),
     (sec["id"], 0, "value", "seconds", "Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)"),
     (res["id"], 0, "aspect_ratio", "aspect", "Aspect ratio"),
     (mp["id"], 0, "value", "megapixels", "Megapixels (0.4 = 864x480; x32)"),
     (turbo["id"], 0, "value", "turbo", "Turbo (4 steps instead of 6, faster)"),
     (seed["id"], 0, "value", "seed", "Seed (new number = new video)"),
     (unet["id"], 0, "unet_name", "model", "H3 Ref2VA model"),
     (clip["id"], 0, "clip_name", "text_encoder", "Text encoder"),
     (vvae["id"], 0, "vae_name", "video_vae", "Video VAE"),
     (avae["id"], 0, "vae_name", "audio_vae", "Audio VAE"),
     (flex["id"], 0, "lora_name", "pika_lora", "Pika Flex Ref2VA LoRA"),
     (tl["id"], 0, "lora_name", "turbo_lora", "Pika Flex Turbo ref2va LoRA (checked even with Turbo off)")]
hosts = [dict(key="main", title="Pika H3 Flex (references to video)", ids=ids, settings=S,
              names={(pic1["id"], 0): ("picture_1", "Picture 1"), (pic2["id"], 0): ("picture_2", "Picture 2"),
                     (cv["id"], 0): ("video", "Video with sound")})]
layout = {pic1["id"]: [-700, 0, 520, 560], pic2["id"]: [-700, 620, 520, 560], "main": [0, 0, 620, 820],
          save["id"]: [700, 0, 700, 640], howto["id"]: [-1500, 0, 700, 1000], dl["id"]: [-1500, 1060, 700, 620]}
out, hid = wrap(w, hosts, layout, {"inputs": [(pic1["id"], "image"), (pic2["id"], "image")] + [("main", s[3]) for s in S[:7]],
                                   "outputs": [save["id"]]}, "pika-h3-flex-r2v-v2.1")
dst = os.path.join(UP, f"The_frizzy1_pika-h3-flex-r2v-12gb_v{VER}.json")
json.dump(out, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), hid)
