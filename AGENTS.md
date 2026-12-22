# AGENTS.md – Rules for AI Agents

This file governs how AI agents work, write code, and propose changes in the **CISA KEV Vulnerability Prioritizer** repository.

> If a skill contradicts these rules, `AGENTS.md` always wins.

## Project Map
- `src/kev_check.py` – Main CLI script (Python 3).
- `data/sample_cves.txt` – Sample test data with mixed CVE IDs (no real/sensitive data).
- `README.md` – User documentation, setup, usage, and flowchart.
- `VISION.md` – Long-term goal, target audience, and non-goals.

## Code Standard
- Language: Python 3.10+.
- Start executable scripts with `#!/usr/bin/env python3`.
- Follow PEP 8 for formatting and naming.
- Prefer standard library modules (`argparse`, `json`, `sys`, `csv`, `urllib`).
- Include short docstrings on functions.
- Keep code comments minimal: explain *why*, never *what*. Rules live here, not in code.
- All code, documentation, commits, and PRs must be in **English**.

## Git & AI Attribution Rules
- Work one issue at a time on a dedicated branch (`feat/<issue-number>-<name>`). Never push directly to `main`.
- Commits and PRs created with AI assistance are marked with the line `Assisted-by: OpenCode (<model>)` in the commit message and the `ai-assisted` label on the PR.

## Guardrails
- Never remove `try/except` error handling or clear exit codes (`sys.exit(1)`).
- Never hardcode API keys, passwords, real IP addresses, or personal data.
- Do not install third-party packages without approval in an Issue or PR.
- Human in the loop: always let the user review diffs, run tests, push, and merge.

## Pre-PR Checklist
- [ ] `--help` and `--version` work without errors.
- [ ] Invalid or missing input exits cleanly with an error message and non-zero exit code.
- [ ] Checked with `@security-reviewer`.
- [ ] No secrets or unintended files added. 
