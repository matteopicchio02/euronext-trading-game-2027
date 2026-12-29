# Repository synchronization · 29 December executed rotation

The active ledger reflects two confirmed virtual fills on 29 December 2026. This is an execution update, not a close publication. The last completed common market report remains 23 December and is explicitly historical relative to the active ledger.

- Active quantities, gross flows and cash convention: [confirmed events](../../data/trade_events_2026-12-29.csv), [holdings](../../data/positions_after_rebalance_2026-12-29.csv), [configuration](../../data/market_watch_config.json).
- Historical configuration retained for 22 December; latest publication's historical-relationship flag updated without changing its market data.
- [Same-price execution review](../research/REBALANCE_2026-12-29.md) and [notebook 05](../../notebooks/05_latest_public_close.ipynb) updated.
- Local tests: 178 passed. Both notebooks 05 and 06 executed offline. Prior morning research remains separately dated.
- Scheduled common-close monitor stays enabled; publication of the 29 December close requires complete external prices, FX and reconciliation. No orders are placed by the monitor.
- No new platform balances, official score or APT inputs are published.
