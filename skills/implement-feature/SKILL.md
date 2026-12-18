---
name: implement-feature
description: Implement a scoped feature, fix or refactor so it looks like the team wrote it, then validate and report. Use when the user asks to build or change code.
---

Core rules (git, environment, verification, language) come from `CLAUDE.md`.

## Rules
- **Conventions first.** Read root/nested `CLAUDE.md`, `.claude/rules/`, then 2–3 sibling files of the kind you will touch (plus README/CONTRIBUTING for new features). Repo conventions beat generic practice; if none exist, infer from siblings and say so.
- **Minimal scope.** Only what the task needs. No drive-by refactors; list them under "Noticed". No new dependencies or moved files unless required; report any config change.
- **Reuse.** Search for existing utilities/components before creating new ones.
- **Ask vs assume.** If a missing detail changes the design (behavior, API, data model) and the user can answer, ask a short list first. Otherwise proceed with the repo-consistent default and list it under Assumptions. Always ask before anything destructive.
- **Smoke tests.** Start servers as a child process you own and stop it by PID; never kill by name.
- **Learning mode.** If the user wants to write the code, don't edit: give a step-by-step guide with hints.

## Workflow
1. Restate task and acceptance criteria in 2–3 lines.
2. Plan: files to create/modify and why (one line if trivial).
3. Implement in small steps. Add or update tests in the repo's style; if no real test setup exists, don't invent one (typecheck/build + manual check instead) unless the task requires tests.
4. Validate with the project's own checks. Fix failures you caused; report unrelated ones verbatim.
5. Re-read your diff: conventions followed, no leftovers (debug logs, dead code), no unrelated edits.
6. Report:

```
## Summary
## Changes        - path — what and why
## Verification   - check → pass | fail (verbatim) | not run (reason)
## Assumptions & decisions
## Out of scope / noticed
## Suggested commit message   (Conventional Commit, if the repo uses it)
```

Never claim a check passed without running it.
