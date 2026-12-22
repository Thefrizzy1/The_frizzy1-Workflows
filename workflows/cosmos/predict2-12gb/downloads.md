# Downloads - Cosmos Predict2 2B · 12 GB v1.0.0

Verified from the two workflow JSON files. The files were downloaded on 2026-12-15 and their SHA-256 and size matched the Hugging Face listings of the three repos.

| Role | Filename | Folder | Size | Source | Used by | Verified? |
|---|---|---|---|---|---|---|
| Diffusion model, text to image (2B) | `cosmos_predict2_2B_t2i.safetensors` | `diffusion_models/` | 3.91 GB | [Comfy-Org/Cosmos-Predict2](https://huggingface.co/Comfy-Org/Cosmos-Predict2/resolve/main/cosmos_predict2_2B_t2i.safetensors) | text to image | JSON |
| Diffusion model, image to video (2B, 480p, 16 fps) | `cosmos_predict2_2B_video2world_480p_16fps.safetensors` | `diffusion_models/` | 3.91 GB | [Comfy-Org/Cosmos-Predict2](https://huggingface.co/Comfy-Org/Cosmos-Predict2/resolve/main/cosmos_predict2_2B_video2world_480p_16fps.safetensors) | image to video | JSON |
| Text encoder (T5-XXL 1.0, fp8 scaled) | `oldt5_xxl_fp8_e4m3fn_scaled.safetensors` | `text_encoders/` | 4.90 GB | [comfyanonymous/cosmos_1.0_text_encoder_and_VAE_ComfyUI](https://huggingface.co/comfyanonymous/cosmos_1.0_text_encoder_and_VAE_ComfyUI/resolve/main/text_encoders/oldt5_xxl_fp8_e4m3fn_scaled.safetensors) | both | JSON |
| VAE (Wan 2.1) | `wan_2.1_vae.safetensors` | `vae/` | 0.25 GB | [Comfy-Org/Wan-2.1](https://huggingface.co/Comfy-Org/Wan-2.1/resolve/main/split_files/vae/wan_2.1_vae.safetensors) | both | JSON |

**What each workflow needs:** its diffusion model plus the text encoder and the VAE, 9.06 GB. Both workflows together: 12.98 GB. None of the three repos is gated; no login is needed.

| File | Bytes | SHA-256 |
|---|---|---|
| `cosmos_predict2_2B_t2i.safetensors` | 3,912,894,213 | `76a8b3c6c45289b9c11f74e3067a597a3832a2977fef0d6ea46f2ff7f0895173` |
| `cosmos_predict2_2B_video2world_480p_16fps.safetensors` | 3,912,910,597 | `e300fc436e77a9786c9ccc638adc4ce80ac1570c2224630511285a7fe1c1d7a5` |
| `oldt5_xxl_fp8_e4m3fn_scaled.safetensors` | 4,897,785,136 | `1d0dd711ec9866173d4b39e86db3f45e1614a4e3f84919556f854f773352ea81` |
| `wan_2.1_vae.safetensors` | 253,815,318 | `2fc39d31359a4b0a64f55876d8ff7fa8d780956ae2cb13463b0223e15148976b` |

- The text encoder is T5-XXL **1.0**. The `t5xxl` files used for Flux and SD3 are T5-XXL 1.1 and are a different file.
- ComfyUI's example page links the old repo names `Comfy-Org/Cosmos_Predict2_repackaged` and `Comfy-Org/Wan_2.1_ComfyUI_repackaged`; both redirect (HTTP 307) to `Comfy-Org/Cosmos-Predict2` and `Comfy-Org/Wan-2.1`, the names linked here.

## In the same repo, not used, not tested
`Comfy-Org/Cosmos-Predict2` also holds (listing checked 2026-12-15): the 2B Video2World files for 480p 10 fps, 720p 10 fps and 720p 16 fps (3.91 GB each), and the 14B files (text to image and four Video2World files, 28.53 GB each). It holds no fp8, int8 or GGUF file; the files above are the only 2B precision there. `oldt5_xxl_fp16.safetensors` (9.73 GB) sits next to the fp8 text encoder.
