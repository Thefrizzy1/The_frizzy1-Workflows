# The_frizzy1 — Z-Image Turbo · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Z-Image Turbo text to image in 8 steps (about 5.5 s for 1024x1024 on the lab card), with an optional 2K upscale pass behind one switch. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Z-Image (Z-Image-Turbo by Tongyi-MAI, 6B, step-distilled) |
| **Tasks** | Text → Image, optional 2x upscale with a detail pass |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Z-Image-Turbo: [Apache-2.0](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) · RealESRGAN x4plus: BSD-3-Clause |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="36%" alt="Z-Image Turbo, 1024x1024, 8 steps, default settings">
  <img src="samples/sample-2.webp" width="60%" alt="Z-Image Turbo, 16:9 with 2K upscale on, 2720x1536">
</p>

<sub>Left: the default settings and prompt (1024x1024, 8 steps, seed 2012027), 6.9 s after the models were unloaded. Right: a watercolour village prompt with Shape 16:9 and 2K upscale on (1360x768 sampled, saved at 2720x1536), 34.7 s.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI 0.45.3"></p>

## Overview
This is the plain text-to-image version, next to the GGUF workflow ([z-image/turbo](../turbo), which needs custom nodes) and the core-node ControlNet workflow ([z-image/turbo-controlnet-12gb](../turbo-controlnet-12gb), same three model files). It loads the Comfy-Org int8 file with core nodes only. It is built from ComfyUI's built-in template `image_z_image_turbo_int8`, rebuilt without the subgraph: six numbered groups, the everyday inputs in group 1 (upscale detail is the denoise box in group 5), and two notes (How to use, Downloads + requirements). The sampling settings are the template's: res_multistep / simple, 8 steps, CFG 1, flow shift 3, an empty (zeroed) negative. Group 5 adds the 2K upscale pass from the built-in `utility_z_image_turbo_2k_upscaler` template (RealESRGAN x4, scale back to 2x, 5 steps dpmpp_2m_sde / beta at denoise 0.33). It sits behind a switch and runs only when the switch is on.

What differs from the templates: the fixed 1024x1024 size is now a Size input (shape + megapixels), seed and steps are group 1 inputs (seed 2012027 on `fixed`), there is a Pictures per run input, the upscaler works on the picture just made (not on a loaded picture) and uses the same prompt, pictures go to `output/Z-Image-Turbo/`, and the template notes became the two house notes.

## Capabilities
- Text to image at 1024x1024 by default. 1:1 (1024x1024), 16:9 (1360x768) and 2:3 (832x1248) were run.
- Text in quotes in the prompt came out right on the pictures checked: "ALMA" on 5 seeds, "NORDHEIM" on 1.
- 2K upscale on: 1024x1024 becomes 2048x2048, 16:9 becomes 2720x1536, with more skin, fabric and wood detail than the 1 MP picture.
- No negative prompt: Turbo is distilled to run at CFG 1, where a negative prompt does nothing.
- Colour-coded groups: your inputs (green) · models (blue) · prompt (purple) · sampling (orange) · 2K upscale (teal) · save (amber).

## Hardware & VRAM
All numbers come from one machine: RTX PRO 4000 Blackwell 24 GB, ComfyUI 0.45.3. It is not a 12 GB card. VRAM is the whole GPU (every program), read from ComfyUI's `/system_stats` once per second, in GiB (MiB / 1024). Before each budget run, 1.1 GiB was already used by other programs.

| Run | Whole-GPU peak | ComfyUI RAM (RSS) | Time |
|---|---|---|---|
| Lab ComfyUI, no limit, 1 MP (11 runs) | 11.9 to 12.4 GiB | 2.7 to 3.9 GiB | 4.2 to 11.4 s |
| Lab ComfyUI, no limit, 2K upscale on (5 runs) | 12.3 to 16.1 GiB | 3.9 to 4.0 GiB | 22.1 to 34.7 s |
| Second ComfyUI, 12 GiB budget (`--reserve-vram 11.42`), both samples | 12.3 / 12.5 GiB | 2.6 / 3.8 GiB | 7.7 / 35.3 s |
| Second ComfyUI, 10 GiB budget (`--reserve-vram 13.42`), both samples | 10.9 / 10.8 GiB | 2.6 / 3.7 GiB | 7.9 / 35.4 s |
| Second ComfyUI, 8 GiB budget (`--reserve-vram 15.42`), both samples | 8.8 / 8.7 GiB | 2.6 / 3.7 GiB | 7.8 / 35.6 s |

- ComfyUI fills the room it is given, so the runs with no limit say nothing about what a 12 GB card needs.
- In all three budgets both samples came out pixel-identical to the runs with no limit (largest pixel difference 0) at about the same speed.
- **Not verified on a 12 GB card.** A budget on a 24 GB card is not a 12 GB card: the driver, the rest of the system and other programs differ. In the 12 GiB budget run ComfyUI itself peaked at about 11.4 GiB; 1.1 GiB more was other programs. The 8 GiB budget run (8.8 GiB for the whole card, same pictures, same speed) is the evidence that it fits 12 GB.
- `nvidia-smi` is broken on the lab server tonight (driver/library mismatch), so VRAM comes from `/system_stats`.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← z_image_turbo_int8_convrot.safetensors
├── text_encoders/     ← qwen_3_4b_fp8_mixed.safetensors
├── vae/               ← ae.safetensors
└── upscale_models/    ← RealESRGAN_x4plus.safetensors
```

The upscaler file is needed even if you never switch 2K upscale on: ComfyUI checks every loader before a run.

## Required custom nodes
None. Run on ComfyUI **0.45.3** only; older versions were not tested.

Core nodes used: UNETLoader, CLIPLoader (type `lumina2`), VAELoader, UpscaleModelLoader, CLIPTextEncode, ConditioningZeroOut, ModelSamplingAuraFlow, ResolutionSelector, EmptySD3LatentImage, KSampler (x2), VAEDecode (x2), ImageUpscaleWithModel, ImageScaleBy, VAEEncode, ComfySwitchNode, SaveImage, PrimitiveStringMultiline, PrimitiveInt, PrimitiveBoolean, and MarkdownNote (the frontend's note node, not in `/object_info`). Every backend node's module in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras`, and none is marked deprecated.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the tested version).
2. Download the four files ([downloads.md](downloads.md), or the Downloads note inside the workflow), 12.24 GB together. If you run Z-Image (base) with core nodes you already have the text encoder and the VAE.
3. Load `The_frizzy1_z-image-turbo-12gb_v1.0.0.json`, write your prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Size | 1:1, megapixels 1 (1024x1024) | 16:9 gives 1360x768, 2:3 gives 832x1248 |
| Steps | 8 | template value (the authors use 9 scheduler steps = 8 model passes). 6 took 4.2 s, 12 took 7.9 s; on two seeds both looked close to 8 |
| CFG | 1 | fixed in the Sampling node; the authors say guidance should be 0 for Turbo, which is CFG 1 in ComfyUI |
| Sampler | res_multistep / simple, flow shift 3 | template values; others were not tested |
| 2K upscale | off | on adds about 29 s |
| Upscale detail (denoise) | 0.33 | the upscaler template's value, in the **denoise** box of the **Detail pass** node (group 5). 0.20 and 0.35 were run on one picture; all clean, the differences are small |
| Pictures per run | 1 | 2 took 11.4 s; more was not tested |

## Inputs / Outputs
- **Inputs:** a text prompt. No picture, video or audio input.
- **Outputs:** a PNG in `output/Z-Image-Turbo/` (1 MP, or 2x the size with 2K upscale on).

## Performance
On the machine above, times from ComfyUI's "Prompt executed in" line. 16 runs on the lab ComfyUI plus 6 in the budgets, all through the API.

| Settings | Time | Runs |
|---|---|---|
| 1 MP, 8 steps, first run (models loading) | 7.6 s | 1 |
| 1 MP, 8 steps, right after unloading the models | 6.9 s | 1 |
| 1 MP, 8 steps, models loaded (1:1, 16:9, 2:3) | 5.4 to 5.8 s | 4 |
| 1 MP, 6 steps / 12 steps | 4.2 to 4.3 s / 7.8 to 7.9 s | 2 / 2 |
| 2 pictures per run | 11.4 s | 1 |
| 2K upscale on, whole run | 34.5 to 34.7 s | 2 |
| 2K upscale on, upscale pass only (1 MP picture reused) | 22.1 to 22.4 s | 2 |
| Both samples in 12 / 10 / 8 GiB budgets (fresh second ComfyUI) | 7.7 to 7.9 s / 35.3 to 35.6 s | 6 |

The model files were in the disk cache; a load from a cold disk was not timed. RTX 3060 12 GB: Not verified.

## Known issues
- **The seed is fixed:** the Seed input is on `fixed` (2012027), so the first Run gives the left picture above. Pressing Run again with nothing changed does nothing (ComfyUI reuses the result): type a new seed, or set "control after generate" to `randomize`.
- **Upscale detail is not in group 1:** a group 1 number box would round 0.33 to 0.3 and only step by 0.1, so the value stays in the **denoise** box of the **Detail pass** node in group 5.
- **The 2K pass is slow for what it is:** about 22 s of the 35 s, against 5.5 s for the picture itself. The RealESRGAN x4 step makes a 16 MP picture before it is scaled back to 2x, and the 5-step detail pass runs at 4 MP; how the 22 s splits between them was not timed.
- **Few pictures were looked at:** 16 different pictures in all (5 seeds of the default prompt, one portrait, one village at 1 MP and 2K, the step and denoise tests), as contact sheets plus 2x crops of the face and the sign. Hands, groups of people and long text were not tested.
- **App mode was opened, not run:** in a headless browser on ComfyUI 0.45.3 (frontend 1.57.6) App mode listed the seven inputs with their labels, and the prompt the browser builds from the file has the same nodes and inputs as the one sent through the API. Run was not clicked there.
- Not tested: the bf16 model and full text encoder of the other template, the nvfp4 model and fp4 text encoder, the distill patch LoRA in the Comfy-Org repo, LoRAs, other samplers / shift / CFG, and more than 2 pictures per run.
- The prompts are my own; the lab's standard `prompts.json` was not in the inputs folder. Reddit could not be read tonight (search returned "resource not found"), so no user reports went into the settings.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Z-Image Turbo GGUF (4 GB, custom nodes)](../turbo) · [Z-Image Turbo ControlNet · 12 GB](../turbo-controlnet-12gb) · [Chroma1-HD](../../chroma/chroma) · [SDXL](../../sdxl/sdxl)
