"""Synthetic state tests, including interruption, stale revisions and graph faults."""
import copy
import json
from pathlib import Path
import runpy
p=Path(__file__).resolve().parents[1]/"skills"/"friday-studio"
api=runpy.run_path(str(p/"scripts/tool.py"))
run=api["main"]
m=json.loads((p/"examples/input.json").read_text())
a,b=m["tasks"]
assert run(m)["eligible"]==[]
for key in api["ROUTES"]:
    route=run({"route":key})["suggestion"]
    assert all(set(t["deps"])<={v["id"] for v in route[:i]} for i,t in enumerate(route))
assert run({"route":"simple greeting"})["suggestion"]==[]
assert [t["agent"] for t in api["route"]("research")]==["research-agent","quality-director"]
print("Routes and no-op passed")
m['refs']={x:dict(description=x,sha256=x*64) for x in ['a','b']}
for t,k in zip([a,b],['a','b']):
    t.update(status='Completed',issues=[],outputs=[k],evidence=[k],checks={t["acceptance"][0]:True})
b['inputs']=['a']
def reject(req):
    try:run(req)
    except ValueError:return
    raise AssertionError("Invalid state accepted")
digest=run(m)['digest']
assert run(json.loads(json.dumps(m)))['digest']==digest
for i,attrs in [(0,dict(deps=['verify'],inputs=['b'])),(0,dict(evidence=[])),(0,dict(status='Running')),
                (1,dict(inputs=[])),(0,dict(outputs=['x'])),(1,dict(id='assess')),(1,dict(deps=['x'])),
                (1,dict(checks={})),(1,dict(next='x')),(1,dict(constraints=[])),(1,dict(status='Unknown')),
                (0,dict(revisions=3)),(0,dict(issues=['unresolved']))]:
    x=copy.deepcopy(m)
    x['tasks'][i].update(attrs)
    reject(x)
print("13 invalid handoffs rejected and digest round trip passed")
req=dict(manifest=m,revise="assess",digest="0"*64,reason="count changed")
reject(req)
for i in range(2):
    req["digest"]=run(m)["digest"]
    result=run(req)
    assert a["status"]=="Requires revision" and b["status"]=="Blocked" and not b["checks"]
    print("Correction",i+1,"invalidated descendants")
req["digest"]=run(m)["digest"]
reject(req)
print("Stale snapshot and third correction rejected")
