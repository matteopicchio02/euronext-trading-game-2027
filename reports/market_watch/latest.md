# Project Alpha — market price study (2026-12-16)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-12-08;
> cash held at the public 2026-12-08 baseline.

## Prices, FX and comparable benchmark

![Price and FX attribution for 16 December](attribution_2026-12-16.svg)

No same-session observation of the adjusted EXSA.DE benchmark proxy was independently confirmed in this recovery. No relative return is reported.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html).

## Indicative portfolio measures

- Public close reference: EUR 51,541.84; no official account anchor.
- Model cash basis: Historical public cash baseline plus confirmed 8 December net trade flows; excludes subsequent private account adjustments and dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR -1,523.03.
- Move from 2026-12-15 (Yahoo Finance daily Close): EUR -423.34 (-0.839%).
- Local prices: EUR -424.61. Exchange-rate effect: EUR +1.27.
- Frozen assumed cash: EUR 8,345.63.
- Direct external equity value: EUR 41,673.18.
- External marks plus assumed cash: EUR 50,018.81.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.89%.
- Parametric 1-day 95% VaR: EUR 409.13.
- Drawdown at fixed current weights: -4.46%.
- Risk window: 252 common returns from prices dated 2025-12-12 through 2026-12-16.
- HHI on equity weights: 0.04532. HHI on NAV weights with a separate cash bucket: 0.05930.
- Diversification ratio: 2.771.
- Equity / assumed cash: 83.32% / 16.68%.
- Paris listed share of model NAV: 40.53% (internal monitor only).
- EUR/NOK: 10.8365 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Highest contributions | Indicative EUR |
|---|---:|
| ENX.PA | +12.00 |
| LI.PA | +2.32 |
| G.MI | +1.04 |
| CS.PA | -2.35 |
| UCB.BR | -2.40 |

| Lowest contributions | Indicative EUR |
|---|---:|
| CAP.PA | -55.50 |
| PRY.MI | -38.16 |
| RACE.MI | -38.00 |
| AI.PA | -35.28 |
| AIR.PA | -30.66 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.88% | 0.00% | Within limits |
| Securities only | 5.85% | 37.22% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 13.53% | 8.25% | -47.30 |
| Financials | 13.10% | 15.62% | +10.69 |
| Consumer Discretionary | 11.22% | 14.92% | -85.04 |
| Consumer Staples | 9.44% | 13.08% | -40.32 |
| Health Care | 8.38% | 15.39% | -30.90 |
| Industrials | 6.32% | 5.38% | -68.82 |
| Technology | 6.31% | 11.03% | -81.90 |
| Basic Materials | 4.36% | 5.75% | -35.28 |
| Telecommunications | 4.28% | 4.08% | -20.33 |
| Utilities | 4.12% | 4.41% | -26.46 |
| Real Estate | 2.26% | 2.08% | +2.32 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,179.68 | -35.28 | 4.36% |
| AIR.PA | 7 | EUR | 1,370.04 | -30.66 | 2.74% |
| CS.PA | 47 | EUR | 2,160.12 | -2.35 | 4.32% |
| CAP.PA | 15 | EUR | 1,801.50 | -55.50 | 3.60% |
| DSY.PA | 60 | EUR | 1,354.80 | -26.40 | 2.71% |
| EDP.LS | 420 | EUR | 2,060.52 | -26.46 | 4.12% |
| ENI.MI | 55 | EUR | 1,234.75 | -11.55 | 2.47% |
| EQNR.OL | 49 | NOK | 1,623.76 | -12.73 | 3.25% |
| ENX.PA | 12 | EUR | 2,121.60 | +12.00 | 4.24% |
| RACE.MI | 5 | EUR | 1,814.75 | -38.00 | 3.63% |
| G.MI | 52 | EUR | 2,270.84 | +1.04 | 4.54% |
| HEIA.AS | 26 | EUR | 2,197.52 | -18.20 | 4.39% |
| LI.PA | 29 | EUR | 1,128.10 | +2.32 | 2.26% |
| KPN.AS | 462 | EUR | 2,141.37 | -20.33 | 4.28% |
| OR.PA | 4 | EUR | 1,817.40 | -27.20 | 3.63% |
| ML.PA | 62 | EUR | 1,982.14 | -19.84 | 3.96% |
| PRY.MI | 18 | EUR | 1,792.44 | -38.16 | 3.58% |
| SAN.PA | 25 | EUR | 2,439.50 | -28.50 | 4.88% |
| SRG.MI | 336 | EUR | 1,988.45 | -20.16 | 3.98% |
| TTE.PA | 26 | EUR | 1,918.80 | -2.86 | 3.84% |
| UCB.BR | 6 | EUR | 1,751.40 | -2.40 | 3.50% |
| AD.AS | 37 | EUR | 1,313.50 | -13.32 | 2.63% |
| UNA.AS | 20 | EUR | 1,210.20 | -8.80 | 2.42% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
