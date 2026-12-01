# Project Alpha — market price study (2026-12-01)

> **Student research estimate — NOT NextWise.** Euronext verified cash close.
> 23 quantities frozen as of 2026-11-20;
> cash held at the public 2026-11-20 baseline.

## Indicative portfolio measures

- Historical NextWise NAV anchor (2026-11-20): EUR 49,322.18.
- **Indicative** NAV based on price differences since anchor: EUR 50,864.95.
- Indicative price effect since the anchor: EUR +1,542.77.
- Move from 2026-11-30 (Euronext verified cash close): EUR +288.38 (+0.570%).
- Local prices: EUR +283.76. Exchange-rate effect: EUR +4.62.
- Frozen assumed cash: EUR 8,336.86.
- Direct external equity value: EUR 42,529.44.
- External marks plus assumed cash: EUR 50,866.30.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.75%.
- Parametric 1-day 95% VaR: EUR 408.35.
- Drawdown at fixed current weights: -4.30%.
- Risk window: 252 common returns from prices dated 2025-11-27 through 2026-12-01.
- HHI on equity weights: 0.04662. HHI on NAV weights with a separate cash bucket: 0.05945.
- Diversification ratio: 2.855.
- Equity / assumed cash: 83.61% / 16.39%.
- Paris listed share of model NAV: 40.09% (internal monitor only).
- EUR/NOK: 10.6863 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| SAN.PA | +62.25 |
| EQNR.OL | +46.70 |
| PRY.MI | +36.90 |
| TTE.PA | +34.58 |
| EDP.LS | +29.40 |

| Largest negative | Indicative EUR |
|---|---:|
| AIR.PA | -21.84 |
| RACE.MI | -21.00 |
| KPN.AS | -13.86 |
| AD.AS | -3.75 |
| AI.PA | -2.88 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.94% | 0.00% | Within limits |
| Securities only | 5.90% | 37.98% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.48% | 8.84% | +118.67 |
| Financials | 12.94% | 14.54% | +34.32 |
| Consumer Discretionary | 11.83% | 15.88% | +6.05 |
| Health Care | 9.04% | 17.69% | +78.35 |
| Consumer Staples | 8.93% | 12.29% | +1.63 |
| Industrials | 6.42% | 5.44% | +15.06 |
| Technology | 6.19% | 10.17% | +22.20 |
| Basic Materials | 4.53% | 5.82% | -2.88 |
| Utilities | 4.23% | 4.56% | +29.40 |
| Telecommunications | 3.96% | 3.87% | -13.86 |
| Real Estate | 1.05% | 0.91% | -0.56 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,304.48 | -2.88 | 4.53% |
| AIR.PA | 7 | EUR | 1,332.94 | -21.84 | 2.62% |
| CS.PA | 47 | EUR | 2,164.82 | +15.04 | 4.26% |
| CAP.PA | 15 | EUR | 1,795.50 | +3.00 | 3.53% |
| DSY.PA | 60 | EUR | 1,355.40 | +19.20 | 2.66% |
| EDP.LS | 420 | EUR | 2,149.56 | +29.40 | 4.23% |
| ENI.MI | 55 | EUR | 1,376.38 | +19.25 | 2.71% |
| EQNR.OL | 49 | NOK | 1,819.91 | +46.70 | 3.58% |
| ENX.PA | 12 | EUR | 2,109.60 | +12.00 | 4.15% |
| RACE.MI | 5 | EUR | 1,826.50 | -21.00 | 3.59% |
| G.MI | 52 | EUR | 2,309.84 | +7.28 | 4.54% |
| HEIA.AS | 29 | EUR | 2,463.26 | +6.38 | 4.84% |
| LI.PA | 14 | EUR | 535.64 | -0.56 | 1.05% |
| KPN.AS | 462 | EUR | 2,013.40 | -13.86 | 3.96% |
| OR.PA | 5 | EUR | 2,248.25 | +17.75 | 4.42% |
| ML.PA | 62 | EUR | 1,940.60 | +9.30 | 3.82% |
| PRY.MI | 18 | EUR | 1,935.00 | +36.90 | 3.80% |
| SAN.PA | 25 | EUR | 2,511.00 | +62.25 | 4.94% |
| SRG.MI | 336 | EUR | 2,077.15 | +18.14 | 4.08% |
| TTE.PA | 26 | EUR | 2,092.22 | +34.58 | 4.11% |
| UCB.BR | 7 | EUR | 2,088.80 | +16.10 | 4.11% |
| AD.AS | 25 | EUR | 883.00 | -3.75 | 1.74% |
| UNA.AS | 20 | EUR | 1,196.20 | -1.00 | 2.35% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
