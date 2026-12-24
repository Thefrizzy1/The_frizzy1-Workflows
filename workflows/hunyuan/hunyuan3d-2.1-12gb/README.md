# The_frizzy1 - Hunyuan3D 2.1 · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> One picture in, a 3D shape (.glb) out, with Tencent's Hunyuan3D 2.1, the newest Hunyuan 3D model that runs locally in ComfyUI. One node, simple dropdowns for quality, mesh detail and face count, and the background is removed for you. Core ComfyUI nodes only, tested on an RTX 3060 12 GB.

| | |
|---|---|
| **Model family** | Hunyuan3D 2.1 (shape model, 3.3B), Comfy-Org repack (one 7.4 GB file) + BiRefNet |
| **Tasks** | Image → 3D shape (untextured mesh, .glb) |
| **Min VRAM** | 12 GB (tested). Whole card up to 9.7 GiB at the default settings, 11.5 GiB at High mesh detail |
| **System RAM** | 32 GB tested. ComfyUI used up to 15.1 GiB (default) and 21.0 GiB (High detail). 16 GB not tested |
| **Tested on** | RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.0 (`--use-ck-attention`), model file on a 7200 rpm hard disk |
| **CivitAI** | Not published |
| **Hugging Face** | [The-frizzy1/The_frizzy1-Workflows](https://huggingface.co/The-frizzy1/The_frizzy1-Workflows/tree/main/workflows/hunyuan/hunyuan3d-2.1-12gb) |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Hunyuan3D 2.1: [Tencent Hunyuan 3D 2.1 Community License](https://huggingface.co/tencent/Hunyuan3D-2.1/blob/main/LICENSE): **does not cover use in the EU, the UK or South Korea** |

## Preview

<p align="center"><img src="samples/sample-1.webp" width="96%" alt="Owl figurine to 3D shape"></p>
<sub>Default settings (Standard quality, Standard detail, full mesh, seed 1234): 430,434 faces, 139 s with the models unloaded first. Left the input picture, right the workflow's own 4-view clay render.</sub>

<p align="center"><img src="samples/sample-2.webp" width="96%" alt="Brass lantern to 3D shape"></p>
<sub>Mesh detail High (octree 384), Faces 200k: 195,323 faces, 182 s. The thin wire handle came through.</sub>

<p align="center"><img src="samples/sample-3.webp" width="96%" alt="Toy robot to 3D shape"></p>
<sub>Quality Fast (15 steps), Faces 10k (game / web): 9,487 faces, 70 s.</sub>

The three input pictures were made with SDXL base on the same PC for this test.

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow in ComfyUI 0.47.0"></p>

## What it is (and what Hunyuan3D 3.6 is)
ComfyUI 0.47 also added **Hunyuan3D 3.6** nodes. Those are paid **Partner nodes**: the picture goes to Tencent's cloud through a Comfy.org account (price badge in the node: $0.86 for a shape, $2.00 textured, per run). Tencent has not released 3.x weights. **Hunyuan3D 2.1 is the newest Hunyuan 3D model whose weights you can run on your own GPU**, and ComfyUI runs its shape part with core nodes. Its texture part (Hunyuan3D-Paint 2.1) is not in core ComfyUI, so the mesh here has no colours. For a textured mesh on 12 GB, see [Image to 3D Ultimate · 12 GB](../../3d/image-to-3d-ultimate-12gb).

## Overview
Built from ComfyUI's template **Image to 3D (Hunyuan3D 2.1)** (`3d_hunyuan3d-v2.1`, ComfyUI 0.47.0) and checked against Tencent's own app (`gradio_app.py` in Tencent-Hunyuan/Hunyuan3D-2.1). Same model file and sampling as the template: 30 steps, CFG 5, euler / normal, shift 1, 4096 latent tokens, surface net at 0.6, 8000 points per decoding chunk. Changes:

- **One node**: the picture goes in on the left, every setting is on the node, the results come out on the right. App mode is set (picture, Quality, Mesh detail, Faces, Remove background, Seed).
- **Background removal + centring** (BiRefNet, core node): cut out and centred on white with a 15 % border, as Tencent's app does before the model sees the picture (its "Remove Background" is on by default). The template sends the picture as it is.
- **Quality** dropdown instead of a step count: Fast (15) / Standard (30, the template and Tencent's default) / Best (50).
- **Mesh detail** dropdown: Tencent's Decoding Mode Low / Standard / High = octree resolution 196 / 256 / 384 (template: 256).
- **Faces** dropdown: full mesh, or simplified to 200k / 50k / 10k faces with core *Decimate Mesh* (Tencent's app has the same "Simplify Mesh" option, off by default).
- **Seed** fixed at 1234 (Tencent's default) instead of random, so Run with nothing changed does nothing.
- New outputs: a **4-view clay render** (saved as a picture), **What the model saw** (the cut-out picture) and **Faces / vertices**. The .glb is saved to `output/Hunyuan3D-2.1/` and shown in a 3D viewer.

The Comfy-Org repo ships only the fp16 file (7.4 GB); there is no fp8 or int8 version. It fits in 12 GB as it is.

## Measured on the RTX 3060
RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.0, Kitchen attention. Time = ComfyUI's own run time for the job. VRAM = the whole card in nvidia-smi (ComfyUI keeps models loaded, so this includes them). RAM = ComfyUI's working set. One run each. Raw numbers: `source/bench_rtx3060.jsonl`.

| Run | Settings | Faces | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|---|
| Owl, models unloaded first | Default | 430,434 | 139.2 s | 9339 MiB | 14.99 GiB |
| Owl, models loaded, new seed | Default | 427,552 | 94.2 s | 9948 MiB | 15.13 GiB |
| `example.png`, models loaded | Default | 151,906 | 85.3 s | 9745 MiB | 5.79 GiB |
| `example.png`, Remove background off | Default | 197,014 | 86.5 s | 9873 MiB | 5.79 GiB |
| Lantern | High detail, 200k | 195,323 | 182.1 s | 11802 MiB | 20.96 GiB |
| Robot | Fast, 10k | 9,487 | 69.8 s | 10321 MiB | 11.00 GiB |
| Robot | Best, Low detail, 50k | 47,695 | 95.6 s | 9969 MiB | 3.47 GiB |

- Where the time goes (default, from the log): sampling 41 to 42 s (1.4 s per step), volume decoding 33 to 34 s, the rest loading, meshing and the render. At High detail the volume decoding took 115 s.
- "Models unloaded first" means ComfyUI's `/free`, not a fresh start. The model file had been downloaded minutes before, so Windows may still have had part of it in memory; a first run straight from the hard disk can take longer (not measured).
- Bigger decoding chunks (owl, models loaded, decoding only): 8000 points (Tencent's default) 33 s, 32000 29 s, 100000 26 s, with the whole card up to 11.7 GiB. Too little gain, so the workflow keeps 8000.
- The same Fast / 10k job queued from the browser (ComfyUI frontend, not the command line) ran 15 steps to 9,203 faces in 72.2 s, so the dropdowns reach the nodes inside.

## Capabilities
- `The_frizzy1_hunyuan3d-2.1-12gb_v1.0.0.json`: one picture → untextured 3D mesh (.glb), plus a 4-view render, the picture the model saw, and the face / vertex count.
- Settings on the node: Quality, Mesh detail, Faces, Remove background, Seed, Model, Background model.
- `source/build.py` builds the workflow (`OBJECT_INFO=<object_info.json> python build.py ..`); `source/run.py` + `source/watch.py` are the test runner (they add the dropdown index and the colour values that comfy-cli's conversion leaves out).

## Required models
See [downloads.md](downloads.md). Every file was read from the workflow `.json`.

## Required custom nodes
None - core ComfyUI **0.47.0+** (checked on 0.47.0).

Core nodes used: LoadImage, CustomCombo, PrimitiveBoolean, PrimitiveInt, ComfyMathExpression, ImageOnlyCheckpointLoader, LoadBackgroundRemovalModel, ModelSamplingAuraFlow, RemoveBackground, ImageCropToMask, ComfySwitchNode, CLIPVisionEncode, Hunyuan3Dv2Conditioning, EmptyLatentHunyuan3Dv2, KSampler, VAEDecodeHunyuan3D, VoxelToMesh, DecimateMesh, GetMeshInfo, CreateCameraInfo, CreateCameraOrbit, RenderMesh, ImageGrid, SaveGLB, SaveImage, PreviewImage, PreviewAny.

## Get the models (one command)

```bash
python scripts/frizzy.py doctor hunyuan/hunyuan3d-2.1-12gb --comfy "C:/path/to/ComfyUI"
```

## Installation
1. Update ComfyUI to **0.47.0+**.
2. Download the two files in [downloads.md](downloads.md).
3. Load `The_frizzy1_hunyuan3d-2.1-12gb_v1.0.0.json`, load your picture on the left, **Run**.

If your models live in sub-folders, the loaders show red until you re-pick them once.

## Tips
- One object per picture, the whole object in view, a front or 3/4 angle. A plain background helps the cut-out but is not needed.
- A flat drawing gives a flat shape: `example.png` (the default picture, a drawing) comes out as a cut-out figure. Use a photo or render of a real-looking object.
- Faces 10k or 50k for games, the web and quick previews; the full mesh for 3D printing or sculpting.
- Mesh detail High costs about 80 s more on a 3060 and more VRAM; try Standard first.

## Known issues
- No texture or colours (see above).
- BiRefNet sometimes keeps bits of the background (on `example.png` some cloud edges came through). Check **What the model saw**; if the cut-out is wrong, cut the object out yourself, put it on white and turn **Remove background** off.
- The 4-view render sets its own front from the mesh; it can differ from the angle in your picture.

## License
Workflow: MIT. Hunyuan3D 2.1: Tencent Hunyuan 3D 2.1 Community License. It does **not** apply in the EU, the UK or South Korea, and outputs may not be used there. If your products had more than 1 million monthly active users when 2.1 came out, you need a licence from Tencent. Read the licence before use.
