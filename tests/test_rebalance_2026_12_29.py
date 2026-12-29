"""29 December virtual trade ledger and historical-publication guard."""
from decimal import Decimal
from pathlib import Path
import json
import pytest
from alpha.ledger import replay_confirmed_trades
from scripts.holdings_market_watch import read_watch_inputs
from scripts.published_portfolio import load_published_portfolio

ROOT = Path(__file__).resolve().parents[1]

def test_confirmed_29_december_replay():
    active = ROOT / "data/market_watch_config.json"
    cfg, p = read_watch_inputs(active)
    if cfg["position_as_of"] != "2026-12-29":
        cfg, p = read_watch_inputs(ROOT / "data/market_watch_config_2026-12-29.json")
    q = p.set_index("ticker").quantity.to_dict()
    assert len(q) == 24
    assert (q["CS.PA"], q["KRX.IR"]) == (39, 9)
    assert replay_confirmed_trades(ROOT, cfg, q) == Decimal("23.40")
    prior = json.loads((ROOT / "data/market_watch_config_2026-12-22.json").read_text())
    assert Decimal(str(cfg["cash_eur_assumed_unchanged"])) == Decimal(str(prior["cash_eur_assumed_unchanged"])) + Decimal("23.40")
    assert cfg["official_nav_anchor_eur"] is None
    with pytest.raises(ValueError, match="disagree"):
        replay_confirmed_trades(ROOT, cfg, {**q,"CS.PA":47})

def test_pre_rotation_publication_never_claims_current_holdings():
    cfg = json.loads((ROOT / "data/market_watch_config.json").read_text())
    raw = json.loads((ROOT / "reports/market_watch/latest_summary.json").read_text())
    if raw["positions_as_of"] < cfg["position_as_of"]:
        with pytest.raises(ValueError, match="predates active holdings"):
            load_published_portfolio(ROOT)
        summary, _ = load_published_portfolio(ROOT, allow_historical=True)
        assert summary["historical_relative_to_active_ledger"]
