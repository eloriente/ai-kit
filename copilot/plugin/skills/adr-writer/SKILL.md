---
name: adr-writer
description: Write, review, supersede or index Architecture Decision Records (ADRs) that capture a technical decision with its context, alternatives, trade-offs and consequences. Use when a significant technical choice is made or about to be made (framework, library, architecture, infrastructure, process), when asked to "document this decision", or to review/fix an existing ADR.
---

# adr-writer

Record *why* a decision was made so future readers don't have to reverse-engineer it.

## Principles
- **Record, don't decide.** If the user already made the decision, document it; don't re-litigate. If still deciding, compare options first (or use `tech-advisor` when available).
- **Never invent rationale.** Use only reasons from the user, the repo, or the conversation. Missing *why* → ask once, else list as an open question.
- **Honest alternatives.** ≥2 real options with genuine pros/cons, not strawmen.
- **Consequences both ways.** Include the downsides accepted.
- **Immutable once accepted.** *Accepted* = committed/merged, or the user says so. Don't rewrite history: supersede with a new ADR and link both ways. Untracked or uncommitted drafts may be edited freely.
- **One decision, ~1 page.**
- **Follow the repo.** Match the existing ADR folder, filename pattern, numbering, headings, status vocabulary and language; never impose the template on a repo that has its own scheme. Language: the majority of existing ADRs; mixed or none → English, noted as an open question.

## Modes
- **New**: document a decision.
- **Review**: verify an existing ADR; make minimal fixes; report the rest.
- **Supersede**: new ADR replaces an old one; the old one's status becomes `Superseded by NNNN` (the only edit allowed on an accepted ADR).
- **Index**: update the ADR list if the repo keeps one (add the row, check links resolve).

## Locate conventions (all modes)
Find the ADR folder (`docs/adr`, `docs/decisions`, `adr/`…). List files; infer numbering/padding, slug style, headings, statuses, index location. If filenames and titles disagree on padding, follow the filename for new files and report the mismatch. No ADRs exist → use [templates/adr.template.md](templates/adr.template.md) in `docs/adr/`, as `0001-short-title.md`.

## Workflow — New
1. Locate conventions.
2. Gather inputs (conversation → repo → ask once): problem and constraints, options considered, choice and why, known downsides, impact. Confirm facts you'll cite (versions, usage) in the code.
3. Scan existing ADRs for related or contradicted decisions; link them or propose a supersede.
4. Draft in the repo's scheme (or the template). Title = the decision as a noun phrase ("Use Express as the HTTP framework"). Status `Proposed` unless the user says accepted. Adapt headings to the repo (e.g. "Rejected alternatives"); Related and Follow-ups are optional.
5. Self-check: decision in one sentence; real alternatives; every reason traceable to a source; negative consequences present; no placeholders.
6. Write the file and add the index row; don't commit. Report path, status, open questions.

## Workflow — Review
1. Locate conventions; read the ADR, its siblings and the index.
2. Verify the decision and every factual claim against code, manifests and lockfiles (grep imports, versions); cite `path:line`.
3. Check the status against reality: is it committed? implemented, or only partly? Accepted on an untracked file or an unfinished migration is a question for the user, not a silent change.
4. Apply **minimal** fixes that keep the author's decision and reasoning: typos, broken links, missing index row, missing sections. Don't restructure to the template or change the decision date. If the ADR is already accepted, limit edits to typos, links and status.
5. Report in the reply (never inside the ADR body): findings, changes made, open questions.

### Review checklist
- Context states the forces, not just the solution.
- Decision is unambiguous and matches what the code does (drift → report with `path:line`; don't fix code or rewrite the ADR to match).
- Claims are traceable to the author, repo or conversation; flag unsourced ones (e.g. performance numbers).
- Alternatives and consequences are balanced, including what is lost.
- Status, date, supersedes/related links are right; listed in the index with a working link.
- Numbering/filename consistent with the repo; report scheme inconsistencies, don't normalise existing files unasked.

## Notes
- Use today's date from the environment for new ADRs.
- Write an ADR when a decision is hard to reverse, affects several parts, or will make a future reader ask "why?".
