# The_frizzy1 - Viggle-Animate (MiniMax H3) · 12 GB v2.1.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Swap the person in any video for your character from one still - motion, camera, background and audio stay. 3 steps (Fast) or 7.

| | |
|---|---|
| **Model family** | Viggle-Animate (MiniMax H3 Ref2VA finetune) |
| **Tasks** | Character replacement in video |
| **Min VRAM** | 12 GB (tested) |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB DDR4 · ComfyUI 0.37.4 (Sage attention); v2.1.0 on ComfyUI 0.47.0 (`--use-ck-attention`) |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Viggle-Animate: MiniMax H3 Community License |

## Preview

<p align="center">
<a href="samples/preview-1.mp4"><img src="samples/sample-1.webp" width="46%" alt="preview-1.mp4"></a>
<a href="samples/preview-2.mp4"><img src="samples/sample-2.webp" width="46%" alt="preview-2.mp4"></a>
</p>

<sub>Click a frame to open the clip (Doll street-dance clip (480x864), Talking clip, landscape (832x480)).</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow graph"></p>

## Overview
Viggle's 33B finetune of H3 Ref2VA, run with its node pack's conditioning + loader nodes and core ComfyUI for the rest (native video load/save instead of VHS, ManualSigmas instead of custom sigma nodes). The driving clip's audio is kept.

## Modes (one dropdown)

| Mode | Uses |
|---|---|
| Character replacement | driving video + one character still |

## Measured on the RTX 3060

Each mode was run once through this exact workflow (5 s clips unless noted). *Wall* = queue to finished, including model loading; *sampling* = time in the sampler nodes.

| Mode | Size | Wall | Sampling | Peak VRAM | Peak RAM |
|---|---|---|---|---|---|
| Doll street-dance clip (480x864) | 480x864 | 4 min 33 s | 2 min 49 s | 11.3 GB | 15.8 GB |
| Talking clip, landscape (832x480) | 832x480 | 4 min 00 s | 2 min 36 s | 11.6 GB | 15.9 GB |
| Talking clip, portrait (480x832) | 480x832 | 3 min 53 s | 2 min 33 s | 11.2 GB | 14.7 GB |

### v2.1.0 (ComfyUI 0.47.0)
v2.1.0 asks for **Seconds** instead of a frame count (24 fps, rounded up to H3's 17k + 5 grid: 3 s = 73 frames, 5 s = 124) and
adds **Megapixels** (0 = the driving clip's own size, what Viggle evaluated; any other number = that many megapixels, the
clip's shape kept, sides on a 32 px grid). The default run (doll clip, Fast 3 steps, 5 s, Megapixels 0, seed 42), RTX 3060,
`--use-ck-attention`, models already in RAM from earlier jobs:

| Run | Size | Time | Peak VRAM (whole GPU) | Peak RAM (ComfyUI process) |
|---|---|---|---|---|
| Doll street-dance clip, defaults | 480x864, 124 frames | 3 min 41 s (220.8 s) | 11,606 MiB | 16.6 GB |

Megapixels other than 0 was not run.

## Required models
See [downloads.md](downloads.md); every file was read from the workflow `.json`.

## Required custom nodes
[comfyui-viggle-animate-h3](https://registry.comfy.org/nodes/comfyui-viggle-animate-h3) (Comfy registry v1.3.2): `ViggleTextCondLoader`, `ViggleAnimateConditioning`.

Core nodes used: LoadVideo, LoadImage, GetVideoComponents, GetImageSize, PrimitiveFloat, ComfyMathExpression, UNETLoader, VAELoader, LoraLoaderModelOnly, MiniMaxH3SigmaShift, CustomCombo, PrimitiveString, StringCompare, ComfySwitchNode, ManualSigmas, RandomNoise, KSamplerSelect, BasicGuider, SamplerCustomAdvanced, VAEDecode, CreateVideo, SaveVideo.

## Get the models (one command)

```bash
python scripts/frizzy.py doctor minimax/viggle-animate-h3 --comfy "C:/path/to/ComfyUI"
```

## Installation
1. Update ComfyUI to **0.37.4+**. Checked on ComfyUI 0.45.3 (2026-11-14): every core node above exists in 0.45.3; the node pack and the model files are not on that server, so it was not validated or run there.
2. Download the files in [downloads.md](downloads.md).
3. Load `The_frizzy1_viggle-animate-h3_v2.1.0.json` (one node; App mode shows the inputs and settings), add your inputs, **Run**.

If your models live in sub-folders (e.g. `diffusion_models/LTX-2.5/`), the loaders show red until you re-pick them once.

Faster attention: start ComfyUI with --use-sage-attention (less VRAM). --use-ck-attention changes the image for the same seed.
