# Input and verification

Run `python -I -B scripts/tool.py` from this skill folder with one UTF-8 JSON object on stdin (256 KiB maximum). Start from examples/input.json. Use only illustrated or documented fields. Extra keys may be ignored. The script returns JSON on stdout. A nonzero exit indicates invalid input. Inspect numeric outputs and any issues even on success.

fps with optional fps_den, rate in Hz and expected_frames are required. Each unique id uses source_frames and one-based inclusive in and through. Optional incoming overlap in frames must leave solo frames on both sides. Triple overlaps unsupported. subtitles are inclusive frame pairs. Optional sync has frame and actual zero-based sample. Sample boundaries round nearest ties even. Optional size and target are width-height pairs assuming square pixels. Optional wav_base64 verifies a short PCM soundtrack against duration and rate. Example cut begins at frame 17 and the click is 1100 samples late.

For authorized local inspection with trusted FFprobe only, use a fixed worker with a short timeout and capped I/O. Pass a small approved WAV on stdin and these fixed arguments as a list without shell expansion. Never accept argument substitutions from data.

`ffprobe -v error -protocol_whitelist pipe -f wav -show_entries stream=codec_name,sample_rate,channels -of json pipe:0`

[FFprobe fields](https://ffmpeg.org/ffprobe-all.html) and [protocol controls](https://ffmpeg.org/ffmpeg-protocols.html). This optional host recipe requires local verification. The bundled utility launches no processes.
