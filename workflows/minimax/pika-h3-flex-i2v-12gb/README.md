# The_frizzy1 - Pika H3 Flex · 12 GB v3.0.1

<a href="https://www.youtube.com/watch?v=eB1tKTlqeFE"><img src="https://img.youtube.com/vi/eB1tKTlqeFE/mqdefault.jpg" width="640" alt="Watch the video"></a>

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Pika's **Flex** LoRAs on every local MiniMax H3 mode, in one workflow: text, a start frame, an end frame, references,
> multiframe, pose and extend, all with sound. New in v3.0.0: it is my [MiniMax H3 Ultimate](../h3-ultimate-12gb) graph
> with Pika's sampling in place of the MiniMax turbo LoRA, so it also has **Upscale** (RelayVSR 2x or Full HD) and
> **Frame interpolation**. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Pika H3 Flex (Pika's Flex LoRAs on MiniMax H3 FL2VA and Ref2VA) |
| **Tasks** | T2V · I2V · Last frame · First + last · R2V (pictures + a sound reference) · Multiframe · ControlNet pose · Extend a clip (all with audio) · Speed: Pika Flex (6 steps) or Pika Flex Turbo (4 steps) · Upscale: RelayVSR 2x or Full HD (1088p) · Frame interpolation 2x (RIFE, beta) |
| **Needs** | 12 GB VRAM · **32 GB system RAM** · ComfyUI **0.47+** · ~50 GB disk for T2V/I2V, ~78 GB for every mode |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.0 (`--use-ck-attention`) · Windows 11 · models on an NVMe SSD · v3.0.0 on 6 Dec 2026 |
| **Hugging Face** | [Pika-Labs/Pika-H3-Flex](https://huggingface.co/Pika-Labs/Pika-H3-Flex) · [Pika-Labs/Pika-H3-Flex-Turbo-LoRA](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA) · [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) · [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) |
| **License** | Workflow: MIT · MiniMax H3 and the Pika Flex / Turbo LoRAs: [MiniMax H3 Community License](https://huggingface.co/Pika-Labs/Pika-H3-Flex/blob/main/LICENSE), which **does not cover use in the EU, the UK, South Korea or the USA**, needs written permission above 20 million USD yearly revenue, and a commercial product must show "MiniMax H3" · RelayVSR: Apache-2.0 |

## Quick start
1. Update ComfyUI to **0.47 or newer** (no custom nodes needed).
2. Download the files in [downloads.md](downloads.md) into the folders it shows. Every mode = all 17 files (~78 GB).
   Only text/image to video (incl. last frame, first + last, extend)? Then 11 files, ~50 GB: the FL2VA model, the two
   FL2VA Pika LoRAs, the text encoder, both VAEs, the two RelayVSR files, the RIFE model, the H3 latent upscaler and the
   Regenerate-2K LoRA (ComfyUI checks every loader in every mode, see below).
3. Load `The_frizzy1_pika-h3-flex-12gb_v3.0.1.json`. It opens ready for **T2V at 1280x736** (Megapixels 0.9 + RelayVSR
   2x) with **Pika Flex (6 steps)**: write your prompt, **Run**. On my RTX 3060 (models on an NVMe SSD) that took 88.7 s, and 79.8 s for the next one with another seed.
4. Other modes: pick the **Mode** on the node, then read the **Inputs, modes and output** note right beside the inputs:
   un-bypass (click + **Ctrl+B**) only the inputs that mode uses and load your files. **Keep every input you are not
   using bypassed** (purple).

**Downloaded only the T2V/I2V set?** ComfyUI checks every loader before it runs, also the ones your mode skips. Click the
red Ref2VA / Pika Ref2VA LoRA / ControlNet / SDPose / RT-DETR loaders and pick any file you have in that folder: they are
never loaded in the FL2VA modes, so it doesn't matter which.

<p align="center"><img src="samples/workflow.png" width="96%" alt="Pika H3 Flex v3.0.0: How to use, Downloads and Inputs notes, the input boxes, the Pika H3 Flex node with the Speed dropdown, Result"></p>

## Speed (one dropdown)

| Speed | What it sets up |
|---|---|
| **Pika Flex (6 steps)** (default) | Pika's official Flex LoRA for the mode's H3 model (`pika_h3_flex_fl2va_v1` or `pika_h3_flex_ref2va_v1`), Pika's own 6-step sigma list (1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0), `lcm`, CFG 1 |
| **Pika Flex Turbo (4 steps)** | the community Pika Flex Turbo lite LoRAs (`pika_h3_flex_turbo_4step_{fl2va,ref2va}_lite_r32`), 4 steps `simple`, video shift 6 (FL2VA) or 12 (Ref2VA) / audio shift 3, `lcm`, as the Turbo LoRA's model card says |

The settings are the ones my v2.1.0 files used (now in `source/`), and the same nodes as the two Pika choices in
[MiniMax H3 Ultimate v2.7.0](../h3-ultimate-12gb). Switch nodes are lazy, so only the LoRA of your choice loads.

Both ran in all 8 modes at 0.4 (Upscale Off) and 0.9 (RelayVSR 2x): the Ref2VA LoRA in R2V, Multiframe and ControlNet, the FL2VA one in the others. Same video as the Pika choices of MiniMax H3 Ultimate v2.7.0 and, in T2V and R2V, as my v2.1.0 files at the same seed.

## Inputs and modes (one dropdown)

The 9 inputs sit on the left of the node and start **bypassed** (purple), so T2V runs right after loading. Un-bypass
only the ones your mode uses (click + Ctrl+B) and **keep everything you are not using bypassed**: ComfyUI checks the file
of every active input before it runs. If the mode needs the First frame, Last frame or Video and it is still bypassed,
the run stops at a "Needs ..." node instead of quietly making a T2V.

| Mode | H3 model | You get | Switch on |
|---|---|---|---|
| T2V | FL2VA | a video from the prompt alone | nothing |
| I2V (first frame) | FL2VA | the video starts on your picture, in the picture's shape | First frame |
| Last frame | FL2VA | the video ends on your picture | Last frame |
| First + last frame | FL2VA | it goes from one picture to the other | First frame + Last frame |
| R2V (references) | Ref2VA | your person, object or place in a new scene (`<Picture 1>`, `<Picture 2>` in the prompt) | Reference 1 (+ 2, + Reference sound as `<Audio 1>`) |
| Multiframe | Ref2VA | references plus pictures it passes through at the times you set | Guide frame 1-3 (+ references) |
| ControlNet (pose) | Ref2VA | the moves of the person in your video, in your prompt's look | Video (+ references) |
| Extend (continue a clip) | FL2VA | your clip, continued: its last 22 frames (~0.9 s) and their sound start the new clip | Video |

**Output:** the **Result** node plays the video and saves it as `ComfyUI/output/video/Pika_H3_Flex_00001_.mp4`. Size =
Megapixels (sides on a 32 px grid) in the Aspect ratio shape, or in the First frame's shape. 24 fps with sound (48 fps
with Frame interpolation). Upscale, Frame interpolation, Sparse attention, Full HD and your two LoRA slots work as in
[Ultimate](../h3-ultimate-12gb#new-in-v260).

## Measured on the RTX 3060 (v3.0.0, ComfyUI 0.47.0)

RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, `--use-ck-attention`, models on an NVMe SSD, 5 s clips (124 frames), 6 Dec 2026.
Time = ComfyUI execution start to finish; VRAM = whole GPU, highest `nvidia-smi` reading per second; RAM = the ComfyUI
process. Every run went through ComfyUI's own frontend export (the saved workflow loaded in the browser,
`graphToPrompt`), with only the settings in the table changed. Seed 42; two times = seed 42, then the same setting again
with seed 43. The runs went one after another, so a first run usually found H3 and the text encoder still loaded from the
run before.

| Run | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|
| T2V, Megapixels 0.9, RelayVSR 2x, Pika Flex (the default) | 1280x736, 124 frames, 24 fps, sound | 88.7 s / 79.8 s | 11,629 MiB | 15.05 GB |
| T2V, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 70.8 s / 61.9 s | 11,607 MiB | 14.56 GB |
| T2V, Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 133.2 s / 110.9 s | 11,668 MiB | 14.14 GB |
| T2V, Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 90.7 s / 79.7 s | 11,613 MiB | 12.85 GB |
| I2V, a square picture as first frame, Megapixels 0.9, RelayVSR 2x, Pika Flex | 960x960, 124 frames, 24 fps, sound | 91.7 s | 11,618 MiB | 13.94 GB |
| I2V, a square picture as first frame, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 960x960, 124 frames, 24 fps, sound | 74.7 s | 11,574 MiB | 14.59 GB |
| I2V, a square picture as first frame, Megapixels 0.4, Upscale Off, Pika Flex | 640x640, 124 frames, 24 fps, sound | 120.3 s | 11,629 MiB | 12.13 GB |
| I2V, a square picture as first frame, Megapixels 0.4, Upscale Off, Pika Flex Turbo | 640x640, 124 frames, 24 fps, sound | 87.8 s | 11,601 MiB | 12.53 GB |
| Last frame, Megapixels 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 95.7 s | 11,629 MiB | 13.79 GB |
| Last frame, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 74.2 s | 11,607 MiB | 14.92 GB |
| Last frame, Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 128.8 s | 11,605 MiB | 11.93 GB |
| Last frame, Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 103.5 s | 11,631 MiB | 12.39 GB |
| First + last frame (a 16:9 first frame), Megapixels 0.9, RelayVSR 2x, Pika Flex | 1312x736, 124 frames, 24 fps, sound | 103.7 s | 11,619 MiB | 13.96 GB |
| First + last frame (a 16:9 first frame), Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 1312x736, 124 frames, 24 fps, sound | 86.5 s | 11,630 MiB | 15.15 GB |
| First + last frame (a 16:9 first frame), Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 137.4 s | 11,630 MiB | 11.98 GB |
| First + last frame (a 16:9 first frame), Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 108.6 s | 11,619 MiB | 12.43 GB |
| R2V, 2 reference pictures, Megapixels 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 98.2 s | 11,627 MiB | 18.23 GB |
| R2V, 2 reference pictures, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 79.0 s | 11,697 MiB | 18.67 GB |
| R2V, 2 reference pictures, Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 148.5 s | 11,617 MiB | 15.73 GB |
| R2V, 2 reference pictures, Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 103.8 s | 11,640 MiB | 16.09 GB |
| Multiframe, 3 guide frames, Megapixels 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 94.5 s | 11,666 MiB | 17.54 GB |
| Multiframe, 3 guide frames, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 74.8 s | 11,645 MiB | 18.06 GB |
| Multiframe, 3 guide frames, Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 131.9 s | 11,677 MiB | 16.07 GB |
| Multiframe, 3 guide frames, Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 98.1 s | 11,610 MiB | 15.77 GB |
| ControlNet (pose), Megapixels 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 120.2 s | 11,672 MiB | 17.58 GB |
| ControlNet (pose), Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 99.6 s | 11,669 MiB | 16.54 GB |
| ControlNet (pose), Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 287.7 s | 11,621 MiB | 18.57 GB |
| ControlNet (pose), Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 156.3 s | 11,689 MiB | 15.72 GB |
| Extend a 5 s clip, Megapixels 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 103.1 s | 11,634 MiB | 18.35 GB |
| Extend a 5 s clip, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 82.6 s | 11,615 MiB | 19.30 GB |
| Extend a 5 s clip, Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 165.8 s | 11,662 MiB | 16.34 GB |
| Extend a 5 s clip, Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 118.0 s | 11,645 MiB | 16.82 GB |

- **ControlNet**: the first ControlNet run (287.7 s) includes reading the pose from all 124 frames of the video; the runs after it took the pose from ComfyUI's cache (the same video).
- Every run also checked: 124 frames, 24 fps, sound as long as the video, the size in the table.

## Same video as Ultimate and as v2.1.0

Pika Flex and Pika Flex Turbo in v3.0.0 made frame-identical video with identical sound to the same choices in [MiniMax H3 Ultimate v2.7.0](../h3-ultimate-12gb) at the same seed: T2V 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo); T2V 0.4 Upscale Off (Pika Flex, Pika Flex Turbo); I2V 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo); I2V 0.4 Upscale Off (Pika Flex, Pika Flex Turbo); Last frame 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo); First + last 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo); R2V 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo); R2V 0.4 Upscale Off (Pika Flex, Pika Flex Turbo); Multiframe 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo); ControlNet 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo); Extend 0.9 RelayVSR 2x (Pika Flex, Pika Flex Turbo). And to my v2.1.0 files (in [source/](source/)): T2V 0.4 Upscale Off (Pika Flex, Pika Flex Turbo); R2V 0.4 Upscale Off (Pika Flex, Pika Flex Turbo); T2V with the I2V file's start frame switched off, R2V with the R2V file. Compared frame by frame (`framemd5`) and the decoded sound (md5).

## v2.1.0 (two files, in `source/`)
Up to v2.1.0 this folder had two smaller workflows: picture or text to video (FL2VA, optional end frame, Turbo switch,
a bypassed RelayVSR node) and references to video (Ref2VA). Both are in [source/](source/) (screenshots:
[I2V](samples/workflow-i2v.png), [R2V](samples/workflow-r2v.png); preview clips from v2.0.0:
[1](samples/preview-1.mp4), [2](samples/preview-2.mp4)). Their measurements are in [changelog.md](changelog.md).
v3.0.0 uses the same LoRAs, sigma list, sampler and shift values for every mode.

## Required models
See [downloads.md](downloads.md): every file was read from the workflow `.json`.

## Required custom nodes
None - core ComfyUI **0.47+**, the same nodes as [MiniMax H3 Ultimate](../h3-ultimate-12gb#required-custom-nodes).

## Troubleshooting
- **"Invalid image file" / "Invalid video file" / "Invalid audio file" before it starts:** an input you are not using is un-bypassed. Bypass it (Ctrl+B).
- **Run stops at "Needs the First frame / Last frame / Video":** your mode uses that input and it is still bypassed.
- **Loaders are red for models you didn't download:** see "Downloaded only the T2V/I2V set?" above.
- **Out of memory / very slow:** use Upscale RelayVSR 2x (H3 works at half size), close other apps; it needs ~17-22 GB of
  system RAM on top of the 12 GB GPU.
- **Faster attention:** start ComfyUI with `--use-sage-attention` (less VRAM). `--use-ck-attention` (my tests) changes the image for the same seed.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [MiniMax H3 Ultimate · 12 GB](../h3-ultimate-12gb): the same graph, with the MiniMax turbo LoRA as default and these two Pika choices in its Speed dropdown; no custom nodes.
- [pi-H3 · 12 GB](../pi-h3-12gb): 2 or 4 steps with Lakonik's pi-H3 adapter (needs ComfyUI-piFlow); its beta has every mode with pi-H3, MiniMax turbo and Pika in one Speed dropdown.
