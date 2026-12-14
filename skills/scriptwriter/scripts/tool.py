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
    import re
    obj(data, ["wpm", "target_seconds", "cast", "verified", "scenes"], ["wpm","scenes"])
    pace = numeric(data["wpm"], 20, 500)
    cast = set(names(data.get("cast", [])))
    verified = set(names(data.get("verified", [])))
    scenes = indexed(data["scenes"], "id speaker spoken pause requires establishes facts", ["spoken"])
    known = set()
    elapsed = 0
    words = 0
    rows = []
    for sid, row in scenes.items():
        line = row["spoken"]
        require(isinstance(line, str) and len(line) <= 8192, "invalid spoken line")
        if line:
            text(line)
        speaker = text(row["speaker"]) if "speaker" in row else None
        count = len(re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", line))
        pause = numeric(row.get("pause", 0), 0, 86400)
        duration = 60 * count / pace + pause
        missing = sorted(set(names(row.get("requires", []))) - known)
        pending = sorted(set(names(row.get("facts", []))) - verified)
        rows.append(dict(id=sid, start=round(elapsed, 4), end=round(elapsed + duration, 4),
                         words=count, missing_setup=missing, unverified_facts=pending,
                         cast_mismatch="cast" in data and bool(line) and speaker not in cast,
                         empty_duration=duration == 0))
        elapsed += duration
        words += count
        known.update(names(row.get("establishes", [])))
    out = dict(scenes=rows, words=words, seconds=round(elapsed, 4))
    if "target_seconds" in data:
        target = numeric(data["target_seconds"], 0.01, 86400)
        out["over_by_seconds"] = round(elapsed - target, 4)
    return out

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
