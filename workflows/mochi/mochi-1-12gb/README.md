# The_frizzy1 — Mochi 1 Preview · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Genmo Mochi 1 Preview text to video at 848x480, 30 fps, with the fp8 files. Core ComfyUI nodes only, Apache-2.0 model.

| | |
|---|---|
| **Model family** | Mochi 1 Preview (Genmo, 10B parameters) |
| **Tasks** | Text → Video (1.2 s by default, 2 s tested, no sound) |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Mochi 1 Preview: Apache-2.0 (Genmo's [release post](https://www.genmo.ai/blog/mochi-1-a-new-sota-in-open-text-to-video): "personal and commercial use") · files from [Comfy-Org/Mochi-Preview](https://huggingface.co/Comfy-Org/Mochi-Preview), tagged Apache-2.0 |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="48%" alt="Fox in snow, 37 frames, the workflow's defaults">
  <img src="samples/sample-2.webp" width="48%" alt="Surfer in a wave, 61 frames">
</p>

<sub>Left: the workflow exactly as shipped (37 frames, seed 10122026). The prompt says the fox "trots"; in the clip it walks and then dives into the snow. Right: the surfer prompt, 61 frames, seed 7. Both 30 steps, CFG 4.5. The previews are 640 px wide; the full 848x480 clips are `samples/preview-1.mp4` and `samples/preview-2.mp4`.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow in ComfyUI"></p>

## Overview
Mochi 1 Preview is Genmo's open text-to-video model from October 2024: one 10B model, one T5-XXL text encoder, 848x480 at 30 fps. This is the ComfyUI example graph rebuilt in the house layout, loading the smaller fp8 files and decoding in tiles. It is an older model: clips are short and each one takes minutes, but the licence is Apache-2.0 and the motion in my two test clips is real motion, not a pan over a still.

## Capabilities
- Text to video, 848x480 (the only size the model was trained on), 30 fps, H.264 MP4, no sound.
- 37 frames (1.2 s) by default; 61 frames (2 s) also run. Longer clips were not tested (the authors' limit is 163 frames = 5.4 s).
- A negative prompt input ("Things to avoid"); empty in all my runs.
- Six inputs in group 1, the same six in App mode: prompt, things to avoid, frames, steps, CFG, seed.
- Colour-coded groups: your inputs (green) · models (blue) · prompt (purple) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine, 2026-12-10: RTX PRO 4000 Blackwell 24 GB, 64 GB RAM, ComfyUI 0.45.3. VRAM is the whole-GPU reading (every program on the card), polled once per second from ComfyUI's `/system_stats`, in GiB.

| Run | Frames | Time | Peak VRAM | ComfyUI RAM |
|---|---|---|---|---|
| No limit | 37 | 3 min 16 s | 19.3 GiB | 4.1 GiB |
| No limit | 61 | 5 min 58 s | 21.2 GiB | 4.3 GiB |
| 12 GiB budget (`--reserve-vram 11.42`) | 37 | 3 min 21 s | 13.0 GiB | 4.0 GiB |
| 12 GiB budget (`--reserve-vram 11.42`) | 61 | 6 min 07 s | 17.7 GiB (about 1 s, in the decode) | 4.2 GiB |

- **Not verified on 12 GB.** The budget runs are a second ComfyUI on the same 24 GB card, told to leave 11.42 GiB free. That is not a hard limit, and both peaks are above 12 GiB.
- 1.1 to 1.3 GiB of each budget reading was other programs on the card (the reading before each run started).
- In the budget, sampling sat at about 12.0 to 13.0 GiB. The 17.7 GiB at 61 frames is one reading during the tiled decode; at 37 frames the decode did not go above the sampling level. So 37 frames is the safer length on a 12 GB card.
- The budget runs gave the same clips as the unlimited runs, pixel for pixel, and took 5 and 9 s longer.
- With no limit ComfyUI fills the card, so 19.3 and 21.2 GiB are not what the model needs.
- The Comfy-Org repo has no GGUF or int8 Mochi files; fp8 scaled is the smallest.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← mochi_preview_fp8_scaled.safetensors   (10.03 GB)
├── text_encoders/      ← t5xxl_fp8_e4m3fn_scaled.safetensors    (5.16 GB)
└── vae/                ← mochi_vae.safetensors                  (0.92 GB)
```

## Required custom nodes
None. Run on core ComfyUI 0.45.3 only; older versions were not tested.

Core nodes used: UNETLoader, CLIPLoader, VAELoader, CLIPTextEncode, EmptyMochiLatentVideo, KSampler, VAEDecodeTiled, CreateVideo, SaveVideo, PrimitiveStringMultiline, PrimitiveInt, PrimitiveFloat, MarkdownNote. All were checked against `/object_info` of ComfyUI 0.45.3 (`python_module` is `nodes` or `comfy_extras.*`, none deprecated; MarkdownNote is a frontend node).

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (run here on 0.45.3).
2. Download the three files ([downloads.md](downloads.md), or the Downloads note inside the workflow).
3. Load `The_frizzy1_mochi-1-12gb_v1.0.0.json`, write a prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Size | 848x480 | on the Empty clip node in group 4; other sizes not tested |
| Frames | 37 | 61 also run; counts go up in steps of 6, a number in between is rounded down |
| Steps / CFG | 30 / 4.5 | the example graph's values; others not tested |
| Sampler / scheduler | euler / simple | the example graph's values |
| Tiled decode | 512 / 64 / 64 / 8 | leave `temporal_size` at 64, see Known issues |
| Frame rate | 30 fps | the authors' rate; the example graph saved at 24 |

## Inputs / Outputs
- **Inputs:** a text prompt (and an optional text of things to avoid). No picture, video or audio input.
- **Outputs:** an H.264 MP4, 848x480, 30 fps, no audio, in `output/Mochi/`.

## Performance
Both runs include loading the models; the 37-frame run was the first of the session.

| Settings | Sampling | Whole run |
|---|---|---|
| 37 frames, 30 steps | 6.2 s per step | 3 min 16 s |
| 61 frames, 30 steps | 11.1 s per step | 5 min 58 s |

The tiled decode of 61 frames alone took 22 s (a decode-only rerun). RTX 3060 12 GB: Not verified.

## Known issues
- **Plain VAE Decode ran out of memory at 61 frames on the 24 GB card.** ComfyUI then retried in tiles by itself (37 s for the decode instead of 22 s with the tiled node). That is why the workflow ships `VAEDecodeTiled`. No seam was visible at the tile border in a 2x crop of the surfer clip; there is no untiled decode of that clip to compare against.
- **The decode is the 12 GB risk for longer clips:** one 17.7 GiB reading at 61 frames in the 12 GiB budget. Lowering `temporal_size` to 32 is not a fix I would ship: the frame-to-frame change doubled where the time tiles meet (decode-only test on the surfer clip, against the 64 setting). Smaller `tile_size` values (384, 256) were decoded too, but their peaks were too short for the once-per-second reading, so no VRAM figure is given for them.
- **Short clips.** 2 s took 6 minutes on the test card; nothing longer was run.
- **The fox does not "trot"** as prompted: it walks, then dives into the snow. One seed.
- **fp8 only.** The bf16 model and fp16 text encoder of the example graph were not downloaded, so there is no quality comparison. Some Reddit users call fp8 softer than higher-precision files.
- The authors list their own limits: 480p only, warping with extreme motion, weak on cartoon styles. Not tested here.
- The prompts are my own: the lab's standard `prompts.json` was not in the inputs folder.
- Nobody watched the clips at full speed: they were checked as frame sheets, single frames and frame-difference numbers.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Kandinsky 5.0 Lite](../../kandinsky/kandinsky-5) · [LTX 2.5 Ultimate · 12 GB](../../ltx/ltx-2.5-ultimate-12gb) · [Wan 2.2 GGUF Low-VRAM](../../wan2.2/gguf-lowvram)
