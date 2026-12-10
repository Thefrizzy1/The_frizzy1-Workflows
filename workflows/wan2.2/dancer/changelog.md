# Changelog - Wan Dancer Music to Dance
## v1.0.0 (2026-12-10)
- Initial release, built from the ComfyUI template `video_wan_dancer`. The template's subgraph is laid out flat in numbered groups with the inputs in group 1. Core nodes only.
- Defaults: 480x832 and 5 s (template: 720x1280, 5 s), K-Pop with medium moves (template: Latin, low).
- New input: start time in the music. The music is cut to the video length and padded with silence if it is shorter.
- The dance style and move size words are read from the dropdown text with `RegexExtract` instead of the template's two "Prompt Selector" subgraphs. The Chinese prompt text is the template's.
- Loads `umt5_xxl_fp8_e4m3fn_scaled` and the Comfy-Org `wan_2.1_vae` instead of the template's fp16 text encoder and Kijai VAE.
- Only the lightx2v path (6 steps, CFG 1, LoRA strength 3 / 1.03, euler / simple, shift 5 in stage 1) is kept; the template's switch to 25 steps at CFG 5 and its `SkipLayerGuidanceDiTSimple` node are left out.
- The stage 1 keyframes are saved as a silent 8 fps clip next to the result.
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB: 29 min 36 s for 10 s, 19 min 49 s for 5 s (12 GiB VRAM budget). Not verified on a 12 GB card.
