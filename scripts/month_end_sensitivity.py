"""Month-end public market risk sensitivity (not a platform or ranking forecast).

Uses portfolio-level lognormal dynamics and fixed equity exposure. The caller
must supply a dated external valuation and a volatility in annual decimal units.
No prices, account data or trades are obtained by this module.
"""
import argparse
import json
import math
import numpy as np


def simulate(nav, equity_weight, annual_vol, paths=100_000, seed=20261231):
    if not (math.isfinite(nav) and nav > 0 and 0 < equity_weight <= 1
            and math.isfinite(annual_vol) and annual_vol > 0 and paths >= 1000):
        raise ValueError("Require positive NAV/volatility, equity weight in (0,1], >=1000 paths")
    rng = np.random.default_rng(seed)
    z20 = math.sqrt(20 / 252) * rng.standard_normal(paths)
    z60 = z20 + math.sqrt(40 / 252) * rng.standard_normal(paths)
    allocations = {"current": equity_weight}
    allocations.update({f"equity_{int(w*100)}pct": w for w in (.90, .95)})
    scenarios = {}
    for label, weight in allocations.items():
        # Equity sleeve and its covariance unchanged; only position sizing changes.
        sigma = annual_vol * weight / equity_weight
        outputs = {}
        for drift in (-.10, 0., .05, .10):
            results = {}
            for days, z in ((20, z20), (60, z60)):
                t = days / 252
                terminal = nav * np.exp((weight * drift - .5 * sigma**2) * t + sigma * z)
                q01, q05, q50, q95 = np.quantile(terminal, (.01, .05, .5, .95))
                results[str(days)] = {
                    "median_eur": float(q50), "p95_eur": float(q95),
                    "var95_eur": float(nav - q05),
                    "es95_eur": float(nav - terminal[terminal <= q05].mean()),
                    "var99_eur": float(nav - q01),
                    "es99_eur": float(nav - terminal[terminal <= q01].mean()),
                    "prob_loss": float(np.mean(terminal < nav)),
                }
            outputs[str(drift)] = results
        scenarios[label] = {"equity_weight": weight, "annual_vol": sigma,
                            "equity_drift_scenarios": outputs}
    return {"status": "HYPOTHETICAL_EXTERNAL_MODEL_NOT_NEXTWISE", "nav_eur": nav,
            "equity_weight": equity_weight, "annual_vol": annual_vol,
            "paths": paths, "seed": seed, "scenarios": scenarios}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nav", type=float, required=True)
    parser.add_argument("--equity-weight", type=float, required=True)
    parser.add_argument("--annual-vol", type=float, required=True)
    parser.add_argument("--paths", type=int, default=100_000)
    parser.add_argument("--seed", type=int, default=20261231)
    args = parser.parse_args()
    print(json.dumps(simulate(args.nav, args.equity_weight, args.annual_vol,
                              args.paths, args.seed), indent=2))


if __name__ == "__main__":
    main()
