"""Dated cash-market prices and the ECB reference rate used by the monitors."""

from datetime import time
import json
from pathlib import Path

import numpy as np
import pandas as pd


EARLIEST_SAME_DAY_READ = time(18, 0)
VERIFIED_CLOSES = Path(__file__).resolve().parents[1] / "data" / "verified_market_closes.csv"
ECB_NOK_SERIES = "https://data-api.ecb.europa.eu/service/data/EXR/D.NOK.EUR.SP00.A"


def load_verified_closes(path: Path) -> pd.DataFrame:
    """Load exchange closes checked for the archived dates and the matching FX."""
    data = pd.read_csv(path)
    data["date"] = pd.to_datetime(data["date"], format="%Y-%m-%d", errors="raise")
    data["close"] = pd.to_numeric(data["close"], errors="raise")
    if data.empty or data[["date", "ticker", "source_url"]].isna().any().any():
        raise ValueError("Missing date, ticker or source in verified closes")
    if data.duplicated(["date", "ticker"]).any():
        raise ValueError("Duplicate date and ticker in verified closes")
    if not np.isfinite(data.close).all() or (data.close <= 0).any():
        raise ValueError("Invalid verified closing price or FX")
    return data.pivot(index="date", columns="ticker", values="close").sort_index()


def with_verified_closes(
    quotes: pd.DataFrame, verified: pd.DataFrame, symbols: list[str]
) -> pd.DataFrame:
    """Prefer a complete verified session for the requested tickers."""
    verified = verified.loc[verified.index >= quotes.index.min()].reindex(columns=symbols)
    if verified.empty:
        return quotes
    if verified.isna().any().any():
        raise ValueError("Verified closing-price session does not cover every required ticker")
    result = quotes.reindex(quotes.index.union(verified.index)).copy()
    result.loc[verified.index, symbols] = verified.to_numpy()
    return result


def download_ecb_nok(start: pd.Timestamp, end: pd.Timestamp) -> pd.Series:
    query = f"?startPeriod={start:%Y-%m-%d}&endPeriod={end:%Y-%m-%d}&format=csvdata"
    fx = pd.read_csv(ECB_NOK_SERIES + query, parse_dates=["TIME_PERIOD"])
    series = fx.set_index("TIME_PERIOD").OBS_VALUE.sort_index()
    if series.empty or not series.index.is_unique:
        raise ValueError("ECB EUR/NOK reference series is empty or contains duplicates")
    if not np.isfinite(series).all() or (series <= 0).any():
        raise ValueError("Invalid value in ECB EUR/NOK reference series")
    return series


def advances_publication(index_path: Path, date: str, source: str) -> bool:
    """Keep the published session and its verified source from regressing."""
    if not index_path.exists():
        return True
    latest = json.loads(index_path.read_text(encoding="utf-8"))
    if date != latest["quote_date"]:
        return date > latest["quote_date"]
    previous_source = latest.get("close_source", latest.get("source"))
    return previous_source != "Euronext verified cash close" or source == previous_source
