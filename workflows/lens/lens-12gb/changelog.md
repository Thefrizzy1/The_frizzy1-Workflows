# Changelog - Lens + Lens Turbo · 12 GB
## v1.0.0 (2026-12-06)
- Initial release: Lens Turbo (4 steps, CFG 1) and Lens (20 steps, CFG 5, negative prompt), built from the ComfyUI templates `image_lens_turbo_t2i` and `image_lens_t2i`, taken out of their subgraphs into numbered groups with two notes each. Core nodes only.
- Loads the mxfp8 model files (templates: bf16). Default size 1.98 megapixels with sides a multiple of 16, so 1:1 is 1440x1440 (templates: 2.0 and 8, 1448x1448). Seed fixed. The templates' two `a & -8` math nodes were left out.
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB, also in 12, 10 and 8 GiB `--reserve-vram` budgets. Not verified on a 12 GB card.
