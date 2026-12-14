---
paths:
  - "src/**"
  - "app/**"
  - "server/**"
  - "services/**"
---

# Error handling and logging conventions

Template: set the globs to the back-end source and replace the bracketed items with the repo's real choices (see `repo-conventions`). Delete any rule the repo doesn't follow.

## Rules
- **Use the repo's logger** — [logger]; never `print`/`console.log` in production code. Levels: [error = needs action, warn = degraded, info = business events, debug = diagnostics].
- **Log structured data with context** — [JSON | key=value] including [request/correlation ID, tenant, operation]; keep messages stable and searchable.
- **Handle each error once** — log it where it is handled, not at every layer; rethrow with the original cause attached.
- **Never swallow errors** — no empty `catch`; if ignoring is intended, comment why and log at a suitable level.
- **Use the repo's error types** — [domain/error classes]; map them to responses in one place ([error handler/middleware]), with a stable machine-readable code.
- **Never leak internals to callers** — no stack traces, SQL or file paths in responses; details go to logs.
- **Never log secrets or personal data** — tokens, passwords, keys, full card numbers, [PII fields]; mask or omit.
- **Set timeouts on every outbound call** and bound retries with backoff and jitter; make retried operations idempotent.
- **Fail fast on bad configuration** — validate at startup with a clear message.
- **Background jobs report failures** — a failed job emits an error log and a metric, and goes to [retry/dead-letter policy].

## Example
See `[path/to/representative/handler-or-error-middleware]`.
