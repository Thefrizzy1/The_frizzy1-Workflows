"""Builds MiniMax H3 Ultimate Max v1.1.0 from v1.0.0: Steppe 2x as two Upscale choices, H3 Ripple as a 9th Mode.
usage: python make_v1_1.py      (writes ../The_frizzy1_minimax-h3-ultimate-max-12gb_v1.1.0.json; notes come from notes_v1_1/*.md)"""
import json, os, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
w = json.load(open(os.path.join(HERE, "The_frizzy1_minimax-h3-ultimate-max-12gb_v1.0.0.json"), encoding="utf-8"))
S = next(s for s in w["definitions"]["subgraphs"] if s["id"].startswith("b034b5b7"))
host = next(n for n in w["nodes"] if n["id"] == 94)
N = {n["id"]: n for n in S["nodes"]}
nid = [183]; lid = [max([l["id"] for l in S["links"]] + [w["last_link_id"], 556])]
L = {l["id"]: l for l in S["links"]}

# ---- helpers -------------------------------------------------------------------------------------------------
def out(node, slot): return N[node]["outputs"][slot]

def link(src, sslot, dst, inp):
    """Connect; replaces whatever was on that input. src -10 = the subgraph's inputs (sslot = input name)."""
    d = N[dst]; i = next(k for k, x in enumerate(d["inputs"]) if x["name"] == inp); x = d["inputs"][i]
    if x.get("link") is not None: cut(x["link"])
    lid[0] += 1
    if src == -10:
        sslot = next(k for k, y in enumerate(S["inputs"]) if y["name"] == sslot); o = S["inputs"][sslot]; o["linkIds"].append(lid[0])
    else:
        o = out(src, sslot); o["links"] = (o.get("links") or []) + [lid[0]]
    x["link"] = lid[0]
    l = {"id": lid[0], "origin_id": src, "origin_slot": sslot, "target_id": dst, "target_slot": i, "type": o["type"]}
    S["links"].append(l); L[lid[0]] = l

def cut(i):
    l = L.pop(i); S["links"].remove(l)
    o = S["inputs"][l["origin_slot"]]["linkIds"] if l["origin_id"] == -10 else out(l["origin_id"], l["origin_slot"])["links"]
    o.remove(i); N[l["target_id"]]["inputs"][l["target_slot"]]["link"] = None

def node(type_, title, pos, size, inputs, outputs, wv=None, props=None):
    """inputs: (name, type, is_widget, optional)"""
    nid[0] += 1
    n = {"id": nid[0], "type": type_, "pos": list(pos), "size": list(size), "flags": {}, "order": 0, "mode": 0, "inputs": [],
         "outputs": [{"localized_name": a, "name": a, "type": t, "links": []} for a, t in outputs],
         "title": title, "properties": {"Node name for S&R": type_, **(props or {"cnr_id": "comfy-core", "ver": "0.47.0"})}}
    for name, t, wid, opt in inputs:
        x = {"localized_name": name, "name": name, "type": t, "link": None}
        if opt: x["shape"] = 7
        if wid: x["widget"] = {"name": name}
        n["inputs"].append(x)
    if wv is not None: n["widgets_values"] = wv
    S["nodes"].append(n); N[n["id"]] = n
    return n["id"]

def switch(title, pos, f, t, s):
    i = node("ComfySwitchNode", title, pos, (300, 78), [("on_false", "*", 0, 1), ("on_true", "*", 0, 1), ("switch", "BOOLEAN", 1, 0)], [("output", "*")], [False])
    if f: link(*f, i, "on_false")
    if t: link(*t, i, "on_true")
    link(*s, i, "switch"); return i

def math(title, pos, expr, a, b=None, c=None):
    i = node("ComfyMathExpression", title, pos, (400, 140), [("values.a", "FLOAT,INT,BOOLEAN", 0, 0), ("values.b", "FLOAT,INT,BOOLEAN", 0, 1),
             ("values.c", "FLOAT,INT,BOOLEAN", 0, 1), ("values.d", "FLOAT,INT,BOOLEAN", 0, 1), ("expression", "STRING", 1, 0)],
             [("FLOAT", "FLOAT"), ("INT", "INT"), ("BOOL", "BOOLEAN")], [expr])
    link(*a, i, "values.a")
    if b: link(*b, i, "values.b")
    if c: link(*c, i, "values.c")
    return i

def users(src, slot):   # where an output goes now
    return [(L[i]["target_id"], N[L[i]["target_id"]]["inputs"][L[i]["target_slot"]]["name"]) for i in list(out(src, slot)["links"])]

def set_expr(i, e, title=None):
    N[i]["widgets_values"] = [e]
    if "widgets_values_named" in N[i]: N[i]["widgets_values_named"] = {"expression": e}
    if title: N[i]["title"] = title

def add_inputs(at, items):
    """New subgraph inputs at index `at` (and on the host node). items: (name, type, label, widget value or None)"""
    for l in S["links"]:
        if l["origin_id"] == -10 and l["origin_slot"] >= at: l["origin_slot"] += len(items)
    wbefore = sum(1 for x in host["inputs"][:at] if "widget" in x)
    for k, (name, t, label, val) in enumerate(items):
        S["inputs"].insert(at + k, {"id": str(uuid.uuid5(uuid.NAMESPACE_URL, "max11-" + name)), "name": name, "type": t, "linkIds": [], "label": label,
                                    "localized_name": name, "pos": [0, 0]})
        x = {"label": label, "name": name, "type": t, "link": None}
        if val is not None:
            x["widget"] = {"name": name}; host["widgets_values"].insert(wbefore, val); wbefore += 1
        else: x["localized_name"] = name
        host["inputs"].insert(at + k, x)

STEPPE = "steppe_h3_video_259M_4step.safetensors"; RLORA = "minimax_H3_Ripple-v1.safetensors"
M_STEPPE = {"name": STEPPE, "url": "https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/" + STEPPE, "directory": "latent_upscale_models"}
M_RIPPLE = {"name": RLORA, "url": "https://huggingface.co/WepeNerd/H3_Ripple/resolve/main/" + RLORA, "directory": "loras"}
P_ST = {"cnr_id": "steppe", "ver": "1.4.1"}; P_WN = {"aux_id": "WepeNerd/ComfyUI-WepeNerd"}

# ---- the node's inputs and dropdowns --------------------------------------------------------------------------
at = next(i for i, x in enumerate(S["inputs"]) if x["name"] == "vsr_vae") + 1
add_inputs(at, [("steppe_file", "COMBO", "Steppe 2x model (Upscale)", STEPPE), ("ripple_lora", "COMBO", "Ripple LoRA (Ripple mode)", RLORA)])
at = next(i for i, x in enumerate(S["inputs"]) if x["name"] == "ref_audio") + 1
add_inputs(at, [("ripple", "WN_RIPPLE", "Ripple Clip", None), ("ripple_frame", "IMAGE", "Ripple Clip: frames to edit", None), ("ripple_audio", "AUDIO", "Ripple Clip: sound", None)])

def combo(i, opts):
    N[i]["widgets_values"] = [N[i]["widgets_values"][0], 0, *opts, ""]
    N[i]["widgets_values_named"] = {"choice": N[i]["widgets_values"][0], "index": 0, **{f"option{k+1}": o for k, o in enumerate(opts + [""])}}
MODES = N[1]["widgets_values"][2:-1] + ["Ripple (edit a clip)"]
RELAY, FULL = N[104]["widgets_values"][3], N[104]["widgets_values"][4]
combo(1, MODES)
combo(104, ["Off", RELAY, "Steppe 2x (more detail: H3 at half size, then 2x to your size)", "Steppe 2x on top (H3 at your size, then twice as big, slow)", FULL])
N[104]["size"][1] += 60
set_expr(83, "a == 6 or a == 7")            # only ControlNet and Extend read the Video box

# ---- shared switches -------------------------------------------------------------------------------------------
Y = 6480
MODE, UPS = (1, 1), (104, 1)
ripple_on = math("Mode: Ripple?", (30, Y), "a == 8", MODE); R = (ripple_on, 2)
half = math("Upscale: H3 at half size first? (RelayVSR 2x, Steppe 2x)", (30, Y + 180), "a == 1 or a == 2", UPS)
st_any = math("Upscale: Steppe?", (30, Y + 360), "a == 2 or a == 3", UPS)
st_top = math("Upscale: Steppe 2x on top?", (30, Y + 540), "a == 3", UPS)
full = math("Full HD chosen? (not in Ripple mode)", (1150, 2532), "a == 4 and b != 8", UPS, MODE)
for l in list(out(112, 0)["links"]):        # Full HD switch: the text compare becomes the math node above
    t = (L[l]["target_id"], N[L[l]["target_id"]]["inputs"][L[l]["target_slot"]]["name"]); link(full, 2, *t)
cut(N[112]["inputs"][0]["link"]); S["nodes"].remove(N.pop(112))
for i, d in ((122, "Width"), (123, "Height")):
    link(half, 2, i, "values.b"); N[i]["title"] = f"{d} H3 makes (RelayVSR 2x, Steppe 2x: half, rounded up to x32)"

# ---- Steppe 2x -------------------------------------------------------------------------------------------------
X = 520
sep = node("LTXVSeparateAVLatent", "H3's latent -> video part", (X, Y), (260, 66), [("av_latent", "LATENT", 0, 0)], [("video_latent", "LATENT"), ("audio_latent", "LATENT")])
link(78, 0, sep, "av_latent")
ld = node("SteppeLoadUpscaler", "Steppe 2x model", (X, Y + 110), (400, 130), [("model_name", "COMBO", 1, 0), ("dtype", "COMBO", 1, 0), ("compile", "BOOLEAN", 1, 0), ("h3_tiling", "COMBO", 1, 1)],
          [("upscaler", "STEPPE_UPSCALER")], [STEPPE, "auto", False, "auto"], {**P_ST, "models": [M_STEPPE]})
link(-10, "steppe_file", ld, "model_name")
up = node("SteppeUpscaleLatent", "Steppe: 2x in latent space (before the decode)", (X + 440, Y), (330, 246), [("upscaler", "STEPPE_UPSCALER", 0, 0), ("latent", "LATENT", 0, 0), ("spatial", "BOOLEAN", 1, 0),
          ("temporal", "BOOLEAN", 1, 0), ("hff", "FLOAT", 1, 0), ("guidance", "FLOAT", 1, 0), ("steps", "INT", 1, 0), ("seed", "INT", 1, 0)], [("LATENT", "LATENT")],
          [True, False, -1.0, 1.0, 0, 0, "fixed"], P_ST)
link(ld, 0, up, "upscaler"); link(sep, 0, up, "latent")
dec = node("VAEDecode", "Decode at 2x (H3 video VAE)", (X + 810, Y), (260, 66), [("samples", "LATENT", 0, 0), ("vae", "VAE", 0, 0)], [("IMAGE", "IMAGE")])
link(up, 0, dec, "samples"); link(25, 0, dec, "vae")
fit = node("ImageScale", "2x frames -> your Megapixels size (centre crop, at most 32 px)", (X + 810, Y + 110), (340, 150), [("image", "IMAGE", 0, 0), ("upscale_method", "COMBO", 1, 0), ("width", "INT", 1, 0),
           ("height", "INT", 1, 0), ("crop", "COMBO", 1, 0)], [("IMAGE", "IMAGE")], ["lanczos", 1280, 736, "center"])
link(dec, 0, fit, "image"); link(120, 0, fit, "width"); link(121, 0, fit, "height")
s1 = switch("Steppe: on top (full 2x size), or your size", (X + 1190, Y), (fit, 0), (dec, 0), (st_top, 2))
s2 = switch("Frames: H3's / RelayVSR 2x, or Steppe", (X + 1190, Y + 130), (131, 0), (s1, 0), (st_any, 2))

# ---- Ripple mode -----------------------------------------------------------------------------------------------
Y2 = Y + 840
rc = switch("Ripple Clip (only read in Ripple mode)", (30, Y2), None, (-10, "ripple"), R)
rf = switch("Ripple Clip's frame, for its size (only in Ripple mode)", (30, Y2 + 130), None, (-10, "ripple_frame"), R)
ra = switch("Sound: H3's, or the clip's own sound in Ripple mode", (30, Y2 + 260), (80, 0), (-10, "ripple_audio"), R)
PROMPT = ("Edit propagation: each edited frame shows exactly how that moment of the video should look after the edit. Apply the same changes to every frame of the clip, before, between and after the "
          "edited frames, so the edit stays consistent through the whole video. Keep the guide video's motion, timing, camera movement, composition and all unedited content unchanged.")
ap = node("WN_RippleApply", "Needs the Ripple Clip - un-bypass it (Ripple)", (X, Y2), (440, 300), [("clip", "CLIP", 0, 0), ("vae", "VAE", 0, 0), ("ripple", "WN_RIPPLE", 0, 0), ("prompt", "STRING", 1, 0),
          ("edited_images", "IMAGE", 0, 1)], [("positive", "CONDITIONING"), ("latent", "LATENT")], [PROMPT], P_WN)
link(24, 0, ap, "clip"); link(25, 0, ap, "vae"); link(rc, 0, ap, "ripple")
lo = node("LoraLoaderModelOnly", "Ripple LoRA (on FL2VA + Pika Flex)", (X, Y2 + 350), (420, 110), [("model", "MODEL", 0, 0), ("lora_name", "COMBO", 1, 0), ("strength_model", "FLOAT", 1, 0)], [("MODEL", "MODEL")],
          [RLORA, 1.0], {"cnr_id": "comfy-core", "ver": "0.47.0", "models": [M_RIPPLE]})
link(157, 0, lo, "model"); link(-10, "ripple_lora", lo, "lora_name")
def insert(title, pos, src, true, only=None):
    """Put a 'Ripple?' switch between an output and everything it feeds."""
    to = only or users(*src); s = switch(title, pos, src, true, R)
    for t in to: link(s, 0, *t)
    return s
insert("Model: the Mode's, or Ripple", (X + 500, Y2 + 350), (23, 0), (lo, 0))
insert("Conditioning: the Mode's, or Ripple", (X + 500, Y2), (67, 0), (ap, 0))
insert("Latent: the Mode's, or Ripple", (X + 500, Y2 + 120), (68, 0), (ap, 1))
sg = node("BasicScheduler", "Ripple: 6 steps, simple", (X + 850, Y2), (300, 110), [("model", "MODEL", 0, 0), ("scheduler", "COMBO", 1, 0), ("steps", "INT", 1, 0), ("denoise", "FLOAT", 1, 0)], [("SIGMAS", "SIGMAS")], ["simple", 6, 1.0])
link(37, 0, sg, "model")
insert("Schedule: Speed's, or Ripple", (X + 850, Y2 + 150), (175, 0), (sg, 0))
insert("Sampler: Speed's, or lcm for Ripple", (X + 850, Y2 + 270), (181, 0), (176, 0))
dwd = math("Decode: DWD? (pi-H3, not in Ripple mode)", (1470, 6100), "(a == 0 or a == 1) and b != 8", (140, 1), MODE)
link(dwd, 2, 183, "switch")
v2 = switch("Ripple 2x: RelayVSR's or Steppe's frames", (X + 1190, Y2), (129, 0), (dec, 0), (st_any, 2))
ups2 = math("Ripple: 2x chosen?", (X + 1190, Y2 + 120), "a >= 1 and a <= 3", UPS)
raw = switch("Ripple: H3's frames, or 2x", (X + 1190, Y2 + 300), (183, 0), (v2, 0), (ups2, 2))
g1 = node("GetImageSize", "Frames, with H3's x32 padding", (X + 1630, Y2), (260, 66), [("image", "IMAGE", 0, 0)], [("width", "INT"), ("height", "INT"), ("batch_size", "INT")]); link(raw, 0, g1, "image")
g2 = node("GetImageSize", "Needs the Ripple Clip - un-bypass it (its size)", (X + 1630, Y2 + 110), (260, 66), [("image", "IMAGE", 0, 0)], [("width", "INT"), ("height", "INT"), ("batch_size", "INT")]); link(rf, 0, g2, "image")
px = math("Padding left + right", (X + 1930, Y2), "a - b * (2 if c else 1)", (g1, 0), (g2, 0), (ups2, 2))
py = math("Padding top + bottom", (X + 1930, Y2 + 180), "a - b * (2 if c else 1)", (g1, 1), (g2, 1), (ups2, 2))
zc = node("WN_ZoomCrop", "Cut the padding off", (X + 2370, Y2), (300, 300), [("image", "IMAGE", 0, 0), ("crop_width", "INT", 1, 0), ("crop_height", "INT", 1, 0), ("position", "COMBO", 1, 0)], [("image", "IMAGE")], [0, 0, "center"], P_WN)
link(raw, 0, zc, "image"); link(px, 1, zc, "crop_width"); link(py, 1, zc, "crop_height")
fin = switch("Frames that get saved: the Mode's, or Ripple's", (X + 2710, Y2), (s2, 0), (zc, 0), R)
link(fin, 0, 81, "images"); link(ra, 0, 81, "audio")
S["groups"] += [{"id": 21, "title": "Upscale: Steppe 2x (needs ComfyUI-Steppe), only loads and runs when chosen", "bounding": [0, Y - 60, 2050, 740], "color": "#3f789e", "font_size": 24, "flags": {}},
                {"id": 22, "title": "Mode: Ripple (needs ComfyUI-WepeNerd): your edited frame -> the whole clip, 6 steps with Pika Flex + the Ripple LoRA", "bounding": [0, Y2 - 60, 3560, 560], "color": "#8A8", "font_size": 24, "flags": {}}]
S["state"].update(lastGroupId=22, lastNodeId=nid[0], lastLinkId=lid[0])

for i in (81, 138):                          # 0.47.4 added chroma_subsampling before codec: one value per box again
    N[i]["widgets_values"] = [N[i]["widgets_values"][0], "auto", "sRGB", "auto", "none"]; N[i].pop("widgets_values_named", None)
    k = next(k for k, x in enumerate(N[i]["inputs"]) if x["name"] == "codec")
    N[i]["inputs"].insert(k, {"localized_name": "chroma_subsampling", "name": "chroma_subsampling", "shape": 7, "type": "COMBO", "widget": {"name": "chroma_subsampling"}, "link": None})

# ---- outside ---------------------------------------------------------------------------------------------------
host["properties"]["models"] += [M_STEPPE, M_RIPPLE]
host["size"] = [567, 1120]; host.pop("widgets_values_named", None)
STEPPE2X = N[104]["widgets_values"][4]                 # the way it opens: pi-H3 4 steps + Steppe 2x
wn = [x["name"] for x in host["inputs"] if "widget" in x]
host["widgets_values"][wn.index("full_hd")] = STEPPE2X
N[104]["widgets_values"][:2] = [STEPPE2X, 2]; N[104]["widgets_values_named"].update(choice=STEPPE2X, index=2)
host["widgets_values"][[x["name"] for x in host["inputs"] if "widget" in x].index("seed")] = 42
CLIP = 300                                  # above every id inside the node, so ComfyUI keeps all ids
CX = -1000
def outer(src, sslot, name, t):
    i = next(k for k, x in enumerate(host["inputs"]) if x["name"] == name); lid[0] += 1
    host["inputs"][i]["link"] = lid[0]; w["links"].append([lid[0], src, sslot, 94, i, t]); return lid[0]
markers = json.dumps([{"id": 1, "frame": 0, "edited": "", "edited_at": None}], separators=(",", ":"))
vals = {"duration": 107 / 24, "megapixels": 0.25, "window_start": 0, "markers": markers, "crop": "", "allow_upscale": False, "resize_method": "lanczos", "output_width": 0, "output_height": 0}
w["nodes"].append({"id": CLIP, "type": "WN_RippleClip", "pos": [CX, 0], "size": [640, 1180], "flags": {}, "order": 0, "mode": 4, "inputs": [], "title": "Ripple Clip (edit a clip: your video + the edited frame)",
    "outputs": [{"name": "frames_to_edit", "type": "IMAGE", "links": [outer(CLIP, 0, "ripple_frame", "IMAGE")]}, {"name": "ripple", "type": "WN_RIPPLE", "links": [outer(CLIP, 1, "ripple", "WN_RIPPLE")]},
                {"name": "source_window", "type": "IMAGE", "links": []}, {"name": "audio", "type": "AUDIO", "links": [outer(CLIP, 3, "ripple_audio", "AUDIO")]}, {"name": "anchor_1", "type": "IMAGE", "links": []}],
    "properties": {"Node name for S&R": "WN_RippleClip", **P_WN, "wn_ripple": vals}, "widgets_values": ["", *vals.values()]})
# the input boxes in two columns, with room for a loaded picture (they used to overlap)
for i, x, y in ((13, -300, 0), (14, -300, 360), (15, -300, 720), (16, -300, 1080), (27, 0, 0), (54, 0, 360), (58, 0, 720), (62, 0, 1080), (97, -300, 1440)):
    n = next(n for n in w["nodes"] if n["id"] == i); n["pos"] = [x, y]
    if i != 97: n["size"] = [283, 314]
NOTES = os.path.join(HERE, "notes_v1_1")
for n in w["nodes"]:
    if n["type"] == "MarkdownNote":
        n["pos"][0] -= 1000
        f = os.path.join(NOTES, {95: "how_to_use.md", 96: "downloads.md", 98: "inputs.md"}[n["id"]])
        if os.path.exists(f): n["widgets_values"] = [open(f, encoding="utf-8").read().strip()]
        if n["id"] == 95: n["title"] = "How to use · v1.1.0"
w["last_node_id"] = CLIP
w["extra"]["linearData"]["inputs"] = [x for x in w["extra"]["linearData"]["inputs"]]

# ---- only the files a mode uses have to exist --------------------------------------------------------------------
# ComfyUI checks every file name in a dropdown before a run, also in the parts that never run. A name that comes in through a link is not
# checked, so these optional files come in as text -> Get Item From List (its output fits any input) -> loader.
FX, FY = 4400, 6480
S["groups"].append({"id": 23, "title": "File names of the optional models (a file in a subfolder? write subfolder\\\\name here)", "bounding": [FX - 30, FY - 60, 880, 17 * 130 + 90], "color": "#3f789e", "font_size": 24, "flags": {}})
by_name = {}; row = 0
def by_link(i, inp, host_input=None):
    """Loader i gets its file name through a link instead of a checked dropdown."""
    global row
    k = [x["name"] for x in N[i]["inputs"] if "widget" in x].index(inp); f = N[i]["widgets_values"][k]
    if f not in by_name:
        y = FY + row * 130; row += 1
        t = node("PrimitiveString", f.split(".safetensors")[0], (FX, y), (480, 60), [("value", "STRING", 1, 0)], [("STRING", "STRING")], [f])
        by_name[f] = node("GetItemFromList", "File name -> loader", (FX + 520, y), (300, 80), [("list", "*", 0, 0), ("index", "INT", 1, 0)], [("*", "*")], [0])
        link(t, 0, by_name[f], "list")
        if host_input:                      # it is a text box on the node now
            link(-10, host_input, t, "value")
            for x in [x for x in S["inputs"] + host["inputs"] if x["name"] == host_input]: x["type"] = "STRING"
            for l in S["links"]:
                if l["origin_id"] == -10 and S["inputs"][l["origin_slot"]]["name"] == host_input: l["type"] = "STRING"
    link(by_name[f], 0, i, inp); N[i]["properties"].pop("models", None)
for i in (19, 20, 157, 159, 162, 165): by_link(i, "lora_name")
for i in (150, 153): by_link(i, "adapter_name")
by_link(30, "ckpt_name"); by_link(31, "unet_name"); by_link(35, "name")
def feeds(i, inp):
    l = L[next(x for x in N[i]["inputs"] if x["name"] == inp)["link"]]; assert l["origin_id"] == -10; return S["inputs"][l["origin_slot"]]["name"]
for i, inp in ((18, "unet_name"), (106, "model_name"), (107, "lora_name"), (125, "unet_name"), (126, "vae_name"), (134, "model_name"), (200, "lora_name")): by_link(i, inp, feeds(i, inp))
keep = {N[i]["widgets_values"][0] for i in (17, 24, 25, 26, 143, 190)}   # the six files it needs the way it opens
for n in [host, *(n for n in S["nodes"])]:
    if n["properties"].get("models"): n["properties"]["models"] = [m for m in n["properties"]["models"] if m["name"] in keep]
PI4 = N[143]["widgets_values"][0]           # "Your LoRA" (strength 0) opens on a file everybody has
for i in (38, 39):
    N[i]["widgets_values"][0] = PI4
    host["widgets_values"][[x["name"] for x in host["inputs"] if "widget" in x].index(feeds(i, "lora_name"))] = PI4
for s_ in w["definitions"]["subgraphs"]:     # ComfyUI reads this second copy of the settings first, and it still had v1.0.0's LoRA names
    for n in s_["nodes"]:
        if n["type"] != "CustomCombo": n.pop("widgets_values_named", None)
S["state"].update(lastGroupId=23, lastNodeId=max(nid[0], S["state"]["lastNodeId"]), lastLinkId=lid[0])

w["last_link_id"] = lid[0]
# ---- check every link both ways, then save ----------------------------------------------------------------------
for l in S["links"]:
    if l["target_id"] != -20: assert N[l["target_id"]]["inputs"][l["target_slot"]]["link"] == l["id"], l
    if l["origin_id"] == -10: assert l["id"] in S["inputs"][l["origin_slot"]]["linkIds"], l
    else: assert l["id"] in out(l["origin_id"], l["origin_slot"])["links"], l
for n in S["nodes"]:
    for x in n["inputs"]: assert x.get("link") is None or x["link"] in L, (n["id"], x)
assert len(host["widgets_values"]) == sum("widget" in x for x in host["inputs"]) and len(host["inputs"]) == len(S["inputs"])
assert [x["name"] for x in host["inputs"]] == [x["name"] for x in S["inputs"]]
dst = os.path.join(os.path.dirname(HERE), "The_frizzy1_minimax-h3-ultimate-max-12gb_v1.1.0.json")
json.dump(w, open(dst, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("ok", len(S["nodes"]), "nodes,", len(S["links"]), "links ->", dst)
