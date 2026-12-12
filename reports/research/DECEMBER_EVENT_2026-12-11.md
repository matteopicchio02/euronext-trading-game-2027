# Did the rebalance explain the drawdown?

**8–11 December 2026 · Matched-price case study · External estimates in EUR**

Between the 8 and 11 December closes the model lost **€842.75 (1.635%)**. At the final close, keeping the pre-trade holdings would have left the portfolio **€7.26 lower**. The five trades explain very little of the decline. The question is whether common exposures mattered more.

[Reproduce the calculations](../../scripts/december_event_study.py) · [Results CSV](DECEMBER_EVENT_2026-12-11.csv) · [11 December attribution](../market_watch/2026-12-11.md)

## Two comparisons with different starting points

| December close | Rebalanced, € | Original quantities, € | Trade effect, € | Matched ETF, € |
|---|---:|---:|---:|---:|
| 8 | 51,541.84 | 51,545.50 | −3.66 | 51,541.84 |
| 9 | 51,553.14 | 51,569.10 | −15.96 | 51,708.24 |
| 10 | 50,997.97 | 51,001.29 | −3.32 | 51,182.43 |
| 11 | 50,699.09 | 50,691.83 | +7.26 | 50,916.20 |

**Trade counterfactual.** Start immediately before the [five executions](../../data/trade_events_2026-12-08.csv). For each close, value [post-trade](../../data/positions_after_rebalance_2026-12-08.csv) and [prior](../../data/positions_after_buys_2026-11-20.csv) quantities at identical EUR marks. Add the net trade cash flow of €8.77 only to the rebalanced path. The model uses €8,345.63 public cash after execution. For each date the trade effect is the sum of share changes times closing prices plus net proceeds.

At the first close the difference was already −€3.66. From that close to Friday it improved by €10.92. Comparing the final values includes both effects. The €7.26 gross advantage disappears at approximately 35.1 basis points of all-in costs on €2,067.85 traded. This is a break-even calculation. Fees, interest, dividends and account-specific adjustments are excluded.

**Benchmark.** At the 8 December close, allocate the model's equity value to the iShares STOXX Europe 600 ETF in EUR (EXSA.DE) and hold the same cash. Keep ETF units constant. Use the cent-rounded EUR marks from the [8th](../market_watch/2026-12-08.md), [9th](../market_watch/2026-12-09.md), [10th](../market_watch/2026-12-10.md) and [11th](../market_watch/2026-12-11.md). The matched proxy returned −1.214%, leaving the model about **42 basis points behind**. This comparison matches initial equity exposure only. Sector mix, currency exposures and beta can differ. The ETF is a proxy for the index and its adjusted series can differ from a price-only portfolio.

## Where the 11 December loss came from

![Largest daily contributions in EUR](../market_watch/attribution_2026-12-11.svg)

| Contribution | Local prices, € | Currency, € | Combined, € |
|---|---:|---:|---:|
| Equinor | −104.00 | −12.25 | −116.26 |
| TotalEnergies | −94.64 | 0.00 | −94.64 |
| Eni | −59.12 | 0.00 | −59.12 |
| Other 20 holdings | −28.86 | 0.00 | −28.86 |
| Portfolio | −286.62 | −12.25 | −298.88 |

Calculations use full precision before rounding. For Equinor, divide the local price change by the prior NOK per EUR rate, then revalue the final NOK position at the new rate. The ECB fix moved from 10.6480 to 10.7260. The weaker krone amplified the loss.

The three producers held **10.22% of starting NAV** and contributed **€270.02** of losses. That is **55.25% of gross losses** (€488.74) and **90.34% of the net decline** after positive contributions of €189.86. The second percentage is sensitive to offsets. Snam is included in the repository's broader Energy category and excluded from this producer group.

The prior close assigned the trio **4.86% of historical portfolio variance** using the covariance model. That statistic measures average co-movement. It cannot predict their share of an individual day's losses. The exposure grouping was selected after observing the move. These four closes support an accounting decomposition only. Identifying a causal effect of oil prices or political news would require a longer pre-event sample, an explicit oil factor, market and FX controls, and a pre-specified event window.

## Replication

Run from the repository root with the package installed.

```bash
python -m scripts.december_event_study
python -m pytest -q tests/test_december_event_study.py
```

The script uses archived position CSVs, the public execution ledger and the four quoted ETF prices. It checks quantities, converted market values and successive price changes. Inputs come from Yahoo Finance daily closes and the [ECB NOK series](https://data-api.ecb.europa.eu/service/data/EXR/D.NOK.EUR.SP00.A). The fixed-quantity attribution on 8 December is excluded from daily return comparisons.
