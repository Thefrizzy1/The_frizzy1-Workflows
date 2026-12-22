"""Make the second settings copy in a workflow file ("widgets_values_named") match the real one ("widgets_values").
ComfyUI 0.49 reads the named copy first, 0.47 ignores it, so an old named copy opens with old settings on the newest ComfyUI.
Nothing else in the file changes, except the version in the note text and titles.

    python scripts/match_named.py <old.json> <new.json> [old version] [new version]"""
import copy, json, os, sys


def all_nodes(d):
    return list(d["nodes"]) + [n for s in (d.get("definitions") or {}).get("subgraphs", []) for n in s["nodes"]]


def match(d):
    """returns [(node id, type, title, setting, old, new)]"""
    out, own = [], {s["id"] for s in (d.get("definitions") or {}).get("subgraphs", [])}
    for n in all_nodes(d):
        named, vals = n.get("widgets_values_named"), n.get("widgets_values")
        if not named or not isinstance(vals, list) or list(named.values()) == vals:
            continue
        keys = list(named)
        if n["type"] in own:  # the one-node workflows: the settings are its inputs that have a box on the node
            keys = [i["name"] for i in n["inputs"] if i.get("widget")]
        elif n["type"] == "CustomCombo":
            keys = ["choice", "index"] + [f"option{i}" for i in range(1, len(vals) - 1)]
        assert len(keys) == len(vals), (n["id"], n["type"], keys, vals)
        new = dict(zip(keys, vals))
        out += [(n["id"], n["type"], n.get("title"), k, named.get(k), v) for k, v in new.items() if k not in named or named[k] != v]
        out += [(n["id"], n["type"], n.get("title"), k, v, None) for k, v in named.items() if k not in new]
        n["widgets_values_named"] = new
    return out


def bare(d, notes=True):
    d = copy.deepcopy(d)
    for n in all_nodes(d):
        n.pop("widgets_values_named", None)
        if "Note" in n["type"]:
            n.pop("widgets_values"); n.pop("title", None)
    return d


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    assert not os.path.exists(dst), "already there: " + dst
    raw = open(src, encoding="utf-8").read()
    d = json.loads(raw); before = copy.deepcopy(d)
    if len(sys.argv) > 4:
        a, b = sys.argv[3:5]
        for n in all_nodes(d):
            if "Note" in n["type"]:
                if n.get("title"): n["title"] = n["title"].replace("How to use · v" + a, "How to use · v" + b)
                t = n["widgets_values"][0]
                i = t.find("\n") if "\n" in t else len(t)
                n["widgets_values"][0] = t[:i].replace("v" + a, "v" + b) + t[i:]  # only the heading
    for c in match(d):
        print("  ", c[0], c[1][:22], "|", c[3], "|", str(c[4])[:70].replace("\n", " "), "->", str(c[5])[:70].replace("\n", " "))
    assert bare(d) == bare(before)
    nl = raw.lstrip()[1:2] == "\n"
    json.dump(d, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, **({"indent": len(raw.split("\n")[1]) - len(raw.split("\n")[1].lstrip())} if nl else {"separators": (",", ":")}))
