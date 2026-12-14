# Character and world continuity field guide

## Design and handoff

Entity card — ID | silhouette and proportions | face or landmark | clothing and materials | labeled hex palette | side-specific marks | world rule | prohibited drift | source version.

Map the doorway, task light, walking route and scale anchor before placing a close-up. For a rule such as “ink fades in direct sun”, state the trigger, visible change and exception. A character who hides a page approaching a window demonstrates the rule. Reconcile mirror images before declaring handedness errors.

Prompt pattern — subject and fixed descriptors, action, location anchors, lighting, framing, palette, medium and allowed variation. Keep seed and reference controls only if the available generator documents them. Compare outputs against reference views individually. Never infer rights from possession.

## Continuity contract

Supply entities with id and locks, a map of attribute names to exact canonical strings. Use up to 64 fields per entity, 80 characters per field name and 512 per value. Optional relations are directed arrays of source ID, relation, destination ID. Each scene needs id and observed, a map from visible entity IDs to their attributes. Use an empty attribute map for an expected but unchecked entity. Omit absent cast members.

Conflicts list scene, entity, attribute, expected and actual. Unassessed lists missing locks. Unlocked lists new attributes. The example produces a brooch conflict and an unassessed window direction. The program performs literal matching only. Synonyms, visual resemblance and spatial logic require review. Keep locked baselines intact. For approved transformations create a separate version and compare subsequent scenes against that version.

## Running the check

From the skill directory, pipe modified example JSON to the utility. In PowerShell use `Get-Content -Raw -Encoding utf8 examples/input.json | python -B scripts/tool.py` for the supplied sample. In a POSIX shell use `python3 -B scripts/tool.py < examples/input.json`. Ensure UTF-8 stdin for non-ASCII data. Use only trusted Python installations. No external packages or network calls. One JSON object per invocation, 256 KiB maximum. Arrays default to at most 500 entries. Use unique trimmed IDs of at most 80 characters. Exit 2 indicates malformed or out-of-bounds input. Exit 0 means analysis ran, so review the findings before forwarding any result.

