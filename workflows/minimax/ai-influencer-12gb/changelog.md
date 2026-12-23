# Changelog — AI Influencer · 12 GB
## v2.0.2 (2026-12-23)
- **Notes only**, all four workflows. Same nodes and settings as v2.0.0 (workflows 1 and 2) and v2.0.1 (workflows 3 and 4); not rendered again.
- Workflow 4: the How to use note said `v2.5.0` in its title and `MiniMax H3 Ultimate v2.5.0` as its heading. Now the title is `How to use · v2.0.2` and the heading is `How to use - AI Influencer 4 v2.0.2 (MiniMax H3 Ultimate v2.5.0 graph)`.
- Workflows 1 and 2: the notes said `workflow 1 of 2` / `workflow 2 of 2` and `Both AI Influencer workflows use the same three files`. Now `1 of 4` / `2 of 4` and `Workflows 1 and 2 use the same three files`.
- Workflows 1, 2 and 3: the channel name in the note text is `the_frizzy1` (links and file names unchanged), and the version in the note is v2.0.2.
- Checked with a script: each new file equals the old one in every node, link and subgraph except the Note / MarkdownNote nodes.
- v2.0.0 of workflows 1 and 2 and v2.0.1 of workflows 3 and 4 moved to `source/`.
## v2.0.1 (2026-12-20)
- **Fix for ComfyUI 0.49**, workflow 4 (MiniMax H3 Ultimate): it opened there with the older turbo LoRAs (v1.0 and v0.1), and its notes linked to those. Now it's v1.2 and v1.0 everywhere. ComfyUI 0.49 reads a second copy of the settings that is saved in the file, and that copy was old. On 0.47 the file was already right.
- Workflow 3 (Viggle Remake swap): the save name was an old one on 0.49. Now it saves in `AI influencer/` again.
- Workflows 1 and 2 are unchanged (still v2.0.0).
- Checked by opening it in ComfyUI 0.47.4 and 0.49.1: both get the right settings. No new test run. Nodes and links are the same.
- v2.0.0 of workflows 3 and 4 moved to `source/`.
## v2.0.0 (2026-12-01)
- Every workflow is **one node** with every setting on it (pictures / clip on the left, the result on the right), like MiniMax H3 Image v2. App mode as before.
- Workflows 1 and 2: inside unchanged; ComfyUI gets exactly the v1.0.0 graph.
- Workflow 3 (Viggle Remake swap): **Seconds** (0 = the whole clip) instead of a frame count: the clip's frames, rounded down to Remake's 17n + 5 grid, 90 to 345. Save folder `output/AI influencer/remake`.
- Workflow 4 is now a copy of MiniMax H3 Ultimate **v2.5.0** (newer LightX2V turbo LoRAs, Full HD option). models.json / downloads.md list its two Full HD files and the new turbo LoRAs.
- Tested on the RTX 3060 (ComfyUI 0.47.0, `--use-ck-attention`): workflow 1 at 7.5 MP 55.1 s, workflow 2 106.2 s, workflow 3 (1056x608, 90 frames) 386.2 s; peak VRAM 11.6 to 11.9 GiB, RAM 16.3 to 19.7 GB.
- v1.0.0 files kept in `source/`.
## v1.0.0
- AI Influencer 1 · Create the character: text prompt to the first picture of an invented person (MiniMax H3 Image W4A8, 6 steps, cfg 1, euler / simple). App mode: prompt, size, seed.
- AI Influencer 2 · Same face, new scene: the character's close-up as Picture 1 plus a prompt; an optional Picture 2 (ships bypassed) puts them into a frame of your own video, which is the keyframe for a video swap.
- Core ComfyUI nodes only, ComfyUI 0.45+. Both saved files were run through ComfyUI's own export on an RTX 3060 12 GB (one picture, and two pictures with Picture 2 enabled).
- Guide: step by step from install to video, every prompt from the video, measured times, the Viggle Remake API graph I ran.
- AI Influencer 3 · Viggle Remake swap: the graph that ran on the RTX 3060 as a loadable workflow (needs Viggle's node pack). The saved file queues the same graph as the API run (checked input by input).
- Workflow 4 is a copy of MiniMax H3 Ultimate · 12 GB v2.3.0, so all four files sit in one folder.
