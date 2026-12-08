# Repository synchronization — 2026-12-08 close

Common Euronext cash session: **2026-12-08**, Europe/Rome. The cash session was open across the monitored venues. Milan had no after-hours session. Verified input SHA: `979033450dc5fcda5653d61e401bf9b42c4583e6`. This dated record is part of the closing update.

| Area | State | Verification and changes |
|---|---|---|
| `README.md`, `docs/` | UPDATED | Active ledger, valuation methodology, first completed close and links reconciled. Dated governance studies, PDF and templates preserved. |
| `data/` | UPDATED | Publication state in active configuration refreshed. Replayed five previously published executions against the active ledger and matched all 23 quantities. Historical inputs, quantities and public model cash unchanged. |
| `notebooks/` | UPDATED | Executed all cells of notebook 05 offline against the published inputs and validated the results. The committed notebook clears cell outputs to comply with the repository invariant. Reviewed five dated notebooks for dependencies on the latest close. They retain their historical inputs and documented reproducibility limits. |
| `scripts/`, `src/` | UPDATED | Clarified the compliance entry point in the script index. Executed both production monitor commands. Source code unchanged and exercised by the full suite. |
| `tests/` | VERIFIED_NO_CHANGE | Full suite executed locally (106 passed). The CI failure on the initial publication exposed saved notebook outputs, which were cleared before re-running the suite. Existing tests cover trade replay, output schema, the post-trade attribution flag and the obsolete-ledger gate. |
| `reports/` | UPDATED | Market JSON, matched latest and dated Markdown/CSV, two-entry candidate report and dated Markdown, attribution SVG, and indexes. Verified 23/23 closing prices and BCE EUR/NOK on both common sessions. Archives through 7 December preserved. |
| `.github/workflows/` | BLOCKED | Python CI passed for the input SHA on Python 3.10 and 3.12. The previous market and candidate jobs ran in the morning from an old SHA and failed the close guard. No qualifying run on the active SHA was available for recovery. Separate scheduled writers do not provide full-repository atomic publication. This recovery packages the dependent outputs in one commit. |
| Other root files | VERIFIED_NO_CHANGE | Reviewed tracked root entries. Package configuration, licence and ignore rules required no change. |

Validation executed: `python -m scripts.holdings_market_watch`, `python -m scripts.watchlist_price_review`, `python -m pytest -q`, and offline execution of `notebooks/05_latest_public_close.ipynb` with IPython in-process. Cross-checked the official calendar and the ECB fix of 10.6955 NOK per EUR. The 8 December attribution applies post-trade quantities at both closes and excludes execution-day account P&L.

[Official calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [Input SHA CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48074592902) · [Previous market job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48008155652) · [Previous candidate job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48006240102) · [Market close](../market_watch/2026-12-08.md) · [Candidate review](../watchlist/2026-12-08.md).
