# Verification

Run `python -m pip install -e ".[dev]"` and `python -m pytest -q` from the repository root. [Python CI](../.github/workflows/ci.yml) runs the suite on Python 3.10 and 3.12.

The tests cover accounting reconciliation, portfolio metrics, risk checks, optimiser inputs, notebook structure and the two market-price monitors. The publication checks independently reconcile the latest report with the ledger and exercise its protection against an older or lower-priority source. Both checks run offline using fixtures or the committed records.


8 December regression checks replay confirmed fills, reconcile net cash, validate Ahold quantity and enforce a stale-ledger gate. Historical fixtures continue using the archived November configuration. The first public-close-only report is tested with an offline synthetic fixture (not a market forecast).

- `test_rotation_scenario_review.py`: six isolated scenario tests for NAV conservation, FX stress, invalid trades and insufficient model cash.
