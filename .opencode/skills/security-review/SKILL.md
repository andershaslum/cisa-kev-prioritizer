---
name: security-review
description: Reviews Python code changes for security, privacy, and AGENTS.md compliance in this repository. Use when the user asks for a security review or before opening a PR.
---

## Workflow
1. Read `AGENTS.md` first. If this skill contradicts `AGENTS.md`, `AGENTS.md` always wins.
2. Review only the files or changes the user points to. If none are specified, ask which files to review or inspect the relevant diff (for example `git diff` or `git diff main...HEAD`).
3. Check the code against this project-specific checklist (Python 3 / `cisa-kev-prioritizer`):
   - **Secrets & privacy:** No hardcoded API keys, tokens, passwords, real IP addresses, or personal data. Do not expose real secrets in the report; mask them.
   - **Input & file validation:** CLI/file inputs are validated. Missing/invalid input fails clearly with an error message to `stderr` and a non-zero exit code (`sys.exit(1)`). Invalid CVE lines are warned and skipped as documented.
   - **Network safety:** External requests use HTTPS only (validate URL scheme), use an explicit timeout, and are wrapped in `try/except` with clear errors. JSON parsing failures are handled safely.
   - **Standard-library-only rule:** No new third-party packages/imports without approval in an Issue or PR. Prefer stdlib modules (`argparse`, `json`, `sys`, `csv`, `urllib`, etc.).
   - **Bandit/Semgrep/Gitleaks readiness:** Avoid patterns that commonly trigger findings (unsafe shell/subprocess use, untrusted input execution, weak security practices, accidental secrets). Note any residual scanner risk.
   - **PEP 8 & docstrings:** Follows PEP 8 naming/formatting, includes short docstrings on functions, and keeps comments minimal (explain *why*, not *what*).
   - **Guardrails:** `try/except` error handling and clear exit codes are preserved; no unintended files or secrets added.
4. Report findings grouped by severity: `Critical`, `Warning`, or `AGENTS.md Deviation`. For every finding include: file and line number, what the issue is, why it matters, and a concrete fix with a safe code example. If no findings exist, say so explicitly.
5. If something cannot be confirmed from the reviewed code/diff, mark it `Uncertain` and justify why.
6. End with terminal verification commands for the human to run.

## Report format
- `Critical` / `Warning` / `AGENTS.md Deviation` (or `None`)
- For each finding:
  - Location: `path/to/file.py:line`
  - Issue:
  - Why it matters:
  - Fix (safe example):
    ```python
    # minimal safe example
    ```
- `Uncertain` (only when needed): item + justification.

## Terminal verification (human-run)
```bash
python3 src/kev_check.py --help
python3 src/kev_check.py --version
python3 src/kev_check.py --file data/sample_cves.txt
python3 src/kev_check.py --file missing.txt; echo "exit:$?"
# Optional, only if already installed/approved:
bandit -r src/
semgrep scan --config p/python --error src/
gitleaks detect --source . --no-git
```

## Rules
- Never edit files; suggest changes as text only.
- Never print full secrets; mask them (for example `ABCD...WXYZ`).
- Write `Uncertain` with justification when you cannot prove a claim.
