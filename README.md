<div align="center">

# The_frizzy1 — Low-VRAM ComfyUI Workflows

**The definitive home for every `The_frizzy1` ComfyUI workflow.**
Video, image, 3D and audio workflows for normal GPUs: the newest models as **12 GB "Ultimate" workflows**
(every mode in one file, core ComfyUI nodes only, tested on an RTX 3060), and **GGUF workflows down to 4 GB VRAM**.

[![YouTube](https://img.shields.io/badge/YouTube-@the__frizzy1-ff0033?style=flat-square)](https://www.youtube.com/@the_frizzy1)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-The--frizzy1-ffb000?style=flat-square)](https://huggingface.co/The-frizzy1)
[![CivitAI](https://img.shields.io/badge/CivitAI-The__frizzy1-2b7cff?style=flat-square)](https://civitai.com/user/The_frizzy1)
[![Workflows](https://img.shields.io/badge/workflows-66-6a5cff?style=flat-square)](#workflows)
[![Min VRAM](https://img.shields.io/badge/min%20VRAM-4%20GB-3ecf8e?style=flat-square)](#workflows)
[![License](https://img.shields.io/badge/license-MIT-black?style=flat-square)](LICENSE)

</div>

▶ **New here?** Watch [How to Use My Free ComfyUI Workflows (12GB to 4GB)](https://www.youtube.com/watch?v=NcUGlHVQKuw). More on **[my YouTube channel](https://www.youtube.com/@the_frizzy1)**.

💸 **New: [AI subscriptions vs one RTX 3060](https://github.com/Thefrizzy1/ai-subscriptions-vs-rtx-3060)**: which paid AI tools these free workflows replaced, with every prompt, time, cost and link from the video.

💬 **Stuck, or want to show what you made?** Ask in [Discussions](https://github.com/Thefrizzy1/The_frizzy1-Workflows/discussions).

☕ **1 coffee = 1 happy creator.** If a workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

---

> **Every model name in this repository was read directly out of the workflow `.json` files — not guessed.**
> All 66 workflows pass scripts/check_repo.py (2026-12-23): every model file each `.json` loads is in its `models.json` / `downloads.md`,
> the custom node packs saved in the `.json` are in its `models.json`, and all 419 download links answer
> (`--links`; 23 of them need a Hugging Face login and an accepted licence) ([audit](docs/AUDIT.md)).

---

## Contents

- [Which workflow should I use?](#which-workflow-should-i-use)
- [Character swap: all of them](#character-swap-all-of-them)
- [Workflows](#workflows) — [Video](#-video) · [Image](#-image) · [Audio](#-audio)
- [Newest vs older](#newest-vs-older)
- [Wan 2.1 vs 2.2 vs Animate](#wan-21-vs-22-vs-animate-read-this) — **read before mixing files**
- [Installation](#installation)
- [Documentation](#documentation)
- [Repository layout](#repository-layout)
- [Credits & license](#credits--license)

---

## Which workflow should I use?

| I want to… | Use | Runs on |
|---|---|---|
| Make **video** from text or an image, best quality | [Wan 2.2 GGUF Low-VRAM](workflows/wan2.2/gguf-lowvram) | 4 GB+ |
| **Animate a person** from a driving video (unlimited length) | [Wan 2.2 Animate](workflows/wan2.2/animate) | 4 GB+ |
| The **fastest / lightest** video path | [Wan 2.1 GGUF Low-VRAM](workflows/wan2.1/gguf-lowvram) | 4 GB+ |
| Video from **first frame → last frame** | [Wan 2.1 FLF2V](workflows/wan2.1/flf2v) | 4 GB+ |
| One **single-file** Wan 2.2, simplest setup | [Wan 2.2 AIO Rapid](workflows/wan2.2/aio-rapid) | 4–12 GB |
| **Generate images** from text, realistic & cinematic | [Flux Kontext GGUF](workflows/flux/kontext) | 4 GB+ |
| The **newest Flux** image model | [Flux.2 Dev GGUF](workflows/flux/flux2-dev) | 6 GB+ |
| **Photo-look text to image** with FLUX.1 Krea [dev] (20 steps, fp8 files, core nodes only, non-commercial model) | [FLUX.1 Krea [dev] · 12 GB](workflows/flux/flux1-krea-dev-12gb) | 12 GB target, not verified |
| **Beginner-friendly** image generation + editing | [Qwen Image & Edit 2509](workflows/qwen/image-edit-2509) | 4 GB+ |
| **Native 2K** images on a 12 GB card (Qwen Image 2.1) | [Qwen Image 2.1 · 12 GB](workflows/qwen/image-2.1-12gb) | 12 GB |
| **Every Qwen Image 2.1 mode** (Turbo · edit · ControlNet pose / depth / edges) in one workflow | [Qwen Image 2.1 Ultimate · 12 GB](workflows/qwen/image-2.1-ultimate-12gb) | 12 GB |
| **Swap a person** in a video for your own character (SCAIL-2, core nodes, App mode) | [SCAIL-2 Character Swap · 12 GB](workflows/scail/scail2-character-swap-12gb) | 12 GB |
| **FLUX 3**: text to image or edit with up to 4 images, with BFL's prompt upsampler; a lighter one-photo edit file ran inside a 6 GiB budget | [FLUX 3 Klein · 12 GB](workflows/flux/flux3-klein-12gb) | 12 GB |
| **MOSS-Image**: text to image with a Turbo mode (4 or 8 steps), layout with boxes, edit, or a new picture in your photo's shape | [MOSS-Image · 12 GB](workflows/moss/moss-image-12gb) | 12 GB |
| **Upscale and restore** a soft or small picture or video in one step (SeedVR2, core nodes, sound kept) | [SeedVR2 Upscaler](workflows/seedvr/seedvr2-upscaler) | 12 GB target, not verified |
| **Quick edits** in 4 steps: say what the picture should look like (Fibo 2.0, non-commercial) | [Fibo 2.0 Edit + Text to Image · 12 GB](workflows/fibo/fibo2-edit-12gb) | 12 GB |
| **MiniMax H3 Image**: 16 MP-class text to image, edit with 1 or 2 pictures, or change only a box / painted area (licence excludes EU, UK, KR, US) | [MiniMax H3 Image · 12 GB](workflows/minimax/h3-image-12gb) | 12 GB (all three ran on an RTX 3060) |
| **Design images with text + real transparency** (Ming Image 0.1 Design) | [Ming Image 0.1 · 12 GB](workflows/ming/image-0.1-design-12gb) | 4 GB+* |
| **Fast, tiny** image generation | [Z-Image Turbo GGUF](workflows/z-image/turbo) | 4 GB+ |
| **Keep the outlines or pose of a picture** and redraw it from a prompt in 8 s (Z-Image Turbo + Fun ControlNet Union 2.1, Apache-2.0, core nodes) | [Z-Image Turbo ControlNet · 12 GB](workflows/z-image/turbo-controlnet-12gb) | 12 GB target, not verified |
| **Edit a picture or combine up to three** with FireRed Image Edit 1.1 (Apache-2.0, 8 steps) | [FireRed Image Edit 1.1](workflows/firered/image-edit-1.1) | 12 GB target, not verified |
| **Edit a picture with a written instruction** using Bernini-R (ByteDance, Apache-2.0, 6-step Turbo switch) | [Bernini-R Image Edit](workflows/bernini/bernini-r) | 12 GB target, not verified |
| **Realistic people and readable text** with Qwen-Image 2512 (Apache-2.0), 4-step Turbo switch | [Qwen-Image 2512 · 12 GB](workflows/qwen/image-2512-12gb) | 12 GB target, not verified |
| **Split a picture into transparent layers** (background + objects, PNG with alpha) with Qwen-Image-Layered (Apache-2.0) | [Qwen-Image-Layered](workflows/qwen/image-layered) | 12 GB target, not verified |
| **Edit a picture with a written instruction**, keeping its shape, with Capybara v0.1 (MIT, Hunyuan Video 1.5 based) | [Capybara Image Edit](workflows/capybara/image-edit) | 12 GB target, not verified |
| **Readable text in pictures, or an edit in 8 steps**, with LongCat-Image (6B, Apache-2.0) | [LongCat-Image · 12 GB](workflows/longcat/image-12gb) | 12 GB target, not verified |
| **Text to image in 4 steps** up to 1440x1440 with Microsoft Lens Turbo, or 20 steps with a negative prompt (3.8B, MIT, research release) | [Lens + Lens Turbo · 12 GB](workflows/lens/lens-12gb) | 12 GB target, not verified |
| **Kandinsky 5.0 Lite** (MIT): text to image, text to video, image to video | [Kandinsky 5.0 Lite](workflows/kandinsky/kandinsky-5) | 12 GB target, not verified |
| **Short text-to-video clips** with Mochi 1 Preview (Genmo, Apache-2.0, 848x480 at 30 fps) | [Mochi 1 Preview · 12 GB](workflows/mochi/mochi-1-12gb) | 12 GB target, not verified |
| **Anime and illustration** images in 4 to 23 s on a 24 GB card (Anima Base v1.0 + Turbo switch, non-commercial model) | [Anima](workflows/anima/anima) | 12 GB (ran on an RTX 3060) |
| **Text to image** with SDXL base 1.0 (one 6.94 GB file, 25 steps) | [SDXL](workflows/sdxl/sdxl) | 12 GB (ran on an RTX 3060) |
| **2048x2048 pictures with readable text, or a written edit** with HiDream-O1-Image (8B, MIT) | [HiDream-O1-Image · 12 GB](workflows/hidream/hidream-o1-12gb) | 12 GB target, not verified |
| **Text to image with a working negative prompt**: Chroma1-HD (Apache-2.0, fp8, 26 steps) | [Chroma1-HD](workflows/chroma/chroma) | 12 GB target, not verified |
| **A small NVIDIA model for pictures and for picture to video**: Cosmos Predict2 2B (3.9 GB model files, core nodes) | [Cosmos Predict2 2B · 12 GB](workflows/cosmos/predict2-12gb) | 12 GB target, not verified |
| **Posters and text in pictures** with ERNIE-Image Turbo (8 steps, optional prompt enhancer, Apache-2.0) | [ERNIE-Image Turbo](workflows/ernie/ernie-image) | 12 GB target, not verified |
| **Text to image** with Stable Diffusion 3.5 Large (one 14.93 GB fp8 file, 20 steps, short text in the picture) | [Stable Diffusion 3.5 Large](workflows/sd3.5/large) | 12 GB target, not verified |
| **2K pictures (2048x2048) with readable text in 8 steps** with HunyuanImage 2.1 distilled (licence excludes EU, UK, KR) | [HunyuanImage 2.1 · 12 GB](workflows/hunyuan/image-2.1-12gb) | 12 GB target, not verified |
| **Fast text to image** with Microsoft Mage-Flow (4B, MIT): about 8 s per picture on a 24 GB card, 11 s on an RTX 3060, clean text on signs | [Mage-Flow](workflows/mage/mage-flow) | 12 GB (ran on an RTX 3060) |
| **Posters and lettering from a plain idea** with Ideogram 4 (9.3B, non-commercial): the workflow writes the JSON prompt the model needs itself | [Ideogram 4 · 12 GB](workflows/ideogram/ideogram-4-12gb) | 12 GB target, not verified |
| A **talking video** from one picture and a speech clip, lips synced (InfiniteTalk on Wan 2.1, Apache-2.0, up to 9 s) | [InfiniteTalk Talking Video](workflows/wan2.1/infinitetalk) | 12 GB target, not verified |
| A **dance video** from one picture and a piece of music, on the beat (Wan Dancer 14B, Apache-2.0, 5 to 30 s) | [Wan Dancer Music to Dance](workflows/wan2.2/dancer) | 12 GB target, not verified |
| A **talking or singing video** from one picture and a sound clip, face, hands and body moving (Wan 2.2 S2V 14B, Apache-2.0, 10 or 15 s) | [Wan 2.2 S2V · 12 GB](workflows/wan2.2/s2v-12gb) | 12 GB target, not verified |
| Newer **LTX video** (audio-aware) | [LTX-2](workflows/ltx/ltx2) · [LTX-2.3 Ultimate · 12 GB](workflows/ltx/ltx2.3-ultimate) | 4–12 GB |
| **Every MiniMax H3 mode** (T2V · I2V · R2V · multiframe · pose · extend) in one workflow, with sound, RelayVSR 2x upscale and RIFE | [MiniMax H3 Ultimate · 12 GB](workflows/minimax/h3-ultimate-12gb) | 12 GB |
| **Every MiniMax H3 mode, fastest**: pi-H3 1.5 in 4 steps + the Steppe 2x upscaler, and Ripple to edit a clip. Three node packs | [MiniMax H3 Ultimate Max · 12 GB](workflows/minimax/h3-ultimate-max-12gb) | 12 GB (ran on an RTX 3060) |
| **H3 video with sound in 2 or 4 steps** (pi-H3, now with Lakonik's pi-H3 1.5 adapters: detailed prompts): text, start and/or end frame, about a minute for 5 s at 864x480 on an RTX 3060 | [pi-H3 (2 or 4 steps) · 12 GB](workflows/minimax/pi-h3-12gb) | 12 GB (ran on an RTX 3060) |
| **Every local H3 mode with sound, with Pika's Flex LoRAs** (6 steps, or Turbo in 4): text, pictures, references, multiframe, pose, extend; RelayVSR 2x | [Pika H3 Flex · 12 GB](workflows/minimax/pika-h3-flex-i2v-12gb) | 12 GB (ran on an RTX 3060) |
| **LTX 2.5** text / image / first+last / pose-driven video in one workflow | [LTX 2.5 Ultimate · 12 GB](workflows/ltx/ltx-2.5-ultimate-12gb) | 12 GB |
| **Free AI VFX** on your own clips: remove a person, day to night, water, alpha matte, grey blocks to render (LTX-2.5 VFX LoRAs) | [LTX 2.5 Ultimate · 12 GB](workflows/ltx/ltx-2.5-ultimate-12gb) | 12 GB |
| **Swap the person** in a video for your character (one still) | [Viggle-Animate (H3)](workflows/minimax/viggle-animate-h3) | 12 GB |
| **Genjutsu at home**: swap the person, whole clip, original sound | [H3 Character Swap · 12 GB](workflows/minimax/h3-character-swap-12gb) | 12 GB |
| **Realistic person-to-person swap** from one photo, one pass, App mode (Singularity V2) | [H3 Singularity Swap · 12 GB](workflows/minimax/h3-singularity-swap-12gb) | 12 GB |
| **An AI influencer**: an invented character, the same face in any scene, a reference sheet, the keyframe for a video swap (step-by-step guide) | [AI Influencer · 12 GB](workflows/minimax/ai-influencer-12gb) | 12 GB |
| **Relight a video** with a light sphere + a light preset, original sound, optional Full HD and long clips (Sirio Berati's open-source relight, local) | [H3 Relight · 12 GB](workflows/minimax/h3-relight-12gb) | 12 GB |
| **A whole story video** from a script: same character, moving scenes, dialogue, narrator + music | [Story Creator · 12 GB](workflows/story/story-creator-12gb) | 12 GB |
| **Animate a character** from a driving video, native nodes | [Wan Animate Ultimate · 12 GB](workflows/wan2.2/animate-ultimate) | 12 GB (GGUF path lower) |
| **Krea 2** or **Kroma** images + style reference | [Krea 2 Ultimate · 12 GB](workflows/krea/krea-2-ultimate-12gb) | 4 GB+* |
| One image → **textured 3D model** (.glb) | [Image to 3D Ultimate · 12 GB](workflows/3d/image-to-3d-ultimate-12gb) | 12 GB |
| One image → **3D shape** (.glb, no texture) with Hunyuan3D 2.1, face count from a dropdown | [Hunyuan3D 2.1 · 12 GB](workflows/hunyuan/hunyuan3d-2.1-12gb) | 12 GB (RTX 3060) |
| **Picture to video** with Hunyuan Video 1.5 (480p in 12 steps, optional 720p upscale) | [Hunyuan Video 1.5 I2V · 12 GB](workflows/hunyuan/video-1.5-i2v-12gb) | 12 GB target, not verified |
| The **older Hunyuan** video path | [Hunyuan Video Low-VRAM](workflows/hunyuan/video) | 4 GB+ |
| **Songs with vocals** from a style + your lyrics, or a cover of your song (YuE2) | [YuE2 Music · 12 GB](workflows/audio/yue2-music-12gb) | 4 GB+* |
| **Songs with vocals** or instrumentals from a caption + your lyrics, up to 2 min 43 s tested (MiniMax Music 3) | [MiniMax Music 3 · 12 GB](workflows/audio/minimax-music3-12gb) | 12 GB (measured with v1.0.0 on an RTX 3060; v1.1.0 same files, not re-measured) |
| **Songs with vocals** or instrumentals from a style + your lyrics, up to 4 min tested (ACE-Step 1.5 XL, MIT model) | [ACE-Step 1.5 XL Music](workflows/audio/ace-step-1.5) | 12 GB (XL turbo, tested on RTX 3060) |
| **Music or sound effects** from a short idea, up to 380 s (Stable Audio 3 Medium Base, Qwen writes the prompt) | [Stable Audio 3 Medium Base](workflows/audio/stable-audio-3) | 12 GB target, not verified (10.7 GiB in a 10 GiB budget) |
| Generate **audio** for a clip | [AI Audio Maker](workflows/audio/ai-audio-maker) | low |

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
| **[Wan 2.2 Animate](workflows/wan2.2/animate)** | v1.2.2 | 4 GB | V2V animate · looping | [CivitAI](https://civitai.com/models/2046477) · [HF](https://huggingface.co/The-frizzy1/Wan22ANIMATE) · [▶](https://www.youtube.com/watch?v=rtyfdmL-wF4&list=PLRe4JVWoY_AU) |
| **[Wan 2.2 GGUF Low-VRAM](workflows/wan2.2/gguf-lowvram)** | v1.0.1 | 4 GB | T2V · I2V (14B) · TI2V (5B) | [CivitAI](https://civitai.com/models/1817858) · [HF](https://huggingface.co/The-frizzy1/Wan22-T2V-I2V-LORA-4GB) · [▶](https://www.youtube.com/watch?v=C7ZttV320qk&list=PLRe4JVWoY_AU) |
| **[Wan 2.2 AIO Rapid](workflows/wan2.2/aio-rapid)** | v1.0.1 | 4–12 GB | T2V · I2V (single file) | [CivitAI](https://civitai.com/models/2522688) · [▶](https://www.youtube.com/watch?v=RdsyWkvG1nE&list=PLRe4JVWoY_AU) |
| **[Wan 2.1 GGUF Low-VRAM](workflows/wan2.1/gguf-lowvram)** | v2.0.1 | 4 GB | T2V · I2V · VACE · FLF · Fun | [CivitAI](https://civitai.com/models/1309674) · [HF](https://huggingface.co/The-frizzy1/Wan21-GGUF-4GB-Workflow) · [▶](https://www.youtube.com/watch?v=Xqjabf_eQ_U&list=PLRe4JVWoY_AU) |
| **[Wan 2.1 FLF2V](workflows/wan2.1/flf2v)** | v2.0.1 | 4 GB | First → Last frame | [CivitAI](https://civitai.com/models/1624167) |
| **[Hunyuan Video Low-VRAM](workflows/hunyuan/video)** | v1.1.2 | 4 GB | T2V | [CivitAI](https://civitai.com/models/1312419) · [HF](https://huggingface.co/The-frizzy1/Hunyuan-Video-Low-VRAM-4GB) |
| **[Hunyuan Video 1.5 I2V · 12 GB](workflows/hunyuan/video-1.5-i2v-12gb)** | v1.0.0 | 12 GB | I2V (480p step-distilled, 12 steps) · optional 720p upscale | — |
| **[LTX-2 GGUF](workflows/ltx/ltx2)** | v2.0.1 | 4 GB | T2V · I2V · audio | [CivitAI](https://civitai.com/models/2339823) · [HF](https://huggingface.co/The-frizzy1/LTX2-GGUF-workflow) · [▶](https://www.youtube.com/watch?v=nnHUBMgdJac&list=PLQ3PcJNbU2Ls) |
| **[LTX-2.3 Ultimate · 12 GB](workflows/ltx/ltx2.3-ultimate)** | v3.0.1 | 12 GB | T2V · I2V · FFLF · audio · ID | [CivitAI](https://civitai.com/models/2339823) · [HF](https://huggingface.co/The-frizzy1/LTX23-Ultimate) · [▶](https://www.youtube.com/watch?v=im4wolfHvMk&list=PLQ3PcJNbU2Ls) |
| **[MiniMax H3 Ultimate · 12 GB](workflows/minimax/h3-ultimate-12gb)** | v3.1.0 | 12 GB | T2V · I2V · last · FLF · R2V (pictures + sound reference) · multiframe · ControlNet pose · extend · audio · **same workflow as Ultimate Max, without node packs**: Loop, Better sound, Model dropdown, Reference sound's own file on the video · Speed: MiniMax turbo (8 steps), Pika Flex or Pika Flex Turbo · RelayVSR 2x upscale (default: 1280x736 in 377.5 s on an RTX 3060, 247.8 s with Better sound off; v2.7.1 did it in 112.9 s) · RIFE 2x (beta) · no custom nodes | [▶](https://www.youtube.com/watch?v=KJNksY9Ur3w&list=PLMztlpsP7Bgg) · [▶](https://www.youtube.com/watch?v=H2lZud6dbf4&list=PLMztlpsP7Bgg) |
| **[MiniMax H3 Ultimate Max · 12 GB](workflows/minimax/h3-ultimate-max-12gb)** | v1.6.0 | 12 GB | **Reference video input** · **Loop: longer videos in one run** · **Reference sound's own file on the video** · every H3 mode (T2V · I2V · last · FLF · R2V · multiframe · ControlNet pose · extend · Ripple clip edit) with audio, Better sound switch · Speed: pi-H3 4 / 2 steps (default), MiniMax turbo, Pika Flex, Pika Flex Turbo · Steppe 2x (default) / RelayVSR 2x / Off · RIFE 2x (beta) · node packs: ComfyUI-piFlow, ComfyUI-Steppe, ComfyUI-WepeNerd · opens at 1920x1088 (566.4 s with the models loaded) · 1280x736 in 118.3 s warm on an RTX 3060 (89.8 s with Better sound off) | [▶](https://www.youtube.com/watch?v=hwU46k3hIuQ) |
| **[pi-H3 (2 or 4 steps) · 12 GB](workflows/minimax/pi-h3-12gb)** | v1.2.0 | 12 GB | T2V · I2V · last · FLF with audio in 2 or 4 steps (pi-H3 1.5 DWD adapters, ComfyUI-piFlow) · prompts in MiniMax's format · one node · RelayVSR 2x upscale switch · **beta v2.0.1-beta**: every H3 mode with a Speed dropdown (pi-H3 / MiniMax turbo / Pika Flex), tested on the RTX 3060 | [▶](https://www.youtube.com/watch?v=eB1tKTlqeFE) |
| **[Pika H3 Flex · 12 GB](workflows/minimax/pika-h3-flex-i2v-12gb)** | v3.0.1 | 12 GB | every H3 mode with audio (T2V · I2V · last · FLF · R2V · Multiframe · ControlNet · Extend) with the Pika Flex LoRAs (6 steps) or Pika Flex Turbo (4 steps) · Upscale Off / RelayVSR 2x / Full HD · Frame interpolation 2x · core nodes only | [▶](https://www.youtube.com/watch?v=eB1tKTlqeFE) |
| **[LTX 2.5 Ultimate · 12 GB](workflows/ltx/ltx-2.5-ultimate-12gb)** | v3.2.1 | 12 GB | T2V · I2V · FLF · pose (IC-LoRA) · VFX LoRAs (remove, day to night, water, alpha, layout to render…) · cinemagraph · slow motion · RelayVSR x2 upscale · audio | [▶](https://www.youtube.com/watch?v=HeHY6N5hH_M&list=PLQ3PcJNbU2Ls) · [▶](https://www.youtube.com/watch?v=TlV72fg9skw&list=PLQ3PcJNbU2Ls) |
| **[Viggle-Animate (H3)](workflows/minimax/viggle-animate-h3)** | v2.1.0 | 12 GB | character replacement (V2V) | — |
| **[H3 Character Swap · 12 GB](workflows/minimax/h3-character-swap-12gb)** | v1.3.1 | 12 GB | character swap (V2V) · whole clip in loop passes · Steppe 2x · original sound | [▶](https://www.youtube.com/watch?v=zkhLZUGIIfE&list=PLMztlpsP7Bgg) |
| **[H3 Singularity Swap · 12 GB](workflows/minimax/h3-singularity-swap-12gb)** | v2.0.0 | 12 GB | person-to-person swap (V2V) · Singularity V2 · one pass up to 15 s · original sound · App mode | — |
| **[H3 Relight · 12 GB](workflows/minimax/h3-relight-12gb)** | v1.1.1 | 12 GB | relight (V2V) · light sphere + preset text · original sound · Full HD (gentle H3 refine / RealESRGAN x2) · long clip up to 60 s | [▶](https://www.youtube.com/watch?v=G_TqJKXJ1aw) |
| **[AI Influencer · 12 GB](workflows/minimax/ai-influencer-12gb)** | v2.0.2 | 12 GB | create a character (T2I) · same face, new scene (reference image) · reference sheet · video keyframe · MiniMax H3 Image · App mode | [▶](https://www.youtube.com/watch?v=2eaY7fs70iA) |
| **[SCAIL-2 Character Swap · 12 GB](workflows/scail/scail2-character-swap-12gb)** | v1.1.2 | 12 GB | character swap (V2V) · whole clip in 81-frame loop rounds · which person · original sound · App mode | [▶](https://www.youtube.com/watch?v=2Mo8q4GUtdw) |
| **[SeedVR2 Upscaler](workflows/seedvr/seedvr2-upscaler)** | v1.0.0 | 12 GB (not verified) | upscale + restore a picture (7B) or a video (3B) · one step · original sound · Apache-2.0 | — |
| **[Story Creator · 12 GB](workflows/story/story-creator-12gb)** | v1.4.2 | 12 GB | story video: script (WORLD / [camera] / dialogue / narrator / [continue]) → stills → I2V · music | [▶](https://www.youtube.com/watch?v=dSzM3ovKBko) |
| **[Wan Animate Ultimate · 12 GB](workflows/wan2.2/animate-ultimate)** | v2.0.2 | 12 GB | Wan Animate 2 · Wan 2.2 Animate GGUF + face video | [▶](https://www.youtube.com/watch?v=9idzB8mlYRY&list=PLRe4JVWoY_AU) · [▶](https://www.youtube.com/watch?v=aqFdglMbcIU&list=PLRe4JVWoY_AU) |
| **[InfiniteTalk Talking Video](workflows/wan2.1/infinitetalk)** | v1.0.0 | 12 GB (not verified) | picture + speech → talking video (lip sync) · single speaker · 3 parts, 9 s · Apache-2.0 | — |
| **[Wan Dancer Music to Dance](workflows/wan2.2/dancer)** | v1.0.0 | 12 GB (not verified) | picture + music → dance video · 5 dance styles · 5 s parts, up to 30 s · Apache-2.0 | — |
| **[Wan 2.2 S2V · 12 GB](workflows/wan2.2/s2v-12gb)** | v1.0.0 | 12 GB (not verified) | picture + speech or song → video with that sound · one person · 2 parts (10 s) or 3 (15 s) · no speed LoRA · Apache-2.0 | — |
| **[Mochi 1 Preview · 12 GB](workflows/mochi/mochi-1-12gb)** | v1.0.0 | 12 GB (not verified) | T2V 848x480 · 37 or 61 frames · fp8 · Apache-2.0 | — |

### 🖼️ Image

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|:---:|:---:|---|---|
| **[Flux Kontext GGUF](workflows/flux/kontext)** | v2.3.0 | 4 GB | T2I | [CivitAI](https://civitai.com/models/1311703) · [HF](https://huggingface.co/The-frizzy1/Flux-Kontext-GGUF-4GB) · [▶](https://www.youtube.com/watch?v=4C0RJ01yRok&list=PLG_da2oqTx7k) |
| **[FLUX 3 Klein · 12 GB](workflows/flux/flux3-klein-12gb)** | v2.0.0 | 12 GB | T2I · edit (1–4 images) · prompt upsampler · low-VRAM edit (no upsampler) | [▶](https://www.youtube.com/watch?v=1hcEfrc066o) |
| **[MOSS-Image · 12 GB](workflows/moss/moss-image-12gb)** | v2.0.0 | 12 GB | T2I (one node, Quality / Turbo) · layout (boxes) · edit · control (MoGe) | [▶](https://www.youtube.com/watch?v=1hcEfrc066o) |
| **[Fibo 2.0 Edit + Text to Image · 12 GB](workflows/fibo/fibo2-edit-12gb)** | v1.1.0 | 12 GB | edit · prompt enhancer · non-commercial | — |
| **[MiniMax H3 Image · 12 GB](workflows/minimax/h3-image-12gb)** | v2.1.1 | 12 GB | T2I · edit (1–2 pictures) · area edit (box / painted mask) · App mode | [▶](https://www.youtube.com/watch?v=YhjCuyVnua8) |
| **[Flux.2 Dev GGUF](workflows/flux/flux2-dev)** | v2.0.1 | 6 GB | T2I | [CivitAI](https://civitai.com/models/2508110) · [▶](https://www.youtube.com/watch?v=dcekWAbgDXg&list=PLG_da2oqTx7k) |
| **[FLUX.1 Krea [dev] · 12 GB](workflows/flux/flux1-krea-dev-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · photo look · guidance input · non-commercial model | — |
| **[Qwen Image & Edit 2509](workflows/qwen/image-edit-2509)** | v2.0.1 | 4 GB | T2I · image edit | [CivitAI](https://civitai.com/models/2229874) · [HF](https://huggingface.co/The-frizzy1/Qwen-Image-Edit-2509-GGUF) · [▶](https://www.youtube.com/watch?v=NPni2ulov34&list=PLG_da2oqTx7k) |
| **[Qwen Image 2.1 · 12 GB](workflows/qwen/image-2.1-12gb)** | v2.0.1 | 12 GB | T2I native 2K · turbo LoRA | [▶](https://www.youtube.com/watch?v=C5wZ2gU7j9E&list=PLG_da2oqTx7k) · [▶](https://www.youtube.com/watch?v=-yJvQ3lxWsE&list=PLG_da2oqTx7k) |
| **[Qwen Image 2.1 Ultimate · 12 GB](workflows/qwen/image-2.1-ultimate-12gb)** | v2.1.1 | 12 GB | T2I · Turbo · edit · remove background · ControlNet pose / depth / edges | [▶](https://www.youtube.com/watch?v=N7X0QBZ_r9c&list=PLG_da2oqTx7k) |
| **[Ming Image 0.1 · 12 GB](workflows/ming/image-0.1-design-12gb)** | v1.0.1 | 4 GB* | T2I · edit · RGBA | [▶](https://www.youtube.com/watch?v=DTleXeD74vs&list=PLG_da2oqTx7k) |
| **[Z-Image Turbo GGUF](workflows/z-image/turbo)** | v1.0.1 | 4 GB | T2I (fast turbo) | [CivitAI](https://civitai.com/models/2561639) |
| **[Z-Image Turbo ControlNet · 12 GB](workflows/z-image/turbo-controlnet-12gb)** | v1.0.0 | 12 GB (not verified) | picture + text → image · ControlNet edges / pose / depth picture · 8 steps · Apache-2.0 | — |
| **[FireRed Image Edit 1.1](workflows/firered/image-edit-1.1)** | v1.0.0 | 12 GB (not verified) | edit · up to 3 pictures · Lightning 8-step · Apache-2.0 | — |
| **[Bernini-R Image Edit](workflows/bernini/bernini-r)** | v1.0.0 | 12 GB (not verified) | edit · optional reference picture · Turbo switch (6 steps) · Apache-2.0 | — |
| **[Qwen-Image 2512 · 12 GB](workflows/qwen/image-2512-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · Turbo switch (4 steps) · text in pictures · Apache-2.0 | — |
| **[Qwen-Image-Layered](workflows/qwen/image-layered)** | v1.0.0 | 12 GB (not verified) | picture → RGBA layers (2 and 4 layers tested) · Apache-2.0 | — |
| **[LongCat-Image · 12 GB](workflows/longcat/image-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · edit (Turbo, 8 steps) · text in pictures · Apache-2.0 | — |
| **[Lens + Lens Turbo · 12 GB](workflows/lens/lens-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · Turbo (4 steps) · 20-step file with negative prompt · MIT | — |
| **[Capybara Image Edit](workflows/capybara/image-edit)** | v1.0.0 | 12 GB (not verified) | edit · keeps the picture's shape · MIT | — |
| **[Kandinsky 5.0 Lite](workflows/kandinsky/kandinsky-5)** | v1.0.0 | 12 GB (not verified) | T2I · T2V (16-step) · I2V · MIT | — |
| **[Anima](workflows/anima/anima)** | v1.0.0 | 12 GB (RTX 3060) | T2I anime / illustration · Turbo switch (8 steps) · non-commercial model | — |
| **[SDXL](workflows/sdxl/sdxl)** | v1.0.0 | 12 GB (RTX 3060) | T2I · SDXL base 1.0 · one checkpoint file | — |
| **[HiDream-O1-Image · 12 GB](workflows/hidream/hidream-o1-12gb)** | v1.0.1 | 12 GB (not verified) | T2I 2048x2048 · edit · Gemma 4 prompt rewrite · MIT | — |
| **[Chroma1-HD](workflows/chroma/chroma)** | v1.0.0 | 12 GB (not verified) | T2I · real CFG + negative prompt · fp8 · Apache-2.0 | — |
| **[Cosmos Predict2 2B · 12 GB](workflows/cosmos/predict2-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · I2V (848x480, 5.8 s) · NVIDIA Open Model License | — |
| **[ERNIE-Image Turbo](workflows/ernie/ernie-image)** | v1.0.0 | 12 GB (not verified) | T2I · text in pictures · 8 steps · prompt enhancer · Apache-2.0 | — |
| **[Stable Diffusion 3.5 Large](workflows/sd3.5/large)** | v1.0.0 | 12 GB (not verified) | T2I · SD3.5 Large fp8 · one checkpoint file · Stability AI Community License | — |
| **[HunyuanImage 2.1 · 12 GB](workflows/hunyuan/image-2.1-12gb)** | v1.0.0 | 12 GB (not verified) | T2I 2048x2048 · distilled fp8 · 8 steps · text in pictures · Tencent Hunyuan Community License | — |
| **[Mage-Flow](workflows/mage/mage-flow)** | v1.0.0 | 12 GB (RTX 3060) | T2I · Mage-Flow 4B int8 · 20 steps · MIT | — |
| **[Ideogram 4 · 12 GB](workflows/ideogram/ideogram-4-12gb)** | v1.0.0 | 12 GB (not verified) | T2I · Ideogram 4 int8 · in-graph JSON prompt rewrite · 20 steps · non-commercial | — |
| **[Krea 2 Ultimate · 12 GB](workflows/krea/krea-2-ultimate-12gb)** | v2.1.1 | 4 GB* | T2I · style reference · style LoRAs · Kroma | [▶](https://www.youtube.com/watch?v=RGqji3525Us) |

### 🧊 3D

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|---|---|---|---|
| **[Image to 3D Ultimate · 12 GB](workflows/3d/image-to-3d-ultimate-12gb)** | v2.0.2 | 12 GB | image → textured mesh (Pixal3D · TRELLIS.2) | — |
| **[Hunyuan3D 2.1 · 12 GB](workflows/hunyuan/hunyuan3d-2.1-12gb)** | v1.0.0 | 12 GB (RTX 3060) | image → 3D shape (.glb, untextured) · background removal · face count | — |

### 🔊 Audio

| Workflow | Ver | Min VRAM | Tasks | Links |
|---|:---:|:---:|---|---|
| **[AI Audio Maker](workflows/audio/ai-audio-maker)** | v1.0.1 | low | Audio · video-sync (MMAudio) | [CivitAI](https://civitai.com/models/2539489) |
| **[YuE2 Music · 12 GB](workflows/audio/yue2-music-12gb)** | v1.0.1 | 4 GB* | text → song · cover | [▶](https://www.youtube.com/watch?v=dS7e4nSQOkQ) |
| **[MiniMax Music 3 · 12 GB](workflows/audio/minimax-music3-12gb)** | v1.1.0 | 12 GB† | caption + lyrics → song · instrumental · App mode | — |
| **[ACE-Step 1.5 XL Music](workflows/audio/ace-step-1.5)** | v1.1.0 | 12 GB (XL turbo, tested on RTX 3060) | style + lyrics → song · instrumental · MIT | — |
| **[Stable Audio 3 Medium Base](workflows/audio/stable-audio-3)** | v1.0.0 | 12 GB (not verified) | idea → music · sound effect · App mode | — |

<sub>▶ = video walkthrough on YouTube. 4 GB* = the 12 GB workflow's own files also ran on a 4 GB RTX 3050 Ti laptop with 16 GB RAM, slower: times in [docs/BENCHMARKS.md](docs/BENCHMARKS.md). † = 12 GB measured with v1.0.0 on an RTX 3060; v1.1.0 has the same files and is not re-measured on a 12 GB card.</sub>

---

## Benchmarks
Every workflow's times on an RTX 3060 12 GB and a 4 GB RTX 3050 Ti laptop, the same graphs side by side: [docs/BENCHMARKS.md](docs/BENCHMARKS.md).

---

## Newest vs older

The older GGUF workflows still work and stay here for 4 GB cards. If you have 12 GB, start with the newest one:

| Older | Newest |
|---|---|
| Wan 2.1 GGUF / FLF2V, Hunyuan Video, LTX-2 GGUF, LTX-2.3 Ultimate · 12 GB | [MiniMax H3 Ultimate](workflows/minimax/h3-ultimate-12gb) · [LTX 2.5 Ultimate](workflows/ltx/ltx-2.5-ultimate-12gb) |
| Wan 2.2 Animate (5 custom node packs) | [Wan Animate Ultimate · 12 GB](workflows/wan2.2/animate-ultimate) · [Viggle-Animate (H3)](workflows/minimax/viggle-animate-h3) |
| Flux Kontext, Qwen Image & Edit 2509, Qwen Image 2.1 · 12 GB | [Qwen Image 2.1 Ultimate](workflows/qwen/image-2.1-ultimate-12gb) |
| Flux.2 Dev, Z-Image Turbo | [FLUX 3 Klein](workflows/flux/flux3-klein-12gb) · [Krea 2 Ultimate](workflows/krea/krea-2-ultimate-12gb) · [Ming Image 0.1](workflows/ming/image-0.1-design-12gb) |

On **4 GB**: Wan 2.2 GGUF, Wan 2.2 Animate (Q4), Qwen Image & Edit 2509, Z-Image Turbo and LTX-2 GGUF are the
picks. How the 12 GB workflows are built (bypassed loaders, the mode switch, "Needs …" checks), frame counts and
sizes: [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).

---

## Wan 2.1 vs 2.2 vs Animate (read this)

These are **three different model families** and their files are **not interchangeable** — the single most
common cause of "it won't load" errors. The short version:

- **Wan 2.1** — older, lightest. 1.3B/14B. One diffusion file. Often the best choice on 4 GB.
- **Wan 2.2** — current mainline. 14B loads **two** files (high-noise + low-noise experts); 5B is a single file.
- **Wan 2.2 Animate** — animates a character from a **reference image + driving video**. It does *not* generate from a prompt alone.

Full comparison, VAE/encoder traps, and a decision guide: **[docs/WAN-LINEAGE.md](docs/WAN-LINEAGE.md)**.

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
python scripts/frizzy.py doctor wan2.2/animate --comfy "C:/path/to/ComfyUI"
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

> **Low on VRAM?** Pick a smaller GGUF quant (Q4/Q3), and enable Sage Attention / Triton where supported.
> The [quantisation cheat-sheet](docs/COMPATIBILITY.md#quantisation-cheat-sheet-gguf) explains the trade-offs.

---

## Documentation

| Doc | What's in it |
|---|---|
| **[docs/DOWNLOADS.md](docs/DOWNLOADS.md)** | Master model database — every file, the exact name the loader expects, and where to get it. |
| **[docs/COMPATIBILITY.md](docs/COMPATIBILITY.md)** | Tasks, VRAM, video sizes / frame counts, GGUF vs int8, custom node packs per workflow. |
| **[docs/WAN-LINEAGE.md](docs/WAN-LINEAGE.md)** | Wan 2.1 vs 2.2 vs Animate — differences and file traps. |
| **[docs/NAMING.md](docs/NAMING.md)** | Naming standard + the CivitAI → semver version map. |
| **[docs/AUDIT.md](docs/AUDIT.md)** | How everything was verified, and anything still open. |
| **[models/README.md](models/README.md)** | Every model family (newest vs older), shared support files, **licenses**. |

---

## Repository layout

Workflows are grouped by model family. Each workflow folder holds the same files.

```
The_frizzy1-Workflows/
├── README.md              you are here
├── docs/                  downloads · compatibility · wan-lineage · naming · audit
├── models/                model-family reference
├── workflows/
│   ├── minimax/           h3-ultimate-12gb · h3-ultimate-max-12gb · pi-h3-12gb · viggle-animate-h3 · h3-character-swap-12gb · h3-singularity-swap-12gb · h3-relight-12gb · ai-influencer-12gb · h3-image-12gb · pika-h3-flex-i2v-12gb
│   ├── ltx/               ltx-2.5-ultimate-12gb · ltx2.3-ultimate · ltx2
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
│   ├── z-image/           turbo · turbo-controlnet-12gb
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

---

## Credits & license

Workflows by **[The_frizzy1](https://civitai.com/user/The_frizzy1)** · videos on
**[YouTube](https://www.youtube.com/@the_frizzy1)** · mirrors on **[Hugging Face](https://huggingface.co/The-frizzy1)**.

This repository (documentation + workflow JSONs) is **[MIT licensed](LICENSE)** — that covers the workflow files, not the
models. Every model keeps its own license: Wan, Qwen Image (original), Z-Image are Apache-2.0; Ming and the 3D models MIT;
MiniMax H3, LTX, Krea 2 / Kroma and Hunyuan have their own community licenses; **Qwen Image 2.1 (research),
Flux Kontext / Flux.2 Dev, YuE2 and MMAudio are non-commercial**. The full table, read from each Hugging Face card:
[models/README.md](models/README.md#licenses-read-before-commercial-use). Check a model's card before commercial use. See also [NOTICE](NOTICE).
