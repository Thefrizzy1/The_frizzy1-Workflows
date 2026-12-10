# Downloads - Mochi 1 Preview · 12 GB v1.0.0

Read from the workflow JSON. Every needed file was downloaded on 2026-12-10 and its SHA-256 and size matched the Hugging Face listing of [Comfy-Org/Mochi-Preview](https://huggingface.co/Comfy-Org/Mochi-Preview) (the repo was called `Comfy-Org/mochi_preview_repackaged`; the old name redirects).

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (fp8 scaled) | `mochi_preview_fp8_scaled.safetensors` | `diffusion_models/` | 10.03 GB | [Comfy-Org/Mochi-Preview](https://huggingface.co/Comfy-Org/Mochi-Preview/resolve/main/split_files/diffusion_models/mochi_preview_fp8_scaled.safetensors) | JSON · SHA-256 |
| Text encoder (T5-XXL, fp8 scaled) | `t5xxl_fp8_e4m3fn_scaled.safetensors` | `text_encoders/` | 5.16 GB | [Comfy-Org/Mochi-Preview](https://huggingface.co/Comfy-Org/Mochi-Preview/resolve/main/split_files/text_encoders/t5xxl_fp8_e4m3fn_scaled.safetensors) | JSON · SHA-256 |
| Video VAE | `mochi_vae.safetensors` | `vae/` | 0.92 GB | [Comfy-Org/Mochi-Preview](https://huggingface.co/Comfy-Org/Mochi-Preview/resolve/main/split_files/vae/mochi_vae.safetensors) | JSON · SHA-256 |

Total needed: 16.11 GB. Folders are inside `ComfyUI/models/`.

The T5-XXL file is the same one FLUX.1 and SD 3.5 workflows use (same name, same SHA-256 as listed in this repo); if you have it, skip it.

## Optional, not in the JSON and not run here

The full-precision files the ComfyUI example graph loads. Pick them in the loaders of group 2. The links were checked on 2026-12-10 (they answer, sizes as listed); the files were not downloaded.

| Role | Filename | Folder | Size | Source |
|---|---|---|---|---|
| Diffusion model (bf16) | `mochi_preview_bf16.safetensors` | `diffusion_models/` | 20.06 GB | [Comfy-Org/Mochi-Preview](https://huggingface.co/Comfy-Org/Mochi-Preview/resolve/main/split_files/diffusion_models/mochi_preview_bf16.safetensors) |
| Text encoder (T5-XXL, fp16) | `t5xxl_fp16.safetensors` | `text_encoders/` | 9.79 GB | [Comfy-Org/Mochi-Preview](https://huggingface.co/Comfy-Org/Mochi-Preview/resolve/main/split_files/text_encoders/t5xxl_fp16.safetensors) |

The repo also holds an all-in-one checkpoint (`all_in_one/mochi_preview_fp8_scaled.safetensors`, 15.84 GB) for `CheckpointLoaderSimple`; this workflow does not use it. There are no GGUF or int8 files in the Comfy-Org repo (listing saved 2026-12-10).
