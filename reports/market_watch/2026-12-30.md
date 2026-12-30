# Project Alpha — market price study (2026-12-30)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 24 quantities frozen as of 2026-12-29;
> cash held at the public 2026-12-29 baseline.

## Prices, FX and comparable benchmark

![Fixed-quantity price and FX attribution for 30 December](attribution_2026-12-30.svg)

All 24 holdings and both configured price reviews cover the completed common session of the seven held exchanges. Yahoo terminal quotes were dated 30 December at the respective closing times (see JSON), and the previous common session was 29 December. ECB reference FX was 10.6225 NOK/EUR on 30 December and 10.6435 on 29 December. The 29 December ledger is unchanged. The price and FX change uses the same documented quantities at both closes and public modelling cash; it is not the platform's realised or official P&L. No account flows, fees or dividend credits enter this attribution.

The STOXX Europe 600 price index (Yahoo `^STOXX`, EUR) moved +0.156% from 29 to 30 December; scaled to the starting equity share of this fixed-quantity model with zero cash return, +0.130%. Reuters and Stuttgart exchange data independently report the 663.04 close. The iShares STOXX Europe 600 ETF in EUR (`EXSA.DE`) moved -0.015% (-0.013% at matched equity exposure), but Xetra's year-end session closed early (14:05 terminal mark, versus 16:29–17:39 for held equities); it is an asynchronous secondary reference, not the principal comparison. Both comparisons exclude distributions. Terminal quote times and reference levels are recorded in the JSON.

Primary/second-source spot checks for [Prysmian](https://www.borsaitaliana.it/borsa/azioni/dati-completi.html?isin=IT0004176001&lang=it) (EUR 105.50), [Capgemini](https://live.euronext.com/it/product/equities/FR0000125338-XPAR) (EUR 131.80), [EDP](https://live.euronext.com/nl/product/equities/PTEDP0AM0009-XLIS/market-information) (EUR 5.044) and [Equinor](https://uk.marketscreener.com/quote/stock/EQUINOR-ASA-1413290/quotes/) (NOK 395.10 on Oslo) corroborate the vendor marks. Dublin's Kingspan is EUR 92.60 (terminal Yahoo close 17:30 CET); the public Euronext page consulted still showed the 29 December close.

[Official Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) · [ECB 30 December and previous rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.en.html) · [Deutsche Börse year-end trading hours](https://www.cashmarket.deutsche-boerse.com/resource/blob/5673886/22764993c4b1617c5f465186066344e6/data/Final%20trading%20session%202026.pdf) · [STOXX Europe 600 close](https://www.boerse-stuttgart.de/en/products/indices/965820-stoxx-europe-600). 31 December is not a common session (Milan and Oslo closed); retain 30 December as the latest common close through the holidays.

## Indicative portfolio measures

- Public close reference: EUR 51,837.82; no official account anchor.
- Model cash basis: Historical public model cash EUR 8465.38 plus EUR 23.40 confirmed 29 December net gross flows; excludes fees and private account adjustments/dividend credits.
- Close-to-close attribution holds the documented quantities fixed.
- Indicative price effect since the anchor: EUR +88.20.
- Move from 2026-12-29 (Yahoo Finance daily Close): EUR +88.20 (+0.170%).
- Local prices: EUR +84.61. Exchange-rate effect: EUR +3.60.
- Frozen assumed cash: EUR 8,488.78.
- Direct external equity value: EUR 43,437.24.
- External marks plus assumed cash: EUR 51,926.02.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.81%.
- Parametric 1-day 95% VaR: EUR 420.29.
- Drawdown at fixed current weights: -4.29%.
- Risk window: 252 common returns from prices dated 2025-12-22 through 2026-12-30.
- HHI on equity weights: 0.04369. HHI on NAV weights with a separate cash bucket: 0.05730.
- Diversification ratio: 2.869.
- Equity / assumed cash: 83.65% / 16.35%.
- Paris listed share of model NAV: 39.35% (internal monitor only).
- EUR/NOK: 10.6225 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| CAP.PA | +15.00 |
| RACE.MI | +12.75 |
| AD.AS | +9.99 |
| UCB.BR | +9.00 |
| DSY.PA | +9.00 |

| Largest negative | Indicative EUR |
|---|---:|
| PRY.MI | -15.30 |
| LI.PA | -6.96 |
| ENX.PA | -6.00 |
| EQNR.OL | -2.39 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.84% | 0.00% | Within limits |
| Securities only | 5.79% | 26.61% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.11% | 9.34% | +11.30 |
| Financials | 12.49% | 14.95% | +1.80 |
| Consumer Discretionary | 10.40% | 13.99% | +24.95 |
| Consumer Staples | 8.74% | 11.13% | +15.23 |
| Health Care | 8.33% | 15.01% | +10.50 |
| Industrials | 8.09% | 7.20% | -8.40 |
| Technology | 6.58% | 12.27% | +24.00 |
| Basic Materials | 4.31% | 5.59% | +5.28 |
| Telecommunications | 4.31% | 3.97% | +4.62 |
| Utilities | 4.08% | 4.53% | +5.88 |
| Real Estate | 2.23% | 2.02% | -6.96 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,237.28 | +5.28 | 4.31% |
| AIR.PA | 7 | EUR | 1,466.85 | +4.20 | 2.82% |
| CS.PA | 39 | EUR | 1,914.12 | +4.68 | 3.69% |
| CAP.PA | 15 | EUR | 1,977.00 | +15.00 | 3.81% |
| DSY.PA | 60 | EUR | 1,438.20 | +9.00 | 2.77% |
| EDP.LS | 420 | EUR | 2,118.48 | +5.88 | 4.08% |
| ENI.MI | 55 | EUR | 1,380.50 | +1.10 | 2.66% |
| EQNR.OL | 49 | NOK | 1,822.54 | -2.39 | 3.51% |
| ENX.PA | 12 | EUR | 2,173.20 | -6.00 | 4.19% |
| RACE.MI | 5 | EUR | 1,943.75 | +12.75 | 3.74% |
| G.MI | 52 | EUR | 2,398.76 | +3.12 | 4.62% |
| HEIA.AS | 18 | EUR | 1,471.32 | +2.16 | 2.83% |
| LI.PA | 29 | EUR | 1,155.36 | -6.96 | 2.23% |
| KPN.AS | 462 | EUR | 2,236.54 | +4.62 | 4.31% |
| OR.PA | 4 | EUR | 1,814.00 | +8.20 | 3.49% |
| ML.PA | 50 | EUR | 1,644.50 | +4.00 | 3.17% |
| PRY.MI | 18 | EUR | 1,899.00 | -15.30 | 3.66% |
| SAN.PA | 25 | EUR | 2,514.00 | +1.50 | 4.84% |
| SRG.MI | 336 | EUR | 2,023.39 | +7.39 | 3.90% |
| TTE.PA | 26 | EUR | 2,097.94 | +5.20 | 4.04% |
| UCB.BR | 6 | EUR | 1,809.00 | +9.00 | 3.48% |
| AD.AS | 37 | EUR | 1,350.87 | +9.99 | 2.60% |
| UNA.AS | 28 | EUR | 1,717.24 | +3.08 | 3.31% |
| KRX.IR | 9 | EUR | 833.40 | +2.70 | 1.60% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Do not infer missing historical acquisition prices from market closes or later confirmed fills.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
