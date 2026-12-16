# Downloads - Qwen-Image 2512 · 12 GB v1.0.0

Verified from the workflow JSON file. The four files were downloaded on 2026-12-16 and their SHA-256 and size matched the Hugging Face listings.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (Qwen-Image 2512, fp8) | `qwen_image_2512_fp8_e4m3fn.safetensors` | `diffusion_models/` | 20.43 GB | [Comfy-Org/Qwen-Image](https://huggingface.co/Comfy-Org/Qwen-Image/resolve/main/split_files/diffusion_models/qwen_image_2512_fp8_e4m3fn.safetensors) | JSON |
| Text encoder (Qwen 2.5 VL 7B, fp8 scaled) | `qwen_2.5_vl_7b_fp8_scaled.safetensors` | `text_encoders/` | 9.38 GB | [Comfy-Org/Qwen-Image](https://huggingface.co/Comfy-Org/Qwen-Image/resolve/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors) | JSON |
| VAE | `qwen_image_vae.safetensors` | `vae/` | 0.25 GB | [Comfy-Org/Qwen-Image](https://huggingface.co/Comfy-Org/Qwen-Image/resolve/main/split_files/vae/qwen_image_vae.safetensors) | JSON |
| Turbo LoRA (Lightning, 4 steps, bf16) | `Qwen-Image-2512-Lightning-4steps-V1.0-bf16.safetensors` | `loras/` | 0.85 GB | [lightx2v/Qwen-Image-2512-Lightning](https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning/resolve/main/Qwen-Image-2512-Lightning-4steps-V1.0-bf16.safetensors) | JSON |

**What the workflow needs:** all four files, 30.92 GB together, also when Turbo is off (ComfyUI checks the LoRA file behind the switch). None of the repos is gated; no login is needed.

| File | Bytes | SHA-256 |
|---|---|---|
| `qwen_image_2512_fp8_e4m3fn.safetensors` | 20,430,679,144 | `5dc80554d5d83390046a2f4a94ece06afb7700bf7b0aaf8bde9769793875876b` |
| `qwen_2.5_vl_7b_fp8_scaled.safetensors` | 9,384,670,680 | `cb5636d852a0ea6a9075ab1bef496c0db7aef13c02350571e388aea959c5c0b4` |
| `qwen_image_vae.safetensors` | 253,806,246 | `a70580f0213e67967ee9c95f05bb400e8fb08307e017a924bf3441223e023d1f` |
| `Qwen-Image-2512-Lightning-4steps-V1.0-bf16.safetensors` | 849,608,296 | `de0d236e54ecf2c43b32447d13478c6eae0d361b1fed48c69675b084fa240d87` |

The model, text encoder and VAE are the files the built-in template `image_qwen_Image_2512` loads. Its links point at `Comfy-Org/Qwen-Image_ComfyUI`, which now redirects to `Comfy-Org/Qwen-Image`. The text encoder and the VAE are the same files Qwen-Image and Qwen-Image-Edit use. The template loads the fp32 LoRA (1.70 GB); this workflow loads the bf16 one from the same repo. The fp32 file was not run, so the two were not compared.

Not used, not tested (repo listings checked 2026-12-16):
- `qwen_image_2512_bf16.safetensors` (40.86 GB, Comfy-Org/Qwen-Image). That repo has no int8 or GGUF file of 2512; fp8 is its smallest.
- `Qwen-Image-2512-Lightning-8steps-V1.0-bf16.safetensors` (0.85 GB) and the merged files in lightx2v/Qwen-Image-2512-Lightning, among them `qwen_image_2512_int8_4steps_v1.0.safetensors` (20.49 GB).
- `Wuli-Qwen-Image-2512-Turbo-LoRA-2steps-V1.0-bf16.safetensors` (2.36 GB), the 2-step LoRA of the template `image_qwen_image_2512_with_2steps_lora`.
- GGUF files need a custom node pack, so they are not used.
