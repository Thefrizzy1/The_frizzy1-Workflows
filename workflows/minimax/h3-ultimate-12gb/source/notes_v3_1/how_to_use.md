## How to use - MiniMax H3 Ultimate v3.1.0

Every MiniMax H3 mode in one node, with **ComfyUI's own nodes only**: nothing to install. From v3.0.0 it is the same workflow as **MiniMax H3 Ultimate Max**, without the three node packs that one needs (pi-H3 speed, Steppe 2x upscale, Ripple).

### First time
1. **Update ComfyUI** to 0.47 or newer.
2. **Download the files marked "Always"** in the **Downloads** note (below this one) and put each one in the folder in its row.
3. **Restart ComfyUI**, open this workflow again and press **Run**.

### New in v3.1.0
- **Change only the Seed and the prompt isn't read again.** The first clip's prompt now sits outside the loop, so ComfyUI keeps it for the next Run.
- **Loop reads the prompts of clip 2 and later in one go**, not one before every clip. ComfyUI still reads those again on every Run: it keeps nothing that sits inside a loop.
- **Reference video**: a new purple box. H3 looks at a short clip, like it looks at a Reference picture. Write `<Video 1>` in the prompt. It is slow.
- The example prompt is the same rainy street, now with a spoken line and music.

### Came in v3.0.0
- **Loop**: a longer video out of several clips, in one Run.
- **Better sound** (on): normal H3 redoes the sound after the clip is made.
- **Model**: Auto, FL2VA or Ref2VA.
- **Reference sound: put its own file on the video**.
- **MiniMax turbo runs 8 steps in every mode.** R2V, Multiframe and ControlNet need a new LoRA file for it (Downloads note).
- **Full HD is gone from Upscale.** Set **Megapixels 2.0** instead: that is 1920x1088.

### The Reference sound's own file on the video (off by default)
H3 never plays your **Reference sound** itself. It makes new sound that sounds like it, and that copy can come out metallic.

Turn on **Reference sound: put its own file on the video** and the saved video gets your file as its sound, untouched. H3 still hears the sound while it makes the clip.

- Switch on the **Reference sound** box first (Ctrl+B) and write `<Audio 1>` in the prompt. It works in R2V, Multiframe and ControlNet.
- Use a sound that is as long as the clip. A longer one is cut off at the end of the clip.
- Loop ignores this switch.

### Loop (off by default)
Makes a longer video out of several clips, in one Run.
1. Turn on **Loop**.
2. **Length of one clip**: 10 s if your card can do it, otherwise 5 s. Longer clips mean fewer joins, and fewer joins look better.
3. **Length of the whole video**: 15 s with 5 s clips = 3 clips. The workflow does the math. H3 only takes certain lengths, so the video can be a few frames longer or shorter (15 s comes out as 15.08 s).

Every next clip starts from the last 22 frames and the sound of the clip before. Those 22 frames are cut out again, so nothing is in there twice.

**A prompt for every clip:** put a line with `---` between them. Fewer prompts than clips: the last one repeats. No `---`: every clip gets the same prompt.

The first frame and the guide frames are for the first clip, the last frame is for the last clip. References work in every clip. **Extend** works too: it goes on from your video. ControlNet ignores Loop.

You get the video when the last clip is done.

### How it opens
**Speed: MiniMax turbo (8 steps) · Upscale: RelayVSR 2x · Megapixels 0.9 (1280x736) · Better sound on.** Write your prompt and press **Run**.

**My RTX 3060 12 GB, 5 s at 1280x736 as it opens:** 160.2 s on the first run, 148.4 s with another Seed (v3.0.0: 377.5 s). With another Seed the text encoder isn't loaded again. v2.7.1 made that clip in 112.9 s, without Better sound. All times: the README.

**Faster:** start ComfyUI with `--use-ck-attention` (right click `run_nvidia_gpu.bat` → Edit in Notepad, add it to the end of the first line, save, restart). My times are with it on.

### The settings
**Modes:** the **Inputs, modes and output** note says which purple box each mode needs. Click a box and press **Ctrl+B** to switch it on.

**Model** picks the H3 file, and only that one is loaded. You only need the file you choose on disk:
- **Auto**: R2V, Multiframe and ControlNet use Ref2VA, every other mode uses FL2VA.
- **FL2VA** or **Ref2VA**: that file in every mode. For a first or last frame I recommend FL2VA.

**Speed** sets the LoRA, steps and schedule by itself:
- **MiniMax turbo** (default, 8 steps, it picks the LoRA for your model by itself) · **Pika Flex** (6) · **Pika Flex Turbo** (4) · **None** (20 steps, slow).

**Better sound** (on by default): normal H3 redoes the sound after the clip is made, without the speed LoRA, while it looks at the finished clip, so the words stay on the lips. The picture doesn't change. Speed None already is normal H3, so there it does nothing.

**Megapixels is always the size you get**, whatever Upscale you choose. At 16:9: 0.4 = 864x480, 0.9 = 1280x736, 2.0 = 1920x1088, 3.5 = 2560x1440.

**Upscale** decides how it gets there:
- **RelayVSR 2x** (default): H3 makes half the size, RelayVSR doubles the frames.
- **Off**: H3 makes the full size itself. Slow.

**The rest:** Frame interpolation 2x (RIFE, 48 fps, beta), Sparse attention, the model files, and **Your LoRA 1 / 2** (strength 0 = off).

**Tips**
- ComfyUI can warn about missing models when you open this. If you have the files for your settings, close the warning and press **Run**.
- **"not found", but you do have the file?** It has to be directly in the folder, not in a folder inside it, with the same name as in the Downloads note. Then press **R**.
- **MiniMax turbo** prints red lines with "ERROR lora ... adaln_proj" in the black ComfyUI window. The clip still gets made. ComfyUI skips a part of that LoRA, because it was made for the big H3 file and not for the smaller one used here.
- Out of memory: close the browser and other apps, then Megapixels 0.4. Keep 32 GB of RAM.
- Want pi-H3 (4 steps), Steppe 2x or Ripple? Use **MiniMax H3 Ultimate Max**. It needs three node packs.
- Double-click the node to see every step.
