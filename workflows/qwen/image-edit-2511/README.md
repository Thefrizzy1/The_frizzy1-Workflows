# The_frizzy1 — Qwen-Image-Edit 2511 v1.0.0

> Edit a picture with a written instruction, or combine up to three pictures, with Qwen-Image-Edit 2511. Core ComfyUI nodes only, Apache-2.0 model, 4-step Lightning switch.

| | |
|---|---|
| **Model family** | Qwen-Image-Edit 2511 (Qwen, December 2025) |
| **Tasks** | Image edit · multi-image edit (up to 3 pictures) |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 (frontend 1.57.6) · 2026-12-13 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | Not published |
| **License** | Workflow: MIT · Qwen-Image-Edit 2511 and the lightx2v Lightning LoRA: Apache-2.0 (their Hugging Face pages) · the Comfy-Org repackaged files are tagged Apache-2.0 |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="62%" alt="Swim cap replaced by a straw hat, 1360x768, 4 steps">
  <img src="samples/sample-2.webp" width="26%" alt="Two pictures combined: the man holds the bottle, 768x1360, 4 steps">
</p>

<sub>Left: `h3_frame_ref_1.png` with "Replace the white swim cap with a wide-brimmed straw hat with a red ribbon. Keep her face, her pose, the green apple and the blue background exactly the same.", seed 13122026, Lightning on, 12 s. Right: two pictures (`ref_doll_realistic.png` + `ComfyUI_00048_.png`) with "The man from picture 1 holds the bottle from picture 2 in his right hand and looks at it. Keep his clothes and the street behind him.", same seed, Lightning on, 21 s. These are not the file's defaults: the file opens with `example.png` and an instruction written for it, so the samples need the pictures and instructions named here. The source pictures, from the lab's standard inputs:</sub>

<p align="center"><img src="samples/inputs.webp" width="70%" alt="The three source pictures"></p>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI"></p>

## Overview
Built from ComfyUI's built-in template `image_qwen_image_edit_2511_int8` and laid out like the [FireRed Image Edit 1.1](../../firered/image-edit-1.1) workflow: numbered groups, every input you change in group 1, notes inside. What differs from the template: the template's subgraph is opened up into groups; Lightning (4 steps, the template's own LoRA) is on by default instead of off; the pictures are resized (sides a multiple of 16, megapixels as an input) and encoded in the graph instead of inside the text encoder node and `FluxKontextImageScale`; pictures 2 and 3 have their own on/off inputs; the two "Edit Model Reference Method" nodes are left out (same picture with and without them, pixel for pixel, one test); a plain Save Image node instead of the template's Save Image (Advanced).

## Capabilities
- `The_frizzy1_qwen-image-edit-2511_v1.0.0.json`: one picture plus an instruction gives an edited picture of the same shape, about 1 megapixel by default.
- Picture 2 and Picture 3 are optional, each with its own on/off input in group 1.
- Lightning on: 4 steps, CFG 1, with `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16`. Lightning off: 40 steps, CFG 4, no LoRA (the template's settings). One input switches model, steps and CFG together.
- euler / simple, shift 3.1, CFGNorm 1, as in the template.
- Colour-coded groups: your inputs (green) · models (blue) · pictures (teal) · prompt (purple) · Lightning switch (grey-blue) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, ComfyUI 0.45.3. It is not a 12 GB card.

| ComfyUI's VRAM budget | Whole-GPU peak | ComfyUI process RAM | Time, one picture / two pictures |
|---|---|---|---|
| no limit (21 runs) | 20.9 to 22.8 GiB | 3.0 to 3.3 GiB | 11 to 15 s / 21 s |
| 12 GiB (`--reserve-vram 11.42`, second instance, no custom nodes) | 12.9 GiB | 11.1 to 11.5 GiB | 18 s / 22 s |
| 10 GiB (`--reserve-vram 13.42`, same) | 10.9 to 11.0 GiB | 13.1 to 13.5 GiB | 19 s / 23 s |

- **Not verified on 12 GB.** The budget runs are on the 24 GB card. They show the workflow still runs, at nearly the same speed, when ComfyUI is told to leave half the card free; a real 12 GB card was not used.
- The whole-GPU figure counts every program on the card: 1.1 GiB was already in use before the first budget run started. In the 12 GiB budget the card went to 12.9 GiB, which is more than a 12 GB card has.
- The two sample pictures came out pixel-identical in both budgets and without a limit.
- With less VRAM ComfyUI keeps more of the 20.5 GB model in system RAM (the RAM column). The test machine has 64 GB; a machine with less was not tried.
- Peak VRAM is `vram_total - vram_free` from ComfyUI's `/system_stats`, polled once per second, MiB / 1024. A 1 s poll can miss a short spike.
- The one-picture time in each budget row is the first run after a start, so it includes loading the models.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← qwen_image_edit_2511_int8_convrot.safetensors                  (20.5 GB)
├── text_encoders/      ← qwen_2.5_vl_7b_fp8_scaled.safetensors                          (9.4 GB)
├── vae/                ← qwen_image_vae.safetensors                                     (0.25 GB)
└── loras/              ← Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors    (0.85 GB)
```

About 31.0 GB. The text encoder and VAE are the Qwen Image files that [Qwen Image & Edit 2509](../image-edit-2509) and [FireRed Image Edit 1.1](../../firered/image-edit-1.1) also load.

## Required custom nodes
None. Run on ComfyUI 0.45.3 only; older versions were not tested.

Core nodes used (19, plus the frontend's MarkdownNote for the notes): CFGNorm, CLIPLoader, ComfySwitchNode, ImageScaleToTotalPixels, KSampler, LoadImage, LoraLoaderModelOnly, ModelSamplingAuraFlow, PrimitiveBoolean, PrimitiveFloat, PrimitiveInt, PrimitiveStringMultiline, ReferenceLatent, SaveImage, TextEncodeQwenImageEditPlus, UNETLoader, VAEDecode, VAEEncode, VAELoader. Each one's module in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras.*`, and the budget runs were made on an instance started with `--disable-all-custom-nodes`.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the version this was run on).
2. Download the four files ([downloads.md](downloads.md), or the Downloads note inside the workflow).
3. Load `The_frizzy1_qwen-image-edit-2511_v1.0.0.json`, load your picture in **Picture 1**, write the instruction, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Lightning | on | 4 steps, CFG 1. 11 to 15 s per picture on the test card |
| Lightning off | Steps 40, CFG 4 | template defaults, 3 min 9 s (one run). 20 steps: 97 to 98 s (two runs) |
| Megapixels | 1 | sets picture 1 and the result; pictures 2 and 3 are always 1 megapixel. 2 was run once (1776x1184, 30 s) |
| Sampler / scheduler / shift | euler / simple / 3.1 | from the template. res_multistep / beta was run once and looked the same |
| Picture 2, Picture 3 | off | turn on only with a picture loaded |
| Seed | changes every run | set "control after generate" to fixed to keep a picture |

## Inputs / Outputs
- **Inputs:** one picture and an instruction; optionally a second and third picture. Lightning, megapixels, steps, CFG and seed are in group 1 too. The file opens with `example.png` (ships with ComfyUI) in all three loaders and a watercolour instruction written for that picture.
- **Outputs:** a PNG in `output/QwenEdit2511/`, the shape of Picture 1 with sides rounded to a multiple of 16 (a 1368x768 picture gave 1360x768, a 1776x1184 picture 1248x832).

## Performance
On the machine above, no VRAM limit, model files already in the disk cache. One run each unless noted.

| Run | Settings | Time | Peak VRAM (whole GPU) |
|---|---|---|---|
| One picture, first run with model load | 1024x1024, Lightning on | 15 s | 22.0 GiB |
| One picture, models loaded | 1024x1024, 1360x768 or 1248x832, Lightning on (6 runs) | 11 to 13 s | 22.2 to 22.8 GiB |
| Two pictures | 768x1360, Lightning on | 21 s | 22.8 GiB |
| Three pictures | 768x1360, Lightning on | 30 s | 22.7 GiB |
| One picture, 2 megapixels | 1776x1184, Lightning on | 30 s | 21.3 GiB |
| One picture, Lightning off, 20 steps | 1248x832 and 1360x768 (2 runs) | 97 to 98 s | 22.8 GiB |
| One picture, Lightning off, 40 steps | 1248x832, CFG 4 | 3 min 9 s | 21.1 GiB |
| One picture, fp8 model file instead of int8 | 1248x832, Lightning on (2 runs) | 22 s, then 18 s | 21.0 to 22.2 GiB |

RTX 3060 12 GB: Not verified.

## Known issues
- **Dotted texture on fine detail:** in the forest tests (`klein_ref_autumn_forest.jpg` to winter, and to sunset) the trees show a fine dotted, halftone-like texture when the picture is enlarged. It is easy to miss at normal size.

  <img src="samples/known-issue-dots.webp" width="40%" alt="2x enlarged crop of the forest-to-winter result with the dotted texture">

  It was there in every forest run: Lightning on (two seeds), Lightning off at 20 and at 40 steps, res_multistep / beta, the fp8 model file, the template's own wiring, and two ideas from Reddit (no picture in the text encoder; the reference added twice). At 2 megapixels it was weaker. A VAE-only round trip of the same picture was clean, so it comes from the model, not from the VAE or the Lightning LoRA. The hat, sun-hat and two-picture bottle results (flat or blurred backgrounds) did not show it in crops enlarged 2x and 4x. The watercolour result of the default `example.png` shows a faint version of it in the flat sky at 4x; at 2x it is easy to take for paper grain. Qwen Image users report the same pattern ([r/StableDiffusion](https://www.reddit.com/r/StableDiffusion/comments/1oytasv/get_rid_of_the_halftone_pattern_in_qwen_imageqwen/), [r/comfyui](https://www.reddit.com/r/comfyui/comments/1q8do8b/noiselike_artifacts_pattern_on_qwenimageedit2511/)); the fix named there needs a custom node and was not tried.
- **Three pictures:** in the one three-picture run the man held the bottle and stood in a forest, but a green summer forest, not the autumn hillside of picture 3. The two-picture run did what was asked.
- **Lightning off changed more:** at 20 steps without Lightning the hat's ribbon hung down over her shoulder, which the Lightning result did not do (one run each). Lightning off was not compared further.
- **Picture 3 without Picture 2** was not tested. Use Picture 2 first.
- **All three picture loaders must point at an existing file**, the optional ones even when switched off. They are set to `example.png`, which ships with ComfyUI.
- **The Lightning LoRA is a required download** even with Lightning off: ComfyUI checks every file named in the graph.
- **Seed:** the Seed input changes after every run. Set it to fixed to repeat a picture.
- **Edge wrap not re-tested:** the pictures are resized to multiples of 16 because the FireRed build (same node family) got a wrapped edge strip with the template wiring. Whether this model's template has that problem was not tested; the one template-wiring run here (1248x832) was only checked for the dotted texture.
- The instructions are my own: the lab's standard `prompts.json` was not in the inputs folder.
- App mode was opened and looked at (11 inputs with labels) but no run was started from it. The browser checks used frontend 1.57.6, older than the 1.58.5 that ComfyUI 0.45.3 asks for.
- Text rendering, the 8-step Lightning LoRA and the 40.9 GB bf16 model file were not tested.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Qwen Image & Edit 2509](../image-edit-2509) (GGUF, custom nodes, 4 GB+) · [Qwen Image 2.1 Ultimate · 12 GB](../image-2.1-ultimate-12gb) · [FireRed Image Edit 1.1](../../firered/image-edit-1.1) · [Qwen-Image-Layered](../image-layered)
