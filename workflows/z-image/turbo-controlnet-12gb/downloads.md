# Downloads - Z-Image Turbo ControlNet · 12 GB v1.0.0

Verified from the workflow JSON file. The files were downloaded on 2026-12-14 and their SHA-256 and size matched the Hugging Face listings.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (Z-Image Turbo, int8) | `z_image_turbo_int8_convrot.safetensors` | `diffusion_models/` | 6.20 GB | [Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/diffusion_models/z_image_turbo_int8_convrot.safetensors) | JSON |
| Text encoder (Qwen3 4B, fp8 mixed) | `qwen_3_4b_fp8_mixed.safetensors` | `text_encoders/` | 5.63 GB | [Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/text_encoders/qwen_3_4b_fp8_mixed.safetensors) | JSON |
| VAE (the Flux.1 VAE) | `ae.safetensors` | `vae/` | 0.34 GB | [Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/main/split_files/vae/ae.safetensors) | JSON |
| ControlNet (Fun Union 2.1 lite, 2602, 8 steps) | `Z-Image-Turbo-Fun-Controlnet-Union-2.1-lite-2602-8steps.safetensors` | `model_patches/` | 2.02 GB | [alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1](https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1/resolve/main/Z-Image-Turbo-Fun-Controlnet-Union-2.1-lite-2602-8steps.safetensors) | JSON |

**What the workflow needs:** these four files, 14.19 GB together. None of the repos is gated; no login is needed.

| File | Bytes | SHA-256 |
|---|---|---|
| `z_image_turbo_int8_convrot.safetensors` | 6,201,001,296 | `be517ebd47c912a5626a588e1aeea43e6be4a43c0cdcd2b48a2a780d9f358635` |
| `qwen_3_4b_fp8_mixed.safetensors` | 5,631,994,051 | `72450b19758172c5a7273cf7de729d1c17e7f434a104a00167624cba94f68f15` |
| `ae.safetensors` | 335,304,388 | `afc8e28272cd15db3919bacdb6918ce9c1ed22e96cb12c4d5ed0fba823529e38` |
| `Z-Image-Turbo-Fun-Controlnet-Union-2.1-lite-2602-8steps.safetensors` | 2,016,627,488 | `3ea098db9bd145be525c7e2366920b6d76c5ffd46b3d7aa8169bbc943fdaee35` |

If you already run Z-Image or Z-Image Turbo with core nodes, `ae.safetensors` and the text encoder are the same files.

## Optional

| Role | Filename | Folder | Size | Source |
|---|---|---|---|---|
| The full ControlNet (15 control layers instead of 3) | `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2602-8steps.safetensors` | `model_patches/` | 6.71 GB | [alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1](https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1/resolve/main/Z-Image-Turbo-Fun-Controlnet-Union-2.1-2602-8steps.safetensors) |

Pick it in the fourth loader of group 2. Tested on 9 runs; the 7 with the models loaded and the ControlNet on for all steps (strength 0.65 to 1) took 10.5 to 11.5 s per picture, instead of 8 s; the very first run took 13.7 s and one stopped at 60% of the steps 9.4 s. In those runs it followed a pose picture at strength 0.8, where the lite file needed 1. SHA-256 `d1251cc7bc3486bc61d25c3be498ef394c31c85ddf4ee9137d2e933411f4a689`, 6,712,485,600 bytes.

Not used: the bf16 model (12.31 GB) and the full text encoder `qwen_3_4b.safetensors` (8.04 GB) that the built-in template loads, the nvfp4 model, the Tile ControlNets and the older Union files in the same alibaba-pai repo. The first Union file (`Z-Image-Turbo-Fun-Controlnet-Union.safetensors`, 3.10 GB, the one the template loads) was run once and worked. Repo listings checked 2026-12-14.
