---
name: commit-message
description: Writes a Conventional Commits message in English from the staged diff. Use when the user asks for a commit message.
---

## Workflow
1. Run `git diff --staged` and read the changes.
2. Propose one message: `<type>: <short description in English>`, with type from Conventional Commits (feat, fix, docs, test, refactor, chore).
3. Keep the first line under 72 characters. Add a body only if the reason is not obvious.
4. Show the message and wait for my approval before any commit.
