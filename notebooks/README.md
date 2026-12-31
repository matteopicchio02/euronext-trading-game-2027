# Learning quantitative finance with Python — notebooks

These notebooks are some of my **first experiments with market data and portfolio analysis**. I started exploring the ideas in Google Colab and later organised parts of the work into more readable notebooks.

I'm using them to practise a workflow: **collect data → check data quality → build simple measures → compare portfolios → question the results**.

| Notebook | What I'm practising |
|---|---|
| [01 — Market data](01_market_data_engineering.ipynb) | Downloading and cleaning price data, handling missing values and currency differences |
| [02 — Factor screening](02_factor_screening.ipynb) | Experimenting with momentum and risk factors to compare stocks |
| [03 — Portfolio construction](03_portfolio_construction.ipynb) | Translating a list of stocks into weights and testing simple allocation constraints |
| [04 — Risk analytics](04_risk_analytics.ipynb) | Exploring volatility, diversification, drawdowns and portfolio-level risk |
| [05 — Latest public close](05_latest_public_close.ipynb) | Reconciling equity, cash, performance attribution and concentration from the committed market files |

## What these notebooks are — and aren't

The [latest-close notebook](05_latest_public_close.ipynb) runs offline on the last published market report in a fresh clone. Install the project first with `python -m pip install -e .` and start Jupyter from the clone.

The first four research notebooks are dated experiments from early November 2026, mostly using prices through **4 November**. The construction exercise has a **2 November** cutoff. An earlier risk comparison studied **17 stocks**. [01_dati](01_dati.ipynb) is the original Colab exploration.

Some original input files, including the cleaned EUR price panel, were produced separately in Colab and **are not stored in this repository**. That means a fresh clone cannot reproduce every notebook output without supplying the missing historical data. I consider that a current limitation rather than pretending the results are fully reproducible.

## What I'm learning to improve

- Document price sources, currency conversion and corporate-action adjustments.
- Understand why a backtest can look good because the portfolio was chosen with hindsight.
- Compare results with benchmarks and out-of-sample periods.
- Separate statistical estimates from real virtual-account performance.

For newer work, see the [main project README](../README.md), [research methodology](../docs/methodology/METHODOLOGY.md) and [research limitations](../docs/methodology/RESEARCH_DESIGN.md).

The notebooks and examples are **educational**, and none of them automatically places orders.


The latest-close notebook now labels historical reports relative to the active ledger and includes reproducible dated allocation comparisons for 8 and 22 December using identical prices for the respective prior and new ledgers; the 29 December execution review uses the dated 23 December marks and the latest-close cells reconcile the current completed publication, including any benchmark session-timing caveat. Earlier notebooks remain dated studies.

- [06 — Dated rotation scenario review](06_rotation_scenario_review.ipynb): eight integer-share scenarios using archived public marks, deterministic stress, no account data.

- [07 — December month-end exposure sensitivity](07_month_end_sensitivity.ipynb): offline replication of the public valuation calibration, common-random-number comparison of 83.65%, 90% and 95% equity exposure. Not a current account or score forecast.
