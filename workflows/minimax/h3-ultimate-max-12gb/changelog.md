# Changelog - MiniMax H3 Ultimate Max · 12 GB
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
