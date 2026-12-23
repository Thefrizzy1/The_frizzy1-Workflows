## How to use - MiniMax H3 Ultimate Max v1.6.0

Every MiniMax H3 mode in one node, plus **Steppe 2x** (a sharper upscaler) and **Ripple** (change something in a clip you already have). Want no custom nodes at all? Use **MiniMax H3 Ultimate**.

### First time
1. **Update ComfyUI** to 0.49 or newer. Older ones don't have Spark attention and stop with an error.
2. **Install the node packs** from the **Downloads** note (below this one).
3. **Download the six files marked "Always"** in the same note and put each one in the folder in its row.
4. **Restart ComfyUI**, open this workflow again and press **Run**.

### New in v1.6.0
- **It opens at Megapixels 0.9 (1280x736)** with **pi-H3 4 steps**. That is the fast one that still looks good. 1080p is Megapixels 2.0.
- **A better prompt to start from.** The prompt in the node is written the way H3 was trained. See **How to write the prompt** below.
- **Reference video**: a new purple box. H3 looks at a short clip, like it looks at a Reference picture. Write `<Video 1>` in the prompt.
- **Change only the Seed and the prompt isn't read again.** The first clip's prompt now sits outside the loop, so ComfyUI keeps it for the next Run.
- **Loop reads the prompts of clip 2 and later in one go**, not one before every clip. ComfyUI still reads those again on every Run: it keeps nothing that sits inside a loop.
- **Sparse attention is now Spark** (off by default). It only does something when H3 itself makes a big picture, about 0.9 Megapixels with Upscale Off or bigger. There it was faster and the picture changed, so compare with the same Seed.

### How to write the prompt
H3 was trained on prompts with three parts. Keep the three names exactly like this:

```
integrated_multimodal_description: [Shot 1] what you see, the camera move, and who says what.

overall_soundscape: the sounds in the scene.

non_diegetic_music: the music, or N/A.
```

- **Speech:** `the old man with a deep voice (S1) says: <d>[English] Storm's coming.</d>`
- **Camera:** say the move, how much and how fast: `The camera pushes in with small amplitude at slow speed.`
- **I2V:** start the prompt with this line, then the three parts: `For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.`
- **R2V, Multiframe, ControlNet:** say what each input is: `<Subject 1> is the man in <Picture 1>, with short dark hair and a black tank top.` Then use `<Subject 1>` in the description.
- Long and exact beats short. pi-H3 1.5 needs a detailed prompt more than the other speeds.

### Loop (off by default)
Makes a longer video out of several clips, in one Run.
1. Turn on **Loop**.
2. **Length of one clip**: 10 s if your card can do it (on my RTX 3060 it runs at Megapixels 0.9), otherwise 5 s. Longer clips mean fewer joins, and fewer joins look better.
3. **Length of the whole video**: 15 s with 5 s clips = 3 clips. The workflow does the math. H3 only takes certain lengths, so the video can be a few frames longer or shorter (15 s comes out as 15.08 s).

Every next clip starts from the last 22 frames and the sound of the clip before. Those 22 frames are cut out again, so nothing is in there twice.

**A prompt for every clip:** put a line with `---` between them. Fewer prompts than clips: the last one repeats. No `---`: every clip gets the same prompt.

The first frame and the guide frames are for the first clip, the last frame is for the last clip. References work in every clip. **Extend** works too: it goes on from your video. ControlNet and Ripple ignore Loop.

You get the video when the last clip is done. For a very long one: make a minute, check it, then go on from it with Extend + Loop.

### The Reference sound's own file on the video (off by default)
H3 never plays your **Reference sound** itself. It makes new sound that sounds like it, and that copy can come out metallic.

Turn on **Reference sound: put its own file on the video** and the saved video gets your file as its sound, untouched. H3 still hears the sound while it makes the clip.

- Switch on the **Reference sound** box first (Ctrl+B) and write `<Audio 1>` in the prompt. It works in R2V, Multiframe and ControlNet.
- Use a sound that is as long as the clip. A longer one is cut off at the end of the clip.
- Loop ignores this switch.

### How it opens
**Speed: pi-H3 4 steps · Upscale: Steppe 2x · Megapixels 0.9 (1280x736) · Loop off.** Write your prompt and press **Run**.

On my RTX 3060 (12 GB) the version before this one took 144 s on the first run and 118 s on the second at this size, for 5 s with Better sound on. **Megapixels 2.0 (1080p)** took 566 s.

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

**The rest:** Frame interpolation 2x (RIFE, 48 fps, beta), Sparse attention (Spark), the model files, and **Your LoRA 1 / 2** (strength 0 = off).

**Another H3 model:** every H3 file that is a `.safetensors` loads the same way. Put it in `ComfyUI/models/diffusion_models/`, press **R**, and pick it at **FL2VA model** or **Ref2VA model** on the node. The README has a list.

**Tips**
- ComfyUI can warn about missing models when you open this. If you have the files for your settings, close the warning and press **Run**.
- **"not found", but you do have the file?** It has to be directly in the folder, not in a folder inside it, with the same name as in the Downloads note. Then press **R**.
- **MiniMax turbo** prints red lines with "ERROR lora ... adaln_proj" in the black ComfyUI window. The clip still gets made. ComfyUI skips a part of that LoRA, because it was made for the big H3 file and not for the smaller one used here.
- Out of memory: close the browser and other apps, then Megapixels 0.9 or 0.4. Keep 32 GB of RAM.
- Every time I measured is in the README. Double-click the node to see every step.