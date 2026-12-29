# Repository status

The latest complete public snapshot is in [Market Watch](../reports/market_watch/latest.md). Its JSON records the session, price source, generation time in Rome, position date and cash assumption separately. The [candidate report](../reports/watchlist/latest.md) is a price review. Confirmed share changes are recorded in the [active execution ledger](../data/trade_events_2026-12-29.csv).

## Folder guide

| Area | How to read or use it |
|---|---|
| [Data](../data/) | The [data index](../data/README.md) identifies the inputs used by the monitors, dated NextWise observations and historical fixtures. |
| [Docs](./) | [Documentation index](README.md) for the public methodology, operating procedures and research record. |
| [Governance](governance/) | [Rules and evidence](governance/RULES_VERIFIED.md) and [historical timeline](governance/PROJECT_TIMELINE_2026.md). Dated proposals record the information available at the time. The executed quantities are in the data ledger. |
| [Methodology](methodology/) | [Methods](methodology/METHODOLOGY.md), [field definitions](methodology/DATA_DICTIONARY.md) and [validation limits](methodology/RESEARCH_DESIGN.md). |
| [Monitoring](monitoring/) | [Current market watch](monitoring/MARKET_WATCH_23.md) and [historical account monitor](monitoring/DAILY_MONITOR.md). |
| [Templates](templates/) | Blank [investment memo](templates/INVESTMENT_MEMO_TEMPLATE.md), [decision log](templates/DECISION_LOG_TEMPLATE.md) and [weekly review](templates/WEEKLY_REPORT_TEMPLATE.md). |
| [Notebooks](../notebooks/) | [Latest public close](../notebooks/05_latest_public_close.ipynb) runs from committed files. The earlier [research notebooks](../notebooks/README.md) use dated research inputs. |
| [Reports](../reports/) | [Report index](../reports/README.md) linking to the current market view and the historical branches below. |
| [Backtesting](../reports/backtesting/) | [Dated simulations](../reports/backtesting/SIMULATION_RESULTS.md). The portfolio selection and assumptions are those documented in the study. |
| [Daily](../reports/daily/) | [Archived account model](../reports/daily/README.md) for the earlier 21-position portfolio. The account reconciliation gate is paused. |
| [Market Watch](../reports/market_watch/) | [Report and schema](../reports/market_watch/README.md) for the completed public market session, valuation, contribution and risk. |
| [Research](../reports/research/) | [Historical run register](../reports/research/RESEARCH_REGISTER_2026-11-18.md) and [23 November review](../reports/research/PORTFOLIO_REVIEW_2026-11-23.md). |
| [Snapshots](../reports/snapshots/) | [Dated NextWise observations](../reports/snapshots/README.md) and transaction reconciliation. |
| [Watchlist](../reports/watchlist/) | [Price-review index](../reports/watchlist/README.md), covering the held Ahold position and ING's research threshold. |
| [Scripts](../scripts/) | [Entry points](../scripts/README.md) for the live-data monitors and offline research, including the current portfolio check. |
| [Source package](../src/alpha/) | Reusable portfolio metrics, screening, allocation and simulations. The [methodology](methodology/METHODOLOGY.md) explains the assumptions. |
| [Tests](../tests/) | [Test scope](../tests/README.md) including the reconciliation of the published files against the ledger. |
| [GitHub configuration](../.github/workflows/) | [Python CI](../.github/workflows/ci.yml), [market watch](../.github/workflows/market_watch_23.yml), [price review](../.github/workflows/candidate_price_review.yml) and the [gated account workflow](../.github/workflows/daily_monitor.yml). |

## Publication timing

Market Watch and the candidate review publish after the European close. A completed common session may remain the latest available over a holiday, on a weekend or while a source is delayed. An earlier diagnostic or a lower-priority source for the same date cannot replace a verified current publication. Account quantities remain tied to the last documented executions and cash remains the stated public modelling assumption. The published market estimate and the platform's balance or ranking each have their own date and source.


## 8 December transition

[Confirmed rebalance](../reports/research/REBALANCE_2026-12-08.md) and [historical 8 December ledger](../data/positions_after_rebalance_2026-12-08.csv) replace the November monitoring inputs. Earlier reports remain dated archives. The [first complete post-trade session](../reports/market_watch/2026-12-08.md) uses the then-active ledger and a public close reference. See [synchronization status](../reports/repository_sync/latest.md).

## 22 December transition

The [historical 24-holding ledger](../data/positions_after_rebalance_2026-12-22.csv), [execution record](../reports/research/REBALANCE_2026-12-22.md) and [first completed common close](../reports/market_watch/2026-12-22.md) incorporate Dublin. The prior 21 December report is historical. The 22 December fixed-quantity daily attribution is not account P&L.

## 29 December transition

[Active holdings](../data/positions_after_rebalance_2026-12-29.csv) and [execution reconciliation](../reports/research/REBALANCE_2026-12-29.md). The [29 December completed common close](../reports/market_watch/2026-12-29.md) reconciles the new 24-holding ledger. The 23 December report remains historical; the first close attribution holds the new quantities fixed across the interval.
