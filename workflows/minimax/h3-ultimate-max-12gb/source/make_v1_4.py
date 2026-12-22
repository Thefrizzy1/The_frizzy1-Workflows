"""v1.3.1 -> v1.4.0: Loop switch. The part of the graph that makes a clip sits between ComfyUI's own Start Loop and End Loop.
Loop off = one round, everything as in v1.3.1. Loop on = as many clips as the whole length needs, every next clip starts from the last 22 frames + sound."""
import copy,json,sys
w=json.load(open(sys.argv[1],encoding="utf-8"));R=json.load(open(sys.argv[2],encoding="utf-8"))
S=next(s for s in w["definitions"]["subgraphs"] if any(n["id"]==301 for n in s["nodes"]));host=next(n for n in w["nodes"] if n["type"]==S["id"])
rn={n["id"]:n for s in R["definitions"]["subgraphs"] for n in s["nodes"]}
N={n["id"]:n for n in S["nodes"]};L={l["id"]:l for l in S["links"]};lid=max(max(L),w.get("last_link_id",0),S["state"]["lastLinkId"])
def unlink(i):
    l=L.pop(i);S["links"].remove(l)
    if l["origin_id"]==-10: S["inputs"][l["origin_slot"]]["linkIds"].remove(i)
    else: N[l["origin_id"]]["outputs"][l["origin_slot"]]["links"].remove(i)
    if l["target_id"]==-20: S["outputs"][l["target_slot"]]["linkIds"].remove(i)
    else: N[l["target_id"]]["inputs"][l["target_slot"]]["link"]=None
def link(a,slot,b,inp):
    global lid
    i=next(k for k,x in enumerate(N[b]["inputs"]) if x["name"]==inp)
    if N[b]["inputs"][i].get("link") is not None: unlink(N[b]["inputs"][i]["link"])
    lid+=1
    if a==-10: o=S["inputs"][slot];o["linkIds"]=(o.get("linkIds") or [])+[lid]
    else: o=N[a]["outputs"][slot];o["links"]=(o.get("links") or [])+[lid]
    N[b]["inputs"][i]["link"]=lid;L[lid]=dict(id=lid,origin_id=a,origin_slot=slot,target_id=b,target_slot=i,type=o["type"]);S["links"].append(L[lid])
def out(a,slot,k=0):
    global lid
    for i in list(S["outputs"][k]["linkIds"]): unlink(i)
    lid+=1;o=N[a]["outputs"][slot];o["links"]=(o.get("links") or [])+[lid];S["outputs"][k]["linkIds"]=[lid]
    L[lid]=dict(id=lid,origin_id=a,origin_slot=slot,target_id=-20,target_slot=k,type="VIDEO");S["links"].append(L[lid])
Y0=5736;col=[0];row=[0]
def put(i,like,title,vals=None,src=None):
    n=copy.deepcopy((src or N)[like]);n.update(id=i,title=title,flags={},order=0,mode=0)
    n["pos"]=[40+col[0]*500,Y0+70+row[0]];row[0]+=max(130,n["size"][1]+60)
    if row[0]>900: row[0]=0;col[0]+=1
    if vals is not None: n["widgets_values"]=vals
    for x in n["inputs"]: x["link"]=None
    for o in n["outputs"]: o["links"]=[]
    n["inputs"]=[x for x in n["inputs"] if not(x["name"].startswith("values.") and x["name"]!="values.a")] if n["type"]=="ComfyMathExpression" else n["inputs"]
    S["nodes"].append(n);N[i]=n;return n
def expr(i,title,code,*src):
    n=put(i,302,title,[code]);a=next(x for x in n["inputs"] if x["name"]=="values.a");k=n["inputs"].index(a)
    for q,(o,sl) in enumerate(src):
        nm="values."+"abcdefgh"[q]
        if q: x=copy.deepcopy(a);x.update(name=nm,label="abcdefgh"[q],localized_name=nm,link=None);n["inputs"].insert(k+q,x)
    for q,(o,sl) in enumerate(src): link(o,sl,i,"values."+"abcdefgh"[q])
def new(i,typ,title,ins,outs,vals):
    n={"id":i,"type":typ,"pos":[40+col[0]*500,Y0+70+row[0]],"size":[340,170],"flags":{},"order":0,"mode":0,"title":title,"inputs":[dict({"localized_name":a,"name":a,"type":t,"link":None},**({"widget":{"name":a}} if wd else {})) for a,t,wd in ins],
       "outputs":[{"localized_name":a,"name":a,"type":t,"links":[]} for a,t in outs],"properties":{"Node name for S&R":typ,"cnr_id":"comfy-core","ver":"0.47.0"},"widgets_values":vals}
    row[0]+=230
    if row[0]>900: row[0]=0;col[0]+=1
    S["nodes"].append(n);N[i]=n
def W(*t):
    for a in t: link(*a)
# ---- two new rows under Length --------------------------------------------------------------------------------
P=next(i for i,x in enumerate(S["inputs"]) if x["name"]=="seconds")+1
for l in S["links"]:
    if l["origin_id"]==-10 and l["origin_slot"]>=P: l["origin_slot"]+=2
hi=next(i for i,x in enumerate(host["inputs"]) if x["name"]=="seconds")+1;names=[x["name"] for x in host["inputs"] if "widget" in x];vi=names.index("seconds")+1;assert len(names)==len(host["widgets_values"])
import uuid
for q,(nm,like,lab,val) in enumerate((("loop","ext_audio","Loop: make a longer video out of several clips",False),("loop_seconds","seconds","Loop: length of the whole video (s)",15.0))):
    a=copy.deepcopy(next(x for x in S["inputs"] if x["name"]==like));a.update(id=str(uuid.uuid4()),name=nm,label=lab,localized_name=nm,linkIds=[]);S["inputs"].insert(P+q,a)
    b=copy.deepcopy(next(x for x in host["inputs"] if x["name"]==like));b.update(name=nm,label=lab,localized_name=nm,link=None);b["widget"]={"name":nm};host["inputs"].insert(hi+q,b);host["widgets_values"].insert(vi+q,val)
for l in w["links"]: assert not(l[3]==host["id"] and l[4]>=hi),l
for x in S["inputs"]+host["inputs"]:
    if x["name"]=="seconds": x["label"]="Length of one clip (s) (24 fps; 5 s = 124 frames)"
host["size"][1]+=48
# ---- the math -------------------------------------------------------------------------------------------------
put(400,325,"Loop",[False]);put(401,10,"Loop: whole video (s)",[15.0]);W((-10,P,400,"value"),(-10,P+1,401,"value"))
expr(402,"Loop on? (not in ControlNet and Ripple)","a and b != 6 and b != 8",(400,0),(1,1))
expr(403,"Whole video in steps of 17 frames (H3 wants 17k + 5)","max(1, ceil((a * 24 - 7) / 17))",(401,0))
expr(404,"How many clips","min(c, max(1, ceil(b / max(0.5, d) - 0.02))) if a else 1",(402,2),(401,0),(403,1),(10,0))
expr(405,"Loop off: keep the result for the next Run, as before","not a",(402,2))
s=put(410,83,"Start Loop (one clip per round)",None,rn);e=put(411,112,"End Loop (collects the clips)",None,rn);c=put(412,113,"Join the clips",None,rn)
if not any(x["name"]=="cache_iterations" for x in s["inputs"]): s["inputs"].append({"localized_name":"cache_iterations","name":"cache_iterations","type":"BOOLEAN","link":None,"widget":{"name":"cache_iterations"}})
W((404,1,410,"mode.num_iterations"),(405,2,410,"cache_iterations"))
FI,LA=(410,1),(410,2)
expr(413,"Frames in this clip (a next clip gets 22 more: they overlap)","17 * (floor(c * (b + 1) / d) - floor(c * b / d)) + (5 if b == 0 else 22) if a else e",(402,2),(410,0),(403,1),(404,1),(11,1))
for n in (91,92,310,311): link(413,1,n,"length")
# ---- the prompt of this clip ------------------------------------------------------------------------------------
new(414,"StringFormat","Which block of the prompt",[("values.a","*",False),("f_string","STRING",True)],[("STRING","STRING")],[r"\A(?:(?:(?!^---).)*^---+[ \t]*\r?\n){{0,{a}}}((?:(?!^---).)*)"])
new(415,"RegexExtract","Prompt of this clip (blocks with --- between them; the last one repeats)",[("string","STRING",True),("regex_pattern","STRING",True),("mode","COMBO",True),("case_insensitive","BOOLEAN",True),("multiline","BOOLEAN",True),("dotall","BOOLEAN",True),("group_index","INT",True)],[("STRING","STRING")],["","","First Group",False,True,True,1])
W((410,0,414,"values.a"),(9,0,415,"string"),(414,0,415,"regex_pattern"))
for n in (91,92,310,311): link(415,0,n,"prompt")
# ---- what the Mode does in this clip ----------------------------------------------------------------------------
expr(416,"Mode: a next clip doesn't read the Extend video again","a if b or a != 7 else 0",(1,1),FI)
expr(417,"First frame: only in the first clip","a and b",(3,2),FI)
expr(418,"Last frame: only in the last clip","a and b",(4,2),LA)
expr(419,"Guide frames: only in the first clip","a and b",(5,2),FI)
for n in (91,310): W((416,1,n,"values.a"),(417,2,n,"switch"),(418,2,n,"switch_1"))
for n in (92,311): link(419,2,n,"switch")
# ---- a next clip starts from the last 22 frames + sound ---------------------------------------------------------
G=next(n for s_ in w["definitions"]["subgraphs"] for n in s_["nodes"] if n["id"]==89);V=next(n for s_ in w["definitions"]["subgraphs"] for n in s_["nodes"] if n["id"]==47);T=next(n for s_ in w["definitions"]["subgraphs"] for n in s_["nodes"] if n["id"]==88);I=next(n for s_ in w["definitions"]["subgraphs"] for n in s_["nodes"] if n["id"]==50)
X={"g":G,"v":V,"t":T,"i":I}
put(420,"v","Last 22 frames + sound of the clip before",None,X);link(410,4,420,"video")
put(421,"g","They start this clip",None,X);put(422,203,"First clip: no start frames")
W((67,0,421,"positive"),(68,0,421,"latent"),(25,0,421,"vae"),(26,0,421,"audio_vae"),(420,0,421,"image"),(420,1,421,"audio"),(421,0,422,"on_false"),(67,0,422,"on_true"),(*FI,422,"switch"),(422,0,202,"on_false"))
put(423,203,"Sound pass: the Mode's empty clip");W((310,0,423,"on_false"),(311,0,423,"on_true"),(2,2,423,"switch"))
put(424,"g","Sound pass: they start this clip",None,X);put(425,203,"Sound pass, first clip: no start frames")
W((313,0,424,"positive"),(423,0,424,"latent"),(25,0,424,"vae"),(26,0,424,"audio_vae"),(420,0,424,"image"),(420,1,424,"audio"),(424,0,425,"on_false"),(313,0,425,"on_true"),(*FI,425,"switch"),(425,0,317,"conditioning"))
# ---- what goes to the next clip ---------------------------------------------------------------------------------
expr(430,"Where the last 22 frames start","max(0, a - 22)",(413,1));expr(431,"The same in seconds","a / 24",(430,1));expr(432,"22 frames in seconds","22 / 24",(413,1))
put(433,"i","Last 22 frames",[0,22],X);put(434,"t","Their sound",[0,60],X);put(435,81,"To the next clip")
W((216,0,433,"image"),(430,1,433,"batch_index"),(198,0,434,"audio"),(431,0,434,"start_index"),(432,0,434,"duration"),(433,0,435,"images"),(434,0,435,"audio"),(435,0,411,"next_iteration_value"))
# ---- the new part of this clip, without the 22 frames that are in there twice --------------------------------------
put(440,"v","This clip (with RIFE: 48 fps)",None,X);link(139,0,440,"video")
fps=next(i for i,x in enumerate(N[440]["outputs"]) if x["name"]=="fps")
expr(441,"First new frame","0 if a else (43 if b > 30 else 22)",FI,(440,fps));expr(442,"First new sound (s)","0 if a else 22 / 24",FI);expr(443,"New sound (s)","(a - (0 if b else 22)) / 24",(413,1),FI)
put(444,"i","New frames",[0,4096],X);put(445,"t","New sound",[0,60],X);put(446,110,"New part, stored as video (saves memory)",None,rn)
W((440,0,444,"image"),(441,1,444,"batch_index"),(440,1,445,"audio"),(442,0,445,"start_index"),(443,0,445,"duration"),(444,0,446,"images"),(445,0,446,"audio"),(440,fps,446,"fps"))
put(447,203,"Loop off: the clip as it is");W((139,0,447,"on_false"),(446,0,447,"on_true"),(402,2,447,"switch"),(447,0,411,"output_value"))
put(448,218,"Loop off: the one clip",[0]);put(449,203,"Result: one clip, or all of them joined")
W((411,0,448,"list"),(411,0,412,"videos.video0"),(448,0,449,"on_false"),(412,0,449,"on_true"),(402,2,449,"switch"))
out(449,0)
# with a 2x upscale H3 makes sizes in steps of 64 and the saved frames are cut to size: the next clip gets the uncut ones, or every clip zooms in a bit
put(436,203,"Frames for the next clip: before the crop");W((131,0,436,"on_false"),(208,0,436,"on_true"),(185,2,436,"switch"),(436,0,433,"image"))
S["groups"].append(dict(copy.deepcopy(S["groups"][-1]),title="13 · Loop: several clips behind each other, each one starts from the last 22 frames + sound of the one before (Loop off = one round)",bounding=[0,Y0,40+(col[0]+1)*500,1230],id=max(g.get("id",0) for g in S["groups"])+1))
S["state"]["lastNodeId"]=max(max(N),S["state"]["lastNodeId"]);S["state"]["lastLinkId"]=lid
for k in("last_link_id","last_node_id"):
    if k in w: w[k]=max(w[k],lid if "link" in k else max(N))
# every widget input that is linked keeps its place; a check that all links agree
for l in S["links"]:
    if l["target_id"]!=-20: assert N[l["target_id"]]["inputs"][l["target_slot"]]["link"]==l["id"],l
    if l["origin_id"]!=-10: assert l["id"] in N[l["origin_id"]]["outputs"][l["origin_slot"]]["links"],l
# ---- notes and App mode -------------------------------------------------------------------------------------------
LOOP="""### New: Loop (off by default)
Makes a longer video out of several clips, in one Run.
1. Turn on **Loop**.
2. **Length of one clip**: 5 s is a good one. It decides how much VRAM a run needs.
3. **Length of the whole video**: 15 s with 5 s clips = 3 clips. The workflow does the math. H3 only takes certain lengths, so the video can be a few frames longer or shorter (15 s comes out as 15.08 s).

Every next clip starts from the last 22 frames and the sound of the clip before. Those 22 frames are cut out again, so nothing is in there twice.

**A prompt for every clip:** put a line with `---` between them. Less prompts than clips: the last one repeats. No `---`: every clip gets the same prompt.

The first frame and the guide frames are for the first clip, the last frame is for the last clip. References work in every clip. **Extend** works too: it goes on from your video. ControlNet and Ripple ignore Loop.

You get the video when the last clip is done. For a very long one: make a minute, check it, then go on from it with Extend + Loop.

"""
for n in w["nodes"]:
    if n["type"] in ("Note","MarkdownNote"):
        v=n["widgets_values"][0].replace("v1.3.1","v1.4.0")
        if n["id"]==95: assert "### How it opens" in v;v=v.replace("### How it opens",LOOP+"### How it opens");n["title"]="How to use · v1.4.0";n["size"][1]+=420
        n["widgets_values"][0]=v
next(n for n in w["nodes"] if n["id"]==96)["pos"][1]+=420
ld=w["extra"]["linearData"]["inputs"];k=ld.index([host["id"],"seconds"]);ld[k+1:k+1]=[[host["id"],"loop"],[host["id"],"loop_seconds"]]
json.dump(w,open(sys.argv[3],"w",encoding="utf-8"),indent=2,ensure_ascii=False);print("ok",len(S["nodes"]))
