"""Ultimate Max v1.5.0 -> Ultimate v3.0.0: the same graph without the three node packs.
Taken out: Speed pi-H3 4 / 2 steps (ComfyUI-piFlow), Upscale Steppe 2x (ComfyUI-Steppe), Mode Ripple (ComfyUI-WepeNerd).
Every switch that chose between a core path and one of those is replaced by a wire to the core path; what nothing reads anymore is removed.
The Speed numbers inside stay as in Ultimate Max (2 turbo, 3 Pika Flex, 4 Pika Flex Turbo, 5 none), so the two files stay easy to compare.
usage: make_v3_0.py <Ultimate Max v1.5.0.json> <notes dir> <out.json>"""
import json,os,re,sys
w=json.load(open(sys.argv[1],encoding="utf-8"));NOTES=sys.argv[2]
VER="v3.0.0";TURBO="minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors"
S=next(s for s in w["definitions"]["subgraphs"] if any(n["id"]==301 for n in s["nodes"]));host=next(n for n in w["nodes"] if n["type"]==S["id"])
N={n["id"]:n for n in S["nodes"]};L={l["id"]:l for l in S["links"]}
CUSTOM={"Load LakonLab Adapter","pi-Flow Scheduler","DWD Decode","SteppeLoadUpscaler","SteppeUpscaleLatent","WN_RippleApply","WN_ZoomCrop","WN_RippleClip"}
def unlink(i):
    l=L.pop(i);S["links"].remove(l)
    if l["origin_id"]==-10: S["inputs"][l["origin_slot"]]["linkIds"].remove(i)
    else: N[l["origin_id"]]["outputs"][l["origin_slot"]]["links"].remove(i)
    if l["target_id"]==-20: S["outputs"][l["target_slot"]]["linkIds"].remove(i)
    else: N[l["target_id"]]["inputs"][l["target_slot"]]["link"]=None
def drop(i):
    for l in [l for l in list(L.values()) if l["origin_id"]==i or l["target_id"]==i]: unlink(l["id"])
    S["nodes"].remove(N.pop(i))
def inp(i,name): return next(x for x in N[i]["inputs"] if x["name"]==name)
def wire_past(sw,keep):
    """a switch that can only go one way anymore: its readers get the kept side directly"""
    assert N[sw]["type"]=="ComfySwitchNode",(sw,N[sw]["type"])
    k=inp(sw,keep)["link"];src=L[k] if k is not None else None
    for i in list(N[sw]["outputs"][0].get("links") or []):
        l=L[i]
        if src is None: unlink(i);continue
        N[sw]["outputs"][0]["links"].remove(i);l["origin_id"],l["origin_slot"]=src["origin_id"],src["origin_slot"]
        o=S["inputs"][src["origin_slot"]] if src["origin_id"]==-10 else N[src["origin_id"]]["outputs"][src["origin_slot"]]
        key="linkIds" if src["origin_id"]==-10 else "links";o[key]=(o.get(key) or [])+[i]
    drop(sw)
# ---- 1. the switches that chose a node-pack path ------------------------------------------------------------------
gone=[]
for cond in (184,142,149,186):      # Mode: Ripple? / Speed: pi-H3? / Speed: pi-H3 2 steps? / Upscale: Steppe?
    for i in list(N[cond]["outputs"][2].get("links") or []):
        t=L[i]["target_id"];assert N[t]["inputs"][L[i]["target_slot"]]["name"]=="switch",(cond,t)
        gone.append((t,N[t].get("title")));wire_past(t,"on_false")
    drop(cond)
# ---- 2. the node-pack nodes, then everything nothing reads anymore ------------------------------------------------
for i in [i for i,n in N.items() if n["type"] in CUSTOM]: drop(i)
REMOVE_IN=["ripple","ripple_frame","ripple_audio","steppe_file","ripple_lora"]
for nm in REMOVE_IN:
    k=next(i for i,x in enumerate(S["inputs"]) if x["name"]==nm)
    for i in list(S["inputs"][k].get("linkIds") or []):
        t=L[i]["target_id"];unlink(i)
        if N[t].get("mode")==2: drop(t)          # the muted loader that only gave the dropdown its file list
def alive():
    keep=set();todo=[l["origin_id"] for l in L.values() if l["target_id"]==-20]
    while todo:
        i=todo.pop()
        if i in keep or i==-10: continue
        keep.add(i);todo+=[L[x["link"]]["origin_id"] for x in N[i].get("inputs",[]) if x.get("link") is not None]
    return keep
keep=alive();dead=[i for i,n in N.items() if i not in keep and "Note" not in n["type"] and n.get("mode")!=2]
for i in dead: gone.append((i,N[i].get("title")));drop(i)
for i,n in N.items(): assert n["type"] not in CUSTOM
# inputs that lost every reader
for k,x in enumerate(S["inputs"]):
    assert x.get("linkIds") or x["name"] in REMOVE_IN,("input without a reader",x["name"])
# ---- 3. take the five inputs off the node -------------------------------------------------------------------------
for nm in REMOVE_IN:
    k=next(i for i,x in enumerate(S["inputs"]) if x["name"]==nm);S["inputs"].pop(k)
    for l in S["links"]:
        if l["origin_id"]==-10: assert l["origin_slot"]!=k;l["origin_slot"]-=l["origin_slot"]>k
    hk=next(i for i,x in enumerate(host["inputs"]) if x["name"]==nm);h=host["inputs"][hk]
    if "widget" in h: host["widgets_values"].pop([x["name"] for x in host["inputs"] if "widget" in x].index(nm))
    host["inputs"].pop(hk)
    for l in list(w["links"]):
        if l[3]==host["id"]:
            if l[4]==hk: w["links"].remove(l)
            elif l[4]>hk: l[4]-=1
assert [x["name"] for x in S["inputs"]]==[x["name"] for x in host["inputs"]]
for n in [n for n in w["nodes"] if n["type"] in CUSTOM]:
    w["nodes"].remove(n);w["links"][:]=[l for l in w["links"] if l[1]!=n["id"] and l[3]!=n["id"]]
ids={l[0] for l in w["links"]}
for n in w["nodes"]:
    for x in n.get("inputs",[]):
        if x.get("link") is not None and x["link"] not in ids: x["link"]=None
    for o in n.get("outputs",[]): o["links"]=[i for i in (o.get("links") or []) if i in ids]
host["size"][1]-=48
# ---- 4. the dropdowns ---------------------------------------------------------------------------------------------
def combo(node,name,options,value):
    n=N[node];assert n["type"]=="CustomCombo";old=[v for v in n["widgets_values"][2:] if v!=""];assert all(o in old for o in options),(old,options)
    n["widgets_values"]=[value,options.index(value)]+options+[""]
    names=[x["name"] for x in host["inputs"] if "widget" in x];host["widgets_values"][names.index(name)]=value
    n["inputs"]=[x for x in n["inputs"] if not re.fullmatch(r"option\d+",x["name"]) or int(x["name"][6:])<=len(options)+1]
MODES=[v for v in N[1]["widgets_values"][2:] if v and "Ripple" not in v];combo(1,"mode",MODES,"T2V")
SP=["MiniMax turbo LoRA (8 steps)","Pika Flex (6 steps)","Pika Flex Turbo (4 steps)","None (20 steps, slow)"];combo(140,"speed",SP,SP[0])
UP=[v for v in N[104]["widgets_values"][2:] if v and "Steppe" not in v];combo(104,"full_hd",UP,next(v for v in UP if v.startswith("RelayVSR")))
e=N[306];assert e["widgets_values"]==["6 if b == 8 else a"];e["widgets_values"]=["a + 2"]
unlink(inp(306,"values.b")["link"]);e["inputs"]=[x for x in e["inputs"] if x["name"]!="values.b"]
for l in S["links"]:
    if l["target_id"]==306: l["target_slot"]=next(k for k,x in enumerate(e["inputs"]) if x.get("link")==l["id"])
e["title"]="Speed as a number: 2 MiniMax turbo, 3 Pika Flex, 4 Pika Flex Turbo, 5 none (the numbers of Ultimate Max)"
names=[x["name"] for x in host["inputs"] if "widget" in x]
host["widgets_values"][names.index("megapixels")]=0.9
for nm in ("lora_1","lora_2"):
    host["widgets_values"][names.index(nm)]=TURBO
    for i in S["inputs"][next(k for k,x in enumerate(S["inputs"]) if x["name"]==nm)]["linkIds"]: N[L[i]["target_id"]]["widgets_values"][0]=TURBO
# ---- 5. names, titles, groups -------------------------------------------------------------------------------------
S["name"]="MiniMax H3 Ultimate: every H3 mode";host["title"]=host.get("title","").replace("Ultimate Max","Ultimate") or host.get("title")
sv=next(n for n in w["nodes"] if n["type"]=="SaveVideo");sv["widgets_values"][0]="video/H3_ultimate";sv["title"]=sv["title"].replace("H3_Ultimate_Max","H3_ultimate")
TITLE={338:"Steps: MiniMax turbo 8, Pika Flex 6 (its own list), Pika Flex Turbo 4, none 20",179:"Sampler euler? (MiniMax turbo)",177:"Sampler lcm? (Pika)",
       185:"Upscale: H3 at half size first? (RelayVSR 2x)",76:"Schedule: simple (MiniMax turbo, Pika Flex Turbo, none)",122:"Width H3 makes (RelayVSR 2x: half, rounded up to x32)",123:"Height H3 makes (RelayVSR 2x: half, rounded up to x32)",180:"Sampler euler (MiniMax turbo)",
       402:"Loop on? (not in ControlNet)",326:"Better sound on? (not for Speed none)"}
for i,t in TITLE.items(): N[i]["title"]=t
CODE={338:("2 if a == 1 else 6 if a == 6 else 20 if a == 5 else 8 if a == 2 else 4","20 if a == 5 else 8 if a == 2 else 4"),179:("a <= 2","a == 2"),177:("a == 3 or a == 4 or a == 6","a == 3 or a == 4"),
      185:("a == 1 or a == 2","a == 1"),402:("a and b != 6 and b != 8","a and b != 6")}
for i,(old,new) in CODE.items(): assert N[i]["widgets_values"]==[old],(i,N[i]["widgets_values"]);N[i]["widgets_values"]=[new]
g11=next(q for q in S["groups"] if q["title"].startswith("11 "));bx=g11["bounding"]
for n in S["nodes"]: assert not(bx[0]<=n["pos"][0]<bx[0]+bx[2] and bx[1]<=n["pos"][1]<bx[1]+bx[3]),("still in the Ripple group",n["id"],n.get("title"))
S["groups"].remove(g11);g12=next(q for q in S["groups"] if q["title"].startswith("12 "));dx=g12["bounding"][0]-bx[0];b=list(g12["bounding"])
for n in S["nodes"]:
    if b[0]<=n["pos"][0]<b[0]+b[2] and b[1]<=n["pos"][1]<b[1]+b[3]: n["pos"][0]-=dx
g12["bounding"][0]-=dx
for q in S["groups"]:
    for a,c in (("12 · ","11 · "),("13 · ","12 · ")):
        if q["title"].startswith(a): q["title"]=c+q["title"][len(a):];break
REP=[(r"3 · Size: you get the Megapixels you pick; with a 2x upscaler H3 works at half","3 · Size: you get the Megapixels you pick; with RelayVSR 2x H3 works at half"),
     ("5 · Speed: one LoRA or adapter, its steps and its shift","5 · Speed: one LoRA, its steps and its shift"),
     ("9 · Decode and upscale: Off, RelayVSR 2x or Steppe 2x","9 · Decode and upscale: Off or RelayVSR 2x")]
for q in S["groups"]:
    for a,c in REP:
        if q["title"]==a: q["title"]=c
WORDS=re.compile(r"pi-?H3|pi_h3|piFlow|pi-Flow|Steppe|steppe|Ripple|ripple|WepeNerd|DWD|Ultimate Max|Ultimate_Max",re.I)
left=[(n["id"],n.get("title")) for g in w["definitions"]["subgraphs"] for n in g["nodes"] if "Note" not in n["type"] and WORDS.search(json.dumps([n.get("title"),n.get("widgets_values")]))]
left+=[("group",q["title"]) for q in S["groups"] if WORDS.search(q["title"])]+[("input",x.get("label")) for x in S["inputs"]+host["inputs"] if WORDS.search(str(x.get("label")))]
host["properties"]["models"]=[m for m in host["properties"].get("models",[]) if not WORDS.search(m["name"])]
# ---- 6. notes -----------------------------------------------------------------------------------------------------
def note(n,f):
    n["widgets_values"][0]=open(os.path.join(NOTES,f),encoding="utf-8").read().rstrip("\n")
for n in w["nodes"]:
    if n["type"]!="MarkdownNote": continue
    t=n.get("title") or ""
    if t.startswith("How to use"): note(n,"how_to_use.md");n["title"]="How to use · "+VER
    elif t.startswith("Downloads"): note(n,"downloads.md");n["title"]="Downloads: the model files"
    elif t.startswith("Inputs"): note(n,"inputs.md")
    else: raise SystemExit("unknown note "+t)
for n in S["nodes"]:
    if n["type"]=="MarkdownNote": note(n,"how_to_read.md")
for n in w["nodes"]+[x for g in w["definitions"]["subgraphs"] for x in g["nodes"]]:
    if "Note" in n["type"] and not (n.get("title") or "").startswith("How to use"): assert not WORDS.search(n["widgets_values"][0].replace("MiniMax H3 Ultimate Max","")),("note still names a node pack",n.get("title"),WORDS.search(n["widgets_values"][0].replace("MiniMax H3 Ultimate Max","")).group(0))
w["extra"]["linearData"]["inputs"]=[x for x in w["extra"]["linearData"]["inputs"] if x[0] in {n["id"] for n in w["nodes"]}]
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","..","scripts"));from match_named import match;named=match(w)   # the second copy of the settings (ComfyUI 0.49 reads it)
json.dump(w,open(sys.argv[3],"w",encoding="utf-8",newline="\n"),indent=2,ensure_ascii=False)
left=[x for x in left if x[0]!=306];assert not left,left
print("ok: nodes inside",len(S["nodes"]),"| switches and dead nodes removed",len(gone),"| node rows",len(host["widgets_values"]))
