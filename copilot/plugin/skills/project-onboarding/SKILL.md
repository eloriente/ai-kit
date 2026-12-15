---
name: project-onboarding
description: Build a fast, verified mental model of an unfamiliar repository and explain it — purpose, stack, structure, entry points, how to run and test it, current state, and risks. Use when the user asks "do you understand this project?", "explain the structure/architecture", when joining or revisiting a codebase, or before planning work in a repo you haven't seen. Explains; for generating CLAUDE.md/rules use repo-conventions instead.
---

# project-onboarding

Give the user (and yourself) an accurate map of a repo in minutes. Explain, don't modify.

## Principles
- **Read-only.** No edits, installs or builds; no network. Allowed git: `status`, `log -n 10`, `diff --stat`, and `diff` on changed source files. Confirm commands by reading manifests/CI.
- **Facts over guesses.** Tag only non-obvious claims: `(inferred)` when not directly seen in code/config. Untagged = verified.
- **Exclude noise** from trees and searches: `node_modules`, `dist`, `build`, `.git`, generated files.
- **Top-down, then stop.** Go only as deep as the goal needs; check key files by name (tsconfig, env example, CI) rather than relying on depth-limited finds.
- **Report, don't fix.** Suspicious code goes under Risks with `path:line` and `(inferred)`.
- **Language:** reply in the user's language; keep code, paths and commands untranslated. Use the shell from the environment block for commands.
- **Output in chat** unless asked to write a file (e.g. `docs/ONBOARDING.md`, or the project map in step 4).

## Step 0 — Scope
Default *overview*. If you can't ask, assume overview and note it under open questions.
- **Overview**: ≤ ~10 repo-exploration calls (reading this skill and writing output don't count); batch independent reads.
- **Focused**: the user names an area or question; trace it end to end.
- **Deep**: full architecture and data flow; state the extra cost first.

## Step 1 — Gather, in priority order
1. **First batch (parallel)**: identity (README, manifests, lockfile → package manager, runtime), top-level layout (2 levels; monorepo/workspace config), and **git state** (`status`, recent log, `diff --stat`).
2. **Then**: entry points and shared types/API surface; run/test/build scripts and required env/services (`.env.example`, compose, DB).
3. **If present and relevant**: CI/deploy/hooks, `CLAUDE.md`/ADRs/`docs/`/`.claude/` (cite, don't restate), architecture (layers, data access, integrations).
4. **Cheap signals only**: test presence/coverage config, one `grep -c` for TODO/FIXME, large/generated areas. No dependency-staleness checks.

Monorepos: identify each workspace's role, prioritize the ones that matter to the user's goal, give per-package commands briefly.

## Step 2 — Trace (focused/deep only)
Follow one representative request/feature from entry point to persistence or output, naming each hop (`path:line`).

## Step 3 — Respond
Overview target: ~400–600 words. Omit empty sections; don't pad. If the working tree is dirty or work is half-done, lead with that.

1. **What it is** — one line, plus **current state** (maturity, dirty tree, in-progress work).
2. **Stack** — language, framework, key libraries, tooling; versions only when they matter.
3. **Structure** — the 5–10 folders that matter, annotated; point to dirs, don't list files.
4. **How it works** — components and main flow. For young repos, separate **designed** (docs/ADRs) from **implemented** (code).
5. **Run it** — exact commands for the project's package manager and the user's shell; prerequisites.
6. **Guardrails** — what's enforced (lint/CI/hooks) and existing guidance. Omit if none exists.
7. **Risks** — observed facts that could bite: fragile areas, missing tests, inconsistencies, suspicious code.
8. **Open questions** — what needs the user's input, plus assumptions.

## Step 4 — Project map (optional, only on request or after the user agrees)
A compact fact sheet that other agents read instead of re-exploring the repo, which saves tokens on every later run.
- **Offer it** at the end of an overview or deep run; never write it unasked. It is the only file this skill may write.
- **Where:** `.claude/project-map.md` (not loaded automatically; agents read it on demand). Use the repo's own location if one already exists.
- **How:** fill [templates/project-map.template.md](templates/project-map.template.md) from what you verified in steps 1–2. Stamp it with the current commit (`git rev-parse --short HEAD`) and today's date. Keep it under ~60 lines; no secrets, no copied docs: link `CLAUDE.md`, ADRs and rules instead.
- **Refresh:** if a map exists, check its stamp (`git log <sha>..HEAD --oneline`), update only what changed and restamp. Say what you changed.
- **Don't commit it** unless the user asks; it is useful team-wide, so mention that they may want to.

Definitions: *risk* = observed fact; *open question* = needs user input; *next step* = an action. End with 2–3 next steps (e.g. run `repo-conventions`, explore area X).
