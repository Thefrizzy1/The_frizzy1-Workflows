## How to use · v1.3.0

**What it does:** your video + one picture of a character -> the same clip with that person swapped: same moves, same timing, the clip's own sound (the Higgsfield Genjutsu idea, run on your own PC: nothing is uploaded and nothing blocks the clip). MiniMax H3 Ref2VA + the Character Swap LoRA v1.5 + the 8-step ref2v turbo LoRA, then Steppe doubles the size.

**One node pack:** [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) **1.4.1 or newer** (ComfyUI Manager: search "Steppe", it is called Steppe Latent Upscaler). Restart ComfyUI after installing it. The workflow needs it even with the upscale off.

**Inputs**
1. **Your video**: the clip to change. It is read as 24 fps.
2. **Character picture**: best a sheet with a front view, a back view and the face.

**Settings (on the MiniMax H3 Character Swap node)**
- **Who to replace**: one sentence, e.g. `big man in the black and gold patterned outfit`. It goes into the Character Swap LoRA card's prompt.
- **Seconds**: 0 = the whole clip, in 5.2 s passes (core Start Loop / End Loop); every pass continues from the last 22 frames of the one before. A number = only the start.
- **Megapixels for H3** (0.4): the time knob. The clip's shape is kept, sides on a 32 px grid (0.4 = 864x480 for 16:9). 0.4 MP fits 12 GB; more spills into system RAM.
- **Upscale 2x (Steppe)** (on): doubles width and height, so 0.4 MP comes out as 1728x960. Turn it off for long clips if your RAM fills up.
- **Turbo** (on): 8 steps with the Ref2V turbo LoRA. Off = 20 steps, much slower.
- **Keep the original sound** (on): puts the clip's own audio back on.
- **Seed** (42): the same seed is used for every pass.
- **Model files**: all seven loaders are on the node. If your files sit in a subfolder (e.g. `MiniMax-H3/`), pick them there once.

**Time on the RTX 3060:** dance -> raccoon, 9.4 s (2 passes), as it opens: 18 min 14 s, first run after starting ComfyUI, 960x1664.

**Tips**
- It swaps the wrong person or nobody: describe what that person wears in the sentence.
- From the LoRA card: shots of 4-5 s work best, one person at a time, hard cuts in the clip confuse it. Swap in characters, not real people's faces.
- Very slow or RAM full: turn the upscale off, then lower Megapixels.
- Faster attention: start ComfyUI with --use-sage-attention (less VRAM). --use-ck-attention changes the image for the same seed.

**Tested on:** RTX 3060 12 GB · Ryzen 5 5600X · 32 GB DDR4 · ComfyUI 0.49.1.

Double-click the node to see every step. **Colours inside the node:** 🟦 load models · 🟩 your inputs -> frames / size · 🟪 prompt + conditioning · 🟧 sampling · 🟨 decode + output · ⬛ settings + switches
