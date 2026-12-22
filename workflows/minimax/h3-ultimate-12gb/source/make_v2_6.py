"""Builds MiniMax H3 Ultimate v2.6.0 from v2.5.0 (source/..._v2.5.0.json):
  * Upscale dropdown (was "Full HD"): Off / RelayVSR 2x / Full HD 1088p (gentle H3 refine).
    Megapixels is always the size you get. With RelayVSR 2x, H3 makes the clip at half the width and height
    (rounded UP to its 32 px grid), RelayVSR doubles it, and a centre crop of at most 32 px brings it back to exactly
    the Megapixels size. The RelayVSR nodes sit behind a lazy switch: they only load when RelayVSR is chosen.
  * The first frame keeps its own shape: the size comes from the picture at Megapixels (x32), the picture is
    centre-cropped (not stretched) to the size H3 makes. In v2.5.0 MiniMaxH3ImageToVideo stretched it to the
    aspect-ratio size ("disabled" crop in comfy_extras/nodes_minimax_h3.py).
  * Two file pickers on the node for RelayVSR (model + decoder), with download links.
  * New How to use + Downloads notes (every setting, the measured RTX 3060 times).
Core nodes only. Run in this folder:  python make_v2_6.py   (writes ../The_frizzy1_minimax-h3-ultimate-12gb_v2.6.0.json)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from sgedit import SG
from patch import set_note

VER = "2.6.0"
SRC = os.path.join(HERE, "The_frizzy1_minimax-h3-ultimate-12gb_v2.5.0.json")
w = json.load(open(SRC, encoding="utf-8"))
MEAS = json.load(open(os.path.join(HERE, "measured_v2_6.json"), encoding="utf-8")) if os.path.exists(
    os.path.join(HERE, "measured_v2_6.json")) else {}
M = lambda k, d="(not run yet)": MEAS.get(k, d)

OPT_OFF = "Off"
OPT_VSR = "RelayVSR 2x (H3 at half size, then 2x to your size)"
OPT_FHD = "Full HD 1088p (gentle H3 refine, slow)"
RV = "https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/"
VSR_FILE, VSR_VAE = "relayvsr_x2_lightx2v_int8_convrot.safetensors", "relayvsr_flash_vae_x2_fp32.safetensors"
VSR_MODELS = [{"name": VSR_FILE, "url": RV + "diffusion_models/" + VSR_FILE, "directory": "diffusion_models"},
              {"name": VSR_VAE, "url": RV + "vae/" + VSR_VAE, "directory": "vae"}]
CORE = {"cnr_id": "comfy-core", "ver": "0.47.0"}

g = SG(w, name="MiniMax H3 (Ultimate)")
s = g.s


def I(name, typ, widget=False, optional=False):
    d = {"localized_name": name, "name": name, "type": typ, "link": None}
    if widget:
        d["widget"] = {"name": name}
    if optional:
        d["shape"] = 7
    return d


def O(name, typ):
    return {"localized_name": name, "name": name, "type": typ, "links": []}


def add(typ, title, pos, size, ins, outs, wv=None, models=None):
    k = g.add(typ, title, pos, ins, outs, wv, size)
    g.N[k]["properties"].update(CORE)
    if models:
        g.N[k]["properties"]["models"] = models
    return k


SWITCH_IN = [I("on_false", "*", optional=True), I("on_true", "*", optional=True), I("switch", "BOOLEAN", widget=True)]


def switch(title, pos):
    return add("ComfySwitchNode", title, pos, (300, 78), SWITCH_IN, [O("output", "*")], [False])


def math(title, expr, pos):
    k = g.math(title, expr, pos)
    g.N[k]["properties"].update(CORE)
    return k


# ---------------------------------------------------------------- 1. Upscale dropdown (node 104, was Full HD)
combo = 104
g.N[combo]["title"] = "Upscale"
g.N[combo]["widgets_values"] = [OPT_OFF, 0, OPT_OFF, OPT_VSR, OPT_FHD, ""]
g.N[112]["title"] = "Full HD chosen?"
g.N[112]["widgets_values"][1] = OPT_FHD
g.set_value("full_hd", OPT_VSR)                            # default: 1280x736 from a 640x384 draft, faster than 864x480 native
g.set_value("megapixels", 0.9)
g.relabel("full_hd", "Upscale (Megapixels stays the size you get)")
g.relabel("megapixels", "Megapixels = the size you get (0.4 = 864x480, 0.9 = 1280x736 at 16:9; sides x32)")
g.relabel("aspect", "Aspect ratio (a first frame keeps its own shape)")
g.relabel("refine_sigmas", "Full HD: gentle refine sigmas")
g.relabel("latent_upscaler", "Latent upscaler (Full HD)")
g.relabel("refine_lora", "Regenerate-2K LoRA (Full HD)")

# ---------------------------------------------------------------- 2. Size: final size, draft size, first frame
Y = 3120
vsr_on = add("StringCompare", "RelayVSR 2x chosen?", (1290, Y + 250), (400, 200),
             [I("string_a", "STRING", True), I("string_b", "STRING", True), I("mode", "COMBO", True),
              I("case_sensitive", "BOOLEAN", True)], [O("BOOLEAN", "BOOLEAN")], ["", OPT_VSR, "Equal", True])
g.link(combo, "STRING", vsr_on, "string_a", "STRING")

ff_sw = switch("First frame (only read when the mode uses it)", (30, Y))
g.link(-10, "on_true_1", ff_sw, "on_true", "*")
g.link(3, "BOOL", ff_sw, "switch", "BOOLEAN")
ff_need = add("RepeatImageBatch", "Needs the First frame - un-bypass it", (370, Y), (300, 82),
              [I("image", "IMAGE"), I("amount", "INT", True)], [O("IMAGE", "IMAGE")], [1])
g.link(ff_sw, "output", ff_need, "image", "IMAGE")
ff_mp = add("ImageScaleToTotalPixels", "First frame at Megapixels, its own shape (x32)", (710, Y), (330, 130),
            [I("image", "IMAGE"), I("upscale_method", "COMBO", True), I("megapixels", "FLOAT", True),
             I("resolution_steps", "INT", True)], [O("IMAGE", "IMAGE")], ["lanczos", 0.4, 32])
g.link(ff_need, "IMAGE", ff_mp, "image", "IMAGE")
g.link(-10, "megapixels", ff_mp, "megapixels", "FLOAT")
ff_size = add("GetImageSize", "Its size", (1080, Y), (200, 90), [I("image", "IMAGE")],
              [O("width", "INT"), O("height", "INT"), O("batch_size", "INT")])
g.link(ff_mp, "IMAGE", ff_size, "image", "IMAGE")

fw = switch("Final width: the first frame's, or from Aspect ratio + Megapixels", (30, Y + 250))
fh = switch("Final height: the first frame's, or from Aspect ratio + Megapixels", (370, Y + 250))
for sw, o in ((fw, "width"), (fh, "height")):
    g.link(12, o, sw, "on_false", "INT")
    g.link(ff_size, o, sw, "on_true", "INT")
    g.link(3, "BOOL", sw, "switch", "BOOLEAN")

DRAFT = "ceil(a / 64) * 32 if b else a"
dw = math("Width H3 makes (RelayVSR: half, rounded up to x32)", DRAFT, (30, Y + 400))
dh = math("Height H3 makes (RelayVSR: half, rounded up to x32)", DRAFT, (490, Y + 400))
for d, sw in ((dw, fw), (dh, fh)):
    g.link(sw, "output", d, "values.a", "INT")
    g.link(vsr_on, "BOOLEAN", d, "values.b", "BOOLEAN")

ff_crop = add("ImageScale", "First frame -> the size H3 makes (centre crop, no stretching)", (950, Y + 400), (340, 150),
              [I("image", "IMAGE"), I("upscale_method", "COMBO", True), I("width", "INT", True), I("height", "INT", True),
               I("crop", "COMBO", True)], [O("IMAGE", "IMAGE")], ["lanczos", 864, 480, "center"])
g.link(ff_need, "IMAGE", ff_crop, "image", "IMAGE")
g.link(dw, "INT", ff_crop, "width", "INT")
g.link(dh, "INT", ff_crop, "height", "INT")

# the model paths now get the draft size and the prepared first frame
g.link(ff_crop, "IMAGE", 91, "on_true", "IMAGE")          # FL2VA first frame (was the raw input)
for t in (91, 92):
    g.link(dw, "INT", t, "width", "INT")
    g.link(dh, "INT", t, "height", "INT")
g.link(dw, "INT", 109, "values.a", "INT")                  # Full HD maths (RelayVSR is off then, so draft = final)
g.link(dh, "INT", 109, "values.b", "INT")
g.link(dw, "INT", 110, "values.a", "INT")
g.link(dh, "INT", 110, "values.b", "INT")

# ---------------------------------------------------------------- 3. Upscale: RelayVSR 2x (lazy, only when chosen)
Y2 = Y + 720
vsr = add("UNETLoader", "RelayVSR 2x model (int8)", (30, Y2), (330, 82),
          [I("unet_name", "COMBO", True), I("weight_dtype", "COMBO", True)], [O("MODEL", "MODEL")], [VSR_FILE, "default"],
          models=[VSR_MODELS[0]])
vsrvae = add("VAELoader", "RelayVSR 2x decoder", (30, Y2 + 130), (330, 58), [I("vae_name", "COMBO", True)],
             [O("VAE", "VAE")], [VSR_VAE], models=[VSR_MODELS[1]])
rc = add("RelayVSRConditioning", "H3's frames -> VSR conditioning", (400, Y2), (260, 46),
         [I("model", "MODEL"), I("images", "IMAGE")], [O("positive", "CONDITIONING"), O("latent", "LATENT")])
ks = add("KSampler", "VSR sampler (1 step, CFG 1)", (700, Y2), (300, 262),
         [I("model", "MODEL"), I("positive", "CONDITIONING"), I("negative", "CONDITIONING"), I("latent_image", "LATENT"),
          I("seed", "INT", True), I("steps", "INT", True), I("cfg", "FLOAT", True), I("sampler_name", "COMBO", True),
          I("scheduler", "COMBO", True), I("denoise", "FLOAT", True)], [O("LATENT", "LATENT")],
         [0, "fixed", 1, 1.0, "euler", "simple", 1.0])
vd = add("VSRDecode", "VSR decode (detail 1 = full)", (1040, Y2), (260, 82),
         [I("vae", "VAE"), I("samples", "LATENT"), I("images", "IMAGE"), I("detail", "FLOAT", True)], [O("IMAGE", "IMAGE")], [1.0])
fit = add("ImageScale", "2x frames -> your Megapixels size (centre crop, at most 32 px)", (1340, Y2), (340, 150),
          [I("image", "IMAGE"), I("upscale_method", "COMBO", True), I("width", "INT", True), I("height", "INT", True),
           I("crop", "COMBO", True)], [O("IMAGE", "IMAGE")], ["lanczos", 1280, 736, "center"])
pick = switch("Frames that get saved: H3's, or RelayVSR 2x", (1720, Y2))

g.link(vsr, "MODEL", rc, "model", "MODEL")
g.link(79, "IMAGE", rc, "images", "IMAGE")
g.link(vsr, "MODEL", ks, "model", "MODEL")
g.link(rc, "positive", ks, "positive", "CONDITIONING")
g.link(rc, "positive", ks, "negative", "CONDITIONING")
g.link(rc, "latent", ks, "latent_image", "LATENT")
g.link(vsrvae, "VAE", vd, "vae", "VAE")
g.link(ks, "LATENT", vd, "samples", "LATENT")
g.link(79, "IMAGE", vd, "images", "IMAGE")
g.link(vd, "IMAGE", fit, "image", "IMAGE")
g.link(fw, "output", fit, "width", "INT")
g.link(fh, "output", fit, "height", "INT")
g.link(79, "IMAGE", pick, "on_false", "IMAGE")
g.link(fit, "IMAGE", pick, "on_true", "IMAGE")
g.link(vsr_on, "BOOLEAN", pick, "switch", "BOOLEAN")
g.link(pick, "output", 81, "images", "IMAGE")              # CreateVideo: H3's sound + the chosen frames

g.add_widget("vsr_file", "RelayVSR 2x model (Upscale)", "COMBO", VSR_FILE, vsr, "unet_name", after="refine_lora", wkey="v26")
g.add_widget("vsr_vae", "RelayVSR 2x decoder (Upscale)", "COMBO", VSR_VAE, vsrvae, "vae_name", after="vsr_file", wkey="v26")
# ---------------------------------------------------------------- 4. Speed: Sol sparse attention (switch, off by default)
# Same settings as the Viggle-Animate H3 example workflow (sol-attn, tau 1.3, from 20 % of the steps, 256 extra tokens,
# the packed text/audio/reference rows and the audio query rows stay exact).
Y3 = Y2 + 420
sol = add("BlockSparseAttention", "Sol sparse attention (training-free, used only with the switch on)", (30, Y3), (330, 300),
          [I("model", "MODEL")], [O("model", "MODEL")], ["sol-attn", 1.3, 0.2, 1.0, "", 12288, 256, "exact_kv_and_rows", False])
sp_sw = switch("Model for the sampler: normal, or Sol sparse attention", (400, Y3))
g.link(37, "output", sol, "model", "MODEL")
g.link(37, "output", sp_sw, "on_false", "MODEL")
g.link(sol, "model", sp_sw, "on_true", "MODEL")
g.link(sp_sw, "output", 77, "model", "MODEL")              # BasicGuider (was straight from the ControlNet switch)
g.add_widget("sparse", "Sparse attention, Sol (faster at big sizes, can lose detail)", "BOOLEAN", False, sp_sw, "switch",
             after="full_hd", wkey="v26")

# ---------------------------------------------------------------- 5. Frame interpolation 2x, RIFE (beta, off by default)
Y4 = Y3 + 380
RIFE = "rife_v4.25.safetensors"
RIFE_MODEL = {"name": RIFE, "url": "https://huggingface.co/Comfy-Org/frame_interpolation/resolve/main/frame_interpolation/" + RIFE,
              "directory": "frame_interpolation"}
fil = add("FrameInterpolationModelLoader", "RIFE 4.25 (frame interpolation)", (30, Y4), (330, 60),
          [I("model_name", "COMBO", True)], [O("INTERP_MODEL", "INTERP_MODEL")], [RIFE], models=[RIFE_MODEL])
gvc = add("GetVideoComponents", "Video -> frames, sound, fps", (30, Y4 + 110), (330, 70), [I("video", "VIDEO")],
          [O("images", "IMAGE"), O("audio", "AUDIO"), O("fps", "FLOAT")])
fi = add("FrameInterpolate", "2x the frames (one new frame between each pair)", (400, Y4), (330, 80),
         [I("interp_model", "INTERP_MODEL"), I("images", "IMAGE"), I("multiplier", "INT", True)], [O("IMAGE", "IMAGE")], [2])
fps2 = math("fps x 2 (match the multiplier)", "a * 2", (400, Y4 + 130))
cv2 = add("CreateVideo", "Video at 2x fps, same sound", (870, Y4), (300, 160),
          [dict(i, link=None) for i in g.N[81]["inputs"]], [O("VIDEO", "VIDEO")], [48, "auto", "sRGB", "none"])
out_sw = switch("Video that gets saved: as made, or 2x frames", (1220, Y4))
g.link(fil, "INTERP_MODEL", fi, "interp_model", "INTERP_MODEL")
g.link(114, "output", gvc, "video", "VIDEO")
g.link(gvc, "images", fi, "images", "IMAGE")
g.link(gvc, "fps", fps2, "values.a", "FLOAT")
g.link(fi, "IMAGE", cv2, "images", "IMAGE")
g.link(gvc, "audio", cv2, "audio", "AUDIO")
g.link(fps2, "FLOAT", cv2, "fps", "FLOAT")
g.link(114, "output", out_sw, "on_false", "VIDEO")
g.link(cv2, "VIDEO", out_sw, "on_true", "VIDEO")
# the node's VIDEO output now comes from the interpolation switch
lk = next(l for l in s["links"] if l["target_id"] == -20)
old = g.N[lk["origin_id"]]["outputs"][lk["origin_slot"]]
old["links"] = [x for x in old["links"] if x != lk["id"]]
lk["origin_id"], lk["origin_slot"] = out_sw, 0
g.N[out_sw]["outputs"][0]["links"].append(lk["id"])
g.add_widget("interp", "Frame interpolation 2x, RIFE (beta): 24 fps in, 48 fps out", "BOOLEAN", False, out_sw, "switch",
             after="full_hd", wkey="v26")
g.add_widget("interp_file", "RIFE model (frame interpolation)", "COMBO", RIFE, fil, "model_name", after="vsr_vae", wkey="v26")

# ---------------------------------------------------------------- 6. Reference sound <Audio 1> (core ref_audios of R2V)
# A bypassed Load Audio on the left, wired to the first standalone reference audio of MiniMax H3 Reference to Video.
# It counts in every Ref2VA mode (R2V, Multiframe, ControlNet); bypassed = left out, as with the reference pictures.
import uuid as _uuid
from sgedit import NS
SUBS = w["definitions"]["subgraphs"]


def next_link_id():
    m = max([l[0] for l in w["links"]] + [l["id"] for sg in SUBS for l in sg["links"]] +
            [sg["state"]["lastLinkId"] for sg in SUBS] + [w.get("last_link_id", 0)]) + 1
    for sg in SUBS:
        sg["state"]["lastLinkId"] = m
    w["last_link_id"] = m
    return m


r2 = next(x for x in SUBS if x["name"].startswith("Ref2VA"))
r2n = {n["id"]: n for n in r2["nodes"]}
if "ref_audio" not in [i["name"] for i in r2["inputs"]]:
    k = next_link_id()
    r2["inputs"].append({"id": str(_uuid.uuid5(NS, r2["id"] + "ref_audio")), "name": "ref_audio", "type": "AUDIO",
                         "linkIds": [k], "localized_name": "ref_audio", "label": "ref_audio", "pos": [0, 0]})
    ts = next(i for i, x in enumerate(r2n[53]["inputs"]) if x["name"] == "ref_audios.ref_audio_0")
    r2["links"].append({"id": k, "origin_id": -10, "origin_slot": len(r2["inputs"]) - 1, "target_id": 53, "target_slot": ts,
                        "type": "AUDIO"})
    r2n[53]["inputs"][ts]["link"] = k
    g.N[92]["inputs"].append({"localized_name": "ref_audio", "name": "ref_audio", "type": "AUDIO", "link": None})
    at = [i["name"] for i in s["inputs"]].index("image_2") + 1
    g._shift(at, 1)
    s["inputs"].insert(at, {"id": str(_uuid.uuid5(NS, s["id"] + "ref_audio")), "name": "ref_audio", "type": "AUDIO",
                            "linkIds": [], "label": "Reference sound", "localized_name": "ref_audio", "pos": [0, 0]})
    g.host["inputs"].insert(at, {"label": "Reference sound", "localized_name": "ref_audio", "name": "ref_audio",
                                 "type": "AUDIO", "link": None})
    for l in w["links"]:                                      # top-level links into the node after the new slot
        if l[3] == g.host["id"] and l[4] >= at:
            l[4] += 1
    s["state"]["lastLinkId"] = next_link_id()
    g.link(-10, "ref_audio", 92, "ref_audio", "AUDIO")
    aid = max(n["id"] for n in w["nodes"]) + 1
    lk = next_link_id()
    w["nodes"].append({"id": aid, "type": "LoadAudio", "pos": [0, 1276], "size": [282.8, 136], "flags": {}, "order": 9,
                       "mode": 4, "inputs": [], "title": "Reference sound (<Audio 1>)",
                       "outputs": [{"localized_name": "AUDIO", "name": "AUDIO", "type": "AUDIO", "links": [lk]}],
                       "properties": {"Node name for S&R": "LoadAudio", **CORE}, "widgets_values": ["voice_reference.mp3", None, ""]})
    w["links"].append([lk, aid, 0, g.host["id"], at, "AUDIO"])
    g.host["inputs"][at]["link"] = lk
    w["last_node_id"] = max(w.get("last_node_id", 0), aid)

props = g.host.setdefault("properties", {})
names = {m["name"] for m in props.get("models", [])}
props["models"] = props.get("models", []) + [m for m in VSR_MODELS + [RIFE_MODEL] if m["name"] not in names]

# groups for the new nodes
gid = s["state"]["lastGroupId"]
s["groups"] += [
    {"id": gid + 1, "title": "Size: Megapixels is the size you get; a first frame keeps its shape; RelayVSR makes H3 work at half",
     "bounding": [0, Y - 60, 1720, 680], "color": "#444", "font_size": 24, "flags": {}},
    {"id": gid + 2, "title": "Upscale: RelayVSR 2x, only loads and runs when chosen",
     "bounding": [0, Y2 - 60, 2050, 360], "color": "#8AA", "font_size": 24, "flags": {}},
    {"id": gid + 3, "title": "Speed: Sol sparse attention (switch on the node, off = normal attention)",
     "bounding": [0, Y3 - 60, 760, 400], "color": "#444", "font_size": 24, "flags": {}},
    {"id": gid + 4, "title": "Frame interpolation 2x, RIFE (beta): only runs when switched on",
     "bounding": [0, Y4 - 60, 1550, 340], "color": "#8AA", "font_size": 24, "flags": {}}]
s["state"]["lastGroupId"] = gid + 4

# App mode: the switches people change most
lin = w.setdefault("extra", {}).setdefault("linearData", {"inputs": [], "outputs": [82]})
for k in ("interp", "sparse"):
    if [94, k] not in lin["inputs"]:
        lin["inputs"].append([94, k])
g.check()

# ---------------------------------------------------------------- 4. notes
HOWTO = f"""## How to use - MiniMax H3 Ultimate v{VER}

**What it does:** every local MiniMax H3 mode in one workflow, picked from the **Mode** dropdown. Video with sound. Core ComfyUI nodes only (ComfyUI 0.47 or newer). New in v{VER}: **Upscale** with **RelayVSR 2x**, **Frame interpolation 2x** (RIFE, beta), a **Sparse attention** switch, and a first frame now keeps its own shape.

**Start here:** the **Inputs, modes and output** note right beside the inputs says which input each mode needs, how to switch an input on (Ctrl+B) and what you get.

**Every setting on the node**
- **Mode**: see the Inputs note.
- **Prompt**: what happens, how the camera moves and the sound, in English (my tests end with "Audio: ..."). No negative prompt: H3 runs at CFG 1.
- **Length (s)**: H3 runs at 24 fps and wants 17k + 5 frames, so it rounds up: 3 s = 73, 5 s = 124, 10 s = 243 frames. Every time below is a 5 s clip.
- **Aspect ratio**: the shape when there is no first frame. With a first frame the video takes the picture's shape (it is centre-cropped, never stretched).
- **Extend: keep the clip's sound**: Extend only. Off = the new clip starts silent.
- **Megapixels = the size of the video you get** (sides on a 32 px grid): 0.4 = 864x480, 0.9 = 1280x736 at 16:9. Without Upscale, H3 makes it at that size: stay at 0.9 or below then (1.5 MP spills out of VRAM and took over 30 min).
- **Turbo**: 8 steps (FL2VA) / 4 steps (Ref2VA) with the LightX2V turbo LoRAs (fl2v 8-step v1.2, ref2v 4-step v1.0). Off = 20 steps.
- **Seed**: the same number gives the same video; type a new number for another take.
- **Guide 1-3 at (s)**: Multiframe only, where the guide frames sit.
- **Upscale** (Megapixels stays the size you get):
  - **Off**: H3 makes the video at your Megapixels (sharpest, slowest; stay at 0.9 or below).
  - **RelayVSR 2x** (default): H3 makes it at half the width and height, RelayVSR doubles it. The fast way to a big video: set the size you want in Megapixels, e.g. 0.9 = 1280x736 from a 640x384 draft, 2.0 = 1920x1088 from 960x544, 3.5 = 2560x1440 from 1280x736. The half size is rounded up to H3's 32 px grid and the doubled video is centre-cropped back (at most 32 px). The sound is H3's. Needs the two RelayVSR files.
  - **Full HD 1088p (gentle H3 refine)**: H3 latent upscaler to short side 1088 (1952x1088 from the 864x480 draft), then 3 Regenerate-2K steps on H3 FL2VA from sigma 0.55. Same recipe as my H3 Relight workflow. The slowest: {M('fhd_3060', '718.5 s')} on the 3060 at 0.4 MP.
- **Frame interpolation 2x, RIFE (beta)**: puts one new frame between every two, so the 24 fps video comes out at 48 fps with the same length and sound. Smoother motion, it does not add detail. Adds {M('rife_09', 'a little time')} at 1280x736. Works with every mode and Upscale option.
- **Sparse attention, Sol**: ComfyUI's built-in Sol attention on the H3 model (from 20 % of the steps on). Training-free, so it can lose some detail. {M('sol_note', 'Off by default.')}
- **Full HD: gentle refine sigmas**: Full HD only. A lower start keeps more of the draft.
- **Model files** (every loader is on the node, so you can point them at your own folders): FL2VA model, Ref2VA model, Text encoder, Latent upscaler + Regenerate-2K LoRA (Full HD), RelayVSR 2x model + decoder (Upscale), RIFE model (Frame interpolation). **Short on disk:** pick `minimax_h3_fl2va_pruned_w6a8.safetensors` (16.0 GB instead of 21.0) as FL2VA model; it ran T2V at the same speed in my tests.
- **Your LoRA 1 / 2 + strength**: strength 0 = off (the file is not even opened). Pick your LoRA, set a strength: it goes on the chosen H3 model on top of the turbo LoRA (not on the Full HD refine).

**My RTX 3060 times** (12 GB, 32 GB RAM, ComfyUI 0.47.0 with --use-ck-attention, 5 s, Turbo on, models already loaded, one run each)

| T2V settings | You get | Time |
|---|---|---|
| Megapixels 0.9, RelayVSR 2x (the default; 640x384 draft) | 1280x736 | {M('t2v_09_vsr')} |
| the same + Frame interpolation 2x | 1280x736, 48 fps | {M('t2v_09_vsr_rife')} |
| Megapixels 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440 | {M('t2v_35_vsr')} |
| Megapixels 0.4, Upscale Off | 864x480 | {M('t2v_04_off')} |
| Megapixels 0.9, Upscale Off | 1280x736 | {M('t2v_09_off')} |
| Megapixels 0.9, Upscale Off, Sparse attention on | 1280x736 | {M('t2v_09_sol')} |
| Megapixels 0.4, Full HD | 1952x1088 | {M('fhd_3060', '718.5 s')} |

| Every mode at the default (0.9, RelayVSR 2x) | You get | Time |
|---|---|---|
| I2V, a square picture as first frame (16:9 set, the video stays square) | {M('i2v_size')} | {M('i2v')} |
| Last frame | {M('last_size', '1280x736')} | {M('last')} |
| First + last frame (a 16:9 first frame) | {M('flf_size', '1280x736')} | {M('flf')} |
| R2V, 2 reference pictures | {M('r2v_size', '1280x736')} | {M('r2v')} |
| R2V, 1 picture + Reference sound | {M('r2v_voice_size', '1280x736')} | {M('r2v_voice')} |
| Multiframe, 3 guide frames | {M('multi_size', '1280x736')} | {M('multi')} |
| ControlNet (pose; 87 s of it is reading the pose from all 124 frames of your video) | {M('cn_size', '1280x736')} | {M('cn')} |
| Extend a 5 s clip | {M('ext_size', '1280x736')} | {M('ext')} |

**Faster or less VRAM:** my **pi-H3** workflow makes the same H3 video in 2 or 4 steps (it needs one node pack, ComfyUI-piFlow): https://github.com/Thefrizzy1/The_frizzy1-Workflows/tree/main/workflows/minimax/pi-h3-12gb

**Character swap** (the 9th H3 mode) needs the Viggle model + its node pack, so I kept it in its own workflow to keep this one core-nodes only: [Viggle-Animate (H3)](https://github.com/Thefrizzy1/The_frizzy1-Workflows/tree/main/workflows/minimax/viggle-animate-h3).

**Tips**
- Only downloaded the T2V/I2V files? ComfyUI still checks every loader: point the red Ref2VA, LoRA, ControlNet, SDPose, RT-DETR, latent upscaler, Regenerate-2K, RelayVSR and RIFE loaders at any file you have in that folder. They never load unless your mode, Upscale or Frame interpolation uses them.
- Out of memory or very slow: go back to 0.4 MP, close other apps (a game running beside it made a run 10x slower), keep 32 GB of RAM. ComfyUI needs about 17 to 22 GB of system RAM on top of the 12 GB GPU.
- Faster attention: start ComfyUI with --use-sage-attention (less VRAM). --use-ck-attention (my tests) changes the image for the same seed.
- Keep the models on an SSD: with the files on a hard disk a 720p run took 554.7 s instead of 403.0 s.

**Tested on:** RTX 3060 12 GB, Ryzen 5 5600X, 32 GB DDR4, ComfyUI 0.47.0 (--use-ck-attention), v{VER} on {M('date', '5 Dec 2026')}. Earlier versions: ComfyUI 0.37.4 to 0.45.3.

Double-click the node to see every step. **Colours inside the node:** 🟦 load models · 🟩 your input (pose, face, frames) · 🟪 prompt + conditioning · 🟧 sampling · 🟨 decode + video · ⬛ settings, switches and size · 🟦‍ cyan = Upscale (RelayVSR 2x, Full HD)"""

# rows of modes not measured yet are left out (the batch fills them in; the README says which are still running)
_lines = [l for l in HOWTO.split("\n") if "(not run yet)" not in l]
for _i in range(len(_lines) - 2, -1, -1):
    if _lines[_i].startswith("| Every mode") and not (_i + 2 < len(_lines) and _lines[_i + 2].startswith("|")):
        _lines[_i:_i + 2] = ["**Every other mode:** the times are on the GitHub page as each run finishes."]
HOWTO = "\n".join(_lines)

DL = """## Downloads - put each file in the ComfyUI folder shown

Click a file name to download it. Put it in the folder shown (inside `ComfyUI/models/`).

**[Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3)**

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| 12 GB (tested) | `diffusion_models/` | [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| 12 GB (tested) | `diffusion_models/` | [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors) | 21.0 GB |
| short on disk, instead of the FL2VA int8 | `diffusion_models/` | [minimax_h3_fl2va_pruned_w6a8.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_w6a8.safetensors) | 16.0 GB |
| all | `loras/` | [minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors) | 2.1 GB |
| all | `loras/` | [minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors) | 2.0 GB |
| all | `text_encoders/` | [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors) | 15.7 GB |
| all | `vae/` | [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors) | 2.8 GB |
| all | `vae/` | [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors) | 0.6 GB |
| ControlNet mode | `model_patches/` | [minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors) | 2.3 GB |

**[Comfy-Org/SDPose](https://huggingface.co/Comfy-Org/SDPose)**

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| ControlNet mode | `checkpoints/` | [sdpose_wholebody_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/checkpoints/sdpose_wholebody_fp16.safetensors) | 1.9 GB |
| ControlNet mode | `diffusion_models/` | [rt_detr_v4-x-hgnet_fp16.safetensors](https://huggingface.co/Comfy-Org/SDPose/resolve/main/diffusion_models/rt_detr_v4-x-hgnet_fp16.safetensors) | 0.1 GB |

**Upscale + Frame interpolation** - ComfyUI checks these loaders in every mode, so download them or point the loaders at any file you have in that folder

| For | Folder | File (click = download) | Size |
|---|---|---|---|
| Upscale: RelayVSR 2x | `diffusion_models/` | [relayvsr_x2_lightx2v_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors) | 5.2 GB |
| Upscale: RelayVSR 2x | `vae/` | [relayvsr_flash_vae_x2_fp32.safetensors](https://huggingface.co/Comfy-Org/RelayVSR/resolve/main/vae/relayvsr_flash_vae_x2_fp32.safetensors) | 0.13 GB |
| Upscale: Full HD | `latent_upscale_models/` | [minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors](https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K/resolve/main/latent_upsampler/minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors) | 0.7 GB |
| Frame interpolation | `frame_interpolation/` | [rife_v4.25.safetensors](https://huggingface.co/Comfy-Org/frame_interpolation/resolve/main/frame_interpolation/rife_v4.25.safetensors) | 0.02 GB |
| Upscale: Full HD | `loras/` | [minimax_h3_open_regenerate_2k_r128_comfyui_bf16_swiglu_fixed.safetensors](https://huggingface.co/DrakenZA/Open-H3-Regenerate-2K-ComfyUI/resolve/main/minimax_h3_open_regenerate_2k_r128_comfyui_bf16_swiglu_fixed.safetensors) | 2.0 GB |

_Tested on: RTX 3060 12 GB · 32 GB RAM · ComfyUI 0.47.0._"""

INPUTS = """## Inputs, modes and output

**The 9 boxes on the right of this note are the inputs.** They start **bypassed** (see-through purple), so a T2V runs right away.

**To use one:** click it, press **Ctrl+B** (it turns solid), then load your picture or video into it. Ctrl+B again switches it back off.

**Only switch on what your mode uses.** ComfyUI checks every switched-on input before a run, also when the mode never reads it. If your mode needs an input that is still bypassed, the run stops at a "Needs ..." node that names it, instead of quietly making a T2V.

**The inputs, top to bottom**
1. **First frame**: the picture the video starts on (I2V, First + last frame). The video takes the picture's shape: it is centre-cropped, never stretched.
2. **Last frame**: the picture the video ends on (Last frame, First + last frame).
3. **Reference 1**: a person, object or place to put in the video (R2V, Multiframe, ControlNet). Write `<Picture 1>` in the prompt where it belongs.
4. **Reference 2**: a second one, `<Picture 2>` in the prompt. Optional.
5. **Video**: ControlNet reads the pose of the person in it; Extend continues it.
6. **Guide frame 1, 2, 3**: Multiframe only. Pictures the video passes through, at the times set by **Guide 1-3 at (s)** on the node (1.5, 3 and 5 s to start with).
7. **Reference sound**: a voice or sound for H3 to take after (R2V, Multiframe, ControlNet). Write `<Audio 1>` in the prompt, e.g. `<Picture 1> says "..." in the voice of <Audio 1>`. It is a reference, not a soundtrack: H3 makes new sound that sounds like it. Optional.

**The modes** (Mode dropdown on the node)

| Mode | You get | Switch on |
|---|---|---|
| T2V | a video from the prompt alone | nothing |
| I2V (first frame) | the video starts on your picture | First frame |
| Last frame | the video ends on your picture | Last frame |
| First + last frame | it goes from one picture to the other | First + Last frame |
| R2V (references) | your person, object or place in a new scene | Reference 1 (+ 2, + sound) |
| Multiframe | references plus pictures it passes through at set times | Guide frames (+ references) |
| ControlNet (pose) | the moves of the person in your video, in your prompt's look | Video (+ references) |
| Extend (continue a clip) | your clip, continued | Video |

**Extend:** the last 22 frames (~0.9 s) of your clip **and their sound** start the new clip, so the join doesn't jump. Set Aspect ratio to your clip's shape, and trim the first ~0.9 s when you join the clips. For a long video, load the result back in and extend again. **Extend: keep the clip's sound** off = the new clip starts silent.

**The output**
- **Result** (right of the node) plays the video and saves it as `ComfyUI/output/video/H3_ultimate_00001_.mp4` (the number counts up).
- **Size:** your **Megapixels** (sides on a 32 px grid) in the **Aspect ratio** shape, or in the First frame's shape. Upscale RelayVSR 2x gives the same size, faster. Full HD gives short side 1088.
- **24 fps with sound** (48 fps with Frame interpolation). Length: **Length (s)** rounded up to H3's frame steps (5 s = 124 frames)."""

set_note(w, "How to use", f"How to use · v{VER}", HOWTO)
set_note(w, "Downloads", "Downloads", DL)
nodes = w["nodes"]
if not any(n.get("title") == "Inputs, modes and output" for n in nodes):
    nid = max(n["id"] for n in nodes) + 1
    nodes.append({"id": nid, "type": "MarkdownNote", "pos": [-480, 0], "size": [460, 1420], "flags": {}, "order": len(nodes),
                  "mode": 0, "inputs": [], "outputs": [], "title": "Inputs, modes and output", "properties": {},
                  "widgets_values": [INPUTS], "color": "#432", "bgcolor": "#653"})
    w["last_node_id"] = max(w.get("last_node_id", 0), nid)
for n in nodes:
    if n["type"] == "MarkdownNote":
        n.pop("widgets_values_named", None)
        if n["title"].startswith("How to use"):
            n["pos"], n["size"] = [-1160, 0], [640, 1100]
        elif n["title"].startswith("Downloads"):
            n["pos"], n["size"] = [-1160, 1140], [640, 760]
w["extra"]["ds"] = {"scale": 0.9, "offset": [520, 60]}
dst = os.path.join(UP, f"The_frizzy1_minimax-h3-ultimate-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst), "nodes inside:", len(s["nodes"]), "widgets:", g.widget_names())
