# Changelog - Pika H3 Flex I2V · 12 GB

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
