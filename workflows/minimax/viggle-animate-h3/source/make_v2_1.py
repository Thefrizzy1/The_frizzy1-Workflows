"""Builds Viggle-Animate (H3) v2.1.0 from v2.0.1:
  * Length in seconds instead of frames: 24 fps, rounded up to H3's 17k + 5 grid (5 s = 124 frames)
  * Megapixels (0 = the driving clip's own size, the evaluated setting): the clip's shape kept, sides on a 32 px grid
  * App mode (linearData) with the two inputs and the settings
Everything else inside the node is unchanged.
  python make_v2_1.py      (run in this folder; reads source/..._v2.0.1.json, writes ../..._v2.1.0.json)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from sgedit import SG, wi, ii, oo

VER = "2.1.0"
w = json.load(open(os.path.join(HERE, "The_frizzy1_viggle-animate-h3_v2.0.1.json"), encoding="utf-8-sig"))
g = SG(w, 0)
COND, VID = 6, 2
FRAMES = "max(5, round(a * 24)) + (5 - (max(5, round(a * 24)) % 17)) % 17"

sec = g.add("PrimitiveFloat", "Seconds", [440, 900], [wi("value", "FLOAT")], [oo("FLOAT", "FLOAT")], [5.0], (270, 60))
fr = g.math("Seconds → frames (24 fps, rounded up to 17k + 5)", FRAMES, [440, 1000])
g.link(sec, 0, fr, "values.a", "FLOAT")
mp = g.add("PrimitiveFloat", "Megapixels (0 = clip's own size)", [440, 1180], [wi("value", "FLOAT")], [oo("FLOAT", "FLOAT")], [0.0], (270, 60))
size = g.add("GetImageSize", "Driving clip size", [440, 1280], [ii("image", "IMAGE")],
             [oo("width", "INT"), oo("height", "INT"), oo("batch_size", "INT")], None, (200, 80))
g.link(VID, "images", size, "image", "IMAGE")
mw = g.math("Width (0 = clip's own)", "0 if c <= 0 else max(256, round(sqrt(c * 1000000 * a / b) / 32) * 32)", [700, 1180])
mh = g.math("Height (0 = clip's own)", "0 if c <= 0 else max(256, round(sqrt(c * 1000000 * b / a) / 32) * 32)", [700, 1360])
for m in (mw, mh):
    g.link(size, "width", m, "values.a", "INT")
    g.link(size, "height", m, "values.b", "INT")
    g.link(mp, 0, m, "values.c", "FLOAT")
g.link(mw, "INT", COND, "width", "INT")
g.link(mh, "INT", COND, "height", "INT")
g.link(fr, "INT", COND, "length", "INT")

g.remove_widget("length")
g.add_widget("seconds", "Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)", "FLOAT", 5.0, sec, "value", after="steps")
g.add_widget("megapixels", "Megapixels (0 = the clip's own size; 0.4 = 480p)", "FLOAT", 0.0, mp, "value", after="seconds")
g.relabel("video", "Driving video (24 fps)")
g.relabel("ref_image", "Character")
g.check()

HOWTO = f"""## How to use · v{VER}

**What it does:** swaps the person in a video for your character from one still. Motion, camera, background and the driving clip's audio stay. Viggle-Animate (33B MiniMax H3 Ref2VA finetune) + DMD LoRA.

**Inputs**
1. **Driving video (24 fps)** = the motion.
2. **Character** = who replaces the person. Best match: repaint the driving video's first frame with your character.
3. Press **Run**. The result is saved with the driving audio.

**Settings (on the Viggle-Animate node)**
- **Steps**: Fast (3 steps, default) or Pack example (7 steps, the node pack's example schedule).
- **Seconds** (5): how much of the clip to animate. H3 runs at 24 fps and wants 17k + 5 frames, so the node rounds up: 3 s = 73 frames, 5 s = 124. A shorter clip uses its own length.
- **Megapixels** (0): 0 = the driving clip's own size (what Viggle evaluated). Any other number resizes to that many megapixels, the clip's shape kept, sides on a 32 px grid (0.4 = 864x480 at 16:9).
- **Seed**: change it for a different take.
- **Viggle model** and **DMD LoRA strength** (1).

**Tips**
- Needs the ComfyUI-Viggle-Animate-H3 node pack (text conditioning loader + conditioning node).
- Fewer seconds or megapixels = less time and memory.
- Double-click the node to see every step.
"""
for n in w["nodes"]:
    if n["type"] == "MarkdownNote" and n.get("title", "").startswith("How to use"):
        n["title"] = f"How to use · v{VER}"; n["widgets_values"] = [HOWTO]
H = g.host["id"]
w.setdefault("extra", {})["linearData"] = {"inputs": [[1, "video"], [3, "image"], [H, "steps"], [H, "seconds"],
                                                      [H, "megapixels"], [H, "seed"]], "outputs": [17]}
dst = os.path.join(UP, f"The_frizzy1_viggle-animate-h3_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), g.widget_names(), g.host["widgets_values"])
