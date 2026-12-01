# Project Alpha 2027 — Historical Ahold trade proposal
**Date:** 20 November 2026 (Italy). **Status:** PROPOSED — user must inspect and submit any order personally on NextWise. **No NextWise order sent by ChatGPT.**

At 18:05 CET the participant reported the Ahold and Unilever purchases executed. The table below captures the original proposal terms. The [post-trade reconciliation](../../reports/snapshots/EXECUTED_BUYS_2026-11-20_1805.md) records both holdings and the combined cash debit.

## Proposed small initial position

| Field | Proposed limit |
|---|---|
| Action | **BUY** (new equity position, funded from existing cash) |
| Company | Koninklijke Ahold Delhaize N.V. |
| Yahoo ticker | **AD.AS** |
| Venue / trading ticker | Euronext Amsterdam / AD |
| ISIN | **NL0011794037** |
| Shares | **25** |
| Maximum limit price | **EUR 34.30 per share** |
| Maximum nominal capital | **EUR 857.50** |
| Current NAV from NextWise at 09:54–09:55 | **EUR 49,519.84** |
| Cash before | **EUR 9,675.76** |
| Cash if fully filled at limit and no other cash movements | **EUR 8,818.26 (17.81% NAV)** |
| Equity exposure if fully filled at limit and no market moves | **82.19% NAV** (from 80.46%) |
| New number of holdings if filled | **22** |
| Maximum new NAV weight | **1.73%** |
| Order condition | **LIMIT only**; if NextWise cannot cap the purchase price, do not submit; price can be lower, order may not fill |
| Expiry | Prefer day validity / explicit 20 Nov session expiry if offered; do not leave an unreviewed stale order pending |
| Position sizing cap | Under the historical *research* EUR 1,036 single-candidate limit at +0.15 annual-volatility pp, calculated on older data |
| Position status | New hypothetical position only after order fills; do not pre-edit active holdings |

## Why this proposal, and why it differs from the 19 November no-trade committee

The participant wants to begin allocating a limited amount of ~19.54% cash instead of remaining entirely idle. This is a **portfolio participation / diversification pilot**, **not** a statistically established expected-alpha signal or a claim that the previous HOLD was wrong.

From the 18-Nov Candidate Challenge / 19-Nov risk memo, Ahold had the lowest modeled marginal volatility and correlation ~0.330 with the existing equity portfolio among five Euronext alternatives. Its measured 3-month momentum was positive, but 6-month momentum marginally negative. Investing an illustrative EUR 1,000 increased the research NAV annual-volatility proxy by approximately +0.1445 pp; scaling to EUR 857.50 would remain under a research +0.15pp *single-name* threshold, subject to data drift and nonlinearity.

This is **not** the prior EUR 33 research review trigger. We are willing to pay at most EUR 34.30 for a **smaller, capped experimental allocation**, expressly acknowledging a weaker price margin of safety than a EUR 33 entry. The order should **not** be chased higher merely to guarantee execution.

Ahold Q3 2026: online sales grew 8.2% at constant FX and management announced a EUR 1bn 2027 buyback, a catalyst *within* the competition. Full-year 2026 results are expected **17 February 2027**. Official source:
https://newsroom.aholddelhaize.com/ahold-delhaize-reports-resilient-q3-2026-results-and-updates-2026-guidance-to-reflect-business-disruption-caused-by-recent-cybersecurity-incident

**Negative counter-thesis:** an October cyber incident disrupted operations, leading to a Q4 sales impact estimate EUR 200m–250m, profit impact EUR 75m–100m, and reduced EPS and free cash flow guidance; a promised buyback does not guarantee share appreciation. A renewed incident or worse guidance could invalidate the recovery thesis.

As of a publicly timestamped 20 Nov morning observation, Ahold was quoted around **EUR 34.78** (MarketScreener 09:16:46), above the proposed EUR 34.30. Therefore, **there is no expectation of an immediate execution**. This public data is not an executable NextWise order book; the simulation uses 15-minute delayed quotes and may process orders on different timing.
Public quote: https://nl.marketscreener.com/koers/aandeel/AHOLD-DELHAIZE-N-V-29752127/koersen/

## Explicit risk and review conditions

- Maximum nominal commitment EUR 857.50 (about **1.73% of NAV**); no leverage, borrowing or same-day averaging down.
- Research downside stress at hypothetical EUR 28.61/share: **EUR −142.25** on 25 shares at EUR 34.30 (about **0.287% of NAV**). **This is NOT maximum possible loss**; total loss can reach EUR 857.50 in an extreme zero-price outcome. No guarantee of stop execution or downside floor.
- Do **not** buy if the corporate cyber/news thesis has materially worsened or the NextWise quoted security is not confirmed by ticker/ISIN.
- Do **not** enter a market order simply because the limit does not fill. If the app offers no limit price field or validity/expiry is unclear, inspect the order ticket and do not submit until clarified.
- Keep all 21 existing positions untouched by this proposed new buy; especially do not sell Prysmian/Dassault/Michelin solely to finance it.
- If filled, record exact fill time, quantity, price, updated cash, NAV, and commission/settlement rules. Update the current 20-Nov snapshot only through a **new dated executed-state file**, not by retroactively editing the morning snapshot.
- Cancel / review any pending order before the weekend if platform validity permits. Review the investment thesis on new cyber guidance, buyback updates, or earnings date. Risk budget is a *research assumption*, not Euronext eligibility certification.

## Approval / execution record

**User approval:** not yet confirmed for any exact ticket.  
**Order placed on NextWise:** NO.  
**Fill status:** NOT APPLICABLE.  
**Decision log:** proposal only.

This memo is educational, for a **virtual** Euronext Trading Game account, not financial advice or real-money execution.

## Participant-reported follow-up — 20 November 2026

**Participant statement:** "Ho acquistato grande!" after receiving the Ahold Delhaize trade proposal. Treat this as a **user-reported purchase**, not verified execution details and not an order sent by ChatGPT.

**Verification still required:** NextWise execution/transaction screenshot showing ticker/ISIN, actual number of shares, executed price, order type, time, order status and available cash. The original 25-share / EUR 34.30 **limit was a proposal only**; it must **not** be copied to the portfolio as a fact until confirmed. No post-trade NAV, positions or cash have been invented or overwritten.

**Next action:** reconcile actual fill and then generate a new dated 22-position snapshot (if filled and no other changes), including updated position weights, portfolio risk, turnover and investment review.

## Latest status correction — participant reports PENDING order

The participant has subsequently clarified: **"È ancora pendente"**. This supersedes the ambiguous earlier report of an "acquisto": an order has been **submitted on NextWise by the participant and remains PENDING**. **No fill has been confirmed**. ChatGPT did not place the order.

- The 25-share quantity and EUR 34.30 limit are the **proposed terms**, not independently confirmed submitted terms. Request the NextWise order ticket (ticker, submitted share count, submitted limit, validity and status).
- **Do not** add Ahold to the actual portfolio snapshot, advance the holding count to 22, assume trading cash was spent, or claim any Ahold realized/unrealized P&L until an actual full/partial execution is verified.
- If NextWise reserves buying power against a pending order, distinguish **available cash** from **account cash**, and do not enter a duplicate buy.
- Before the weekend verify whether the order expires at Friday's close or remains valid for future sessions. Do not raise a proposed limit merely to force an execution.
- On confirmation of an actual partial/full execution or cancellation, log date, filled quantity, average execution price, fees if applicable, new cash/NAV and a new dated position snapshot.

## NextWise order-ticket confirmation (participant report)

Participant confirms that the pending NextWise ticket matches **25 shares at EUR 34.30 limit**, but **no expiry date or validity field is displayed** in the interface. The [NextWise rules](https://www.nextwise.fr/le-reglement) state that an unexecuted order remains pending until execution or cancellation by an authorized person. Therefore, **do not assume automatic Friday expiry**; check the status again after the session and on Monday if still pending. Status remains **PENDING / no confirmed fill**. Do not reflect the order as 22 executed holdings or deduct its full nominal EUR 857.50 from portfolio cash; available buying power may be reserved by NextWise. Check pending order status after the close and on Monday; do not enter a duplicate or chase with a higher limit. Cancellation is a participant decision within NextWise.

## Final order status — user-confirmed EXECUTED (20 Nov, 18:05 CET)

The participant explicitly reports **both previously pending buy orders EXECUTED** at 18:05 on 20 November 2026. Ahold Delhaize AD.AS is now recorded as a **held position, 25 shares based on the user-reported original ticket**; **not pending**. The *actual purchase price per share is not supplied*: the EUR **34.30** price belongs to the original maximum BUY limit and must **not** be treated as a booked fill. The participant also confirms the Unilever 20-share order executed.

NextWise account cash falls from EUR 10,358.26 at 13:55 to EUR 8,336.86 at 18:05, a combined **EUR 2,021.40** outflow for these two purchases, assuming no unrelated cash movements. This is **EUR 4.10 below** the EUR 2,025.50 combined original limits. Individual stock execution prices cannot be inferred from the total. Current account NAV **EUR 49,322.18**, equities **EUR 40,985.32**, cash **EUR 8,336.86** (observed NextWise). Portfolio now contains **23 equities on an order-ticket quantity basis**. Obtain individual execution receipts and marks when possible.

Earlier paragraphs describing this order as PENDING represent **historical interim status**, superseded by this addendum. Do not create a duplicate Ahold buy. [Post-fill reconciliation](../../reports/snapshots/EXECUTED_BUYS_2026-11-20_1805.md).
