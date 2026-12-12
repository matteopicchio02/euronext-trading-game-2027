"""Verify that the current report files describe the same portfolio and session."""

import json
from pathlib import Path

import pytest

from scripts.market_close_sources import advances_publication
from scripts.published_portfolio import load_published_portfolio


ROOT = Path(__file__).resolve().parents[1]


def test_published_positions_match_the_ledger_and_archive():
    summary, positions = load_published_portfolio(ROOT, allow_historical=True)
    date = summary["quote_date"]
    directory = ROOT / "reports" / "market_watch"
    assert date == max(path.stem for path in directory.glob("20??-??-??.md"))
    assert (directory / "latest.md").read_bytes() == (directory / f"{date}.md").read_bytes()
    assert (directory / "latest_positions.csv").read_bytes() == (
        directory / f"positions_{date}.csv"
    ).read_bytes()
    assert positions.risk_contribution_pct.sum() == pytest.approx(100, abs=1e-5)
    assert positions.weight_equity_pct.sum() == pytest.approx(100, abs=1e-5)
    assert positions.weight_nav_pct.sum() == pytest.approx(summary["equity_weight_pct_model"])


def test_candidate_report_matches_its_dated_archive():
    directory = ROOT / "reports" / "watchlist"
    latest = json.loads((directory / "latest.json").read_text())
    date = latest["quote_date"]
    assert date == max(path.stem for path in directory.glob("20??-??-??.md"))
    assert (directory / "latest.md").read_bytes() == (directory / f"{date}.md").read_bytes()


@pytest.mark.parametrize("source_field", ["close_source", "source"])
def test_old_and_unverified_republications_are_rejected(tmp_path, source_field):
    index = tmp_path / "latest.json"
    verified = "Euronext verified cash close"
    yahoo = "Yahoo Finance daily Close"
    assert advances_publication(index, "2026-12-01", yahoo)
    index.write_text(json.dumps({"quote_date": "2026-12-01", source_field: verified}))
    assert not advances_publication(index, "2026-11-30", verified)
    assert not advances_publication(index, "2026-12-01", yahoo)
    assert advances_publication(index, "2026-12-01", verified)
    assert advances_publication(index, "2026-12-02", yahoo)


def test_current_research_sources_and_shared_quotes():
    summary, positions = load_published_portfolio(ROOT, allow_historical=True)
    watch = json.loads((ROOT / "reports/watchlist/latest.json").read_text())
    assert summary["status"] == "MARKET_DATA_ESTIMATE_NOT_NEXTWISE"
    assert set(positions.source) == {summary["close_source"]}
    assert summary["fx_nok_per_eur"] > 0
    assert summary["fx_source"]
    for row in positions.itertuples():
        rate = summary["fx_nok_per_eur"] if row.currency == "NOK" else 1
        assert row.close_eur == pytest.approx(row.close_local / rate, abs=1e-7)
        assert row.market_value_eur == pytest.approx(row.quantity * row.close_eur, abs=1e-5)
    if watch["quote_date"] == summary["quote_date"]:
        marks = positions.set_index("ticker")
        for entry in watch["entries"]:
            if entry["ticker"] in marks.index:
                row = marks.loc[entry["ticker"]]
                assert entry["close_eur"] == pytest.approx(row.close_eur, abs=1e-6)
                assert entry["reported_held_quantity"] == row.quantity
