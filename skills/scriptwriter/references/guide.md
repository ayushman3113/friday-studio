# Timed scripts field guide

## Select one structure

- Short film or narrative fiction — show the want through action. Make a choice cost something. End on a changed image that echoes the first.
- YouTube — show a result, explain the question, escalate through evidence and cash out the promise before the invitation.
- Reel — begin on the change, demonstrate in one clear progression and make the final image legible without sound.
- Advertisement — dramatize friction, demonstrate a supported benefit and give one honest next action. Flag comparative claims.
- Documentary — separate testimony, archive, reconstruction and inference. Keep attribution. Never invent a quote.
- Education or technical explainer — activate a misconception, work one concrete example, then ask a transfer question. Preserve units and prerequisites.

Draft row — beat | elapsed range | picture | speaker and spoken line | sound or pause | fact ID. Compare alternative drafts at the same assumed pace. For dialogue, cut lines that state what a visible reaction already shows.

## Timing contract

Require wpm from 20 to 500 and scenes in playback order. Each needs id and spoken, which can be empty for silence. Optional fields are speaker, pause in seconds, requires and establishes for setup IDs, and facts for claims requiring review. Optional global fields are target_seconds, cast and verified lists of speaker and checked claim IDs respectively. Never invent verification.

Time equals spoken token count times 60 divided by wpm plus additional pause. Enter only nonconcurrent holds. Positive over_by_seconds means too long. Missing setup means no earlier beat established that tag. A declared cast enforces speaker membership. The example yields 5 seconds and one unverified claim. Counts approximate whitespace-separated speech and combine hyphenated words. Spell out figures. Overlap, performances and languages without word spacing require actual timed reads. The checker cannot infer meaning or verify factual truth.

## Running the check

From the skill directory, pipe modified example JSON to the utility. In PowerShell use `Get-Content -Raw -Encoding utf8 examples/input.json | python -B scripts/tool.py` for the supplied sample. In a POSIX shell use `python3 -B scripts/tool.py < examples/input.json`. Ensure UTF-8 stdin for non-ASCII data. Use only trusted Python installations. No external packages or network calls. One JSON object per invocation, 256 KiB maximum. Arrays default to at most 500 entries. Use unique trimmed IDs of at most 80 characters. Exit 2 indicates malformed or out-of-bounds input. Exit 0 means analysis ran, so review the findings before forwarding any result.

