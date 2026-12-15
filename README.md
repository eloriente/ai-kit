# ai-kit

A portable toolkit of agents, skills and instructions for Claude Code that improves a Software Engineer's daily workflow. Everything is project-agnostic: it discovers each repository's own conventions instead of assuming a stack.

## Layout

```
ai-kit/
├── CLAUDE.md          # Base working instructions (copy/merge into a project)
├── skills/            # Skills: one folder per skill, each with a SKILL.md
├── agents/            # Subagents: one .md file per agent
├── rules/             # Reusable, path-scoped rule templates
└── docs/              # Authoring guide, design notes and decisions
```

## Installation

Copy what you need into the target project's `.claude/` folder (or `~/.claude/` to use it in every project).

PowerShell:
```powershell
New-Item -ItemType Directory -Force <project>\.claude\skills | Out-Null
Copy-Item -Recurse ai-kit\skills\repo-conventions <project>\.claude\skills\
```

macOS / Linux:
```bash
mkdir -p <project>/.claude/skills && cp -r ai-kit/skills/repo-conventions <project>/.claude/skills/
```

Agents work the same way: copy `agents/<name>.md` into `<project>/.claude/agents/`.

`CLAUDE.md` is loaded on every session, so merge only the sections you want into the project's own `CLAUDE.md` (or `~/.claude/CLAUDE.md` for personal defaults).

## Roadmap

| Type | Name | Purpose | Status |
|---|---|---|---|
| Skill | `repo-conventions` | Extract a repo's conventions into `CLAUDE.md` and `.claude/rules/` | ✅ Done |
| Skill | `project-onboarding` | Map structure, stack, run/test commands and risks; optionally saves a compact `.claude/project-map.md` for other agents | ✅ Done |
| Skill | `adr-writer` | Architecture Decision Records with alternatives and trade-offs | ✅ Done |
| Skill | `docs-writer` | READMEs, service docs, repo descriptions | ✅ Done |
| Agent | `feature-implementer` | Plan, implement and validate following conventions | ✅ Done |
| Agent | `tech-advisor` | Compare options with trade-offs and a clear recommendation | ✅ Done |
| Agent | `a11y-reviewer` | Audit UI changes against WCAG 2.2 AA and project a11y rules | ✅ Done |
| Agent | `test-writer` | Write tests in the repo's own framework and style | ✅ Done |
| Agent | `security-reviewer` | Defensive review of code, config, infra and dependencies | ✅ Done |
| Agent | `code-reviewer` | General diff review: correctness, regressions, tests, conventions | ✅ Done |
| Agent | `debugger` | Reproduce, isolate the root cause and propose a minimal fix | ✅ Done |
| Skill | `commit-and-pr` | Conventional Commit messages and PR descriptions from the diff | ✅ Done |
| Rules | `testing`, `security`, `git-workflow` | Editable rule templates for `.claude/rules/` | ✅ Done |
| Agent | `refactorer` | Small, test-verified refactors that preserve behavior | ✅ Done |
| Skill | `changelog-writer` | Changelog and release notes from git history | ✅ Done |
| Docs | `docs/authoring-guide.md` | How to add agents, skills and rules consistently | ✅ Done |
| Skill | `kanban-prioritizer` | Read any Kanban board/backlog and propose a prioritized order, risks and quick wins | ✅ Done |
| Skill | `migration-planner` | Plan migrations and major upgrades with impact, steps, risks and rollback | ✅ Done |
| Skill | `incident-postmortem` | Blameless postmortems from incident evidence, with action items | ✅ Done |
| Skill | `api-docs` | API reference docs grounded in the code, with drift detection | ✅ Done |
| Agent | `db-reviewer` | Back-end: migrations, schema, indexes, queries, transactions and data-loss risks | ✅ Done |
| Agent | `api-reviewer` | Back-end: API contract design and backward compatibility | ✅ Done |
| Agent | `observability-reviewer` | Back-end: logging, metrics, tracing, health checks and operability gaps | ✅ Done |
| Agent | `perf-analyzer` | Back-end: bottlenecks, I/O, concurrency and caching, with evidence level | ✅ Done |
| Skill | `runbook-writer` | Operational runbooks grounded in code and deployment files | ✅ Done |
| Skill | `api-contract-check` | Spec vs code drift and breaking changes between contract versions | ✅ Done |
| Rules | `api-design`, `database`, `error-handling-logging` | Back-end rule templates for `.claude/rules/` | ✅ Done |
| Agent | `dependency-auditor` | Outdated, vulnerable, unused or risky dependencies and licenses | ✅ Done |

## Authoring guidelines

- English only, documented, no project-specific names or paths.
- Each skill: a `SKILL.md` with `name` and a trigger-oriented `description`; supporting files in `references/` or `templates/`.
- Each agent: single responsibility, minimal `tools` list, explicit output format.
- Prefer discovering facts from the repo over hard-coding assumptions.
