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
    obj(data, ["weights", "ideas", "delta"], ["weights", "ideas"])
    weights = data["weights"]
    require(type(weights) is dict and 1 <= len(weights) <= 16, "need 1 to 16 weights")
    for key, value in weights.items():
        require(len(text(key)) <= 80, "long criterion")
        numeric(value, 0, 10000)
    require(sum(weights.values()) >= 0.0001, "weights sum too small")
    delta = numeric(data.get("delta", 0.2), 0.01, 0.95)
    ideas = indexed(data["ideas"], "id ratings", ["ratings"])
    for idea in ideas.values():
        for score in obj(idea["ratings"], weights, weights).values():
            numeric(score, 0, 10)

    def rank(w):
        total = math.fsum(w.values())
        raw = [(key, math.fsum(value * idea["ratings"][k] for k, value in w.items()) / total)
               for key, idea in ideas.items()]
        return sorted([(k, round(s, 8)) for k, s in raw], key=lambda pair: (-pair[1], pair[0]))

    base = rank(weights)
    bounds = {key: [score, score] for key, score in base}
    scenarios = []
    for key in weights:
        for sign in (-1, 1):
            w = weights.copy()
            w[key] *= 1 + sign * delta
            ranking = rank(w)
            for candidate, score in ranking:
                lo, hi = bounds[candidate]
                bounds[candidate] = [min(lo, score), max(hi, score)]
            scenarios.append(dict(criterion=key, relative_change=sign*delta,
                                  leaders=[k for k,s in ranking if s == ranking[0][1]]))
    return dict(ranking=base, score_bounds=bounds, sensitivity=scenarios)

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
