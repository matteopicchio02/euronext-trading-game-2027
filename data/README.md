# Data and provenance

| Dataset | Role |
|---|---|
| [Market-watch configuration](market_watch_config.json) | Selects the quantity ledger, position date, sector overrides and historical public cash assumption. |
| [Post-trade quantities](positions_after_buys_2026-11-20.csv) and [trade events](trade_events_2026-11-20.csv) | Archived 20 November reconciliation. Individual Ahold and Unilever fill prices are unavailable. |
| [Verified closing prices and FX](verified_market_closes.csv) | Public exchange and BCE reference observations. One row per session and ticker, with a source URL. |
| [Active price-review rules](price_review_levels_2026-12-08.json) and [November archive](price_review_levels_2026-11-20.json) | Public thresholds and position status for the candidate review. |
| [NextWise account records](nextwise_nav_snapshots.csv) and [early snapshot export](nextwise_official_snapshots.csv) | Dated manual observations. The latter covers an earlier subset. |
| [Expanded watchlist](watchlist_actual_extended.csv) and [initial watchlist](watchlist.csv) | Research universes. Listing metadata and eligibility in the game require separate validation. |
| [Pre-trade archive](portfolio_actual_2026-11-20.csv), [earlier 21-name snapshot](portfolio_actual_2026-11-18.csv) and [26-name draft](portfolio_v1.csv) | Fixed inputs for historical studies. The pre-trade and post-trade datasets describe different times. |

[Data dictionary](../docs/methodology/DATA_DICTIONARY.md) · [Current reports](../reports/README.md)


## Historical 8 December ledger

[8 December quantities](positions_after_rebalance_2026-12-08.csv), [confirmed executions](trade_events_2026-12-08.csv), [price review](price_review_levels_2026-12-08.json) and [archived 8 December configuration](market_watch_config_2026-12-08.json) superseded the November monitoring inputs. Historical files and the [November configuration](market_watch_config_2026-11-20.json) are preserved for replay. The model cash is a public assumption excluding later private credits.

- `rotation_scenarios_2026-12-09.json`: hypothetical allocations based on dated public marks, not a change to the active ledger.

## Historical ledger from 22 December

[24-name holdings](positions_after_rebalance_2026-12-22.csv), [four confirmed executions](trade_events_2026-12-22.csv), [previous configuration](market_watch_config_2026-12-08.json), and [active configuration](market_watch_config.json). Model cash EUR 8465.38; not the participant balance. Kingspan KRX.IR is a EUR listing in Dublin. The [first complete public close](../reports/market_watch/2026-12-22.md) resets the anchor. The expanded screening universe is merged with the active holdings at runtime.

## Active ledger from 29 December

[Holdings](positions_after_rebalance_2026-12-29.csv), [confirmed executions](trade_events_2026-12-29.csv), [archived 22 December configuration](market_watch_config_2026-12-22.json) and [active configuration](market_watch_config.json). Public model cash EUR 8488.78 before unknown fees; the [first complete post-trade close](../reports/market_watch/2026-12-29.md) now uses the new ledger and resets the public reference.
