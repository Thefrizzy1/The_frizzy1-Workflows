"""Builds H3 Character Swap v1.3.0 from v1.2.0, with two parts from MiniMax H3 Ultimate Max v1.3.0:
  * Turbo: the LightX2V ref2v 8-step LoRA v1.1 on the euler sampler (was: the 4-step LoRA on res_multistep). Turbo off stays 20 steps on res_multistep
  * Upscale 2x (Steppe): doubles H3's latent before the decode. Switch on the node. The next pass still starts from the last 22 frames, at H3's own size
  python make_v1_3.py      (run in this folder; reads ..._v1.2.0.json here, writes ../..._v1.3.0.json)
The notes are in notes_v1_3/.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(UP, "..", "pika-h3-flex-i2v-12gb", "source"))
from sgedit import SG, wi, ii, oo
from patch import swap_file, set_note

VER = "1.3.0"
w = json.load(open(os.path.join(HERE, "The_frizzy1_h3-character-swap-12gb_v1.2.0.json"), encoding="utf-8-sig"))
T4, T8 = "minimax_h3_ref2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors", "minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors"
ST = "steppe_h3_video_259M_4step.safetensors"
swap_file(w, T4, T8, "https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/" + T8)
g = SG(w, 0); N = g.N
MT = "COMFY_MATCHTYPE_V3"


def switch(title, pos):
    return g.add("ComfySwitchNode", title, pos, [ii("on_false", "*", 7), ii("on_true", "*", 7), wi("switch", "BOOLEAN")], [oo("output", "*")], [False], (270, 78))


def drop(nid, slot):
    """every node fed by nid/slot: [(target, input name)]"""
    return [(l["target_id"], N[l["target_id"]]["inputs"][l["target_slot"]]["name"]) for l in g.s["links"] if l["origin_id"] == nid and l["origin_slot"] == slot]


# Turbo: 8 steps on euler
N[28]["widgets_values"][0] = 8; N[28]["title"] = "Turbo: 8 steps"; N[29]["title"] = "No turbo: 20 steps"; N[30]["title"] = "Steps"
N[7]["title"] = "Turbo (8 steps)"; N[22]["title"] = "Ref2V turbo LoRA (8 steps)"
N[44]["title"] = "Sampler without turbo"
eul = g.add("KSamplerSelect", "Sampler for turbo", (1990, 1900), [wi("sampler_name", "COMBO")], [oo("SAMPLER", "SAMPLER")], ["euler"], (270, 58))
sam = switch("Sampler: turbo or not", (1990, 2010))
g.link(44, 0, sam, "on_false", "SAMPLER"); g.link(eul, 0, sam, "on_true", "SAMPLER"); g.link(7, 0, sam, "switch", "BOOLEAN"); g.link(sam, 0, 47, "sampler", "SAMPLER")

# Steppe 2x before the decode
av = g.add("LTXVSeparateAVLatent", "H3's latent -> video part", (2400, 1700), [ii("av_latent", "LATENT")], [oo("video_latent", "LATENT"), oo("audio_latent", "LATENT")], None, (270, 66))
ld = g.add("SteppeLoadUpscaler", "Steppe 2x model", (870, 560), [wi("model_name", "COMBO"), wi("dtype", "COMBO"), wi("compile", "BOOLEAN"), {**wi("h3_tiling", "COMBO"), "shape": 7}],
           [oo("upscaler", "STEPPE_UPSCALER")], [ST, "auto", False, "auto"], (270, 130))
N[ld]["properties"].update(cnr_id="steppe", ver="1.4.1", models=[{"name": ST, "url": "https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/" + ST, "directory": "latent_upscale_models"}])
up = g.add("SteppeUpscaleLatent", "Steppe: 2x in latent space", (2400, 1810), [ii("upscaler", "STEPPE_UPSCALER"), ii("latent", "LATENT"), wi("spatial", "BOOLEAN"), wi("temporal", "BOOLEAN"),
           wi("hff", "FLOAT"), wi("guidance", "FLOAT"), wi("steps", "INT"), wi("seed", "INT")], [oo("LATENT", "LATENT")], [True, False, -1.0, 1.0, 0, 0, "fixed"], (270, 246))
N[up]["properties"].update(cnr_id="steppe", ver="1.4.1")
us = switch("Upscale on or off", (2400, 2100))
g.link(47, 0, av, "av_latent", "LATENT"); g.link(ld, 0, up, "upscaler", "STEPPE_UPSCALER"); g.link(av, 0, up, "latent", "LATENT")
g.link(47, 0, us, "on_false", "LATENT"); g.link(up, 0, us, "on_true", "LATENT"); g.link(us, 0, 48, "samples", "LATENT")
# the next pass works at H3's own size again
sc = g.add("ImageScale", "Last 22 frames: back to H3's size", (750, 1584), [ii("image", "IMAGE"), wi("upscale_method", "COMBO"), wi("width", "INT"), wi("height", "INT"), wi("crop", "COMBO")],
           [oo("IMAGE", "IMAGE")], ["lanczos", 512, 512, "disabled"], (270, 130))
for t, name in drop(51, 0): g.link(sc, 0, t, name, "IMAGE")
g.link(51, 0, sc, "image", "IMAGE"); g.link(14, 1, sc, "width", "INT"); g.link(15, 1, sc, "height", "INT")

g.add_widget("upscale", "Upscale 2x (Steppe)", "BOOLEAN", True, us, "switch", after="megapixels")
g.add_widget("steppe_model", "Steppe 2x model", "COMBO", ST, ld, "model_name")
g.relabel("megapixels", "Megapixels for H3 (0.4 = 864x480 at 16:9); Upscale doubles width and height")
g.relabel("turbo", "Turbo (8 steps)"); g.relabel("turbo_lora", "Turbo LoRA (8 steps)")
for gr in g.s["groups"]:   # the boxes grow with the new nodes
    if gr["title"].startswith("Load models"): gr.update(title="Load models", bounding=[840, 0, 340, 720])
    if gr["title"] == "Sampling": gr["bounding"][3] = 970
    if gr["title"].startswith("Decode"): gr.update(title="Upscale + decode + output", bounding=[2370, 1146, 340, 1062])
g.check()
H = g.host; H["size"] = [560, 400]
w["extra"]["linearData"]["inputs"] = [[1, "video"], [2, "image"]] + [[H["id"], x] for x in ("who", "seconds", "megapixels", "upscale", "turbo", "keep_sound", "seed")]
next(n for n in w["nodes"] if n["type"] == "SaveVideo")["pos"][0] = H["pos"][0] + H["size"][0] + 80
R = lambda f: open(os.path.join(HERE, "notes_v1_3", f), encoding="utf-8").read().strip()
if os.path.isdir(os.path.join(HERE, "notes_v1_3")):
    set_note(w, "How to use", f"How to use · v{VER}", R("how_to_use.md")); set_note(w, "Downloads", "Downloads", R("downloads.md"))
next(n for n in w["nodes"] if n.get("title") == "Downloads")["size"][1] = 590
dst = os.path.join(UP, f"The_frizzy1_h3-character-swap-12gb_v{VER}.json")
json.dump(w, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print("wrote", os.path.basename(dst))
