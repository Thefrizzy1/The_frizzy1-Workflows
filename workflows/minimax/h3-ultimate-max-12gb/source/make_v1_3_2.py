"""v1.3.1 -> v1.3.2: the notes (text, titles, note boxes) and two old values that ComfyUI 0.49 read. Same nodes, settings and links.
usage: python make_v1_3_2.py [in.json out.json version]   (also used for the notes of the v1.4.0 test file)"""
import json, os, sys, copy, re
H = os.path.dirname(os.path.abspath(__file__)); B = "The_frizzy1_minimax-h3-ultimate-max-12gb_v%s.json"
src, out, ver = sys.argv[1:4] if len(sys.argv) > 3 else (os.path.join(H, "..", B % "1.3.1"), os.path.join(H, "..", B % "1.3.2"), "1.3.2")
assert not os.path.exists(out), "already there: " + out
if not os.path.exists(src): src = os.path.join(H, B % "1.3.1")
w = json.load(open(src, encoding="utf-8")); old = copy.deepcopy(w); N = {n["id"]: n for n in w["nodes"]}
def sub(t, a, b): assert t.count(a) == 1, (t.count(a), a); return t.replace(a, b)

# --- How to use
t = N[95]["widgets_values"][0]
t = re.sub(r"(## How to use - MiniMax H3 Ultimate Max) v[\d.]+", r"\1 v" + ver, t)
i, j = t.index("**First time:**"), t.index("### How it opens") if "### New: Loop" not in t else t.index("### New: Loop")
t = t[:i] + """### First time
1. **Update ComfyUI** to 0.47 or newer.
2. **Install the three node packs** from the **Downloads** note (below this one).
3. **Download the six files marked "Always"** in the same note and put each one in the folder in its row.
4. **Restart ComfyUI**, open this workflow again and press **Run**.

""" + t[j:]
t = sub(t, "- A red model box you don't need: point it at any file you have in that folder. It never loads unless your settings use it.\n",
"""- ComfyUI can warn about missing models when you open this. If you have the files for your settings, close the warning and press **Run**.
- **"not found", but you do have the file?** It has to be directly in the folder, not in a folder inside it, with the same name as in the Downloads note. Then press **R**.
- **MiniMax turbo** prints red lines with "ERROR lora ... adaln_proj" in the black ComfyUI window. The clip still gets made. ComfyUI skips a part of that LoRA, because it was made for the big H3 file and not for the smaller one used here.
""")
t = t.replace("Less prompts than clips", "Fewer prompts than clips")
how = t

# --- Downloads: one table, full folders
rows = re.findall(r"^\| (.+?) \| `(\w+)/` \| (\[.+?\]\(\S+?\)) \| (.+?) \|$", N[96]["widgets_values"][0], re.M); assert len(rows) == 22, len(rows)
U = {  # file name start -> when you need it
 "minimax_h3_fl2va_pruned_int8": "**Always**: the H3 model (FL2VA)", "qwen3vl": "**Always**: reads your prompt", "minimax_h3_video_vae": "**Always**: makes the picture",
 "minimax_h3_audio_vae": "**Always**: makes the sound", "steppe": "**Always**: Upscale Steppe 2x, on when you open it", "pi_h3_1_5_4step": "**Always**: Speed pi-H3 4 steps, on when you open it",
 "minimax_h3_fl2v_turbo": "Speed **MiniMax turbo**, with the FL2VA model", "minimax_h3_ref2v_turbo": "Speed **MiniMax turbo**, with the Ref2VA model", "pi_h3_1_5_2step": "Speed **pi-H3 2 steps**",
 "pika_h3_flex_fl2va": "Speed **Pika Flex**, with the FL2VA model. Also for **Ripple**", "pika_h3_flex_ref2va": "Speed **Pika Flex**, with the Ref2VA model. Also for Ripple if you set Model to Ref2VA",
 "pika_h3_flex_turbo_4step_fl2va": "Speed **Pika Flex Turbo**, with the FL2VA model", "pika_h3_flex_turbo_4step_ref2va": "Speed **Pika Flex Turbo**, with the Ref2VA model", "minimax_H3_Ripple": "Mode **Ripple**",
 "minimax_h3_ref2va_pruned": "Modes **R2V, Multiframe, ControlNet**: the second H3 model (Ref2VA)", "minimax_h3_fun_controlnet": "Mode **ControlNet**", "sdpose": "Mode **ControlNet**: finds the pose",
 "rt_detr": "Mode **ControlNet**: finds the person", "relayvsr_x2": "Upscale **RelayVSR 2x**", "relayvsr_flash": "Upscale **RelayVSR 2x**", "rife": "**Frame interpolation** (48 fps)",
 "minimax_h3_fl2va_pruned_w6a8": "Not in the total. **Less VRAM**: instead of the 21.0 GB FL2VA file. Pick it at **FL2VA model** on the node"}
def row(r):
    f = re.match(r"\[(.+?)\]", r[2]).group(1); k = max((k for k in U if f.startswith(k)), key=len); return "| %s | `ComfyUI/models/%s/` | %s | %s |" % (U[k], r[1], r[2], r[3])
R = [row(r) for r in rows]; assert len({r.split("|")[1] for r in R}) >= 20
dl = """## Downloads

### 1. Three node packs
You need all three, also for modes you don't use. They don't need any extra Python packages.

| Node pack | How to install |
|---|---|
| [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) **1.4.3 or newer** | ComfyUI Manager: search **piFlow**, Install |
| [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) **1.4.1 or newer** | ComfyUI Manager: search **Steppe**, Install (it is called Steppe Latent Upscaler) |
| [ComfyUI-WepeNerd](https://github.com/WepeNerd/ComfyUI-WepeNerd) 0.2.0 or newer | **Not in the Manager.** Open the link, **Code → Download ZIP**. Right click the zip → **Extract all**. Open the extracted folder: the folder `ComfyUI-WepeNerd-main` **inside** it goes into `ComfyUI/custom_nodes/` |

Restart ComfyUI once when you have all three. IMPORT FAILED behind WepeNerd? Then you moved the outer folder of the zip.

### 2. The model files
**Start with the six files marked "Always" (42.8 GB).** Get the others when you want that Speed, Mode or Upscale. All 21 together are 84.5 GB.

- Click a file name to download it. You don't need an account.
- **Put it directly in the folder in its row**, not in a folder inside it, and **don't rename it**. The workflow looks for that exact name.
- Files on another drive (`extra_model_paths.yaml`)? Same rule: directly in the folder you set there.
- Speed picks the right LoRA by itself. You only have to have the file.
- Done? Press **R** in ComfyUI, or restart it.

| When you need it | Put it in | File (click = download) | Size |
|---|---|---|---|
""" + "\n".join(R) + """

**License:** the free MiniMax H3 license doesn't cover the EU, the UK, South Korea and the USA. There you have to [ask MiniMax](https://platform.minimax.io/h3-license) first.

_Tested on: RTX 3060 12 GB, 32 GB RAM, ComfyUI 0.47.4 and 0.49.1, ComfyUI-piFlow 1.4.3, ComfyUI-Steppe 1.4.1, ComfyUI-WepeNerd 0.2.0._"""

loop = "### New: Loop" in how; X, WD = -2500, 980
hh, hd = (1090 if loop else 910), 1035
for i, v, ti, pos, size in ((95, how, "How to use · v" + ver, [X, 0], [WD, hh]), (96, dl, "Downloads: node packs and model files", [X, hh + 40], [WD, hd])):
    N[i].update(title=ti, pos=pos, size=size); N[i]["widgets_values"] = [v]

# ComfyUI 0.49 reads "widgets_values_named" first. Two nodes still had old values there: the output name, and two Upscale choices that no longer exist.
inner = lambda d: {n["id"]: n for s in d["definitions"]["subgraphs"] if any(x["id"] == 104 and x["type"] == "CustomCombo" for x in s["nodes"]) for n in s["nodes"]}
N[82]["widgets_values_named"]["filename_prefix"] = N[82]["widgets_values"][0]
up = inner(w)[104]; up["widgets_values_named"] = dict(zip(["choice", "index", "option1", "option2", "option3", "option4"], up["widgets_values"]))

# nothing else may change
def bare(d):
    d = copy.deepcopy(d); inner(d)[104].pop("widgets_values_named"); next(n for n in d["nodes"] if n["id"] == 82).pop("widgets_values_named")
    return [n for n in d["nodes"] if "Note" not in n["type"]], d["links"], d["definitions"]
assert bare(w) == bare(old)
json.dump(w, open(out, "w", encoding="utf-8"), indent=2, ensure_ascii=False); print("ok", out)
D = os.path.join(H, "notes_v" + ver.replace(".", "_").split(" ")[0])
if os.path.isdir(D):
    for f, v in (("how_to_use.md", how), ("downloads.md", dl), ("inputs.md", N[98]["widgets_values"][0])): open(os.path.join(D, f), "w", encoding="utf-8", newline="\n").write(v)
