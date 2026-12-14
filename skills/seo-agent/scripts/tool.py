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
    fields(d, "platform title description tags profile opportunities")
    platform = word(d["platform"])
    title = word(d["title"], 500)
    desc = d["description"]
    require(type(desc) is str and desc.strip() and len(desc)<=20000)
    require(all(c.isprintable() or c in "\r\n\t" for c in desc))
    tags = [word(t) for t in rows(d.get("tags",[]),100,0)]
    cost = sum(len(t)+2*(" " in t) for t in tags)+max(0,len(tags)-1)
    if platform=="youtube-video":
        require("profile" not in d,"built-in profile locked")
        limits = dict(title=100,description=5000,tags=500)
    else:
        limits = fields(d["profile"],"title description tags")
        require(len(limits)==3)
    lengths = dict(title=len(title),description=len(desc),tags=cost)
    issues = [k+" exceeds budget" for k,v in lengths.items() if v>number(limits[k],20000,True)]
    if platform=="youtube-video" and any(c in title+desc for c in "<>"):
        issues.append("angle bracket in title or description")
    if len(set(t.casefold() for t in tags))<len(tags):
        issues.append("duplicate tags")
    if platform=="youtube-video" and any(len(t)>100 or (len(t)==1 and ord(t)<256) for t in tags):
        issues.append("tag may be dropped")
    ranking = []
    for row in rows(d.get("opportunities",[]),100,0):
        fields(row,"query relevance gap effort basis")
        score = number(row["relevance"],5)*number(row["gap"],5)/(1+number(row["effort"],5))
        ranking.append(dict(query=word(row["query"]),score=score,basis=word(row["basis"],500)))
    return dict(platform=platform, lengths=lengths, limits=limits, issues=issues,
                provisional_rank=sorted(ranking,key=lambda t:-t["score"]))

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
