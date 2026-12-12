"""Reproduce the dated study and guard against changes in the ledger or marks."""
import pandas as pd
import pytest

from scripts.december_event_study import ROOT, SESSIONS, read_marks, study


def test_rebalance_and_exposure_matched_path():
    path = study()
    archived = pd.read_csv(ROOT / "reports/research/DECEMBER_EVENT_2026-12-11.csv", index_col="session")
    pd.testing.assert_frame_equal(path, archived, atol=1e-6, rtol=0)
    assert list(path.index) == list(SESSIONS)
    assert path.model_eur.iloc[0] == pytest.approx(path.matched_etf_eur.iloc[0])
    assert path.rebalance_effect_eur.iloc[0] == pytest.approx(-3.66, abs=.001)
    assert path.rebalance_effect_eur.iloc[-1] == pytest.approx(7.26, abs=.001)
    assert path.producers_eur.diff().iloc[-1] == pytest.approx(-270.02, abs=.001)
    assert path.model_eur.diff().iloc[-1] == pytest.approx(-298.87831558, abs=1e-5)


def test_wrong_ledger_rejected():
    with pytest.raises(ValueError, match="quantities"):
        read_marks(ROOT, SESSIONS[0], pd.Series({"AD.AS": 25}))
