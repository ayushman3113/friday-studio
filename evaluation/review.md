# Quality Director review of F.md

Separate reviewer context, same model family as creator. No independent-model verification. I read integrated.txt and both versions of F.md. Judgments cover the supplied exercises only. No production release is approved. Source scope is the supplied 14 Dec 2026 observations. No live sources, account access, media or execution receipts were used.

## Decisions

| Case | Initial 70d85335 | Revised 9d30c754 | Evidence and retest |
|---|---|---|---|
| A | Pass | Pass | Lines 3–18 match DB editing, SQLCipher, CSV and queries, LT rename, portability and pricing, and SQ local use and network warning. Lab demand stays unknown. The 60-person test has both a 20-point and two-lab gate. No adoption claimed. |
| B | Pass with polish | Pass | Lines 22–50 cite DB capabilities and label the mismatch illustrative. Original did not explain how two rows result. Revision deliberately omits C and names it on screen. The count alone cannot identify C. The board supplies that evidence. Both covers, title and description remain. Timing checked below. |
| C | Pass with polish | Pass | Lines 56–65 give 2 + 4 + 3 + 2 = 11 days. Parallel staffing gives 2 + max(4,3) + 2 = 8 and one UI slack day. Revision clarifies reviewer effort beyond the original 11 person-days and adds cancellation and unchanged-file checks. R1–R3 include parsing fixtures, literal display, truncation and offline QA. All tests pending. |
| D | Pass | Pass | Lines 71–86 use 400 per arm for both outcomes, match the recomputation below and defer rollout pending thresholds. The chart agrees with the rates. |
| E | Pass with polish | Pass | Lines 90–92 give 9 × 25 = 225 against 250 and 375, short by 25 and 150. Rejection holds under either brief. Revision adds offline boards and rights review, limits claims about audio evidence and requires QA plus explicit upload scope. Runtime choice precedes recut and mix review. Audio availability precedes retry. Stop after two cycles or repeated failure. No retry or upload claimed. |

## Independent arithmetic and limits

B has three seven-word lines at two words per second, leaving 0.5 s each. Frames 1–300 cover 12 s at 25 fps, or 576000 samples. Frame 226 starts at 9 s. Dividing cue boundaries by 48000 gives 3.5–3.9, 7.52–7.62 and 11.5–11.9 s, all within estimated pauses. Final silence is 4800 samples. Render, playback, listening and thumbnail readability remain unassessed.

D uses variant minus control ± 1.96 times the square root of the sum of each arm's p(1−p)/400. Python recomputation in percentage points gives clicks 7% to 11%, +4, SE 2.018663, interval [0.043421, 7.956579]. Completions move from 3.5% to 3.75%, +0.25, SE 1.321635, interval [−2.340404, 2.840404]. Relative gains round to 57.1% and 7.1%.

No required exercise changes remain. I flagged B's initial 222 whitespace tokens including Markdown for trimming. It had 209 words excluding punctuation-only tokens. Revised A–E have 178, 209, 201, 175 and 145 whitespace tokens even counting formatting within each section. No unsupported execution claims found. E remains blocked for real release.

The structural tool log records a revised snapshot first because the file changed between inspection and logging. I then reproduced the original bytes in memory, verified the original SHA-256, logged that baseline and reran the revised checks with prior passes. See review-log.txt for exact inputs and outputs. Structural coverage reports recorded decisions only.
