"""v1.5.0 -> v1.6.0
1. The first clip's prompt is read outside the loop. In v1.4.0 to v1.5.0 it sat inside Start Loop / End Loop, where ComfyUI
   runs everything again on every Run, so the text encoder was loaded again for a prompt that had not changed.
   Loop on: clip 1 comes from outside the loop, the next clips are read inside it as before.
2. New switch "Less VRAM (KJNodes)", off by default: KJNodes' MiniMaxLowVRAMAttention + MiniMaxChunkFeedForward on both samplers.
3. Sparse attention uses ComfyUI's built-in Spark-Attn (ComfyUI 0.48+) instead of Sol. Still off by default.
4. Opens on Megapixels 0.9 (1280x736) with a new prompt in MiniMax's own format, with a spoken line.
5. The three notes are rewritten (source/notes_v1_6/).

    python make_v1_6.py <v1.5.0.json> <v1.6.0.json> [--no-kj]
"""
import copy,json,os,sys,uuid
HERE=os.path.dirname(os.path.abspath(__file__))
w=json.load(open(sys.argv[1],encoding="utf-8"));before=copy.deepcopy(w)
KJ="--no-kj" not in sys.argv
OLD,NEW="v1.5.0","v1.6.0"
S=next(s for s in w["definitions"]["subgraphs"] if any(n["id"]==301 for n in s["nodes"]));host=next(n for n in w["nodes"] if n["type"]==S["id"])
N={n["id"]:n for n in S["nodes"]};L={l["id"]:l for l in S["links"]}
lid=max([l["id"] for g in w["definitions"]["subgraphs"] for l in g["links"]]+[w.get("last_link_id",0)]+[g["state"]["lastLinkId"] for g in w["definitions"]["subgraphs"]])
nid=max(max(N),S["state"]["lastNodeId"],w.get("last_node_id",0))
def unlink(i):
    l=L.pop(i);S["links"].remove(l)
    if l["origin_id"]==-10: S["inputs"][l["origin_slot"]]["linkIds"].remove(i)
    else: N[l["origin_id"]]["outputs"][l["origin_slot"]]["links"].remove(i)
    N[l["target_id"]]["inputs"][l["target_slot"]]["link"]=None
def link(a,slot,b,inp):
    global lid
    i=next(k for k,x in enumerate(N[b]["inputs"]) if x["name"]==inp)
    if N[b]["inputs"][i].get("link") is not None: unlink(N[b]["inputs"][i]["link"])
    lid+=1
    if a==-10: o=S["inputs"][slot];o["linkIds"]=(o.get("linkIds") or [])+[lid]
    else: o=N[a]["outputs"][slot];o["links"]=(o.get("links") or [])+[lid]
    N[b]["inputs"][i]["link"]=lid;L[lid]=dict(id=lid,origin_id=a,origin_slot=slot,target_id=b,target_slot=i,type=o["type"]);S["links"].append(L[lid])
def src(b,inp):
    l=L[next(x for x in N[b]["inputs"] if x["name"]==inp)["link"]];return l["origin_id"],l["origin_slot"]
GY=max(g["bounding"][1]+g["bounding"][3] for g in S["groups"])+100   # under the last group
cur=[40,GY+70,0]
def place(n,wd=None):
    n["pos"]=[cur[0],cur[1]];cur[1]+=n["size"][1]+70;cur[2]=max(cur[2],n["size"][0])
def col():
    cur[0]+=cur[2]+80;cur[1]=GY+70;cur[2]=0
def put(like,title,vals=None,keep=()):
    """a copy of node `like`, unlinked; the inputs named in keep get the same source as the original"""
    global nid
    nid+=1;n=copy.deepcopy(N[like]);n.update(id=nid,title=title,flags={},order=0,mode=0)
    if vals is not None: n["widgets_values"]=vals
    for x in n["inputs"]: x["link"]=None
    for o in n["outputs"]: o["links"]=[]
    place(n);S["nodes"].append(n);N[nid]=n
    for k in keep: link(*src(like,k),nid,k)
    return nid
def expr(title,code,*srcs):
    i=put(402,title,[code]);n=N[i]
    a=next(x for x in n["inputs"] if x["name"]=="values.a");k=n["inputs"].index(a)
    n["inputs"]=[x for x in n["inputs"] if not x["name"].startswith("values.") or x["name"]=="values.a"]
    for q in range(1,len(srcs)):
        nm="values."+"abcdefgh"[q];x=copy.deepcopy(a);x.update(name=nm,label="abcdefgh"[q],localized_name=nm,link=None);n["inputs"].insert(k+q,x)
    for q,(o,sl) in enumerate(srcs): link(o,sl,i,"values."+"abcdefgh"[q])
    return i
def new(typ,title,ins,outs,vals,pack,size):
    global nid
    nid+=1
    n={"id":nid,"type":typ,"pos":[0,0],"size":size,"flags":{},"order":0,"mode":0,"title":title,
       "inputs":[dict({"localized_name":a,"name":a,"type":t,"link":None},**({"widget":{"name":a}} if wd else {})) for a,t,wd in ins],
       "outputs":[{"localized_name":a,"name":a,"type":t,"links":[]} for a,t in outs],"properties":dict({"Node name for S&R":typ},**pack),"widgets_values":vals}
    place(n);S["nodes"].append(n);N[nid]=n;return nid
def switch(title,off,on,sw):
    i=put(203,title,[False]);link(*off,i,"on_false");link(*on,i,"on_true");link(*sw,i,"switch");return i
def after(i):
    """every node that depends on node i"""
    out,todo=set(),[i]
    while todo:
        for o in N[todo.pop()]["outputs"]:
            for k in o.get("links") or []:
                t=L[k]["target_id"]
                if t not in out and t>0: out.add(t);todo.append(t)
    return out

# ---- 0. Reference video (<Video 1>): H3's reference node takes one, Max never had the input ---------------------
R=next(s for s in w["definitions"]["subgraphs"] if any(n["id"]==53 for n in s["nodes"]));RN={n["id"]:n for n in R["nodes"]}
for nm,ty,slot in (("ref_video","IMAGE","ref_videos.ref_video_0"),("ref_video_audio","AUDIO","ref_video_audios.ref_video_audio_0")):
    lid+=1;q=copy.deepcopy(next(x for x in R["inputs"] if x["name"]=="ref_audio"));q.update(id=str(uuid.uuid4()),name=nm,label=nm,localized_name=nm,type=ty,linkIds=[lid]);R["inputs"].append(q)
    k=next(i for i,x in enumerate(RN[53]["inputs"]) if x["name"]==slot);assert RN[53]["inputs"][k]["link"] is None and RN[53]["inputs"][k]["type"]==ty
    RN[53]["inputs"][k]["link"]=lid;R["links"].append(dict(id=lid,origin_id=-10,origin_slot=len(R["inputs"])-1,target_id=53,target_slot=k,type=ty))
    for i in (92,311):
        q=copy.deepcopy(next(x for x in N[i]["inputs"] if x["name"]=="ref_audio"));q.update(name=nm,label=nm,localized_name=nm,type=ty,link=None);N[i]["inputs"].append(q)
R["state"]["lastLinkId"]=max(R["state"]["lastLinkId"],lid)
P=next(i for i,x in enumerate(S["inputs"]) if x["name"]=="ref_audio")+1
for l in S["links"]:
    if l["origin_id"]==-10 and l["origin_slot"]>=P: l["origin_slot"]+=2
hi=next(i for i,x in enumerate(host["inputs"]) if x["name"]=="ref_audio")+1
for l in w["links"]:
    if l[3]==host["id"] and l[4]>=hi: l[4]+=2
for q_,(nm,ty,lab) in enumerate((("ref_video","IMAGE","Reference video (<Video 1>)"),("ref_video_audio","AUDIO","Reference video: its sound"))):
    q=copy.deepcopy(next(x for x in S["inputs"] if x["name"]=="ref_audio"));q.update(id=str(uuid.uuid4()),name=nm,label=lab,localized_name=nm,type=ty,linkIds=[]);S["inputs"].insert(P+q_,q)
    q=copy.deepcopy(next(x for x in host["inputs"] if x["name"]=="ref_audio"));q.update(name=nm,label=lab,localized_name=nm,type=ty,link=None);host["inputs"].insert(hi+q_,q)
    for i in (92,311): link(-10,P+q_,i,nm)
host["size"][1]+=48
T={n["id"]:n for n in w["nodes"]};F47=next(n for s in w["definitions"]["subgraphs"] for n in s["nodes"] if n["id"]==47)
lv=copy.deepcopy(T[27]);gv=copy.deepcopy(F47);nid+=2
lv.update(id=nid-1,title="Reference video (<Video 1>)",pos=[0,1440],mode=4);gv.update(id=nid,title="Reference video: frames + sound (switch on together with the box above)",pos=[0,1800],mode=4,flags={},order=0,color=T[27].get("color"),bgcolor=T[27].get("bgcolor"))
gv["size"]=[283,90]
for k in ("color","bgcolor"):
    if gv[k] is None: del gv[k]
lv["widgets_values"][0]="reference_clip.mp4"
if "widgets_values_named" in lv: lv["widgets_values_named"]["file"]="reference_clip.mp4"
for o in gv["outputs"]: o["links"]=[]
tl=[[lid+1,lv["id"],0,gv["id"],0,"VIDEO"],[lid+2,gv["id"],0,host["id"],hi,"IMAGE"],[lid+3,gv["id"],1,host["id"],hi+1,"AUDIO"]];lid+=3
lv["outputs"][0]["links"]=[tl[0][0]];gv["inputs"][0]["link"]=tl[0][0];gv["outputs"][0]["links"]=[tl[1][0]];gv["outputs"][1]["links"]=[tl[2][0]]
host["inputs"][hi]["link"]=tl[1][0];host["inputs"][hi+1]["link"]=tl[2][0];w["links"]+=tl;w["nodes"]+=[lv,gv]

# ---- 1. the loop keeps its results between Runs ------------------------------------------------------------------
# v1.5.0 switched the loop's own cache off whenever Loop was on, so every clip's prompt went through the text encoder
# again on every Run. --loop-cache switches it on for good and takes the switch node out. Without the flag, the older
# fix is built instead: a copy of the first clip's prompt nodes outside the loop (more nodes, and Loop stays uncached).
CACHE="--loop-cache" in sys.argv;made=set();X1=40
if CACHE:
    assert N[405]["widgets_values"]==["not a"] and src(410,"cache_iterations")==(405,2)
    for x in N[405]["inputs"]+N[410]["inputs"][-1:]:
        if x.get("link") is not None: unlink(x["link"])
    assert not any(o.get("links") for o in N[405]["outputs"])
    S["nodes"].remove(N.pop(405))
    N[410]["widgets_values"][2]=True
    if "widgets_values_named" in N[410]: N[410]["widgets_values_named"]["cache_iterations"]=True
    N[410]["title"]="Start Loop (one clip per round, results kept for the next Run)"
PL="--prompt-loop" in sys.argv   # with --loop-cache: the prompts get a loop of their own
def drop(i):
    for x in N[i]["inputs"]:
        if x.get("link") is not None: unlink(x["link"])
    for o in N[i]["outputs"]:
        for k in list(o.get("links") or []): unlink(k)
    S["nodes"].remove(N.pop(i))
if PL:
    # A clip after the first depends on the clip before it, so ComfyUI makes everything in its round again on every
    # Run, the prompt included. Here the prompts are read in a loop that has nothing to do with the clips: one round
    # per clip (two with Better sound: its pass wants the prompt at the small size). The clip loop only picks them up.
    assert CACHE
    K=expr("Rounds per clip: 2 with Better sound (its pass reads the prompt at its own size)","2 if a else 1",(326,2))
    M=expr("Prompt loop: how many rounds (the first clip is read outside it)","max(1, (a - 1) * b)",(404,1),(K,1))
    SA=put(410,"Start Loop: read the prompts of clip 2 and later, before any clip is made");link(M,1,SA,"mode.num_iterations")
    N[SA]["widgets_values"]=["simple",4,True]
    if "widgets_values_named" in N[SA]: N[SA]["widgets_values_named"]["cache_iterations"]=True
    CL=expr("Which clip this round reads for (0 = the first)","1 + floor(a / b)",(SA,0),(K,1))
    PS=expr("Is this the Better sound round?","a % b == 1",(SA,0),(K,1));col()
    WA=expr("Width for this round","b if c else a",(122,1),(312,1),(PS,2));HA=expr("Height for this round","b if c else a",(123,1),(342,1),(PS,2))
    LA=put(413,"Prompt loop: frames in this clip",keep=("values.a","values.c","values.d","values.e"));link(CL,1,LA,"values.b");col()
    link(CL,1,414,"values.a")
    for i,code in ((416,"a if b == 0 or a != 7 else 0"),(417,"a and b == 0"),(419,"a and b == 0"),(418,"a and b == c - 1")):
        assert N[i]["widgets_values"] in (["a and b"],["a if b or a != 7 else 0"]);N[i]["widgets_values"]=[code];link(CL,1,i,"values.b")
    q=copy.deepcopy(N[418]["inputs"][1]);q.update(name="values.c",label="c",localized_name="values.c",link=None);N[418]["inputs"].insert(2,q)
    for l in S["links"]:
        if l["target_id"]==418 and l["target_slot"]>=2 and l["id"]!=N[418]["inputs"][2].get("link"): l["target_slot"]+=1
    link(404,1,418,"values.c")
    for i in (91,92): link(LA,1,i,"length");link(WA,1,i,"width");link(HA,1,i,"height")
    EA=put(411,"End Loop: the prompts of clip 2 and later",[True]);link(67,0,EA,"output_value")
    for i in (310,311,313,423,68): drop(i)
    G1=expr("Where this clip's prompt is in the list","max(0, a - 1) * b",(410,0),(K,1));G2=expr("Where this clip's Better sound prompt is","max(0, a - 1) * b + 1",(410,0),(K,1));col()
    C1=put(448,"A next clip's prompt");link(EA,0,C1,"list");link(G1,1,C1,"index")
    C2=put(448,"A next clip's prompt, Better sound pass");link(EA,0,C2,"list");link(G2,1,C2,"index")
    EK=[("width","INT",True),("height","INT",True),("length","INT",True)]
    E1=new("EmptyMiniMaxH3LatentAV","This clip, empty (picture + sound)",EK,[("LATENT","LATENT")],[1344,768,124],{},[320,130])
    E2=new("EmptyMiniMaxH3LatentAV","Better sound pass: this clip, empty",EK,[("LATENT","LATENT")],[1344,768,124],{},[320,130])
    for e,ws,hs in ((E1,122,123),(E2,312,342)): link(ws,1,e,"width");link(hs,1,e,"height");link(413,1,e,"length")
    link(C1,0,421,"positive");link(E1,0,421,"latent");link(E1,0,203,"on_false")
    link(C2,0,424,"positive");link(E2,0,424,"latent");col()
    # the first clip's prompt: outside both loops, so ComfyUI keeps it. With Loop off that is the whole video:
    # a second Run with the same prompt and pictures doesn't touch the text encoder.
    FRAMES=expr("Frames in the first clip (Loop off: your Length)","17 * floor(b / c) + 5 if a else d",(402,2),(403,1),(404,1),(11,1))
    ONLY=expr("Last frame in the first clip: only if it is the only clip","a and b == 1",(4,2),(404,1))
    PAT=r"\A(?:(?:(?!^---).)*^---+[ \t]*\r?\n){0,0}((?:(?!^---).)*)"
    assert N[414]["widgets_values"][-1].replace("{{","{").replace("}}","}").replace("{a}","0")==PAT
    P0=put(415,"Prompt of the first clip (the block before the first ---)",["",PAT,"First Group",False,True,True,1],keep=("string",));col()
    FLK=("on_true","on_true_1","clip","vae","video","audio_vae","switch_2")
    RFK=("clip","vae","audio_vae","ref_images.ref_image_0","ref_images.ref_image_1","values.a","values.a_1","values.a_2","image","image_1","image_2","ref_audio","ref_video","ref_video_audio")
    def first(ws,hs,t):
        a=put(91,t+"text / first frame / last frame / extend",keep=FLK)
        link(*src(417,"values.a"),a,"switch");link(ONLY,2,a,"switch_1");link(*src(416,"values.a"),a,"values.a")
        b=put(92,t+"references + multiframe guides",keep=RFK);link(*src(419,"values.a"),b,"switch")
        for i in (a,b): link(P0,0,i,"prompt");link(FRAMES,1,i,"length");link(ws,1,i,"width");link(hs,1,i,"height")
        assert all(x.get("link") is not None for i in (a,b) for x in N[i]["inputs"] if x["name"] in {y["name"] for y in N[91 if i==a else 92]["inputs"] if y.get("link") is not None})
        c=switch(t+"the Mode's prompt",(a,1),(b,1),(2,2));col();return c
    F1=first(122,123,"First clip: ");F2=first(312,342,"First clip, Better sound pass: ")
    link(F1,0,422,"on_true");link(F2,0,425,"on_true")
    made=set(range(FRAMES,nid+1));assert not made&(after(410)|after(SA)),"the first clip's prompt must not depend on a loop"
    assert not ({91,92,67,414,415,416,417,418,419,LA,WA,HA,CL,PS,EA}&after(410)),"the prompt nodes must not depend on the clip loop"
    assert {91,92,67,415}<=after(SA)
    X1=cur[0]
    S["groups"].append(dict(copy.deepcopy(S["groups"][-1]),title="14 · Prompts: the first clip's is read outside the loops (kept for the next Run); the others in a loop of their own, before any clip is made",bounding=[0,GY,X1,1500],id=max(g.get("id",0) for g in S["groups"])+1))
LOOP=after(410) if not CACHE else None
if not CACHE:
  LOOP=after(410);assert {91,92,310,311,415}<=LOOP
  FRAMES=expr("Frames in the first clip (Loop off: your Length)","17 * floor(b / c) + 5 if a else d",(402,2),(403,1),(404,1),(11,1))
  ONLY=expr("Last frame in the first clip: only if it is the only clip","a and b == 1",(4,2),(404,1))
  PAT=r"\A(?:(?:(?!^---).)*^---+[ \t]*\r?\n){0,0}((?:(?!^---).)*)"
  assert N[414]["widgets_values"][-1].replace("{{","{").replace("}}","}").replace("{a}","0")==PAT
  P0=put(415,"Prompt of the first clip (the block before the first ---)",["",PAT,"First Group",False,True,True,1],keep=("string",))
  col()
  FLK=("on_true","on_true_1","clip","vae","width","height","video","audio_vae","switch_2")
  RFK=("clip","vae","audio_vae","ref_images.ref_image_0","ref_images.ref_image_1","width","height","values.a","values.a_1","values.a_2","image","image_1","image_2","ref_audio","ref_video","ref_video_audio")
  def first(fl,rf,t):
      a=put(fl,t+"text / first frame / last frame / extend",keep=FLK)
      link(*src(417,"values.a"),a,"switch");link(ONLY,2,a,"switch_1");link(P0,0,a,"prompt");link(FRAMES,1,a,"length");link(*src(416,"values.a"),a,"values.a")
      b=put(rf,t+"references + multiframe guides",keep=RFK)
      link(P0,0,b,"prompt");link(FRAMES,1,b,"length");link(*src(419,"values.a"),b,"switch")
      assert {x["name"] for x in N[a]["inputs"]}=={*FLK,"switch","switch_1","prompt","length","values.a"} and {x["name"] for x in N[b]["inputs"]}=={*RFK,"prompt","length","switch"}
      return a,b
  a,b=first(91,92,"First clip: ");col()
  C1=switch("First clip: the Mode's prompt",(a,1),(b,1),(2,2));E1=switch("First clip: the Mode's empty clip",(a,0),(b,0),(2,2));col()
  a2,b2=first(310,311,"First clip, sound pass: ");col()
  C2=switch("First clip, sound pass: the Mode's prompt",(a2,1),(b2,1),(2,2))
  PICK=switch("Empty clip: the first one (made outside the loop), or a next one",(68,0),(E1,0),(410,1));col()
  link(C1,0,422,"on_true");link(PICK,0,203,"on_false");link(C2,0,425,"on_true")
  made=set(range(FRAMES,nid+1))-{PICK}
  assert not made&after(410),"the first clip's nodes must not depend on the loop"   # that is the whole point
  X1=cur[0]
  S["groups"].append(dict(copy.deepcopy(S["groups"][-1]),title="14 · The first clip's prompt, read outside the loop: a second Run with the same prompt doesn't load the text encoder again",bounding=[0,GY,X1,1500],id=max(g.get("id",0) for g in S["groups"])+1))

# ---- 2. Less VRAM (KJNodes) --------------------------------------------------------------------------------------
if KJ:
    NAME,LABEL="low_vram","Less VRAM, KJNodes (same picture, lower VRAM peak)"
    P=next(i for i,x in enumerate(S["inputs"]) if x["name"]=="sparse")+1
    for l in S["links"]:
        if l["origin_id"]==-10 and l["origin_slot"]>=P: l["origin_slot"]+=1
    hi=next(i for i,x in enumerate(host["inputs"]) if x["name"]=="sparse")+1;names=[x["name"] for x in host["inputs"] if "widget" in x];vi=names.index("sparse")+1;assert len(names)==len(host["widgets_values"])
    q=copy.deepcopy(next(x for x in S["inputs"] if x["name"]=="sparse"));q.update(id=str(uuid.uuid4()),name=NAME,label=LABEL,localized_name=NAME,linkIds=[]);S["inputs"].insert(P,q)
    q=copy.deepcopy(next(x for x in host["inputs"] if x["name"]=="sparse"));q.update(name=NAME,label=LABEL,localized_name=NAME,link=None);q["widget"]={"name":NAME};host["inputs"].insert(hi,q);host["widgets_values"].insert(vi,False)
    for l in w["links"]: assert not(l[3]==host["id"] and l[4]>=hi),l
    host["size"][1]+=24
    cur[0]=X1+140;cur[1]=GY+70;cur[2]=0;X0=cur[0]-40
    PK={"cnr_id":"comfyui-kjnodes","ver":"1.5.3"}
    sw=put(325,"Less VRAM (KJNodes)",[False]);link(-10,P,sw,"value")
    def lowvram(model,target,t):
        k1=new("MiniMaxLowVRAMAttention",t+"attention in 4 parts (same result)",[("model","MODEL",False),("head_chunks","INT",True)],[("model","MODEL")],[4],PK,[380,90]);link(*model,k1,"model")
        k2=new("MiniMaxChunkFeedForward",t+"feed-forward in 2 parts (same result)",[("model","MODEL",False),("chunks","INT",True),("seq_threshold","INT",True)],[("model","MODEL")],[2,4096],PK,[380,120]);link(k1,0,k2,"model")
        s=switch(t+"model as it is, or with less VRAM",model,(k2,0),(sw,0));link(s,0,target,"model")
    lowvram(src(77,"model"),77,"");col();lowvram(src(317,"model"),317,"Sound pass: ");col()
    S["groups"].append(dict(copy.deepcopy(S["groups"][-1]),title="15 · Less VRAM (needs ComfyUI-KJNodes): only used with the switch on",bounding=[X0,GY,cur[0]-X0,1500],id=max(g.get("id",0) for g in S["groups"])+1))

# ---- 3. Sparse attention: Spark ----------------------------------------------------------------------------------
assert N[132]["widgets_values"][0]=="sol-attn"
N[132]["widgets_values"]=["spark-attn",20.0,0.0,1.0,"",12288,256,"exact_kv_and_rows",False]
N[132]["title"]="Spark sparse attention (ComfyUI's own, used only with the switch on)";N[133]["title"]="Model for the sampler: normal, or Spark sparse attention"
SP="Sparse attention, Spark (faster at big sizes, can lose detail)"
for x in S["inputs"]+host["inputs"]:
    if x["name"]=="sparse": x["label"]=SP

# ---- 4. how it opens ---------------------------------------------------------------------------------------------
PROMPT=open(os.path.join(HERE,"notes_v1_6","prompt.txt"),encoding="utf-8").read().strip()
names=[x["name"] for x in host["inputs"] if "widget" in x];V=host["widgets_values"];assert len(names)==len(V)
V[names.index("prompt")]=PROMPT;V[names.index("megapixels")]=0.9
assert V[names.index("speed")].startswith("pi-H3 4 steps") and V[names.index("loop")] is False and V[names.index("ref_clean")] is False

S["state"]["lastNodeId"]=nid;S["state"]["lastLinkId"]=lid
for k,v in (("last_link_id",lid),("last_node_id",nid)):
    if k in w: w[k]=max(w[k],v)
for l in S["links"]:
    if l["target_id"]!=-20: assert N[l["target_id"]]["inputs"][l["target_slot"]]["link"]==l["id"],l
    if l["origin_id"]!=-10: assert l["id"] in N[l["origin_id"]]["outputs"][l["origin_slot"]]["links"],l
    else: assert l["id"] in S["inputs"][l["origin_slot"]]["linkIds"],l
NG=(0 if CACHE and not PL else 1)+(1 if KJ else 0)
for g in S["groups"][:len(S["groups"])-NG]:
    for h in S["groups"][len(S["groups"])-NG:]:
        c,d=g["bounding"],h["bounding"];assert not(c[0]<d[0]+d[2] and d[0]<c[0]+c[2] and c[1]<d[1]+d[3] and d[1]<c[1]+c[3]),("group on group",g["title"],h["title"])

# ---- 5. notes ----------------------------------------------------------------------------------------------------
NOTES={95:("how_to_use.md","How to use · "+NEW),96:("downloads.md","Downloads: node packs and model files"),98:("inputs.md","Inputs, modes and output")}
# the two left notes overlapped in v1.5.0: stack them with a gap
GEOM={95:([-2500,0],[980,1960]),96:([-2500,2020],[980,1100]),98:([-1480,0],[460,1200])}
for n in w["nodes"]:
    if n["id"] in NOTES:
        f,t=NOTES[n["id"]];p=os.path.join(HERE,"notes_v1_6",f)
        if os.path.exists(p): n["widgets_values"][0]=open(p,encoding="utf-8").read().strip()+"\n"
        else: n["widgets_values"][0]=n["widgets_values"][0].replace("Ultimate Max "+OLD,"Ultimate Max "+NEW)
        n["title"]=t
        n["pos"],n["size"]=GEOM[n["id"]]
        assert OLD not in n["widgets_values"][0],f
# nothing else may have changed
M={n["id"]:n for n in S["nodes"]};touched={132,133,92,311,410,416,417,418,419}
for n in before["definitions"]["subgraphs"][-1]["nodes"]:
    if "Note" not in n["type"] and n["id"] in M: assert n["type"]==M[n["id"]]["type"] and n["pos"]==M[n["id"]]["pos"] and (n["id"] in touched or n.get("widgets_values")==M[n["id"]].get("widgets_values")),n["id"]
sys.path.insert(0,os.path.join(HERE,"..","..","..","..","scripts"));from match_named import match;match(w)
json.dump(w,open(sys.argv[2],"w",encoding="utf-8",newline="\n"),indent=2,ensure_ascii=False)
print("ok: nodes",len(before["definitions"]["subgraphs"][-1]["nodes"]),"->",len(S["nodes"]),"| KJNodes",KJ,"| first-clip nodes",sorted(made))
