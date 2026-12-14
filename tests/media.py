"""Pass an operator-selected trusted ffprobe binary as the optional first argument."""
import base64
import io
import json
from pathlib import Path
import struct
import subprocess
import sys
import wave
import zlib

root = Path(__file__).resolve().parents[1] / "skills"
checks = 0


def test(name, changes=None, reject=False):
    global checks
    folder = root / name
    data = json.loads((folder / "examples/input.json").read_text(encoding="utf-8-sig"))
    data.update(changes or {})
    p = subprocess.run([sys.executable, "-I", "-B", str(folder / "scripts/tool.py")],
                       input=json.dumps(data).encode(), capture_output=True, timeout=5)
    out = json.loads(p.stdout)
    assert p.returncode == (2 if reject else 0), (name, out)
    checks += 1
    return out


ani, music, sound, edit, thumb = ("animation-director", "music-director", "sound-designer",
                                  "video-editor", "thumbnail-designer")
assert test(ani)["segments"][1]["speed"] == 2
assert len(test(ani, dict(onset=8, max_speed=1))["issues"]) == 2
test(ani, dict(frames=24), True)
assert test(music)["samples"] == 192000
assert test(music, dict(meter=[4,4], beat_unit=[1,4],
                        sections=[dict(bpm=137,bars=100)]))["samples"] == round(400*48000*60/137)
test(music, dict(meter=[4,0]), True)
buf = io.BytesIO()
with wave.open(buf, "wb") as wav:
    wav.setparams((1,2,48000,72000,"NONE","not compressed"))
    wav.writeframes(struct.pack("<hhh",32767,-32768,0)+bytes(71997*2))
raw = buf.getvalue()
audio = dict(wav_base64=base64.b64encode(raw).decode())
assert test(sound, audio)["signal"]["rail_count"] == 2
assert test(sound)["overlaps"][0][2] == 960
test(sound, dict(samples=1000), True)
assert test(edit, audio)["issues"] == []
assert test(edit)["late_by_samples"] == 1100
assert test(edit, dict(subtitles=[[1,20],[20,36]]))["issues"]
test(edit, dict(clips=[]), True)
assert test(thumb)["preview_cap_px"] == 16.875
assert test(thumb, dict(text=[30,35,40]))["contrast"] == 1
def chunk(k,d):
    return struct.pack(">I",len(d))+k+d+struct.pack(">I",zlib.crc32(k+d))
png = (bytes.fromhex("89504e470d0a1a0a")+chunk(b"IHDR",struct.pack(">IIBBBBB",1,1,8,2,0,0,0))
       +chunk(b"IDAT",zlib.compress(bytes(4)))+chunk(b"IEND",b""))
assert "PNG size mismatch" in test(thumb, dict(png_base64=base64.b64encode(png).decode()))["issues"]
test(thumb, dict(png_base64="x"*262145), True)
print(checks, "bounded utility checks passed")
if len(sys.argv) > 1:
    args = [sys.argv[1], "-v", "error", "-protocol_whitelist", "pipe", "-f", "wav",
            "-show_entries", "stream=codec_name,sample_rate,channels", "-of", "json", "pipe:0"]
    result = subprocess.run(args,input=raw,capture_output=True,check=True,timeout=5)
    stream = json.loads(result.stdout)["streams"][0]
    assert stream["codec_name"] == "pcm_s16le" and int(stream["sample_rate"]) == 48000 and stream["channels"] == 1
    print("FFprobe synthetic WAV verified", stream)
