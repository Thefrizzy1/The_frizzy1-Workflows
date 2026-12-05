# Changelog - HunyuanImage 2.1 · 12 GB
## v1.0.0 (2026-12-05)
- Initial release: built from the official ComfyUI example for HunyuanImage 2.1 (ComfyUI 0.45.3 has no built-in template) and restructured into five numbered groups with the inputs in group 1. Core nodes only.
- Loads the Comfy-Org fp8 files: `hunyuanimage2.1_distilled_fp8_e4m3fn.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `byt5_small_glyphxl_fp16.safetensors`, `hunyuan_image_2.1_vae_fp16.safetensors`. 8 steps, CFG 1, euler / simple, 2048x2048.
- Changes to the example: distilled fp8 model and its 8 steps / CFG 1 instead of the base model at 20 / 3.5, a Size input (shape + megapixels), seed fixed at 5122026, pictures go to `output/HunyuanImage/`, and the example's refiner is left out (it drew a woven pattern in 7 of 7 refined pictures).
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 2048x2048 in 25 to 26 s, whole-GPU peak 22.5 to 23.1 GiB without a limit; in a 10 GiB `--reserve-vram` budget 26 to 28 s at 11.2 GiB whole GPU, pixel-identical pictures. Not verified on a 12 GB card.
