# The_frizzy1 — Wan 2.2 S2V · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> Turn one picture and a speech or song clip into a 10 s video: the person talks or sings along, with face, head, hand and body motion. Wan 2.2 S2V 14B, core ComfyUI nodes only, Apache-2.0 model.

| | |
|---|---|
| **Model family** | Wan 2.2 S2V 14B (Wan-AI), sound to video |
| **Tasks** | Picture + speech or song → video with that sound · one person · 10 s in two parts, or 15 s with part 3 switched on |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 (frontend 1.57.6) |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Wan 2.2 S2V: Apache-2.0 with the authors' use restrictions ([Wan-AI/Wan2.2-S2V-14B](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B), [LICENSE](https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt)) · Comfy-Org files: Apache-2.0 ([Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2)) · speech encoder: Apache-2.0 (most likely [jonatasgrosman/wav2vec2-large-xlsr-53-english](https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english), the one the authors' config names; Comfy-Org does not say) |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="58%" alt="Cyberpunk portrait talking, 848x480, 9.9 s">
  <img src="samples/sample-2.webp" width="20%" alt="Doll figure talking with hand gestures, 480x848, 9.9 s">
</p>

<sub>Both: the lab's 8 s English speech clip, the default prompt, seed 18122026, 10 steps, CFG 6, size 640, two parts. Left: 848x480 from a 16:9 picture, 19 min 35 s on the 24 GB card. Right: 480x848 from a 9:16 picture, 19 min 46 s inside a 12 GiB VRAM budget. Both runs were made on 2026-12-18 and again on 2026-12-19 and gave pixel-identical videos. In the right one, one hand turns into a white blob (see Known issues). The .webp previews are silent and scaled down; the videos with sound are [preview-1.mp4](samples/preview-1.mp4) and [preview-2.mp4](samples/preview-2.mp4). The source pictures, from the lab's standard inputs:</sub>

<p align="center"><img src="samples/inputs.webp" width="60%" alt="The two source pictures"></p>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow open in ComfyUI"></p>

## Overview
Built from ComfyUI's built-in template `video_wan2_2_14B_s2v` and restructured. The template's "Video S2V Extend" subgraphs are laid out flat as parts 2 and 3, and every input you change is in group 1. The notes are inside the workflow. Changes from the template:
- **No speed LoRA.** The template's 4-step Lightning LoRA path is dropped and the template's own no-LoRA settings are used (CFG 6 and its negative prompt), at 10 steps instead of 20. The LoRA kept faces almost still. See Known issues.
- **The video keeps the picture's shape** (same area as 640x640) instead of a fixed 640x640 square.
- **Part 3 is behind a switch.** The template always makes three parts (14.8 s). Here, two parts (9.9 s) fit the usual short clip, and the switch adds the third.

InfiniteTalk does the same job on Wan 2.1 ([InfiniteTalk Talking Video](../../wan2.1/infinitetalk)). S2V is a model of its own, trained on sound with the whole body in view, and it uses the picture as a reference for every part.

## Capabilities
- `The_frizzy1_wan-2.2-s2v-12gb_v1.0.0.json`: one picture + one speech or song clip gives a 16 fps MP4 with the clip as its sound. Two parts give 158 frames (9.9 s); with **Part 3 on**, three parts give 238 frames (14.9 s).
- Each part is 77 frames (the template's chunk length) and reads 5 s of sound from its own start. Part 2 and part 3 continue from the video made so far (the extend node reads its last 19 latent frames as motion).
- The video keeps the picture's shape with the area of Size x Size, sides a multiple of 16: a 16:9 picture gives 848x480, a 9:16 one 480x848, a square one 640x640.
- First-frame fix from the template: the first latent frame is decoded twice and the first 3 frames are dropped. The authors' code also drops 3 frames.
- Colour-coded groups: your inputs (green) · models (blue) · prompt, sound, size (purple) · part 1 (orange) · part 2 (brown) · part 3 (violet) · decode + save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB. It is not a 12 GB card. VRAM came from ComfyUI's `/system_stats`, polled once per second (whole GPU, every program, MiB / 1024), because `nvidia-smi` was broken on the server (NVML driver/library mismatch).

| Run | Peak VRAM, whole GPU | Peak RAM, ComfyUI process | Time |
|---|---|---|---|
| Cyborg picture, 848x480, no VRAM limit | 17.8 GiB (21.5 GiB in the 2026-12-18 run) | 16.7 GiB | 19 min 35 s |
| Doll picture, 480x848, 12 GiB budget (`--reserve-vram 11.42`, custom nodes off) | 13.2 GiB | 17.0 GiB | 19 min 46 s |

- **Not verified on 12 GB.** With no limit, ComfyUI fills the memory it finds, so the first row shows what a 24 GB card uses, not what the workflow needs. In the 12 GiB budget the whole GPU peaked at 13.2 GiB about 9 minutes in, when part 2 started (not at the decode), in both runs (2026-12-18 and 2026-12-19). 1.1 GiB of that was held by other programs before the run (among them the idle lab ComfyUI), so ComfyUI itself used about 12.1 GiB, just over the budget. The budget did not slow it down (19 min 46 s against 19 min 35 s with no limit, a different picture). That is not a test on a 12 GB card.
- The 14B model file is 16.4 GB, more than 12 GB, so ComfyUI keeps part of it in system RAM. Plan for 32 GB of RAM.
- A 4-step test run with the speed LoRA (not shipped, 2026-12-18) peaked at 19.9 GiB with no limit and took 4 min for 10 s.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json`.

```
ComfyUI/models/
├── diffusion_models/   ← wan2.2_s2v_14B_fp8_scaled.safetensors      (16.4 GB)
├── audio_encoders/     ← wav2vec2_large_english_fp16.safetensors    (0.63 GB)
├── text_encoders/      ← umt5_xxl_fp8_e4m3fn_scaled.safetensors     (6.74 GB)
└── vae/                ← wan_2.1_vae.safetensors                    (0.25 GB)
```

About 24.0 GB. The text encoder and VAE are the usual Wan 2.1 / Wan 2.2 files.

## Required custom nodes
None. Run on ComfyUI 0.45.3 only; older versions were not tested. S2V support came with ComfyUI PR [#9568](https://github.com/Comfy-Org/ComfyUI/pull/9568) (merged 2025-08-27) and the extend node with PR [#9606](https://github.com/Comfy-Org/ComfyUI/pull/9606) (merged 2025-08-28).

Core nodes used (24, plus the frontend's MarkdownNote for the notes): AudioEncoderEncode, AudioEncoderLoader, CLIPLoader, CLIPTextEncode, ComfyMathExpression, ComfySwitchNode, CreateVideo, GetImageSize, ImageFromBatch, KSampler, LatentConcat, LatentCut, LoadAudio, LoadImage, ModelSamplingSD3, PrimitiveBoolean, PrimitiveInt, PrimitiveStringMultiline, SaveVideo, UNETLoader, VAEDecode, VAELoader, WanSoundImageToVideo, WanSoundImageToVideoExtend. Each one's module in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras.*` and none is marked deprecated. `ComfySwitchNode` is marked experimental. The 12 GiB budget run used `--disable-all-custom-nodes`.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the version this was run on).
2. Download the four files ([downloads.md](downloads.md), or the Downloads note inside the workflow).
3. Load `The_frizzy1_wan-2.2-s2v-12gb_v1.0.0.json`. Load your picture in **Your picture** and your clip in **Your speech or song**, describe the scene in **Prompt**, and press **Run**.

## Recommended settings
| Setting | Value | Notes |
|---|---|---|
| Size | 640 | the template's 640x640 area (480p class). Other sizes were not run |
| Part 3 on | off | on = 15 s. Ran once at size 320 / 4 steps to check the switch, not at full size |
| Steps | 10 | the template's no-LoRA path uses 20; on part 1 alone (cyborg picture, model load included, 2026-12-18 runs) 20 steps took 18 min 27 s and 10 steps 9 min 21 s, and both moved the mouth with the speech |
| CFG | 6 | set on the samplers, the template's no-LoRA value |
| Shift | 8 | the template's value (the authors' code uses 3 at 40 steps). Not tuned |
| Sampler / scheduler | uni_pc / simple | the template's |
| Seed | 18122026, fixed | type a new number for another take |

## Inputs / Outputs
- **Inputs:** one picture of one person (face visible; head-and-shoulders and full-body pictures both ran), one speech or song clip with one voice (tested with an 8 s English speech WAV), a short English prompt.
- **Outputs:** an MP4 in `output/WanS2V/`: 158 frames, 9.9 s at 16 fps (238 frames, 14.9 s with part 3), H.264 with your clip as AAC sound. Sound longer than the video was not run. A shorter clip leaves the rest of the video without sound; the person then stops talking.

## Performance
On the machine above, models in the disk cache:

| Run | Time |
|---|---|
| Cyborg picture, 848x480, no VRAM limit | 19 min 35 s |
| Doll picture, 480x848, 12 GiB budget | 19 min 46 s |

In the cyborg run sampling averaged 54.7 s per step in part 1 and 61.3 s in part 2 (10 steps each, 9 min 7 s and 10 min 13 s); the rest is model loading, the sound encoder and the decode. ComfyUI ran without `--use-sage-attention`.

RTX 3060 12 GB: Not verified.

## Known issues
- **Why no speed LoRA (template difference):** the template's default path is the 4-step lightx2v LoRA (`wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise`, a text-to-video LoRA not trained for S2V; ComfyUI's own tutorial says it "will cause significant dynamic and quality loss"). In the lab, with the cyborg picture, 4 steps with the LoRA took 4 min for 10 s, but the lips barely moved. LoRA strength 0.5 at 8 steps was the same. Without the LoRA at 10 or 20 steps, the mouth opened and closed with the speech. With the doll picture the LoRA run did move, but the hands came out as smeared, speckled blobs without fingers. The cost: about 5 times the time.
- **Hands and stray objects on a full-body picture:** both doll seeds that ran had a defect. Sample 2 (seed 18122026) has one hand (left in the picture) turned into a white, furry blob in most frames while the other hand is fine. A part-1 run with seed 777 had well-formed hands, but a card on the pocket and a book-like object in the hand show in the first frames and are gone by frame 7. Try another seed, or a picture with the hands in view and not at the edge. The head-and-shoulders picture had no such problem.

<p align="center"><img src="samples/defects.webp" width="60%" alt="Left: the blob hand in sample 2 (frame 85). Right: objects in the first frame with seed 777 (2x crops)"></p>

- **Lip sync was checked by measurement and by looking at frames, not by a person watching with sound.** Measure: the shift with the best match between mouth movement (pixel change around the mouth) and changes in speech loudness. For the cyborg sample it was 0 frames over the whole clip (−4 frames in part 1, 0 in part 2). A rough measure, not a listening test. For the doll sample (a small face in a full-body picture) it was 0 frames overall (0 in part 1, −6 in part 2).
- **Why 3 frames are dropped:** the template drops as many frames as its "Batch sizes" value (3), which is only wired to that drop. The authors' code also drops 3 frames after the first part. A run that dropped only 1 frame (the extra decoded copy) gave 160 frames, and the mouth trailed the speech by 2 frames (0.125 s) by the measure above. With 3 dropped it was 0.
- **The video is always 9.9 s (or 14.9 s).** The parts do not follow the clip's length. The lab clip is 8.1 s, so the last 1.8 s show the person silent; in the cyborg sample the mouth closes after the speech ends (about 7.4 s).
- **Default sound file:** the sound loader is set to `Timeline 2.wav`, the lab's test clip, which a fresh ComfyUI does not have, and ComfyUI ships no audio file. Upload your own clip before the first Run. The picture loader is set to `example.png`, which ships with ComfyUI. Nobody ran that pairing.
- **The negative prompt is the template's Chinese list** (over-saturated, static, blurry, extra fingers, and so on). It only acts because CFG is 6.
- `unexpected audio encoder: ['lm_head.bias', 'lm_head.weight']` appears in the log: the speech-to-text head of the wav2vec2 file, which S2V does not use.
- The prompt is my own: the lab's standard `prompts.json` was not in the inputs folder. Only English speech was run.
- The browser checks (screenshot, App mode view) used frontend 1.57.6, older than the 1.58.5 that ComfyUI 0.45.3 asks for. No run was started from App mode.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [InfiniteTalk Talking Video](../../wan2.1/infinitetalk) (Wan 2.1, lip sync) · [Wan Animate Ultimate · 12 GB](../animate-ultimate) · [LTX-2.3 Ultimate · 12 GB](../../ltx/ltx2.3-ultimate) (video with sound)
