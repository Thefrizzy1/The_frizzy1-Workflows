"""Wrap a flat ComfyUI UI workflow into one (or a few) subgraph nodes.

Used by the H3 video build scripts (pika, singularity swap, ai-influencer). Same file layout as the
H3 Image v2 files: loaders on the left, the big node in the middle, the save nodes on the right.

wrap(w, hosts, top_layout, linear) -> new workflow dict
  w       flat UI workflow (dict)
  hosts   list of dicts:
            key       short id for uuids
            title     node title
            ids       node ids that go inside
            settings  [(node_id, widget_index, widget_input_name, name, label)]  -> widgets on the node, in this order
            names     {(origin_id, origin_slot): (name, label)}  names for plain inputs / outputs (optional)
            color     optional (color, bgcolor)
  top_layout  {node_id or host key: [x, y, w, h]}
  linear      App mode: list of (node_id or host key, input name), outputs: list of node ids
Inside a node every link from outside goes through the subgraph's input node (origin_id -10),
every link to outside through its output node (target_id -20).
"""
import copy, uuid

NS = uuid.UUID("3b8f6f0e-0f4a-4e57-9a52-7d2a51c0b1a7")


def uid(s):
    return str(uuid.uuid5(NS, s))


def wrap(w, hosts, top_layout, linear, wf_key):
    nodes = {n["id"]: n for n in w["nodes"]}
    L = [dict(zip(["id", "origin_id", "origin_slot", "target_id", "target_slot", "type"], l)) for l in w["links"]]
    where = {}
    for h in hosts:
        for i in h["ids"]:
            where[i] = h["key"]
    hid = {}
    nxt = max(nodes) + 1
    for h in hosts:
        hid[h["key"]] = nxt; nxt += 1

    # per host state
    S = {}
    for h in hosts:
        inner = [copy.deepcopy(nodes[i]) for i in h["ids"]]
        for n in inner:
            for i in n.get("inputs", []):
                i["link"] = None
            for o in n.get("outputs", []):
                o["links"] = []
        S[h["key"]] = dict(h=h, inner={n["id"]: n for n in inner}, links=[], lid=0, ins=[], outs=[],
                           host_ins=[], host_outs=[], wv=[], in_by_src={}, out_by_src={})

    def new_lid(st):
        st["lid"] += 1
        return st["lid"]

    top_nodes = {i: copy.deepcopy(n) for i, n in nodes.items() if i not in where}
    for n in top_nodes.values():
        for i in n.get("inputs", []):
            i["link"] = None
        for o in n.get("outputs", []):
            o["links"] = []
    top_links = []

    def tlink(o, os_, t, ts, typ):
        k = len(top_links) + 1
        top_links.append([k, o, os_, t, ts, typ])
        return k

    def name_for(st, src, default):
        return st["h"].get("names", {}).get(src, default)

    def host_input(st, src, typ, default_name):
        if src in st["in_by_src"]:
            return st["in_by_src"][src]
        name, label = name_for(st, src, (default_name, default_name))
        idx = len(st["ins"])
        st["ins"].append({"id": uid(wf_key + st["h"]["key"] + "in" + name), "name": name, "type": typ, "linkIds": [],
                          "label": label, "localized_name": name, "pos": [0, 0]})
        st["host_ins"].append({"label": label, "localized_name": name, "name": name, "type": typ, "link": None})
        st["in_by_src"][src] = idx
        return idx

    def host_output(st, src, typ, default_name):
        if src in st["out_by_src"]:
            return st["out_by_src"][src]
        name, label = name_for(st, src, (default_name, default_name))
        idx = len(st["outs"])
        k = new_lid(st)
        st["links"].append({"id": k, "origin_id": src[0], "origin_slot": src[1], "target_id": -20, "target_slot": idx, "type": typ})
        st["inner"][src[0]]["outputs"][src[1]]["links"].append(k)
        st["outs"].append({"id": uid(wf_key + st["h"]["key"] + "out" + name), "name": name, "type": typ, "linkIds": [k],
                           "label": label, "localized_name": name, "pos": [0, 0]})
        st["host_outs"].append({"label": label, "localized_name": name, "name": name, "type": typ, "links": []})
        st["out_by_src"][src] = idx
        return idx

    # plain inputs first, so they sit above the widgets; inputs named in `names` come in the order they are listed there
    rank = {}
    for h in hosts:
        for i, src in enumerate(h.get("names", {})):
            rank.setdefault(src, i)
    L = sorted(L, key=lambda l: (0, rank[(l["origin_id"], l["origin_slot"])]) if (l["origin_id"], l["origin_slot"]) in rank
               and l["origin_id"] not in where else (1, l["id"]))
    for l in L:
        o, t = l["origin_id"], l["target_id"]
        ho, ht = where.get(o), where.get(t)
        src = (o, l["origin_slot"])
        oname = nodes[o]["outputs"][l["origin_slot"]].get("name", "in")
        if ho is not None and ho == ht:
            st = S[ho]; k = new_lid(st)
            st["links"].append({**l, "id": k})
            st["inner"][t]["inputs"][l["target_slot"]]["link"] = k
            st["inner"][o]["outputs"][l["origin_slot"]]["links"].append(k)
            continue
        if ht is not None:                       # into a host
            st = S[ht]
            idx = host_input(st, src, l["type"], oname)
            k = new_lid(st)
            st["links"].append({"id": k, "origin_id": -10, "origin_slot": idx, "target_id": t, "target_slot": l["target_slot"], "type": l["type"]})
            st["ins"][idx]["linkIds"].append(k)
            st["inner"][t]["inputs"][l["target_slot"]]["link"] = k
        if ho is not None and ht is None:        # host -> outside node
            st = S[ho]
            oi = host_output(st, src, l["type"], oname)
            k = tlink(hid[ho], oi, t, l["target_slot"], l["type"])
            st["host_outs"][oi]["links"].append(k)
            top_nodes[t]["inputs"][l["target_slot"]]["link"] = k
        elif ho is not None and ht is not None:  # host -> other host
            so = S[ho]; oi = host_output(so, src, l["type"], oname)
            ii = S[ht]["in_by_src"][src]
            if S[ht]["host_ins"][ii]["link"] is None:
                k = tlink(hid[ho], oi, hid[ht], ii, l["type"])
                so["host_outs"][oi]["links"].append(k)
                S[ht]["host_ins"][ii]["link"] = k
        elif ho is None and ht is not None:      # outside node -> host
            ii = S[ht]["in_by_src"][src]
            if S[ht]["host_ins"][ii]["link"] is None:
                k = tlink(o, l["origin_slot"], hid[ht], ii, l["type"])
                top_nodes[o]["outputs"][l["origin_slot"]]["links"].append(k)
                S[ht]["host_ins"][ii]["link"] = k
        elif ho is None and ht is None:
            k = tlink(o, l["origin_slot"], t, l["target_slot"], l["type"])
            top_nodes[o]["outputs"][l["origin_slot"]]["links"].append(k)
            top_nodes[t]["inputs"][l["target_slot"]]["link"] = k

    # settings: inner widget -> node widget
    for h in hosts:
        st = S[h["key"]]
        for nid, widx, wname, name, label in h["settings"]:
            n = st["inner"][nid]
            inp = next((i for i in n.get("inputs", []) if i.get("widget", {}).get("name") == wname), None)
            val = n["widgets_values"][widx]
            typ = {bool: "BOOLEAN", int: "INT", float: "FLOAT", str: "STRING"}[type(val)]
            if n["type"] in ("UNETLoader", "CLIPLoader", "VAELoader", "LoraLoaderModelOnly", "CheckpointLoaderSimple",
                             "LatentUpscaleModelLoader", "UpscaleModelLoader", "ModelPatchLoader", "CustomCombo") and typ == "STRING":
                typ = "COMBO"
            if n["type"] == "PrimitiveFloat":
                typ = "FLOAT"
            if inp is None:
                inp = {"name": wname, "type": typ, "widget": {"name": wname}, "link": None}
                n.setdefault("inputs", []).append(inp)
            typ = inp.get("type", typ)
            idx = len(st["ins"]); k = new_lid(st)
            tslot = n["inputs"].index(inp)
            st["links"].append({"id": k, "origin_id": -10, "origin_slot": idx, "target_id": nid, "target_slot": tslot, "type": typ})
            inp["link"] = k
            inp.pop("label", None)
            st["ins"].append({"id": uid(wf_key + h["key"] + "set" + name), "name": name, "type": typ, "linkIds": [k],
                              "label": label, "localized_name": name, "pos": [0, 0]})
            st["host_ins"].append({"label": label, "localized_name": name, "name": name, "type": typ, "link": None,
                                   "widget": {"name": name}})
            st["wv"].append(val)

    defs, out_nodes = [], []
    for h in hosts:
        st = S[h["key"]]
        inner = list(st["inner"].values())
        groups = [g for g in w.get("groups", []) if _group_has(g, inner)]
        xs = [n["pos"][0] for n in inner]; xe = [n["pos"][0] + n["size"][0] for n in inner]
        ys = [n["pos"][1] for n in inner]
        sg_id = uid(wf_key + h["key"] + "-subgraph")
        defs.append({
            "id": sg_id, "version": 1,
            "state": {"lastGroupId": len(groups), "lastNodeId": max(st["inner"]), "lastLinkId": st["lid"], "lastRerouteId": 0},
            "revision": 0, "config": {}, "name": h["title"],
            "inputNode": {"id": -10, "bounding": [min(xs) - 420, min(ys), 160, 60 + 26 * len(st["ins"])]},
            "outputNode": {"id": -20, "bounding": [max(xe) + 120, min(ys), 160, 60 + 26 * len(st["outs"])]},
            "inputs": st["ins"], "outputs": st["outs"], "widgets": [], "nodes": inner, "groups": copy.deepcopy(groups),
            "links": st["links"], "extra": {},
        })
        models = [m for n in inner for m in n.get("properties", {}).get("models", [])]
        col = h.get("color", ("#232", "#353"))
        x, y, ww, hh = top_layout[h["key"]]
        host = {"id": hid[h["key"]], "type": sg_id, "pos": [x, y], "size": [ww, hh], "flags": {}, "order": 0,
                "mode": h.get("mode", 0), "inputs": st["host_ins"], "outputs": st["host_outs"], "title": h["title"],
                "properties": {"models": models} if models else {}, "widgets_values": st["wv"],
                "color": col[0], "bgcolor": col[1]}
        out_nodes.append(host)
    tops = []
    for i, n in top_nodes.items():
        if i in top_layout:
            x, y, ww, hh = top_layout[i]; n["pos"] = [x, y]; n["size"] = [ww, hh]
        tops.append(n)
    allnodes = tops[:]
    # hosts after the input loaders, before saves (order only matters for the canvas)
    allnodes[1:1] = []
    allnodes += out_nodes
    for o, n in enumerate(allnodes):
        n["order"] = o
    lin_in = [[hid[a] if a in hid else a, b] for a, b in linear["inputs"]]
    out = {
        "id": uid(wf_key + "-workflow"), "revision": 0, "last_node_id": max(n["id"] for n in allnodes),
        "last_link_id": len(top_links), "nodes": allnodes, "links": top_links, "groups": [],
        "definitions": {"subgraphs": defs}, "config": {},
        "extra": {"ds": {"scale": 0.6, "offset": [900, 160]},
                  "linearData": {"inputs": lin_in, "outputs": linear["outputs"]}},
        "version": 0.4,
    }
    return out, hid


def _group_has(g, inner):
    x, y, w, h = g["bounding"]
    for n in inner:
        if x <= n["pos"][0] <= x + w and y <= n["pos"][1] <= y + h:
            return True
    return False
