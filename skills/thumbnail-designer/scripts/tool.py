"""Bounded stdin JSON utility. Read references/contract.md before use."""
import base64
import json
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


def luma(rgb):
    c = [integer(x,0,255)/255 for x in rows(rgb,3,3)]
    return sum(weight * (x/12.92 if x <= 0.04045 else ((x+.055)/1.055)**2.4)
               for weight,x in zip((.2126,.7152,.0722),c))


def run(d):
    w, h = [integer(x,1,50000) for x in rows(d["size"],2,2)]
    issues = []
    if "png_base64" in d:
        import struct
        import zlib
        raw = base64.b64decode(d["png_base64"], validate=True)
        require(raw[:16] == bytes.fromhex("89504e470d0a1a0a0000000d49484452") and len(raw) >= 33,
                "missing PNG IHDR")
        require(zlib.crc32(raw[12:29]) == struct.unpack(">I", raw[29:33])[0], "bad IHDR CRC")
        if struct.unpack(">II",raw[16:24]) != (w,h):
            issues.append("PNG size mismatch")
    pad = integer(d["margin"],0,min(w,h)//2)
    x,y,a,b = [integer(x,0,50000) for x in rows(d["text_box"],4,4)]
    require(a*b > 0, "empty box")
    if min(x,y,w-x-a,h-y-b) < pad:
        issues.append("unsafe text")
    ratio = Fraction(w,h)
    if "aspect" in d:
        p,q = rows(d["aspect"],2,2)
        if ratio != Fraction(integer(p),integer(q)):
            issues.append("aspect mismatch")
    dark, light = sorted([luma(d["text"]), luma(d["background"])])
    contrast = (light+.05)/(dark+.05)
    mobile = integer(d["cap_height"],1,b) * integer(d["preview_width"]) / w
    if contrast < number(d["min_contrast"],1,21):
        issues.append("low contrast")
    if mobile < number(d["min_cap_px"],0):
        issues.append("small type")
    return {"aspect": str(ratio), "contrast": contrast, "preview_cap_px": mobile, "issues": issues}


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

