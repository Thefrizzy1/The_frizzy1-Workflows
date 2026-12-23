"""v1.4.1 -> v1.5.0: new switch "Reference sound: put its own file on the video", off by default.
H3 never plays the Reference sound itself, it makes new sound after it. With the switch on, the saved video gets the file itself as its sound.
Off = everything as in v1.4.1 (the new switch is lazy: the file is only read when it is on). Loop ignores it."""
import copy,json,sys,uuid
w=json.load(open(sys.argv[1],encoding="utf-8"));before=copy.deepcopy(w)
OLD,NEW="v1.4.1","v1.5.0"
S=next(s for s in w["definitions"]["subgraphs"] if any(n["id"]==301 for n in s["nodes"]));host=next(n for n in w["nodes"] if n["type"]==S["id"])
N={n["id"]:n for n in S["nodes"]};L={l["id"]:l for l in S["links"]}
lid=max([l["id"] for g in w["definitions"]["subgraphs"] for l in g["links"]]+[w.get("last_link_id",0)]+[g["state"]["lastLinkId"] for g in w["definitions"]["subgraphs"]])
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
# ---- one new row under Better sound ---------------------------------------------------------------------------
NAME,LABEL="ref_clean","Reference sound: put its own file on the video (clean sound)"
P=next(i for i,x in enumerate(S["inputs"]) if x["name"]=="better_sound")+1
for l in S["links"]:
    if l["origin_id"]==-10 and l["origin_slot"]>=P: l["origin_slot"]+=1
hi=next(i for i,x in enumerate(host["inputs"]) if x["name"]=="better_sound")+1;names=[x["name"] for x in host["inputs"] if "widget" in x];vi=names.index("better_sound")+1;assert len(names)==len(host["widgets_values"])
a=copy.deepcopy(next(x for x in S["inputs"] if x["name"]=="better_sound"));a.update(id=str(uuid.uuid4()),name=NAME,label=LABEL,localized_name=NAME,linkIds=[]);S["inputs"].insert(P,a)
b=copy.deepcopy(next(x for x in host["inputs"] if x["name"]=="better_sound"));b.update(name=NAME,label=LABEL,localized_name=NAME,link=None);b["widget"]={"name":NAME};host["inputs"].insert(hi,b);host["widgets_values"].insert(vi,False)
for l in w["links"]: assert not(l[3]==host["id"] and l[4]>=hi),l
ld=w["extra"]["linearData"]["inputs"]  # app mode: better_sound is not in it, so the new switch stays out too
host["size"][1]+=24
# ---- three new nodes in group 12, in a free spot ---------------------------------------------------------------
grp=next(q for q in S["groups"] if q["title"].startswith("12 "));gx,gy,gw,gh=grp["bounding"]
def free(x,y,wd,ht):
    return all(not(x<n["pos"][0]+n["size"][0]+30 and n["pos"][0]<x+wd+30 and y<n["pos"][1]+n["size"][1]+50 and n["pos"][1]-50<y+ht) for n in S["nodes"])
spot=next(((x,y) for y in range(int(gy)+110,int(gy+gh)-470,10) for x in range(int(gx)+40,int(gx+gw)-520,10) if free(x,y,480,440)),None)
if spot is None:
    grp["bounding"][3]+=520;spot=(int(gx)+40,int(gy+gh)+30)
    for o in S["groups"]:
        c=o["bounding"];assert o is grp or not(gx<c[0]+c[2] and c[0]<gx+gw and gy<c[1]+c[3] and c[1]<gy+grp["bounding"][3]),("group on group",o["title"])
X,Y=spot;nid=max(max(N),S["state"]["lastNodeId"],w.get("last_node_id",0))
def put(like,title,vals,y,size=None):
    global nid
    nid+=1;n=copy.deepcopy(N[like]);n.update(id=nid,title=title,flags={},order=0,mode=0,pos=[X,Y+y],widgets_values=vals)
    if size: n["size"]=size
    for x in n["inputs"]: x["link"]=None
    for o in n["outputs"]: o["links"]=[]
    S["nodes"].append(n);N[nid]=n;return nid
sw=put(325,"Reference sound: its own file on the video",[False],0)
ex=put(402,"Its own file on the video? (not with Loop)",["a and not b"],110,[424,200])
N[ex]["inputs"]=[x for x in N[ex]["inputs"] if not x["name"].startswith("values.") or x["name"] in ("values.a","values.b")]
assert [x["name"] for x in N[ex]["inputs"] if x["name"].startswith("values.")]==["values.a","values.b"]
pk=put(198,"Sound on the video: H3's, or the Reference sound's own file",[False],360)
link(-10,P,sw,"value");link(sw,0,ex,"values.a");link(402,2,ex,"values.b")
src=L[N[81]["inputs"][next(k for k,x in enumerate(N[81]["inputs"]) if x["name"]=="audio")]["link"]];assert src["origin_id"]==198
RA=next(i for i,x in enumerate(S["inputs"]) if x["name"]=="ref_audio")
link(198,0,pk,"on_false");link(-10,RA,pk,"on_true");link(ex,2,pk,"switch");link(pk,0,81,"audio")
S["state"]["lastNodeId"]=nid;S["state"]["lastLinkId"]=lid
for k,v in (("last_link_id",lid),("last_node_id",nid)):
    if k in w: w[k]=max(w[k],v)
# ---- notes ----------------------------------------------------------------------------------------------------
HOW="""### New: the Reference sound's own file on the video (off by default)
H3 never plays your **Reference sound** itself. It makes new sound that sounds like it, and that copy can come out metallic.

Turn on **Reference sound: put its own file on the video** and the saved video gets your file as its sound, untouched. H3 still hears the sound while it makes the clip.

- Switch on the **Reference sound** box first (Ctrl+B) and write `<Audio 1>` in the prompt. It works in R2V, Multiframe and ControlNet.
- Use a sound that is as long as the clip. A longer one is cut off at the end of the clip.
- Loop ignores this switch.

"""
INP=" Turn on **Reference sound: put its own file on the video** on the node if you want the file itself as the sound of the video."
done=set()
for n in w["nodes"]:
    if n["type"]!="MarkdownNote": continue
    t=n["widgets_values"][0]
    if "### New: Loop" in t: t=t.replace("### New: Loop",HOW+"### Loop",1);n["size"][1]+=300;done.add("how")
    k="H3 makes new sound that sounds like it. Optional."
    if k in t: t=t.replace(k,k+INP,1);n["size"][1]+=40;done.add("inp")
    n["widgets_values"][0]=t.replace("Ultimate Max "+OLD,"Ultimate Max "+NEW)
    if n.get("title"): n["title"]=n["title"].replace(OLD,NEW)
assert done=={"how","inp"},done
# nothing else may have changed
for a,b in zip([before]+before["definitions"]["subgraphs"],[w]+w["definitions"]["subgraphs"]):
    M={n["id"]:n for n in b["nodes"]}
    for n in a["nodes"]:
        if "Note" not in n["type"] and n is not next((x for x in before["nodes"] if x["id"]==host["id"]),None): assert n["type"]==M[n["id"]]["type"] and n.get("widgets_values")==M[n["id"]].get("widgets_values") and n["pos"]==M[n["id"]]["pos"],n["id"]
import os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","..","scripts"));from match_named import match;named=match(w)   # the second copy of the settings (ComfyUI 0.49 reads it)
json.dump(w,open(sys.argv[2],"w",encoding="utf-8",newline="\n"),indent=2,ensure_ascii=False);print("ok nodes",sw,ex,pk,"at",spot,"input slot",P)
