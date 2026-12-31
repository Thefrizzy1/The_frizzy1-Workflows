# Changelog - Wan 2.2 I2V · 12 GB
## v1.0.0 (2026-12-31)
- Initial release, built from the ComfyUI template `video_wan2_2_14B_i2v`. The template's subgraph is laid out flat in six numbered groups, with the inputs in group 1. Core nodes only.
- Speed LoRA (lightx2v 4 steps, CFG 1) on by default; the template ships with it off (20 steps, CFG 3.5). On the lab card a clip took about 2 min with it and 17 min 50 s without, and the LoRA take kept the cyborg face closer to the picture. One switch turns it off.
- The video keeps the picture's shape with the area of Size x Size (640 = the template's 640x640) instead of a fixed square, and the length is set in seconds (5 s = 81 frames).
- Loads the Comfy-Org files from their current repo name (`Comfy-Org/Wan-2.2`).
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 107 to 119 s for 81 frames with the Speed LoRA, with no VRAM limit and inside 12 and 10 GiB budgets (pixel-identical videos). Not verified on a 12 GB card.
