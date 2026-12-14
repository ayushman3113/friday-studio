"""Offline integration checks. Run with python -B tests/business.py."""
from pathlib import Path
import json
import math
import subprocess
import sys

root = Path(__file__).resolve().parents[1] / "skills"
names = ["production-manager","analytics-agent","quality-director","seo-agent","publishing-agent"]


def sample(i):
    return json.loads((root/names[i]/"examples/input.json").read_bytes())


def check(i, data=None, invalid=False):
    tool = root/names[i]/"scripts/tool.py"
    if data is None:
        data = sample(i)
    raw = data if isinstance(data, bytes) else json.dumps(data).encode()
    result = subprocess.run([sys.executable, "-B", str(tool)], input=raw, capture_output=True, timeout=6)
    assert result.returncode == (2 if invalid else 0), result
    output = json.loads(result.stdout)
    if invalid:
        assert output["accepted"] is False
    return output


for i in range(5):
    check(i, b'{"x":1,"x":1}', True)
    check(i, b" " * 262145, True)
    check(i, b'{"exec":"placeholder"}', True)
    print(names[i], "rejects duplicate keys, oversized input and unrecognized fields")

a = check(0)
assert a["critical_path"] == ["outline","record","mix"]
assert a["unconstrained"] == 7 and a["schedule"]["titles"]["slack"] == 1
assert a["planned_duration"] == 10 and a["estimated_effort"] == 8 and a["estimated_cost"] == 160
assert a["repair_then_recheck"] == ["record","mix"] and a["risks"][0]["exposure"] == 20
d = sample(0)
d["tasks"][0]["deps"] = ["mix"]
check(0,d,True)
print("planning validated critical path, slack, resource leveling, cost, effort, recovery, risk, cycle rejection")

a = check(1)
assert a["cohorts"]["B"]["mean_seconds"] == 40 and a["cohorts"]["A"]["conversion"]["rate"] == .08
assert a["cohorts"]["B"]["expected_clicks_if_unchanged"] == 300
assert math.isclose(a["ctr_contrasts"][0]["delta_pp"],5)
assert math.isclose(a["ctr_contrasts"][0]["relative_lift"],.5)
assert a["ctr_contrasts"][0]["interval95_pp"][0] > 0
d = dict(cohorts=[dict(id=str(i),impressions=100, clicks=n) for i,n in enumerate([49,50,51,50,99])],equally_spaced=True)
a = check(1,d)
assert a["possible_outliers"] == ["4"]
assert math.isclose(a["trend_pp_per_period"],10)
assert math.isclose(a["cohorts"]["1"]["ctr"]["interval95"][0],.40383153,abs_tol=1e-7)
d["cohorts"][0].update(impressions=0,clicks=0)
assert check(1,d)["cohorts"]["0"]["ctr"]["rate"] is None
d["cohorts"][0]["clicks"] = 1
check(1,d,True)
print("analytics validated watch time, conversion, forecast, difference, lift, intervals, trend, outlier and denominators")

a = check(2)
assert a["coverage"] == 2/3 and a["regressions_or_gaps"] == ["credit"]
d = sample(2)
d["checks"].append(dict(d["checks"][0],id="credit"))
assert check(2,d)["verdicts"]["credit"] == "conflict"
d["checks"][0]["version"]="stale"
check(2,d,True)
d = sample(2)
del d["checks"][0]["evidence"]
check(2,d,True)
print("quality validated coverage, regressions, conflicts, stale checks and missing evidence")

a = check(3)
assert a["issues"] == ["duplicate tags"] and a["provisional_rank"][0]["score"] == 5
d = sample(3)
d.update(tags=["new tag"],title="x"*101,description="<missing>")
a = check(3,d)
assert len(a["issues"])==2 and a["lengths"]["tags"]==9
d["platform"]="unverified"
check(3,d,True)
print("SEO validated duplicates, priority, tag budget, prohibited characters, length and unknown profile")

d = sample(4)
assert len(check(4,d)["blockers"]) == 5
for k in ["metadata","rights","platform_policy","disclosure"]:
    d["receipts"][k] = dict(d["receipts"]["quality"])
d["approval"] = dict(check(4,d)["proposal"],reference="synthetic approval")
a=check(4,d)
assert not a["blockers"] and a["executed"] is False
d["visibility"]="public"
assert check(4,d)["blockers"] == ["specific approval"]
d["reviewed_at"]="2027-01-08T09:00:00"
check(4,d,True)
print("publishing validated missing receipts, exact approval, changed visibility, offset requirement and no execution")
