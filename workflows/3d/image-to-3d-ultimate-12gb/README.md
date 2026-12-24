# The_frizzy1 — Image to 3D Ultimate · 12 GB v2.0.2

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> One image in, textured .glb out - Pixal3D or TRELLIS.2 from a dropdown. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Pixal3D · TRELLIS.2 |
| **Tasks** | Image → textured 3D mesh |
| **Min VRAM** | 12 GB (tested on an RTX 3060 with an earlier version; v2.0.2 not run on a 12 GB card yet) |
| **Tested on** | v2.0.2: RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 · earlier versions: RTX 3060 12 GB · Ryzen 5 5600X · 32 GB DDR4 · ComfyUI 0.37.4 (Sage attention) |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Pixal3D / TRELLIS.2: MIT |

## Preview

<p align="center"><img src="samples/sample-1.webp" width="96%" alt="Pixal3D: the input picture and the mesh from three sides"></p>
<p align="center"><img src="samples/sample-2.webp" width="96%" alt="TRELLIS.2: the input picture and the mesh from three sides"></p>

<sub>Left: the input picture. Right: the saved .glb from three sides. Top: Pixal3D, the default settings (84 s). Bottom: TRELLIS.2 on a full-body figure (95 s). The .glb files are 51 to 61 MB, so the repo holds pictures of them, drawn outside ComfyUI with three.js; ComfyUI's own viewer was not screenshotted.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI 0.45.3"></p>

## Overview
The official Pixal3D + TRELLIS.2 template with a **Model** dropdown: background removal, MoGe camera, shape, 1536 upsample, remesh, texture bake. v2.0.2 remeshes with `solid` (one closed mesh), the setting of the template that ships with ComfyUI 0.45.3 (`3d_pixal3d_trellis2_image_to_model`, templates 0.11.101); earlier versions used `udf`.

## Models (one dropdown, titled **Model**)

| Model | Uses |
|---|---|
| Pixal3D | one image |
| TRELLIS.2 | one image |

## Measured on the RTX 3060

Each mode was run once on the RTX 3060 (ComfyUI 0.37.4, an earlier version of the workflow with the `udf` remesh). *Wall* = queue to finished, including model loading; *sampling* = time in the sampler nodes.

| Mode | Wall | Sampling | Peak VRAM | Peak RAM |
|---|---|---|---|---|
| Pixal3D | 3 min 51 s | 1 min 10 s | 10.5 GB | 8.2 GB |
| TRELLIS.2 | 5 min 33 s | 2 min 23 s | 10.6 GB | 8.3 GB |

## Run on ComfyUI 0.45.3 (2026-12-11, v2.0.2)

RTX PRO 4000 Blackwell 24 GB, 64 GB RAM, a ComfyUI started with `--disable-all-custom-nodes`. Not a 12 GB card. VRAM is the whole-GPU peak from ComfyUI's `/system_stats`, read once per second (nvidia-smi is broken on that server), in GiB; 0.9 GiB of it was in use before ComfyUI loaded anything. *Wall* = queue to finished.

| Mode | Input | VRAM limit | Wall | Peak VRAM | Peak ComfyUI RAM |
|---|---|---|---|---|---|
| Pixal3D | `viking_wolf_rune_axe.png` (the defaults) | none, models already loaded | 84 s | 11.3 GiB | 10.9 GiB |
| Pixal3D | same | 12 GiB budget (`--reserve-vram 11.42`), first run | 86 s | 9.4 GiB | 10.8 GiB |
| TRELLIS.2 | `ref_doll_realistic.png` | none, models already loaded | 95 s | 11.7 GiB | 10.9 GiB |
| TRELLIS.2 | same | 12 GiB budget, second run | 97 s | 11.1 GiB | 10.8 GiB |

- All four runs gave one closed mesh of about 700,000 triangles (.glb, 51 to 61 MB). The two meshes from the runs without a limit were opened: a 4096 px colour texture plus normal, ambient-occlusion and metal/roughness maps. The two budget meshes were only counted, not looked at.
- **Not verified on 12 GB.** A budget on a 24 GB card is not a 12 GB card, and the RTX 3060 numbers above are from an earlier version on ComfyUI 0.37.4.
- v2.0.1 (the `udf` remesh) also ran clean on 0.45.3 in both modes: 93 s (Pixal3D, first run with model load) and 104 to 151 s (TRELLIS.2). Nothing was broken.
- Why `solid`: with the same seeds, the v2.0.1 Pixal3D mesh was a thin double-walled shell (surface area 2.08, 4 pieces, 1.2 % of the triangles in inside-out pieces); the `solid` mesh is one piece with half the area (0.98) and no inside-out triangles, for the same triangle count. TRELLIS.2 on the figure: 35 pieces and area 2.13 before, 1 piece and 0.95 after. Time did not go up.

## Required models
See [downloads.md](downloads.md). Every file was read from the workflow `.json`.

## Required custom nodes
None - core ComfyUI. v2.0.2 was run on **0.45.3** only; the `solid` remesh option is not checked on older versions (use `source/The_frizzy1_image-to-3d-ultimate-12gb_v2.0.1.json` there).

Core nodes used: LoadImage, Save3DAdvanced, CustomCombo, PrimitiveInt, ComfySwitchNode, ComfyMathExpression, VAELoader, CLIPVisionLoader, UNETLoader, LoadMoGeModel, MoGeInference, MoGeGeometryToFOV, LoadBackgroundRemovalModel, RemoveBackground, MaskPreview, ImageCropToMask, PreviewImage, Trellis2Conditioning, Pixal3DConditioning, EmptyTrellis2LatentStructure, Trellis2ShapeStage, Trellis2UpsampleStage, Trellis2TextureStage, VaeDecodeStructureTrellis2, VaeDecodeShapeTrellis, VaeDecodeTextureTrellis, KSampler, CFGOverride, RescaleCFG, ModelSamplingSD3, RemeshMesh, DecimateMesh, UnwrapMesh, MeshSmoothNormals, BakeTextureFromVoxel, BakeNormalMapFromMesh, BakeAmbientOcclusion, ApplyTextureToMesh, GetMeshInfo, MeshToFile3D.

Checked on ComfyUI 0.45.3: every node above is core (run on an instance with custom nodes disabled) and none is marked deprecated; `ComfySwitchNode`, `CustomCombo` and `Save3DAdvanced` carry ComfyUI's experimental flag.

Attention: `--use-sage-attention` ran at the same speed with lower peak VRAM in image tests on the 24 GB server. `--use-ck-attention` gave a different image from the same seed in those tests; not checked for 3D.

## Get the models (one command)

```bash
python scripts/frizzy.py doctor 3d/image-to-3d-ultimate-12gb --comfy "C:/path/to/ComfyUI"
```

## Installation
1. Update ComfyUI (v2.0.2 was run on 0.45.3).
2. Download the files in [downloads.md](downloads.md).
3. Load `The_frizzy1_image-to-3d-ultimate-12gb_v2.0.2.json`, pick a **Model** (Pixal3D or TRELLIS.2), choose your picture in **Your object image**, **Run**.

If your models live in sub-folders (e.g. `diffusion_models/3d/`), the loaders show red until you re-pick them once.

## Known issues
- The **Seed (texture only)** on the node only seeds the texture sampler; the three shape samplers inside are set to `randomize`, so in the editor the same seed can give a different shape. (An API run sends their stored seeds, so the sample prompts repeat.)
- `Your object image` loads `viking_wolf_rune_axe.png` by default: pick your own picture before the first run.
- Not checked: Texture size 2048, the bf16 model files, `--use-sage-attention` / `--use-ck-attention` with 3D, and the licence line (carried over from v2.0.1).

## Changelog
See [changelog.md](changelog.md).
