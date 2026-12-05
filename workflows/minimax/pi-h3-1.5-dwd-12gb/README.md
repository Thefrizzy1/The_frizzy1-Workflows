# The_frizzy1 - pi-H3 1.5 DWD (2 or 4 steps) · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> MiniMax H3 video **with sound in 2 or 4 steps** with Lakonik's new **pi-H3 1.5** DWD adapters: text to video, or from a
> start frame, an end frame or both. The adapter predicts the video frames directly, so there is no VAE decode. Same node,
> settings and RelayVSR 2x switch as my [pi-H3](../pi-h3-12gb) workflow (which keeps the 1.0 adapters). Needs the
> ComfyUI-piFlow node pack and **detailed prompts**.

| | |
|---|---|
| **Model family** | MiniMax H3 FL2VA (pruned int8) + pi-H3 **1.5** 2-step or 4-step DWD adapter (Lakonik, 2 Dec 2026) |
| **Tasks** | T2V · I2V (start frame) · last frame · first + last frame · all with sound · Upscale with RelayVSR 2x |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · ComfyUI **0.47+** · 1 custom node pack ([ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow)) · 47.6 GB disk (+2.2 GB for 4 steps) |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.0 (`--use-ck-attention`) · Windows 11 · v1.0.0 on 5 Dec 2026 |
| **Hugging Face** | [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) · [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) |
| **License** | Workflow: MIT · MiniMax H3 and the pi-H3 adapters: MiniMax H3 Community License (does **not** cover use in the EU, the UK, South Korea or the USA) · RelayVSR: Apache-2.0 |

## pi-H3 1.5 or pi-H3 1.0?

What Lakonik says about 1.5 ([ComfyUI-piFlow docs](https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md)):
the video drifts much less from the start frame, it flickers less, and overall quality is higher, **but it is more
sensitive to the prompt**: detailed prompts in MiniMax's own format work best, short prompts can come out worse than
with 1.0.

**Speed:** no published times yet: my first test had the models on a slow hard disk. The 1.5 adapters are the same
size as 1.0 (2.2 GB, the same tensors) and run the same number of steps.

How they look is for you to judge: the clips are not scored here.

- **[pi-H3](../pi-h3-12gb)** (1.0 adapters): short prompts work.
- **This workflow** (1.5 adapters): write the prompt in MiniMax's format (below).
- **[MiniMax H3 Ultimate](../h3-ultimate-12gb)**: every mode, references (R2V), Full HD, and **no custom nodes**.

## Quick start
1. Update ComfyUI to **0.47 or newer**.
2. Install **ComfyUI-piFlow**: ComfyUI Manager → search "piFlow", or `git clone https://github.com/Lakonik/ComfyUI-piFlow`
   into `ComfyUI/custom_nodes`. Restart ComfyUI. Already have it for pi-H3? Nothing new to install.
3. Download the files in [downloads.md](downloads.md) (47.6 GB; if you run pi-H3 v1.1.0 or MiniMax H3 Ultimate v2.6.0 you
   only need the 2.2 GB 1.5 adapter). ComfyUI checks the RelayVSR loaders even with Upscale off: download those two files
   or point the loaders at any file you have in that folder.
4. Load `The_frizzy1_pi-h3-1.5-dwd-12gb_v1.0.0.json`. It opens as one node and runs text to video with its default
   prompt. App mode shows the two pictures and the main settings.
5. **Run**. The video lands in `ComfyUI/output/pi-H3-1.5/`.

## Writing the prompt (MiniMax's format)

The default prompt shows the shape. Three parts, in English, no negative prompt:

```
integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium tracking shot at night frames a young woman
in a bright yellow raincoat ... The camera tracks beside her at slow speed ... She stops ...

overall_soundscape: Steady rain patters on the pavement ... distant city traffic hums ...

non_diegetic_music: N/A
```

- **integrated_multimodal_description**: the style first (live-action, cinematic, 3D CG ...), then the shot, who is in it,
  what happens in order, and how the camera moves ("the camera pushes in with small amplitude at slow speed").
- **overall_soundscape**: every sound in the scene. **non_diegetic_music**: background music, or `N/A`.
- **With a start frame**, the first line is
  `For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.`, then a
  blank line, then the three parts, describing the picture first and then what happens next.
- MiniMax's full guide: [VIDEO_PROMPT_WRITING_GUIDE_base_en.md](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)
  (also covers end frames and dialogue).

## Settings (on the pi-H3 1.5 DWD node)

| Setting | Default | What it does |
|---|---|---|
| Prompt | rainy-street prompt in MiniMax's format | see above |
| Use the start frame | off | off = text to video; on = the video starts on the picture loaded on the left (its shape is kept) |
| Use an end frame | off | the video ends on the second picture (centre-cropped to the same size) |
| Seconds | 5 | 24 fps, rounded up to H3's 17k + 5 grid: 5 s = 124 frames, 10 s = 243, 15 s = 362 |
| Aspect ratio + Megapixels | 16:9, 0.4 | **the size you get**, sides on a 32 px grid: 0.4 = 864x480, 0.9 = 1280x736, 3.5 = 2560x1440; with a start frame only Megapixels counts |
| Upscale with RelayVSR 2x | off | on = H3 makes the video at half the width and height, RelayVSR 2x (LightX2V int8, 1 step) doubles it, and a centre crop of at most 32 px gives your Megapixels size. The sound is H3's. |
| Steps | 2 | must match the adapter file: 2 with `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors`, 4 with the 4-step file |
| Sparse attention | off | ComfyUI's built-in Sol attention; a few seconds faster, Lakonik says it visibly degrades pi-H3 videos |
| Seed | 42 | type a new number for another take |
| Model files | | H3 FL2VA model, pi-H3 1.5 adapter, text encoder, video + audio VAE, RelayVSR 2x model + decoder |

Recipe (from ComfyUI-piFlow's `pi-H3-1_5-DWD` workflow): euler, pi-Flow Scheduler (min_raw_t 0, **max_raw_t 1.0,
final_step_size_scale 0.5** for both 2 and 4 steps), MiniMaxH3SigmaShift 12 / 3, BasicGuider (CFG 1), DWD Decode for the
pixels and the H3 audio VAE for the sound. The only differences from pi-H3 v1.1.0 are the adapter files and those two
schedule numbers (1.0 used max_raw_t 0.93 / 0.96 and final step 0.6), so **don't mix**: the 1.0 adapters belong in pi-H3,
the 1.5 adapters here.

**Only one adapter loader**, as in pi-H3: ComfyUI-piFlow's own workflow loads both the 2- and the 4-step adapter; on the
3060 that doubled a 2-step run with the 1.0 adapters. Pick the 4-step file in **pi-H3 1.5 adapter** for 4 steps.

## Tested on the RTX 3060

RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0, `--use-ck-attention`, 5 Dec 2026. Every job was the saved
workflow file loaded in the ComfyUI frontend and exported from there, with only the settings in the row changed. Text to
video used this workflow's default prompt (MiniMax's format); the start-frame job a square picture of an old fisherman
mending a red net on a pier, with a prompt in MiniMax's start-frame format. No times here (see
[pi-H3 1.5 or pi-H3 1.0?](#pi-h3-15-or-pi-h3-10)).

| Run | Output |
|---|---|
| 2 steps, 0.4, Upscale off | 864x480, 124 frames, 24 fps, sound |
| 4 steps, 0.4, Upscale off | 864x480, 124 frames, 24 fps, sound |
| 4 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames, 24 fps, sound |
| 4 steps, start frame, 0.9, RelayVSR 2x | 960x960, 124 frames, 24 fps, sound |
| 4 steps, 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440, 124 frames, 24 fps, sound |
| 2 steps, 0.4, Upscale off, pi-H3 v1.1.0's short default prompt | 864x480, 124 frames, 24 fps, sound |

## Required models
See [downloads.md](downloads.md): every file name was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← minimax_h3_fl2va_pruned_int8_convrot.safetensors       (21.0 GB)
│                      ← relayvsr_x2_lightx2v_int8_convrot.safetensors          (5.2 GB)
├── loras/             ← pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors   (2.2 GB)
│                      ← pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors   (2.2 GB, optional: Steps 4)
├── text_encoders/     ← qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors           (15.7 GB)
└── vae/               ← minimax_h3_video_vae_int8_convrot.safetensors          (2.8 GB)
                       ← minimax_h3_audio_vae_fp32.safetensors                  (0.6 GB)
                       ← relayvsr_flash_vae_x2_fp32.safetensors                 (0.13 GB)
```

## Required custom nodes
[ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) by Lakonik (Apache-2.0), tested at commit `4355cc4` (the newer
commits up to `f259c78` only add the 1.5 workflows): `Load LakonLab Adapter`, `pi-Flow Scheduler`, `DWD Decode`. Everything
else is core ComfyUI 0.47: LoadImage, SaveVideo, UNETLoader, CLIPLoader, VAELoader, MiniMaxH3SigmaShift,
BlockSparseAttention, MiniMaxH3ImageToVideo, RandomNoise, KSamplerSelect, BasicGuider, SamplerCustomAdvanced,
VAEDecodeAudio, CreateVideo, ResolutionSelector, ImageScaleToTotalPixels, GetImageSize, ImageScale, ComfySwitchNode,
ComfyMathExpression, RelayVSRConditioning, KSampler, VSRDecode and the Primitive nodes.

## Troubleshooting
- **Loaders are red:** your models live in sub-folders (e.g. `loras/MiniMax-H3/`): click each red loader on the node and
  re-pick the file once. Didn't download RelayVSR? Point its two loaders at any file in that folder.
- **The video looks worse than with pi-H3:** write a longer prompt in MiniMax's format (Lakonik's note on 1.5), or use
  [pi-H3](../pi-h3-12gb) with the 1.0 adapters for short prompts.
- **Very slow:** close other apps, keep 32 GB of RAM and keep the model files on an SSD.

## Known limits
- One prompt and seed per setting was run; quality was judged from frames, not scored.
- The pi-H3 adapters are trained on the FL2VA model: no references (R2V). For references use MiniMax H3 Ultimate.

## Source
`source/make_v1.py` builds the workflow (one node, from a flat graph), from pi-H3 v1.1.0's `make_v1_1.py`.

## Credits & license
- pi-H3 by Hansheng Chen, Shengqu Cai, Jiaming Song, Gordon Wetzstein, Xinchen Yan and Leonidas Guibas
  ([Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3), [blog](https://hanshengchen.com/blog/pi-h3/)); ComfyUI nodes by Lakonik
- MiniMax H3 by MiniMax, ComfyUI files by [Comfy-Org](https://huggingface.co/Comfy-Org/MiniMax-H3) (MiniMax H3 Community License)
- RelayVSR: [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) (Apache-2.0)

Workflow: MIT, by **the_frizzy1** · [YouTube](https://www.youtube.com/@the_frizzy1)
