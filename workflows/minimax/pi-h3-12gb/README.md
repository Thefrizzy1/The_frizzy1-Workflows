# The_frizzy1 - pi-H3 (2 or 4 steps) · 12 GB v1.2.0

<a href="https://www.youtube.com/watch?v=eB1tKTlqeFE"><img src="https://img.youtube.com/vi/eB1tKTlqeFE/mqdefault.jpg" width="640" alt="Watch the video"></a>

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> MiniMax H3 video **with sound in 2 or 4 steps**: text to video, or from a start frame, an end frame or both. Lakonik's
> pi-H3 DWD adapter predicts the video frames directly, so there is no VAE decode. New in v1.2.0: Lakonik's **pi-H3 1.5**
> adapters (2 Dec 2026), which want **detailed prompts** in MiniMax's format. **Upscale with RelayVSR 2x** is a switch on
> the node, and Megapixels stays the size you get.

| | |
|---|---|
| **Model family** | MiniMax H3 FL2VA (pruned int8) + pi-H3 **1.5** 2-step or 4-step DWD adapter (Lakonik, 2 Dec 2026) |
| **Tasks** | T2V · I2V (start frame) · last frame · first + last frame · all with sound · Upscale with RelayVSR 2x |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · ComfyUI **0.47+** · 1 custom node pack ([ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow)) · 47.6 GB disk (+2.2 GB for 4 steps) |
| **Tested on** | RTX 3060 12 GB · Ryzen 5 5600X · 32 GB RAM · ComfyUI 0.47.0 (`--use-ck-attention`) · Windows 11 · v1.2.0 on 6 Dec 2026 |
| **Hugging Face** | [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) · [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) |
| **License** | Workflow: MIT · MiniMax H3 and the pi-H3 adapters: MiniMax H3 Community License (does **not** cover use in the EU, the UK, South Korea or the USA) · RelayVSR: Apache-2.0 |

## Beta: v2.0.1-beta, every H3 mode with pi-H3 (6 Dec 2026)

**[The_frizzy1_pi-h3-12gb_v2.0.1-beta.json](The_frizzy1_pi-h3-12gb_v2.0.1-beta.json)** is my [MiniMax H3 Ultimate](../h3-ultimate-12gb) workflow with pi-H3 as its speed: every mode
(T2V, I2V, last frame, first + last frame, R2V, Multiframe, ControlNet, Extend), **Upscale** (Off / RelayVSR 2x /
Full HD), **Frame interpolation 2x** (RIFE, beta), and one **Speed** dropdown in place of Ultimate's Turbo switch:
**pi-H3 4 steps** (default), pi-H3 2 steps, MiniMax turbo, Pika Flex (6 steps), Pika Flex Turbo (4 steps), none (20
steps). Each choice sets up its own LoRA or adapter, shift, schedule, sampler and decode, and only its own files load.

- **Tested on 6 Dec 2026** on my RTX 3060: every mode with pi-H3 4 and 2 steps, and the other choices in the table below. Every output had 124 frames, 24 fps, sound and the size in the table.
- **Same video as the stable files** (every frame and the sound, same seed): pi-H3 4 and 2 steps gave the same video as [v1.2.0](The_frizzy1_pi-h3-12gb_v1.2.0.json) (T2V at 0.4 Upscale Off and at 0.9 RelayVSR 2x). MiniMax turbo and the Pika choices gave the same video as [MiniMax H3 Ultimate v2.7.0](../h3-ultimate-12gb): T2V 0.9 RelayVSR 2x (MiniMax turbo, Pika Flex, Pika Flex Turbo); T2V 0.4 Upscale Off (MiniMax turbo, Pika Flex, Pika Flex Turbo); I2V 0.9 RelayVSR 2x (MiniMax turbo, Pika Flex, Pika Flex Turbo); R2V 0.9 RelayVSR 2x (Pika Flex).
- **Needs ComfyUI-piFlow**, like v1.2.0. Want no custom nodes at all? Use [MiniMax H3 Ultimate](../h3-ultimate-12gb).
- **pi-H3 on R2V, Multiframe and ControlNet is beta:** those modes run on H3's Ref2VA model, and piFlow's docs say the
  pi-H3 adapters are made for the FL2VA model.
- **The stable, tested pi-H3 is v1.2.0** below: [The_frizzy1_pi-h3-12gb_v1.2.0.json](The_frizzy1_pi-h3-12gb_v1.2.0.json).
- Extra files for the beta (Ref2VA model, turbo and Pika LoRAs, ControlNet, Full HD, RIFE): [downloads.md](downloads.md#beta-v201-beta-the-extra-files).

<p align="center"><img src="samples/workflow-beta.png" width="96%" alt="pi-H3 v2.0.0-beta: How to use, Downloads and Inputs notes, the input boxes, the pi-H3 beta node with the Speed dropdown, Result"></p>

**My RTX 3060 times** (12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0 with `--use-ck-attention`, models on an NVMe SSD, 5 s clips, frontend export). Tested 6 Dec 2026. Two times = the first run of that setting / the same setting again with another seed. (U) = run on MiniMax H3 Ultimate v2.7.0, which has the same nodes for that Speed.

| Run | You get | pi-H3 4 steps | pi-H3 2 steps | MiniMax turbo | Pika Flex | Pika Flex Turbo |
|---|---|---|---|---|---|---|
| T2V, Megapixels 0.9, RelayVSR 2x (the default) | 1280x736 | 79.4 s / 58.8 s | 62.1 s / 39.4 s | 113.3 s | 79.9 s | 62.4 s |
| T2V, Megapixels 0.4, Upscale Off | 864x480 | 82.5 s / 61.1 s | 45.6 s / 33.8 s | 154.1 s | 113.0 s | 81.6 s |
| I2V, a square picture as first frame, 0.9, RelayVSR 2x | 960x960 | 88.4 s / 57.9 s | 68.6 s / 43.6 s | 112.3 s | 81.0 s | 63.7 s |
| I2V, a square picture as first frame, 0.4, Upscale Off | 640x640 | 78.1 s | 38.1 s | 144.7 s | 110.0 s | 76.5 s |
| Last frame, 0.9, RelayVSR 2x | 1280x736 | 89.9 s / 59.7 s | 51.0 s | 119.4 s / 100.1 s (U) | 83.1 s (U) | 63.9 s (U) |
| First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x | 1312x736 | 82.3 s / 64.6 s | 56.0 s | 126.2 s / 113.9 s (U) | 93.3 s (U) | 72.9 s (U) |
| R2V, 2 reference pictures, 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 91.0 s / 65.1 s | 50.5 s / 42.8 s | 83.3 s / 68.1 s (U) | 101.0 s | 66.8 s / 67.1 s (U) |
| Multiframe, 3 guide frames, 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 67.9 s / 59.6 s | 43.3 s | 79.8 s / 67.1 s (U) | 84.9 s (U) | 65.6 s (U) |
| ControlNet (pose), 0.9, RelayVSR 2x (pi-H3: beta) | 1280x736 | 205.7 s / 81.4 s | 70.5 s | 203.9 s / 90.9 s (U) | 110.2 s (U) | 89.2 s (U) |
| Extend a 5 s clip, 0.9, RelayVSR 2x | 1280x736 | 76.7 s / 62.4 s | 57.5 s | 145.1 s / 111.3 s (U) | 89.8 s (U) | 68.8 s (U) |

- **R2V with pi-H3 (beta) next to Ultimate's MiniMax turbo, same size:** 1280x736 (0.9, RelayVSR 2x): pi-H3 4 steps 91.0 s / 65.1 s, 2 steps 50.5 s / 42.8 s, MiniMax turbo 83.3 s / 68.1 s. 864x480 (0.4, Upscale Off): pi-H3 4 steps 89.6 s / 72.3 s, 2 steps 41.3 s / 40.3 s, MiniMax turbo 105.0 s.
- **ControlNet:** the first run (205.7 s) includes reading the pose from all 124 frames of the video; the runs after it took the pose from ComfyUI's cache (the same video).

## pi-H3 1.5 (new in v1.2.0)

What Lakonik says about 1.5 ([ComfyUI-piFlow docs](https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md)):
the video drifts much less from the start frame, it flickers less, and overall quality is higher, **but it is more
sensitive to the prompt**: detailed prompts in MiniMax's own format work best, short prompts can come out worse than
with 1.0. How they look is for you to judge: the clips are not scored here.

**Speed: the same as 1.0.** On my RTX 3060 with every model on an NVMe SSD (6 Dec 2026), the same jobs with 1.5 took
−7.8 s to +0.6 s against 1.0 when warm, and the H3 sampler took the same time within 4 s in every pair (ComfyUI's log).
First runs include loading the models: in the first pass 3 of 1.5's first runs were 12.0 to 14.3 s slower (the H3
sampler took the same time in those runs too); run again, the same 1.5 jobs took 47.2 / 46.7 s (2 steps), 65.7 / 65.4 s
(start frame), 277.1 s (3.5 MP), against 46.3 / 47.0 s, 63.8 / 66.1 s, 274.2 s with 1.0. The two adapter files hold the
same 544 tensors (same names, shapes and types), so a step costs the same.

| Settings | You get | pi-H3 1.0, first run | pi-H3 1.5, first run | pi-H3 1.0, warm | pi-H3 1.5, warm |
|---|---|---|---|---|---|
| 2 steps, 0.4, Upscale off | 864x480 | 46.3 s, repeat 47.0 s | 58.8 s, repeat 47.2 s | 34.4 s, repeat 36.4 s | 34.0 s, repeat 36.4 s |
| 4 steps, 0.4, Upscale off | 864x480 | 74.0 s | 74.1 s | 63.3 s | 63.9 s |
| 4 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736 | 66.5 s | 66.9 s | 63.8 s | 56.0 s |
| 4 steps, start frame, 0.9, RelayVSR 2x | 960x960 | 63.8 s, repeat 66.1 s | 75.8 s, repeat 65.7 s | 55.8 s, repeat 56.9 s | 54.9 s, repeat 58.5 s |
| 4 steps, 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440 | 274.2 s | 288.5 s | 274.2 s | 268.6 s |

How it was run: the same prompt and seeds for both, each workflow loaded in the ComfyUI frontend and exported from there
(1.0 = v1.1.0; 1.5 = the same graph with the 1.5 adapters and schedule, now v1.2.0). For every row everything was
unloaded first (ComfyUI's `/free`), then an untimed job loaded the text encoder and encoded the prompt, then seed 42
(first run: loads H3, the adapter and RelayVSR) and seed 43 straight after (warm). 1.0 ran first, then 1.5; the repeats
ran at the end. v1.2.0's own test below ran the same 1.5 jobs again, first runs 46.7 s (2 steps, 0.4), 65.9 s (4
steps, 0.9, RelayVSR), 65.4 s (start frame) and 277.1 s (3.5, RelayVSR). Every model path resolved to the NVMe copies;
Windows' counters show 0.03 GB read from the hard disk and 1,540 GB from the NVMe over all of these runs.

- **Want the 1.0 adapters (short prompts)?** v1.1.0 is kept in `source/` (`The_frizzy1_pi-h3-12gb_v1.1.0.json`) with
  `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` / `pi_h3_4step_dwd_adapter_int8_convrot.safetensors`. Don't load a
  1.0 adapter in v1.2.0: the schedule is different.

## 2 steps, 4 steps or MiniMax H3 Ultimate?

My RTX 3060 numbers (5 s text to video, models already loaded, 4 Dec 2026, with the pi-H3 1.0 adapters; 1.5 runs at the same speed, see above):

| Size | MiniMax H3 Ultimate, 8-step turbo | pi-H3, 4 steps | pi-H3, 2 steps |
|---|---|---|---|
| 864x480 | 148 s | 74.8 to 78.1 s | 52.2 to 52.8 s |
| 1280x736 | 389 s | 186.9 to 194.3 s | 103.4 to 117.5 s |

These looks were judged with the 1.0 adapters:

- **From 720p up, use 4 steps.** In my tests 4 steps came close to Ultimate's look at 1280x736 in half the time.
- **2 steps** when speed matters: fastest, but fast motion smears.
- **At 480p, stay on H3 turbo** (MiniMax H3 Ultimate).
- **Big videos: Megapixels 3.5 + Upscale with RelayVSR 2x** (H3 makes 1280x736, RelayVSR doubles it): 2560x1440 in
  270.8 s with 4 steps (v1.2.0, warm). From a smaller draft it's fast (61.1 s for 1280x736 with 4 steps), but in my
  tests the upscaler could not fix a soft 2-step draft.
- References (R2V), Multiframe, ControlNet, Extend and Full HD are only in [MiniMax H3 Ultimate](../h3-ultimate-12gb)
  (core nodes only, same RelayVSR switch). The pi-H3 adapters are trained on the FL2VA model.

## Preview

<p align="center">
<a href="samples/preview-1.mp4"><img src="samples/sample-1.webp" width="48%" alt="Text to video: a woman in a yellow raincoat on a rainy night street, 864x480"></a>
<a href="samples/preview-2.mp4"><img src="samples/sample-2.webp" width="48%" alt="Start frame: the woman with the apple turns and smiles, 864x480"></a>
</p>

<sub>Click a picture to open the clip with sound. Made with v1.0.0 and the pi-H3 1.0 adapter: left the default text to
video of that version (864x480, 5 s, 2 steps, seed 42), right Use the start frame on with `h3_frame_ref_1.png`.
Re-encoded (CRF 26).</sub>

<p align="center"><img src="samples/workflow.png" width="96%" alt="pi-H3 v1.2.0: How to use and Downloads notes, start and end frame loaders, the pi-H3 node, Result"></p>

## Quick start
1. Update ComfyUI to **0.47 or newer**.
2. Install **ComfyUI-piFlow**: ComfyUI Manager → search "piFlow", or `git clone https://github.com/Lakonik/ComfyUI-piFlow`
   into `ComfyUI/custom_nodes`. Restart ComfyUI.
3. Download the files in [downloads.md](downloads.md) (47.6 GB). **Coming from v1.1.0** (or MiniMax H3 Ultimate v2.6.0)?
   You only need the new 2.2 GB adapter `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors` (plus the 4-step 1.5 file
   for Steps 4). ComfyUI checks the RelayVSR loaders even with Upscale off: download those two files or point the
   loaders at any file you have in that folder.
4. Load `The_frizzy1_pi-h3-12gb_v1.2.0.json`. It opens as one node and runs text to video with its default prompt.
   App mode shows the two pictures and the main settings.
5. **Run**. The video lands in `ComfyUI/output/pi-H3/`.

## Writing the prompt (MiniMax's format)

pi-H3 1.5 likes **detailed prompts**. The default prompt shows the shape. Three parts, in English, no negative prompt:

```
integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium tracking shot at night frames a young woman
in a bright yellow raincoat ... The camera tracks beside her at slow speed ... She stops ...

overall_soundscape: Steady rain patters on the pavement ... distant city traffic hums ...

non_diegetic_music: N/A
```

- **integrated_multimodal_description**: the style first (live-action, cinematic, 3D CG ...), then the shot, who is in it,
  what happens in order, and how the camera moves ("the camera pushes in with small amplitude at slow speed").
- **overall_soundscape**: every sound in the scene. **non_diegetic_music**: background music, or `N/A`.
- **With a start frame**, the first line is
  `For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.`, then a
  blank line, then the three parts, describing the picture first and then what happens next.
- MiniMax's full guide: [VIDEO_PROMPT_WRITING_GUIDE_base_en.md](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)
  (also covers end frames and dialogue).

## Settings (on the pi-H3 node)

| Setting | Default | What it does |
|---|---|---|
| Prompt | rainy-street prompt in MiniMax's format | what happens, the camera and the sound (see above); English; no negative prompt |
| Use the start frame | off | off = text to video; on = the video starts on the picture loaded on the left (its shape is kept) |
| Use an end frame | off | the video ends on the second picture (centre-cropped to the same size) |
| Seconds | 5 | 24 fps, rounded up to H3's 17k + 5 grid: 5 s = 124 frames, 10 s = 243, 15 s = 362 |
| Aspect ratio + Megapixels | 16:9, 0.4 | **the size you get**, sides on a 32 px grid: 0.4 = 864x480, 0.9 = 1280x736, 3.5 = 2560x1440; with a start frame only Megapixels counts |
| Upscale with RelayVSR 2x | off | on = H3 makes the video at half the width and height, RelayVSR 2x (LightX2V int8, 1 step) doubles it. The half size is rounded up to H3's 32 px grid and the doubled video is centre-cropped back (at most 32 px), so you still get your Megapixels size. The sound is H3's. |
| Steps | 2 | must match the adapter file: 2 with `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors`, 4 with `pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors` |
| Sparse attention | off | ComfyUI's built-in Sol attention; a few seconds faster, its authors say it can lose detail |
| Seed | 42 | type a new number for another take |
| Model files | | H3 FL2VA model, pi-H3 1.5 adapter, text encoder, video + audio VAE, RelayVSR 2x model + decoder |

Recipe (from ComfyUI-piFlow's `pi-H3-1_5-DWD` workflow): euler, pi-Flow Scheduler (min_raw_t 0, **max_raw_t 1.0,
final_step_size_scale 0.5** for both 2 and 4 steps), MiniMaxH3SigmaShift 12 / 3, BasicGuider (CFG 1), DWD Decode for the
pixels and the H3 audio VAE for the sound. v1.1.0 used the 1.0 adapters with max_raw_t 0.93 / 0.96 and final step 0.6,
so **don't mix**: a 1.0 adapter belongs in v1.1.0 (in `source/`), a 1.5 adapter in v1.2.0.

**Only one adapter loader.** ComfyUI-piFlow's own workflow loads both the 2- and the 4-step adapter and switches between
them. On the 3060 that made a 2-step run take 95 s instead of 47 s (both adapters get loaded, 1.0 adapters), so this
workflow has one loader and a Steps setting; pick the 4-step 1.5 file there if you want 4 steps.

## Measured on the RTX 3060

RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0, `--use-ck-attention`, the model files on an NVMe SSD. 5 s
clips, text to video unless the row says otherwise. Time = ComfyUI execution start to finish; VRAM = whole GPU, highest
`nvidia-smi` reading per second; RAM = the ComfyUI process. Every v1.1.0 and v1.2.0 run went through ComfyUI's own
frontend export (the saved workflow loaded in the browser, `graphToPrompt`), with only file names and the settings in
the row changed.

**v1.2.0 (6 Dec 2026)**: for every row, everything unloaded first (ComfyUI's `/free`), then an untimed job that loads
the text encoder and encodes the prompt, then seed 42 (first run: loads H3, the adapter and RelayVSR) and seed 43 straight
after (warm).

| Run | Output | Seed 42, first run (with loading) | Seed 43, warm | Peak VRAM | Peak RAM |
|---|---|---|---|---|---|
| 2 steps, 0.4, Upscale off | 864x480, 124 frames, 24 fps, sound | 46.7 s | 36.7 s | 11,625 MiB | 21.87 GB |
| 2 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames, 24 fps, sound | 50.2 s | 41.3 s | 11,616 MiB | 23.26 GB |
| 4 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames, 24 fps, sound | 65.9 s | 61.1 s | 11,655 MiB | 22.78 GB |
| 4 steps, start frame, 0.9, RelayVSR 2x | 960x960, 124 frames, 24 fps, sound | 65.4 s | 57.8 s | 11,627 MiB | 24.53 GB |
| 4 steps, 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440, 124 frames, 24 fps, sound | 277.1 s | 270.8 s | 11,632 MiB | 23.59 GB |
| 2 steps, end frame, 0.4, Upscale off | 864x480, 124 frames, 24 fps, sound | 49.2 s | one run | 11,604 MiB | 20.32 GB |
| 2 steps, start + end frame, 0.4, Upscale off | 640x640, 124 frames, 24 fps, sound | 50.0 s | one run | 11,617 MiB | 20.67 GB |

- Every output above: 124 frames, 24 fps, with sound. The start frame was a square picture of an old fisherman mending a
  red net (prompt in MiniMax's start-frame format); the end frame and start + end frame jobs used the same picture.

**v1.1.0 (5 Dec 2026)**, the H3 files already in RAM from the job before, one run each:

| Run | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|
| 2 steps, 0.4, Upscale off | 864x480, 124 frames, 24 fps, sound | 57.7 s | 11,601 MiB | 13.05 GB |
| 2 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames, 24 fps, sound | 56.1 s | 11,623 MiB | 14.64 GB |
| 4 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames, 24 fps, sound | 68.9 s | 11,587 MiB | 14.53 GB |
| 4 steps, 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440, 124 frames, 24 fps, sound | 272.4 s | 11,619 MiB | 24.35 GB |
| 4 steps, start frame, 0.9, RelayVSR 2x | 960x960, 124 frames, 24 fps, sound | 70.1 s | 11,586 MiB | 14.06 GB |

- Jobs from MiniMax H3 Ultimate ran between these (one at a time on the GPU), so each pi-H3 run started with the H3 files in RAM but its adapter loaded again.

**4 Dec 2026, the times in the video** (ComfyUI-piFlow recipe, 1.0 adapters, models already loaded): 2 steps 864x480
52.2 to 52.8 s, 4 steps 864x480 74.8 to 78.1 s, 2 steps 1280x736 103.4 to 117.5 s, 4 steps 1280x736 186.9 to 194.3 s.

**v1.0.0 (1 Dec 2026):** text to video 56.8 s, start frame 58.5 s, start + end frame 59.9 s (864x480); 1280x736 113.9 s;
the old separate 2x node 81.8 s (864x480 + 1728x960). Peak VRAM 11.3 to 11.4 GiB, ComfyUI RAM 18.4 to 20.8 GB.

One run with the 864x480 defaults took 613 s while a game was running on the same PC (about 10 GB of RAM and part of the
GPU in use). With less free RAM the 21 GB model is read from disk on every step.

## Required models
See [downloads.md](downloads.md): every file name was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/  ← minimax_h3_fl2va_pruned_int8_convrot.safetensors        (21.0 GB)
│                      ← relayvsr_x2_lightx2v_int8_convrot.safetensors           (5.2 GB)
├── loras/             ← pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors    (2.2 GB)
│                      ← pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors    (2.2 GB, optional: Steps 4)
├── text_encoders/     ← qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors            (15.7 GB)
└── vae/               ← minimax_h3_video_vae_int8_convrot.safetensors           (2.8 GB)
                       ← minimax_h3_audio_vae_fp32.safetensors                   (0.6 GB)
                       ← relayvsr_flash_vae_x2_fp32.safetensors                  (0.13 GB)
```

## Required custom nodes
[ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) by Lakonik (Apache-2.0), tested at commit `4355cc4`:
`Load LakonLab Adapter`, `pi-Flow Scheduler`, `DWD Decode`. Everything else is core ComfyUI 0.47: LoadImage, SaveVideo,
UNETLoader, CLIPLoader, VAELoader, MiniMaxH3SigmaShift, BlockSparseAttention, MiniMaxH3ImageToVideo, RandomNoise,
KSamplerSelect, BasicGuider, SamplerCustomAdvanced, VAEDecodeAudio, CreateVideo, ResolutionSelector, ImageScaleToTotalPixels,
GetImageSize, ImageScale, ComfySwitchNode, ComfyMathExpression, RelayVSRConditioning, KSampler, VSRDecode and the
Primitive nodes.

## Troubleshooting
- **Loaders are red:** your models live in sub-folders (e.g. `loras/MiniMax-H3/`): click each red loader on the node and
  re-pick the file once. Didn't download RelayVSR? Point its two loaders at any file in that folder.
- **The video looks worse than with v1.1.0:** write a longer prompt in MiniMax's format (Lakonik's note on 1.5), or load
  v1.1.0 from `source/` with the 1.0 adapters for short prompts.
- **Very slow:** close other apps, keep 32 GB of RAM and keep the model files on an SSD; the ComfyUI process peaked at
  13.93 to 24.53 GB in these runs.

## Known limits
- One prompt per setting (seeds 42 and 43); the clips are not scored, how they look is for you to judge.
- The pi-H3 adapters are trained on the FL2VA model: no references (R2V). For references use MiniMax H3 Ultimate.

## Source
`source/make_v1_2.py` builds the workflow (one node, from a flat graph). `source/measured_v1_2.json` has the v1.2.0 runs
and the 1.0 vs 1.5 comparison, `source/measured_v1_1.json` the v1.1.0 runs, `source/measured.json` the v1.0.0 ones.
v1.0.0 and v1.1.0 are kept in `source/`.

## Credits & license
- pi-H3 by Hansheng Chen, Shengqu Cai, Jiaming Song, Gordon Wetzstein, Xinchen Yan and Leonidas Guibas
  ([Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3), [blog](https://hanshengchen.com/blog/pi-h3/)); ComfyUI nodes by Lakonik
- MiniMax H3 by MiniMax, ComfyUI files by [Comfy-Org](https://huggingface.co/Comfy-Org/MiniMax-H3) (MiniMax H3 Community License)
- RelayVSR: [Comfy-Org/RelayVSR](https://huggingface.co/Comfy-Org/RelayVSR) (Apache-2.0)

Workflow: MIT, by **the_frizzy1** · [YouTube](https://www.youtube.com/@the_frizzy1)
