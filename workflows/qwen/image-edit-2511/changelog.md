# Changelog - Qwen-Image-Edit 2511
## v1.0.0 (2026-12-13)
- Initial release, built from the ComfyUI template `image_qwen_image_edit_2511_int8` in the layout of the FireRed Image Edit 1.1 workflow: numbered groups, inputs in group 1, core nodes only.
- Loads the Comfy-Org int8 convrot file (20.5 GB) and the template's 4-step Lightning LoRA. Lightning is on by default (the template has it off): 11 to 15 s per picture on the test card, 3 min 9 s at 40 steps without it.
- Pictures are resized to sides that are a multiple of 16 and added with Set Reference Latent; megapixels is an input. Picture 2 and Picture 3 have their own on/off inputs.
- Run on ComfyUI 0.45.3, RTX PRO 4000 Blackwell 24 GB. Both samples also ran in 12 GiB and 10 GiB VRAM budgets on that card (12.9 and 10.9 to 11.0 GiB whole-GPU peak, same pictures). Not verified on a 12 GB card.
- Known: a fine dotted texture on foliage and snow in the forest tests, with every setting and file tried (see the README).
