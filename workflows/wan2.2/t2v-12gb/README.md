# The_frizzy1 — Wan 2.2 T2V · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Type a prompt, get a 5 s video. Wan 2.2 14B text to video (a high-noise and a low-noise expert), about 1 min 45 s per clip with the 4-step Speed LoRA. Core ComfyUI nodes only, Apache-2.0 model.

| | |
|---|---|
| **Model family** | Wan 2.2 T2V A14B (Wan-AI), text to video |
| **Tasks** | T2V · prompt → 81 frames (5 s at 16 fps), no sound · Speed LoRA on (4 steps) or off (20 steps) |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 (frontend 1.57.6) |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Wan 2.2 T2V A14B: Apache-2.0 with the authors' use restrictions ([Wan-AI/Wan2.2-T2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B), [LICENSE](https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt)) · lightx2v Speed LoRA: Apache-2.0 ([lightx2v/Wan2.2-Lightning](https://huggingface.co/lightx2v/Wan2.2-Lightning)) · Comfy-Org files: Apache-2.0 ([Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2)) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="49%" alt="A red fox trots through snow in a pine forest at sunrise, 832x480, 5 s">
  <img src="samples/sample-2.webp" width="49%" alt="A woman in a yellow raincoat pulls her hood up in a neon-lit street at night, 832x480, 5 s">
</p>

<sub>Both: the default settings (Speed LoRA on, 4 steps, CFG 1, 832x480, 5 s = 81 frames, seed 1012027). Left: the default prompt (red fox in the snow), 103 s. Right: my own prompt (woman in a yellow raincoat on a neon street), 105 s. Both with no VRAM limit on the lab card. The same two prompts inside a 12 GiB VRAM budget gave pixel-identical videos (107 s and 106 s). The .webp previews are scaled down to 640 px.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI"></p>

<details><summary>The two notes at full size (How to use, Downloads + requirements)</summary>

<p align="center"><img src="samples/notes.png" width="60%" alt="The How to use and Downloads + requirements notes in ComfyUI at 100% zoom"></p>
</details>

## Overview
Built from ComfyUI's built-in template `video_wan2_2_14B_t2v` and restructured: the template's one subgraph is laid out flat in six numbered groups, every input you change is in group 1, and the notes are inside the workflow. Changes from the template:
- **Speed LoRA on by default.** The template ships with its 4-step lightx2v LoRA switch off (20 steps, CFG 3.5). Here it is on: 101 s instead of 17 min 12 s for the fox clip on the lab card. The price is motion: the 20-step take moved about twice as much (see Known issues). One switch turns it off.
- **832x480 instead of 640x640:** the authors' 480p size (their allowed sizes are 832x480, 480x832, 1280x720, 720x1280), with Width and Height as inputs.
- **Seconds instead of frames:** the length is seconds x 16 rounded to 4n + 1 frames (5 s = 81, the model's length).

The older Wan 2.2 text-to-video folders here use GGUF or wrapper custom nodes ([Wan 2.2 GGUF Low-VRAM](../gguf-lowvram), [Wan 2.2 AIO Rapid](../aio-rapid)); this one is core nodes only with the Comfy-Org fp8 files.

## Capabilities
- `The_frizzy1_wan-2.2-t2v-12gb_v1.0.0.json`: an English prompt gives a 16 fps MP4 without sound, 81 frames (5.06 s) at 832x480 by default.
- Two experts as in the authors' design: the high-noise model makes the motion and layout in the first half of the steps, the low-noise model the detail in the second half (template split: step 2 of 4 with the LoRA, step 10 of 20 without).
- **Speed LoRA** switch: on = both experts with the lightx2v 4-step LoRA (V1.1), 4 steps, CFG 1; off = the plain models, 20 steps, CFG 3.5. Five lazy switches follow the one Boolean, so the unused path does not run.
- Colour-coded groups: your inputs (green) · models (blue) · prompt, size, length (purple) · Speed LoRA settings (brown) · sample (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, 64 GB RAM. It is not a 12 GB card. VRAM came from ComfyUI's `/system_stats`, polled once per second (whole GPU, every program, MiB / 1024), because `nvidia-smi` is broken on the server. Budget runs used a second ComfyUI with `--reserve-vram` and `--disable-all-custom-nodes`. Times are ComfyUI's own "Prompt executed in" figures.

| Run (832x480, 81 frames) | Peak VRAM, whole GPU | Peak RAM, ComfyUI process | Time |
|---|---|---|---|
| Fox, Speed LoRA on, no VRAM limit (first run) | 20.3 GiB | 3.8 GiB | 101 s |
| 3 more runs, Speed LoRA on, no VRAM limit (rain, then the two final samples) | 20.4 to 22.4 GiB | 3.7 to 16.2 GiB | 102 to 105 s |
| Fox + rain, Speed LoRA on, 12 GiB budget (`--reserve-vram 11.42`) | 13.2 GiB | 13.7 to 13.8 GiB | 107 s, 106 s |
| Fox, Speed LoRA on, 10 GiB budget (`--reserve-vram 13.42`) | 10.9 GiB | 17.6 GiB | 107 s |
| Fox, Speed LoRA off (20 steps, CFG 3.5), no VRAM limit | 22.2 GiB | 16.2 GiB | 17 min 12 s |

- **Not verified on 12 GB.** With no limit ComfyUI fills the memory it finds, so the unlimited rows show what a 24 GB card uses, not what the workflow needs. 1.1 GiB of the whole-GPU figure was held by other programs before the budget runs, so ComfyUI itself used about 12.1 GiB in the 12 GiB budget and about 9.8 GiB in the 10 GiB budget. The budget runs took 106 to 107 s against 101 to 105 s with no limit, and the videos were pixel-identical to the unlimited runs (ffmpeg PSNR: inf).
- The two 14.3 GB model files do not fit in 12 GB, so ComfyUI keeps them in system RAM and streams them: the process used up to 17.6 GiB of RAM (the whole machine 24.4 GiB) in the 10 GiB budget. Plan for 32 GB of RAM. A user report with 16 GB RAM on a 3060 describes a crash at the switch to the low-noise model ([redd.it/1pqip5g](https://redd.it/1pqip5g)); not tried here.
- The Speed LoRA off path was not run in a budget.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors               (14.3 GB)
│                       ← wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors                (14.3 GB)
├── loras/              ← wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors    (1.2 GB)
│                       ← wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors     (1.2 GB)
├── text_encoders/      ← umt5_xxl_fp8_e4m3fn_scaled.safetensors                         (6.7 GB)
└── vae/                ← wan_2.1_vae.safetensors                                        (0.25 GB)
```

About 38.0 GB. The two LoRAs are needed even with the Speed LoRA off, because ComfyUI checks every loader before a run. The text encoder and VAE are the usual Wan 2.1 / Wan 2.2 files.

## Required custom nodes
None. Run on ComfyUI 0.45.3 only; older versions were not tested. Wan 2.2 support came with ComfyUI PR [#9080](https://github.com/Comfy-Org/ComfyUI/pull/9080) (merged 2025-07-28).

Core nodes used (17, plus the frontend's MarkdownNote for the notes): CLIPLoader, CLIPTextEncode, ComfyMathExpression, ComfySwitchNode, CreateVideo, EmptyHunyuanLatentVideo, KSamplerAdvanced, LoraLoaderModelOnly, ModelSamplingSD3, PrimitiveBoolean, PrimitiveFloat, PrimitiveInt, PrimitiveStringMultiline, SaveVideo, UNETLoader, VAEDecode, VAELoader. Each one's module in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras.*` and none is marked deprecated. `ComfySwitchNode` shows a [BETA] badge. The Speed LoRA runs loaded every LoRA key (400 patches per expert, no `lora key not loaded` in the logs).

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the version this was run on).
2. Download the six files ([downloads.md](downloads.md), or the Downloads note inside the workflow).
3. Load `The_frizzy1_wan-2.2-t2v-12gb_v1.0.0.json`, write your scene in **Prompt**, and press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Width x Height | 832 x 480 | the authors' 480p size; 480 x 832 for tall. Other sizes were not run |
| Seconds | 5 | 1 to 5; 5 = 81 frames, the authors' length (0 gives one frame). Other lengths were not run |
| Speed LoRA | on | 4 steps, CFG 1, switch at step 2 (the template's and lightx2v's values). Off = 20 steps, CFG 3.5, switch at step 10 (the template's; the authors' code uses 40 steps, shift 12, CFG 4 / 3) |
| Shift | 5 | the template's and lightx2v's value. Not tuned |
| Sampler / scheduler | euler / simple | the template's |
| Seed | 1012027, fixed | type a new number for another take |

## Inputs / Outputs
- **Inputs:** an English prompt: the scene, what moves, how the camera moves (tested: an animal in a landscape, one person close to the camera).
- **Outputs:** an MP4 in `output/WanT2V/`: 81 frames, 5.06 s at 16 fps, 832x480, no sound.

## Performance
On the machine above, models in the disk cache, Speed LoRA on: 101 to 107 s for 81 frames over 7 runs (no limit, 12 and 10 GiB budgets). Speed LoRA off: 17 min 12 s (one run, fox prompt). ComfyUI ran without `--use-sage-attention`.

RTX 3060 12 GB: Not verified.

## Known issues
- **Speed LoRA = slower motion.** Same prompt and seed: the 20-step take made the fox run and throw up snow, and changed about twice as much per frame (mean frame-to-frame change 24.6 against 12.4); the LoRA take walks. The LoRA's authors say the same ([issue 13](https://github.com/ModelTC/LightX2V-Wan2.2-Lightning/issues/13)), and a 3060 user found the quality lower with it ([issue 3](https://github.com/ModelTC/LightX2V-Wan2.2-Lightning/issues/3#issuecomment-3172386105)). If motion matters more than 17 minutes, switch it off. One prompt, one seed: that is a look, not a test.
- Small details in the prompts did not show: no steaming breath in the fox clip, and in the rain clip the rain shows on the wet street but no falling drops are visible. The fox clip has a short green lens-flare spot near a paw (around frame 55) and a thin white streak at the mouth in some frames.
- **The negative prompt is the template's Chinese list** (over-saturated, static, blurry, extra fingers, nudity, and so on). With the Speed LoRA on (CFG 1) it has no effect: changing it gave pixel-identical videos. It acts only with the LoRA off (CFG 3.5).
- Videos were checked by looking at 8 frames per clip, one full-size frame and the frame-to-frame change (no black, frozen or noise frames), not by a person watching every frame.
- The prompts are my own: the lab's standard `prompts.json` was not in the inputs folder. The browser checks (screenshot) used frontend 1.57.6, older than the 1.58.5 that ComfyUI 0.45.3 asks for. No run was started from App mode.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Wan 2.2 S2V · 12 GB](../s2v-12gb) (picture + sound) · [Mochi 1 Preview · 12 GB](../../mochi/mochi-1-12gb) (text to video) · [Wan 2.2 GGUF Low-VRAM](../gguf-lowvram) (custom nodes)
