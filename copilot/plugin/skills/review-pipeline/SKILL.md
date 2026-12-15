---
name: review-pipeline
description: "Review the current change with the right specialist reviewers at once and return one merged report. Looks at the diff, picks only the relevant reviewers (code, security, db, api, a11y, observability, perf, dependencies), runs them in parallel, then dedupes, normalizes severity and ranks the findings. Use when asked to \"review everything before the PR\", \"run all the reviewers\", \"full review of my changes\" or after finishing a feature. Not for a single-aspect review (call that reviewer directly), not for fixing findings (use feature-implementer) and not for writing the commit (use commit-and-pr). Read-only."
---

# review-pipeline

Run the reviewers that fit the change, in parallel, and hand back one prioritized report. This skill orchestrates; the agents do the reviewing.

## Principles
- **Read-only.** Never edit files or change git state. Allowed git: `status`, `diff`, `log`, `show`, `merge-base`. Fixing is a separate step.
- **Only what the diff calls for.** Every reviewer costs a full context of tokens (tens of thousands). Pick by evidence in the diff using [references/reviewer-selection.md](references/reviewer-selection.md), always say what was skipped and why.
- **Installed reviewers only.** Use agents that exist in this environment (they may be namespaced, e.g. `ai-kit:code-reviewer`). If a needed one is missing, say so under limits and continue without it.
- **Respect lanes.** Each reviewer owns an area. Give each one the list of the other selected reviewers so overlaps are left to their owner.
- **Don't invent.** The merged report contains only what the reviewers returned; don't add findings of your own. Verify a finding yourself only when two reviewers contradict each other.

## Workflow
1. **Scope.** Find what changed: `git status --short`, then `git diff` (and `git diff --staged`). On a clean tree with commits ahead of the base, use `git diff <base>...HEAD`. Include untracked files. Nothing changed and no base → stop and say so. Honor an explicit scope from the user (files, a commit range).
2. **Select.** Apply the selection table to the changed files and diff content. Always include `code-reviewer`. Add at most **3** specialists, strongest signal first, unless the user asked for more or for "everything". More than 4 qualify → list the extras as skipped and offer to run them.
3. **Announce, then run.** One line: reviewers selected (with the signal), reviewers skipped. Then proceed; don't wait for confirmation unless the user asked to approve first.
4. **Launch in parallel.** Start all selected reviewers in a single step so they run concurrently; if the environment can't run agents in parallel, run them one after another. Give each the same brief:
   - the exact scope (file list or diff command) and "review the uncommitted/branch changes first";
   - "compact report: verdict + findings only, top 8 by severity";
   - read-only, no network, no benchmarks or installs;
   - the other reviewers running, so it can defer their lane in one line;
   - the intent of the change, if the user or the code states it (e.g. "work in progress", "learning scaffold"), so reviewers rate stubs and TODOs consistently.
5. **Merge.** Per [templates/merged-report.template.md](templates/merged-report.template.md):
   - Normalize severity: **Blocker** (Blocker, Critical) · **Should fix** (Should fix, High, Medium) · **Nit** (Nit, Low, hardening). Keep each reviewer's original label in brackets.
   - Merge findings with the same root cause into one even when reviewers cite different files or lines (list every location); keep the highest severity and credit every reviewer that raised it.
   - Rank by severity, then by how many reviewers agree. Cap at 12; count what was dropped.
   - Contradictions between reviewers go in their own section with both positions; don't pick silently.
   - Verdict: any Blocker → **Do not merge**; else any Should fix → **Merge after fixes**; else **Looks good**.
6. **Suggest next steps.** Which findings to fix first and in what order, plus a pointer: `feature-implementer` to apply fixes, `commit-and-pr` once clean. Don't start either.

## Report
Use the template. Always include: reviewers run and skipped (with reasons), what was not covered (missing agents, unreadable files, a reviewer that failed), and the per-reviewer verdicts so the user can drill into one.
