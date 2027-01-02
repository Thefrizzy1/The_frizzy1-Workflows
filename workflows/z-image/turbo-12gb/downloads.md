# Downloads - Z-Image Turbo · 12 GB v1.0.0

Verified from the workflow JSON file. The four files were downloaded on 2027-01-02 and their SHA-256 and size matched the Hugging Face listings; every link below answered with a redirect to the file and the listed size (checked 2027-01-02).

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (Z-Image-Turbo, int8) | `z_image_turbo_int8_convrot.safetensors` | `diffusion_models/` | 6.20 GB | [Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/diffusion_models/z_image_turbo_int8_convrot.safetensors) | JSON + SHA-256 |
| Text encoder (Qwen3 4B, fp8 mixed) | `qwen_3_4b_fp8_mixed.safetensors` | `text_encoders/` | 5.63 GB | [Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/text_encoders/qwen_3_4b_fp8_mixed.safetensors) | JSON + SHA-256 |
| VAE | `ae.safetensors` | `vae/` | 0.34 GB | [Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/vae/ae.safetensors) | JSON + SHA-256 |
| Upscaler (for 2K upscale) | `RealESRGAN_x4plus.safetensors` | `upscale_models/` | 0.07 GB | [Comfy-Org/Real-ESRGAN](https://huggingface.co/Comfy-Org/Real-ESRGAN/resolve/main/RealESRGAN_x4plus.safetensors) | JSON + SHA-256 |

**What the workflow needs:** all four files, 12.24 GB together, also with 2K upscale off (ComfyUI checks every loader before a run). None of the repos is gated; no login is needed.

| File | Bytes | SHA-256 |
|---|---|---|
| `z_image_turbo_int8_convrot.safetensors` | 6,201,001,296 | `be517ebd47c912a5626a588e1aeea43e6be4a43c0cdcd2b48a2a780d9f358635` |
| `qwen_3_4b_fp8_mixed.safetensors` | 5,631,994,051 | `72450b19758172c5a7273cf7de729d1c17e7f434a104a00167624cba94f68f15` |
| `ae.safetensors` | 335,304,388 | `afc8e28272cd15db3919bacdb6918ce9c1ed22e96cb12c4d5ed0fba823529e38` |
| `RealESRGAN_x4plus.safetensors` | 66,857,836 | `37f9a931c215f040aa6d50f711f2cb115f713c46df1d0d6469a8bd7bfe9a60bb` |

The template links the old repo names `Comfy-Org/z_image_turbo` and `Comfy-Org/Real-ESRGAN_repackaged`; both now redirect to the names above. If you already run Z-Image (base) with core nodes, the text encoder and `ae.safetensors` are the same files.

Not used, not tested: the other files in [Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo) (listing checked 2027-01-02): `z_image_turbo_bf16.safetensors` (12.31 GB, the bf16 template's model), `z_image_turbo_nvfp4.safetensors` (4.51 GB), `qwen_3_4b.safetensors` (8.04 GB), `qwen_3_4b_fp4_mixed.safetensors` (3.48 GB) and `z_image_turbo_distill_patch_lora_bf16.safetensors` (0.16 GB). Core ComfyUI has no GGUF loader; for GGUF see [z-image/turbo](../turbo).
