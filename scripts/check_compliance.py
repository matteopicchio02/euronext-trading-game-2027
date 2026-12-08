#!/usr/bin/env python3
"""Run the ranking-date checks on a portfolio CSV (columns: ticker, weight).

Usage:
    python -m scripts.check_compliance
    python -m scripts.check_compliance --portfolio my.csv --prices prices.csv

The default uses the latest published external close and reconciles it with the quantity ledger.
With --prices it also prints a historical 180-week volatility proxy.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from alpha import metrics as m
from alpha.rules import format_report, ranking_date_report
from alpha.ucits import check_ucits
if __package__:
    from .published_portfolio import load_published_portfolio
else:
    from published_portfolio import load_published_portfolio

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--portfolio", help="Alternative dated CSV with ticker and NAV-fraction weight")
    ap.add_argument("--watchlist", default=str(ROOT / "data" / "watchlist_actual_extended.csv"))
    ap.add_argument("--prices", help="optional CSV of adjusted closes for ex-ante volatility")
    args = ap.parse_args()

    if args.portfolio:
        pf = pd.read_csv(args.portfolio)
    else:
        summary, pf = load_published_portfolio(allow_historical=True)
        if summary['historical_relative_to_active_ledger']:
            print('HISTORICAL CLOSE — predates active ledger; not current compliance.')
        pf["weight"] = pf.weight_nav_pct / 100
        print(f"External market close: {summary['quote_date']} ({summary['close_source']})")
        print(f"Quantity ledger: {summary['positions_as_of']}. Cash basis: {summary['cash_assumption_date']}.")
    wl = pd.read_csv(args.watchlist)
    if not {"ticker","weight"}.issubset(pf.columns):
        raise ValueError("Portfolio CSV must contain ticker and weight")
    if pf.empty or pf["ticker"].duplicated().any():
        raise ValueError("Portfolio is empty or contains duplicate tickers")
    weights = pf.set_index("ticker")["weight"].astype(float)
    if not weights.map(lambda x: pd.notna(x) and 0 <= x <= 1).all() or weights.sum() > 1.000001:
        raise ValueError("Invalid weights: require nonnegative NAV fractions summing to at most 100%")
    sectors = dict(zip(wl.yahoo_ticker, wl.sector))
    if "sector" in pf.columns:
        sectors.update(dict(zip(pf.ticker, pf.sector)))
    if "market_value_eur" in pf.columns:
        implied = pf.loc[pf.weight > 0,"market_value_eur"] / pf.loc[pf.weight > 0,"weight"]
        if len(implied) and (implied.max() - implied.min()) > 1.0:
            raise ValueError("NAV weights do not reconcile with current position values")
    print("Research checks for direct holdings. Official points depend on NextWise.")
    if "status" in pf.columns and pf["status"].astype(str).str.contains("2026-11-18").any():
        print("SNAPSHOT AS-OF 2026-11-18 — NOT LIVE. Refresh NextWise values before new orders.")


    unknown = [t for t in weights.index if t not in sectors]
    if unknown:
        raise ValueError(f"Missing sector mapping for: {unknown}")
    print(format_report(ranking_date_report(weights, sectors)))
    for label, allocation in [
        ("Securities plus cash", weights),
        ("Securities only", weights / weights.sum() if weights.sum() else weights),
    ]:
        check = check_ucits(allocation)
        outcome = "within limits" if check.compliant else "above limits"
        print(f"{label}: largest {check.max_weight:.2%}, above-5% sum {check.sum_above_threshold:.2%} ({outcome})")
    print(f"\nInvested {weights.sum():.1%}, cash {1 - weights.sum():.1%}")
    print("\nSector weights:")
    print(m.sector_weights(weights, sectors).map("{:.1%}".format).to_string())

    if args.prices:
        px = pd.read_csv(args.prices, index_col=0, parse_dates=True)
        if any(t not in px.columns for t in weights.index):
            raise ValueError("Prices are missing held tickers; risk metrics would be incomplete")
        available_weeks = m.history_weeks(px)
        short = available_weeks.reindex(weights.index)
        if short.isna().any() or (short < 180).any():
            print("WARNING: under 180 weekly price points for one or more holdings. Volatility is a short-history PROXY, not a verified game metric.")
        vol = m.ex_ante_volatility(px, weights, weeks=180)
        young = m.history_weeks(px)
        young = young[(young < 180) & young.index.isin(weights.index)]
        print(f"\nHistorical volatility proxy (up to 180 weeks): {vol:.1%}")
        if len(young):
            print("History shorter than 180 weeks:", ", ".join(f"{t} ({int(v)}w)" for t, v in young.items()))


if __name__ == "__main__":
    main()
