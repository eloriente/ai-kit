## Feature flow: <task in one line>

**Result:** Ready to commit | Ready with open findings | Stopped at <step> — <reason>

### Steps
| Step | Status | Notes |
|---|---|---|
| Clarify | done / skipped | <assumptions or answers> |
| Decide | done / skipped | <chosen option> |
| Plan | approved / skipped (small change) | <1 line> |
| Implement | done | <files changed> |
| Review | done | <reviewers run / skipped> |
| Fix rounds | <0–2> | <findings applied> |
| Commit text | done | |

### Decisions at the gates
- <gate>: <what the user chose>

### Changes
- `path` — what and why

### Verification
- <command> → pass | fail (verbatim error) | not run (reason)

### Open findings
- <finding> — deferred | dismissed (<reason>) | unresolved

### Decisions for you
- <product or infra decision that was deferred, with the options and the trade-off>

### Commit and PR
<message and commands from commit-and-pr, for the user to run>
