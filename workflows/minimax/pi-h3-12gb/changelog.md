# Changelog - pi-H3 2-step · 12 GB
## v1.0.0 (2026-12-01)
- Initial release. MiniMax H3 FL2VA (pruned int8) + Lakonik's pi-H3 2-step DWD adapter, with the recipe from ComfyUI-piFlow's `pi-H3-DWD` workflow: euler, pi-Flow Scheduler (max_raw_t 0.93 / 0.96, final step 0.6), shift 12 / 3, CFG 1, DWD Decode.
- One node: text to video, start frame, end frame or both; seconds → frames (24 fps, 17k + 5); aspect ratio + megapixels → size (x32); a Steps setting (2 or 4, with the matching adapter file); a sparse-attention switch (off); App mode.
- One adapter loader: with both the 2- and 4-step loaders in one graph (as in ComfyUI-piFlow's workflow) a 2-step run took 95 s instead of 47 s on the RTX 3060.
- RelayVSR 2x as its own bypassed node.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`): text to video 56.8 s, start frame 58.5 s, start + end frame 59.9 s (864x480, 5 s); 1280x736 113.9 s; with the 2x node 81.8 s. Peak VRAM 11.3 to 11.4 GiB, ComfyUI RAM 18.4 to 20.8 GB.
- Needs the ComfyUI-piFlow node pack (tested at commit 4355cc4).
