# Downloads - Ideogram 4 · 12 GB v1.0.0

Verified from the workflow JSON file. All files were downloaded on 2026-12-08; SHA-256 and size matched the Hugging Face listing of [Comfy-Org/Ideogram-4](https://huggingface.co/Comfy-Org/Ideogram-4), and each link below answered with that SHA-256 as its x-linked-etag.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Diffusion model (Ideogram 4, int8) | `ideogram4_int8_convrot.safetensors` | `diffusion_models/` | 9.58 GB | [Comfy-Org/Ideogram-4](https://huggingface.co/Comfy-Org/Ideogram-4/resolve/main/diffusion_models/ideogram4_int8_convrot.safetensors) | JSON + SHA-256 |
| Unconditional model (guidance pass, int8) | `ideogram4_unconditional_int8_convrot.safetensors` | `diffusion_models/` | 9.58 GB | [Comfy-Org/Ideogram-4](https://huggingface.co/Comfy-Org/Ideogram-4/resolve/main/diffusion_models/ideogram4_unconditional_int8_convrot.safetensors) | JSON + SHA-256 |
| Text encoder and prompt rewriter (Qwen3-VL 8B, fp8) | `qwen3vl_8b_fp8_scaled.safetensors` | `text_encoders/` | 10.59 GB | [Comfy-Org/Ideogram-4](https://huggingface.co/Comfy-Org/Ideogram-4/resolve/main/text_encoders/qwen3vl_8b_fp8_scaled.safetensors) | JSON + SHA-256 |
| VAE (FLUX.2) | `flux2-vae.safetensors` | `vae/` | 0.34 GB | [Comfy-Org/Ideogram-4](https://huggingface.co/Comfy-Org/Ideogram-4/resolve/main/vae/flux2-vae.safetensors) | JSON + SHA-256 |

**What the workflow needs:** these four files, 30.09 GB together. The repo is not gated; no login is needed. If you already run FLUX.2, you have the VAE.

| File | Bytes | SHA-256 |
|---|---|---|
| `ideogram4_int8_convrot.safetensors` | 9,583,465,712 | `a9164002943463b4c7b2abd88c82a488c088acc35762651e4d8604d6ce4a163d` |
| `ideogram4_unconditional_int8_convrot.safetensors` | 9,583,465,712 | `cd03ed94f244c9cb705e7d30ca0f40b5f5b004bb20674117adff88d16416c23d` |
| `qwen3vl_8b_fp8_scaled.safetensors` | 10,588,637,512 | `4ba424cf62e51392e4d1a39933e803706f4e823c1065f36aaf149c6453f66bcd` |
| `flux2-vae.safetensors` | 336,211,292 | `868fe7b343cc8f3a19dbcfcafbc3d5f888802be3f89bd81b65b3621a066ce8f3` |

**Optional, not loaded by the workflow:** a smaller text encoder to pick in the text encoder loader of group 2. Run once: same time (48 s), a different but equally usable caption and picture.

| Role | Filename | Folder | Size | Source | Verified? |
|---|---|---|---|---|---|
| Text encoder (Qwen3-VL 8B, nvfp4) | `qwen3vl_8b_nvfp4.safetensors` | `text_encoders/` | 6.31 GB | [Comfy-Org/Ideogram-4](https://huggingface.co/Comfy-Org/Ideogram-4/resolve/main/text_encoders/qwen3vl_8b_nvfp4.safetensors) | SHA-256 `e462e9e0c3b9313ae17f82040d7c77beb92d7aef3e40692d7803228dab7c3b98`, 6,305,221,764 bytes |

Other files in the same repo, not used and not tested here: `ideogram4_fp8_scaled` and `ideogram4_unconditional_fp8_scaled` (9.28 GB each), `ideogram4_nvfp4_mixed` and `ideogram4_unconditional_nvfp4_mixed` (5.49 GB each).

The built-in template links the text encoder from `Comfy-Org/Qwen3-VL` (same SHA-256) and the VAE from `Comfy-Org/flux2-dev`, which now redirects to `Comfy-Org/Flux-2-Dev`; the links above take all four from one repo.

Licence: [Ideogram Non-Commercial Model Agreement](https://github.com/ideogram-oss/ideogram4/blob/main/model_licenses/LICENSE-IDEOGRAM-4-NON-COMMERCIAL). The authors' own page `ideogram-ai/ideogram-4-fp8` is gated (401 without a login).
