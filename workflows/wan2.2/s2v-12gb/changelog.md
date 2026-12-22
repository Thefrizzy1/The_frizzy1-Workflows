# Changelog - Wan 2.2 S2V · 12 GB
## v1.0.0 (2026-12-19)
- Initial release, built from the ComfyUI template `video_wan2_2_14B_s2v`. The template's "Video S2V Extend" subgraphs are laid out flat as parts 2 and 3 in numbered groups, with the inputs in group 1. Core nodes only.
- No 4-step lightx2v speed LoRA: in the lab's tests it kept the face almost still (cyborg picture, also at strength 0.5 / 8 steps) and smeared moving hands (doll picture). The template's no-LoRA settings are used instead (CFG 6, its Chinese negative prompt), at 10 steps instead of 20.
- Part 3 is behind a switch (off = two parts, 158 frames, 9.9 s at 16 fps; on = 238 frames, 14.9 s). The template always runs three parts.
- The video keeps the picture's shape with the area of Size x Size (640 = the template's 640x640) instead of a fixed square.
- The template's first-frame fix is kept: the first latent frame is decoded twice and 3 frames are dropped. That matches the authors' code; dropping only 1 put the mouth 2 frames behind the speech.
- Loads the Comfy-Org files from their current repo names (`Comfy-Org/Wan-2.2`, `Comfy-Org/Wan-2.1`).
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 19 min 35 s for a 10 s video (no VRAM limit), 19 min 46 s inside a 12 GiB VRAM budget. Not verified on a 12 GB card.
