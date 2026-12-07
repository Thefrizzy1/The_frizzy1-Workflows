# Changelog - FLUX.1 Krea [dev] · 12 GB
## v1.0.0 (2026-12-07)
- Initial release: FLUX.1 Krea [dev] text to image, built from the ComfyUI template `flux1_krea_dev`, taken out of its subgraph into numbered groups with two notes. Core nodes only.
- Loads T5-XXL fp8 scaled (template: fp16). Adds a Guidance input at 4.5, the model card's value (template: no guidance node, which equals 3.5). Size from a shape list at 1 megapixel. Seed fixed.
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB, also in 12, 10 and 8 GiB `--reserve-vram` budgets. Not verified on a 12 GB card.
