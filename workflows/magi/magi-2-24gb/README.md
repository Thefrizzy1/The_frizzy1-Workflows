# The_frizzy1 - MAGI-2 · 24 GB v1.0.0

☕ If this workflow saved you time: **[Buy me a coffee](https://buymeacoffee.com/the_frizzy1)**

> Sand AI's 482B MAGI-2 on one 24 GB card: video **with sound** from a text, a start picture or a picture of your character.
> The model is 2-bit (QTIP) and streams from your SSD. Three small workflows, one node pack, tested on an RTX PRO 4000 24 GB with 62 GB RAM.

<p align="center"><img src="samples/sample-1.webp" width="80%" alt="An old fisherman on a pier looks up and speaks"></p>
<sub>Text to video, 896x512, 5 s, 6 steps, 6.5 min on an RTX PRO 4000 24 GB. He says "The tide always comes back in the evening." With sound: <a href="samples/magi-2-t2v-896x512-6steps.mp4">mp4</a>.</sub>

| | |
|---|---|
| **Model family** | MAGI-2 482B (Sand AI) · QTIP 2-bit by Alissonerdx · DMD2 6-step LoRA v3 |
| **Tasks** | Text to video · picture to video · reference to video (your character) · all with stereo sound and speech |
| **Needs** | 24 GB VRAM (peak 12.6 to 16.7 GB measured) · 64 GB system RAM (62 GB tested) · a fast NVMe SSD · 160 GB of files ([downloads.md](downloads.md)) · node pack [MAGI-2-ComfyUI](https://github.com/alisson-anjos/MAGI-2-ComfyUI) |
| **Tested on** | RTX PRO 4000 Blackwell 24 GB · 62 GB RAM · 2x Samsung NVMe (RAID 1) · ComfyUI 0.49.3 · Linux |
| **License** | Workflow: MIT · MAGI-2: **non-commercial only**, see [Credits & license](#credits--license) |

## Install

1. Install the node pack in `ComfyUI/custom_nodes` (tested at commit `a07c9d0`):

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/alisson-anjos/MAGI-2-ComfyUI.git
```

   Its `requirements.txt` asks for transformers 5.17 or newer. A recent ComfyUI already has the rest.

2. Get the models. From the root of this repo:

```bash
python scripts/frizzy.py get magi/magi-2-24gb --optional
```

   `--optional` is needed here: the model is a folder of 39 files, and the decoders and the tokenizer are folders too.
   Or use the node pack's own script, it puts the same files in the same folders: `python download_models.py` inside `custom_nodes/MAGI-2-ComfyUI`.

3. Copy the two pictures from [`example/`](example) into `ComfyUI/input/`.
4. Drag one of the workflows into ComfyUI and press **Run**:
   - `The_frizzy1_magi-2-t2v-24gb_v1.0.0.json`: text to video
   - `The_frizzy1_magi-2-i2v-24gb_v1.0.0.json`: start picture to video
   - `The_frizzy1_magi-2-r2v-24gb_v1.0.0.json`: your character (`ref_1`) in a new scene

Is the LoRA in a subfolder of `models/loras`? Pick it once in *MAGI-2 · Load LoRA*.

API format (for scripts): [`source/`](source). These are the exact graphs from the test, made from the three workflows.

## How to use it

1. **Prompt**: write what happens **and** what you hear. Put spoken words in quotes, say who speaks and how. MAGI-2 makes the voice, the lip sync and the sounds.
2. **Size**: 896x512 is the default. 640x352 is twice as fast, 1280x720 is about 2.5 times slower.
3. **Run**. The first run loads the text encoder, then streams the model from the SSD at every step. Close other big programs: the nodes keep about 40 GB of RAM busy.

| Setting | Default | What it does |
|---|---|---|
| Width x height | 896x512 | multiple of 16. 640x352, 896x512 and 1280x720 were tested |
| Seconds | 5 | 5 s = 65 frames at 12.5 fps. Longer was not tested |
| fps | 12.5 | 25 was not tested |
| Steps | 6 | with the fast LoRA. 16 without it (2.5 times slower) |
| ram_gb | 0 | 0 = automatic: the free RAM minus 20 GB |
| LoRA strength | 1.0 | the LoRA author's value. 4 steps leaves ghosts, so stay at 6 |

## Measured times

RTX PRO 4000 Blackwell 24 GB, 62 GB RAM, model on NVMe. One clip per run, 5 s, 12.5 fps, seed 42. *Total* is from queue to the finished mp4, with the model streaming from the SSD (no warm cache).

| Mode | Size | Steps | s/step | Total | Peak VRAM (GiB) | Peak RAM of ComfyUI (GiB) | Sound |
|---|---|---|---|---|---|---|---|
| T2V | 640x352 | 6 + LoRA | 30 | 3.5 min | 12.6 | 42.2 | yes |
| T2V | 640x352 | 16, no LoRA | 31 | 8.5 min | 12.6 | 43.4 | yes |
| I2V | 640x352 | 6 + LoRA | 30 | 3.5 min | 12.6 | 43.2 | yes |
| R2V | 640x352 | 6 + LoRA | 36 | 4.1 min | 13.5 | 42.4 | yes |
| **T2V** (this .json) | **896x512** | **6 + LoRA** | **61** | **6.4 min** | 14.4 | 42.8 | yes |
| **I2V** (this .json) | **896x512** | **6 + LoRA** | **60** | **6.4 min** | 14.4 | 44.1 | yes |
| **R2V** (this .json) | **896x512** | **6 + LoRA** | **70** | **7.4 min** | 15.1 | 44.2 | yes |
| T2V | 1280x720 | 6 + LoRA | 150 | 15.6 min | 16.7 | 42.1 | yes |

The bold rows are the three saved `.json` files, run as they are (only the LoRA path differs: it sits in a subfolder on the test PC), with ram_gb on automatic (it chose 37 GB). The other rows used the same nodes with ram_gb 36.
1280x720 at 6 steps was the biggest run. 1080p, 16 steps at 720p and clips longer than 5 s would each take more than 30 minutes here and were not tested.

- Every clip came out with stereo sound (44.1 kHz). A speech-to-text check (Whisper small) heard the exact lines from the prompts in every T2V and R2V clip (5 T2V, 2 R2V).
- The model streams from the SSD at every step, so a slower SSD or less RAM means slower steps. Swap barely moved (+0.6 GiB at most). The whole PC used 44 to 46 GiB of RAM at the peak.

## Quality

- **Text to video**: very good. Sharp, stable faces, a clean voice with lip sync, gulls and waves where the prompt asks for them. 16 steps without the LoRA looks a bit more natural (softer light), 6 steps with it is close.
- **Reference to video**: the raccoon kept its face, jacket and jeans, and said its line. The **first frame** of the clip is the reference picture itself. Cut it off (0.08 s).
- **Picture to video**: the start picture is kept well, but in both tests the runner jogged almost on the spot. The sound was footsteps and breathing, once with a short voice line the prompt did not ask for. Describe the motion and the sound you want in detail.

<p align="center"><img src="samples/sample-2.webp" width="80%" alt="The raccoon from the reference picture walks into a kitchen and speaks"></p>
<sub>Reference to video, 640x352, 6 steps, 4.1 min. "Who ate all my cookies?" With sound: <a href="samples/magi-2-r2v-640x352-6steps.mp4">mp4</a>.</sub>

## Known limits
- 482B parameters at 2 bits: you need about 40 GB of free RAM and a fast SSD. A PC with 32 GB of RAM was not tested. The node pack offers a smaller QTIP-1.5-Mix version for that, also not tested here.
- R2V: the first frame is the reference picture.
- I2V: little motion in our two tests.
- Only the sizes in the table were tested. 25 fps, clips longer than 5 s, the *Grow* and *Spark* options and Windows were not tested.
- The text encoder (Qwen3.5 27B) prints a warning about a slow fallback without `causal_conv1d` and `flash-linear-attention`. It still took only 5 to 10 s.

## Required custom nodes
| Node | Link |
|---|---|
| MAGI-2-ComfyUI (by alisson-anjos) | https://github.com/alisson-anjos/MAGI-2-ComfyUI |

## Credits & license
- [MAGI-2](https://huggingface.co/sand-ai/MAGI-2) by Sand AI: [MAGI Model Community License](https://huggingface.co/sand-ai/MAGI-2/blob/main/LICENSE). **Non-commercial only.** It counts as commercial use when the videos earn money in any way, also through ads, tips, memberships or sponsored videos. For that you need written permission from Sand AI (opensource@sand.ai). You may not use the outputs to train other AI models.
- QTIP 2-bit weights, the LoRA and the node pack: [Alissonerdx/MAGI-2-ComfyUI](https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI) and [alisson-anjos/MAGI-2-ComfyUI](https://github.com/alisson-anjos/MAGI-2-ComfyUI), under the same MAGI license.
- TurboVAED: [sand-ai/MAGI-2-TurboVAED](https://huggingface.co/sand-ai/MAGI-2-TurboVAED), MAGI license.
- Text encoder: [Qwen3.5-27B](https://huggingface.co/Qwen/Qwen3.5-27B) (Apache 2.0), as W4A8 by Alissonerdx.
- Audio decoder: [EAR_VAE](https://huggingface.co/earlab/EAR_VAE) (Apache 2.0). Video VAE: [Wan 2.2](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) (Apache 2.0).
- The older 114B MAGI-2 preview is Apache 2.0, but its 4-bit file alone is 72 GB: more than this PC's RAM. It is not used here.

Workflow: MIT, by **The_frizzy1** · [YouTube](https://www.youtube.com/@the_frizzy1)
