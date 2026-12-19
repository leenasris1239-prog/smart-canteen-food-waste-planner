# Acceptance test plan

Run `pytest -q` from repository root. Capture terminal output and dashboard screenshots for submission.

| Case | Scenario | Expected evidence |
|---|---|---|
| AT-01 | Best seller sells out early | stockout_flag remains set; observed sales are treated as a lower bound, not unconstrained demand |
| AT-02 | Planned event cancelled | event_flag can be set to 0 in scenario; forecast scenario changes |
| AT-03 | Shortage penalty changed | cost-sensitive recommendation and policy cost comparison respond |
| Extra | Reconciliation mismatch | audit marks row as mismatch |
| Extra | Negative cost | decision engine rejects input |
| Extra | Manager override | reason required and override logged |

The included tests verify core logic. For the live mentor variation, change the scenario in the UI/API and record the before/after output. Do not fabricate screenshots or approvals.
