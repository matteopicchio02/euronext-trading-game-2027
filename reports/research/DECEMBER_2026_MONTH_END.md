# December 2026 — public-model month-end research review

Period: first published December common close (1 December) to last common close (30 December); 31 December is shortened and does not produce a synchronized seven-venue panel. This is a retrospective of the repository's public modelling conventions, not a statement of the competition account or official points. No personal ranking, platform balance, private risk report or screenshot is published.

## Results and limitations

| Model measure | 1 December | 30 December |
|---|---:|---:|
| External closes plus assumed cash | EUR 50,866.30 | EUR 51,926.02 |
| Equity exposure | 83.61% | 83.65% |
| Securities | 23 | 24 |
| Annualized volatility (252 common daily returns) | 7.75% | 7.81% |
| Equity-normalized HHI | 4.662% | 4.369% |
| Effective holdings, 1/HHI | 21.45 | 22.89 |
| Diversification ratio, daily model | 2.855 | 2.869 |
| Fixed-current-weight historical drawdown | -4.30% | -4.29% |
| Direct-issuer 5/10/40 proxy on NAV | Pass | Pass |
| Sectors, internal classification | 11 | 11 |

Sources: [1 December archive](../market_watch/2026-12-01.md), [30 December archive](../market_watch/2026-12-30.md), [current position marks](../market_watch/latest_positions.csv).

The difference in external-model end-point values is **EUR +1,059.72 (+2.083% relative to 1 December's model value)**. This is not a validated monthly time-weighted return: positions and public cash assumptions changed, the 1 December close is not the previous month-end close, and corporate actions, account flows and exact account values are not all available. The project keeps transaction and price attribution separate. No official risk-adjusted score, leaderboard rank, alpha or actual monthly performance is inferred from this difference. The daily covariance estimator is not the platform's ex-ante model.

## Execution and research audit

| Date | Confirmed virtual executions | Gross net cash flow | Evidence |
|---|---|---:|---|
| 8 Dec | Five fills; 23 holdings maintained | +EUR 8.77 | [Same-price concentration comparison](REBALANCE_2026-12-08.md) |
| 22 Dec | Four fills; 23 -> 24 holdings | +EUR 119.75 | [Same-price comparison](REBALANCE_2026-12-22.md) |
| 29 Dec | Buy 4 KRX.IR @92.15; sell 8 CS.PA @49.00 | +EUR 23.40 | [Same-price comparison](REBALANCE_2026-12-29.md) |
| 31 Dec | HOLD; no new fill reported | no new confirmed flow | [Shortened session](../intraday/2026-12-31.md) |

Recorded gross flows total +EUR 151.92, consistent with model cash convention 8,336.86 -> 8,488.78. No assumption is made about private actual cash or account fees/adjustments. The 29 December same-price concentration comparison improved HHI from 4.4271% to 4.3697%; it does not demonstrate future excess return. The [8–11 December event study](DECEMBER_EVENT_2026-12-11.md) showed oil/gas producers accounted for 55.25% of gross losses on 11 December despite their 10.22% starting NAV weight; market and sector concentration can matter more than ticker count alone.

## Updated Monte Carlo exposure sensitivity

[Dated simulation JSON](MONTH_END_SENSITIVITY_2026-12-30.json) and [replication code](../../scripts/month_end_sensitivity.py). Starting external-model NAV EUR 51,926.02, equity share 83.652%, annual volatility 7.811% based on 252 common daily returns. Fixed equity sleeve, proportional risk scaling with invested capital; 100,000 Gaussian paths, 252 sessions/year, seed 20261231, zero cash yield/transaction costs, and hypothetical equity drifts -10%, 0%, +5%, +10%. For a +5% assumed annual equity drift:

| Exposure | Vol | 20d median EUR | 20d VaR95 EUR | 60d median EUR | 60d VaR95 EUR | 60d ES95 EUR |
|---|---:|---:|---:|---:|---:|---:|
| 83.65% (baseline) | 7.81% | 52,090 | 1,691 | 52,413 | 2,717 | 3,500 |
| 90% | 8.40% | 52,101 | 1,819 | 52,447 | 2,921 | 3,759 |
| 95% | 8.87% | 52,110 | 1,918 | 52,473 | 3,080 | 3,961 |

Greater exposure increases the modeled upside and the downside; the difference in median 60-session value for 95% versus baseline is roughly EUR 61, versus roughly EUR 363 more VaR95. No marginal alpha is assumed. The experiment is not a probability of winning, a recommended allocation or a platform VaR. It excludes jumps, changing correlations, liquidity, costs and dividend account mechanics. The earlier 23 December scenario MC is a dated separate model and remains unchanged. Reproduce:

```bash
python -m scripts.month_end_sensitivity --nav 51926.02132982314 --equity-weight 0.8365216555668485 --annual-vol 0.078114766621196585
```

Local two test functions passed directly (reproducibility, normal quantile agreement, tail risk, invalid inputs); pytest unavailable in temporary execution workspace. CI is evaluated separately after publication.

## January research priorities

Treat the six published Euronext criteria separately: gross return, return adjusted for risk, HHI, sector breadth, diversification ratio and UCITS. Their point-conversion thresholds are not published in the reviewed rules. Improve weight dispersion and factor diversification without sacrificing expected net return; review relative marginal risk and sector concentration before deploying cash. Do not equate holding more securities or lower cash with a better score. Maintain 5/10/40 research checks on both denominators, distinct from full legal or official platform compliance. Each future trade should have a dated thesis, expected return range, risk contribution, no-trade comparator and stress/turnover estimate. Confirm actual fills manually and update only after reconciliation.

[Official selection criteria](https://live.euronext.com/en/education/euronext-trading-game) · [Research process](../../docs/methodology/OPERATING_PROCESS.md) · [31 December review](../intraday/2026-12-31.md).
