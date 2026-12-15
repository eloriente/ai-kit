---
applyTo: '[routes/controllers/handlers glob, e.g. src/**/routes/**],[routes/controllers/handlers glob, e.g. src/**/controllers/**],**/openapi.*,**/*.proto'
---

# API design conventions

Template: set the globs to where the API is defined and replace the bracketed items with the repo's real choices (see `repo-conventions`). Delete any rule the repo doesn't follow.

## Rules
- **Follow the existing style** — [naming/casing], [URL structure], [error format]. Copy a sibling endpoint before adding a new one.
- **Use methods and codes correctly** — [GET safe and idempotent; PUT/DELETE idempotent; POST for creation/actions]; specific status codes, not `200` for everything.
- **One error format** — [`{ code, message, details }` | RFC 9457 problem details]; stable machine-readable codes, safe messages, no stack traces.
- **Validate at the boundary** — [validation library]; return field-level errors; set size limits.
- **Paginate collections** — [cursor | offset] with a default and a maximum page size, stable ordering.
- **Make retried writes safe** — [idempotency key | natural idempotency] for operations clients may repeat.
- **Never make breaking changes silently** — no removing or renaming fields, tightening validation or changing types in place; add alongside, deprecate, or version per [versioning scheme].
- **Keep the spec in sync** — [update `openapi.*` / regenerate] in the same change as the code.
- **Never expose internals** — no database IDs or entity shapes unless intended; map to response DTOs.

## Example
See `[path/to/representative/endpoint]`.
