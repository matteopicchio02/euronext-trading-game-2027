# Project Alpha 2027 — Historical project timeline
**Scope:** documented research and user-reported portfolio milestones. **Not a broker transaction ledger.** Do not treat a mention of a holding, a memo or a draft plan as proof that an order executed.

| Date / period | Evidence-supported project milestone | Portfolio status and audit caveat |
|---|---|---|
| 5 Oct 2026 | Euronext Trading Game second edition begins | Competition base is EUR 50,000 virtual for an individual; team mode is a separate category |
| Late Oct 2026 | Six Sapienza students initially explore participation; individual user subsequently operates an **individual** account | Club endowment and individual performance are distinct; no club cash delegation has been verified |
| 29–30 Oct 2026 | Project Alpha quantitative framework and GitHub repository `euronext-trading-game-2027` developed | `data/portfolio_v1.csv` plans **26 stocks**, ~96% invested, 4% cash. **DRAFT**, not a real account statement |
| Early Nov 2026 | Colab research on historical prices, factor screening and 17-position comparisons | Four notebook archives mostly as-of **4 Nov**; 17-name results are not the later 21-name holdings |
| 13–16 Nov 2026 | Portfolio-monitoring discussions, declining market days and interim HOLD decisions | Prior conversations mention around 20 names and material daily NAV changes. No full downloadable NextWise execution log is preserved in this repo |
| 17 Nov 2026 | Addition of Klépierre reported in conversation; 21-name book subsequently observed | The **14-share** position appears in the next-day snapshot. Exact order fill, timing and execution price must be independently confirmed in NextWise |
| 18 Nov 2026 | 21 individual equity cards and cash screenshot reconciled to **EUR 50,164.75 NAV** | 21 position values **EUR 40,488.99**, cash **EUR 9,675.76**, card P&L **EUR −10.46**, 1-cent rounding difference vs app aggregate |
| 18 Nov 2026 | VaR/volatility/HHI/risk contributions, optimizer, OOS diagnostics, fundamental screening and five Euronext candidates | Hypothetical alternative portfolios tested. Retrospective selected-universe and historical-return limitations expressly documented |
| 18 Nov 2026, committee close | **HOLD / NO TRADE** on all 21 positions | Decision recorded as of that date |
| 20 Nov 2026, 09:54–09:55 | Full pre-trade 21-name NextWise snapshot reconciled | NAV EUR 49,519.84, cash EUR 9,675.76; screenshot-time prices not synchronized to market close |
| 20 Nov 2026 | **Executed:** participant sells 30 DSY.PA at **EUR 22.75**, retains 60 | Gross EUR 682.50 exactly matches the observed account-cash increase to EUR 10,358.26; earlier EUR 22.68 was explicitly corrected |
| 20 Nov 2026, 13:55 | NextWise intraday NAV EUR 49,316.53 | Cash EUR 10,358.26; Ahold and Unilever buy orders previously pending; only 21 names executed at this moment |
| 20 Nov 2026, 18:05 | Participant confirms both **AD.AS 25-share** and **UNA.AS 20-share** BUY orders **executed** | NextWise shows NAV EUR 49,322.18, equities EUR 40,985.32, cash EUR 8,336.86; aggregate cash outflow EUR 2,021.40 vs proposed limit aggregate EUR 2,025.50. Exact individual buy fill prices not available, so no per-ticker allocation of EUR 4.10 savings |
| 20 Nov 2026 | Project Alpha recognizes **23 holdings**, updates event and quantity ledgers | Earlier 21-holding marks archived, not overwritten; daily NAV estimator paused until synchronized post-fill 23-ticker values are reconciled; Ahold watchlist status changed from pending buy to held position |
| 23 Nov 2026, 10:15 CET | [Published NextWise profile observation](../../reports/snapshots/NEXTWISE_PROFILE_2026-11-23_1015.md) | Profile includes portfolio value and performance. It omits quantities and cash. |
| 1 Dec 2026 | [Verified Euronext close and ECB FX](../../reports/market_watch/2026-12-01.md), Aptimum methodology review and current repository reconciliation | Market reporting values the documented 23 positions with the historical public cash assumption. |

## What is not reconstructed

- Comprehensive **pre-20-Nov executed orders** with timestamps, partial fills, and commission assumptions since account opening. For 20 Nov, DSY sale price and overall cash movements were reconciled; AD/UNA **individual executed prices**, fees, and timestamps remain to be documented.
- Realized P&L, dividends and EUR/NOK conversion effects explaining the performance reference shown in NextWise.
- Official month-end rankings and criterion weights. The December and later strategy must not pretend these existed on 18 November.
- Complete price-adjustment/corporate-action provenance for every historical screen.

These gaps cannot be corrected through assumptions. Add a sourced, dated NextWise export when available and reconcile separately from the existing historical research.

[Canonical Decision Log](DECISION_LOG.md) · [Investment Committee 18 November](DECISION_2026-11-18.md) · [Research run registry](../../reports/research/RESEARCH_REGISTER_2026-11-18.md).
