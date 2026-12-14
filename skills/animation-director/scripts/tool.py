"""Bounded stdin JSON utility. Read references/contract.md before use."""
import json
import math
import sys
from fractions import Fraction


def require(test, message):
    if not test:
        raise ValueError(message)


def integer(x, low=1, high=10**9):
    require(type(x) is int and low <= x <= high, f"expected integer {low}..{high}")
    return x


def number(x, low=-10**8, high=10**8):
    require(type(x) in (int, float) and low <= x <= high, "number out of range")
    return x


def rows(x, maximum=128, minimum=1):
    require(type(x) is list and minimum <= len(x) <= maximum, "invalid row count")
    return x


def label(x):
    require(type(x) is str and 0 < len(x.strip()) <= 100, "invalid label")
    return x


def unique(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, "duplicate JSON field")
        result[k] = v
    return result


def invalid(_):
    raise ValueError("invalid constant")


def fps(d):
    return Fraction(integer(d["fps"], 1, 1000000), integer(d.get("fps_den", 1), 1, 100000))


def point(v):
    return [number(x) for x in rows(v, 3, 3)]


def run(d):
    rate = float(fps(d))
    end = integer(d["frames"])
    target = integer(d["onset"], 1, end)
    limit = number(d["max_speed"], 0)
    keys = rows(d["keys"], 512, 2)
    issues = []
    segments = []
    prev = None
    frames = []
    for key in keys:
        f = integer(key["frame"], 1, end)
        pos = point(key["position"])
        label(key["pose"])
        if frames:
            require(f > frames[-1], "keys must increase")
            dt = (f - frames[-1]) / rate
            v = [(a-b)/dt for a,b in zip(pos, old)]
            speed = math.hypot(*v)
            acc = None if prev is None else math.dist(v, prev) * 2 / (dt+prev_dt)
            if speed > limit:
                issues.append(["speed", f])
            if acc is not None and "max_accel" in d and acc > number(d["max_accel"], 0):
                issues.append(["acceleration", f])
            segments.append({"to": f, "speed": speed, "acceleration": acc})
            prev, prev_dt = v, dt
        elif "previous_exit" in d:
            exit_state = d["previous_exit"]
            if (point(exit_state["position"]) != pos or exit_state["pose"] != key["pose"]):
                issues.append(["entry mismatch", f])
        old = pos
        frames.append(f)
    if frames[0] != 1 or frames[-1] != end:
        issues.append(["missing boundary keys"])
    if target not in frames:
        issues.append(["missing onset key", target])
    return {"segments": segments, "issues": issues}


if __name__ == "__main__":
    try:
        raw = sys.stdin.buffer.read(262145)
        require(len(raw) <= 262144, "input exceeds 256 KiB")
        request = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique, parse_constant=invalid)
        answer = run(request)
        print(json.dumps(answer, allow_nan=False))
    except Exception as exc:
        reason = str(exc)[:140] if type(exc) is ValueError else "check input fields and types"
        print(json.dumps({"error": reason}))
        sys.exit(2)

