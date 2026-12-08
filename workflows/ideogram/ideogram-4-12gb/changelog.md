# Changelog - Ideogram 4 · 12 GB
## v1.0.0 (2026-12-08)
- Initial release: built from the ComfyUI template `image_ideogram4_t2i_int8`, taken out of its subgraph and laid out in five numbered groups with the inputs in group 1. Core nodes only.
- Same files, sampler (euler), Ideogram 4 schedule, guidance (7, then 3 from 70%) and speed presets (Quality 48 / Default 20 / Turbo 12 steps) as the template.
- Changes to the template: the plain idea is rewritten into Ideogram's JSON caption inside the graph by the Qwen3-VL text encoder (`TextGenerateV2`, sampling off, short house-written instructions) behind an on/off switch, instead of a text to paste into an outside LLM; the preset lookup is three Math Expression nodes instead of a JSON chain; the Size input rounds to 16 itself; the seed is fixed at 8122026 instead of random; the picture is saved to `output/Ideogram4/`.
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 47 to 49 s per 1 MP picture at Default with the rewrite, 25 s at Turbo, 98 s at Quality; also run capped to 12 and 10 GiB budgets with pixel-identical pictures. Not verified on a 12 GB card.
