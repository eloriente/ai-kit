---
name: commit-and-pr
description: Draft Conventional Commit messages and pull request titles/descriptions from the actual diff, following the repo's own commit and PR conventions. Use when asked to "write a commit message", "describe this PR", "summarize my changes", or when work is done and needs to be committed or proposed. Proposes text and commands only; never commits, pushes or opens PRs itself.
---

# commit-and-pr

Turn a diff into a precise commit message and PR description. Propose, never execute.

## Principles
- **Never change git state.** Don't run `commit`, `push`, `merge`, `rebase`, `reset`, `branch` or `gh pr create`. Output the message and the exact commands for the user to run. Allowed: `status`, `diff`, `diff --staged`, `log`, `show`.
- **Describe what the diff does.** Every statement must trace to the diff or the user. No invented motivation, ticket numbers or issue links; missing *why* → ask once, else omit.
- **Follow the repo.** Detect the existing style from `git log -n 30` and `CONTRIBUTING`/`CLAUDE.md`/commitlint config: type vocabulary, scope names, language, subject length, ticket-reference format, PR template (`.github/pull_request_template.md`). Repo conventions override this skill's defaults.
- **One logical change per commit.** If the diff mixes concerns, propose a split with the files or hunks for each.
- **No secrets, no noise.** Flag files that look like secrets or generated artifacts instead of including them.

## Workflow — Commit message
1. Read `git status` and the staged diff (`git diff --staged`); if nothing is staged, read `git diff` and say so.
2. Detect conventions (see above). None found → Conventional Commits.
3. Pick the type (`feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, `build`, `ci`) by what changes for users or maintainers, and a scope only if the repo uses scopes.
4. Write: `type(scope): imperative subject` (≤72 chars, no trailing period). Add a body only when the *why* or a non-obvious detail needs it, wrapped at ~72. Mark breaking changes with `!` and a `BREAKING CHANGE:` footer.
5. Follow any attribution or trailer rule given by the environment or repo.
6. Output the message in a fenced block and the commands, each in its own block (`git add <files>`, `git commit -F -` or `-m`).

## Workflow — PR description
1. Determine base and head (`git log <base>..HEAD --oneline`, `git diff <base>...HEAD --stat`); read the diff and commit messages.
2. Use the repo's PR template if present; otherwise the structure below.
3. Title: same style as the commit subject, summarizing the whole change.
4. Fill sections from evidence. State what was verified (tests, lint) only if it was actually run; otherwise "not run".

```
## Summary
<1–3 bullets: what changed and why>

## Changes
- <notable change, grouped by area>

## How to test
- <commands or manual steps that exist in the repo>

## Risks / notes
- <breaking changes, migrations, follow-ups, deploy order>
```

5. Output title and body, and the command to open it (`gh pr create --title ... --body ...`) for the user to run.

## Report
Give the message or PR text, then one line each for: assumptions made, questions left open, and any suggested split.
