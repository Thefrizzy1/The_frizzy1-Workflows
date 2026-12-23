# The_frizzy1 — FLUX.1 Krea [dev] · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Text to image with FLUX.1 Krea [dev], the FLUX.1 [dev] model retrained with Krea for a photo look: 20 steps at 1024x1024, fp8 files. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | FLUX.1 Krea [dev] (Black Forest Labs + Krea) |
| **Tasks** | T2I |
| **Workflow file** | `The_frizzy1_flux1-krea-dev-12gb_v1.0.0.json` |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (ran inside 12, 10 and 8 GiB budgets on a 24 GB card, see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 (frontend 1.57.6) |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · model: [FLUX.1 [dev] Non-Commercial License](https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev/blob/main/LICENSE.md) (non-commercial use of the model; read it for what you may do with the pictures) · text encoders: Apache-2.0 |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="30%" alt="Fox on a mossy rock next to a sign reading FOX TRAIL">
  <img src="samples/sample-2.webp" width="40%" alt="16:9: alpine lake with a red rowing boat">
  <img src="samples/sample-3.webp" width="20%" alt="2:3: woman in a green coat in a rainy street">
</p>

<sub>Left: the file as shipped, 1024x1024, 20 steps, guidance 4.5, 22 s on a first run. Middle: shape 16:9 (1360x768) with a lake prompt, 20 s. Right: shape 2:3 (832x1248) with a portrait prompt, 22 s on a first run. All three use seed 7122026.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI"></p>

## Overview
Built from ComfyUI's template `flux1_krea_dev`, taken out of its subgraph: numbered groups, every input you change in group 1, two notes inside. It loads the fp8 T5-XXL text encoder (5.16 GB) instead of the template's fp16 file (9.79 GB) and adds a Guidance input, set to the model card's 4.5. If you already run FLUX.1 [dev] in ComfyUI, the only new download is the 11.90 GB model file.

## Capabilities
- Text to image at 1 megapixel: 1:1 = 1024x1024, 16:9 = 1360x768, 2:3 = 832x1248, sides a multiple of 16.
- Steps, guidance and seed in group 1. No negative prompt: the model runs at CFG 1.
- App mode shows only the group 1 inputs.

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB. It is not a 12 GB card. Peak VRAM is the highest whole-GPU reading of ComfyUI's `/system_stats` (total minus free, every program on the card), sampled once per second, MiB / 1024. RAM is the ComfyUI process (RSS). Times are from a script that polls once per second.

| ComfyUI started with | Fox 1024x1024, first run (models loading) | Lake 1360x768, models loaded | Portrait 832x1248, first run |
|---|---|---|---|
| no limit | 17.2 GiB / 2.9 GiB RAM / 22 s | 17.1 GiB / 2.9 GiB / 20 s | 17.2 GiB / 2.9 GiB / 22 s |
| a 12 GiB budget (`--reserve-vram 11.42`) | 13.1 GiB / 2.7 GiB / 23 s | 13.2 GiB / 2.7 GiB / 21 s | 13.1 GiB / 2.2 GiB / 22 s |
| a 10 GiB budget (`--reserve-vram 13.42`) | 11.1 GiB / 4.3 GiB / 23 s | 11.0 GiB / 4.4 GiB / 21 s | 11.1 GiB / 4.4 GiB / 23 s |
| an 8 GiB budget (`--reserve-vram 15.42`) | 9.1 GiB / 6.2 GiB / 24 s | 8.8 GiB / 6.4 GiB / 22 s | 8.8 GiB / 6.4 GiB / 24 s |

- **Not verified on 12 GB.** The budget runs used a second ComfyUI with `--disable-all-custom-nodes` on the same card. The pictures were pixel-identical in all four rows. 1.1 GiB of the card was already in use before each first budget run, and the whole-card peak was 0.8 to 1.2 GiB over each budget.
- ComfyUI fills the memory it finds, so the "no limit" row is not what the workflow needs.
- "First run" had the model files in the disk cache. A load from a cold disk was not timed.
- The smaller the VRAM budget, the more RAM the ComfyUI process used (2.7 → 6.4 GiB).

## Required models
See [downloads.md](downloads.md) for the full table with verified links. Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← flux1-krea-dev_fp8_scaled.safetensors   (11.90 GB)
├── text_encoders/      ← clip_l.safetensors                      (0.25 GB)
│                       ← t5xxl_fp8_e4m3fn_scaled.safetensors     (5.16 GB)
└── vae/                ← ae.safetensors                          (0.34 GB)
```

17.65 GB in total. The last three are the FLUX.1 [dev] files.

## Required custom nodes
None. Run on ComfyUI 0.45.3 only; older versions were not tested.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the version this was run on).
2. Download the files ([downloads.md](downloads.md), or the Downloads note inside the workflow).
3. Load the workflow, write a prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Steps | 20 | the template's value. One try with 28 steps took 28 s instead of 20 s and drew the same picture with small changes |
| Guidance | 4.5 | the model card's value. The template has no guidance node, which is the same as 3.5 (identical pixels in a test) |
| CFG | 1 | template; fixed on the sampler in group 4. Higher values were not tested |
| Megapixels | 1.0 | 1024x1024. 0.25 (512x512) took 6 s, 2.0 (1456x1456) took 51 s; one seed each |
| Sampler / scheduler | euler / simple | template; others not tested |
| Seed | 7122026, fixed | type a new number for another take |

Changed from the template: T5-XXL fp8 scaled (template: fp16); a `FluxGuidance` node at 4.5 (template: none, which equals 3.5); size from a shape list at 1 megapixel with sides a multiple of 16 (template: width and height boxes, 1024x1024); seed fixed (template: randomize); prompt, steps and seed moved to group 1. Download links point at the repos' current names (`Comfy-Org/Flux-1-Krea-Dev`, `Comfy-Org/Lumina-Image-2`); the template's links redirect there.

## Inputs / Outputs
- **Inputs:** prompt, shape, megapixels, steps, guidance, seed.
- **Outputs:** a PNG in `output/FLUX1-Krea/`.

## Performance
No VRAM limit, on the machine above.

| Run | Settings | Time | Peak VRAM |
|---|---|---|---|
| First run (models loading, files in the disk cache), 3 runs | 1024x1024 or 832x1248, 20 steps | 21 to 22 s | 17.1 to 17.2 GiB |
| Models loaded, 12 runs over 6 seeds, guidance 3.5 and 4.5 | 1024x1024, 20 steps | 19 to 20 s | 17.1 to 17.2 GiB |
| 16:9 and 2:3, models loaded, 7 runs | 1360x768, 832x1248, 20 steps | 20 s | 17.1 to 17.2 GiB |
| 28 steps, 2 runs | 1024x1024 | 28 s | 17.2 GiB |
| 2 megapixels | 1456x1456, 20 steps | 51 s | 17.6 GiB |
| T5-XXL fp16 (encoder loading included) | 1024x1024, 20 steps | 22 s | 21.6 GiB |
| 0.25 megapixels, right after the fp16 encoder had been loaded | 512x512, 20 steps | 6 s | 20.5 GiB |

RTX 3060 12 GB: Not verified.

## Known issues
- **Spelling depends on guidance and seed:** with the default prompt the sign read "FOX TRAIL" on 6 of 6 seeds at guidance 4.5 and on 5 of 6 at 3.5 (the default seed drew broken letters in "FOX" at 3.5, at 20 and at 28 steps). Only this one two-word sign was tested.
- **"Freckles" came out as dense dark dots:** the first portrait prompt asked for freckles and got a face covered in dark red dots, at guidance 3.5 and 4.5 (one seed). The sample uses the prompt without that word.
- **Faces:** the portrait prompt was run on 2 seeds; both faces were clean. Hands, groups of people and art styles were not tested.
- **T5 fp8 against fp16:** same picture, small differences in detail (35.7 dB PSNR, one seed).
- **2 megapixels** drew one clean 1456x1456 picture on one seed; the model is trained around 1 megapixel, so other seeds and shapes may repeat subjects. Not tested further.
- Reddit and blog posts from 2025 agree with these settings (CFG 1, guidance around 3.5 to 4.5, 20 to 30 steps) and say FLUX.1 [dev] LoRAs work less well on Krea. LoRAs were not tested here.
- The prompts are my own: the lab's `prompts.json` is not in the inputs folder. The workflow uses none of the standard input files (text to image).

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Flux Kontext GGUF](../kontext) (FLUX.1 dev / schnell / Kontext on 4 GB, custom nodes) · [FLUX 3 Klein · 12 GB](../flux3-klein-12gb) · [Krea 2 Ultimate · 12 GB](../../krea/krea-2-ultimate-12gb) · [Z-Image Turbo GGUF](../../z-image/turbo)
