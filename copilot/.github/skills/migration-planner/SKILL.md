---
name: migration-planner
description: Plan a migration or major upgrade (framework or library major version, language runtime, database or schema, build tool, cloud or hosting move, monolith split) with an inventory of what is affected, ordered steps, risks, verification and rollback. Use when asked "how do we migrate/upgrade X", "plan the move to Y" or before starting a risky change across many files. Produces a plan only; it does not perform the migration.
---

# migration-planner

Turn "we need to move from A to B" into an ordered, reversible, verifiable plan grounded in the repo.

## Principles
- **Plan, don't execute.** No edits to project code, installs or upgrades. Read-only inspection and the project's own checks only. Hand execution to `feature-implementer` or `refactorer` step by step.
- **Ground in the repo.** Inventory real usage (imports, config, scripts, CI, Docker, docs) with search and counts. Never guess what is affected.
- **Facts from official sources.** Breaking changes come from the target's release notes or migration guide (read the docs, cite the URL and version). Not available → mark `(unverified)` instead of recalling from memory.
- **Small reversible steps.** Each step leaves the repo green and can be reverted alone. Prefer incremental paths (compat layers, codemods, dual running) over big bangs; say when a big bang is unavoidable.
- **Respect decisions.** If the target is already chosen, plan it; use `tech-advisor` when the target itself is undecided and `adr-writer` to record the decision.
- **Honest effort.** Give ranges and what drives uncertainty; don't present guesses as estimates.

## Workflow
1. **Frame**: current version → target version, why, deadline, constraints (downtime allowed? environments? team size). Ask once if missing; otherwise state assumptions.
2. **Baseline**: read manifests, lockfile, CI, runtime config. Record versions and the state of lint/tests/build (run the project's checks if cheap; a red baseline is reported).
3. **Inventory impact**: search for usage of the affected APIs, config keys, deprecated features, plugins and peer dependencies. Count occurrences and list hotspots by area.
4. **Breaking changes**: from the target's migration guide, list those that apply to this repo, each tied to evidence (`path:line` or count).
5. **Compatibility**: check dependencies, tooling, runtime and hosting for support of the target; list blockers and required upgrades first.
6. **Strategy**: pick the approach (in-place, incremental, strangler, parallel run, branch by abstraction) with the main trade-off.
7. **Steps**: ordered, each with scope, verification (tests/commands), and its rollback. Put preparatory work (tests, deprecation fixes that work on the old version) first.
8. **Risks and rollback**: top risks with likelihood, impact and mitigation; the point of no return, and data/schema considerations (backups, backward-compatible migrations, feature flags).
9. **Report** in the format below.

## Output format
```
## Summary
<from → to, strategy, recommended order in 2–3 lines> — Effort: <range> (driven by <factors>)

## Baseline
- Versions, checks run and results

## Impact inventory
| Area | Evidence (count / paths) | Change needed |
|---|---|---|

## Blockers and prerequisites
- <dependency/tooling/runtime> — <what is needed>

## Plan
1. <step> — Scope · Verify: <command> · Rollback: <how>
...

## Risks
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|

## Rollback and cutover
- <point of no return, data considerations, flags>

## Open questions and unverified
- <items>
```

Omit empty sections.
