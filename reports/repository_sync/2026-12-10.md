# Repository synchronization — 2026-12-10 close

Expected common cash session: **2026-12-10**, Europe/Rome. Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris were open. Input main SHA: `9cd33ca11a90b305e39681572f322cf7ce4f0a6d`.

| Area | State | Verification and changes |
|---|---|---|
| `README.md`, `docs/` | VERIFIED_NO_CHANGE | Checked index links, methodology and active-ledger provenance. Dated documentation, governance and templates retain their scope. |
| `data/` | VERIFIED_NO_CHANGE | Replayed the existing public executions. All 23 uniquely identified quantities match the active ledger. Public model cash and historical records remain unchanged. The dated rotation inputs continue to use 9 December closes. |
| `notebooks/` | VERIFIED_NO_CHANGE | Executed the latest-close notebook offline against the 10 December outputs and the dated rotation notebook against the archived 9 December inputs. Reviewed the other notebooks for dependencies on the latest close. |
| `scripts/`, `src/alpha/` | VERIFIED_NO_CHANGE | Executed both market entry points and the compliance command. The source and dated scenario logic were exercised by tests and notebooks. |
| `tests/` | VERIFIED_NO_CHANGE | Executed the full suite including the new tests for the dated rotation (112 passed). No test assumptions were changed. |
| `reports/market_watch/`, `reports/watchlist/` | UPDATED | Verified raw and adjusted closes and matching ECB exchange rates, 23 holdings and two watchlist rows, dated and latest files, benchmark and attribution chart. |
| `reports/repository_sync/`, `reports/README.md` | UPDATED | Dated synchronization checklist, latest pointer and index. |
| `reports/backtesting/`, `daily/`, `intraday/`, `research/`, `snapshots/` | VERIFIED_NO_CHANGE | Checked scope and indexes. Preserved dated material, including the 7 December close, 8 December trade-day attribution and the rotation study based on 9 December closes. |
| `.github/workflows/` | BLOCKED | Input SHA passed CI on Python 3.10 and 3.12. The market and watchlist jobs for this session checked out the preceding SHA and failed the pre-close guard. Rerunning those writers would publish independently from the outdated starting point, so the complete recovery uses one fast-forward commit from the current input SHA. Integrated publication in Actions remains pending. |
| Other tracked root files | VERIFIED_NO_CHANGE | Reviewed package configuration, licence and ignore rules. |

Validation executed: `python -m scripts.holdings_market_watch`, `python -m scripts.watchlist_price_review`, `python -m scripts.check_compliance`, `python -m pytest -q`, offline notebook cell execution, schema and exact mirror checks, closing snapshots and FX cross-check, SVG parsing, index links and archive preservation. The ECB fix was **10.6480 NOK per EUR**, versus **10.7030** on 9 December.

[Official calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [Input SHA CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48599193577) · [Market job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48517990259) · [Watchlist job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48510739529) · [Dated market close](../market_watch/2026-12-10.md) · [Dated watchlist](../watchlist/2026-12-10.md).
