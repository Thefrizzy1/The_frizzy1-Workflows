# Downloads - Z-Image Base · 12 GB v1.0.0

Verified from the workflow JSON file. The files were downloaded on 2026-12-12 and their SHA-256 and size matched the Hugging Face listing of Comfy-Org/Z-Image.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (Z-Image base, int8) | `z_image_int8_convrot.safetensors` | `diffusion_models/` | 6.20 GB | [Comfy-Org/Z-Image](https://huggingface.co/Comfy-Org/Z-Image/resolve/main/split_files/diffusion_models/z_image_int8_convrot.safetensors) | JSON |
| Text encoder (Qwen3 4B, fp8 mixed) | `qwen_3_4b_fp8_mixed.safetensors` | `text_encoders/` | 5.63 GB | [Comfy-Org/Z-Image](https://huggingface.co/Comfy-Org/Z-Image/resolve/main/split_files/text_encoders/qwen_3_4b_fp8_mixed.safetensors) | JSON |
| VAE | `ae.safetensors` | `vae/` | 0.34 GB | [Comfy-Org/Z-Image](https://huggingface.co/Comfy-Org/Z-Image/resolve/main/split_files/vae/ae.safetensors) | JSON |

**What the workflow needs:** these three files, 12.17 GB together. The repo is not gated; no login is needed.

| File | Bytes | SHA-256 |
|---|---|---|
| `z_image_int8_convrot.safetensors` | 6,201,001,296 | `eb2b470694fbd9778f15efd309000ea0091312c018c10a352c120b1da9bf4279` |
| `qwen_3_4b_fp8_mixed.safetensors` | 5,631,994,051 | `72450b19758172c5a7273cf7de729d1c17e7f434a104a00167624cba94f68f15` |
| `ae.safetensors` | 335,304,388 | `afc8e28272cd15db3919bacdb6918ce9c1ed22e96cb12c4d5ed0fba823529e38` |

The built-in templates link the old repo names `Comfy-Org/z_image` and `Comfy-Org/z_image_turbo`; both redirect (HTTP 307) to `Comfy-Org/Z-Image` and `Comfy-Org/Z-Image-Turbo`. `ae.safetensors` and the text encoders are the same files in both repos (same SHA-256 in the listings).

## Optional (not loaded by the workflow)
Pick them in the loaders of group 2 if you want them. Both were downloaded, hash-checked and run once.

| Role | Filename | Folder | Size | Source | Bytes | SHA-256 |
|---|---|---|---|---|---|---|
| Text encoder, full (the template's) | `qwen_3_4b.safetensors` | `text_encoders/` | 8.04 GB | [Comfy-Org/Z-Image](https://huggingface.co/Comfy-Org/Z-Image/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors) | 8,044,982,048 | `6c671498573ac2f7a5501502ccce8d2b08ea6ca2f661c458e708f36b36edfc5a` |
| Diffusion model, bf16 (template `image_z_image`) | `z_image_bf16.safetensors` | `diffusion_models/` | 12.31 GB | [Comfy-Org/Z-Image](https://huggingface.co/Comfy-Org/Z-Image/resolve/main/split_files/diffusion_models/z_image_bf16.safetensors) | 12,309,866,400 | `996a67d3ff666946b1c25cbc16d1b1918b6cc0ac166309e23fe3b3d830263dee` |

Not used, not tested: `qwen_3_4b_fp4_mixed.safetensors` (3.48 GB, same repo). The repo holds no GGUF file (listing checked 2026-12-12); GGUF needs a custom node pack, so it is not used.
