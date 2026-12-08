# Project Alpha 2027

### My first quantitative portfolio research project

Hi! I'm an MSc student in **Financial Risk and Data Analysis at Sapienza University of Rome**. I'm interested in financial markets, portfolio management and risk analytics, and I'm using the **Euronext Trading Game 2026–2027** as an opportunity to learn by building something practical.

I started this repository to bring together the topics I'm studying at university — statistics, financial mathematics, Python and risk management — and apply them to a **virtual €50,000 portfolio**. The aim is to develop a repeatable research process, understand my decisions and improve the code as I learn.

This is an **ongoing student project**, not a professional investment strategy or a claim of trading expertise.

## What I'm working on

Rather than selecting stocks only on intuition, I'm trying to answer a few questions with data:

- **Portfolio construction:** How can I diversify across companies and sectors without simply increasing the number of holdings?
- **Risk measurement:** What can volatility, Value at Risk (VaR), concentration measures and correlations tell me about potential losses?
- **Investment research:** How can I compare companies using momentum, fundamentals, valuation assumptions and upcoming earnings?
- **Tracking decisions:** Can I document each idea, compare it with what actually happened and learn from mistakes?
- **Python workflow:** How can notebooks, small reusable modules, tests and GitHub Actions help make the analysis easier to reproduce?

I don't have final answers to these questions. The repository records what I've tried so far, including assumptions, errors, and things I still need to validate.

## What I've built so far

[Repository map and publication status](docs/REPOSITORY_STATUS.md) · [Latest public close notebook](notebooks/05_latest_public_close.ipynb) · [Scripts and test commands](scripts/README.md)

| Part of the project | What it does | Current stage |
|---|---|---|
| [Jupyter notebooks](notebooks/README.md) | Explore market data, factor screening, portfolio weights and risk measures | Early experiments; mostly historical November data |
| [Python code](src/alpha/) | Calculate portfolio metrics, run simplified optimisation and compare scenarios | Working research prototype, not a production system |
| [Tests](tests/) | Check calculations, inputs and reconciliation of portfolio records | Automated regression tests |
| [Research notes](docs/README.md) | Explain assumptions, investment ideas and decisions | Updated as the game progresses |
| [Data and snapshots](data/README.md) | Identify the active inputs and dated account records | The public closing report now uses the dated active ledger selected by configuration |
| [GitHub Actions](.github/workflows/) | Run tests and scheduled research checks on public price data | Market watch and candidate review run after the close. The historical account workflow is gated |

### Latest market close

The [latest market report](reports/market_watch/latest.md) values all 23 recorded holdings and shows the previous common session, local-price and exchange-rate contributions, concentration, sector attribution and historical risk. The [1 December 2026 close](reports/market_watch/2026-12-01.md) uses verified Euronext closes and ECB reference FX. The external portfolio estimate uses the public cash assumption specified by the active configuration.

The latest published NextWise profile observation in this repository is dated **23 November 2026 at 10:15 CET**. It shows a portfolio value of **€49,334.92** and cumulative performance of **−1.67%**. The profile did not show cash, holdings or execution details. [Profile observation](reports/snapshots/NEXTWISE_PROFILE_2026-11-23_1015.md) · [Historical account observations](data/nextwise_nav_snapshots.csv).

### A portfolio example from the Trading Game

The competition is played with **virtual money**. My starting allocation was **€50,000**, and the game runs from **5 October 2026 to 9 April 2027**.

The historical public account reconciliation for the November quantity ledger is dated **20 November 2026 at 18:05 CET**.

| NextWise account measure | Last documented value |
|---|---:|
| Total portfolio value | **€49,322.18** |
| Equity value | €40,985.32 |
| Cash | €8,336.86 |
| Cash allocation | 16.90% |

I have recorded **23 holdings** after three user-confirmed virtual transactions on 20 November: selling 30 Dassault Systèmes shares at €22.75, and buying Ahold Delhaize and Unilever. The **individual execution prices of the two purchases are not yet confirmed** in the records, so I do not invent them.

These are **dated observations, not today's live balance or an independently verified trading track record**.

If you're interested in the details:
- [Post-trade quantities](data/positions_after_buys_2026-11-20.csv) — holdings count and quantities, without made-up current prices
- [Transaction notes](data/trade_events_2026-11-20.csv) — what has and has not been confirmed
- [Account reconciliation](reports/snapshots/EXECUTED_BUYS_2026-11-20_1805.md) — why cash movements and stock returns must be treated separately

## Automated market-price follow-up (23 holdings)

The **read-only market watch** values the 23 recorded quantities at public market closes. It prefers verified exchange closes for archived sessions and uses Yahoo Finance for the daily panel and adjusted price history, with ECB reference rates for EUR/NOK.

The [Market Watch workflow](.github/workflows/market_watch_23.yml) runs after European trading closes on weekdays. The [published reports](reports/market_watch/) include the closing-price date and source. Same-day runs before 18:00 in Rome and incomplete price or FX panels stop the calculation.

**What does not update itself:** actual NextWise orders, fill prices, dividends and cash changes. I still need to add confirmed account events to the position ledger when they happen. The older **21-name daily NAV monitor stays paused** because its quantities are obsolete; it has not been silently replaced with fictitious per-stock platform valuations.

[Portfolio performance chart through 7 December 2026](reports/market_watch/performance_2026-12-07.svg) · [Chart data](reports/market_watch/performance_2026-12-07.csv).

[How the price monitor works and how to run it](docs/monitoring/MARKET_WATCH_23.md).



**8 December 2026:** [confirmed rotation](reports/research/REBALANCE_2026-12-08.md) updated the [active quantity ledger](data/positions_after_rebalance_2026-12-08.csv). The [first complete close on the revised ledger](reports/market_watch/2026-12-08.md) includes a [price and FX attribution chart](reports/market_watch/attribution_2026-12-08.svg). Public cash is a modelling assumption, not the latest private account balance. [Synchronization status](reports/repository_sync/latest.md).
