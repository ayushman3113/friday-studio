"""Offline routing, graph validation and incremental checkpoint patches. No I/O except JSON streams."""
import hashlib
import json
import re
import sys
from graphlib import TopologicalSorter

ROLES = "production-manager research-agent content-strategist scriptwriter character-world-designer storyboard-artist animation-director music-director sound-designer video-editor quality-director thumbnail-designer seo-agent analytics-agent publishing-agent".split()
STATES = ["Pending","Ready","Running","Awaiting input","Completed","Failed","Blocked","Requires revision","Skipped"]
ROUTES = {
    "research":[(1,[]),(10,[0])],
    "short":[(1,[]),(3,[0]),(5,[1]),(7,[2]),(8,[2]),(9,[2,3,4]),(11,[1]),(12,[0,1]),(10,[5,6,7])],
    "engineering":[(0,[]),(10,[0])],
    "analytics":[(13,[]),(10,[0])],
    "audit":[(9,[]),(8,[]),(10,[0,1])],
    "launch":[(1,[]),(0,[0]),(2,[0]),(12,[2]),(13,[2]),(10,[1,3,4])]
}
def need(test,msg):
    if not test:
        raise ValueError(msg)

def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),"duplicate key")
    return d

def label(s):
    return isinstance(s,str) and bool(re.fullmatch("[a-z][a-z0-9_-]{0,63}",s))

def prose(s):
    return isinstance(s,str) and 0<len(s.strip())<=2048

def strings(v):
    return type(v)==list and len(v)<=128 and all(map(prose,v)) and len(v)==len(set(v))

def route(kind):
    spec=ROUTES.get(kind,[(ROLES.index(kind),[])] if kind in ROLES else [])
    return [{"id":"t"+str(i),"agent":ROLES[a],"deps":["t"+str(j) for j in ds]} for i,(a,ds) in enumerate(spec)]

def validate(m):
    need(set(m)==set("project objective decisions constraints research creative assets history refs tasks".split()),"project fields")
    need(label(m["project"]) and prose(m["objective"]),"project identity")
    for k in ("decisions","constraints","research","creative","assets","history"):
        need(strings(m[k]),k)
    refs=m["refs"]
    need(isinstance(refs,dict) and len(refs)<=256,"refs")
    for k,r in refs.items():
        need(label(k) and isinstance(r,dict) and set(r)=={"description","sha256"} and prose(r["description"]),"reference")
        need(isinstance(r["sha256"],str) and re.fullmatch("[a-f0-9]{64}",r["sha256"]),"sha256")
    need(set(m["research"]+m["creative"]+m["assets"])<=refs.keys(),"missing memory reference")
    tasks=m["tasks"]
    need(type(tasks)==list and 1<=len(tasks)<=64,"task count")
    by={}
    producers={}
    for t in tasks:
        need(isinstance(t,dict) and set(t)==set("id agent objective deps inputs constraints outputs evidence checks status issues next acceptance revisions".split()),"task fields")
        key=t["id"]
        need(label(key) and key not in by and t["agent"] in ROLES and prose(t["objective"]),"task identity")
        by[key]=t
        for k in ("deps","inputs","constraints","outputs","evidence","issues","acceptance"):
            need(strings(t[k]),key+" "+k)
        need(t["acceptance"] and set(m["constraints"])<=set(t["constraints"]),key+" acceptance/constraints")
        need(set(t["inputs"]+t["outputs"]+t["evidence"])<=refs.keys(),key+" unknown artifact")
        need(type(t["revisions"])==int and 0<=t["revisions"]<=2,"revision limit")
        need(t["status"] in STATES and isinstance(t["checks"],dict),"state/checks")
        need(set(t["checks"])<=set(t["acceptance"]) and all(type(v)==bool for v in t["checks"].values()),"invalid check")
        if t["status"]=="Completed":
            need(t["outputs"] and t["evidence"] and not t["issues"] and all(t["checks"].get(k) for k in t["acceptance"]),key+" incomplete evidence")
        if t["status"] in ("Blocked","Failed","Awaiting input","Requires revision","Skipped"):
            need(t["issues"],key+" reason missing")
        for out in t["outputs"]:
            need(out not in producers and out not in t["inputs"],"duplicate output")
            producers[out]=key
    for k,t in by.items():
        need(set(t["deps"])<=by.keys() and (t["next"] is None or (t["next"] in by and t["next"]!=k)),k+" dangling task")
        for ref in t["inputs"]+t["evidence"]:
            if ref in producers and producers[ref]!=k:
                need(producers[ref] in t["deps"],k+" undeclared producer")
    order=list(TopologicalSorter({k:t["deps"] for k,t in by.items()}).static_order())
    ready=[]
    for k in order:
        t=by[k]
        ok=all(by[x]["status"]=="Completed" for x in t["deps"])
        if t["status"] in ("Ready","Running","Completed"):
            need(ok,k+" predecessor unfinished")
            for dep in t["deps"]:
                need(set(by[dep]["outputs"]).intersection(t["inputs"]),k+" disconnected input")
        if ok and t["status"] in ("Pending","Ready"):
            ready.append(k)
    return dict(order=order,eligible=ready,open_tasks=[k for k in order if by[k]["status"] not in ("Completed","Skipped")],
                digest=hashlib.sha256(json.dumps(m,sort_keys=True,separators=(",",":")).encode()).hexdigest())

def main(data):
    if set(data)=={"route"}:
        return {"suggestion":route(data["route"])}
    if set(data)=={"manifest","digest","revise","reason"}:
        m=data["manifest"]
        summary=validate(m)
        need(summary["digest"]==data["digest"],"stale snapshot")
        key=data["revise"]
        need(key in summary["order"] and prose(data["reason"]),"revision input")
        by={t["id"]:t for t in m["tasks"]}
        impacted={key}
        for k in summary["order"]:
            t=by[k]
            if k==key or impacted.intersection(t["deps"]):
                impacted.add(k)
                if k==key:
                    t["revisions"]+=1
                t.update(status="Requires revision" if k==key else "Blocked",issues=[data["reason"]],checks={})
        m["history"].append(f"{summary['digest']} {key} {data['reason']}")
        return {"manifest":m,"summary":validate(m)}
    return validate(data)

if __name__=="__main__":
    try:
        raw=sys.stdin.buffer.read(262145)
        need(len(raw)<=262144,"oversized")
        print(json.dumps(main(json.loads(raw,object_pairs_hook=unique)),allow_nan=False))
    except (TypeError,ValueError,KeyError,RecursionError,OverflowError,AttributeError) as e:
        print(json.dumps({"error":str(e)[:140]}))
        sys.exit(2)
