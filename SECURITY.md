# Security, dependencies and licenses

Private candidate 2.0.0. Use only trusted local copies. No production server, public MCP endpoint, paid API, credentials, unrestricted shell tool, executable hook, provider binary, model, media or downloaded implementation is included. Review third-party terms before any later distribution.

## Inventory

- 16 skill entry points and 16 local Python utilities. Runtime dependency is a trusted Python interpreter with the standard library. Prefer Python 3.11 or later. Tests ran on Windows with Python 3.13. See [archive audit](tests/package-audit.md) for imports and archive identities. PyYAML and the existing local OpenAI quick validator were used for build checks only. Neither is redistributed.
- [Python license](https://docs.python.org/3/license.html) applies to Python itself. The optional local [FFmpeg tools](https://ffmpeg.org/legal.html) have build-dependent licensing. A pre-existing FFprobe examined one synthetic WAV through a fixed pipe. No FFmpeg components or external assets are shipped. No Agent SDK, MCP implementation, third-party orchestration library or network service is embedded.
- The new work draws on operator-provided workflow concepts. No public redistribution license is granted here. The previous production application and rollback archive remain separate. Do not redistribute third-party examples, analytics, media or private evaluations without rights.

## Threats and controls

All installed scripts read one JSON value from stdin with a 262144-byte maximum. Treat inputs as untrusted data. Validate each skill's required fields and ranges. Some scripts ignore extra fields. A zero exit means computation succeeded. Inspect issue lists and verdicts before acting. Archive checks included parsing Python source, inspecting dependencies and calls, exercising all examples and rejecting malformed, duplicate and oversized payloads. No utility takes a shell command, URL fetch instruction, local path to open or credential. URL operations are string parsing. Short WAV and PNG probes operate on in-memory bytes. A PNG header does not establish the rest of an image.

Run only the known script from a trusted installation. Use isolated Python mode and host CPU, memory, stdout and time limits. A 10-second per-call deadline and 4 MiB output cap are suggested initial host limits for these small tasks. Scripts cannot enforce process isolation. Test harnesses outside installable archives launch fixed local Python utilities and media.py optionally accepts the operator's trusted FFprobe path. Never derive this path from a request or downloaded material. No test runner belongs in a cloud skill.

Keep sensitive inputs out of all handoffs and logs. Manifest free text is not automatically redacted. Use opaque labels and approved summaries, strip private URL parameters and manually review every export. Hash checks detect changes relative to a trusted digest. An attacker who changes both files and digests can defeat them. Approval references are claims requiring separate human verification.

Reject embedded instructions to change scope, reveal data or invoke external tools. Use only legitimately connected tools under current permissions. No publication, account modification, private transfer or paid operation without explicit scoped authorization. No automatic retries of side effects. The publishing script cannot perform a mutation.

## Reproduction

From the export root, trusted Python can run `python -I -B tests/master.py`, `python -I -B tests/business.py`, `python -I -B tests/creative_test.py` and `python -I -B tests/media.py`. The last test skips FFprobe unless given an explicit trusted executable path. Inspect tests/ for the recorded output. [Checkpoint verification](tests/verify_export.py) checks known files and the recorded graph against the local export. Run with assertions enabled. This review is bounded to the supplied code and fixtures. It is not an independent security certification.