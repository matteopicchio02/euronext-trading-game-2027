#!/usr/bin/env python3
"""Screen the watchlist and propose a portfolio.

Usage (on your own computer, where Yahoo Finance is reachable):
    pip install -e ".[data]"
    python -m scripts.run_screen --period 2y

Offline / demo mode with synthetic prices (no network):
    python -m scripts.run_screen --demo

The proposal is a STARTING POINT. Always check price, liquidity and tradability in NextWise.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from alpha import metrics as m
from alpha.optimizer import optimize_weights, scores_to_alpha
from alpha.report import portfolio_snapshot, to_markdown
from alpha.screener import D_12M, composite_score, price_factors, select_universe
from alpha.synthetic import synthetic_prices
if __package__:
    from .daily_portfolio_monitor import download_yahoo
    from .holdings_market_watch import read_watch_inputs
    from .market_close_sources import EARLIEST_SAME_DAY_READ, download_ecb_nok
else:
    from daily_portfolio_monitor import download_yahoo
    from holdings_market_watch import read_watch_inputs
    from market_close_sources import EARLIEST_SAME_DAY_READ, download_ecb_nok

ROOT = Path(__file__).resolve().parents[1]
ROME = ZoneInfo("Europe/Rome")
DEFAULT_WATCHLIST = ROOT / "data" / "watchlist_actual_extended.csv"


def load_prices(tickers: list[str], sectors: dict[str, str], args) -> pd.DataFrame:
    if args.demo:
        return synthetic_prices(tickers, sectors, days=520, seed=1)
    if args.prices:
        return pd.read_csv(args.prices, index_col=0, parse_dates=True)
    nok = [ticker for ticker in tickers if ticker.endswith(".OL")]
    supported = (".AS", ".BR", ".IR", ".LS", ".MI", ".OL", ".PA")
    if any(not ticker.endswith(supported) for ticker in tickers):
        raise ValueError("Unverified listing currency. Supply an adjusted EUR price CSV.")
    _, prices = download_yahoo(tickers, include_fx=False, period=args.period)
    now = datetime.now(ROME)
    today = pd.Timestamp(now.date())
    prices = prices.loc[prices.index <= today]
    if now.time() < EARLIEST_SAME_DAY_READ:
        prices = prices.loc[prices.index < today]
    if nok:
        fx = download_ecb_nok(prices.index.min(), prices.index.max())
        prices.loc[:, nok] = prices[nok].div(fx.reindex(prices.index), axis=0)
    return prices


def align_screen_prices(
    quotes: pd.DataFrame, tickers: list[str]
) -> tuple[pd.DataFrame, list[str]]:
    """Rank only instruments with a current mark and enough common observations."""
    if quotes.empty or not quotes.index.is_unique or not quotes.columns.is_unique:
        raise ValueError("Expected a non-empty price panel with unique dates and tickers")
    panel = quotes.reindex(columns=tickers).sort_index().apply(pd.to_numeric)
    panel = panel.where(np.isfinite(panel) & (panel > 0)).dropna(how="all")
    if panel.empty:
        raise ValueError("No valid closing prices in the research universe")
    eligible = panel.columns[panel.iloc[-1].notna() & (panel.count() > D_12M)]
    aligned = panel[eligible].dropna()
    if len(eligible) == 0 or len(aligned) <= D_12M:
        raise ValueError("Need at least 253 complete common closes for the ranking")
    return aligned, sorted(set(tickers) - set(eligible))


def load_research_universe(watchlist: Path) -> pd.DataFrame:
    """The default research universe includes the current, reconciled public ledger."""
    wl = pd.read_csv(watchlist)
    if watchlist.resolve() != DEFAULT_WATCHLIST:
        return wl
    _, holdings = read_watch_inputs(ROOT / "data" / "market_watch_config.json")
    held = holdings.set_index("ticker")
    wl = wl.drop_duplicates("yahoo_ticker").copy()
    for key in ("name", "sector"):
        values = wl.yahoo_ticker.map(held[key])
        wl[key] = values.fillna(wl[key])
    additions = held.loc[~held.index.isin(wl.yahoo_ticker), ["name", "sector"]]
    additions = additions.rename_axis("yahoo_ticker").reset_index()
    return pd.concat([wl, additions], ignore_index=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--watchlist", type=Path, default=DEFAULT_WATCHLIST)
    ap.add_argument("--analyst", default=str(ROOT / "data" / "analyst_inputs.csv"))
    ap.add_argument("--prices", help="CSV of adjusted closes in EUR (date index, ticker columns)")
    ap.add_argument("--as-of", help="Require a complete research cutoff on this YYYY-MM-DD session")
    ap.add_argument("--period", default="2y")
    ap.add_argument("--n", type=int, default=24, help="number of positions")
    ap.add_argument("--demo", action="store_true", help="use synthetic prices")
    ap.add_argument("--out", default=str(ROOT / "reports" / "screen_latest.md"))
    args = ap.parse_args()

    wl = load_research_universe(args.watchlist)
    sectors = dict(zip(wl.yahoo_ticker, wl.sector))
    tickers = list(sectors)
    quotes = load_prices(tickers, sectors, args)
    if args.as_of:
        cutoff = pd.to_datetime(args.as_of, format="%Y-%m-%d")
        quotes = quotes.loc[quotes.index <= cutoff]
    prices, excluded = align_screen_prices(quotes, tickers)
    date = prices.index.max()
    if args.as_of and date != cutoff:
        raise ValueError(f"No aligned closing prices for {args.as_of}")
    if len(prices.columns) < args.n:
        raise ValueError(
            f"{date.date()}: only {len(prices.columns)} aligned instruments for "
            f"{args.n} requested positions. Check the closing panel or specify --as-of."
        )

    manual = None
    p = Path(args.analyst)
    if p.exists():
        manual = pd.read_csv(p, comment="#").set_index("yahoo_ticker")
        manual = manual if len(manual) else None

    factors = price_factors(prices)
    table = composite_score(factors, manual)
    picks = select_universe(table["score"], sectors, n=args.n, min_sectors=10)
    if len(picks) != args.n:
        raise ValueError("The aligned universe cannot fill the requested portfolio under the sector limits")

    rets = m.simple_returns(prices[picks])
    cov = rets.cov() * m.TRADING_DAYS
    vol = pd.Series(np.sqrt(np.diag(cov)), index=cov.index)
    bench = rets.mean(axis=1)  # equal-weight proxy of the picked universe
    betas = rets.apply(lambda s: m.beta(s, bench))
    alpha = scores_to_alpha(table.loc[picks, "composite_z"], vol)
    w = optimize_weights(alpha, cov, sector_map=sectors, betas=betas)

    snap = portfolio_snapshot(w, prices, sectors)
    basis = "Synthetic demonstration" if args.demo else "Adjusted prices in EUR"
    out = ["# Screen output", "",
           f"{basis} · {prices.index.max().date()} · {len(prices.columns)}/{len(tickers)} eligible · {len(prices)} common closes.",
           f"Missing current marks or sufficient history: {', '.join(excluded) if excluded else 'none'}.",
           f"Weights used: {table['weights_used'].iloc[0]}", "",
           "## Proposed portfolio", "", "| Ticker | Name | Sector | Weight | Score |", "|---|---|---|---|---|"]
    names = dict(zip(wl.yahoo_ticker, wl.name))
    for t, wt in w.sort_values(ascending=False).items():
        out.append(f"| {t} | {names[t]} | {sectors[t]} | {wt:.2%} | {table.loc[t, 'score']:.0f} |")
    out += ["", to_markdown(snap, "Proposed portfolio analytics — NOT executed holdings", as_of=prices.index.max().date())]
    text = "\n".join(out)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
