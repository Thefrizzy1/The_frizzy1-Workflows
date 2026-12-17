# Changelog - Mochi 1 Preview · 12 GB
## v1.0.0 (2026-12-10)
- Initial release: Genmo Mochi 1 Preview text to video, rebuilt from the ComfyUI example graph (`mochi_text_to_video_example`) into numbered groups with the inputs in group 1. Core nodes only.
- Loads the Comfy-Org fp8 scaled model and fp8 scaled T5-XXL instead of the example's bf16 / fp16 files. Sampler settings are the example's: 848x480, 37 frames, 30 steps, CFG 4.5, euler / simple.
- Changed against the example: `VAEDecodeTiled` (512 / 64 / 64 / 8) instead of `VAEDecode`, and an H.264 MP4 at 30 fps (the authors' frame rate) instead of an animated WebP at 24 fps.
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 37 frames in 3 min 16 s, 61 frames in 5 min 58 s. In a 12 GiB budget (`--reserve-vram 11.42`) the same clips came out, but the whole GPU peaked at 13.0 GiB (37 frames) and 17.7 GiB (61 frames, decode). Not verified on a 12 GB card.
