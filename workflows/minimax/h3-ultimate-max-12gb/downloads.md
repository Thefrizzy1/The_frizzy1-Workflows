# Downloads - MiniMax H3 Ultimate Max · 12 GB

Every file name below was read from the workflow `.json`. Click a file name to download it, and put it in the folder shown (inside `ComfyUI/models/`).

**Three node packs** (all three are needed, ComfyUI won't run a workflow with a missing node). The first two are in the ComfyUI Manager, the third one isn't. Restart ComfyUI once when you have all three:
1. [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) **1.4.3 or newer**: the pi-H3 speeds (search "piFlow")
2. [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) **1.4.1 or newer**: Upscale Steppe 2x (search "Steppe", it is called Steppe Latent Upscaler)
3. [ComfyUI-WepeNerd](https://github.com/WepeNerd/ComfyUI-WepeNerd): the Ripple mode. **Not in the Manager:** open the link, **Code → Download ZIP**, right click the zip → **Extract all**, open the extracted folder and put the `ComfyUI-WepeNerd-main` folder that is **inside** it into `ComfyUI/custom_nodes/` (or `git clone` it there). With the outer folder ComfyUI says IMPORT FAILED

**Everything together: 21 files, 84.5 GB.**

### 1. Needed: six files, 42.8 GB
That runs it the way it opens.

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| FL2VA model: every mode | `diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| reads your prompt | `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| picture | `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| sound | `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |
| Upscale: Steppe 2x (the default) | `latent_upscale_models/` | [steppe_h3_video_259M_4step.safetensors](https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/steppe_h3_video_259M_4step.safetensors) | 0.5 GB |
| Speed: pi-H3 4 steps (the default, a LoRA too) | `loras/` | [pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |

### 2. LoRAs: get them all, eight files, 11.1 GB
Then every Speed and Ripple work. The workflow picks the right one by itself.

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| **MiniMax turbo on FL2VA** (best quality) | `loras/` | [minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors) | 2.1 GB |
| **MiniMax turbo on Ref2VA** (best quality) | `loras/` | [minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors) | 2.0 GB |
| pi-H3 2 steps | `loras/` | [pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| Pika Flex on FL2VA, and Ripple | `loras/` | [pika_h3_flex_fl2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors) | 2.0 GB |
| Pika Flex on Ref2VA | `loras/` | [pika_h3_flex_ref2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors) | 2.0 GB |
| Pika Flex Turbo on FL2VA | `loras/` | [pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors) | 0.3 GB |
| Pika Flex Turbo on Ref2VA | `loras/` | [pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors) | 0.3 GB |
| Ripple mode | `loras/` | [minimax_H3_Ripple-v1.safetensors](https://huggingface.co/WepeNerd/H3_Ripple/resolve/main/minimax_H3_Ripple-v1.safetensors) | 0.3 GB |

### 3. Optional: seven files, 30.6 GB
You don't need both models, but it's good to have. ComfyUI only asks for these when your settings use them.

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| second model, Ref2VA: Auto uses it for R2V, Multiframe, ControlNet | `diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| ControlNet mode | `model_patches/` | [minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) | 2.3 GB |
| ControlNet mode: finds the pose | `checkpoints/` | [sdpose_wholebody_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) | 1.9 GB |
| ControlNet mode: finds the person | `diffusion_models/` | [rt_detr_v4-x-hgnet_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/diffusion_models/rt_detr_v4-x-hgnet_fp16.safetensors) | 0.1 GB |
| Upscale: RelayVSR 2x | `diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) | 5.2 GB |
| Upscale: RelayVSR 2x | `vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) | 0.1 GB |
| Frame interpolation | `frame_interpolation/` | [rife_v4.25.safetensors](https://huggingface.co/Comfy-Org/frame_interpolation/resolve/main/frame_interpolation/rife_v4.25.safetensors) | under 0.1 GB |

### Less VRAM
Not in the total.

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| smaller FL2VA file, instead of the 21.0 GB one (type its name at **FL2VA model**) | `diffusion_models/` | [minimax_h3_fl2va_pruned_w6a8.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_w6a8.safetensors) | 16.0 GB |

**Put the models on an SSD.** These files are 15 to 21 GB each, and every run reads them. My times were measured with every model on an NVMe SSD.

_Tested on: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.4 and 0.49.1 · ComfyUI-piFlow 1.4.3 · ComfyUI-Steppe 1.4.1 · ComfyUI-WepeNerd 0.2.0._
