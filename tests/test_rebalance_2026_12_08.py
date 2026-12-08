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
    cfg, p = read_watch_inputs(ROOT / "data/market_watch_config.json")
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
