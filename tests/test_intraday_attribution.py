"""Regression checks for the 15 December 10:30 external research snapshot."""
import pandas as pd
import pytest

from scripts.intraday_attribution import ROOT, load_window, render, study

ARCHIVE = ROOT / "reports/intraday"


def test_replay_intraday_report():
    rows, stats = study()
    assert len(rows) == 23
    assert rows.equity_pct.sum() == pytest.approx(100)
    assert rows.risk_share_prior_close_pct.sum() == pytest.approx(100)
    assert rows.loc["PRY.MI", "change_eur"] == pytest.approx(18 * (100.50 - 103.75))
    assert rows.loc["EQNR.OL", "change_eur"] == pytest.approx(49 * (366.7 / 10.81347 - 369.5 / 10.7695))
    assert rows.drop("EQNR.OL").currency_eur.eq(0).all()
    assert stats["change_eur"] == pytest.approx(stats["price_eur"] + stats["fx_eur"], abs=1e-5)
    assert stats["change_eur"] == pytest.approx(-75.88, abs=.005)
    assert stats["rebalance_effect_eur"] == pytest.approx(18.02, abs=.005)
    assert stats["equity_over5_pct"] == pytest.approx(37.0553, abs=.0001)
    assert stats["nav_over5_pct"] == 0
    assert stats["matched_pct"] == pytest.approx((640.45 / 642.16 - 1) * 83.54534675)
    assert render() == (ARCHIVE / "2026-12-15_1030.md").read_text()


@pytest.mark.parametrize("error", ["old", "future", "missing", "duplicate", "fx", "nan"])
def test_reject_incomplete_and_misaligned_marks(tmp_path, error):
    table = pd.read_csv(ARCHIVE / "marks_2026-12-15_1030.csv", index_col="symbol")
    names = table.index.drop(["EURNOK=X", "^STOXX"])
    if error in ("old", "future"):
        minute = "24" if error == "old" else "30"
        table.loc["AI.PA", "last_minute_rome"] = f"2026-12-15T10:{minute}:00+01:00"
    elif error == "missing":
        table = table.drop("^STOXX")
    elif error == "duplicate":
        table = pd.concat([table, table.iloc[:1]])
    elif error == "fx":
        table.loc["EURNOK=X", "price"] = 0
    else:
        table.loc["PRY.MI", "price"] = float("nan")
    file = tmp_path / "marks.csv"
    table.to_csv(file)
    with pytest.raises(ValueError):
        load_window(file, names)
