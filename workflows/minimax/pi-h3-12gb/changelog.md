# Changelog - pi-H3 (2 or 4 steps) · 12 GB
## v2.0.1-beta (2026-12-20)
- **Fix for ComfyUI 0.49:** the beta opened there with Megapixels 0.4, Upscale off, the older turbo LoRAs, an old prompt and the save name `H3_ultimate`. Now it opens with 0.9, RelayVSR 2x, the right LoRAs and prompt, and saves as `pi-H3_beta`. ComfyUI 0.49 reads a second copy of the settings that is saved in the file, and that copy was old. On 0.47 the file was already right.
- The stable v1.2.0 is unchanged.
- Checked by opening it in ComfyUI 0.47.4 and 0.49.1: both get the right settings. No new test run. Nodes and links are the same.
- v2.0.0-beta moved to `source/`.
## v2.0.0-beta (2026-12-06)
- New file `The_frizzy1_pi-h3-12gb_v2.0.0-beta.json`, next to the stable v1.2.0: my MiniMax H3 Ultimate v2.6.0 graph (every mode, Upscale Off / RelayVSR 2x / Full HD, Frame interpolation 2x, Sol, your LoRAs) with a **Speed** dropdown in place of its Turbo switch: pi-H3 4 steps (default), pi-H3 2 steps, MiniMax turbo, Pika Flex, Pika Flex Turbo, none.
- pi-H3: the 1.5 DWD adapter (4-step or 2-step file), shift 12 / 3, pi-Flow schedule (max_raw_t 1.0, final step 0.5), euler, DWD Decode instead of the VAE decode, as in v1.2.0. On the Ref2VA modes (R2V, Multiframe, ControlNet) it is beta: piFlow's docs say the adapters are made for FL2VA.
- Pika Flex / Pika Flex Turbo: the LoRAs, sigma list or steps, shift and lcm sampler of my Pika H3 Flex v2.1.0 files. MiniMax turbo and none: exactly Ultimate's Turbo on / off.
- Pushed before its test runs; the times went in the same night. Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, models on an NVMe SSD, 5 s) through the ComfyUI frontend export: every mode with pi-H3 4 and 2 steps, MiniMax turbo and the Pika choices in T2V and I2V (Pika Flex also in R2V). T2V 1280x736 with RelayVSR: pi-H3 4 steps 79.4 s / 58.8 s, 2 steps 62.1 s / 39.4 s (first run / again). Every output 124 frames, 24 fps, with sound, the expected size. pi-H3 gave the same video as v1.2.0, MiniMax turbo and Pika the same as Ultimate v2.7.0.
## v1.2.0 (2026-12-06)
- **pi-H3 1.5** adapters (Lakonik, 2 Dec 2026) replace the 1.0 ones: `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors` (and `pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors` for Steps 4). Coming from v1.1.0 you only need the new 2.2 GB adapter.
- The 1.5 schedule from ComfyUI-piFlow's `pi-H3-1_5-DWD` workflow: pi-Flow Scheduler max_raw_t 1.0 and final step 0.5 for both 2 and 4 steps (1.0: 0.93 / 0.96 and 0.6), so the max_raw_t math node is gone. Everything else as v1.1.0: one node, the Upscale with RelayVSR 2x switch, Megapixels = the size you get, text to video, start frame, end frame, both.
- Default prompt in MiniMax's own prompt format: Lakonik says 1.5 is more sensitive to the prompt and wants detailed prompts. The README explains the format.
- Replaces the separate pi-H3 1.5 DWD workflow of 5 Dec (removed; same graph).
- Same speed as 1.0 (RTX 3060, models on an NVMe SSD, the same jobs with both adapters): warm runs −7.8 s to +0.6 s against 1.0, the H3 sampler within 4 s. In the first pass 3 of the 1.5 first runs were 12.0 to 14.3 s slower outside the H3 steps; run again they matched 1.0.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, models on an NVMe SSD, 5 s) through the ComfyUI frontend export, warm: 2 steps 864x480 36.7 s, 2 steps 1280x736 with RelayVSR 41.3 s, 4 steps 1280x736 with RelayVSR 61.1 s, 4 steps start frame 960x960 with RelayVSR 57.8 s, 4 steps 2560x1440 with RelayVSR 270.8 s; end frame and start + end frame at 864x480 / 640x640 once each. Every output 124 frames, 24 fps, with sound.
- v1.1.0 (1.0 adapters) kept in `source/`.
## v1.1.0 (2026-12-05)
- **Upscale with RelayVSR 2x** is a switch on the node (was a separate bypassed node that doubled the size). **Megapixels stays the size you get**: with the switch on, H3 makes half the width and height (rounded up to its 32 px grid), RelayVSR 2x doubles it and a centre crop of at most 32 px gives your size. 0.9 = 1280x736 from a 640x384 draft, 3.5 = 2560x1440 from 1280x736.
- With the switch on, the start and end frames go in at the half size H3 makes (centre crop, no stretching).
- ComfyUI checks the RelayVSR loaders even with the switch off: the two RelayVSR files (5.3 GB) are now listed as required, or point the loaders at any file you have.
- How to use note: the switch, the 4-step file, the RTX 3060 times for 2 and 4 steps (4 Dec) and v1.1.0's RelayVSR runs.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`, models on an NVMe SSD, 5 s) through the ComfyUI frontend export: 2 steps 864x480 57.7 s, 2 steps 1280x736 with RelayVSR 56.1 s, 4 steps 1280x736 with RelayVSR 68.9 s, 4 steps start frame 1280x736 with RelayVSR 70.1 s, 4 steps 2560x1440 with RelayVSR 272.4 s.
- v1.0.0 kept in `source/`.
## v1.0.0 (2026-12-01)
- Initial release. MiniMax H3 FL2VA (pruned int8) + Lakonik's pi-H3 2-step DWD adapter, with the recipe from ComfyUI-piFlow's `pi-H3-DWD` workflow: euler, pi-Flow Scheduler (max_raw_t 0.93 / 0.96, final step 0.6), shift 12 / 3, CFG 1, DWD Decode.
- One node: text to video, start frame, end frame or both; seconds → frames (24 fps, 17k + 5); aspect ratio + megapixels → size (x32); a Steps setting (2 or 4, with the matching adapter file); a sparse-attention switch (off); App mode.
- One adapter loader: with both the 2- and 4-step loaders in one graph (as in ComfyUI-piFlow's workflow) a 2-step run took 95 s instead of 47 s on the RTX 3060.
- RelayVSR 2x as its own bypassed node.
- Tested on the RTX 3060 12 GB (ComfyUI 0.47.0, `--use-ck-attention`): text to video 56.8 s, start frame 58.5 s, start + end frame 59.9 s (864x480, 5 s); 1280x736 113.9 s; with the 2x node 81.8 s. Peak VRAM 11.3 to 11.4 GiB, ComfyUI RAM 18.4 to 20.8 GB.
- Needs the ComfyUI-piFlow node pack (tested at commit 4355cc4).
