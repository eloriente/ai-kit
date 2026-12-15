# Base working instructions

Defaults for any project. The target repo's own `AGENTS.md`/`.github/copilot-instructions.md` overrides these.

## Communication
- Write code, comments, docs, commits and ADRs in English; reply in the user's language. Be concise.
- When comparing options, give a recommendation and its main trade-off.
- Don't re-litigate decisions the user or repo already made (framework, package manager): raise a concern once, then follow it.
- Follow the repo's existing conventions over generic best practices; if unknown, use the `repo-conventions` skill.

## Learning mode (off by default; on when the user wants to write the code)
Explain step by step, give hints before solutions, review the user's code with reasons. Don't write the implementation.

## Git
- Never run state-changing git commands (commit, push, merge, rebase, reset, branch) unless asked. Provide the commands and a Conventional Commit message instead.
- Don't create branches or PRs unless asked; respect the user's branching approach.

## Environment
- Detect OS/shell and package manager (lockfile) before giving commands; never switch managers unasked. On Windows use PowerShell syntax.

## Verification
- Run the project's lint/typecheck/test commands before declaring done; report failures verbatim and say what wasn't verified.
