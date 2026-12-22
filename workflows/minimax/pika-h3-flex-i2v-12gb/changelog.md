# Changelog - Pika H3 Flex · 12 GB

## v3.0.1 (2026-12-20)
- **Fix for ComfyUI 0.49:** the **Upscale** list had old choices there. Now it shows Off, RelayVSR 2x and Full HD 1088p again. ComfyUI 0.49 reads a second copy of the settings that is saved in the file, and that copy was old. On 0.47 the file was already right.
- Checked by opening it in ComfyUI 0.47.4 and 0.49.1: both get the right settings. No new test run. Nodes and links are the same.
- v3.0.0 moved to `source/`.

## v3.0.0 (2026-12-06)
- **One workflow for every H3 mode:** `The_frizzy1_pika-h3-flex-12gb_v3.0.0.json` is my MiniMax H3 Ultimate graph (v2.6.0) with Pika's sampling in place of the MiniMax turbo LoRA: T2V, I2V, last frame, first + last frame, R2V, Multiframe, ControlNet (pose) and Extend, all with sound; Upscale Off / RelayVSR 2x / Full HD, Frame interpolation 2x (RIFE, beta), Sparse attention and your two LoRA slots. Core nodes only.
- **Speed** dropdown: **Pika Flex (6 steps)** (default): the Flex LoRA for the mode's H3 model (`pika_h3_flex_fl2va_v1` or `pika_h3_flex_ref2va_v1`), Pika's 6-step sigma list, `lcm`, CFG 1. **Pika Flex Turbo (4 steps)**: the Turbo lite LoRAs, 4 steps `simple`, shift 6 (FL2VA) or 12 (Ref2VA) and 3 for the sound, `lcm`. The settings of my v2.1.0 files, and the same nodes as the two Pika choices of MiniMax H3 Ultimate v2.7.0.
- Opens on T2V at 1280x736 (Megapixels 0.9 + RelayVSR 2x) with Pika Flex.
- The two v2.1.0 files (I2V and R2V) moved to `source/`; their screenshots are `samples/workflow-i2v.png` and `samples/workflow-r2v.png`.
- Downloads: 17 files for every mode (~78 GB), 11 for the FL2VA modes (~50 GB). ComfyUI checks every loader in every mode, see the README.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, models on an NVMe SSD, 5 s) through the ComfyUI frontend export: all 8 modes with both Speeds, at Megapixels 0.4 Upscale Off and 0.9 RelayVSR 2x (32 settings). Every output 124 frames, 24 fps, with sound, the expected size. T2V 1280x736 with RelayVSR: Pika Flex 88.7 s / 79.8 s, Pika Flex Turbo 70.8 s / 61.9 s (first run / again). Same video as Ultimate v2.7.0's Pika choices, and in T2V and R2V as the v2.1.0 files, at the same seed.

## v2.1.0 (2026-12-01)
- **New file: `The_frizzy1_pika-h3-flex-r2v-12gb_v2.1.0.json`**, references to video: one or two pictures + a prompt → video with sound on H3 Ref2VA with the Pika Flex Ref2VA LoRA (ComfyUI's `video_pika_h3_flex_ref2va` recipe: 6 Pika steps, `lcm`, CFG 1). **Turbo** switch for the Pika Flex Turbo ref2va lite LoRA (4 steps, simple, shift 12 / 3). One node, seconds and megapixel maths, App mode. Defaults: the template's pilot + station pictures and its prompt.
- Tested on the RTX 3060 (ComfyUI 0.47.0): the R2V file with one picture 129.2 s; the same recipe with the template's two pictures 126.0 s (6 steps) and 90.9 s (Turbo).
- The I2V file is unchanged apart from its note (v2.1.0, points to the R2V file). v2.0.0 kept in `source/`.

## v2.0.0 (2026-12-01)
- **One node**: the 44-node graph is now the **Pika H3 Flex** node with every setting on it (start / end frame loaders on the left, Result on the right); the v1.0.0 groups, links and values are inside it. App mode: both pictures + the 8 main settings.
- **Text to video**: new switch **Use the start frame** (on by default). Off = the size comes from **Aspect ratio** + **Megapixels** (ResolutionSelector, x32), as in ComfyUI's `video_pika_h3_flex_t2v` template.
- The RelayVSR 2x group is its own small grey node (bypassed); select it and press Ctrl+B to use it. Its save is inside.
- Seconds label says the frame maths: 24 fps, rounded up to 17k + 5 (5 s = 124 frames).
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0): I2V 6 steps 123.2 s, Turbo 108.8 s, T2V 121.6 s, peak VRAM 11.6 to 11.7 GiB. With the 2x node on: 171.6 s for both videos (640x640 and 1280x1280).
- v1.0.0 kept in `source/`.

## v1.0.0 (2026-11-24)
- Initial release. Built from ComfyUI's built-in template `video_pika_h3_flex_fl2va` (template pack 0.11.101): MiniMax H3 FL2VA int8 + Pika Flex FL2VA LoRA, the Pika 6-step sigma list, `lcm`, CFG 1, audio through the H3 audio VAE. Taken out of the subgraph into 7 numbered groups; the 8 inputs are in group 1 (App mode).
- Changed from the template: the video size is the start frame resized to 0.4 MP (shape kept, 32 px grid) instead of the picture's full size; the end frame is optional (Boolean switch, off).
- Added: **Turbo** switch for the community Pika Flex Turbo LoRA (lite r32 file, 4 steps, shift 6 / 3); group 7 (bypassed) **RelayVSR 2x** from the template `utility_relayvsr_video_x2_upscale` (1 step, CFG 1, VSR Decode).
- Tested on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB, 64 GB RAM: 5 s at 800x544 in 94.6 to 100.8 s (6 steps), 65.1 to 70.1 s (Turbo); forest + 2x (1600x1088) 110.1 to 112.3 s. In a 10 GiB `--reserve-vram` budget the whole GPU peaked at 11.3 GiB with identical videos; process RAM reached 29.2 GiB. Not run on a 12 GB card.
