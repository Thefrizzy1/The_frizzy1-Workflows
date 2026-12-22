"""v1.4.0 -> v1.4.1: the three "length" boxes nothing was connected to now get their number through a wire.
Another node pack can turn every box called "length" into a list with the word "custom" in it (shows as NaN). A wire wins from the box, so that can't break the run anymore."""
import copy,json,sys
w=json.load(open(sys.argv[1],encoding="utf-8"));before=copy.deepcopy(w);G=w["definitions"]["subgraphs"]
used={n["id"] for g in [w]+G for n in g["nodes"]};lid=max([l["id"] for g in G for l in g["links"]]+[w.get("last_link_id",0)]+[g["state"]["lastLinkId"] for g in G]);nid=max(used|{g["state"]["lastNodeId"] for g in G})
POS={50:[30,790],433:[2540,6720],444:[3040,6720]};done=[]
for g in G:
    for t in [n for n in g["nodes"] if n["type"]=="ImageFromBatch"]:
        k=next(i for i,x in enumerate(t["inputs"]) if x["name"]=="length");assert t["inputs"][k]["link"] is None
        v=t["widgets_values"][1];nid+=1;lid+=1;x,y=POS[t["id"]]
        for n in g["nodes"]: assert not(x<n["pos"][0]+n["size"][0] and n["pos"][0]<x+270 and y-30<n["pos"][1]+n["size"][1] and n["pos"][1]-30<y+82),(t["id"],"on top of",n["id"])
        g["nodes"].append({"id":nid,"type":"PrimitiveInt","pos":[x,y],"size":[270,82],"flags":{},"order":0,"mode":0,"title":{22:"22 frames",4096:"All frames (4096 = the most it takes)"}[v],
            "inputs":[{"localized_name":"value","name":"value","type":"INT","widget":{"name":"value"},"link":None}],"outputs":[{"localized_name":"INT","name":"INT","type":"INT","links":[lid]}],
            "properties":{"Node name for S&R":"PrimitiveInt","cnr_id":"comfy-core","ver":"0.47.0"},"widgets_values":[v,"fixed"],"color":t.get("color"),"bgcolor":t.get("bgcolor")})
        g["links"].append({"id":lid,"origin_id":nid,"origin_slot":0,"target_id":t["id"],"target_slot":k,"type":"INT"});t["inputs"][k]["link"]=lid;done.append((t["id"],nid,v))
        for q in g["groups"]:
            b=q["bounding"]
            if t["id"]==50 and b[0]<=t["pos"][0]<b[0]+b[2] and b[1]<=t["pos"][1]<b[1]+b[3]:
                b[3]=max(b[3],y+82+30-b[1])
                for o in g["groups"]:
                    c=o["bounding"];assert o is q or not(b[0]<c[0]+c[2] and c[0]<b[0]+b[2] and b[1]<c[1]+c[3] and c[1]<b[1]+b[3]),("group on group",o["title"])
        g["state"]["lastNodeId"]=max(g["state"]["lastNodeId"],nid);g["state"]["lastLinkId"]=max(g["state"]["lastLinkId"],lid)
assert [d[0] for d in done]==[50,433,444],done
for k,v in (("last_link_id",lid),("last_node_id",nid)):
    if k in w: w[k]=max(w[k],v)
for n in w["nodes"]:
    if n["type"] in ("Note","MarkdownNote"):
        n["widgets_values"][0]=n["widgets_values"][0].replace("Ultimate Max v1.4.0","Ultimate Max v1.4.1")
        if n.get("title"): n["title"]=n["title"].replace("v1.4.0","v1.4.1")
# nothing else may have changed
for a,b in zip([before]+before["definitions"]["subgraphs"],[w]+G):
    N={n["id"]:n for n in b["nodes"]}
    for n in a["nodes"]:
        if "Note" not in n["type"]: assert n["type"]==N[n["id"]]["type"] and n.get("widgets_values")==N[n["id"]].get("widgets_values") and n["pos"]==N[n["id"]]["pos"]
    assert all(l in b["links"] for l in a["links"])
json.dump(w,open(sys.argv[2],"w",encoding="utf-8",newline="\n"),indent=2,ensure_ascii=False);print("ok",done)
