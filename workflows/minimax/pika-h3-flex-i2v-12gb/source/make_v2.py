"""Builds Pika H3 Flex I2V v2.0.0 from v1.0.0: one node with every setting, plus
  * Use the start frame (off = text to video): the size then comes from Aspect ratio + Megapixels (ResolutionSelector, x32)
  * the RelayVSR 2x group becomes its own small node (bypassed), with its save inside
Inside, the v1.0.0 nodes, links and values stay the same.
  python make_v2.py      (run in this folder; reads source/..._v1.0.0.json, writes ../..._v2.0.0.json)
"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from onenode import wrap

VER = "2.0.0"
SRC = os.path.join(HERE, "The_frizzy1_pika-h3-flex-i2v-12gb_v1.0.0.json")
DST = os.path.join(UP, f"The_frizzy1_pika-h3-flex-i2v-12gb_v{VER}.json")

w = json.load(open(SRC, encoding="utf-8-sig"))
N = {n["id"]: n for n in w["nodes"]}
links = w["links"]
lid = [max(l[0] for l in links)]


def link(o, os_, t, ts, typ):
    lid[0] += 1
    links.append([lid[0], o, os_, t, ts, typ])
    N[o]["outputs"][os_].setdefault("links", []).append(lid[0])
    N[t]["inputs"][ts]["link"] = lid[0]
    return lid[0]


def unlink(t, ts):
    k = N[t]["inputs"][ts]["link"]
    for l in list(links):
        if l[0] == k:
            links.remove(l)
            N[l[1]]["outputs"][l[2]]["links"].remove(k)
    N[t]["inputs"][ts]["link"] = None


def node(nid, typ, title, pos, size, inputs, outputs, wv=None, mode=0):
    n = {"id": nid, "type": typ, "pos": pos, "size": size, "flags": {}, "order": 0, "mode": mode, "title": title,
         "inputs": inputs, "outputs": outputs, "properties": {"Node name for S&R": typ}}
    if wv is not None:
        n["widgets_values"] = wv
    w["nodes"].append(n); N[nid] = n
    return n


def wi(name, typ, link=None):
    return {"localized_name": name, "name": name, "type": typ, "widget": {"name": name}, "link": link}


def ii(name, typ, shape=None):
    d = {"localized_name": name, "name": name, "type": typ, "link": None}
    if shape: d["shape"] = shape
    return d


def oo(name, typ):
    return {"localized_name": name, "name": name, "type": typ, "links": []}


# --- new: text to video (no start frame) -------------------------------------------------------
node(45, "PrimitiveBoolean", "Use the start frame (off = text to video)", [-60, 350], [400, 80],
     [wi("value", "BOOLEAN")], [oo("BOOLEAN", "BOOLEAN")], [True])
node(46, "ResolutionSelector", "Text to video: aspect ratio + megapixels → size (x32)", [1080, 1100], [400, 130],
     [wi("aspect_ratio", "COMBO"), wi("megapixels", "FLOAT"), wi("multiple", "INT")],
     [oo("width", "INT"), oo("height", "INT")], ["16:9 (Widescreen)", 0.4, 32])
node(47, "ComfySwitchNode", "Start frame on/off", [1080, 1270], [300, 100],
     [ii("on_false", "*", 7), ii("on_true", "*", 7), wi("switch", "BOOLEAN")], [oo("output", "*")], [True])
node(48, "ComfySwitchNode", "Width: start frame or aspect ratio", [1080, 1410], [300, 100],
     [ii("on_false", "*", 7), ii("on_true", "*", 7), wi("switch", "BOOLEAN")], [oo("output", "*")], [True])
node(49, "ComfySwitchNode", "Height: start frame or aspect ratio", [1080, 1550], [300, 100],
     [ii("on_false", "*", 7), ii("on_true", "*", 7), wi("switch", "BOOLEAN")], [oo("output", "*")], [True])
link(6, 0, 46, 1, "FLOAT")                      # megapixels feeds both size paths
link(16, 0, 47, 1, "IMAGE"); link(45, 0, 47, 2, "BOOLEAN")
link(17, 0, 48, 1, "INT"); link(46, 0, 48, 0, "INT"); link(45, 0, 48, 2, "BOOLEAN")
link(17, 1, 49, 1, "INT"); link(46, 1, 49, 0, "INT"); link(45, 0, 49, 2, "BOOLEAN")
unlink(21, 2); link(47, 0, 21, 2, "*")
unlink(21, 5); link(48, 0, 21, 5, "*")
unlink(21, 6); link(49, 0, 21, 6, "*")
# the frames group grows to hold the new nodes
for g in w["groups"]:
    if g["title"].startswith("3 ·"):
        g["bounding"][3] = 1700
    if g["title"].startswith("1 ·"):
        g["title"] = "1 · Settings (shown on the node outside)"

# labels on the node (the v1.0.0 titles, a few made clearer)
LBL = {
    4: "Prompt (what happens + sound, English)",
    2: "Use an end frame (off = start frame only)",
    5: "Seconds (24 fps; 5 s = 124 frames, rounded up to 17k + 5)",
    6: "Megapixels (0.4 = 480p, the 12 GB default)",
    7: "Turbo (4 steps instead of 6, faster)",
    8: "Seed (new number = new video)",
}
for k, v in LBL.items():
    N[k]["title"] = v

main_ids = [2, 4, 5, 6, 7, 8] + list(range(9, 34)) + [45, 46, 47, 48, 49]
main_ids = [i for i in main_ids if i in N]
up_ids = [35, 36, 37, 38, 39, 40, 41, 42]
N[42]["widgets_values"] = ["**Inside the grey 2x node.** It doubles width and height and keeps the sound (RelayVSR x2 int8 + its Flash decoder, 1 step, CFG 1, euler / simple, as in the built-in `utility_relayvsr_video_x2_upscale` template). Only every 15th frame goes through the model; the decoder restores the rest. Needs comfy-kitchen 0.2.41 or newer."]
for i in up_ids:
    N[i]["mode"] = 0                            # inside: on; the outer node is what gets bypassed

hosts = [
    dict(key="main", title="Pika H3 Flex (picture or text to video)", ids=main_ids,
         settings=[(4, 0, "value", "prompt", LBL[4]),
                   (45, 0, "value", "use_start", "Use the start frame (off = text to video)"),
                   (2, 0, "value", "use_end", LBL[2]),
                   (5, 0, "value", "seconds", LBL[5]),
                   (46, 0, "aspect_ratio", "aspect", "Aspect ratio (text to video only; a start frame keeps its shape)"),
                   (6, 0, "value", "megapixels", LBL[6]),
                   (7, 0, "value", "turbo", LBL[7]),
                   (8, 0, "value", "seed", LBL[8]),
                   (9, 0, "unet_name", "model", "H3 FL2VA model"),
                   (10, 0, "clip_name", "text_encoder", "Text encoder"),
                   (11, 0, "vae_name", "video_vae", "Video VAE"),
                   (12, 0, "vae_name", "audio_vae", "Audio VAE"),
                   (13, 0, "lora_name", "pika_lora", "Pika Flex LoRA"),
                   (14, 0, "lora_name", "turbo_lora", "Pika Flex Turbo LoRA (checked even with Turbo off)")],
         names={(1, 0): ("start_frame", "Start frame"), (3, 0): ("end_frame", "End frame"),
                (33, 0): ("video", "Video with sound"), (31, 0): ("frames", "Frames"), (32, 0): ("audio", "Sound")}),
    dict(key="up", title="2x upscale with RelayVSR (bypassed: select + Ctrl+B to use)", ids=up_ids, mode=4,
         color=("#333", "#444"),
         settings=[(35, 0, "unet_name", "vsr_model", "RelayVSR 2x model"),
                   (36, 0, "vae_name", "vsr_vae", "RelayVSR 2x decoder")],
         names={(31, 0): ("frames", "Frames"), (32, 0): ("audio", "Sound")}),
]
# the two notes outside, rewritten for v2
HOWTO = f"""## How to use · v{VER}

**What it does:** turns a picture (or only a prompt) into a video with sound using Pika H3 Flex (MiniMax H3 + Pika's Flex LoRA), on the 12 GB files. Optional end frame, optional Turbo (4 steps) and an optional 2x upscale with RelayVSR. Core ComfyUI nodes only.

**One node.** Every setting is on the big **Pika H3 Flex** node. The pictures go in on the left, the video comes out on the right. Double-click the node's title bar to see the inside (the v1.0.0 groups).

1. **Start frame** (left): the picture the video begins on. Set to `example.png` (ships with ComfyUI); the default prompt is written for it, so the first Run works.
2. **End frame** (left): only used when **Use an end frame** is on. It must point to a file that exists either way.
3. On the node:
   - **Prompt**: what happens, how the camera moves, and the sound (effects, music, speech in quotes). There is no negative prompt.
   - **Use the start frame**: on = picture to video. Off = text to video; the size then comes from **Aspect ratio** + **Megapixels**.
   - **Use an end frame**: off by default. Two unrelated pictures give a hard cut instead of a move.
   - **Seconds** (5): H3 runs at 24 fps and wants 17k + 5 frames, so the node rounds up: 5 s = 124 frames, 10 s = 243, 15 s = 362.
   - **Aspect ratio** (16:9): text to video only. With a start frame its shape is kept.
   - **Megapixels** (0.4): the video size, on a 32 px grid. 0.4 gives 864x480 at 16:9, 800x544 from a 3:2 photo, 640x640 square.
   - **Turbo**: off = the official Pika 6-step schedule; on = the community Turbo LoRA at 4 steps.
   - **Seed**: fixed. Type a new number for another take.
   - **Model files**: the files from the Downloads note.
4. Press **Run**. **Result** saves the video with sound to `output/Pika-H3-Flex/`.
5. **2x upscale** (optional): the grey node is bypassed. Download the two RelayVSR files, select the node and press **Ctrl+B**. It saves a second video at 2x width and height.
"""
for n in w["nodes"]:
    if n["type"] == "MarkdownNote" and n["title"].startswith("How to use"):
        n["title"] = f"How to use · v{VER}"; n["widgets_values"] = [HOWTO]
# the 2x save and its note now live inside the grey node
layout = {1: [-700, 0, 520, 560], 3: [-700, 620, 520, 560], "main": [0, 0, 620, 900], 34: [700, 0, 700, 640],
          "up": [700, 720, 520, 200], 43: [-1500, 0, 700, 900], 44: [-1500, 960, 700, 900]}
out, hid = wrap(w, hosts, layout,
                {"inputs": [(1, "image"), (3, "image")] + [("main", s[3]) for s in hosts[0]["settings"][:8]],
                 "outputs": [34]}, "pika-h3-flex-v2")
json.dump(out, open(DST, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(DST), {k: v for k, v in hid.items()})
