# Project Alpha — market price study (2026-12-21)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-12-08;
> cash held at the public 2026-12-08 baseline.

## Prices, FX and comparable benchmark

![Price and FX attribution for 21 December](attribution_2026-12-21.svg)

The 23 holdings and 2 candidate observations use the 21 December completed common session. One holding is marked in NOK and converted with the dated ECB reference rate. All 23 quantities are frozen at the ledger values across the two closes. The [first post-rebalance report](2026-12-08.md) records the separate trade-day counterfactual.

The closing price of the iShares STOXX Europe 600 ETF in EUR (EXSA.DE, Yahoo Finance) changed by +0.738% from 18 to 21 December. Scaled to the model's starting equity share with zero cash return, the price comparison is +0.616%. The 18 December ETF close comes from the archived report because the current provider download omits that observation. This price-only comparison excludes distributions.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html).

## Indicative portfolio measures

- Public close reference: EUR 51,541.84; no official account anchor.
- Model cash basis: Historical public cash baseline plus confirmed 8 December net trade flows; excludes subsequent private account adjustments and dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR -648.20.
- Move from 2026-12-18 (Yahoo Finance daily Close): EUR +273.25 (+0.540%).
- Local prices: EUR +265.63. Exchange-rate effect: EUR +7.62.
- Frozen assumed cash: EUR 8,345.63.
- Direct external equity value: EUR 42,548.01.
- External marks plus assumed cash: EUR 50,893.64.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.93%.
- Parametric 1-day 95% VaR: EUR 418.13.
- Drawdown at fixed current weights: -4.33%.
- Risk window: 252 common returns from prices dated 2025-12-17 through 2026-12-21.
- HHI on equity weights: 0.04517. HHI on NAV weights with a separate cash bucket: 0.05846.
- Diversification ratio: 2.788.
- Equity / assumed cash: 83.60% / 16.40%.
- Paris listed share of model NAV: 40.69% (internal monitor only).
- EUR/NOK: 10.6535 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| AIR.PA | +54.39 |
| TTE.PA | +35.88 |
| EQNR.OL | +29.14 |
| ENI.MI | +28.05 |
| ML.PA | +27.90 |

| Largest negative | Indicative EUR |
|---|---:|
| UCB.BR | -7.20 |
| CAP.PA | -3.75 |
| OR.PA | -3.60 |
| KPN.AS | -3.23 |
| HEIA.AS | -2.60 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.80% | 0.00% | Within limits |
| Securities only | 5.74% | 26.69% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 13.95% | 9.16% | +93.07 |
| Financials | 13.07% | 15.56% | +42.65 |
| Consumer Discretionary | 11.19% | 14.68% | +50.55 |
| Consumer Staples | 9.13% | 12.13% | -1.69 |
| Health Care | 8.21% | 14.75% | +10.30 |
| Industrials | 6.56% | 5.86% | +62.49 |
| Technology | 6.55% | 11.81% | +8.85 |
| Basic Materials | 4.30% | 5.56% | +0.96 |
| Telecommunications | 4.28% | 4.01% | -3.23 |
| Utilities | 4.12% | 4.41% | +7.56 |
| Real Estate | 2.24% | 2.07% | +1.74 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,187.12 | +0.96 | 4.30% |
| AIR.PA | 7 | EUR | 1,450.75 | +54.39 | 2.85% |
| CS.PA | 47 | EUR | 2,218.40 | +8.93 | 4.36% |
| CAP.PA | 15 | EUR | 1,914.75 | -3.75 | 3.76% |
| DSY.PA | 60 | EUR | 1,418.40 | +12.60 | 2.79% |
| EDP.LS | 420 | EUR | 2,095.80 | +7.56 | 4.12% |
| ENI.MI | 55 | EUR | 1,327.70 | +28.05 | 2.61% |
| EQNR.OL | 49 | NOK | 1,753.30 | +29.14 | 3.45% |
| ENX.PA | 12 | EUR | 2,102.40 | +22.80 | 4.13% |
| RACE.MI | 5 | EUR | 1,885.00 | +26.25 | 3.70% |
| G.MI | 52 | EUR | 2,331.16 | +10.92 | 4.58% |
| HEIA.AS | 26 | EUR | 2,127.32 | -2.60 | 4.18% |
| LI.PA | 29 | EUR | 1,142.02 | +1.74 | 2.24% |
| KPN.AS | 462 | EUR | 2,180.18 | -3.23 | 4.28% |
| OR.PA | 4 | EUR | 1,803.00 | -3.60 | 3.54% |
| ML.PA | 62 | EUR | 2,004.46 | +27.90 | 3.94% |
| PRY.MI | 18 | EUR | 1,888.20 | +8.10 | 3.71% |
| SAN.PA | 25 | EUR | 2,440.50 | +17.50 | 4.80% |
| SRG.MI | 336 | EUR | 1,993.15 | +0.00 | 3.92% |
| TTE.PA | 26 | EUR | 2,026.70 | +35.88 | 3.98% |
| UCB.BR | 6 | EUR | 1,736.40 | -7.20 | 3.41% |
| AD.AS | 37 | EUR | 1,320.90 | +1.11 | 2.60% |
| UNA.AS | 20 | EUR | 1,200.40 | -0.20 | 2.36% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
