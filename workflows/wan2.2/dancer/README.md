# The_frizzy1 — Wan Dancer Music to Dance v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Turn one picture of a person and a piece of music into a dance video that follows the beat. Wan Dancer 14B, core ComfyUI nodes only, Apache-2.0 model.

| | |
|---|---|
| **Model family** | Wan Dancer 14B (Wan-AI), two models: global (plans the dance) + local (draws the frames) |
| **Tasks** | Picture + music → dance video · 5 to 30 s in 5 s parts · five dance styles · 30 fps with the music as sound |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 (frontend 1.57.6) |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Wan Dancer: Apache-2.0 ([Wan-AI/Wan-Dancer-14B](https://huggingface.co/Wan-AI/Wan-Dancer-14B), model card) · Wan 2.1 files: Apache-2.0 ([Comfy-Org/Wan-2.1](https://huggingface.co/Comfy-Org/Wan-2.1)) · lightx2v LoRA: Apache-2.0 ([lightx2v](https://huggingface.co/lightx2v/Wan2.1-I2V-14B-480P-StepDistill-CfgDistill-Lightx2v)) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="40%" alt="Doll figure dancing K-Pop, 480x832, 10 s">
  <img src="samples/sample-2.webp" width="40%" alt="Doll figure dancing K-Pop, 480x832, 5 s">
</p>

<sub>Left: 10 s (two parts), music from the lab's `dance clip.mp4`, K-Pop, medium moves, seed 9122026, 29 min 36 s. Right: 5 s (one part), music from `drive_doll_street_dance.mp4`, K-Pop, high moves, seed 10122026, 19 min 49 s in a 12 GiB VRAM budget. Both 480x832, 30 fps, 6 steps per sampling. The .webp previews are silent, 15 fps and scaled to 320 px; the videos with sound are [preview-1.mp4](samples/preview-1.mp4) and [preview-2.mp4](samples/preview-2.mp4). The source picture, from the lab's standard inputs:</sub>

<p align="center"><img src="samples/inputs.webp" width="24%" alt="The source picture"></p>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI"></p>

## Overview
Built from ComfyUI's built-in template `video_wan_dancer` and restructured: the template's subgraph is laid out flat in numbered groups, every input you change is in group 1, and the notes are inside. Wan Dancer works in two stages. The global model hears the whole piece of music and plans the dance as 38 keyframes; the local model then makes 149 frames (5 s at 30 fps) for each part between its keyframes. This file loads the smaller fp8 text encoder, defaults to 480x832 and 5 s, and adds a start time for the music.

## Capabilities
- `The_frizzy1_wan-dancer_v1.0.0.json`: one picture + one music file gives a 480x832, 30 fps MP4 with the music as its sound, 149 frames (4.97 s) per part.
- Length: 5, 10, 15, 20, 25 or 30 s. 5 and 10 s were run.
- Dance style: Chinese classic, K-Pop, street, Latin, tap. These are the authors' five prompts; there is no free text. K-Pop was run.
- Size of the moves: low, medium, high, max. Medium and high were run.
- Start in the music (seconds), so you can pick the part of a song. Only 0 was run.
- The stage 1 keyframes are also saved, as a silent 8 fps clip.
- lightx2v speed LoRA on both models: 6 steps, CFG 1, as in the template.
- Colour-coded groups: your inputs (green) · models (blue) · music and prompt (purple) · stage 1 (orange) · stage 2 (violet) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, 64 GB RAM. It is not a 12 GB card.

| Run | Peak VRAM, whole GPU | Peak RAM, ComfyUI process | Time |
|---|---|---|---|
| 10 s, no VRAM limit, models loaded from disk | 19.6 GiB | 29.2 GiB | 29 min 36 s |
| 5 s, 12 GiB budget (`--reserve-vram 11.42`, custom nodes off) | 13.2 GiB | 33.9 GiB | 19 min 49 s |

- **Not verified on 12 GB.** With no limit ComfyUI fills the memory it finds. In the 12 GiB budget the whole GPU peaked at 13.2 GiB; 1.1 GiB of the card was already in use by other programs (among them the idle first ComfyUI) when the run started. That is not a test on a 12 GB card.
- **RAM matters.** Each model file is 18.34 GB, more than 12 GB, so ComfyUI keeps most of it in system RAM. The ComfyUI process peaked at 29.2 GiB (no limit) and 33.9 GiB (12 GiB budget); the whole machine was at 39.9 GiB in the budget run. A 32 GB machine was not tested.
- The budget did not change the speed: 89 to 95 s per step in both runs.
- VRAM is the highest whole-GPU reading of ComfyUI's `/system_stats` (`vram_total - vram_free`), sampled once per second, MiB / 1024. `nvidia-smi` did not work on the test machine (driver/library mismatch), so there is no per-process VRAM figure.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← wan2.2_dancer_14b_global_fp8_scaled.safetensors                      (18.34 GB)
│                         wan2.2_dancer_14b_local_fp8_scaled.safetensors                       (18.34 GB)
├── loras/              ← lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors       (0.74 GB)
├── text_encoders/      ← umt5_xxl_fp8_e4m3fn_scaled.safetensors                               (6.74 GB)
├── clip_vision/        ← clip_vision_h.safetensors                                            (1.26 GB)
└── vae/                ← wan_2.1_vae.safetensors                                              (0.25 GB)
```

45.68 GB. The text encoder, CLIP Vision and VAE are the usual Wan 2.1 files; without them the new download is 37.42 GB.

## Required custom nodes
None. Run on ComfyUI 0.45.3 only; older versions were not tested. Wan Dancer support (`WanDancerVideo`, `WanDancerEncodeAudio`, `WanDancerPadKeyframesList`) came with ComfyUI PR [#13813](https://github.com/Comfy-Org/ComfyUI/pull/13813).

Core nodes used (37, plus the frontend's MarkdownNote for the notes): AudioConcat, BasicScheduler, CFGGuider, CLIPLoader, CLIPTextEncode, CLIPVisionEncode, CLIPVisionLoader, ComfyMathExpression, ConditioningZeroOut, CreateVideo, CustomCombo, EmptyAudio, ImageFromBatch, KSamplerSelect, LatentCutToBatch, LoadAudio, LoadImage, LoraLoaderModelOnly, ModelSamplingSD3, PrimitiveFloat, PrimitiveInt, RandomNoise, RebatchImages, RegexExtract, ResizeImageMaskNode, SamplerCustom, SamplerCustomAdvanced, SaveVideo, StringConcatenate, StringReplace, TrimAudioDuration, UNETLoader, VAEDecode, VAELoader, WanDancerEncodeAudio, WanDancerPadKeyframesList, WanDancerVideo. Each one's module in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras.*`, none is marked deprecated, and the 5 s run was done with `--disable-all-custom-nodes`. `CustomCombo` (the three dropdowns) is marked experimental in ComfyUI.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the version this was run on).
2. Download the six files ([downloads.md](downloads.md), or the Downloads note inside the workflow).
3. Load `The_frizzy1_wan-dancer_v1.0.0.json`, load your picture in **Your dancer** and your music in **Your music**, pick the seconds and the dance style, press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Seconds of video | 5 | one part; every 5 s more is one more sampling of about 9 min on the test card |
| Dance style | K-Pop | the only style run in this version (see Known issues for street dance) |
| How big the moves are | medium | medium and high were run |
| Width x height | 480 x 832 | the only size run. The template's default is 720 x 1280 |
| Steps / CFG | 6 / 1 | the template's values with the lightx2v LoRA, in both stages |
| LoRA strength | 3 (global) / 1.03 (local) | the template's values. Other strengths were not run |
| Shift | 5 (stage 1) | from the template |
| Seed | 9122026, fixed | type a new number for another dance |

## Inputs / Outputs
- **Inputs:** one picture of one person, whole body in the frame (it is cropped from the centre to width x height); one music file (mp3, wav, or a video file with sound; both test files were MP4 videos).
- **Outputs:** `output/WanDancer/dance_*.mp4`: 149 frames per part at 30 fps (4.97 s for 5 s, 9.93 s for 10 s), H.264 with the music as AAC sound. `output/WanDancer/keyframes_*.mp4`: the 38 stage 1 keyframes at 8 fps, no sound.

## Performance
On the machine above:

| Run | Time |
|---|---|
| 10 s (stage 1 + two parts), no VRAM limit, first run (models loaded from disk) | 29 min 36 s |
| 5 s (stage 1 + one part), 12 GiB budget, first run on that instance | 19 min 49 s |

Each sampling took 8 min 52 s to 9 min 25 s (6 steps of 149 frames at 480x832, 89 to 95 s per step): one for stage 1, one for each 5 s part. ComfyUI ran without `--use-sage-attention`.

RTX 3060 12 GB: Not verified.

## Known issues
- **Slow.** About 10 min per sampling on a 24 GB card, so 15 to 30 s would take roughly 40 to 70 min by that count. Those lengths were not run.
- **The dance style decides how much the figure moves.** On the build night before this one (same graph, an earlier draft of this file) "Street Dance" with low moves gave a 5 s video in which the test figure mostly stood and looked down; K-Pop with the same picture and seed danced. Chinese classic, Latin and tap were not run to the end.
- **Only one picture was run through both stages**, the lab's doll figure. A tightly cropped picture (a costume figure cut off at the thighs) changed shape in the stage 1 keyframes on that earlier night, so use a picture with the whole body in the frame. Reddit users report "unnatural moves and disappearing hands"; in the two samples here the hands stay, by looking at frame sheets.
- **Beat sync was not measured and nobody watched with sound.** The checks were: frames move (no frozen or black frames), the figure keeps its look, no jump where the two parts of the 10 s video join (frames 144 to 153 looked at), and the sound track is there at the video's length.
- **Default music file:** the music loader is set to `dance clip.mp4`, the lab's test clip, which a fresh ComfyUI does not have. ComfyUI ships no audio file, so pick your own before the first Run. The picture loader is set to `example.png`, which ships with ComfyUI (a cartoon; it was not run).
- **Music shorter than the video** is padded with silence (EmptyAudio + AudioConcat). Both test clips were longer than the video, so the padding itself was not exercised with short music.
- **Template differences that were not compared in a run:** the template's "lightx2v off" path (25 steps, CFG 5 for stage 1; the authors use 48 / 24 steps at CFG 5) is not in this file; the template's `SkipLayerGuidanceDiTSimple` node is left out because it only changes the negative pass, which CFG 1 does not compute.
- No int8 or GGUF copy of the two models is in the Comfy-Org repo (checked 2026-12-10), and core ComfyUI has no GGUF loader.
- The prompt is fixed Chinese text put together from the dropdowns, as in the authors' prompt files. The lab's standard `prompts.json` was not needed.
- The browser checks (screenshot, App mode view) used frontend 1.57.6, older than the 1.58.5 that ComfyUI 0.45.3 asks for. No run was started from App mode.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [InfiniteTalk Talking Video](../../wan2.1/infinitetalk) (picture + speech) · [Wan Animate Ultimate · 12 GB](../animate-ultimate) (picture + driving video)
