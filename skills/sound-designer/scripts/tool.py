"""Bounded stdin JSON utility. Read references/contract.md before use."""
import base64
import io
import json
import math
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
    rate = integer(d["rate"], 1, 384000)
    end = integer(d["samples"])
    cues = []
    collisions = []
    names = set()
    for cue in rows(d.get("cues", []), 64, 0):
        name = label(cue["id"])
        require(name not in names, "duplicate cue")
        names.add(name)
        require(("frame" in cue) != ("start" in cue), "one cue anchor required")
        a = (round((integer(cue["frame"])-1)*rate/fps(d))
             if "frame" in cue else integer(cue["start"], 0))
        b = a + integer(cue["length"])
        require(b <= end, "cue overrun")
        for item in cues:
            overlap = min(item["end"], b) - max(item["start"], a)
            if overlap > 0:
                collisions.append([item["id"], name, overlap])
        cues.append({"id":name, "start":a, "end":b})
    result = {"cues": cues, "overlaps": collisions}
    require(cues or "wav_base64" in d, "need cues or WAV")
    if "wav_base64" in d:
        meta, raw = wav(d["wav_base64"])
        require(meta["rate"] == rate and meta["bytes_per_sample"] == 2, "need matching 16-bit PCM")
        import struct
        pcm = [v for v, in struct.iter_unpack("<h", raw)]
        rms = math.sqrt(sum(v*v for v in pcm)/len(pcm)) / 32768
        result["signal"] = dict(meta, peak=max(map(abs, pcm))/32768,
                                rail_count=sum(v in (-32768,32767) for v in pcm),
                                rms_dbfs=20*math.log10(rms) if rms else None)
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

