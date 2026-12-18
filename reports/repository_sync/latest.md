# Repository synchronization · 18 December 2026 close

Session 2026-12-18, Europe/Rome. Base main `9a9d087abb69fa2c812c3086e1d81e11b05e345a`. The table applies to this session and base SHA. The six held markets had a common full session. Dublin also traded. The independent terminal-price comparison covered 23 holdings and both published watchlist entries (one overlaps the holdings). One NOK holding used the ECB reference of 10.7000 NOK/EUR. All other holdings are EUR. This is an external market estimate.

| Directory | Status | Evidence |
|---|---|---|
| Root, README | VERIFIED_NO_CHANGE | Pinned source archive reproduced the base Git tree. Checked index links, project metadata and current publication paths. |
| docs, docs/governance, docs/methodology, docs/monitoring, docs/templates | VERIFIED_NO_CHANGE | Reviewed methodology and links. The 8 December archive distinguishes frozen-quantity attribution from execution-day profit and loss. |
| data | VERIFIED_NO_CHANGE | Replayed the configured ledger and confirmed events. Checked 23 unique issuers, quantities and public model cash. Historical inputs were preserved. |
| notebooks | VERIFIED_NO_CHANGE | Inspected dependencies in all seven notebooks. Executed code cells in 05 against the new close and 06 against its dated scenarios. The first five have no dependency on this publication. |
| scripts, src, src/alpha | VERIFIED_NO_CHANGE | Ran both public workflow commands and independent price, currency and previous-close reconciliation. Also ran compliance, December event study and intraday attribution. |
| tests | VERIFIED_NO_CHANGE | Full pytest suite on Python 3.12. All 147 tests passed. |
| reports | UPDATED | Indexed dated market report, attribution chart and candidate review. |
| reports/market_watch | UPDATED | Matched latest Markdown and position CSV to dated copies. Reconciled local-price and FX effects, direct NAV, and terminal quotes. Generated the dated SVG. |
| reports/watchlist | UPDATED | Matched both configured entries to dated terminal quotes. Checked latest and dated Markdown against the JSON. |
| reports/repository_sync | UPDATED | Published matching dated and latest technical checklists. |
| reports/backtesting, reports/daily, reports/intraday, reports/research, reports/snapshots | VERIFIED_NO_CHANGE | Reviewed dated scopes and inputs. Preserved historical reports including the separate monitoring portfolio. |
| .github, .github/workflows | BLOCKED | At 23:42 Rome the main-branch run list showed no Market Watch job for the 18 December close. The two latest scheduled jobs skipped collection and publication before the Rome cutoff. Base push CI passed. Automatic evening publication remains unverified. Local recovery ran the same collection commands and tests. |

[Official calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates, 18 December](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261218.pdf) · [First market job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/50184621433) · [Second market job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/50195185387) · [Base CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/50177169399) · [Market close](../market_watch/2026-12-18.md) · [Watchlist](../watchlist/2026-12-18.md).
