# Authoring guide

How to add agents, skills and rules to ai-kit so they stay consistent. Complements the "Authoring guidelines" in the README.

## Which artifact to create

| Need | Use | Why |
|---|---|---|
| A repeatable procedure with templates, run in the main conversation | **Skill** | Loaded on demand by its `description`; the user keeps full context |
| An isolated task with its own tools and a focused report | **Agent** | Separate context window and restricted `tools`; returns one result |
| A standing instruction for certain files | **Rule** (`rules/`) | Path-scoped; always applies when matching files are touched |
| A default for every session | `CLAUDE.md` | Loaded each session; keep it short |

Rule of thumb: if it reads files and reports (reviews, diagnosis), make it a read-only agent; if it produces a document from a template, make it a skill. Work that needs the conversation context or user iteration (implementing, advising, writing tests) is also a skill; `feature-flow` chains those skills in the main conversation and delegates only the reviews to agents.

## Skills

Folder `skills/<name>/` with a `SKILL.md`; optional `templates/` and `references/`.

- Frontmatter: `name` (matches the folder) and `description`.
- The `description` decides when the skill triggers: say what it does, **when to use it** (phrases a user would say) and what it is *not* for, pointing to the sibling skill instead.
- Body sections used across the kit: `Principles`, `Modes` (if several), `Workflow`, `Report`.
- Put long or reusable material in `templates/` or `references/` and link it; keep `SKILL.md` scannable.

## Agents

Single file `agents/<name>.md`.

- Frontmatter: `name`, `description` (when to use + boundaries), `tools` (the minimum), `model: inherit`.
- One responsibility. If it needs another agent's job, name that agent and stop.
- Read-only by default: reviewers and advisors get `Read, Glob, Grep, Bash` (plus web tools only if needed). Grant `Write`/`Edit` only to agents that must change files.
- Body: a one-line role, `Operating rules`, `Workflow`, an explicit `Output format`.

### Conventions for review and analysis agents

- **One severity scale:** every reviewer uses **Blocker** (fix before merge or release), **Should fix** and **Nit**, with the domain meaning in its own `Severity` section (e.g. a security flaw exploitable with realistic preconditions is a Blocker). Headings in the report are `### Blocker`, `### Should fix`, `### Nit`. This lets `review-pipeline` merge reports without translating labels.
- **Keep `description` short:** descriptions load into every session. Aim for about 400 characters: when to use it, what it finds, read-only, and which sibling to use instead.

Learned from testing the back-end agents on a real repo. Each reviewer repeats these in its own "Operating rules", since an agent copied alone has no access to this guide.

- **Scope order:** uncommitted changes first (including untracked files via `git status`), then the rest of the area.
- **No project guidance:** if there is no `CLAUDE.md`, rules, ADRs or spec, say so under limits and use the code and framework defaults.
- **Report size:** top 8 findings by severity, numbered continuously, near-duplicates merged; a brief mode (verdict and findings only) on request.
- **Non-interactive runs:** state the assumption and continue instead of asking.
- **Citations:** `path:line`, or `path:function` / lockfile entry when no stable line exists.
- **Lanes:** one-line pointer to the sibling agent for anything outside the agent's scope.
- **Unrelated changes:** if the uncommitted changes don't touch the requested area, say so in one line and move on to the area.
- **Caller restrictions win:** read-only, no network, no benchmarks or a line budget from the caller override the agent's rules; list what was skipped.
- **Compact form:** verdict and findings only; drop "Looks good" and "Questions" first; nits don't count toward the cap.
- **Project map:** read `.claude/project-map.md` first if it exists (created by `project-onboarding`, step 4) and verify only what the agent relies on. This avoids every agent re-exploring the repo.

## Rules

File `rules/<topic>.md` with optional `paths` globs in the frontmatter. They are **templates**: bracketed items (`[framework]`) are filled in per repo, preferably by `repo-conventions`, and rules the repo doesn't follow are deleted.

## Shared principles

- **Project-agnostic.** No stack, product or path assumptions; discover from the repo.
- **Evidence over guesses.** Claims cite `path:line`, a command output or a source; uncertain ones are marked `(unverified)`.
- **Repo conventions win** over the kit's defaults and over generic best practice.
- **Git is the user's.** Nothing here commits, pushes, branches or opens PRs; agents propose the commands.
- **Say what wasn't verified.** Every report lists checks that were run and those that weren't.
- **English only** in the files; the agent replies in the user's language.

## Keeping the kit exportable to Copilot

`scripts/export-copilot.py` generates the committed `copilot/` folder mechanically (never edit it by hand), so new files should stay within what it handles:

- Frontmatter in agents: `name`, `description`, `tools`, `model: inherit` only. Use tool names Copilot accepts as aliases (`Read`, `Glob`, `Grep`, `Bash`, `Edit`, `Write`, `WebSearch`, `WebFetch`).
- Reference project guidance as `` `CLAUDE.md`, `.claude/rules/` `` (or `` `CLAUDE.md` `` alone): the exporter rewrites those spellings to `AGENTS.md` and `.github/instructions/`.
- Rules: list globs under `paths:`; commas inside braces are fine (they are expanded).
- Skills are copied as is, so keep `SKILL.md` to `name` and `description` in the frontmatter.
- Frontmatter must be valid YAML: Copilot parses it strictly and silently skips files that fail. Wrap a `description` in double quotes if it contains `: ` or ` #`. The exporter fails on this.

## Checklist before adding something

- [ ] Doesn't duplicate an existing skill/agent (check the README roadmap); boundaries stated both ways.
- [ ] `description` makes the trigger and the non-goals clear.
- [ ] `tools` list is minimal.
- [ ] Output format is explicit and omits empty sections.
- [ ] No project-specific names, paths or secrets.
- [ ] README roadmap updated.
- [ ] `copilot/` regenerated and `--check` passes (commands in the README).
- [ ] Tried on a real repo and the result matched the described behavior.
