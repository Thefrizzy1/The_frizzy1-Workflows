## How to use - MiniMax H3 Ultimate Max v1.3.2

Every MiniMax H3 mode in one node, plus **Steppe 2x** (a sharper upscaler) and **Ripple** (change something in a clip you already have). Want no custom nodes at all? Use **MiniMax H3 Ultimate**.

### First time
1. **Update ComfyUI** to 0.47 or newer.
2. **Install the three node packs** from the **Downloads** note (below this one).
3. **Download the six files marked "Always"** in the same note and put each one in the folder in its row.
4. **Restart ComfyUI**, open this workflow again and press **Run**.

### How it opens
**Speed: pi-H3 4 steps · Upscale: Steppe 2x · Megapixels 2.0 (1920x1088).** Write your prompt and press **Run**.

**Megapixels 0.9 is faster** (1280x736): 144 s on the first run, 118 s on the second on my RTX 3060 (12 GB), for 5 s with Better sound on.

**12 s faster:** start ComfyUI with `--use-ck-attention` (right click `run_nvidia_gpu.bat` → Edit in Notepad, add it to the end of the first line, save, restart). That is what it saved on my RTX 3060. My times are with it on.

### If you want something else
The times in this table are at **Megapixels 0.9** with **Better sound off**, unless it says so. Better sound adds about half a minute.

| You want | Set | RTX 3060, second run |
|---|---|---|
| the fastest good clip | Upscale: **RelayVSR 2x** (softer hair and signs) | 53 s |
| to test a prompt | Speed: **pi-H3 2 steps** + RelayVSR 2x (people in the background smear) | 46 s |
| 1080p with MiniMax turbo | Megapixels **2.0** (1920x1088), Upscale: **Steppe 2x**, Speed: **MiniMax turbo** | 320 s with Better sound |
| a big clip, 2560x1440 | Megapixels **3.5**, Upscale: **Steppe 2x** | about 7 and a half min |
| H3 without an upscaler | Upscale: **Off** | 197 s (I2V) |
| the look of normal Ultimate | Speed: **MiniMax turbo** + RelayVSR 2x | 99 s |
| a change in a clip you have | Mode: **Ripple** + the **Ripple Clip** box | 111 s (658x378) |

**Modes:** the **Inputs, modes and output** note says which purple box each mode needs. Click a box and press **Ctrl+B** to switch it on.

**Model** picks the H3 file, and only that one is loaded. You only need the file you choose on disk:
- **Auto**: R2V, Multiframe and ControlNet use Ref2VA, every other mode uses FL2VA.
- **FL2VA** or **Ref2VA**: that file in every mode. All nine modes ran on both. For a first or last frame I recommend FL2VA. Try both with the same Seed.

**Speed** sets the LoRA or adapter, steps and schedule by itself:
- **pi-H3 4 steps** (default) / **2 steps**: Lakonik's pi-H3 1.5. Made for the FL2VA model; on Ref2VA it is **beta**.
- **MiniMax turbo** (8 steps, it picks the LoRA for your model by itself) · **Pika Flex** (6) · **Pika Flex Turbo** (4) · **None** (20 steps, slow).

**Better sound** (on by default): normal H3 redoes the sound after the clip is made, without the speed LoRA or adapter, while it looks at the finished clip, so the words stay on the lips. The picture doesn't change. It takes about half a minute extra per 5 s clip. Ripple keeps your clip's own sound, and Speed None already is normal H3, so there it does nothing.

**Megapixels is always the size you get**, whatever Upscale you choose. At 16:9: 0.4 = 864x480, 0.9 = 1280x736, 2.0 = 1920x1088, 3.5 = 2560x1440.

**Upscale** decides how it gets there:
- **Steppe 2x** (default): H3 makes half the size, Steppe doubles it before the decode.
- **RelayVSR 2x**: H3 makes half the size, RelayVSR doubles the frames. The fastest.
- **Off**: H3 makes the full size itself. Slow: 1080p with MiniMax turbo took 26 minutes on my RTX 3060.

**The rest:** Frame interpolation 2x (RIFE, 48 fps, beta), Sparse attention, the model files, and **Your LoRA 1 / 2** (strength 0 = off).

**Tips**
- ComfyUI can warn about missing models when you open this. If you have the files for your settings, close the warning and press **Run**.
- **"not found", but you do have the file?** It has to be directly in the folder, not in a folder inside it, with the same name as in the Downloads note. Then press **R**.
- **MiniMax turbo** prints red lines with "ERROR lora ... adaln_proj" in the black ComfyUI window. The clip still gets made. ComfyUI skips a part of that LoRA, because it was made for the big H3 file and not for the smaller one used here.
- Out of memory: close the browser and other apps, then Megapixels 0.9 or 0.4. Keep 32 GB of RAM.
- Every time I measured is in the README. Double-click the node to see every step.