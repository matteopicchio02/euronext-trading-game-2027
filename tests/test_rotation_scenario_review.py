import pytest
from scripts.rotation_scenario_review import evaluate

ROWS = [dict(ticker='A.PA', quantity='10', close_eur='10', sector='Technology'),
        dict(ticker='EQNR.OL', quantity='10', close_eur='10', sector='Energy')]


def test_cash_and_concentration():
    a = evaluate(ROWS, 100, {})
    b = evaluate(ROWS, 100, {'A.PA': -2}, ['NEW.IR', 'Industrials', 2, 10])
    assert a['nav'] == b['nav'] == 300
    assert b['cash'] == 100
    assert b['turnover'] == 40
    assert b['hhi'] == pytest.approx(.42)
    assert b['stress_technology'] == pytest.approx(-12)
    assert b['stress_combined'] == pytest.approx(-16+92*(1/1.05-1))


@pytest.mark.parametrize('changes,candidate', [({'UNKNOWN': 1}, None), ({'A.PA': -11}, None),
    ({'A.PA': 1.5}, None), ({}, ['NEW.IR', 'Industrials', 11, 10]),
    ({}, ['A.PA', 'Industrials', 1, 10])])
def test_fail_closed(changes, candidate):
    with pytest.raises(ValueError):
        evaluate(ROWS, 100, changes, candidate)
