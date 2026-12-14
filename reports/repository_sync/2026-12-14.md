# Repository synchronization · 14 December 2026

Expected common cash close **2026-12-14, Europe/Rome**. Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris were open. Input main SHA `171d7197073601841bab70ed2b600709b3174314`. All entries below refer to this session and base SHA.

| Area | State | Evidence |
|---|---|---|
| Root, README and docs | VERIFIED_NO_CHANGE | Verified links, publication status, current methodology and the scope of the dated 11 December case study. Reviewed governance, methodology, monitoring and template directories. |
| data | VERIFIED_NO_CHANGE | Replayed the five registered 8 December trades. All 23 ticker quantities and the configured public cash basis reconcile. The ECB fix of 10.7695 NOK/EUR agrees with the dated reference series. |
| notebooks | VERIFIED_NO_CHANGE | Executed notebook 05 with the new close and notebook 06 with its dated 9 December inputs. Reviewed earlier notebooks for dependencies on the latest close. |
| scripts and src/alpha | VERIFIED_NO_CHANGE | Both market entry points ran from the clean base. Validated their results against the direct daily Yahoo chart series and ECB fix. Ran the compliance and dated case-study commands. |
| tests | VERIFIED_NO_CHANGE | Passed all 140 tests on the base and again with the recovered reports on Python 3.12. |
| reports/market_watch and reports/watchlist | UPDATED | Published 23/23 market marks and 2/2 candidate marks with session and source. Matched 11 December comparison prices to the committed CSV. Reconciled the dated and latest files, chart, price/FX attribution and benchmark. |
| reports/repository_sync and reports index | UPDATED | Recorded the recovery of the 14 December close and linked the new report, chart and candidate review. |
| reports/backtesting, daily, intraday, research, snapshots and other archived files | VERIFIED_NO_CHANGE | Reviewed dependencies and preserved archived analyses. Confirmed that 7 December precedes the active ledger and that the 8 December fixed-quantity attribution is distinct from execution-day P&L. |
| .github/workflows | BLOCKED | Base CI passed on Python 3.10 and 3.12. No 14 December Market Watch run appeared on the active revision. Earlier failed runs were for a different revision and session. Checked workflow YAML, shell steps and local reconciliation. Automatic open-session execution remains unverified. |
| Other tracked root files | VERIFIED_NO_CHANGE | Reviewed package configuration, license and ignore rules. |

Executed `python -m scripts.holdings_market_watch`, `python -m scripts.watchlist_price_review`, `python -m scripts.check_compliance`, `python -m scripts.december_event_study`, `python -m pytest -q` and the two notebook replays. Verified ledger, converted values, date coverage, report mirrors, archive scope, links, workflow syntax and SVG.

[Calendar](https://live.euronext.com/en/resources/trading-hours-holidays) · [Base CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48990559414) · [Market workflow](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/workflows/market_watch_23.yml) · [Dated close](../market_watch/2026-12-14.md) · [Dated candidate review](../watchlist/2026-12-14.md).
