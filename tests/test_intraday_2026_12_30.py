"""Audit dated intraday estimates without treating them as market closes."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def test_30_december_intraday_replays_active_ledger():
    frame = pd.read_csv(ROOT / 'reports/intraday/2026-12-30_1510_positions.csv').set_index('ticker')
    ledger = pd.read_csv(ROOT / 'data/positions_after_rebalance_2026-12-29.csv').set_index('ticker')
    prior = pd.read_csv(ROOT / 'reports/market_watch/positions_2026-12-29.csv').set_index('ticker')
    assert frame.index.is_unique and len(frame) == 24
    assert frame.quantity.equals(ledger.loc[frame.index, 'quantity_after_user_report'])
    assert frame.loc['CS.PA', 'quantity'] == 39 and frame.loc['KRX.IR', 'quantity'] == 9
    assert (frame.currency == prior.loc[frame.index, 'currency']).all()
    assert frame.observed_timestamp_rome.str.startswith('2026-12-30').all()
    assert (pd.to_datetime(frame.retrieved_timestamp_rome, utc=True, format='mixed') >= pd.to_datetime(frame.observed_timestamp_rome, utc=True, format='mixed')).all()
    assert np.allclose(frame.prior_value_eur, prior.loc[frame.index, 'market_value_eur'], rtol=0, atol=1e-6)
    expected_eur = frame.observed_price_local.where(frame.currency == 'EUR', frame.observed_price_local / frame.fx_nok_per_eur)
    assert np.allclose(frame.observed_price_eur, expected_eur, rtol=0, atol=1e-7)
    assert np.allclose(frame.market_value_eur, frame.quantity * expected_eur, rtol=0, atol=1e-6)
    assert np.allclose(frame.change_eur, frame.market_value_eur - frame.prior_value_eur, rtol=0, atol=1e-6)
    assert np.allclose(frame.change_eur, frame.price_effect_eur + frame.fx_effect_eur, rtol=0, atol=1e-6)
    assert np.isclose(frame.change_eur.sum(), 68.35259724, rtol=0, atol=1e-5)
    assert np.isclose(frame.market_value_eur.sum()+8488.78, 51906.17094509, rtol=0, atol=1e-5)
    assert (frame.decision == 'HOLD').all()
