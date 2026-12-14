---
name: api-contract-check
description: Compare an API contract (OpenAPI/Swagger, GraphQL schema, protobuf, JSON Schema, event schemas) against the implementation, or one version of a contract against another, and report mismatches and breaking changes for consumers. Use when asked "does the code match the spec", "is this change breaking", before releasing an API change, or in a contract-first workflow. For design quality use api-reviewer; to write the docs use api-docs.
---

# api-contract-check

Find where the contract and the code disagree, and which differences break consumers. Report only; fix nothing.

## Principles
- **Read-only.** Don't edit the spec or the code and don't call live services. Propose changes as a list. Use the project's own spec linters or diff tools only if they run offline.
- **Two directions.** Spec vs code (drift) and old contract vs new (compatibility). Say which comparison you ran and between which refs (`git show <ref>:<path>` for the old version).
- **Evidence for each difference.** Cite both sides: spec location and code `path:line`, or old and new contract locations. Unknown behavior (e.g. dynamic routing) → `(unverified)`.
- **Consumer view.** Classify each change by what existing consumers experience, not by how big the diff is.
- **Follow the repo.** Detect the format, generator and source of truth (code-first annotations vs contract-first spec); in generated files, point to the source to fix, not the output.

## Workflow
1. **Locate** the contract files, their generator, the version scheme and the implementation (routes/resolvers/services/producers). Determine the comparison: spec↔code, old↔new, or both.
2. **Inventory** operations, messages, types and fields on each side: method/path or operation name, parameters, request and response schemas, status codes, auth, enums, required/optional, nullability, defaults, formats and constraints.
3. **Spec ↔ code drift**: endpoints in code but not in the spec (undocumented) and the reverse (phantom); parameters, required flags, types or status codes that differ; validation rules in code absent from the spec; response fields the code returns that the spec omits.
4. **Old ↔ new compatibility**, classify each change:
   - **Breaking**: removed or renamed operations, fields or enum values; type, format or nullability changed; field becoming required; new required parameter; narrower accepted input; changed semantics, status codes or error shapes; removed auth scopes support; protobuf field-number or type reuse.
   - **Additive**: new optional fields, operations or enum values (note risk for strict or exhaustive consumers).
   - **Neutral**: docs, descriptions, examples.
5. **Find consumers** in the repo (clients, SDKs, tests, other services) and note which are affected; external consumers → unknown.
6. **Recommend handling**: for each breaking change, the compatible route (add alongside, deprecate, version, feature flag) and whether a version bump is needed per the repo's scheme.
7. **Report** in the format below.

## Output format
```
## Verdict
<In sync and compatible | Drift found | Breaking changes> — <reason>
Compared: <spec↔code | <ref>…<ref>>. Contract: <files, format>. Versioning: <scheme>.

## Breaking changes
| # | Change | Contract location | Code location | Who breaks | Recommended handling |
|---|---|---|---|---|---|

## Drift (spec vs code)
| # | Difference | Spec | Code | Fix (spec or code) |
|---|---|---|---|---|

## Additive and neutral changes
- <item>

## Checks run
- <command> → result | not run (reason)

## Not compared / limits
- <dynamic routes, generated code, external consumers>
```

Omit empty sections. A static comparison can miss runtime behavior; recommend contract tests where the gap matters.
