# Growth Ledger

Append-only. Never edit or delete rows. To update an outcome, append a new row that references the original date and task. Agents log via `scripts/log_to_ledger.py`.

Status: `DRAFTED`, `APPROVED`, `EXECUTED`, `REJECTED`, `FAILED`
Result: `PENDING`, `WINNER`, `LOSER`, `NEUTRAL`

| Date | Agent | Task | Action Taken | Status | Result | Notes |
|---|---|---|---|---|---|---|
| 2026-11-30 | system | Initialise Marketing OS | Scaffolded core files and first two agents | EXECUTED | NEUTRAL | Setup only |
