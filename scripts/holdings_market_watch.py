#!/usr/bin/env python3
"""Independent holdings quote monitor for a virtual student research portfolio.

This monitor uses public Yahoo daily prices (not NextWise) and a manual ledger of
share quantities. It works while the old snapshot-relative NAV monitor remains
paused. All calculations are read-only; no order can be placed or inferred.
"""
from __future__ import annotations

import argparse
import json
from datetime import date, datetime
from pathlib import Path

import numpy as np
import pandas as pd

from scripts.daily_portfolio_monitor import (
    FX_TICKER,
    ROOT,
    TRADING_DAYS,
    download_yahoo,
)
from scripts.market_session import ROME, skip_reason, latest_completed_session
from scripts.market_close_sources import (
    EARLIEST_SAME_DAY_READ,
    VERIFIED_CLOSES,
    advances_publication,
    download_ecb_nok,
    load_verified_closes,
    with_verified_closes,
)
from alpha.ucits import check_ucits

SUPPORTED_EUR_SUFFIXES = (".PA", ".AS", ".MI", ".LS", ".BR", ".IR")


def read_watch_inputs(config_path: Path) -> tuple[dict, pd.DataFrame]:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if config.get("read_only") is not True or config.get("enabled") is not True:
        raise ValueError("Read-only market watch must be explicitly enabled")
    if config.get("manual_account_events_after_anchor") is not False:
        raise ValueError("Unreconciled account event: update holdings and cash first")
    needed = [
        "portfolio_file", "position_quantity_column", "price_anchor_date",
        "position_as_of", "cash_eur_assumed_unchanged", "official_nav_anchor_eur",
    ]
    missing = [k for k in needed if k not in config]
    if missing:
        raise ValueError(f"Market watch config missing: {missing}")
    p = pd.read_csv(ROOT / config["portfolio_file"])
    qty_field = config["position_quantity_column"]
    columns = {"ticker", "name", "sector", qty_field}
    if p.empty or not columns.issubset(p.columns):
        raise ValueError("Empty or incomplete quantity ledger")
    if p.ticker.duplicated().any():
        raise ValueError("Duplicate holding ticker")
    if p[list(columns)].isnull().any().any():
        raise ValueError("Missing ticker/sector/name/quantity")
    p["quantity"] = pd.to_numeric(p[qty_field], errors="raise")
    for ticker, sector in config.get("sector_overrides", {}).items():
        if ticker not in set(p.ticker) or not isinstance(sector, str) or not sector.strip():
            raise ValueError(f"Invalid sector override for {ticker}")
        p.loc[p.ticker.eq(ticker), "sector"] = sector
    if (p.quantity <= 0).any() or not np.isfinite(p.quantity).all():
        raise ValueError("Missing or non-positive share quantity")
    if not all(float(x).is_integer() for x in p.quantity):
        raise ValueError("Unexpected fractional shares; verify account ledger")
    p["currency"] = np.where(p.ticker.str.endswith(".OL"), "NOK", "EUR")
    suffixes = p.ticker.str.endswith(SUPPORTED_EUR_SUFFIXES) | p.ticker.eq("EQNR.OL")
    if not suffixes.all():
        raise ValueError("Unreviewed listing or quotation currency")
    if len(p) != config.get("expected_holdings_count", 23) or not {"DSY.PA", "AD.AS", "UNA.AS", "EQNR.OL"}.issubset(set(p.ticker)):
        raise ValueError("Expected reconciled portfolio count; check executed trades")
    if config.get("trade_events_file"):
        from alpha.ledger import replay_confirmed_trades
        replay_confirmed_trades(ROOT, config, dict(zip(p.ticker, p.quantity)))
    elif dict(zip(p.ticker, p.quantity)).get("DSY.PA") != 60:
        raise ValueError("DSY post-sale quantity must be verified before monitoring")
    if not config.get("trade_events_file") and dict(zip(p.ticker, p.quantity)).get("AD.AS") != 25:
        raise ValueError("Ahold post-buy quantity must be verified before monitoring")
    if not config.get("trade_events_file") and dict(zip(p.ticker, p.quantity)).get("UNA.AS") != 20:
        raise ValueError("Unilever post-buy quantity must be verified before monitoring")
    if pd.Timestamp(config["position_as_of"]).date() != pd.Timestamp(config["price_anchor_date"]).date():
        raise ValueError("Quantity snapshot and Yahoo close anchor dates differ")
    if pd.Timestamp(config["price_anchor_date"]).date() > datetime.now(ROME).date():
        raise ValueError("Market watch anchor cannot be in the future")
    cash = float(config["cash_eur_assumed_unchanged"])
    if not np.isfinite(cash) or cash < 0:
        raise ValueError("Invalid model cash")
    if config.get("anchor_mode") != "public_close_only":
        nav = float(config["official_nav_anchor_eur"])
        if not np.isfinite(nav) or nav <= cash:
            raise ValueError("Invalid screenshot anchor NAV")
    elif config["official_nav_anchor_eur"] is not None:
        raise ValueError("Public-close mode must not claim an official anchor")
    return config, p


def _eur_quote(price: float, ticker: str, nok_per_eur: float) -> float:
    if ticker == "EQNR.OL":
        return price / nok_per_eur
    return price


def analyze_quotes(
    config: dict,
    holdings: pd.DataFrame,
    raw: pd.DataFrame,
    adjusted: pd.DataFrame,
    asof: datetime,
    *,
    require_today: bool = True,
    session: date | None = None,
    verified_closes: pd.DataFrame | None = None,
    fx_source: str = "Yahoo Finance EUR/NOK",
) -> tuple[dict, pd.DataFrame]:
    """Calculate from externally sourced prices. No network access, easily tested."""
    tickers = holdings.ticker.tolist()
    if len(set(tickers)) != len(tickers):
        raise ValueError("Repeated active holding")
    symbols = tickers + [FX_TICKER]
    for name, frame in (("raw", raw), ("adjusted", adjusted)):
        if not set(symbols).issubset(frame.columns):
            raise ValueError(f"Missing {name} quote ticker or EUR/NOK rate")
        if frame.index.has_duplicates or not frame.index.is_monotonic_increasing:
            raise ValueError(f"Malformed {name} trading-day index")
    if not raw.index.equals(adjusted.index):
        raise ValueError("Yahoo raw and adjusted date indices disagree")
    if session is not None:
        if session != latest_completed_session(asof):
            raise ValueError("Requested session is not the latest completed common close")
        raw = raw.loc[:pd.Timestamp(session)]
        adjusted = adjusted.loc[:pd.Timestamp(session)]
        if verified_closes is not None:
            verified_closes = verified_closes.loc[:pd.Timestamp(session)]
    verified_dates = pd.DatetimeIndex([])
    if verified_closes is not None:
        if config.get("allow_incomplete_pre_anchor_verified_sessions"):
            # Never mix sources within a verified session. Old archives may
            # lack a newly added issuer; preserve the vendor panel for those
            # pre-anchor dates only, while retaining strict post-anchor checks.
            complete = verified_closes.reindex(columns=symbols).notna().all(axis=1)
            historical = verified_closes.index < pd.Timestamp(config["price_anchor_date"])
            verified_closes = verified_closes.loc[complete | ~historical]
        verified_dates = verified_closes.index[verified_closes.index >= raw.index.min()]
        factors = adjusted[symbols].div(raw[symbols])
        raw = with_verified_closes(raw, verified_closes, symbols)
        adjusted = adjusted.reindex(raw.index).copy()
        # Archived overrides are verified sessions without an intervening split or ex-date.
        factors = factors.reindex(raw.index).ffill().loc[verified_dates, symbols]
        if not np.isfinite(factors).all().all() or (factors <= 0).any().any():
            raise ValueError("Missing historical adjustment factor for verified close")
        adjusted.loc[verified_dates, symbols] = raw.loc[verified_dates, symbols] * factors
    local_asof = asof.astimezone(ROME)
    if session is None and local_asof.time() < EARLIEST_SAME_DAY_READ:
        if require_today:
            raise ValueError("Same-day quote panel is unavailable before 18:00 Europe/Rome")
        # A Yahoo daily row can contain intraday marks before the closing auction.
        completed = raw.index < pd.Timestamp(local_asof.date())
        raw = raw.loc[completed]
        adjusted = adjusted.loc[completed]
    common = raw[symbols].dropna(how="any")
    adj_common = adjusted[symbols].dropna(how="any")
    if len(common) < 181 or len(adj_common) < 181:
        raise ValueError("Insufficient complete multi-market history")
    last = common.index[-1]
    if adj_common.index[-1] != last:
        raise ValueError("Raw and adjusted latest common sessions disagree")
    if last.date() > local_asof.date():
        raise ValueError("Quote panel contains a future session")
    if require_today and last.date() != (session or local_asof.date()):
        raise ValueError(f"Stale price panel: {last.date()} rather than the intended session {session or local_asof.date()}")
    if any(raw[t].dropna().index[-1] != last for t in symbols):
        raise ValueError("At least one ticker has stale/mismatched latest close")
    anchor = pd.Timestamp(config["price_anchor_date"])
    if anchor not in common.index or last < anchor:
        raise ValueError("Missing dated market-close anchor for the current ledger")
    if len(common.loc[:last]) < 2:
        raise ValueError("Need previous close for one-day moves")
    previous = common.index[-2]
    prices = common.loc[last]
    base = common.loc[anchor]
    yesterday = common.loc[previous]
    if not np.isfinite(common.loc[[anchor, previous, last], symbols]).all().all():
        raise ValueError("Non-finite price or FX series")
    if (common.loc[[anchor, previous, last], symbols] <= 0).any().any():
        raise ValueError("Non-positive price or FX series")
    eur_quotes = []
    eur_yesterday = []
    eur_base = []
    for ticker in tickers:
        eur_quotes.append(_eur_quote(float(prices[ticker]), ticker, float(prices[FX_TICKER])))
        eur_yesterday.append(_eur_quote(float(yesterday[ticker]), ticker, float(yesterday[FX_TICKER])))
        eur_base.append(_eur_quote(float(base[ticker]), ticker, float(base[FX_TICKER])))

    marks = holdings[["ticker", "name", "sector", "quantity", "currency"]].copy()
    marks["close_local"] = [float(prices[t]) for t in tickers]
    marks["close_eur"] = eur_quotes
    marks["value_eur_yahoo"] = marks.quantity * np.asarray(eur_quotes)
    marks["anchor_close_eur"] = eur_base
    marks["delta_since_anchor_eur"] = marks.quantity * (
        np.asarray(eur_quotes) - np.asarray(eur_base)
    )
    fx_today, fx_previous = float(prices[FX_TICKER]), float(yesterday[FX_TICKER])
    in_nok = marks.currency.eq("NOK")
    marks["price_effect_one_session_eur"] = marks.quantity * (
        marks.close_local - [float(yesterday[t]) for t in tickers]
    ) / np.where(in_nok, fx_previous, 1)
    marks["fx_effect_one_session_eur"] = np.where(
        in_nok, marks.quantity * marks.close_local * (1 / fx_today - 1 / fx_previous), 0
    )
    marks["delta_one_session_eur"] = marks.price_effect_one_session_eur + marks.fx_effect_one_session_eur
    marks["daily_return_pct"] = (
        np.asarray(eur_quotes) / np.asarray(eur_yesterday) - 1
    ) * 100
    if (marks.daily_return_pct.abs() > 40).any():
        raise ValueError("Suspicious daily move >40%; review split/vendor prices")
    if not np.isfinite(marks.select_dtypes(include="number")).all().all():
        raise ValueError("Non-finite derived position value")

    cash = float(config["cash_eur_assumed_unchanged"])
    public_only = config.get("anchor_mode") == "public_close_only"
    quote_equity = float(marks.value_eur_yahoo.sum())
    direct_nav = quote_equity + cash
    anchor_direct_equity = float((marks.quantity * np.asarray(eur_base)).sum())
    anchor_nav = None if public_only else float(config["official_nav_anchor_eur"])
    baseline_gap = None if public_only else (anchor_direct_equity + cash) - anchor_nav
    if not public_only and abs(baseline_gap) > 0.12 * anchor_nav:
        raise ValueError("Yahoo/NextWise anchor gap >12%: manual vendor/FX review")
    change_anchor = float(marks.delta_since_anchor_eur.sum())
    estimate = None if public_only else anchor_nav + change_anchor
    if (estimate is not None and estimate <= 0) or direct_nav <= 0:
        raise ValueError("Invalid implied NAV")

    adjusted_eur = adj_common[tickers].copy()
    adjusted_eur["EQNR.OL"] = adjusted_eur["EQNR.OL"] / adj_common[FX_TICKER]
    if (adjusted_eur <= 0).any().any():
        raise ValueError("Invalid adjusted-price history")
    returns = adjusted_eur.pct_change(fill_method=None).dropna(how="any").tail(TRADING_DAYS)
    if len(returns) < 180:
        raise ValueError("Insufficient common adjusted-return observations")
    if (returns.abs() > 0.45).any().any():
        raise ValueError("Suspicious historical corporate-action adjustment")
    cov = returns.cov().to_numpy() * TRADING_DAYS

    # Risk weights come from the internally consistent Yahoo cross-section,
    # not from pretending the NextWise NAV is a ticker-by-ticker Yahoo statement.
    w = marks.value_eur_yahoo.to_numpy() / direct_nav
    risk_variance = float(w @ cov @ w)
    if not np.isfinite(risk_variance) or risk_variance <= 0:
        raise ValueError("Invalid portfolio variance")
    vol = float(np.sqrt(risk_variance))
    eq_w = marks.value_eur_yahoo.to_numpy() / quote_equity
    marks["yahoo_weight_nav_pct"] = w * 100
    marks["risk_contribution_pct"] = (w * (cov @ w) / risk_variance) * 100
    marks["market_value_eur"] = marks.value_eur_yahoo
    marks["weight_nav_pct"] = w * 100
    marks["weight_equity_pct"] = eq_w * 100
    close_source = "Euronext verified cash close" if last in verified_dates else "Yahoo Finance daily Close"
    prior_source = "Euronext verified cash close" if previous in verified_dates else "Yahoo Finance daily Close"
    marks["source"] = close_source
    nav_check = check_ucits(pd.Series(w, index=marks.ticker))
    equity_check = check_ucits(pd.Series(eq_w, index=marks.ticker))
    path = np.r_[1.0, np.cumprod(1 + returns.to_numpy() @ w)]
    sector_totals = marks.groupby("sector")[["weight_nav_pct", "risk_contribution_pct", "delta_one_session_eur"]].sum()
    summary = {
        "status": "MARKET_DATA_ESTIMATE_NOT_NEXTWISE",
        "quote_date": last.date().isoformat(),
        "previous_quote_date": previous.date().isoformat(),
        "generated_at_rome": asof.astimezone(ROME).isoformat(timespec="seconds"),
        "positions_as_of": config["position_as_of"],
        "holdings_count": len(tickers),
        "share_quantities_frozen_after_user_report": True,
        "last_observed_nextwise_nav_eur": anchor_nav,
        "last_observed_nextwise_date": None if public_only else config["price_anchor_date"],
        "last_observed_nextwise_cash_eur": None if public_only else cash,
        "assumed_cash_eur": cash,
        "cash_assumption_date": config.get("cash_assumption_date", config["price_anchor_date"]),
        "cash_basis": config.get("cash_basis", "Historical public cash assumption"),
        "anchor_mode": config.get("anchor_mode", "historical_nextwise"),
        "public_close_anchor_nav_eur": anchor_direct_equity + cash,
        "trade_day_fixed_weights_only": previous < pd.Timestamp(config["position_as_of"]) <= last,
        "direct_equity_eur": quote_equity,
        "direct_nav_eur": direct_nav,
        "yahoo_direct_equity_eur": quote_equity,
        "yahoo_direct_nav_eur": direct_nav,
        "yahoo_to_nextwise_anchor_gap_eur": baseline_gap,
        "indicative_nav_from_dated_nextwise_anchor_eur": estimate,
        "indicative_change_since_anchor_eur": change_anchor,
        "indicative_change_previous_common_session_eur": float(marks.delta_one_session_eur.sum()),
        "price_effect_previous_common_session_eur": float(marks.price_effect_one_session_eur.sum()),
        "fx_effect_previous_common_session_eur": float(marks.fx_effect_one_session_eur.sum()),
        "return_previous_common_session_pct": float(
            marks.delta_one_session_eur.sum() / (cash + marks.quantity @ np.asarray(eur_yesterday)) * 100
        ),
        "annualized_volatility_pct_model": vol * 100,
        "gaussian_var_1d_95_eur_model": 1.64485362695 * vol / np.sqrt(TRADING_DAYS) * direct_nav,
        "hhi_equity_normalized_model": float(np.sum(eq_w ** 2)),
        "hhi_nav_excluding_cash_model": float(w @ w),
        "hhi_nav_including_cash_bucket_model": float(w @ w + (cash / direct_nav) ** 2),
        "ucits_direct_issuers_nav_model": vars(nav_check),
        "ucits_direct_issuers_equity_model": vars(equity_check),
        "max_drawdown_fixed_weight_history_pct_model": float((path / np.maximum.accumulate(path) - 1).min() * 100),
        "sector_attribution_model": sector_totals.to_dict(orient="index"),
        "diversification_ratio_model": float((w @ np.sqrt(np.diag(cov))) / vol),
        "cash_weight_pct_model": float(cash / direct_nav * 100),
        "equity_weight_pct_model": float(quote_equity / direct_nav * 100),
        "paris_listing_pct_nav_model": float(np.sum(w[marks.ticker.str.endswith(".PA")]) * 100),
        "fx_nok_per_eur": float(prices[FX_TICKER]),
        "fx_source": fx_source,
        "close_source": close_source,
        "previous_close_source": prior_source,
        "risk_history_sessions": len(returns),
        "risk_history_start": adjusted_eur.index[-len(returns)-1].date().isoformat(),
        "data_provider": f"{close_source}; {fx_source}; Yahoo Finance adjusted history for risk",
        "valuation_caveat": "External, delayed quotes; " + config.get("data_caveat", "Not official NAV, broker P&L or an executable quote."),
    }
    return summary, marks


def save_watch_report(summary: dict, positions: pd.DataFrame, output_dir: Path) -> None:
    date = summary["quote_date"]
    index = output_dir / "latest_summary.json"
    if not advances_publication(index, date, summary["close_source"]):
        return
    output_dir.mkdir(parents=True, exist_ok=True)
    best = positions[positions.delta_one_session_eur > 0].sort_values("delta_one_session_eur", ascending=False).head(5)
    worst = positions[positions.delta_one_session_eur < 0].sort_values("delta_one_session_eur", ascending=True).head(5)
    lines = [
        f"# Project Alpha — market price study ({date})",
        "",
        f"> **Student research estimate — NOT NextWise.** {summary['close_source']}.",
        f"> {summary['holdings_count']} quantities frozen as of {summary['positions_as_of']};",
        f"> cash held at the public {summary['cash_assumption_date']} baseline.",
        "",
        "## Indicative portfolio measures",
        "",
        (f"- Public close reference: EUR {summary['public_close_anchor_nav_eur']:,.2f}; no official account anchor."
         if summary.get("anchor_mode") == "public_close_only" else
         f"- Historical NextWise NAV anchor ({summary['last_observed_nextwise_date']}): EUR {summary['last_observed_nextwise_nav_eur']:,.2f}."),
        (f"- Model cash basis: {summary['cash_basis']}"
         if summary.get("anchor_mode") == "public_close_only" else
         f"- **Indicative** NAV based on price differences since anchor: EUR {summary['indicative_nav_from_dated_nextwise_anchor_eur']:,.2f}."),
        ("- Trade-date close-to-close attribution holds the new quantities fixed: not actual execution-day P&L."
         if summary.get("trade_day_fixed_weights_only") else "- Close-to-close attribution holds the documented quantities fixed."),
        f"- Indicative price effect since the anchor: EUR {summary['indicative_change_since_anchor_eur']:+,.2f}.",
        f"- Move from {summary['previous_quote_date']} ({summary['previous_close_source']}): EUR {summary['indicative_change_previous_common_session_eur']:+,.2f} ({summary['return_previous_common_session_pct']:+.3f}%).",
        f"- Local prices: EUR {summary['price_effect_previous_common_session_eur']:+,.2f}. Exchange-rate effect: EUR {summary['fx_effect_previous_common_session_eur']:+,.2f}.",
        f"- Frozen assumed cash: EUR {summary['assumed_cash_eur']:,.2f}.",
        f"- Direct external equity value: EUR {summary['direct_equity_eur']:,.2f}.",
        f"- External marks plus assumed cash: EUR {summary['direct_nav_eur']:,.2f}.",
        "",
        "## Historical risk analysis — model outputs only",
        "",
        f"- Annualized volatility: {summary['annualized_volatility_pct_model']:.2f}%.",
        f"- Parametric 1-day 95% VaR: EUR {summary['gaussian_var_1d_95_eur_model']:,.2f}.",
        f"- Drawdown at fixed current weights: {summary['max_drawdown_fixed_weight_history_pct_model']:.2f}%.",
        f"- Risk window: {summary['risk_history_sessions']} common returns from prices dated {summary['risk_history_start']} through {date}.",
        f"- HHI on equity weights: {summary['hhi_equity_normalized_model']:.5f}. HHI on NAV weights with a separate cash bucket: {summary['hhi_nav_including_cash_bucket_model']:.5f}.",
        f"- Diversification ratio: {summary['diversification_ratio_model']:.3f}.",
        f"- Equity / assumed cash: {summary['equity_weight_pct_model']:.2f}% / {summary['cash_weight_pct_model']:.2f}%.",
        f"- Paris listed share of model NAV: {summary['paris_listing_pct_nav_model']:.2f}% (internal monitor only).",
        f"- EUR/NOK: {summary['fx_nok_per_eur']:.4f} NOK per EUR ({summary['fx_source']}).",
        "",
        "## Biggest one-session contributions — not trades",
        "",
        "| Largest positive | Indicative EUR |",
        "|---|---:|",
    ]
    for _, row in best.iterrows():
        lines.append(f"| {row.ticker} | {row.delta_one_session_eur:+.2f} |")
    lines += ["", "| Largest negative | Indicative EUR |", "|---|---:|"]
    for _, row in worst.iterrows():
        lines.append(f"| {row.ticker} | {row.delta_one_session_eur:+.2f} |")
    lines += [
        "", "## Concentration and sector attribution", "",
        "| Basis | Largest weight | Sum of weights strictly above 5% | Direct issuer 5/10/40 |",
        "|---|---:|---:|---|",
    ]
    for label, key in [("Securities + cash", "nav"), ("Securities only", "equity")]:
        check = summary[f"ucits_direct_issuers_{key}_model"]
        outcome = "Within limits" if check["compliant"] else "Above limits"
        lines.append(f"| {label} | {check['max_weight']:.2%} | {check['sum_above_threshold']:.2%} | {outcome} |")
    lines += [
        "", "Each holding represents a distinct issuer in this equity ledger. The two bases are research checks.",
        "", "| Sector | NAV weight | Risk contribution | Day move EUR |", "|---|---:|---:|---:|",
    ]
    for sector, stats in sorted(
        summary["sector_attribution_model"].items(), key=lambda item: -item[1]["weight_nav_pct"]
    ):
        lines.append(
            f"| {sector} | {stats['weight_nav_pct']:.2f}% | "
            f"{stats['risk_contribution_pct']:.2f}% | {stats['delta_one_session_eur']:+.2f} |"
        )
    lines += [
        "", "## All holdings", "",
        "| Ticker | Qty | Currency | Market value EUR | Day change EUR | NAV weight |",
        "|---|---:|---|---:|---:|---:|",
    ]
    for _, row in positions.iterrows():
        lines.append(
            f"| {row.ticker} | {int(row.quantity)} | {row.currency} | "
            f"{row.market_value_eur:,.2f} | {row.delta_one_session_eur:+,.2f} | "
            f"{row.weight_nav_pct:.2f}% |"
        )
    lines += [
        "", "## Limitations and next research tasks", "",
        "- Quotes may be delayed or revised. The reported date is a market session, not a live NextWise value.",
        "- This model cannot detect new NextWise purchases, sales, dividends or changes in available cash.",
        "- The anchored estimate does not create official position-level acquisition P&L.",
        "- NOK/EUR conversion and prices adjusted for dividends/splits can diverge from simulation accounting.",
        "- Do not infer missing historical acquisition prices from market closes or later confirmed fills.",
        "- Before acting on a signal, compare the latest company disclosures and executable NextWise quote.",
        "- If actual quantities or cash change, update the dated ledger and monitor configuration first.",
        "- This code does **not** place, cancel, or modify virtual orders.", "",
    ]
    report = "\n".join(lines)
    (output_dir / f"{date}.md").write_text(report, encoding="utf-8")
    (output_dir / "latest.md").write_text(report, encoding="utf-8")
    positions.to_csv(output_dir / f"positions_{date}.csv", index=False, float_format="%.8f")
    positions.to_csv(output_dir / "latest_positions.csv", index=False, float_format="%.8f")
    index.write_text(
        json.dumps(summary, indent=2, allow_nan=False, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config", type=Path, default=ROOT / "data" / "market_watch_config.json"
    )
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "reports" / "market_watch"
    )
    parser.add_argument(
        "--allow-stale", action="store_true",
        help="Diagnostic only: label the actual previous quote date, never as live.",
    )
    parser.add_argument("--verified-closes", type=Path, default=VERIFIED_CLOSES)
    parser.add_argument("--session", type=date.fromisoformat, help="Latest completed common session; permits safe delayed publication.")
    args = parser.parse_args()
    if args.session is not None and args.allow_stale:
        parser.error("--session and --allow-stale cannot be combined")
    reason = skip_reason(datetime.now(ROME), args.output_dir / "latest_summary.json", session=args.session)
    if reason and not args.allow_stale:
        print(f"Skipped: {reason}")
        return

    config, positions = read_watch_inputs(args.config)
    raw, adjusted = download_yahoo(positions.ticker.tolist(), include_fx=False)
    asof = datetime.now(ROME)
    fx = download_ecb_nok(raw.index.min(), pd.Timestamp(asof.date()))
    raw[FX_TICKER] = adjusted[FX_TICKER] = fx.reindex(raw.index)
    result, marks = analyze_quotes(
        config, positions, raw, adjusted, asof,
        require_today=not args.allow_stale, session=args.session,
        verified_closes=load_verified_closes(args.verified_closes),
        fx_source="ECB EUR/NOK reference rate",
    )
    save_watch_report(result, marks, args.output_dir)
    print(
        f"Market-price estimate as of {result['quote_date']}: "
        f"EUR {result['direct_nav_eur']:,.2f}. "
        "NOT official NextWise value. No orders."
    )


if __name__ == "__main__":
    main()
