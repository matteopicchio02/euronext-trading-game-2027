"""Common cash sessions for the current seven venues, using Europe/Rome time."""

from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import json

ROME = ZoneInfo("Europe/Rome")
EARLIEST_SAME_DAY_READ = time(18)
# Euronext cash holiday tables, checked 2026-12-24:
# https://www.euronext.com/en/trading/trading-hours-holidays
# Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris. A half day counts
# as a session only when all seven venues trade. Milan's TAH is irrelevant.
NO_COMMON_CLOSE = {
    2026: {"01-01", "04-02", "04-03", "04-06", "05-01", "05-04", "05-14", "05-25",
           "12-24", "12-25", "12-28", "12-31"},
    2027: {"01-01", "03-25", "03-26", "03-29", "05-03", "05-06", "05-17",
           "12-24", "12-27", "12-28", "12-31"},
}


def is_common_session(day: date) -> bool:
    if day.year not in NO_COMMON_CLOSE:
        raise ValueError(f"Review Euronext calendar for {day.year} before publication")
    return day.weekday() < 5 and day.strftime("%m-%d") not in NO_COMMON_CLOSE[day.year]


def latest_completed_session(now: datetime) -> date:
    """Return the most recent common session after the Rome closing cutoff."""
    local = now.astimezone(ROME)
    day = local.date()
    if local.time() < EARLIEST_SAME_DAY_READ:
        day -= timedelta(days=1)
    while not is_common_session(day):
        day -= timedelta(days=1)
    return day


def skip_reason(now: datetime, index: Path, *, session: date | None = None) -> str | None:
    """Skip an ineligible run before downloading or rewriting any files."""
    local = now.astimezone(ROME)
    day = local.date()
    if session is not None:
        if session != latest_completed_session(now):
            raise ValueError("Requested session is not the latest completed common close")
        day = session
    else:
        if not is_common_session(day):
            return f"{day}: no common Euronext cash session"
        if local.time() < EARLIEST_SAME_DAY_READ:
            return f"{day}: before 18:00 Europe/Rome"
    if not index.exists():
        return None
    published = date.fromisoformat(json.loads(index.read_text())["quote_date"])
    if published > day:
        raise ValueError("Published close is in the future")
    if published < day:
        return None
    mirrors = {"latest.md": f"{day}.md"}
    if index.name == "latest_summary.json":
        mirrors["latest_positions.csv"] = f"positions_{day}.csv"
    for alias, archive in mirrors.items():
        if (index.parent / alias).read_bytes() != (index.parent / archive).read_bytes():
            raise ValueError(f"Inconsistent published files: {alias} and {archive}")
    return f"{day}: completed session already published"
