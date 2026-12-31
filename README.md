# Project Alpha 2027

**Portfolio risk and performance attribution in European equities**
MSc in Financial Risk and Data Analysis · Sapienza University of Rome · Euronext Trading Game 2026–27

How much of a diversified equity portfolio's daily loss can come from a small group of companies exposed to the same economic shock? I study this question using a virtual portfolio, dated holdings and public market prices. The project compares portfolio choices at identical prices and separates local equity moves from currency effects.

[Latest market study](reports/market_watch/latest.md) · [Position data](reports/market_watch/latest_positions.csv) · [Replication notebook](notebooks/05_latest_public_close.ipynb) · [Publication status](reports/repository_sync/latest.md) · [Python CI](https://github.com/matteopicchio02/euronext-trading-game-2027/actions/workflows/ci.yml)

[29 December executed rotation](reports/research/REBALANCE_2026-12-29.md) · [Morning research checkpoint and Monte Carlo](reports/research/MONTE_CARLO_2026-12-29.md) · [Dated position marks](reports/intraday/2026-12-29_positions.csv) · [Simulation code](scripts/monte_carlo_portfolio.py).

[30 December intraday checkpoint, 15:10 Rome](reports/intraday/2026-12-30_1510.md) · [Dated observations](reports/intraday/2026-12-30_1510_positions.csv). The [30 December completed common close](reports/market_watch/2026-12-30.md) is a separate valuation; the intraday checkpoint remains historical.

[15 December intraday attribution at 10:30 Rome](reports/intraday/2026-12-15_1030.md) covers 23 issuers, currency translation and the equity-matched STOXX Europe 600. The daily series uses completed sessions only.

[December month-end research review](reports/research/DECEMBER_2026_MONTH_END.md) · [31 December shortened-session checkpoint](reports/intraday/2026-12-31.md) · [Decision process](docs/methodology/OPERATING_PROCESS.md) · [Exposure sensitivity notebook](notebooks/07_month_end_sensitivity.ipynb). The 30 December common close remains the last complete synchronized daily publication.

## Case study · 8–11 December 2026

Three oil and gas producers represented **10.22% of starting portfolio value** on 11 December. Together they lost **€270.02**, accounting for **55.25% of gross losses**. Gains elsewhere brought the portfolio's net decline to €298.88. The currency component of Equinor's loss was €12.25.

The 8 December rebalance added **€7.26 before costs** by the last close compared with retaining the previous quantities. Over three close-to-close intervals the portfolio trailed an equity-exposure-matched ETF proxy by about 42 basis points. The short window supports an accounting comparison. It gives little evidence about persistent performance or the cause of the shock.

[Read the study and assumptions](reports/research/DECEMBER_EVENT_2026-12-11.md) · [Four-session data](reports/research/DECEMBER_EVENT_2026-12-11.csv) · [Reproduce in Python](scripts/december_event_study.py)

![Largest price and FX contributions to the 11 December 2026 change in estimated value](reports/market_watch/attribution_2026-12-11.svg)

## Research design

| Question | Method | Interpretation |
|---|---|---|
| What changed in EUR? | Fixed quantities, raw closes and daily ECB NOK per EUR | Price and FX attribution excludes trades and account flows. |
| How concentrated is the portfolio? | Issuer and sector weights, HHI and a 5/10/40 screen | Cash changes the denominator. The analysis reports both equity and total-value weights. |
| Which positions contribute to risk? | Covariance of common adjusted EUR returns, Euler contributions and diversification ratio | Historical co-movement can change during a shock. |
| How large could a loss be? | Annualised volatility, Gaussian one-day 95% VaR and fixed-weight drawdown | A normal approximation can miss tail events. Historical weights are held fixed in this simulation. |
| Did the allocation change help? | Prior quantities versus the executed ledger with the same EUR marks and reconciled cash flows | The choice of start time, costs and benchmark affects the comparison. |

The [active configuration](data/market_watch_config.json) selects the [29 December ledger](data/positions_after_rebalance_2026-12-29.csv) and [confirmed trade events](data/trade_events_2026-12-29.csv). Public valuations use a conventional cash assumption. The [29 December first complete post-trade close](reports/market_watch/2026-12-29.md) resets the public close reference; attribution at frozen new quantities is not trading-day P&L. The 23 December report uses the historical 22 December ledger. The [22 December first complete post-trade close](reports/market_watch/2026-12-22.md) uses 24 holdings; the 21 December report remains historical. See [22 December execution reconciliation](reports/research/REBALANCE_2026-12-22.md). The output is an **external research estimate**. Platform balances, scoring and execution decisions are separate from the model.

## Reproduce the results offline

Use Python 3.10 or 3.12 from the repository root. After installation, these checks use committed inputs.

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python -m scripts.check_compliance
python -m scripts.december_event_study
```

Open [notebook 05](notebooks/05_latest_public_close.ipynb) to reconcile the current close. [Notebook 06](notebooks/06_rotation_scenario_review.ipynb) reproduces the dated scenario comparison using 9 December marks. Earlier notebooks require separate historical datasets. [Notebook guide](notebooks/README.md)

## Data and validation

The price monitor uses verified Euronext closes for selected archived sessions, Yahoo Finance daily data and [ECB exchange rates](https://data-api.ecb.europa.eu/service/data/EXR/D.NOK.EUR.SP00.A). The daily risk window includes up to 252 common returns. The dated reports identify actual coverage. A fresh download can differ after vendor revisions.

The [scheduled monitor](.github/workflows/market_watch_23.yml) checks the Rome time and the [Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) before downloading. Missing required prices, FX or a failed reconciliation prevent publication. The historical 21-position monitor remains gated.

[Methods](docs/methodology/METHODOLOGY.md) · [Data dictionary](docs/methodology/DATA_DICTIONARY.md) · [Data provenance](data/README.md) · [Report archive](reports/README.md) · [Commands](scripts/README.md) · [Repository map](docs/REPOSITORY_STATUS.md)
