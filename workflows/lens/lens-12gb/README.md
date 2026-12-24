# The_frizzy1 — Lens + Lens Turbo · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Text to image up to 1440x1440 with Microsoft's Lens (3.8B, MIT): a 4-step Turbo file and a 20-step file with a negative prompt. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Microsoft Lens and Lens Turbo |
| **Tasks** | T2I |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (ran inside 12, 10 and 8 GiB budgets on a 24 GB card, see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 (frontend 1.57.6) |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Lens and Lens Turbo: MIT ([microsoft/Lens](https://github.com/microsoft/Lens)), released by the authors "for research purposes only" · text encoder GPT-OSS 20B: Apache-2.0 |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="32%" alt="Lens Turbo: fox on a mossy rock next to a sign reading FOX TRAIL">
  <img src="samples/sample-2.webp" width="32%" alt="Lens, 20 steps: the same prompt and seed">
  <img src="samples/sample-3.webp" width="32%" alt="Lens Turbo, 16:9: alpine lake with a red rowing boat">
</p>

<sub>Left: the Turbo file as shipped, 1440x1440, 4 steps, 5 s with the models loaded. Middle: the Lens file as shipped, same prompt and seed, 20 steps, 36 s. Right: the Turbo file with shape 16:9 (1920x1088) and a lake prompt, 5 s. All three use seed 6122026 and the mxfp8 files.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="Lens Turbo workflow open in ComfyUI"></p>
<p align="center"><img src="samples/workflow-lens.png" width="96%" alt="Lens workflow open in ComfyUI"></p>

## Overview
Two files built from ComfyUI's templates `image_lens_turbo_t2i` and `image_lens_t2i`, taken out of their subgraphs: numbered groups, every input you change in group 1, two notes inside. Both load the smaller mxfp8 model files (5.56 GB) instead of the templates' bf16 files (8.21 GB). Lens is small and fast, and it spelled a two-word sign correctly on most seeds; the text encoder is the big part (13.24 GB).

## Capabilities
- `The_frizzy1_lens-turbo-12gb_v1.0.0.json`: Lens Turbo, 4 steps, CFG 1. No negative prompt (CFG 1 does not use one).
- `The_frizzy1_lens-12gb_v1.0.0.json`: Lens, 20 steps, CFG 5, with a "Things to avoid" box.
- Shapes from the list, 1.98 megapixels by default (1:1 = 1440x1440, 16:9 = 1920x1088, 9:16 = 1088x1920), sides a multiple of 16. 1 megapixel gives 1024x1024.
- App mode shows only the group 1 inputs.

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB. It is not a 12 GB card. `nvidia-smi` was broken on it tonight, so peak VRAM is the highest whole-GPU reading of ComfyUI's `/system_stats` (total minus free, every program on the card), sampled once per second, MiB / 1024. RAM is the ComfyUI process (RSS).

| ComfyUI started with | Turbo, first run (models loading) | Turbo 16:9, models loaded | Lens, 20 steps |
|---|---|---|---|
| no limit | 18.5 GiB / 9.3 GiB RAM / 9 s | 19.5 GiB / 9.3 GiB / 5 s | 18.8 GiB / 9.3 GiB / 36 s |
| a 12 GiB budget (`--reserve-vram 11.42`) | 13.2 GiB / 9.9 GiB / 9 s | 13.2 GiB / 10.0 GiB / 6 s | 13.1 GiB / 10.1 GiB / 37 s |
| a 10 GiB budget (`--reserve-vram 13.42`) | 11.1 GiB / 12.0 GiB / 10 s | 11.1 GiB / 11.9 GiB / 6 s | 11.2 GiB / 12.1 GiB / 37 s |
| an 8 GiB budget (`--reserve-vram 15.42`) | 9.2 GiB / 14.1 GiB / 10 s | 9.1 GiB / 14.2 GiB / 7 s | 9.1 GiB / 14.2 GiB / 37 s |

- **Not verified on 12 GB.** The budget runs used a second ComfyUI with `--disable-all-custom-nodes` on the same card. The pictures were pixel-identical in all four rows. 1.1 GiB of the card was already in use before the first budget run, and the whole-card peak was 1.1 to 1.2 GiB over each budget.
- ComfyUI fills the memory it finds, so the "no limit" row is not what the workflow needs.
- The smaller the VRAM budget, the more RAM the ComfyUI process used (10 → 14 GiB).
- The text encoder file is `nvfp4`. Whether it runs at the same speed on a card older than this one was not tested.

## Required models
See [downloads.md](downloads.md) for the full table with verified links. Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← lens_turbo_mxfp8.safetensors    (5.56 GB, Turbo file)
│                       ← lens_mxfp8.safetensors          (5.56 GB, Lens file)
├── text_encoders/      ← gpt_oss_20b_nvfp4.safetensors   (13.24 GB, both)
└── vae/                ← flux2-vae.safetensors           (0.34 GB, both)
```

19.13 GB for one file, 24.69 GB for both.

## Required custom nodes
None. Run on ComfyUI 0.45.3 only; older versions were not tested. Lens support came with [ComfyUI PR 14077](https://github.com/Comfy-Org/ComfyUI/pull/14077).

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the version this was run on).
2. Download the files ([downloads.md](downloads.md), or the Downloads note inside each workflow).
3. Load a workflow, write a prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Turbo steps / CFG | 4 / 1 | the authors' values. 8 steps took 8 s and CFG 2 took 8 s; neither was better on one seed |
| Lens steps / CFG | 20 / 5 | the authors' values |
| Megapixels | 1.98 | 1440x1440, the model's top size. 2.0 would give 1456x1456. 1.0 = 1024x1024, the authors' smaller size |
| Shape | 1:1 to 16:9 or 9:16 | the authors list 1:2 to 2:1; 21:9 is in the list but outside that and was not tested |
| Sampler / scheduler | euler / simple | template; others not tested |
| CFG norm | strength 1, `pre_cfg` off | template. `pre_cfg` on gave a similar, slightly softer picture on one seed of the Lens file |
| Seed | 6122026, fixed | type a new number for another take |

Changed from the templates: mxfp8 model files (templates: bf16); megapixels 1.98 with sides a multiple of 16 (templates: 2.0 and 8, which gives 1448x1448); seed fixed (templates: randomize); steps, CFG and the negative prompt moved to group 1; the two `a & -8` math nodes were left out because the size node already rounds.

## Inputs / Outputs
- **Inputs:** prompt, shape, megapixels, steps, CFG, seed. The Lens file also has "Things to avoid".
- **Outputs:** a PNG in `output/Lens/`.

## Performance
No VRAM limit, on the machine above. Times are from a script that polls once per second.

| Run | Settings | Time | Peak VRAM |
|---|---|---|---|
| Turbo, first run (models loading, files in the disk cache) | 1440x1440, 4 steps | 9 to 10 s | 18.5 to 19.5 GiB |
| Turbo, models loaded, 6 other seeds | 1440x1440, 4 steps | 5 s | 18.7 to 19.6 GiB |
| Turbo 16:9 and 9:16 | 1920x1088, 1088x1920 | 5 s | 18.7 to 19.6 GiB |
| Turbo, 1 megapixel | 1024x1024 | 2 s | 18.6 GiB |
| Turbo, bf16 file, 2 seeds | 1440x1440, 4 steps | 5 to 6 s | 21.3 to 22.0 GiB |
| Lens, 6 seeds | 1440x1440, 20 steps | 35 to 36 s | 18.8 to 19.6 GiB |
| Lens, short prompt, right after the bf16 file had been loaded | 1440x1440, 20 steps | 36 s | 21.0 GiB |
| Lens 16:9 | 1920x1088, 20 steps | 35 s | 19.6 GiB |
| Lens, 1 megapixel | 1024x1024, 20 steps | 14 s | 18.6 GiB |
| Lens, bf16 file (model loading included) | 1440x1440, 20 steps | 41 s | 22.0 GiB |

RTX 3060 12 GB: Not verified.

## Known issues
- **Spelling:** with the default prompt the sign read "FOX TRAIL" on 6 of 7 seeds with Turbo and 6 of 6 with Lens. Turbo seed 1 added a second plank reading "FOXiL". Only this one two-word sign was tested.
- **The 20-step file looks more painted:** at 2x, fur and moss from the Lens file are smoother than from the Turbo file. The bf16 file and `pre_cfg` on looked the same, so it is not the mxfp8 file.
- **mxfp8 against bf16:** same picture, small differences in detail (26 dB PSNR for Turbo, 30 dB for Lens, one seed each).
- **Negative prompt:** tested once on the Lens file. "A red fox in a forest" with "autumn, orange leaves, sunset, warm light" to avoid gave a green forest in place of a brown one. It does not remove something the prompt asks for.
- `CFG norm` shows a BETA badge in ComfyUI. It comes from the template.
- Reddit reports say faces that are not close-ups come out weak and painting styles lean towards semi-realism. People, faces and styles were not tested here.
- The prompts are my own: the lab's `prompts.json` is not in the inputs folder.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Z-Image Turbo GGUF](../../z-image/turbo) · [FLUX 3 Klein · 12 GB](../../flux/flux3-klein-12gb) · [Mage-Flow](../../mage/mage-flow) · [LongCat-Image · 12 GB](../../longcat/image-12gb)
