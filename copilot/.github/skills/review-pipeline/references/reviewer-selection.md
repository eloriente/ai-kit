# Reviewer selection

Match on the changed file paths first, then on diff content. A signal needs real evidence in the diff; a file merely living near one does not count. Strongest signal wins when the cap applies.

| Reviewer | Always | Select when the change touches | Typical signals | Leave to another reviewer |
|---|---|---|---|---|
| `code-reviewer` | yes | any code | — | exploitable flaws → `security-reviewer`; WCAG → `a11y-reviewer` |
| `security-reviewer` | | authentication/authorization, session or token handling, crypto, user input reaching queries/shell/templates/URLs, file upload or path handling, secrets or env config, CORS/headers, infra or CI config | `auth`, `guard`, `jwt`, `password`, `exec(`, `eval`, raw SQL, `Dockerfile`, workflow files | dependency CVEs → `dependency-auditor` |
| `db-reviewer` | | schema, migrations, models/entities, repositories, queries, indexes, transactions | `migrations/`, `*.sql`, `schema`, `Entity`, ORM calls, `$set`/`$inc`, `findOne`/`find` in new code | request latency → `perf-analyzer` |
| `api-reviewer` | | routes, controllers, DTOs/serializers, OpenAPI/proto/GraphQL schema, status codes, pagination, versioning | `controller`, `routes/`, `openapi.*`, `*.proto`, `@Get`/`@Post` | spec drift check → skill `api-contract-check` |
| `a11y-reviewer` | | UI components, templates, pages, styles | `*.tsx`, `*.vue`, `*.html`, `*.css`, `*.scss`, templates | — |
| `observability-reviewer` | | logging, error handling, new external calls, background jobs, health checks, metrics | `logger`, `catch`, `try`, queues/cron, HTTP clients | — |
| `perf-analyzer` | | hot paths, loops over I/O, large result sets, caching, N+1 patterns — or the user asked about speed | queries inside loops, unbounded lists, `await` in `for` | index/schema design → `db-reviewer` |
| `dependency-auditor` | | manifests or lockfiles: `package.json`, lockfile, `pom.xml`, `requirements*.txt`, `go.mod`, `Cargo.toml` | dependency added, removed or bumped | — |

## Rules of thumb
- Docs-only, comment-only or formatting-only change: `code-reviewer` alone, or none if trivial; say so.
- A migration plus model changes: `db-reviewer` before `api-reviewer` when only the cap allows one.
- Tests-only change: `code-reviewer` alone.
- The user named reviewers ("also check security"): honor it even above the cap.
- Unsure whether a signal is real: skip it and list it as skipped, so the user can ask for it.
