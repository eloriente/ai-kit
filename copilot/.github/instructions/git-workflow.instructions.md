---
applyTo: '**'
---
# Git workflow conventions

Template: `applyTo: '**'`, so it applies to the whole session. Adjust to the repo's real process (see `commit-and-pr`) or merge into `AGENTS.md`/`.github/copilot-instructions.md`.

## Rules
- **Commit messages** — [Conventional Commits | repo style]: `type(scope): imperative subject`, ≤72 chars; body explains the *why*.
- **Small, focused commits** — one logical change each; no unrelated formatting or refactors mixed in.
- **Branch names** — `[type/short-description | ticket-id-description]`; branch from `[main | develop]`.
- **Never run state-changing git commands unasked** — commit, push, merge, rebase, reset, branch. Propose the commands instead.
- **Never rewrite shared history** — no force-push to shared branches; no `--no-verify` to skip hooks.
- **Never commit** secrets, build output, local config or large binaries; check `git status` before committing.
- **PRs** — title in commit style, description with summary and how to test; [template path] if the repo has one; link the ticket as `[format]`.
- **Merge strategy** — [squash | merge commit | rebase], as configured for the repo.
