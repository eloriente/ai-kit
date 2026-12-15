---
applyTo: '[migrations glob, e.g. **/migrations/**],[models/repositories glob, e.g. src/**/models/**],[models/repositories glob, e.g. src/**/entities/**],[models/repositories glob, e.g. src/**/repositories/**],**/*.sql'
---

# Database conventions

Template: set the globs to the migrations and data-access code, and replace the bracketed items with the repo's real choices: engine, migration tool and ORM (see `repo-conventions`). Delete any rule the repo doesn't follow.

## Rules
- **Use the repo's migration tool for every schema change** — [tool]; never edit the database by hand or change a migration that was already applied; add a new one.
- **Make migrations safe to deploy online** — expand → migrate → contract: add nullable or defaulted columns first, backfill in batches, drop or rename only after no code uses the old shape.
- **Name things consistently** — [table/column casing, plural vs singular, index and constraint naming].
- **Enforce invariants in the schema** — primary keys, foreign keys, `NOT NULL`, unique and check constraints, not only in application code.
- **Index for the queries you write** — every frequent filter, join and sort column; verify with the query plan; avoid redundant indexes.
- **Avoid N+1** — load related data with joins or batched fetches ([eager-loading mechanism of the ORM]).
- **Bound every query** — no unbounded `SELECT`s on growing tables; paginate; select only needed columns.
- **Wrap multi-step writes in a transaction** — keep transactions short and free of external calls.
- **Use proper types** — exact decimals for money, timezone-aware timestamps, no JSON blobs for data you query on.
- **Never** concatenate user input into SQL — use parameters or the ORM's query builder.
- **Never** run destructive or backfill statements without a backup or reversal path.

## Example
See `[path/to/representative/migration]`.
