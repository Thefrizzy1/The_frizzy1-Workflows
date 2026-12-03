#!/usr/bin/env python3
"""Builds the_frizzy1 Hunyuan3D 2.1 · 12 GB workflow (image -> 3D shape, .glb) as ONE node (a subgraph).
Based on the built-in template 3d_hunyuan3d-v2.1 (ComfyUI 0.47.0, template pack): the same model file and sampling
(30 steps, CFG 5, euler / normal, shift 1, 4096 latent tokens, surface net at 0.6), plus:
  * background removal + centring on white (BiRefNet), as Tencent's own app does before the model sees the picture,
  * three plain dropdowns instead of numbers: Quality (steps), Mesh detail (octree resolution, Tencent's Low / Standard /
    High = 196 / 256 / 384) and Faces (full mesh or simplified to 200k / 50k / 10k with Decimate Mesh),
  * a 4-view clay render of the mesh as a picture, and the face / vertex count.
Core ComfyUI nodes only.
  OBJECT_INFO=<object_info.json> python build.py <out_dir>        (writes the one-node .json and a flat copy for tests)
measured.json beside this file, when present, fills the notes.
"""
import copy, json, os, sys, uuid
from lib import Graph

VER = "1.0.0"
SLUG = "hunyuan3d-2.1-12gb"
HERE = os.path.dirname(os.path.abspath(__file__))
NS = uuid.UUID("3b8f3e0a-2c59-4d1b-9a77-5b0c2d1e3f21")
uid = lambda s: str(uuid.uuid5(NS, s))

FILES = {
    "ckpt": ("hunyuan_3d_v2.1.safetensors",
             "https://huggingface.co/Comfy-Org/hunyuan3D_2.1_repackaged/resolve/main/hunyuan_3d_v2.1.safetensors",
             "checkpoints", "7.4 GB"),
    "bg": ("birefnet.safetensors",
           "https://huggingface.co/Comfy-Org/BiRefNet/resolve/main/background_removal/birefnet.safetensors",
           "background_removal", "0.4 GB"),
}
SEED = 1234                                     # Tencent's app default
QUALITY = [("Fast (15 steps)", 15), ("Standard (30 steps, Tencent default)", 30), ("Best (50 steps)", 50)]
DETAIL = [("Low (octree 196)", 196), ("Standard (octree 256, Tencent default)", 256), ("High (octree 384)", 384)]
FACES = [("Full mesh (no simplify)", 0), ("200k faces", 200000), ("50k faces", 50000), ("10k faces (game / web)", 10000)]
DEF_Q, DEF_D, DEF_F = 1, 1, 0

M = {"expect": "Not measured yet.", "tested": "Not measured yet.", "vram": "Not measured yet.", "ram": "Not measured yet."}
if os.path.exists(os.path.join(HERE, "measured.json")):
    M.update(json.load(open(os.path.join(HERE, "measured.json"), encoding="utf-8")))

C_IN, C_MODEL, C_PREP, C_SAMPLE, C_MESH, C_VIEW = "#8A8", "#3f789e", "#a1309b", "#b06634", "#2a7f7f", "#b58b2a"


def combo(g, pos, title, items, default):
    labels = [a for a, _ in items]
    return g.node("CustomCombo", pos, (440, 120), widgets=[labels[default], default] + labels + [""], title=title)


def pick(items):
    """ComfyMathExpression text: the number for dropdown index a."""
    vals = [v for _, v in items]
    e = str(vals[-1])
    for i in range(len(vals) - 2, -1, -1):
        e = f"{vals[i]} if a == {i} else ({e})"
    return e


def build_flat():
    g = Graph(FILES)
    # outside: the picture
    pic = g.node("LoadImage", (-620, 50), (520, 560), widgets=["example.png", "image"], title="Your picture (one object, any background)")

    # 1 · settings (on the big node outside)
    x = 0
    q = combo(g, (x, 50), "Quality", QUALITY, DEF_Q)
    d = combo(g, (x, 220), "Mesh detail", DETAIL, DEF_D)
    f = combo(g, (x, 390), "Faces", FACES, DEF_F)
    rb = g.node("PrimitiveBoolean", (x, 560), (440, 60), widgets=[True], title="Remove background (on = Tencent default)")
    seed = g.node("PrimitiveInt", (x, 670), (440, 90), widgets=[SEED, "fixed"], title="Seed (new number = new shape)")
    mx = lambda pos, expr, t, src: g.node("ComfyMathExpression", pos, (440, 130), widgets=[expr], title=t, values__a=(src, 1))
    steps = mx((x, 810), pick(QUALITY), "Quality → steps", q)
    octree = mx((x, 990), pick(DETAIL), "Mesh detail → octree resolution", d)
    faces = mx((x, 1170), pick(FACES), "Faces → target (0 = keep all)", f)
    g.group("1 · Settings (shown on the node outside)", [x - 20, -30, 480, 1370], C_IN)

    # 2 · models
    x = 540
    ck = g.node("ImageOnlyCheckpointLoader", (x, 50), (440, 100), widgets=[FILES["ckpt"][0]],
                title="Hunyuan3D 2.1 (shape model + image encoder + VAE, 7.4 GB)", models=["ckpt"])
    bgm = g.node("LoadBackgroundRemovalModel", (x, 200), (440, 80), widgets=[FILES["bg"][0]], title="BiRefNet (background removal)",
                 models=["bg"])
    ms = g.node("ModelSamplingAuraFlow", (x, 330), (440, 100), widgets=[1.0, "flow"], title="Shift 1 (as the template)", model=(ck, 0))
    g.group("2 · Models", [x - 20, -30, 480, 490], C_MODEL)

    # 3 · picture prep: cut out, centre on white with Tencent's 15 % border, or pass as it is
    x = 1080
    rm = g.node("RemoveBackground", (x, 50), (440, 80), title="Find the object", bg_removal_model=(bgm, 0), image=(pic, 0))
    crop = g.node("ImageCropToMask", (x, 180), (440, 200), widgets=[1024, 1024, 1.18, 0, "#FFFFFF"],
                  title="Cut out, centre on white (object = 85 % of the frame)", images=(pic, 0), masks=(rm, 0))
    sw = g.node("ComfySwitchNode", (x, 430), (440, 100), widgets=[True], title="Remove background on / off",
                switch=(rb, 0), on_true=(crop, 0), on_false=(pic, 0))
    enc = g.node("CLIPVisionEncode", (x, 580), (440, 80), widgets=["center"], title="Picture → image features",
                 clip_vision=(ck, 1), image=(sw, 0))
    cond = g.node("Hunyuan3Dv2Conditioning", (x, 710), (440, 60), title="Features → conditioning", clip_vision_output=(enc, 0))
    g.group("3 · The picture the model sees", [x - 20, -30, 480, 860], C_PREP)

    # 4 · sampling
    x = 1620
    lat = g.node("EmptyLatentHunyuan3Dv2", (x, 50), (440, 90), widgets=[4096, 1], title="Empty shape latent (4096 tokens, as the template)")
    ks = g.node("KSampler", (x, 190), (440, 270), widgets=[SEED, "fixed", 30, 5.0, "euler", "normal", 1.0],
                title="Sampler (CFG 5, euler / normal: template + Tencent)", model=(ms, 0), positive=(cond, 0), negative=(cond, 1),
                latent_image=(lat, 0), seed=(seed, 0), steps=(steps, 1))
    g.group("4 · Sampling", [x - 20, -30, 480, 530], C_SAMPLE)

    # 5 · latent -> mesh
    x = 2160
    dec = g.node("VAEDecodeHunyuan3D", (x, 50), (440, 110), widgets=[8000, 256], title="Shape latent → voxels",
                 samples=(ks, 0), vae=(ck, 2), octree_resolution=(octree, 1))
    vm = g.node("VoxelToMesh", (x, 210), (440, 90), widgets=["surface net", 0.6], title="Voxels → mesh (surface net 0.6)", voxel=(dec, 0))
    dm = g.node("DecimateMesh", (x, 350), (440, 100), widgets=[0, "midpoint"], title="Simplify to the face count (0 = keep all)",
                mesh=(vm, 0), target_face_count=(faces, 1))
    info = g.node("GetMeshInfo", (x, 500), (440, 80), title="Face / vertex count", mesh=(dm, 0))
    g.group("5 · Mesh", [x - 20, -30, 480, 650], C_MESH)

    # 6 · preview: 4 clay views
    x = 2700
    cam = g.node("CreateCameraInfo", (x, 50), (440, 330), widgets=["orbit", 0.0, 15.0, 1.6, 0.0, 0.0, 0.0, 0.0, 35.0, 1.0, "perspective"],
                 title="Camera framed on the mesh", mesh=(info, 0))
    orb = g.node("CreateCameraOrbit", (x, 430), (440, 160), widgets=[4, 360.0, 0.0, "none"], title="4 cameras around it",
                 camera_info=(cam, 0))
    rnd = g.node("RenderMesh", (x, 640), (440, 160), widgets=["solid", 768, 768, "#D9D9D9"], title="Clay render, 4 views",
                 mesh=(info, 0), camera_info=(orb, 0))
    grid = g.node("ImageGrid", (x, 850), (440, 150), widgets=[4, 768, 768, 0], title="4 views side by side", images=(rnd, 0))
    g.group("6 · Preview (4 views)", [x - 20, -30, 480, 1070], C_VIEW)

    # outside: results
    x = 3300
    save = g.node("SaveGLB", (x, 50), (620, 640), widgets=[f"Hunyuan3D-2.1/mesh", ""], title="3D model (.glb, drag to turn)",
                  mesh=(info, 0))
    views = g.node("SaveImage", (x, 740), (620, 260), widgets=["Hunyuan3D-2.1/views"], title="4 views (saved)", images=(grid, 0))
    seen = g.node("PreviewImage", (x + 680, 50), (420, 460), title="What the model saw", images=(sw, 0))
    pinfo = g.node("PreviewAny", (x + 680, 560), (420, 160), title="Faces / vertices", source=(info, 1))
    ids = dict(pic=pic, q=q, d=d, f=f, rb=rb, seed=seed, ck=ck, bgm=bgm, save=save, views=views, seen=seen, pinfo=pinfo)
    return g, ids


def how_text():
    ql = " / ".join(f"`{a}`" for a, _ in QUALITY)
    dl = " / ".join(f"`{a}`" for a, _ in DETAIL)
    fl = " / ".join(f"`{a}`" for a, _ in FACES)
    return f"""## How to use · v{VER}

**What it does:** turns one picture of an object into a 3D shape (.glb) with Hunyuan3D 2.1 from Tencent, on a 12 GB card. The mesh has **no colours or texture** (ComfyUI's core nodes only run the shape part of Hunyuan3D 2.1). Core ComfyUI nodes only.

**One node.** Everything you set is on the big **Hunyuan3D 2.1 (image to 3D shape)** node. The picture goes in on the left, the results come out on the right. Double-click the node's title bar to see the inside.

1. **Your picture** (left): one object, seen from the front or a 3/4 angle. Any background: it is cut out and centred on white for you. Set to `example.png` so the first Run works.
2. On the node:
   - **Quality**: {ql}. More steps take longer.
   - **Mesh detail**: {dl}. How fine the surface is cut out of the shape (Tencent's Low / Standard / High).
   - **Faces**: {fl}. Smaller files for games, the web or 3D printing.
   - **Remove background**: on = cut out + centre on white (what Tencent's app does). Off only for a picture that is already cut out on white.
   - **Seed**: fixed at {SEED}. Type a new number for another shape.
   - **Model / Background model**: the two files from the Downloads note.
3. Press **Run**. **3D model** saves the .glb to `output/Hunyuan3D-2.1/` and shows it (drag to turn). **4 views** saves a clay render; **What the model saw** and **Faces / vertices** help when a shape goes wrong.

**What to expect:** {M['expect']}

**Tested on:** {M['tested']}
"""


def dl_text():
    rows = ["| Folder | File (click = download) | Size |", "|---|---|---|"]
    for k in ("ckpt", "bg"):
        a = FILES[k]
        rows.append(f"| `{a[2]}/` | [{a[0]}]({a[1]}) | {a[3]} |")
    t = "\n".join(rows)
    return f"""## Downloads + requirements

Click the file name to download it. Put each file in the folder shown (inside `ComfyUI/models/`).

{t}

Total 7.8 GB. BiRefNet is the same file as in the_frizzy1 Image to 3D Ultimate.

**VRAM / RAM:** {M['vram']} {M['ram']}

**Run on ComfyUI 0.47.0.** **No custom nodes** (core nodes only).

**Licence:** Tencent Hunyuan 3D 2.1 Community License. It does **not** cover use in the EU, the UK or South Korea. If your products had more than 1 million monthly active users when 2.1 came out, you need a licence from Tencent. Read the licence before use. Workflow: MIT.
"""


SETTINGS = [("q", "quality", "Quality"), ("d", "mesh_detail", "Mesh detail"), ("f", "faces", "Faces"),
            ("rb", "remove_background", "Remove background"), ("seed", "seed", "Seed (new number = new shape)"),
            ("ck", "model", "Model"), ("bgm", "background_model", "Background model")]
OUTPUTS = [  # (inner origin title, slot) -> host output
    ("info", 0, "mesh", "3D mesh"), ("grid", 0, "views", "4 views"), ("sw", 0, "seen", "What the model saw"), ("info", 1, "info", "Faces / vertices")]


def fold(g, ids):
    """Flat graph -> top level with one subgraph node (inputs outside link with origin_id -10)."""
    w = g.dump(uid("flat"))
    nodes = {n["id"]: n for n in w["nodes"]}
    outside = {ids[k]["id"] for k in ("pic", "save", "views", "seen", "pinfo")}
    inner = [copy.deepcopy(n) for n in w["nodes"] if n["id"] not in outside]
    inner_ids = {n["id"] for n in inner}
    inn = {n["id"]: n for n in inner}
    L = [dict(zip(["id", "origin_id", "origin_slot", "target_id", "target_slot", "type"], l)) for l in w["links"]]
    for n in inner:
        for i in n.get("inputs", []): i["link"] = None
        for o in n.get("outputs", []): o["links"] = []
    sg_id = uid("subgraph")
    sg_inputs, sg_outputs, sg_links, top_links, host_inputs, host_outputs, host_wv = [], [], [], [], [], [], []
    lid = [0]

    def new_link():
        lid[0] += 1
        return lid[0]
    for l in L:
        if l["origin_id"] in inner_ids and l["target_id"] in inner_ids:
            k = new_link()
            sg_links.append({**l, "id": k})
            inn[l["target_id"]]["inputs"][l["target_slot"]]["link"] = k
            inn[l["origin_id"]]["outputs"][l["origin_slot"]]["links"].append(k)
    # picture in
    pid = ids["pic"]["id"]
    ln = []
    for l in L:
        if l["origin_id"] == pid and l["origin_slot"] == 0 and l["target_id"] in inner_ids:
            k = new_link(); ln.append(k)
            sg_links.append({"id": k, "origin_id": -10, "origin_slot": 0, "target_id": l["target_id"], "target_slot": l["target_slot"], "type": "IMAGE"})
            inn[l["target_id"]]["inputs"][l["target_slot"]]["link"] = k
    sg_inputs.append({"id": uid("in-picture"), "name": "picture", "type": "IMAGE", "linkIds": ln, "label": "Your picture",
                      "localized_name": "picture", "pos": [0, 0]})
    host_inputs.append({"label": "Your picture", "localized_name": "picture", "name": "picture", "type": "IMAGE", "link": None})
    # settings: host widget -> widget 0 of the node inside
    for key, name, label in SETTINGS:
        n = inn[ids[key]["id"]]
        inp = next(i for i in n["inputs"] if "widget" in i)
        slot = n["inputs"].index(inp)
        typ = inp["type"]
        k = new_link(); idx = len(sg_inputs)
        sg_links.append({"id": k, "origin_id": -10, "origin_slot": idx, "target_id": n["id"], "target_slot": slot, "type": typ})
        inp["link"] = k
        inp.pop("label", None)
        sg_inputs.append({"id": uid("in-" + name), "name": name, "type": typ, "linkIds": [k], "label": label, "localized_name": name, "pos": [0, 0]})
        host_inputs.append({"label": label, "localized_name": name, "name": name, "type": typ, "link": None, "widget": {"name": name}})
        host_wv.append(n["widgets_values"][0])
    # outputs
    title_of = {"info": "Face / vertex count", "grid": "4 views side by side", "sw": "Remove background on / off"}
    by_title = {n.get("title"): n for n in inner}
    out_idx = {}
    for t, slot, name, label in OUTPUTS:
        n = by_title[title_of[t]]
        typ = n["outputs"][slot]["type"]
        if typ == "COMFY_MATCHTYPE_V3" or typ == "*":
            typ = "IMAGE"
        k = new_link()
        sg_links.append({"id": k, "origin_id": n["id"], "origin_slot": slot, "target_id": -20, "target_slot": len(sg_outputs), "type": typ})
        n["outputs"][slot]["links"].append(k)
        out_idx[(n["id"], slot)] = len(sg_outputs)
        sg_outputs.append({"id": uid("out-" + name), "name": name, "type": typ, "linkIds": [k], "label": label, "localized_name": name, "pos": [0, 0]})
        host_outputs.append({"label": label, "localized_name": name, "name": name, "type": typ, "links": []})

    groups = copy.deepcopy(w["groups"])
    x_max = max(n["pos"][0] + n["size"][0] for n in inner)
    sg = {"id": sg_id, "version": 1,
          "state": {"lastGroupId": len(groups), "lastNodeId": max(inner_ids), "lastLinkId": lid[0], "lastRerouteId": 0},
          "revision": 0, "config": {}, "name": "Hunyuan3D 2.1 (image to 3D shape)",
          "inputNode": {"id": -10, "bounding": [-300, 0, 160, 60 + 26 * len(sg_inputs)]},
          "outputNode": {"id": -20, "bounding": [x_max + 80, 0, 160, 60 + 26 * len(sg_outputs)]},
          "inputs": sg_inputs, "outputs": sg_outputs, "widgets": [], "nodes": inner, "groups": groups, "links": sg_links, "extra": {}}

    HOST = 100
    top = []
    tl = [0]

    def tlink(o, os_, t, ts, typ):
        tl[0] += 1
        top_links.append([tl[0], o, os_, t, ts, typ])
        return tl[0]
    pic = copy.deepcopy(nodes[pid]); pic["pos"], pic["size"] = [-640, 0], [540, 600]
    for o in pic["outputs"]: o["links"] = []
    top.append(pic)
    k = tlink(pid, 0, HOST, 0, "IMAGE"); host_inputs[0]["link"] = k; pic["outputs"][0]["links"].append(k)
    models = [m for n in inner for m in n.get("properties", {}).get("models", [])]
    host = {"id": HOST, "type": sg_id, "pos": [0, 0], "size": [560, 260], "flags": {}, "order": 0, "mode": 0,
            "inputs": host_inputs, "outputs": host_outputs, "title": "Hunyuan3D 2.1 (image to 3D shape)",
            "properties": {"models": models}, "widgets_values": host_wv, "color": "#232", "bgcolor": "#353"}
    top.append(host)
    place = {ids["save"]["id"]: ([640, 0], [640, 640]), ids["views"]["id"]: ([640, 690], [1100, 360]),
             ids["seen"]["id"]: ([1330, 0], [410, 420]), ids["pinfo"]["id"]: ([0, 310], [560, 160])}
    tn = {pid: pic}
    for nid, (pos, size) in place.items():
        n = copy.deepcopy(nodes[nid]); n["pos"], n["size"] = pos, size
        for i in n.get("inputs", []):
            if "widget" not in i: i["link"] = None
        tn[nid] = n; top.append(n)
    for l in L:
        if l["origin_id"] in inner_ids and l["target_id"] in outside:
            o = out_idx[(l["origin_id"], l["origin_slot"])]
            k = tlink(HOST, o, l["target_id"], l["target_slot"], host_outputs[o]["type"])
            host_outputs[o]["links"].append(k); tn[l["target_id"]]["inputs"][l["target_slot"]]["link"] = k
    how = {"id": 201, "type": "MarkdownNote", "pos": [-1360, 0], "size": [680, 640], "flags": {}, "order": 0, "mode": 0, "inputs": [],
           "outputs": [], "properties": {}, "widgets_values": [how_text()], "title": f"How to use · v{VER}", "color": "#432", "bgcolor": "#653"}
    dl = {"id": 202, "type": "MarkdownNote", "pos": [-1360, 680], "size": [680, 400], "flags": {}, "order": 0, "mode": 0, "inputs": [],
          "outputs": [], "properties": {}, "widgets_values": [dl_text()], "title": "Downloads + requirements", "color": "#432", "bgcolor": "#653"}
    top += [how, dl]
    for o, n in enumerate(top): n["order"] = o
    out = {"id": uid("workflow"), "revision": 0, "last_node_id": 202, "last_link_id": tl[0], "nodes": top, "links": top_links,
           "groups": [], "definitions": {"subgraphs": [sg]}, "config": {},
           "extra": {"ds": {"scale": 0.6, "offset": [1450, 120]},
                     "linearData": {"inputs": [[pid, "image"]] + [[HOST, name] for key, name, label in SETTINGS if key not in ("ck", "bgm")],
                                    "outputs": [ids["save"]["id"], ids["views"]["id"]]}},
           "version": 0.4}
    return out, w


if __name__ == "__main__":
    out_dir = sys.argv[1]
    g, ids = build_flat()
    one, flat = fold(g, ids)
    p = os.path.join(out_dir, f"The_frizzy1_{SLUG}_v{VER}.json")
    json.dump(one, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
    json.dump(flat, open(os.path.join(HERE, "flat_for_tests.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(p, "inputs:", [i["name"] for i in one["nodes"][1]["inputs"]], "outputs:", [o["name"] for o in one["nodes"][1]["outputs"]])
