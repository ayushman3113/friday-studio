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
    fields(d,"version requirements checks previous_passes")
    version = word(d["version"])
    need = labels(d["requirements"],1)
    prior = labels(d.get("previous_passes",[]))
    grouped = {k: [] for k in need}
    for check in rows(d["checks"],200,0):
        fields(check,"id version result evidence severity correction retest")
        require(check["id"] in grouped,"unknown requirement")
        require(word(check["version"]) == version,"stale check")
        require(check["result"] in ("pass","fail","unassessed"))
        if check["result"] != "unassessed":
            word(check["evidence"],1000)
        if check["result"] == "fail":
            require(check["severity"] in ("minor","major","critical"))
            word(check["correction"],1000)
            word(check["retest"],1000)
        grouped[check["id"]].append(check)
    verdicts = {}
    for k, checks in grouped.items():
        outcomes = {item["result"] for item in checks}
        verdicts[k] = ("conflict" if {"pass","fail"} <= outcomes else "fail" if "fail" in outcomes
                       else "pass" if outcomes == {"pass"} else "unassessed")
    return dict(version=version, verdicts=verdicts, regressions_or_gaps=[k for k in prior if verdicts.get(k)!="pass"],
                coverage=sum(x in ("pass","fail") for x in verdicts.values())/len(need),
                evidence_record_complete=all(x=="pass" for x in verdicts.values()),
                fixes=[c for c in d["checks"] if c["result"]=="fail"],
                limitation="Structural check only. Evidence contents require review.")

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
