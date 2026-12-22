"""Part of make_v1_3.py: every node inside the big node gets a group, a colour and a place. Groups run left to right in the order things happen."""
GR = {  # title, (title colour, body colour, group colour), node ids
 "1 · Your settings (the rows on the node outside)": (("#2a363b", "#3f5159", "#9fd0e0"), [1, 301, 140, 104, 325, 9, 10, 12, 74, 85, 55, 59, 63]),
 "2 · What the Mode needs": (("#232", "#353", "#7fe07f"), [2, 3, 4, 5, 6, 83, 184, 302]),
 "3 · Size: you get the Megapixels you pick; with a 2x upscaler H3 works at half": (("#233", "#355", "#6fe3e3"), [185, 11, 116, 117, 118, 119, 120, 121, 122, 123, 124]),
 "4 · Load H3, the text encoder and the VAEs (one H3 file per run)": (("#323", "#535", "#d99bf5"), [303, 304, 17, 237, 238, 18, 315, 24, 25, 26]),
 "5 · Speed: one LoRA or adapter, its steps and its shift": (("#443", "#653", "#ffd257"), [306, 142, 149, 141, 339, 161, 338, 343, 217, 219, 221, 223, 225, 227, 330, 331, 332, 333, 334, 218, 19, 336, 229, 337, 230, 143, 145, 148, 144]),
 "6 · Mode: your prompt, pictures and clips become H3's input": (("#232", "#353", "#7fe07f"), [84, 91, 92, 67, 68, 202, 203]),
 "7 · Your LoRAs, ControlNet pose, sparse attention": (("#323", "#535", "#d99bf5"), [201, 38, 39, 231, 232, 30, 233, 234, 31, 235, 236, 35, 93, 37, 132, 133]),
 "8 · Sampling: H3 makes picture and sound together": (("#223", "#335", "#93a8ff"), [75, 176, 180, 177, 179, 178, 181, 76, 168, 172, 156, 169, 173, 77, 78, 189]),
 "9 · Decode and upscale: Off, RelayVSR 2x or Steppe 2x": (("#1f3440", "#2d5063", "#62c8ff"), [79, 182, 183, 186, 243, 244, 125, 245, 246, 126, 127, 128, 129, 190, 191, 192, 208, 130, 131]),
 "10 · Better sound: normal H3 redoes only the sound while it looks at the finished clip": (("#3d2237", "#5e3454", "#ff8fdc"), [326, 312, 342, 310, 311, 313, 316, 317, 319, 340, 341, 322, 323, 324, 320, 328]),
 "11 · Ripple mode: your edited frame spreads over the whole clip (needs ComfyUI-WepeNerd)": (("#332922", "#593930", "#ffb066"), [196, 197, 199, 249, 250, 200, 210, 211, 212, 213, 214, 215, 216, 198]),
 "12 · Sound + frames -> video, frame interpolation 2x": (("#2a363b", "#3f5159", "#9fd0e0"), [80, 81, 247, 248, 134, 135, 136, 137, 138, 139])}
ROWS = [[1, 2, 3], [4, 5], [6, 7, 8], [9, 10], [11, 12]]; HM = {1: 900, 2: 1000, 3: 1000, 4: 1150, 5: 1150, 6: 900, 7: 900, 8: 900, 9: 1000, 10: 1000, 11: 900, 12: 900}   # groups next to each other, rows from top to bottom
TITLES = {3: "Mode uses the First frame?", 4: "Mode uses the Last frame?", 5: "Mode: Multiframe?", 6: "Mode: ControlNet?", 11: "Length in frames (H3 wants 17k + 5)", 67: "The Mode's prompt", 68: "The Mode's empty clip",
          37: "With or without ControlNet", 74: "Seed", 30: "SDPose (finds the pose)", 31: "RT-DETR (finds the people)", 77: "Prompt + model", 78: "H3 makes picture and sound", 79: "Decode the picture (H3 video VAE)", 80: "Decode the sound (H3 audio VAE)", 81: "Frames + sound -> video"}
for i, t in TITLES.items(): N[i]["title"] = t
GREY = ("#222", "#2e2e2e"); LOGIC = ("ComfySwitchNode", "ComfyMathExpression", "StringCompare", "GetItemFromList", "GetImageSize")
left = set(N) - {i for _, ids in GR.values() for i in ids}; assert not left, [(i, N[i]["type"], N[i].get("title")) for i in left]
gone = {i for _, ids in GR.values() for i in ids} - set(N); assert not gone, gone
put(344, 9, P0, "How to read this"); n = N[344]; n.update(type="MarkdownNote", inputs=[], outputs=[], size=[420, 330], color="#432", bgcolor="#653", properties={}, mode=0)
n["widgets_values"] = ["**Follow the numbers: left to right, row by row, in the order things happen.** You never have to change anything in here: every setting is on the node outside.\n\n"
  "- **Coloured** nodes do the work, one colour per group\n- **Grey** nodes are switches and small sums. A switch only runs the side you picked, so models you don't use never load\n"
  "- **4** and **5** pick one H3 file and one speed LoRA\n- **8** makes the clip, **9** makes it bigger, **10** cleans the sound, **12** saves it"]
keys = list(GR); GR[keys[0]][1].insert(0, 344)
GX, GY, PAD = 90, 70, 40
def place(ids, hmax=1750):                                          # columns by how far a node is from the group's start; returns width, height
    ids = list(ids); inside = set(ids); d = {}
    def depth(i):
        if i not in d: d[i] = 0; d[i] = max([depth(L[x["link"]]["origin_id"]) + 1 for x in N[i]["inputs"] if x.get("link") is not None and L[x["link"]]["origin_id"] in inside] or [0])
        return d[i]
    for i in ids: depth(i)
    for i in ids:                                                   # a node without a source in the group sits right before the first one that reads it
        r = [d[l["target_id"]] for l in S["links"] if l["origin_id"] == i and l["target_id"] in inside]
        if d[i] == 0 and r: d[i] = min(r) - 1
    cols = {}
    for i in ids: cols.setdefault(d[i], []).append(i)
    x = h = 0; rank = {}
    for c in sorted(cols):
        col = cols[c]
        src = lambda i: [rank[L[k["link"]]["origin_id"]] for k in N[i]["inputs"] if k.get("link") is not None and L[k["link"]]["origin_id"] in rank]
        if c != min(cols): col.sort(key=lambda i: (sum(src(i)) / len(src(i))) if src(i) else 1e6)
        y = 0; wmax = 0
        for i in col:
            m = N[i]; m["size"] = [max(m["size"][0], 270, min(440, 60 + int(7.6 * len(m.get("title") or "")))), m["size"][1]]
            if y and y + m["size"][1] > hmax: x += wmax + GX; y = wmax = 0
            m["pos"] = [x, y]; rank[i] = y; y += m["size"][1] + GY; wmax = max(wmax, m["size"][0]); h = max(h, y - GY)
        x += wmax + GX
    return x - GX, h
S["groups"] = []; Y = 0; XM = 0
for row in ROWS:
    X = 0; made = []
    for k in row:
        t = keys[k - 1]; (tc, bc, gc), ids = GR[t]; gw, gh = place(ids, HM[k]); gw = max(gw, int(len(t) * 21))
        for i in ids:
            m = N[i]; m["pos"] = [m["pos"][0] + X + PAD, m["pos"][1] + Y + 110]
            if i != 344: m["color"], m["bgcolor"] = GREY if m["type"] in LOGIC else (tc, bc)
        made.append({"id": k, "title": t, "bounding": [X, Y, gw + 2 * PAD, gh + 110 + PAD], "color": gc, "font_size": 42, "flags": {}}); X += gw + 2 * PAD + 100
    h = max(g["bounding"][3] for g in made)
    for g in made: g["bounding"][3] = h                             # one height per row
    S["groups"] += made; Y += h + 100; XM = max(XM, X)
for g in [next(g for g in S["groups"] if g["id"] == r[-1]) for r in ROWS]: g["bounding"][2] = XM - 100 - g["bounding"][0]   # rows end on one line
X, top = XM, Y
S["inputNode"]["bounding"][:2] = [-1100, 0]; S["outputNode"]["bounding"][:2] = [X, 0]
for sub, (tc, bc) in ((x, c) for x in SG if x is not S for c in [(("#323", "#535") if x["name"].startswith("ControlNet") else ("#232", "#353"))]):
    for m in sub["nodes"]: m["color"], m["bgcolor"] = GREY if m["type"] in LOGIC else (tc, bc)
    for m in sub["groups"]: m["color"] = "#d99bf5" if tc == "#323" else "#7fe07f"
for a in N.values():                                                # nothing may lie on top of something else
    for b in N.values():
        if a["id"] < b["id"]: assert a["pos"][0] + a["size"][0] <= b["pos"][0] or b["pos"][0] + b["size"][0] <= a["pos"][0] or a["pos"][1] + a["size"][1] + 30 <= b["pos"][1] or b["pos"][1] + b["size"][1] + 30 <= a["pos"][1], (a["id"], b["id"])
print("layout", X, "x", top)
