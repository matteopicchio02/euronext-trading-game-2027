"""Scenario Monte Carlo for a virtual equity portfolio, not a platform forecast.

Run: python -m scripts.monte_carlo_portfolio
Optional: --nav, --cash, --target, --paths, --seed. Local inputs are not stored.
Risk calibration: common close 2026-12-23, 180 weekly adjusted EUR returns.
Scenario volatilities are fixed dated estimates, not freshly fitted covariance.
"""
import argparse
import json
import math
import numpy as np

MODEL_NAV = 51600.38683858535
MODEL_CASH = 8465.38
HORIZONS = (1, 5, 20, 60)
DRIFTS = (-0.10, 0.0, 0.05, 0.10)
# cash change after illustrative transaction costs, annualized vol, cost, DR
SCENARIOS = {
    "HOLD": (0.0, .09203, 0.0, 2.142),
    "G_rotation": (1.236, .09170, 2.804, 2.144),
    "ING_16": (-438.088, .09312, 1.528, 2.139),
    "Basket": (-1246.658, .09500, 4.348, 2.138),
    "DEF": (635.010, .09039, 2.230, 2.144),
}

def simulate(nav, cash, target=None, paths=100_000, seed=20261229):
    if not (0 <= cash < nav and paths >= 1000 and nav > 0):
        raise ValueError("Require positive NAV, 0 <= cash < NAV, and >=1000 paths")
    if target is not None and target <= 0:
        raise ValueError("Target must be positive")
    rng = np.random.default_rng(seed)
    brownian = {}
    w = np.zeros(paths)
    prev = 0
    for d in HORIZONS:
        w += rng.standard_normal(paths) * math.sqrt((d-prev)/252)
        brownian[d] = w.copy()
        prev = d
    cases = dict(SCENARIOS)
    # Pro-rata equity sleeve scaled, not a proposed trade; cost on gross deployed.
    if cash > 2800:
        gross = (cash - 2800) / 1.0035
        fee = gross * .0035
        cases["Pro_rata_cash_2800"] = (2800-cash, .09203 * ((nav-cash+gross)/(nav-fee)) / ((MODEL_NAV-MODEL_CASH)/MODEL_NAV), fee, 2.142)
    out = {}
    for name, (dc, sigma, fee, dr) in cases.items():
        start = nav - fee
        remaining = cash + dc
        if not (0 <= remaining < start):
            continue
        equity = 1 - remaining/start
        if name != "Pro_rata_cash_2800":
            # Adjust risk proportionally for changed starting equity exposure.
            model_equity = 1 - (MODEL_CASH+dc)/(MODEL_NAV-fee)
            sigma *= equity/model_equity
        case = {"cash": remaining, "weight_equity": equity, "vol": sigma, "cost": fee, "dr": dr, "drifts": {}}
        for drift in DRIFTS:
            per_horizon = {}
            mu = equity*drift  # assumed equity return; no cash interest
            for d, z in brownian.items():
                t = d/252
                terminal = start*np.exp((mu-.5*sigma**2)*t + sigma*z)
                q01,q05,q50,q95 = np.quantile(terminal, [.01,.05,.50,.95])
                per_horizon[d] = {
                    "p01": float(q01), "p05": float(q05), "median": float(q50), "p95": float(q95),
                    "var95": float(nav-q05), "es95": float(nav-terminal[terminal<=q05].mean()),
                    "var99": float(nav-q01), "es99": float(nav-terminal[terminal<=q01].mean()),
                    "prob_loss": float(np.mean(terminal < nav)),
                    "prob_target": None if target is None else float(np.mean(terminal >= target)),
                    "mean": float(terminal.mean()),
                }
            case["drifts"][drift] = per_horizon
        out[name] = case
    return {"nav":nav,"cash":cash,"paths":paths,"seed":seed,"target":target,
            "calibration_date":"2026-12-23","annual_sessions":252,"scenarios":out}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nav",type=float,default=MODEL_NAV)
    parser.add_argument("--cash",type=float,default=MODEL_CASH)
    parser.add_argument("--target",type=float,default=None)
    parser.add_argument("--paths",type=int,default=100000)
    parser.add_argument("--seed",type=int,default=20261229)
    args = parser.parse_args()
    print(json.dumps(simulate(args.nav,args.cash,args.target,args.paths,args.seed),indent=2))

if __name__ == "__main__":
    main()
