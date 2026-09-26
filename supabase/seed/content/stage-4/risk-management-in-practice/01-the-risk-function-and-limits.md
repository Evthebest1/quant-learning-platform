---
title: "The Risk Function and Limits"
order: 1
est_minutes: 30
---

## Theory

In Portfolio Theory & Risk you learned how to *measure* risk: volatility, VaR, Expected Shortfall, stress tests. This module is about what a trading firm actually *does* with those numbers. The short answer: it turns them into **limits** — hard numbers that say "this desk may not take more than this much risk" — and it employs people whose job is to enforce them. This lesson explains who those people are, why limits are needed at all, and the main types of limit a desk lives under.

### Step 1: Who manages risk

A bank or fund usually organizes risk control in three layers, often called the **three lines of defense**:

1. **The front office** — the traders and portfolio managers. They own their risk day to day. A good trader knows their exposures better than anyone else.
2. **Independent risk management** — a separate team, led by a **Chief Risk Officer (CRO)**, that measures every desk's risk, sets and monitors limits, and can force a desk to cut positions. Crucially, they report to the CRO, not to the head of trading, so their pay and career do not depend on the desk making money.
3. **Internal audit** — checks that the first two lines are doing what they claim.

The **risk manager** in the second line is the person this module is mostly about. Their daily routine: run the risk numbers overnight, compare every desk's exposure against its limits, chase down anything unusual, and sign off on (or push back on) requests to take more risk.

### Step 2: Why limits exist — the trader's option

Why not just trust good traders? Consider a simple incentive structure. A trader keeps 10% of any profit they make as a bonus, but pays nothing if they lose money — the worst case is being fired. The trader's payoff is therefore $0.10 \times \max(\text{P\&L}, 0)$.

That shape should look familiar from Stage 2: it is the payoff of a **call option** on the trader's own P&L. And a call option is worth more when the underlying is more volatile. So a trader paid this way is rewarded, in expectation, for taking *more* risk, even if the extra risk adds nothing to the firm's expected profit. The firm, meanwhile, holds the full downside.

Limits are how the firm caps the volatility of that option. They are not a comment on anyone's honesty; they correct a structural incentive that would otherwise push risk up.

![Trader's bonus vs desk P&L: flat at zero for losses and rising for gains, a call option, while the firm keeps the whole downside](/diagrams/stage-4/risk-management-in-practice/01-trader-option-payoff.svg)

### Step 3: Position and notional limits — the simplest kind

The crudest limit caps the size of a position directly: "no more than 50,000 shares of any one stock" or "no more than \$10 million notional in any one bond." These are called **position limits** or **notional limits** (notional is the face value or market value of the position).

They are easy to understand and impossible to game with clever modeling. Their weakness: they ignore how risky the asset is. \$10 million in a sleepy utility stock and \$10 million in a small biotech company both count as "\$10 million," but the biotech can lose you four times as much in a day. Position limits survive mostly as a backstop and for concentration (Step 6).

### Step 4: Sensitivity limits — capping exposure to one risk factor

A better limit caps the position's **sensitivity** to a market variable. You have already met the main ones:

- **Delta** (Stage 2 Greeks): P&L per unit move in the underlying. Desks usually quote **dollar delta**, $\Delta \cdot S$, the equivalent stock position in dollars.
- **Vega**: P&L per one-point move in implied volatility.
- **DV01** (from Duration in Rates, Credit & Fixed Income): P&L per one basis point move in yields.

A rates desk might have "DV01 limit of \$250,000 per basis point"; an options desk "vega limit of \$500,000 per vol point." These limits are tied to a specific risk factor, so they are precise — but each only sees one factor. Lesson 4 shows how an options book is controlled with a set of them.

### Step 5: VaR limits — one number across everything

**VaR limits** aggregate. Recall from the Value at Risk lesson: 1-day 99% VaR is the loss that should be exceeded on only about 1 day in 100. A desk might be given a VaR limit of \$5 million. The key daily number is the **utilization**:

$$\text{utilization} = \frac{\text{current VaR}}{\text{VaR limit}}$$

A desk at \$4.3 million VaR against a \$5 million limit is at 86% utilization. Many firms set a **soft limit** (warning, e.g. at 80%) and a **hard limit** (100%, which must not be breached without approval).

VaR limits are arranged in a **hierarchy**: a firm-wide limit, split into division limits, split into desk limits, sometimes into individual trader limits. Because desks are not perfectly correlated, the firm's VaR is less than the sum of its desks' VaRs — the diversification effect from the Diversification lesson. For two desks with VaRs $V_1$, $V_2$ and correlation $\rho$ (under the normal, linear assumptions of parametric VaR):

$$V_{\text{firm}} = \sqrt{V_1^2 + V_2^2 + 2\rho V_1 V_2}$$

So the sum of sub-limits can exceed the parent limit. But this is a bet that correlations stay low — and Lesson 6 shows they tend to rise exactly in a crisis. Prudent firms do not let desk limits add up to far more than the firm limit.

### Step 6: Concentration limits

A book can have modest VaR and still be dangerously concentrated: most of its money in one name, one sector, one issuer, or one country. **Concentration limits** cap exposure as a share of capital: "no single stock above 5% of the fund's capital," "no sector above 25%," "no single issuer above 2% of the credit book." A related limit caps position size as a fraction of the asset's daily trading volume, because a position you cannot sell quickly is a different kind of risk — Lesson 5 covers this.

Concentration limits exist because the models behind VaR are weakest exactly where concentration bites: a single company's fraud, default, or failed product can move its stock 50% overnight, far outside what a normal-distribution VaR expects.

### Step 7: Loss limits and stop-losses

Every limit so far constrains what the desk *holds*. **Loss limits** constrain what the desk has *lost*: "if month-to-date losses exceed \$3 million, the desk must cut its VaR by half and review with the CRO." These are the institutional form of a stop-loss. They force a pause when something may be broken — the trader's edge, the model, the market regime. Lesson 3 looks at the math and the cost of stop-loss rules.

### Step 8: What happens at a breach

When a limit is breached, the risk manager does not simply shout. There is a process:

1. The breach is recorded and reported to the desk head and the risk committee.
2. The desk explains the cause — a new trade, a market move that grew an existing position's risk, or a model change.
3. Either the position is reduced back inside the limit by a deadline, or a **temporary limit increase** is approved by someone senior enough, with a written reason.

Passive breaches (the market moved, not the trader) are treated differently from active ones (the trader added risk knowingly). Repeated active breaches end careers. The point of the process is not punishment; it is making sure every large risk is a *decision*, taken by someone accountable, rather than something that drifted in unnoticed.

![Firm VaR of two desks with VaR 3 and 4 rising with their correlation, breaching the firm limit of 6 above about 0.45](/diagrams/stage-4/risk-management-in-practice/01-firm-var-vs-correlation.svg)

## Examples

### Example 1: Same notional, very different risk

Two positions, each \$10 million: a utility stock with 15\% annual volatility and a biotech stock with 60\% annual volatility. Using parametric 1-day 99\% VaR from the Value at Risk lesson, $\text{VaR} = 2.326 \times \sigma_{\text{daily}} \times V$ with $\sigma_{\text{daily}} = \sigma_{\text{annual}}/\sqrt{252}$:

- Utility: $2.326 \times (0.15/15.875) \times 10{,}000{,}000 \approx 219{,}800$, so about \$220,000.
- Biotech: $2.326 \times (0.60/15.875) \times 10{,}000{,}000 \approx 879{,}100$, so about \$879,000.

Same notional, four times the VaR. A pure notional limit of \$10 million would treat them as equal. This is why desks add VaR limits on top of notional limits.

### Example 2: Adding a trade near the limit

A desk has VaR of \$4.3 million against a \$5 million limit (86% utilization). A trader wants to add a position whose standalone VaR is \$1.0 million. The new desk VaR depends on the correlation $\rho$ between the new trade and the existing book:

- $\rho = 0$: $\sqrt{4.3^2 + 1.0^2} = \sqrt{19.49} \approx 4.41$ — utilization about 88%, fine.
- $\rho = 1$: $4.3 + 1.0 = 5.3$ — a breach.
- $\rho = -0.5$: $\sqrt{18.49 + 1 - 4.3} = \sqrt{15.19} \approx 3.90$ — risk goes *down*.

The same trade is a limit breach, a non-event, or a risk reducer depending on how it correlates with what the desk already holds. This is why risk managers ask "what does it do to the book?" rather than "how big is it?"

### Example 3: Firm limit versus the sum of desk limits

Two desks each run VaR of \$3 million and \$4 million, with correlation 0.3 between their P&Ls. Firm VaR:

$$V_{\text{firm}} = \sqrt{9 + 16 + 2(0.3)(3)(4)} = \sqrt{32.2} \approx 5.67$$

That is \$5.67 million, versus \$7 million if you just added them. The \$1.33 million difference is the diversification benefit. If the CRO sets the firm limit at \$6 million, both desks can run near their limits in normal times — but if the correlation jumps to 1 in a crisis, firm VaR becomes \$7 million and the firm limit is breached without any desk adding a single trade.

## Problems

**Problem 1.** A desk has a VaR limit of \$8 million with a soft warning at 80\%. Its current VaR is \$6 million. A trader proposes a trade with standalone VaR \$3 million. Compute the new VaR and utilization if the trade's correlation with the book is 0, and if it is 0.5. Does either case trigger the soft warning or breach the hard limit?

**Problem 2.** A trader keeps 10% of positive P&L as bonus and pays nothing on losses. Strategy A makes \$1 million or loses \$1 million with equal probability. Strategy B makes \$5 million or loses \$5 million with equal probability. Compute the firm's expected P&L and the trader's expected bonus under each. What does this say about why limits are needed?

**Problem 3.** A fund with \$500 million of capital has a single-name concentration limit of 5\% of capital. It holds \$30 million of one stock. By how much is it over the limit, and how much must it sell?

**Problem 4.** Three desks each have a VaR limit of \$4 million. The firm limit is \$8 million. Assume parametric VaR with all pairwise correlations equal to $\rho$. If every desk runs at its full limit, compute firm VaR for $\rho = 0$ and $\rho = 1$. Which case breaches the firm limit?

**Problem 5.** Explain the difference between a passive and an active limit breach, give an example of each, and explain why a risk function might treat them differently.

## Solutions

**Solution 1.** With $\rho = 0$: $\sqrt{6^2 + 3^2} = \sqrt{45} \approx 6.71$, so VaR is about \$6.71 million, utilization $6.71/8 \approx 84\%$. Above the 80\% soft warning, below the hard limit. With $\rho = 0.5$: $\sqrt{36 + 9 + 2(0.5)(6)(3)} = \sqrt{63} \approx 7.94$, so about \$7.94 million, utilization about 99%. Still technically inside the hard limit, but with no room left — any adverse move would cause a passive breach, so a risk manager would likely ask for the trade to be sized down.

**Solution 2.** Firm expected P&L is zero for both: $0.5(1) + 0.5(-1) = 0$ and $0.5(5) + 0.5(-5) = 0$. Trader's expected bonus: A gives $0.5 \times 0.1 \times 1 = 0.05$, i.e. \$50,000; B gives $0.5 \times 0.1 \times 5 = 0.25$, i.e. \$250,000. The trader earns five times more for taking five times the risk, with no benefit to the firm, whose downside grows fivefold. The bonus is a call option on P&L, and calls gain value with volatility. Limits cap that volatility.

**Solution 3.** The limit is $0.05 \times 500 = 25$, i.e. \$25 million. The position is \$30 million, so it is \$5 million over (6\% of capital instead of 5\%). It must sell \$5 million of the stock.

**Solution 4.** With three equal VaRs $V = 4$ and common correlation $\rho$, firm variance is $3V^2 + 6\rho V^2$ (three variance terms, three pairs each counted twice). For $\rho = 0$: $\sqrt{48} \approx 6.93$, so \$6.93 million — inside the \$8 million limit. For $\rho = 1$: $\sqrt{48 + 96} = \sqrt{144} = 12$, so \$12 million — a large breach. The firm limit is only safe if correlations stay low; a crisis that pushes correlations up turns full desk utilization into a firm-level breach.

**Solution 5.** An **active** breach happens because the trader added risk: for example, buying more of a stock when already near the VaR limit. A **passive** breach happens without any trade: for example, volatility doubles overnight, so the same positions now carry twice the VaR. Active breaches are a question of discipline and judgment — the trader chose to exceed their mandate. Passive breaches are a signal about the market; the position is not necessarily wrong, but it now carries more risk than was agreed, so the desk must either reduce it or get explicit approval. Treating them the same would either punish traders for market moves they didn't cause, or excuse traders who knowingly broke limits.
