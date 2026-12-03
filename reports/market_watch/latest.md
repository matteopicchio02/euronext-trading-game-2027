# Project Alpha — market price study (2026-12-03)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-11-20;
> cash held at the public 2026-11-20 baseline.

## Indicative portfolio measures

- Historical NextWise NAV anchor (2026-11-20): EUR 49,322.18.
- **Indicative** NAV based on price differences since anchor: EUR 51,325.33.
- Indicative price effect since the anchor: EUR +2,003.15.
- Move from 2026-12-02 (Yahoo Finance daily Close): EUR -94.16 (-0.183%).
- Local prices: EUR -95.34. Exchange-rate effect: EUR +1.19.
- Frozen assumed cash: EUR 8,336.86.
- Direct external equity value: EUR 42,989.82.
- External marks plus assumed cash: EUR 51,326.68.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.83%.
- Parametric 1-day 95% VaR: EUR 416.34.
- Drawdown at fixed current weights: -4.36%.
- Risk window: 252 common returns from prices dated 2025-12-01 through 2026-12-03.
- HHI on equity weights: 0.04655. HHI on NAV weights with a separate cash bucket: 0.05904.
- Diversification ratio: 2.842.
- Equity / assumed cash: 83.76% / 16.24%.
- Paris listed share of model NAV: 40.27% (internal monitor only).
- EUR/NOK: 10.6770 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| PRY.MI | +67.50 |
| ML.PA | +42.16 |
| CAP.PA | +18.00 |
| UCB.BR | +17.50 |
| AI.PA | +16.08 |

| Largest negative | Indicative EUR |
|---|---:|
| ENX.PA | -56.40 |
| CS.PA | -45.12 |
| G.MI | -41.08 |
| TTE.PA | -34.58 |
| EQNR.OL | -34.13 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.89% | 0.00% | Within limits |
| Securities only | 5.84% | 37.84% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.38% | 8.53% | -76.65 |
| Financials | 12.73% | 14.31% | -142.60 |
| Consumer Discretionary | 11.93% | 16.08% | +36.16 |
| Health Care | 9.02% | 17.41% | +8.50 |
| Consumer Staples | 8.96% | 12.30% | -8.56 |
| Industrials | 6.67% | 5.90% | +69.25 |
| Technology | 6.29% | 10.43% | +8.40 |
| Basic Materials | 4.55% | 5.79% | +16.08 |
| Utilities | 4.22% | 4.52% | -9.24 |
| Telecommunications | 3.95% | 3.81% | -2.77 |
| Real Estate | 1.07% | 0.93% | +7.28 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,335.92 | +16.08 | 4.55% |
| AIR.PA | 7 | EUR | 1,419.95 | +1.75 | 2.77% |
| CS.PA | 47 | EUR | 2,163.88 | -45.12 | 4.22% |
| CAP.PA | 15 | EUR | 1,839.00 | +18.00 | 3.58% |
| DSY.PA | 60 | EUR | 1,388.40 | -9.60 | 2.71% |
| EDP.LS | 420 | EUR | 2,167.20 | -9.24 | 4.22% |
| ENI.MI | 55 | EUR | 1,375.55 | -12.65 | 2.68% |
| EQNR.OL | 49 | NOK | 1,810.48 | -34.13 | 3.53% |
| ENX.PA | 12 | EUR | 2,074.80 | -56.40 | 4.04% |
| RACE.MI | 5 | EUR | 1,839.00 | -10.00 | 3.58% |
| G.MI | 52 | EUR | 2,294.24 | -41.08 | 4.47% |
| HEIA.AS | 29 | EUR | 2,510.24 | -1.16 | 4.89% |
| LI.PA | 14 | EUR | 549.36 | +7.28 | 1.07% |
| KPN.AS | 462 | EUR | 2,025.41 | -2.77 | 3.95% |
| OR.PA | 5 | EUR | 2,286.00 | +4.00 | 4.45% |
| ML.PA | 62 | EUR | 1,996.40 | +42.16 | 3.89% |
| PRY.MI | 18 | EUR | 2,001.60 | +67.50 | 3.90% |
| SAN.PA | 25 | EUR | 2,511.00 | -9.00 | 4.89% |
| SRG.MI | 336 | EUR | 2,088.58 | +4.70 | 4.07% |
| TTE.PA | 26 | EUR | 2,103.92 | -34.58 | 4.10% |
| UCB.BR | 7 | EUR | 2,121.00 | +17.50 | 4.13% |
| AD.AS | 25 | EUR | 877.50 | -5.00 | 1.71% |
| UNA.AS | 20 | EUR | 1,210.40 | -2.40 | 2.36% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
