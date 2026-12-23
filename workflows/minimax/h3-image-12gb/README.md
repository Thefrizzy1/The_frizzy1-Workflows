# the_frizzy1 - MiniMax H3 Image · 12 GB v2.1.1

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> MiniMax H3 Image on the 12 GB files: text to image, edit a picture (with an optional second picture), and an area edit that changes only a box or a painted mask. Three workflows, core ComfyUI nodes only, each one node. New in v2.1.1: clearer notes, same nodes and settings. New in v2.1.0: a **Sampler** setting on the node (euler or lcm, from a viewer's comment), tested on ComfyUI 0.47.0, where text to image on the RTX 3060 got faster (57 s instead of 66 s with the models unloaded first). The int8 files the ComfyUI templates use were tested too: on this 32 GB PC, read from a hard disk, they took 312 to 640 s, so the 12 GB files stay the default.

| | |
|---|---|
| **Model family** | MiniMax H3 Image (33.1B, distilled to 6 steps), Comfy-Org W4A8 model + NVFP4 text encoder |
| **Tasks** | T2I · edit (1 or 2 pictures) · area edit (box or painted mask) |
| **Min VRAM** | 12 GB. All three ran on an RTX 3060 12 GB: text to image 11.2 to 11.5 GiB (whole card), edit and area edit 11.3 to 11.5 GiB, even at 16 MP |
| **System RAM** | 32 GB is the minimum: on the RTX 3060 PC (32 GB) the edits took the whole PC up to 31.9 GiB, ComfyUI alone up to 19.7 GiB. 16 GB not tested |
| **Tested on** | All three v2.1.0 files: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.0 (v2.1.1 only changes the notes). The v2.0.0 files (now in `source/`): the same PC on ComfyUI 0.45.3. The v1.0.0 files (now in `source/`): RTX PRO 4000 Blackwell 24 GB · 64 GB RAM, with and without `--reserve-vram` budgets |
| **CivitAI** | Not published |
| **Hugging Face** | [The-frizzy1/The_frizzy1-Workflows](https://huggingface.co/The-frizzy1/The_frizzy1-Workflows/tree/main/workflows/minimax/h3-image-12gb) |
| **YouTube** | [MiniMax H3 Image Edit at 4K on 12GB VRAM: I Tested It on My Real Photos](https://www.youtube.com/watch?v=YhjCuyVnua8) |
| **License** | Workflows: MIT · MiniMax H3 Image: [MiniMax-H3-Image Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE): **does not cover use in the EU, the UK, South Korea or the USA** (see Known issues) |

## Preview

<p align="center"><img src="samples/sample-1.webp" width="96%" alt="Text to image, 3424x2304, 6 steps"></p>
<sub>Text to image, the default settings (3:2, 7.5 MP = 3424x2304, seed 24112026), 31 s in a 10 GiB VRAM budget including the model load. The sign text came out as written.</sub>

<p align="center"><img src="samples/sample-2.webp" width="96%" alt="Edit: autumn forest to winter"></p>
<sub>Edit, left the input, right the result: "Turn &lt;Picture 1&gt; into the same view in deep winter… Keep the same composition, the same trees and the same viewpoint." 4 MP (2496x1664), 43 s.</sub>

<p align="center"><img src="samples/sample-3.webp" width="96%" alt="Area edit: straw hat to red beret"></p>
<sub>Area edit, left the input, right the result: box 27/8/46/50 % over the hat, "Replace the straw hat in &lt;Picture 1&gt; with a red wool beret…". The result keeps the input size (1776x1184); 44 s.</sub>

<p align="center"><img src="samples/sample-4.webp" width="96%" alt="Edit with two pictures"></p>
<sub>Edit with Use Picture 2 on: Picture 1 the forest, Picture 2 the woman; "Put the woman from &lt;Picture 2&gt;… into &lt;Picture 1&gt;…". 68 s.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="Text to image workflow in ComfyUI 0.47.0 (v2.1.0)"></p>
<p align="center"><img src="samples/workflow-edit.png" width="96%" alt="Edit workflow in ComfyUI 0.47.0 (v2.1.0)"></p>
<p align="center"><img src="samples/workflow-area-edit.png" width="96%" alt="Area edit workflow in ComfyUI 0.47.0 (v2.1.0)"></p>

## Overview
Three workflows on the same three files. Built from ComfyUI's templates *MiniMax-H3-Image: Text to Image* and *MiniMax-H3-Image: Image Edit* (template pack 0.11.104+, fetched from Comfy-Org/workflow_templates; the lab's pack 0.11.101 does not have them), all three are one node with every setting on the outside. App mode is set up in all three. The sampler is the template's (6 steps, CFG 1, euler / simple). Changes to the templates:

- The 12 GB files: the W4A8 model (12.5 GB) and the NVFP4 text encoder (15.7 GB) instead of the templates' int8 files (21.0 GB and 27.1 GB).
- No Qwen3.5 9B prompt expander (the templates have it on). Write the full prompt yourself.
- Default size 7.5 MP for text to image (template 16 MP) and 4 MP for edits (template 16 MP), to keep the times down. 16 MP was run: 66 s.
- New: **area edit**. The model has no mask input, so the workflow lets it edit the whole picture, then pastes only the area (a box in percent, or a mask painted in ComfyUI's MaskEditor, with a 31 px soft edge) back into the untouched picture.
- New: an optional **Picture 2** in the edit workflow behind an on/off switch.

Already using the [AI Influencer · 12 GB](../ai-influencer-12gb) pack? Its workflows 1 and 2 run the same three files for a character and its scenes; this folder is the general-purpose version.

## Capabilities
- `The_frizzy1_h3-image-12gb-t2i_v2.1.1.json`: text to image in one node. Shape (8 ratios) + megapixels. Writes text that is in quotes in the prompt.
- `The_frizzy1_h3-image-12gb-edit_v2.1.1.json`: edit Picture 1 from an instruction; optional Picture 2 as a reference (`<Picture 1>`, `<Picture 2>` in the prompt). The result has Picture 1's shape at the chosen megapixels. One node: Picture 1 and Picture 2 go in on the left, every setting is on the node, Result and Before / after on the right.
- `The_frizzy1_h3-image-12gb-area-edit_v2.1.1.json`: change only a box (left, top, width, height in % of the picture) or a painted mask. The result keeps the input's own size; outside the area the pixels stay the original's. One node: your picture (and its painted mask) in on the left, Result, Before / after and Area that changes on the right.
- All three have a **Sampler** setting next to the seed (euler or lcm, see below). `source/make_v2_1.py` builds v2.1.0 from the v2.0.0 files, `source/make_v2_1_1.py` builds v2.1.1 from v2.1.0. The older files are in `source/`.
- The v1.0.0 edit files (numbered groups) are in `source/` too; `source/make_v2_edits.py` builds v2.0.0 from them. The job ComfyUI sends is the same (checked node by node).

## v2.1.0: what a viewer suggested, tested on the RTX 3060
A comment under the H3 Image video suggested LCM "with the curves", Comfy Kitchen attention and int8 files. All three were tested on the RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.47.0, text to image at 7.5 MP (3424x2304), seed 24112026. Time = ComfyUI's own run time for the job; "models unloaded" = `/free` first, ComfyUI kept running. Raw numbers: `source/bench_rtx3060_v2.1.jsonl` (written by `source/bench.py`).

- **The curve:** MiniMax publish the 6-step sigma schedule the model was distilled on (`1.0, 0.9675, 0.8875, 0.75, 0.5328, 0.232, 0`). ComfyUI's MiniMax H3 model sampling maps `simple` at 6 steps onto exactly that schedule, so the workflows already ran it. Nothing to change.
- **LCM:** MiniMax's own code steps with Euler, which is what the files did. LCM adds fresh noise at every step. It takes the same time (36.1 s against 36.2 s warm) and gives a different picture from the same seed. It is now a **Sampler** setting on the node; euler stays the default.
- **Kitchen attention** (`--use-ck-attention`, new in ComfyUI 0.47) against Sage attention (`--use-sage-attention`), W4A8 files:

| | Sage | Kitchen |
|---|---|---|
| Models unloaded first | 57.2 s | 54.1 s |
| Models loaded, euler | 36.2 s | 37.4 s |
| Models loaded, lcm | 36.1 s | 37.4 s |
| Peak VRAM, whole card | 11603 MiB | 11592 MiB |
| Peak RAM, ComfyUI | 15.27 GiB | 15.66 GiB |

  The same within a second or so. Both work with these files; use whichever ComfyUI is started with.
- **int8 files** (what ComfyUI 0.47's own H3 Image templates load), Kitchen attention:

| Model + text encoder | Download | Models unloaded first | Models loaded | Peak VRAM | Peak RAM, ComfyUI |
|---|---|---|---|---|---|
| W4A8 + NVFP4 (the files here) | 29.4 GB | 54.1 s | 37.4 s | 11592 MiB | 15.66 GiB |
| int8 + NVFP4 | 37.9 GB | 319.0 s | 312.2 s | 11606 to 11670 MiB | 19.08 to 19.54 GiB |
| int8 + int8 (the templates) | 49.3 GB | 639.5 s | 612.9 s (lcm 585.0 s) | 11594 to 11842 MiB | 18.16 to 18.92 GiB |

  With 32 GB of RAM the int8 files do not stay in memory between runs, so every run reads them from disk again ("models loaded" is barely faster than "unloaded"). **On this PC the int8 files were on a 7200 rpm hard disk** (the W4A8 files on the NVMe SSD), so most of that time is reading the disk; from an SSD the int8 files would load much faster, but that was not tested (not enough free space on the SSD). The first int8 run also overlapped with a checksum of the same files; the later runs were just as slow. The three file sets gave three different pictures from the same seed; all three drew the sign text correctly. One seed only, so no verdict on quality. **The 12 GB files stay the default**: they are smaller to download, fit in 32 GB of RAM and were fast here. With int8 files on a fast SSD, or much more RAM, the result may differ (not tested).
- **ComfyUI 0.47.0** itself: the same text to image job went from 66 s (0.45.3, v2.0.0 table below) to 54 to 57 s with the models unloaded first, and from 44 s to 36 to 37 s for a new seed.

## Text to image v2.0.0 on the RTX 3060, and why there is no Turbo mode
RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.45.3, 7.5 MP (3424x2304), 6 steps. Time = sending the job to the saved picture, one run each.
"Models unloaded" = ComfyUI kept running, models and cache freed first (not a fresh start).

| Run | 6 steps (the file) | 2-step pDMD LoRA (test, not in the file) |
|---|---|---|
| Models unloaded first | 66 s | 39 s |
| New prompt, models used before | 59 s | 26 s |
| Same prompt, new seed | 44 s | 22 s |
| Peak VRAM, whole card | 11.4 to 11.5 GiB | 11.3 to 11.4 GiB |
| Peak RAM, ComfyUI process (working set) | 15.7 GiB | 16.1 GiB |

The whole PC was at up to 31.0 of 31.9 GiB RAM with other programs open, so 32 GB is tight. The file gives the same pixels as v1.0.0
(checked once).

The model is already distilled to 6 steps. The [2-step pDMD LoRA](https://huggingface.co/Iwannapose/minimax_h3_pdmd_2nfe_comfyui)
(Apache-2.0, 1.96 GB, made for H3 video) was tested on the W4A8 model with shift 12 and strength 1: pictures came out soft with a visible
grid pattern. At 4 steps (35 s for a new seed) the grid was weaker but still there and small text went wrong; at 4 MP it was the same. So there is no
Turbo mode. The LoRA's own page suggests a second detail pass; that was not tested.

## Hardware & VRAM (v1.0.0 files on the lab card)
All runs on one machine: RTX PRO 4000 Blackwell 24 GB, 64 GB RAM, ComfyUI 0.45.3. VRAM is the peak from nvidia-smi, read once per second, in GiB (MiB / 1024); 0.5 to 0.9 GiB of the whole-GPU figure belonged to other programs. RAM is the ComfyUI process's resident memory (RSS), read once per second.

| How ComfyUI was started | ComfyUI process VRAM | Whole GPU | ComfyUI RAM (RSS) | Time | Pictures |
|---|---|---|---|---|---|
| No limit (the lab instance) | 22.7 GiB | 23.2 GiB | 8.5 to 9.9 GiB | same as below | |
| 12 GiB budget (`--reserve-vram 11.89`, no custom nodes) | 11.9 to 12.5 GiB | 12.8 to 13.4 GiB | 13.0 to 16.5 GiB | same | identical to 10 GiB |
| 10 GiB budget (`--reserve-vram 13.89`, no custom nodes) | 9.9 to 10.7 GiB | 10.8 to 11.4 GiB | 17.3 to 20.6 GiB | same | identical to 12 GiB |

- ComfyUI fills the VRAM it gets and keeps the rest of the model in system RAM, so less VRAM means more RAM. In the 12 GiB budget it went up to 0.5 GiB over the budget; in the 10 GiB budget the whole GPU stayed under 11.5 GiB.
- The pictures were pixel-identical in both budgets; against the unlimited run the text-to-image picture differed by at most 2 of 255 and the three edits were identical.
- System RAM in use on the machine rose to 26.3 GiB during the 10 GiB batch (9.4 GiB before it). **Plan on 32 GB of RAM.** 16 GB was not tested.
- These budget runs were made before the RTX 3060 runs; all three files have since run on a real 3060 (see Performance).

## Required models
See [downloads.md](downloads.md) for the table with links. Every file below was read from the workflow `.json` files. SHA-256 of all three downloads matched the Hugging Face listing (2026-11-24).

```
ComfyUI/models/
├── diffusion_models/  ← minimax_h3_image_pruned_w4a8.safetensors
├── text_encoders/     ← qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors
└── vae/               ← minimax_h3_image_vae_fp16.safetensors
```

## Required custom nodes
None. Core nodes used: UNETLoader, CLIPLoader, VAELoader, MiniMaxH3ImageConditioning, ConditioningZeroOut, KSampler, VAEDecode, SaveImage, LoadImage, ResolutionSelector, ImageScaleToTotalPixels, GetImageSize, ComfySwitchNode, ImageCompare, ComfyMathExpression, SolidMask, MaskComposite, MaskToImage, ImageBlur, ImageToMask, ResizeImageMaskNode, ImageCompositeMasked, MaskPreview, PrimitiveStringMultiline, PrimitiveInt, PrimitiveFloat, PrimitiveBoolean, and MarkdownNote (frontend note). In `/object_info` of ComfyUI 0.45.3 each backend node's module is `nodes` or `comfy_extras.*` and none is marked deprecated.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI to 0.45 or newer (v2.1.0 tested on 0.47.0, v2.0.0 on 0.45.3). Older versions do not have `MiniMaxH3ImageConditioning`.
2. Download the three files ([downloads.md](downloads.md), 29.4 GB) into the folders shown. Put each file directly in its folder and don't rename it. Then press **R** in ComfyUI.
3. Load one of the three `.json` files. Each opens with `example.png` (ships with ComfyUI) and a default written for it, so the first **Run** works.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Steps / CFG / sampler | 6 / 1 / euler, simple | fixed by the distilled model; MiniMax's own server refuses other values. No negative prompt. **Sampler** on the node: euler (default) or lcm, same time, different picture |
| Text to image | 7.5 MP (3424x2304 at 3:2) | RTX 3060: 66 s with the models unloaded first, 44 s for a new seed. Lab card: 30 to 31 s, 16 MP (5024x3360) 65 to 66 s; MiniMax say 4 to 20 MP, best near 16 |
| Edit / area edit | 4 MP (8.3 MP = a 4K frame's pixels, 16 MP ran too) | lab card 42 to 44 s at 4 MP; RTX 3060 134 to 198 s at 8.3 MP and 218 s at 16 MP, model load included. The area edit's result keeps the input size anyway |
| Edit instruction | short, name `<Picture 1>`, say what stays | a full scene description in the instruction was not tested |
| Area | cover the whole old object, with room around it | see Known issues |

## Inputs / Outputs
- **Inputs:** a prompt (T2I); one or two pictures + an instruction (edit); a picture + an instruction + a box or painted mask (area edit). Any size; Picture 1 is resized to the megapixels on a 32 px grid, Picture 2 goes in as it is.
- **Outputs:** PNG in `output/MiniMax-H3-Image/` (`t2i_`, `edit_`, `area-edit_`). Before / after slider in the edit workflows.

## Performance
On the machine above, 17 successful API runs (one more failed validation because its second picture was not in the input folder). Time = from sending the job to the finished file; the first run after a start includes loading the models (from the file cache).

| Run | Size | Time | Runs |
|---|---|---|---|
| Text to image, first run after start | 7.5 MP, 3424x2304 | 30 to 31 s | 3 (one per setup) |
| Text to image | 16 MP, 5024x3360 | 65 to 66 s | 2 (12 and 10 GiB budget) |
| Edit, one picture | 4 MP, 2496x1664 | 42 to 44 s | 3 |
| Edit, one picture (`example.png`) | 4 MP, 2048x2048 | 38 s | 1 |
| Edit, two pictures | 4 MP, 2496x1664 | 66 to 68 s | 3 |
| Area edit, box | 4 MP edit, 1776x1184 result | 43 to 44 s | 3 |
| Area edit, box (`example.png`) | 4 MP edit, 768x768 result | 37 s | 1 |
| Area edit, painted mask | 4 MP edit, 1776x1184 result | 43 s | 1 |

RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.45.3, edit and area edit v2.0.0 on real 3648x5472 (20 MP) photos. Models unloaded before every run, so every time includes loading them:

| Run | Edit size | Result | Time | Whole card | ComfyUI RAM |
|---|---|---|---|---|---|
| Area edit, box | 8.3 MP | 3648x5472 (the photo's own size) | 139 to 160 s (6 runs) | 11.35 to 11.43 GiB | 14.6 to 19.7 GiB |
| Area edit, box | 16 MP | 3648x5472 | 218 s | 11.37 GiB | 19.7 GiB |
| Edit | 8.3 MP | 2400x3616 | 134 to 198 s (5 runs) | 11.33 to 11.49 GiB | 10.9 to 18.5 GiB |

The whole PC went up to 31.9 of 32 GiB RAM.

## Known issues
- **Licence territory:** the MiniMax-H3-Image Community License does not cover use in the EU, the UK, South Korea or the USA (people there have to ask MiniMax for a licence). Elsewhere, above 1 million USD yearly revenue or for a hosted service you need MiniMax's written permission, a commercial product must show "MiniMax-H3-Image", and outputs may not be used to train other models. Read [the licence](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE).
- **Area edit, colours inside the area:** the area is pasted from the whole-picture edit, so colours inside it can shift a little against the original (seen at 1:1 on a 20 MP photo: hair a bit redder). The soft edge hides the line.
- **Area edit, leftovers at the mask edge:** whatever is outside the mask stays. In the painted-mask test the mask missed the left brim of the straw hat and a piece of the brim stayed next to the new beret → paint (or box) over the whole old object with some room around it.
- **Area edit, painted mask on a JPEG:** a JPEG has no transparency, so with **Use my painted mask** on and nothing painted, nothing changes. Paint in MaskEditor (it saves a PNG with the mask) before turning it on.
- **Area edit on JPEG inputs:** outside the area the result differed from my own decode of the JPEG by up to 3 of 255 (on a PNG input: 0 pixels changed). Not visible.
- **Edit moves things slightly:** the edit redraws the whole picture, so in plain edits small details shift (the forest's trees are the same trees, not the same pixels). Use the area edit when the rest must stay exactly.
- **"Image compare: Node 2.0 only":** the Before / after node shows this text in the classic node view of frontend 1.57.6; the result is saved either way.
- **Picture 2 loader is always checked:** ComfyUI checks every loader even when Use Picture 2 is off, so Picture 2 must point to a file that exists (it ships with `example.png`).
- **The model sees the area only through the instruction:** it does not know where the box is. Say in the instruction what goes there ("the hat", "on her head").
- The prompts and test pictures are the lab's; the standard `prompts.json` was not in the inputs folder. Pictures were looked at by eye (whole picture and 1:1 crops); nobody checked them on other seeds.
- Reddit threads were read only as search excerpts (the Reddit tool was not used). A September 2026 post (H3 video weights as an image editor) puts the RAM need at about 36 GB on a Mac; not checked here.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [AI Influencer · 12 GB](../ai-influencer-12gb) (same files, character + scenes guide) · [MiniMax H3 Ultimate · 12 GB](../h3-ultimate-12gb) (video) · [Qwen Image 2.1 Ultimate · 12 GB](../../qwen/image-2.1-ultimate-12gb)
