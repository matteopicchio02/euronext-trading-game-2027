"""Reproduce the external 15 December 2026 intraday study from dated inputs."""
from pathlib import Path

import numpy as np
import pandas as pd

from alpha.ledger import replay_confirmed_trades
from alpha.ucits import check_ucits
from scripts.december_event_study import LEDGER, PUBLIC_CASH, ROOT, by_ticker, read_marks

BASIS = "2026-12-14"
END = pd.Timestamp("2026-12-15 10:30", tz="Europe/Rome")
FX0 = 10.7695  # ECB D.NOK.EUR.SP00.A, 14 December
INDEX0 = 642.16  # STOXX Europe 600 price index, EUR, 14 December
DIRECT_FX = "EQNR.OL"


def load_window(path, tickers):
    rows = pd.read_csv(path, index_col="symbol")
    if not rows.index.is_unique or set(rows.index) != set(tickers) | {"EURNOK=X", "^STOXX"}:
        raise ValueError("Incomplete or duplicate instrument set")
    times = pd.to_datetime(rows.last_minute_rome, utc=True, errors="raise")
    if not ((times >= END - pd.Timedelta(minutes=5)) & (times < END)).all():
        raise ValueError("Observations outside the common five-minute interval")
    if not np.isfinite(rows.price).all() or (rows.price <= 0).any():
        raise ValueError("Prices and FX must be positive and finite")
    return rows.price


def study(root: Path = ROOT):
    ledger = by_ticker(root / "data/positions_after_rebalance_2026-12-08.csv")
    q = ledger[LEDGER["position_quantity_column"]]
    flow = float(replay_confirmed_trades(root, LEDGER, q.to_dict()))
    prior = by_ticker(root / LEDGER["prior_portfolio_file"])[q.name]
    base = read_marks(root, BASIS, q)
    if not base.name.is_unique or len(q) != 23:
        raise ValueError("This study requires one listing per documented issuer")
    fx0 = pd.Series(1.0, index=q.index)
    fx0.loc[DIRECT_FX] = FX0
    if not base.currency.eq(np.where(fx0 == 1, "EUR", "NOK")).all() or not np.allclose(
        base.close_local / fx0, base.close_eur, rtol=0, atol=1e-6
    ):
        raise ValueError("Unexpected currency or reference conversion")
    prices = load_window(root / "reports/intraday/marks_2026-12-15_1030.csv", q.index)
    fx = fx0.copy()
    fx.loc[DIRECT_FX] = prices["EURNOK=X"]
    local = prices.loc[q.index]
    value = q * local / fx
    total = value.sum() + PUBLIC_CASH
    initial = base.market_value_eur.sum() + PUBLIC_CASH
    price_effect = q * (local - base.close_local) / fx0
    fx_effect = q * local * (1 / fx - 1 / fx0)
    delta = value - base.market_value_eur
    if not np.allclose(price_effect + fx_effect, delta, rtol=0, atol=1e-5):
        raise ValueError("Attribution residual above tolerance")
    equity = value / value.sum()
    nav = value / total
    table = pd.DataFrame(dict(
        sector=base.sector, quantity=q, local=local, price_eur=price_effect,
        currency_eur=fx_effect, change_eur=delta, weight_pct=100 * nav,
        equity_pct=100 * equity, risk_share_prior_close_pct=base.risk_contribution_pct,
    ))
    benchmark = prices["^STOXX"] / INDEX0 - 1
    stats = dict(
        price_eur=price_effect.sum(), fx_eur=fx_effect.sum(), change_eur=delta.sum(),
        return_pct=100 * delta.sum() / initial, index_pct=100 * benchmark,
        matched_pct=100 * benchmark * (1 - PUBLIC_CASH / initial),
        rebalance_effect_eur=(q - prior) @ (local / fx) + flow,
        nav_over5_pct=100 * check_ucits(nav).sum_above_threshold,
        equity_over5_pct=100 * check_ucits(equity).sum_above_threshold,
        hhi_equity=equity @ equity, hhi_nav=nav @ nav + (PUBLIC_CASH / total) ** 2,
    )
    return table, stats


def render(root: Path = ROOT):
    rows, s = study(root)
    lines = [
        "# Intraday attribution · 15 December 2026, 10:30 Rome",
        "",
        "**External research estimate.** This frozen observation covers 23 issuers. "
        "It leaves the [14 December close](../market_watch/2026-12-14.md) unchanged.",
        "",
        f"From the prior close the model moved EUR {s['change_eur']:+.2f} "
        f"({s['return_pct']:+.3f}%). Local prices contributed EUR {s['price_eur']:+.2f} "
        f"and currency translation EUR {s['fx_eur']:+.2f}. The STOXX Europe 600 price "
        f"index returned {s['index_pct']:+.3f}% in EUR, or {s['matched_pct']:+.3f}% "
        "at the prior equity allocation with a flat cash balance.",
        "",
        "## Contributions in EUR",
        "",
        "Risk shares use the 252-return covariance at the prior close. "
        "The partial trading day is excluded from that covariance. Rows are rounded independently.",
        "",
        "| Symbol | Units | Price effect | FX effect | Total | NAV % | Equity % | Prior risk % |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for t, r in rows.sort_values("change_eur").iterrows():
        lines.append(f"| {t} | {r.quantity} | {r.price_eur:+.2f} | {r.currency_eur:+.2f} "
                     f"| {r.change_eur:+.2f} | {r.weight_pct:.2f} | {r.equity_pct:.2f} "
                     f"| {r.risk_share_prior_close_pct:.2f} |")
    lines += [
        "", "## Concentration and attribution limits", "",
        f"Positions over 5% sum to {s['nav_over5_pct']:.2f}% on total assets "
        f"and {s['equity_over5_pct']:.2f}% on equities. HHI is {s['hhi_nav']:.5f} "
        f"with cash as one bucket and {s['hhi_equity']:.5f} on equities. "
        "One line represents each issuer. The threshold sum can jump when one weight crosses 5%.",
        "",
        f"The [8 December rebalance](../../data/trade_events_2026-12-08.csv) adds EUR "
        f"{s['rebalance_effect_eur']:+.2f} versus the prior quantities at identical marks, "
        "including the difference in trade cash, before costs and differential dividends. "
        "Today's change freezes the post-trade quantities and excludes account flows.",
        "", "## Reproduction", "",
        "[Input CSV](marks_2026-12-15_1030.csv) · [Calculation](../../scripts/intraday_attribution.py) "
        "· [Prior marks](../market_watch/positions_2026-12-14.csv)",
        "",
        "Yahoo Finance chart data, 15 December 2026. Each price is the last available "
        "one-minute bar close in [10:25, 10:30) CET, checked against the five-minute bar. "
        "The timestamp identifies the start of the minute. No earlier interval is carried forward. "
        "Provider delays and different trade times within the interval limit precision. "
        "Equities are rounded to 0.001 local currency and the index to 0.01 points.",
        "",
        "The local component uses the prior [ECB fixing](https://data.ecb.europa.eu/data/datasets/EXR/EXR.D.NOK.EUR.SP00.A) "
        "of 10.7695 NOK per EUR. The FX component reprices the current NOK exposure at "
        "[EURNOK=X](https://finance.yahoo.com/quote/EURNOK=X/), including the fixing-to-spot basis. "
        "[STOXX Europe 600](https://finance.yahoo.com/quote/%5ESTOXX/) starts at 642.16. "
        "The index comparison excludes dividends and ETF distributions.",
        "",
        "Run `python -m scripts.intraday_attribution` from the repository root.",
    ]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(render(), end="")
