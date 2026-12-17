# The_frizzy1 — Z-Image Base · 12 GB v1.0.0

> Z-Image (the base model, not Turbo) text to image with a real CFG and a working negative prompt: three files, 25 steps, 1024x1024. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Z-Image (Tongyi-MAI, 6B, undistilled; the authors call it "Z-Image", ComfyUI's template "Z-Image-Base") |
| **Tasks** | Text → Image |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | Not published |
| **License** | Workflow: MIT · Z-Image: [Apache-2.0](https://huggingface.co/Tongyi-MAI/Z-Image) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="30%" alt="Z-Image base, 1024x1024, 25 steps, CFG 4">
  <img src="samples/sample-2.webp" width="46%" alt="Z-Image base, 1360x768, 25 steps, CFG 4">
  <img src="samples/sample-3.webp" width="20%" alt="Z-Image base, 832x1248, 25 steps, CFG 4">
</p>

<sub>Left: the default settings and prompt (1024x1024, 25 steps, CFG 4, seed 12122026), 33 s including the model load. Middle: a watercolor village prompt with Shape set to 16:9 (1360x768), seed 31415, 35 s. Right: a studio portrait prompt with Shape 2:3 (832x1248), seed 2718, 34 s. All three with an empty negative prompt.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI 0.45.3"></p>

## Overview
Z-Image is the undistilled base of the Z-Image family: slower than Z-Image Turbo (25 steps with CFG instead of 8 without), but with a negative prompt that works and more variety between seeds. This workflow is built from ComfyUI's built-in template `image_z_image_int8` and restructured: five numbered groups, every input you change in group 1, and two notes (How to use, Downloads + requirements). The model file and the sampling settings are the template's: `z_image_int8_convrot.safetensors`, res_multistep / simple, 25 steps, CFG 4, flow shift 3, empty negative prompt. What differs from the template: the text encoder is the fp8 file (5.63 GB) instead of the full one (8.04 GB), the template's size selector (shape + megapixels) is kept, but its `multiple` is 16 here instead of the template's 8, prompt, negative prompt, steps, CFG, seed and pictures per run are group 1 inputs, the picture is saved with SaveImage (PNG in `output/Z-Image/`) instead of the template's SaveImageAdvanced, the seed is fixed at 12122026 instead of random, the prompt is my own, and the subgraph is unpacked into a flat graph.

The repo's other Z-Image workflow, [Z-Image Turbo GGUF](../turbo), is the fast 4 GB one and needs two custom node packs. This one needs none.

## Capabilities
- Text to image at 1024x1024 by default; the Size input picks the shape. 1:1 (1024x1024), 16:9 (1360x768), 2:3 (832x1248) and 1:1 at 2 megapixels (1456x1456) were run.
- Real CFG (4), so the negative prompt works: "mist, fog, haze" gave a clear horizon with the default prompt, and "border, frame, black border" removed a thin black frame that seed 2 drew (one run each).
- Short words in quotes came out right in the pictures checked: "ALMA" on 4 seeds, "NORDHEIM" on 1.
- Colour-coded groups: your inputs (green) · models (blue) · prompt (purple) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, ComfyUI 0.45.3. It is not a 12 GB card. Peak VRAM is the whole card (every program on it) read from ComfyUI's `/system_stats` once per second, in GiB (MiB / 1024).

| Run | Whole-GPU peak | ComfyUI process RAM | Time |
|---|---|---|---|
| Lab ComfyUI, no VRAM limit, 1 megapixel (16 runs, 25 to 50 steps) | 12.2 to 12.5 GiB | 2.8 to 3.1 GiB | 32 to 35 s at 25 steps |
| Lab ComfyUI, no VRAM limit, two check runs of the final file: defaults / 2 pictures per run | 13.0 / 12.9 GiB | 3.0 / 3.1 GiB | 33 s / 66 s |
| Second ComfyUI, 12 GiB budget (`--reserve-vram 11.42`), samples 1 and 2 | 12.7 to 12.8 GiB | 2.6 to 2.8 GiB | 34 to 35 s |
| Second ComfyUI, 10 GiB budget (`--reserve-vram 13.42`), samples 1 and 2 | 11.1 to 11.2 GiB | 2.8 GiB | 34 to 36 s |
| Second ComfyUI, 8 GiB budget (`--reserve-vram 15.42`), samples 1 and 2 | 9.1 to 9.2 GiB | 2.8 to 2.9 GiB | 35 to 36 s |

- The budget rows include 1.1 GiB that was in use on the card before the second ComfyUI ran anything.
- In all three budgets the two pictures were pixel-identical to the unlimited runs.
- **Not verified on 12 GB.** A budget on a 24 GB card is not a 12 GB card: the rest of the system, the driver and other programs differ.
- The model file is the Comfy-Org int8 file (6.20 GB). With the template's full text encoder the card filled 19.7 GiB, with the bf16 model 22.6 GiB (one run each, nothing was unloaded in between, so these are not needs).

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← z_image_int8_convrot.safetensors
├── text_encoders/     ← qwen_3_4b_fp8_mixed.safetensors
└── vae/               ← ae.safetensors
```

## Required custom nodes
None. Run on ComfyUI **0.45.3** only; older versions were not tested.

Core nodes used: UNETLoader, CLIPLoader (type `lumina2`), VAELoader, ModelSamplingAuraFlow, CLIPTextEncode, ResolutionSelector, EmptySD3LatentImage, KSampler, VAEDecode, SaveImage, PrimitiveInt, PrimitiveFloat, PrimitiveStringMultiline, and MarkdownNote (the frontend's note node, not in `/object_info`). The module of each of the 13 backend nodes in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras`, and none is marked deprecated.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the tested version).
2. Download the three files ([downloads.md](downloads.md), or the Downloads note inside the workflow), 12.17 GB together.
3. Load `The_frizzy1_z-image-base-12gb_v1.0.0.json`, write your prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Size | 1:1, megapixels 1 (1024x1024) | 16:9 gives 1360x768, 2:3 gives 832x1248. The authors give 512x512 to 2048x2048; 2 megapixels (1456x1456) ran once, below 1 megapixel was not tested |
| Steps | 25 | template value. The authors give 28 to 50. 30 / 40 / 50 steps took 39 to 41 / 52 to 54 / 66 s. On the default seed they drew another composition than 25 steps (and agreed with each other), on seed 2 the same one as 25; no step count looked clearly better |
| CFG | 4 | template value; the authors give 3 to 5. 3 and 5 ran once each, both clean |
| Negative prompt | empty | template value. Use it for what you do not want (see Capabilities) |
| Sampler | res_multistep / simple | template value; other samplers were not tested |
| Flow shift | 3 | template value; other values were not tested |
| multiple (on the Size node) | 16 | not the template's value: the template's size selector has 8. 16 keeps both sides a multiple of 16 px; 8 and other values were not run in this graph |
| Pictures per run | 1 | template value (`batch_size` 1). 2 ran once: two different pictures in 66 s; more than 2 was not tested |

## Inputs / Outputs
- **Inputs:** a text prompt and an optional negative prompt. No picture, video or audio input.
- **Outputs:** a PNG in `output/Z-Image/`.

## Performance
On the machine above. Times are from sending the job to the finished file, all through the API, model files already in the disk cache.

| Settings | Time | Runs |
|---|---|---|
| 1024x1024, 25 steps, first run with the model load | 33 s | 1 |
| 1024x1024, 25 steps, models loaded (seeds, CFG 3 / 5, negative prompts) | 32 to 34 s | 5 |
| 1360x768 and 832x1248, 25 steps | 34 to 35 s | 2 |
| 30 steps (1024x1024, 1360x768, 832x1248) | 39 to 41 s | 5 |
| 40 steps / 50 steps, 1024x1024 | 52 to 54 s / 66 s | 2 / 1 |
| 1456x1456 (2 megapixels), 30 steps | 98 s | 1 |
| 1024x1024, 25 steps, 2 pictures per run | 66 s | 1 |
| Both samples in a 12 / 10 / 8 GiB budget (fresh second ComfyUI each) | 34 to 36 s | 6 |

The model load adds little: the first run and the loaded runs take the same time. Sampling 25 steps with CFG (two model passes per step) is most of it.

RTX 3060 12 GB: Not verified.

## Known issues
- **A thin black frame on some seeds:** seed 2 drew the default photo with a black line along the top and left edge, at 25, 30 and 40 steps → put `border, frame, black border` in the negative prompt (removed it in one run at 25 steps). The other five seeds looked at had no frame.
- **The default picture has the boat name twice:** at the default seed the boat is drawn with "ALMA" on two bows. Other seeds drew one boat.
- **More steps is not simply better:** see Recommended settings. Only two seeds were compared across step counts.
- **The seed is fixed:** the Seed input is on `fixed` (12122026), so the first Run gives the default picture above. Pressing Run again with nothing changed does nothing (ComfyUI reuses the result): type a new seed, or set "control after generate" to `randomize`.
- **Other files than the template's:** the fp8 text encoder drew the same picture as the template's full one with small differences (30.4 dB PSNR, 1 seed, 30 steps). The bf16 model drew a different composition from the same seed than the int8 file (1 seed, 30 steps); the two looked equally good, which is too little to rank them.
- **App mode was opened, not run:** in a headless browser on ComfyUI 0.45.3 (frontend 1.57.6) App mode listed the eight inputs with their labels, and the prompt the browser builds from the file is the same as the one sent through the API for sample 1. Run was not clicked there.
- **21 pictures were looked at** as downscaled sheets (plus one 3x crop of the village sign), not at full size: no grid or texture faults were seen. That is too few to say how often hands or anatomy go wrong.
- Not tested: LoRAs, ControlNet (Z-Image Fun), img2img, more than 2 pictures per run, other samplers / shift values, non-English prompts, the fp4 text encoder, long text in the picture.
- The prompts are my own; the lab's standard `prompts.json` was not in the inputs folder.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Z-Image Turbo GGUF](../turbo) · [Chroma1-HD](../../chroma/chroma) · [Qwen-Image 2.1 · 12 GB](../../qwen/image-2.1-12gb)
