# FRIDAY Studio 2.0

A portable AI workforce for creative production, research, project management and content strategy. Choose one of 15 specialists for a focused task, or use the FRIDAY Master Orchestrator to coordinate work that depends on several deliverables.

[Installation](INSTALLATION.md) · [Example prompts](examples/README.md) · [Capabilities](CAPABILITIES.md) · [Benchmark evidence](EVALUATION.md) · [Release notes](CHANGELOG.md)

## Try a task

**One specialist** — “Use Production Manager to plan two independent jobs of two and three days assigned to one editor. Explain the bottleneck.” The dependency graph permits three days. One editor needs five.

**Coordinated work** — “Use FRIDAY Studio to turn a verified finding into a 30-second explainer. Lock the script before timing picture and sound. Have Quality Director flag unsupported claims and timing gaps. Stop before publishing.”

## How coordination works

```mermaid
flowchart TD
    A[Brief and constraints] --> B{One deliverable?}
    B -->|Yes| C[Selected specialist]
    B -->|No| D[Master builds task graph]
    D --> E[Research and script]
    E --> F[Storyboard]
    E --> G[Sound plan]
    F --> H[Check handoffs and review]
    G --> H
    H -->|Correction| E
    H -->|Accepted| I[Deliverable and evidence]
    C --> I
```

The [master](skills/friday-studio/SKILL.md) records decisions, dependencies and acceptance criteria in a [manifest](orchestration/template.json). Each handoff identifies inputs, output revisions, checks and unresolved issues. The coordinator checks eligibility, requests corrections, invalidates stale work and resumes from validated checkpoints. See the [schema](orchestration/manifest.schema.json), [worker contract](skills/friday-studio/references/workers.md) and [architecture](ARCHITECTURE.md).

Portable mode uses one conversation and labels self-review. Isolated execution requires a host that actually creates separate worker contexts and returns their results. The skills and Python scripts cannot launch those workers. The diagram shows one possible workflow.

## Specialist agents

| Specialist | What its utility checks or calculates |
|---|---|
| Production Manager | Critical path, slack, staffing conflicts and cost |
| Research Agent | Duplicate URLs, claim coverage and conflicting sources |
| Content Strategist | Weighted rankings and sensitivity to changed priorities |
| Scriptwriter | Spoken duration, setup dependencies and revisions |
| Character & World Designer | Identity and continuity across scenes |
| Storyboard Artist | Frame counts, transitions and screen direction |
| Animation Director | Position and segment velocity |
| Music Director | Tempo changes, meter and sample timing |
| Sound Designer | Cue overlaps and short PCM measurements |
| Video Editor | Trims, captions, crop and sync offsets |
| Quality Director | Evidence coverage, regressions and retests |
| Thumbnail Designer | PNG headers, contrast and safe margins |
| SEO Agent | Metadata limits, intent and repeated tags |
| Analytics Agent | Conversion intervals, retention and cohort differences |
| Publishing Agent | Offline rights, approval and scheduling checks |

## Install on one host

Start with [one skill ZIP](claude-skills/) or a [plain Markdown instruction](standalone-instructions/). The individual ZIPs work across supported hosts. See [installation and rollback](INSTALLATION.md) for permission requirements and smoke tests.

| Host | First steps |
|---|---|
| ChatGPT | Add the chosen Markdown to a private Project and request the role. Use native Skills upload where enabled. The [OpenAI package](plugins/openai-friday-studio-2.0.0.zip) requires a compatible plugin distribution surface. Direct combined ZIP import is unverified. |
| Codex | Extract a named folder into `.agents/skills/`, start a new session and invoke `$friday-studio`. For the full suite, unpack the OpenAI package and register its root in a private marketplace. |
| Claude | Extract the release collection once. Upload one named ZIP through the available Skills controls and enable it. |
| Claude Code | Extract the [Claude Code plugin](plugins/claude-code-friday-studio-2.0.0.zip) into a new folder and run `claude --plugin-dir ./that-folder`. Try `/friday-studio-suite:friday-studio`. |

## Run a local check

Each [skill](skills/) includes an example and a standard-library Python utility. From the repository root in a POSIX shell with Python 3.11 or later, run

```sh
python3 -I -B skills/production-manager/scripts/tool.py < skills/production-manager/examples/input.json
```

Compare the JSON with the [recorded output](tests/sample-outputs/production-manager.json). Inspect warnings even on a successful exit. Text-only hosts can follow the instructions manually. No renderer, live data feed, publishing connector or hosted service is included.

## What the internal evaluation found

Both the ordinary assistant and v2 produced usable answers on **15 of 15** specialist briefs. Original roles scored 9 usable, 5 partial and 1 failed. The requested v1 comparison was blocked. A supplemental proxy covered only seven briefs.

On five paired projects the reviewer preferred the coordinated workflow once, the single worker three times and scored one tie. These small, same-family model evaluations establish no general performance advantage over ChatGPT or Claude. [Original scores, revisions and limitations](EVALUATION.md) are preserved.

## Privacy and contributions

Keep private inputs, credentials and unapproved media out of prompts and handoffs. Verify rights and approvals independently before any external action. Review [security and dependencies](SECURITY.md) and [licensing](docs/LICENSING.md). This private release grants no public redistribution rights.

To contribute, add a synthetic regression case and run `python -I -B scripts/check.py` with jsonschema available. Follow the [contribution guide](CONTRIBUTING.md) for package and checksum changes.
