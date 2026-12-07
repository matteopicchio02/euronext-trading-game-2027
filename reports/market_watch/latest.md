# Project Alpha — market price study (2026-12-07)

> **Student research estimate — NOT NextWise.** Yahoo Finance daily Close.
> 23 quantities frozen as of 2026-11-20;
> cash held at the public 2026-11-20 baseline.

## Andamento del portafoglio

![Project Alpha: portafoglio e benchmark a pari esposizione azionaria](performance_2026-12-07.svg)

[Serie del grafico](performance_2026-12-07.csv). L'indice parte da 100 il 20 novembre a fine seduta. Usa le 23 quantità documentate e la cassa di partenza del modello. Include i dividendi lordi registrati da Yahoo Finance alla data di stacco, senza reinvestirli. Il riferimento usa i prezzi rettificati dell'iShares STOXX Europe 600 UCITS ETF in EUR (EXSA.DE) e la quota azionaria iniziale del modello. Il resto resta in cassa.

## Seduta e dividendi

- Tutte le 23 quotazioni sono datate 7 dicembre. Il valore giornaliero è stato confrontato con il dato del fornitore dopo l'asta di chiusura. Cambio BCE **10.7440 NOK per EUR**.
- Il movimento prezzi e cambio è **€+60.28**. Con **€25.30** di dividendo straordinario lordo Eni allo stacco, il movimento economico stimato è **€+85.58 (+0.166%)**. Il dividendo ha data di stacco 7 dicembre e pagamento 9 dicembre. Il valore stimato della seduta riportato sotto usa la cassa invariata del modello.
- Il confronto giornaliero con l'ETF, adeguato alla quota azionaria iniziale della seduta, è **-0.308%**.

[Calendario Euronext](https://www.euronext.com/en/trading/trading-hours-holidays) · [Cambio BCE](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-nok.it.html) · [Dividendo Eni](https://www.eni.com/it-IT/investitori/remunerazione-azionisti/dividendo.html)

## Indicative portfolio measures

- Historical NextWise NAV anchor (2026-11-20): EUR 49,322.18.
- **Indicative** NAV based on price differences since anchor: EUR 51,632.54.
- Indicative price effect since the anchor: EUR +2,310.36.
- Move from 2026-12-04 (Yahoo Finance daily Close): EUR +60.28 (+0.117%).
- Local prices: EUR +59.53. Exchange-rate effect: EUR +0.75.
- Frozen assumed cash: EUR 8,336.86.
- Direct external equity value: EUR 43,297.03.
- External marks plus assumed cash: EUR 51,633.89.

## Historical risk analysis — model outputs only

- Annualized volatility: 7.86%.
- Parametric 1-day 95% VaR: EUR 420.66.
- Drawdown at fixed current weights: -4.41%.
- Risk window: 252 common returns from prices dated 2025-12-03 through 2026-12-07.
- HHI on equity weights: 0.04656. HHI on NAV weights with a separate cash bucket: 0.05881.
- Diversification ratio: 2.825.
- Equity / assumed cash: 83.85% / 16.15%.
- Paris listed share of model NAV: 40.39% (internal monitor only).
- EUR/NOK: 10.7440 NOK per EUR (ECB EUR/NOK reference rate).

## Biggest one-session contributions — not trades

| Largest positive | Indicative EUR |
|---|---:|
| CS.PA | +35.72 |
| ENX.PA | +21.60 |
| EQNR.OL | +18.99 |
| RACE.MI | +18.50 |
| G.MI | +17.68 |

| Largest negative | Indicative EUR |
|---|---:|
| PRY.MI | -40.50 |
| CAP.PA | -27.00 |
| UCB.BR | -23.80 |
| SRG.MI | -17.47 |
| AIR.PA | -16.73 |

## Concentration and sector attribution

| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |
|---|---:|---:|---|
| Securities + cash | 4.94% | 0.00% | Within limits |
| Securities only | 5.90% | 37.93% | Within limits |

Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.

| Sector | NAV weight | Risk contribution | Day move EUR |
|---|---:|---:|---:|
| Energy | 14.22% | 8.17% | -1.16 |
| Financials | 12.93% | 14.58% | +75.00 |
| Consumer Discretionary | 12.06% | 16.37% | +23.36 |
| Consumer Staples | 9.09% | 12.61% | +39.45 |
| Health Care | 8.96% | 17.30% | -39.05 |
| Technology | 6.40% | 10.87% | -21.00 |
| Industrials | 6.34% | 5.08% | -57.23 |
| Basic Materials | 4.53% | 5.70% | +8.88 |
| Utilities | 4.23% | 4.45% | +9.24 |
| Telecommunications | 4.01% | 3.94% | +16.63 |
| Real Estate | 1.08% | 0.94% | +6.16 |

## All holdings

| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |
|---|---:|---|---:|---:|---:|
| AI.PA | 12 | EUR | 2,340.00 | +8.88 | 4.53% |
| AIR.PA | 7 | EUR | 1,389.22 | -16.73 | 2.69% |
| CS.PA | 47 | EUR | 2,216.05 | +35.72 | 4.29% |
| CAP.PA | 15 | EUR | 1,890.75 | -27.00 | 3.66% |
| DSY.PA | 60 | EUR | 1,411.80 | +6.00 | 2.73% |
| EDP.LS | 420 | EUR | 2,186.52 | +9.24 | 4.23% |
| ENI.MI | 55 | EUR | 1,347.77 | -15.68 | 2.61% |
| EQNR.OL | 49 | NOK | 1,800.10 | +18.99 | 3.49% |
| ENX.PA | 12 | EUR | 2,134.80 | +21.60 | 4.13% |
| RACE.MI | 5 | EUR | 1,895.50 | +18.50 | 3.67% |
| G.MI | 52 | EUR | 2,327.52 | +17.68 | 4.51% |
| HEIA.AS | 29 | EUR | 2,553.16 | +17.40 | 4.94% |
| LI.PA | 14 | EUR | 557.76 | +6.16 | 1.08% |
| KPN.AS | 462 | EUR | 2,072.07 | +16.63 | 4.01% |
| OR.PA | 5 | EUR | 2,322.50 | +3.00 | 4.50% |
| ML.PA | 62 | EUR | 2,010.04 | +1.86 | 3.89% |
| PRY.MI | 18 | EUR | 1,882.80 | -40.50 | 3.65% |
| SAN.PA | 25 | EUR | 2,475.50 | -15.25 | 4.79% |
| SRG.MI | 336 | EUR | 2,085.22 | -17.47 | 4.04% |
| TTE.PA | 26 | EUR | 2,107.30 | +13.00 | 4.08% |
| UCB.BR | 7 | EUR | 2,149.00 | -23.80 | 4.16% |
| AD.AS | 25 | EUR | 903.25 | +11.25 | 1.75% |
| UNA.AS | 20 | EUR | 1,238.40 | +10.80 | 2.40% |

## Limitations and next research tasks

- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.
- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.
- The anchored estimate does not create official position-level acquisition P&L.
- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.
- Review individual execution prices for Ahold and Unilever when available; do not invent them.
- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.
- If actual quantities or cash change, update the dated ledger and monitor configuration first.
- This code does **not** place, cancel, or modify virtual orders.
