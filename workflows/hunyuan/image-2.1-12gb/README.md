# The_frizzy1 — HunyuanImage 2.1 · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> HunyuanImage 2.1 text to image at 2K (2048x2048) with the distilled fp8 model: 8 steps, readable text in the picture. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | HunyuanImage 2.1 (17B, Tencent Hunyuan) |
| **Tasks** | Text → Image |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · HunyuanImage 2.1: [Tencent Hunyuan Community License](https://huggingface.co/tencent/HunyuanImage-2.1/blob/main/LICENSE), which **does not apply in the EU, the UK or South Korea** and needs a separate licence above 100 million monthly users |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="41%" alt="HunyuanImage 2.1 distilled, 2048x2048, 8 steps, CFG 1">
  <img src="samples/sample-2.webp" width="55%" alt="HunyuanImage 2.1 distilled, 2720x1536, 8 steps, CFG 1">
</p>

<sub>Left: the default settings (2048x2048, 8 steps, CFG 1, seed 5122026), 26 s including the model load. Right: a lake prompt with a signpost that should read "LAKE TRAIL 2 KM", Shape set to 16:9 (2720x1536), same seed, 25 s.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI 0.45.3"></p>

## Overview
ComfyUI 0.45.3 has no built-in template for HunyuanImage 2.1, so this is built from the [official ComfyUI example](https://comfyanonymous.github.io/ComfyUI_examples/hunyuan_image/) and restructured: five numbered groups, every input you change in group 1, and two notes (How to use, Downloads + requirements). It loads the Comfy-Org fp8 files instead of the example's full-precision ones and uses the distilled model with the settings the example's note gives for it (8 steps, CFG 1), so a 2K picture takes about 26 s on the test card instead of 113 s with the base model.

Differences from the example: distilled fp8 model instead of base bf16, fp8 text encoder, 8 steps / CFG 1 instead of 20 / 3.5, empty "things to avoid" (it has no effect at CFG 1), a Size input instead of a fixed 2048x2048, a fixed seed (5122026) instead of a random one, pictures saved to `output/HunyuanImage/`, and no refiner (see Known issues).

## Capabilities
- Text to image at 4 megapixels: 2048x2048 (1:1), 2720x1536 (16:9) and 1536x2720 (9:16) were run.
- Text in the picture: "OPEN LATE" was right on 4 of 4 seeds; the longer "LAKE TRAIL 2 KM" on 2 of 3 (one seed dropped the "2").
- HunyuanImage 2.1 distilled at 8 steps · CFG 1 · euler / simple.
- The base (not distilled) fp8 model works in the same graph: pick it in the model loader, 20 steps, CFG 3.5. One run: 113 s.
- Colour-coded groups: your inputs (green) · models (blue) · prompt (purple) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, 64 GB RAM, ComfyUI 0.45.3. `nvidia-smi` was broken on this machine that night (driver/library mismatch), so VRAM is the whole-GPU figure from ComfyUI's `/system_stats` (card total minus free), read once per second, in GiB (MiB / 1024). It counts every program on the card; about 1.1 GiB was already in use before the first job of each budget instance.

| Setting | Peak VRAM, whole GPU | Peak RAM, ComfyUI process | Time |
|---|---|---|---|
| No limit (the lab ComfyUI, started without VRAM flags), 6 runs | 22.5 to 23.1 GiB (the card filled) | 3.4 GiB | 25 to 26 s |
| Second ComfyUI in a 12 GiB budget (`--reserve-vram 11.42`), 2 runs | 13.2 GiB | 8.0 GiB | 26 to 28 s |
| Second ComfyUI in a 10 GiB budget (`--reserve-vram 13.42`), 2 runs | 11.2 GiB | 9.9 GiB | 26 to 28 s |
| Second ComfyUI in an 8 GiB budget (`--reserve-vram 15.42`), 2 runs | 9.1 to 9.2 GiB | 12.2 GiB | 26 to 30 s |

- The budget runs used the two sample prompts and gave **pixel-identical pictures** to the unlimited runs (maximum pixel difference 0). The first run of each budget instance includes the model load.
- **Not verified on 12 GB.** A VRAM budget on a 24 GB card is not a 12 GB card; ComfyUI fills whatever budget it gets.
- The model file is 17.45 GB and the text encoder 9.38 GB, so a 12 GB card keeps part of them in system RAM: the smaller the budget, the more RAM the ComfyUI process used. 64 GB RAM was available here; less RAM was not tested.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← hunyuanimage2.1_distilled_fp8_e4m3fn.safetensors
├── text_encoders/      ← qwen_2.5_vl_7b_fp8_scaled.safetensors
│                         byt5_small_glyphxl_fp16.safetensors
└── vae/                ← hunyuan_image_2.1_vae_fp16.safetensors
```

## Required custom nodes
None. Run on ComfyUI **0.45.3** only; older versions were not tested.

Core nodes used: UNETLoader, DualCLIPLoader, VAELoader, CLIPTextEncode, ResolutionSelector, EmptyHunyuanImageLatent, KSampler, VAEDecode, SaveImage, PrimitiveInt, PrimitiveFloat, PrimitiveStringMultiline, and MarkdownNote (the frontend's note node, not in `/object_info`). The module of each of the 12 backend nodes in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras`, and none is marked deprecated.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the tested version).
2. Download the four files ([downloads.md](downloads.md), or the Downloads note inside the workflow) into the folders shown above. 28.09 GB in total.
3. Load `The_frizzy1_hunyuan-image-2.1-12gb_v1.0.0.json`, write your prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Size | 1:1, megapixels 4 (2048x2048) | the authors say the model only supports 2K. One run at 1 megapixel (1024x1024) finished in 11 s but looked coarser |
| multiple (on the Size node) | 32 | the VAE works in 32-pixel steps; gives 2720x1536 for 16:9. The authors list 2560x1536 for 16:9; three pictures at 2720x1536 looked normal |
| Steps / CFG | 8 / 1 | the ComfyUI example's values for the distilled model |
| Sampler | euler / simple | from the ComfyUI example; other samplers were not tested |
| Things to avoid | empty | ignored at CFG 1 |
| Base model instead | 20 steps / CFG 3.5 | the example's values for `hunyuanimage2.1_fp8_e4m3fn.safetensors`; 113 s, one run |

The authors' own code uses shift 4 and guidance 3.25 for the distilled model. Both were tried on the default prompt (shift 4, guidance 3.25, and the two together, one seed): all three pictures were as clean as the default with the text right, so the graph keeps ComfyUI's defaults and has no extra nodes for them.

## Inputs / Outputs
- **Inputs:** a text prompt (and "things to avoid", only used above CFG 1). No picture, video or audio input.
- **Outputs:** a PNG in `output/HunyuanImage/`.

## Performance
On the machine above, from sending the job to the finished file. All runs through the API.

| Settings | Time | Runs |
|---|---|---|
| 2048x2048, distilled, 8 steps (model files already in the RAM cache) | 25 to 26 s | 3 |
| 2720x1536 or 1536x2720, distilled, 8 steps | 25 s | 3 |
| Both sample prompts in a 12, 10 or 8 GiB budget, fresh instance | 26 to 30 s | 6 |
| 2048x2048, base model, 20 steps, CFG 3.5 | 113 s | 1 |

A first run with the files read from disk (not yet in the RAM cache) was not timed. RTX 3060 12 GB: Not verified.

## Known issues
- **No refiner, on purpose.** The ComfyUI example has a bypassed refiner (second model + its own VAE, 4 more steps; 80 s per picture instead of 25 to 26 s). It was run on 7 pictures: the fox and the lake at the example's settings, then the lake with noise augmentation 0 and 0.25, with 8 steps, at the authors' 2560x1536 size, and with the full-precision `hunyuanimage2.1_refiner_bf16.safetensors`. Every refined picture had a fine woven pattern over rock faces (faint on the fox's fur) when viewed at 100%. An encode/decode through the refiner VAE alone was clean, so the pattern comes from the refiner model as ComfyUI 0.45.3 runs it. Reddit threads from September 2025 also report trouble with the refiner in ComfyUI; nobody there describes this pattern.
- **Fine detail looks painted at 100%.** Fur and distant rock are a little over-sharpened in the distilled model's pictures; the base model (113 s) gave softer, more natural fur in one comparison.
- **Text is seed-dependent.** One of three lake pictures wrote "LAKE TRAIL KM" without the "2". Try another seed.
- **App mode was opened, not run:** in a headless browser on ComfyUI 0.45.3 (frontend 1.57.6) App mode listed the seven inputs with their labels, and the prompt the browser builds from the file is the same as the one sent through the API. Run was not clicked there.
- **CFG box:** the PrimitiveFloat box shows one decimal (1.0).
- Not tested: the bf16 model files, the full-precision text encoder, the authors' prompt-rewrite model (PromptEnhancer), Chinese prompts, batch sizes above 1, LoRAs.
- Both sample prompts are my own: the lab's standard `prompts.json` was not in the inputs folder.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Hunyuan Video 1.5 I2V · 12 GB](../video-1.5-i2v-12gb) (uses the same two text encoder file names) · [HiDream-O1-Image · 12 GB](../../hidream/hidream-o1-12gb) · [Qwen Image 2.1 · 12 GB](../../qwen/image-2.1-12gb)
