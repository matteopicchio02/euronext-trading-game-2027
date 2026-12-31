from scripts.month_end_sensitivity import simulate
import math
from statistics import NormalDist


def test_reproducibility_and_risk():
    result = simulate(50000, .84, .08, paths=100000)
    assert result == simulate(50000, .84, .08, paths=100000)
    scenarios = result["scenarios"]
    assert scenarios["equity_95pct"]["annual_vol"] > scenarios["current"]["annual_vol"]
    base = scenarios["current"]["equity_drift_scenarios"]["0.0"]["20"]
    expected = 50000 * (1 - math.exp(-.5 * .08**2 * 20/252
                                      + .08 * math.sqrt(20/252) * NormalDist().inv_cdf(.05)))
    assert abs(base["var95_eur"] - expected) < 40
    assert base["es95_eur"] > base["var95_eur"]
    assert base["es99_eur"] > base["var99_eur"]


def test_bad_input():
    for args in [(0, .84, .08), (50000, 1.1, .08), (50000, .84, -1)]:
        try:
            simulate(*args)
        except ValueError:
            pass
        else:
            raise AssertionError('Invalid inputs were accepted')
