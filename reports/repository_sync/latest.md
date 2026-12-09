# Repository synchronization — 2026-12-09 close

Expected common cash session: **2026-12-09**, Europe/Rome. Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris were open. Input main SHA: `430350837e190b505102306a2ba7c8d227a2178b`. This dated record accompanies the closing publication.

| Area | State | Verification and changes |
|---|---|---|
| `README.md`, `docs/` | VERIFIED_NO_CHANGE | Checked index links, methodology and active-ledger provenance. Historical governance, templates and documentation retain their dated scope. |
| `data/` | VERIFIED_NO_CHANGE | Replayed the existing five public executions. All 23 unique quantities match the active ledger and are unchanged from 8 December. Checked dated public cash model, positive raw and adjusted prices, and matching ECB EUR/NOK observations. |
| `notebooks/` | VERIFIED_NO_CHANGE | Executed every code cell of the latest-close notebook offline against the 9 December outputs. The notebook reads the published files dynamically. Five other notebooks use historical inputs and methods. |
| `scripts/` | VERIFIED_NO_CHANGE | Ran both production monitor entry points and the compliance command. |
| `src/alpha/` | VERIFIED_NO_CHANGE | Full suite exercised the unchanged valuation, concentration and risk functions. |
| `tests/` | VERIFIED_NO_CHANGE | Full suite executed locally (106 passed). Tested the staged content and left the suite unchanged. |
| `reports/market_watch/`, `reports/watchlist/` | UPDATED | 23/23 closes, two candidate reviews, date-aligned daily closes and ECB exchange rates, identical dated Markdown and position CSV mirrors, JSON metadata and attribution chart. |
| `reports/repository_sync/`, `reports/README.md` | UPDATED | Dated synchronization, latest pointer and index links. |
| `reports/backtesting/`, `daily/`, `intraday/`, `research/`, `snapshots/` | VERIFIED_NO_CHANGE | Checked scope and indexes. Existing dated material, including the 7 December close and the 8 December trade-day attribution, was preserved. |
| `.github/workflows/` | BLOCKED | Input SHA passed Python CI on 3.10 and 3.12. The two market runs available for 9 December started in the morning and hit the pre-close guard. A retry of the existing writers would publish to main in separate commits. The full publication was therefore recovered in one fast-forward commit from the clean input SHA. Integrated publication in Actions remains pending. |
| Other tracked root files | VERIFIED_NO_CHANGE | Package configuration, licence and ignore rules reviewed. |

Validation executed: both monitor scripts, `python -m scripts.check_compliance`, `python -m pytest -q`, offline notebook cell execution, schema and exact mirror checks, closing snapshots and FX cross-check, SVG parsing, local index link checks and archive preservation. The ECB fix was **10.7030 NOK per EUR**, versus **10.6955** on 8 December. Only the public model cash and public prices are used.

[Official calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [Input SHA CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48181685321) · [Market job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48239592680) · [Candidate job](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/runs/48233772284) · [Dated market close](../market_watch/2026-12-09.md) · [Dated candidate review](../watchlist/2026-12-09.md).
