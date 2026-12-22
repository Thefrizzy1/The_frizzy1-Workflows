## How to use - MiniMax H3 Ultimate Max v1.2.0

Every MiniMax H3 mode in one node, plus **Steppe 2x** (a sharper upscaler) and **Ripple** (change something in a clip you already have). Want no custom nodes at all? Use **MiniMax H3 Ultimate**.

**First time:** install the three node packs and the six files in the **Downloads** note, restart ComfyUI.

### The best way to run it = how it opens
**Speed: pi-H3 4 steps · Upscale: Steppe 2x · Megapixels 0.9.** Write your prompt and press **Run**. On my RTX 3060 (12 GB): 122 s on the first run, 94 s on the second, for 5 s at 1280x736 with sound.

**12 s faster:** start ComfyUI with `--use-ck-attention` (right click `run_nvidia_gpu.bat` → Edit in Notepad, add it to the end of the first line, save, restart). On my RTX 3060 the second run went from 107 s to 95 s. My times are with it on.

### If you want something else
| You want | Set | RTX 3060, second run |
|---|---|---|
| the fastest good clip | Upscale: **RelayVSR 2x** (softer hair and signs) | 53 s |
| to test a prompt | Speed: **pi-H3 2 steps** + RelayVSR 2x (people in the background smear) | 46 s |
| a big clip, 2560x1472 | Upscale: **Steppe 2x on top** | about 7 and a half min |
| H3 without an upscaler | Upscale: **Off** | 197 s (I2V) |
| the look of normal Ultimate | Speed: **MiniMax turbo** + RelayVSR 2x | 99 s |
| a change in a clip you have | Mode: **Ripple** + the **Ripple Clip** box | 111 s (658x378) |

**Modes:** the **Inputs, modes and output** note says which purple box each mode needs. Click a box and press **Ctrl+B** to switch it on.

**Model** picks the H3 file, and only that one is loaded. You only need the file you choose on disk:
- **Auto**: R2V, Multiframe and ControlNet use Ref2VA, every other mode uses FL2VA.
- **FL2VA** or **Ref2VA**: that file in every mode. All nine modes ran on both. For a first or last frame I recommend FL2VA. Try both with the same Seed.

**Speed** sets the LoRA or adapter, steps and schedule by itself:
- **pi-H3 4 steps** (default) / **2 steps**: Lakonik's pi-H3 1.5. Made for the FL2VA model; on Ref2VA it is **beta**.
- **MiniMax turbo** (8 steps on FL2VA, 4 on Ref2VA) · **Pika Flex** (6) · **Pika Flex Turbo** (4) · **None** (20 steps, slow).

**Upscale** (Megapixels stays the size you get, except for "on top" and Full HD):
- **Steppe 2x** (default): H3 at half size, Steppe doubles it before the decode.
- **RelayVSR 2x**: H3 at half size, RelayVSR doubles the frames. The fastest.
- **Steppe 2x on top**: H3 at your size, then twice as big.
- **Full HD 1088p**: a gentle second H3 pass, over 13 minutes on my card. **Off**: H3 at your size.

**The rest:** Frame interpolation 2x (RIFE, 48 fps, beta), Sparse attention, the model files, and **Your LoRA 1 / 2** (strength 0 = off).

**Tips**
- A red model box you don't need: point it at any file you have in that folder. It never loads unless your settings use it.
- Out of memory: close the browser and other apps, then Megapixels 0.4. Keep 32 GB of RAM.
- Every time I measured is in the README. Double-click the node to see every step.
