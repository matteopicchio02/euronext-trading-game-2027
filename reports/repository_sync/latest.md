# Repository check · 15 December 2026, 10:30 Rome observation

Input main `3fad1db37bbd2d228a1c6289068f34fed0c91ad6`. All checks refer to the 15 December intraday study and the completed common close of 14 December. The [Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) lists a trading day on the seven venues, including Dublin for research. The daily series remains at the completed session.

| Scope | Status | Evidence |
|---|---|---|
| Root and README | UPDATED | Linked the [morning study](../intraday/2026-12-15_1030.md). Package metadata, licence and ignore rules remain unchanged. |
| docs, governance, methodology, monitoring, templates | VERIFIED_NO_CHANGE | No change to the daily model or its documentation. The study states its own time window and FX basis. |
| data | VERIFIED_NO_CHANGE | Replayed the configured five trade events. The 23 quantities, single NOK line, confirmed ledger and cash convention reconcile. |
| notebooks | VERIFIED_NO_CHANGE | Ran all code cells in 05 and 06 on their existing inputs. Earlier notebooks have no dependency on this observation. |
| scripts | UPDATED | Added offline replication and the command index. Verified each five-minute mark against the last available one-minute bar within the same interval. Both samples use Yahoo Finance. |
| src/alpha | VERIFIED_NO_CHANGE | Reused the ledger replay and direct-issuer concentration checks. |
| tests | UPDATED | Added seven replay and input checks. The base suite passed 140 tests and the expanded suite passed 147 on Python 3.12. |
| reports, intraday, repository_sync | UPDATED | Added 23 equity marks, spot FX, index, timestamps, attribution and links. Archived the earlier session review separately. |
| reports/market_watch and reports/watchlist | VERIFIED_NO_CHANGE | Verified both 14 December mirrors, 23 positions, 2 watchlist observations and ECB conversion. No incomplete daily input used. |
| reports/research, snapshots, daily, backtesting | VERIFIED_NO_CHANGE | Historical analyses remain on their documented dates. The new comparison freezes quantities and excludes account flows. |
| .github and workflows | BLOCKED | [Base CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/49412649151) passed. The previous scheduled market trigger remains unverified. Today's evening runs are not yet due. No workflow changed or dispatched. |

Executed `python -m pytest -q`, `python -m scripts.check_compliance`, `python -m scripts.intraday_attribution` and notebook cell replays. [Prior synchronization](2026-12-14.md) · [Daily report](../market_watch/2026-12-14.md) · [Watchlist](../watchlist/2026-12-14.md).
