# Changelog - pi-H3 1.5 DWD (2 or 4 steps) · 12 GB
## v1.0.0 (2026-12-05)
- Initial release, as its own workflow next to [pi-H3](../pi-h3-12gb) v1.1.0 (which keeps the pi-H3 1.0 adapters). Same one node, same settings, same **Upscale with RelayVSR 2x** switch, Megapixels stays the size you get.
- Lakonik's **pi-H3 1.5** DWD adapters (2 Dec 2026): `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors` (and the 4-step file for Steps 4).
- The 1.5 schedule from ComfyUI-piFlow's `pi-H3-1_5-DWD` workflow: pi-Flow Scheduler max_raw_t 1.0 and final step 0.5 for both 2 and 4 steps (1.0: 0.93 / 0.96 and 0.6). Everything else as in pi-H3 v1.1.0: euler, shift 12 / 3, CFG 1, DWD Decode.
- Default prompt written in MiniMax's own prompt format (`integrated_multimodal_description` / `overall_soundscape` / `non_diegetic_music`): Lakonik says 1.5 is more sensitive to the prompt.
- Video saved to `output/pi-H3-1.5/`.
- Tested on an RTX 3060 12 GB (ComfyUI 0.47.0) through the frontend export: 2 and 4 steps at 864x480, 4 steps with RelayVSR at 1280x736 and 2560x1440, start frame at 960x960; every output 124 frames, 24 fps, with sound. No published times yet: the first test had the models on a slow hard disk. Same adapter size and step count as pi-H3 1.0.
- Needs the ComfyUI-piFlow node pack, tested at commit 4355cc4 (the newer commits only add the 1.5 workflows).
