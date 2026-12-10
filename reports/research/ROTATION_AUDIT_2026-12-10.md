# Dated allocation audit — 10 December 2026

**Public research only.** All quantities and marks are from the completed 9 December close and the confirmed 8 December ledger. No 10 December close, official account value, private ranking or orders are asserted. Kingspan is a hypothetical new name, not a holding.

## Rebalance audit

Using confirmed execution prices and common public closes, the incremental marked value of the 8 December rotation relative to unchanged quantities was EUR -3.66 at the 8 December close and EUR -15.96 at the 9 December close (excluding any differential dividends). The calculation is sum of signed share changes times (closing EUR price minus execution price). This is not a forecast.

## Eight integer-share scenarios

| Case | Model cash EUR | Equity HHI | Equity-only sum above 5% | Broad -8% + FX shock EUR | Health -15% EUR |
|---|---:|---:|---:|---:|---:|
| A_hold | 8345.63 | 0.04529 | 26.95% | -3535.04 | -648.85 |
| B_defensive | 8976.49 | 0.04531 | 31.65% | -3484.57 | -589.51 |
| C_cash_Kingspan | 7891.63 | 0.04446 | 26.67% | -3571.36 | -648.85 |
| D_Sanofi_Kingspan | 8287.19 | 0.04431 | 21.19% | -3539.72 | -589.51 |
| E_Euronext_Kingspan | 8428.33 | 0.04449 | 32.00% | -3528.43 | -648.85 |
| F_Sanofi_Equinor | 8375.78 | 0.04516 | 26.24% | -3548.64 | -589.51 |
| G_Sanofi_Klepierre | 8352.79 | 0.04489 | 21.23% | -3534.47 | -589.51 |
| H_Dassault_Kingspan | 8126.93 | 0.04462 | 26.81% | -3552.54 | -648.85 |

The EUR/NOK shock increases NOK per EUR by 5%; only the direct NOK holding is converted. Other marks are in EUR. The combined stress is deterministic. Every configuration passes the simplified direct-issuer 5/10/40 screen on both denominators at these particular marks. Future price drift can change that result. The public model cash is a fixed modelling assumption, not the participant balance.

The Sanofi-to-Kingspan scenario reduces HHI and concentration versus holding, but does not reduce broad stress loss. Neither covariance nor expected return of this new alternative has been validated on the same daily and weekly panels. It is not approved for execution. No portfolio or market-watch configuration changes are made.

## Reproduction and tests

Run `python -m scripts.rotation_scenario_review reports/market_watch/positions_2026-12-09.csv data/rotation_scenarios_2026-12-09.json`. See [configuration](../../data/rotation_scenarios_2026-12-09.json), [results](rotation_scenarios_2026-12-09.json), and [notebook](../../notebooks/06_rotation_scenario_review.ipynb). Six new isolated Python tests passed on local synthetic fixtures. A separate local 23-line numerical check reproduced the baseline and Sanofi/Kingspan metrics; the full repository suite was not rerun in this session. CI on the new commit must be verified separately.

Sources: [9 December market report](../market_watch/2026-12-09.md), [confirmed executions](../../data/trade_events_2026-12-08.csv), [Kingspan Dublin reference](https://markets.ft.markitdigital.com/data/equities/tearsheet/summary?s=KRX%3AISE). Sector classifications are house assumptions.
