# Project Alpha — market price study (2026-12-08)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-12-08;
> cash held at the public 2026-12-08 baseline.

## First complete post-rebalance session

![Fixed-quantity price and FX attribution for 8 December](attribution_2026-12-08.svg)

All 23 daily closes were cross-checked against the provider's closing snapshot, and the same session and currency were verified for both candidate marks. [Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html).

The rotation resets the public close reference. The [performance graph through 7 December](performance_2026-12-07.svg) remains an archive of the earlier ledger. The graph above uses the 8 December post-trade quantities at both closes and excludes execution flows and cash postings. On the same two dates, the adjusted iShares STOXX Europe 600 ETF in EUR (EXSA.DE) moved from EUR 65.04 to EUR 64.90, or -0.215% at full equity exposure and -0.180% at the model's comparable starting equity share.

## Indicative portfolio measures

- Public close reference: EUR 51,541.84; no official account anchor.
- Model cash basis: Historical public cash baseline plus confirmed 8 December net trade flows; excludes subsequent private account adjustments and dividend credits.
- Trade-date close-to-close attribution holds the new quantities fixed: not actual execution-day P&L.
- Indicative price effect since the anchor: EUR +0.00.
- Move from 2026-12-07 (Yahoo Finance daily Close): EUR -96.36 (-0.187%).
- Local prices: EUR -104.42. Exchange-rate effect: EUR +8.07.
- Frozen assumed cash: EUR 8,345.63.
- Direct external equity value: EUR 43,196.21.
- External marks plus assumed cash: EUR 51,541.84.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.77%.
- Parametric 1-day 95% VaR: EUR 414.84.
- Drawdown at fixed current weights: -4.34%.
- Risk window: 252 common returns from prices dated 2025-12-04 through 2026-12-08.
- HHI on equity weights: 0.04526. HHI on NAV weights with a separate cash bucket: 0.05801.
- Diversification ratio: 2.836.
- Equity / assumed cash: 83.81% / 16.19%.
- Paris listed share of model NAV: 40.77% (internal monitor only).
- EUR/NOK: 10.6955 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| CAP.PA | +49.50 |
| CS.PA | +19.74 |
| UCB.BR | +16.20 |
| G.MI | +10.40 |
| ENX.PA | +7.20 |

| Largest negative | Indicative EUR |
|---|---:|
| EDP.LS | -31.08 |
| HEIA.AS | -30.16 |
| SRG.MI | -26.21 |
| PRY.MI | -19.80 |
| TTE.PA | -15.34 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.79% | 0.00% | Within limits |
| Securities only | 5.72% | 26.92% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.14% | 8.59% | -54.64 |
| Financials | 13.03% | 15.19% | +37.34 |
| Consumer Discretionary | 11.17% | 14.78% | -8.23 |
| Consumer Staples | 9.35% | 13.03% | -43.81 |
| Health Care | 8.40% | 15.74% | +11.45 |
| Technology | 6.51% | 11.29% | +54.30 |
| Industrials | 6.29% | 5.02% | -31.56 |
| Basic Materials | 4.51% | 5.73% | -13.68 |
| Utilities | 4.18% | 4.52% | -31.08 |
| Telecommunications | 4.01% | 4.03% | -6.01 |
| Real Estate | 2.22% | 2.09% | -10.44 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,326.32 | -13.68 | 4.51% |
| AIR.PA | 7 | EUR | 1,377.46 | -11.76 | 2.67% |
| CS.PA | 47 | EUR | 2,235.79 | +19.74 | 4.34% |
| CAP.PA | 15 | EUR | 1,940.25 | +49.50 | 3.76% |
| DSY.PA | 60 | EUR | 1,416.60 | +4.80 | 2.75% |
| EDP.LS | 420 | EUR | 2,155.44 | -31.08 | 4.18% |
| ENI.MI | 55 | EUR | 1,348.05 | +0.28 | 2.62% |
| EQNR.OL | 49 | NOK | 1,786.73 | -13.37 | 3.47% |
| ENX.PA | 12 | EUR | 2,142.00 | +7.20 | 4.16% |
| RACE.MI | 5 | EUR | 1,885.25 | -10.25 | 3.66% |
| G.MI | 52 | EUR | 2,337.92 | +10.40 | 4.54% |
| HEIA.AS | 26 | EUR | 2,258.88 | -30.16 | 4.38% |
| LI.PA | 29 | EUR | 1,144.92 | -10.44 | 2.22% |
| KPN.AS | 462 | EUR | 2,066.06 | -6.01 | 4.01% |
| OR.PA | 4 | EUR | 1,859.40 | +1.40 | 3.61% |
| ML.PA | 62 | EUR | 2,010.66 | +0.62 | 3.90% |
| PRY.MI | 18 | EUR | 1,863.00 | -19.80 | 3.61% |
| SAN.PA | 25 | EUR | 2,470.75 | -4.75 | 4.79% |
| SRG.MI | 336 | EUR | 2,059.01 | -26.21 | 3.99% |
| TTE.PA | 26 | EUR | 2,091.96 | -15.34 | 4.06% |
| UCB.BR | 6 | EUR | 1,858.20 | +16.20 | 3.61% |
| AD.AS | 37 | EUR | 1,327.56 | -9.25 | 2.58% |
| UNA.AS | 20 | EUR | 1,234.00 | -4.40 | 2.39% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
