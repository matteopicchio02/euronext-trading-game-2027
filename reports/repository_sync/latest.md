# Repository synchronization · 31 December 2026 calendar checkpoint

Base main: `f6b43134972f158c1cc812c86af2bf7ef3e699f0`. Euronext [official calendar](https://www.euronext.com/en/trading/trading-hours-holidays): Milan and Oslo closed; five other held venues shortened. Latest complete common close stays 30 December. Preserve all dated archives, ledger, configuration and latest common-close outputs. No account data or ranking screenshots published.

| Scope | Status |
|---|---|
| Dated holdings | Verified 24 rows; quantities unchanged from 29 December public ledger. |
| 31 December prices | Added separate 24-row checkpoint CSV (16 dated observations, six closed-home-market rows, two unverified open-venue marks). Sources/times recorded; not a valid synchronized NAV panel. |
| Dividends | TTE EUR 0.90/share ex-date recorded; theoretical entitlement not booked into public cash. |
| Month-end research | Comparison of public first/last December common closes with trade reconciliations, risk and methodological limitations. |
| Monte Carlo | New reusable parameterized exposure sensitivity plus dated output and two tests; both tests passed when called directly; pytest unavailable locally. |
| Documentation | README, report and notebook index, governance decision log and research operating process updated. |
| Notebook | Added standalone offline December sensitivity notebook; original latest common close notebook retained. |
| CI/workflow | No calendar-gate or scheduled automation change; no new full common close. Full CI to be checked after commit. |
| Private account | No private scores, APT, balances, screenshots or new account data sent to the public repository. |

[31 December checkpoint](../intraday/2026-12-31.md) · [December research review](../research/DECEMBER_2026_MONTH_END.md) · [30 December full sync](2026-12-30.md).

## Evening integral verification — 31 December 2026, 23:44 Europe/Rome

Audited base main `b04c77b5f3009806f94310c60bf2d577d3a1815a` (tree `6315cd8ba038b4c49689418e40d2b0844930bb50`): reconstructed a clean copy of all 301 tracked blobs and matched every Git blob hash against the complete recursive tree. The following statuses refer to the evening review of that exact base, superseding the afternoon test/CI availability notes above. Latest completed common session remains **2026-12-30**; the next eligible common session is 4 January 2027, subject to the normal completeness gate. No new synchronized prices or NAV were produced for the partial 31 December session.

| Directory | Status | Evidence on audited base |
|---|---|---|
| Root | VERIFIED_NO_CHANGE | Current README links to the common close, separate partial checkpoint, month-end study and sync index; root package configuration, license and exclusions unchanged. Across all tracked Markdown, 559 relative file links resolved. |
| docs, docs/governance, docs/methodology, docs/monitoring, docs/templates | VERIFIED_NO_CHANGE | Reviewed methodology, governance, calendar, monitoring and template scope; published conventions remain applicable to the 30 December common close and 31 December partial checkpoint. |
| data | VERIFIED_NO_CHANGE | Active 29 December config/ledger and executed-trade replay match 24 unique quantities, 23 EUR securities and one NOK security; public gross flow and cash basis reconcile. No new ledger or cash event booked. |
| notebooks | VERIFIED_NO_CHANGE | Replayed all code cells of notebooks 05, 06 and 07 offline without error: current close, archived scenarios and month-end sensitivity reproduce. No code/output regeneration necessary. |
| notebooks (early historical experiments) | BLOCKED | Original external Colab inputs are absent, as already documented in the notebook index; no claim of rerun or invented data. Not a blocker for the current close. |
| scripts | VERIFIED_NO_CHANGE | The existing common-session gate returned “completed session already published” for both market-watch and watchlist indexes. No collector rerun required. `scripts.check_compliance` and `scripts.december_event_study` executed successfully; source marks and attribution rechecked independently against archived raw vendor responses. |
| src, src/alpha | VERIFIED_NO_CHANGE | Ledger replay, reconciliation and full regression suite passed; no new method or source change required. |
| tests | VERIFIED_NO_CHANGE | Full `PYTHONPATH=src python -m pytest -q` with installed research dependencies on Python 3.12: 181 passed, one pre-existing dependency deprecation warning. The base push CI also passed on both Python 3.10 and 3.12. |
| reports, reports/market_watch, reports/watchlist | VERIFIED_NO_CHANGE | 30 December latest/dates Markdown and positions CSV byte-identical; JSON dates, 24/24 close and terminal timestamps, 29 December prior marks, ECB NOK conversion (10.6225 vs 10.6435), quantity/value/price/FX attribution and both watchlist cases reconciled. The 30 December chart and report indices are intact. The valuation remains an external estimate, not account P&L. |
| reports/intraday | VERIFIED_NO_CHANGE | Separate 31 December checkpoint has 24 rows matching public quantities: 16 dated partial observations, six closed-home-market rows, two unverified open-venue marks. No aggregate NAV or full-session assumption. |
| reports/backtesting, reports/daily, reports/research, reports/snapshots | VERIFIED_NO_CHANGE | Dated archives and independent month-end sensitivity study retained; no alteration to historical scope or inputs. |
| reports/repository_sync | UPDATED | Append actual evening results and integral per-directory statuses to the 31 December dated checklist and its identical latest mirror only; all prior history preserved. |
| .github, .github/workflows | VERIFIED_NO_CHANGE | Calendar, paired publication, skip/failure gates and non-forced push reviewed. Base push CI run 52987277541 succeeded in both jobs; no relevant failed or active job requires retry. No automation changes or duplicate market publication. The checklist-only commit's CI is verified separately after publication to avoid a self-referential commit cycle. |

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB 30 December reference FX](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261230.pdf) · [Base CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/52987277541) · [30 December common close](../market_watch/2026-12-30.md) · [30 December review](../watchlist/2026-12-30.md).

