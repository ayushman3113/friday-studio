# Scoped worker contract

In Codex explicitly request isolated subagents if the session permits delegation. In Claude Code use the available Agent tool with suitable read-only or restricted subagents. Cap in-flight work at available slots. This skill never supplies permissions. If contexts cannot be isolated, disclose that and use the sequential fallback.

Dispatch template — “Act on [task ID] using [selected skill]. Read only [inputs]. Produce [output] under [constraints]. Tools permitted [list]. No external side effects. Check [acceptance]. Return output, evidence locations, test results, unresolved issues and next dependency. Stop if blocked.”

Use unique destinations, no shared writes. Parent validates and records state. Hash identical requests to avoid repeating retrieval within the same evidence version. Before merging, compare units, source dates, identifier sets and timeline totals. Give the reviewer the original criteria and artifacts without author conclusions. Keep reviews separate from execution authorization.