"""v1.3.0 -> v1.3.1: the model file fields on the Max node are dropdowns again.
Each field now feeds two nodes: an unconnected loader (gives the dropdown its list; muted, so ComfyUI never runs or checks it)
and the text node that was already there (passes the name on, so a file you don't have only matters when it is used)."""
import json, os, sys, uuid, copy
H = os.path.dirname(os.path.abspath(__file__)); B = "The_frizzy1_minimax-h3-ultimate-max-12gb_v%s.json"
src = os.path.join(H, B % "1.3.0"); src = src if os.path.exists(src) else os.path.join(H, "..", B % "1.3.0")
w = json.load(open(src, encoding="utf-8"))
s = next(x for x in w["definitions"]["subgraphs"] if any(n["id"] == 301 for n in x["nodes"]))
N = {n["id"]: n for n in s["nodes"]}; host = next(n for n in w["nodes"] if n["type"] == s["id"])
hw = [i["name"] for i in host["inputs"] if "widget" in i]
nid, lid = max(N), max(l["id"] for l in s["links"])
# field -> (real loader to copy, its file widget)
F = {"fl_file": (17, "unet_name"), "ref_file": (18, "unet_name"), "vsr_file": (125, "unet_name"), "vsr_vae": (126, "vae_name"),
     "ripple_lora": (None, "lora_name"), "interp_file": (134, "model_name")}
for f, (ld, wn) in F.items():
    slot = next(i for i, x in enumerate(s["inputs"]) if x["name"] == f); inp = s["inputs"][slot]
    ol = next(l for l in s["links"] if l["id"] == inp["linkIds"][0]); p = N[ol["target_id"]]; assert p["type"] == "PrimitiveString"
    n = copy.deepcopy(N[ld or 38]); nid += 1; lid += 1
    val = host["widgets_values"][hw.index(f)]
    n.update(id=nid, pos=[p["pos"][0], p["pos"][1] + 96], flags={"collapsed": True}, mode=2, color=p.get("color"), bgcolor=p.get("bgcolor"),
             title="File list for " + inp["label"].split(" (")[0] + " (not used)", order=0)
    n["properties"]["models"] = []
    for i, x in enumerate(n["inputs"]): x["link"] = lid if x["name"] == wn else None
    for o in n["outputs"]: o["links"] = []
    n["widgets_values"][0] = val
    ts = next(i for i, x in enumerate(n["inputs"]) if x["name"] == wn)
    s["nodes"].append(n); s["links"].append(dict(id=lid, origin_id=-10, origin_slot=slot, target_id=nid, target_slot=ts, type="COMBO"))
    inp["type"] = "COMBO"; inp["linkIds"] = [lid] + inp["linkIds"]; ol["type"] = "COMBO"
    next(i for i in host["inputs"] if i["name"] == f)["type"] = "COMBO"
s["state"]["lastNodeId"] = nid; s["state"]["lastLinkId"] = lid
for n in w["nodes"] + s["nodes"]:
    if n["type"] in ("Note", "MarkdownNote"):
        n["widgets_values"] = [v.replace("v1.3.0", "v1.3.1").replace("type its name at", "pick it at") if isinstance(v, str) else v for v in n["widgets_values"]]
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, "..", B % "1.3.1")
json.dump(w, open(out, "w", encoding="utf-8"), indent=2, ensure_ascii=False); print("ok", out)
