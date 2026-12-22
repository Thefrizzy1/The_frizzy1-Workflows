"""Builds v1.2.0 from v1.1.0: a Model dropdown (Auto / FL2VA / Ref2VA), and MiniMax turbo on euler.
usage: python make_v1_2.py      (notes come from notes_v1_2/*.md when they exist)"""
import json, os, uuid
H = os.path.dirname(os.path.abspath(__file__)); B = "The_frizzy1_minimax-h3-ultimate-max-12gb_v%s.json"
w = json.load(open(os.path.join(H, B % "1.1.0"), encoding="utf-8"))
S = next(s for s in w["definitions"]["subgraphs"] if any(n["id"] == 140 for n in s["nodes"]))
N = {n["id"]: n for n in S["nodes"]}; L = {l["id"]: l for l in S["links"]}; host = next(n for n in w["nodes"] if n["id"] == 94)
lid = max(max(L), w["last_link_id"]); nid = max(max(N), w["last_node_id"])
def link(src, slot, dst, inp):
    global lid
    d = N[dst]; i = next(k for k, x in enumerate(d["inputs"]) if x["name"] == inp); old = d["inputs"][i]["link"]
    if old is not None:
        o = L.pop(old); S["links"].remove(o); N[o["origin_id"]]["outputs"][o["origin_slot"]]["links"].remove(old)
    lid += 1; o = N[src]["outputs"][slot]; o["links"] = (o["links"] or []) + [lid]; d["inputs"][i]["link"] = lid
    L[lid] = {"id": lid, "origin_id": src, "origin_slot": slot, "target_id": dst, "target_slot": i, "type": o["type"]}; S["links"].append(L[lid])

# ---- 1. MiniMax turbo samples with euler, like its makers (was res_multistep) -----------------------------------
assert N[179]["widgets_values"] == ["a == 0 or a == 1"]
N[179]["widgets_values"] = ["a <= 2"]; N[179]["title"] = "Speed: pi4 / pi2 / turbo?"
N[180]["title"] = "Sampler euler (pi-H3, MiniMax turbo)"; N[181]["title"] = "Sampler: euler for pi-H3 and MiniMax turbo?"

# ---- 2. Model dropdown: only the chosen file is loaded ----------------------------------------------------------
AUTO = "Auto (the Mode picks)"
combo, pick = nid + 1, nid + 2
c = json.loads(json.dumps(N[140])); c.update(id=combo, title="Model", pos=[30, 5480], widgets_values=[AUTO, 0, AUTO, "FL2VA", "Ref2VA", ""])
for o in c["outputs"]: o["links"] = []
m = json.loads(json.dumps(N[2])); m.update(id=pick, title="Ref2VA model? (Model: Auto = R2V, Multiframe, ControlNet)", pos=[1670, 1520],
    widgets_values=["a == 2 or (a == 0 and b >= 4 and b <= 6)"])
for o in m["outputs"]: o["links"] = []
for x in m["inputs"]: x["link"] = None
for n in (c, m): S["nodes"].append(n); N[n["id"]] = n
link(combo, 1, pick, "values.a"); link(1, 1, pick, "values.b")
link(pick, 2, 23, "switch"); link(pick, 2, 71, "switch")
# Ripple follows the dropdown too (Auto = FL2VA)
rs = nid + 5; r = json.loads(json.dumps(N[23])); r.update(id=rs, title="Ripple: FL2VA or Ref2VA", pos=[160, 7670])
for x in r["inputs"]: x["link"] = None
r["outputs"][0]["links"] = []; S["nodes"].append(r); N[rs] = r
link(157, 0, rs, "on_false"); link(159, 0, rs, "on_true"); link(pick, 2, rs, "switch"); link(rs, 0, 200, "model")
N[200]["title"] = "Ripple LoRA (on the chosen model + Pika Flex)"
N[2]["title"] = "Mode: reference inputs? (R2V, Multiframe, ControlNet)"; N[23]["title"] = "Model file: FL2VA or Ref2VA"; N[71]["title"] = "MiniMax turbo steps: 8 on FL2VA, 4 on Ref2VA"
# the dropdown on the node, right under Mode
k = next(i for i, x in enumerate(S["inputs"]) if x["name"] == "mode") + 1
for l in S["links"]:
    if l["origin_id"] == -10 and l["origin_slot"] >= k: l["origin_slot"] += 1
lid += 1; label = "Model (only this file is loaded)"
S["inputs"].insert(k, {"id": str(uuid.uuid5(uuid.NAMESPACE_URL, "h3max-model")), "name": "model", "type": "COMBO", "linkIds": [lid], "label": label, "localized_name": "model", "pos": [0, 0]})
c["inputs"][0]["link"] = lid
S["links"].append({"id": lid, "origin_id": -10, "origin_slot": k, "target_id": combo, "target_slot": 0, "type": "COMBO"})
host["inputs"].insert(k, {"label": label, "localized_name": "model", "name": "model", "type": "COMBO", "link": None, "widget": {"name": "model"}})
host["widgets_values"].insert(1, AUTO); host["size"][1] += 24
for l in w["links"]:                                                # links into the node after the new input move one slot
    if l[3] == 94 and l[4] >= k: l[4] += 1
# the turbo label follows the model now, not the mode
old, new = "MiniMax turbo LoRA (8 steps; 4 in R2V, Multiframe, ControlNet)", "MiniMax turbo LoRA (8 steps; 4 on Ref2VA)"
assert old in N[140]["widgets_values"]; N[140]["widgets_values"] = [new if v == old else v for v in N[140]["widgets_values"]]

# the FL2VA file may be missing too, as long as Ref2VA is chosen: same text -> GetItemFromList route the Ref2VA file has since v1.1.0
# (a plain dropdown is checked by ComfyUI before the run, a linked name only when that loader really runs)
get = next(l["target_id"] for l in S["links"] if l["origin_id"] == 237)
txt, item = nid + 3, nid + 4; f = N[17]["widgets_values"][0]
t = json.loads(json.dumps(N[237])); t.update(id=txt, title=f.split(".safetensors")[0], pos=[4400, 7660], widgets_values=[f])
g = json.loads(json.dumps(N[get])); g.update(id=item, pos=[N[get]["pos"][0], 7660])
for n in (t, g):
    for o in n["outputs"]: o["links"] = []
    for x in n["inputs"]: x["link"] = None
    S["nodes"].append(n); N[n["id"]] = n
fi = next(x for x in S["inputs"] if x["name"] == "fl_file"); old = next(l for l in S["links"] if l["id"] == fi["linkIds"][0])
N[17]["inputs"][old["target_slot"]]["link"] = None; old.update(target_id=txt, target_slot=0, type="STRING"); t["inputs"][0]["link"] = old["id"]
for x in [fi] + [x for x in host["inputs"] if x["name"] == "fl_file"]: x["type"] = "STRING"
link(txt, 0, item, "list"); link(item, 0, 17, "unet_name")

w["last_node_id"] = rs; w["last_link_id"] = lid; S["state"].update(lastNodeId=rs, lastLinkId=lid)
t = json.dumps(w, indent=2, ensure_ascii=False).replace("v1.1.0", "v1.2.0"); w = json.loads(t)
for n in w["nodes"]:
    f = os.path.join(H, "notes_v1_2", {"How to use": "how_to_use.md"}.get(str(n.get("title")).split(" ·")[0], "-"))
    if n["type"] == "MarkdownNote" and os.path.exists(f): n["widgets_values"] = [open(f, encoding="utf-8").read().strip()]
# every link must match both ends
G = next(s for s in w["definitions"]["subgraphs"] if any(n["id"] == 140 for n in s["nodes"])); M = {n["id"]: n for n in G["nodes"]}
for l in G["links"]:
    assert l["id"] in (G["inputs"][l["origin_slot"]]["linkIds"] if l["origin_id"] == -10 else M[l["origin_id"]]["outputs"][l["origin_slot"]]["links"]), l
    if l["target_id"] != -20: assert M[l["target_id"]]["inputs"][l["target_slot"]]["link"] == l["id"], l
json.dump(w, open(os.path.join(H, "..", B % "1.2.0"), "w", encoding="utf-8"), indent=2, ensure_ascii=False); print("ok", pick, lid)
