# Project Alpha — market price study (2026-12-02)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-11-20;
> cash held at the public 2026-11-20 baseline.

## Indicative portfolio measures

- Historical NextWise NAV anchor (2026-11-20): EUR 49,322.18.
- **Indicative** NAV based on price differences since anchor: EUR 51,419.49.
- Indicative price effect since the anchor: EUR +2,097.31.
- Move from 2026-12-01 (Euronext verified cash close): EUR +554.54 (+1.090%).
- Local prices: EUR +554.14. Exchange-rate effect: EUR +0.40.
- Frozen assumed cash: EUR 8,336.86.
- Direct external equity value: EUR 43,083.98.
- External marks plus assumed cash: EUR 51,420.84.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.83%.
- Parametric 1-day 95% VaR: EUR 417.10.
- Drawdown at fixed current weights: -4.32%.
- Risk window: 252 common returns from prices dated 2025-11-28 through 2026-12-02.
- HHI on equity weights: 0.04657. HHI on NAV weights with a separate cash bucket: 0.05898.
- Diversification ratio: 2.837.
- Equity / assumed cash: 83.79% / 16.21%.
- Paris listed share of model NAV: 40.32% (internal monitor only).
- EUR/NOK: 10.6840 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| AIR.PA | +85.26 |
| HEIA.AS | +48.14 |
| TTE.PA | +46.28 |
| CS.PA | +44.18 |
| DSY.PA | +42.60 |

| Largest negative | Indicative EUR |
|---|---:|
| PRY.MI | -0.90 |
| AD.AS | -0.50 |
| LI.PA | +6.44 |
| SRG.MI | +6.72 |
| SAN.PA | +9.00 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.90% | 0.00% | Within limits |
| Securities only | 5.85% | 37.96% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.50% | 8.82% | +89.52 |
| Financials | 12.98% | 14.61% | +91.26 |
| Consumer Discretionary | 11.83% | 15.84% | +69.89 |
| Health Care | 8.99% | 17.28% | +23.70 |
| Consumer Staples | 8.96% | 12.29% | +64.24 |
| Industrials | 6.52% | 5.75% | +84.36 |
| Technology | 6.26% | 10.41% | +68.10 |
| Basic Materials | 4.51% | 5.72% | +15.36 |
| Utilities | 4.23% | 4.53% | +26.88 |
| Telecommunications | 3.94% | 3.83% | +14.78 |
| Real Estate | 1.05% | 0.92% | +6.44 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,319.84 | +15.36 | 4.51% |
| AIR.PA | 7 | EUR | 1,418.20 | +85.26 | 2.76% |
| CS.PA | 47 | EUR | 2,209.00 | +44.18 | 4.30% |
| CAP.PA | 15 | EUR | 1,821.00 | +25.50 | 3.54% |
| DSY.PA | 60 | EUR | 1,398.00 | +42.60 | 2.72% |
| EDP.LS | 420 | EUR | 2,176.44 | +26.88 | 4.23% |
| ENI.MI | 55 | EUR | 1,388.20 | +11.82 | 2.70% |
| EQNR.OL | 49 | NOK | 1,844.61 | +24.70 | 3.59% |
| ENX.PA | 12 | EUR | 2,131.20 | +21.60 | 4.14% |
| RACE.MI | 5 | EUR | 1,849.00 | +22.50 | 3.60% |
| G.MI | 52 | EUR | 2,335.32 | +25.48 | 4.54% |
| HEIA.AS | 29 | EUR | 2,511.40 | +48.14 | 4.88% |
| LI.PA | 14 | EUR | 542.08 | +6.44 | 1.05% |
| KPN.AS | 462 | EUR | 2,028.18 | +14.78 | 3.94% |
| OR.PA | 5 | EUR | 2,282.00 | +33.75 | 4.44% |
| ML.PA | 62 | EUR | 1,954.24 | +13.64 | 3.80% |
| PRY.MI | 18 | EUR | 1,934.10 | -0.90 | 3.76% |
| SAN.PA | 25 | EUR | 2,520.00 | +9.00 | 4.90% |
| SRG.MI | 336 | EUR | 2,083.87 | +6.72 | 4.05% |
| TTE.PA | 26 | EUR | 2,138.50 | +46.28 | 4.16% |
| UCB.BR | 7 | EUR | 2,103.50 | +14.70 | 4.09% |
| AD.AS | 25 | EUR | 882.50 | -0.50 | 1.72% |
| UNA.AS | 20 | EUR | 1,212.80 | +16.60 | 2.36% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
