"""Read one bounded JSON object from stdin. No external side effects."""
import json
import math
import sys


def require(ok, reason="invalid value"):
    if not ok:
        raise ValueError(reason)


def obj(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate field")
    return result


def fields(d, keys):
    require(type(d) is dict and set(d) <= set(keys.split()), "unexpected field or non-object")
    return d


def word(s, limit=160):
    require(type(s) is str and 0 < len(s) <= limit and s.strip() == s and s.isprintable(),
            "invalid label or reference")
    return s


def number(n, max_value=10**12, integer=False):
    require((type(n) is int or (not integer and type(n) is float))
            and 0 <= n <= max_value, "number out of range")
    return n


def rows(r, maximum=200, minimum=1):
    require(type(r) is list and minimum <= len(r) <= maximum, "invalid list length")
    return r


def labels(r, minimum=0):
    result = [word(a) for a in rows(r, 200, minimum)]
    require(len(set(result)) == len(result), "duplicate label")
    return result


def run(d):
    fields(d, "tasks risks")
    tasks, release, finish, paths = {}, {}, {}, {}
    for t in rows(d["tasks"]):
        fields(t, "id duration deps resource effort rate acceptance requirements state evidence")
        k = word(t["id"])
        require(k not in tasks, "duplicate task")
        number(t["duration"], 10**6, True)
        t["deps"] = labels(t.get("deps", []))
        t["requirements"] = labels(t.get("requirements", []))
        if "resource" in t:
            word(t["resource"])
        if "acceptance" in t:
            word(t["acceptance"], 1000)
        if "rate" in t:
            number(t["rate"])
            require("effort" in t, "rate requires effort")
        if "effort" in t:
            number(t["effort"])
        state = t.get("state", "pending")
        require(state in ("pending", "running", "failed", "done"), "unknown state")
        if state == "done":
            word(t["evidence"])
        tasks[k] = t
    order = []
    while len(order) < len(tasks):
        ready = sorted(k for k,t in tasks.items() if k not in finish and set(t["deps"]) <= finish.keys())
        require(ready, "cycle or missing dependency")
        for k in ready:
            t = tasks[k]
            pred = max(t["deps"], key=finish.get, default=None)
            finish[k] = finish.get(pred, 0) + t["duration"]
            paths[k] = paths.get(pred, []) + [k]
            order.append(k)
    last = max(order, key=finish.get)
    tail, slots, blocked, trace = {}, {}, set(), {}
    for k in reversed(order):
        tail[k] = tasks[k]["duration"] + max((tail[j] for j in tail if k in tasks[j]["deps"]), default=0)
    while len(slots) < len(order):
        candidates = []
        for k,t in tasks.items():
            if k in slots or not set(t["deps"]) <= slots.keys():
                continue
            start = max([release.get(t.get("resource"), 0)] + [slots[j]["end"] for j in t["deps"]])
            candidates.append((start, -tail[k], k))
        start, _, k = min(candidates)
        t = tasks[k]
        end = start + t["duration"]
        if "resource" in t:
            release[t["resource"]] = end
        if blocked.intersection(t["deps"]) or t.get("state") == "failed":
            blocked.add(k)
        if t.get("state") in ("done", "running"):
            require(all(tasks[j].get("state") == "done" for j in t["deps"]), "unfinished predecessor")
        slots[k] = dict(start=start, end=end, slack=finish[last] - finish[k] + t["duration"] - tail[k],
                        state=t.get("state","pending"), resource=t.get("resource"))
        for r in t["requirements"]:
            trace.setdefault(r, []).append(k)
    risks = []
    for r in rows(d.get("risks", []), 100, 0):
        fields(r, "task probability loss mitigation")
        require(r["task"] in tasks)
        word(r["mitigation"], 500)
        risks.append(dict(**r, exposure=number(r["probability"], 1)*number(r["loss"])))
    counts = {state:sum(row["state"] == state for row in slots.values()) for state in
              ("pending","running","failed","done")}
    return dict(reported_counts=counts, critical_path=paths[last], unconstrained=finish[last], schedule=slots,
                planned_duration=max(s["end"] for s in slots.values()),
                estimated_effort=sum(t["effort"] for t in tasks.values()) if all("effort" in t for t in tasks.values()) else None,
                estimated_cost=sum(t["effort"]*t["rate"] for t in tasks.values()) if all("rate" in t for t in tasks.values()) else None,
                repair_then_recheck=[k for k in order if k in blocked], trace=trace,
                risks=sorted(risks, key=lambda x:-x["exposure"]),
                missing_acceptance=[k for k,t in tasks.items() if "acceptance" not in t])

if __name__ == "__main__":
    try:
        raw = sys.stdin.buffer.read(262145)
        require(len(raw) <= 262144, "payload too large")
        data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=obj,
                          parse_constant=lambda _: require(False))
        print(json.dumps(run(data), allow_nan=False, ensure_ascii=True))
    except (ValueError, KeyError, TypeError, OverflowError, RecursionError, ArithmeticError) as exc:
        print(json.dumps({"error": str(exc)[:120] if type(exc) is ValueError else
                          "invalid or missing field", "accepted": False}))
        sys.exit(2)
