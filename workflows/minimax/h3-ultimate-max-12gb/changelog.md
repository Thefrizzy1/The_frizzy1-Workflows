# Changelog - MiniMax H3 Ultimate Max · 12 GB
## v1.6.0 (2026-12-23)
- **Opens at Megapixels 0.9 (1280x736)**. The example prompt is the same rainy neon street as before, now with a spoken line and music. Speed pi-H3 4 steps, Upscale Steppe 2x and Loop off stay. v1.5.0 opened at Megapixels 2.0 (1920x1088): set 2.0 to get that back.
- **Change only the Seed and the text encoder doesn't run again.** The first clip's prompt is now read outside the loop, so ComfyUI keeps it for the next Run. With Loop off that is the whole video.
- **Loop: the prompts of clip 2 and later are read in one go**, in a small loop of their own, instead of one before every clip. ComfyUI still reads them again on every Run, because it keeps nothing that sits inside a loop (tried with the loop's own cache switch: no difference). The clips themselves are the same, frame for frame, as with the old loop.
- **Size of the graph:** one Run sends 315 nodes to ComfyUI. v1.5.0 sent 270. The 45 more are the first clip's prompt nodes, which now exist outside the loop as well; ComfyUI gives no other way to keep them between Runs. Inside the loop the Better sound pass no longer has its own copy: the prompt loop makes both from one set.
- New input **Reference video (<Video 1>)** for R2V, with its sound. Off by default. Slow: the 3 s test clip took 307.4 s with it and about 50 s without.
- **Sparse attention is now Spark** (ComfyUI's own node, off by default). It only switches on when H3 itself makes a big picture. At 1280x736 with Upscale Off it took 104 s against 170 s and the picture changed. With Steppe 2x at the same size H3 works at half size and Spark did nothing: same picture, same time.
- **Needs ComfyUI 0.49 or newer and ComfyUI-piFlow 1.4.4 or newer.** Still three node packs. ComfyUI-KJNodes' low-VRAM nodes were tried and left out: on the 24 GB card they changed neither the time nor the VRAM reading.
- README: a section on other versions of the H3 model and how to load one.
- Tested on 23 Dec 2026 on a 24 GB server card (ComfyUI 0.49.3, piFlow 1.4.4, Steppe 2.0.0, WepeNerd 0.2.0), jobs sent with a script. As it opens, 5 s at 1280x736: 86.7 s on the first run, 80.6 s with another seed. Loop, 2 clips of 3 s at Megapixels 0.4: 92.9 s, 88.6 s with another seed. 3 clips: 145.2 s. Also ran on this file: I2V, Last frame, First + last, Extend, Multiframe, R2V, R2V with Reference sound, ControlNet with the sound's own file, Frame interpolation, Upscale Off with Spark, MiniMax turbo, Speed None, and Loop with I2V, First + last and Extend. Every clip had the right size, frame count and a sound track. The server's VRAM reading was about 23.1 GB on every job: ComfyUI 0.49 fills the card, so it says nothing about 12 GB.
- On the RTX 3060 12 GB (24 Dec 2026, ComfyUI 0.47.4, started without `--use-ck-attention`, piFlow 1.4.3, Steppe 1.4.1, jobs sent with a script, one run each): as it opens, 5 s at 1280x736, 221.3 s on the first run and 185.0 s with another seed. Loop, 2 clips of 3 s at Megapixels 0.4: 161.2 s, 167.1 s with another seed. Highest VRAM reading: 11.7 GB of 12 GB. ComfyUI 0.47 has no Spark, so the switched-off Sparse attention node was set to Sol for these runs; the file as it is needs 0.49.
- **Not tested:** the prompt now in the file (every run used an earlier example prompt). On the RTX 3060 only those runs, and the file was not opened in ComfyUI's own page. Ripple, RelayVSR 2x, pi-H3 2 steps, Pika Flex and Pika Flex Turbo did not run (their files were not on the server). The Reference video ran on an earlier build of v1.6.0 only.
- v1.5.0 moved to `source/`.
## v1.5.0 (2026-12-23)
- New switch **Reference sound: put its own file on the video**, off by default. H3 never plays your Reference sound itself: it makes new sound that sounds like it, and that copy can come out metallic. With the switch on, the saved video gets your file as its sound, untouched. H3 still hears the sound while it makes the clip.
- Needs the **Reference sound** box switched on (R2V, Multiframe, ControlNet). A sound longer than the clip is cut off at the end of the clip. Loop ignores the switch.
- With the switch off it works as v1.4.1. No new files or node packs.
- [MiniMax H3 Ultimate](../h3-ultimate-12gb) v3.0.0 is now this workflow without the three node packs.
- Tested on 23 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4), one run each: ControlNet with a reference picture and a 3 s reference sound, MiniMax turbo, RelayVSR 2x, Megapixels 0.4, same seed: switch off 176.2 s, on 201.5 s. The picture is the same, frame for frame. Waveform match of the video's sound with the file: 0.996 on, 0.748 off. R2V as it opens (pi-H3 4 steps, Steppe 2x) at Megapixels 0.4 with the switch on: 104.6 s. Loop, 2 clips of 3 s, with the switch on (ignored): 634.1 s. **T2V as it opens (1920x1088, 5 s, pi-H3 4 steps, Steppe 2x, Better sound on): 566.4 s**, with the models already loaded from the runs before. Ripple was not run again.
- v1.4.1 moved to `source/`.
## v1.4.1 (2026-12-22)
- **Fixed: `NaN` or `custom` in a "length" box** ("Last 22 frames", "New frames"), with the error `Failed to convert an input value to INT: length, custom`. Another node pack can turn every box called "length" into a list with words in it. The three boxes this could break now get their number through a wire, so it can't stop the workflow anymore.
- Same settings and results as v1.4.0. No new files or node packs.
- Tested on 22 Dec 2026 on the RTX 3060 12 GB, with that problem imitated: T2V as it opens at Megapixels 0.9, and Extend + Loop with two clips.
- v1.4.0 moved to `source/`.

## v1.4.0 (2026-12-20)
- New switch **Loop**, off by default: makes a longer video out of several clips in one run. You set the length of one clip and of the whole video. Every next clip starts from the last 22 frames and the sound of the clip before.
- A prompt for every clip: put a line with `---` between them.
- Works with Extend too. ControlNet and Ripple ignore it.
- With Loop off it works as in v1.3.2. No new files or node packs: the loop uses ComfyUI's own nodes.
- Tested on 19 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4): videos of 15, 20 and 30 s. On ComfyUI 0.49.1 the workflow opens with the right settings, but I haven't rendered a Loop video there.
- v1.3.2 moved to `source/`.

## v1.3.2 (2026-12-20)
- Easier notes: four steps for the first time, and one table for every model file with the full folder. Files go directly in that folder, with the same name.
- ComfyUI 0.49: the Upscale list showed two old choices that did the same as Off, and clips were saved as `H3_ultimate`. Both fixed.
- The settings and nodes are the same as v1.3.1.

## v1.3.1 (2026-12-16)
- **Fixed: the model files are dropdowns now.** FL2VA, Ref2VA, RelayVSR (2), Ripple and RIFE were text boxes, so you had to type the file name. Now you pick it from a list, and the RIFE list only shows RIFE files.
- You still only need the files you use. ComfyUI can warn about the others when you open the workflow: press Run anyway.
- Nothing else changed: same settings, same nodes in the run. v1.3.0 moved to `source/`.

## v1.3.0 (2026-12-16)
- New switch **Better sound**, on by default. The speed LoRAs and adapters can make the sound metallic. Now normal H3 redoes the sound after the clip is made, while it looks at the finished clip, so the words stay on the lips. The picture is exactly the same with it on or off. About half a minute extra per 5 s clip. Quiet scenes like rain can come out softer with it on. Not used in Ripple (keeps your clip's own sound) and Speed None (already normal H3).
- **Megapixels is now always the size you get**, with every Upscale choice: 0.9 = 1280x736, 2.0 = 1920x1088, 3.5 = 2560x1440.
- **Upscale** has three choices: Steppe 2x (default), RelayVSR 2x, Off. "Steppe 2x on top" and "Full HD" are gone: set a bigger Megapixels instead.
- **It now opens at Megapixels 2.0 (1920x1088)**, it was 0.9 (1280x736). Megapixels 0.9 is faster. The new default has not been timed.
- The inside of the node is tidied up: 12 numbered groups with their own colours, a short note on how to read it, and one Speed part instead of two. Still only the H3 file and the speed file you choose are loaded.
- **MiniMax turbo now runs 8 steps on Ref2VA too.** It ran 4 steps there before. The workflow picks the right 8-step LoRA for the model by itself, also with Model on Auto. New file for R2V, Multiframe and ControlNet with MiniMax turbo: `minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors` (2.0 GB). The 4-step one is no longer used.
- No new node packs.
- Tested on 16 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4): all nine modes and all six Speed choices with the switch on. T2V at Megapixels 0.9 (1280x736, 5 s, pi-H3 4 steps, Steppe 2x): 144.1 s first run, 118.3 s second. 1920x1088, 5 s, MiniMax turbo + Steppe 2x: 347.1 s first run, 320.5 s second (314.1 s and 293.4 s with Better sound off). The smaller **w6a8** FL2VA file (16.0 GB) works too: type its name at FL2VA model.
- Also ran on ComfyUI 0.49.1 with only the three node packs: T2V with pi-H3 4 steps, Steppe 2x and RelayVSR 2x.

## v1.2.0 (2026-12-15)
- New **Model** dropdown: **Auto**, **FL2VA** or **Ref2VA**. Auto picks by Mode, as before. Only the model you choose is loaded, in every mode.
- You only need the model file you use. The FL2VA file had to be there before, even when it wasn't used. Both model file names are text boxes now.
- **Fixed: MiniMax turbo used the wrong sampler.** It now runs on `euler`, as its makers do, instead of `res_multistep`. In R2V (4 steps) the old sampler gave a grey haze and things that don't belong in the shot. In T2V (8 steps) both samplers gave a clean picture in my two test shots.
- pi-H3 (the default), Pika Flex, Pika Flex Turbo and None work as before. No new files or node packs.
- v1.1.0 moved to `source/`.
- Tested on 15 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4): all nine modes on both models, and MiniMax turbo in R2V and T2V. Times are in the README.

## v1.1.0 (2026-12-15)
- **Steppe 2x** is built in as an Upscale choice and is now the default: H3 at half size, Steppe doubles it before the decode. Hair and signs are sharper than with RelayVSR 2x; RelayVSR 2x is still there and is the fastest. **Steppe 2x on top** gives 2560x1472.
- New mode **Ripple (edit a clip)**: edit one frame of a clip and Ripple carries the edit through the whole shot (WepeNerd's Ripple LoRA + Pika Flex, 6 steps). The clip keeps its sound.
- Needs three node packs now: ComfyUI-piFlow 1.4.3+, **ComfyUI-Steppe 1.4.1+** and **ComfyUI-WepeNerd**.
- The How to use note says the best way to run it first (it's how the workflow opens), then what to set if you want something else. The input boxes are in two columns and no longer overlap.
- The default needs 42.8 GB of files (47.6 GB before).
- v1.0.0 moved to `source/`.
- Tested on 15 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4, `--use-ck-attention`, models on an NVMe SSD): default T2V 122.2 s first run, 94.0 s second. Every mode was run; all times are in the README.

## v1.0.0 (2026-12-08)
- New workflow: **MiniMax H3 Ultimate Max**. It is the pi-H3 v2.0.0-beta graph (`../pi-h3-12gb/The_frizzy1_pi-h3-12gb_v2.0.0-beta.json`) under its own name. It has every MiniMax H3 mode (T2V, I2V, last frame, first + last frame, R2V, Multiframe, ControlNet, Extend), Upscale Off / RelayVSR 2x / Full HD, Frame interpolation 2x, Sparse attention and your LoRAs, with a **Speed** dropdown: pi-H3 4 steps (default), pi-H3 2 steps, MiniMax turbo, Pika Flex, Pika Flex Turbo, None.
- Needs one node pack, **ComfyUI-piFlow 1.4.3 or newer** (for the pi-H3 1.5 adapters). [MiniMax H3 Ultimate](../h3-ultimate-12gb) stays core nodes only.
- Renamed the node, the How to use note and the save prefix (`video/H3_Ultimate_Max`). The graph and settings are unchanged from the beta.
- Tested on 8 Dec 2026 on the RTX 3060 12 GB (ComfyUI 0.47.4, `--use-ck-attention`, ComfyUI-piFlow 1.4.3, models on an NVMe SSD, 5 s T2V). pi-H3 4 steps at 1280x736 with RelayVSR: 96.0 s on the first run after starting ComfyUI, 56.0 s on the second. 2 steps: 46.1 s / 45.8 s. At 864x480, Upscale Off: 4 steps 88.4 s, 2 steps 62.1 s (first runs at that size). MiniMax turbo: 198.7 s on its first run, 98.9 s warm. Every output had 124 frames at 24 fps, with sound, at the expected size.
