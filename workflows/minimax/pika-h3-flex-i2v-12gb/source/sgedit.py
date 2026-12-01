"""Small helpers to edit a subgraph (one-node) ComfyUI workflow in place. Used by the H3 video build scripts.
SG(w, sg_index) wraps one subgraph and its host node on the top level.
"""
import uuid

NS = uuid.UUID("9a1c3e55-2b47-4f0e-8c61-0d7e3f2a4b19")


def wi(name, typ, link=None):
    return {"localized_name": name, "name": name, "type": typ, "widget": {"name": name}, "link": link}


def ii(name, typ, shape=None):
    d = {"localized_name": name, "name": name, "type": typ, "link": None}
    if shape:
        d["shape"] = shape
    return d


def oo(name, typ):
    return {"localized_name": name, "name": name, "type": typ, "links": []}


MATH_IN = [ii("values.a", "FLOAT,INT,BOOLEAN"), ii("values.b", "FLOAT,INT,BOOLEAN", 7), ii("values.c", "FLOAT,INT,BOOLEAN", 7),
           ii("values.d", "FLOAT,INT,BOOLEAN", 7)]


class SG:
    def __init__(self, w, idx=None, name=None):
        self.w = w
        subs = w["definitions"]["subgraphs"]
        self.s = subs[idx] if idx is not None else next(s for s in subs if s["name"] == name)
        self.N = {n["id"]: n for n in self.s["nodes"]}
        self.host = next(n for n in w["nodes"] if n["type"] == self.s["id"])

    # ---- inner graph
    def nid(self):
        k = max(self.N) + 1
        self.s["state"]["lastNodeId"] = max(self.s["state"].get("lastNodeId", 0), k)
        return k

    def add(self, typ, title, pos, inputs, outputs, wv=None, size=(320, 100), mode=0):
        import copy
        k = self.nid()
        n = {"id": k, "type": typ, "pos": list(pos), "size": list(size), "flags": {}, "order": 0, "mode": mode,
             "inputs": copy.deepcopy(inputs), "outputs": copy.deepcopy(outputs), "properties": {"Node name for S&R": typ}}
        if title:
            n["title"] = title
        if wv is not None:
            n["widgets_values"] = wv
        self.s["nodes"].append(n)
        self.N[k] = n
        return k

    def math(self, title, expr, pos):
        return self.add("ComfyMathExpression", title, pos, MATH_IN + [wi("expression", "STRING")],
                        [oo("FLOAT", "FLOAT"), oo("INT", "INT"), oo("BOOL", "BOOLEAN")], [expr], (420, 140))

    def lid(self):
        self.s["state"]["lastLinkId"] += 1
        return self.s["state"]["lastLinkId"]

    def slot(self, nid, name):
        return next(i for i, x in enumerate(self.N[nid]["inputs"]) if x["name"] == name)

    def oslot(self, nid, name):
        if isinstance(name, int):
            return name
        return next(i for i, x in enumerate(self.N[nid]["outputs"]) if x["name"] == name)

    def unlink_in(self, t, tname):
        ts = self.slot(t, tname)
        k = self.N[t]["inputs"][ts]["link"]
        if k is None:
            return
        for l in list(self.s["links"]):
            if l["id"] == k:
                self.s["links"].remove(l)
                if l["origin_id"] == -10:
                    self.s["inputs"][l["origin_slot"]]["linkIds"].remove(k)
                else:
                    o = self.N[l["origin_id"]]["outputs"][l["origin_slot"]]
                    o["links"] = [x for x in (o.get("links") or []) if x != k]
        self.N[t]["inputs"][ts]["link"] = None

    def link(self, o, oname, t, tname, typ):
        self.unlink_in(t, tname)
        ts = self.slot(t, tname)
        k = self.lid()
        if o == -10:
            os_ = next(i for i, x in enumerate(self.s["inputs"]) if x["name"] == oname)
            self.s["inputs"][os_]["linkIds"].append(k)
        else:
            os_ = self.oslot(o, oname)
            out = self.N[o]["outputs"][os_]
            out["links"] = (out.get("links") or []) + [k]
        self.s["links"].append({"id": k, "origin_id": o, "origin_slot": os_, "target_id": t, "target_slot": ts, "type": typ})
        self.N[t]["inputs"][ts]["link"] = k
        return k

    # ---- node widgets (subgraph inputs that show as widgets on the host)
    def _shift(self, at, by):
        for l in self.s["links"]:
            if l["origin_id"] == -10 and l["origin_slot"] >= at:
                l["origin_slot"] += by

    def add_widget(self, name, label, typ, value, target, tname, after=None, wkey=""):
        """New widget on the host, wired to target.tname inside. Inserted after the widget `after` (or at the end)."""
        names = [i["name"] for i in self.s["inputs"]]
        at = names.index(after) + 1 if after else len(names)
        self._shift(at, 1)
        self.s["inputs"].insert(at, {"id": str(uuid.uuid5(NS, self.s["id"] + name + wkey)), "name": name, "type": typ,
                                     "linkIds": [], "label": label, "localized_name": name, "pos": [0, 0]})
        hin = {"label": label, "localized_name": name, "name": name, "type": typ, "link": None, "widget": {"name": name}}
        # host inputs mirror subgraph inputs one to one
        self.host["inputs"].insert(at, hin)
        self._rebuild_wv(insert=(name, value))
        for t, tn in ([(target, tname)] if not isinstance(target, list) else target):
            self.link(-10, name, t, tn, typ)

    def remove_widget(self, name):
        names = [i["name"] for i in self.s["inputs"]]
        at = names.index(name)
        for k in list(self.s["inputs"][at]["linkIds"]):
            l = next(l for l in self.s["links"] if l["id"] == k)
            self.unlink_in(l["target_id"], self.N[l["target_id"]]["inputs"][l["target_slot"]]["name"])
        wnames = [i["name"] for i in self.host["inputs"] if "widget" in i]
        vals = self.host["widgets_values"]
        if name in wnames:
            del vals[wnames.index(name)]
        del self.s["inputs"][at]
        del self.host["inputs"][at]
        self._shift(at + 1, -1)

    def relabel(self, name, label):
        for x in self.s["inputs"]:
            if x["name"] == name:
                x["label"] = label
        for x in self.host["inputs"]:
            if x["name"] == name:
                x["label"] = label

    def set_value(self, name, value):
        wnames = [i["name"] for i in self.host["inputs"] if "widget" in i]
        self.host["widgets_values"][wnames.index(name)] = value

    def value(self, name):
        wnames = [i["name"] for i in self.host["inputs"] if "widget" in i]
        return self.host["widgets_values"][wnames.index(name)]

    def _rebuild_wv(self, insert):
        name, value = insert
        wnames = [i["name"] for i in self.host["inputs"] if "widget" in i]
        self.host["widgets_values"].insert(wnames.index(name), value)

    def widget_names(self):
        return [i["name"] for i in self.host["inputs"] if "widget" in i]

    def check(self):
        """Basic consistency: host inputs == subgraph inputs, widget count == values, links point to real slots."""
        assert [i["name"] for i in self.host["inputs"]] == [i["name"] for i in self.s["inputs"]], "host/sg inputs differ"
        assert len(self.widget_names()) == len(self.host["widgets_values"]), (self.widget_names(), self.host["widgets_values"])
        ids = {l["id"] for l in self.s["links"]}
        for l in self.s["links"]:
            if l["origin_id"] == -10:
                assert l["id"] in self.s["inputs"][l["origin_slot"]]["linkIds"], l
            else:
                assert l["id"] in (self.N[l["origin_id"]]["outputs"][l["origin_slot"]].get("links") or []), l
            if l["target_id"] != -20:
                assert self.N[l["target_id"]]["inputs"][l["target_slot"]]["link"] == l["id"], l
        for i in self.s["inputs"]:
            for k in i["linkIds"]:
                assert k in ids, (i["name"], k)
        return True
