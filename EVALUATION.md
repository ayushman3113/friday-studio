# Results and evidence

## Decision

Use individual utilities for repeatable checks. Reserve coordination for work with distinct artifacts or a separate review requirement. Neither improved general intelligence nor a reliable quality advantage over a capable ordinary assistant was demonstrated.

## Specialist comparison

Fifteen fresh [briefs](evaluation/cases.txt) were kept away from the three specialist developers. The coordinator wrote the prompts during development and knew the broad design. This is a small internal holdout with one primary case per role, not an independent public benchmark. Cases were batched within each condition. All answer workers used fresh contexts with the same inherited Codex model configuration, local Python where desired, no live services and a 70-word target excluding schema overhead. The actual backend build, random seed and compute allocations were not exposed.

| Condition | Usable | Partial | Failed | Record |
|---|---:|---:|---:|---|
| A strong ordinary | 15 | 0 | 0 | [Answers](evaluation/A.txt) · [combined A/E log](evaluation/AE-log.txt) |
| B original roles | 9 | 5 | 1 | [Answers](evaluation/B.txt) · [log](evaluation/B-log.txt) |
| C operator v1.0.0 | — | — | — | BLOCKED pending identification of the separate archive |
| Supplemental production-checks 1.0.0 | 7 | 0 | 0 | [Seven covered cases](evaluation/C-proxy.txt) · [log](evaluation/C-log.txt) |
| D enhanced | 15 | 0 | 0 | [Answers](evaluation/D.txt) · [calculation log](evaluation/D-log.txt) |

B received the existing extracted role instructions and schemas. The prior disabled roles supplied directions only. B could not meet the identity contracts in 5 and 11 and omitted the motion calculation in 7. The blind reviewer penalized workflow constraints that are genuine source rules but unnecessary in standalone use. They should not be counted as fabricated source facts. The proxy used the earlier ZIP directly. Its SHA-256 is 5f5cebbebacff7097fab9fe6d18d68e76159b3c22783f72ea7f287918e0669c4. No operator archive was silently reconstructed. D had the additional bundled tools and instructions being evaluated. Its log includes 23 successful JSON calls, with manual checks where an exact utility was unsuitable. No tool can authorize a publication.

[Blinded inputs](evaluation/blind.txt) · [position key](evaluation/key.json) · [judgments](evaluation/ratings.txt) · [per-role results and byte counts](evaluation/decoded.md). Positions were randomly shuffled for each task. A fresh same-family model reviewer used 2 for usable, 1 for material omission and 0 for unusable. Criteria included numerical correctness, instruction adherence, completeness, utility and evidence honesty. The grader could infer some conditions from JSON. No human or independent model family reviewed the work. No fabricated execution was identified among the 15 D answers. This is a screened count on supplied data, insufficient for a general hallucination rate.

## Coordinated comparison

Both workflows received [the same five briefs](evaluation/integrated.txt), source observations, local arithmetic access and a target of 220 words per exercise. The coordinator retrieved the primary pages before dispatch. No worker needed separate web access. A single fresh worker produced [E](evaluation/E.md). Multiple actual workers produced [F before review](evaluation/F-before-review.md). A fresh grader saw [shuffled pairs](evaluation/compare.md). [Position mapping](evaluation/integrated-key.json) and [raw rubric](evaluation/integrated-ratings.md) preserve the initial comparison.

| Task | Blind preference | Reason |
|---|---|---|
| A market research | F | A randomized lab pilot with a decision threshold and buyer commitment |
| B production | E | Checked identifier corruption beyond a count discrepancy |
| C engineering | E | Stronger streaming, cancellation and unchanged-file tests |
| D analytics | Tie | Both found +4 percentage points with 95% bounds near +0.043 and +7.957 |
| E failure recovery | E | Clearer offline work and approval conditions |

The working result is [F after corrections](evaluation/F.md). A [separate reviewer](evaluation/review.md) checked both versions using [the quality utility](evaluation/review-log.txt). The revised scenarios passed as exercises. No real release was approved. Post-review changes do not replace the original scores.

### Dispatch record

- First wave ran the [market](evaluation/lab-log.txt), [scheduler](evaluation/plan-log.txt) and [statistics](evaluation/analysis-log.txt) workers. The market worker also turned a verified capability into a [script](evaluation/script.md).
- After that script arrived, separate [picture](evaluation/cuts-log.txt) and [audio](evaluation/sound-log.txt) contexts worked concurrently on the same beats. The parent applied thumbnail, metadata, timing and rejection checks, integrated the work and assigned a separate reviewer. [Parent tool calls](evaluation/coordinator-log.json) include route probes. Routes were applied by the host and refined manually. Multiple roles shared workers. A script alone never launched workers.
- The [11-task manifest](evaluation/manifest.json) and [validation trace](evaluation/trace.json) reconstruct the handoffs from actual files after execution. They are retrospective checks, not a live scheduling log. All 24 referenced file identities were checked and the restored digest matched. [Simulated blocked state](evaluation/blocked.json) leaves five unresolved tasks and none eligible. Master tests independently demonstrate rejection, correction propagation, retry limits and stale checkpoint handling.

### Repeats and cost

[Ordinary repeats](evaluation/repeat-AE.md), [original](evaluation/repeat-B.txt), [enhanced](evaluation/repeat-D.md) and [tool calls](evaluation/repeat-D-log.txt) revisit 1, 7 and 14. The day-10 schedule, midpoint repair and inconclusive CTR contrast persisted in A and D. B again omitted the motion analysis and rejected hypothetical analytics. The second analytics handoff and recovery check have [separate review](evaluation/repeat-F.md) and [evidence](evaluation/repeat-F-log.txt). Only selected cases were repeated.

Worker log windows were about 82.6 seconds for A plus E together, 48.6 for B, 22.9 for the seven proxy answers and 74.3 for D. These include differing I/O and exclude some setup. F involved five production worker contexts plus the parent, separate QA and blind grading. Earliest scheduler calculations to later board calculations alone spanned over a minute. No reliable isolated E/F latency, token, energy or monetary measurement was available. D returned 4166 bytes versus 3294 for A. F initially returned 5838 versus 5672 for E, before intermediate files and review. Coordination had more total context and a correction pass. Equal output targets did not equalize compute. No paid API was used.

The release does not include live generation, account access, a public endpoint or an installed host. All assessment concerns the recorded tasks, source excerpts and synthetic fixtures. No rendered media was needed.