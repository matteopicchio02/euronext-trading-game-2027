# Project Alpha — market price study (2026-12-22)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 24 quantities frozen as of 2026-12-22;
> cash held at the public 2026-12-22 baseline.

## Prices, FX and comparable benchmark

![Fixed-quantity price and FX attribution for 22 December](attribution_2026-12-22.svg)

All 24 holdings and both configured price reviews cover the completed common session of the seven held exchanges. Terminal Yahoo quote times (Rome) and the official dated ECB reference FX were checked separately. Both closes use the **new** quantities and public model cash; this is a frozen post-trade allocation comparison, **not actual execution-day P&L**. The pre-anchor verified exchange panel lacks Kingspan; prior prices for this comparison and historical adjusted risk are from the homogeneous vendor panel.

The STOXX Europe 600 price index (Yahoo `^STOXX`, EUR) moved +0.532% from 21 to 22 December; scaled to the starting equity share of this fixed-quantity model with zero cash return, +0.443%. The iShares STOXX Europe 600 ETF in EUR (`EXSA.DE`) moved +0.530% (+0.442% at matched equity exposure); the 21 December ETF close comes from the archived report because the latest vendor download omits that bar. These price-only comparisons exclude distributions.

### Same-close execution counterfactual

At identical 22 December closing marks and reference FX, the prior allocation and its public cash assumption value to EUR 51,232.08. The executed allocation, including the documented gross cash change of EUR +119.75, values to EUR 51,236.61. Difference EUR +4.53, before costs or private account adjustments. This is a separate accounting comparison, not a claim about official account returns or future performance. [Confirmed execution record](../research/REBALANCE_2026-12-22.md).

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates, 22 December](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261222.pdf).

## Indicative portfolio measures

- Public close reference: EUR 51,236.61; no official account anchor.
- Model cash basis: Historical public model cash EUR 8345.63 plus EUR 119.75 confirmed 22 December net gross flows; excludes private account adjustments/dividend credits.
- Trade-date close-to-close attribution holds the new quantities fixed: not actual execution-day P&L.
- Indicative price effect since the anchor: EUR +0.00.
- Move from 2026-12-21 (Yahoo Finance daily Close): EUR +332.33 (+0.653%).
- Local prices: EUR +324.85. Exchange-rate effect: EUR +7.48.
- Frozen assumed cash: EUR 8,465.38.
- Direct external equity value: EUR 42,771.23.
- External marks plus assumed cash: EUR 51,236.61.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.81%.
- Parametric 1-day 95% VaR: EUR 414.55.
- Drawdown at fixed current weights: -4.25%.
- Risk window: 252 common returns from prices dated 2025-12-17 through 2026-12-22.
- HHI on equity weights: 0.04425. HHI on NAV weights with a separate cash bucket: 0.05814.
- Diversification ratio: 2.841.
- Equity / assumed cash: 83.48% / 16.52%.
- Paris listed share of model NAV: 39.99% (internal monitor only).
- EUR/NOK: 10.6090 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| SAN.PA | +42.00 |
| CS.PA | +39.48 |
| ENX.PA | +38.40 |
| EQNR.OL | +37.84 |
| RACE.MI | +34.50 |

| Largest negative | Indicative EUR |
|---|---:|
| PRY.MI | -31.50 |
| DSY.PA | -16.80 |
| EDP.LS | -4.20 |
| KRX.IR | -3.75 |
| CAP.PA | -3.00 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.85% | 0.00% | Within limits |
| Securities only | 5.80% | 31.90% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.03% | 9.46% | +88.89 |
| Financials | 13.18% | 15.94% | +100.76 |
| Consumer Discretionary | 10.46% | 14.06% | +52.60 |
| Consumer Staples | 8.80% | 11.38% | +34.59 |
| Health Care | 8.29% | 15.00% | +68.40 |
| Industrials | 7.33% | 6.06% | -34.20 |
| Technology | 6.47% | 11.98% | -19.80 |
| Basic Materials | 4.31% | 5.55% | +21.60 |
| Telecommunications | 4.30% | 4.01% | +20.79 |
| Utilities | 4.08% | 4.50% | -4.20 |
| Real Estate | 2.23% | 2.04% | +2.90 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,208.72 | +21.60 | 4.31% |
| AIR.PA | 7 | EUR | 1,451.80 | +1.05 | 2.83% |
| CS.PA | 47 | EUR | 2,257.88 | +39.48 | 4.41% |
| CAP.PA | 15 | EUR | 1,911.75 | -3.00 | 3.73% |
| DSY.PA | 60 | EUR | 1,401.60 | -16.80 | 2.74% |
| EDP.LS | 420 | EUR | 2,091.60 | -4.20 | 4.08% |
| ENI.MI | 55 | EUR | 1,349.15 | +21.45 | 2.63% |
| EQNR.OL | 49 | NOK | 1,791.14 | +37.84 | 3.50% |
| ENX.PA | 12 | EUR | 2,140.80 | +38.40 | 4.18% |
| RACE.MI | 5 | EUR | 1,919.50 | +34.50 | 3.75% |
| G.MI | 52 | EUR | 2,354.04 | +22.88 | 4.59% |
| HEIA.AS | 18 | EUR | 1,478.88 | +6.12 | 2.89% |
| LI.PA | 29 | EUR | 1,144.92 | +2.90 | 2.23% |
| KPN.AS | 462 | EUR | 2,200.97 | +20.79 | 4.30% |
| OR.PA | 4 | EUR | 1,800.60 | -2.40 | 3.51% |
| ML.PA | 50 | EUR | 1,637.00 | +20.50 | 3.19% |
| PRY.MI | 18 | EUR | 1,856.70 | -31.50 | 3.62% |
| SAN.PA | 25 | EUR | 2,482.50 | +42.00 | 4.85% |
| SRG.MI | 336 | EUR | 1,999.87 | +6.72 | 3.90% |
| TTE.PA | 26 | EUR | 2,049.58 | +22.88 | 4.00% |
| UCB.BR | 6 | EUR | 1,762.80 | +26.40 | 3.44% |
| AD.AS | 37 | EUR | 1,330.89 | +9.99 | 2.60% |
| UNA.AS | 28 | EUR | 1,699.04 | +18.48 | 3.32% |
| KRX.IR | 5 | EUR | 449.50 | -3.75 | 0.88% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Do not infer missing historical acquisition prices from market closes or later confirmed fills.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
