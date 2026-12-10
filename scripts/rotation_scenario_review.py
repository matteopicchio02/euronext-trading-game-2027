"""Dated, offline allocation and deterministic stress research; no orders."""
import argparse
import csv
import json
import math
from pathlib import Path


def evaluate(rows, cash, changes, candidate=None):
    """Use one EUR mark per asset and fixed NAV, excluding fees and market moves."""
    if not math.isfinite(cash) or cash < 0 or not rows:
        raise ValueError('Invalid cash or empty ledger')
    by_ticker = {r['ticker']: r for r in rows}
    if len(by_ticker) != len(rows) or set(changes) - set(by_ticker):
        raise ValueError('Duplicate or unknown ticker')
    values = {}
    sectors = {}
    turnover = 0.0
    equity_before = 0.0
    for ticker, row in by_ticker.items():
        q = int(row['quantity'])
        p = float(row['close_eur'])
        d = changes.get(ticker, 0)
        if q <= 0 or not math.isfinite(p) or p <= 0 or type(d) is not int or q + d <= 0:
            raise ValueError('Invalid quantity or mark')
        equity_before += q * p
        values[ticker] = (q + d) * p
        sectors[ticker] = row['sector']
        turnover += abs(d) * p
    if candidate is not None:
        t, sec, q, p = candidate
        if t in values or type(q) is not int or q <= 0 or not math.isfinite(p) or p <= 0:
            raise ValueError('Invalid candidate')
        values[t], sectors[t] = q * p, sec
        turnover += q * p
    nav = equity_before + cash
    equity = sum(values.values())
    remaining = nav - equity
    if remaining < -1e-8:
        raise ValueError('Insufficient model cash')
    w = {t: v / equity for t, v in values.items()}
    wn = {t: v / nav for t, v in values.items()}
    def stress(shocks):
        return sum(v * shocks.get(sectors[t], 0) for t, v in values.items())
    eqnr = values.get('EQNR.OL', 0)
    return dict(equity=equity, cash=remaining, nav=nav, turnover=turnover,
                count=len(values), hhi=sum(x*x for x in w.values()),
                equity_above_5=sum(x for x in w.values() if x > .05),
                nav_above_5=sum(x for x in wn.values() if x > .05),
                max_equity=max(w.values()), max_nav=max(wn.values()),
                paris_nav=sum(v for t, v in values.items() if t.endswith('.PA'))/nav,
                stress_broad_5=-.05*equity, stress_broad_10=-.10*equity,
                stress_broad_20=-.20*equity,
                stress_technology=stress({'Technology': -.15}),
                stress_health=stress({'Health Care': -.15}),
                stress_fin_ind=stress({'Financials': -.15, 'Industrials': -.12}),
                stress_energy=stress({'Energy': -.15}),
                stress_fx=eqnr*(1/1.05-1),
                stress_combined=-.08*equity+eqnr*.92*(1/1.05-1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positions', type=Path)
    parser.add_argument('scenarios', type=Path)
    args = parser.parse_args()
    with args.positions.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    config = json.loads(args.scenarios.read_text(encoding='utf-8'))
    if args.positions.name != config['positions_file']:
        raise ValueError('Dated input mismatch')
    results = {s['name']: evaluate(rows, config['model_cash_eur'], s['changes'], s.get('candidate'))
               for s in config['scenarios']}
    print(json.dumps(results, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
