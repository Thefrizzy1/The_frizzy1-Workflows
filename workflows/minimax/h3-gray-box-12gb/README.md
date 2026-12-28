# The_frizzy1 - H3 Gray Box to Render · 12 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> A gray 3D video + a picture of your character + a prompt → a finished shot with the same camera move, with sound.
> You decide where everything is and what the camera does, and MiniMax H3 does the painting. Core ComfyUI nodes only, tested on an RTX 3060.

<p align="center"><img src="samples/sample-1.webp" width="80%" alt="A gray whale over a gray man turns into the finished shot"></p>
<sub>Gray video from Blender, then the finished shot: 5 s, 20 steps, 1280x736, on an RTX 3060 12 GB.</sub>

| | |
|---|---|
| **Model family** | MiniMax H3 Ref2VA (pruned int8) · Fun ControlNet Union 2.0 · LightX2V ref2v turbo LoRA (8 steps) · RIFE 4.25 |
| **Tasks** | Gray 3D video to finished video · 1 or 2 reference pictures · optional start picture · optional own sound · half speed for better motion |
| **Also here** | **Sound Maker**: a sound effect from a text (Stable Audio 3 Small SFX) |
| **Needs** | 12 GB VRAM · 32 GB system RAM (tested) · 46.6 GB of files ([downloads.md](downloads.md)) · no custom nodes |
| **Tested on** | RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.4 · Windows 11 |
| **License** | Workflow: MIT · Models: see [Credits](#credits--license) |

## Install

1. Download this repo (green **Code** button, then **Download ZIP**) and unpack it.
2. Open a terminal in that folder and run the install help. It finds your ComfyUI, shows what is missing and downloads it into the right folders:

```bash
python scripts/frizzy.py doctor minimax/h3-gray-box-12gb
```

   Do you have more than one ComfyUI? Tell it which one: add `--comfy "D:/AI/ComfyUI"` with your own path.

   Do you want the Sound Maker too? Then also run `python scripts/frizzy.py get minimax/h3-gray-box-12gb --optional`.

3. Copy the files from [`example/`](example) into `ComfyUI/input/`.
4. Drag `The_frizzy1_h3-gray-box-12gb_v1.0.0.json` into ComfyUI and press **Run**.

By hand works too: every file and folder is in [downloads.md](downloads.md). Are your models in a subfolder? Pick them once at the bottom of the node.

## How to use it

<p align="center"><img src="samples/workflow.png" width="96%" alt="The workflow: gray video and reference on the left, one node with every setting, the result on the right"></p>

1. **Gray video**: a plain 3D video from Blender or [CozyClay](https://github.com/HaD0Yun/CozyClay). It can be ugly, but the outlines have to be right.
2. **Reference picture**: your character. That is `<Picture 1>` in the prompt.
3. **Prompt**, in three parts: who is in the picture, what every colour in the gray video is, and what happens and what the camera does.
4. **Run**. Out of memory? Lower the megapixels first, then the seconds.

The purple boxes are off. Click one and press **Ctrl+B** to use it: a second reference (an object or a place, `<Picture 2>`), a start picture, or your own sound.

| Setting | Default | What it does |
|---|---|---|
| Length in seconds | 5 | how long the finished clip is |
| Shape | 16:9 | the shape of the clip |
| Size in megapixels | 0.6 | 0.6 = 1056x608 |
| Turbo | on | on = 8 steps, off = 20 steps |
| Half speed | on | makes the shot in slow motion and keeps every second picture. Takes longer. Write the times in the prompt twice as long |
| Gray video already has 48 pictures per second | on | on for a gray video made for half speed (the example is one). Off for a normal video, then RIFE makes the pictures in between |
| Use my own sound | off | H3 builds the clip around your sound and makes its own copy of it |
| Put my clean sound on the video | off | puts your real file back on the finished clip |
| Use the start picture | off | the clip starts with your picture, so it sets the style |
| Follow the gray video: strength / until | 0.9 / 0.8 | how hard, and for how much of the steps |
| Shift | 12 | H3's own value |
| Blur the gray video a little | on | softens the hard 3D edges |

## Measured times

| Shot | Size | Steps | Half speed | RTX 3060 12 GB |
|---|---|---|---|---|
| 3 s | 1056x608 | 8 | off | 5 min 43 s |
| 3 s | 1056x608 | 20 | off | 10 min 23 s |
| 3 s | 1080p | 8 | off | 29 min 57 s |
| 5 s | 1056x608 | 8 | off | 8 min 51 s |
| 5 s | 1056x608 | 8 | on | 30 min 18 s |

These runs were made with the same models, queued straight to ComfyUI. The saved one-node file was tested with two short clips.
The 3 s 1080p shot took 10 min 27 s on a 24 GB RTX PRO 4000.

<p align="center"><img src="samples/sample-2.webp" width="96%" alt="A gray street next to the finished street"></p>
<sub>Left the gray video from Blender, right the result.</sub>

## Sound Maker

`The_frizzy1_h3-gray-box-12gb-sound-maker_v1.0.0.json`: describe a sound, say how many seconds, press **Run**. The file lands in `ComfyUI/output/audio/`.
Load it as **your own sound**. A 3 s sound took 37 s on the RTX 3060.
`example/graybox_splash.flac` was made with it.

<p align="center"><img src="samples/workflow-sound-maker.png" width="70%" alt="The Sound Maker: one box for the text, seconds and seed"></p>

## Known limits
- Hands, feet and signs can still go wrong, most of all in fast shots.
- H3's own copy of your sound can sound metallic. That's what *Put my clean sound on the video* is for.
- ComfyUI 0.47.4 is the version it was tested on. Other versions were not tested.

## Required custom nodes
None.

## Credits & license
- [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) by MiniMax, ComfyUI files by [Comfy-Org](https://huggingface.co/Comfy-Org/MiniMax-H3): [MiniMax H3 Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE). Read it first: it does not cover use in the EU, the UK, South Korea or the USA.
- Turbo LoRA: [LightX2V](https://huggingface.co/lightx2v/Minimax-h3-Turbo)
- RIFE: [Comfy-Org/frame_interpolation](https://huggingface.co/Comfy-Org/frame_interpolation)
- Stable Audio 3 Small SFX: [Stability AI Community License](https://huggingface.co/Comfy-Org/stable-audio-3)

Workflow: MIT, by **The_frizzy1** · [YouTube](https://www.youtube.com/@the_frizzy1)
