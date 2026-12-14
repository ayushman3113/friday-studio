# Contributing

Use a private branch and a focused pull request. Include the brief, expected output, limits and a synthetic regression case. Keep real account data and private transcripts out of examples.

Use Python 3.11+ with jsonschema installed for verification. Run `python -I -B scripts/check.py` from the repository root. Review archive changes against source. Preserve each host manifest and package layout. To update checksums after reviewing staged files, run `python -I -B scripts/check.py --refresh` and stage SHA256SUMS.txt. Run the checks again before submitting.

Describe which checks were automatic and which required a host. Preserve unsuccessful benchmark results. See [distribution review](docs/LICENSING.md) before contributing external material.
