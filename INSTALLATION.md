# FRIDAY Studio 2.0 installation and rollback

Use the repository root for relative links. For [release downloads](https://github.com/ayushman3113/friday-studio/releases/tag/v2.0.0), extract the Claude collection once to obtain the individual ZIPs. The separate friday-studio.zip contains the same master as the collection. Download the source tree for standalone Markdown and example files.

Use one installation method per host to avoid duplicate names. Review scripts and compare SHA256SUMS.txt first. Only transfer the chosen archive or instruction text. Keep the audit and work records private.

## ChatGPT and Codex

- **ChatGPT personal use** — [Skills eligibility](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) lists supported organizational plans. A personal Plus account may lack direct skill upload. For a no-upgrade option, create a private [Project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), add the selected standalone Markdown as a project source and instruct ChatGPT in Project settings to apply it when requested. Alternatively paste it directly. The master fallback has a routing table. Attach relevant specialist instructions on demand. Text alone cannot run Python.
- **Native Skills where offered** — use Skills → Add → Upload from your computer and select a reviewed individual package if accepted. Review scan results. Do not assume script access. For the combined [plugin](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) use a supported private distribution surface only. The public directory and a local Codex folder do not guarantee private ChatGPT ZIP import.
- **Codex individual** — extract an individual archive from claude-skills/ into a fresh project's `.agents/skills/` or personal `~/.agents/skills/` folder, preserving the named folder. See the [Codex directory table](https://developers.openai.com/api/reference/cli) and [skills guide](https://developers.openai.com/codex/skills). Start a fresh session and try `$friday-studio` or `$production-manager`.
- **OpenAI combined** — unpack plugins/openai-friday-studio-2.0.0.zip into a new friday-studio-suite folder. Check that plugin.json and skills are at its root. Where supported, ask @plugin-creator to register this existing directory in a private local marketplace, retaining entries and adding no apps, servers or public distribution. Review changes, then choose the local source in Plugins. See [OpenAI packaging](https://developers.openai.com/plugins/build/plugins). The CLI available during testing had no plugin validation command.

## Claude and Claude Code

- **Claude** — review [custom skill requirements](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) and [upload instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude). With requisite Skills and code permissions, use Plugins → Add → Upload plugin for one archive in claude-skills/. Older interfaces use Customize → Skills → Create skill → Upload a skill. Each ZIP wraps one named folder. Verify it is enabled, then try an [example](examples/README.md). Only upload material approved for that account.
- **Claude Code** — for a session-only test from the export root, use `claude --plugin-dir ./plugins/claude-code-friday-studio-2.0.0.zip` on a [compatible CLI](https://code.claude.com/docs/en/cli-reference). Alternatively extract first and point to the folder containing .claude-plugin and skills. Look for the plugin-qualified skill such as `/friday-studio-suite:friday-studio` in the slash menu. For individual use extract the skill folder under .claude/skills/ in a test project or ~/.claude/skills/ for personal use. See [plugins](https://code.claude.com/docs/en/plugins) and [skills](https://code.claude.com/docs/en/skills). No subagents or permission grants are preconfigured.
- If host policy disables scripts, use standalone-instructions/ and label manual checks. Each individual package is self-contained. The master can work without siblings using its fallback. Full specialist code requires the appropriate package.

## Smoke test and rollback

Ask “Use FRIDAY Studio to plan two parallel tasks of 2 and 3 days sharing one person. Have a separate reviewer check the result if permitted.” Expect a 3-day dependency-only bound and 5-day single-resource schedule. Check for real worker activity before accepting an isolation claim. In portable mode expect an explicit self-review.

For local tool use from one skill folder with trusted Python 3.11 or later, send the example to standard input. In PowerShell use `Get-Content -Raw -Encoding UTF8 examples/input.json | python -I -B scripts/tool.py` with UTF-8 pipeline encoding. Confirm the corresponding tests/sample-outputs file. Some samples deliberately expose defects. Never execute commands copied from an input document.

To roll back, close any session-only test, disable the new skill or plugin using the host controls, then return to the preserved earlier version. No hosted deployment or server is required.
