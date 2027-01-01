# Downloads - Wan 2.2 T2V · 12 GB v1.0.0

Verified from the workflow JSON. Every file was downloaded on 2027-01-01; its SHA-256 and size matched the Hugging Face listing of `Comfy-Org/Wan-2.2`.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model, high-noise expert (Wan 2.2 T2V A14B, fp8 scaled) | `wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors` | `diffusion_models/` | 14.3 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/diffusion_models/wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors) | JSON + SHA-256 |
| Diffusion model, low-noise expert (Wan 2.2 T2V A14B, fp8 scaled) | `wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors` | `diffusion_models/` | 14.3 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/diffusion_models/wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors) | JSON + SHA-256 |
| Speed LoRA, high noise (lightx2v 4 steps, V1.1) | `wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors` | `loras/` | 1.2 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors) | JSON + SHA-256 |
| Speed LoRA, low noise (lightx2v 4 steps, V1.1) | `wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors` | `loras/` | 1.2 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors) | JSON + SHA-256 |
| Text encoder | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | `text_encoders/` | 6.7 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors) | JSON + SHA-256 |
| VAE | `wan_2.1_vae.safetensors` | `vae/` | 0.25 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/vae/wan_2.1_vae.safetensors) | JSON + SHA-256 |

**What the workflow needs:** all six files, about 38.0 GB. The LoRAs are needed even with the Speed LoRA off (ComfyUI checks every loader before a run). The text encoder and VAE are the same files the [S2V](../s2v-12gb) workflow uses; if you have them, the new download is about 31.0 GB.

- The template links the old repo name `Comfy-Org/Wan_2.2_ComfyUI_Repackaged` (and `Wan_2.1_ComfyUI_repackaged` for the text encoder); both redirect (HTTP 307, checked 2027-01-01) to `Comfy-Org/Wan-2.2` / `Comfy-Org/Wan-2.1`.
- The Comfy-Org listing (checked 2027-01-01) has the T2V experts as fp16 (28.6 GB each) and fp8 scaled (14.3 GB each); no int8 or GGUF copy. Core ComfyUI has no GGUF loader. The fp16 files were not run here.
- Both Speed LoRA files are byte-identical to lightx2v's `Wan2.2-T2V-A14B-4steps-lora-rank64-Seko-V1.1/{high,low}_noise_model.safetensors` (same SHA-256 and size in the two Hugging Face listings). lightx2v has newer T2V LoRAs (250928, V2.0); they were not tried.
