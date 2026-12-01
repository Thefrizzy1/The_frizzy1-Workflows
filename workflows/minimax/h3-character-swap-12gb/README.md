# The_frizzy1 - MiniMax H3 Character Swap · 12 GB v1.2.0

<a href="https://www.youtube.com/watch?v=zkhLZUGIIfE&list=PLMztlpsP7Bgg"><img src="https://img.youtube.com/vi/zkhLZUGIIfE/mqdefault.jpg" width="640" alt="Watch the video"></a>

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Your video + one picture of a character → the same clip with the person swapped: same moves, same timing, the clip's
> own sound. Higgsfield's Genjutsu idea, run on your own PC: nothing is uploaded and nothing blocks the clip.
> The whole clip in 5 s passes with ComfyUI's built-in loop nodes. Core ComfyUI nodes only, tested on an RTX 3060.

| | |
|---|---|
| **Model family** | MiniMax H3 (Ref2VA) + the Character Swap LoRA v1.5 + the LightX2V ref2v turbo LoRA v1.0 |
| **Task** | Character swap, video → video, with the original sound |
| **Needs** | 12 GB VRAM (peaked at 11892 MiB) · 32 GB system RAM (peaked at 23.1 GB) · ComfyUI **0.39+** |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB DDR4 · ComfyUI 0.39.2; v1.2.0 on ComfyUI 0.47.0 · also run on RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 · sage attention ([numbers](../../../docs/BENCHMARKS.md)) |
| **YouTube explainer** | [▶ I Replaced Higgsfield Genjutsu With My RTX 3060 (Free, Local)](https://www.youtube.com/watch?v=zkhLZUGIIfE&list=PLMztlpsP7Bgg) |
| **License** | Workflow: MIT · MiniMax H3 + the LoRA: MiniMax H3 Community License (read it before commercial use) |

## Quick start
1. Update ComfyUI to **0.39 or newer** (MiniMax H3 + the Start Loop / End Loop nodes; no custom nodes).
2. Download the files in [downloads.md](downloads.md).
3. Load `The_frizzy1_h3-character-swap-12gb_v1.2.0.json` (it opens as one node; App mode shows the inputs and settings), load **your video** and a **character picture** (best: a sheet with a front view, a back view and the face).
4. **Who to replace**: one sentence, e.g. `big man in the black and gold patterned outfit`.
5. **Model files**: all six loaders are on the main node. If your files sit in a subfolder (like `MiniMax-H3/`), pick them there once. **Run**.

## Preview

<p align="center"><img src="samples/sample-1.webp" width="62%" alt="Dance: original | dog"></p>
<p align="center">
<img src="samples/sample-2.webp" width="48%" alt="Van exit: original | raccoon">
<img src="samples/sample-3.webp" width="48%" alt="Wheelbarrow: original | penguin">
</p>

<sub>Left the original, right the local swap (0.4 MP, Turbo). RTX 3060.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The main node: every setting and every model file"></p>

<sub>v1.2.0 in ComfyUI 0.47: your inputs, the settings, and all six model files (test clip and character loaded).</sub>

## v1.2.0 on the RTX 3060 (ComfyUI 0.47.0)
v1.2.0 loads the newer LoRAs: **Character Swap v1.5** (the LoRA card's recommended file, replaces `pro4500_1000`) and the
**LightX2V ref2v turbo v1.0** (replaces the Comfy-Org v0.1). Both pairs ran on the same clip, same seed, one after the other:

| LoRAs | Clip | Output | Time | Peak VRAM (whole GPU) | Peak RAM (ComfyUI process) |
|---|---|---|---|---|---|
| v1.1.1: pro4500_1000 + turbo v0.1 | dance → raccoon, Seconds 5 (1 pass) | 480x832, 120 frames | 4 min 32 s (271.8 s) | 11,591 MiB | 18.4 GB |
| **v1.2.0: v1.5 + turbo v1.0** | same | 480x832, 120 frames | 4 min 31 s (271.3 s) | 11,647 MiB | 18.7 GB |

The two clips are nearly the same frame for frame (same raccoon, outfit and pose); this one clip is the whole comparison.
VRAM: highest `nvidia-smi` reading once per second while the job ran; RAM: the ComfyUI process working set. Models were
already in RAM from earlier jobs (not a cold start). Sage was not used (ComfyUI ran with `--use-ck-attention`).

## Settings

| Setting | What it does |
|---|---|
| Who to replace | one sentence, goes into the Character Swap LoRA card's prompt |
| Seconds | 0 = the whole clip (5.2 s passes, every pass continues from the last 22 frames of the one before); a number = only the start |
| Megapixels | the time knob: 0.4 MP fits 12 GB, more spills into system RAM |
| Turbo | on = 4 steps (Ref2V turbo LoRA), off = 20 steps |
| Keep the original sound | puts the clip's own audio back on |

## Times on the RTX 3060 (0.4 MP, Turbo, whole clip)

| Clip | Length | Passes | Time |
|---|---|---|---|
| wheelbarrow → penguin | 6.7 s | 2 | 11 min 56 s (v1.0.0's own graph: 12 min 14 s) |
| van exit → raccoon | 7.0 s | 2 | 10 min 53 s (v1.1.0's own graph: 11 min 46 s) |
| Detstvo dance → brown dog | 9.4 s | 2 | 12 min 25 s |
| snowball fight → cartoon guy | 8.3 s | 2 | 12 min 18 s |
| wrestler flip → penguin | 8.3 s | 2 | 11 min 25 s |
| dance → dog | 9.8 s | 3 | 17 min 27 s |
| backbend → raccoon | 5.2 s | 1 | 5 min 37 s |

5 s on its own: 9 min 55 s with the Character Swap LoRA, 7 min 31 s without it, 35 min 10 s with 20 steps.

## Limits
From the LoRA's model card: shots of 4–5 s work best (that's why the loop works in 5 s passes), one person at a time,
hard cuts in the clip confuse it. Swap in characters, not real people's faces.

No Full HD option (yet): H3 Relight's Full HD works on one pass (its gentle refine upscales that pass's latent) and is
switched off for its long-clip mode. This workflow always runs in 5.2 s passes and joins decoded frames, so that option
does not port over as it is.

## Required models
See [downloads.md](downloads.md) - every file was read from the workflow `.json`.

## Required custom nodes
None - core ComfyUI **0.39+**.

Checked on ComfyUI 0.45.3: v1.1.1 converts and validates there (same nodes and settings as v1.1.0, only the in-graph notes changed).

## Faster attention
Start ComfyUI with `--use-sage-attention` (less VRAM). `--use-ck-attention` changes the image for the same seed.

## Troubleshooting
- **It swaps the wrong person / nobody:** make the "who to replace" sentence describe what that person wears.
- **Very slow, RAM full:** lower Megapixels; 0.4 MP is what fits 12 GB.
