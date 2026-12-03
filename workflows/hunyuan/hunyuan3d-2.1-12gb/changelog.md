# Changelog — Hunyuan3D 2.1 · 12 GB
## v1.0.0 (2026-12-03)
- First release. One node built from ComfyUI's `3d_hunyuan3d-v2.1` template (same model and sampling) and checked against Tencent's own app: background removal + centring on white (BiRefNet), dropdowns for Quality (15 / 30 / 50 steps), Mesh detail (octree 196 / 256 / 384, Tencent's Low / Standard / High) and Faces (full, 200k, 50k, 10k), seed fixed at 1234, a 4-view clay render, the picture the model saw and the face count. Core nodes only.
- Tested on an RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.47.0: default settings 139 s with the models unloaded first, 85 to 94 s with the models loaded; High detail 182 s; whole card up to 9.7 GiB (default) and 11.5 GiB (High detail).
