# Changelog - Z-Image Turbo · 12 GB
## v1.0.0 (2027-01-02)
- Initial release: built from the ComfyUI template `image_z_image_turbo_int8` (templates 0.11.101), rebuilt without the subgraph into six numbered groups with the inputs in group 1. Core nodes only.
- Same files and settings as the template: `z_image_turbo_int8_convrot.safetensors`, `qwen_3_4b_fp8_mixed.safetensors`, `ae.safetensors`, res_multistep / simple, 8 steps, CFG 1, flow shift 3, zeroed negative.
- Added: an optional 2K upscale pass from the template `utility_z_image_turbo_2k_upscaler` (RealESRGAN x4 → 0.5 → 5 steps dpmpp_2m_sde / beta, denoise 0.33, set in the Detail pass node) behind a Boolean switch, working on the picture just made; a Size input (shape + megapixels), Steps, Seed (2012027, `fixed`) and Pictures per run inputs; pictures go to `output/Z-Image-Turbo/`.
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 1024x1024 in 5.4 to 5.8 s with the models loaded, about 35 s with 2K upscale on. In 12 / 10 / 8 GiB `--reserve-vram` budgets: pixel-identical pictures, whole-GPU peak 12.5 / 10.9 / 8.8 GiB (1.1 GiB of it other programs). Not verified on a 12 GB card.
