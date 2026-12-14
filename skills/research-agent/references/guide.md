# Evidence brief field guide

## Source triage

For software, pair an exact version and feature query against a migration, limits or deprecation query. Prefer a reproducible test for behavior and the current primary contract for stated guarantees. A vendor page can document its offer but cannot establish customer outcomes. For competitive comparisons normalize tier, billing period, region and feature definitions. Do not treat a missing feature mention as proof of absence. For experiments match denominators, exposure and sample frame. Stop when the decision is supported or additional searching repeats the same origin. Keep retrieval notes short.

Evidence row — claim ID | precise statement | support or opposition | source, date and pinpoint | scope | confidence and reason | next test.

## Ledger contract

Supply sources with id, locator and optional ISO YYYY-MM-DD published, plus one or more claims with id, claim and evidence. Each evidence entry contains source ID in source, stance of supports or opposes, and pin identifying the exact passage. Use an empty list for an unanswered claim. At most 50 references per claim. Keep private paths, credentials and signed URLs out.

URL matching folds host case, default ports and empty root paths and drops fragments and utm_ parameters. Other locators match literally. Manually check redirects, hash routes and copies on other domains. Duplicate candidates share one locator vote. Support coverage counts claims with at least one supporting locator divided by all claims. Uncontested coverage excludes opposed claims. The example yields 0.5 and 0 respectively. A conflict flag reflects supplied stances. The program cannot verify that a publication date or citation is truthful, assess entailment or fetch pages.

## Running the check

From the skill directory, pipe modified example JSON to the utility. In PowerShell use `Get-Content -Raw -Encoding utf8 examples/input.json | python -B scripts/tool.py` for the supplied sample. In a POSIX shell use `python3 -B scripts/tool.py < examples/input.json`. Ensure UTF-8 stdin for non-ASCII data. Use only trusted Python installations. No external packages or network calls. One JSON object per invocation, 256 KiB maximum. Arrays default to at most 500 entries. Use unique trimmed IDs of at most 80 characters. Exit 2 indicates malformed or out-of-bounds input. Exit 0 means analysis ran, so review the findings before forwarding any result.

