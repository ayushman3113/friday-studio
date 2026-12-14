"""Validate a bounded JSON object on stdin. No file access or network calls."""
import json
import math
import sys


class Invalid(ValueError):
    pass


def require(condition, reason):
    if not condition:
        raise Invalid(reason)


def obj(row, allowed, required=()):
    require(type(row) is dict and set(required) <= row.keys() <= set(allowed),
            "missing or unexpected keys, see input contract")
    return row


def text(value):
    require(type(value) is str and 0 < len(value) <= 8192 and value == value.strip(),
            "expected nonempty trimmed string up to 8192 characters")
    value.encode("utf-8")
    return value


def numeric(value, lo=0, hi=1000000, integer=False):
    require(type(value) in (int, float) and lo <= value <= hi
            and (not integer or type(value) is int), "invalid numeric range or type")
    return value


def seq(value, limit=500, minimum=0):
    require(type(value) is list and minimum <= len(value) <= limit, "invalid array length")
    return value


def names(values, limit=500):
    out = [text(s) for s in seq(values, limit)]
    require(len(out) == len(set(out)), "duplicate identifier")
    return out


def indexed(values, fields, required=()):
    out = {}
    for row in seq(values, minimum=1):
        obj(row, fields.split(), ("id", *required))
        key = text(row["id"])
        require(len(key) <= 80 and key not in out, "invalid or duplicate id")
        out[key] = row
    return out


def unique(items):
    result = dict(items)
    require(len(result) == len(items), "duplicate field")
    return result


def finite(raw):
    n = float(raw)
    require(math.isfinite(n), "invalid number")
    return n


def run(data):
    from fractions import Fraction
    obj(data, ["fps", "runtime_frames", "beats", "shots"], ["fps", "runtime_frames", "shots"])
    fps = seq(data["fps"], 2, 2)
    rate = Fraction(*(numeric(v, 1, 1000000, True) for v in fps))
    require(1 <= rate <= 1000, "invalid frame rate")
    runtime = numeric(data["runtime_frames"], 1, 10000000, True)
    beats = set(names(data.get("beats", [])))
    seen = set()
    rows = []
    notes = []
    cursor = 1
    previous = 0
    last_direction = None
    shots = indexed(data["shots"], "id frames overlap covers event direction bridge", ["frames"])
    for sid, shot in shots.items():
        length = numeric(shot["frames"], 1, 10000000, True)
        overlap = numeric(shot.get("overlap", 0), 0, 10000000, True)
        require(overlap < length and (not overlap or overlap < previous),
                "transition consumes a shot, overlaps another transition or starts before frame one")
        start = cursor - overlap
        end = start + length - 1
        event = shot.get("event")
        if "event" in shot:
            numeric(event, 1, length, True)
        direction = shot.get("direction", "unknown")
        require(direction in ("left", "right", "neutral", "unknown"), "invalid direction")
        bridge = shot.get("bridge", False)
        require(type(bridge) is bool, "bridge must be boolean")
        if (last_direction in ("left", "right") and direction in ("left", "right")
                and direction != last_direction and not bridge):
            notes.append(sid)
        last_direction = direction
        covers = names(shot.get("covers", []))
        seen.update(covers)
        rows.append(dict(id=sid, first=start, last=end, event_frame=start+event-1 if event else None,
                         seconds=str(length / rate), start_seconds=str((start-1) / rate)))
        cursor = end+1
        previous = length - overlap
    total = cursor - 1
    return dict(shots=rows, total_frames=total, seconds=str(total / rate), delta_frames=total-runtime,
                missing_beats=sorted(beats-seen), extra_beats=sorted(seen-beats) if "beats" in data else [],
                direction_flags=notes)

if __name__ == "__main__":
    try:
        raw = sys.stdin.buffer.read(262145)
        require(len(raw) <= 262144, "input exceeds 256 KiB")
        data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique,
                          parse_float=finite, parse_constant=finite)
        result = json.dumps(run(data), allow_nan=False, separators=(",", ":"))
        require(len(result) <= 2097152, "output too large, split the task")
        print(result)
    except (ValueError, OverflowError, TypeError, KeyError, RecursionError) as error:
        safe = str(error) if type(error) is Invalid and len(str(error)) <= 80 else "invalid input"
        print(json.dumps({"error": safe}))
        sys.exit(2)
