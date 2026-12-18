# Project Alpha — market price study (2026-12-18)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-12-08;
> cash held at the public 2026-12-08 baseline.

## Prices, FX and comparable benchmark

![Price and FX attribution for 18 December](attribution_2026-12-18.svg)

The 23 holdings and 2 candidate observations use the 18 December completed common session. One holding is marked in NOK and converted with the dated ECB reference rate. All 23 quantities are frozen at the ledger values across the two closes. The [first post-rebalance report](2026-12-08.md) records the separate trade-day counterfactual.

The adjusted iShares STOXX Europe 600 ETF in EUR (EXSA.DE, Yahoo Finance) returned +1.015% from 17 to 18 December. Scaled to the model's starting equity share with zero cash return, the benchmark returned +0.846%.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html).

## Indicative portfolio measures

- Public close reference: EUR 51,541.84; no official account anchor.
- Model cash basis: Historical public cash baseline plus confirmed 8 December net trade flows; excludes subsequent private account adjustments and dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR -921.45.
- Move from 2026-12-17 (Yahoo Finance daily Close): EUR +480.15 (+0.958%).
- Local prices: EUR +470.54. Exchange-rate effect: EUR +9.61.
- Frozen assumed cash: EUR 8,345.63.
- Direct external equity value: EUR 42,274.76.
- External marks plus assumed cash: EUR 50,620.39.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.92%.
- Parametric 1-day 95% VaR: EUR 415.46.
- Drawdown at fixed current weights: -4.36%.
- Risk window: 252 common returns from prices dated 2025-12-16 through 2026-12-18.
- HHI on equity weights: 0.04521. HHI on NAV weights with a separate cash bucket: 0.05871.
- Diversification ratio: 2.787.
- Equity / assumed cash: 83.51% / 16.49%.
- Paris listed share of model NAV: 40.56% (internal monitor only).
- EUR/NOK: 10.7000 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| CAP.PA | +70.50 |
| EQNR.OL | +48.32 |
| RACE.MI | +42.00 |
| KPN.AS | +39.73 |
| ENX.PA | +33.60 |

| Largest negative | Indicative EUR |
|---|---:|
| HEIA.AS | -19.24 |
| SRG.MI | -1.34 |
| PRY.MI | -0.90 |
| UNA.AS | +6.40 |
| UCB.BR | +6.60 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.79% | 0.00% | Within limits |
| Securities only | 5.73% | 31.82% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 13.84% | 8.95% | +103.39 |
| Financials | 13.06% | 15.58% | +93.94 |
| Consumer Discretionary | 11.15% | 14.61% | +74.06 |
| Consumer Staples | 9.19% | 12.29% | +1.59 |
| Health Care | 8.23% | 14.88% | +18.60 |
| Technology | 6.57% | 11.88% | +99.30 |
| Industrials | 6.47% | 5.57% | +17.72 |
| Basic Materials | 4.32% | 5.61% | +8.88 |
| Telecommunications | 4.31% | 4.11% | +39.73 |
| Utilities | 4.13% | 4.43% | +11.34 |
| Real Estate | 2.25% | 2.08% | +11.60 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,186.16 | +8.88 | 4.32% |
| AIR.PA | 7 | EUR | 1,396.36 | +18.62 | 2.76% |
| CS.PA | 47 | EUR | 2,209.47 | +29.14 | 4.36% |
| CAP.PA | 15 | EUR | 1,918.50 | +70.50 | 3.79% |
| DSY.PA | 60 | EUR | 1,405.80 | +28.80 | 2.78% |
| EDP.LS | 420 | EUR | 2,088.24 | +11.34 | 4.13% |
| ENI.MI | 55 | EUR | 1,299.65 | +23.65 | 2.57% |
| EQNR.OL | 49 | NOK | 1,724.16 | +48.32 | 3.41% |
| ENX.PA | 12 | EUR | 2,079.60 | +33.60 | 4.11% |
| RACE.MI | 5 | EUR | 1,858.75 | +42.00 | 3.67% |
| G.MI | 52 | EUR | 2,320.24 | +31.20 | 4.58% |
| HEIA.AS | 26 | EUR | 2,129.92 | -19.24 | 4.21% |
| LI.PA | 29 | EUR | 1,140.28 | +11.60 | 2.25% |
| KPN.AS | 462 | EUR | 2,183.41 | +39.73 | 4.31% |
| OR.PA | 4 | EUR | 1,806.60 | +17.80 | 3.57% |
| ML.PA | 62 | EUR | 1,976.56 | +14.26 | 3.90% |
| PRY.MI | 18 | EUR | 1,880.10 | -0.90 | 3.71% |
| SAN.PA | 25 | EUR | 2,423.00 | +12.00 | 4.79% |
| SRG.MI | 336 | EUR | 1,993.15 | -1.34 | 3.94% |
| TTE.PA | 26 | EUR | 1,990.82 | +32.76 | 3.93% |
| UCB.BR | 6 | EUR | 1,743.60 | +6.60 | 3.44% |
| AD.AS | 37 | EUR | 1,319.79 | +14.43 | 2.61% |
| UNA.AS | 20 | EUR | 1,200.60 | +6.40 | 2.37% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
