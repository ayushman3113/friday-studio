# Input and verification

Run `python -I -B scripts/tool.py` from this skill folder with one UTF-8 JSON object on stdin (256 KiB maximum). Start from examples/input.json. Use only illustrated or documented fields. Extra keys may be ignored. The script returns JSON on stdout. A nonzero exit indicates invalid input. Inspect numeric outputs and any issues even on success.

meter is [numerator, denominator]. beat_unit is the BPM pulse as a fraction of a whole note, default [1,4]. rate is samples per second, optional start is a zero-based sample. Each section has positive bpm and whole bars. Up to 512 total bars and 64 pulses per bar. Grid rounds absolute sample boundaries to nearest, ties to even. End is exclusive. Partial final pulses stop at the barline. No swing, ramps or performance analysis. Example ends at 192000 samples.
