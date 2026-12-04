# Project Alpha — market price study (2026-12-04)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-11-20;
> cash held at the public 2026-11-20 baseline.

## Indicative portfolio measures

- Historical NextWise NAV anchor (2026-11-20): EUR 49,322.18.
- **Indicative** NAV based on price differences since anchor: EUR 51,572.26.
- Indicative price effect since the anchor: EUR +2,250.08.
- Move from 2026-12-03 (Yahoo Finance daily Close): EUR +246.93 (+0.481%).
- Local prices: EUR +258.85. Exchange-rate effect: EUR -11.93.
- Frozen assumed cash: EUR 8,336.86.
- Direct external equity value: EUR 43,236.75.
- External marks plus assumed cash: EUR 51,573.61.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.87%.
- Parametric 1-day 95% VaR: EUR 420.55.
- Drawdown at fixed current weights: -4.41%.
- Risk window: 252 common returns from prices dated 2025-12-02 through 2026-12-04.
- HHI on equity weights: 0.04655. HHI on NAV weights with a separate cash bucket: 0.05885.
- Diversification ratio: 2.829.
- Equity / assumed cash: 83.84% / 16.16%.
- Paris listed share of model NAV: 40.37% (internal monitor only).
- EUR/NOK: 10.7485 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| CAP.PA | +78.75 |
| UCB.BR | +51.80 |
| ENX.PA | +38.40 |
| RACE.MI | +38.00 |
| OR.PA | +33.50 |

| Largest negative | Indicative EUR |
|---|---:|
| PRY.MI | -78.30 |
| EQNR.OL | -29.37 |
| SAN.PA | -20.25 |
| AIR.PA | -14.00 |
| ENI.MI | -12.10 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.92% | 0.00% | Within limits |
| Securities only | 5.86% | 42.83% | Above limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.24% | 8.09% | -36.97 |
| Financials | 12.80% | 14.44% | +70.45 |
| Consumer Discretionary | 12.03% | 16.26% | +83.28 |
| Health Care | 9.04% | 17.56% | +31.55 |
| Consumer Staples | 9.03% | 12.44% | +57.22 |
| Industrials | 6.46% | 5.30% | -92.30 |
| Technology | 6.44% | 10.98% | +96.15 |
| Basic Materials | 4.52% | 5.67% | -4.80 |
| Utilities | 4.22% | 4.45% | +10.08 |
| Telecommunications | 3.99% | 3.88% | +30.03 |
| Real Estate | 1.07% | 0.92% | +2.24 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,331.12 | -4.80 | 4.52% |
| AIR.PA | 7 | EUR | 1,405.95 | -14.00 | 2.73% |
| CS.PA | 47 | EUR | 2,180.33 | +16.45 | 4.23% |
| CAP.PA | 15 | EUR | 1,917.75 | +78.75 | 3.72% |
| DSY.PA | 60 | EUR | 1,405.80 | +17.40 | 2.73% |
| EDP.LS | 420 | EUR | 2,177.28 | +10.08 | 4.22% |
| ENI.MI | 55 | EUR | 1,363.45 | -12.10 | 2.64% |
| EQNR.OL | 49 | NOK | 1,781.11 | -29.37 | 3.45% |
| ENX.PA | 12 | EUR | 2,113.20 | +38.40 | 4.10% |
| RACE.MI | 5 | EUR | 1,877.00 | +38.00 | 3.64% |
| G.MI | 52 | EUR | 2,309.84 | +15.60 | 4.48% |
| HEIA.AS | 29 | EUR | 2,535.76 | +25.52 | 4.92% |
| LI.PA | 14 | EUR | 551.60 | +2.24 | 1.07% |
| KPN.AS | 462 | EUR | 2,055.44 | +30.03 | 3.99% |
| OR.PA | 5 | EUR | 2,319.50 | +33.50 | 4.50% |
| ML.PA | 62 | EUR | 2,008.18 | +11.78 | 3.89% |
| PRY.MI | 18 | EUR | 1,923.30 | -78.30 | 3.73% |
| SAN.PA | 25 | EUR | 2,490.75 | -20.25 | 4.83% |
| SRG.MI | 336 | EUR | 2,102.69 | +14.11 | 4.08% |
| TTE.PA | 26 | EUR | 2,094.30 | -9.62 | 4.06% |
| UCB.BR | 7 | EUR | 2,172.80 | +51.80 | 4.21% |
| AD.AS | 25 | EUR | 892.00 | +14.50 | 1.73% |
| UNA.AS | 20 | EUR | 1,227.60 | +17.20 | 2.38% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
