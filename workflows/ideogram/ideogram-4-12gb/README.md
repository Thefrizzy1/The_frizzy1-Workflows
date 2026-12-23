# The_frizzy1 — Ideogram 4 · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Ideogram 4 (9.3B, open weights) text to image from the Comfy-Org int8 files. You type a plain idea; the model's own Qwen3-VL text encoder rewrites it into the JSON caption Ideogram 4 needs. Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Ideogram 4 (Ideogram, 9.3B single-stream flow-matching DiT, Qwen3-VL 8B text encoder, FLUX.2 VAE) |
| **Tasks** | Text → Image (posters, lettering, photos) |
| **Min VRAM** | 12 GB target. Not verified on 12 GB |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Ideogram 4: [Ideogram Non-Commercial Model Agreement](https://github.com/ideogram-oss/ideogram4/blob/main/model_licenses/LICENSE-IDEOGRAM-4-NON-COMMERCIAL) (non-commercial use only) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="32%" alt="Ideogram 4, 1024x1024, Default speed, idea rewritten by Qwen3-VL">
  <img src="samples/sample-2.webp" width="21%" alt="Ideogram 4, 832x1248 poster with two lines of lettering">
  <img src="samples/sample-3.webp" width="43%" alt="Ideogram 4, 1360x768, neon sign OPEN LATE">
</p>

<sub>Left: the file's defaults (idea `a red fox sitting in fresh snow at sunrise, a wooden sign next to it that says "FOX LAB"`, 1024x1024, Default speed, seed 8122026), 48 s. Middle: `a retro travel poster for a mountain lake, with the title "LAKE DAYS" at the top and the line "open all summer" at the bottom`, Shape 2:3 (832x1248), seed 12, 49 s. Right: `a cosy cafe window at night in the rain, a neon sign in the window that reads "OPEN LATE", a cat sleeping on the windowsill`, Shape 16:9 (1360x768), seed 14, 49 s. All three with the rewrite on; the JSON captions were written by the workflow, not by hand.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI 0.45.3"></p>

## Overview
Built from ComfyUI's built-in template `image_ideogram4_t2i_int8` and restructured: the subgraph is taken apart into five numbered groups, every input you change is in group 1, and there are two notes (How to use, Downloads + requirements). Files, sampler (euler), the Ideogram 4 schedule, guidance (7, then 3 for the last stretch) and the three speed presets are the template's.

What is new: Ideogram 4 was trained only on JSON captions, and the authors write that plain text "will not work and will likely trigger a safety warning". The template leaves the rewrite to an outside LLM (it prints a text to paste into one). Here the Qwen3-VL 8B file that the model needs anyway does it inside the graph (`TextGenerateV2`), so there is nothing extra to download and nothing to paste.

## Capabilities
- Plain idea in, picture out. Words in "quotes" are drawn as lettering: right in all 16 pictures made with the final rewrite instructions (one, two and three-word signs; nothing longer was tried).
- Or paste a finished JSON caption and switch the rewrite off (the template's own JSON prompt ran this way).
- After a run the graph shows the JSON it used, so you can copy it, edit it (`bbox` = [top, left, bottom, right] on a 0 to 1000 grid) and run it again with the rewrite off.
- Speed input: Default 20 steps, Quality 48 steps, Turbo 12 steps: the authors' three presets (steps, schedule mu and std).
- Size input picks the shape: 1:1 = 1024x1024, 16:9 = 1360x768, 2:3 = 832x1248 at 1 megapixel; 2 megapixels (1456x1456) ran too.
- Four downloads, 30.09 GB together, all from one Comfy-Org repo.
- Colour-coded groups: your inputs (green) · models (blue) · prompt (purple) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, 64 GB RAM, ComfyUI 0.45.3. VRAM is the whole GPU (every program on the card), read once per second from ComfyUI's `/system_stats` (`vram_total - vram_free`), in GiB (MiB / 1024). RAM is the ComfyUI process (RSS).

| Setting | Whole-GPU peak | ComfyUI RAM | Time per picture (Default, rewrite on) |
|---|---|---|---|
| No limit (lab ComfyUI, no VRAM flags) | 21.7 to 23.1 GiB | 3.4 to 4.4 GiB | 47 to 49 s |
| 12 GiB budget (second ComfyUI, `--reserve-vram 11.42`, no custom nodes) | 12.9 GiB | 9.8 to 9.9 GiB | 51 to 52 s |
| 10 GiB budget (`--reserve-vram 13.42`) | 11.0 to 11.3 GiB | 13.5 to 13.9 GiB | 72 to 75 s |

- The three README pictures came out pixel-identical in both budgets (0 differing pixels against the no-limit runs).
- The whole-GPU figure of the budget runs includes about 1.2 GiB that was in use on the card before the first run.
- **Not verified on 12 GB.** A budget on a 24 GB card is not a 12 GB card: ComfyUI fills whatever budget it gets, and both budgets ended about 1 GiB above their number. The lower the budget, the more system RAM ComfyUI used.
- The three big files (9.58 + 9.58 + 10.59 GB) do not fit a 12 GB card together; ComfyUI 0.45.3 loads them in parts as needed.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← ideogram4_int8_convrot.safetensors
│                         ideogram4_unconditional_int8_convrot.safetensors
├── text_encoders/      ← qwen3vl_8b_fp8_scaled.safetensors
└── vae/                ← flux2-vae.safetensors
```

## Required custom nodes
None. Run on ComfyUI **0.45.3** only. Ideogram 4 support came with ComfyUI PR [#14259](https://github.com/Comfy-Org/ComfyUI/pull/14259) (v0.24.0); older versions were not tested.

Core nodes used: UNETLoader, CLIPLoader, VAELoader, TextGenerateV2, ComfySwitchNode, PreviewAny, CLIPTextEncode, ConditioningZeroOut, CustomCombo, ComfyMathExpression, ResolutionSelector, Ideogram4Scheduler, EmptyFlux2LatentImage, CFGOverride, DualModelGuider, RandomNoise, KSamplerSelect, SamplerCustomAdvanced, VAEDecode, SaveImage, PrimitiveInt, PrimitiveBoolean, PrimitiveStringMultiline, and MarkdownNote (the frontend's note node, not in `/object_info`). The module of each of the 23 backend nodes in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras`, and none is marked deprecated.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the tested version).
2. Download the four files ([downloads.md](downloads.md), or the Downloads note inside the workflow) into the folders shown.
3. Load `The_frizzy1_ideogram-4-12gb_v1.0.0.json`, type your idea in group 1, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Rewrite idea into JSON | on | Off only when you paste a JSON caption. Plain text with the rewrite off was blocked in 2 of 2 runs |
| Size | 1:1, megapixels 1 (1024x1024) | 16:9, 2:3 and 2 megapixels were also run. The authors give 256 to 2048 px per side |
| Speed | Default (20 steps, mu 0, std 1.75) | Quality = 48 steps, mu 0, std 1.5 · Turbo = 12 steps, mu 0.5, std 1.75. Turbo left a checkerboard patch in the sky in 1 of 4 pictures |
| Guidance | 7, then 3 from 70% of the schedule | template values (`DualModelGuider` 7, `CFGOverride` 3 / 0.7 / 1); other values were not tested |
| Sampler | euler | template value; other samplers were not tested |
| Negative prompt | none | the second ("unconditional") model does the guidance pass without text |

## Inputs / Outputs
- **Inputs:** a text idea (or a JSON caption). No picture, video or audio input.
- **Outputs:** a PNG in `output/Ideogram4/`.

## Performance
On the machine above, lab ComfyUI without a VRAM limit. Times are from sending the job to the finished file, measured to the second. 18 runs of the shipped file with the final rewrite instructions, all through the API.

| Settings | Time | Runs |
|---|---|---|
| Default (20 steps), 1024x1024 / 832x1248 / 1360x768, rewrite on | 47 to 49 s | 6 |
| Default, only the seed changed (the rewritten caption is reused) | 42 s | 2 |
| Default, first run after the models were unloaded (files in the RAM cache) | 49 s | 1 |
| Default, pasted JSON caption, rewrite off | 48 s | 1 |
| Default, with the optional nvfp4 text encoder | 48 s | 1 |
| Turbo (12 steps), 1024x1024, caption reused | 25 s | 3 |
| Turbo, 832x1248, rewrite on | 33 s | 1 |
| Quality (48 steps), 1024x1024 | 98 s | 1 |
| Default, 2 megapixels (1456x1456) | 98 s | 1 |
| Default, plain text with the rewrite off (gives the blocked picture) | 41 s | 1 |

The rewrite itself costs about 7 s per new idea (48 s against 42 s). The very first run of the night, straight from the downloaded files, took 46 s with the template's settings.

## Known issues
- **"Image blocked by safety filter"**: the model itself draws a grey picture with this text, also for harmless prompts. None of the 16 pictures made from a rewritten idea was blocked. Raw plain text was (2 of 2), and while the rewrite instructions were being tuned, one portrait caption without `bbox` boxes was blocked on 3 of 4 seeds while a caption with boxes passed 3 of 3. If it happens, change the seed or reword the idea. The licence does not allow removing the filter.
- **The rewrite is done by a small LLM** (Qwen3-VL 8B, sampling off), not the cloud LLM the authors tested theirs with. It follows short house-written instructions (the node "Rewrite instructions for Qwen3-VL" in group 3). The authors' own 28 kB instructions made it ask for a transparent background in 3 of 4 ideas, so they are not used. The boxes it places are rough: read the JSON when a picture misses your idea. Tested on four ideas (fox + sign, poster, portrait, cafe window), not more.
- **Turbo:** 1 of 4 pictures had a checkerboard patch in the sky.
- **No colour palette:** when the rewrite added the optional `color_palette`, purple, red or green blobs showed up in the trees of the fox picture (8 of 8 pictures), so the instructions leave it out. A hand-written caption can still use it.
- **App mode was opened, not run:** in a headless browser on ComfyUI 0.45.3 (frontend 1.57.6) App mode listed the six inputs with their labels, and the prompt the browser builds from the file is the one sent through the API. Run was not clicked there.
- Only the int8 files were run. The fp8 and nvfp4 model files in the same repo were not; the nvfp4 text encoder was run once.
- Faces and hands, groups of people, long text, non-English text, batch sizes above 1 and LoRAs were not tested.
- The authors' Hugging Face page (`ideogram-ai/ideogram-4-fp8`) is gated; model facts, prompting guide and licence were read from their GitHub repo. Reddit threads were read as search excerpts only (people report int8 faster than fp8 with mixed views on quality, and filter blocks that depend on wording and seed); none of that was checked here.
- The lab's standard `prompts.json` was not in the inputs folder; the ideas are my own.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [ERNIE-Image Turbo](../../ernie/ernie-image) · [HiDream-O1-Image · 12 GB](../../hidream/hidream-o1-12gb) · [Mage-Flow](../../mage/mage-flow)
