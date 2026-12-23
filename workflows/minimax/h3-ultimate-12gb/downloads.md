# Downloads - MiniMax H3 Ultimate · 12 GB

No node packs: this workflow only uses ComfyUI's own nodes.

**Start with the seven files marked "Always" (47.5 GB).** Get the others when you want that Speed, Mode or Model. All 17 together are 79.4 GB.

- Click a file name to download it. You don't need an account.
- **Put it directly in the folder in its row**, not in a folder inside it, and **don't rename it**. The workflow looks for that exact name.
- Files on another drive (`extra_model_paths.yaml`)? Same rule: directly in the folder you set there.
- Speed picks the right LoRA by itself. You only have to have the file.
- Done? Press **R** in ComfyUI, or restart it.
- Coming from v2.7.1? New: the **Ref2VA MiniMax turbo 8-step** LoRA. No longer used: the latent upscaler, the Regenerate-2K LoRA and the Ref2VA turbo 4-step LoRA.

| When you need it | Put it in | File (click = download) | Size |
|---|---|---|---|
| **Always**: the H3 model (FL2VA) | `ComfyUI/models/diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| **Always**: reads your prompt | `ComfyUI/models/text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| **Always**: makes the picture | `ComfyUI/models/vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| **Always**: makes the sound | `ComfyUI/models/vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |
| **Always**: Speed MiniMax turbo, on when you open it | `ComfyUI/models/loras/` | [minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors) | 2.1 GB |
| **Always**: Upscale RelayVSR 2x, on when you open it | `ComfyUI/models/diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) | 5.2 GB |
| **Always**: Upscale RelayVSR 2x, on when you open it | `ComfyUI/models/vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) | 0.1 GB |
| Speed **MiniMax turbo**, with the Ref2VA model | `ComfyUI/models/loras/` | [minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors) | 2.0 GB |
| Speed **Pika Flex**, with the FL2VA model | `ComfyUI/models/loras/` | [pika_h3_flex_fl2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors) | 2.0 GB |
| Speed **Pika Flex**, with the Ref2VA model | `ComfyUI/models/loras/` | [pika_h3_flex_ref2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors) | 2.0 GB |
| Speed **Pika Flex Turbo**, with the FL2VA model | `ComfyUI/models/loras/` | [pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors) | 0.3 GB |
| Speed **Pika Flex Turbo**, with the Ref2VA model | `ComfyUI/models/loras/` | [pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors) | 0.3 GB |
| Modes **R2V, Multiframe, ControlNet**: the second H3 model (Ref2VA) | `ComfyUI/models/diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| Mode **ControlNet** | `ComfyUI/models/model_patches/` | [minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) | 2.3 GB |
| Mode **ControlNet**: finds the pose | `ComfyUI/models/checkpoints/` | [sdpose_wholebody_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) | 1.9 GB |
| Mode **ControlNet**: finds the person | `ComfyUI/models/diffusion_models/` | [rt_detr_v4-x-hgnet_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/diffusion_models/rt_detr_v4-x-hgnet_fp16.safetensors) | 0.1 GB |
| **Frame interpolation** (48 fps) | `ComfyUI/models/frame_interpolation/` | [rife_v4.25.safetensors](https://huggingface.co/Comfy-Org/frame_interpolation/resolve/main/frame_interpolation/rife_v4.25.safetensors) | &lt;0.1 GB |
| Not in the total. **Less VRAM**: instead of the 21.0 GB FL2VA file. Pick it at **FL2VA model** on the node | `ComfyUI/models/diffusion_models/` | [minimax_h3_fl2va_pruned_w6a8.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_w6a8.safetensors) | 16.0 GB |

**License:** the free MiniMax H3 license doesn't cover the EU, the UK, South Korea and the USA. There you have to [ask MiniMax](https://platform.minimax.io/h3-license) first.

_Tested on: RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.47.4._
