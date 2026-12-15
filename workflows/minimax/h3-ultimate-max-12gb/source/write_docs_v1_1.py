"""Writes the three in-graph notes (source/notes_v1_1) and downloads.md for v1.1.0 from the v1.0.0 texts. Run before make_v1_1.py."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H); OUT = os.path.join(H, "notes_v1_1")
w = json.load(open(os.path.join(H, "The_frizzy1_minimax-h3-ultimate-max-12gb_v1.0.0.json"), encoding="utf-8"))
note = {n["id"]: n["widgets_values"][0] for n in w["nodes"] if n["type"] == "MarkdownNote"}
def rep(s, *rs):
    for a, b in rs:
        assert a in s, a[:80]; s = s.replace(a, b)
    return s
PACKS = """**Three node packs** (all three are needed, ComfyUI won't run a workflow with a missing node). The first two are in the ComfyUI Manager, the third one isn't. Restart ComfyUI once when you have all three:
1. [ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow) **1.4.3 or newer**: the pi-H3 speeds (search "piFlow")
2. [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) **1.4.1 or newer**: Upscale Steppe 2x (search "Steppe", it is called Steppe Latent Upscaler)
3. [ComfyUI-WepeNerd](https://github.com/WepeNerd/ComfyUI-WepeNerd): the Ripple mode. **Not in the Manager:** open the link, **Code → Download ZIP**, right click the zip → **Extract all**, open the extracted folder and put the `ComfyUI-WepeNerd-main` folder that is **inside** it into `ComfyUI/custom_nodes/` (or `git clone` it there). With the outer folder ComfyUI says IMPORT FAILED"""
ST = "| %s | `latent_upscale_models/` | [steppe_h3_video_259M_4step.safetensors](https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/steppe_h3_video_259M_4step.safetensors) | 0.52 GB |\n"
RI = "| Ripple mode (+ the Pika Flex fl2va LoRA) | `loras/` | [minimax_H3_Ripple-v1.safetensors](https://huggingface.co/WepeNerd/H3_Ripple/resolve/main/minimax_H3_Ripple-v1.safetensors) | 0.30 GB |\n"
def table(s):
    a = s.index("| pi-H3 2 steps | `loras/`"); s = s[:a] + ST % "Upscale: Steppe 2x (the default)" + s[a:]
    a = s.index("| Upscale: RelayVSR 2x | `diffusion"); return s[:a] + RI + s[a:]
dl = table(note[96]); i = dl.index("**Node pack:**"); j = dl.index("| For |")
dl = dl[:i] + PACKS + "\n\n**To run it the way it opens** you need the rows marked *all*, the pi-H3 4-step adapter and Steppe 2x: six files, 42.8 GB. ComfyUI only asks for the other files when your settings use them.\n\n" + dl[j:]
dl = rep(dl, ("ComfyUI 0.47.4", "ComfyUI 0.47.4 and 0.49.1"), ("ComfyUI-piFlow 1.4.3._", "ComfyUI-piFlow 1.4.3, ComfyUI-Steppe 1.4.1, ComfyUI-WepeNerd 0.2.0._"))
open(os.path.join(OUT, "downloads.md"), "w", encoding="utf-8", newline="\n").write(dl)
import subprocess
old = subprocess.run(["git", "show", "5f0411f:./downloads.md"], cwd=T, capture_output=True, encoding="utf-8").stdout
d = table(old); i = d.index("**Node pack:**"); j = d.index("**You don't need every file.**")
d = d[:i] + PACKS + "\n\n" + d[j:]
d = rep(d, ("Upscale RelayVSR 2x needs the rows marked *all*, plus the pi-H3 4-step adapter and the two RelayVSR files (47.6 GB)", "Upscale Steppe 2x needs the rows marked *all*, plus the pi-H3 4-step adapter and the Steppe model (six files, 42.8 GB)"),
        ("ComfyUI 0.47.4", "ComfyUI 0.47.4 and 0.49.1"), ("ComfyUI still checks every loader, so point a red loader at any file you have in that folder. It never loads unless your settings use it.", "ComfyUI only asks for a file when your settings use it. If it is in a subfolder, or has another name, type that in the box on the node (`subfolder\\name.safetensors`)."),
        ("ComfyUI-piFlow 1.4.3._", "ComfyUI-piFlow 1.4.3 · ComfyUI-Steppe 1.4.1 · ComfyUI-WepeNerd 0.2.0._"))
open(os.path.join(T, "downloads.md"), "w", encoding="utf-8", newline="\n").write(d)
inp = rep(note[98], ("**The 9 boxes on the right of this note are the inputs.**", "**The purple boxes on the right of this note are the inputs.**"),
  ("\n\n**The modes** (Mode", "\n8. **Ripple Clip**: Ripple only. Load a clip, pick the shot, **Download frame**, edit that frame in any image editor or model, put it back with the button beside it. It has its own size and length (0.25 MP, up to 107 frames to start with).\n\n**The modes** (Mode"),
  ("| Extend (continue a clip) | your clip, continued | Video |", "| Extend (continue a clip) | your clip, continued | Video |\n| Ripple (edit a clip) | your clip with the change from your edited frame in the whole shot | Ripple Clip |"),
  ("\n\n**The output**", "\n\n**Ripple:** the Prompt, Speed, Length, Megapixels and Aspect ratio on the node are not used: Ripple runs its own 6 steps and takes size and length from the Ripple Clip. The clip keeps its own sound. Upscale RelayVSR 2x or Steppe 2x doubles the Ripple Clip's size; Full HD is treated as Off.\n\n**The output**"),
  ("Upscale RelayVSR 2x gives the same size, faster. Full HD gives short side 1088.", "Upscale Steppe 2x and RelayVSR 2x give that size, faster than Off. Steppe 2x on top gives twice that size (0.9 = 2560x1472). Full HD gives short side 1088."))
open(os.path.join(OUT, "inputs.md"), "w", encoding="utf-8", newline="\n").write(inp)
