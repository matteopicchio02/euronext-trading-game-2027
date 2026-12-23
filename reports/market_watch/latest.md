# Project Alpha — market price study (2026-12-23)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 24 quantities frozen as of 2026-12-22;
> cash held at the public 2026-12-22 baseline.

## Prices, FX and comparable benchmark

![Fixed-quantity price and FX attribution for 23 December](attribution_2026-12-23.svg)

All 24 holdings and both configured price reviews cover the completed common session of the seven held exchanges. Terminal Yahoo quote times (Rome) and the official dated ECB reference FX were checked separately. Both closes use the documented 22 December quantities and public model cash. This is a fixed-quantity market-price estimate, excluding actual account cash flows, fees and dividends. The 22 December execution-day attribution was instead a counterfactual, holding the new quantities fixed across the trading day, not actual execution-day P&L; see the [dated analysis](2026-12-22.md).

The STOXX Europe 600 price index (Yahoo `^STOXX`, EUR) moved +1.004% from 22 to 23 December; scaled to the starting equity share of this fixed-quantity model with zero cash return, +0.838%. The iShares STOXX Europe 600 ETF in EUR (`EXSA.DE`) moved +0.930% (+0.777% at matched equity exposure). The 22 December index close comes from the dated report because this download omits that bar. These price-only comparisons exclude distributions. The two benchmark references and terminal quote timestamps are recorded in the accompanying JSON.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates, 23 December](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261223.pdf).

## Indicative portfolio measures

- Public close reference: EUR 51,236.61; no official account anchor.
- Model cash basis: Historical public model cash EUR 8345.63 plus EUR 119.75 confirmed 22 December net gross flows; excludes private account adjustments/dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR +363.78.
- Move from 2026-12-22 (Yahoo Finance daily Close): EUR +363.78 (+0.710%).
- Local prices: EUR +366.45. Exchange-rate effect: EUR -2.67.
- Frozen assumed cash: EUR 8,465.38.
- Direct external equity value: EUR 43,135.01.
- External marks plus assumed cash: EUR 51,600.39.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.84%.
- Parametric 1-day 95% VaR: EUR 419.44.
- Drawdown at fixed current weights: -4.29%.
- Risk window: 252 common returns from prices dated 2025-12-18 through 2026-12-23.
- HHI on equity weights: 0.04427. HHI on NAV weights with a separate cash bucket: 0.05785.
- Diversification ratio: 2.833.
- Equity / assumed cash: 83.59% / 16.41%.
- Paris listed share of model NAV: 40.04% (internal monitor only).
- EUR/NOK: 10.6250 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| PRY.MI | +34.20 |
| SAN.PA | +34.00 |
| G.MI | +33.28 |
| UCB.BR | +30.60 |
| SRG.MI | +24.86 |

| Largest negative | Indicative EUR |
|---|---:|
| EQNR.OL | -19.76 |
| ENI.MI | -3.30 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.88% | 0.00% | Within limits |
| Securities only | 5.83% | 31.96% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 13.95% | 9.13% | +7.00 |
| Financials | 13.23% | 16.04% | +74.10 |
| Consumer Discretionary | 10.44% | 14.03% | +31.65 |
| Consumer Staples | 8.80% | 11.35% | +31.98 |
| Health Care | 8.35% | 15.17% | +64.60 |
| Industrials | 7.41% | 6.23% | +65.10 |
| Technology | 6.48% | 11.97% | +28.50 |
| Telecommunications | 4.31% | 4.04% | +24.02 |
| Basic Materials | 4.30% | 5.51% | +9.84 |
| Utilities | 4.08% | 4.50% | +15.96 |
| Real Estate | 2.24% | 2.04% | +11.02 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,218.56 | +9.84 | 4.30% |
| AIR.PA | 7 | EUR | 1,472.45 | +20.65 | 2.85% |
| CS.PA | 47 | EUR | 2,279.50 | +21.62 | 4.42% |
| CAP.PA | 15 | EUR | 1,934.25 | +22.50 | 3.75% |
| DSY.PA | 60 | EUR | 1,407.60 | +6.00 | 2.73% |
| EDP.LS | 420 | EUR | 2,107.56 | +15.96 | 4.08% |
| ENI.MI | 55 | EUR | 1,345.85 | -3.30 | 2.61% |
| EQNR.OL | 49 | NOK | 1,771.38 | -19.76 | 3.43% |
| ENX.PA | 12 | EUR | 2,160.00 | +19.20 | 4.19% |
| RACE.MI | 5 | EUR | 1,926.75 | +7.25 | 3.73% |
| G.MI | 52 | EUR | 2,387.32 | +33.28 | 4.63% |
| HEIA.AS | 18 | EUR | 1,485.00 | +6.12 | 2.88% |
| LI.PA | 29 | EUR | 1,155.94 | +11.02 | 2.24% |
| KPN.AS | 462 | EUR | 2,224.99 | +24.02 | 4.31% |
| OR.PA | 4 | EUR | 1,815.00 | +14.40 | 3.52% |
| ML.PA | 50 | EUR | 1,647.00 | +10.00 | 3.19% |
| PRY.MI | 18 | EUR | 1,890.90 | +34.20 | 3.66% |
| SAN.PA | 25 | EUR | 2,516.50 | +34.00 | 4.88% |
| SRG.MI | 336 | EUR | 2,024.74 | +24.86 | 3.92% |
| TTE.PA | 26 | EUR | 2,054.78 | +5.20 | 3.98% |
| UCB.BR | 6 | EUR | 1,793.40 | +30.60 | 3.48% |
| AD.AS | 37 | EUR | 1,340.51 | +9.62 | 2.60% |
| UNA.AS | 28 | EUR | 1,715.28 | +16.24 | 3.32% |
| KRX.IR | 5 | EUR | 459.75 | +10.25 | 0.89% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Do not infer missing historical acquisition prices from market closes or later confirmed fills.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
