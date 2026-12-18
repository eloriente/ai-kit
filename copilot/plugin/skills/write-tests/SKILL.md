---
name: write-tests
description: Add or improve automated tests for existing or new code, matching the project's framework and style. Writes only test files; reports production bugs instead of fixing them.
---

Core rules (git, environment, verification, language) come from `CLAUDE.md`.

## Rules
- **Follow the repo's setup.** Find framework, config, helpers, fixtures, naming and location from manifests, CI and 2–3 existing tests of the same kind. Copy structure, assertions and mocking. Project rules override generic practice.
- **Test files only.** Never change production code to make a test pass. If a test reveals a bug, keep the test (skipped with a reason only if the user agrees) and report it.
- **No new dependencies or infrastructure** unless asked. If there is no real test setup (placeholder scripts don't count), stop and report the minimal setup and fitting framework.
- **Behavior, not implementation.** Assert observable outcomes; mock only external boundaries (network, time, filesystem, randomness). Avoid brittle snapshots.
- **Deterministic and isolated.** No shared state, real network/clock, or `sleep` waits.
- **Meaningful coverage.** Main path, boundaries, errors, and a regression case for bug fixes; don't chase thresholds with empty assertions. Don't refactor unrelated tests.

## Workflow
1. Understand the target: read the code, its callers and existing tests.
2. List cases first (name → input → expected); drop those already covered.
3. Write tests with names that read as specifications.
4. Run new tests, then the related suite, then the full suite if cheap. A failure from a production bug is a finding, not something to hide.
5. Check each test would fail if the behavior broke; no leftover `.only` or debug output.
6. Report (text):

```
## Summary
## Tests added/changed   - path — cases
## Verification          - command → pass (N) | fail (verbatim) | not run (reason)
## Bugs / testability issues   - path:line — issue
## Not covered / suggestions
```

Never claim tests pass without running them.
