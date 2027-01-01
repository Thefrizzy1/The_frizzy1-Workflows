# Changelog - Wan 2.2 T2V · 12 GB
## v1.0.0 (2027-01-01)
- Initial release, built from the ComfyUI template `video_wan2_2_14B_t2v`. The template's subgraph is laid out flat in six numbered groups, with the inputs in group 1. Core nodes only.
- Speed LoRA (lightx2v 4 steps V1.1, CFG 1) on by default; the template ships with it off (20 steps, CFG 3.5). On the lab card a clip took 101 s with it and 17 min 12 s without; the 20-step take had about twice the motion. One switch turns it off.
- Width and height inputs at the authors' 480p size 832x480 (the template: 640x640), and the length is set in seconds (5 s = 81 frames).
- Loads the Comfy-Org files from their current repo name (`Comfy-Org/Wan-2.2`).
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 101 to 107 s for 81 frames with the Speed LoRA, with no VRAM limit and inside 12 and 10 GiB budgets (pixel-identical videos). Not verified on a 12 GB card.
