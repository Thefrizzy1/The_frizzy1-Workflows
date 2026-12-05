# Downloads - pi-H3 1.5 DWD (2 or 4 steps) · 12 GB

Every file name below was read from the workflow `.json`.

Click a file name to download it. Put it in the folder shown (inside `ComfyUI/models/`).

**[Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3)**

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| all | `diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| all | `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| all | `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| all | `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |

**[Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3)**

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| all (Steps 2, pi-H3 1.5) | `loras/` | [pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| optional (Steps 4, pi-H3 1.5) | `loras/` | [pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |

**[Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR)** (Upscale with RelayVSR 2x; ComfyUI checks these loaders even with the switch off, so download them or point the loaders at any file you have in that folder)

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| Upscale | `diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) | 5.2 GB |
| Upscale | `vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) | 0.13 GB |

Total 47.6 GB without the optional 4-step file. Already have [pi-H3](../pi-h3-12gb) or MiniMax H3 Ultimate v2.6.0? Then you only need the 1.5 adapter (2.2 GB). The pi-H3 1.0 adapters (`pi_h3_2step_dwd_adapter_...` without `1_5`) are for my pi-H3 workflow, not this one. Custom nodes: [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow).

_Tested on: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.0 (v1.0.0)._
