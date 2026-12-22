"""Does the slimmed inside do the same as before? Follows every Mode x Model x Speed x Upscale (x sparse x interpolation x Extend sound) through both
files without rendering: switches and expressions are worked out, only what really runs is compared (nodes, settings, files, order).
usage: BEFORE_SLIM=old.json python make_v1_3.py ; python check_slim.py old.json new.json"""
import itertools, json, math, sys
F = {k: getattr(math, k) for k in ("sqrt", "ceil", "floor")} | {"max": max, "min": min, "round": round, "int": int}
class W:
    def __init__(s, path):
        s.w = json.load(open(path, encoding="utf-8")); s.defs = {g["id"]: g for g in s.w["definitions"]["subgraphs"]}
        s.ix = {k: ({n["id"]: n for n in g["nodes"]}, {l["id"]: l for l in g["links"]}) for k, g in s.defs.items()}
        s.host = next(n for n in s.w["nodes"] if n["id"] == 94); s.g = s.defs[s.host["type"]]
        names = [x["name"] for x in s.host["inputs"] if "widget" in x]; s.base = dict(zip(names, s.host["widgets_values"]))
    def combo(s, i): n = s.ix[s.g["id"]][0][i]; return [o for o in n["widgets_values"][2:] if o]
    def run(s, **set_):
        s.vals = s.base | set_; s.memo = {}
        l = s.g["outputs"][0]["linkIds"][0]; return s.link(s.g["id"], (), l)
    def link(s, gid, path, lid):
        l = s.ix[gid][1][lid]; a, o = l["origin_id"], l["origin_slot"]
        if a == -10:
            name = s.defs[gid]["inputs"][o]["name"]
            if not path: return s.vals.get(name, ("INPUT", name))
            pg, pn, pp = path[-1]; n = s.ix[pg][0][pn]; return s.inp(pg, pp, n, name)
        key = (gid, tuple((x[0], x[1]) for x in path), a, o)
        if key not in s.memo: s.memo[key] = s.node(gid, path, a, o)
        return s.memo[key]
    def inp(s, gid, path, n, name):
        x = next((x for x in n["inputs"] if x["name"] == name), None)
        if x is None: return None
        if x.get("link") is not None: return s.link(gid, path, x["link"])
        if "widget" in x:
            v = n.get("widgets_values") or []; k = [y["name"] for y in n["inputs"] if "widget" in y].index(name)
            if n["type"] in s.defs: return v[k] if k < len(v) else None
            seen = 0                                                                    # a seed has one extra value (fixed / randomize)
            for y in [y["name"] for y in n["inputs"] if "widget" in y]:
                if y == name: return v[seen] if seen < len(v) else None
                seen += 1
                if seen < len(v) and v[seen] in ("fixed", "randomize", "increment", "decrement"): seen += 1
        return None
    def node(s, gid, path, i, o):
        n = s.ix[gid][0][i]; t = n["type"]; I = lambda k: s.inp(gid, path, n, k)
        if t in s.defs:
            d = s.defs[t]; return s.link(t, path + ((gid, i, path),), d["outputs"][o]["linkIds"][0])
        if t == "ComfySwitchNode":
            c = I("switch"); assert isinstance(c, (bool, int)), (i, c); return I("on_true" if c else "on_false")
        if t == "CustomCombo":
            ch = I("choice"); return ch if o == 0 else [x for x in n["widgets_values"][2:]].index(ch)
        if t == "StringCompare": return I("string_a") == n["widgets_values"][1]
        if t in ("PrimitiveString", "PrimitiveStringMultiline", "PrimitiveInt", "PrimitiveFloat", "PrimitiveBoolean"): return I("value")
        if t == "GetItemFromList": return I("list")
        if t == "ComfyMathExpression":
            e = n["widgets_values"][0]; a = {x["name"].split(".")[-1]: I(x["name"]) for x in n["inputs"] if x["name"].startswith("values.") and x.get("link") is not None}
            if any(isinstance(v, tuple) for v in a.values()): return ("EXPR", e, tuple(sorted(a.items(), key=str)))
            r = eval(e, {"__builtins__": {}}, F | a); return [float(r), int(r), bool(r)][o]
        args = {x["name"]: I(x["name"]) for x in n["inputs"]}
        if t == "MiniMaxH3SigmaShift" and (args["shift_video"], args["shift_audio"]) == (12, 3): return args["model"]   # 12 / 3 is H3's own shift (supported_models.py)
        v = [x for x in (n.get("widgets_values") or []) if x not in ("fixed", "randomize")]; k = [x["name"] for x in n["inputs"] if "widget" in x]
        wv = () if len(v) == len(k) else tuple(map(str, v))                             # settings without an input of their own
        if wv and any(x.get("link") is not None for x in n["inputs"] if "widget" in x): s.odd = getattr(s, "odd", set()) | {(i, t, len(v), len(k))}
        return (t, o, tuple(sorted(((k, v) for k, v in args.items() if v is not None), key=str)), wv)
def types(t, out):
    if isinstance(t, tuple):
        if t and isinstance(t[0], str) and len(t) == 4: out.add(t[0])
        for x in t: types(x, out)
    return out
if __name__ == "__main__":
    A, B = W(sys.argv[1]), W(sys.argv[2]); bad = n = 0
    for mode, model, speed, up, sp, it, ea in itertools.product(A.combo(1), A.combo(301), A.combo(140), A.combo(104), (False, True), (False, True), (False, True)):
        if (sp or it) and up != A.combo(104)[2] or (not ea and not mode.startswith("Extend")): continue
        k = dict(mode=mode, model=model, speed=speed, full_hd=up, sparse=sp, interp=it, ext_audio=ea); n += 1
        a, b = A.run(**k), B.run(**k, better_sound=False)
        if a != b:
            bad += 1
            if bad <= 4:
                print("DIFFERENT", k)
                def diff(x, y, d=0):
                    if x == y: return
                    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y) and x and (x[0] == y[0] or d and not isinstance(x[0], str)):
                        for p, q in zip(x, y): diff(p, q, d + 1)
                    else: print("   old", str(x)[:230]); print("   new", str(y)[:230])
                diff(a, b)
    print(n, "combinations checked,", bad, "different")
    print("settings the check can't name:", getattr(A, "odd", None), getattr(B, "odd", None))
    t = B.run(mode=A.combo(1)[0], speed=A.combo(140)[2], full_hd=A.combo(104)[2], better_sound=True); print("runs with better sound:", sorted(types(t, set())))
