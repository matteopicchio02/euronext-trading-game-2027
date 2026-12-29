# Market Watch — following my documented virtual holdings without repeated screenshots

I'm building this as an MSc student to practise **working with financial price data, converting FX, testing portfolio-risk calculations and following a research portfolio over time**.

## Why I made a separate monitor

An older script, `scripts/daily_portfolio_monitor.py`, estimated the portfolio from a **21-stock snapshot of 18 November 2026**. After transactions on 20 November the position count changed to **23** (Dassault Systèmes 60 shares, Ahold Delhaize 25 shares and Unilever 20 shares). It would be incorrect to unpause the old script without a new same-time NextWise stock-price snapshot.

The new `scripts/holdings_market_watch.py` follows the **current quantities in the active ledger** directly using public end-of-day prices. It does **not require individual NextWise screenshots each day** to compute market-price movements.

## How it works

1. Read [the active configuration](../../data/market_watch_config.json) and load the referenced quantity ledger. Validate unique tickers, positive integer quantities and consistency with the documented execution replay.
2. Use the reference date and public cash basis from that configuration. The active ledger uses its first complete public close and has no current NextWise NAV anchor. The configuration maps L’Oréal to consumer discretionary and Snam to energy for reporting.
3. Retrieve Yahoo Finance daily **Close** and **Adj Close** for all holdings and use the [ECB reference series](https://data-api.ecb.europa.eu/service/data/EXR/D.NOK.EUR.SP00.A) for NOK per EUR. [Verified Euronext closes](../../data/verified_market_closes.csv) take precedence on archived dates, including 30 November and 1 December. Those two dates were checked for corporate actions before carrying forward a missing adjustment factor.
4. Calculate each position's EUR value from quantity times its converted close. Calculate changes since the reference close and since the previous common session using fixed quantities.
5. Calculate `direct_nav_eur` as the sum of external equity values and the public cash assumption. On the rebalance date, the post-trade quantities apply to both closes. This excludes execution effects and actual account cash movements.
6. Compute volatility, Gaussian 95% one-day VaR, fixed-weight drawdown, HHI, diversification ratio and sector attribution using external position weights. The 5/10/40 model reports both total NAV and equity-only bases. For the one-session move, price changes use the previous rate and the FX effect uses the current local price.
7. Save the dated results to `reports/market_watch/YYYY-MM-DD.md`, `latest.md`, `latest_positions.csv` and `latest_summary.json`.

### Why the two valuations may differ

The archived November-basis reports include an additional estimate anchored to a dated NextWise observation. The [first post-rebalance report](../../reports/market_watch/2026-12-08.md) uses the direct external valuation. Feed timing, corporate actions, settlement FX and cash flows can produce different results.

The historical acquisition prices of Ahold and Unilever are *not inferred* from quote changes or the combined order limits. Price performance from an anchor is different from the actual gain/loss since buying.

## Where and when it runs

[Market Watch](../../.github/workflows/market_watch_23.yml) targets 21:17 and 22:17 Europe/Rome on weekdays. Both reports pass the same [session check](../../scripts/market_session.py) before downloading. The [Euronext calendar](https://www.euronext.com/en/trading/trading-hours-holidays) covers 2026–27 for Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris. A day with any of these cash markets closed is excluded. A half-day still qualifies only if all seven trade. Refresh the calendar before extending the window or changing venues. The full seven-venue 2026–27 calendar was reconciled on 24 December 2026, including Dublin-only holidays on 4 May 2026, 3 May 2027 and 27–28 December 2027. These are non-common sessions even when other venues trade.

The scheduled job uses the actual Rome clock at execution to select the most recent completed common session. Before 18:00, on weekends or on excluded dates it may recover that prior session if missing; it never uses an incomplete current-day row. A previously published session with matching copies exits normally. The explicit `--session YYYY-MM-DD` option requires the selected date to equal the latest completed common session and the data to match that date exactly. Existing dated files keep their original session.

The scheduled workflow commits the two reports together after date checks and the test suite. A concurrent update to main rejects the push. The manual candidate workflow produces an isolated artifact.

For manual runs on GitHub, open **Actions → Market Watch - 23 Holdings → Run workflow**. Yahoo can populate a daily row during the session. The command skips same-day publication before **18:00 Europe/Rome**. After that cutoff, it requires all current quotes and FX to share the session date. Verified exchange rows take precedence for the sessions in the archive.

The initial 1 December estimate at 10:58 CET preceded the safeguard. Its historical version is in [the generating commit](https://github.com/matteopicchio02/euronext-trading-game-2027/commit/a69a71be3370bbc1f67abff9757a6ce02bccb290). The current [dated report](../../reports/market_watch/2026-12-01.md) uses verified closing marks.

For local Python work:

```powershell
python -m pip install -e ".[data,dev]"
python -m pytest -q tests/test_holdings_market_watch.py
python -m scripts.holdings_market_watch
```

The last command accesses public Yahoo data. The diagnostic `--allow-stale` option permits a past session and keeps its actual date. Before 18:00 Europe/Rome, that mode excludes the current day's marks.

### Important controls

- **No brokerage login and no automated orders**: this is price analytics only. No purchase or sale can be detected from Yahoo price data.
- **Read-only account inputs**: the script reads frozen share quantities and cash. A new NextWise trade means the ledger and anchor must be updated; its prices cannot reveal that event.
- **Missing quotes or EUR/NOK rates stop the job**. Suspicious one-day jumps and a large mismatch between Yahoo and the dated NextWise valuation also stop it.
- **No fabricated fill prices**: missing historical acquisition prices cannot be inferred from later confirmed fills.
- **Provider limitations**: Yahoo Finance via yfinance is an unofficial data source, not an exchange-licensed real-time feed. Source checks and dated investor-relations announcements can be researched separately via Euronext and companies' websites.
- **Visibility**: GitHub currently marks this project as public, so the generated market-watch reports and positions are visible to anyone accessing the repository. Do not commit account credentials, unrelated private information or data for which redistribution is not authorized.
- **Older workflow unchanged**: `daily_monitor.yml` and its stale-data gate remain paused. The new watcher is independent and intentionally labelled as an **external market estimate**.

## What this changes for everyday collaboration

When I ask ChatGPT for a market update, it should first read the **current configured ledger, latest market-watch result and recent company/market announcements**, rather than requesting screenshots of every position. I only need to supply **new virtual-account actions** (buy/sell/execution, dividend posting or changed cash) and, occasionally, a single **NextWise overview** to assess model drift.

This is a **learning tool and virtual research project**, not an advisory service, a guaranteed valuation or a certified score for the competition.


## Active configuration after 8 December 2026

The November setup described above is historical. The active configuration selects the dated post-rotation quantity ledger, validates it against confirmed trade records and uses public model cash. The new reference date is the first completed 8 December post-trade close; there is no new official account anchor. `direct_nav_eur` is the primary public valuation and historical NextWise anchor fields may be null. The day-of-trade fixed-quantity attribution is a counterfactual, not actual execution-day P&L. Consumers must distinguish the last complete report date from the active quantity date; the default loader fails closed if they disagree. Explicit historical readers label the older report. No private account data or screenshots are needed for publication.

## Historical configuration after 22 December 2026

The active ledger contains 24 holdings including Kingspan (KRX.IR, Dublin, EUR). The 8 December configuration is archived. The calendar skips 28 December because Dublin is closed, in addition to the pre-existing non-common dates. Older verified panels lacking KRX are not mixed with provider data; the model uses vendor history on these pre-anchor dates only. The new anchor is the first completed 22 December close. The [22 December complete close](../../reports/market_watch/2026-12-22.md) uses the 24-name ledger. The 21 December publication remains historical. The workflow path retains its original name for compatibility.

## 29 December execution update

Active ledger and cash convention now use the confirmed 29 December fills; common close anchor is 29 December. The 22 December configuration is archived for historical replay; the [29 December completed common close](../../reports/market_watch/2026-12-29.md) now uses the new ledger; the 23 December report remains historical.
