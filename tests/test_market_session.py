"""Regression cases for premature, weekend and duplicate close jobs."""

from datetime import date, datetime, timezone
import json
import sys
from unittest.mock import patch

import pytest

from scripts import holdings_market_watch, watchlist_price_review
from scripts.market_session import ROME, is_common_session, skip_reason


@pytest.mark.parametrize("day", [
    "2026-05-04", "2026-12-12", "2026-12-13", "2026-12-24", "2026-12-25", "2026-12-28", "2026-12-31",
    "2027-01-01", "2027-03-25", "2027-03-26", "2027-03-29",
    "2027-05-03", "2027-12-27", "2027-12-28",
])
def test_no_common_session(day):
    assert not is_common_session(date.fromisoformat(day))


@pytest.mark.parametrize("day", [
    "2026-05-05", "2026-12-08", "2026-12-11", "2026-12-14", "2027-03-24",
    "2027-04-30", "2027-05-04", "2027-12-29",
])
def test_regular_cash_or_oslo_half_day(day):
    assert is_common_session(date.fromisoformat(day))


@pytest.mark.parametrize("month, hour", [(12, 17), (6, 16)])
def test_rome_cutoff_with_dst(tmp_path, month, hour):
    index = tmp_path / "latest.json"
    now = datetime(2026, month, 11, hour, tzinfo=timezone.utc)
    assert skip_reason(now, index) is None
    assert "before 18:00" in skip_reason(now.replace(hour=hour-1, minute=59), index)


@pytest.mark.parametrize("module", [holdings_market_watch, watchlist_price_review])
@pytest.mark.parametrize("day,hour", [(11, 11), (12, 12), (12, 21)])
def test_early_and_weekend_commands_do_not_request_quotes(module, day, hour, tmp_path, capsys):
    argv = [module.__name__, "--output-dir", str(tmp_path)]
    with patch.object(sys, "argv", argv), patch.object(module, "datetime") as clock:
        clock.now.return_value = datetime(2026, 12, day, hour, tzinfo=ROME)
        with patch.object(holdings_market_watch, "download_yahoo") as download, \
                patch.object(watchlist_price_review, "load_rules") as rules:
            module.main()
            download.assert_not_called()
            rules.assert_not_called()
    assert "Skipped" in capsys.readouterr().out
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize("index_name", ["latest.json", "latest_summary.json"])
def test_repeat_preserves_publication_and_detects_broken_mirror(tmp_path, index_name):
    now = datetime(2026, 12, 11, 22, tzinfo=ROME)
    index = tmp_path / index_name
    index.write_text(json.dumps({"quote_date": "2026-12-10"}))
    assert skip_reason(now, index) is None
    index.write_text(json.dumps({"quote_date": "2026-12-11"}))
    for filename in ["latest.md", "2026-12-11.md", "latest_positions.csv", "positions_2026-12-11.csv"]:
        (tmp_path / filename).write_text("matched")
    assert "already published" in skip_reason(now, index)
    alias = "latest.md" if index_name == "latest.json" else "latest_positions.csv"
    (tmp_path / alias).write_text("mismatch")
    with pytest.raises(ValueError, match="Inconsistent"):
        skip_reason(now, index)


def test_open_session_errors_are_not_suppressed(tmp_path):
    with patch.object(sys, "argv", ["market", "--output-dir", str(tmp_path), "--config", str(holdings_market_watch.ROOT / "data/market_watch_config_2026-12-22.json")]), \
            patch.object(holdings_market_watch, "datetime") as clock, \
            patch.object(holdings_market_watch, "download_yahoo", side_effect=ValueError("missing prices")):
        clock.now.return_value = datetime(2026, 12, 22, 21, tzinfo=ROME)
        with pytest.raises(ValueError, match="missing prices"):
            holdings_market_watch.main()
    assert not list(tmp_path.iterdir())

@pytest.mark.parametrize("clock,expected", [
    ("2026-12-23T02:28:00", "2026-12-22"),
    ("2026-12-23T18:00:00", "2026-12-23"),
    ("2026-12-24T21:00:00", "2026-12-23"),
    ("2026-12-25T21:00:00", "2026-12-23"),
    ("2026-12-28T21:00:00", "2026-12-23"),
    ("2026-12-29T17:59:00", "2026-12-23"),
    ("2026-12-29T18:00:00", "2026-12-29"),
    ("2027-01-01T22:00:00", "2026-12-30"),
    ("2027-05-03T22:00:00", "2027-04-30"),
    ("2027-12-27T22:00:00", "2027-12-23"),
    ("2027-12-28T22:00:00", "2027-12-23"),
    ("2027-12-29T18:00:00", "2027-12-29"),
])
def test_latest_completed_session(clock, expected):
    from scripts.market_session import latest_completed_session
    assert latest_completed_session(datetime.fromisoformat(clock).replace(tzinfo=ROME)) == date.fromisoformat(expected)


def test_delayed_trigger_recovers_only_missing_close(tmp_path):
    now = datetime(2026, 12, 24, 2, 28, tzinfo=ROME)
    target = date(2026, 12, 23)
    index = tmp_path / "latest.json"
    index.write_text(json.dumps({"quote_date": "2026-12-22"}))
    assert skip_reason(now, index, session=target) is None
    index.write_text(json.dumps({"quote_date": "2026-12-23"}))
    for f in ["latest.md", "2026-12-23.md"]:
        (tmp_path / f).write_text("matched")
    assert "already published" in skip_reason(now, index, session=target)
    with pytest.raises(ValueError, match="latest completed"):
        skip_reason(now, index, session=date(2026, 12, 24))
