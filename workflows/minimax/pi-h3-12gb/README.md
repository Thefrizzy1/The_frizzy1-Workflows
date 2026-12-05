# The_frizzy1 - pi-H3 (2 or 4 steps) · 12 GB v1.1.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> MiniMax H3 video **with sound in 2 or 4 steps**: text to video, or from a start frame, an end frame or both. Lakonik's
> pi-H3 DWD adapter predicts the video frames directly, so there is no VAE decode. New in v1.1.0: **Upscale with
> RelayVSR 2x** as a switch on the node, and Megapixels stays the size you get.

| | |
|---|---|
| **Model family** | MiniMax H3 FL2VA (pruned int8) + pi-H3 2-step or 4-step DWD adapter (Lakonik) |
| **Tasks** | T2V · I2V (start frame) · last frame · first + last frame · all with sound · Upscale with RelayVSR 2x |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · ComfyUI **0.47+** · 1 custom node pack ([ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow)) · 47.6 GB disk (+2.2 GB for 4 steps) |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.0 (`--use-ck-attention`) · Windows 11 · v1.1.0 on 5 Dec 2026 |
| **Hugging Face** | [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) · [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) |
| **License** | Workflow: MIT · MiniMax H3 and the pi-H3 adapters: MiniMax H3 Community License (does **not** cover use in the EU, the UK, South Korea or the USA) · RelayVSR: Apache-2.0 |

## 2 steps, 4 steps or MiniMax H3 Ultimate?

My RTX 3060 numbers (5 s text to video, models already loaded):

| Size | MiniMax H3 Ultimate, 8-step turbo | pi-H3, 4 steps | pi-H3, 2 steps |
|---|---|---|---|
| 864x480 | 148 s | 74.8 to 78.1 s | 52.2 to 52.8 s |
| 1280x736 | 389 s | 186.9 to 194.3 s | 103.4 to 117.5 s |

- **From 720p up, use 4 steps.** In my tests 4 steps came close to Ultimate's look at 1280x736 in half the time.
- **2 steps** when speed matters: fastest, but fast motion smears.
- **At 480p, stay on H3 turbo** (MiniMax H3 Ultimate).
- **Big videos: Megapixels 3.5 + Upscale with RelayVSR 2x** (H3 makes 1280x736, RelayVSR doubles it): 2560x1440 in
  272.4 s with 4 steps. From a smaller draft it's fast (68.9 s for 1280x736 with 4 steps), but in my tests
  the upscaler could not fix a soft 2-step draft.
- References (R2V), Multiframe, ControlNet, Extend and Full HD are only in [MiniMax H3 Ultimate](../h3-ultimate-12gb)
  (core nodes only, same RelayVSR switch). The pi-H3 adapters are trained on the FL2VA model.
- **pi-H3 1.5** (Lakonik's new adapters, 2 Dec 2026) is its own workflow: **[pi-H3 1.5 DWD · 12 GB](../pi-h3-1.5-dwd-12gb)**.
  Same node and settings with the 1.5 adapters and their schedule; it wants detailed prompts in MiniMax's format. This
  workflow keeps the 1.0 adapters (short prompts work).

## Preview

<p align="center">
<a href="samples/preview-1.mp4"><img src="samples/sample-1.webp" width="48%" alt="Text to video: a woman in a yellow raincoat on a rainy night street, 864x480"></a>
<a href="samples/preview-2.mp4"><img src="samples/sample-2.webp" width="48%" alt="Start frame: the woman with the apple turns and smiles, 864x480"></a>
</p>

<sub>Click a picture to open the clip with sound. Made with v1.0.0 (same recipe): left the default text to video
(864x480, 5 s, 2 steps, seed 42), right Use the start frame on with `h3_frame_ref_1.png`. Re-encoded (CRF 26).</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="pi-H3 v1.1.0: How to use and Downloads notes, start and end frame loaders, the pi-H3 node, Result"></p>

## Quick start
1. Update ComfyUI to **0.47 or newer**.
2. Install **ComfyUI-piFlow**: ComfyUI Manager → search "piFlow", or `git clone https://github.com/Lakonik/ComfyUI-piFlow`
   into `ComfyUI/custom_nodes`. Restart ComfyUI.
3. Download the files in [downloads.md](downloads.md) (47.6 GB; if you run MiniMax H3 Ultimate v2.6.0 you only need the
   2.2 GB adapter). ComfyUI checks the RelayVSR loaders even with Upscale off: download those two files or point the
   loaders at any file you have in that folder.
4. Load `The_frizzy1_pi-h3-12gb_v1.1.0.json`. It opens as one node and runs text to video with its default prompt.
   App mode shows the two pictures and the main settings.
5. **Run**. The video lands in `ComfyUI/output/pi-H3/`.

## Settings (on the pi-H3 node)

| Setting | Default | What it does |
|---|---|---|
| Prompt | rainy-street prompt | what happens, the camera and the sound; English; no negative prompt |
| Use the start frame | off | off = text to video; on = the video starts on the picture loaded on the left (its shape is kept) |
| Use an end frame | off | the video ends on the second picture (centre-cropped to the same size) |
| Seconds | 5 | 24 fps, rounded up to H3's 17k + 5 grid: 5 s = 124 frames, 10 s = 243, 15 s = 362 |
| Aspect ratio + Megapixels | 16:9, 0.4 | **the size you get**, sides on a 32 px grid: 0.4 = 864x480, 0.9 = 1280x736, 3.5 = 2560x1440; with a start frame only Megapixels counts |
| Upscale with RelayVSR 2x | off | on = H3 makes the video at half the width and height, RelayVSR 2x (LightX2V int8, 1 step) doubles it. The half size is rounded up to H3's 32 px grid and the doubled video is centre-cropped back (at most 32 px), so you still get your Megapixels size. The sound is H3's. |
| Steps | 2 | must match the adapter file: 2 with the 2-step file, 4 with `pi_h3_4step_dwd_adapter_int8_convrot.safetensors` (the schedule switches by itself) |
| Sparse attention | off | ComfyUI's built-in Sol attention; a few seconds faster, its authors say it can lose detail |
| Seed | 42 | type a new number for another take |
| Model files | | H3 FL2VA model, pi-H3 adapter, text encoder, video + audio VAE, RelayVSR 2x model + decoder |

Recipe (from ComfyUI-piFlow's `pi-H3-DWD` workflow): euler, pi-Flow Scheduler (min_raw_t 0, max_raw_t 0.93 for 2 steps /
0.96 for 4, final_step_size_scale 0.6), MiniMaxH3SigmaShift 12 / 3, BasicGuider (CFG 1), DWD Decode for the pixels and the
H3 audio VAE for the sound.

**Only one adapter loader.** ComfyUI-piFlow's own workflow loads both the 2- and the 4-step adapter and switches between
them. On the 3060 that made a 2-step run take 95 s instead of 47 s (both adapters get loaded), so this workflow has one
loader and a Steps setting; pick the 4-step file there if you want 4 steps.

## Measured on the RTX 3060

RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0, `--use-ck-attention`, the H3 files on an NVMe SSD and already in
RAM from the job before. One run each, 5 s clips, text to video unless the row says otherwise. Time = ComfyUI execution
start to finish; VRAM = whole GPU, highest `nvidia-smi` reading per second; RAM = the ComfyUI process. Every v1.1.0 run
went through ComfyUI's own frontend export (the saved workflow loaded in the browser, `graphToPrompt`), with only file
names and the settings in the row changed.

**v1.1.0 (5 Dec 2026)**

| Run | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|
| 2 steps, 0.4, Upscale off | 864x480, 124 frames, 24 fps, sound | 57.7 s | 11,601 MiB | 13.05 GB |
| 2 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames, 24 fps, sound | 56.1 s | 11,623 MiB | 14.64 GB |
| 4 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames, 24 fps, sound | 68.9 s | 11,587 MiB | 14.53 GB |
| 4 steps, 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440, 124 frames, 24 fps, sound | 272.4 s | 11,619 MiB | 24.35 GB |
| 4 steps, start frame, 0.9, RelayVSR 2x | 960x960, 124 frames, 24 fps, sound | 70.1 s | 11,586 MiB | 14.06 GB |

- Jobs from MiniMax H3 Ultimate ran between these (one at a time on the GPU), so each pi-H3 run started with the H3 files in RAM but its adapter loaded again.

**4 Dec 2026, the times in the video** (ComfyUI-piFlow recipe, models already loaded): 2 steps 864x480 52.2 to 52.8 s,
4 steps 864x480 74.8 to 78.1 s, 2 steps 1280x736 103.4 to 117.5 s, 4 steps 1280x736 186.9 to 194.3 s.

**v1.0.0 (1 Dec 2026):** text to video 56.8 s, start frame 58.5 s, start + end frame 59.9 s (864x480); 1280x736 113.9 s;
the old separate 2x node 81.8 s (864x480 + 1728x960). Peak VRAM 11.3 to 11.4 GiB, ComfyUI RAM 18.4 to 20.8 GB.

One run with the 864x480 defaults took 613 s while a game was running on the same PC (about 10 GB of RAM and part of the
GPU in use). With less free RAM the 21 GB model is read from disk on every step.

## Required models
See [downloads.md](downloads.md): every file name was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← minimax_h3_fl2va_pruned_int8_convrot.safetensors   (21.0 GB)
│                      ← relayvsr_x2_lightx2v_int8_convrot.safetensors      (5.2 GB)
├── loras/             ← pi_h3_2step_dwd_adapter_int8_convrot.safetensors   (2.2 GB)
│                      ← pi_h3_4step_dwd_adapter_int8_convrot.safetensors   (2.2 GB, optional: Steps 4)
├── text_encoders/     ← qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors       (15.7 GB)
└── vae/               ← minimax_h3_video_vae_int8_convrot.safetensors      (2.8 GB)
                       ← minimax_h3_audio_vae_fp32.safetensors              (0.6 GB)
                       ← relayvsr_flash_vae_x2_fp32.safetensors             (0.13 GB)
```

## Required custom nodes
[ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) by Lakonik (Apache-2.0), tested at commit `4355cc4`:
`Load LakonLab Adapter`, `pi-Flow Scheduler`, `DWD Decode`. Everything else is core ComfyUI 0.47: LoadImage, SaveVideo,
UNETLoader, CLIPLoader, VAELoader, MiniMaxH3SigmaShift, BlockSparseAttention, MiniMaxH3ImageToVideo, RandomNoise,
KSamplerSelect, BasicGuider, SamplerCustomAdvanced, VAEDecodeAudio, CreateVideo, ResolutionSelector, ImageScaleToTotalPixels,
GetImageSize, ImageScale, ComfySwitchNode, ComfyMathExpression, RelayVSRConditioning, KSampler, VSRDecode and the
Primitive nodes.

## Troubleshooting
- **Loaders are red:** your models live in sub-folders (e.g. `diffusion_models/MiniMax-H3/`): click each red loader on
  the node and re-pick the file once. Didn't download RelayVSR? Point its two loaders at any file in that folder.
- **Very slow:** close other apps and keep 32 GB of RAM; the ComfyUI process peaked at 15 to 23 GB.

## Known limits
- One prompt and seed per setting was run; quality was judged from frames, not scored.
- pi-H3 **1.5** (new adapters, 2 Dec 2026) is in its own workflow, [pi-H3 1.5 DWD · 12 GB](../pi-h3-1.5-dwd-12gb), with
  my 1.0 against 1.5 runs.
- The pi-H3 adapters are trained on the FL2VA model: no references (R2V). For references use MiniMax H3 Ultimate.

## Source
`source/make_v1_1.py` builds the workflow (one node, from a flat graph). `source/measured_v1_1.json` has the v1.1.0 runs,
`source/measured.json` the v1.0.0 ones. v1.0.0 is kept in `source/`.

## Credits & license
- pi-H3 by Hansheng Chen, Shengqu Cai, Jiaming Song, Gordon Wetzstein, Xinchen Yan and Leonidas Guibas
  ([Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3), [blog](https://hanshengchen.com/blog/pi-h3/)); ComfyUI nodes by Lakonik
- MiniMax H3 by MiniMax, ComfyUI files by [Comfy-Org](https://huggingface.co/Comfy-Org/MiniMax-H3) (MiniMax H3 Community License)
- RelayVSR: [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) (Apache-2.0)

Workflow: MIT, by **the_frizzy1** · [YouTube](https://www.youtube.com/@the_frizzy1)
