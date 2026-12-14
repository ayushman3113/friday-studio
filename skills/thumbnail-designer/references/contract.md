# Input and verification

Run `python -I -B scripts/tool.py` from this skill folder with one UTF-8 JSON object on stdin (256 KiB maximum). Start from examples/input.json. Use only illustrated or documented fields. Extra keys may be ignored. The script returns JSON on stdout. A nonzero exit indicates invalid input. Inspect numeric outputs and any issues even on success.

size and optional aspect are width-height pairs. text_box is [left, top, width, height] in source pixels. margin applies to all edges. cap_height, preview_width and min_cap_px are pixels. text and background are sRGB byte triples. min_contrast is a user threshold. [Relative luminance](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance) supports the ratio for opaque solid pairs. Example preview cap height is 16.875 pixels. Optional png_base64 checks PNG header and IHDR CRC against declared size only. It does not decode pixels, verify full file integrity, detect text or locate irregular overlays.
