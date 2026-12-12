# Repository check · 12 December 2026

Saturday in Europe/Rome. The latest common cash session is **11 December 2026**. Input main SHA `6340e219d7e36fad80d210523dea99112eb2ae14`. All checks below refer to that session and the proposed changes on this base.

| Area | State | Evidence |
|---|---|---|
| Root and docs/monitoring | UPDATED | The README leads with the research question, dated evidence and replication steps. The operating guide documents Rome time, common market eligibility and skipped runs. |
| docs/governance, methodology and templates | VERIFIED_NO_CHANGE | Checked the public model conventions and links. Historical decisions and research templates remain dated. |
| data | VERIFIED_NO_CHANGE | Replayed the 8 December ledger. Matched quantities for 23 issuers, common prices, public cash and the EUR/NOK conversion. |
| notebooks | VERIFIED_NO_CHANGE | Executed 05 and 06 offline against the committed inputs. The earlier studies use other data. |
| scripts | UPDATED | Both commands check the market calendar before downloading. The new offline study replays four closes and compares the executed ledger with the prior allocation. |
| src/alpha | VERIFIED_NO_CHANGE | Used the existing trade replay and valuation checks. The study uses the established EUR price convention. |
| tests | UPDATED | 140 offline tests passed locally on Python 3.12. Cases cover pre-close calls, weekends, Oslo and Milan holidays, DST, repeated publication, provider failure, matched marks and the dated counterfactual. |
| reports/research and reports index | UPDATED | Linked the [8–11 December case study](../research/DECEMBER_EVENT_2026-12-11.md) and its replication CSV. |
| reports/market_watch | VERIFIED_NO_CHANGE | Reconciled the 11 December CSV, summary, SVG and dated mirrors. The 7 and 8 December archives retain their original quantities and scope. |
| reports/watchlist | UPDATED | Documented the publication path. Both review quotes and dated mirrors still refer to Friday. |
| reports/repository_sync | UPDATED | Technical review for Saturday with Friday's market date. |
| reports/backtesting, daily, intraday, snapshots and other archives | VERIFIED_NO_CHANGE | No dated input or historical observation depends on today's code changes. |
| .github/workflows | UPDATED | Market Watch now requests Rome scheduling, checks eligibility before downloading, runs the test suite and pushes both reports together. The separate candidate entry point is manual and read-only. YAML, shell syntax and weekend preflight checked locally. A live open-session run remains to be observed. |
| Other root files | VERIFIED_NO_CHANGE | Packaging, licensing and ignore rules reviewed. |

[Calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [Market run](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48967442103) · [Candidate run](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48964973540) · [Latest close](../market_watch/2026-12-11.md)
