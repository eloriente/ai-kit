<!-- Compact fact sheet for agents. Keep under ~60 lines. Verified facts only; tag inferred ones. -->
# Project map

Generated at commit `<short-sha>` on `<YYYY-MM-DD>` by project-onboarding. Regenerate when the structure, stack or commands change.

## Identity
<one line: what the project is> · Status: <maturity, in-progress work>

## Stack
- Language/runtime: <name version> · Framework: <name version> · Package manager: <npm | pnpm | yarn | pip | mvn | …>
- Data stores and integrations: <DB engine and ORM, queues, external APIs>
- Tooling: <lint, format, test framework, CI>

## Structure
- `<path>/` — <role>
- `<path>/` — <role>
(5–10 folders that matter; not files)

## Entry points
- <HTTP routes | CLI | jobs | consumers>: `<path>`

## Commands
- Install: `<cmd>` · Run: `<cmd>` · Test: `<cmd>` · Single test: `<cmd>` · Lint/typecheck: `<cmd>` · Build: `<cmd>`
- Required env/services: <from .env.example / compose>

## Conventions and guardrails
- <enforced rules, naming, error format, test style> — cite `CLAUDE.md`, `.claude/rules/`, ADRs; don't restate them
- What is enforced by CI/hooks: <list or none>

## Known risks
- `<path:line>` — <observed fact that could bite> (inferred)

## Not covered
- <areas not explored, assumptions>
