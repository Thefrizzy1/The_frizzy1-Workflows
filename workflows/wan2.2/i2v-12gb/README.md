# The_frizzy1 — Wan 2.2 I2V · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Turn one picture into a 5 s video: the picture is the first frame, the prompt says what moves. Wan 2.2 14B image to video (high-noise + low-noise experts), about 2 min per clip with the 4-step Speed LoRA, core ComfyUI nodes only, Apache-2.0 model.

| | |
|---|---|
| **Model family** | Wan 2.2 I2V A14B (Wan-AI), image to video |
| **Tasks** | I2V · one picture + prompt → 81 frames (5 s at 16 fps), no sound · Speed LoRA on (4 steps) or off (20 steps) |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 (frontend 1.57.6) |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Wan 2.2 I2V A14B: Apache-2.0 with the authors' use restrictions ([Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B), [LICENSE](https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt)) · lightx2v Speed LoRA: Apache-2.0 ([lightx2v/Wan2.2-Lightning](https://huggingface.co/lightx2v/Wan2.2-Lightning)) · Comfy-Org files: Apache-2.0 ([Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2)) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="52%" alt="Cyberpunk portrait: she lifts her head and blinks in the neon rain, 848x480, 5 s">
  <img src="samples/sample-2.webp" width="46%" alt="Autumn mountain forest: mist drifts, the camera moves forward, 784x528, 5 s">
</p>

<sub>Both: Speed LoRA on (4 steps, CFG 1), size 640, 5 s (81 frames), seed 31122026, the default settings with my own prompt. Left: 848x480 from a 16:9 picture, 111 s with no VRAM limit (first run, models loaded from disk). Right: 784x528 from a 3:2 picture, 116 s. The same two prompts inside a 12 GiB VRAM budget gave pixel-identical videos (117 s and 119 s). The .webp previews are scaled down. The source pictures, from the lab's standard inputs:</sub>

<p align="center"><img src="samples/inputs.webp" width="60%" alt="The two source pictures"></p>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI"></p>

## Overview
Built from ComfyUI's built-in template `video_wan2_2_14B_i2v` and restructured: the template's one subgraph is laid out flat in six numbered groups, every input you change is in group 1, and the notes are inside the workflow. Changes from the template:
- **Speed LoRA on by default.** The template ships with its 4-step lightx2v LoRA switch off (20 steps, CFG 3.5). Here it is on: about 2 min instead of about 18 min per clip on the lab card. On the cyborg picture the LoRA take kept the face and colours closer to the picture than the 20-step take (see Known issues). One switch still turns it off.
- **The video keeps the picture's shape** (same area as 640x640) instead of a fixed 640x640 square.
- **Seconds instead of frames:** the length is seconds x 16 rounded to 4n + 1 frames (5 s = 81, the model's length).

The older Wan 2.2 folders here use GGUF or wrapper custom nodes ([Wan 2.2 GGUF Low-VRAM](../gguf-lowvram), [Wan 2.2 AIO Rapid](../aio-rapid)); this one is core nodes only with the Comfy-Org fp8 files.

## Capabilities
- `The_frizzy1_wan-2.2-i2v-12gb_v1.0.0.json`: one picture + an English prompt gives a 16 fps MP4 without sound, 81 frames (5.06 s) by default.
- Two experts as in the authors' design: the high-noise model makes the motion and layout in the first half of the steps, the low-noise model the detail in the second half (template split: step 2 of 4 with the LoRA, step 10 of 20 without).
- The video keeps the picture's shape with the area of Size x Size, sides a multiple of 16: a 16:9 picture gave 848x480, a 3:2 one 784x528, a square one 640x640.
- **Speed LoRA** switch: on = both experts with the lightx2v 4-step LoRA, 4 steps, CFG 1; off = the plain models, 20 steps, CFG 3.5. Five lazy switches follow the one Boolean, so the unused path does not run.
- Colour-coded groups: your inputs (green) · models (blue) · prompt, size, length (purple) · Speed LoRA settings (brown) · sample (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, 64 GB RAM. It is not a 12 GB card. VRAM came from ComfyUI's `/system_stats`, polled once per second (whole GPU, every program, MiB / 1024), because `nvidia-smi` was broken on the server (NVML driver/library mismatch). Budget runs used a second ComfyUI with `--reserve-vram` and `--disable-all-custom-nodes`.

| Run (Speed LoRA on, 81 frames) | Peak VRAM, whole GPU | Peak RAM, ComfyUI process | Time |
|---|---|---|---|
| Cyborg 848x480, no VRAM limit (first run) | 20.3 GiB | 3.7 GiB | 111 s |
| 4 more runs, no VRAM limit (forest, example.png, cyborg and forest with seed 7) | 20.3 to 22.6 GiB | 3.9 to 17.9 GiB | 107 to 118 s |
| Cyborg + forest, 12 GiB budget (`--reserve-vram 11.42`) | 13.4 GiB | 14.0 to 14.2 GiB | 117 s, 119 s |
| Cyborg, 10 GiB budget (`--reserve-vram 13.42`) | 11.4 GiB | 18.1 GiB | 116 s |

- **Not verified on 12 GB.** With no limit ComfyUI fills the memory it finds, so the first rows show what a 24 GB card uses, not what the workflow needs. 1.3 GiB of the whole-GPU figure was held by other programs before the budget runs (the idle lab ComfyUI among them), so ComfyUI itself used about 12.1 GiB in the 12 GiB budget (1 s spikes during sampling) and about 10.1 GiB in the 10 GiB budget. The budgets did not slow it down and the videos were pixel-identical to the unlimited runs (ffmpeg PSNR: inf).
- The two 14.3 GB model files do not fit in 12 GB, so ComfyUI keeps them in system RAM and streams them: the process used up to 18.1 GiB of RAM (the whole machine 24.4 GiB) in the 10 GiB budget. Plan for 32 GB of RAM.
- Speed LoRA off (20 steps, CFG 3.5), no limit: 22.4 GiB whole GPU, 17.9 GiB RAM, 17 min 50 s. Not run in a budget.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors            (14.3 GB)
│                       ← wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors             (14.3 GB)
├── loras/              ← wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors   (1.2 GB)
│                       ← wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors    (1.2 GB)
├── text_encoders/      ← umt5_xxl_fp8_e4m3fn_scaled.safetensors                      (6.7 GB)
└── vae/                ← wan_2.1_vae.safetensors                                     (0.25 GB)
```

About 38.0 GB. The two LoRAs are needed even with the Speed LoRA off, because ComfyUI checks every loader before a run. The text encoder and VAE are the usual Wan 2.1 / Wan 2.2 files.

## Required custom nodes
None. Run on ComfyUI 0.45.3 only; older versions were not tested. Wan 2.2 support came with ComfyUI PR [#9080](https://github.com/Comfy-Org/ComfyUI/pull/9080) (merged 2025-07-28); the 14B I2V experts use the existing `WanImageToVideo` node.

Core nodes used (19, plus the frontend's MarkdownNote for the notes): CLIPLoader, CLIPTextEncode, ComfyMathExpression, ComfySwitchNode, CreateVideo, GetImageSize, KSamplerAdvanced, LoadImage, LoraLoaderModelOnly, ModelSamplingSD3, PrimitiveBoolean, PrimitiveFloat, PrimitiveInt, PrimitiveStringMultiline, SaveVideo, UNETLoader, VAEDecode, VAELoader, WanImageToVideo. Each one's module in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras.*` and none is marked deprecated. `ComfySwitchNode` is marked experimental and shows a [BETA] badge. The Speed LoRA runs loaded every LoRA key (400 patches per expert, no `lora key not loaded` in the log).

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the version this was run on).
2. Download the six files ([downloads.md](downloads.md), or the Downloads note inside the workflow).
3. Load `The_frizzy1_wan-2.2-i2v-12gb_v1.0.0.json`. Load your picture in **Your picture**, say what moves in **Prompt**, and press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Size | 640 | the template's 640x640 area (480p class). Other sizes were not run |
| Seconds | 5 | 81 frames, the authors' length. Other lengths were not run |
| Speed LoRA | on | 4 steps, CFG 1, switch at step 2 (the template's and lightx2v's values). Off = 20 steps, CFG 3.5, switch at step 10 (the template's; the authors' code uses 40 steps) |
| Shift | 5 | the template's and the authors' value. Not tuned |
| Sampler / scheduler | euler / simple | the template's |
| Seed | 31122026, fixed | type a new number for another take |

## Inputs / Outputs
- **Inputs:** one picture (tested: a 16:9 head-and-shoulders portrait, a 3:2 landscape photo, ComfyUI's square `example.png` drawing), a short English prompt that says what moves and how the camera moves.
- **Outputs:** an MP4 in `output/WanI2V/`: 81 frames, 5.06 s at 16 fps, H.264, no sound.

## Performance
On the machine above, models in the disk cache, Speed LoRA on: 107 to 119 s for 81 frames over 8 runs (848x480, 784x528 and 640x640; no limit, 12 and 10 GiB budgets). A warm run was not faster than the first one (107 to 118 s against 111 s). Speed LoRA off: 17 min 50 s (one run, cyborg picture). ComfyUI ran without `--use-sage-attention`.

RTX 3060 12 GB: Not verified.

## Known issues
- **Speed LoRA on (template difference):** the template ships with it off. With the cyborg picture and the same seed, the 20-step path turned the head away from the camera and shifted the light to purple over the clip; the LoRA path kept the face and colours close to the picture, blinked and lifted the head as asked. One picture, one seed each: that is a look, not a test. The LoRA's authors say its motion can be slower than the full model's ([issue 13](https://github.com/ModelTC/LightX2V-Wan2.2-Lightning/issues/13)); if a clip looks too slow, switch it off.
- **The default prompt belongs to `example.png`.** The picture loader is set to `example.png` (ships with ComfyUI) and the default prompt describes that drawing (the girl smiles and waves; that run made her wave). Write a new prompt for your own picture.
- The forest sample looks slightly smoother and more saturated in the middle frames than the source photo (2x crop of frame 40 against frame 0); no woven or mesh pattern was seen.
- **The negative prompt is the template's Chinese list** (over-saturated, static, blurry, extra fingers, and so on). With the Speed LoRA on (CFG 1) it has no effect; it acts only with the LoRA off (CFG 3.5).
- Videos were checked by looking at 8 frames per clip and by frame-to-frame change (no black, frozen or noise frames), not by a person watching every frame.
- The prompts are my own: the lab's standard `prompts.json` was not in the inputs folder. The browser checks (screenshot, App mode view) used frontend 1.57.6, older than the 1.58.5 that ComfyUI 0.45.3 asks for. No run was started from App mode.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Wan 2.2 S2V · 12 GB](../s2v-12gb) (picture + sound) · [Wan Dancer Music to Dance](../dancer) · [Hunyuan Video 1.5 I2V · 12 GB](../../hunyuan/video-1.5-i2v-12gb) · [Wan 2.2 GGUF Low-VRAM](../gguf-lowvram) (custom nodes)
