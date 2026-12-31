# Downloads - Wan 2.2 I2V · 12 GB v1.0.0

Verified from the workflow JSON. Every file was downloaded on 2026-12-31; its SHA-256 and size matched the Hugging Face listing of `Comfy-Org/Wan-2.2`.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model, high-noise expert (Wan 2.2 I2V A14B, fp8 scaled) | `wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` | `diffusion_models/` | 14.3 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/diffusion_models/wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors) | JSON |
| Diffusion model, low-noise expert (Wan 2.2 I2V A14B, fp8 scaled) | `wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors` | `diffusion_models/` | 14.3 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/diffusion_models/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors) | JSON |
| Speed LoRA, high noise (lightx2v 4 steps) | `wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors` | `loras/` | 1.2 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors) | JSON |
| Speed LoRA, low noise (lightx2v 4 steps) | `wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors` | `loras/` | 1.2 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors) | JSON |
| Text encoder | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | `text_encoders/` | 6.7 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors) | JSON |
| VAE | `wan_2.1_vae.safetensors` | `vae/` | 0.25 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/vae/wan_2.1_vae.safetensors) | JSON |

**What the workflow needs:** all six files, about 38.0 GB. The LoRAs are needed even with the Speed LoRA off (ComfyUI checks every loader before a run). The text encoder and VAE are the usual Wan 2.1 / Wan 2.2 files (the same umt5 file is also in `Comfy-Org/Wan-2.1`); if you have them, the new download is about 31.0 GB.

- The template links the old repo names `Comfy-Org/Wan_2.2_ComfyUI_Repackaged` and `Comfy-Org/Wan_2.1_ComfyUI_repackaged`; they redirect to `Comfy-Org/Wan-2.2` and `Comfy-Org/Wan-2.1`.
- The Comfy-Org listing (checked 2026-12-31) has the I2V experts as fp16 (28.6 GB each) and fp8 scaled (14.3 GB each); no int8 or GGUF copy of the I2V experts. Core ComfyUI has no GGUF loader. The fp16 files were not run here.
- The high-noise Speed LoRA is byte-identical to lightx2v's `Wan2.2-I2V-A14B-4steps-lora-rank64-Seko-V1/high_noise_model.safetensors` (same SHA-256 and size); the low-noise file was not compared with lightx2v's.
