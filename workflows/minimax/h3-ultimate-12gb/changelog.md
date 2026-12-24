# Changelog - MiniMax H3 Ultimate · 12 GB
## v3.1.0 (2026-12-24)
- **Change only the Seed and the text encoder doesn't run again.** The first clip's prompt is now read outside the loop, so ComfyUI keeps it for the next Run. With Loop off that is the whole video. On the RTX 3060, as it opens: 148.4 s with another seed. v3.0.0 took 377.5 s.
- **Loop: the prompts of clip 2 and later are read in one go**, in a small loop of their own, instead of one before every clip. ComfyUI still reads them again on every Run: it keeps nothing that sits inside a loop.
- New input **Reference video (<Video 1>)** for R2V, with its sound. Off by default, and slow.
- The example prompt is the same rainy neon street as before, now with a spoken line and music. It still opens with MiniMax turbo, RelayVSR 2x, Megapixels 0.9 (1280x736), 5 s, Better sound on, Loop off.
- **Sparse attention stays Sol**, so ComfyUI 0.47 still runs this file. Ultimate Max v1.6.0 has Spark, which needs ComfyUI 0.49.
- The same graph change as Ultimate Max v1.6.0. Still ComfyUI's own nodes only.
- Tested on 24 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4, started without `--use-ck-attention`), jobs sent with a script, one run each. T2V as it opens: 160.2 s on the first run (right after another workflow), 148.4 s with another seed. Highest VRAM reading while it ran: 11.6 GB of 12 GB.
- **Not tested:** the prompt now in the file (the runs used an earlier example prompt), and the file was not opened in ComfyUI's own page. Loop and the other modes did not run on this file. The same change ran in every mode except Ripple in Ultimate Max v1.6.0, on a 24 GB server card. The Reference video did not run here.
- v3.0.0 moved to `source/`.

## v3.0.0 (2026-12-23)
- **Now the same workflow as [Ultimate Max](../h3-ultimate-max-12gb), without the three node packs.** Built from Ultimate Max v1.5.0 by taking out Speed pi-H3 (ComfyUI-piFlow), Upscale Steppe 2x (ComfyUI-Steppe) and Mode Ripple (ComfyUI-WepeNerd). ComfyUI's own nodes only, as before.
- New from Ultimate Max: **Loop** (a longer video out of several clips), **Better sound** (on by default), the **Model** dropdown (Auto / FL2VA / Ref2VA, only that file loads), the 12 numbered groups inside.
- New switch **Reference sound: put its own file on the video**, off by default. H3 never plays your Reference sound itself: it makes new sound that sounds like it, and that copy can come out metallic. With the switch on, the saved video gets your file as its sound, untouched. Needs the Reference sound box switched on (R2V, Multiframe, ControlNet). A sound longer than the clip is cut off at the end of the clip. Loop ignores it.
- **MiniMax turbo runs 8 steps in every mode** (R2V, Multiframe and ControlNet ran 4) and on `euler` (was `res_multistep`). New file for those three modes: `minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors` (2.0 GB). The same seed gives another clip than in v2.7.1.
- **Gone: Upscale "Full HD"** (the gentle H3 refine). Set Megapixels 2.0 for 1920x1088: 589.3 s for 5 s with RelayVSR 2x on the RTX 3060. The latent upscaler, the Regenerate-2K LoRA and the Ref2VA turbo 4-step LoRA are no longer used.
- It opens as before: T2V, MiniMax turbo, RelayVSR 2x, Megapixels 0.9 (1280x736), 5 s. Better sound is on now.
- The seven files it needs to open: 47.5 GB. All 17: 79.4 GB.
- Tested on 23 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4, `--use-ck-attention`), loaded in ComfyUI's own page and queued from there, one run each: T2V as it opens 487.9 s first run, 377.5 s again. Every mode, every Speed, Upscale Off, Frame interpolation, Sparse attention and Loop ran: the times are in the README. Not opened in ComfyUI 0.49.
- Reference sound test: ControlNet, same seed, switch off 225.4 s and on 175.0 s. The picture is the same, frame for frame. Waveform match of the video's sound with the file: 0.996 on, 0.748 off.
- v2.7.1 moved to `source/`, with its README.
- **Slower as it opens than v2.7.1**: 377.5 s against 112.9 s for 5 s at 1280x736 on the RTX 3060 (same PC, same hour). The Loop part makes ComfyUI load the text encoder again on every run, and Better sound adds a second pass (247.8 s with Better sound off).

## v2.7.1 (2026-12-20)
- **Fix for ComfyUI 0.49:** v2.7.0 opened there with Megapixels 0.4, Upscale off and the older turbo LoRAs (v1.0 and v0.1). Now it opens with 0.9, RelayVSR 2x and the turbo LoRAs v1.2 and v1.0. ComfyUI 0.49 reads a second copy of the settings that is saved in the file, and that copy was old. On 0.47 the file was already right.
- README: clearer text about the `adaln_proj` lines in the ComfyUI window.
- Checked by opening it in ComfyUI 0.47.4 and 0.49.1: both get the right settings. No new test run. Nodes and links are the same.
- v2.7.0 moved to `source/`.
## v2.7.0 (2026-12-06)
- **Speed** dropdown in place of the Turbo switch: **MiniMax turbo LoRA** (default, v2.6.0's Turbo on), **Pika Flex (6 steps)**, **Pika Flex Turbo (4 steps)** or **None** (20 steps, v2.6.0's Turbo off). Picking Pika sets up the Pika LoRA for the mode's H3 model (FL2VA or Ref2VA), Pika's 6-step sigma list or 4 steps `simple` with shift 6 / 12, and the `lcm` sampler, from my Pika H3 Flex v2.1.0 files. The Pika LoRA replaces the turbo LoRA (no stacking). Lazy switches: only the chosen files load. Core nodes only.
- Same video: MiniMax turbo = v2.6.0 at the same seed (T2V and R2V, frame-identical, same sound); Pika Flex and Pika Flex Turbo = the Pika H3 Flex v2.1.0 files (T2V and R2V).
- Both Pika choices ran in all 8 modes. Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, models on an NVMe SSD, 5 s), T2V 1280x736 with RelayVSR 2x: MiniMax turbo 110.4 s / 99.3 s, Pika Flex 89.8 s / 80.7 s, Pika Flex Turbo 72.1 s / 61.9 s, None 179.4 s (first run / again). Every mode and speed in the README.
- Four new loaders (Pika LoRAs, 4.6 GB), checked in every mode: downloads.md and the Downloads note list them.
- Notes and README: the Speed choices, the new NVMe time table, a link to the pi-H3 beta (this workflow + pi-H3, needs ComfyUI-piFlow). The hard-disk tip is gone (every time is on the NVMe now).
- v2.6.0 kept in `source/`.
## v2.6.0 (2026-12-05)
- **Upscale** dropdown (was Full HD): Off / **RelayVSR 2x (default)** / Full HD 1088p. **Megapixels is always the size you get.** With RelayVSR 2x, H3 makes the video at half the width and height (rounded up to its 32 px grid), RelayVSR 2x (LightX2V int8, 1 step, core RelayVSR nodes) doubles it and a centre crop of at most 32 px gives your size. Opens at **Megapixels 0.9 = 1280x736 from a 640x384 draft**: 116.0 s on the RTX 3060, against 418.6 s for 1280x736 made by H3 itself.
- **Frame interpolation 2x, RIFE (beta)**: core `Load Frame Interpolation Model` + `Run Frame Interpolation Model` with Comfy-Org's `rife_v4.25.safetensors` (22.7 MB): 24 fps in, 48 fps out, same sound, after every mode and Upscale option. Off by default. Adds 11.8 s at 1280x736.
- **Sparse attention, Sol**: core `Model Sparse Attention` (sol-attn, tau 1.3, from 20 % of the steps) on the H3 model. Off by default. 1280x736 without Upscale: 338.1 s instead of 418.6 s.
- **Reference sound** (`<Audio 1>`): a bypassed Load Audio wired to H3's core standalone reference audio, for R2V, Multiframe and ControlNet.
- **Fix: a first frame keeps its own shape.** The size comes from the picture at your Megapixels and the picture is centre-cropped to the size H3 makes. Up to v2.5.0 `MiniMax H3 Image to Video` stretched it to the Aspect ratio size although the label said the shape was kept.
- **Inputs, modes and output** note beside the 9 inputs: what each input is, that it starts bypassed and how to switch it on (Ctrl+B), which mode uses it, every mode, and what comes out where. How to use: every setting, both time tables, tips. Downloads note: RelayVSR, RIFE, w6a8.
- Fixed stale notes: Full HD was "not run on a 12 GB card yet" (it ran in v2.5.0: 718.5 s) and "ComfyUI 0.44 or newer" (needs 0.47).
- New required files (ComfyUI checks every loader): the two RelayVSR files (5.3 GB) and the RIFE model (22.7 MB).
- README troubleshooting: the "ERROR lora ... adaln_proj ... '[96768, 8]'" log lines are harmless (the fl2v turbo v1.2 LoRA carries weights for the full model's adaln input; the pruned files skip them). Every v2.5.0 and v2.6.0 time was measured with them.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, models on an NVMe SSD, 5 s), through the ComfyUI frontend export: T2V 1280x736 with RelayVSR 2x 116.0 s, Upscale Off 418.6 s, Sparse attention 338.1 s, Frame interpolation +11.8 s, 864x480 Off 170.3 s (first run after starting ComfyUI). I2V 112.8 s, last frame 112.6 s, first + last 124.7 s, R2V 82.0 s, R2V + sound reference 86.9 s, Multiframe 87.3 s, ControlNet 204.4 s, Extend 126.4 s, 3.5 MP 493.6 s, Full HD 721.6 s.
- v2.5.0 kept in `source/`.
## v2.5.0 (2026-12-01)
- Newer turbo LoRAs from lightx2v/Minimax-h3-Turbo: **fl2v turbo 8-step v1.2** (was Comfy-Org v1.0) and **ref2v turbo 4-step v1.0** (was Comfy-Org v0.1). Same steps (8 / 4). The two "Your LoRA" slots point at the new fl2v file by default (strength 0 = not loaded).
- App mode: First frame, Last frame, Mode, Prompt, Length, Aspect ratio, Megapixels, Turbo, Seed, Full HD. Labels say the maths: 24 fps rounded up to 17k + 5 frames; megapixels to sides on a 32 px grid.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, 0.4 MP, 5 s): T2V 152.0 s, R2V (two references) 108.7 s with the Ref2VA model load, start frame 169.8 s, T2V + Full HD 718.5 s (1952x1088, the first Full HD run on a 12 GB card), peak VRAM 11.6 to 11.7 GiB, ComfyUI RAM 17.9 to 18.7 GB. Same prompt and seed with fl2v v1.0: 161.3 s; with v1.2: 158.6 s.
- Corrected 2 Dec: the first R2V time here (152.6 s) came from a test that ran as text to video (the test converter didn't pass the Mode dropdown's index; ComfyUI does). The workflow file is unchanged.
- v2.4.0 kept in `source/`.
## v2.4.0 (2026-11-14)
- **Full HD (1088p)** dropdown on the node, **Off** by default, so the default output is the same as v2.3.0. **Gentle H3 refine (sigma 0.55)** = the H3 Relight recipe: H3 latent upscaler to short side 1088, then 3 Regenerate-2K steps on H3 FL2VA (sigmas 0.55, 0.4, 0.2, 0.0), CFG 1, euler, Comfy Kitchen attention on the refine model. The draft's sound is kept. Core nodes only; the refine reuses the FL2VA loader instead of loading the file twice.
- New on the node: Full HD, Gentle refine sigmas, Latent upscaler and Regenerate-2K LoRA file pickers.
- Two new files (2.7 GB): the H3 latent upscaler and the Regenerate-2K LoRA. ComfyUI checks their loaders in every mode, so download them or point the loaders at any file you have.
- Relight's RealESRGAN x2 option is not ported (its model was not on the test server, so it could not be checked).
- Needs ComfyUI 0.44+. Tested on ComfyUI 0.45.3 (RTX PRO 4000 24 GB, 64 GB RAM, sage attention), default T2V, 864x480, 5.2 s: Full HD Off 1 min 42 s, peak RAM 8.0 GB; Gentle H3 refine 5 min 55 s, peak RAM 18.2 GB, output 1952x1088. The refine keeps the shot and adds real detail (hair, earring, skin); the face and expression shift a little. Not run on the RTX 3060.
- How to use note: settings list, Full HD, tips, attention line (--use-sage-attention / --use-ck-attention), Tested on line. Downloads note: the two new files.
- v2.3.0 kept in `source/`.

## v2.3.0
- **Extend keeps the clip's sound**: the clip's last 0.9 s of audio go into the H3 guide with its last 22 frames (core `TrimAudioDuration` + `Add Guide for MiniMax H3`), so the sound doesn't jump at the join. New switch **Extend: keep the clip's sound** (on by default, off for silent clips).
- Tested on the RTX 3060 (ComfyUI 0.39.2, 0.4 MP, 5 s): every mode validated; Extend 3 min 51 s–3 min 53 s with the sound, 3 min 31 s–3 min 33 s without. Music test: first 0.9 s envelope match 0.961 on vs -0.016 off.
- How-to note: long videos = run Extend again on the result.
- v2.2.0 kept in `source/`.

## v2.2.0
- **Inputs start bypassed**, so T2V runs right after loading, without any image or video. Before, ComfyUI checked the file of every input loader before a run, also in modes that never read it, so T2V failed when the example files weren't there.
- Un-bypass (Ctrl+B) only the inputs your mode uses and keep everything you are not using bypassed (How to use note + README).
- If the mode needs the First frame, Last frame or Video and it is still bypassed, the run stops at a "Needs ..." node (3 s, before any model loads) instead of quietly making a T2V. Core nodes only (Switch + RepeatImageBatch / GetVideoComponents).
- **Your LoRAs:** two LoRA slots on the node (core LoRA loaders, strength 0 = off).
- The node's input sockets are named after their inputs (First frame, Last frame, ...) instead of on_true_1, image_2.
- Tested on the RTX 3060: T2V as shipped (all 8 inputs bypassed), 0.4 MP, 5 s: 3 min 00 s from start to finished (models loaded fresh after another job), 864×480, 124 frames, with sound. I2V with the First frame still bypassed: stopped after 3.0 s at "Needs the First frame".
- v2.1.1 kept in `source/`.

## v2.1.1 (day-one fix)
- Extend tested on the RTX 3060: 0.4 MP, 5 s, 4 min 31 s from a cold start, peak VRAM 11.5 GB; the clip continues the input's last 0.9 s.
- The Extend switch moved into the FL2VA path, so the main node has 46 nodes inside again (as in the video).
- README: Quick start, what to download for T2V/I2V only (~42 GB) and what to do with the loaders you skipped, 32 GB system RAM, stay at 0.4 / 0.9 MP (1.5 MP timed out), 0.9 MP times, troubleshooting.
- Same tips in the How to use note inside the workflow.
- v2.1.0 kept in `source/`.

## v2.1.0
- New mode **Extend (continue a clip)**: the video input's last 22 frames are anchored at frame 0 of a new FL2VA clip (MiniMaxH3AddGuide), so H3 continues your clip. Core nodes only (GetVideoComponents, GetImageSize, ImageFromBatch).
- The video input is now shared by ControlNet (pose) and Extend: `Video (ControlNet pose / Extend)`.
- Character swap is linked to the separate [Viggle-Animate (H3)](../viggle-animate-h3) workflow (it needs a node pack; this one stays core-only).
- Not benchmarked yet: the 7 measured modes are unchanged; Extend has no time in the table.
- Previous version kept in `source/The_frizzy1_minimax-h3-ultimate-12gb_v2.0.0.json`.

## v2.0.0
- Rebuilt with ComfyUI subgraphs: one node with the settings you change (mode / model version switches, prompt, size, length, seed, model files); every step is inside it in colour-coded groups (blue models, green inputs, purple prompt, orange sampling, yellow decode, grey switches), one nested node per model path.
- Every loader carries its download link, so ComfyUI's missing-models panel offers a Download button per file.
- Previous version kept in `source/The_frizzy1_minimax-h3-ultimate-12gb_v1.0.0.json`.

## v1.0.0
- Initial release: all 7 local H3 modes behind one dropdown, lazy model loading, turbo LoRAs, notes with direct download links.
