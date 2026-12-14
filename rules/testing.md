---
paths:
  - "**/*.{test,spec}.*"
  - "**/__tests__/**"
  - "**/tests/**"
---

# Testing conventions

Template: adjust the globs above and the bracketed items to the repo (see `repo-conventions`). Delete any rule the repo doesn't follow.

## Rules
- **Follow the existing framework, location and naming** — [framework], [colocated | `tests/` mirror], [`*.test.*` | `*.spec.*`]. Copy a sibling test before writing a new one.
- **Test behavior, not implementation** — assert on outputs and observable effects, not private calls or internal state.
- **One reason to fail per test** — descriptive names that read as a sentence; arrange / act / assert kept visible.
- **Cover edge and failure paths** — empty, null, boundary and error cases, not only the happy path.
- **Deterministic tests** — no real network, clock, randomness or shared mutable state; use the repo's fakes, fixtures and factories.
- **Mock only at boundaries** — I/O, time and third-party services; never mock the unit under test.
- **A bug fix ships with a regression test** that fails without the fix.
- **Never** skip, `.only` or delete a failing test to get green — fix it or report it.

## Commands
- Run all: `[test command]` · Run one: `[single-test command]`

## Example
See `[path/to/representative/test]`.
