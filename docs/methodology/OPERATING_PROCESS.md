# Project Alpha — repeatable equity portfolio decision process

**Educational virtual portfolio research.** No buy/sell execution, professional investment service, or validated competition-score optimizer. The project distinguishes historical research, current marks, assumptions, hypothetical trades and participant-confirmed fills.

## 1. Data
Reconcile quantities and transactions, timestamped market closes, cash assumption, corporate actions and FX. Mark in EUR: (V_i=q_i P_i/X_i), where (X) is local currency per EUR (1 for EUR shares). Model NAV is sum of position marks plus model cash. Use raw prices for value, adjusted prices for return estimation; keep dividends separate from cash until verified. Align common trading sessions, reject missing or stale observations and retain dated partial checkpoints separately.

## 2. Research universe and signals
Study eligible Euronext equities using momentum and relative strength, downside volatility, valuation, earnings quality, dated catalysts and correlation. A factor score can be a weighted sum of cross-sectional standardized metrics (winsorize before normalization, orient signs, disclose missing data and subjective inputs). The [initial factor design](METHODOLOGY.md#2-an-initial-factor-model-subjective-research-weights) is experimental, not validated alpha. Candidate alpha can be shrunk using alpha_i = IC * sigma_i * z_i with an assumed IC, not a guaranteed return. Assess business fundamentals, funding, sector, country and currency exposures as well as market price.

## 3. Portfolio construction and risk
For holdings market values V_i and model NAV V, total-portfolio weights w_i=V_i/V; equity-only weights u_i=w_i/sum(w). A common adjusted EUR return panel gives covariance Sigma; annualize daily covariance by 252 or weekly by 52, never mix the two.
- Return estimate: mu_p = w' mu (cash return separately).
- Volatility: sigma_p = sqrt(w' Sigma w).
- Marginal volatility: MRC_i = (Sigma w)_i / sigma_p; component volatility RC_i = w_i * MRC_i; percentage contribution = RC_i/sigma_p.
- Equity HHI = sum(u_i^2); effective holdings = 1/HHI.
- DR = sum(w_i sigma_i)/sigma_p (cash assumed riskless); higher means more covariance diversification, not guaranteed gain.
- Beta = cov(r_p,r_b)/var(r_b); tracking error = sqrt((w-b)' Sigma (w-b)) when both benchmark and portfolio aligned.
- Gross return is a period return, not points. An illustrative risk-adjusted statistic is period return / annualized ex-ante vol; it is not the Sharpe ratio without risk-free subtraction and horizon convention. Official thresholds remain unpublished.
- Direct-issuer 5/10/40 screen: max NAV issuer weight <= 10% and sum of issuer weights strictly > 5% <= 40%; also run equity-only sensitivity. No look-through or complete UCITS legal certification.

An experimental multi-objective optimization balances w'alpha - lambda/2 * w'Sigma w - eta * HHI + delta * DR, subject to long-only, budget, internal issuer and sector limits plus the 5/10/40 screen. These are research penalties, not official score weights. Integer shares, cash, tax/cost sensitivities, liquidity and turnover must be checked after rounding.

## 4. Decision and scenario testing
Compare incremental return, volatility, HHI, DR, cash, sector risk, 5/10/40, stress losses and turnover with unchanged holdings at identical marks. Review marginal risk rather than standalone volatility alone. For a small self-financed rotation, delta sigma approximately MRC' delta w. Check covariance and return estimates with different windows and shocks. Use conservative net alpha, explicit slippage/cost sensitivity, and an uncertainty buffer; if the advantage is not robust, HOLD. A price review trigger initiates research, never an automatic order.

Gaussian VaR at confidence c is approximately V*(z_c*sigma_p/sqrt(252)-mu_p/252) for one session. Expected shortfall is the average loss conditional on falling in the worst (1-c) tail. Simulate scenarios via V(T)=V(0)*exp[(mu_p-.5*sigma_p^2)*T+sigma_p*sqrt(T)*Z]; state drift, covariance vintage, path count and horizon. Use scenario sensitivities and stress; lognormal simulations miss fat tails and regime shifts. A model forecast is not a probability of winning.

## 5. Execution and audit
Write the decision (BUY, SELL, HOLD), thesis, price source/time, limit and quantity only when defensible. Participant checks NextWise price, eligibility, available funds and pending order status. Do not book a proposal as an execution; reconcile actual confirmed quantity, fill, time and cash. Archive pre-trade and post-trade ledgers, dated market reports, decision rationale, and compare realized results against the counterfactual HOLD benchmark. The live monitor is read-only.

## 6. Month-end
Report observed scores privately when available; distinguish monthly from cumulative and scores from return percentages. Review scoring gaps and controllable components (HHI, sectors, DR and UCITS), risk-adjusted return and gross return. Official point conversion is not replicated: estimate trade-offs, not guaranteed points. Public GitHub contains public-model values, already-published research holdings and methodological evaluations, not new private account snapshots, participant ranking details or proprietary risk files.

See [December end-point review](../../reports/research/DECEMBER_2026_MONTH_END.md), [official rules](../governance/RULES_VERIFIED.md), [research methodology](METHODOLOGY.md).
