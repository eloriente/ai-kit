# ai-kit

A portable toolkit of agents, skills and instructions for Claude Code (with an exporter for GitHub Copilot) that improves a Software Engineer's daily workflow. Everything is project-agnostic: it discovers each repository's own conventions instead of assuming a stack.

## Layout

```
ai-kit/
├── .claude-plugin/    # Claude Code plugin + marketplace manifests (install without copying)
├── .github/plugin/    # Copilot plugin marketplace manifest (points to copilot/plugin)
├── CLAUDE.md          # Base working instructions (copy/merge into a project)
├── skills/            # Skills: one folder per skill, each with a SKILL.md
├── agents/            # Subagents: one .md file per agent
├── rules/             # Reusable, path-scoped rule templates
├── copilot/           # Generated Copilot version (.github/...); do not edit by hand
├── scripts/           # export-copilot.py: generates copilot/ from the sources
└── docs/              # Authoring guide, design notes and decisions
```

## Installation

Short version: in Claude Code run `/plugin marketplace add eloriente/ai-kit` then `/plugin install ai-kit@ai-kit`. For the Claude and GitHub Copilot apps (plugin, per-project and global setups) see [docs/integration.md](docs/integration.md). Manual copy:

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

## Use with GitHub Copilot

App-level setup (project vs global, instructions, how to verify): [docs/integration.md](docs/integration.md).

`copilot/` is a ready-to-use Copilot version of the kit, generated from the Claude sources by `scripts/export-copilot.py`. Easiest: add this repo as a plugin marketplace in the Copilot app (see [docs/integration.md](docs/integration.md)). Or copy it into your project:

macOS / Linux:
```bash
cp -r ai-kit/copilot/.github/. <project>/.github/
```

PowerShell:
```powershell
Copy-Item -Recurse -Force ai-kit\copilot\.github\* <project>\.github\
```

Pick only what you need (`agents/`, `skills/`, `instructions/`, `copilot-instructions.md`) if you don't want everything.

| Kit | In `copilot/.github/` | Conversion |
|---|---|---|
| `agents/<n>.md` | `agents/<n>.agent.md` | Drops `model: inherit`; `tools` keep Claude names (Copilot accepts them as aliases); `CLAUDE.md`/`.claude/rules/` references become `AGENTS.md`/`.github/instructions/` |
| `skills/<n>/` | `skills/<n>/` | Copied as is (same `SKILL.md` format) |
| `rules/<n>.md` | `instructions/<n>.instructions.md` | `paths:` becomes `applyTo:` (braces expanded) |
| `CLAUDE.md` | `copilot-instructions.md` | Merge into the project's own file if it has one |
| agents + skills | `plugin/` | Agent Plugins 1.0 plugin (`plugin.json`, `skills/`, `com.github.copilot/agents/`); listed by `.github/plugin/marketplace.json` |

Caveats:
- Tested via the plugin in the GitHub Copilot app (skills and agents load). The file copy, VS Code and CLI routes follow GitHub's docs but have not been run end to end, so check them in your surface. Custom agents are in public preview on some IDEs.
- Read-only reviewers stay read-only only if Copilot honours the `tools` list; check it.
- Rule templates keep their `[placeholder]` globs: edit them, as with the Claude version.
- `repo-conventions` still generates `CLAUDE.md` and `.claude/rules/`; point it at `AGENTS.md` if you want those instead.

**Maintainers:** never edit `copilot/` by hand. After changing `agents/`, `skills/`, `rules/` or `CLAUDE.md`, regenerate and verify:

```bash
rm -rf copilot/.github copilot/plugin && python3 scripts/export-copilot.py copilot --only all
python3 scripts/export-copilot.py copilot --only all --check   # exit 1 if out of sync
```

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
| Skill | `feature-flow` | Task to reviewed, ready-to-commit change: implement, review, apply approved findings, draft commit text, with approval gates | ✅ Done |
| Skill | `review-pipeline` | Picks the relevant reviewers for a diff, runs them in parallel and merges one prioritized report | ✅ Done |

## Authoring guidelines

- English only, documented, no project-specific names or paths.
- Each skill: a `SKILL.md` with `name` and a trigger-oriented `description`; supporting files in `references/` or `templates/`.
- Each agent: single responsibility, minimal `tools` list, explicit output format.
- Prefer discovering facts from the repo over hard-coding assumptions.
