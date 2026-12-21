# Repository synchronization · 21 December 2026 close

Session 2026-12-21, Europe/Rome. All rows refer to base main `237bf1cfb141bd02b08b01acadfe2a5db4211da1`. Its Git tree matched the clean source archive. The six held markets had a common regular session. Milan had no after-hours session and Dublin also traded. The model uses a public cash assumption and publishes an external market estimate.

| Directory | Status | Evidence for this session and base |
|---|---|---|
| Root and README.md | VERIFIED_NO_CHANGE | Checked the public entry points, project configuration and relative index links. The current-close links follow the latest reports. |
| docs, docs/governance, docs/methodology, docs/monitoring, docs/templates | VERIFIED_NO_CHANGE | Checked the status guide and the scope of the methodology, monitors and dated notes. The 8 December report explicitly identifies frozen post-trade quantities and excludes execution-day P&L. |
| data | VERIFIED_NO_CHANGE | Loaded the configured post-trade ledger, replayed five confirmed events and reconciled 23 unique holdings and their quantities. The morning observations and all earlier dated inputs remain separate. |
| notebooks | VERIFIED_NO_CHANGE | Inspected input dependencies in all seven notebooks. Executed every code cell of 05 on the 21 December close and 06 on its dated scenarios. The five earlier experiments have historical inputs and were outside today's regeneration scope. |
| scripts, src, src/alpha | VERIFIED_NO_CHANGE | Ran both public collection commands, the compliance check, December event study and intraday attribution. Checked 23 closing marks against terminal Yahoo bars and the previous archive, using the ECB exchange rate for the one NOK holding. |
| tests | VERIFIED_NO_CHANGE | Full pytest suite on Python 3.12. All 147 tests passed. |
| reports | UPDATED | Indexed the dated market close, SVG, watchlist and synchronization checklist. |
| reports/market_watch | UPDATED | Regenerated JSON, Markdown, positions CSV and attribution chart. Reconciled direct NAV and price/FX effects for 18–21 December. The price-only ETF comparison uses the archived 18 December close, missing from the new provider download. |
| reports/watchlist | UPDATED | Both configured observations matched terminal quotes on 21 December. One is also a holding. Checked the JSON and the identical latest and dated Markdown. |
| reports/repository_sync | UPDATED | Dated technical checklist and matching latest copy. |
| reports/backtesting, reports/daily, reports/intraday, reports/research, reports/snapshots | VERIFIED_NO_CHANGE | Reviewed their input dates and scopes. The separate 21 December opening observation and previous closes are historical records. |
| .github, .github/workflows | BLOCKED | At 23:48 Rome the main-branch run list had no market collection for this session. The last visible scheduled market job completed with collection and publication skipped. No failed market job or authenticated dispatch was available here. The base push CI passed on Python 3.10 and 3.12. Local recovery ran the two workflow commands and the full suite. Scheduled production of this close remains unverified. |

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates, 21 December](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261221.pdf) · [Last scheduled market job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/50419625250) · [Base CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/50777260464) · [Common close](../market_watch/2026-12-21.md) · [Watchlist](../watchlist/2026-12-21.md).
