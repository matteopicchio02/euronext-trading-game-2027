"""Regression checks for the 22 December execution and new Dublin listing."""
from decimal import Decimal
from pathlib import Path
import numpy as np
import pandas as pd
import pytest
from datetime import datetime
from zoneinfo import ZoneInfo
from alpha.ledger import replay_confirmed_trades
from scripts.holdings_market_watch import read_watch_inputs, analyze_quotes, FX_TICKER

ROOT = Path(__file__).resolve().parents[1]

def test_execution_replay_and_cash():
    cfg, p = read_watch_inputs(ROOT / "data/market_watch_config_2026-12-22.json")
    q = p.set_index("ticker").quantity.to_dict()
    assert len(q) == 24
    assert {t:q[t] for t in ("HEIA.AS","ML.PA","KRX.IR","UNA.AS")} == {
        "HEIA.AS":18,"ML.PA":50,"KRX.IR":5,"UNA.AS":28}
    assert replay_confirmed_trades(ROOT, cfg, q) == Decimal("119.75")
    assert cfg["cash_eur_assumed_unchanged"] == pytest.approx(8465.38)
    assert p.set_index("ticker").loc["KRX.IR","currency"] == "EUR"
    with pytest.raises(ValueError, match="disagree"):
        replay_confirmed_trades(ROOT, cfg, {**q,"KRX.IR":4})

def test_first_close_and_old_incomplete_verified_panel():
    cfg,p = read_watch_inputs(ROOT / "data/market_watch_config_2026-12-22.json")
    dates = pd.bdate_range("2025-09-01","2026-12-22")
    rng = np.random.default_rng(42)
    raw = pd.DataFrame({t:100*np.exp(np.cumsum(rng.normal(0,.003,len(dates)))) for t in p.ticker},index=dates)
    raw[FX_TICKER] = 10.7
    old = raw.loc[["2026-11-30"]].drop(columns="KRX.IR")
    now = datetime(2026,12,22,21,tzinfo=ZoneInfo("Europe/Rome"))
    result, marks = analyze_quotes(cfg,p,raw,raw.copy(),now,verified_closes=old)
    assert result["holdings_count"] == 24
    assert result["quote_date"] == "2026-12-22"
    assert result["trade_day_fixed_weights_only"]
    assert result["direct_nav_eur"] == pytest.approx(marks.market_value_eur.sum()+8465.38)
    with pytest.raises(ValueError,match="does not cover every required ticker"):
        analyze_quotes(cfg,p,raw,raw.copy(),now,verified_closes=raw.tail(1).drop(columns="KRX.IR"))


def test_default_universe_uses_active_ledger():
    from scripts.run_screen import DEFAULT_WATCHLIST, load_research_universe
    _, holdings = read_watch_inputs(ROOT / "data/market_watch_config.json")
    universe = load_research_universe(DEFAULT_WATCHLIST).set_index("yahoo_ticker")
    assert universe.index.is_unique
    assert set(holdings.ticker) <= set(universe.index)
    assert {"INGA.AS", "KRX.IR", "UNA.AS"} <= set(universe.index)
    assert universe.loc["KRX.IR", "sector"] == "Industrials"
    assert universe.loc["SRG.MI", "sector"] == "Energy"
    assert universe.loc["OR.PA", "sector"] == "Consumer Discretionary"
