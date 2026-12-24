## Inputs, modes and output

**The purple boxes on the right of this note are the inputs.** They start **bypassed** (see-through purple), so a T2V runs right away.

**To use one:** click it, press **Ctrl+B** (it turns solid), then load your picture or video into it. Ctrl+B again switches it back off.

**Only switch on what your mode uses.** ComfyUI checks every switched-on input before a run, also when the mode never reads it. If your mode needs an input that is still bypassed, the run stops at a "Needs ..." node that names it, instead of quietly making a T2V.

**The inputs, top to bottom**
1. **First frame**: the picture the video starts on (I2V, First + last frame). The video takes the picture's shape: it is centre-cropped, never stretched.
2. **Last frame**: the picture the video ends on (Last frame, First + last frame).
3. **Reference 1**: a person, object or place to put in the video (R2V, Multiframe, ControlNet). Write `<Picture 1>` in the prompt where it belongs.
4. **Reference 2**: a second one, `<Picture 2>` in the prompt. Optional.
5. **Video**: ControlNet reads the pose of the person in it; Extend continues it.
6. **Guide frame 1, 2, 3**: Multiframe only. Pictures the video passes through, at the times set by **Guide 1-3 at (s)** on the node (1.5, 3 and 5 s to start with).
7. **Reference sound**: a voice or sound for H3 to take after (R2V, Multiframe, ControlNet). Write `<Audio 1>` in the prompt, e.g. `<Picture 1> says "..." in the voice of <Audio 1>`. It is a reference, not a soundtrack: H3 makes new sound that sounds like it. Optional. Turn on **Reference sound: put its own file on the video** on the node if you want the file itself as the sound of the video.
8. **Reference video**: a short clip for H3 to look at, like a Reference picture that moves (R2V, Multiframe, ControlNet). Switch on **both** boxes: **Reference video** and **Reference video: frames + sound** under it. Write `<Video 1>` in the prompt, e.g. `<Subject 1> is the man whose look comes from <Picture 1> and whose running comes from <Video 1>`. Keep it short (a few seconds, 24 fps): every second costs memory. Optional.
9. **Ripple Clip**: Ripple only. Load a clip, pick the shot, **Download frame**, edit that frame in any image editor or model, put it back with the button beside it. It has its own size and length (0.25 MP, up to 107 frames to start with).

**The modes** (Mode dropdown on the node)

| Mode | You get | Switch on |
|---|---|---|
| T2V | a video from the prompt alone | nothing |
| I2V (first frame) | the video starts on your picture | First frame |
| Last frame | the video ends on your picture | Last frame |
| First + last frame | it goes from one picture to the other | First + Last frame |
| R2V (references) | your person, object or place in a new scene | Reference 1 (+ 2, + sound, + video) |
| Multiframe | references plus pictures it passes through at set times | Guide frames (+ references) |
| ControlNet (pose) | the moves of the person in your video, in your prompt's look | Video (+ references) |
| Extend (continue a clip) | your clip, continued | Video |
| Ripple (edit a clip) | your clip with the change from your edited frame in the whole shot | Ripple Clip |

**Extend:** the last 22 frames (~0.9 s) of your clip **and their sound** start the new clip, so the join doesn't jump. Set Aspect ratio to your clip's shape, and trim the first ~0.9 s when you join the clips. For a long video, load the result back in and extend again. **Extend: keep the clip's sound** off = H3 doesn't hear your clip and makes new sound, which often starts quiet.

**Ripple:** the Prompt, Speed, Length, Megapixels and Aspect ratio on the node are not used: Ripple runs its own 6 steps and takes size and length from the Ripple Clip. The clip keeps its own sound. Upscale RelayVSR 2x or Steppe 2x doubles the Ripple Clip's size.

**The output**
- **Result** (right of the node) plays the video and saves it as `ComfyUI/output/video/H3_Ultimate_Max_00001_.mp4` (the number counts up).
- **Size:** your **Megapixels** (sides on a 32 px grid) in the **Aspect ratio** shape, or in the First frame's shape. Every Upscale choice gives that size; with Steppe 2x or RelayVSR 2x, H3 works at half of it.
- **24 fps with sound** (48 fps with Frame interpolation). Length: **Length (s)** rounded up to H3's frame steps (5 s = 124 frames).