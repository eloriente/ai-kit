---
name: feature-flow
description: "Take a task from request to a reviewed, ready-to-commit change: clarify it, plan, implement with feature-implementer, review with review-pipeline, apply the findings you approve, then draft the commit and PR text. Use when asked to \"implement this task\", \"build this feature end to end\", \"take this ticket from start to finish\" or \"implement and review it\". Not for a quick one-file edit (use feature-implementer directly), not for a review only (use review-pipeline) and not for choosing between options (use tech-advisor). Human approval gates; never commits or pushes."
---

# feature-flow

Run a task through implement → review → fix → commit text, with the user approving each decision. This skill orchestrates agents and skills; it adds no logic of its own.

## Principles
- **The user stays in control.** Stop at the gates below. A gate the user waived in their request ("don't ask, just do it", "auto-fix blockers") stays waived for this run only.
- **Never change git state.** No commit, push, branch, merge or PR; the sub-steps follow the same rule. Work happens in the current working tree. Commit text and commands are proposed at the end.
- **Smallest flow that fits.** Skip steps the task doesn't need and say which. Each agent run costs tens of thousands of tokens; a typical run is 6–8 of them (plan, implement, three reviewers, one fix, one re-check).
- **Installed pieces only.** Use `feature-implementer`, `review-pipeline`, `test-writer`, `commit-and-pr`, `tech-advisor` if present (possibly namespaced, e.g. `ai-kit:feature-implementer`). If `feature-implementer` is missing, stop and say so.
- **Learning mode.** If the user wants to write the code themselves, don't implement: get a step-by-step guide from `feature-implementer` and stop after the review of *their* change when they come back.
- **Bounded.** At most 2 fix rounds. Unresolved Blockers after that go in the report; don't loop.

## Workflow
1. **Preflight.** `git status --short`. A dirty tree is fine, but note what was already modified so the later review can tell it apart: scope reviews to files this flow touched plus the user's own related changes, and say which.
2. **Clarify.** Restate the task and acceptance criteria in 3–5 lines. Missing details that would change the behavior, API or data model → ask a short list and wait (**gate 1**). Otherwise proceed on stated assumptions.
3. **Decide (only if needed).** Real alternatives with different trade-offs → run `tech-advisor`, present its recommendation, wait for the choice (**gate 2**). Offer `adr-writer` for decisions worth recording; don't run it unasked.
4. **Plan.** Small change (≈ up to 3 files, no new public API or data model): skip to step 5. Otherwise run `feature-implementer` in plan-only mode (brief it: "return the plan, don't edit files"), show the plan together with its open questions and a proposed default for each, and wait for approval (**gate 3**).
5. **Implement.** Run `feature-implementer` with the task, acceptance criteria, approved plan and decisions. Read its report: verification must be `pass` or explained. A failing check it caused → one retry with the error; still failing → stop and report. Don't take the report on trust: check `git status`/`git diff` yourself and re-run the project's test command before moving on.
6. **Review.** Run `review-pipeline` on the files this flow changed, passing the intent of the change. If tests for new behavior are missing and the reviewers flag it, plan `test-writer` in the fix round.
7. **Triage (gate 4).** Show the merged report's findings with a proposed action for each: apply, defer, or dismiss with a reason. Default proposal: apply Blockers and Should-fix items that are cheap and in scope; defer the rest. Findings that need a product or infrastructure decision (defaults, indexes, collation, docs) are deferred as **decisions for the user**, never applied silently. Wait for the user's choice.
8. **Fix round.** Run `feature-implementer` with exactly the approved findings (and `test-writer` if tests are needed), then verify the diff and tests yourself and re-check with only the reviewers that raised the approved findings, scoped to the fix, not the full pipeline. Repeat at most once more (max 2 rounds).
9. **Close.** Run `commit-and-pr` for the commit message and PR text, and list the commands for the user to run. Don't run them.

## Report
Use [templates/flow-report.template.md](templates/flow-report.template.md). Always state: which steps were skipped and why, what the user decided at each gate, final verification results (commands and outcomes, or "not run"), findings left open or deferred, and the files changed.
