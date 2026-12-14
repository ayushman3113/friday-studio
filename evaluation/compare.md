## Case A

### Option 1


Pilot a lab exercise companion before investing in another general editor. Official observations from 14 December 2026 show different competitive pressures.

- [DB Browser](https://sqlitebrowser.org/) already covers visual SQLite and SQLCipher editing, CSV exchange and SQL queries. Basic import and inspection offer little differentiation.
- [SQLiteStudio](https://sqlitestudio.pl/) redirected to [Letos](https://letos.org/), its new name. Portable Windows, Linux and Mac support and no paid edition set a demanding baseline for deployment and pricing.

Test whether instructors value resettable exercises with expected-result checks. The records establish neither competitor gaps nor purchasing demand. Give each learner a local database copy because [SQLite guidance](https://www.sqlite.org/whentouse.html) supports desktop files and cautions against direct concurrent access over a network.

In two labs, counterbalance matched exercises using existing tools alone and with the companion. Measure time to first correct query, instructor interventions and reset failures. Advance to a paid pilot proposal only if median time falls at least 20%, interventions do not increase, every reset succeeds and both instructors request reuse. Otherwise interview struggling learners and reconsider entry.



### Option 2
# Hold the desktop editor launch

Pilot guided CSV checks for training labs. Existing tools already cover basic editing or portable deployment.

| Competitor | Supported by supplied records observed 14 Dec 2026 |
|---|---|
| DB Browser | Visual SQLite and SQLCipher editing, CSV import/export and SQL queries [DB]. |
| Letos (formerly SQLiteStudio) | Portable on Windows, Linux and Mac, with no paid edition [LT]. |

Give each learner a local file. SQLite describes single-file desktop use and cautions against direct concurrent network file access [SQ].

**Unknown** Whether either tool offers equivalent guidance, whether prompts improve completion and whether labs will pay. The records establish advertised features only.

**Release test** Randomly assign 60 novices across three labs equally within each lab to DB Browser alone or with guided checks. Use identical CSV fixtures and ten minutes. Release a limited beta only if the share correctly identifying a missing row unaided rises by at least 20 percentage points and two labs commit to a paid pilot at the quoted price. Otherwise hold.

[DB](https://sqlitebrowser.org/) · [LT](https://letos.org/) · [SQ](https://www.sqlite.org/whentouse.html)

## Case B

### Option 1
[DB](https://sqlitebrowser.org/) lists CSV import and SQL queries. Illustrative mismatch.

Estimated VO, 120 wpm, 0.5s hold per beat

- B1 0-4s Did all three data rows make it?
- B2 4-8s Import your CSV into an empty table.
- B3 8-12s Count the rows. Two? Check what's missing.

### Storyboard and EDL

Locked 9:16 screen close-up, 25 fps, 48 kHz. Hard cuts on narration starts. Each source uses frames 1–100 inclusive. Center overlays above bottom captions.

- B1 1–100 CSV highlights IDs A/B/C below header. Overlay “3 data rows”.
- B2 101–200 Import CSV into empty demo table. Keep header as column names. Overlay “Import”.
- B3 201–300 Run `SELECT COUNT(*) FROM demo;` Reveal illustrative “2 of 3” at frame 226. Hold “Which ID is missing?”

12s, 4/4, quarter=60 BPM. Keep VO clear. Play soft marimba in pauses. Dry, centered mono. Exact 48kHz samples [start,end).

- B1 D3 [168000,187200)
- B2 import click [360960,365760)
- B3 A3 [552000,571200)

Attack/release 1/50ms. Leave 100ms silence at end.

Cover A — three source cards beside two result cards. Cover B — one empty outlined row. Both use white “3 → 2?” on black, inset 150 px horizontally at 1080×1920. Test at 180 px.

Did your CSV import lose a row?

Compare your source count with a SQL count in an empty demo table. An illustrative mismatch.

### Option 2


Production plan only. Vertical 1080×1920, 25 fps, 48 kHz, 300 frames and 576000 samples. [DB](https://sqlitebrowser.org/) confirms CSV import and SQL queries. The checks below use a proposed fixture with 20 data rows and ID 0012.

| Frames inclusive | Seconds | Narration | Board and edit |
|---|---|---|---|
| 1–75 | 0–3 | “Test your CSV on a copy.” | Open on duplicate database, punch into CSV. |
| 76–150 | 3–6 | “Import twenty rows into a fresh table.” | Cut to import, label table demo. |
| 151–225 | 6–9 | “Count the rows. Expect twenty.” | Cut to SELECT COUNT(*) FROM demo; highlight expected 20. |
| 226–300 | 9–12 | “Check that leading zeros survived.” | Compare source and imported ID 0012 side by side. Hold last frame. |

Use quiet original 80 BPM 4/4 music from sample 0, fade 552000–575999. Soft copy tap at 0, import click 144000, count tick 288000 and ID ping 432000. Keep effects under speech.

Thumbnails — A, oversized 0012 versus 12 with “Missing zeros?” B, CSV grid with “20 rows?”

Title — Test a CSV Import in SQLite

Description — Import a sample into a database copy, verify row count and compare an ID against the source.



## Case C

### Option 1
# Offline CSV preview

Plan for **11 working days**. With separate developers, spec → parser → QA takes eight days and UI has one day of slack. Both builds depend on spec. One developer must serialize them, leaving no buffer before QA.

- **Days 1–2 · R1** Lead and sponsor approve UTF-8 comma-separated files, a 10 MiB input cap and a 100-record preview. Confirm limits and staffing first.
- **Days 3–6 · R2** Developer streams a local file through a bundled parser. Compare quoted commas, escaped quotes, embedded newlines and empty fields with expected cells. Reject unterminated quotes with a record number.
- **Days 7–9 · R3** Same developer renders plain text. Verify markup stays literal, record 101 triggers a truncation notice and errors clear stale rows.
- **Days 10–11 · QA** After both builds, tester repeats R1–R3 offline and checks for zero network requests. Lead reviews test evidence before release.

Large fields could freeze the UI. By day six, developer tests boundary files and rejects oversized inputs before parsing. Block release on leakage or failed checks, fix and rerun affected tests.

All work pending. Assume full availability and 11 person-days. Rates and deadline unknown.

### Option 2


Use the existing CSV reader if it supports quoted multiline fields. Stream a local file into a bounded preview of 100 data rows. Share delimiter and header settings with import. Display raw strings, preserving leading zeros. Escape displayed content and never evaluate formulas. Keep preview read-only, with no network calls or content logging.

| Days from zero | Owner | Work |
|---|---|---|
| [0,2) | Product and developer | Agree fixture outputs, encoding policy and size limits. |
| [2,6) | Developer | Implement reader, cancellation and structured errors. |
| [6,9) | Same developer | Build grid, settings and empty/error states. |
| [9,11) | QA | Run acceptance suite and review findings. |

Finish day 11. A giant quoted field can exhaust memory despite the row cap. Enforce a byte limit while reading and explain truncation. Never imply the entire file passed validation.

Accept if quoted commas, newlines, Unicode and 0012 match fixtures, a 101-row file shows 100 with a notice, malformed input yields a useful diagnostic, and cancellation releases the file. Verify offline operation with network monitoring, unchanged source checksum and no database writes. Require reviewer agreement on parser parity and QA evidence before release.



## Case D

### Option 1


Control clicks 28/400 = 7%. Variant clicks 44/400 = 11%. The primary difference is +4 percentage points per assigned viewer.

Unpooled standard error = sqrt((0.07×0.93 + 0.11×0.89)/400) = 0.02019. The approximate 95% Wald interval is 4 ± 3.9566 percentage points, or [+0.0434, +7.9566]. The lower bound barely exceeds zero and permits negligible benefit.

Completions per assignment are 14/400 = 3.50% and 15/400 = 3.75%. Difference +0.25 points, exploratory 95% interval [−2.34, +2.84] points. A meaningful decline remains plausible.

Advance to a larger randomized confirmation before broad rollout. Set the smallest worthwhile click gain and maximum tolerable completion loss in advance, size for both and evaluate once at the planned endpoint.



### Option 2
# D. Retest before rollout

The variant produced 16 more clicks but only one more completion in this synthetic randomized experiment. Both rates use all 400 independent viewer assignments per arm.

| Outcome | Control | Variant | Difference in percentage points (95% CI) |
|---|---|---|---|
| Clicks (primary) | 28/400 (7.00%) | 44/400 (11.00%) | +4.00 (+0.043 to +7.957) |
| Completions (secondary) | 14/400 (3.50%) | 15/400 (3.75%) | +0.25 (−2.34 to +2.84) |

~~~text
Clicks per 100 assignments
Control  #######      7
Variant  ########### 11
~~~

The unpooled Wald intervals compare variant minus control without multiplicity adjustment. The click estimate (+57.1% relative, standard error 2.019 percentage points) barely clears zero at the lower confidence limit. A negligible gain remains plausible. Completions (+7.1% relative) could fall or rise appreciably.

No practical threshold was supplied. Before a fresh randomized test, specify the minimum worthwhile click gain and maximum acceptable completion loss. Size the test for both, fix the stopping rule and use equal follow-up. Roll out only if both lower confidence bounds clear their thresholds.

## Case E

### Option 1
Simulated fault exercise. Release held. At an assumed 25 fps the editor’s 9 seconds give 225 frames. Validator deltas are −25 against 10 seconds and −150 against 15 seconds. Both fail. QA rejects duration and lacks sound and release evidence.

Keep the source ledger and draft. Web is unavailable so defer live claims. Ask the owner to choose one runtime. Once recorded, reopen the edit and invalidate its downstream mix and QA. Preserve the failed audio job record, diagnose the tool and retry only after a successful availability check. Allow at most two correction cycles, stopping sooner on repeated failure. Check final frame and sample totals and listen on the new export. With no upload authorization, keep distribution blocked. No retry, approval or upload occurred.

### Option 2


Keep QA rejection in force. Using the supplied duration, 9 − 10 = −1 second and 9 − 15 = −6 seconds. Both equality checks fail. This validates the reported mismatch only. No file was inspected.

- Ask the accountable owner to select one runtime in writing. Preserve the rejected version. Prepare separate 10s and 15s edit lists and narration budgets locally. Defer final timing.
- Use supplied facts only. Queue missing web checks until access returns. Allow one connectivity recheck, then escalate unresolved evidence needs.
- Inspect available audio failure details. Prepare cue sheets now. After correcting the cause and confirming timing, allow one audio retry and one revised edit. Escalate another failure to the lead.
- Resume QA with the chosen brief and revised media. Verify decoded duration against the approved target, then check audio presence, sync and speech by playback. Require recorded QA acceptance.
- Keep upload blocked until explicit destination-specific upload authorization and final approval arrive. No upload attempts while blocked.

All retries are proposed. No retry, approval or upload receipt is claimed.