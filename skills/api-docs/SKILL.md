---
name: api-docs
description: Write or update API reference documentation grounded in the code — HTTP/REST endpoints, GraphQL operations, RPC/CLI commands or a library's public functions — with parameters, request/response shapes, errors, auth and examples. Use when asked to "document the API/endpoints", to keep an OpenAPI spec or API README in sync with the code, or to find undocumented or drifting endpoints. For general READMEs and module docs use docs-writer.
---

# api-docs

Reference docs a consumer can trust because each statement comes from the code.

## Principles
- **Code is the source of truth.** Derive routes, methods, params, schemas, status codes and auth from handlers, validators, DTOs/types, route config and middleware. Never invent endpoints, fields, limits or error codes. Unknown → `TODO` visible in the doc and listed in the report.
- **Follow the repo.** If the project has an OpenAPI/Swagger spec, generator (annotations, `@nestjs/swagger`, FastAPI, tsoa…), docs folder or style, update that instead of creating a parallel format. Keep generated files generated: change the source annotations, not the output.
- **Examples must be real.** Requests/responses come from tests, fixtures, schemas or actual handler output shapes; mark synthetic examples as such and use obviously fake data, never real secrets or personal data.
- **Verify, don't run against live systems.** Don't call real services or start servers just to document. Use only the project's own offline tooling (e.g. a spec generation script) if it is cheap and safe.
- **Report drift.** Where an existing spec or doc disagrees with the code, cite both (`path:line`) and fix only the documentation, never the code.
- **Match language and tone** of existing docs; default English.

## Workflow
1. **Locate**: find the API surface (router files, controllers, resolvers, `openapi.*`, proto files, CLI definitions, public exports) and existing docs and generators.
2. **Inventory**: list every endpoint/operation/command with method, path, handler `path:line`, auth requirement and middleware (rate limit, validation).
3. **Detail each**: parameters (path, query, header, body) with type, required/optional, defaults and constraints; success and error responses with status and shape; pagination, filtering, idempotency, versioning if present.
4. **Cross-cutting**: authentication and authorization, error format, rate limits, content types, base URL and environments (as configured in the repo).
5. **Compare** with existing docs/spec: missing, outdated, and extra entries.
6. **Write or update** in the repo's format; for new docs use the structure below. Keep entries consistent and sorted as the code or spec groups them.
7. **Self-check**: each endpoint in the code is documented once; every field and status code is traceable; examples match schemas; links resolve; no placeholders without `TODO`.
8. **Report**: files changed, endpoints added/updated/removed, drift found, open `TODO`s.

## Default structure (when none exists)
```
# <API name> reference

## Overview
Base URL, versioning, content type, authentication, error format, rate limits.

## <Resource or tag>
### `METHOD /path`
<one-line purpose> · Auth: <requirement> · Handler: `path:line`

**Parameters**
| Name | In | Type | Required | Description |
|---|---|---|---|---|

**Request body** — <schema or example>

**Responses**
| Status | Meaning | Body |
|---|---|---|

**Example**
<request and response>
```

## Notes
- Documenting an OpenAPI spec: keep it valid; run the project's spec linter if one exists.
- Breaking or deprecated endpoints: mark them clearly and point to the replacement.
