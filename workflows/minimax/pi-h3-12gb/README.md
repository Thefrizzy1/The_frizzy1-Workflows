# The_frizzy1 — pi-H3 2-step · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> MiniMax H3 video **with sound in 2 steps**: text to video, or from a start frame, an end frame or both. Lakonik's
> pi-H3 DWD adapter predicts the video frames directly, so there is no VAE decode. On an RTX 3060 a 5 s 864x480 clip
> takes about a minute, about 3 times faster than MiniMax H3 Ultimate's 8-step turbo.

| | |
|---|---|
| **Model family** | MiniMax H3 FL2VA (pruned int8) + pi-H3 2-step DWD adapter (Lakonik) |
| **Tasks** | T2V · I2V (start frame) · last frame · first + last frame · all with sound · optional RelayVSR 2x |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · ComfyUI **0.47+** · 1 custom node pack ([ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow)) |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.0 (`--use-ck-attention`) · Windows 11 |
| **Hugging Face** | [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) |
| **License** | Workflow: MIT · MiniMax H3 and the pi-H3 adapters: MiniMax H3 Community License (does **not** cover use in the EU, the UK, South Korea or the USA) · RelayVSR: Apache-2.0 |

## Preview

<p align="center">
<a href="samples/preview-1.mp4"><img src="samples/sample-1.webp" width="48%" alt="Text to video: a woman in a yellow raincoat on a rainy night street, 864x480"></a>
<a href="samples/preview-2.mp4"><img src="samples/sample-2.webp" width="48%" alt="Start frame: the woman with the apple turns and smiles, 864x480"></a>
</p>

<sub>Click a picture to open the clip with sound. Left: the default text-to-video settings (864x480, 5 s, 2 steps,
seed 42). Right: Use the start frame on, with `h3_frame_ref_1.png` and the prompt "The person in the picture turns toward
the camera and smiles, a light breeze moves their hair, the camera slowly pushes in." Both straight from the RTX 3060 run,
re-encoded (CRF 26).</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="pi-H3 v1.0.0: start and end frame loaders, the pi-H3 (2 steps) node, Result, the bypassed RelayVSR 2x node"></p>

<sub>The workflow in ComfyUI 0.47 with two test pictures loaded (it opens on `example.png` and text to video).</sub>

## Quick start
1. Update ComfyUI to **0.47 or newer**.
2. Install **ComfyUI-piFlow**: ComfyUI Manager → search "piFlow", or `git clone https://github.com/Lakonik/ComfyUI-piFlow` into
   `ComfyUI/custom_nodes`. Restart ComfyUI.
3. Download the five files in [downloads.md](downloads.md) (42.3 GB; if you run MiniMax H3 Ultimate you only need the 2.2 GB adapter).
4. Load `The_frizzy1_pi-h3-12gb_v1.0.0.json`. It opens as one node and runs text to video with its default prompt. App mode
   shows the two pictures and the main settings.
5. **Run**. The video lands in `ComfyUI/output/pi-H3/`.

## Settings (on the pi-H3 node)

| Setting | Default | What it does |
|---|---|---|
| Prompt | rainy-street prompt | what happens, the camera and the sound; English; no negative prompt |
| Use the start frame | off | off = text to video; on = the video starts on the picture loaded on the left (its shape is kept) |
| Use an end frame | off | the video ends on the second picture (fitted to the same size) |
| Seconds | 5 | 24 fps, rounded up to H3's 17k + 5 grid: 5 s = 124 frames, 10 s = 243, 15 s = 362 |
| Aspect ratio + Megapixels | 16:9, 0.4 | the size, sides on a 32 px grid: 0.4 = 864x480, 0.9 = 1280x736; with a start frame only Megapixels counts |
| Steps | 2 | must match the adapter file: 2 with the 2-step file, 4 with `pi_h3_4step_dwd_adapter_int8_convrot.safetensors` |
| Sparse attention | off | ComfyUI's built-in Sol attention; a few seconds faster, its authors say it can lose detail |
| Seed | 42 | type a new number for another take |

Recipe (from ComfyUI-piFlow's `pi-H3-DWD` workflow): euler, pi-Flow Scheduler (min_raw_t 0, max_raw_t 0.93 for 2 steps /
0.96 for 4, final_step_size_scale 0.6), MiniMaxH3SigmaShift 12 / 3, BasicGuider (CFG 1), DWD Decode for the pixels and the
H3 audio VAE for the sound.

**Only one adapter loader.** ComfyUI-piFlow's own workflow loads both the 2- and the 4-step adapter and switches between them.
On the 3060 that made a 2-step run take 95 s instead of 47 s (both adapters get loaded), so this workflow has one loader and a
Steps setting; pick the 4-step file there if you want 4 steps.

## Measured on the RTX 3060

RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0, `--use-ck-attention`, the H3 files already in RAM from the job before
(the adapter loads from a hard disk). One run each, 5 s clips. VRAM: whole GPU, highest `nvidia-smi` reading per second while
the job ran; RAM: the ComfyUI process.

| Run (v1.0.0, this file) | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|
| Text to video, defaults | 864x480, 124 frames | 56.8 s | 11,305 MiB | 19.4 GB |
| Start frame | 864x480, 124 frames | 58.5 s | 11,295 MiB | 18.8 GB |
| Start + end frame | 864x480, 124 frames | 59.9 s | 11,308 MiB | 18.4 GB |
| Text to video, Megapixels 0.9 | 1280x736, 124 frames | 113.9 s | 11,426 MiB | 20.3 GB |
| Text to video + the 2x node | 864x480 + 1728x960 | 81.8 s | 11,419 MiB | 20.8 GB |

Before this file existed the same recipe ran in ComfyUI-piFlow's workflow (one adapter loaded): 40.7 to 47.4 s at 864x480,
112 s at 1280x736, 272 s at 1664x928 (1.5 MP, the ComfyUI process peaked at 22.4 GB RAM), and 109 to 120 s with 4 steps.
In the same tests MiniMax H3 Ultimate v2.5.0 (H3 + fl2v turbo v1.2, 8 steps) took 152 s at 864x480 and 392 s at 1280x736.

One run with the 864x480 defaults took 613 s while a game was running on the same PC (about 10 GB of RAM and part of the
GPU in use). With less free RAM the 21 GB model is read from disk on every step.

## Required models
See [downloads.md](downloads.md): every file name was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← minimax_h3_fl2va_pruned_int8_convrot.safetensors   (21.0 GB)
├── loras/             ← pi_h3_2step_dwd_adapter_int8_convrot.safetensors   (2.2 GB)
├── text_encoders/     ← qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors       (15.7 GB)
└── vae/               ← minimax_h3_video_vae_int8_convrot.safetensors      (2.8 GB)
                       ← minimax_h3_audio_vae_fp32.safetensors              (0.6 GB)
```

## Required custom nodes
[ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) by Lakonik (Apache-2.0), tested at commit `4355cc4`:
`Load LakonLab Adapter`, `pi-Flow Scheduler`, `DWD Decode`. Everything else is core ComfyUI 0.47: LoadImage, SaveVideo,
UNETLoader, CLIPLoader, VAELoader, MiniMaxH3SigmaShift, BlockSparseAttention, MiniMaxH3ImageToVideo, RandomNoise,
KSamplerSelect, BasicGuider, SamplerCustomAdvanced, VAEDecodeAudio, CreateVideo, ResolutionSelector, ImageScaleToTotalPixels,
GetImageSize, ImageScale, ComfySwitchNode, ComfyMathExpression and the Primitive nodes; RelayVSRConditioning, KSampler and
VSRDecode in the 2x node.

## Known limits
- One prompt and seed per setting was run; quality was judged from frames, not scored.
- Lengths over 5 s, the 4-step file in this workflow, and the sparse-attention switch were not run in this file (they were
  run in ComfyUI-piFlow's own workflow, see above).
- The pi-H3 adapters are trained on the FL2VA model: no references (R2V). For references use MiniMax H3 Ultimate.

## Source
`source/make_v1.py` builds the workflow (one node, from a flat graph). `source/measured.json` has the logged runs.

## Credits & license
- pi-H3 by Hansheng Chen, Shengqu Cai, Jiaming Song, Gordon Wetzstein, Xinchen Yan and Leonidas Guibas
  ([Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3), [blog](https://hanshengchen.com/blog/pi-h3/)); ComfyUI nodes by Lakonik
- MiniMax H3 by MiniMax, ComfyUI files by [Comfy-Org](https://huggingface.co/Comfy-Org/MiniMax-H3) (MiniMax H3 Community License)
- RelayVSR: [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) (Apache-2.0)

Workflow: MIT, by **the_frizzy1** · [YouTube](https://www.youtube.com/@the_frizzy1)
