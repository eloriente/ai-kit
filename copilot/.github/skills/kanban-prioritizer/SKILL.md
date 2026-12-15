---
name: kanban-prioritizer
description: "Read the tasks of any Kanban board or backlog (Jira, Trello, Linear, GitHub Projects, Azure DevOps, Notion, CSV/markdown export, or pasted text), analyze them and propose a prioritized order with rationale, dependencies, risks and quick wins. Use when asked to \"prioritize the backlog/board\", \"what should we do first\", \"analyze these tickets\", \"plan the sprint\" or \"find blocked or stale tasks\". Read-only: it recommends an order and never moves, edits or creates tickets."
---

# kanban-prioritizer

Turn a board into a defensible work order. Recommend, don't decide, and don't touch the board.

## Principles
- **Read-only.** Never create, move, assign, comment on or edit tickets, even if the tool allows it. Propose changes as a list for the user to apply.
- **Evidence from the tickets.** Every score and claim traces to a field or text in a ticket (ID cited). Missing data → mark `unknown` and say what would settle it; never invent estimates, deadlines or dependencies.
- **Context decides priority.** Ask once for the goal and constraints if not given: sprint/release goal, deadline, team capacity, strategic themes. Without them, state the assumption used.
- **Show the reasoning.** The user must be able to disagree with a single score. Keep the model simple and visible.
- **Privacy.** Ticket content may be sensitive; keep it in the reply and don't send it to external services or save it to memory.
- **Respect the board's vocabulary.** Use its own statuses, labels and priority names; don't impose new ones.

## Getting the board
Pick the first source that works, and say which one was used:
1. A connector or MCP tool for the board's tool (check the available tools), or its CLI (`gh project`, `jira`, `linear`…) using read commands only.
2. A file the user points to (CSV, JSON, markdown export).
3. Text pasted into the conversation.

No access → ask the user for an export or paste; list the useful fields. Large boards: scope by column, sprint, label or assignee, and state the scope; don't silently sample.

## Workflow
1. **Frame**: goal, time horizon, capacity, constraints. Note anything the user already decided (don't re-litigate fixed priorities).
2. **Collect**: for each task capture ID, title, status/column, assignee, labels/type, priority, estimate, created/updated dates, due date, links/dependencies, description and acceptance criteria. Tag missing fields.
3. **Normalize**: drop duplicates, flag near-duplicates, separate epics from actionable tasks, exclude done/archived.
4. **Health check**: find tasks that are
   - blocked or with an unfinished dependency;
   - stale (no update for a long time relative to the board's pace);
   - unestimated, unassigned or without acceptance criteria;
   - overdue or with an imminent deadline;
   - too large to finish in one iteration (suggest splitting);
   - in progress for far longer than peers (WIP / flow problem).
5. **Score** with a simple, visible model (see [references/prioritization.md](references/prioritization.md)): default **value × urgency ÷ effort**, each 1–5, with risk reduction as a tiebreaker. Use the board's own scheme if it has one (RICE, WSJF, MoSCoW). Scores are for ordering, not precision.
6. **Order** respecting dependencies first (blockers before blocked), then score, then flow (finish in-progress before starting new work). Mark quick wins (high value, low effort) and items to defer or drop.
7. **Check against capacity**: if estimates and capacity exist, show where the cut line falls.
8. **Report** using [templates/prioritization-report.template.md](templates/prioritization-report.template.md).

## Report rules
- Lead with the recommended order (top 5–10), then the issues found, then the questions.
- Each ranked item: ID, title, one-line reason, and its scores.
- Separate **facts** (from tickets) from **judgments** (yours).
- List assumptions, missing data and what would change the order.
- Propose board changes (move, split, reassign, close, add acceptance criteria) as a checklist the user applies; don't perform them.

## Notes
- Different boards, same method: map the tool's fields onto the list in step 2 and continue.
- If the user wants a deeper roadmap or a decision between competing initiatives, hand off to `tech-advisor`; to record the outcome, use `adr-writer`.
