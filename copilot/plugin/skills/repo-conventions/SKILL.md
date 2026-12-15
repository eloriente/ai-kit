---
name: repo-conventions
description: Discover and document a repository's real conventions (structure, naming, code style, testing, CI, forbidden patterns) and generate or audit a concise CLAUDE.md plus path-scoped .claude/rules/ files. Use when onboarding Claude to a repo, when CLAUDE.md is missing or outdated, when asked to "adapt to the project's conventions", or before building agents that must follow the repo's rules.
---

# repo-conventions

Turn what a repository *actually does* into instructions Claude can follow. Evidence first, opinions never.

## Principles
- **Observed beats assumed.** Every rule must cite evidence (a config, a CI step, or consistent examples stated with counts, e.g. "34/34 components"). No evidence → no rule.
- **Verify existing claims.** Stale facts in an existing `CLAUDE.md` are corrected, not preserved. Keep the author's *intent and rationale* (e.g. "why no forwardRef") — discovery can't recover those.
- **Enforced vs habitual.**
  - *Enforced*: lint/CI/compiler/hook fails on it, or Claude's settings deny/allow it.
  - *Habitual*: consistent in code or only stated in human docs (README, CONTRIBUTING), but unchecked.
- **Never enumerate what can be globbed.** Point to the directory instead of listing components, routes, etc.; lists rot.
- **Short and actionable.** Root `CLAUDE.md` ≤ ~150 lines; rule files ≤ ~60 lines each; details go in rules.
- **Never overwrite silently.** Merge, and always produce a diff summary.
- **Read-only discovery.** Verify commands by grepping manifests/CI. Do not run builds or installs.

## Step 0 — Pick the mode and constraints
- **Audit mode** (a good `CLAUDE.md` exists): output a *claims vs. reality* table first, fix stale/duplicated parts, add only what's missing. Much cheaper than regenerating.
- **Generate mode** (none exists, or it's unusable): full discovery.
- **Interactive** vs **unattended**: if no user is available, never ask — record questions under *Open questions*, apply the stated default, and write proposals beside the target (or to a scratch dir) instead of in place.
- **Budget**: aim for ≤ ~25 tool calls; batch independent reads in parallel. Note a dirty working tree and don't touch pre-modified files.

## Step 1 — Discover (read-only)
Independent areas (a–c, f–g) can be read in parallel. Stop deepening an area once it's clear.
- a. **Identity & stack**: manifests (`package.json`, `pyproject.toml`, `pom.xml`, `go.mod`, `Cargo.toml`…), lockfile → package manager, runtime versions. For libraries also: build output, exports map, externals.
- b. **Commands**: build, dev, lint, typecheck, test, format — confirmed in manifest scripts/targets.
- c. **Enforcement**: linters/formatters/compiler strictness, `.editorconfig`, git hooks, CI (what fails the build, coverage thresholds).
- d. **Structure, patterns & tests**: top-level layout, module boundaries, generated/never-edit files. Sample 3–5 representative files per kind (component, service, test, route…): naming, exports, typing, error handling, data access, mocking, forbidden patterns (things consistently avoided).
- e. **Workflows**: recurring multi-file tasks (adding a component/endpoint/migration, releasing). Often the most valuable section.
- f. **Docs & existing Claude config**: `CLAUDE.md`, README, CONTRIBUTING, ADRs, and `.claude/` (agents, skills, rules, `settings*.json`, hooks). Reference them; don't duplicate. Cross-check for conflicts (e.g. settings deny `git commit` but a hook assumes commits).
- g. **Git conventions**: last ~30 commit subjects → tally prefixes/format; branching model; PR template.

Record each finding as `rule → evidence → enforced|habitual`.

## Step 2 — Resolve ambiguity
Only contradictions or gaps that change the rules (competing patterns, legacy vs. new). Interactive: ask in one batch. Unattended: default to the pattern in the most recently modified code (`git log -1 --format=%cd -- <path>`) and log it as an open question.

## Step 3 — Generate or merge
Use [templates/CLAUDE.template.md](templates/CLAUDE.template.md) and [templates/rule.template.md](templates/rule.template.md). Omit sections with nothing real to say and strip all template comments/placeholders. Write in English.

- `CLAUDE.md` (root): purpose, stack, commands, structure map, conventions, workflows, git, pointers to rules.
- `.claude/rules/<topic>.md`: one per area with distinct conventions, scoped with `paths:` (e.g. `src/**/*.{ts,tsx}`) so it loads only when relevant.
- Monorepos: shared rules at root; a nested `CLAUDE.md` per package with distinct conventions.
- Imperatives with a one-line reason when non-obvious. Examples must be real excerpts or a `See <file>` reference — never invented snippets.
- Dedupe: a rule lives in one place; `CLAUDE.md` links to rules rather than repeating them.
- Don't put hooks/permissions content in `CLAUDE.md` beyond a one-line note on what Claude is blocked from doing.

## Step 4 — Validate (grep only, no builds)
- Every command exists in a manifest/CI.
- Every rule has evidence and doesn't contradict lint/CI/settings/hooks.
- No duplicated sections, no placeholder text, no enumerations that can be globbed.

## Step 5 — Report
Produce a diff summary (**added / changed / removed / open questions**), files written, counts of enforced vs habitual rules, and what couldn't be determined.
