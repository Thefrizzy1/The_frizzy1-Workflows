# Downloads - Qwen-Image-Edit 2511 v1.0.0

Verified from the workflow JSON. The five files were downloaded on 2026-12-13 and each one's size and SHA-256 matched the Hugging Face repository listing.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (int8 convrot, default) | `qwen_image_edit_2511_int8_convrot.safetensors` | `diffusion_models/` | 20.5 GB | [Comfy-Org/Qwen-Image-Edit](https://huggingface.co/Comfy-Org/Qwen-Image-Edit/resolve/main/split_files/diffusion_models/qwen_image_edit_2511_int8_convrot.safetensors) | JSON |
| Text encoder | `qwen_2.5_vl_7b_fp8_scaled.safetensors` | `text_encoders/` | 9.4 GB | [Comfy-Org/Qwen-Image](https://huggingface.co/Comfy-Org/Qwen-Image/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors) | JSON |
| VAE | `qwen_image_vae.safetensors` | `vae/` | 0.25 GB | [Comfy-Org/Qwen-Image](https://huggingface.co/Comfy-Org/Qwen-Image/resolve/main/split_files/vae/qwen_image_vae.safetensors) | JSON |
| Lightning LoRA (4 steps) | `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors` | `loras/` | 0.85 GB | [lightx2v/Qwen-Image-Edit-2511-Lightning](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning/resolve/main/Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors) | JSON |
| Diffusion model, fp8 (optional swap) | `qwen_image_edit_2511_fp8mixed.safetensors` | `diffusion_models/` | 20.5 GB | [Comfy-Org/Qwen-Image-Edit](https://huggingface.co/Comfy-Org/Qwen-Image-Edit/resolve/main/split_files/diffusion_models/qwen_image_edit_2511_fp8mixed.safetensors) | not in the JSON |

**What the workflow needs:** the first four files, about 31.0 GB. The text encoder and the VAE are the Qwen Image files; if you have them, the new download is about 21.3 GB.

- The Lightning LoRA is required even with Lightning off: ComfyUI checks that every file named in the graph exists.
- The built-in ComfyUI template links the older repository names (`Comfy-Org/Qwen-Image-Edit_ComfyUI`, `Comfy-Org/Qwen-Image_ComfyUI`, `Comfy-Org/HunyuanVideo_1.5_repackaged`); they redirect to the names used here (checked 2026-12-13). The template note gives 19.09 GB / 8.74 GB / 242 MB / 810.2 MB for the four files; those are GiB / MiB figures of the same files.
- The fp8 file is the same size as the int8 file. It was run twice on the forest picture with Lightning on (22 s, then 18 s); the first picture has the same dotted texture as the int8 file's (see Known issues in the README). It was not run on any other picture.
- Comfy-Org also has `qwen_image_edit_2511_bf16.safetensors` (40.9 GB); not downloaded, not tested. There is no GGUF loader in core ComfyUI, so the GGUF conversions are not used.
