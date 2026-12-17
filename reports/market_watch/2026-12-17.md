# Project Alpha — market price study (2026-12-17)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-12-08;
> cash held at the public 2026-12-08 baseline.

## Prices, FX and comparable benchmark

![Price and FX attribution for 17 December](attribution_2026-12-17.svg)

The 23 holdings and 2 candidate observations use the 17 December completed common session. One holding is marked in NOK and converted with the dated ECB reference rate. All 23 quantities are frozen at the ledger values across the two closes. The [first post-rebalance report](2026-12-08.md) records the separate trade-day counterfactual.

The adjusted iShares STOXX Europe 600 ETF in EUR (EXSA.DE, Yahoo Finance) returned +1.123% from 16 to 17 December. Scaled to the model's starting equity share with zero cash return, the benchmark returned +0.935%.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html).

## Indicative portfolio measures

- Public close reference: EUR 51,541.84; no official account anchor.
- Model cash basis: Historical public cash baseline plus confirmed 8 December net trade flows; excludes subsequent private account adjustments and dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR -1,401.60.
- Move from 2026-12-16 (Yahoo Finance daily Close): EUR +121.43 (+0.243%).
- Local prices: EUR +109.60. Exchange-rate effect: EUR +11.83.
- Frozen assumed cash: EUR 8,345.63.
- Direct external equity value: EUR 41,794.61.
- External marks plus assumed cash: EUR 50,140.24.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.87%.
- Parametric 1-day 95% VaR: EUR 408.87.
- Drawdown at fixed current weights: -4.38%.
- Risk window: 252 common returns from prices dated 2025-12-15 through 2026-12-17.
- HHI on equity weights: 0.04524. HHI on NAV weights with a separate cash bucket: 0.05914.
- Diversification ratio: 2.794.
- Equity / assumed cash: 83.36% / 16.64%.
- Paris listed share of model NAV: 40.40% (internal monitor only).
- EUR/NOK: 10.7600 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| PRY.MI | +88.56 |
| EQNR.OL | +52.07 |
| CAP.PA | +46.50 |
| ENI.MI | +41.25 |
| TTE.PA | +39.26 |

| Largest negative | Indicative EUR |
|---|---:|
| ENX.PA | -75.60 |
| HEIA.AS | -48.36 |
| OR.PA | -28.60 |
| SAN.PA | -28.50 |
| ML.PA | -19.84 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.81% | 0.00% | Within limits |
| Securities only | 5.77% | 31.94% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 13.77% | 8.81% | +138.63 |
| Financials | 12.99% | 15.44% | -37.19 |
| Consumer Discretionary | 11.10% | 14.59% | -46.44 |
| Consumer Staples | 9.27% | 12.63% | -72.50 |
| Health Care | 8.27% | 15.12% | -42.90 |
| Industrials | 6.50% | 5.75% | +96.26 |
| Technology | 6.43% | 11.35% | +68.70 |
| Basic Materials | 4.34% | 5.71% | -2.40 |
| Telecommunications | 4.28% | 4.04% | +2.31 |
| Utilities | 4.14% | 4.49% | +16.38 |
| Real Estate | 2.25% | 2.07% | +0.58 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,177.28 | -2.40 | 4.34% |
| AIR.PA | 7 | EUR | 1,377.74 | +7.70 | 2.75% |
| CS.PA | 47 | EUR | 2,180.33 | +20.21 | 4.35% |
| CAP.PA | 15 | EUR | 1,848.00 | +46.50 | 3.69% |
| DSY.PA | 60 | EUR | 1,377.00 | +22.20 | 2.75% |
| EDP.LS | 420 | EUR | 2,076.90 | +16.38 | 4.14% |
| ENI.MI | 55 | EUR | 1,276.00 | +41.25 | 2.54% |
| EQNR.OL | 49 | NOK | 1,675.84 | +52.07 | 3.34% |
| ENX.PA | 12 | EUR | 2,046.00 | -75.60 | 4.08% |
| RACE.MI | 5 | EUR | 1,816.75 | +2.00 | 3.62% |
| G.MI | 52 | EUR | 2,289.04 | +18.20 | 4.57% |
| HEIA.AS | 26 | EUR | 2,149.16 | -48.36 | 4.29% |
| LI.PA | 29 | EUR | 1,128.68 | +0.58 | 2.25% |
| KPN.AS | 462 | EUR | 2,143.68 | +2.31 | 4.28% |
| OR.PA | 4 | EUR | 1,788.80 | -28.60 | 3.57% |
| ML.PA | 62 | EUR | 1,962.30 | -19.84 | 3.91% |
| PRY.MI | 18 | EUR | 1,881.00 | +88.56 | 3.75% |
| SAN.PA | 25 | EUR | 2,411.00 | -28.50 | 4.81% |
| SRG.MI | 336 | EUR | 1,994.50 | +6.05 | 3.98% |
| TTE.PA | 26 | EUR | 1,958.06 | +39.26 | 3.91% |
| UCB.BR | 6 | EUR | 1,737.00 | -14.40 | 3.46% |
| AD.AS | 37 | EUR | 1,305.36 | -8.14 | 2.60% |
| UNA.AS | 20 | EUR | 1,194.20 | -16.00 | 2.38% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
