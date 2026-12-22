# Changelog - MiniMax H3 Character Swap · 12 GB
## v1.3.1 (2026-12-20)
- **Fix for ComfyUI 0.49:** v1.3.0 opened there with the old 4-step turbo LoRA, 4 steps, the old swap LoRA and the Steppe upscale off. Now it opens with the 8-step LoRA v1.1, 8 steps, Character Swap v1.5 and the upscale on. ComfyUI 0.49 reads a second copy of the settings that is saved in the file, and that copy was old. On 0.47 the file was already right.
- The two notes also showed their old text there. Fixed.
- Correction to v1.3.0: "tested on ComfyUI 0.49.1" was a run sent with a script that had the right settings. The file itself was not opened in the ComfyUI page, so this was missed.
- Checked by opening it in ComfyUI 0.47.4 and 0.49.1: both get the right settings. No new test run. Nodes and links are the same.
- v1.3.0 moved to `source/`.
## v1.3.0 (2026-12-16)
- **Turbo now runs 8 steps on the euler sampler**, with LightX2V's 8-step ref2v LoRA v1.1. Before: the 4-step LoRA on `res_multistep`, which is not the sampler its makers use.
- New switch **Upscale 2x (Steppe)**, on by default: H3 still works at 0.4 MP, then Steppe doubles width and height. A vertical clip comes out at 960x1664 instead of 480x832.
- Needs one node pack now: **ComfyUI-Steppe 1.4.1+**. Two new files: the 8-step LoRA (2.0 GB) and the Steppe model (0.5 GB).
- Tested on 16 Dec 2026 on the RTX 3060 12 GB with ComfyUI **0.49.1** (`--use-ck-attention`): dance -> raccoon, the whole 9.4 s clip in 2 passes, 1094.0 s (18 min 14 s), first run after starting ComfyUI. Peak VRAM 11,653 MiB, ComfyUI RAM 21.3 GB. It takes longer than v1.2.0: twice the steps, plus the upscale.
- v1.2.0 moved to `source/` (core nodes only, no node pack).
## v1.2.0 (2026-12-01)
- Newer LoRAs: Character Swap **v1.5** (akatz-ai, the card's recommended file) instead of pro4500_1000, and the LightX2V **ref2v turbo 4-step v1.0** (lightx2v/Minimax-h3-Turbo) instead of the Comfy-Org v0.1.
- App mode: video, character, who, seconds, megapixels, turbo, keep sound, seed. Clearer labels for the seconds and megapixel maths.
- Tested on the RTX 3060 (ComfyUI 0.47.0, `--use-ck-attention`): dance → raccoon, 5 s, 0.4 MP, 480x832, 120 frames: 271.3 s with the new LoRAs against 271.8 s with the old ones, nearly identical frames. Peak VRAM 11,647 MiB, ComfyUI RAM 18.7 GB. The saved file was checked to queue the same graph as that run.
- v1.1.1 kept in `source/`.
## v1.1.1 (2026-11-14)
- Notes only, the graph is the same as v1.1.0 (ComfyUI makes the identical run graph from both). "How to use" note rewritten: inputs, every setting with its default, tips, the attention launch flags, and a Tested on line (RTX 3060 / ComfyUI 0.39.2, also ComfyUI 0.45.3 on a 24 GB card). Downloads note moved down so the two notes do not overlap.
- Checked on ComfyUI 0.45.3: converts and validates. Full HD (from H3 Relight) not added: see README.
## v1.1.0
- Every model loader is on the main node now (model, both LoRAs, text encoder, both VAEs): pick your files there, also when they sit in a subfolder. Tested on the RTX 3060 exactly as its Run button sends it: van exit → raccoon, 7.0 s, 11 min 46 s.
## v1.0.0
- Video + character picture → the swapped clip with its own sound, the whole clip in 5 s passes (core Start Loop / End Loop nodes, 22-frame overlap). Core nodes only (ComfyUI 0.39+). Tested on the RTX 3060 (ComfyUI 0.39.2).
