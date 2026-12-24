# Downloads - MiniMax H3 Ultimate Max · 12 GB

## 1. Three node packs
You need all three, also for modes you don't use. They don't need any extra Python packages.

| Node pack | How to install |
|---|---|
| [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) **1.4.4 or newer** | ComfyUI Manager: search **piFlow**, Install |
| [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) **1.4.1 or newer** | ComfyUI Manager: search **Steppe**, Install (it is called Steppe Latent Upscaler) |
| [ComfyUI-WepeNerd](https://github.com/WepeNerd/ComfyUI-WepeNerd) 0.2.0 or newer | **Not in the Manager.** Open the link, **Code → Download ZIP**. Right click the zip → **Extract all**. Open the extracted folder: the folder `ComfyUI-WepeNerd-main` **inside** it goes into `ComfyUI/custom_nodes/` |

Restart ComfyUI once when you have all three. IMPORT FAILED behind WepeNerd? Then you moved the outer folder of the zip.

## 2. The model files
**Start with the six files marked "Always" (42.8 GB).** Get the others when you want that Speed, Mode or Upscale. All 21 together are 84.5 GB.

- Click a file name to download it. You don't need an account.
- **Put it directly in the folder in its row**, not in a folder inside it, and **don't rename it**. The workflow looks for that exact name.
- Files on another drive (`extra_model_paths.yaml`)? Same rule: directly in the folder you set there.
- Speed picks the right LoRA by itself. You only have to have the file.
- Done? Press **R** in ComfyUI, or restart it.

| When you need it | Put it in | File (click = download) | Size |
|---|---|---|---|
| **Always**: the H3 model (FL2VA) | `ComfyUI/models/diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| **Always**: reads your prompt | `ComfyUI/models/text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| **Always**: makes the picture | `ComfyUI/models/vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| **Always**: makes the sound | `ComfyUI/models/vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |
| **Always**: Upscale Steppe 2x, on when you open it | `ComfyUI/models/latent_upscale_models/` | [steppe_h3_video_259M_4step.safetensors](https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/steppe_h3_video_259M_4step.safetensors) | 0.5 GB |
| **Always**: Speed pi-H3 4 steps, on when you open it | `ComfyUI/models/loras/` | [pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| Speed **MiniMax turbo**, with the FL2VA model | `ComfyUI/models/loras/` | [minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors) | 2.1 GB |
| Speed **MiniMax turbo**, with the Ref2VA model | `ComfyUI/models/loras/` | [minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors) | 2.0 GB |
| Speed **pi-H3 2 steps** | `ComfyUI/models/loras/` | [pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors](https://huggingface.co/Lakonik/pi-H3/resolve/main/pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors) | 2.2 GB |
| Speed **Pika Flex**, with the FL2VA model. Also for **Ripple** | `ComfyUI/models/loras/` | [pika_h3_flex_fl2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors) | 2.0 GB |
| Speed **Pika Flex**, with the Ref2VA model. Also for Ripple if you set Model to Ref2VA | `ComfyUI/models/loras/` | [pika_h3_flex_ref2va_v1_bf16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors) | 2.0 GB |
| Speed **Pika Flex Turbo**, with the FL2VA model | `ComfyUI/models/loras/` | [pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors) | 0.3 GB |
| Speed **Pika Flex Turbo**, with the Ref2VA model | `ComfyUI/models/loras/` | [pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors) | 0.3 GB |
| Mode **Ripple** | `ComfyUI/models/loras/` | [minimax_H3_Ripple-v1.safetensors](https://huggingface.co/WepeNerd/H3_Ripple/resolve/main/minimax_H3_Ripple-v1.safetensors) | 0.3 GB |
| Modes **R2V, Multiframe, ControlNet**: the second H3 model (Ref2VA) | `ComfyUI/models/diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| Mode **ControlNet** | `ComfyUI/models/model_patches/` | [minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) | 2.3 GB |
| Mode **ControlNet**: finds the pose | `ComfyUI/models/checkpoints/` | [sdpose_wholebody_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) | 1.9 GB |
| Mode **ControlNet**: finds the person | `ComfyUI/models/diffusion_models/` | [rt_detr_v4-x-hgnet_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/diffusion_models/rt_detr_v4-x-hgnet_fp16.safetensors) | 0.1 GB |
| Upscale **RelayVSR 2x** | `ComfyUI/models/diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) | 5.2 GB |
| Upscale **RelayVSR 2x** | `ComfyUI/models/vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) | 0.1 GB |
| **Frame interpolation** (48 fps) | `ComfyUI/models/frame_interpolation/` | [rife_v4.25.safetensors](https://huggingface.co/Comfy-Org/frame_interpolation/resolve/main/frame_interpolation/rife_v4.25.safetensors) | &lt;0.1 GB |
| Not in the total. **Less VRAM**: instead of the 21.0 GB FL2VA file. Pick it at **FL2VA model** on the node | `ComfyUI/models/diffusion_models/` | [minimax_h3_fl2va_pruned_w6a8.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_w6a8.safetensors) | 16.0 GB |

**Put the models on an SSD.** These files are 15 to 21 GB each, and every run reads them. My times were measured with every model on an NVMe SSD.

**License:** the free MiniMax H3 license doesn't cover the EU, the UK, South Korea and the USA. There you have to [ask MiniMax](https://platform.minimax.io/h3-license) first.

_Tested on: a 24 GB server card, ComfyUI 0.49.3, ComfyUI-piFlow 1.4.4, ComfyUI-Steppe 2.0.0, ComfyUI-WepeNerd 0.2.0 (23 Dec 2026). On the RTX 3060 12 GB (24 Dec 2026): as it opens 221.3 s, 185.0 s with another seed._
