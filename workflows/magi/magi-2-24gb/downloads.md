# Downloads - MAGI-2 · 24 GB

The three file names in the first table were read from the workflow `.json` files. The node pack finds the rest by folder name.

Click a file name to download it. Put it in the folder shown (inside `ComfyUI/models/`).

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| prompt | `text_encoders/` | [qwen3.5_27b_w4a8_int.safetensors](https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/resolve/main/qwen3.5_27b_w4a8_int.safetensors) | 18.3 GB |
| start picture, references | `vae/` | [Wan2.2_VAE.pth](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/resolve/main/Wan2.2_VAE.pth) | 2.8 GB |
| 6 steps | `loras/` | [magi2_dmd2_v3_4-6step_WIP_g0042.safetensors](https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/resolve/main/loras/magi2_dmd2_v3_4-6step_WIP_g0042.safetensors) | 0.11 GB |

And these folders. Keep the folder names exactly like this:

| For | Folder | What | Size |
|---|---|---|---|
| the model | `diffusion_models/qtip_2bit_sharded/` | 38 shards + `model.safetensors.index.json` from [Alissonerdx/MAGI-2-ComfyUI](https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/tree/main/qtip_2bit_sharded) | 137.3 GB |
| sound | `diffusion_models/` | [audio_latent_stats.safetensors](https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/resolve/main/audio_latent_stats.safetensors) | 672 bytes |
| prompt | `text_encoders/Qwen3.5-27B/` | the tokenizer and config `.json`, `.txt` and `.jinja` files of [Qwen/Qwen3.5-27B](https://huggingface.co/Qwen/Qwen3.5-27B/tree/main), no weights | 0.02 GB |
| video decoder | `vae/turbo_vae/` | `config.json` + `model.safetensors` of [sand-ai/MAGI-2-TurboVAED](https://huggingface.co/sand-ai/MAGI-2-TurboVAED/tree/main) | 0.43 GB |
| sound decoder | `vae/ear_vae/pretrained_weight/` | [ear_vae_44k.pyt](https://huggingface.co/earlab/EAR_VAE/resolve/main/pretrained_weight/ear_vae_44k.pyt) of [earlab/EAR_VAE](https://huggingface.co/earlab/EAR_VAE) | 0.59 GB |

All together: 159.5 GB. Keep it on an NVMe SSD: the model is read from it at every step.

The setup tool gets all of it, from the root of this repo:

```bash
python scripts/frizzy.py get magi/magi-2-24gb --optional
```

Or with the Hugging Face tool:

```bash
hf download Alissonerdx/MAGI-2-ComfyUI --include "qtip_2bit_sharded/*" --local-dir ComfyUI/models/diffusion_models
```

Custom nodes: [MAGI-2-ComfyUI](https://github.com/alisson-anjos/MAGI-2-ComfyUI).
