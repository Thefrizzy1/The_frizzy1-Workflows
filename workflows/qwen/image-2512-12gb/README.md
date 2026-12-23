# The_frizzy1 — Qwen-Image 2512 · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Qwen-Image 2512 text to image with a Turbo switch: 4 steps with the Lightning LoRA, or the full 50 steps with a negative prompt. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Qwen-Image (Qwen-Image 2512 by Alibaba's Qwen team, 20B, the December 2025 update of Qwen-Image) |
| **Tasks** | Text → Image |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Qwen-Image 2512: [Apache-2.0](https://huggingface.co/Qwen/Qwen-Image-2512) · Lightning LoRA: [Apache-2.0](https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="34%" alt="Qwen-Image 2512, Turbo, 1328x1328, 4 steps">
  <img src="samples/sample-2.webp" width="61%" alt="Qwen-Image 2512, Turbo, 1776x992, 4 steps">
</p>

<sub>Left: the default settings and prompt (Turbo on, 1328x1328, 4 steps, CFG 1, seed 16122026), 16 s. Right: a fox prompt with Shape set to 16:9 (1776x992), Turbo on, seed 31415, 16 s.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI 0.45.3"></p>

## Overview
Built from ComfyUI's built-in template `image_qwen_Image_2512` and restructured: six numbered groups, every input you change in group 1, and two notes (How to use, Downloads + requirements). The model files and the sampling settings are the template's: Qwen-Image 2512 fp8, the Qwen 2.5 VL 7B fp8 text encoder, the Qwen-Image VAE, euler / simple, flow shift 3.1, and either 50 steps / CFG 4 or 4 steps / CFG 1 with the lightx2v Lightning LoRA. What differs from the template: Turbo is on by default (50 steps took 6 minutes on the 24 GB test card, Turbo 16 s); the LoRA is the bf16 file (0.85 GB) instead of fp32 (1.70 GB); the fixed 1328x1328 size is a Size input; Steps, CFG, Seed, Negative prompt and Pictures per run are group 1 inputs; the template's Chinese negative prompt is replaced by an English translation; the default prompt is new; the subgraph is flattened.

## Capabilities
- Text to image at 1328x1328 by default; the Size input picks the shape. 1:1 (1328x1328), 16:9 (1776x992) and 2:3 (1088x1632) were run.
- Turbo on: 4 steps, CFG 1, no negative prompt. Turbo off: your Steps and CFG (50 / 4 by default) and a working negative prompt.
- Text in the picture: short English lines in quotes came out right in most pictures (see Known issues).
- Colour-coded groups: your inputs (green) · models (blue) · prompt (purple) · Turbo switch (grey-blue) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, ComfyUI 0.45.3. It is not a 12 GB card. Peak VRAM is the whole card (every program), `vram_total - vram_free` from ComfyUI's `/system_stats` once per second, in GiB (MiB / 1024). RAM is the resident memory of the ComfyUI process.

| Run | Whole-GPU peak | ComfyUI RAM | Time |
|---|---|---|---|
| Lab ComfyUI, no VRAM limit, Turbo and Turbo off (18 runs) | 20.3 to 23.1 GiB | 3.0 to 3.1 GiB | see Performance |
| Second ComfyUI, 12 GiB budget (`--reserve-vram 11.42`), both samples, Turbo | 13.2 GiB | 10.7 to 10.9 GiB | 20 s, 17 s |
| Second ComfyUI, 10 GiB budget (`--reserve-vram 13.42`), both samples, Turbo | 11.2 GiB | 12.7 to 13.0 GiB | 22 s, 18 s |
| Second ComfyUI, 10 GiB budget, Turbo off, 20 steps, 1328x1328 | 11.1 GiB | 12.6 GiB | 147 s |

- ComfyUI fills the room it is given, so the unlimited numbers say nothing about what a 12 GB card needs.
- The budget runs went 1.2 GiB over their budget for the whole card; 1.1 GiB was already in use by other programs before each first run.
- The smaller the VRAM budget, the more RAM the ComfyUI process used (3 GiB without a limit, 13 GiB in the 10 GiB budget): the 20 GB model is streamed from RAM.
- The first run of each budget instance (20 s, 22 s) includes the model load from the disk cache.
- Turbo off in the 10 GiB budget gave the same pixels as without a limit. The Turbo pictures from the budget runs were the same scene but not the same pixels as without a limit (30.3 and 34.4 dB PSNR in the 12 GiB budget; the bakery picture was identical between the 12 and 10 GiB budgets, the fox picture was not). Reruns without a limit were pixel-identical.
- **Not verified on 12 GB.** A budget on a 24 GB card is not a 12 GB card: the rest of the system, the driver and other programs differ.
- The model file is the Comfy-Org fp8 file (20.43 GB). Comfy-Org has no int8 or GGUF file of Qwen-Image 2512; GGUF needs a custom node pack, so it is not used.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← qwen_image_2512_fp8_e4m3fn.safetensors
├── text_encoders/     ← qwen_2.5_vl_7b_fp8_scaled.safetensors
├── vae/               ← qwen_image_vae.safetensors
└── loras/             ← Qwen-Image-2512-Lightning-4steps-V1.0-bf16.safetensors
```

## Required custom nodes
None. Run on ComfyUI **0.45.3** only; older versions were not tested.

Core nodes used: UNETLoader, CLIPLoader (type `qwen_image`), VAELoader, LoraLoaderModelOnly, ComfySwitchNode, ModelSamplingAuraFlow, CLIPTextEncode, ResolutionSelector, EmptySD3LatentImage, KSampler, VAEDecode, SaveImage, PrimitiveInt, PrimitiveFloat, PrimitiveBoolean, PrimitiveStringMultiline, and MarkdownNote (the frontend's note node, not in `/object_info`). The module of each of the 16 backend nodes in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras`.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the tested version).
2. Download the four files ([downloads.md](downloads.md), or the Downloads note inside the workflow). If you run Qwen-Image or Qwen-Image-Edit with core nodes you already have the text encoder and the VAE.
3. Load `The_frizzy1_qwen-image-2512-12gb_v1.0.0.json`, write your prompt in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Turbo | on | 4 steps, CFG 1, set by the switch group. Off = Steps and CFG below |
| Size | 1:1, megapixels 1.68 (1328x1328) | 16:9 gives 1776x992, 2:3 gives 1088x1632. The authors' own 16:9 size is 1664x928; megapixels 1.47 gives 1648x928 (1 run, looked the same quality) |
| Steps / CFG with Turbo off | 50 / 4 | the authors' and the template's values. 30 and 20 steps looked equally good on the default seed (1 seed) and take 214 s and 143 s instead of 365 s. Other CFG values were not tested |
| Sampler | euler / simple | template default; other samplers were not tested |
| Flow shift | 3.1 | template value; other values were not tested |
| multiple (on the Size node) | 16 | from the earlier lab workflows; other values were not tested |

## Inputs / Outputs
- **Inputs:** a text prompt and a negative prompt (used with Turbo off). No picture, video or audio input.
- **Outputs:** a PNG in `output/Qwen-Image-2512/`.

## Performance
On the machine above, no VRAM limit. Times are from sending the job to the finished file, all through the API. The model files were in the disk cache.

| Settings | Time | Runs |
|---|---|---|
| Turbo, 1328x1328 | 15 to 18 s | 6 |
| Turbo, 1776x992 (16:9) | 16 to 17 s | 3 |
| Turbo, 1088x1632 (2:3) | 15 to 18 s | 2 |
| Turbo, 1648x928 (megapixels 1.47) | 14 s | 1 |
| Turbo, 1328x1328, 2 pictures per run | 34 s | 1 |
| Turbo, 1360x1360, very first run with the model load | 19 s | 1 |
| Turbo off, 50 steps, 1360x1360 | 365 s | 1 |
| Turbo off, 50 steps, 1776x992 | 356 s | 1 |
| Turbo off, 30 steps, 1328x1328 | 214 s | 1 |
| Turbo off, 20 steps, 1328x1328 | 143 s | 1 |

The first two test runs were made at megapixels 1.76 (1360x1360) before the default was set to 1.68; 50 steps at exactly 1328x1328 was not run.

RTX 3060 12 GB: Not verified.

## Known issues
- **Turbo off is slow:** 50 steps with CFG is 100 model passes, 6 minutes on the 24 GB test card → leave Turbo on, or set Steps to 20 to 30.
- **Text is right most of the time, not always:** the chalkboard line "FRESH BREAD DAILY" of the default prompt was right in 5 of 6 Turbo pictures (seeds 16122026, 2, 4 and both pictures of seed 99; seed 3 wrote "DAILY" twice) and in the three Turbo-off pictures (50, 30, 20 steps, default seed). A two-line poster title was right on 2 of 2 seeds → try another seed. Only English text was tested.
- **The negative prompt does nothing with Turbo on** (CFG 1 skips it). The default text is an English translation of the template's Chinese negative prompt; its effect was not measured.
- **The Turbo LoRA is a required download** even if you never use Turbo: ComfyUI checks the file behind the switch.
- **[BETA] badges** on the three switch nodes: `ComfySwitchNode` is marked experimental in ComfyUI 0.45.3. The built-in template uses the same node.
- **The seed is fixed:** the Seed input is on `fixed` (16122026), so the first Run gives the default picture above. Pressing Run again with nothing changed does nothing (ComfyUI reuses the result): type a new seed, or set "control after generate" to `randomize`.
- **Few pictures were looked at:** 12 Turbo pictures (bakery, fox, poster) and 4 Turbo-off pictures, the two samples also at 4x zoom on sky, snow, fur and skin: no dotted or grid texture was seen. That is too few to say how often hands or anatomy go wrong.
- **App mode was opened, not run:** in a headless browser on ComfyUI 0.45.3 (frontend 1.57.6) App mode listed the inputs with their labels ("multiple" is an advanced widget and is not shown), and the prompt the browser builds from the file is the same as the one sent through the API. Run was not clicked there.
- Not tested: the bf16 model, the fp32 and 8-step Lightning LoRAs, the 2-step Wuli LoRA, LoRA strength other than 1, other samplers / shift / CFG, sizes above 1.68 megapixels, Chinese prompts or text.
- The prompts are my own; the lab's standard `prompts.json` was not in the inputs folder.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Qwen Image 2.1 · 12 GB](../image-2.1-12gb) · [Qwen-Image-Layered](../image-layered) · [Qwen Image & Edit 2509](../image-edit-2509)
