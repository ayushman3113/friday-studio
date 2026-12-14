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


def identity(locator):
    from urllib.parse import urlsplit
    if "://" not in locator:
        return ("record", locator)
    u = urlsplit(locator)
    require(u.scheme in ("https", "http") and u.hostname and u.username is None,
            "expected public http(s) URL or document identifier")
    port = u.port
    default = 443 if u.scheme == "https" else 80
    pairs = [pair for pair in u.query.split("&")
             if pair and not pair.split("=")[0].lower().startswith("utm_")]
    return (u.scheme, u.hostname, None if port == default else port, u.path or "/", tuple(pairs))


def run(data):
    from datetime import date
    obj(data, ["sources", "claims"], ["sources", "claims"])
    groups = {}
    missing_dates = []
    source_keys = {}
    for source in seq(data["sources"]):
        obj(source, ["id", "locator", "published"], ["id", "locator"])
        key = text(source["id"])
        require(len(key) <= 80 and key not in source_keys, "duplicate or long source id")
        loc = identity(text(source["locator"]))
        source_keys[key] = loc
        groups.setdefault(loc, []).append(key)
        if "published" in source:
            d = text(source["published"])
            require(date.fromisoformat(d).isoformat() == d, "invalid publication date")
        else:
            missing_dates.append(key)
    claims = indexed(data["claims"], "id claim evidence", ["claim", "evidence"])
    mapped = {}
    supported = 0
    usable = 0
    for cid, row in claims.items():
        text(row["claim"])
        signs = {"supports": set(), "opposes": set()}
        for ref in seq(row["evidence"], 50):
            obj(ref, ("source", "stance", "pin"), ("source", "stance", "pin"))
            key = text(ref["source"])
            stance = text(ref["stance"])
            require(key in source_keys and stance in signs, "unknown source or stance")
            text(ref["pin"])
            signs[stance].add(source_keys[key])
        pos, neg = map(len, signs.values())
        status = ("contested" if neg else "supported") if pos else (
            "opposed" if neg else "unmapped")
        supported += int(pos > 0)
        usable += int(status == "supported")
        mapped[cid] = dict(claim=row["claim"], status=status, references=row["evidence"],
                           supporting_locators=pos, opposing_locators=neg,
                           same_locator_conflict=bool(signs["supports"] & signs["opposes"]))
    return dict(claims=mapped, duplicates=[g for g in groups.values() if len(g)>1],
                undated=missing_dates, total=len(claims), support_coverage=supported/len(claims),
                uncontested_coverage=usable/len(claims))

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
