<div align="center">

# The_frizzy1 — Low-VRAM ComfyUI Workflows

**The definitive home for every `The_frizzy1` ComfyUI workflow.**
Video, image, 3D and audio workflows for normal GPUs: the newest models as **12 GB "Ultimate" workflows**
(every mode in one file, core ComfyUI nodes only, tested on an RTX 3060), and **GGUF workflows down to 4 GB VRAM**.

[![YouTube](https://img.shields.io/badge/YouTube-@the__frizzy1-ff0033?style=flat-square)](https://www.youtube.com/@the_frizzy1)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-The--frizzy1-ffb000?style=flat-square)](https://huggingface.co/The-frizzy1)
[![CivitAI](https://img.shields.io/badge/CivitAI-The__frizzy1-2b7cff?style=flat-square)](https://civitai.com/user/The_frizzy1)
[![Workflows](https://img.shields.io/badge/workflows-69-6a5cff?style=flat-square)](#workflows)
[![Min VRAM](https://img.shields.io/badge/min%20VRAM-4%20GB-3ecf8e?style=flat-square)](#workflows)
[![License](https://img.shields.io/badge/license-MIT-black?style=flat-square)](LICENSE)

</div>

▶ **New here?** Watch [How to Use My Free ComfyUI Workflows (12GB to 4GB)](https://www.youtube.com/watch?v=NcUGlHVQKuw). More on **[my YouTube channel](https://www.youtube.com/@the_frizzy1)**.

💸 **New: [AI subscriptions vs one RTX 3060](https://github.com/Thefrizzy1/ai-subscriptions-vs-rtx-3060)**: which paid AI tools these free workflows replaced, with every prompt, time, cost and link from the video.

💬 **Stuck, or want to show what you made?** Ask in [Discussions](https://github.com/Thefrizzy1/The_frizzy1-Workflows/discussions).

☕ **1 coffee = 1 happy creator.** If a workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

---

## Contents

- [Which workflow should I use?](#which-workflow-should-i-use)
- [Character swap: all of them](#character-swap-all-of-them)
- [Workflows](#workflows) — [Video](#-video) · [Image](#-image) · [3D](#-3d) · [Audio](#-audio)
- [On a 4 GB card](#on-a-4-gb-card)
- [Installation](#installation)
- [Documentation](#documentation)
- [Credits & license](#credits--license)

---

## Which workflow should I use?

**Not sure? Start with [MiniMax H3 Ultimate Max](workflows/minimax/h3-ultimate-max-12gb).** Text, pictures or a clip in, video with sound out.
These are my picks. Every workflow is in the [full list](#workflows). On a 4 GB card, go [here](#on-a-4-gb-card).

| I want to… | Use | Runs on |
|---|---|---|
| 🎬 **Make video with sound**, every mode in one file, fastest | **[MiniMax H3 Ultimate Max](workflows/minimax/h3-ultimate-max-12gb)** | 12 GB (ran on an RTX 3060) |
| The same **without custom nodes** | [MiniMax H3 Ultimate](workflows/minimax/h3-ultimate-12gb) | 12 GB |
| **VFX on my own clips**: remove a person, day to night, water | [LTX 2.5 Ultimate](workflows/ltx/ltx-2.5-ultimate-12gb) | 12 GB |
| **Swap the person** in a video for my character | [H3 Character Swap](workflows/minimax/h3-character-swap-12gb) · [compare all of them](#character-swap-all-of-them) | 12 GB |
| **Animate a character** from a driving video | [Wan Animate Ultimate](workflows/wan2.2/animate-ultimate) | 12 GB (GGUF path lower) |
| **Plan the camera in 3D**: a gray Blender video in, the finished shot out | [H3 Gray Box to Render](workflows/minimax/h3-gray-box-12gb) | 12 GB (ran on an RTX 3060) |
| **The biggest open video model** (482B, with speech) on a 24 GB card | [MAGI-2](workflows/magi/magi-2-24gb) (non-commercial only) | 24 GB + 64 GB RAM (ran on an RTX PRO 4000) |
| **Relight** a video | [H3 Relight](workflows/minimax/h3-relight-12gb) | 12 GB |
| **A whole story video** from a script | [Story Creator](workflows/story/story-creator-12gb) | 12 GB |
| A **talking video** from one picture and a speech clip | [InfiniteTalk](workflows/wan2.1/infinitetalk) · [Wan 2.2 S2V](workflows/wan2.2/s2v-12gb) | 12 GB target, not verified |
| 🖼️ **Make or edit images**, every Qwen Image 2.1 mode in one file | **[Qwen Image 2.1 Ultimate](workflows/qwen/image-2.1-ultimate-12gb)** | 12 GB |
| **FLUX 3**: text to image, or edit with up to 4 pictures | [FLUX 3 Klein](workflows/flux/flux3-klein-12gb) | 12 GB |
| Images with a **style reference** | [Krea 2 Ultimate](workflows/krea/krea-2-ultimate-12gb) | 4 GB+* |
| **Change only one area** of a picture (licence excludes EU, UK, KR, US) | [MiniMax H3 Image](workflows/minimax/h3-image-12gb) | 12 GB (ran on an RTX 3060) |
| **Text in the design + real transparency** | [Ming Image 0.1](workflows/ming/image-0.1-design-12gb) | 4 GB+* |
| **An AI influencer**: the same face in any scene | [AI Influencer](workflows/minimax/ai-influencer-12gb) | 12 GB |
| **Upscale and restore** a picture or video | [SeedVR2 Upscaler](workflows/seedvr/seedvr2-upscaler) | 12 GB target, not verified |
| 🧊 One picture → **textured 3D model** | [Image to 3D Ultimate](workflows/3d/image-to-3d-ultimate-12gb) | 12 GB |
| 🔊 **Songs with vocals** from a style and my lyrics | [ACE-Step 1.5 XL](workflows/audio/ace-step-1.5) · [MiniMax Music 3](workflows/audio/minimax-music3-12gb) · [YuE2](workflows/audio/yue2-music-12gb) (also covers) | 12 GB |
| **Sound effects** or music from a short idea | [Stable Audio 3](workflows/audio/stable-audio-3) | 12 GB target, not verified |

---

## Character swap: all of them

Every workflow here that puts another character on the person in a video. Swaps in my videos go into dogs and cartoons, not into real people.

| Workflow | Ver | What goes in | Length | Sound | Node packs | Video |
|---|---|---|---|---|---|---|
| **[H3 Character Swap · 12 GB](workflows/minimax/h3-character-swap-12gb)** (the Genjutsu one) | v1.3.1 | your video + one character picture + one sentence on who to replace | whole clip, in 5 s passes | the clip's own | 1 (Steppe) | [▶](https://www.youtube.com/watch?v=zkhLZUGIIfE&list=PLMztlpsP7Bgg) |
| **[SCAIL-2 Character Swap · 12 GB](workflows/scail/scail2-character-swap-12gb)** | v1.1.2 | your video + your character, pick which person | whole clip, in 81-frame rounds | the clip's own | none | [▶](https://www.youtube.com/watch?v=2Mo8q4GUtdw) |
| **[H3 Singularity Swap · 12 GB](workflows/minimax/h3-singularity-swap-12gb)** | v2.0.0 | your video + one photo of a person | up to 15 s in one pass | the clip's own | 2 | none yet |
| **[Viggle-Animate (H3)](workflows/minimax/viggle-animate-h3)** | v2.1.0 | your video + one still of the character | set in Seconds | the clip's own | 1 (ComfyUI-Viggle-Animate-H3) | none yet |
| **[Wan Animate Ultimate · 12 GB](workflows/wan2.2/animate-ultimate)** | v2.0.2 | a driving video + a character picture (+ a face video for lip sync) | see its README | see its README | 1 (ComfyUI-GGUF) | [▶](https://www.youtube.com/watch?v=9idzB8mlYRY&list=PLRe4JVWoY_AU) · [▶](https://www.youtube.com/watch?v=aqFdglMbcIU&list=PLRe4JVWoY_AU) |
| **[Wan 2.2 Animate](workflows/wan2.2/animate)** | v1.2.2 | a driving video + a character picture | unlimited, in loops | see its README | 8 | [▶](https://www.youtube.com/watch?v=rtyfdmL-wF4&list=PLRe4JVWoY_AU) |

Need a character first? [AI Influencer · 12 GB](workflows/minimax/ai-influencer-12gb) makes one, with a reference sheet and the keyframe for a video swap.

**H3 Character Swap, four settings on the same 5 s clip (23 Dec 2026).** Dance to raccoon, Seconds 5, Upscale 2x on, run on a 24 GB server card with ComfyUI 0.49.3. These are that card's times, not RTX 3060 times. All four ran and came out with 124 frames and the clip's sound.

| Megapixels | Turbo | Steps | Output | Time |
|---|---|---|---|---|
| 0.4 (how it opens) | on | 8 | 1280x1280 | 352.6 s |
| 0.4 | off | 20 | 1280x1280 | 735.0 s |
| 0.9 | on | 8 | 1920x1920 | 869.4 s |
| 0.9 | off | 20 | 1920x1920 | 1877.8 s |

---

## Workflows

Each workflow has its own folder with a full README, a verified download table, a changelog, and the
templated `.json`. Model names are verified from the workflow file.

### 🎬 Video

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|:---:|:---:|---|---|
| **[MiniMax H3 Ultimate Max · 12 GB](workflows/minimax/h3-ultimate-max-12gb)** | v1.6.0 | 12 GB | **Reference video input** · **Loop: longer videos in one run** · **Reference sound's own file on the video** · every H3 mode (T2V · I2V · last · FLF · R2V · multiframe · ControlNet pose · extend · Ripple clip edit) with audio, Better sound switch · Speed: pi-H3 4 / 2 steps (default), MiniMax turbo, Pika Flex, Pika Flex Turbo · Steppe 2x (default) / RelayVSR 2x / Off · RIFE 2x (beta) · node packs: ComfyUI-piFlow, ComfyUI-Steppe, ComfyUI-WepeNerd · opens at 1920x1088 (566.4 s with the models loaded) · 1280x736 in 118.3 s warm on an RTX 3060 (89.8 s with Better sound off) | [▶](https://www.youtube.com/watch?v=hwU46k3hIuQ) |
| **[MiniMax H3 Ultimate · 12 GB](workflows/minimax/h3-ultimate-12gb)** | v3.1.0 | 12 GB | T2V · I2V · last · FLF · R2V (pictures + sound reference) · multiframe · ControlNet pose · extend · audio · **same workflow as Ultimate Max, without node packs**: Loop, Better sound, Model dropdown, Reference sound's own file on the video · Speed: MiniMax turbo (8 steps), Pika Flex or Pika Flex Turbo · RelayVSR 2x upscale (default: 1280x736 in 377.5 s on an RTX 3060, 247.8 s with Better sound off; v2.7.1 did it in 112.9 s) · RIFE 2x (beta) · no custom nodes | [▶](https://www.youtube.com/watch?v=KJNksY9Ur3w&list=PLMztlpsP7Bgg) · [▶](https://www.youtube.com/watch?v=H2lZud6dbf4&list=PLMztlpsP7Bgg) |
| **[H3 Gray Box to Render · 12 GB](workflows/minimax/h3-gray-box-12gb)** | v1.0.0 | 12 GB | gray 3D video + reference picture → finished shot with the same camera move (ControlNet Union 2.0) · start picture · half speed · own sound · **Sound Maker**: sound effect from a text · core nodes only | — |
| **[MAGI-2 · 24 GB](workflows/magi/magi-2-24gb)** | v1.0.0 | 24 GB | T2V · I2V · R2V (your character) · stereo sound and speech · Sand AI's 482B model as QTIP 2-bit, streamed from the SSD · 6-step LoRA · 896x512 5 s in 6.5 min on an RTX PRO 4000 24 GB with 62 GB RAM · node pack MAGI-2-ComfyUI · **non-commercial licence** | — |
| **[LTX 2.5 Ultimate · 12 GB](workflows/ltx/ltx-2.5-ultimate-12gb)** | v3.2.1 | 12 GB | T2V · I2V · FLF · pose (IC-LoRA) · VFX LoRAs (remove, day to night, water, alpha, layout to render…) · cinemagraph · slow motion · RelayVSR x2 upscale · audio | [▶](https://www.youtube.com/watch?v=HeHY6N5hH_M&list=PLQ3PcJNbU2Ls) · [▶](https://www.youtube.com/watch?v=TlV72fg9skw&list=PLQ3PcJNbU2Ls) |
| **[H3 Character Swap · 12 GB](workflows/minimax/h3-character-swap-12gb)** | v1.3.1 | 12 GB | character swap (V2V) · whole clip in loop passes · Steppe 2x · original sound | [▶](https://www.youtube.com/watch?v=zkhLZUGIIfE&list=PLMztlpsP7Bgg) |
| **[SCAIL-2 Character Swap · 12 GB](workflows/scail/scail2-character-swap-12gb)** | v1.1.2 | 12 GB | character swap (V2V) · whole clip in 81-frame loop rounds · which person · original sound · App mode | [▶](https://www.youtube.com/watch?v=2Mo8q4GUtdw) |
| **[H3 Singularity Swap · 12 GB](workflows/minimax/h3-singularity-swap-12gb)** | v2.0.0 | 12 GB | person-to-person swap (V2V) · Singularity V2 · one pass up to 15 s · original sound · App mode | — |
| **[Viggle-Animate (H3)](workflows/minimax/viggle-animate-h3)** | v2.1.0 | 12 GB | character replacement (V2V) | — |
| **[Wan Animate Ultimate · 12 GB](workflows/wan2.2/animate-ultimate)** | v2.0.2 | 12 GB | Wan Animate 2 · Wan 2.2 Animate GGUF + face video | [▶](https://www.youtube.com/watch?v=9idzB8mlYRY&list=PLRe4JVWoY_AU) · [▶](https://www.youtube.com/watch?v=aqFdglMbcIU&list=PLRe4JVWoY_AU) |
| **[H3 Relight · 12 GB](workflows/minimax/h3-relight-12gb)** | v1.1.1 | 12 GB | relight (V2V) · light sphere + preset text · original sound · Full HD (gentle H3 refine / RealESRGAN x2) · long clip up to 60 s | [▶](https://www.youtube.com/watch?v=G_TqJKXJ1aw) |
| **[AI Influencer · 12 GB](workflows/minimax/ai-influencer-12gb)** | v2.0.2 | 12 GB | create a character (T2I) · same face, new scene (reference image) · reference sheet · video keyframe · MiniMax H3 Image · App mode | [▶](https://www.youtube.com/watch?v=2eaY7fs70iA) |
| **[Story Creator · 12 GB](workflows/story/story-creator-12gb)** | v1.4.2 | 12 GB | story video: script (WORLD / [camera] / dialogue / narrator / [continue]) → stills → I2V · music | [▶](https://www.youtube.com/watch?v=dSzM3ovKBko) |
| **[pi-H3 (2 or 4 steps) · 12 GB](workflows/minimax/pi-h3-12gb)** | v1.2.0 | 12 GB | T2V · I2V · last · FLF with audio in 2 or 4 steps (pi-H3 1.5 DWD adapters, ComfyUI-piFlow) · prompts in MiniMax's format · one node · RelayVSR 2x upscale switch · **beta v2.0.1-beta**: every H3 mode with a Speed dropdown (pi-H3 / MiniMax turbo / Pika Flex), tested on the RTX 3060 | [▶](https://www.youtube.com/watch?v=eB1tKTlqeFE) |
| **[Pika H3 Flex · 12 GB](workflows/minimax/pika-h3-flex-i2v-12gb)** | v3.0.1 | 12 GB | every H3 mode with audio (T2V · I2V · last · FLF · R2V · Multiframe · ControlNet · Extend) with the Pika Flex LoRAs (6 steps) or Pika Flex Turbo (4 steps) · Upscale Off / RelayVSR 2x / Full HD · Frame interpolation 2x · core nodes only | [▶](https://www.youtube.com/watch?v=eB1tKTlqeFE) |
| **[SeedVR2 Upscaler](workflows/seedvr/seedvr2-upscaler)** | v1.0.0 | 12 GB (not verified) | upscale + restore a picture (7B) or a video (3B) · one step · original sound · Apache-2.0 | — |
| **[InfiniteTalk Talking Video](workflows/wan2.1/infinitetalk)** | v1.0.0 | 12 GB (not verified) | picture + speech → talking video (lip sync) · single speaker · 3 parts, 9 s · Apache-2.0 | — |
| **[Wan 2.2 S2V · 12 GB](workflows/wan2.2/s2v-12gb)** | v1.0.0 | 12 GB (not verified) | picture + speech or song → video with that sound · one person · 2 parts (10 s) or 3 (15 s) · no speed LoRA · Apache-2.0 | — |
| **[Wan Dancer Music to Dance](workflows/wan2.2/dancer)** | v1.0.0 | 12 GB (not verified) | picture + music → dance video · 5 dance styles · 5 s parts, up to 30 s · Apache-2.0 | — |
| **[Hunyuan Video 1.5 I2V · 12 GB](workflows/hunyuan/video-1.5-i2v-12gb)** | v1.0.0 | 12 GB | I2V (480p step-distilled, 12 steps) · optional 720p upscale | — |
| **[Mochi 1 Preview · 12 GB](workflows/mochi/mochi-1-12gb)** | v1.0.0 | 12 GB (not verified) | T2V 848x480 · 37 or 61 frames · fp8 · Apache-2.0 | — |

#### Older video workflows

They still work. Most of them run on 4 GB cards.

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|:---:|:---:|---|---|
| **[Wan 2.2 GGUF Low-VRAM](workflows/wan2.2/gguf-lowvram)** | v1.0.1 | 4 GB | T2V · I2V (14B) · TI2V (5B) | [CivitAI](https://civitai.com/models/1817858) · [HF](https://huggingface.co/The-frizzy1/Wan22-T2V-I2V-LORA-4GB) · [▶](https://www.youtube.com/watch?v=C7ZttV320qk&list=PLRe4JVWoY_AU) |
| **[Wan 2.2 Animate](workflows/wan2.2/animate)** | v1.2.2 | 4 GB | V2V animate · looping | [CivitAI](https://civitai.com/models/2046477) · [HF](https://huggingface.co/The-frizzy1/Wan22ANIMATE) · [▶](https://www.youtube.com/watch?v=rtyfdmL-wF4&list=PLRe4JVWoY_AU) |
| **[Wan 2.2 AIO Rapid](workflows/wan2.2/aio-rapid)** | v1.0.1 | 4–12 GB | T2V · I2V (single file) | [CivitAI](https://civitai.com/models/2522688) · [▶](https://www.youtube.com/watch?v=RdsyWkvG1nE&list=PLRe4JVWoY_AU) |
| **[LTX-2 GGUF](workflows/ltx/ltx2)** | v2.0.1 | 4 GB | T2V · I2V · audio | [CivitAI](https://civitai.com/models/2339823) · [HF](https://huggingface.co/The-frizzy1/LTX2-GGUF-workflow) · [▶](https://www.youtube.com/watch?v=nnHUBMgdJac&list=PLQ3PcJNbU2Ls) |
| **[LTX-2.3 Ultimate · 12 GB](workflows/ltx/ltx2.3-ultimate)** | v3.0.1 | 12 GB | T2V · I2V · FFLF · audio · ID | [CivitAI](https://civitai.com/models/2339823) · [HF](https://huggingface.co/The-frizzy1/LTX23-Ultimate) · [▶](https://www.youtube.com/watch?v=im4wolfHvMk&list=PLQ3PcJNbU2Ls) |
| **[Wan 2.1 GGUF Low-VRAM](workflows/wan2.1/gguf-lowvram)** | v2.0.1 | 4 GB | T2V · I2V · VACE · FLF · Fun | [CivitAI](https://civitai.com/models/1309674) · [HF](https://huggingface.co/The-frizzy1/Wan21-GGUF-4GB-Workflow) · [▶](https://www.youtube.com/watch?v=Xqjabf_eQ_U&list=PLRe4JVWoY_AU) |
| **[Wan 2.1 FLF2V](workflows/wan2.1/flf2v)** | v2.0.1 | 4 GB | First → Last frame | [CivitAI](https://civitai.com/models/1624167) |
| **[Hunyuan Video Low-VRAM](workflows/hunyuan/video)** | v1.1.2 | 4 GB | T2V | [CivitAI](https://civitai.com/models/1312419) · [HF](https://huggingface.co/The-frizzy1/Hunyuan-Video-Low-VRAM-4GB) |

### 🖼️ Image

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|:---:|:---:|---|---|
| **[Qwen Image 2.1 Ultimate · 12 GB](workflows/qwen/image-2.1-ultimate-12gb)** | v2.1.1 | 12 GB | T2I · Turbo · edit · remove background · ControlNet pose / depth / edges | [▶](https://www.youtube.com/watch?v=N7X0QBZ_r9c&list=PLG_da2oqTx7k) |
| **[FLUX 3 Klein · 12 GB](workflows/flux/flux3-klein-12gb)** | v2.0.0 | 12 GB | T2I · edit (1–4 images) · prompt upsampler · low-VRAM edit (no upsampler) | [▶](https://www.youtube.com/watch?v=1hcEfrc066o) |
| **[Krea 2 Ultimate · 12 GB](workflows/krea/krea-2-ultimate-12gb)** | v2.1.1 | 4 GB* | T2I · style reference · style LoRAs · Kroma | [▶](https://www.youtube.com/watch?v=RGqji3525Us) |
| **[MiniMax H3 Image · 12 GB](workflows/minimax/h3-image-12gb)** | v2.1.1 | 12 GB | T2I · edit (1–2 pictures) · area edit (box / painted mask) · App mode | [▶](https://www.youtube.com/watch?v=YhjCuyVnua8) |
| **[MOSS-Image · 12 GB](workflows/moss/moss-image-12gb)** | v2.0.0 | 12 GB | T2I (one node, Quality / Turbo) · layout (boxes) · edit · control (MoGe) | [▶](https://www.youtube.com/watch?v=1hcEfrc066o) |
| **[Ming Image 0.1 · 12 GB](workflows/ming/image-0.1-design-12gb)** | v1.0.1 | 4 GB* | T2I · edit · RGBA | [▶](https://www.youtube.com/watch?v=DTleXeD74vs&list=PLG_da2oqTx7k) |
| **[Fibo 2.0 Edit + Text to Image · 12 GB](workflows/fibo/fibo2-edit-12gb)** | v1.1.0 | 12 GB | edit · prompt enhancer · non-commercial | — |
| **[Mage-Flow](workflows/mage/mage-flow)** | v1.0.0 | 12 GB (RTX 3060) | T2I · Mage-Flow 4B int8 · 20 steps · MIT | — |
| **[Anima](workflows/anima/anima)** | v1.0.0 | 12 GB (RTX 3060) | T2I anime / illustration · Turbo switch (8 steps) · non-commercial model | — |
| **[Qwen-Image 2512 · 12 GB](workflows/qwen/image-2512-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · Turbo switch (4 steps) · text in pictures · Apache-2.0 | — |
| **[Qwen-Image-Layered](workflows/qwen/image-layered)** | v1.0.0 | 12 GB (not verified) | picture → RGBA layers (2 and 4 layers tested) · Apache-2.0 | — |
| **[Ideogram 4 · 12 GB](workflows/ideogram/ideogram-4-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · Ideogram 4 int8 · in-graph JSON prompt rewrite · 20 steps · non-commercial | — |
| **[HunyuanImage 2.1 · 12 GB](workflows/hunyuan/image-2.1-12gb)** | v1.0.0 | 12 GB (not verified) | T2I 2048x2048 · distilled fp8 · 8 steps · text in pictures · Tencent Hunyuan Community License (excludes EU, UK, KR) | — |
| **[HiDream-O1-Image · 12 GB](workflows/hidream/hidream-o1-12gb)** | v1.0.1 | 12 GB (not verified) | T2I 2048x2048 · edit · Gemma 4 prompt rewrite · MIT | — |
| **[Z-Image Turbo · 12 GB](workflows/z-image/turbo-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · Z-Image Turbo int8 · 8 steps · optional 2K upscale · core nodes only · Apache-2.0 | — |
| **[Z-Image Turbo ControlNet · 12 GB](workflows/z-image/turbo-controlnet-12gb)** | v1.0.0 | 12 GB (not verified) | picture + text → image · ControlNet edges / pose / depth picture · 8 steps · Apache-2.0 | — |
| **[FireRed Image Edit 1.1](workflows/firered/image-edit-1.1)** | v1.0.0 | 12 GB (not verified) | edit · up to 3 pictures · Lightning 8-step · Apache-2.0 | — |
| **[Bernini-R Image Edit](workflows/bernini/bernini-r)** | v1.0.0 | 12 GB (not verified) | edit · optional reference picture · Turbo switch (6 steps) · Apache-2.0 | — |
| **[LongCat-Image · 12 GB](workflows/longcat/image-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · edit (Turbo, 8 steps) · text in pictures · Apache-2.0 | — |
| **[Lens + Lens Turbo · 12 GB](workflows/lens/lens-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · Turbo (4 steps) · 20-step file with negative prompt · MIT | — |
| **[Capybara Image Edit](workflows/capybara/image-edit)** | v1.0.0 | 12 GB (not verified) | edit · keeps the picture's shape · MIT | — |
| **[Cosmos Predict2 2B · 12 GB](workflows/cosmos/predict2-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · I2V (848x480, 5.8 s) · NVIDIA Open Model License | — |
| **[ERNIE-Image Turbo](workflows/ernie/ernie-image)** | v1.0.0 | 12 GB (not verified) | T2I · text in pictures · 8 steps · prompt enhancer · Apache-2.0 | — |
| **[Kandinsky 5.0 Lite](workflows/kandinsky/kandinsky-5)** | v1.0.0 | 12 GB (not verified) | T2I · T2V (16-step) · I2V · MIT | — |
| **[Chroma1-HD](workflows/chroma/chroma)** | v1.0.0 | 12 GB (not verified) | T2I · real CFG + negative prompt · fp8 · Apache-2.0 | — |
| **[FLUX.1 Krea [dev] · 12 GB](workflows/flux/flux1-krea-dev-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · photo look · guidance input · non-commercial model | — |

#### Older image workflows

They still work. Z-Image Turbo, Qwen Image & Edit 2509 and Flux Kontext run on 4 GB cards.

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|:---:|:---:|---|---|
| **[Qwen Image 2.1 · 12 GB](workflows/qwen/image-2.1-12gb)** | v2.0.1 | 12 GB | T2I native 2K · turbo LoRA | [▶](https://www.youtube.com/watch?v=C5wZ2gU7j9E&list=PLG_da2oqTx7k) · [▶](https://www.youtube.com/watch?v=-yJvQ3lxWsE&list=PLG_da2oqTx7k) |
| **[Z-Image Turbo GGUF](workflows/z-image/turbo)** | v1.0.1 | 4 GB | T2I (fast turbo) | [CivitAI](https://civitai.com/models/2561639) |
| **[Qwen Image & Edit 2509](workflows/qwen/image-edit-2509)** | v2.0.1 | 4 GB | T2I · image edit | [CivitAI](https://civitai.com/models/2229874) · [HF](https://huggingface.co/The-frizzy1/Qwen-Image-Edit-2509-GGUF) · [▶](https://www.youtube.com/watch?v=NPni2ulov34&list=PLG_da2oqTx7k) |
| **[Flux.2 Dev GGUF](workflows/flux/flux2-dev)** | v2.0.1 | 6 GB | T2I | [CivitAI](https://civitai.com/models/2508110) · [▶](https://www.youtube.com/watch?v=dcekWAbgDXg&list=PLG_da2oqTx7k) |
| **[Flux Kontext GGUF](workflows/flux/kontext)** | v2.3.0 | 4 GB | T2I | [CivitAI](https://civitai.com/models/1311703) · [HF](https://huggingface.co/The-frizzy1/Flux-Kontext-GGUF-4GB) · [▶](https://www.youtube.com/watch?v=4C0RJ01yRok&list=PLG_da2oqTx7k) |
| **[Stable Diffusion 3.5 Large](workflows/sd3.5/large)** | v1.0.0 | 12 GB (not verified) | T2I · SD3.5 Large fp8 · one checkpoint file · Stability AI Community License | — |
| **[SDXL](workflows/sdxl/sdxl)** | v1.0.0 | 12 GB (RTX 3060) | T2I · SDXL base 1.0 · one checkpoint file | — |

### 🧊 3D

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|---|---|---|---|
| **[Image to 3D Ultimate · 12 GB](workflows/3d/image-to-3d-ultimate-12gb)** | v2.0.2 | 12 GB | image → textured mesh (Pixal3D · TRELLIS.2) | — |
| **[Hunyuan3D 2.1 · 12 GB](workflows/hunyuan/hunyuan3d-2.1-12gb)** | v1.0.0 | 12 GB (RTX 3060) | image → 3D shape (.glb, untextured) · background removal · face count | — |

### 🔊 Audio

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|:---:|:---:|---|---|
| **[ACE-Step 1.5 XL Music](workflows/audio/ace-step-1.5)** | v1.1.0 | 12 GB (XL turbo, tested on RTX 3060) | style + lyrics → song · instrumental · MIT | — |
| **[MiniMax Music 3 · 12 GB](workflows/audio/minimax-music3-12gb)** | v1.1.0 | 12 GB† | caption + lyrics → song · instrumental · App mode | — |
| **[YuE2 Music · 12 GB](workflows/audio/yue2-music-12gb)** | v1.0.1 | 4 GB* | text → song · cover | [▶](https://www.youtube.com/watch?v=dS7e4nSQOkQ) |
| **[Stable Audio 3 Medium Base](workflows/audio/stable-audio-3)** | v1.0.0 | 12 GB (not verified) | idea → music · sound effect · App mode | — |
| **[AI Audio Maker](workflows/audio/ai-audio-maker)** | v1.0.1 | low | Audio · video-sync (MMAudio) | [CivitAI](https://civitai.com/models/2539489) |

<sub>▶ = video walkthrough on YouTube. 4 GB* = the 12 GB workflow's own files also ran on a 4 GB RTX 3050 Ti laptop with 16 GB RAM, slower: times in [docs/BENCHMARKS.md](docs/BENCHMARKS.md). † = 12 GB measured with v1.0.0 on an RTX 3060; v1.1.0 has the same files and is not re-measured on a 12 GB card.</sub>

---

## On a 4 GB card

These run on 4 GB. They are older GGUF workflows, so if you have 12 GB, use the newer one in the last column.

| I want to… | Use on 4 GB | With 12 GB, use |
|---|---|---|
| Make video from text or a picture | [Wan 2.2 GGUF Low-VRAM](workflows/wan2.2/gguf-lowvram) | [MiniMax H3 Ultimate Max](workflows/minimax/h3-ultimate-max-12gb) |
| Make video, on the lightest models | [Wan 2.1 GGUF Low-VRAM](workflows/wan2.1/gguf-lowvram) (the 1.3B one) | [MiniMax H3 Ultimate Max](workflows/minimax/h3-ultimate-max-12gb) |
| Make video with sound | [LTX-2 GGUF](workflows/ltx/ltx2) | [LTX 2.5 Ultimate](workflows/ltx/ltx-2.5-ultimate-12gb) |
| Animate a person from a driving video | [Wan 2.2 Animate](workflows/wan2.2/animate) (Q4) | [Wan Animate Ultimate](workflows/wan2.2/animate-ultimate) |
| Make images fast | [Z-Image Turbo GGUF](workflows/z-image/turbo) | [FLUX 3 Klein](workflows/flux/flux3-klein-12gb) |
| Make and edit images | [Qwen Image & Edit 2509](workflows/qwen/image-edit-2509) | [Qwen Image 2.1 Ultimate](workflows/qwen/image-2.1-ultimate-12gb) |

- **Out of memory?** Pick a smaller GGUF file (Q4 or Q3). The [cheat-sheet](docs/COMPATIBILITY.md#quantisation-cheat-sheet-gguf) explains the trade-offs.
- **Wan files don't mix.** Wan 2.1, Wan 2.2 and Wan 2.2 Animate are three different model families, and mixing their files is
  the most common cause of "it won't load". See [docs/WAN-LINEAGE.md](docs/WAN-LINEAGE.md).
- **How long does it take?** Times on an RTX 3060 12 GB and a 4 GB RTX 3050 Ti laptop: [docs/BENCHMARKS.md](docs/BENCHMARKS.md).

---

## Installation

### The easy way: one command

Clone this repo and run the setup tool. It finds your ComfyUI, downloads the models a workflow needs into
the right folders, installs the custom nodes, and can launch ComfyUI for you.

```bash
python scripts/frizzy.py
```

That opens a menu. Or drive it directly:

```bash
python scripts/frizzy.py doctor minimax/h3-ultimate-max-12gb --comfy "C:/path/to/ComfyUI"
```

Pure Python, no pip installs. Full usage: [scripts/README.md](scripts/README.md).

### By hand

1. **Install or update [ComfyUI](https://github.com/comfyanonymous/ComfyUI)** — the newest workflows need a recent version
   (each README names the ComfyUI version it needs). Plus the [ComfyUI Manager](https://github.com/ltdrdata/ComfyUI-Manager).
2. **Custom nodes:** most 12 GB workflows need none; each README says which. The older workflows list theirs in the README / `downloads.md`
   ([all of them](docs/COMPATIBILITY.md#custom-node-packs-per-workflow)) — install via Manager, then restart.
3. **Download the models** from that workflow's `downloads.md` into the `ComfyUI/models/…` folders shown (subfolders
   inside them are fine). Keep the file names: the loaders look for exactly those names.
4. **Load the `.json`** in ComfyUI and run.

---

## Documentation

| Doc | What's in it |
|---|---|
| **[docs/DOWNLOADS.md](docs/DOWNLOADS.md)** | Master model database — every file, the exact name the loader expects, and where to get it. |
| **[docs/COMPATIBILITY.md](docs/COMPATIBILITY.md)** | Tasks, VRAM, video sizes / frame counts, GGUF vs int8, custom node packs per workflow. |
| **[docs/BENCHMARKS.md](docs/BENCHMARKS.md)** | Times and memory use on an RTX 3060 12 GB, a 4 GB laptop and a 24 GB card. |
| **[docs/WAN-LINEAGE.md](docs/WAN-LINEAGE.md)** | Wan 2.1 vs 2.2 vs Animate — differences and file traps. |
| **[docs/NAMING.md](docs/NAMING.md)** | Naming standard + the CivitAI → semver version map. |
| **[docs/AUDIT.md](docs/AUDIT.md)** | How everything was verified, and anything still open. |
| **[models/README.md](models/README.md)** | Every model family (newest vs older), shared support files, **licenses**. |

> **Every model name in this repository was read directly out of the workflow `.json` files — not guessed.**
> All 68 workflows pass scripts/check_repo.py (2026-12-23): every model file each `.json` loads is in its `models.json` / `downloads.md`,
> the custom node packs saved in the `.json` are in its `models.json`, and all 419 download links answer
> (`--links`; 23 of them need a Hugging Face login and an accepted licence) ([audit](docs/AUDIT.md)).

<details>
<summary><b>Repository layout</b> (what is in each folder)</summary>

Workflows are grouped by model family. Each workflow folder holds the same files.

```
The_frizzy1-Workflows/
├── README.md              you are here
├── docs/                  downloads · compatibility · wan-lineage · naming · audit
├── models/                model-family reference
├── workflows/
│   ├── minimax/           h3-ultimate-12gb · h3-ultimate-max-12gb · pi-h3-12gb · viggle-animate-h3 · h3-character-swap-12gb · h3-singularity-swap-12gb · h3-relight-12gb · h3-gray-box-12gb · ai-influencer-12gb · h3-image-12gb · pika-h3-flex-i2v-12gb
│   ├── ltx/               ltx-2.5-ultimate-12gb · ltx2.3-ultimate · ltx2
│   ├── magi/              magi-2-24gb
│   ├── wan2.2/            animate-ultimate · animate · gguf-lowvram · aio-rapid · dancer · s2v-12gb
│   ├── wan2.1/            gguf-lowvram · flf2v · infinitetalk
│   ├── hunyuan/           video-1.5-i2v-12gb · video · hunyuan3d-2.1-12gb · image-2.1-12gb
│   ├── qwen/              image-2.1-ultimate-12gb · image-2.1-12gb · image-edit-2509 · image-2512-12gb · image-layered
│   ├── krea/              krea-2-ultimate-12gb
│   ├── ming/              image-0.1-design-12gb
│   ├── flux/              kontext · flux2-dev · flux3-klein-12gb · flux1-krea-dev-12gb
│   ├── moss/              moss-image-12gb
│   ├── fibo/              fibo2-edit-12gb
│   ├── firered/           image-edit-1.1
│   ├── sdxl/              sdxl
│   ├── hidream/           hidream-o1-12gb
│   ├── chroma/            chroma
│   ├── ernie/             ernie-image
│   ├── sd3.5/             large
│   ├── bernini/           bernini-r
│   ├── z-image/           turbo · turbo-12gb · turbo-controlnet-12gb
│   ├── scail/             scail2-character-swap-12gb
│   ├── seedvr/            seedvr2-upscaler
│   ├── story/             story-creator-12gb
│   ├── 3d/                image-to-3d-ultimate-12gb
│   ├── anima/             anima
│   ├── capybara/          image-edit
│   ├── cosmos/            predict2-12gb
│   ├── ideogram/          ideogram-4-12gb
│   ├── kandinsky/         kandinsky-5
│   ├── lens/              lens-12gb
│   ├── longcat/           image-12gb
│   ├── mage/              mage-flow
│   ├── mochi/             mochi-1-12gb
│   └── audio/             minimax-music3-12gb · yue2-music-12gb · ace-step-1.5 · stable-audio-3 · ai-audio-maker
│       └── <workflow>/
│           ├── README.md          what it is, settings, nodes
│           ├── downloads.md       verified model table
│           ├── changelog.md       version history
│           ├── The_frizzy1_*.json the workflow (templated name)
│           ├── models.json        model + node-pack list for scripts/frizzy.py
│           ├── samples/           example outputs + workflow graph
│           └── source/            original unmodified files
├── scripts/               frizzy.py setup tool
├── templates/             reusable doc templates
└── index.html             optional local dashboard (open in a browser)
```

</details>

---

## Credits & license

Workflows by **[The_frizzy1](https://civitai.com/user/The_frizzy1)** · videos on
**[YouTube](https://www.youtube.com/@the_frizzy1)** · mirrors on **[Hugging Face](https://huggingface.co/The-frizzy1)**.

This repository (documentation + workflow JSONs) is **[MIT licensed](LICENSE)** — that covers the workflow files, not the
models. Every model keeps its own license: Wan, Qwen Image (original), Z-Image are Apache-2.0; Ming and the 3D models MIT;
MiniMax H3, LTX, Krea 2 / Kroma and Hunyuan have their own community licenses; **Qwen Image 2.1 (research),
Flux Kontext / Flux.2 Dev, YuE2 and MMAudio are non-commercial**. The full table, read from each Hugging Face card:
[models/README.md](models/README.md#licenses-read-before-commercial-use). Check a model's card before commercial use. See also [NOTICE](NOTICE).
