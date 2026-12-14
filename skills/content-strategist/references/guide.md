# Campaign selection field guide

## Design the decision

For one funnel, keep impressions → qualified clicks → trials → activations separate. Use stage-specific denominators in a common attribution window. Avoid counting reach and impressions twice. Compare a low-cost tutorial against a proof-led demo with the same audience and call to action. A simultaneous randomized split is stronger than a before/after comparison. Set a minimum meaningful gain and stopping date before launch. If the experiment cannot distinguish the alternatives, describe inconclusiveness and choose the reversible option.

Calendar row — date | segment | unresolved pain | differentiator | proof | format | owner | stage | action | success rule | decision date.

## Scoring contract

Supply weights as one to sixteen nonnegative criterion weights, ideas as id and ratings with exactly those keys, and optional delta in 0.01–0.95, default 0.2. Total weight must reach 0.0001. Rate each criterion 0–10 with higher always better. Reverse costs into feasibility. Anchor 0 as known mismatch, 5 as partial fit and 10 as directly evidenced fit. Record the reason separately. For missing evidence compare a pessimistic and optimistic rating in separate runs.

The normalized weighted mean ranks ideas. Ties at eight decimals are ordered by ID. The utility changes each weight by plus or minus delta times that weight and renormalizes. It reports scenario leaders and score bounds, not probability or confidence limits. Zero weights stay zero. In the example repair-demo scores 7 and repair-faq scores 6.8. Halving fit reverses them.

## Running the check

From the skill directory, pipe modified example JSON to the utility. In PowerShell use `Get-Content -Raw -Encoding utf8 examples/input.json | python -B scripts/tool.py` for the supplied sample. In a POSIX shell use `python3 -B scripts/tool.py < examples/input.json`. Ensure UTF-8 stdin for non-ASCII data. Use only trusted Python installations. No external packages or network calls. One JSON object per invocation, 256 KiB maximum. Arrays default to at most 500 entries. Use unique trimmed IDs of at most 80 characters. Exit 2 indicates malformed or out-of-bounds input. Exit 0 means analysis ran, so review the findings before forwarding any result.

