# Changelog - pi-H3 (2 or 4 steps) · 12 GB
## v1.1.0 (2026-12-05)
- **Upscale with RelayVSR 2x** is a switch on the node (was a separate bypassed node that doubled the size). **Megapixels stays the size you get**: with the switch on, H3 makes half the width and height (rounded up to its 32 px grid), RelayVSR 2x doubles it and a centre crop of at most 32 px gives your size. 0.9 = 1280x736 from a 640x384 draft, 3.5 = 2560x1440 from 1280x736.
- With the switch on, the start and end frames go in at the half size H3 makes (centre crop, no stretching).
- ComfyUI checks the RelayVSR loaders even with the switch off: the two RelayVSR files (5.3 GB) are now listed as required, or point the loaders at any file you have.
- How to use note: the switch, the 4-step file, the RTX 3060 times for 2 and 4 steps (4 Dec) and v1.1.0's RelayVSR runs.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, models on an NVMe SSD, 5 s) through the ComfyUI frontend export: 2 steps 864x480 57.7 s, 2 steps 1280x736 with RelayVSR 56.1 s, 4 steps 1280x736 with RelayVSR 68.9 s, 4 steps start frame 1280x736 with RelayVSR 70.1 s, 4 steps 2560x1440 with RelayVSR 272.4 s.
- v1.0.0 kept in `source/`.
## v1.0.0 (2026-12-01)
- Initial release. MiniMax H3 FL2VA (pruned int8) + Lakonik's pi-H3 2-step DWD adapter, with the recipe from ComfyUI-piFlow's `pi-H3-DWD` workflow: euler, pi-Flow Scheduler (max_raw_t 0.93 / 0.96, final step 0.6), shift 12 / 3, CFG 1, DWD Decode.
- One node: text to video, start frame, end frame or both; seconds → frames (24 fps, 17k + 5); aspect ratio + megapixels → size (x32); a Steps setting (2 or 4, with the matching adapter file); a sparse-attention switch (off); App mode.
- One adapter loader: with both the 2- and 4-step loaders in one graph (as in ComfyUI-piFlow's workflow) a 2-step run took 95 s instead of 47 s on the RTX 3060.
- RelayVSR 2x as its own bypassed node.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`): text to video 56.8 s, start frame 58.5 s, start + end frame 59.9 s (864x480, 5 s); 1280x736 113.9 s; with the 2x node 81.8 s. Peak VRAM 11.3 to 11.4 GiB, ComfyUI RAM 18.4 to 20.8 GB.
- Needs the ComfyUI-piFlow node pack (tested at commit 4355cc4).
