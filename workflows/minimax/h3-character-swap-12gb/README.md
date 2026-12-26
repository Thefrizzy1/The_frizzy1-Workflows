# The_frizzy1 - MiniMax H3 Character Swap · 12 GB v1.3.1

<a href="https://www.youtube.com/watch?v=zkhLZUGIIfE&list=PLMztlpsP7Bgg"><img src="https://img.youtube.com/vi/zkhLZUGIIfE/mqdefault.jpg" width="640" alt="Watch the video"></a>

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Your video + one picture of a character → the same clip with the person swapped: same moves, same timing, the clip's
> own sound. Higgsfield's Genjutsu idea, run on your own PC: nothing is uploaded and nothing blocks the clip.
> The whole clip in 5 s passes with ComfyUI's built-in loop nodes. Then Steppe doubles the size. Tested on an RTX 3060.

| | |
|---|---|
| **Model family** | MiniMax H3 (Ref2VA) + the Character Swap LoRA v1.5 + the LightX2V 8-step ref2v turbo LoRA v1.1 + Steppe 2x |
| **Task** | Character swap, video → video, with the original sound |
| **Needs** | 12 GB VRAM (peaked at 11,653 MiB) · 32 GB system RAM (peaked at 21.3 GB) · an up to date ComfyUI · one node pack: ComfyUI-Steppe |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB DDR4 · ComfyUI 0.49.1 (v1.3.0's settings, sent with a script; v1.3.1 was opened in the ComfyUI page and not run again) · older versions also run on RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 · sage attention ([numbers](../../../docs/BENCHMARKS.md)) |
| **YouTube explainer** | [▶ I Replaced Higgsfield Genjutsu With My RTX 3060 (Free, Local)](https://www.youtube.com/watch?v=zkhLZUGIIfE&list=PLMztlpsP7Bgg) |
| **License** | Workflow: MIT · MiniMax H3 + the LoRA: MiniMax H3 Community License (read it before commercial use) |

## Quick start
1. Update ComfyUI (tested on 0.49.1) and install **ComfyUI-Steppe 1.4.1 or newer**: ComfyUI Manager, search "Steppe" (it is called Steppe Latent Upscaler). Restart ComfyUI.
2. Download the files in [downloads.md](downloads.md).
3. Load `The_frizzy1_h3-character-swap-12gb_v1.3.1.json` (it opens as one node; App mode shows the inputs and settings), load **your video** (24 fps, see [Troubleshooting](#troubleshooting)) and a **character picture** (best: a sheet with a front view, a back view and the face).
4. **Who to replace**: one sentence, e.g. `big man in the black and gold patterned outfit`.
5. **Model files**: all seven loaders are on the main node. If your files sit in a subfolder (like `MiniMax-H3/`), pick them there once. **Run**.

## Preview

<p align="center"><img src="samples/sample-1.webp" width="62%" alt="Dance: original | dog"></p>
<p align="center">
<img src="samples/sample-2.webp" width="48%" alt="Van exit: original | raccoon">
<img src="samples/sample-3.webp" width="48%" alt="Wheelbarrow: original | penguin">
</p>

<sub>Left the original, right the local swap (0.4 MP, Turbo). RTX 3060.</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The main node: every setting and every model file"></p>

<sub>Screenshot of v1.2.0. Since v1.3.0 there are two more fields: Upscale 2x and the Steppe model.</sub>

## v1.3.0 on the RTX 3060 (ComfyUI 0.49.1)

| Clip | Output | Time | Peak VRAM (whole GPU) | Peak RAM (ComfyUI process) |
|---|---|---|---|---|
| dance → raccoon, the whole 9.4 s (2 passes) | 960x1664, 226 frames | 18 min 14 s (1094.0 s) | 11,653 MiB | 21.3 GB |

One run, sent to ComfyUI with a script, the first one after starting it (`--use-ck-attention`). It used the settings v1.3.1 opens with. The v1.3.0 file itself opened with older settings in ComfyUI 0.49, so use v1.3.1. It is slower than v1.2.0:
8 steps instead of 4, plus the upscale. The times further down are from older versions.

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
| Megapixels for H3 | the time knob: 0.4 MP fits 12 GB, more spills into system RAM |
| Upscale 2x (Steppe) | on = width and height doubled (0.4 MP comes out as 1728x960), off = H3's own size |
| Turbo | on = 8 steps (Ref2V turbo LoRA), off = 20 steps |
| Keep the original sound | puts the clip's own audio back on |

## Times of v1.0.0 and v1.1.0 on the RTX 3060 (0.4 MP, 4 steps, no upscale, whole clip)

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

## Required models
See [downloads.md](downloads.md) - every file was read from the workflow `.json`.

## Required custom nodes
[ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) 1.4.1 or newer, also with the upscale off. Without node packs: v1.2.0 in [`source/`](source).

## Faster attention
Start ComfyUI with `--use-sage-attention` (less VRAM). `--use-ck-attention` changes the image for the same seed.

## Troubleshooting
- **`TrimAudioDuration: Start time must be less than end time`, or the sound runs out of sync:** your clip is not 24 fps. The workflow counts on 24
  frames per second, so a 30 fps clip asks for sound past the end of the file. Convert the clip first, the length and the sound stay the same:
  `ffmpeg -i input.mp4 -vf fps=24 -c:a copy input_24fps.mp4` ([issue 43](https://github.com/Thefrizzy1/The_frizzy1-Workflows/issues/43)).
- **It swaps the wrong person / nobody:** make the "who to replace" sentence describe what that person wears.
- **SteppeLoadUpscaler missing:** install ComfyUI-Steppe and restart ComfyUI.
- **Very slow, RAM full:** turn Upscale 2x off (long clips need a lot of RAM at double size), then lower Megapixels; 0.4 MP is what fits 12 GB.
