# Offline CSV preview

Plan for **11 working days**. With separate developers, spec → parser → QA takes eight days and UI has one day of slack. Both builds depend on spec. One developer must serialize them, leaving no buffer before QA.

- **Days 1–2 · R1** Lead and sponsor approve UTF-8 comma-separated files, a 10 MiB input cap and a 100-record preview. Confirm limits and staffing first.
- **Days 3–6 · R2** Developer streams a local file through a bundled parser. Compare quoted commas, escaped quotes, embedded newlines and empty fields with expected cells. Reject unterminated quotes with a record number.
- **Days 7–9 · R3** Same developer renders plain text. Verify markup stays literal, record 101 triggers a truncation notice and errors clear stale rows.
- **Days 10–11 · QA** After both builds, tester repeats R1–R3 offline and checks for zero network requests. Lead reviews test evidence before release.

Large fields could freeze the UI. By day six, developer tests boundary files and rejects oversized inputs before parsing. Block release on leakage or failed checks, fix and rerun affected tests.

All work pending. Assume full availability and 11 person-days. Rates and deadline unknown.
