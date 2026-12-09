---
name: docs-writer
description: Write or update accurate technical documentation grounded in the code — project READMEs, README entries for a service/module/folder, per-module docs, and short repo descriptions. Use when asked to document a project, folder, service or feature, to add or fix a README section, or to write a GitHub repo description. Not for decision records (use adr-writer) or for generating CLAUDE.md (use repo-conventions).
---

# docs-writer

Documentation that a newcomer can follow and that stays true to the code.

## Principles
- **Ground every statement in the repo.** Read code, config, compose files and scripts first. Never invent features, ports, env vars, flags or commands. Unknown → ask once; if you can't ask (dry-run, unattended), write a visible `TODO` and list it in the report.
- **Verify commands.** Each repo-specific command must exist in a manifest, script, compose file or Makefile. Standard tool commands (e.g. `docker compose logs`) are allowed. Don't run builds or installs just to document.
- **Code is the source of truth.** When docs and code disagree, document the code, mark the spot `TODO(conflict)`, and report it. If the code itself is broken (e.g. invalid YAML), document what it clearly intends, flag it, and don't fix it unasked.
- **Match the repo.** Reuse its README structure, heading style, tone and link conventions; add to existing docs rather than restructuring them. Don't duplicate content: a short summary in the parent README, detail beside the code.
- **Language.** Follow the language of the majority of existing docs (none → English) and translate template headings accordingly. Reply to the user in their language.
- **Secrets.** Document variable *names* and where they're set; never values, default passwords or tokens. If no `.env.example` exists, say so and list the names found in code/compose.
- **Don't enumerate what can be globbed.** Point to directories.
- **Only sourced sections.** Operations, troubleshooting and similar sections appear only if derivable from the repo; otherwise omit them or add a `TODO`.
- **Write, don't commit.** If given an output path (dry-run), write only there, never into the repo.

## Modes
| Situation | Mode |
|---|---|
| Parent README has no entry and no detail doc exists | **Entry / module doc**: short parent entry + detail doc in the folder |
| Entry and/or detail doc exist | **Update / audit**: fix stale facts, broken links, wrong commands; keep correct wording |
| New project or no README | **README** |
| Asked for a repo blurb | **Repo description**: one line ≤ ~120 chars + 3–6 lowercase, hyphenated topics; derived from the README and manifest, in the repo's language |

When the module README already *is* the detail doc, treat the parent entry as the short summary linking to it.

## Workflow
1. **Scope**: what to document and for whom (user, operator, contributor); assume the natural reader if unstated.
2. **Locate conventions**: existing READMEs/`docs/`, structure, language, link style, where detail docs live. Note repo-level oddities (title ≠ folder name, no license, no commits) and report them; don't fix.
3. **Read the subject** (parallel where independent): entry points, manifests/scripts, compose/Dockerfiles, `.env.example`, configs, ports/volumes/dependencies, tests, CI. For services: purpose, images/versions, ports, volumes, env vars, inter-service dependencies, start/stop, where data lives.
4. **Draft** from [templates/readme.template.md](templates/readme.template.md) or [templates/module-doc.template.md](templates/module-doc.template.md), adapted to the repo's own structure. Omit empty sections; strip template comments and placeholders.
5. **Self-check**: commands, paths, ports, variables and links verified; no invented facts; no duplicated content between parent and detail doc; scannable (short paragraphs, tables for config, code blocks for commands).
6. **Write** the files and report: paths, what was added/changed, conflicts, TODOs, open questions.

## Update/audit checklist
- Commands, versions, ports, volumes and env vars match the code.
- Links and anchors resolve; indexes list new items.
- Removed features are gone; new ones are described.
- Code/doc inconsistencies are reported, not silently resolved in either direction.
