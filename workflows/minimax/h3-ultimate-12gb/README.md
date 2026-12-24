# The_frizzy1 - MiniMax H3 Ultimate · 12 GB v3.1.0

<a href="https://www.youtube.com/watch?v=KJNksY9Ur3w&list=PLMztlpsP7Bgg"><img src="https://img.youtube.com/vi/KJNksY9Ur3w/mqdefault.jpg" width="640" alt="Watch the video"></a>

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Every local MiniMax H3 mode in one workflow, picked from a dropdown. Video with sound. **ComfyUI's own nodes only: nothing to install.**
> From v3.0.0 it is the same workflow as [MiniMax H3 Ultimate Max](../h3-ultimate-max-12gb), without the three node packs
> that one needs. So it now has **Loop**, **Better sound**, the **Model** dropdown and the new **Reference sound** switch.
> The video above shows an older version: the node has more rows now.

| | |
|---|---|
| **Model family** | MiniMax H3 FL2VA + Ref2VA (pruned int8) · LightX2V turbo LoRAs · Pika Flex / Flex Turbo LoRAs · RelayVSR 2x · RIFE 4.25 |
| **Modes** | T2V · I2V (first frame) · last frame · first + last frame · R2V (references, + sound reference) · Multiframe · ControlNet (pose) · Extend · all with sound |
| **Speed** | MiniMax turbo LoRA (8 steps, default) · Pika Flex (6) · Pika Flex Turbo (4) · None (20) |
| **Upscale** | RelayVSR 2x (default) · Off. Megapixels is always the size you get |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · ComfyUI **0.47+** · no node packs · 47.5 GB disk for the seven needed files, 79.4 GB for everything ([downloads.md](downloads.md)) |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.4 (`--use-ck-attention`) · models on an NVMe SSD, the text encoder on a second drive · Windows 11 · v3.1.0 on 24 Dec 2026 ([what ran](#new-in-v310)), the time table on 23 Dec 2026 with v3.0.0 |
| **License** | Workflow: MIT · MiniMax H3: [MiniMax H3 Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) (see below) · RelayVSR: Apache-2.0 |

## The licence (read this first)

The free MiniMax H3 Community License covers the world **except the European Union, the United Kingdom, South Korea
and the United States**. If you are in one of those, the licence says to contact MiniMax, and MiniMax now has a
**[License Request Form](https://platform.minimax.io/h3-license)** for those four places. It asks for your name, country, job
title, company, a business email, whether your business makes more than US$20 million a year, and five confirmations.
The page does not state a fee or how long a review takes.

Also in the licence: MiniMax "claims no rights over the Outputs you generate"; above US$20 million yearly revenue you
need written permission (api@minimax.io); you may not use H3 or its outputs to improve another AI model; and there is an
Acceptable Use Policy. This is a summary, not legal advice: read [the licence](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE).

## Quick start

1. **Update ComfyUI** to 0.47 or newer. Portable: `update/update_comfyui.bat`, or **Update ComfyUI** in the Manager. Restart.
2. **Download** the seven files marked "Always" in [downloads.md](downloads.md), 47.5 GB: that runs the way it opens. Get the others when you want that Speed, Mode or Model (all 17 together: 79.4 GB).
   - Put each file **directly in the folder in its row**, for example `ComfyUI/models/loras/`, not in a folder inside it, and **don't rename it**.
   - Press **R** in ComfyUI when the files are in. Put them on an SSD if you can.
3. **Load** `The_frizzy1_minimax-h3-ultimate-12gb_v3.1.0.json` and press **Run**: it makes a T2V with the default prompt,
   1280x736, 5 s, with sound. The video lands in `ComfyUI/output/video/H3_ultimate_00001_.mp4`.

ComfyUI can warn about missing models when you open it. If you have the files for your settings, close the warning and press Run.

## New in v3.1.0

- **A second Run with another Seed doesn't load the text encoder again.** As it opens on my RTX 3060: **148.4 s**, against 377.5 s in v3.0.0.
- **Loop reads the prompts of clip 2 and later in one go**, not one before every clip. ComfyUI still reads those again on every Run.
- New input **Reference video (<Video 1>)** for R2V. Off by default, and slow.
- The example prompt is the same rainy neon street as before, now with a spoken line and music.

Tested on 24 Dec 2026 with jobs sent by a script: as it opens, 160.2 s on the first run and 148.4 s with another seed. Loop, the other modes and the Reference video did not run on this file, and it was not opened in ComfyUI's own page. The same change ran in every mode except Ripple in [Ultimate Max v1.6.0](../h3-ultimate-max-12gb), on a 24 GB server card.

## New in v3.0.0

| New | What it does |
|---|---|
| **Loop** | a longer video out of several clips, in one Run. See [Loop](#loop-longer-videos) |
| **Better sound** (on) | normal H3 redoes the sound after the clip is made, so it is less metallic. The picture doesn't change |
| **Model** | Auto, FL2VA or Ref2VA. Only the file you choose is loaded, and you only need that one on disk |
| **Reference sound: put its own file on the video** (off) | see [below](#the-reference-sounds-own-file-on-the-video) |
| **MiniMax turbo: 8 steps in every mode** | R2V, Multiframe and ControlNet ran 4 steps before. They need a new LoRA file: `minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors` (2.0 GB) |
| **MiniMax turbo runs on `euler`** | it ran on `res_multistep` before |

**Gone:** the **Full HD** choice in Upscale. Set **Megapixels 2.0** instead: that is 1920x1088 (589.3 s for 5 s on my RTX 3060, with RelayVSR 2x). The latent upscaler and the Regenerate-2K LoRA are no longer needed.

**The same seed gives another clip than in v2.7.1**, because the sampler and the steps changed. v2.7.1 is in [`source/`](source), with [its README](source/README_v2.7.1.md) and every time I measured for it.

**Want pi-H3 (4 steps), Steppe 2x or Ripple?** That is [MiniMax H3 Ultimate Max](../h3-ultimate-max-12gb). It needs three node packs.

## Settings (on the node)

| Setting | Default | What it does |
|---|---|---|
| Mode | T2V | which of the 8 modes runs (see below) |
| Model | Auto | which H3 file is loaded: Auto (the Mode picks), FL2VA or Ref2VA |
| Prompt | rainy-street prompt in MiniMax's format | shot, soundscape, music ([MiniMax's guide](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)) |
| Length (s) | 5 | rounded up to H3's frame steps (5 s = 124 frames at 24 fps) |
| **Loop** | off | makes a longer video out of several clips in one run |
| Length of the whole video | 15 | only used with Loop on |
| Aspect ratio | 16:9 | the shape, unless a First frame sets it |
| Megapixels | 0.9 | the size you get: 0.4 = 864x480, 0.9 = 1280x736, 2.0 = 1920x1088 |
| Speed | MiniMax turbo | sets the LoRA, steps, schedule and sampler by itself |
| **Better sound** | on | normal H3 redoes the sound after the clip is made, without the speed LoRA, while it looks at the finished clip. Not needed with Speed None (that already is normal H3) |
| **Reference sound: put its own file on the video** | off | the saved video gets your Reference sound file as its sound |
| Seed | 42 | same seed, same clip |
| Guide 1-3 at (s) | 1.5 / 3 / 5 | Multiframe: when the video passes through each guide frame |
| Upscale | RelayVSR 2x | RelayVSR 2x = H3 at half size, RelayVSR doubles the frames · Off = H3 makes the full size itself. Both give the size you set in Megapixels |
| Frame interpolation 2x | off | RIFE 4.25, 24 → 48 fps (beta) |
| Sparse attention | off | ComfyUI's built-in Sol attention |
| Model files | | pick your own files from the list |
| Your LoRA 1 / 2 | strength 0 | your own LoRAs; strength 0 = off |

**Which Model?** For a first or last frame I recommend FL2VA. Ref2VA runs in the other modes too: try both with the same seed.

## The Reference sound's own file on the video

H3 never plays your **Reference sound** itself. It makes new sound that sounds like it, and that copy can come out metallic.

Turn on **Reference sound: put its own file on the video** and the saved video gets your file as its sound, untouched. H3 still hears the sound while it makes the clip.

- Switch on the **Reference sound** box first (Ctrl+B) and write `<Audio 1>` in the prompt. It works in R2V, Multiframe and ControlNet.
- Use a sound that is as long as the clip. A longer one is cut off at the end of the clip.
- Loop ignores this switch.
- It is off when you open the workflow.

**My test** (RTX 3060, ControlNet with a reference picture and a 3 s reference sound, same seed): switch off 225.4 s, on 175.0 s. The picture is the same, frame for frame. With it on, the sound of the video matches the file (waveform match 0.996 of 1); with it off, H3's own version matches at 0.748. A 3 s sound on a 2 s clip: the video is 2.33 s, its sound 2.33 s.

## Loop: longer videos

**Loop is off by default.** Turned on, it makes several clips in one run and puts them together.

1. Turn on **Loop**.
2. **Length of one clip**: 10 s if your card can do it, otherwise 5 s. Longer clips mean fewer joins, and fewer joins look better.
3. **Length of the whole video**: 20 s with 10 s clips = 2 clips. H3 only takes certain lengths, so it can be a few frames longer or shorter.
4. **A prompt for every clip**: put a line with `---` between them. Fewer prompts than clips: the last one repeats. No `---`: every clip gets the same prompt.

Every next clip starts from the last 22 frames and the sound of the clip before. Those 22 frames are cut out again, so nothing is in there twice. Your card only works on one clip at a time.

- The first frame and the guide frames are for the first clip, the last frame is for the last clip. References work in every clip.
- **Extend** works too: it goes on from your video. ControlNet ignores Loop.
- **Not perfect:** every clip is made from the one before, so small mistakes can add up.
- **Talking people:** I leave Upscale **Off**. With it on, the mouth and eyes can go wrong when they move.

In this workflow I ran Loop once: 2 clips of 3 s at Megapixels 0.4, 582.1 s. The long Loop videos (15 to 30 s) were made with Ultimate Max, which has the same Loop.

## Inputs and modes

**The purple boxes are the inputs.** They start **bypassed** (see-through purple), so a T2V runs right away.

**To use one:** click it, press **Ctrl+B** (it turns solid), then load your picture or video into it. Ctrl+B again switches it back off.

**Only switch on what your mode uses.** ComfyUI checks every switched-on input before a run, also when the mode never reads it. If your mode needs an input that is still bypassed, the run stops at a "Needs ..." node that names it, instead of quietly making a T2V.

**The inputs, top to bottom**
1. **First frame**: the picture the video starts on (I2V, First + last frame). The video takes the picture's shape: it is centre-cropped, never stretched.
2. **Last frame**: the picture the video ends on (Last frame, First + last frame).
3. **Reference 1**: a person, object or place to put in the video (R2V, Multiframe, ControlNet). Write `<Picture 1>` in the prompt where it belongs.
4. **Reference 2**: a second one, `<Picture 2>` in the prompt. Optional.
5. **Video**: ControlNet reads the pose of the person in it; Extend continues it.
6. **Guide frame 1, 2, 3**: Multiframe only. Pictures the video passes through, at the times set by **Guide 1-3 at (s)** on the node (1.5, 3 and 5 s to start with).
7. **Reference sound**: a voice or sound for H3 to take after (R2V, Multiframe, ControlNet). Write `<Audio 1>` in the prompt, e.g. `<Picture 1> says "..." in the voice of <Audio 1>`. It is a reference, not a soundtrack: H3 makes new sound that sounds like it. Optional. Want the file itself as the sound of the video? See [the Reference sound's own file](#the-reference-sounds-own-file-on-the-video).
8. **Reference video**: a short clip for H3 to look at, like a Reference picture that moves (R2V, Multiframe, ControlNet). Switch on **both** boxes: **Reference video** and **Reference video: frames + sound** under it. Write `<Video 1>` in the prompt. Keep it short (a few seconds, 24 fps): every second costs memory, and it is slow. Optional.

**The modes** (Mode dropdown on the node)

| Mode | You get | Switch on |
|---|---|---|
| T2V | a video from the prompt alone | nothing |
| I2V (first frame) | the video starts on your picture | First frame |
| Last frame | the video ends on your picture | Last frame |
| First + last frame | it goes from one picture to the other | First + Last frame |
| R2V (references) | your person, object or place in a new scene | Reference 1 (+ 2, + sound) |
| Multiframe | references plus pictures it passes through at set times | Guide frames (+ references) |
| ControlNet (pose) | the moves of the person in your video, in your prompt's look | Video (+ references) |
| Extend (continue a clip) | your clip, continued | Video |

**Extend:** the last 22 frames (~0.9 s) of your clip **and their sound** start the new clip, so the join doesn't jump. Set Aspect ratio to your clip's shape, and trim the first ~0.9 s when you join the clips. For a long video, load the result back in and extend again. **Extend: keep the clip's sound** off = H3 doesn't hear your clip and makes new sound, which often starts quiet.

**The output**
- **Result** (right of the node) plays the video and saves it as `ComfyUI/output/video/H3_ultimate_00001_.mp4` (the number counts up).
- **Size:** your **Megapixels** (sides on a 32 px grid) in the **Aspect ratio** shape, or in the First frame's shape. Every Upscale choice gives that size; with RelayVSR 2x, H3 works at half of it.
- **24 fps with sound** (48 fps with Frame interpolation). Length: **Length (s)** rounded up to H3's frame steps (5 s = 124 frames).

## Errors you might get

| You see | Fix |
|---|---|
| A red box (missing model) | one of the files isn't in its folder yet: see [downloads.md](downloads.md), then press **R** |
| The run stops with "Model in folder ... not found" | your Mode or Speed needs a file you don't have yet: the error names it, [downloads.md](downloads.md) has the link |
| Loaders are red although you have the files | your models are in folders inside the model folder (for example `diffusion_models/MiniMax-H3/`). Pick the file again in the **Model files** rows on the node |
| The run stops at a "Needs ..." node | your Mode needs an input that is still bypassed: click it, Ctrl+B |
| "Invalid image file" / "Invalid video file" / "Invalid audio file" before it starts | an input you are not using is switched on. Bypass it (Ctrl+B) |
| Your picture is ignored (I2V, R2V) | the prompt still describes something else, like the rain prompt it opens with: describe your picture in it |
| The sound is metallic | switch **Better sound** on (it is on when you open the workflow). With a Reference sound: turn on **Reference sound: put its own file on the video** |
| Red lines "ERROR lora ... adaln_proj" in the black ComfyUI window | the clip still gets made. ComfyUI skips a part of the MiniMax turbo LoRA, because it was made for the big H3 file |
| Out of memory | Megapixels 0.4, close other apps (the browser too), 32 GB RAM |
| Very slow first run | the first run loads 40+ GB of models; from a hard disk that takes much longer. Use an SSD |

## My RTX 3060 times (v3.0.0, 23 Dec 2026)

**v3.1.0, 24 Dec 2026: as it opens, 160.2 s on the first run and 148.4 s with another seed.** The table below is v3.0.0. Its "another seed" rows are slower than v3.1.0, because v3.0.0 loaded the text encoder again on every run. The other rows were not run again.

**v3.0.0 is slower than v2.7.1 as it opens: 377.5 s against 112.9 s for the same 5 s clip.** Two reasons. With the Loop part in the workflow, ComfyUI runs the text step again on every run, so the text encoder and then the video model are loaded again each time (in my log: 51 s and about 67 s). And Better sound, on by default, adds a second pass (247.8 s with it off). If you only make single clips and want the old speed, v2.7.1 is in [source/](source).

ComfyUI 0.47.4 with `--use-ck-attention`, RTX 3060 12 GB, 32 GB RAM. Speed MiniMax turbo, Upscale RelayVSR 2x and Better sound on, unless the row says something else. Every run came right after another one, so the times include loading whatever the run before didn't use. One run each.

| Run | Settings | You get | Time |
|---|---|---|---|
| **T2V as it opens**, first run after starting ComfyUI | MiniMax turbo, RelayVSR 2x, Megapixels 0.9, 5 s, Better sound on | 1280x736, 124 frames | 487.9 s |
| the same, another seed | same | 1280x736, 124 frames | 377.5 s |
| the same, **Better sound off** (two more runs, other seeds) | same, Better sound off | 1280x736, 124 frames | 247.8 s (396.4 s right after another workflow) |
| the same, Better sound on, third run | same | 1280x736, 124 frames | 362.6 s |
| **v2.7.1 as it opened**, same PC, same hour, for comparison | MiniMax turbo, RelayVSR 2x, Megapixels 0.9, 5 s | 1280x736, 124 frames | 112.9 s (157.0 s the run before) |
| **T2V at 1920x1088** (what Full HD was) | Megapixels 2.0, RelayVSR 2x, 5 s | 1920x1088, 124 frames | 589.3 s |
| I2V (first frame) | Megapixels 0.4, 3 s | 864x480, 73 frames | 282.1 s |
| Last frame | Megapixels 0.4, 3 s | 864x480, 73 frames | 281.3 s |
| First + last frame | Megapixels 0.4, 3 s | 864x480, 73 frames | 287.2 s |
| Extend | Megapixels 0.4, 3 s | 864x480, 73 frames | 252.8 s |
| T2V with **Loop**, 2 clips | Megapixels 0.4, clips of 3 s, whole video 6 s | 864x480, 158 frames | 582.1 s |
| T2V, Speed **Pika Flex** | Megapixels 0.4, 3 s | 864x480, 73 frames | 223.0 s |
| T2V, Speed **Pika Flex Turbo** | Megapixels 0.4, 3 s | 864x480, 73 frames | 218.3 s |
| T2V, Speed **None** (20 steps) | Megapixels 0.4, 3 s | 864x480, 73 frames | 155.3 s |
| T2V, Upscale **Off** + Frame interpolation + Sparse attention | Megapixels 0.4, 3 s | 864x480, 145 frames | 329.8 s |
| R2V + Reference sound | Megapixels 0.4, 3 s, first run on the Ref2VA model | 864x480, 73 frames | 122.4 s |
| R2V + Reference sound, **its own file on the video** | Megapixels 0.4, 2 s clip, 3 s sound | 864x480, 56 frames | 138.2 s |
| Multiframe, 3 guide frames | Megapixels 0.4, 3 s | 864x480, 73 frames | 140.8 s |
| ControlNet + Reference sound | Megapixels 0.4, 3 s | 864x480, 73 frames | 225.4 s |
| ControlNet + Reference sound, **its own file on the video** | Megapixels 0.4, 3 s | 864x480, 73 frames | 175.0 s |

Times for v2.7.1 and older: [source/README_v2.7.1.md](source/README_v2.7.1.md).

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
| **H3 Ref2VA + ref2v turbo LoRA, 4 steps** (this workflow up to v2.7.1; v3.0.0 runs 8 steps) | 108.7 s (v2.5.0, including loading the Ref2VA model) | this workflow, Mode R2V, Multiframe or ControlNet | kept the boy and the dragon |
| **Pika H3 Flex Ref2VA, 6 steps** | 133.7 s | **Speed: Pika Flex** in this workflow (v2.7.0), or my [Pika H3 Flex workflow](../pika-h3-flex-i2v-12gb) | kept both |
| **Pika H3 Flex Ref2VA + Turbo LoRA, 4 steps** | 85.1 s | **Speed: Pika Flex Turbo** in this workflow (v2.7.0), or the same Pika file | kept both; faster, you lose a bit of quality |
| **H3-Tiny 14B Ref2VA**: `minimax_h3_tiny_14b_okd_ref2va_int8_convrot.safetensors`, 15.1 GB ([H3-Tiny/MiniMax-H3-Tiny-ComfyUI](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI)) | 690.5 s at 50 steps, including loading the file | this workflow's **Ref2VA model** slot, Turbo off, steps set to 50 | kept both, but looked worse than this workflow, and took over 11 minutes |

All four kept the characters, so for references it comes down to time and disk. This workflow (v2.6.0) makes R2V at
1280x736 with RelayVSR 2x in 82.0 s with two references, 86.9 s with a reference sound (v2.6.0).
At 864x480, Pika Flex with Turbo was the fastest above.

**Also made for references (I haven't run these):**
- **Ref2VA w6a8:** [`minimax_h3_ref2va_pruned_w6a8.safetensors`](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_w6a8.safetensors),
  16.0 GB instead of 21.0, for this workflow's **Ref2VA model** slot. Its FL2VA twin gave the same quality and speed as
  the int8 file (table above).
- **H3-Tiny 17B Ref2VA:** `minimax_h3_tiny_17b_ref2va_int8_convrot.safetensors` and a few-step
  `minimax_h3_tiny_17b_fewstep_ref2va_int8_convrot.safetensors`, 18.1 GB each
  ([H3-Tiny/MiniMax-H3-Tiny-ComfyUI](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI)).

## Required custom nodes
None. ComfyUI **0.47+** has everything: MiniMax H3, RelayVSR, Frame Interpolation (RIFE), Model Sparse Attention, SDPose, RT-DETR, Start Loop / End Loop, Switch, Custom Combo, Math Expression.

## Get the models (one command)

```bash
python scripts/frizzy.py doctor minimax/h3-ultimate-12gb --comfy "C:/path/to/ComfyUI"
```
