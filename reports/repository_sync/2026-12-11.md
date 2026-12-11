# Repository synchronization — 2026-12-11 close

Expected common cash session: **2026-12-11**, Europe/Rome. Euronext Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris were open. Input main SHA: `ae382ea3720ef264ad47163fc6345b6da51082ce`.

| Area | State | Verification and changes |
|---|---|---|
| `README.md`, `docs/` | VERIFIED_NO_CHANGE | Reviewed links, status and methodology for the active ledger. Reviewed the governance, methodology, monitoring and template subdirectories for dependencies on the close. |
| `data/` | UPDATED | Replayed the five published 8 December executions and matched all 23 active ticker quantities. Corrected two descriptions in the data index so that November inputs are listed as historical and the active rules link points to December. Ledger, configuration and snapshots are preserved. |
| `notebooks/` | VERIFIED_NO_CHANGE | Executed the latest-close notebook against the 11 December files and the rotation notebook against its 9 December inputs. The other five notebooks consume historical or separate research inputs. |
| `scripts/`, `src/alpha/` | VERIFIED_NO_CHANGE | Ran both market entry points and the compliance command. Matched the result to an independent retrieval of raw and adjusted daily quotes and the ECB reference series, using the checked-in calculation functions. |
| `tests/` | VERIFIED_NO_CHANGE | All 112 tests passed on Python 3.12 from the clean input SHA. |
| `reports/market_watch/`, `reports/watchlist/` | UPDATED | Published the 11 December completed close for 23/23 holdings and 2/2 watchlist entries. Matched the 10 December comparison quotes to the committed CSV. Recorded the price and FX attribution chart and the EUR benchmark. Clarified the market-watch index's active and archived valuation bases. |
| `reports/repository_sync/`, `reports/README.md` | UPDATED | Added the dated synchronization checklist and indexed the dated close, attribution and watchlist. |
| `reports/backtesting/`, `reports/daily/`, `reports/intraday/`, `reports/research/`, `reports/snapshots/` and other report root files | VERIFIED_NO_CHANGE | Reviewed dated and standalone research. Preserved the 7 December close and the separate 8 December trade-date fixed-quantity attribution, as well as the 9 December inputs to the static rotation audit. |
| `.github/workflows/` | BLOCKED | Input SHA CI passed on Python 3.10 and 3.12. Both portfolio runs and the candidate review ran before 18:00 Rome and stopped at the close check. Their publication steps were skipped. The older Daily Portfolio Monitor stayed gated. Retrying the standalone writers from their logged checkout would publish separately. The integrated recovery uses one verified commit. Unattended, atomic publication of the complete set by Actions is still pending. |
| Other tracked root files | VERIFIED_NO_CHANGE | Reviewed packaging and test settings, licence, and ignore rules. |

Executed `python -m scripts.holdings_market_watch`, `python -m scripts.watchlist_price_review`, `python -m scripts.check_compliance`, `python -m pytest -q`, and offline notebook cells. Verified quote dates and currencies, ECB rates, reconciliation, dated-file mirrors, SVG, report index links and the unchanged archives. The ECB fix was **10.7260 NOK per EUR**, versus **10.6480** on 10 December.

[Official calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [Input SHA CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48665623967) · [Market job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48768329604) · [Watchlist job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48765769215) · [Dated market close](../market_watch/2026-12-11.md) · [Dated watchlist](../watchlist/2026-12-11.md).
