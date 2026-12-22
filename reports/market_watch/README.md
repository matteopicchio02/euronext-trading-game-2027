# Market-watch reports

- [Latest close and risk report](latest.md) shows the last complete common session and the data sources.
- [1 December 2026 close](2026-12-01.md) uses [verified Euronext quotes and ECB FX](../../data/verified_market_closes.csv).
- [Latest positions CSV](latest_positions.csv) contains market value, weights, contributions and local-price/FX attribution.
- [Latest summary JSON](latest_summary.json) records the source, risk window and cash basis. The provider-neutral fields `direct_nav_eur`, `direct_equity_eur` and `weight_nav_pct` should be preferred. The older `yahoo_*` field names remain as compatibility aliases.

Active ledger: [22 December confirmed quantities](../../data/positions_after_rebalance_2026-12-22.csv). The [first complete post-trade report](2026-12-22.md) includes a [fixed-quantity price and FX chart](attribution_2026-12-22.svg). The [8 December report](2026-12-08.md) remains historical. Cash is a public modelling assumption and no official account anchor is used. On trade dates, fixed-quantity attribution is not actual transaction-day performance.

The [20 November quantity ledger](../../data/positions_after_buys_2026-11-20.csv) and its cash baseline apply to dated November-basis reports. See the [monitor methodology](../../docs/monitoring/MARKET_WATCH_23.md).
