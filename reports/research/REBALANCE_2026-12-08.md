# Confirmed December 8 portfolio rotation

Five virtual executions recorded on 8 December 2026. No orders are issued by the research system.

- Gross sales: EUR 1,038.31; gross purchases: EUR 1,029.54; net trade cash flow: EUR +8.77.
- 23 securities before and after. See the [execution ledger](../../data/trade_events_2026-12-08.csv) and [active quantities](../../data/positions_after_rebalance_2026-12-08.csv).
- The public model cash is the historical public baseline plus net trade proceeds; subsequent private account observations and dividend credits are excluded. It is not the virtual-account balance.

The [latest-close notebook](../../notebooks/05_latest_public_close.ipynb) contains a like-for-like allocation comparison at 7 December prices. The full covariance, diversification ratio, actual trade-date performance and scoring outcome remain unvalidated. The latest complete market report still covers 7 December and predates these executions. Do not mix historical quotes with the current account snapshot.

No private screenshots, account balances or ranking details are published.

## Fixed-price allocation results

Using the common 7 December close for both ledgers, with no attempt to infer actual execution-day P&L:

| Metric | Before | After |
|---|---:|---:|
| Equity HHI | 0.04656 | 0.04526 |
| Effective number of positions (1/HHI) | 21.48 | 22.10 |
| Sum of equity weights strictly above 5% | 37.93% | 31.96% |
| Maximum equity weight | 5.90% | 5.72% |
| Margin to 40% (equity-only sensitivity) | 2.07 pp | 8.04 pp |

A same-price stress with Euronext +2% alone gives 36.95% above-5% equity concentration. Euronext +2.5% and TotalEnergies +4% simultaneously, others unchanged, gives 41.94%. These are deterministic allocation sensitivities, not price forecasts or official UCITS/leaderboard results. They show why a threshold crossing still needs monitoring. Full post-trade volatility and DR are pending the common close and covariance re-estimation.
