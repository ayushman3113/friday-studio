# Storyboard and coverage field guide

## Shot template

| ID | Beat | First–last | Overlap | Lens or scale and camera | Blocking and gaze | First event | Exit and entry | Sound |
|---|---|---|---|---|---|---|---|---|

For a conversation mark the line connecting subjects. Keep opposing gaze directions and match gaze height to target height. A wide reset or visible crossing can motivate a new axis. A rightward exit usually resumes entering from the left moving right. Avoid mirroring lettering, scars or handed props. For a reveal name the occluder and compare the prior frame against the onset frame. Leave enough unobscured frames to read essential text.

## Timeline contract

Supply fps as integer numerator and denominator, runtime_frames as positive approved total, optional beats as a unique ID list and shots in order. Each shot has id and positive integer frames including transitions. Optional overlap is the integer frame count shared with the preceding shot. Optional event is a one-based local onset. covers lists beat IDs. direction is left, right, neutral or unknown. Set bridge true only for a justified incoming direction change.

Global start equals one plus the previous end minus overlap. Event equals start plus local frame minus one. A positive delta_frames means overrun. Durations use exact rational seconds, never drop-frame labels. The utility requires at least one nonoverlapped frame per shot and flags adjacent unbridged reversals. The example starts close on frame 23 with event 29 and total 48. Hold approval on nonzero delta, uncovered beats or unexplained changes. Physical camera feasibility, gaze and artwork require separate inspection.

## Running the check

From the skill directory, pipe modified example JSON to the utility. In PowerShell use `Get-Content -Raw -Encoding utf8 examples/input.json | python -B scripts/tool.py` for the supplied sample. In a POSIX shell use `python3 -B scripts/tool.py < examples/input.json`. Ensure UTF-8 stdin for non-ASCII data. Use only trusted Python installations. No external packages or network calls. One JSON object per invocation, 256 KiB maximum. Arrays default to at most 500 entries. Use unique trimmed IDs of at most 80 characters. Exit 2 indicates malformed or out-of-bounds input. Exit 0 means analysis ran, so review the findings before forwarding any result.

