"""Confirmed rebalance replay and model cash invariants."""
from decimal import Decimal
from pathlib import Path
import json
import pytest
from alpha.ledger import replay_confirmed_trades
from scripts.holdings_market_watch import read_watch_inputs
from scripts.published_portfolio import load_published_portfolio
from scripts.watchlist_price_review import load_rules

ROOT = Path(__file__).resolve().parents[1]

def test_confirmed_rebalance_replays():
    cfg, p = read_watch_inputs(ROOT / "data/market_watch_config_2026-12-08.json")
    q = p.set_index("ticker").quantity.to_dict()
    assert len(q) == 23
    assert {t: q[t] for t in ("UCB.BR", "OR.PA", "HEIA.AS", "LI.PA", "AD.AS")} == {
        "UCB.BR": 6, "OR.PA": 4, "HEIA.AS": 26, "LI.PA": 29, "AD.AS": 37}
    assert replay_confirmed_trades(ROOT, cfg, q) == Decimal("8.77")
    assert cfg["cash_eur_assumed_unchanged"] == pytest.approx(8345.63)
    assert cfg["official_nav_anchor_eur"] is None
    with pytest.raises(ValueError, match="disagree"):
        replay_confirmed_trades(ROOT, cfg, {**q, "AD.AS": 25})

def test_watchlist_and_stale_close_gate():
    watch = load_rules(ROOT / "data/price_review_levels_2026-12-08.json")
    assert watch["rules"][0]["reported_held_quantity"] == 37
    report = json.loads((ROOT / "reports/market_watch/latest_summary.json").read_text())
    if report["positions_as_of"] < "2026-12-08":
        with pytest.raises(ValueError, match="predates active holdings"):
            load_published_portfolio(ROOT)
        historical, _ = load_published_portfolio(ROOT, allow_historical=True)
        assert historical["historical_relative_to_active_ledger"]


def test_first_complete_post_trade_close_is_public_only(tmp_path):
    from datetime import datetime
    from zoneinfo import ZoneInfo
    import numpy as np
    import pandas as pd
    from scripts.holdings_market_watch import FX_TICKER, analyze_quotes, save_watch_report

    cfg, p = read_watch_inputs(ROOT / "data/market_watch_config_2026-12-08.json")
    dates = pd.bdate_range("2025-09-01", "2026-12-08")
    rng = np.random.default_rng(20261208)
    columns = {t: 100 * np.exp(np.cumsum(rng.normal(0, .003, len(dates)))) for t in p.ticker}
    columns[FX_TICKER] = np.full(len(dates), 10.7)
    raw = pd.DataFrame(columns, index=dates)
    asof = datetime(2026, 12, 8, 21, tzinfo=ZoneInfo("Europe/Rome"))
    summary, marks = analyze_quotes(cfg, p, raw, raw.copy(), asof)
    assert summary["positions_as_of"] == "2026-12-08"
    assert summary["quote_date"] == "2026-12-08"
    assert summary["trade_day_fixed_weights_only"]
    assert summary["last_observed_nextwise_nav_eur"] is None
    assert summary["indicative_nav_from_dated_nextwise_anchor_eur"] is None
    assert summary["direct_nav_eur"] == pytest.approx(marks.market_value_eur.sum() + 8345.63)
    assert summary["public_close_anchor_nav_eur"] == pytest.approx(summary["direct_nav_eur"])
    assert marks.risk_contribution_pct.sum() == pytest.approx(100)
    assert summary["diversification_ratio_model"] > 0
    save_watch_report(summary, marks, tmp_path)
    assert "not actual execution-day P&L" in (tmp_path / "latest.md").read_text()
    with pytest.raises(ValueError, match="Missing dated market-close anchor"):
        analyze_quotes(cfg, p, raw.iloc[:-1], raw.iloc[:-1].copy(), asof, require_today=False)
