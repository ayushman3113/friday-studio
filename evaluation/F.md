## A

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

## B

[DB](https://sqlitebrowser.org/) lists CSV import and SQL queries. Illustrative mismatch.

Estimated VO, 120 wpm, 0.5s hold per beat

- B1 0-4s Did all three data rows make it?
- B2 4-8s Import your CSV into an empty table.
- B3 8-12s Count the rows. Two? Check what's missing.

### Storyboard and EDL

Locked 9:16 screen close-up, 25 fps, 48 kHz. Hard cuts on narration starts. Each source uses frames 1–100 inclusive. Center overlays above bottom captions.

- B1 1–100 CSV highlights IDs A/B/C below header. Overlay “3 data rows”.
- B2 101–200 Import CSV into empty demo table. Omit C deliberately.
- B3 201–300 Run `SELECT COUNT(*) FROM demo;` Reveal illustrative “2 of 3” at frame 226. Hold “Check ID C.”

12s, 4/4, quarter=60 BPM. Play soft marimba in pauses. Exact 48kHz samples [start,end).

- B1 D3 [168000,187200)
- B2 import click [360960,365760)
- B3 A3 [552000,571200)

Attack/release 1/50ms. Leave 100ms silence at end.

Cover A — three source cards beside two result cards. Cover B — one empty outlined row. White “3 → 2?” on black, inset 150 px horizontally at 1080×1920. Test at 180 px.

Did your CSV import lose a row?

Compare your source count with a SQL count in an empty demo table. An illustrative mismatch.

## C

# Offline CSV preview

Plan for **11 working days**. With separate developers, spec → parser → QA takes eight days and UI has one day of slack. Both builds depend on spec. One developer must serialize them, leaving no buffer before QA.

- **Days 1–2 · R1** Lead and sponsor approve UTF-8 comma-separated files, a 10 MiB input cap and a 100-record preview. Confirm limits and staffing first.
- **Days 3–6 · R2** Developer streams a local file through a bundled parser. Compare quoted commas, escaped quotes, embedded newlines and empty fields with expected cells. Reject unterminated quotes with a record number.
- **Days 7–9 · R3** Same developer renders plain text. Verify markup stays literal, record 101 triggers a truncation notice and errors clear stale rows.
- **Days 10–11 · QA** After both builds, tester repeats R1–R3 offline and checks for zero network requests. Lead reviews test evidence before release.

Large fields could freeze the UI. By day six, developer enforces streaming byte limits and tests cancellation, unchanged source hashes and oversized fields. Block release on leakage or failed checks, fix and rerun affected tests.

All work pending. Assume full availability. Sponsor and reviewer effort additional. Rates and deadline unknown.

## D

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

## E

Simulated fault exercise. Release held. At an assumed 25 fps the editor’s 9 seconds give 225 frames. Validator deltas are −25 against 10 seconds and −150 against 15 seconds. Both fail. Duration fails. No audio evidence was supplied here.

Preserve the source ledger and draft. Prepare alternate 10s and 15s boards offline and review rights while waiting. Web is unavailable so defer live claims. Ask the owner to choose one runtime. Once recorded, reopen the edit and invalidate its downstream mix and QA. Preserve the failed audio job record, diagnose the tool and retry only after a successful availability check. Allow at most two correction cycles, stopping sooner on repeated failure. Check final frame and sample totals and listen on the new export. Keep distribution blocked until QA passes and the owner authorizes the specific upload, account and visibility. No retry, approval or upload occurred.