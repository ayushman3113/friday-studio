"""Bounded stdin JSON utility. Read references/contract.md before use."""
import base64
import io
import json
import sys
import wave
from fractions import Fraction


def require(test, message):
    if not test:
        raise ValueError(message)


def integer(x, low=1, high=10**9):
    require(type(x) is int and low <= x <= high, f"expected integer {low}..{high}")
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


def wav(data):
    raw = base64.b64decode(data, validate=True)
    with wave.open(io.BytesIO(raw), "rb") as audio:
        channels = integer(audio.getnchannels(), 1, 8)
        width = integer(audio.getsampwidth(), 1, 4)
        count = integer(audio.getnframes(), 1, 196608)
        rate = integer(audio.getframerate(), 1, 384000)
        payload = audio.readframes(count)
        require(len(payload) == count * channels * width, "truncated PCM")
        return {"channels": channels, "bytes_per_sample": width, "sample_frames": count,
                "rate": rate, "seconds": count / rate}, payload


def run(d):
    rate = fps(d)
    sr = integer(d["rate"], 1, 384000)
    total = 0
    cuts = []
    ids = set()
    remaining = 0
    issues = []
    for clip in rows(d["clips"]):
        name = label(clip["id"])
        require(name not in ids, "unique take occurrence id required")
        ids.add(name)
        length = integer(clip["source_frames"])
        start = integer(clip["in"], 1, length)
        stop = integer(clip["through"], start, length)
        duration = stop-start+1
        overlap = integer(clip.get("overlap",0), 0, duration-1)
        require(overlap == 0 or overlap < remaining, "overlap consumes prior clip or triple overlap")
        remaining = duration-overlap
        total -= overlap
        cuts.append({"id": name, "first": total+1, "last": total+duration,
                     "seconds": float(total/rate), "sample": round(total*sr/rate)})
        total += duration
    if total != integer(d["expected_frames"]):
        issues.append("runtime mismatch")
    last = 0
    for a,b in rows(d.get("subtitles",[]),512,0):
        if integer(a) <= last or integer(b) < a or b > total:
            issues.append("subtitle bounds or collision")
        last = b
    expected = round(total*sr/rate)
    result = {"edl": cuts, "frames": total, "seconds": float(total/rate),
              "samples": expected, "issues": issues}
    if "wav_base64" in d:
        meta,_ = wav(d["wav_base64"])
        result["wav"] = meta
        if meta["rate"] != sr or meta["sample_frames"] != expected:
            issues.append("soundtrack clock mismatch")
    if "sync" in d:
        anchor = d["sync"]
        ref = round((integer(anchor["frame"],1,total)-1)*sr/rate)
        result["late_by_samples"] = integer(anchor["actual"],0)-ref
    if "size" in d:
        w,h = [integer(x,1,50000) for x in rows(d["size"],2,2)]
        x,y = [integer(x,1,50000) for x in rows(d["target"],2,2)]
        scale = max(x/w,y/h)
        result["center_crop_source_wh"] = [x/scale,y/scale]
    return result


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

