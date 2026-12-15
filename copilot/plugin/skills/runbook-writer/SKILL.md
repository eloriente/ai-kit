---
name: runbook-writer
description: Write or update operational runbooks for a service from its code, configuration and deployment files — how to deploy, roll back, check health, handle common alerts and failures, and where to look first. Use when asked for a "runbook", "playbook", "operations guide" or "on-call guide", before handing a service to operators, or to fix an outdated runbook. For READMEs and module docs use docs-writer; for incident write-ups use incident-postmortem.
---

# runbook-writer

A runbook someone can follow half-asleep during an incident: exact steps, real commands, clear stop points.

## Principles
- **Ground every step in the repo.** Commands, ports, env vars, endpoints, job names and dashboards must come from scripts, compose/K8s/IaC files, CI/CD config, code or existing docs. Never invent them. Unknown → a visible `TODO: confirm with <owner>` and list it in the report.
- **Verify commands exist.** Each repo-specific command must exist in a manifest, script, Makefile or pipeline. Standard tool commands (e.g. `kubectl rollout undo`) are fine if they match the deployment tooling found.
- **Never run operations.** Don't deploy, restart, connect to environments or change anything while writing; read files only.
- **Safe by default.** Mark destructive or irreversible steps (data deletion, schema rollback, failover) with a warning and a confirmation point; prefer reversible actions first.
- **Symptom-first.** Organize by what the operator sees (alert, error, slow), then check, cause, action, and escalation, not by code structure.
- **No secrets.** Reference where credentials live (vault, secret name); never include values.
- **Follow the repo.** Match an existing runbook folder, template and language (`docs/runbooks`, wiki export); default English.

## Workflow
1. **Discover**: entry points, dependencies, deployment and CI/CD files, config and env vars, health endpoints, scheduled jobs and queues, logging/metrics setup, existing runbooks and ADRs.
2. **Map operations**: how it is built, deployed, configured, scaled, rolled back, and restarted; where logs, metrics and dashboards are (only as found in the repo).
3. **Derive failure modes**: from the code and dependencies: dependency down, queue backlog, failed job, bad deploy, config error, full disk/memory, expired certificate or credentials, migration failure. Use alerts or error handling already in the repo as the source; don't invent alert names.
4. **Write each procedure**: trigger/symptom → impact → diagnosis steps with commands and expected output → remediation → verification → rollback → escalation.
5. **Self-check**: every command and name traceable; destructive steps flagged; steps ordered; no placeholders without `TODO`; a newcomer could follow it.
6. **Write** the file in the repo's location, or `docs/runbooks/<service>.md`; don't commit.

## Default structure
```
# Runbook: <service>

## Overview
Purpose, owner/team (TODO if unknown), criticality, dependencies, environments.

## Quick reference
| What | Where |
|---|---|
| Logs / Metrics / Dashboards | <as found in the repo> |
| Health endpoints | <paths> |
| Deploy pipeline | <path/name> |

## Routine operations
### Deploy
### Roll back
### Scale / restart
### Rotate secrets or certificates

## Troubleshooting
### <Symptom or alert>
- **Impact**:
- **Check**: <command> → <expected output>
- **Likely causes**:
- **Fix**: <steps> (⚠ destructive steps flagged)
- **Verify**:
- **Escalate when**: <condition> → <contact role>

## Dependencies and failure behavior
| Dependency | If it is down | Degradation / action |
|---|---|---|

## Open items
- TODOs to confirm
```

## Report
Give the path, then: sections with `TODO`s, commands not found in the repo, and questions for the service owner.
