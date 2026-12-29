# Project Alpha — market price study (2026-12-29)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 24 quantities frozen as of 2026-12-29;
> cash held at the public 2026-12-29 baseline.

## Prices, FX and comparable benchmark

![Fixed-quantity price and FX attribution for 29 December](attribution_2026-12-29.svg)

All 24 holdings and both configured price reviews cover the completed common session of the seven held exchanges. Yahoo terminal quotes were dated 29 December at the respective closing times (see JSON), and the previous common session was 23 December: 24 December was not common, 25 December was closed and Dublin was closed on 28 December. ECB reference FX was 10.6435 NOK/EUR on 29 December and 10.6250 on 23 December. The market-value calculation uses the documented **29 December post-trade quantities at both closes** and the public cash convention; the change is a counterfactual, not actual execution-day P&L. No account cash flows, fees or dividend credits enter this attribution.

The STOXX Europe 600 price index (Yahoo `^STOXX`, EUR) moved +0.752% from 23 to 29 December; scaled to the starting equity share of this fixed-quantity model with zero cash return, +0.628%. The iShares STOXX Europe 600 ETF in EUR (`EXSA.DE`) moved +0.707% (+0.590% at matched equity exposure). Both price-only comparisons exclude distributions. Terminal quote times and the reference levels are recorded in the accompanying JSON. The primary-source spot checks for [AXA](https://live.euronext.com/en/product/equities/FR0000120628-XPAR) (EUR 48.96) and [Equinor](https://live.euronext.com/fr/markets/oslo/equities/list?page=0) (NOK 396.40) agreed with the 29 December vendor quotes; the [Kingspan dated vendor history](https://finance.yahoo.com/quote/KRX.IR/history/) confirms its EUR 92.30 close.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB reference rates, 29 December](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261229.pdf) · [ECB reference rates, 23 December](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261223.pdf).

## Indicative portfolio measures

- Public close reference: EUR 51,837.82; no official account anchor.
- Model cash basis: Historical public model cash EUR 8465.38 plus EUR 23.40 confirmed 29 December net gross flows; excludes fees and private account adjustments/dividend credits.
- Trade-date close-to-close attribution holds the new quantities fixed: not actual execution-day P&L.
- Indicative price effect since the anchor: EUR +0.00.
- Move from 2026-12-23 (Yahoo Finance daily Close): EUR +234.23 (+0.454%).
- Local prices: EUR +237.41. Exchange-rate effect: EUR -3.18.
- Frozen assumed cash: EUR 8,488.78.
- Direct external equity value: EUR 43,349.04.
- External marks plus assumed cash: EUR 51,837.82.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.81%.
- Parametric 1-day 95% VaR: EUR 419.42.
- Drawdown at fixed current weights: -4.28%.
- Risk window: 252 common returns from prices dated 2025-12-19 through 2026-12-29.
- HHI on equity weights: 0.04369. HHI on NAV weights with a separate cash bucket: 0.05737.
- Diversification ratio: 2.870.
- Equity / assumed cash: 83.62% / 16.38%.
- Paris listed share of model NAV: 39.33% (internal monitor only).
- EUR/NOK: 10.6435 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| EQNR.OL | +53.55 |
| TTE.PA | +37.96 |
| ENI.MI | +33.55 |
| CAP.PA | +27.75 |
| PRY.MI | +23.40 |

| Largest negative | Indicative EUR |
|---|---:|
| HEIA.AS | -15.84 |
| AIR.PA | -9.80 |
| OR.PA | -9.20 |
| SRG.MI | -8.74 |
| ML.PA | -6.50 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.85% | 0.00% | Within limits |
| Securities only | 5.80% | 26.65% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.11% | 9.39% | +116.32 |
| Financials | 12.51% | 14.97% | +45.46 |
| Consumer Discretionary | 10.37% | 13.97% | -11.45 |
| Consumer Staples | 8.73% | 11.12% | -16.59 |
| Health Care | 8.32% | 15.02% | +2.60 |
| Industrials | 8.12% | 7.26% | +16.75 |
| Technology | 6.54% | 12.16% | +49.35 |
| Basic Materials | 4.31% | 5.58% | +13.44 |
| Telecommunications | 4.31% | 3.97% | +6.93 |
| Utilities | 4.08% | 4.54% | +5.04 |
| Real Estate | 2.24% | 2.03% | +6.38 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,232.00 | +13.44 | 4.31% |
| AIR.PA | 7 | EUR | 1,462.65 | -9.80 | 2.82% |
| CS.PA | 39 | EUR | 1,909.44 | +17.94 | 3.68% |
| CAP.PA | 15 | EUR | 1,962.00 | +27.75 | 3.78% |
| DSY.PA | 60 | EUR | 1,429.20 | +21.60 | 2.76% |
| EDP.LS | 420 | EUR | 2,112.60 | +5.04 | 4.08% |
| ENI.MI | 55 | EUR | 1,379.40 | +33.55 | 2.66% |
| EQNR.OL | 49 | NOK | 1,824.93 | +53.55 | 3.52% |
| ENX.PA | 12 | EUR | 2,179.20 | +19.20 | 4.20% |
| RACE.MI | 5 | EUR | 1,931.00 | +4.25 | 3.73% |
| G.MI | 52 | EUR | 2,395.64 | +8.32 | 4.62% |
| HEIA.AS | 18 | EUR | 1,469.16 | -15.84 | 2.83% |
| LI.PA | 29 | EUR | 1,162.32 | +6.38 | 2.24% |
| KPN.AS | 462 | EUR | 2,231.92 | +6.93 | 4.31% |
| OR.PA | 4 | EUR | 1,805.80 | -9.20 | 3.48% |
| ML.PA | 50 | EUR | 1,640.50 | -6.50 | 3.16% |
| PRY.MI | 18 | EUR | 1,914.30 | +23.40 | 3.69% |
| SAN.PA | 25 | EUR | 2,512.50 | -4.00 | 4.85% |
| SRG.MI | 336 | EUR | 2,016.00 | -8.74 | 3.89% |
| TTE.PA | 26 | EUR | 2,092.74 | +37.96 | 4.04% |
| UCB.BR | 6 | EUR | 1,800.00 | +6.60 | 3.47% |
| AD.AS | 37 | EUR | 1,340.88 | +0.37 | 2.59% |
| UNA.AS | 28 | EUR | 1,714.16 | -1.12 | 3.31% |
| KRX.IR | 9 | EUR | 830.70 | +3.15 | 1.60% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Do not infer missing historical acquisition prices from market closes or later confirmed fills.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
