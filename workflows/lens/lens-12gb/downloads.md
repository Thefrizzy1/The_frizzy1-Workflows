# Downloads - Lens + Lens Turbo · 12 GB v1.0.0

Verified from the workflow JSON. Every file was downloaded on 2026-12-06 and its SHA-256 and size matched the Hugging Face file listing of `Comfy-Org/Lens`.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Lens Turbo, Turbo file | `lens_turbo_mxfp8.safetensors` | `diffusion_models/` | 5.56 GB | [Comfy-Org/Lens](https://huggingface.co/Comfy-Org/Lens/resolve/main/diffusion_models/lens_turbo_mxfp8.safetensors) | JSON |
| Lens, Lens file | `lens_mxfp8.safetensors` | `diffusion_models/` | 5.56 GB | [Comfy-Org/Lens](https://huggingface.co/Comfy-Org/Lens/resolve/main/diffusion_models/lens_mxfp8.safetensors) | JSON |
| Text encoder GPT-OSS 20B, both files | `gpt_oss_20b_nvfp4.safetensors` | `text_encoders/` | 13.24 GB | [Comfy-Org/Lens](https://huggingface.co/Comfy-Org/Lens/resolve/main/text_encoders/gpt_oss_20b_nvfp4.safetensors) | JSON |
| FLUX.2 VAE, both files | `flux2-vae.safetensors` | `vae/` | 0.34 GB | [Comfy-Org/Lens](https://huggingface.co/Comfy-Org/Lens/resolve/main/vae/flux2-vae.safetensors) | JSON |

Each workflow needs one Lens model plus the text encoder and VAE, 19.13 GB; both need 24.69 GB.

Optional, not loaded by the workflows: the full-precision files, to pick in the model loader of group 2. They drew the same pictures with small differences in detail.

- [lens_turbo_bf16.safetensors](https://huggingface.co/Comfy-Org/Lens/resolve/main/diffusion_models/lens_turbo_bf16.safetensors), 8.21 GB
- [lens_bf16.safetensors](https://huggingface.co/Comfy-Org/Lens/resolve/main/diffusion_models/lens_bf16.safetensors), 8.21 GB

The authors' third model, Lens-Base (50 steps), is not in the Comfy-Org repo (listing checked 2026-12-06) and was not run.
