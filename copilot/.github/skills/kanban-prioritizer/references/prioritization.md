# Prioritization frameworks

Use the board's or team's own scheme if it has one. Otherwise start with the default and say so.

## Default: value × urgency ÷ effort
Score each 1–5, using only evidence from the ticket; unknown → state the assumed value.

| Factor | 1 | 3 | 5 |
|---|---|---|---|
| Value | Nice to have | Clear benefit for some users or the team | Core goal, revenue, major pain or compliance |
| Urgency | Can wait indefinitely | Needed this quarter | Deadline, incident or blocks others now |
| Effort | Under a day | A few days | A sprint or more (consider splitting) |

`score = value × urgency ÷ effort`. Ties: higher risk reduction, then older, then smaller.

## Alternatives
- **MoSCoW** — Must / Should / Could / Won't for a fixed scope or release. Good for scope negotiation, weak for ordering within a group.
- **RICE** — (Reach × Impact × Confidence) ÷ Effort. Use when reach data exists; low confidence should lower the score.
- **WSJF** — (Business value + Time criticality + Risk reduction/Opportunity) ÷ Job size. Fits SAFe teams and cost-of-delay thinking.
- **Eisenhower** — Urgent/Important quadrants. Quick triage of a messy list.
- **Cost of delay** — what is lost per week of waiting. Best when deadlines or revenue are involved.

## Ordering rules (in this sequence)
1. Hard constraints: legal/compliance dates, incidents, committed deadlines.
2. Dependencies: blockers before the tasks they block.
3. Flow: finish in-progress work before starting new work; respect WIP limits.
4. Score: highest first.
5. Balance: avoid a sprint of only large items; keep room for quick wins and unplanned work if the team's history shows it.

## Common traps
- Treating the loudest requester as the highest value.
- Scoring unknown data as if it were known; flag it instead.
- Big tasks always losing on effort; propose a split so a slice can compete.
- Ignoring stale tasks: ask whether they're still wanted before ranking them.
