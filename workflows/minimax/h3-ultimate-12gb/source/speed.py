"""Speed dropdown for the MiniMax H3 Ultimate graph (v2.6.0 layout). Shared by Ultimate v2.7.0 (core nodes only:
MiniMax turbo, Pika Flex, Pika Flex Turbo, none) and the pi-H3 beta (the same plus pi-H3 4 and 2 steps, ComfyUI-piFlow).

It replaces the node's Turbo switch with one dropdown. Each choice sets up, by itself:
  - the LoRA or adapter on the H3 model the mode uses (FL2VA: T2V, I2V, Last, First + last, Extend; Ref2VA: R2V,
    Multiframe, ControlNet), plus the sigma shift that choice was trained with;
  - the schedule (steps or a fixed sigma list) and the sampler;
  - pi-H3 only: DWD Decode (pixels straight from the model) instead of the VAE decode.
Every choice sits behind lazy switches, so only its own files load. Settings come from the source workflows:
  MiniMax turbo    Ultimate v2.6.0: LightX2V turbo LoRA, 8 steps FL2VA / 4 steps Ref2VA, simple, res_multistep
  Pika Flex        Pika v2.1.0: pika_h3_flex_{fl2va,ref2va}_v1, Pika's 6-step sigma list, lcm, no extra shift
  Pika Flex Turbo  Pika v2.1.0: pika_h3_flex_turbo_4step_{fl2va,ref2va}_lite_r32, shift 6/3 (FL2VA) 12/3 (Ref2VA),
                   4 steps simple, lcm
  pi-H3 4 / 2      pi-H3 v1.2.0: pi-H3 1.5 DWD adapter (4-step / 2-step file), shift 12/3, pi-Flow schedule
                   (min 0, max_raw_t 1.0, final step 0.5), euler, DWD Decode
  none             Ultimate v2.6.0 with Turbo off: no LoRA, 20 steps simple, res_multistep
CFG is 1 (BasicGuider, no negative) for every choice, as in all the source workflows.
"""
CORE = {"cnr_id": "comfy-core", "ver": "0.47.0"}
PIFLOW = {"aux_id": "Lakonik/ComfyUI-piFlow"}
URLS = {"pika_h3_flex_fl2va_v1_bf16.safetensors": "https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/",
        "pika_h3_flex_ref2va_v1_bf16.safetensors": "https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/",
        "pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors": "https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/",
        "pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors": "https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/"}
HF_PI = "https://huggingface.co/Lakonik/pi-H3/resolve/main/"
PIKA_SIGMAS = "1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0"

LABEL = {
    "turbo": "MiniMax turbo LoRA (8 steps; 4 in R2V, Multiframe, ControlNet)",
    "pika": "Pika Flex (6 steps)",
    "pikat": "Pika Flex Turbo (4 steps)",
    "pi4": "pi-H3 4 steps (needs ComfyUI-piFlow)",
    "pi2": "pi-H3 2 steps (needs ComfyUI-piFlow)",
    "none": "None (20 steps, slow)",
}
FILES = {  # key: (FL2VA file, Ref2VA file)
    "pika": ("pika_h3_flex_fl2va_v1_bf16.safetensors", "pika_h3_flex_ref2va_v1_bf16.safetensors"),
    "pikat": ("pika_h3_flex_turbo_4step_fl2va_lite_r32.safetensors", "pika_h3_flex_turbo_4step_ref2va_lite_r32.safetensors"),
    "pi4": ("pi_h3_1_5_4step_dwd_adapter_int8_convrot.safetensors",) * 2,
    "pi2": ("pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors",) * 2,
}


def model_entry(name):
    return {"name": name, "url": (HF_PI if name.startswith("pi_h3") else URLS[name]) + name, "directory": "loras"}


def I(name, typ, widget=False, optional=False):
    d = {"localized_name": name, "name": name, "type": typ, "link": None}
    if widget:
        d["widget"] = {"name": name}
    if optional:
        d["shape"] = 7
    return d


def O(name, typ):
    return {"localized_name": name, "name": name, "type": typ, "links": []}


def add_speed(w, g, keys, default, Y):
    """keys: the choices in dropdown order (from LABEL). default: the key picked when the workflow opens.
    Y: top of the new group inside the node. Returns the dropdown's labels."""
    s = g.s

    def add(typ, title, pos, size, ins, outs, wv=None, props=CORE, models=None):
        k = g.add(typ, title, pos, ins, outs, wv, size)
        g.N[k]["properties"].update(props)
        if models:
            g.N[k]["properties"]["models"] = models
        return k

    def switch(title, pos, on_false, on_true, cond, typ="*"):
        k = add("ComfySwitchNode", title, pos, (300, 78),
                [I("on_false", "*", optional=True), I("on_true", "*", optional=True), I("switch", "BOOLEAN", widget=True)],
                [O("output", "*")], [False])
        g.link(on_false[0], on_false[1], k, "on_false", typ)
        g.link(on_true[0], on_true[1], k, "on_true", typ)
        g.link(cond, "BOOL", k, "switch", "BOOLEAN")
        return k

    labels = [LABEL[k] for k in keys]
    idx = {k: i for i, k in enumerate(keys)}
    # ---- the dropdown (replaces the Turbo switch; node 8 goes)
    combo = add("CustomCombo", "Speed", (30, Y), (320, 230), [I("choice", "COMBO", True)],
                [O("STRING", "STRING"), {"localized_name": "INDEX", "name": "INDEX", "type": "INT", "links": []}],
                [LABEL[default], idx[default]] + labels + [""])
    g.remove_widget("turbo")
    g.add_widget("speed", "Speed (LoRA / adapter, steps)", "COMBO", LABEL[default], combo, "choice", after="megapixels",
                 wkey="speed")
    conds = {}

    def cond(ks, x, y):
        ks = [k for k in ks if k in idx]
        expr = " or ".join(f"a == {idx[k]}" for k in ks)
        if expr not in conds:
            m = g.math(f"Speed: {' / '.join(ks)}?", expr, (x, y))
            g.N[m]["properties"].update(CORE)
            g.link(combo, "INDEX", m, "values.a", "INT")
            conds[expr] = m
        return conds[expr]

    # ---- 1. the H3 model with the choice's LoRA / adapter (+ its shift), per base model
    def drop(nid):
        for i in g.N[nid].get("inputs", []):
            if i.get("link") is not None:
                g.unlink_in(nid, i["name"])
        assert not any(o.get("links") for o in g.N[nid].get("outputs", [])), nid
        s["nodes"] = [n for n in s["nodes"] if n["id"] != nid]
        g.N.pop(nid)

    if "turbo" in idx:
        turbo_c = cond(["turbo"], 400, Y)
        for t in (21, 22, 73):                                 # MiniMax turbo LoRA on/off + its step count
            g.link(turbo_c, "BOOL", t, "switch", "BOOLEAN")
        g.N[21]["title"] = "FL2VA: MiniMax turbo LoRA or none"
        g.N[22]["title"] = "Ref2VA: MiniMax turbo LoRA or none"
    else:                                                      # no MiniMax turbo choice: its LoRA loaders go
        for t in (21, 22, 73):
            g.unlink_in(t, "switch")
            g.N[t]["widgets_values"] = [False]
        for t in (21, 22):
            g.unlink_in(t, "on_true")
        drop(19)
        drop(20)
        g.N[21]["title"] = "FL2VA model (no LoRA)"
        g.N[22]["title"] = "Ref2VA model (no LoRA)"
        props = g.host.get("properties", {})
        props["models"] = [m for m in props.get("models", []) if "_turbo_" not in m["name"] or m["name"].startswith("pika")]
    if 8 in g.N:                                               # the old Turbo primitive has no inputs or outputs left
        drop(8)
    chain = {0: (21, "output"), 1: (22, "output")}
    x = 900
    for k in keys:
        if k in ("turbo", "none"):
            continue
        c = cond([k], 400, Y + 160 + 150 * len(conds))
        for b, (base, nm, shift) in enumerate(((17, "FL2VA", (6.0, 3.0)), (18, "Ref2VA", (12.0, 3.0)))):
            yy = Y + 300 * b
            f = FILES[k][b]
            if k in ("pi4", "pi2"):
                m = add("Load LakonLab Adapter", f"{nm}: {LABEL[k].split(' (')[0]} adapter (1.5 DWD)", (x, yy), (420, 110),
                        [I("model", "MODEL"), I("adapter_name", "COMBO", True), I("adapter_strength", "FLOAT", True)],
                        [O("MODEL", "MODEL")], [f, 1.0], props=PIFLOW, models=[model_entry(f)])
                sh = (12.0, 3.0)
            else:
                m = add("LoraLoaderModelOnly", f"{nm}: {LABEL[k]} LoRA", (x, yy), (420, 110),
                        [I("model", "MODEL"), I("lora_name", "COMBO", True), I("strength_model", "FLOAT", True)],
                        [O("MODEL", "MODEL")], [f, 1.0], models=[model_entry(f)])
                sh = shift if k == "pikat" else None
            g.link(base, "MODEL", m, "model", "MODEL")
            last = m
            if sh:
                last = add("MiniMaxH3SigmaShift", f"{nm}: shift video {sh[0]:g} / audio {sh[1]:g}", (x, yy + 150), (420, 100),
                           [I("model", "MODEL"), I("shift_video", "FLOAT", True), I("shift_audio", "FLOAT", True)],
                           [O("MODEL", "MODEL")], list(sh))
                g.link(m, "MODEL", last, "model", "MODEL")
            chain[b] = (switch(f"{nm}: {LABEL[k].split(' (')[0]}?", (x + 460, yy), chain[b], (last, "MODEL"), c, "MODEL"),
                        "output")
        x += 940
    g.link(chain[0][0], chain[0][1], 23, "on_false", "MODEL")  # 23 = FL2VA or Ref2VA by mode
    g.link(chain[1][0], chain[1][1], 23, "on_true", "MODEL")

    # ---- 2. schedule + sampler
    Y2 = Y + 700
    sig, smp = (76, "SIGMAS"), (75, "SAMPLER")
    lcm = euler = None
    for j, k in enumerate(keys):
        if k in ("turbo", "none"):
            continue
        c = cond([k], 400, Y + 160 + 150 * len(conds))
        xx = 30 + 460 * j
        if k == "pika":
            n = add("ManualSigmas", "Pika 6-step sigma list (official)", (xx, Y2), (420, 100), [I("sigmas", "STRING", True)],
                    [O("SIGMAS", "SIGMAS")], [PIKA_SIGMAS])
        elif k == "pikat":
            n = add("BasicScheduler", "Pika Flex Turbo: 4 steps, simple", (xx, Y2), (420, 110),
                    [I("model", "MODEL"), I("scheduler", "COMBO", True), I("steps", "INT", True), I("denoise", "FLOAT", True)],
                    [O("SIGMAS", "SIGMAS")], ["simple", 4, 1.0])
            g.link(37, "output", n, "model", "MODEL")
        else:
            n = add("pi-Flow Scheduler", f"pi-Flow schedule, {k[2]} steps (max_raw_t 1.0, final step 0.5)", (xx, Y2),
                    (420, 160), [I("model", "MODEL"), I("steps", "INT", True), I("min_raw_t", "FLOAT", True),
                                 I("max_raw_t", "FLOAT", True), I("final_step_size_scale", "FLOAT", True)],
                    [O("SIGMAS", "SIGMAS")], [int(k[2]), 0.0, 1.0, 0.5], props=PIFLOW)
            g.link(37, "output", n, "model", "MODEL")
        sig = (switch(f"Schedule: {LABEL[k].split(' (')[0]}?", (xx, Y2 + 200), sig, (n, "SIGMAS"), c, "SIGMAS"), "output")
    pk = [k for k in keys if k in ("pika", "pikat")]
    if pk:
        lcm = add("KSamplerSelect", "Sampler lcm (Pika)", (30, Y2 + 340), (300, 60), [I("sampler_name", "COMBO", True)],
                  [O("SAMPLER", "SAMPLER")], ["lcm"])
        smp = (switch("Sampler: lcm for Pika?", (370, Y2 + 340), smp, (lcm, "SAMPLER"), cond(pk, 400, Y + 160 + 150 * len(conds)),
                      "SAMPLER"), "output")
    pis = [k for k in keys if k.startswith("pi") and k[2:].isdigit()]
    if pis:
        pic = cond(pis, 400, Y + 160 + 150 * len(conds))
        euler = add("KSamplerSelect", "Sampler euler (pi-H3)", (730, Y2 + 340), (300, 60), [I("sampler_name", "COMBO", True)],
                    [O("SAMPLER", "SAMPLER")], ["euler"])
        smp = (switch("Sampler: euler for pi-H3?", (1070, Y2 + 340), smp, (euler, "SAMPLER"), pic, "SAMPLER"), "output")
        # ---- 3. decode: DWD pixels for pi-H3, the VAE otherwise
        dwd = add("DWD Decode", "DWD: pixels straight from the model (pi-H3, no VAE decode)", (1470, Y2 + 340), (420, 80),
                  [I("samples", "LATENT")], [O("IMAGE", "IMAGE")], None, props=PIFLOW)
        g.link(78, 0, dwd, "samples", "LATENT")
        dec = switch("Frames: VAE decode, or DWD for pi-H3", (1930, Y2 + 340), (79, "IMAGE"), (dwd, "IMAGE"), pic, "IMAGE")
        for t, tn in ((127, "images"), (129, "images"), (131, "on_false")):
            g.link(dec, "output", t, tn, "IMAGE")
    g.link(sig[0], sig[1], 78, "sigmas", "SIGMAS")
    g.link(smp[0], smp[1], 78, "sampler", "SAMPLER")

    # ---- the new files in the node's model list (download links in the missing-models dialog)
    props = g.host.setdefault("properties", {})
    have = {m["name"] for m in props.get("models", [])}
    for k in keys:
        for f in FILES.get(k, ()):
            if f not in have:
                props.setdefault("models", []).append(model_entry(f))
                have.add(f)
    gid = s["state"]["lastGroupId"]
    s["groups"].append({"id": gid + 1, "title": "Speed: the dropdown picks the LoRA / adapter, its shift, schedule, sampler"
                        + (" and decode" if pis else ""), "bounding": [0, Y - 60, max(x, 2400), 1200], "color": "#a1309b",
                        "font_size": 24, "flags": {}})
    s["state"]["lastGroupId"] = gid + 1
    lin = w.get("extra", {}).get("linearData")
    if lin:
        lin["inputs"] = [[a, ("speed" if b == "turbo" else b)] for a, b in lin["inputs"]]
    g.check()
    return labels
