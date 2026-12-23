# The_frizzy1 - MiniMax H3 Ultimate · 12 GB v2.7.1

<a href="https://www.youtube.com/watch?v=KJNksY9Ur3w&list=PLMztlpsP7Bgg"><img src="https://img.youtube.com/vi/KJNksY9Ur3w/mqdefault.jpg" width="640" alt="Watch the video"></a>

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Every local MiniMax H3 mode in one workflow - pick it from a dropdown. Video with sound. Core ComfyUI nodes only, tested on an RTX 3060.
> New in v2.7.0: a **Speed** dropdown: the MiniMax turbo LoRA (default), **Pika Flex** (6 steps) or **Pika Flex Turbo** (4 steps).
>
> **The beginner one, no custom nodes.** Want it faster? The [pi-H3 beta](../pi-h3-12gb) is this workflow plus pi-H3 (2 or 4 steps) in the same Speed dropdown; it needs one node pack, ComfyUI-piFlow.

| | |
|---|---|
| **Model family** | MiniMax H3 |
| **Tasks** | T2V · I2V · Last frame · First+last · R2V (pictures + a sound reference) · Multiframe · ControlNet pose · Extend a clip (all with audio) · Speed: MiniMax turbo, Pika Flex or Pika Flex Turbo · Upscale: RelayVSR 2x or Full HD (1088p) · Frame interpolation 2x (RIFE, beta) |
| **Needs** | 12 GB VRAM · **32 GB system RAM** (it peaks at 17–22 GB, close other big apps) · ComfyUI **0.47+** · ~50 GB disk for T2V/I2V, ~82 GB for every mode and Speed |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB DDR4 · ComfyUI 0.47.0 (`--use-ck-attention`), models on an NVMe SSD: **v2.7.0, every mode and Speed, 6 Dec 2026**. Earlier versions on ComfyUI 0.37.4 to 0.45.3 and an RTX PRO 4000 24 GB ([numbers](../../../docs/BENCHMARKS.md)) |
| **YouTube explainer** | [MiniMax H3 Ultimate workflow explained](https://www.youtube.com/watch?v=KJNksY9Ur3w&list=PLMztlpsP7Bgg) |
| **License** | Workflow: MIT · MiniMax H3: [MiniMax H3 Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) (does **not** cover use in the EU, the UK, South Korea or the USA) · RelayVSR: Apache-2.0 |

## Quick start
1. Update ComfyUI to **0.47 or newer** (no custom nodes needed).
2. Download the files in [downloads.md](downloads.md) into the folders it shows. Every mode and Speed = all 19 files (~82 GB).
   Only text/image to video (incl. last frame, first + last, extend)? Then you need 10 files, ~50 GB: the FL2VA model,
   the FL2V turbo LoRA, the text encoder, both VAEs, the two RelayVSR files, the RIFE model, the H3 latent upscaler and
   the Regenerate-2K LoRA (ComfyUI checks every loader in every mode, see below).
3. Load `The_frizzy1_minimax-h3-ultimate-12gb_v2.7.1.json`. It opens ready for **T2V at 1280x736** (Megapixels 0.9 +
   RelayVSR 2x, Speed MiniMax turbo): write your prompt, **Run**. 110.4 s on the 3060 (99.3 s the next time).
4. Other modes: pick the **Mode** on the node, then read the **Inputs, modes and output** note right beside the inputs:
   un-bypass (click + **Ctrl+B**) only the inputs that mode uses and load your files. **Keep every input you are not
   using bypassed** (purple).

**Downloaded only the T2V/I2V set?** ComfyUI checks every loader before it runs, also the ones your mode skips. Click the
red Ref2VA / Ref2V LoRA / Pika LoRA / ControlNet / SDPose / RT-DETR loaders and pick any file you have in that folder:
they are never loaded unless your Mode or Speed uses them, so it doesn't matter which. The latent upscaler, Regenerate-2K, RelayVSR and RIFE loaders only
load when Upscale or Frame interpolation uses them.

## Preview

<p align="center">
<a href="samples/preview-1.mp4"><img src="samples/sample-1.webp" width="46%" alt="preview-1.mp4"></a>
<a href="samples/preview-2.mp4"><img src="samples/sample-2.webp" width="46%" alt="preview-2.mp4"></a>
</p>

<sub>Click a frame to open the clip (T2V, I2V (first frame)).</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow graph"></p>

## Inputs and modes (one dropdown)

The 9 inputs sit on the left of the node and start **bypassed** (purple), so T2V runs right after loading. The
**Inputs, modes and output** note beside them explains each one. Un-bypass only the ones your mode uses (click +
Ctrl+B) and **keep everything you are not using bypassed**: ComfyUI checks the file of every active input before it
runs, also in modes that never read it. If the mode needs the First frame, Last frame or Video and it is still bypassed,
the run stops at a "Needs ..." node instead of quietly making a T2V. References, the sound reference and guide frames are
optional: bypassed ones are left out.

| Mode | You get | Switch on |
|---|---|---|
| T2V | a video from the prompt alone | nothing |
| I2V (first frame) | the video starts on your picture, in the picture's shape | First frame |
| Last frame | the video ends on your picture | Last frame |
| First + last frame | it goes from one picture to the other | First frame + Last frame |
| R2V (references) | your person, object or place in a new scene (`<Picture 1>`, `<Picture 2>` in the prompt) | Reference 1 (+ 2, + Reference sound as `<Audio 1>`) |
| Multiframe | references plus pictures it passes through at the times you set | Guide frame 1-3 (+ references) |
| ControlNet (pose) | the moves of the person in your video, in your prompt's look | Video (+ references) |
| Extend (continue a clip) | your clip, continued: its last 22 frames (~0.9 s) **and their sound** start the new clip, so the join doesn't jump | Video |

**Output:** the **Result** node plays the video and saves it as `ComfyUI/output/video/H3_ultimate_00001_.mp4`. Size =
Megapixels (sides on a 32 px grid) in the Aspect ratio shape, or in the First frame's shape. 24 fps with sound (48 fps
with Frame interpolation).

**Extend:** set Aspect ratio to your clip's shape and trim the first ~0.9 s when you join the clips. **Long video:** load
the result back in and run Extend again, one clip after another. Switch **Extend: keep the clip's sound** off for a
silent clip.

**Reference sound (new in v2.6.0):** H3's own core reference-audio input (`MiniMax H3 Reference to Video`, standalone
reference audio). Load a voice or sound, write `<Audio 1>` in the prompt (e.g. `<Picture 1> says "..." in the voice of
<Audio 1>`). It is a reference H3 takes after, not a soundtrack that gets copied. It counts in R2V, Multiframe and
ControlNet (the Ref2VA modes). I checked that it runs and that the clip has speech; how close the voice comes is for your
ears.

## New in v2.7.0: Speed

One **Speed** dropdown in place of the Turbo switch. Each choice sets up its own LoRA, steps, schedule and sampler for
the H3 model your Mode uses, and only its files load (lazy switches). A Pika LoRA replaces the turbo LoRA; they don't
stack. CFG stays 1.

| Speed | FL2VA modes (T2V, I2V, last, first + last, Extend) | Ref2VA modes (R2V, Multiframe, ControlNet) | T2V 1280x736 on the 3060 |
|---|---|---|---|
| **MiniMax turbo LoRA** (default) | LightX2V fl2v turbo 8-step v1.2, 8 steps (v2.6.0's Turbo on) | LightX2V ref2v turbo 4-step v1.0, 4 steps | 110.4 s / 99.3 s |
| **Pika Flex (6 steps)** | `pika_h3_flex_fl2va_v1`, Pika's 6-step sigma list (1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0), `lcm` | `pika_h3_flex_ref2va_v1`, the same list, `lcm` | 89.8 s / 80.7 s |
| **Pika Flex Turbo (4 steps)** | `pika_h3_flex_turbo_4step_fl2va_lite_r32`, 4 steps `simple`, shift 6 / audio 3, `lcm` | `pika_h3_flex_turbo_4step_ref2va_lite_r32`, shift 12 / audio 3 | 72.1 s / 61.9 s |
| **None (20 steps, slow)** | no LoRA (v2.6.0's Turbo off) | no LoRA | 179.4 s |

- The Pika settings are the ones from my [Pika H3 Flex](../pika-h3-flex-i2v-12gb) workflow, and gave the same video as it
  at the same seed (below). Both Pika choices ran in all 8 modes.
- Time = RelayVSR 2x at Megapixels 0.9; two times = the first run / the same setting again with another seed.
- **Four new loaders** (the Pika LoRAs, 4.6 GB): ComfyUI checks them in every mode. Only using MiniMax turbo? Point them
  at any file in `loras/`; they never load then.
- **Faster:** my [pi-H3 beta](../pi-h3-12gb) is this workflow plus pi-H3 (2 or 4 steps) in the same Speed dropdown
  (T2V 1280x736 on the 3060: 79.4 s / 58.8 s with 4 steps, 62.1 s / 39.4 s with 2). It needs one node pack, ComfyUI-piFlow; this workflow needs none.

## New in v2.6.0

**Upscale** dropdown (was Full HD). **Megapixels is always the size you get.**

| Upscale | What happens |
|---|---|
| **RelayVSR 2x** (default) | H3 makes the video at half the width and height, RelayVSR 2x (LightX2V int8, 1 step) doubles it. The half size is rounded up to H3's 32 px grid and the doubled video is centre-cropped back to your size (at most 32 px). The sound is H3's. 0.9 = 1280x736 from a 640x384 draft, 2.0 = 1920x1088 from 960x544, 3.5 = 2560x1440 from 1280x736. |
| Off | H3 makes the video at your Megapixels. Stay at 0.9 or below on 12 GB: 1.5 MP spilled out of VRAM and took over 30 min. |
| Full HD 1088p (gentle H3 refine) | H3 latent upscaler to short side 1088, then 3 Regenerate-2K steps on H3 FL2VA from sigma 0.55 (the H3 Relight recipe, unchanged from v2.4.0). |

- **Frame interpolation 2x, RIFE (beta)**: core `Load Frame Interpolation Model` + `Run Frame Interpolation Model` with
  Comfy-Org's `rife_v4.25.safetensors` (22.7 MB). One new frame between every two: 24 fps in, 48 fps out, same sound.
  Works after every mode and Upscale option. Off by default.
- **Sparse attention, Sol**: core `Model Sparse Attention` (sol-attn, tau 1.3, from 20 % of the steps, the settings of
  the Viggle-Animate H3 example) on the H3 model. Training-free, so it can lose some detail. Off by default.
- **A first frame keeps its own shape.** The size comes from the picture at your Megapixels and the picture is
  centre-cropped to the size H3 makes. Up to v2.5.0 a first frame was stretched to the Aspect ratio size (the label said
  otherwise).
- **Reference sound** input for the Ref2VA modes (above).
- **Inputs, modes and output** note beside the inputs; the How to use and Downloads notes moved one column left.

## Measured on the RTX 3060 (v2.7.0, ComfyUI 0.47.0)

RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, `--use-ck-attention`, models on an NVMe SSD, 5 s clips (124 frames), 6 Dec 2026.
Time = ComfyUI execution start to finish; VRAM = whole GPU, highest `nvidia-smi` reading per second; RAM = the ComfyUI
process. Every run went through ComfyUI's own frontend export (the saved workflow loaded in the browser,
`graphToPrompt`), with only the settings in the table changed. Seed 42; two times = seed 42, then the same setting again
with seed 43. The runs went one after another, so a first run usually found H3 and the text encoder still loaded from the
run before and only swapped the LoRA.

| Run | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|
| T2V, Megapixels 0.9, RelayVSR 2x (the default), MiniMax turbo | 1280x736, 124 frames, 24 fps, sound | 110.4 s / 99.3 s | 11,607 MiB | 19.70 GB |
| T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex | 1280x736, 124 frames, 24 fps, sound | 89.8 s / 80.7 s | 11,629 MiB | 19.21 GB |
| T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 72.1 s / 61.9 s | 11,585 MiB | 19.76 GB |
| T2V, Megapixels 0.9, RelayVSR 2x, None (20 steps) | 1280x736, 124 frames, 24 fps, sound | 179.4 s | 11,619 MiB | 17.46 GB |
| T2V, Megapixels 0.4, Upscale Off, MiniMax turbo | 864x480, 124 frames, 24 fps, sound | 153.1 s / 142.6 s | 11,634 MiB | 17.34 GB |
| T2V, Megapixels 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 121.8 s / 113.4 s | 11,725 MiB | 16.79 GB |
| T2V, Megapixels 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 91.2 s / 79.7 s | 11,622 MiB | 16.34 GB |
| I2V, a square picture as first frame, 0.9, RelayVSR 2x, MiniMax turbo | 960x960, 124 frames, 24 fps, sound | 112.3 s / 99.1 s | 11,630 MiB | 17.89 GB |
| I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex | 960x960, 124 frames, 24 fps, sound | 82.6 s / 82.1 s | 11,612 MiB | 17.38 GB |
| I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex Turbo | 960x960, 124 frames, 24 fps, sound | 65.0 s / 66.7 s | 11,638 MiB | 17.82 GB |
| Last frame, 0.9, RelayVSR 2x, MiniMax turbo | 1280x736, 124 frames, 24 fps, sound | 119.4 s / 100.1 s | 11,607 MiB | 17.87 GB |
| Last frame, 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 83.1 s | 11,604 MiB | 17.89 GB |
| Last frame, 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 63.9 s | 11,623 MiB | 18.78 GB |
| First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, MiniMax turbo | 1312x736, 124 frames, 24 fps, sound | 126.2 s / 113.9 s | 11,638 MiB | 17.99 GB |
| First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, Pika Flex | 1312x736, 124 frames, 24 fps, sound | 93.3 s | 11,630 MiB | 17.71 GB |
| First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, Pika Flex Turbo | 1312x736, 124 frames, 24 fps, sound | 72.9 s | 11,608 MiB | 17.48 GB |
| R2V, 2 reference pictures, 0.9, RelayVSR 2x, MiniMax turbo | 1280x736, 124 frames, 24 fps, sound | 83.3 s / 68.1 s | 11,631 MiB | 18.53 GB |
| R2V, 2 reference pictures, 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 87.3 s / 87.8 s | 11,582 MiB | 19.49 GB |
| R2V, 2 reference pictures, 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 66.8 s / 67.1 s | 11,630 MiB | 18.62 GB |
| R2V, 2 reference pictures, 0.4, Upscale Off, MiniMax turbo | 864x480, 124 frames, 24 fps, sound | 105.0 s | 11,621 MiB | 15.74 GB |
| R2V, 2 reference pictures, 0.4, Upscale Off, Pika Flex | 864x480, 124 frames, 24 fps, sound | 125.8 s | 11,789 MiB | 15.81 GB |
| R2V, 2 reference pictures, 0.4, Upscale Off, Pika Flex Turbo | 864x480, 124 frames, 24 fps, sound | 90.3 s | 11,699 MiB | 16.15 GB |
| Multiframe, 3 guide frames, 0.9, RelayVSR 2x, MiniMax turbo | 1280x736, 124 frames, 24 fps, sound | 79.8 s / 67.1 s | 11,630 MiB | 18.15 GB |
| Multiframe, 3 guide frames, 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 84.9 s | 11,598 MiB | 18.35 GB |
| Multiframe, 3 guide frames, 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 65.6 s | 11,629 MiB | 18.17 GB |
| ControlNet (pose), 0.9, RelayVSR 2x, MiniMax turbo | 1280x736, 124 frames, 24 fps, sound | 203.9 s / 90.9 s | 11,593 MiB | 17.90 GB |
| ControlNet (pose), 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 110.2 s | 11,672 MiB | 7.95 GB |
| ControlNet (pose), 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 89.2 s | 11,602 MiB | 8.00 GB |
| Extend a 5 s clip, 0.9, RelayVSR 2x, MiniMax turbo | 1280x736, 124 frames, 24 fps, sound | 145.1 s / 111.3 s | 11,632 MiB | 18.84 GB |
| Extend a 5 s clip, 0.9, RelayVSR 2x, Pika Flex | 1280x736, 124 frames, 24 fps, sound | 89.8 s | 11,592 MiB | 18.85 GB |
| Extend a 5 s clip, 0.9, RelayVSR 2x, Pika Flex Turbo | 1280x736, 124 frames, 24 fps, sound | 68.8 s | 11,626 MiB | 19.21 GB |

- **Same video as before:** with Speed MiniMax turbo, v2.7.0 made frame-identical video with identical sound to v2.6.0 at
  the same seed (T2V and R2V, 0.9, RelayVSR 2x). Pika Flex and Pika Flex Turbo made frame-identical video and sound to my
  [Pika H3 Flex](../pika-h3-flex-i2v-12gb) v2.1.0 files (T2V and R2V, 0.4, Upscale Off). Compared frame by frame
  (`framemd5`) and the decoded sound (md5).
- **ControlNet:** the first run (203.9 s) includes reading the pose from all 124 frames of the dance video; the
  runs after it took the pose from ComfyUI's cache (same video), so they show the sampling only.
- Every Pika run also checked: 124 frames, 24 fps, sound as long as the video, the size in the table.

### v2.6.0 (5 Dec 2026, Turbo on = Speed MiniMax turbo)

RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, `--use-ck-attention`, models on an NVMe SSD and mostly in RAM from the job
before, 5 s clips (124 frames), Turbo on, one run each, 5 Dec 2026. Time = ComfyUI execution start to finish; VRAM = whole
GPU, highest `nvidia-smi` reading per second; RAM = the ComfyUI process. Every run went through ComfyUI's own frontend
export (the saved workflow loaded in the browser, `graphToPrompt`), with only file names and the settings in the table
changed.

| Run | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|
| T2V, Megapixels 0.9, RelayVSR 2x (default, 640x384 draft) | 1280x736, 124 frames, 24 fps, sound | 116.0 s | 11,669 MiB | 18.05 GB |
| the same + Frame interpolation 2x (H3 cached, RIFE only) | 1280x736, 247 frames, 48 fps, sound | +11.8 s | 10,778 MiB | 18.47 GB |
| T2V, Megapixels 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440, 124 frames, 24 fps, sound | 493.6 s | 11,916 MiB | 16.25 GB |
| T2V, Megapixels 0.4, Upscale Off | 864x480, 124 frames, 24 fps, sound | 170.3 s | 11,631 MiB | n/a |
| T2V, Megapixels 0.9, Upscale Off, Sparse attention on | 1280x736, 124 frames, 24 fps, sound | 338.1 s | 11,613 MiB | 12.38 GB |
| T2V, Megapixels 0.9, Upscale Off | 1280x736, 124 frames, 24 fps, sound | 418.6 s | 11,643 MiB | 13.13 GB |
| T2V, Megapixels 0.4, Upscale Full HD | 1952x1088, 124 frames, 24 fps, sound | 721.6 s | 11,680 MiB | 19.12 GB |
| I2V, square picture as first frame, 0.9, RelayVSR 2x | 960x960, 124 frames, 24 fps, sound | 112.8 s | 11,570 MiB | 18.45 GB |
| Last frame, 0.9, RelayVSR 2x | 1280x736, 124 frames, 24 fps, sound | 112.6 s | 11,600 MiB | 13.89 GB |
| First + last frame, 0.9, RelayVSR 2x | 1312x736, 124 frames, 24 fps, sound | 124.7 s | 11,600 MiB | 14.14 GB |
| R2V, 1 picture + Reference sound, 0.9, RelayVSR 2x | 1280x736, 124 frames, 24 fps, sound | 86.9 s | 11,628 MiB | 17.58 GB |
| R2V, 2 reference pictures, 0.9, RelayVSR 2x | 1280x736, 124 frames, 24 fps, sound | 82.0 s | 11,682 MiB | 20.87 GB |
| Multiframe, 3 guide frames, 0.9, RelayVSR 2x | 1280x736, 124 frames, 24 fps, sound | 87.3 s | 11,936 MiB | 17.73 GB |
| ControlNet pose, 0.9, RelayVSR 2x | 1280x736, 124 frames, 24 fps, sound | 204.4 s | 11,598 MiB | 21.26 GB |
| Extend a 5 s clip, 0.9, RelayVSR 2x | 1280x736, 124 frames, 24 fps, sound | 126.4 s | 11,609 MiB | 19.13 GB |

- **+11.8 s:** the H3 part came from ComfyUI's cache, so this is what Frame interpolation adds. The 48 fps clip has 247 frames (one 48th of a second shorter than 24 fps), with the same sound.
- **0.4, Upscale Off:** the first run after starting ComfyUI, so it includes reading the models from the SSD. Peak RAM n/a: the RAM reading was not working yet in that run.
- **First + last frame, 1312x736:** with a first frame the size follows that picture's shape (1368x768 here) at your Megapixels; Last frame alone uses the Aspect ratio (1280x736).
- **ControlNet, 204.4 s:** 87 s of it is reading the pose from all 124 frames of the dance video; the 4 H3 sampling steps took 38 s. The dancer follows the pose.
- **R2V + Reference sound:** the clip says the prompt's line ("This city never sleeps, and neither do I.").
- The fl2v turbo LoRA logs "ERROR lora ... adaln_proj ..." lines in every FL2VA run (see Troubleshooting); every time here includes them.

## Full HD
The same recipe and settings as my [H3 Relight](../h3-relight-12gb) workflow: H3 latent upscaler to short side 1088
(1952x1088 from the 864x480 draft, 1888x1088 from 1280x736), then 3 Regenerate-2K steps on H3 FL2VA from sigma 0.55
(sigmas 0.55, 0.4, 0.2, 0.0), CFG 1, euler, Comfy Kitchen attention on the refine model. The draft's sound is kept.
Works after every mode (the refine always uses the FL2VA model plus the Regenerate-2K LoRA). **Full HD: gentle refine
sigmas** on the node: a lower start keeps more of the draft. Your LoRAs and the ControlNet are not applied to the refine.
Full HD makes H3 work at your Megapixels (RelayVSR is off then).

## Extend with the clip's sound (v2.3.0)
Core `Add Guide for MiniMax H3` takes audio as well as frames. With **Extend: keep the clip's sound** on, the clip's last 0.9 s of sound go in with its last 22 frames. My test: a clip with music under its last seconds, extended with the switch on and off (same seed + prompt). The first 0.9 s of the new clip followed the music's loudness almost exactly with the switch on (envelope match 0.961), and not at all with it off (-0.016). After the join H3 makes new sound for your prompt in both cases: it did not keep the song going.

**Why not a "context loop"?** The long-video loop workflows going around use custom node packs (e.g. ComfyUI-MiniMaxH3-Context-Loop). Here a long video = Extend, again and again.

## Character swap (the 9th H3 mode) → its own workflow

MiniMax H3 can do nine things; eight are in this workflow. The ninth, a full character swap, runs on Viggle's H3 finetune
and needs the [comfyui-viggle-animate-h3](https://registry.comfy.org/nodes/comfyui-viggle-animate-h3) node pack plus
~22 GB of extra models. I decided to keep it separate so this workflow stays core ComfyUI nodes only:
**[Viggle-Animate (H3) · 12 GB](../viggle-animate-h3)** (tested on the same RTX 3060).

**Faster or smaller files:** see [Other H3 models to try](#other-h3-models-to-try) below. For references:
[which models can do them](#which-models-can-do-references-ref2va).

## Other H3 models to try

Since this workflow came out, more ways to run MiniMax H3 faster or in smaller files have appeared. I ran them all on the
same RTX 3060 for my comparison video. Same prompts, same seed, 5 s clips, models on an NVMe SSD, measured 2 to 4 Dec 2026.
Each range covers five prompts (fast motion, a spoken line, a rain walk, a neon sign, an animated fox). The highest
number in a range is usually the first run, which includes loading the model.

| Model | What it is | 864x480 | 1280x736 | How to run it | My verdict in the video |
|---|---|---|---|---|---|
| **H3 + turbo LoRA** (this workflow, Upscale Off) | the bar | 146.5 to 160.9 s | 388.0 to 403.0 s | this workflow | the best look at 480p and on close-up faces |
| **w6a8** | the same H3 in a smaller file: `minimax_h3_fl2va_pruned_w6a8.safetensors`, 16.0 GB instead of 21.0 | 147.6 to 152.5 s | 392.8 to 396.7 s | **this workflow:** pick it in **FL2VA model** ([downloads.md](downloads.md)) | usable: same quality, same speed, 5 GB less disk |
| **pi-H3, 4 steps** | Lakonik's 2.2 GB adapter on H3 | 74.8 to 78.1 s | 186.9 to 194.3 s | my [pi-H3 workflow](../pi-h3-12gb) (needs ComfyUI-piFlow) | from 720p up: close to H3 turbo in half the time |
| **pi-H3, 2 steps** | the same, 2 steps | 52.2 to 52.8 s | 103.4 to 117.5 s | my [pi-H3 workflow](../pi-h3-12gb) | the fastest; fine for text, fast motion blurs |
| **FastH3 V2** | FastVideo's 8-step distilled H3, 22.1 GB ([FastVideo/FastVideo-FastH3-Comfy](https://huggingface.co/FastVideo/FastVideo-FastH3-Comfy)) | 124.7 to 126.3 s | 290.1 to 292.0 s | ComfyUI's built-in FastH3 template (core nodes; text to video only) | usable: good on motion, faces look deep-fried |
| **FastH3 Trim** | FastH3 cut to 42 of 50 blocks: `fastvideo_fasth3_trim_8step_int8_convrot.safetensors`, 18.9 GB ([FastVideo/FastVideo-FastH3-Trim-Comfy](https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-Comfy)) | 107.4 to 112.1 s | 249.0 to 252.4 s | the same FastH3 template, with this file picked in the model loader | usable with limits: made for 8 GB cards (I ran it on the 12 GB card only); on 12 GB, V2 looks better |
| **H3-Tiny 17B** + turbo LoRA | H3 with parts cut out, 18.1 GB ([H3-Tiny/MiniMax-H3-Tiny-ComfyUI](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI)) | 204.0 to 223.0 s (2 Dec) | not run | the FL2VA model slot of this workflow (its authors have not tested it with the turbo LoRA) | slower than H3 turbo and close to last in every test; I stopped there |
| **Pika H3 Flex + Turbo LoRA** | Pika's reference adapter, 4 instead of 6 steps | R2V, two pictures: 85.1 s (official 6 steps: 133.7 s; this workflow's R2V on v2.5.0: 108.7 s) | | **Speed: Pika Flex Turbo** in this workflow (v2.7.0), or my [Pika H3 Flex workflow](../pika-h3-flex-i2v-12gb) | usable: faster, you lose a bit of quality |

**pi-H3 1.5 (newer than the video):** Lakonik released new pi-H3 1.5 adapters on 2 Dec 2026, the same size as 1.0.
Lakonik says they drift less from the start frame and flicker less, but need detailed prompts in MiniMax's format.
My [pi-H3](../pi-h3-12gb) workflow uses them from v1.2.0 on (needs ComfyUI-piFlow); on my RTX 3060 with the models on an NVMe SSD they ran as fast as 1.0.

**What I'd install (from the video):** at 480p stay on H3 turbo (this workflow). From 720p up, pi-H3 at 4 steps. Short
on disk: w6a8 in this workflow. An 8 GB card: FastH3 Trim.

**Why FastH3 V2 and Trim don't go in this workflow's model slot:** they are already distilled to 8 steps and need their
own settings (no turbo LoRA, `res_multistep`, shift 10 / 3, VSA sparse attention at 10 %). Here the turbo LoRA and this
workflow's sampler would go on top. ComfyUI's FastH3 template has the right settings; it makes text to video only (no
start picture).

**Smaller files didn't lower the peak on the 12 GB card:** every run in these tests peaked at 11.3 to 11.9 GB of VRAM and
15 to 23 GB of ComfyUI RAM, whatever the file size, because ComfyUI fills the card either way. And with v2.6.0's
**Upscale: RelayVSR 2x** (the default) this workflow makes 1280x736 in 116.0 s on the same card.

### Which models can do references (Ref2VA)

R2V, Multiframe and ControlNet run on H3's **Ref2VA** model, not on FL2VA. Most of the speed-ups above are FL2VA only and
take no references: pi-H3 (its adapters are trained on FL2VA), FastH3 V2 and Trim (text to video only) and H3-Tiny 17B
FL2VA. For references I ran these four: the same two pictures (a boy in a red suit and a mecha dragon), the same prompt
and seed, 864x480, 5 s, on the same RTX 3060, 2 and 4 Dec 2026.

| Model | Time | How to run it | What I saw |
|---|---|---|---|
| **H3 Ref2VA + ref2v turbo LoRA, 4 steps** (this workflow) | 108.7 s (v2.5.0, including loading the Ref2VA model) | this workflow, Mode R2V, Multiframe or ControlNet | kept the boy and the dragon |
| **Pika H3 Flex Ref2VA, 6 steps** | 133.7 s | **Speed: Pika Flex** in this workflow (v2.7.0), or my [Pika H3 Flex workflow](../pika-h3-flex-i2v-12gb) | kept both |
| **Pika H3 Flex Ref2VA + Turbo LoRA, 4 steps** | 85.1 s | **Speed: Pika Flex Turbo** in this workflow (v2.7.0), or the same Pika file | kept both; faster, you lose a bit of quality |
| **H3-Tiny 14B Ref2VA**: `minimax_h3_tiny_14b_okd_ref2va_int8_convrot.safetensors`, 15.1 GB ([H3-Tiny/MiniMax-H3-Tiny-ComfyUI](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI)) | 690.5 s at 50 steps, including loading the file | this workflow's **Ref2VA model** slot, Turbo off, steps set to 50 | kept both, but looked worse than this workflow, and took over 11 minutes |

All four kept the characters, so for references it comes down to time and disk. This workflow (v2.6.0) makes R2V at
1280x736 with RelayVSR 2x in 82.0 s with two references, 86.9 s with a reference sound (see "Measured on the RTX 3060" above).
At 864x480, Pika Flex with Turbo was the fastest above.

**Also made for references (I haven't run these):**
- **Ref2VA w6a8:** [`minimax_h3_ref2va_pruned_w6a8.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_w6a8.safetensors),
  16.0 GB instead of 21.0, for this workflow's **Ref2VA model** slot. Its FL2VA twin gave the same quality and speed as
  the int8 file (table above).
- **H3-Tiny 17B Ref2VA:** `minimax_h3_tiny_17b_ref2va_int8_convrot.safetensors` and a few-step
  `minimax_h3_tiny_17b_fewstep_ref2va_int8_convrot.safetensors`, 18.1 GB each
  ([H3-Tiny/MiniMax-H3-Tiny-ComfyUI](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI)).

## Overview
Built from the six official MiniMax H3 templates in ComfyUI 0.37.4. One node outside carries the settings; double-click it
to see the nodes inside, colour-coded (blue models, green inputs, purple prompt, orange sampling, yellow decode, grey
switches and size, cyan Upscale and frame interpolation). The Mode dropdown picks the model (FL2VA or Ref2VA), which
inputs are read, the ControlNet and the multiframe guides. Switch nodes are lazy, so only the model your mode needs is
loaded, and RelayVSR, Full HD, RIFE and Sol only run when you pick them. The Speed dropdown picks the LoRA and its
sampling: MiniMax turbo by default (8 steps FL2VA, 4 steps Ref2VA), Pika Flex (6 steps), Pika Flex Turbo (4 steps) or
none (20 steps); only the chosen LoRA loads. Length in seconds is turned into a valid H3 frame count for you (5 s = 124 frames).
**Your LoRAs:** two slots on the node (core LoRA loaders). Strength 0 = off, the file isn't even opened; pick your LoRA
and set a strength, it goes on the chosen H3 model on top of the Speed LoRA.

## Older measurements (RTX 3060)
v2.5.0, ComfyUI 0.47.0, 0.4 MP: T2V 152.0 s, R2V (two references) 108.7 s, start frame 169.8 s, T2V + Full HD 718.5 s
(1952x1088). v2.0.0 to v2.3.0, every mode at 0.4 MP: 2 min 10 s (R2V) to 4 min 59 s (ControlNet) from queue to finished;
at 0.9 MP without Upscale: 6 min 31 s (Multiframe) to 13 min 07 s (ControlNet). Details in [changelog.md](changelog.md).

## Required models
See [downloads.md](downloads.md): every file was read from the workflow `.json`.

## Required custom nodes
None - core ComfyUI **0.47+**: native MiniMax H3 (incl. H3 Latent Upscale With Model), RelayVSR (Conditioning, VSR
Decode), Frame Interpolation (RIFE), Model Sparse Attention, SDPose, RT-DETR, Switch / Custom Combo / Math Expression /
String Compare, Trim Audio Duration, Latent Upscale Model Loader, Manual Sigmas, Model Attention Backend.

## Get the models (one command)

```bash
python scripts/frizzy.py doctor minimax/h3-ultimate-12gb --comfy "C:/path/to/ComfyUI"
```

## Troubleshooting
- **ComfyUI logs "ERROR lora ... adaln_proj.linear.weight shape '[96768, 8]' is invalid":** the clip still gets made. The fl2v turbo
  v1.2 LoRA carries weights for the full model's 2688-wide adaln input; the pruned FL2VA files (int8 and w6a8) have an
  8-wide one, so ComfyUI skips those weights (51 of the 259 parts of the LoRA). In one test clip I saw little difference. Every v2.5.0 and v2.6.0 time above was measured with this message.
- **Faster attention:** start ComfyUI with `--use-sage-attention` (less VRAM). `--use-ck-attention` changes the image for the same seed.
- **"Invalid image file" / "Invalid video file" / "Invalid audio file" before it starts:** an input you are not using is un-bypassed. Bypass it (Ctrl+B).
- **Run stops at "Needs the First frame / Last frame / Video":** your mode uses that input and it is still bypassed.
- **Loaders are red for models you didn't download:** see "Downloaded only the T2V/I2V set?" above.
- **Loaders are red although you downloaded everything:** your models live in sub-folders (e.g. `diffusion_models/MiniMax-H3/`). Click each red loader and
  re-pick the file once.
- **Out of memory / very slow:** use Upscale RelayVSR 2x (H3 works at half size), close other apps; it needs ~17–22 GB
  of system RAM on top of the 12 GB GPU.
