import math
from statistics import NormalDist
from scripts.monte_carlo_portfolio import simulate, MODEL_NAV, MODEL_CASH

def test_reproducibility():
    assert simulate(MODEL_NAV,MODEL_CASH,paths=1000)==simulate(MODEL_NAV,MODEL_CASH,paths=1000)

def test_quantiles_and_calibration():
    s=simulate(MODEL_NAV,MODEL_CASH,paths=100000)["scenarios"]
    hold=s["HOLD"]
    assert abs(hold["vol"]-.09203)<1e-12
    t=20/252
    expected=MODEL_NAV*math.exp(-.5*hold["vol"]**2*t+hold["vol"]*math.sqrt(t)*NormalDist().inv_cdf(.05))
    r=hold["drifts"][0.0][20]
    assert abs(r["p05"]-expected)<40
    assert r["es95"]>r["var95"]
    assert r["es99"]>r["var99"]
    assert r["p01"]<r["p05"]<r["median"]<r["p95"]
    assert s["Pro_rata_cash_2800"]["vol"]>hold["vol"]
    assert s["DEF"]["vol"]<hold["vol"]

def test_costs_and_target():
    s=simulate(MODEL_NAV,MODEL_CASH,target=MODEL_NAV,paths=1000)["scenarios"]
    assert s["Basket"]["cash"]<MODEL_CASH
    assert s["Basket"]["cost"]>0
    assert abs(s["Pro_rata_cash_2800"]["cash"]-2800)<1e-8
    assert 0<=s["HOLD"]["drifts"][0.05][60]["prob_target"]<=1
