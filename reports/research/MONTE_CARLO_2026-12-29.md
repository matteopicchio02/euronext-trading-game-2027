# 29 December 2026 — intraday research checkpoint and scenario Monte Carlo

**Historical morning research decision: HOLD / no simulated order.** Subsequently superseded by the [16:00–16:15 confirmed executions](REBALANCE_2026-12-29.md). Cutoff: 29 December 2026 morning (Rome); observed quote times below. Frozen 24-line ledger dated 22 December, no additional execution event is recorded. Do not mark new transactions. This is external public-market research, not an account statement or platform ranking. Last fully common close: 23 December. The 28 December values for 23 instruments and 24 December Kingspan reference are separately dated.

## Market evidence

- [ANSA, 09:27 CET](https://www.ansa.it/sito/notizie/topnews/2026/12/29/borsa-milano-consolida-il-rialzo-04-con-technoprobe-e-fincantieri_8355b87b-0212-4b21-ad66-fe8217492361.html): FTSE MIB +0.42%; Prysmian +1.13%, Eni +0.63%, Ferrari -0.44% at the report snapshot. These are not simultaneous with other observations.
- [Reuters Europe](https://www.reuters.com/markets/europe/european-shares-climb-cuba-does-not-retaliate-us-strikes-2026-12-29/): STOXX 600 +0.1%, 662.28 at 09:39 GMT (10:39 CET). [Reuters global markets](https://www.reuters.com/world/china/global-markets-global-markets-2026-12-29/): 10-year US Treasury yield 5.0989%; Brent futures $91.18 (+1.1%); timestamps of these separate figures unspecified. [WSJ](https://www.wsj.com/finance/jgbs-decline-amid-mild-risk-on-sentiment-3a9e0f32) reported Bund 3.316%. These are reported observations, not live feeds.
- [Reuters 28 December close](https://www.brecorder.com/news/amp/40455744): STOXX 600 661.52 (+0.4%); energy and defensives firm, low holiday volumes and chip export restrictions remain risks.

| Instrument | Dated observation | Decision rationale |
|---|---|---|
| PRY.MI | [EUR 106.60, 09:38:23 CET](https://www.borsaitaliana.it/borsa/azioni/listino-ufficiale.html?isin=IT0004176001&lang=it) | HOLD; above EUR 100 review level; no automatic stop or add. |
| AD.AS | [EUR 36.36, 10:05 CET](https://www.debelegger.nl/koers/AD.AS) | HOLD; below 28 close 36.49 but no verified incremental benefit; watchlist. |
| INGA.AS | [EUR 27.62, 09:00 CET](https://www.debelegger.nl/koers/INGA.AS) | Non-held candidate; no entry, above EUR 27 review level. |
| ENI.MI | +0.63% per ANSA 09:27; Borsa Italiana market table EUR 24.765 without precise timestamp (delayed) | HOLD; existing energy exposure. |
| AIR.PA, CAP.PA, SAN.PA, TTE.PA, EQNR.OL, KRX.IR | Prior marks in companion CSV; no verified contemporary home-venue quote used | HOLD; no limit order based on stale marks. |

The [24-position review CSV](../intraday/2026-12-29_positions.csv) records latest dated closes from Yahoo Finance terminal quote data obtained in the morning research extraction, checked against exchange pages where available; EUR conversion for EQNR uses ECB NOK per EUR 10.6288 on 28 December, not live FX. The earlier 24 December Kingspan close is reported separately. Intraday updates are populated only when timestamped. These data are asynchronous; do not aggregate into current NAV or use to assert current UCITS compliance. Euronext [calendar](https://www.euronext.com/en/trading/trading-hours-holidays) excludes Milan/Oslo on 24 December, all venues on 25 December, Dublin on 28 December. The common close on 29 December must be published separately by the completed-session monitor.

## Risk and scenario design

Calibration vintage: 23 December 2026. Historical common adjusted EUR return research: 252 daily (7.845% annualized portfolio vol) and 180 weekly (9.203% vol; diversification ratio 2.142); public 23 December model NAV 51,600.39, cash assumption 8,465.38. The 180-week scenario risk estimates below are archived rounded statistics from this research, not a released APT model; no underlying covariance matrix supplied here. The public direct issuer 5/10/40 filter passed on 23 December; no new certificate today. See [market report](../market_watch/2026-12-23.md) for prior close.

Monte Carlo: 100,000 Gaussian paths, common Brownian increments at 1, 5, 20, 60 trading sessions, seed 20261229, 252 sessions/year. Fixed scenario portfolio volatility, constant exposure, zero interest on cash, hypothetical equity annual drift -10%, 0%, +5%, +10%. Lognormal portfolio model with drift equal to equity allocation times assumed equity drift. Not multivariate, not an alpha forecast, not an exact transaction-level portfolio simulation. Costs 35 bps of notional are illustrative; fees not verified. Scenario values below use identical dated public baseline, not actual execution. Pro-rata cash deployment is a sensitivity, not an order. No current market prices are used in risk calibration. No ranking probability.

| Scenario | Annual vol | DR | Cash model | 60d median (+5% equity drift) | 60d VaR95 | 60d ES95 |
|---|---:|---:|---:|---:|---:|---:|
| HOLD | 9.203% | 2.142 | 8465.38 | 52072 | 3231 | 4123 |
| G: -4 SAN, +10 LI | 9.170% | 2.144 | 8466.62 | 52069 | 3221 | 4110 |
| ING: +16 INGA | 9.312% | 2.139 | 8027.29 | 52074 | 3271 | 4173 |
| Basket: +12 AD, +2 AIR, +3 CAP | 9.500% | 2.138 | 7218.72 | 52079 | 3340 | 4258 |
| DEF: -4 SAN, -10 DSY | 9.039% | 2.144 | 9100.39 | 52063 | 3175 | 4053 |
| Pro-rata deployment to 2800 cash | 10.411% | 2.142 (assumed unchanged) | 2800.00 | 52106 | 3666 | 4664 |

VaR and ES measured as losses from pre-cost starting model NAV. Simulated tail estimates omit fat tails, jumps, liquidity and correlation shifts. Common-factor coupling is for sensitivity comparison only, not a prediction of spreads between allocations. A 5% equity shock gives about 4.18% loss before fees at baseline exposure, versus about 4.73% for the most invested sensitivity. Tiny difference in median gain cannot establish a trade signal. An independent temporal check in prior research used 32 non-overlapping four-week blocks; G median differential +0.007 percentage points, basket -0.007, ING +0.018; no robust causal alpha. The primary decision remains HOLD until updated complete panel, valid prices, costs and demonstrable incremental net benefit.

## Reproduction

```bash
python -m scripts.monte_carlo_portfolio
python -m pytest -q tests/test_monte_carlo_portfolio.py
```

Local checks: three test functions executed directly and passed (pytest unavailable in the execution environment); normal quantile agreement, seed reproducibility and cost/target invariants. Full existing repository test suite not run in this temporary workspace. The script can receive a different NAV/cash/target locally; never commit personal account inputs. 
