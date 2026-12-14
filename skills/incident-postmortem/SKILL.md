---
name: incident-postmortem
description: Write a blameless postmortem for an incident, outage or serious bug from the evidence provided (timeline, logs, chat, commits, alerts), with impact, timeline, root cause, contributing factors, what went well or badly, and tracked action items. Use after an incident, when asked for a "postmortem", "RCA", "incident report" or "retro of the outage", or to review an existing one.
---

# incident-postmortem

Learn from the incident, not blame for it. Facts first, systems over people.

## Principles
- **Blameless.** Describe what happened and which conditions allowed it; never name individuals as the cause. Use roles ("the on-call engineer") and focus on process, tooling and design.
- **Facts only.** Every timeline entry and metric traces to a source (log, alert, commit, chat message, ticket) with its timestamp and timezone. Unknown → `unknown` or an open question; never fill gaps with plausible guesses.
- **Separate fact, cause and opinion.** Timeline = facts; root cause = analysis backed by evidence; recommendations = judgment. Label confidence.
- **Root cause is a system property.** Ask "why" repeatedly until reaching something fixable (a missing check, an unsafe default, a gap in monitoring), not "someone made a mistake".
- **Actions must be actionable.** Each has an owner role or placeholder, a concrete outcome and a priority; prevent recurrence, improve detection, and reduce impact, in that order of leverage.
- **Sensitive data.** No secrets, tokens, customer data or personal information in the document; reference where they are instead.
- **Read-only on systems.** Inspect logs, history and code only; never touch live systems. Don't create tickets or send the document; propose them.

## Workflow
1. **Collect evidence**: ask for or find alerts, logs, dashboards exports, deploy history (`git log`, tags), chat excerpts, ticket. Note what is missing.
2. **Build the timeline**: ordered, with timestamps in one timezone: start of the cause, first signal, detection, response steps, mitigation, resolution. Compute time to detect, to mitigate and to resolve.
3. **Quantify impact**: users/requests/revenue/data affected, duration, severity, per the evidence; mark estimates.
4. **Analyze**: root cause and contributing factors (e.g. change, config, capacity, dependency, testing and monitoring gaps) using "5 whys" or a causal chain. Check it explains every observation.
5. **Assess the response**: what worked (detection, runbooks, communication) and what didn't.
6. **Define actions**: prevent / detect / mitigate, each with owner placeholder, priority and a verifiable "done".
7. **Self-check**: blameless wording, every claim sourced, no sensitive data, actions are measurable.
8. **Write** the document in the repo's postmortem location and format if one exists (`docs/postmortems`, wiki template); otherwise use the structure below. Language: the team's; default English.

## Default structure
```
# Postmortem: <short title>
Date: <YYYY-MM-DD> · Severity: <level> · Status: <draft | reviewed> · Authors: <roles>

## Summary
<what happened, impact and resolution in 3–4 lines>

## Impact
- Duration, scope, users/data affected, SLO/SLA impact

## Timeline (<timezone>)
| Time | Event | Source |
|---|---|---|

## Root cause
<explanation with evidence> — Confidence: confirmed | likely

## Contributing factors
- <factor>

## Detection and response
- Time to detect / mitigate / resolve
- What went well · What went poorly · Where we got lucky

## Action items
| Action | Type (prevent/detect/mitigate) | Owner | Priority | Done when |
|---|---|---|---|---|

## Open questions
- <unknowns>

## Lessons learned
- <takeaways>
```

## Report
Give the path or text, then: evidence gaps, claims at low confidence, and questions for the incident participants.
