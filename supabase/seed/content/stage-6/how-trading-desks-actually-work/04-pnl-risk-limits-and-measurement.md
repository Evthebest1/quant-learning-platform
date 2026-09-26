---
title: "P&L, Risk Limits and How a Desk Is Measured"
order: 4
est_minutes: 35
---

## Theory

Lesson 3 ended with product control producing the official daily P&L. This lesson asks what happens to that number: how it is explained, how it is compared with the risk the desk took, and how a desk is judged over a year. The short version: a desk is not judged on how much money it made, but on how much it made **for the risk and capital it used**, and on whether management can **understand where the money came from**.

### Step 1: P&L is the scoreboard, but not the whole score

**P&L** (profit and loss) is the change in the value of the desk's positions, plus any cash received or paid (coupons, dividends, fees, funding costs). Every day each desk gets a number: +\$340,000, −\$1.2 million.

A single day's P&L says very little: markets are noisy, and a good desk loses money on many days. What matters is (1) whether each day's P&L is **explained** by the risks the desk said it was running, and (2) whether the P&L over months is large **relative to the risk and capital** used. Steps 2–3 cover the first, Steps 4–7 the second.

### Step 2: P&L explain — where did the money come from?

**P&L explain** (or **P&L attribution**) splits the day's P&L into pieces, one per risk factor. For an options book, the pieces come straight from the Taylor expansion you met with the Greeks (Options, Greeks & Volatility). If the stock moves by $\Delta S$, implied volatility by $\Delta \sigma$ (in vol points), and one day passes:

$$\text{P\&L} \approx \underbrace{\Delta \cdot \Delta S}_{\text{delta}} + \underbrace{\tfrac{1}{2}\Gamma (\Delta S)^2}_{\text{gamma}} + \underbrace{\mathcal{V} \cdot \Delta \sigma}_{\text{vega}} + \underbrace{\Theta}_{\text{theta}} + \text{new trades} + \text{unexplained}$$

Here $\Delta$ is the book's delta in shares, $\Gamma$ its gamma (change in delta per one dollar move), $\mathcal{V}$ its vega per vol point, and $\Theta$ its one-day time decay. For a bond book the pieces are DV01 times the yield change, convexity, carry and roll-down (Rates, Credit & Fixed Income). The **new trades** line captures the day-one profit from trades done that day (the difference between trade price and fair value).

![P&L explain waterfall: delta +100, gamma +4, vega âˆ’30, theta âˆ’15 predict 59 thousand; +5 unexplained gives the actual 64](/diagrams/stage-6/how-trading-desks-actually-work/04-pnl-explain.svg)

### Step 3: The unexplained residual

Whatever the explain does not account for is the **unexplained P&L**. A small unexplained residual is normal (the Taylor expansion is an approximation, and cross-effects like vanna are left out). A large or persistent one is a red flag, meaning one of:

- a **missing risk**: the desk has an exposure its risk system does not capture;
- a **booking error**: the positions in the risk system are not the real positions (Lesson 3);
- a **model problem**: the risk numbers themselves are wrong;
- in the worst case, **mis-marking**.

Product control investigates any day where unexplained P&L exceeds a threshold. A desk that makes money it cannot explain gets as much scrutiny as one that loses money, because unexplained gains today often come with unexplained losses tomorrow.

### Step 4: Checking the risk model — VaR backtesting

Recall (Value at Risk) that 1-day 99% VaR is a loss exceeded on about 1 day in 100. The desk's VaR is checked against its actual P&L: every day on which the loss exceeds VaR is an **exception** (or exceedance).

Over 250 trading days, you expect about $250 \times 0.01 = 2.5$ exceptions. Regulators use this for bank trading books through the **Basel traffic-light test** on 250 days of 99% VaR:

- 0–4 exceptions: **green** — the model is acceptable;
- 5–9: **yellow** — possibly underestimating risk; capital add-on;
- 10 or more: **red** — the model is presumed broken.

Too *few* exceptions is also informative: a desk with zero exceptions for years probably has an overly conservative model, which wastes capital.

### Step 5: Risk limits in daily life

Lesson 1 of Risk Management in Practice (The Risk Function and Limits) introduced the types of limits. In daily desk life, they show up as a **limit report** every morning: each limit, the current usage, and the **utilization** (usage divided by limit). A typical desk might see:

| Limit | Usage | Limit | Utilization |
|---|---|---|---|
| VaR (1-day 99%) | \$3.6m | \$5.0m | 72% |
| Vega | \$410k per vol pt | \$500k | 82% |
| Delta | \$8m | \$25m | 32% |
| Month-to-date loss | \$1.1m | \$4.0m | 28% |

The trader looks at this first thing and plans the day around it: at 82% of the vega limit, the trader knows any trade that adds vega needs to be small or offset.

### Step 6: Risk-adjusted performance — the Sharpe ratio of a desk

To compare desks, firms look at P&L **per unit of risk**. The simplest is the **Sharpe ratio of daily P&L**:

$$\text{Sharpe}_{\text{annual}} = \frac{\text{mean daily P\&L}}{\text{std. dev. of daily P\&L}} \times \sqrt{252}$$

(the $\sqrt{252}$ turns a daily ratio into an annual one, as in Evaluating a Strategy). A desk making an average \$40,000 a day with a daily standard deviation of \$250,000 has an annual Sharpe of $0.16 \times 15.87 \approx 2.5$ — excellent. Market-making desks often have very high Sharpe ratios (small, steady profits); directional desks have lower Sharpe ratios and lumpier P&L.

### Step 7: Capital — the scarcest resource

A desk also uses **capital**: money the firm must hold as a buffer against the desk's losses. At a bank, regulators set capital requirements based on the desk's risk; at a fund, capital is the share of the fund allocated to a team. Either way, capital is limited and has a cost — shareholders or investors expect a return on it.

So desks are compared on **return on capital**:

$$\text{RoC} = \frac{\text{annual P\&L (after costs)}}{\text{capital allocated}}$$

and, more strictly, on **economic profit**: P&L minus a charge for the capital used (capital times a **cost of capital**, say 10–12% a year). A desk that earns 8% on its capital while capital costs 12% is *destroying* value, even though its P&L is positive. This is why banks shut down whole businesses after capital rules tightened: the P&L was fine, but not enough for the capital it tied up.

### Step 8: What gets a desk more (or less) resources

Putting it together, a desk earns more capital, limits, and headcount if its P&L is **large relative to capital**, **steady** (high Sharpe, few large drawdowns), **explained** (small unexplained P&L), and achieved **within limits** (few active breaches). A desk with one spectacular year and an unexplained, volatile P&L often ends up with *less* capital: management cannot tell skill from luck, and cannot tell what risk it is really running.

## Examples

![Probability of each number of VaR exceptions in 250 days for a correct 99% model, coloured green, yellow and red zones](/diagrams/stage-6/how-trading-desks-actually-work/04-var-traffic-light.svg)

### Example 1: A daily P&L explain for an options book

An equity options book has delta 50,000 shares, gamma 2,000 shares per dollar, vega \$30,000 per vol point, and theta −\$15,000 per day. Today the stock rises \$2 and implied volatility falls 1 point. No new trades.

- Delta: $50{,}000 \times 2 = 100{,}000$
- Gamma: $\tfrac{1}{2} \times 2{,}000 \times 2^2 = 4{,}000$
- Vega: $30{,}000 \times (-1) = -30{,}000$
- Theta: $-15{,}000$

Predicted P&L: $100{,}000 + 4{,}000 - 30{,}000 - 15{,}000 = 59{,}000$, i.e. \$59,000. If product control reports actual P&L of \$64,000, the unexplained part is \$5,000 — about 8% of the total, small enough to be approximation error (for example, the vol change was not the same at every strike). The desk made money mainly from being long delta on an up day, partly offset by the vol fall and time decay.

### Example 2: Sharpe and return on capital

A desk's daily P&L over a year averages \$40,000 with standard deviation \$250,000. It is allocated \$50 million of capital; the firm's cost of capital is 12%.

- Annual Sharpe: $\frac{40{,}000}{250{,}000} \times \sqrt{252} = 0.16 \times 15.87 \approx 2.54$.
- Annual P&L: $40{,}000 \times 252 = 10{,}080{,}000$, about \$10.1 million.
- Return on capital: $10.08 / 50 \approx 20.2\%$.
- Capital charge: $0.12 \times 50 = 6$, i.e. \$6 million. Economic profit: $10.08 - 6 = 4.08$, i.e. about \$4.1 million.

A strong desk: steady, and earning well above its cost of capital.

### Example 3: VaR backtesting

A desk's 99% VaR model had 7 exceptions over the last 250 days. The expected number is 2.5, so 7 is almost three times too many: the **yellow** zone. The desk and risk team would look at the exception days. If they cluster in a volatile week, the model probably reacts too slowly to rising volatility (for example, it uses a long, equally weighted history). If they are spread out, the model may be systematically too optimistic about tail losses — perhaps a normal-distribution assumption on fat-tailed P&L (Tail Risk and Correlation Breakdown).

## Problems

**Problem 1.** An options book has delta 20,000 shares, gamma 500 shares per dollar, vega \$10,000 per vol point and theta −\$4,000 per day. The stock falls \$3 and implied volatility rises 2 points. Compute the predicted P&L from each component and in total. Actual P&L is −\$45,000. What is the unexplained P&L?

**Problem 2.** A desk's daily P&L has mean \$25,000 and standard deviation \$200,000. Compute its annualized Sharpe ratio.

**Problem 3.** Over 250 days, a desk's 99% VaR model had 11 exceptions. What zone of the Basel traffic-light test is it in? What would you expect a well-calibrated model to show, and what are two possible explanations?

**Problem 4.** Desk A makes \$12 million a year on \$60 million of capital. Desk B makes \$8 million on \$25 million. The cost of capital is 12%. Compute each desk's return on capital and economic profit. Which desk should get the next \$10 million of capital, assuming its returns scale?

**Problem 5.** A desk has a vega limit of \$500,000 per vol point and currently runs \$410,000. A client wants to buy options from the desk that would *reduce* the desk's vega by \$150,000, and the desk would like to add a separate position with \$200,000 of vega. Can it do both today? What is the resulting utilization?

**Problem 6.** Desk X has had unexplained P&L of +\$300,000 to +\$600,000 almost every day for a month, while its explained P&L has been close to zero. The desk head is pleased. Why should the head of product control be concerned, and what should be checked first?

## Solutions

**Solution 1.** Delta: $20{,}000 \times (-3) = -60{,}000$. Gamma: $\tfrac{1}{2} \times 500 \times 9 = 2{,}250$. Vega: $10{,}000 \times 2 = 20{,}000$. Theta: $-4{,}000$. Total predicted: $-60{,}000 + 2{,}250 + 20{,}000 - 4{,}000 = -41{,}750$, i.e. −\$41,750. Unexplained: $-45{,}000 - (-41{,}750) = -3{,}250$, i.e. −\$3,250, about 7% of the total, within normal approximation error.

**Solution 2.** Daily ratio $25{,}000 / 200{,}000 = 0.125$. Annualized: $0.125 \times \sqrt{252} \approx 0.125 \times 15.87 \approx 1.98$.

**Solution 3.** Eleven exceptions is 10 or more, so **red**. A well-calibrated 99% model shows about $250 \times 0.01 = 2.5$ exceptions a year. Explanations: (1) the model underestimates tail risk — for example it assumes normal returns when the P&L has fat tails; (2) the model uses stale volatility or a long history and did not adapt to a volatile regime; also possible, (3) the positions in the VaR system do not match the real positions (booking or data problems), so VaR is computed on the wrong book.

**Solution 4.** A: RoC $12/60 = 20\%$; capital charge $0.12 \times 60 = 7.2$; economic profit $12 - 7.2 = 4.8$, i.e. \$4.8 million. B: RoC $8/25 = 32\%$; capital charge $0.12 \times 25 = 3$; economic profit $8 - 3 = 5$, i.e. \$5 million. B earns more per unit of capital, so the extra \$10 million should go to B: at 32\% it would generate about \$3.2 million against a \$1.2 million capital charge, versus \$2 million at A. In practice the firm would also check that B's returns really scale (capacity) and compare the risk (Sharpe) of the two desks.

**Solution 5.** New vega: $410{,}000 - 150{,}000 + 200{,}000 = 460{,}000$, i.e. \$460,000, utilization $460/500 = 92\%$. Both trades fit. But order matters: doing the \$200,000 position first would take vega to \$610,000, a breach. The desk should execute the client trade first (or both together), and at 92% it will have little room for anything else.

**Solution 6.** Large, persistent unexplained P&L means the desk's risk system does not describe what is actually making (or will lose) money. The gains may come from a risk the system does not measure — which means that risk is also not limited, and could produce equally large unexplained losses. It could also mean mis-marking or booking errors that flatter today's P&L. First checks: (1) reconcile the positions in the risk system with the actual trade bookings; (2) run IPV on the desk's marks, especially illiquid positions; (3) check whether a risk factor (for example, a basis between two related instruments) is missing from the explain.
