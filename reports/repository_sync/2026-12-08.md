# Repository synchronization — 2026-12-08 intraday

| Area | State | Notes |
|---|---|---|
| data | UPDATED | Active quantity ledger, execution records, public cash model, candidate review and index |
| notebooks | UPDATED | Explicit historical flag, same-price rotation comparison and index |
| scripts | UPDATED | Trade replay, public-close reference, stale report gate and documentation |
| src/alpha | UPDATED | Exact decimal execution replay |
| tests | UPDATED | Regression coverage and first post-trade report fixture |
| reports | PARTIAL | Rotation report, stress comparison and indexes updated; latest complete session preserved pending market close |
| docs / README | UPDATED | Date and provenance, monitoring and index updates |
| workflows | UPDATED | Run active ledger regressions before market publication |
| historical research | NO CHANGE | Preserve dated inputs |

Python CI passed for the core implementation commit [343fd71](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48074001479). Additional documentation and first-session regression changes require their own CI check. First complete post-trade price/FX panel remains pending. Public cash is a modelling assumption; no private account snapshots are published.
