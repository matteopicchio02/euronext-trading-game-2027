# Project Alpha — market price study (2026-12-15)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-12-08;
> cash held at the public 2026-12-08 baseline.

## Prices, FX and comparable benchmark

![Price and FX attribution for 15 December](attribution_2026-12-15.svg)

The 23 holdings and 2 candidate observations use the 15 December completed common session. One holding is marked in NOK and converted with the dated ECB reference rate. All 23 quantities are frozen at the ledger values across the two closes. The [first post-rebalance report](2026-12-08.md) records the separate trade-day counterfactual.

The adjusted iShares STOXX Europe 600 ETF in EUR (EXSA.DE, Yahoo Finance) returned -1.412% from 14 to 15 December. Scaled to the model's starting equity share with zero cash return, the benchmark returned -1.180%.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html).

## Indicative portfolio measures

- Public close reference: EUR 51,541.84; no official account anchor.
- Model cash basis: Historical public cash baseline plus confirmed 8 December net trade flows; excludes subsequent private account adjustments and dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR -1,099.69.
- Move from 2026-12-14 (Yahoo Finance daily Close): EUR -276.81 (-0.546%).
- Local prices: EUR -265.34. Exchange-rate effect: EUR -11.47.
- Frozen assumed cash: EUR 8,345.63.
- Direct external equity value: EUR 42,096.52.
- External marks plus assumed cash: EUR 50,442.15.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.86%.
- Parametric 1-day 95% VaR: EUR 410.75.
- Drawdown at fixed current weights: -4.48%.
- Risk window: 252 common returns from prices dated 2025-12-11 through 2026-12-15.
- HHI on equity weights: 0.04530. HHI on NAV weights with a separate cash bucket: 0.05892.
- Diversification ratio: 2.791.
- Equity / assumed cash: 83.46% / 16.54%.
- Paris listed share of model NAV: 40.62% (internal monitor only).
- EUR/NOK: 10.8450 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| KPN.AS | +22.64 |
| SAN.PA | +12.00 |
| DSY.PA | +12.00 |
| ML.PA | +6.82 |
| RACE.MI | +6.25 |

| Largest negative | Indicative EUR |
|---|---:|
| TTE.PA | -54.34 |
| EQNR.OL | -44.69 |
| PRY.MI | -36.90 |
| ENI.MI | -36.58 |
| CAP.PA | -26.25 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.89% | 0.00% | Within limits |
| Securities only | 5.86% | 37.06% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 13.51% | 8.04% | -152.40 |
| Financials | 12.97% | 15.63% | -41.19 |
| Consumer Discretionary | 11.30% | 14.98% | +2.87 |
| Consumer Staples | 9.44% | 13.07% | -37.60 |
| Health Care | 8.37% | 15.44% | -6.60 |
| Technology | 6.42% | 11.21% | -14.25 |
| Industrials | 6.41% | 5.39% | -39.70 |
| Basic Materials | 4.39% | 5.74% | -2.88 |
| Telecommunications | 4.29% | 4.03% | +22.64 |
| Utilities | 4.14% | 4.37% | +0.42 |
| Real Estate | 2.23% | 2.08% | -8.12 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,214.96 | -2.88 | 4.39% |
| AIR.PA | 7 | EUR | 1,400.70 | -2.80 | 2.78% |
| CS.PA | 47 | EUR | 2,162.47 | -17.39 | 4.29% |
| CAP.PA | 15 | EUR | 1,857.00 | -26.25 | 3.68% |
| DSY.PA | 60 | EUR | 1,381.20 | +12.00 | 2.74% |
| EDP.LS | 420 | EUR | 2,086.98 | +0.42 | 4.14% |
| ENI.MI | 55 | EUR | 1,246.30 | -36.58 | 2.47% |
| EQNR.OL | 49 | NOK | 1,636.50 | -44.69 | 3.24% |
| ENX.PA | 12 | EUR | 2,109.60 | -10.80 | 4.18% |
| RACE.MI | 5 | EUR | 1,852.75 | +6.25 | 3.67% |
| G.MI | 52 | EUR | 2,269.80 | -13.00 | 4.50% |
| HEIA.AS | 26 | EUR | 2,215.72 | -10.40 | 4.39% |
| LI.PA | 29 | EUR | 1,125.78 | -8.12 | 2.23% |
| KPN.AS | 462 | EUR | 2,161.70 | +22.64 | 4.29% |
| OR.PA | 4 | EUR | 1,844.60 | -10.20 | 3.66% |
| ML.PA | 62 | EUR | 2,001.98 | +6.82 | 3.97% |
| PRY.MI | 18 | EUR | 1,830.60 | -36.90 | 3.63% |
| SAN.PA | 25 | EUR | 2,468.00 | +12.00 | 4.89% |
| SRG.MI | 336 | EUR | 2,008.61 | -16.80 | 3.98% |
| TTE.PA | 26 | EUR | 1,921.66 | -54.34 | 3.81% |
| UCB.BR | 6 | EUR | 1,753.80 | -18.60 | 3.48% |
| AD.AS | 37 | EUR | 1,326.82 | -14.80 | 2.63% |
| UNA.AS | 20 | EUR | 1,219.00 | -12.40 | 2.42% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
