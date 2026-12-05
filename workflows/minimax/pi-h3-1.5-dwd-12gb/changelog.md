# Changelog - pi-H3 1.5 DWD (2 or 4 steps) · 12 GB
## v1.0.0 (2026-12-05)
- Initial release, as its own workflow next to [pi-H3](../pi-h3-12gb) v1.1.0 (which keeps the pi-H3 1.0 adapters). Same one node, same settings, same **Upscale with RelayVSR 2x** switch, Megapixels stays the size you get.
- Lakonik's **pi-H3 1.5** DWD adapters (2 Dec 2026): `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors` (and the 4-step file for Steps 4).
- The 1.5 schedule from ComfyUI-piFlow's `pi-H3-1_5-DWD` workflow: pi-Flow Scheduler max_raw_t 1.0 and final step 0.5 for both 2 and 4 steps (1.0: 0.93 / 0.96 and 0.6). Everything else as in pi-H3 v1.1.0: euler, shift 12 / 3, CFG 1, DWD Decode.
- Default prompt written in MiniMax's own prompt format (`integrated_multimodal_description` / `overall_soundscape` / `non_diegetic_music`): Lakonik says 1.5 is more sensitive to the prompt.
- Video saved to `output/pi-H3-1.5/`.
- Tested on an RTX 3060 12 GB (32 GB RAM, ComfyUI 0.47.0, models on a SATA hard disk) against pi-H3 v1.1.0, same prompt, warm runs back to back: 2 steps at 864x480 35.0 s (1.0: 34.5 s), 4 steps 64.4 s (1.0: 69.2 s); 4 steps at 3.5 MP with RelayVSR gave 2560x1440 in 310.4 s warm. Every output checked: 124 frames, 24 fps, sound.
- Needs the ComfyUI-piFlow node pack, tested at commit 4355cc4 (the newer commits only add the 1.5 workflows).
