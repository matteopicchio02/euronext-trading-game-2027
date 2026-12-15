# Repository synchronization · 15 December 2026 close

Expected common cash session **2026-12-15, Europe/Rome**. Input main `a5bad5de09608491b58f57d6abbab9f2055fdc91`. Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris were open. The six markets carrying active holdings were covered in full. Dublin is part of the wider research calendar.

| Scope | Status | Evidence for this session and base SHA |
|---|---|---|
| Root and README | VERIFIED_NO_CHANGE | Current-publication links, project methodology, package configuration, license and ignore rules reviewed. The README resolves the dated results through the latest report. |
| docs, governance, methodology, monitoring and templates | VERIFIED_NO_CHANGE | The active method and report paths still apply. The 8 December fixed-quantity attribution remains separate from execution-day P&L. |
| data | VERIFIED_NO_CHANGE | The configured post-rebalance ledger and trade replay agree for 23 unique issuers. The historical ledger and model cash basis remain intact. Today's EUR/NOK reference rate is 10.8450 NOK per EUR. |
| notebooks | VERIFIED_NO_CHANGE | Replayed all code cells in 05 against the 15 December publication and in 06 against its dated scenario inputs. The earlier notebooks have no current-close dependency. |
| scripts and src/alpha | VERIFIED_NO_CHANGE | Both workflow commands ran in a clean snapshot. Reconciled their outputs with a separate Yahoo chart retrieval, terminal quotes, the 14 December archive and the dated ECB FX. |
| tests | VERIFIED_NO_CHANGE | The full suite passed 147 tests with Python 3.12. Ran the compliance check, December case study and intraday replay. |
| reports and report index | UPDATED | Indexed the dated close, attribution chart and candidate review. |
| reports/market_watch and reports/watchlist | UPDATED | Published 23 of 23 closes, 2 of 2 candidate observations, ECB FX, and the EUR benchmark proxy. Verified close-date alignment, latest mirrors, attribution and ledger consistency. The valuation is an external estimate. |
| reports/repository_sync | UPDATED | Archived this check and refreshed the latest entry. |
| reports/backtesting, daily, intraday, research and snapshots | VERIFIED_NO_CHANGE | Examined archived report dependencies and preserved their dated inputs, including the 7 December quantities and today's morning observation. |
| .github and workflows | BLOCKED | Both scheduled market jobs completed before 18:00 Rome. The session gate skipped collection and publication. Base CI passed on Python 3.10 and 3.12. Reviewed the gate, common calendar, retries and fast-forward publishing steps. A successful scheduled publication after the cutoff remains unverified. |

Ran `python -m scripts.holdings_market_watch`, `python -m scripts.watchlist_price_review`, `python -m scripts.check_compliance`, `python -m scripts.december_event_study`, `python -m scripts.intraday_attribution`, `python -m pytest -q` and notebook replays.

[Official calendar](https://live.euronext.com/en/resources/trading-hours-holidays) · [Dated ECB reference rate](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261215.pdf) · [First market run](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/49569596669) · [Second market run](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/49576525181) · [Base CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/49512733406) · [Close](../market_watch/2026-12-15.md) · [Candidate review](../watchlist/2026-12-15.md) · [Morning check](2026-12-15_1030.md).
