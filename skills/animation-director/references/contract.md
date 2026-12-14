# Input and verification

Run `python -I -B scripts/tool.py` from this skill folder with one UTF-8 JSON object on stdin (256 KiB maximum). Start from examples/input.json. Use only illustrated or documented fields. Extra keys may be ignored. The script returns JSON on stdout. A nonzero exit indicates invalid input. Inspect numeric outputs and any issues even on success.

frames and onset are one-based. fps is the numerator with optional fps_den. keys contain frame, pose and XYZ position in common units. Supply max_speed and optionally max_accel and previous_exit with pose and position. Compare each segment's average velocity and vector acceleration between midpoint times against limits. Strict pose and coordinate equality at the cut is a heuristic. A motivated discontinuity needs explicit review. No interpolation, collision proof or visual verification. The example reaches speed 2 and acceleration magnitude 5.3333.
