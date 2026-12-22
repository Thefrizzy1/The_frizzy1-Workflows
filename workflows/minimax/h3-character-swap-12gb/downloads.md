# Downloads - MiniMax H3 Character Swap · 12 GB

Every file name below was read from the workflow `.json`.


Click a file name to download it. Put it in the folder shown (inside `ComfyUI/models/`).

**[Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3)**

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| all | `diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| Turbo (8 steps, from [lightx2v/Minimax-h3-Turbo](https://huggingface.co/lightx2v/Minimax-h3-Turbo)) | `loras/` | [minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors) | 2.0 GB |
| all | `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| all | `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| all | `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |

**[akatz-ai/MiniMax-H3-Character-Swap-LoRA](https://huggingface.co/akatz-ai/MiniMax-H3-Character-Swap-LoRA)**

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| the swap | `loras/` | [h3_character_swap_v1.5.safetensors](https://huggingface.co/akatz-ai/MiniMax-H3-Character-Swap-LoRA/resolve/main/h3_character_swap_v1.5.safetensors) | 0.16 GB |

**[TensorForger/Steppe-H3-Video](https://huggingface.co/TensorForger/Steppe-H3-Video)**

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| Upscale 2x | `latent_upscale_models/` | [steppe_h3_video_259M_4step.safetensors](https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/steppe_h3_video_259M_4step.safetensors) | 0.5 GB |

**One node pack:** [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) **1.4.1 or newer** (ComfyUI Manager: search "Steppe", it is called Steppe Latent Upscaler). Restart ComfyUI after installing it. The workflow needs it even with the upscale off.

_Tested on: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.49.1 · ComfyUI-Steppe 1.4.1._

v1.2.0 (in `source/`) runs without the node pack. It used the 4-step LoRA `minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors`.

License: MiniMax H3 Community License (the model and the LoRA) - read it before commercial use. Swap in characters, not real people's faces.
