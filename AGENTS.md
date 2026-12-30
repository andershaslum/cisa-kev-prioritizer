# AGENTS.md – Rules for AI Agents

This file governs how AI agents work, write code, and propose changes in the **CISA KEV Vulnerability Prioritizer** repository.

> If a skill contradicts these rules, `AGENTS.md` always wins.

## Project Map
- `src/kev_check.py` – Main CLI script (Python 3).
- `data/sample_cves.txt` – Sample test data with mixed CVE IDs (no real/sensitive data).
- `README.md` – User documentation, setup, usage, and flowchart.
- `VISION.md` – Problem area, long-term goal, target audience, non-goals, and future direction/roadmap.
- `opencode.json` – OpenCode permissions/configuration for this repository.
- `.opencode/skills/` – Local OpenCode skills (`commit-message`, `security-review`).
- `.github/workflows/security.yml` – CI security scans (Bandit, Semgrep, Gitleaks).

## Commands
- `src/kev_check.py` uses only the Python 3.10+ standard library (no `pip install` needed to run the script).

### CLI run/test commands
- `python3 src/kev_check.py --help`
- `python3 src/kev_check.py --version`
- `python3 src/kev_check.py --file data/sample_cves.txt`
- `python3 src/kev_check.py --file /tmp/missing-cves.txt` (expected: error message + exit code `1`)
- `printf 'not-a-cve\n' > /tmp/invalid-cves.txt && python3 src/kev_check.py --file /tmp/invalid-cves.txt; echo "exit: $?"; rm -f /tmp/invalid-cves.txt` (expected: warning + error message + exit code `1`)

### Security scans (CI / optional local review tools, not script dependencies)
Verified against `.github/workflows/security.yml`:
- Bandit (CI, job `bandit`): `python -m pip install bandit` then `bandit -r src/`
- Semgrep (CI, job `semgrep`): `python -m pip install semgrep` then `semgrep scan --config p/python --error src/`
- Gitleaks: CI uses `gitleaks/gitleaks-action@v2` (job `gitleaks`, on PRs/pushes to `main`); local equivalent when installed: `gitleaks detect --source .`
- Note: locally on Linux, `python3` is typically used instead of `python` when installing Bandit or Semgrep for manual review.

## Code Standard
- Language: Python 3.10+.
- Start executable scripts with `#!/usr/bin/env python3`.
- Follow PEP 8 for formatting and naming.
- Prefer standard library modules (`argparse`, `json`, `sys`, `csv`, `urllib`).
- Include short docstrings on functions.
- Keep code comments minimal: explain *why*, never *what*. Rules live here, not in code.
- All code, documentation, commits, and PRs must be in **English**.

## Git & AI Attribution Rules
- Work one issue at a time on a dedicated branch (`<type>/<issue-number>-<name>`, where type is `feat`, `fix`, `docs`, `chore`, or `ci`). Never push directly to `main`.
- Commits and PRs created with AI assistance are marked with the line `Assisted-by: OpenCode (<model>)` in the commit message and the `ai-assisted` label on the PR.

## Guardrails
- Never remove `try/except` error handling or clear exit codes (`sys.exit(1)`).
- Never hardcode API keys, passwords, real IP addresses, or personal data.
- Do not install third-party packages without approval in an Issue or PR.
- Human in the loop: always let the user review diffs, run tests, push, and merge.

## Pre-PR Checklist
- [ ] `--help` and `--version` work without errors.
- [ ] Invalid or missing input exits cleanly with an error message and non-zero exit code.
- [ ] Security review completed per `.opencode/skills/security-review/SKILL.md`.
- [ ] CI security checks (Bandit, Semgrep, Gitleaks) pass.
- [ ] AI attribution confirmed (commit `Assisted-by: OpenCode (<model>)` line and PR `ai-assisted` label when applicable).
- [ ] No secrets or unintended files added.
