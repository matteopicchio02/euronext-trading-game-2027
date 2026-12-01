# Project Alpha — market price study (2026-12-01)

> **Student research estimate — NOT NextWise.** Public Yahoo daily prices,
> 23 quantities frozen as of 2026-11-20;
> cash held constant. Not a brokerage account feed or automated order system.

## Indicative portfolio measures

- Latest official **dated** NextWise NAV anchor: EUR 49,322.18.
- **Indicative** NAV based on price differences since anchor: EUR 50,840.01.
- Indicative price effect since the anchor: EUR +1,517.83.
- Price effect over the latest common trading session: EUR +265.25.
- Frozen assumed cash: EUR 8,336.86.
- Yahoo direct NAV cross-check: EUR 50,841.73.
- Baseline Yahoo-versus-NextWise difference: EUR +1.72.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.74%.
- Parametric 1-day 95% VaR: EUR 407.90.
- HHI (normalized equity weights): 0.04659.
- Diversification ratio: 2.850.
- Equity / cash on Yahoo mark basis: 83.60% / 16.40%.
- Paris listed share of model NAV: 40.02% (internal monitor only).
- EUR/NOK: 10.6955 NOK per EUR.

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| UCB.BR | +36.40 |
| PRY.MI | +27.90 |
| EDP.LS | +23.52 |
| G.MI | +21.84 |
| TTE.PA | +21.58 |

| Largest negative | Indicative EUR |
|---|---:|
| KPN.AS | -9.70 |
| OR.PA | -2.00 |
| LI.PA | -1.40 |
| DSY.PA | -1.20 |
| UNA.AS | -0.80 |

## All holdings — external Yahoo marks

| Ticker | Qty | Currency | Yahoo mark EUR | Day change EUR | Weight % |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,312.16 | +4.80 | 4.55 |
| AIR.PA | 7 | EUR | 1,362.97 | +8.19 | 2.68 |
| CS.PA | 47 | EUR | 2,164.35 | +14.57 | 4.26 |
| CAP.PA | 15 | EUR | 1,809.75 | +17.25 | 3.56 |
| DSY.PA | 60 | EUR | 1,335.00 | -1.20 | 2.63 |
| EDP.LS | 420 | EUR | 2,143.68 | +23.52 | 4.22 |
| ENI.MI | 55 | EUR | 1,365.65 | +8.53 | 2.69 |
| EQNR.OL | 49 | NOK | 1,792.24 | +20.46 | 3.53 |
| ENX.PA | 12 | EUR | 2,112.00 | +14.40 | 4.15 |
| RACE.MI | 5 | EUR | 1,851.25 | +3.75 | 3.64 |
| G.MI | 52 | EUR | 2,324.40 | +21.84 | 4.57 |
| HEIA.AS | 29 | EUR | 2,462.68 | +5.80 | 4.84 |
| LI.PA | 14 | EUR | 534.80 | -1.40 | 1.05 |
| KPN.AS | 462 | EUR | 2,017.55 | -9.70 | 3.97 |
| OR.PA | 5 | EUR | 2,228.50 | -2.00 | 4.38 |
| ML.PA | 62 | EUR | 1,940.60 | +9.30 | 3.82 |
| PRY.MI | 18 | EUR | 1,926.00 | +27.90 | 3.79 |
| SAN.PA | 25 | EUR | 2,469.00 | +20.25 | 4.86 |
| SRG.MI | 336 | EUR | 2,077.82 | +18.82 | 4.09 |
| TTE.PA | 26 | EUR | 2,079.22 | +21.58 | 4.09 |
| UCB.BR | 7 | EUR | 2,109.10 | +36.40 | 4.15 |
| AD.AS | 25 | EUR | 889.75 | +3.00 | 1.75 |
| UNA.AS | 20 | EUR | 1,196.40 | -0.80 | 2.35 |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
