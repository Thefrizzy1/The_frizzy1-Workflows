"""Shared helpers for the H3 video point releases: swap a model file everywhere it is named in a one-node workflow
(host widget value, inner loader, the models list with its download link), and set App mode."""


def swap_file(w, old, new, url):
    n_hits = 0

    def fix_models(props):
        nonlocal n_hits
        for m in (props or {}).get("models", []) or []:
            if m.get("name") == old:
                m["name"] = new; m["url"] = url; n_hits += 1

    def fix_node(n):
        nonlocal n_hits
        wv = n.get("widgets_values")
        if isinstance(wv, list):
            for i, v in enumerate(wv):
                if v == old:
                    wv[i] = new; n_hits += 1
        fix_models(n.get("properties"))

    for n in w["nodes"]:
        fix_node(n)
    for s in w.get("definitions", {}).get("subgraphs", []):
        for n in s["nodes"]:
            fix_node(n)
    return n_hits


def set_note(w, startswith, title, text):
    for n in w["nodes"]:
        if n["type"] == "MarkdownNote" and n.get("title", "").startswith(startswith):
            n["title"] = title
            n["widgets_values"] = [text]
            return True
    raise KeyError(startswith)


def note_text(w, startswith):
    for n in w["nodes"]:
        if n["type"] == "MarkdownNote" and n.get("title", "").startswith(startswith):
            return n["widgets_values"][0]
    raise KeyError(startswith)
