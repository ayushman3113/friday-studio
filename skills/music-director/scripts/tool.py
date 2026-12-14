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


def unique(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, "duplicate JSON field")
        result[k] = v
    return result


def invalid(_):
    raise ValueError("invalid constant")


def run(d):
    # BPM refers to pulses of beat_unit, including compound meters.
    top, bottom = d["meter"]
    integer(top, 1, 32)
    require(integer(bottom) in (1, 2, 4, 8, 16, 32), "meter denominator")
    unit = d.get("beat_unit", [1, 4])
    pulse = Fraction(integer(unit[0], 1, 16), integer(unit[1], 1, 64))
    bar = Fraction(top, bottom) / pulse
    rate = integer(d["rate"], 1, 384000)
    start = integer(d.get("start", 0), 0)
    cursor = Fraction(start)
    bar_id = 1
    result = []
    for part in rows(d["sections"], 32):
        bpm = Fraction(str(number(part["bpm"], 1, 1000)))
        length = 60 * rate / bpm
        for _ in range(integer(part["bars"], 1, 256)):
            end = cursor + bar * length
            require(bar_id <= 512 and bar <= 64, "grid too large")
            beats = [round(cursor + i * length) for i in range(math.ceil(bar))]
            result.append({"bar": bar_id, "start": round(cursor), "end": round(end), "beats": beats})
            cursor = end
            bar_id += 1
    return {"samples": round(cursor) - start, "seconds": float((cursor - start) / rate),
            "pulses_per_bar": str(bar), "grid": result}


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

