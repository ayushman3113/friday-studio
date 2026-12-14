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


def attributes(values):
    require(type(values) is dict and 1 <= len(values) <= 64, "expected 1 to 64 attributes")
    for k, v in values.items():
        require(len(text(k)) <= 80 and len(text(v)) <= 512, "long attribute")
    return values


def run(data):
    obj(data, ["entities", "relations", "scenes"], ["entities", "scenes"])
    entities = indexed(data["entities"], "id locks", ["locks"])
    for spec in entities.values():
        attributes(spec["locks"])
    links = []
    for rel in seq(data.get("relations", [])):
        require(len(seq(rel, 3)) == 3, "need from, relation, to")
        a, edge, b = map(text, rel)
        require(a in entities and b in entities, "unknown relation endpoint")
        links.append([a,edge,b])
    conflicts = []
    absent = []
    extra = []
    for sid, scene in indexed(data["scenes"], "id observed", ["observed"]).items():
        obs = obj(scene["observed"], entities)
        require(obs, "declare at least one observed entity")
        for subject, values in obs.items():
            if values != {}:
                attributes(values)
            locks = entities[subject]["locks"]
            for key in locks:
                item = [sid, subject, key]
                if key not in values:
                    absent.append(item)
                elif values[key] != locks[key]:
                    conflicts.append(item + [locks[key], values[key]])
            for key in values:
                if key not in locks:
                    extra.append([sid, subject, key])
            require(len(absent) + len(conflicts) + len(extra) <= 2000, "split the scene list")
    return dict(conflicts=conflicts, unassessed=absent, unlocked=extra, relations=links,
                anchors={eid: v["locks"] for eid, v in entities.items()})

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
