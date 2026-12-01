# Changelog - Viggle-Animate (MiniMax H3) · 12 GB
## v2.1.0 (2026-12-01)
- **Seconds** instead of Length in frames: 24 fps, rounded up to H3's 17k + 5 grid (5 s = 124 frames, the old default).
- **Megapixels** (new): 0 = the driving clip's own size (the default, what Viggle evaluated); other values resize to that many megapixels, the clip's shape kept, sides x32.
- App mode: driving video, character, steps, seconds, megapixels, seed.
- Tested on the RTX 3060 (ComfyUI 0.47.0, `--use-ck-attention`): defaults, doll clip, 480x864, 124 frames, 220.8 s, peak VRAM 11,606 MiB, ComfyUI RAM 16.6 GB.
- Checked again for a newer model (2026-12-01): drbaph/Viggle-Animate-ComfyUI unchanged since 2026-09-06, no "Viggle Animate V2" on Hugging Face, and core ComfyUI still has no Viggle node, so the node pack stays.
- v2.0.1 kept in `source/`.
## v2.0.1 (2026-11-14)
- Notes only, graph unchanged. "How to use" note rewritten: what it does, inputs, every setting on the node, tips, measured RTX 3060 numbers from the README, "Tested on" line, and an attention line (--use-sage-attention / --use-ck-attention). Downloads note moved down so the notes do not overlap.
- Removed the unmeasured 7-step time from the note.
- README: core node list, ComfyUI 0.45.3 check line, step count in the summary corrected (3 steps Fast, 7 optional).
- Previous version kept in `source/The_frizzy1_viggle-animate-h3_v2.0.0.json`.

## v2.0.0
- Rebuilt with ComfyUI subgraphs: one node with the settings you change (mode / model version switches, prompt, size, length, seed, model files); every step is inside it in colour-coded groups (blue models, green inputs, purple prompt, orange sampling, yellow decode, grey switches), one nested node per model path.
- Every loader carries its download link, so ComfyUI's missing-models panel offers a Download button per file.
- New **Steps** choice: Fast (3 steps) or the node pack's 7-step example.
- Previous version kept in `source/The_frizzy1_viggle-animate-h3_v1.0.0.json`.

## v1.0.0
- Initial release: native-first Viggle-Animate workflow: 4-step DMD, driving audio kept, notes with direct download links.
