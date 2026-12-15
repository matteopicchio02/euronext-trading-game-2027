# Running the project

From the repository root, install the package with `python -m pip install -e ".[dev]"`. Include the `data` extra for commands that download daily prices.

| Command | Data and output |
|---|---|
| `python -m scripts.intraday_attribution` | Reproduce the [15 December morning study](../reports/intraday/2026-12-15_1030.md) without updating the close. |
| `python -m scripts.december_event_study` | Reproduce the 8–11 December counterfactual and equity-matched benchmark from dated public files. |
| `python -m scripts.check_compliance` | Read the published 23-position market valuation, reconcile it against the ledger, and show both 5/10/40 bases. For a dated replay pass `--portfolio` explicitly. |
| `python -m scripts.holdings_market_watch` | Download the daily price panel and BCE FX, apply verified exchange closes for archived sessions, and update the market report. |
| `python -m scripts.watchlist_price_review` | Update the public candidate price review using the same closing-session safeguards. |
| `python -m scripts.weekly_report --portfolio ... --prices ...` | Build a standalone study from explicit weights and adjusted EUR prices. |
| `python -m scripts.run_screen --prices ...` | Screen the extended watchlist and held tickers on common adjusted EUR closes. With no file, download Yahoo prices and convert Oslo lines using BCE reference FX. The separate `--demo` option uses synthetic inputs. |
| `python -m scripts.run_simulation` | Run the synthetic competition experiment with the scenarios documented in source. |
| `python -m scripts.alpha_oos_validation --prices ...` | Replay the original chronological holdout with historical inputs. |

`candidate_allocation_gate` and `valuation_scenarios` reproduce the dated November studies. The original `daily_portfolio_monitor` is gated because its anchor belongs to the old 21-position portfolio. [Data index](../data/README.md) · [Current reports](../reports/README.md)


The active configuration selects the 8 December confirmed ledger and a public-close anchor, not an official account anchor. The compliance CLI labels explicitly requested historical output when its quantity ledger differs from the active one. The market watch replays confirmed trades before valuation.

- `rotation_scenario_review.py`: offline, dated scenario evaluation with static cash and stress assumptions; run with explicit positions CSV and scenario JSON.
