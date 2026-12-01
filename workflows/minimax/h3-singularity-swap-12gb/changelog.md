# Changelog · H3 Singularity Swap · 12 GB
## v2.0.0 (2026-12-01)
- **One node**: the 89-node graph is now the **H3 Singularity Swap** node with every setting on it (video and photo on the left, the result on the right); the v1.0.1 groups, links and values are inside. ComfyUI gets exactly the v1.0.1 graph (checked node by node). App mode as before.
- Labels say the maths: Seconds at 24 fps rounded down to 17k + 5 frames; short side x32 with the clip's shape kept.
- How to use note: both custom node packs named (comfyui-h3-oneclick-swap and ComfyUI-Fantastic-MiniMaxH3-PromptBuilder).
- Tested on the RTX 3060 (ComfyUI 0.47.0): 9.4 s dance clip, whole clip, 480x864, 226 frames, 768.0 s, peak VRAM 11,807 MiB, ComfyUI RAM 21.0 GB.
- Checked for newer models (2026-12-01): Singularity v2 is still the latest; the ref2v turbo LoRA stays on v0.1 here (v1.0 not tried in this workflow).
- v1.0.1 kept in `source/`.
## v1.0.1 (2026-11-14)
- Notes only, graph unchanged. How to use note: inputs, important settings, tips, attention line (the in-graph Comfy Kitchen attention node overrides the launch flag; 24 GB attention results; how to try sage), Tested on line. Downloads note: ComfyUI 0.45.3 line.
- Checked on ComfyUI 0.45.3: converts and validates (core nodes). Not run on 0.45.3 yet.
## v1.0.0
- One person swapped from one photo. One H3 pass over the whole clip (up to 15 s), Singularity V2 pruned int8, ref2v turbo LoRA, 6 steps, SAM 3.1 mask, grey-figure motion reference, automatic shot line from Qwen3-VL 8B, original sound kept, App mode. Mask, grey figure and prompt idea from OPENjutsu. Tested on the RTX 3060 (ComfyUI 0.43.1).
