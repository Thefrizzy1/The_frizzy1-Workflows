# the_frizzy1 - MiniMax H3 Ultimate Max · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Every MiniMax H3 mode in one workflow, with Lakonik's **pi-H3 1.5** adapter as the default speed: a 5 s clip with
> sound in 4 (or 2) steps. **Max uses one node pack, ComfyUI-piFlow.** Want no custom nodes at all? Use
> [MiniMax H3 Ultimate](../h3-ultimate-12gb).

| | |
|---|---|
| **Model family** | MiniMax H3 FL2VA + Ref2VA (pruned int8) · pi-H3 1.5 4-step / 2-step DWD adapters (Lakonik) · LightX2V turbo · Pika Flex / Flex Turbo LoRAs · RelayVSR 2x · RIFE 4.25 |
| **Modes** | T2V · I2V (first frame) · last frame · first + last frame · R2V (references, + sound reference) · Multiframe · ControlNet (pose) · Extend · all with sound |
| **Speed** | pi-H3 4 steps (default) · pi-H3 2 steps · MiniMax turbo LoRA (8 steps; 4 on Ref2VA) · Pika Flex (6) · Pika Flex Turbo (4) · None (20) |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · ComfyUI **0.47+** · **ComfyUI-piFlow 1.4.3+** · 47.6 GB disk for the default T2V, more per mode ([downloads.md](downloads.md)) |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.4 (`--use-ck-attention`) · ComfyUI-piFlow 1.4.3 · models on an NVMe SSD · Windows 11 · 8 Dec 2026 |
| **License** | Workflow: MIT · MiniMax H3 and the pi-H3 adapters: [MiniMax H3 Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) (see below) · RelayVSR: Apache-2.0 |

## The licence (read this first)

The free MiniMax H3 Community License covers the world **except the European Union, the United Kingdom, South Korea
and the United States**. If you are in one of those, the licence says to contact MiniMax, and MiniMax now has a
**[License Request Form](https://platform.minimax.io/h3-license)** for those four places. It asks for your name, country, job
title, company, a business email, whether your business makes more than US$20 million a year, and five confirmations.
The page does not state a fee or how long a review takes.

Also in the licence: MiniMax "claims no rights over the Outputs you generate"; above US$20 million yearly revenue you
need written permission (api@minimax.io); you may not use H3 or its outputs to improve another AI model; and there is an
Acceptable Use Policy. This is a summary, not legal advice: read [the licence](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE).

## Quick start

1. **Update ComfyUI** to 0.47 or newer (tested on 0.47.4). Portable: `update/update_comfyui.bat`, or **Update ComfyUI** in the Manager. Restart.
2. **Install ComfyUI-piFlow 1.4.3 or newer**: Manager → Custom Nodes Manager → search "piFlow" → Install (or
   `git clone https://github.com/Lakonik/ComfyUI-piFlow` into `ComfyUI/custom_nodes`). Restart ComfyUI. Older piFlow versions
   don't have the pi-H3 1.5 adapters.
3. **Download** the files in [downloads.md](downloads.md). The default T2V needs 47.6 GB; the other modes and speeds need more.
   Put them on an SSD if you can.
4. **Load** `The_frizzy1_minimax-h3-ultimate-max-12gb_v1.0.0.json` and press **Run**: it makes a T2V with the default prompt,
   1280x736, 5 s, with sound. The video lands in `ComfyUI/output/video/H3_Ultimate_Max_00001_.mp4`.

## Settings (on the Max node)

| Setting | Default | What it does |
|---|---|---|
| Mode | T2V | which of the 8 modes runs (see below) |
| Prompt | rainy-street prompt in MiniMax's format | pi-H3 1.5 likes detailed prompts: shot, soundscape, music ([MiniMax's guide](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)) |
| Length (s) | 5 | rounded up to H3's frame steps (5 s = 124 frames at 24 fps) |
| Aspect ratio | 16:9 | the shape, unless a First frame sets it |
| Megapixels | 0.9 | the size you get: 0.9 = 1280x736, 0.4 = 864x480 |
| Speed | pi-H3 4 steps | sets the LoRA or adapter, steps, schedule, sampler and decode by itself |
| Seed | 42 | same seed, same clip |
| Guide 1-3 at (s) | 1.5 / 3 / 5 | Multiframe: when the video passes through each guide frame |
| Upscale | RelayVSR 2x | Off = H3 at full size · RelayVSR 2x = H3 at half size, then 2x to your size · Full HD = short side 1088 (gentle H3 refine, slow) |
| Frame interpolation 2x | off | RIFE 4.25, 24 → 48 fps (beta) |
| Sparse attention | off | ComfyUI's built-in Sol attention |
| Model files | | pick your own file names here |
| Your LoRA 1 / 2 | strength 0 | your own LoRAs; strength 0 = off |

pi-H3 on **R2V, Multiframe and ControlNet is beta**: those modes run on H3's Ref2VA model, and piFlow's docs say the
pi-H3 adapters are made for FL2VA.

## Inputs and modes

**The 9 boxes on the right of this note are the inputs.** They start **bypassed** (see-through purple), so a T2V runs right away.

**To use one:** click it, press **Ctrl+B** (it turns solid), then load your picture or video into it. Ctrl+B again switches it back off.

**Only switch on what your mode uses.** ComfyUI checks every switched-on input before a run, also when the mode never reads it. If your mode needs an input that is still bypassed, the run stops at a "Needs ..." node that names it, instead of quietly making a T2V.

**The inputs, top to bottom**
1. **First frame**: the picture the video starts on (I2V, First + last frame). The video takes the picture's shape: it is centre-cropped, never stretched.
2. **Last frame**: the picture the video ends on (Last frame, First + last frame).
3. **Reference 1**: a person, object or place to put in the video (R2V, Multiframe, ControlNet). Write `<Picture 1>` in the prompt where it belongs.
4. **Reference 2**: a second one, `<Picture 2>` in the prompt. Optional.
5. **Video**: ControlNet reads the pose of the person in it; Extend continues it.
6. **Guide frame 1, 2, 3**: Multiframe only. Pictures the video passes through, at the times set by **Guide 1-3 at (s)** on the node (1.5, 3 and 5 s to start with).
7. **Reference sound**: a voice or sound for H3 to take after (R2V, Multiframe, ControlNet). Write `<Audio 1>` in the prompt, e.g. `<Picture 1> says "..." in the voice of <Audio 1>`. It is a reference, not a soundtrack: H3 makes new sound that sounds like it. Optional.

**The modes** (Mode dropdown on the node)

| Mode | You get | Switch on |
|---|---|---|
| T2V | a video from the prompt alone | nothing |
| I2V (first frame) | the video starts on your picture | First frame |
| Last frame | the video ends on your picture | Last frame |
| First + last frame | it goes from one picture to the other | First + Last frame |
| R2V (references) | your person, object or place in a new scene | Reference 1 (+ 2, + sound) |
| Multiframe | references plus pictures it passes through at set times | Guide frames (+ references) |
| ControlNet (pose) | the moves of the person in your video, in your prompt's look | Video (+ references) |
| Extend (continue a clip) | your clip, continued | Video |

**Extend:** the last 22 frames (~0.9 s) of your clip **and their sound** start the new clip, so the join doesn't jump. Set Aspect ratio to your clip's shape, and trim the first ~0.9 s when you join the clips. For a long video, load the result back in and extend again. **Extend: keep the clip's sound** off = the new clip starts silent.

**The output**
- **Result** (right of the node) plays the video and saves it as `ComfyUI/output/video/H3_Ultimate_Max_00001_.mp4` (the number counts up).
- **Size:** your **Megapixels** (sides on a 32 px grid) in the **Aspect ratio** shape, or in the First frame's shape. Upscale RelayVSR 2x gives the same size, faster. Full HD gives short side 1088.
- **24 fps with sound** (48 fps with Frame interpolation). Length: **Length (s)** rounded up to H3's frame steps (5 s = 124 frames).

## Errors you might get

| You see | Fix |
|---|---|
| Missing node types when you load the workflow | ComfyUI-piFlow isn't installed, or ComfyUI wasn't restarted after installing it |
| A red loader (missing model) | you don't have that file. ComfyUI checks every loader, even unused ones: point it at any file you have in the same folder; it never loads unless your settings use it |
| The run stops at a "Needs ..." node | your Mode needs an input that is still bypassed: click it, Ctrl+B |
| An error from the pi-H3 adapter | update ComfyUI-piFlow to 1.4.3 or newer |
| Out of memory | Megapixels 0.4, close other apps (the browser too), 32 GB RAM |
| Very slow first run | the first run loads 40+ GB of models; from a hard disk that takes much longer. Use an SSD |

## My RTX 3060 times

**Max v1.0.0 on ComfyUI 0.47.4 (8 Dec 2026)**, 5 s T2V, models on an NVMe SSD, in the order they ran (first run =
first job after starting ComfyUI or after changing size / Speed):

| Run | You get | Time |
|---|---|---|
| pi-H3 4 steps, 0.9, RelayVSR 2x (the default) | 1280x736 | 96.0 s first run · 56.0 s second run |
| pi-H3 2 steps, 0.9, RelayVSR 2x | 1280x736 | 46.1 s · 45.8 s |
| pi-H3 4 steps, 0.4, Upscale Off | 864x480 | 88.4 s (first at this size) |
| pi-H3 2 steps, 0.4, Upscale Off | 864x480 | 62.1 s (first at this size) |
| MiniMax turbo, 0.9, RelayVSR 2x | 1280x736 | 198.7 s (first run with that LoRA) · 98.9 s warm |

Peak VRAM 11.6 GB, peak RAM of ComfyUI 12 to 21 GB. Every output: 124 frames, 24 fps, sound.

**The other modes on ComfyUI 0.47.4 (9 Dec 2026)**, Megapixels 0.9, RelayVSR 2x, 5 s, in this order after a fresh
start (two times = first run / again with another seed):

| Run | You get | pi-H3 4 steps | pi-H3 2 steps |
|---|---|---|---|
| I2V, a 16:9 picture as first frame | 1312x736 | 91.9 s (first job after start) / 65.9 s | 52.6 s |
| R2V, 2 reference pictures (pi-H3: beta) | 1280x736 | 79.7 s / 56.5 s | 48.5 s |
| Multiframe, 3 guide frames (pi-H3: beta) | 1280x736 | 66.7 s / 55.5 s | 40.2 s |
| ControlNet (pose) + 1 reference (pi-H3: beta) | 1280x736 | 193.5 s (pose model loads) / 90.3 s | 67.4 s |
| Extend a 5 s clip | 1280x736 | 86.5 s / 58.9 s | 47.0 s |

Peak VRAM 11.6 GB, peak RAM of ComfyUI 17 to 24 GB. Last frame and First + last frame were not run again on 0.47.4.

**Every mode, as the beta on ComfyUI 0.47.0 (6 Dec 2026)** (same graph; two times = first run / again with another seed;
(U) = run on MiniMax H3 Ultimate v2.7.0, same nodes for that Speed):

| Run | You get | pi-H3 4 steps | pi-H3 2 steps | MiniMax turbo | Pika Flex | Pika Flex Turbo |
|---|---|---|---|---|---|---|
| T2V, Megapixels 0.9, RelayVSR 2x (the default) | 1280x736 | 79.4 s / 58.8 s | 62.1 s / 39.4 s | 113.3 s | 79.9 s | 62.4 s |
| T2V, Megapixels 0.4, Upscale Off | 864x480 | 82.5 s / 61.1 s | 45.6 s / 33.8 s | 154.1 s | 113.0 s | 81.6 s |
| I2V, a square picture as first frame, 0.9, RelayVSR 2x | 960x960 | 88.4 s / 57.9 s | 68.6 s / 43.6 s | 112.3 s | 81.0 s | 63.7 s |
| I2V, a square picture as first frame, 0.4, Upscale Off | 640x640 | 78.1 s | 38.1 s | 144.7 s | 110.0 s | 76.5 s |
| Last frame, 0.9, RelayVSR 2x | 1280x736 | 89.9 s / 59.7 s | 51.0 s | 119.4 s / 100.1 s (U) | 83.1 s (U) | 63.9 s (U) |
| First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x | 1312x736 | 82.3 s / 64.6 s | 56.0 s | 126.2 s / 113.9 s (U) | 93.3 s (U) | 72.9 s (U) |
| R2V, 2 reference pictures, 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 91.0 s / 65.1 s | 50.5 s / 42.8 s | 83.3 s / 68.1 s (U) | 101.0 s | 66.8 s / 67.1 s (U) |
| Multiframe, 3 guide frames, 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 67.9 s / 59.6 s | 43.3 s | 79.8 s / 67.1 s (U) | 84.9 s (U) | 65.6 s (U) |
| ControlNet (pose), 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 205.7 s / 81.4 s | 70.5 s | 203.9 s / 90.9 s (U) | 110.2 s (U) | 89.2 s (U) |
| Extend a 5 s clip, 0.9, RelayVSR 2x | 1280x736 | 76.7 s / 62.4 s | 57.5 s | 145.1 s / 111.3 s (U) | 89.8 s (U) | 68.8 s (U) |
