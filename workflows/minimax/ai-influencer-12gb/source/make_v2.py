"""Builds AI Influencer v2.0.0 workflows 1-3 from v1.0.0: each becomes one node with every setting on it
(picture / clip loaders on the left, the save on the right). Inside, the v1.0.0 nodes, links and values stay.
Workflow 3 (Viggle Remake swap) also gets Seconds (0 = whole clip) instead of a frame count: the clip's frames,
rounded down to Remake's 17n + 5 grid, 90 to 345.
Workflow 4 is a copy of MiniMax H3 Ultimate (made by make_v2.py --copy4 after the Ultimate release).
  python make_v2.py [--copy4 ../../h3-ultimate-12gb/The_frizzy1_minimax-h3-ultimate-12gb_vX.json]
"""
import argparse, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from onenode import wrap

VER = "2.0.0"
ap = argparse.ArgumentParser()
ap.add_argument("--copy4")
a = ap.parse_args()


def load(name):
    return json.load(open(os.path.join(HERE, name), encoding="utf-8-sig"))


def save(out, name):
    json.dump(out, open(os.path.join(UP, name), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
    print("wrote", name)


def retitle_note(w, extra):
    for n in w["nodes"]:
        if n["type"] == "MarkdownNote" and n.get("title", "").startswith("How to use"):
            n["title"] = f"How to use · v{VER}"
            t = n["widgets_values"][0].replace("v1.0.0", f"v{VER}")
            n["widgets_values"] = [t.replace("\n## ", "\n" + extra + "\n## ", 1)]


ONE = "\n**One node.** Every setting is on the big node in the middle; double-click its title bar to see the inside.\n"

# --- 1 · character: prompt + size + seed -> picture
w = load("The_frizzy1_ai-influencer-1-character-12gb_v1.0.0.json")
retitle_note(w, ONE)
for g in w["groups"]:
    if g["title"].startswith("1 ·"): g["title"] = "1 · Settings (shown on the node outside)"
S1 = [(1, 0, "value", "prompt", "Prompt (describe her and the scene)"),
      (2, 0, "aspect_ratio", "aspect", "Aspect ratio"),
      (2, 1, "megapixels", "megapixels", "Megapixels (4 fast, 7.5 better face, 16 max; sides x32)"),
      (3, 0, "value", "seed", "Seed (change it for another take)"),
      (10, 0, "unet_name", "model", "H3 Image model"), (11, 0, "clip_name", "text_encoder", "H3 text encoder"),
      (12, 0, "vae_name", "vae", "H3 Image VAE")]
out, hid = wrap(w, [dict(key="main", title="AI Influencer 1 · Create the character", ids=[1, 2, 3, 10, 11, 12, 20, 21, 22, 23],
                         settings=S1, names={(23, 0): ("image", "Picture")})],
                {"main": [0, 0, 600, 640], 24: [680, 0, 620, 800], 25: [-800, 0, 700, 700], 26: [-800, 760, 700, 700]},
                {"inputs": [("main", s[3]) for s in S1[:4]], "outputs": [24]}, "aiinf-1-v2")
save(out, f"The_frizzy1_ai-influencer-1-character-12gb_v{VER}.json")

# --- 2 · scenes: Picture 1 (+ optional Picture 2) + prompt -> picture
w = load("The_frizzy1_ai-influencer-2-scenes-12gb_v1.0.0.json")
retitle_note(w, ONE)
for g in w["groups"]:
    if g["title"].startswith("1 ·"): g["title"] = "1 · Settings (shown on the node outside)"
out, hid = wrap(w, [dict(key="main", title="AI Influencer 2 · Same face, new scene", ids=[1, 2, 3, 10, 11, 12, 20, 21, 22, 23],
                         settings=S1, names={(4, 0): ("picture_1", "Picture 1: her face"),
                                             (5, 0): ("picture_2", "Picture 2 (optional; bypassed loader = not used)"),
                                             (23, 0): ("image", "Picture")})],
                {4: [-700, 0, 520, 560], 5: [-700, 620, 520, 560], "main": [0, 0, 600, 640], 24: [680, 0, 620, 800],
                 25: [-1500, 0, 700, 700], 26: [-1500, 760, 700, 700]},
                {"inputs": [(4, "image"), (5, "image")] + [("main", s[3]) for s in S1[:4]], "outputs": [24]}, "aiinf-2-v2")
save(out, f"The_frizzy1_ai-influencer-2-scenes-12gb_v{VER}.json")

# --- 3 · Viggle Remake swap: clip + keyframe -> clip
w = load("The_frizzy1_ai-influencer-3-viggle-remake-swap-12gb_v1.0.0.json")
N = {n["id"]: n for n in w["nodes"]}
nid = max(N) + 1
sec = {"id": nid, "type": "PrimitiveFloat", "pos": [900, 900], "size": [300, 60], "flags": {}, "order": 0, "mode": 0,
       "title": "Seconds (0 = whole clip)", "properties": {"Node name for S&R": "PrimitiveFloat"},
       "inputs": [{"localized_name": "value", "name": "value", "type": "FLOAT", "widget": {"name": "value"}, "link": None}],
       "outputs": [{"localized_name": "FLOAT", "name": "FLOAT", "type": "FLOAT", "links": []}], "widgets_values": [0.0]}
size = {"id": nid + 1, "type": "GetImageSize", "pos": [900, 1000], "size": [200, 80], "flags": {}, "order": 0, "mode": 0,
        "title": "Clip frames", "properties": {"Node name for S&R": "GetImageSize"},
        "inputs": [{"localized_name": "image", "name": "image", "type": "IMAGE", "link": None}],
        "outputs": [{"localized_name": n, "name": n, "type": "INT", "links": []} for n in ("width", "height", "batch_size")]}
MI = [{"localized_name": c, "name": "values." + c, "type": "FLOAT,INT,BOOLEAN", "link": None} for c in "abcd"]
math = {"id": nid + 2, "type": "ComfyMathExpression", "pos": [900, 1120], "size": [420, 140], "flags": {}, "order": 0, "mode": 0,
        "title": "Frames (24 fps, rounded down to 17n + 5, 90 to 345)", "properties": {"Node name for S&R": "ComfyMathExpression"},
        "inputs": MI + [{"localized_name": "expression", "name": "expression", "type": "STRING", "widget": {"name": "expression"}, "link": None}],
        "outputs": [{"localized_name": "FLOAT", "name": "FLOAT", "type": "FLOAT", "links": []},
                    {"localized_name": "INT", "name": "INT", "type": "INT", "links": []},
                    {"localized_name": "BOOL", "name": "BOOL", "type": "BOOLEAN", "links": []}],
        "widgets_values": ["max(90, (min(345, a if b <= 0 else min(a, round(b * 24))) - 5) // 17 * 17 + 5)"]}
w["nodes"] += [sec, size, math]
L = w["links"]; k = max(l[0] for l in L)


def link(o, os_, t, ts, typ):
    global k
    k += 1; L.append([k, o, os_, t, ts, typ])
    nn = {n["id"]: n for n in w["nodes"]}
    nn[o]["outputs"][os_].setdefault("links", []); nn[o]["outputs"][os_]["links"] = (nn[o]["outputs"][os_]["links"] or []) + [k]
    nn[t]["inputs"][ts]["link"] = k


link(8, 0, nid + 1, 0, "IMAGE")
link(nid + 1, 2, nid + 2, 0, "INT")
link(nid, 0, nid + 2, 1, "FLOAT")
fr = next(i for i, x in enumerate(N[11]["inputs"]) if x["name"] == "frames")
link(nid + 2, 1, 11, fr, "INT")
N[11]["widgets_values"][2] = 124
N[20]["widgets_values"][0] = "AI influencer/remake"
N[21]["title"] = f"How to use · v{VER}"
t = N[21]["widgets_values"][0].replace("v1.0.0", f"v{VER}")
t = t.replace("1. **Your clip**: 24 fps, 90 to 345 frames, and the count must be on the grid 17n+5 (90, 107, 124, 141, ...).",
              "1. **Your clip**: 24 fps, at least 90 frames (3.75 s). The node uses its frames rounded down to Remake's 17n+5 grid (90, 107, 124, ... 345).")
t = t.replace("3. On the **Viggle Remake** node:", ONE + "3. On the **Viggle Remake** node:")
t = t.replace("   - **frames**: the frame count of your clip.\n",
              "   - **Seconds**: 0 = the whole clip (up to 345 frames = 14.4 s). A number = only the start; 3.75 s = 90 frames, 5.2 s = 124.\n")
N[21]["widgets_values"] = [t]
S3 = [(11, 0, "prompt", "prompt", "Prompt (six sections; the seconds in it must match the clip)"),
      (11, 1, "pins", "pins", "Pins (keyframe's frame number, e.g. 12)"),
      (nid, 0, "value", "seconds", "Seconds (0 = whole clip; 24 fps, rounded down to 17n + 5, 90 to 345 frames)"),
      (11, 3, "short_edge", "short_edge", "Short edge (480 benchmark, 608 looked better, 736 max)"),
      (12, 0, "seed", "seed", "Seed"),
      (3, 0, "keyframe_until", "keyframe_until", "Keyframe until (sigma)"),
      (1, 0, "unet_name", "model", "Viggle Remake swap model"), (4, 0, "clip_name", "text_encoder", "Text encoder"),
      (5, 0, "vae_name", "video_vae", "Video VAE"), (6, 0, "vae_name", "audio_vae", "Audio VAE")]
inner3 = [1, 3, 4, 5, 6, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, nid, nid + 1, nid + 2]
out, hid = wrap(w, [dict(key="main", title="AI Influencer 3 · Viggle Remake swap", ids=inner3, settings=S3,
                         names={(7, 0): ("clip", "Your clip (24 fps)"), (9, 0): ("keyframe", "Keyframe (painted in workflow 2)"),
                                (19, 0): ("video", "Video with the clip's sound")})],
                {7: [-700, 0, 520, 600], 9: [-700, 660, 520, 560], "main": [0, 0, 640, 760], 20: [720, 0, 700, 640],
                 21: [-1500, 0, 700, 1000]},
                {"inputs": [(7, "file"), (9, "image")] + [("main", s[3]) for s in S3[:6]], "outputs": [20]}, "aiinf-3-v2")
save(out, f"The_frizzy1_ai-influencer-3-viggle-remake-swap-12gb_v{VER}.json")

if a.copy4:
    dst = f"The_frizzy1_ai-influencer-4-minimax-h3-ultimate-12gb_v{VER}.json"
    shutil.copyfile(a.copy4, os.path.join(UP, dst))
    print("copied", os.path.basename(a.copy4), "->", dst)
