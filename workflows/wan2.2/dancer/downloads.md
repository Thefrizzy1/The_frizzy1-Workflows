# Downloads - Wan Dancer Music to Dance v1.0.0

Verified from the workflow JSON. Every file was downloaded on 2026-12-10 and its SHA-256 and size matched the Hugging Face listing.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Global model (stage 1, plans the dance), fp8 scaled | `wan2.2_dancer_14b_global_fp8_scaled.safetensors` | `diffusion_models/` | 18.34 GB | [Comfy-Org/Wan-Dancer](https://huggingface.co/Comfy-Org/Wan-Dancer/resolve/main/diffusion_models/wan2.2_dancer_14b_global_fp8_scaled.safetensors) | JSON |
| Local model (stage 2, draws the frames), fp8 scaled | `wan2.2_dancer_14b_local_fp8_scaled.safetensors` | `diffusion_models/` | 18.34 GB | [Comfy-Org/Wan-Dancer](https://huggingface.co/Comfy-Org/Wan-Dancer/resolve/main/diffusion_models/wan2.2_dancer_14b_local_fp8_scaled.safetensors) | JSON |
| Speed LoRA (lightx2v, 6 steps, CFG 1), on both models | `lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` | `loras/` | 0.74 GB | [Kijai/WanVideo_comfy](https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Lightx2v/lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors) | JSON |
| Text encoder | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | `text_encoders/` | 6.74 GB | [Comfy-Org/Wan-2.1](https://huggingface.co/Comfy-Org/Wan-2.1/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors) | JSON |
| CLIP Vision | `clip_vision_h.safetensors` | `clip_vision/` | 1.26 GB | [Comfy-Org/Wan-2.1](https://huggingface.co/Comfy-Org/Wan-2.1/resolve/main/split_files/clip_vision/clip_vision_h.safetensors) | JSON |
| VAE | `wan_2.1_vae.safetensors` | `vae/` | 0.25 GB | [Comfy-Org/Wan-2.1](https://huggingface.co/Comfy-Org/Wan-2.1/resolve/main/split_files/vae/wan_2.1_vae.safetensors) | JSON |

**What the workflow needs:** all six files, 45.68 GB. The text encoder, CLIP Vision and VAE are the usual Wan 2.1 files; if you have them, the new download is 37.42 GB.

- The Comfy-Org/Wan-Dancer listing (checked 2026-12-10) holds only the two fp8 scaled files. It has no int8 or GGUF copy; core ComfyUI has no GGUF loader. The authors' full-precision files (34.49 GB each, [Wan-AI/Wan-Dancer-14B](https://huggingface.co/Wan-AI/Wan-Dancer-14B)) were not run.
- The built-in template loads `umt5_xxl_fp16.safetensors` (11.37 GB) and Kijai's `Wan2_1_VAE_bf16.safetensors`. This workflow uses the fp8 text encoder and the Comfy-Org VAE above and did not run the template's files.
- The text encoder also comes as `umt5_xxl_int8_convrot.safetensors` (5.69 GB) in Comfy-Org/Wan-2.1; not run here.
- The speed LoRA is not in a Comfy-Org repo; the link is Kijai's, the same file the template links.
