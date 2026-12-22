"""Replay confirmed share changes and reconcile gross trade cash flows exactly."""
from decimal import Decimal
import csv
from pathlib import Path


def replay_confirmed_trades(root: Path, config: dict, expected: dict) -> Decimal:
    with (root / config["prior_portfolio_file"]).open(encoding="utf-8", newline="") as handle:
        prior = {r["ticker"]: int(r[config["position_quantity_column"]]) for r in csv.DictReader(handle)}
    cash = Decimal("0")
    with (root / config["trade_events_file"]).open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["status"] != "EXECUTED_USER_CONFIRMED" or row["event_date"] != config["position_as_of"]:
                raise ValueError("Unconfirmed or misdated trade")
            ticker = row["ticker"]
            q = int(row["quantity"])
            price = Decimal(row["execution_price_eur"])
            gross = Decimal(row["gross_eur"])
            if q <= 0 or price <= 0 or gross != q * price:
                raise ValueError("Invalid execution or gross amount")
            if row["side"] == "BUY":
                prior[ticker] = prior.get(ticker, 0) + q
                cash -= gross
            elif row["side"] == "SELL":
                if ticker not in prior:
                    raise ValueError("Sell of an unknown holding")
                prior[ticker] -= q
                cash += gross
            else:
                raise ValueError("Unknown trade side")
            if prior[ticker] <= 0:
                raise ValueError("Unexpected fully exited or short position")
    if prior != expected:
        raise ValueError("Active quantities disagree with confirmed execution ledger")
    return cash
