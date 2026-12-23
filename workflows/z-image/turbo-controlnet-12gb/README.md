# The_frizzy1 — Z-Image Turbo ControlNet · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Z-Image Turbo with the Fun ControlNet Union 2.1: a new picture from your prompt that keeps the outlines, pose or depth of a control picture. 8 steps, four files, core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Z-Image (Z-Image Turbo by Tongyi-MAI, 6B) + Z-Image-Turbo-Fun-Controlnet-Union 2.1 by alibaba-pai |
| **Tasks** | Picture + text → Image (ControlNet: edges, or a ready pose / depth / line picture) |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Z-Image Turbo: [Apache-2.0](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) · ControlNet: [Apache-2.0](https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="96%" alt="Left: the control photo. Right: the bronze statue Z-Image Turbo made from its edge lines">
</p>
<p align="center">
  <img src="samples/sample-2.webp" width="60%" alt="Left: the control picture. Right: the knight Z-Image Turbo made from its edge lines">
</p>

<sub>In both pictures the left half is the control picture and the right half the result. Top: `klein_ref_woman_hat.jpg` with a bronze-statue prompt, 1248x832, 7.8 s. Bottom: `ref_doll_realistic.png` with a knight prompt, 768x1360, 7.9 s. Both with the defaults: Find edges on, control strength 0.8, 8 steps, seed 14122026. The two prompts are printed below; they are not the workflow's default prompt, which is written for `example.png`.</sub>

<sub>Top prompt: "A weathered bronze statue of a woman in a wide-brimmed sun hat with a large bow, seen from behind over her bare shoulder, one hand raised to her chin, long hair down her back. The statue stands in a quiet museum hall with pale stone walls, lit by a soft spotlight from above, green patina in the folds, polished highlights on the hat brim. Museum photography, sharp detail."</sub>

<sub>Bottom prompt: "Full-body photo of a medieval knight in polished steel plate armour with a dark blue surcoat, standing relaxed with his hands at his sides in a castle courtyard at dusk. Burning torches on the grey stone walls behind him, wet cobblestones reflecting the firelight, cinematic lighting, sharp detail, 50mm lens."</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI 0.45.3"></p>

## Overview
Built from ComfyUI's built-in template `image_z_image_turbo_fun_union_controlnet` and restructured: six numbered groups, every input you change in group 1, and two notes (How to use, Downloads + requirements). The sampling settings are the template's: res_multistep / simple, 8 steps, CFG 1, flow shift 3, Canny thresholds 0.1 / 0.32. What differs from the template: it loads the int8 model and the fp8 text encoder (the template loads the bf16 model and the full text encoder); the ControlNet is the newer 2.1 lite file (2602, distilled for 8 steps) through the `ZImageFunControlnet` node; control strength is 0.8 (template: 1) and a group 1 input; a "Find edges" switch lets you feed a ready pose, depth or line picture; the control picture is resized to 1 megapixel in 16 px steps and the result takes its shape (the template makes a fixed-size latent from the unscaled picture, with a bypassed 1024 px limit node); seed and steps are group 1 inputs; pictures go to `output/Z-Image/`.

The repo's other Z-Image folder, [Z-Image Turbo GGUF](../turbo), is plain text to image and needs two custom node packs. This one needs none.

## Capabilities
- Keeps the outlines of any photo or drawing and redraws it from the prompt (Find edges on). Run on three pictures: a child's drawing, a photo, a full-body figure.
- Takes a ready control picture as it is (Find edges off). Run with the authors' example pose picture and depth picture.
- The result has the shape of the control picture at about 1 megapixel; 2 megapixels was run once.
- Not in this workflow: inpainting (the ControlNet and the core node support it), a pose or depth detector (core has no small one; make the map elsewhere and load it), the Tile ControlNet.
- Colour-coded groups: your inputs (green) · models (blue) · control picture (dark blue) · prompt (purple) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, ComfyUI 0.45.3. It is not a 12 GB card. VRAM is the whole-GPU figure (`vram_total - vram_free` from ComfyUI's `/system_stats`, once per second, every program on the card), in GiB (MiB / 1024). About 1.1 GiB was in use on the card before the first budget run.

| Run | Whole-GPU peak | ComfyUI process RAM |
|---|---|---|
| Lab ComfyUI, no VRAM limit, lite ControlNet | 14.1 to 14.2 GiB | 4.2 to 4.3 GiB |
| Lab ComfyUI, no VRAM limit, a run right after the full ControlNet was used | 18.3 GiB | 6.2 GiB |
| Second ComfyUI, 12 GiB budget (`--reserve-vram 11.42`) | 12.8 to 13.0 GiB | 3.9 to 4.0 GiB |
| Second ComfyUI, 10 GiB budget (`--reserve-vram 13.42`) | 10.8 to 11.1 GiB | 3.9 to 4.0 GiB |

- ComfyUI fills the room it is given, so the unlimited numbers say nothing about what a 12 GB card needs.
- In both budgets the two sample prompts took 8.6 to 10.2 s (the first of each pair includes the model load) and gave pixel-identical pictures to the unlimited runs.
- **Not verified on 12 GB.** A budget on a 24 GB card is not a 12 GB card, and the 12 GiB budget peaked above 12 GiB.
- The 1 Hz reading can miss a short spike in an 8 s run.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← z_image_turbo_int8_convrot.safetensors
├── text_encoders/     ← qwen_3_4b_fp8_mixed.safetensors
├── vae/               ← ae.safetensors
└── model_patches/     ← Z-Image-Turbo-Fun-Controlnet-Union-2.1-lite-2602-8steps.safetensors
```

## Required custom nodes
None. Run on ComfyUI **0.45.3** only; older versions were not tested (Z-Image Fun ControlNet support came in with ComfyUI PR #11062, the `ZImageFunControlnet` node with PR #11346).

Core nodes used: UNETLoader, CLIPLoader (type `lumina2`), VAELoader, ModelPatchLoader, LoadImage, ImageScaleToTotalPixels, Canny, ComfySwitchNode, GetImageSize, PreviewImage, CLIPTextEncode, ConditioningZeroOut, ModelSamplingAuraFlow, ZImageFunControlnet, EmptySD3LatentImage, KSampler, VAEDecode, SaveImage, PrimitiveInt, PrimitiveFloat, PrimitiveBoolean, PrimitiveStringMultiline, and MarkdownNote (the frontend's note node, not in `/object_info`). The module of each of the 22 backend nodes in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras`, and none is marked deprecated. ComfySwitchNode, ModelPatchLoader and ZImageFunControlnet carry ComfyUI's BETA badge.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the tested version).
2. Download the four files ([downloads.md](downloads.md), or the Downloads note inside the workflow), 14.19 GB together.
3. Load `The_frizzy1_z-image-turbo-controlnet-12gb_v1.0.0.json`, pick your control picture and write your prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Find edges | on | off when the picture is already a pose, depth or line picture |
| Control strength | 0.8 with edges, 1 with a pose picture | authors' range 0.65 to 1. Edges at 0.8: most of the clothes changed; the hood and its cords stayed (sample 2). Edges at 1: a hoodie stayed a hoodie under the armour (2 of 2 seeds). Pose picture at 0.8: pose ignored (2 of 2 seeds); at 1: followed (2 of 2) |
| Megapixels | 1 | 2 was run once (1776x1184, 18.6 s) |
| Steps / CFG | 8 / 1 | template values; this ControlNet file is distilled for 8 steps. Other values were not tested |
| Sampler | res_multistep / simple, flow shift 3 | template values; others were not tested |
| Edge lines (group 3) | 0.1 / 0.32 | template values; lower = more lines. Others were not tested |

## Inputs / Outputs
- **Inputs:** a text prompt and one control picture. The default picture is `example.png`, which ships with ComfyUI, and the default prompt (a clay figure) is written for it.
- **Outputs:** a PNG in `output/Z-Image/`. The control picture the model gets is shown in group 3, not saved.

## Performance
On the machine above, through the API. Times are ComfyUI's "Prompt executed in" log line. 34 runs, all finished.

| Settings | Time | Runs |
|---|---|---|
| 1 megapixel, lite ControlNet, models loaded | 7.4 to 8.0 s | 18 |
| 2 megapixels (1776x1184), lite ControlNet | 18.6 s | 1 |
| 1 megapixel, full ControlNet, models loaded | 10.5 to 11.5 s | 7 |
| Very first run of the night (full ControlNet, everything loading) | 13.7 s | 1 |
| Full ControlNet stopped at 60% of the steps (`end_percent` 0.6) | 9.4 s | 1 |
| The template's first Union file, strength 1 | 8.1 s | 1 |
| Control strength 0 (no ControlNet, for comparison) | 5.5 s | 1 |
| Both samples in a 12 GiB budget (fresh second ComfyUI) | 10.2 s, then 8.6 s | 2 |
| Both samples in a 10 GiB budget (fresh second ComfyUI) | 10.2 s, then 8.9 s | 2 |

RTX 3060 12 GB: Not verified.

## Known issues
- **A pose picture needs strength 1 with the lite file:** at the default 0.8 the result ignored the skeleton in 2 of 2 seeds → set Control strength to 1, or load the full ControlNet (it followed the pose at 0.8 and at 1, one seed each).
- **Edges at strength 1 are too literal:** the clothes of the control picture win over the prompt → stay near 0.8, or go lower when the prompt should change more.
- **Printed text in the control picture comes back as scribbles:** the logo on the hoodie turned into engraving-like marks on the knight's breastplate → raise the two Edge lines numbers to drop fine lines, or use a picture without text.
- **Edges only see contrast:** in the default drawing the pink dress on green grass gave no line, so the dress shape came from the prompt.
- **Lite or full ControlNet:** with edges the two looked the same to me on two pictures (full-size crops of both). Reddit users report cleaner results with the lite files; I did not see the full file fail.
- **Depth was run once** with the authors' depth picture and a generic prompt: the result was a plausible building, and how exactly it matches the depth was not measured.
- **The seed is fixed** (14122026): pressing Run again with nothing changed does nothing. Type a new seed, or set "control after generate" to `randomize`.
- **App mode was opened, not run:** in a headless browser on ComfyUI 0.45.3 (frontend 1.57.6) App mode listed the seven inputs with their labels, and the prompt the browser builds from the file is the same as the one sent through the API. Run was not clicked there.
- Not tested: LoRAs (Reddit users report bad results with a LoRA and this ControlNet together), inpainting, HED / MLSD / scribble / gray control pictures, the Tile ControlNet, the bf16 model, other steps or samplers.
- The prompts are my own; the lab's standard `prompts.json` was not in the inputs folder.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Z-Image Turbo GGUF](../turbo) · [Qwen Image 2.1 Ultimate · 12 GB](../../qwen/image-2.1-ultimate-12gb) (ControlNet pose / depth / edges) · [FLUX 3 Klein](../../flux/flux3-klein-12gb)
