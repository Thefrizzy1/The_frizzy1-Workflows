# Downloads - pi-H3 (2 or 4 steps) · 12 GB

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
| all (Steps 2) | `loras/` | [pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| optional (Steps 4) | `loras/` | [pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |

**[Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR)** (Upscale with RelayVSR 2x; ComfyUI checks these loaders even with the switch off, so download them or point the loaders at any file you have in that folder)

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| Upscale | `diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) | 5.2 GB |
| Upscale | `vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) | 0.13 GB |

Total 47.6 GB without the optional 4-step file. **Running v1.1.0 already? You only need the new 2.2 GB adapter** (`pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors`, plus the 4-step 1.5 file for Steps 4); the same goes for MiniMax H3 Ultimate v2.6.0. v1.2.0 uses the pi-H3 1.5 adapters; the 1.0 files (`pi_h3_2step_dwd_adapter_...` without `1_5`) are for v1.1.0 in `source/`. Custom nodes: [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow).

_Tested on: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.0 (v1.2.0)._

## Beta v2.0.0-beta: the extra files

`The_frizzy1_pi-h3-12gb_v2.0.0-beta.json` also loads these (only the ones your Mode, Speed, Upscale or Frame interpolation uses; ComfyUI still checks every loader, so point a red one at any file you have in that folder). Everything above is needed too, and the pi-H3 4-step adapter is its default Speed.

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| R2V, Multiframe, ControlNet | `diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| Speed MiniMax turbo | `loras/` | [minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors) | 2.1 GB |
| Speed MiniMax turbo | `loras/` | [minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors) | 2.0 GB |
| Speed Pika Flex | `loras/` | [pika_h3_flex_fl2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors) | 2.0 GB |
| Speed Pika Flex | `loras/` | [pika_h3_flex_ref2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors) | 2.0 GB |
| Speed Pika Flex Turbo | `loras/` | [pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors) | 0.31 GB |
| Speed Pika Flex Turbo | `loras/` | [pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors) | 0.31 GB |
| ControlNet mode | `model_patches/` | [minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) | 2.3 GB |
| ControlNet mode | `checkpoints/` | [sdpose_wholebody_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) | 1.9 GB |
| ControlNet mode | `diffusion_models/` | [rt_detr_v4-x-hgnet_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/diffusion_models/rt_detr_v4-x-hgnet_fp16.safetensors) | 0.1 GB |
| Upscale: Full HD | `latent_upscale_models/` | [minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors](https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K/resolve/main/latent_upsampler/minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors) | 0.7 GB |
| Upscale: Full HD | `loras/` | [minimax_h3_open_regenerate_2k_r128_comfyui_bf16_swiglu_fixed.safetensors](https://huggingface.co/DrakenZA/Open-H3-Regenerate-2K-ComfyUI/resolve/main/minimax_h3_open_regenerate_2k_r128_comfyui_bf16_swiglu_fixed.safetensors) | 2.0 GB |
| Frame interpolation | `frame_interpolation/` | [rife_v4.25.safetensors](https://huggingface.co/Comfy-Org/frame_interpolation/resolve/main/frame_interpolation/rife_v4.25.safetensors) | 0.02 GB |
