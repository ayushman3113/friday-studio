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


from datetime import datetime


def run(d):
    fields(d,"asset destination visibility proposed_at reviewed_at receipts approval")
    binding = {k: word(d[k]) for k in ("asset","destination","visibility","proposed_at")}
    planned, reviewed = [datetime.fromisoformat(word(d[k])) for k in ("proposed_at","reviewed_at")]
    require(planned.tzinfo and reviewed.tzinfo,"include UTC offsets")
    gates = "rights platform_policy disclosure metadata quality".split()
    receipts = fields(d["receipts"]," ".join(gates))
    blocked = []
    for gate in gates:
        if gate not in receipts:
            blocked.append(gate)
            continue
        r = fields(receipts[gate],"passed reference asset")
        require(type(r["passed"]) is bool)
        if r["passed"] and r.get("asset")==binding["asset"]:
            word(r["reference"],500)
        else:
            blocked.append(gate)
    if planned<=reviewed:
        blocked.append("reschedule")
    a = fields(d.get("approval",{}),"asset destination visibility proposed_at reference")
    if any(a.get(k)!=v for k,v in binding.items()) or "reference" not in a:
        blocked.append("specific approval")
    else:
        word(a["reference"],500)
    return dict(proposal=binding, blockers=blocked,
                state="hold" if blocked else "ready for operator verification",
                executed=False, note="No account operation. References and permission require human verification.")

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
