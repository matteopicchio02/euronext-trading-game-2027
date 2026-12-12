"""Offline case study of the 8 December rebalance and 11 December energy decline."""
from pathlib import Path

import numpy as np
import pandas as pd

from alpha.ledger import replay_confirmed_trades

ROOT = Path(__file__).resolve().parents[1]
SESSIONS = ("2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11")
PRODUCERS = ["ENI.MI", "EQNR.OL", "TTE.PA"]
# Fixed inputs from the dated reports. Keep this study independent of future ledgers.
LEDGER = {
    "prior_portfolio_file": "data/positions_after_buys_2026-11-20.csv",
    "trade_events_file": "data/trade_events_2026-12-08.csv",
    "position_quantity_column": "quantity_after_user_report",
    "position_as_of": SESSIONS[0],
}
PUBLIC_CASH = 8345.63
# EUR prices displayed in each archived report, rounded to cents.
EXSA = [64.90, 65.15, 64.36, 63.96]


def by_ticker(path):
    frame = pd.read_csv(path, index_col="ticker").sort_index()
    if not frame.index.is_unique or frame.index.hasnans:
        raise ValueError(f"{path}: invalid ticker index")
    return frame


def read_marks(root, day, quantities):
    file = root / "reports" / "market_watch" / f"positions_{day}.csv"
    marks = by_ticker(file)
    if not marks.quantity.equals(quantities):
        raise ValueError(f"{day}: changed ticker set or quantities")
    prices = marks.close_eur
    if not np.isfinite(prices).all() or (prices <= 0).any():
        raise ValueError(f"{day}: invalid EUR marks")
    if not np.allclose(prices * quantities, marks.market_value_eur, rtol=0, atol=1e-5):
        raise ValueError(f"{day}: position values do not reconcile")
    return marks


def study(root=ROOT):
    after = by_ticker(root / "data/positions_after_rebalance_2026-12-08.csv")
    quantities = after[LEDGER["position_quantity_column"]]
    cash_flow = float(replay_confirmed_trades(root, LEDGER, quantities.to_dict()))
    prior = by_ticker(root / LEDGER["prior_portfolio_file"])[quantities.name]
    records = []
    previous = None
    for day, benchmark in zip(SESSIONS, EXSA, strict=True):
        marks = read_marks(root, day, quantities)
        equity = quantities @ marks.close_eur
        if previous is None:
            initial_equity = equity
        else:
            change = quantities * (marks.close_eur - previous.close_eur)
            if not np.allclose(change, marks.delta_one_session_eur, rtol=0, atol=1e-5):
                raise ValueError(f"{day}: inconsistent daily attribution")
        nav = equity + PUBLIC_CASH
        hold = prior @ marks.close_eur + (PUBLIC_CASH - cash_flow)
        records.append({
            "session": day,
            "model_eur": nav,
            "unchanged_eur": hold,
            "rebalance_effect_eur": nav - hold,
            "matched_etf_eur": PUBLIC_CASH + initial_equity * benchmark / EXSA[0],
            "producers_eur": marks.loc[PRODUCERS, "market_value_eur"].sum(),
        })
        previous = marks
    return pd.DataFrame(records).set_index("session")


if __name__ == "__main__":
    print(study().to_csv(float_format="%.6f"), end="")
