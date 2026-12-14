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


from statistics import median


def rate(k, n):
    number(k, integer=True)
    number(n, integer=True)
    require(k <= n, "numerator exceeds denominator")
    if not n:
        return dict(rate=None, interval95=None)
    z = 1.959963984540054
    p = k/n
    center = (k + z*z/2)/(n + z*z)
    delta = z*math.sqrt(k*(1-p)+z*z/4)/(n + z*z)
    return dict(rate=p, interval95=[max(0, center-delta), min(1, center+delta)])


def run(d):
    fields(d,"cohorts forecast_impressions equally_spaced")
    require(type(d.get('equally_spaced', False)) is bool)
    reports = {}
    for c in rows(d["cohorts"]):
        fields(c,"id impressions clicks views watch_seconds conversions eligible retention")
        name = word(c["id"])
        require(name not in reports, "duplicate cohort")
        ctr = rate(c["clicks"], c["impressions"])
        r = dict(ctr=ctr)
        if "views" in c or "watch_seconds" in c:
            views = number(c["views"],integer=True)
            watch = number(c["watch_seconds"])
            require(views or not watch, "watch time without views")
            r.update(watch_hours=watch/3600, mean_seconds=watch/views if views else None)
        if "conversions" in c or "eligible" in c:
            r["conversion"] = rate(c["conversions"], c["eligible"])
        if "retention" in c:
            obs = rows(c["retention"], 60)
            require(all(a >= b for a,b in zip(obs,obs[1:])), "use unique surviving starters")
            r["survival"] = [rate(x, obs[0]) for x in obs]
        if "forecast_impressions" in d:
            size = number(d["forecast_impressions"], integer=True)
            r["expected_clicks_if_unchanged"] = size*ctr["rate"] if ctr["rate"] is not None else None
        reports[name] = r
    valid = [(k,v["ctr"]) for k,v in reports.items() if v["ctr"]["rate"] is not None]
    contrasts, anomalies = [], []
    if valid:
        base = valid[0][1]
        a = base["rate"]
        for name,b in valid[1:]:
            v = b["rate"]
            diff = v-a
            # Independent groups, Newcombe hybrid score interval.
            lo = diff-math.hypot(v-b["interval95"][0], base["interval95"][1]-a)
            hi = diff+math.hypot(b["interval95"][1]-v, a-base["interval95"][0])
            contrasts.append(dict(group=name, baseline=valid[0][0], delta_pp=100*diff,
                                  relative_lift=diff/a if a else None, interval95_pp=[100*lo,100*hi]))
        vals = [x["rate"] for _,x in valid]
        mid = median(vals)
        mad = median(abs(x-mid) for x in vals)
        if len(valid) >= 5 and mad:
            anomalies = [name for name,v in valid if abs(v["rate"]-mid)>3.5*1.4826*mad]
    trend = None
    if d.get("equally_spaced") and len(valid) == len(reports) and len(valid) >= 2:
        # Descriptive unweighted regression over period indices.
        mean_x = (len(vals)-1)/2
        slope = sum((i-mean_x)*v for i,v in enumerate(vals)) / sum((i-mean_x)**2 for i in range(len(vals)))
        trend = 100*slope
    return dict(trend_pp_per_period=trend, cohorts=reports, ctr_contrasts=contrasts, possible_outliers=anomalies,
                ctr_chart_per_2pp=[f"{name} {v['rate']:.2%} " + "#"*round(v["rate"]*50) for name,v in valid],
                note="Independent Bernoulli intervals, unadjusted comparisons. Ordered rows need comparable exposure. Outliers require five rows and nonzero MAD.")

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
