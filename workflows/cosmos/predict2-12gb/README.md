# The_frizzy1 — Cosmos Predict2 2B · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**


> NVIDIA Cosmos Predict2 2B in two workflows: text to image (1024x1024 in 23 s) and image to video (a 5.8 s, 848x480 clip from one picture in about 8 minutes). Core ComfyUI nodes only.

| | |
|---|---|
| **Model family** | Cosmos Predict2 (NVIDIA, the 2B models: Text2Image and Video2World 480p 16 fps) |
| **Tasks** | Text → Image · Image → Video |
| **Min VRAM** | 12 GB is the target. **Not verified on 12 GB** (see Hardware & VRAM) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 64 GB RAM · ComfyUI 0.45.3 |
| **CivitAI** | Not published |
| **Hugging Face** | Not published |
| **YouTube explainer** | none yet |
| **License** | Workflow: MIT · Cosmos Predict2: [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license) (commercial use allowed; read the text) · Wan 2.1 VAE: Apache-2.0 |

## Preview

<p align="center">
  <img src="samples/sample-1.webp" width="34%" alt="Cosmos Predict2 2B text to image, 1024x1024, 30 steps, CFG 4">
  <img src="samples/sample-2.webp" width="60%" alt="Cosmos Predict2 2B text to image, 1360x768, 30 steps, CFG 4">
</p>

<sub>Text to image. Left: the default settings and prompt (1024x1024, 30 steps, CFG 4, seed 15122026), 24 s including the model load. Right: a warehouse prompt with Shape set to 16:9 (1360x768), seed 31415, 23 s. Both with an empty negative prompt.</sub>

<p align="center">
  <img src="samples/sample-3.webp" width="48%" alt="Fog over autumn hills, the camera glides forward, 848x480, 93 frames">
  <img src="samples/sample-4.webp" width="48%" alt="A woman in a sun hat turns to the camera and smiles, 848x480, 93 frames">
</p>

<sub>Image to video, default settings (848x480, 93 frames, 30 steps, CFG 4) with two of the lab's standard pictures and a prompt written for each. Left: the autumn forest, seed 15122026, 475 s, run in a 12 GiB VRAM budget. Right: the woman with the hat, seed 2718, 476 s, run in a 10 GiB budget. The animated previews are 12 fps and 576 px wide; the clips as saved are `samples/preview-1.mp4` and `samples/preview-2.mp4`. The source pictures:</sub>

<p align="center"><img src="samples/inputs.webp" width="70%" alt="The two source pictures"></p>

<p align="center"><img src="samples/workflow.png" width="96%" alt="The text-to-image workflow open in ComfyUI 0.45.3"></p>
<p align="center"><img src="samples/workflow-i2v.png" width="96%" alt="The image-to-video workflow open in ComfyUI 0.45.3"></p>

## Overview
Cosmos Predict2 is NVIDIA's "world model" family. The 2B models are small: each diffusion model is a 3.91 GB file, and both workflows share one text encoder and the Wan 2.1 VAE. This folder holds two workflows:

- `The_frizzy1_cosmos-predict2-t2i-12gb_v1.0.0.json`: text to image.
- `The_frizzy1_cosmos-predict2-i2v-12gb_v1.0.0.json`: image to video (NVIDIA calls it Video2World): your picture is the first frame.

ComfyUI 0.45.3 ships no Cosmos Predict2 template, so both are rebuilt from the two graphs on [ComfyUI's example page](https://comfyanonymous.github.io/ComfyUI_examples/cosmos_predict2/) and restructured: five numbered groups, every input you change in group 1, and the How to use and Downloads notes. Model files and sampling settings are the example's: euler / simple, 30 steps, CFG 4, empty negative prompt, 1024x1024 for pictures, 848x480 and 93 frames at 16 fps for video.

What differs from the example graphs: prompt, negative prompt, size, steps, CFG, seed (and pictures per run, or frames) are group 1 inputs; the picture size comes from a shape selector; the seed is fixed at 15122026 instead of random; the prompts are my own; the video is decoded with VAE Decode (Tiled) instead of VAE Decode and saved as .mp4 (Create Video + Save Video) instead of the example's animated WEBP; the video workflow loads `example.png` (ships with ComfyUI) instead of the example's `mountains.png`.

## Capabilities
- Text to image at 1024x1024 by default; the Size input picks the shape. 1:1 (1024x1024), 16:9 (1360x768) and 2:3 (832x1248) were run.
- Image to video: one start picture and a prompt give a 93-frame clip (5.8 s at 16 fps) at 848x480, without sound. The picture is scaled and cropped from the centre to that size.
- Colour-coded groups: your inputs (green) · models (blue) · prompt (purple) · sampling (orange) · save (amber).

## Hardware & VRAM
All numbers are from one machine: RTX PRO 4000 Blackwell 24 GB, ComfyUI 0.45.3. It is not a 12 GB card. Peak VRAM is the whole card (every program on it) read from ComfyUI's `/system_stats` once per second, in GiB (MiB / 1024). RAM is the ComfyUI process (RSS).

**Text to image**

| Run | Whole-GPU peak | ComfyUI process RAM | Time |
|---|---|---|---|
| Lab ComfyUI, no VRAM limit, 1 megapixel (7 runs at 30 steps, 2 at 35) | 9.4 to 9.7 GiB | 2.9 to 3.5 GiB | 23 to 24 s at 30 steps |
| Second ComfyUI, 12 GiB budget (`--reserve-vram 11.42`), samples 1 and 2 | 9.7 to 9.8 GiB | 2.5 to 2.8 GiB | 23 to 25 s |
| Second ComfyUI, 10 GiB budget (`--reserve-vram 13.42`), samples 1 and 2 | 9.6 to 9.9 GiB | 2.5 to 2.8 GiB | 23 to 25 s |
| Second ComfyUI, 8 GiB budget (`--reserve-vram 15.42`), samples 1 and 2 | 9.0 to 9.1 GiB | 2.5 to 2.8 GiB | 23 to 25 s |

- The no-limit row includes about 0.7 GiB of other programs on the card, the budget rows 1.1 GiB that was in use before the second ComfyUI ran anything.
- In all three budgets the two pictures were pixel-identical to the unlimited runs. The 8 GiB budget was not held (9.0 to 9.1 GiB).

**Image to video** (848x480, 93 frames, 30 steps, the shipped file with tiled decode)

| Run | Whole-GPU peak | After the first seconds | ComfyUI process RAM | Time |
|---|---|---|---|---|
| Lab ComfyUI, no VRAM limit, the default picture and prompt (1 run) | 11.6 GiB | 11.6 GiB | 4.0 GiB | 471 s |
| Second ComfyUI, 12 GiB budget (`--reserve-vram 11.42`), sample 3 | 13.2 GiB | 11.7 GiB | 3.8 GiB | 475 s |
| Second ComfyUI, 10 GiB budget (`--reserve-vram 13.42`), sample 4 | 11.2 GiB | 9.7 GiB | 3.8 GiB | 476 s |

- The budget rows include 1.1 GiB that was in use before the second ComfyUI ran anything. The no-limit run started with the previous run's models still on the card.
- In both budgets the peak is a single one-second reading about 19 s into the run, when sampling starts; neither budget was held at that moment.
- Tiled decode is there for the decode step: with the plain VAE Decode node (the example's) the decode held up to 12.8 GiB in the 12 GiB budget and 10.7 GiB in the 10 GiB budget, tiled 11.7 and 9.7 GiB. The clips are the same: 35 to 40 dB PSNR between the tiled and the plain decode of the two samples, measured on the saved .mp4 files.
- With the plain decode and no limit, three 93-frame runs peaked at 13.0 GiB.

**Not verified on 12 GB.** A budget on a 24 GB card is not a 12 GB card: the rest of the system, the driver and other programs differ. The repo holds no smaller (fp8, int8, GGUF) file of the 2B models.

## Required models
See the per-workflow [downloads.md](downloads.md) for the full table with verified links.
Every file below was read from the workflow `.json` files.

```
ComfyUI/models/
├── diffusion_models/  ← cosmos_predict2_2B_t2i.safetensors                      (text to image)
│                      ← cosmos_predict2_2B_video2world_480p_16fps.safetensors   (image to video)
├── text_encoders/     ← oldt5_xxl_fp8_e4m3fn_scaled.safetensors                 (both)
└── vae/               ← wan_2.1_vae.safetensors                                 (both)
```

Each workflow needs 9.06 GB, both together 12.98 GB. The text encoder is the **old** T5-XXL (1.0), not the `t5xxl` file of Flux or SD3.

## Required custom nodes
None. Run on ComfyUI **0.45.3** only; older versions were not tested.

Core nodes used: UNETLoader, CLIPLoader (type `cosmos`), VAELoader, CLIPTextEncode, KSampler, PrimitiveInt, PrimitiveFloat, PrimitiveStringMultiline in both; ResolutionSelector, EmptySD3LatentImage, VAEDecode, SaveImage in text to image; LoadImage, CosmosPredict2ImageToVideoLatent, VAEDecodeTiled, CreateVideo, SaveVideo in image to video; and MarkdownNote (the frontend's note node, not in `/object_info`). The module of each of the 17 backend nodes in `/object_info` of ComfyUI 0.45.3 is `nodes` or `comfy_extras`, and none is marked deprecated.

## Optional custom nodes
None.

## Installation
1. Update ComfyUI (0.45.3 is the tested version).
2. Download the files ([downloads.md](downloads.md), or the Downloads note inside each workflow).
3. Text to image: load `The_frizzy1_cosmos-predict2-t2i-12gb_v1.0.0.json`, write your prompt in group 1, press **Run**.
4. Image to video: load `The_frizzy1_cosmos-predict2-i2v-12gb_v1.0.0.json`, load your picture in group 1, write a prompt that describes the picture and what should happen, press **Run**.

## Recommended settings
**Text to image**

| Setting | Value | Notes |
|---|---|---|
| Size | 1:1, megapixels 1 (1024x1024) | 16:9 gives 1360x768, 2:3 gives 832x1248. Other megapixel values were not tested |
| Steps | 30 | the example graph's value. The authors' script uses 35 |
| CFG | 4 | the example graph's value. The authors' script uses 7. 35 steps / CFG 7 took 27 to 28 s and gave a slightly different picture of the same scene on 2 seeds, not clearly better |
| Negative prompt | empty | the example graph's value. One test, see Known issues |
| Sampler | euler / simple | the example graph's value; others were not tested |
| Pictures per run | 1 | 2 ran once: two different pictures in 46 s; more was not tested |

**Image to video**

| Setting | Value | Notes |
|---|---|---|
| Width x Height | 848 x 480 | the example graph's value; the model file is the 480p one. 480 x 848 drifted in 2 of 2 tests (see Known issues) |
| Frames | 93 | 5.8 s at 16 fps, the example graph's value. 49 frames (3.1 s) ran 3 times at 185 to 186 s. Other lengths were not tested |
| Steps / CFG | 30 / 4 | the example graph's values; others were not tested (the authors' script: 35 / 7) |
| Sampler | euler / simple | the example graph's value; others were not tested |
| Tiled decode | 512 / 64 / 128 / 8 | 128 frames per time tile is more than the 93 frames, so the clip is not cut into time tiles |

## Inputs / Outputs
- **Text to image.** Inputs: a prompt and an optional negative prompt. Output: a PNG in `output/Cosmos/`.
- **Image to video.** Inputs: one picture, a prompt and an optional negative prompt. Output: an .mp4 (h264, 16 fps, no sound) in `output/Cosmos/`.

## Performance
On the machine above. Times are from sending the job to the finished file, all through the API, model files already in the disk cache.

| Workflow | Settings | Time | Runs |
|---|---|---|---|
| Text to image | 1024x1024, 30 steps, first run with the model load | 24 s | 1 |
| Text to image | 30 steps, models loaded: 1024x1024, 1360x768, 832x1248 | 23 to 24 s | 5 |
| Text to image | 35 steps, CFG 7 | 27 to 28 s | 2 |
| Text to image | 2 pictures per run | 46 s | 1 |
| Text to image | both samples in a 12 / 10 / 8 GiB budget (fresh second ComfyUI each) | 23 to 25 s | 6 |
| Image to video | 848x480, 93 frames, 30 steps (plain decode 3 runs, tiled decode 1 run, no limit) | 467 to 476 s | 4 |
| Image to video | the same in a 12 / 10 GiB budget (tiled decode: 2 runs, plain decode: 2 runs) | 475 to 476 s | 4 |
| Image to video | 49 frames (480x848 twice with plain decode, 848x480 once with tiled decode) | 185 to 186 s | 3 |

Video sampling is about 15 s per step on this card; the tiled decode of 49 frames took 8 s in a decode-only run.

RTX 3060 12 GB: Not verified.

## Known issues
- **Video: write the prompt for your picture.** The default prompt describes the default picture `example.png` (a cartoon girl on a hill). With a generic prompt ("gentle natural motion, clouds drift, the camera pushes in") that drawing dissolved into a cloudy sky within the first second (1 run of 93 frames). With the default prompt it stays a drawing and the girl waves (1 run of 93 frames, 1 of 49), but she shrinks as the camera pulls back and her hair changes shape.
- **Video: tall clips drift.** At 480 x 848 the woman-with-hat picture slid out of the frame and the drawing fell apart (2 of 2 tests, 49 frames) → keep 848 x 480. A tall or square picture is cropped to it from the centre.
- **Video: the camera moves anyway.** In both clips whose prompt said "the camera stays still" the camera still moved.
- **Video: things appear and change.** In sample 3 a tree on the left turns brown during the clip; in sample 4 a water splash appears that the prompt did not ask for, and the teeth are rough at this size.
- **Pictures: details.** The default prompt asks for a loupe and the clockmaker has none; in sample 2 the robot arm hovers over the box and does not hold it. 10 pictures were looked at as downscaled sheets (two at full size), too few to say how often hands go wrong.
- **Negative prompt: one test only.** "clocks on the wall, wall clocks" against the default prompt (which asks for clocks) gave a different picture, still with clocks. Not tested in the video workflow.
- **The seed is fixed** (15122026) so the first Run of the text-to-image workflow gives sample 1. Pressing Run again with nothing changed does nothing: type a new seed, or set "control after generate" to `randomize`.
- **Load warning:** ComfyUI logs `unet unexpected` for both model files: training counters (`accum_*`), position-embedding buffers and `_extra_state` entries, no weight tensors.
- **App mode was opened, not run:** in a headless browser on ComfyUI 0.45.3 (frontend 1.57.6) App mode listed the inputs with their labels. The prompt the browser builds from the text-to-image file is the same as the one sent through the API for sample 1; for the video file it differs in one extra `codec: auto` entry on Save Video. Run was not clicked there.
- Not tested: the 14B models, the 720p and 10 fps video files, an end picture (the latent node has an unused `end_image` input), video lengths other than 93 and 49 frames, other samplers, steps or CFG for video, LoRAs, more than 2 pictures per run, non-English prompts, text in the picture.
- The prompts are my own; the lab's standard `prompts.json` was not in the inputs folder.

## Changelog
See [changelog.md](changelog.md).

## Related workflows
- [Hunyuan Video 1.5 I2V · 12 GB](../../hunyuan/video-1.5-i2v-12gb) · [Chroma1-HD](../../chroma/chroma) · [Wan 2.1 GGUF Low-VRAM](../../wan2.1/gguf-lowvram)
