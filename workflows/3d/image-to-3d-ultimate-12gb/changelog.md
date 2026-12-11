# Changelog - Image to 3D Ultimate · 12 GB
## v2.0.2 (2026-12-11)
- Recheck on ComfyUI 0.45.3 (core nodes only, custom nodes disabled): v2.0.1 ran clean in both modes, nothing was broken.
- One setting changed: Remesh `sign_mode` `udf` → `solid` (fill 20), as in the template that ships with ComfyUI 0.45.3. The mesh is now one closed piece instead of a double-walled shell (Pixal3D sample: surface area 2.08 → 0.98, 4 pieces → 1, same 700,000 triangles); time did not go up.
- "How to use" note: version in the title, a "What to expect" paragraph with the 0.45.3 times, Tested on line split by version. Note boxes resized. The steps are numbered like the groups and say to pick your own picture first; the colour legend is in words. Downloads note: the "12 GB tested" labels are gone and its Tested on line is split by version.
- Run on an RTX PRO 4000 Blackwell 24 GB: Pixal3D 84 to 86 s, TRELLIS.2 95 to 97 s, 9.4 and 11.1 GiB whole-GPU peak inside a 12 GiB budget. Not run on a 12 GB card; the RTX 3060 times are from an earlier version.
- Layout and titles only (same nodes, links and values): three numbered groups (`1 · Your picture`, `2 · Settings`, `3 · Result (.glb)`), `Texture size (4096 sharp, 2048 smaller)`, `Seed (texture only)`, and the unused mask socket is titled `mask (not used)`.
- First samples (`samples/sample-1.webp`, `sample-2.webp`: input picture + the .glb from three sides) and a new `samples/workflow.png`.
- Previous version kept in `source/The_frizzy1_image-to-3d-ultimate-12gb_v2.0.1.json`.

## v2.0.1 (2026-11-14)
- Notes only, graph unchanged. "How to use" note rewritten: what it does, the input, every setting on the node (Model, Texture size, Seed, model files), where the .glb is saved, tips, an attention line and a Tested on line. Colour legend fixed for this workflow.
- Note text also stored in the note's named-widget field so both copies match.
- Downloads note moved down so the two notes do not overlap.
- Checked on ComfyUI 0.45.3: all nodes are core and the graph converts and validates on 0.45.3 (not run on 0.45.3).
- Previous version kept in `source/The_frizzy1_image-to-3d-ultimate-12gb_v2.0.0.json`.

## v2.0.0
- Rebuilt with ComfyUI subgraphs: one node with the settings you change (mode / model version switches, prompt, size, length, seed, model files); every step is inside it in colour-coded groups (blue models, green inputs, purple prompt, orange sampling, yellow decode, grey switches), one nested node per model path.
- Every loader carries its download link, so ComfyUI's missing-models panel offers a Download button per file.
- Previous version kept in `source/The_frizzy1_image-to-3d-ultimate-12gb_v1.0.0.json`.

## v1.0.0
- Initial release: Pixal3D / TRELLIS.2 image-to-mesh behind one dropdown.
