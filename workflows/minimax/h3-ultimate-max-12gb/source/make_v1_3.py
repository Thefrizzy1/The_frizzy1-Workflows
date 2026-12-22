"""Builds v1.3.0 from v1.2.0: the size you pick is the size you get. Upscale has three choices (Off, RelayVSR 2x, Steppe 2x);
"Steppe 2x on top" and "Full HD" are gone with every node only they used. New switch "Better sound", on by default. Megapixels 2.0 = 1920x1088, 3.5 = 2560x1440.
usage: python make_v1_3.py      (notes come from notes_v1_3/*.md when they exist)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); B = "The_frizzy1_minimax-h3-ultimate-max-12gb_v%s.json"
src = os.path.join(H, B % "1.2.0"); src = src if os.path.exists(src) else os.path.join(H, "..", B % "1.2.0")
w = json.load(open(src, encoding="utf-8")); SG = w["definitions"]["subgraphs"]
S = next(s for s in SG if any(n["id"] == 140 for n in s["nodes"])); host = next(n for n in w["nodes"] if n["id"] == 94)
N = {n["id"]: n for n in S["nodes"]}; L = {l["id"]: l for l in S["links"]}; lid = max(max(L), w["last_link_id"])
def unlink(i):
    l = L.pop(i); S["links"].remove(l)
    if l["origin_id"] == -10: S["inputs"][l["origin_slot"]]["linkIds"].remove(i)
    else: N[l["origin_id"]]["outputs"][l["origin_slot"]]["links"].remove(i)
    if l["target_id"] != -20: N[l["target_id"]]["inputs"][l["target_slot"]]["link"] = None
def link(a, slot, b, inp):
    global lid
    i = next(k for k, x in enumerate(N[b]["inputs"]) if x["name"] == inp)
    if N[b]["inputs"][i]["link"] is not None: unlink(N[b]["inputs"][i]["link"])
    lid += 1; o = N[a]["outputs"][slot]; o["links"] = (o["links"] or []) + [lid]; N[b]["inputs"][i]["link"] = lid
    L[lid] = {"id": lid, "origin_id": a, "origin_slot": slot, "target_id": b, "target_slot": i, "type": o["type"]}; S["links"].append(L[lid])
def takeover(old, new, slot=0):                                     # everything that read `old` reads `new`
    for l in [l for l in S["links"] if l["origin_id"] == old]: link(new, slot, l["target_id"], N[l["target_id"]]["inputs"][l["target_slot"]]["name"])

takeover(114, 81)                                                   # the video: no Full HD branch
takeover(194, 193)                                                  # Steppe: always your size
# ---- drop every node nothing reads any more ---------------------------------------------------------------------
keep, todo = set(), [l["origin_id"] for l in S["links"] if l["target_id"] == -20]
while todo:
    i = todo.pop()
    if i in keep or i == -10: continue
    keep.add(i); todo += [L[x["link"]]["origin_id"] for x in N[i]["inputs"] if x.get("link")]
gone = [n for n in S["nodes"] if n["id"] not in keep and any(x.get("link") for x in n["inputs"]) or n["id"] in (111,)]
for n in gone:
    for l in [l["id"] for l in S["links"] if n["id"] in (l["origin_id"], l["target_id"])]: unlink(l)
for n in gone: S["nodes"].remove(n); N.pop(n["id"])
print("removed", sorted((n["id"], n.get("title") or n["type"]) for n in gone))
used = {n["type"] for s in SG for n in s["nodes"]} | {n["type"] for n in w["nodes"]}
w["definitions"]["subgraphs"] = SG = [s for s in SG if s["id"] in used]
# ---- the dropdown and the labels --------------------------------------------------------------------------------
OLD = N[104]["widgets_values"]; NEW = ["Off (H3 makes your size itself)", "RelayVSR 2x (fastest: H3 at half size, then 2x to your size)", "Steppe 2x (more detail: H3 at half size, then 2x to your size)"]
assert OLD[4] == NEW[2] and "StringCompare" == N[115]["type"]
N[104]["widgets_values"] = [NEW[2], 2] + NEW + [""]; N[104]["title"] = "Upscale"
N[115]["widgets_values"][1] = NEW[1]
for n in (186, 209): assert n in N
N[186]["widgets_values"] = ["a == 2"]; N[209]["widgets_values"] = ["a >= 1"]
MP = "Megapixels = the size you get (0.9 = 1280x736, 2.0 = 1920x1088, 3.5 = 2560x1440)"; UP = "Upscale (Megapixels is always the size you get)"
drop = ["refine_sigmas", "latent_upscaler", "refine_lora"]
names = [x["name"] for x in host["inputs"] if "widget" in x]; vals = dict(zip(names, host["widgets_values"])); assert len(names) == len(host["widgets_values"]), (len(names), len(host["widgets_values"]))
for d in drop:
    k = next(i for i, x in enumerate(S["inputs"]) if x["name"] == d); assert not S["inputs"][k]["linkIds"], d
    S["inputs"].pop(k)
    for l in S["links"]:
        if l["origin_id"] == -10 and l["origin_slot"] > k: l["origin_slot"] -= 1
    for l in w["links"]: assert not (l[3] == 94 and l[4] >= k)
    host["inputs"] = [x for x in host["inputs"] if x["name"] != d]; vals.pop(d)
vals["megapixels"] = 2.0   # opens at 1920x1088
host["widgets_values"] = list(vals.values()); host["size"][1] -= 24 * len(drop)
for x in S["inputs"] + host["inputs"]:
    if x["name"] == "megapixels": x["label"] = MP
    if x["name"] == "full_hd": x["label"] = UP
S["groups"] = [g for g in S["groups"] if not g["title"].startswith("Full HD (1088p)")]
for g in S["groups"]: g["title"] = g["title"].replace("RelayVSR makes H3 work at half", "RelayVSR 2x and Steppe 2x make H3 work at half")

# ---- helpers ----------------------------------------------------------------------------------------------------
import copy, uuid
P0 = [0, 0]
def put(i, like, pos, title, vals=None, size=None):                 # a copy of an existing node, unlinked
    n = copy.deepcopy(N[like]); n.update(id=i, pos=pos, title=title)
    if size: n["size"] = size
    if vals is not None: n["widgets_values"] = vals
    for x in n["inputs"]: x["link"] = None
    for o in n["outputs"]: o["links"] = []
    S["nodes"].append(n); N[i] = n; return n
def new(i, typ, pos, title, ins, outs, vals=None, size=(300, 80)):
    n = {"id": i, "type": typ, "pos": pos, "size": list(size), "flags": {}, "order": 0, "mode": 0, "title": title,
         "inputs": [dict({"localized_name": a, "name": a, "type": t, "link": None}, **({"widget": {"name": a}} if wd else {})) for a, t, wd in ins],
         "outputs": [{"localized_name": a, "name": a, "type": t, "links": []} for a, t in outs],
         "properties": {"Node name for S&R": typ, "cnr_id": "comfy-core", "ver": "0.47.0"}}
    if vals is not None: n["widgets_values"] = vals
    S["nodes"].append(n); N[i] = n
def expr(i, title, code): put(i, 302, P0, title, [code])
def wire(*t):
    for a, o, b, i in t: link(a, o, b, i)
def drop_dead():                                                    # every node nothing reads any more
    keep, todo = set(), [l["origin_id"] for l in S["links"] if l["target_id"] == -20]
    while todo:
        i = todo.pop()
        if i in keep or i == -10: continue
        keep.add(i); todo += [L[x["link"]]["origin_id"] for x in N[i]["inputs"] if x.get("link") is not None]
    for n in [n for n in S["nodes"] if n["id"] not in keep]:
        for l in [l["id"] for l in S["links"] if n["id"] in (l["origin_id"], l["target_id"])]: unlink(l)
        S["nodes"].remove(n); N.pop(n["id"])
if os.environ.get("BEFORE_SLIM"): json.dump(w, open(os.environ["BEFORE_SLIM"], "w", encoding="utf-8"), ensure_ascii=False)   # for source/check_slim.py

# ---- slimmer: pick the model file first, then one Speed chain for both (was one chain per model file) --------------
n_before = len(N)
expr(306, "Speed used (Ripple has its own: Pika Flex, 6 steps)", "6 if b == 8 else a"); wire((140, 1, 306, "values.a"), (1, 1, 306, "values.b"))
put(315, 203, P0, "Model file: FL2VA or Ref2VA (only this one loads)"); wire((17, 0, 315, "on_false"), (18, 0, 315, "on_true"), (302, 2, 315, "switch"))
for i, t, c in ((141, "Speed: a LoRA? (MiniMax turbo, Pika)", "a >= 2 and a != 5"), (142, "Speed: pi-H3?", "a <= 1"), (149, "Speed: pi-H3 2 steps?", "a == 1"), (156, "Speed: Pika's own sigma list?", "a == 3"),
                (161, "Speed: Pika Flex Turbo?", "a == 4"), (177, "Sampler lcm? (Pika, Ripple)", "a == 3 or a == 4 or a == 6"), (179, "Sampler euler? (pi-H3, MiniMax turbo)", "a <= 2")):
    N[i]["title"] = t; N[i]["widgets_values"] = [c]; link(306, 1, i, "values.a")
# MiniMax turbo: 8 steps on both models, each with its own 8-step LoRA (v1.2.0 had the 4-step one on Ref2VA)
R8 = "minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16"; N[219].update(title=R8, widgets_values=[R8 + ".safetensors"])
T8 = "MiniMax turbo LoRA (8 steps)"; N[140]["widgets_values"] = [T8 if x == "MiniMax turbo LoRA (8 steps; 4 on Ref2VA)" else x for x in N[140]["widgets_values"]]; assert T8 in N[140]["widgets_values"]
expr(339, "Speed: MiniMax turbo?", "a == 2"); wire((306, 1, 339, "values.a"))
for i, f, r, t in ((330, 217, 219, "MiniMax turbo LoRA: FL2VA or Ref2VA (8 steps)"), (331, 221, 223, "Pika Flex LoRA: FL2VA or Ref2VA"), (332, 225, 227, "Pika Flex Turbo LoRA: FL2VA or Ref2VA")):
    put(i, 203, P0, t); wire((f, 0, i, "on_false"), (r, 0, i, "on_true"), (302, 2, i, "switch"))
put(333, 203, P0, "Pika Flex or Pika Flex Turbo"); put(334, 203, P0, "Speed LoRA: Pika's or MiniMax turbo")
wire((331, 0, 333, "on_false"), (332, 0, 333, "on_true"), (161, 2, 333, "switch"), (333, 0, 334, "on_false"), (330, 0, 334, "on_true"), (339, 2, 334, "switch"), (334, 0, 218, "list"), (218, 0, 19, "lora_name"), (315, 0, 19, "model"))
N[218]["title"] = "File name -> loader"; N[19]["title"] = "Speed LoRA (only the chosen one loads)"
put(336, 229, P0, "pi_h3_1_5_4step_dwd_adapter_int8_convrot", ["pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors"]); put(337, 203, P0, "pi-H3 adapter: 4 or 2 steps")
N[143].update(title="pi-H3 adapter (needs ComfyUI-piFlow)"); wire((336, 0, 337, "on_false"), (229, 0, 337, "on_true"), (149, 2, 337, "switch"), (337, 0, 230, "list"), (230, 0, 143, "adapter_name"), (315, 0, 143, "model"))
put(145, 203, P0, "Speed: none or a LoRA") if 145 not in N else N[145].update(title="Speed: none or a LoRA"); wire((315, 0, 145, "on_false"), (19, 0, 145, "on_true"), (141, 2, 145, "switch"))
N[148]["title"] = "Speed: that, or pi-H3"; wire((145, 0, 148, "on_false"), (143, 0, 148, "on_true"), (142, 2, 148, "switch"))
expr(338, "Steps: pi-H3 4 / 2, turbo 8, Pika Turbo 4, Ripple 6, none 20", "2 if a == 1 else 6 if a == 6 else 20 if a == 5 else 8 if a == 2 else 4")
expr(343, "Video shift: 12 (Pika Flex Turbo on FL2VA: 6)", "6 if a == 4 and not b else 12")
wire((306, 1, 338, "values.a"), (306, 1, 343, "values.a"), (302, 2, 343, "values.b"))
N[144]["title"] = "Shift: video 12 (H3's normal) / audio 3"; wire((148, 0, 144, "model"), (343, 0, 144, "shift_video"), (144, 0, 200, "model"), (144, 0, 201, "on_false"))
N[200]["title"] = "Ripple LoRA (on the chosen model + Pika Flex)"
# schedule and sampler
N[76]["title"] = "Schedule: simple (MiniMax turbo, Pika Flex Turbo, Ripple, none)"; N[168]["title"] = "Schedule: pi-Flow (max_raw_t 1.0, final step 0.5)"; wire((338, 1, 76, "steps"), (338, 1, 168, "steps"))
N[169]["title"] = "Schedule: simple or pi-Flow"; wire((76, 0, 169, "on_false"), (142, 2, 169, "switch"))
N[173]["title"] = "Schedule: that, or Pika Flex's own list"; wire((169, 0, 173, "on_false"), (173, 0, 78, "sigmas"))
N[75]["title"] = "Sampler res_multistep (none)"; wire((181, 0, 78, "sampler"))
N[178]["title"] = "Sampler: res_multistep or lcm"; N[181]["title"] = "Sampler: that, or euler"
wire((142, 2, 183, "switch"))                                       # DWD decode = pi-H3
# upscale: one resize and one switch for both 2x upscalers
N[208]["title"] = "2x frames: RelayVSR's or Steppe's"; N[130]["title"] = "2x frames -> your Megapixels size (centre crop, at most 32 px)"; N[131]["title"] = "Frames: H3's own, or the 2x ones"
wire((208, 0, 130, "image"), (185, 2, 131, "switch"), (131, 0, 216, "on_false"), (185, 2, 210, "switch"), (185, 2, 213, "values.c"), (185, 2, 214, "values.c"))

# ---- Better sound (on by default): the clip is made as always (picture + sound together, so lips match), then H3 without
# ---- a speed LoRA redoes only the sound, starting from that sound, while it looks at the finished clip (small, locked)
DENOISE, STEPS = 0.9, 12
put(325, 85, P0, "Better sound", [True]); expr(326, "Better sound on? (not for Speed none and Ripple)", "a and b < 5")
expr(312, "Small clip's width", "max(64, round(sqrt(57600 * a / b) / 32) * 32)"); expr(342, "Small clip's height", "max(64, round(sqrt(57600 * b / a) / 32) * 32)")
for i in (312, 342): wire((122, 1, i, "values.a"), (123, 1, i, "values.b"))
for i, o, t in ((310, 91, "Sound pass: text / first frame / last frame / extend"), (311, 92, "Sound pass: references + multiframe guides")):
    put(i, o, P0, t)
    for k in N[o]["inputs"]:
        if k["link"] is None: continue
        l = L[k["link"]]
        if k["name"] in ("width", "height"): link(312 if k["name"] == "width" else 342, 1, i, k["name"])
        elif l["origin_id"] != -10: link(l["origin_id"], l["origin_slot"], i, k["name"])
        else:
            lid += 1; si = l["origin_slot"]; ti = next(j for j, z in enumerate(N[i]["inputs"]) if z["name"] == k["name"])
            L[lid] = {"id": lid, "origin_id": -10, "origin_slot": si, "target_id": i, "target_slot": ti, "type": l["type"]}; S["links"].append(L[lid]); S["inputs"][si]["linkIds"].append(lid); N[i]["inputs"][ti]["link"] = lid
put(313, 67, P0, "Sound pass: the Mode's prompt"); put(316, 144, P0, "Sound pass: shift video 12 / audio 3", [12.0, 3.0]); put(317, 77, P0, "Sound pass: normal H3, no speed LoRA")
put(319, 76, P0, "Sound pass: steps, and how much it redoes", ["simple", STEPS, DENOISE]); put(320, 78, P0, "Sound pass: H3 redoes the sound")
put(340, 124, P0, "The finished clip, small", ["area", 320, 192, "disabled"])
new(341, "VAEEncode", P0, "Small clip -> latent", [("pixels", "IMAGE", 0), ("vae", "VAE", 0)], [("LATENT", "LATENT")], None, (270, 60))
new(322, "SolidMask", P0, "0 = don't touch the picture", [("value", "FLOAT", 1), ("width", "INT", 1), ("height", "INT", 1)], [("MASK", "MASK")], [0.0, 32, 32], (270, 110))
new(323, "SetLatentNoiseMask", P0, "Lock the picture", [("samples", "LATENT", 0), ("mask", "MASK", 0)], [("LATENT", "LATENT")], None, (270, 60))
new(324, "LTXVConcatAVLatent", P0, "Locked picture + the clip's sound", [("video_latent", "LATENT", 0), ("audio_latent", "LATENT", 0)], [("latent", "LATENT")], None, (270, 60))
put(328, 203, P0, "Sound: the clip's own, or the better one")
wire((325, 0, 326, "values.a"), (306, 1, 326, "values.b"), (310, 1, 313, "on_false"), (311, 1, 313, "on_true"), (2, 2, 313, "switch"), (315, 0, 316, "model"), (316, 0, 317, "model"), (313, 0, 317, "conditioning"), (316, 0, 319, "model"),
     (131, 0, 340, "image"), (312, 1, 340, "width"), (342, 1, 340, "height"), (340, 0, 341, "pixels"), (25, 0, 341, "vae"), (341, 0, 323, "samples"), (322, 0, 323, "mask"), (323, 0, 324, "video_latent"), (189, 1, 324, "audio_latent"),
     (74, 0, 320, "noise"), (317, 0, 320, "guider"), (180, 0, 320, "sampler"), (319, 0, 320, "sigmas"), (324, 0, 320, "latent_image"), (78, 0, 328, "on_false"), (320, 0, 328, "on_true"), (326, 2, 328, "switch"), (328, 0, 80, "samples"))
SL = "Better sound (normal H3 cleans the sound after the clip)"; k = next(i for i, x in enumerate(S["inputs"]) if x["name"] == "speed") + 1
for l in S["links"]:
    if l["origin_id"] == -10 and l["origin_slot"] >= k: l["origin_slot"] += 1
for l in w["links"]: assert not (l[3] == 94 and l[4] >= k)
e = copy.deepcopy(next(x for x in S["inputs"] if x["name"] == "ext_audio")); e.update(id=str(uuid.uuid5(uuid.NAMESPACE_URL, "better_sound")), name="better_sound", label=SL)
lid += 1; e["linkIds"] = [lid]; S["inputs"].insert(k, e); N[325]["inputs"][0]["link"] = lid
L[lid] = {"id": lid, "origin_id": -10, "origin_slot": k, "target_id": 325, "target_slot": 0, "type": "BOOLEAN"}; S["links"].append(L[lid])
hk = next(i for i, x in enumerate(host["inputs"]) if x["name"] == "speed") + 1; assert hk == k, (hk, k)
h = json.loads(json.dumps(next(x for x in host["inputs"] if x["name"] == "ext_audio")).replace("ext_audio", "better_sound")); h["label"] = SL; h["link"] = None; host["inputs"].insert(hk, h)
wi = [x["name"] for x in host["inputs"] if "widget" in x].index("better_sound"); host["widgets_values"].insert(wi, True); host["size"][1] += 24

drop_dead(); print("inside:", n_before, "->", len(N), "nodes")
S["state"]["lastNodeId"] = max(S["state"].get("lastNodeId", 0), max(N)); w["last_node_id"] = max(w["last_node_id"], max(N))
exec(open(os.path.join(H, "layout_v1_3.py"), encoding="utf-8").read()) if os.path.exists(os.path.join(H, "layout_v1_3.py")) else None   # groups, colours, positions

w["last_link_id"] = lid; S["state"]["lastLinkId"] = lid
w = json.loads(json.dumps(w, ensure_ascii=False).replace("v1.2.0", "v1.3.0"))
for n in w["nodes"]:
    if n["type"] == "MarkdownNote":
        f = os.path.join(H, "notes_v1_3", {"How to use": "how_to_use.md", "Downloads": "downloads.md", "Inputs, modes and output": "inputs.md"}.get(str(n.get("title")).split(" ·")[0].split(" +")[0], "-"))
        if os.path.exists(f): n["widgets_values"] = [open(f, encoding="utf-8").read().strip()]
        else: print("note kept:", n.get("title"))
for n in w["nodes"]:                                                # notes as tall as their text
    if n["id"] in (95, 96, 98): n["size"][1] = {95: 895, 96: 1145, 98: 1010}[n["id"]]
    if n["id"] == 96: n["pos"][1] = 935
G = next(s for s in w["definitions"]["subgraphs"] if any(n["id"] == 140 for n in s["nodes"])); M = {n["id"]: n for n in G["nodes"]}
for l in G["links"]:
    assert l["id"] in (G["inputs"][l["origin_slot"]]["linkIds"] if l["origin_id"] == -10 else M[l["origin_id"]]["outputs"][l["origin_slot"]]["links"]), l
    if l["target_id"] != -20: assert M[l["target_id"]]["inputs"][l["target_slot"]]["link"] == l["id"], l
for x, i in ((x, i) for i, x in enumerate(G["inputs"])): assert x["linkIds"], x["name"]
out = [x["linkIds"] for x in G["outputs"]]; assert all(out)
json.dump(w, open(os.path.join(H, "..", B % "1.3.0"), "w", encoding="utf-8"), indent=2, ensure_ascii=False); print("ok", len(M), "nodes")
