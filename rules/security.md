---
paths:
  - "src/**"
  - "app/**"
  - "server/**"
  - "api/**"
---

# Security conventions

Template: adjust the globs above to where request handling, auth and data access live. Delete any rule that doesn't apply to the stack.

## Rules
- **Never commit secrets** — read them from [env vars | secret manager]; `.env` files stay ignored, with a committed `.env.example` holding placeholders.
- **Validate untrusted input at the boundary** — use [validation library/pattern]; reject by default, allow-list what's expected.
- **Parameterize queries** — never build SQL/NoSQL/shell/template strings from user input.
- **Encode output for its context** — no raw HTML injection; use the framework's escaping.
- **Authorize on the server, per resource** — check ownership/role in the handler or service, not only in the UI.
- **Don't leak internals** — no stack traces, secrets or personal data in responses or logs.
- **Use vetted crypto and libraries** — no home-made crypto; no disabling TLS verification, even "temporarily".
- **Least privilege** — minimal scopes for tokens, DB users, containers and CI permissions.
- **Review new dependencies** — maintained, necessary, pinned through the lockfile of the repo's package manager.

## Example
See `[path/to/representative/handler]`.
