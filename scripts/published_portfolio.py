"""Read and reconcile the latest public market-watch publication."""

import json
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def load_published_portfolio(root: Path = ROOT, *, allow_historical: bool = False) -> tuple[dict, pd.DataFrame]:
    directory = root / "reports" / "market_watch"
    summary = json.loads((directory / "latest_summary.json").read_text())
    positions = pd.read_csv(directory / "latest_positions.csv")
    config = json.loads((root / "data" / "market_watch_config.json").read_text())
    if summary["positions_as_of"] != config["position_as_of"]:
        if not allow_historical or summary["positions_as_of"] >= config["position_as_of"]:
            raise ValueError("Latest complete market report predates active holdings; wait for reconciled close")
        historical = root / "data" / f"market_watch_config_{summary['positions_as_of']}.json"
        config = json.loads(historical.read_text())
        if config["position_as_of"] != summary["positions_as_of"]:
            raise ValueError("Historical configuration date mismatch")
        summary["historical_relative_to_active_ledger"] = True
    else:
        summary["historical_relative_to_active_ledger"] = False
    quantities = pd.read_csv(root / config["portfolio_file"]).set_index("ticker")
    quantities = quantities[config["position_quantity_column"]].sort_index().rename("quantity")
    observed = positions.set_index("ticker").quantity.sort_index()
    if not positions.ticker.is_unique or not quantities.index.is_unique:
        raise ValueError("Duplicate ticker in published positions or quantity ledger")
    if (
        not observed.index.equals(quantities.index)
        or not np.array_equal(observed, quantities)
        or len(positions) != summary["holdings_count"]
    ):
        raise ValueError("Published positions disagree with the confirmed quantity ledger")
    if summary["positions_as_of"] != config["position_as_of"]:
        raise ValueError("Published report refers to a different position date")
    values = positions.market_value_eur
    nav = summary["direct_nav_eur"]
    if not np.isfinite(values).all() or (values <= 0).any() or not np.isfinite(nav) or nav <= 0:
        raise ValueError("Invalid public market value or estimated NAV")
    equity = values.sum()
    if not np.isclose(equity, summary["direct_equity_eur"], rtol=0, atol=0.01):
        raise ValueError("Position values do not sum to published equity")
    if not np.isclose(
        equity + summary["assumed_cash_eur"], nav, rtol=0, atol=0.01
    ) or not np.allclose(positions.weight_nav_pct / 100, values / nav, rtol=0, atol=1e-8):
        raise ValueError("Cash, estimated NAV or published weights do not reconcile")
    if not np.isclose(
        positions.delta_one_session_eur.sum(),
        summary["indicative_change_previous_common_session_eur"],
        rtol=0, atol=0.01,
    ) or not np.allclose(
        positions.delta_one_session_eur,
        positions.price_effect_one_session_eur + positions.fx_effect_one_session_eur,
        rtol=0, atol=1e-6,
    ):
        raise ValueError("Local-price and FX attribution do not reconcile")
    return summary, positions
