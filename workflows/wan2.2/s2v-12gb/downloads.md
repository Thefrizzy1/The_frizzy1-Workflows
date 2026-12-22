# Downloads - Wan 2.2 S2V · 12 GB v1.0.0

Verified from the workflow JSON. Every file was downloaded on 2026-12-18 and again on 2026-12-19; both times its SHA-256 and size matched the Hugging Face listing.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (Wan 2.2 S2V 14B, fp8 scaled) | `wan2.2_s2v_14B_fp8_scaled.safetensors` | `diffusion_models/` | 16.4 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/diffusion_models/wan2.2_s2v_14B_fp8_scaled.safetensors) | JSON |
| Speech encoder (wav2vec2 large) | `wav2vec2_large_english_fp16.safetensors` | `audio_encoders/` | 0.63 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/audio_encoders/wav2vec2_large_english_fp16.safetensors) | JSON |
| Text encoder | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | `text_encoders/` | 6.74 GB | [Comfy-Org/Wan-2.1](https://huggingface.co/Comfy-Org/Wan-2.1/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors) | JSON |
| VAE | `wan_2.1_vae.safetensors` | `vae/` | 0.25 GB | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/resolve/main/split_files/vae/wan_2.1_vae.safetensors) | JSON |

**What the workflow needs:** all four files, about 24.0 GB. The text encoder and the VAE are the usual Wan 2.1 / Wan 2.2 files; if you have them, the new download is about 17.0 GB.

- The Comfy-Org repos used to be called `Comfy-Org/Wan_2.2_ComfyUI_Repackaged` and `Comfy-Org/Wan_2.1_ComfyUI_repackaged`; the template's old links now redirect to `Comfy-Org/Wan-2.2` and `Comfy-Org/Wan-2.1`.
- The Comfy-Org listing (checked 2026-12-18) has the S2V model as `wan2.2_s2v_14B_bf16` (32.6 GB) and `wan2.2_s2v_14B_fp8_scaled` (16.4 GB). It has no int8 or GGUF copy; core ComfyUI has no GGUF loader. The bf16 file was not run here.
- **Not needed:** the template also loads the 4-step speed LoRA `wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors` (1.23 GB, `loras/`). This workflow leaves it out: in the lab's tests it kept the face almost still and turned moving hands into smeared blobs (see the README, Known issues).
