# Repository synchronization · 31 December 2026 calendar checkpoint

Base main: `f6b43134972f158c1cc812c86af2bf7ef3e699f0`. Euronext [official calendar](https://www.euronext.com/en/trading/trading-hours-holidays): Milan and Oslo closed; five other held venues shortened. Latest complete common close stays 30 December. Preserve all dated archives, ledger, configuration and latest common-close outputs. No account data or ranking screenshots published.

| Scope | Status |
|---|---|
| Dated holdings | Verified 24 rows; quantities unchanged from 29 December public ledger. |
| 31 December prices | Added separate 24-row checkpoint CSV (16 dated observations, six closed-home-market rows, two unverified open-venue marks). Sources/times recorded; not a valid synchronized NAV panel. |
| Dividends | TTE EUR 0.90/share ex-date recorded; theoretical entitlement not booked into public cash. |
| Month-end research | Comparison of public first/last December common closes with trade reconciliations, risk and methodological limitations. |
| Monte Carlo | New reusable parameterized exposure sensitivity plus dated output and two tests; both tests passed when called directly; pytest unavailable locally. |
| Documentation | README, report and notebook index, governance decision log and research operating process updated. |
| Notebook | Added standalone offline December sensitivity notebook; original latest common close notebook retained. |
| CI/workflow | No calendar-gate or scheduled automation change; no new full common close. Full CI to be checked after commit. |
| Private account | No private scores, APT, balances, screenshots or new account data sent to the public repository. |

[31 December checkpoint](../intraday/2026-12-31.md) · [December research review](../research/DECEMBER_2026_MONTH_END.md) · [30 December full sync](2026-12-30.md).
