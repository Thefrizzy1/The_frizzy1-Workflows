# Downloads - FLUX.1 Krea [dev] · 12 GB v1.0.0

Verified from the workflow JSON. Every file was downloaded on 2026-12-07 and its SHA-256 and size matched the Hugging Face file listing of its repo.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| FLUX.1 Krea [dev], fp8 scaled | `flux1-krea-dev_fp8_scaled.safetensors` | `diffusion_models/` | 11.90 GB | [Comfy-Org/Flux-1-Krea-Dev](https://huggingface.co/Comfy-Org/Flux-1-Krea-Dev/resolve/main/split_files/diffusion_models/flux1-krea-dev_fp8_scaled.safetensors) | JSON |
| Text encoder CLIP-L | `clip_l.safetensors` | `text_encoders/` | 0.25 GB | [comfyanonymous/flux_text_encoders](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors) | JSON |
| Text encoder T5-XXL, fp8 scaled | `t5xxl_fp8_e4m3fn_scaled.safetensors` | `text_encoders/` | 5.16 GB | [comfyanonymous/flux_text_encoders](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn_scaled.safetensors) | JSON |
| FLUX VAE | `ae.safetensors` | `vae/` | 0.34 GB | [Comfy-Org/Lumina-Image-2](https://huggingface.co/Comfy-Org/Lumina-Image-2/resolve/main/split_files/vae/ae.safetensors) | JSON |

17.65 GB in total. The last three are the same files FLUX.1 [dev] uses.

Optional, not loaded by the workflow: the full-precision T5-XXL the template loads, to pick as `clip_name2` in the text encoder loader of group 2. On one seed it drew the same picture with small differences in detail.

- [t5xxl_fp16.safetensors](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp16.safetensors), 9.79 GB

`Comfy-Org/Flux-1-Krea-Dev` holds only the fp8 scaled model file (listing checked 2026-12-07). The authors' full file (`black-forest-labs/FLUX.1-Krea-dev`, 23.80 GB, gated) was not run.

Licence: the model is under the FLUX.1 [dev] Non-Commercial License. The text encoder repo is Apache-2.0.
