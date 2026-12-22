# Downloads - HunyuanImage 2.1 · 12 GB v1.0.0

Verified from the workflow JSON file. The files were downloaded on 2026-12-05 and their SHA-256 and size matched the Hugging Face listing.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (distilled, fp8) | `hunyuanimage2.1_distilled_fp8_e4m3fn.safetensors` | `diffusion_models/` | 17.45 GB | [Comfy-Org/Hunyuan-Image-2.1](https://huggingface.co/Comfy-Org/Hunyuan-Image-2.1/resolve/main/split_files/diffusion_models/hunyuanimage2.1_distilled_fp8_e4m3fn.safetensors) | JSON |
| Text encoder 1 (Qwen2.5-VL 7B, fp8 scaled) | `qwen_2.5_vl_7b_fp8_scaled.safetensors` | `text_encoders/` | 9.38 GB | [Comfy-Org/Hunyuan-Image-2.1](https://huggingface.co/Comfy-Org/Hunyuan-Image-2.1/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors) | JSON |
| Text encoder 2 (ByT5 small, for text in the picture) | `byt5_small_glyphxl_fp16.safetensors` | `text_encoders/` | 0.44 GB | [Comfy-Org/Hunyuan-Image-2.1](https://huggingface.co/Comfy-Org/Hunyuan-Image-2.1/resolve/main/split_files/text_encoders/byt5_small_glyphxl_fp16.safetensors) | JSON |
| VAE | `hunyuan_image_2.1_vae_fp16.safetensors` | `vae/` | 0.81 GB | [Comfy-Org/Hunyuan-Image-2.1](https://huggingface.co/Comfy-Org/Hunyuan-Image-2.1/resolve/main/split_files/vae/hunyuan_image_2.1_vae_fp16.safetensors) | JSON |

**What the workflow needs:** these four files, 28.09 GB (28,087,960,686 bytes). The Comfy-Org repo is not gated; no login is needed.

SHA-256:
- `hunyuanimage2.1_distilled_fp8_e4m3fn.safetensors`: `a740cf5e71bf3a9087b3e555d8b6e9af0bc45c51d270379dad45d0cf8b202a03`
- `qwen_2.5_vl_7b_fp8_scaled.safetensors`: `cb5636d852a0ea6a9075ab1bef496c0db7aef13c02350571e388aea959c5c0b4`
- `byt5_small_glyphxl_fp16.safetensors`: `516910bb4c9b225370290e40585d1b0e6c8cd3583690f7eec2f7fb593990fb48`
- `hunyuan_image_2.1_vae_fp16.safetensors`: `f2ae19863609206196b5e3a86bfd94f67bd3866f5042004e3994f07e3c93b2f9`

The ComfyUI example page links the old repo name `Comfy-Org/HunyuanImage_2.1_ComfyUI`; Hugging Face now redirects it (HTTP 307) to `Comfy-Org/Hunyuan-Image-2.1`, which is the link used here.

## Optional, not loaded by the workflow

| Role | Filename | Folder | Size | Source | Tested? |
|---|---|---|---|---|---|
| Base model (not distilled, fp8): pick it in the model loader, 20 steps, CFG 3.5 | `hunyuanimage2.1_fp8_e4m3fn.safetensors` | `diffusion_models/` | 17.43 GB | [Comfy-Org/Hunyuan-Image-2.1](https://huggingface.co/Comfy-Org/Hunyuan-Image-2.1/resolve/main/split_files/diffusion_models/hunyuanimage2.1_fp8_e4m3fn.safetensors) | 1 run, 113 s, SHA-256 `9359fca76fd47ad76c68a3b29930462e93d0c08239216a2d4fdcc0dcd4a22574` |

The same repo also holds the refiner (`hunyuanimage2.1_refiner_fp8_e4m3fn.safetensors` 15.04 GB, `hunyuanimage2.1_refiner_bf16.safetensors` 30.08 GB, `hunyuan_image_refiner_vae_fp16.safetensors` 2.52 GB). They were downloaded and tested and are **not** used: see Known issues in the README. The bf16 model files (34.85 and 34.91 GB) and the full-precision text encoder `qwen_2.5_vl_7b.safetensors` (16.58 GB) were not tested. The repo has no GGUF or int8 files (listing read on 2026-12-05).

Licence of the model files: Tencent Hunyuan Community License ([LICENSE](https://huggingface.co/tencent/HunyuanImage-2.1/blob/main/LICENSE)). It does not apply in the EU, the UK or South Korea.
