# the_frizzy1 - MiniMax H3 Ultimate Max · 12 GB v1.6.0

<a href="https://www.youtube.com/watch?v=hwU46k3hIuQ"><img src="https://img.youtube.com/vi/hwU46k3hIuQ/mqdefault.jpg" width="640" alt="Watch the video"></a>

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Every MiniMax H3 mode in one workflow, plus **Steppe 2x** (a sharper upscaler) and **Ripple** (change something in a clip
> you already have). It opens on the settings I use: Lakonik's **pi-H3 1.5** in 4 steps + Steppe 2x, a 5 s clip with sound at
> 1280x736 (Megapixels 0.9; set 2.0 for 1920x1088). **Max uses three node packs: ComfyUI-piFlow, ComfyUI-Steppe and ComfyUI-WepeNerd.** Want no custom nodes at all?
> Use [MiniMax H3 Ultimate](../h3-ultimate-12gb).

| | |
|---|---|
| **Model family** | MiniMax H3 FL2VA + Ref2VA (pruned int8) · pi-H3 1.5 4-step / 2-step DWD adapters (Lakonik) · LightX2V turbo · Pika Flex / Flex Turbo LoRAs · Steppe H3 video upscaler 2x · Ripple LoRA (WepeNerd) · RelayVSR 2x · RIFE 4.25 |
| **Modes** | T2V · I2V (first frame) · last frame · first + last frame · R2V (references, + sound reference) · Multiframe · ControlNet (pose) · Extend · **Ripple (edit a clip)** · all with sound |
| **Speed** | pi-H3 4 steps (default) · pi-H3 2 steps · MiniMax turbo LoRA (8 steps) · Pika Flex (6) · Pika Flex Turbo (4) · None (20) |
| **Upscale** | Steppe 2x (default) · RelayVSR 2x (fastest) · Off. Megapixels is always the size you get |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · ComfyUI **0.49+** · **ComfyUI-piFlow 1.4.4+, ComfyUI-Steppe 1.4.1+, ComfyUI-WepeNerd** · 42.8 GB disk for the six needed files, 84.5 GB for everything ([downloads.md](downloads.md)) |
| **Tested on** | v1.6.0: a 24 GB server card · ComfyUI 0.49.3 · ComfyUI-piFlow 1.4.4 · ComfyUI-Steppe 2.0.0 · ComfyUI-WepeNerd 0.2.0 · 23 Dec 2026 ([what ran](#new-in-v160)). Older versions: RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.4 (`--use-ck-attention`) · models on an NVMe SSD · Windows 11 |
| **License** | Workflow: MIT · MiniMax H3, the pi-H3 adapters and the Steppe H3 video weights: [MiniMax H3 Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) (see below) · RelayVSR: Apache-2.0 · the ComfyUI-Steppe and ComfyUI-WepeNerd code: MIT |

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

1. **Update ComfyUI** to 0.49 or newer (v1.6.0 is tested on 0.49.3). Older ones don't have Spark attention and stop with an error. Portable: `update/update_comfyui.bat`, or **Update ComfyUI** in the Manager. Restart.
2. **Install the three node packs**: the first two are in the Manager (Extensions button → search → Install), the third one isn't. Then restart ComfyUI once.
   All three are needed, also if you never use Ripple: ComfyUI won't run a workflow with a missing node.
   - "piFlow": [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) **1.4.4 or newer** (older versions stop with an error on ComfyUI 0.49)
   - "Steppe": [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) **1.4.1 or newer** (the Manager calls it Steppe Latent Upscaler)
   - By hand: [ComfyUI-WepeNerd](https://github.com/WepeNerd/ComfyUI-WepeNerd) → **Code → Download ZIP** → right click the zip → **Extract all** → open the extracted folder and put the `ComfyUI-WepeNerd-main` folder that is **inside** it into `ComfyUI/custom_nodes/` (with the outer folder ComfyUI says IMPORT FAILED). It needs nothing that ComfyUI doesn't already have.

   Or `git clone` each link into `ComfyUI/custom_nodes`.
3. **Download** the six files marked "Always" in [downloads.md](downloads.md), 42.8 GB: that runs the way it opens. Get the others when you want that Speed, Mode or Upscale (all 21 together: 84.5 GB).
   - Put each file **directly in the folder in its row**, for example `ComfyUI/models/loras/`, not in a folder inside it, and **don't rename it**.
   - Press **R** in ComfyUI when the files are in. Put them on an SSD if you can.
   - "not found", but you do have the file? Then it's usually in a folder inside that folder, or it has another name.
4. **Load** `The_frizzy1_minimax-h3-ultimate-max-12gb_v1.6.0.json` and press **Run**: it makes a T2V with the default prompt,
   1280x736, 5 s, with sound. The video lands in `ComfyUI/output/video/H3_Ultimate_Max_00001_.mp4`.

## New in v1.6.0

- **Opens at Megapixels 0.9 (1280x736)**. The example prompt is the same rainy neon street as before, now with a spoken line and music. Set 2.0 for 1920x1088, as v1.5.0 opened.
- **A second Run with another Seed doesn't run the text encoder again** (Loop off).
- **Loop reads the prompts of clip 2 and later in one go**, not one before every clip. ComfyUI still reads those again on every Run.
- New input **Reference video (<Video 1>)** for R2V. Slow: 307.4 s for a 3 s test clip against about 50 s without it.
- **Sparse attention is Spark now.** It only does something when H3 itself makes a big picture (Upscale Off at about 0.9 Megapixels, or bigger).
- Needs **ComfyUI 0.49+** and **ComfyUI-piFlow 1.4.4+**.

**What was tested (23 Dec 2026).** On a 24 GB server card with ComfyUI 0.49.3, jobs sent with a script. These are that card's times. The RTX 3060 times are under the table.

| Run | You get | Time |
|---|---|---|
| T2V as it opens, 5 s | 1280x736, 124 frames | 86.7 s, then 80.6 s with another seed |
| the same, Better sound off | 1280x736 | 60.5 s |
| the same, MiniMax turbo (8 steps) | 1280x736 | 104.6 s |
| T2V, Upscale Off, 5 s (H3 makes 1280x736 itself) | 1280x736 | 170 s, with Spark 104 s (the picture changes) |
| T2V, Megapixels 2.0, Upscale Off, 5 s | 1920x1088 | 537 s |
| Loop, 2 clips of 3 s, Megapixels 0.4 | 864x480, 158 frames | 92.9 s, then 88.6 s with another seed |
| Loop, 3 clips of 3 s, Megapixels 0.4 | 864x480, 226 frames | 145.2 s |
| R2V with 2 pictures, 3 s, Megapixels 0.4 | 864x480, 73 frames | 50.2 s |
| the same + Reference video | 864x480 | 307.4 s |

Every mode except Ripple ran, and so did Loop with I2V, First + last and Extend. The three Upscale Off rows and the Reference video row are from earlier builds of v1.6.0; the rest is this file.

**RTX 3060 12 GB.** (24 Dec 2026, ComfyUI 0.47.4, started without `--use-ck-attention`, piFlow 1.4.3, Steppe 1.4.1, jobs sent with a script, one run each): as it opens, 5 s at 1280x736, 221.3 s on the first run and 185.0 s with another seed. Loop, 2 clips of 3 s at Megapixels 0.4: 161.2 s, 167.1 s with another seed. Highest VRAM reading: 11.7 GB of 12 GB. ComfyUI 0.47 has no Spark, so the switched-off Sparse attention node was set to Sol for these runs; the file as it is needs 0.49.

**Not tested:** the other modes on the RTX 3060, and the file was not opened in ComfyUI's own page. Ripple, RelayVSR 2x, pi-H3 2 steps, Pika Flex and Pika Flex Turbo did not run on the server. The server's VRAM reading (about 23.1 GB on every job) says nothing about 12 GB: ComfyUI 0.49 fills whatever card it gets.

## The best way to run it

**How it opens: Speed pi-H3 4 steps · Upscale Steppe 2x · Megapixels 0.9 (1280x736).**

On my RTX 3060 that size took 144 s on the first run and 118 s on the second, for 5 s (v1.3.0). **Megapixels 2.0 gives 1920x1088** and took 566.4 s for the same clip (v1.5.0, models already loaded). v1.6.0 itself has not run on the RTX 3060 yet: see [what was tested](#new-in-v160).

**12 s faster:** start ComfyUI with `--use-ck-attention` (right click `run_nvidia_gpu.bat` → Edit in Notepad, add it to the end of the first line, save, restart). That is what it saved on my RTX 3060. My times are with it on.

If you want something else:

| You want | Set |
|---|---|
| the fastest good clip | Megapixels 0.9, Upscale: RelayVSR 2x (softer hair and signs) |
| to test a prompt | Speed: pi-H3 2 steps + RelayVSR 2x (people in the background smear) |
| a Full HD clip, 1920x1088 | Megapixels 2.0 |
| a big clip, 2560x1440 | Megapixels 3.5, Upscale: Steppe 2x |
| H3 without an upscaler | Upscale: Off |
| the look of normal Ultimate | Speed: MiniMax turbo + RelayVSR 2x |
| a change in a clip you have | Mode: Ripple + the Ripple Clip box |

## Settings (on the Max node)

| Setting | Default | What it does |
|---|---|---|
| Mode | T2V | which of the 9 modes runs (see below) |
| Prompt | a woman in a yellow raincoat on a rainy neon street, in MiniMax's format (the scene of v1.5.0, now with a spoken line and music) | pi-H3 1.5 likes detailed prompts: shot, soundscape, music ([MiniMax's guide](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)) |
| Length (s) | 5 | rounded up to H3's frame steps (5 s = 124 frames at 24 fps) |
| Aspect ratio | 16:9 | the shape, unless a First frame sets it |
| Megapixels | 0.9 | the size you get: 0.9 = 1280x736, 2.0 = 1920x1088, 0.4 = 864x480 |
| Model | Auto | which H3 file is loaded: Auto (the Mode picks), FL2VA or Ref2VA. Only that file is loaded |
| Speed | pi-H3 4 steps | sets the LoRA or adapter, steps, schedule, sampler and decode by itself |
| **Better sound** | on | normal H3 redoes the sound after the clip is made, without the speed LoRA or adapter, while it looks at the finished clip, so the words stay on the lips. The picture doesn't change. About half a minute extra per 5 s clip (27 to 29 s on my RTX 3060). Not used in Ripple (that keeps your clip's own sound) and not needed with Speed None (that already is normal H3) |
| **Reference sound: put its own file on the video** | off | the saved video gets your Reference sound file as its sound, see [below](#the-reference-sounds-own-file-on-the-video) |
| Seed | 42 | same seed, same clip |
| Guide 1-3 at (s) | 1.5 / 3 / 5 | Multiframe: when the video passes through each guide frame |
| Upscale | Steppe 2x | Steppe 2x = H3 at half size, then Steppe doubles it before the decode · RelayVSR 2x = H3 at half size, RelayVSR doubles the frames (fastest) · Off = H3 makes the full size itself. All three give the size you set in Megapixels |
| **Loop** | off | makes a longer video out of several clips in one run, see [Loop](#loop-longer-videos) |
| Length of one clip / of the whole video | | only used with Loop on. The workflow works out the number of clips |
| Frame interpolation 2x | off | RIFE 4.25, 24 → 48 fps (beta) |
| Sparse attention | off | ComfyUI's built-in Spark attention: faster, and the picture changes a little. Compare with the same Seed |
| Model files | | pick your own files from the list. ComfyUI also warns about files you don't have: that's fine if your Mode, Speed and Upscale don't use them, just press Run |
| Your LoRA 1 / 2 | strength 0 | your own LoRAs; strength 0 = off |

pi-H3 **on the Ref2VA model is beta** (Auto uses it for R2V, Multiframe and ControlNet): piFlow's docs say the pi-H3
adapters are made for FL2VA.

**Which Model?** For a first or last frame I recommend FL2VA. Ref2VA runs in the other modes too: try both with the same seed.

## Other versions of the H3 model

The workflow opens with the two official pruned int8 files. Other H3 files load the same way:

1. Put the `.safetensors` file in `ComfyUI/models/diffusion_models/` and press **R**.
2. On the Max node, pick it under **FL2VA model** (T2V, I2V, last frame, Extend, Ripple) or **Ref2VA model** (R2V, Multiframe, ControlNet).
3. Press Run. Nothing else changes.

A file made from the Ref2VA model goes in **Ref2VA model**, one made from FL2VA in **FL2VA model**. A file that does both can go in both.

**Smaller or bigger official files** ([Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/diffusion_models), one each for FL2VA and Ref2VA):

| File ending | Size | Note |
|---|---|---|
| `_pruned_int8_convrot` | 20.97 GB | what the workflow opens with |
| `_pruned_w6a8` | 15.98 GB | smaller. On my RTX 3060 the FL2VA one took 143.8 s / 120.7 s, the same as int8 (144.1 s / 118.3 s) |
| `_pruned_fp8_scaled` | 20.96 GB | Comfy-Org's page says to use it only if int8 doesn't run on your PC |
| `_int8_convrot` (not pruned) | 34.04 GB | not tested by me |
| `_pruned_bf16` | 40.23 GB | not tested by me |
| `_bf16` | 66.28 GB | not tested by me |

**Files from other people.** I list them so you know they exist. What they do better is what their makers say, I haven't tested it in Max unless it says so.

| File | Size | What its maker says |
|---|---|---|
| [Kijai `minimax_h3_fl2va_pruned_w4a8_mixed`](https://huggingface.co/Kijai/MiniMax-H3-experimental) | 12.54 GB | the smallest FL2VA file that loads without extra nodes |
| [Singularity V3](https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3) (Ref2VA) | 20.97 GB | better motion, camera work and references. I use it in [H3 Singularity Swap](../h3-singularity-swap-12gb) |

Good to know:

- **Speed.** The pi-H3 adapters are made for the official FL2VA model. On a changed model they are untested: if the picture looks wrong, try **Speed: MiniMax turbo** or **None**.
- **Files with a turbo LoRA already built in** (for example [MATLOWAI fused turbo](https://huggingface.co/MATLOWAI/minimax-h3-fused-turbo-int8-convrot), 20.98 GB) need their own number of steps. Max sets the steps from **Speed** and has no box for that, so those files fit a plain ComfyUI workflow better.
- **GGUF files** ([unsloth](https://huggingface.co/unsloth/MiniMax-H3-GGUF), [Abiray](https://huggingface.co/Abiray/MiniMax-H3-Pruned-GGUF)) don't show up in the list: they need the ComfyUI-GGUF node pack and its own loader, and Max doesn't use that.
- Every one of these is still MiniMax H3, so the [licence](#the-licence-read-this-first) is the same.

## Loop: longer videos

**Loop is off by default.** Turned on, it makes several clips in one run and puts them together.

1. Turn on **Loop**.
2. **Length of one clip**: 10 s if your card can do it (on my RTX 3060 it runs at Megapixels 0.9), otherwise 5 s. Longer clips mean fewer joins, and fewer joins look better.
3. **Length of the whole video**: 20 s with 10 s clips = 2 clips. H3 only takes certain lengths, so it can be a few frames longer or shorter.
4. **A prompt for every clip**: put a line with `---` between them. Fewer prompts than clips: the last one repeats. No `---`: every clip gets the same prompt.

Every next clip starts from the last 22 frames and the sound of the clip before. Those 22 frames are cut out again, so nothing is in there twice. Your card only works on one clip at a time.

- The first frame and the guide frames are for the first clip, the last frame is for the last clip. References work in every clip.
- **Extend** works too: it goes on from your video. ControlNet and Ripple ignore Loop.
- You get the video when the last clip is done. For a very long one, check a shorter one first and go on from it with Extend + Loop.
- **Not perfect:** every clip is made from the one before, so small mistakes can add up. In my test the face got a bit harsher with every join.
- **Talking people:** I leave Upscale **Off**. With it on, the mouth and eyes can go wrong when they move.

**Time on my RTX 3060:** 20 s as 2 clips of 10 s, I2V, MiniMax turbo (8 steps), Megapixels 0.9, Upscale Off: about 47 minutes. The longest video I made with it is 30 s.

## The Reference sound's own file on the video

New in v1.5.0, off by default. H3 never plays your **Reference sound** itself. It makes new sound that sounds like it, and that copy can come out metallic.

Turn on **Reference sound: put its own file on the video** and the saved video gets your file as its sound, untouched. H3 still hears the sound while it makes the clip.

- Switch on the **Reference sound** box first (Ctrl+B) and write `<Audio 1>` in the prompt. It works in R2V, Multiframe and ControlNet.
- Use a sound that is as long as the clip. A longer one is cut off at the end of the clip.
- Loop ignores this switch.

**My test** (RTX 3060, ControlNet with a reference picture and a 3 s reference sound, MiniMax turbo, same seed): switch off 176.2 s, on 201.5 s. The picture is the same, frame for frame. With it on, the sound of the video matches the file (waveform match 0.996 of 1); with it off, H3's own version matches at 0.748.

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
7. **Reference sound**: a voice or sound for H3 to take after (R2V, Multiframe, ControlNet). Write `<Audio 1>` in the prompt, e.g. `<Picture 1> says "..." in the voice of <Audio 1>`. It is a reference, not a soundtrack: H3 makes new sound that sounds like it. Optional.
8. **Reference video**: two boxes, switch on both. A clip whose motion or look H3 should take after (R2V, Multiframe, ControlNet). Write `<Video 1>` in the prompt. New in v1.6.0.
9. **Ripple Clip**: Ripple only. Load a clip, pick the shot, **Download frame**, edit that frame in any image editor or model, put it back with the button beside it. It has its own size and length (0.25 MP, up to 107 frames to start with).

**The modes** (Mode dropdown on the node)

| Mode | You get | Switch on |
|---|---|---|
| T2V | a video from the prompt alone | nothing |
| I2V (first frame) | the video starts on your picture | First frame |
| Last frame | the video ends on your picture | Last frame |
| First + last frame | it goes from one picture to the other | First + Last frame |
| R2V (references) | your person, object or place in a new scene | Reference 1 (+ 2, + sound, + video) |
| Multiframe | references plus pictures it passes through at set times | Guide frames (+ references) |
| ControlNet (pose) | the moves of the person in your video, in your prompt's look | Video (+ references) |
| Extend (continue a clip) | your clip, continued | Video |
| Ripple (edit a clip) | your clip with the change from your edited frame in the whole shot | Ripple Clip |

**Extend:** the last 22 frames (~0.9 s) of your clip **and their sound** start the new clip, so the join doesn't jump. Set Aspect ratio to your clip's shape, and trim the first ~0.9 s when you join the clips. For a long video, load the result back in and extend again. **Extend: keep the clip's sound** off = H3 doesn't hear your clip and makes new sound, which often starts quiet.

**Ripple:** the Prompt, Speed, Length, Megapixels and Aspect ratio on the node are not used: Ripple runs its own 6 steps and takes size and length from the Ripple Clip. The clip keeps its own sound. Upscale RelayVSR 2x or Steppe 2x doubles the Ripple Clip's size.

**The output**
- **Result** (right of the node) plays the video and saves it as `ComfyUI/output/video/H3_Ultimate_Max_00001_.mp4` (the number counts up).
- **Size:** your **Megapixels** (sides on a 32 px grid) in the **Aspect ratio** shape, or in the First frame's shape. Every Upscale choice gives that size; with Steppe 2x or RelayVSR 2x, H3 works at half of it.
- **24 fps with sound** (48 fps with Frame interpolation). Length: **Length (s)** rounded up to H3's frame steps (5 s = 124 frames).

## Errors you might get

| You see | Fix |
|---|---|
| Missing node types when you load the workflow | one of the three node packs isn't installed, or ComfyUI wasn't restarted after installing it (View details names the pack) |
| "IMPORT FAILED" behind ComfyUI-WepeNerd-main | you moved the outer folder of the zip: the one that has to be in `custom_nodes` is the folder inside it |
| A red box (missing model) | one of the starter files isn't in its folder yet: see [downloads.md](downloads.md), then press **R** |
| The run stops with "Model in folder ... not found" | your Mode, Speed or Upscale needs a file you don't have yet: the error names it, [downloads.md](downloads.md) has the link |
| The run stops at a "Needs ..." node | your Mode needs an input that is still bypassed: click it, Ctrl+B |
| Your picture is ignored (I2V, R2V) | the prompt still describes something else, like the rain prompt it opens with: describe your picture in it |
| An error from the pi-H3 adapter or the sampler | update ComfyUI-piFlow to 1.4.4 or newer |
| An error from BlockSparseAttention when you load or run | update ComfyUI to 0.49 or newer |
| **NaN** or `custom` in a "length" box, or `Failed to convert an input value to INT: length, custom` | another node pack on your PC changes every box called "length". Get v1.4.1 or newer: there it can't stop the workflow anymore |
| The sound is metallic | switch **Better sound** on (it is on when you open the workflow). With a Reference sound: turn on **Reference sound: put its own file on the video** |
| Out of memory | Megapixels 0.9 or 0.4, close other apps (the browser too), 32 GB RAM |
| Very slow first run | the first run loads 40+ GB of models; from a hard disk that takes much longer. Use an SSD |

## My RTX 3060 times

**Max v1.3.0 (16 Dec 2026)**, ComfyUI 0.47.4, 5 s, models on an NVMe SSD (first run / again with another seed):

| Run | You get | Better sound on | Better sound off |
|---|---|---|---|
| **T2V, pi-H3 4 steps, Steppe 2x, Megapixels 0.9** | 1280x736 | **144.1 s / 118.3 s** | 89.8 s (second run) |
| I2V, pi-H3 4 steps, RelayVSR 2x | 1280x736 | 102.3 s / 80.4 s | 52.1 s (second run) |
| I2V, pi-H3 4 steps, Steppe 2x | 1280x736 | 145.4 s / 121.2 s | 93.1 s (second run) |
| I2V, pi-H3 4 steps, Upscale Off | 1280x736 | 249.2 s (first run) | 196.9 s (second run) |
| T2V, pi-H3 4 steps, Steppe 2x, **w6a8** FL2VA file | 1280x736 | 143.8 s / 120.7 s | |
| I2V, MiniMax turbo, Steppe 2x | 1920x1088 | 347.1 s / 320.5 s | 314.1 s / 293.4 s |
| the same + Sparse attention (the picture changes a little) | 1920x1088 | 313.5 s (second run) | |
| the same + Frame interpolation | 1920x1088, 48 fps | 342.7 s (second run) | |
| I2V, MiniMax turbo, Upscale Off | 1920x1088 | 1563.9 s, about 26 minutes | |

All the times below are from before Better sound, so they are the times with the switch **off**.

**Max v1.1.0 on ComfyUI 0.47.4 (15 Dec 2026)**, 5 s, Megapixels 0.9, pi-H3 4 steps, models on an NVMe SSD. Two times = first run /
again with another seed. "First run" is the first job after starting ComfyUI or after changing the mode, size or Speed.

| Run | You get | Time |
|---|---|---|
| **T2V, Steppe 2x** | 1280x736 | **122.2 s / 94.0 s** |
| T2V, RelayVSR 2x | 1280x736 | 79.6 s / 53.4 s |
| I2V, pi-H3 **2 steps**, RelayVSR 2x | 1280x736 | 70.0 s (first run) |
| I2V, **MiniMax turbo**, RelayVSR 2x | 1280x736 | 101.4 s (first run) |
| I2V, **Pika Flex**, RelayVSR 2x | 1280x736 | 106.5 s (first run) |
| I2V, **Pika Flex Turbo**, RelayVSR 2x | 1280x736 | 83.6 s (first run) |
| I2V, Steppe 2x | 1280x736 | 104.4 s / 91.9 s |
| I2V, RelayVSR 2x | 1280x736 | 76.2 s / 55.1 s |
| I2V, Upscale Off | 1280x736 | 210.4 s / 196.8 s |
| I2V, **Steppe 2x on top** (v1.2.0 and older) | 2560x1472 | 441.8 s |
| I2V, Steppe 2x + Frame interpolation | 1280x736, 48 fps | 125.5 s |
| Last frame, Steppe 2x | 1280x736 | 109.4 s |
| First + last frame, Steppe 2x | 1312x736 | 117.3 s |
| R2V, 2 reference pictures, Steppe 2x (pi-H3: beta) | 1280x736 | 121.6 s / 99.7 s |
| Multiframe, 3 guide frames, Steppe 2x (pi-H3: beta) | 1280x736 | 107.8 s |
| ControlNet (pose) + 1 reference, Steppe 2x (pi-H3: beta) | 1280x736 | 239.1 s / 123.8 s |
| Extend a 5 s clip, Steppe 2x | 1280x736 | 117.9 s |
| **Ripple**, 0.25 MP, 107 frames | 658x378 | 147.6 s / 111.4 s |
| **Ripple**, 0.25 MP + Steppe 2x, 107 frames | 1316x756 | 188.3 s |

**Every mode on both models (v1.2.0's Model dropdown)**, same PC and day, pi-H3 4 steps (Ripple: Pika Flex), Steppe 2x, seed 42, one run each in this order. The mode changes every time, so nothing is a warm second run:

| Mode | FL2VA | Ref2VA |
|---|---|---|
| T2V | 112.1 s | 110.3 s |
| I2V | 118.5 s | 109.0 s |
| Last frame | 107.0 s | 109.1 s |
| First + last frame | 110.6 s | 123.6 s |
| Extend a 5 s clip | 117.5 s | 117.7 s |
| Ripple, 0.25 MP, 107 frames | 184.3 s | 149.4 s |
| R2V, 1 reference picture | 107.1 s | 106.8 s |
| Multiframe, 3 guide frames | 108.6 s | 106.5 s |
| ControlNet (pose) + 1 reference | 230.0 s | 226.9 s |

**MiniMax turbo with v1.2.0's sampler (euler)**, same PC and day, 5 s, Megapixels 0.9, seed 42, one run each:

| Run | You get | Time |
|---|---|---|
| R2V, 1 reference picture, 4 steps, Steppe 2x | 1280x736 | 96.7 s |
| R2V, 1 reference picture, 4 steps, Upscale Off | 1280x736 | 229.2 s |
| T2V, 8 steps, Steppe 2x | 1280x736 | 126.3 s and 125.7 s (two prompts) |

Peak VRAM 11.6 to 11.9 GB, peak RAM of ComfyUI 14 to 22 GB. Speed None (20 steps) and Sparse attention were not run again on v1.1.0.
Full HD (v1.2.0 and older) was only run with a 1 s clip on v1.1.0; a 5 s clip took 783.5 s on v1.0.0.

<details><summary>Older times (v1.0.0, all with RelayVSR 2x or Off)</summary>

**Max v1.0.0 on ComfyUI 0.47.4 (8 Dec 2026)**, 5 s T2V, models on an NVMe SSD, in the order they ran (first run =
first job after starting ComfyUI or after changing size / Speed):

| Run | You get | Time |
|---|---|---|
| pi-H3 4 steps, 0.9, RelayVSR 2x (v1.0.0's default) | 1280x736 | 96.0 s first run · 56.0 s second run |
| pi-H3 2 steps, 0.9, RelayVSR 2x | 1280x736 | 46.1 s · 45.8 s |
| pi-H3 4 steps, 0.4, Upscale Off | 864x480 | 88.4 s (first at this size) |
| pi-H3 2 steps, 0.4, Upscale Off | 864x480 | 62.1 s (first at this size) |
| MiniMax turbo, 0.9, RelayVSR 2x | 1280x736 | 198.7 s (first run with that LoRA) · 98.9 s warm |

Peak VRAM 11.6 GB, peak RAM of ComfyUI 12 to 21 GB. Every output: 124 frames, 24 fps, sound.

**The other modes on ComfyUI 0.47.4 (9 Dec 2026)**, Megapixels 0.9, RelayVSR 2x, 5 s, in this order after a fresh
start (two times = first run / again with another seed):

| Run | You get | pi-H3 4 steps | pi-H3 2 steps |
|---|---|---|---|
| I2V, a 16:9 picture as first frame | 1312x736 | 91.9 s (first job after start) / 65.9 s | 52.6 s |
| R2V, 2 reference pictures (pi-H3: beta) | 1280x736 | 79.7 s / 56.5 s | 48.5 s |
| Multiframe, 3 guide frames (pi-H3: beta) | 1280x736 | 66.7 s / 55.5 s | 40.2 s |
| ControlNet (pose) + 1 reference (pi-H3: beta) | 1280x736 | 193.5 s (pose model loads) / 90.3 s | 67.4 s |
| Extend a 5 s clip | 1280x736 | 86.5 s / 58.9 s | 47.0 s |

Peak VRAM 11.6 GB, peak RAM of ComfyUI 17 to 24 GB. Last frame and First + last frame were not run again on 0.47.4.

**Every mode, as the beta on ComfyUI 0.47.0 (6 Dec 2026)** (same graph; two times = first run / again with another seed;
(U) = run on MiniMax H3 Ultimate v2.7.0, same nodes for that Speed):

| Run | You get | pi-H3 4 steps | pi-H3 2 steps | MiniMax turbo | Pika Flex | Pika Flex Turbo |
|---|---|---|---|---|---|---|
| T2V, Megapixels 0.9, RelayVSR 2x (v1.0.0's default) | 1280x736 | 79.4 s / 58.8 s | 62.1 s / 39.4 s | 113.3 s | 79.9 s | 62.4 s |
| T2V, Megapixels 0.4, Upscale Off | 864x480 | 82.5 s / 61.1 s | 45.6 s / 33.8 s | 154.1 s | 113.0 s | 81.6 s |
| I2V, a square picture as first frame, 0.9, RelayVSR 2x | 960x960 | 88.4 s / 57.9 s | 68.6 s / 43.6 s | 112.3 s | 81.0 s | 63.7 s |
| I2V, a square picture as first frame, 0.4, Upscale Off | 640x640 | 78.1 s | 38.1 s | 144.7 s | 110.0 s | 76.5 s |
| Last frame, 0.9, RelayVSR 2x | 1280x736 | 89.9 s / 59.7 s | 51.0 s | 119.4 s / 100.1 s (U) | 83.1 s (U) | 63.9 s (U) |
| First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x | 1312x736 | 82.3 s / 64.6 s | 56.0 s | 126.2 s / 113.9 s (U) | 93.3 s (U) | 72.9 s (U) |
| R2V, 2 reference pictures, 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 91.0 s / 65.1 s | 50.5 s / 42.8 s | 83.3 s / 68.1 s (U) | 101.0 s | 66.8 s / 67.1 s (U) |
| Multiframe, 3 guide frames, 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 67.9 s / 59.6 s | 43.3 s | 79.8 s / 67.1 s (U) | 84.9 s (U) | 65.6 s (U) |
| ControlNet (pose), 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 205.7 s / 81.4 s | 70.5 s | 203.9 s / 90.9 s (U) | 110.2 s (U) | 89.2 s (U) |
| Extend a 5 s clip, 0.9, RelayVSR 2x | 1280x736 | 76.7 s / 62.4 s | 57.5 s | 145.1 s / 111.3 s (U) | 89.8 s (U) | 68.8 s (U) |

</details>

