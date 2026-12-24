# Repository synchronization · 23 December close, 24 December calendar audit

Audit date **2026-12-24**, Europe/Rome. The latest completed common market session remains **2026-12-23**, unchanged. Source main: `18efb096fff2f16a53614511e2dd43e1d81ba084` (tree `4d4a818ab1eb9b3b7834bc995ee6d1981108be7d`, matched by the clean local copy). This is a technical audit of the calendar and publication guard, not a new portfolio valuation. On 24 December Milan and Oslo are closed, while the other held venues trade shortened sessions. All seven are closed on 25 December; Dublin is closed on 28 December; Milan and Oslo are closed on 31 December. The next common sessions are 29 and 30 December.

The existing 2026–27 calendar already handled all end-of-2026 closures correctly, but omitted Dublin-only closures on 4 May 2026, 3 May 2027 and 27–28 December 2027. These dates are now included in the seven-venue calendar. The 2027 changes fall beyond the current competition window but prevent future incorrect publication attempts by the supported calendar. Historical market reports have not been recalculated.

| Directory | Status | Evidence for this audit and source commit |
|---|---|---|
| Root, README.md, pyproject.toml, LICENSE, .gitignore | VERIFIED_NO_CHANGE | Current report and technical links resolve; same public project tree and dependencies. |
| docs, docs/monitoring | UPDATED | Documented the complete seven-venue calendar review and Dublin-only closure corrections. |
| docs/governance, docs/methodology, docs/templates | VERIFIED_NO_CHANGE | No valuation, research-method or governance changes; historical documents remain unchanged. |
| data | VERIFIED_NO_CHANGE | Re-read active 22 December config, replayed ledger through the confirmed events and checked 24 unique current quantities, public model cash and NOK conversion. No data or account-state changes. |
| notebooks | VERIFIED_NO_CHANGE | Inspected seven notebook files and re-executed all code cells of 05 and 06 offline; same last-close inputs and historical dated examples. The earlier dated studies still have the documented original Colab input limitations. |
| scripts | UPDATED | Corrected the four omitted Dublin holiday dates in the explicit supported calendar. Verified the last completed session and duplicate guard for 24/25/28/29/30/31 December 2026. No valuation method change. |
| src, src/alpha | VERIFIED_NO_CHANGE | Same implementation and unchanged model inputs; full test suite rerun. |
| tests | UPDATED | 161 tests passed on source main; 173 passed after adding calendar cases for the omitted closures, neighbouring regular sessions and delayed catch-up. Python 3.12; one dependency deprecation warning. |
| reports | UPDATED | Linked the technical calendar audit; no market-data update or duplicate close report. |
| reports/market_watch | VERIFIED_NO_CHANGE | 23 December date and all dated/latest mirrors match, 24-of-24 external prices on the active ledger, previous common session 22 December, FX 10.625 NOK/EUR and signed fixed-quantity attribution reconciled to stored prices (CSV rounding tolerance). The 22 December trade-day attribution remains distinct from actual execution-day P&L. |
| reports/watchlist | VERIFIED_NO_CHANGE | Same 23 December close, dated/latest report mirrors match, both configured entries use the same source/date. |
| reports/repository_sync | UPDATED | Technical audit dated 24 December, with unchanged actual close date 23 December. The prior 23 December checklist remains unchanged. |
| reports/backtesting, reports/daily, reports/intraday, reports/research, reports/snapshots | VERIFIED_NO_CHANGE | Same dated inputs and scopes; no historical report, study or snapshot rewritten. |
| .github, .github/workflows | VERIFIED_NO_CHANGE | Source push CI Python 3.10/3.12 succeeded. Both delayed market jobs executed after midnight on 24 December Rome time and explicitly skipped both already-published 23 December reports; no collection, publication or duplicate commit. Prior account workflow remains gated. The calendar module correction applies automatically to the existing shared guard; the new commit's hosted CI must be checked after publication. |

[Official Euronext calendar (verified 24 December)](https://www.euronext.com/en/trading/trading-hours-holidays) · [Last valid market close](../market_watch/2026-12-23.md) · [Watchlist](../watchlist/2026-12-23.md) · [Prior close synchronization](2026-12-23.md) · [Delayed workflow 01:15 Rome](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/51471283117) · [Delayed workflow 02:33 Rome](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/51483426159) · [Source CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/51458237336).
