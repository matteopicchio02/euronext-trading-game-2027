# Project Alpha 2027 — Rules, guidance and uncertainty
**Last reviewed 1 December 2026.** Published ETG rules, observations from Aptimum risk reports, and internal research policy.

## Verified from Euronext materials
Primary source: [Euronext Trading Game official rules](https://live.euronext.com/en/education/euronext-trading-game) (2026–2027 edition); supporting [NextWise rules](https://www.nextwise.fr/le-reglement).

- Competition runs **5 October 2026 – 9 April 2027**; national winners announced **16 April 2027**; individual European pitch **28 April 2027**.
- Individual virtual endowment **EUR 50,000** (club **EUR 200,000**); securities include equities and ETFs listed across seven Euronext exchanges.
- Derivatives/options excluded; inverse ETFs eligible; penny stocks excluded. Market and limit order functions use delayed quotations and zero simulated commissions.
- National selection uses **six published quantitative criteria**: gross performance, risk-adjusted performance, Herfindahl–Hirschman index, sector breadth, diversification ratio, and UCITS-rule compliance. The relative weights are not published in the sources reviewed.
- The European final evaluates strategy and execution through an investment pitch.

## NextWise-specific information and guidance
- [NextWise selection criteria for individuals](https://www.nextwise.fr/criteres-de-selection-profil-individuel) describes **10 securities, 4 sectors and no more than 15% in one name as recommended diversification practices**. **Do not label them proven hard disqualification conditions for the Euronext edition.**
- [NextWise rules](https://www.nextwise.fr/le-reglement) describe monthly and overall individual rankings. Monthly points reset for each period and accumulate in the overall ranking. Record the displayed period, category and valuation date when comparing results.
- Section 6.1 describes a 180-week ex-ante volatility measure for the **Next Challenge**. Section 6.2 lists risk-adjusted performance for the **Euronext Trading Game**. The ETG return period, volatility estimator and conversion into points require confirmation.
- The NextWise material describes UCITS 5/10/40 in the context of scoring. Our code is a **simplified proxy**; it does not perform fund look-through, all issuer grouping, or certify compliance with actual investment regulation.
- The Next Challenge and Euronext Trading Game can have **different scoring features**. Quiz/chat/social engagement points must not silently be added to the official six ETG criteria.

## Research-only house assumptions — not verified rules
- `src/alpha/rules.py` checks the **10/4/15 guidelines**, intentionally as an advisory proxy.
- Sector mapping is an 11-category internal classification, not confirmed as the score provider's exact ICB implementation.
- When comparing concentration, label each denominator and show cash separately.
- UCITS proxy: 5/10/40 direct-issuer check and 20% ETF line cap, with caveats.
- Maximum 35% in **Paris-listed** securities is an internal research cap; **listing exchange does not represent economic country-risk**.
- The 96% equity / 4% cash **neutral target** is a historical internal baseline. The 18 November actual snapshot is **80.71% equity / 19.29% cash**; the HOLD decision did not authorize forced rebalancing.

## Conventions reproduced from Aptimum risk reports

A review of eight dated equity portfolio reports in November 2026 identified the following conventions for the report metrics.

| Metric | Convention supported by the report figures |
|---|---|
| HHI | Sum the squared equity weights after rescaling the equity positions to 100%. The implied effective number of positions is the reciprocal of HHI. |
| UCITS concentration | Use issuer exposures as fractions of portfolio value including cash. Cash contributes to the denominator. The test aggregates issuer weights strictly above 5%. An equity-only check is a separate sensitivity. |
| Diversification ratio | Divide the weighted sum of standalone asset volatilities by Aptimum's ex-ante portfolio volatility. A locally estimated covariance matrix can yield a different result with the same weights. |
| Sectors | Count populated ICB sectors using Aptimum's classifications when comparing with an Aptimum report. |

These observations apply to the equity reports reviewed. ETF look-through and the leaderboard's scoring date, thresholds and points require separate evidence. Match an Aptimum report and a leaderboard entry on portfolio, category, valuation date and scoring period before interpreting the points.

## Still needs organizer/platform confirmation
1. Exact normalization and weights of the six ETG criteria.
2. Official risk-adjusted metric calculation (return horizon, risk-free assumption, vol estimator and corporate actions).
3. Whether the leaderboard applies the report conventions, including ETF look-through, issuer aggregation and treatment of cash.
4. Sector thresholds for points, market-data timestamps and monthly cut-off.
5. How dividends and FX adjustments enter the P&L and performance reference.
6. Any exceptional eligibility filters and how they affect scoring.

**Operational rule:** label all compliance screens “research/guideline checks”, not official certification. Reverify current terms before decisions; no model grants permission to trade.
