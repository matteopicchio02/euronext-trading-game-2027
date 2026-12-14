# Project Alpha — market price study (2026-12-14)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-12-08;
> cash held at the public 2026-12-08 baseline.

## Prices, FX and comparable benchmark

![Price and FX attribution for 14 December](attribution_2026-12-14.svg)

The 23 holdings and 2 candidate observations use the 14 December completed common session. One holding is marked in NOK and converted with the dated ECB reference rate. All 23 quantities are frozen at the ledger values across the two closes. The [first post-rebalance report](2026-12-08.md) records the separate trade-day counterfactual.

The adjusted iShares STOXX Europe 600 ETF in EUR (EXSA.DE, Yahoo Finance) returned -0.344% from 11 to 14 December. Scaled to the model's starting equity share with zero cash return, the benchmark returned -0.287%.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html).

## Indicative portfolio measures

- Public close reference: EUR 51,541.84; no official account anchor.
- Model cash basis: Historical public cash baseline plus confirmed 8 December net trade flows; excludes subsequent private account adjustments and dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR -822.88.
- Move from 2026-12-11 (Yahoo Finance daily Close): EUR +19.88 (+0.039%).
- Local prices: EUR +26.69. Exchange-rate effect: EUR -6.82.
- Frozen assumed cash: EUR 8,345.63.
- Direct external equity value: EUR 42,373.34.
- External marks plus assumed cash: EUR 50,718.97.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.83%.
- Parametric 1-day 95% VaR: EUR 411.30.
- Drawdown at fixed current weights: -4.43%.
- Risk window: 252 common returns from prices dated 2025-12-10 through 2026-12-14.
- HHI on equity weights: 0.04524. HHI on NAV weights with a separate cash bucket: 0.05865.
- Diversification ratio: 2.810.
- Equity / assumed cash: 83.55% / 16.45%.
- Paris listed share of model NAV: 40.60% (internal monitor only).
- EUR/NOK: 10.7695 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| KPN.AS | +45.28 |
| ENX.PA | +39.60 |
| PRY.MI | +37.80 |
| DSY.PA | +18.00 |
| G.MI | +17.16 |

| Largest negative | Indicative EUR |
|---|---:|
| RACE.MI | -54.75 |
| EDP.LS | -41.16 |
| UCB.BR | -31.80 |
| SRG.MI | -19.49 |
| AIR.PA | -14.70 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.84% | 0.00% | Within limits |
| Securities only | 5.80% | 36.87% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 13.73% | 8.20% | -22.86 |
| Financials | 12.98% | 15.63% | +58.64 |
| Consumer Discretionary | 11.23% | 14.87% | -39.37 |
| Consumer Staples | 9.46% | 13.06% | +0.06 |
| Health Care | 8.34% | 15.44% | -34.05 |
| Industrials | 6.45% | 5.37% | +23.10 |
| Technology | 6.41% | 11.21% | +27.00 |
| Basic Materials | 4.37% | 5.74% | -0.24 |
| Telecommunications | 4.22% | 4.02% | +45.28 |
| Utilities | 4.11% | 4.39% | -41.16 |
| Real Estate | 2.24% | 2.08% | +3.48 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,217.84 | -0.24 | 4.37% |
| AIR.PA | 7 | EUR | 1,403.50 | -14.70 | 2.77% |
| CS.PA | 47 | EUR | 2,179.86 | +1.88 | 4.30% |
| CAP.PA | 15 | EUR | 1,883.25 | +9.00 | 3.71% |
| DSY.PA | 60 | EUR | 1,369.20 | +18.00 | 2.70% |
| EDP.LS | 420 | EUR | 2,086.56 | -41.16 | 4.11% |
| ENI.MI | 55 | EUR | 1,282.88 | -8.25 | 2.53% |
| EQNR.OL | 49 | NOK | 1,681.18 | +8.26 | 3.31% |
| ENX.PA | 12 | EUR | 2,120.40 | +39.60 | 4.18% |
| RACE.MI | 5 | EUR | 1,846.50 | -54.75 | 3.64% |
| G.MI | 52 | EUR | 2,282.80 | +17.16 | 4.50% |
| HEIA.AS | 26 | EUR | 2,226.12 | -11.44 | 4.39% |
| LI.PA | 29 | EUR | 1,133.90 | +3.48 | 2.24% |
| KPN.AS | 462 | EUR | 2,139.06 | +45.28 | 4.22% |
| OR.PA | 4 | EUR | 1,854.80 | +9.80 | 3.66% |
| ML.PA | 62 | EUR | 1,995.16 | +5.58 | 3.93% |
| PRY.MI | 18 | EUR | 1,867.50 | +37.80 | 3.68% |
| SAN.PA | 25 | EUR | 2,456.00 | -2.25 | 4.84% |
| SRG.MI | 336 | EUR | 2,025.41 | -19.49 | 3.99% |
| TTE.PA | 26 | EUR | 1,976.00 | -3.38 | 3.90% |
| UCB.BR | 6 | EUR | 1,772.40 | -31.80 | 3.49% |
| AD.AS | 37 | EUR | 1,341.62 | +3.70 | 2.65% |
| UNA.AS | 20 | EUR | 1,231.40 | +7.80 | 2.43% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
