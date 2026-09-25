### case_study-001 [easy]

You make markets in a stock whose fair value you estimate at \$100.00. Your normal quote is 10 cents wide, centered on fair value. You currently hold a long inventory of 3,000 shares, and your rule is to shift the center of your quote down 1 cent per 1,000 shares of long inventory. What bid and ask do you show?

#### Solution

**Bid \$99.92, ask \$100.02.**

Skew: 3 × 1 cent = 3 cents, so the quote center moves from \$100.00 to \$99.97. Half the width (5 cents) on each side gives \$99.92 / \$100.02. The lower ask makes you more likely to be lifted (selling down inventory), and the lower bid makes you less likely to buy more. Note the skew moves both sides; the width stays 10 cents.

Common mistake: skewing only the side you want filled, which widens the market and changes your spread economics instead of just shifting where you stand.

### case_study-002 [medium]

You quote a stock with a half-spread of 5 cents. From markout analysis, 20% of the orders that hit you are informed, and after an informed trade the price moves 30 cents against you on average. Uninformed trades carry no subsequent move. What is your expected P&L per trade, and what half-spread would break even?

#### Solution

**Expected P&L is −1 cent per trade; break-even half-spread is 6 cents (a 12-cent spread).**

Every trade earns the half-spread $h$, and informed trades additionally lose 30 cents:

$$E[\text{P\&L}] = h - 0.2 \times 30 = 5 - 6 = -1 \text{ cent}.$$

Setting $h - 6 = 0$ gives $h = 6$ cents. The adverse-selection cost per trade is the informed fraction times the size of the move, and the spread must at least cover it.

Common mistake: computing $0.8 \times 5 - 0.2 \times 25$ correctly but then quoting the *full* spread needed as 6 cents; the 6 is per side.

### case_study-003 [easy]

A non-dividend stock trades at \$100. With interest rates at zero, the European 100-strike call (1 month) trades at \$7.00 and the 100-strike put at \$5.00. Is there an arbitrage? If so, give the trade and the locked-in profit per share.

#### Solution

**Yes: sell the call, buy the put, buy the stock, locking in \$2 per share.**

With $r = 0$, parity requires $C - P = S - K = 100 - 100 = 0$. The market has $C - P = 2$, so the call is rich relative to the put. The conversion (short call, long put, long stock) costs $-7 + 5 + 100 = 98$ today. At expiry the combination is worth exactly the strike, \$100, whatever the stock does: if $S_T > 100$ the call is exercised against your stock, if $S_T < 100$ you exercise the put. Profit: $100 - 98 = 2$.

Common mistake: buying the call and selling the put (the reverse conversion), which locks in a \$2 loss.

### case_study-004 [hard]

You are long straddles on a \$100 stock, with total position gamma 0.08 per share on a position covering 10,000 shares (100 contracts). Implied volatility is 20\% (annual, 252 trading days) and you delta-hedge daily. (a) What daily move does the stock need to make for the gamma P&L to cover theta? (b) If the stock moves \$3 today and you re-hedge, roughly what is the day's P&L?

#### Solution

**(a) About \$1.26 (1.26\%). (b) About +\$2,965.**

(a) For a delta-hedged option, theta is roughly $\tfrac{1}{2}\Gamma S^2 \sigma^2 \Delta t$. Gamma P&L from a move $\Delta S$ is $\tfrac{1}{2}\Gamma (\Delta S)^2$. They balance when $|\Delta S| = S\sigma\sqrt{\Delta t} = 100 \times 0.20/\sqrt{252} \approx 1.26$: the implied daily standard deviation.

(b) Per share: gamma P&L $= 0.5 \times 0.08 \times 3^2 = 0.36$; theta $= 0.5 \times 0.08 \times 100^2 \times 0.04/252 \approx 0.0635$. Net $\approx 0.2965$ per share, times 10,000 shares $\approx$ \$2,965. A 3-point move is about 2.4 implied standard deviations, so this is a good day for a long-gamma book; most days it bleeds the \$635 of theta.

Common mistake: forgetting that gamma P&L scales with the *square* of the move, so a move 2.4 times the breakeven earns about 5.7 times the theta.

### case_study-005 [medium]

A strategy has an expected excess return of 8% per year and volatility of 20%, returns roughly normal. (a) What leverage does the Kelly criterion recommend? (b) What long-run growth rate does full Kelly deliver, and what does half-Kelly deliver?

#### Solution

**(a) Leverage 2×. (b) Full Kelly grows at about 8% per year; half-Kelly at about 6%.**

For continuous returns, the Kelly fraction is $f^* = \mu/\sigma^2 = 0.08/0.04 = 2$. Growth at fraction $f$ is $g(f) = f\mu - \tfrac{1}{2}f^2\sigma^2$.

- Full Kelly: $2(0.08) - 0.5(4)(0.04) = 0.16 - 0.08 = 0.08$.
- Half Kelly: $1(0.08) - 0.5(1)(0.04) = 0.08 - 0.02 = 0.06$.

Half-Kelly keeps 75% of the growth with half the volatility (20% instead of 40%), which is why desks rarely go above it, especially when $\mu$ is estimated with error.

Common mistake: using $\mu/\sigma$ (the Sharpe ratio, 0.4) as the leverage instead of $\mu/\sigma^2$.

### case_study-006 [easy]

A junior shows you a backtest of a daily large-cap reversal strategy with a Sharpe ratio of 3.5. The signal is computed from each day's closing price, and the trade is booked at that same closing price. What is the problem and how do you fix it?

#### Solution

**Lookahead bias: the signal uses the close you are assumed to trade at. Trade at the next available price (next open or a later close) and re-run.**

You cannot know the closing price before the close auction is done, so you cannot both compute the signal from it and fill at it. For a reversal strategy this is especially damaging, because the close you "buy" at is exactly the price that triggered the signal, and much of the next-day reversal is captured by that impossible fill. Lag execution by at least one step, add realistic costs, and expect the Sharpe to fall sharply; a daily large-cap strategy showing 3.5 should have triggered suspicion on its own.

Common mistake: "fixing" it by lagging the signal date label while still filling at the same close.

### case_study-007 [medium]

A \$10 million portfolio has a daily return volatility of 1.2%. Assuming normal returns and zero mean, compute the 1-day 99% VaR and the 10-day 99% VaR.

#### Solution

**1-day VaR ≈ \$279,000; 10-day VaR ≈ \$883,000.**

The 99% one-sided normal quantile is 2.326. One day: $2.326 \times 0.012 \times 10{,}000{,}000 \approx 279{,}162$. Ten days, assuming independent daily returns, scale by $\sqrt{10} \approx 3.162$: about \$882,800.

Square-root-of-time scaling assumes no autocorrelation and a constant position; in a crisis, trending markets and forced holding periods make it understate risk.

Common mistake: multiplying by 10 instead of $\sqrt{10}$, which gives \$2.79 million.

### case_study-008 [hard]

You run a pair trade: long \$5 million of stock A, short \$5 million of stock B. Both have 20% annual volatility and their historical correlation is 0.8. (a) What is the annual volatility of the pair in dollars, and the 1-day 99% VaR? (b) In a stress episode the correlation falls to 0.5. Recompute both.

#### Solution

**(a) \$632,000 per year, 1-day VaR ≈ \$92,700. (b) \$1,000,000 per year, 1-day VaR ≈ \$146,500, up 58%.**

Each leg has dollar vol $0.2 \times 5\text{M} = 1\text{M}$. For a long–short pair the variance is $\sigma_A^2 + \sigma_B^2 - 2\rho\sigma_A\sigma_B$:

- $\rho = 0.8$: $\sqrt{1 + 1 - 1.6} = \sqrt{0.4} \approx 0.632$ million.
- $\rho = 0.5$: $\sqrt{1 + 1 - 1} = 1$ million.

Daily VaR $= 2.326 \times \sigma_{\text{annual}}/\sqrt{252}$, giving about \$92,700 and \$146,500.

A hedged book's risk lives in the correlation. A long-only book is hurt when correlations *rise*; a pair trade is hurt when they *fall*. Risk limits set on calm-period correlation will be breached without any change in position.

Common mistake: using the long-only formula with $+2\rho\sigma_A\sigma_B$, which says the pair is riskier than either leg.

### case_study-009 [easy]

A stock trades 2 million shares a day at \$50. Your fund's rule is never to exceed 5% of daily volume when entering a position, and it enters each position over one day. Roughly how much capital can this strategy deploy per name, and across a universe of 200 similar names?

#### Solution

**About \$5 million per name and about \$1 billion across 200 names.**

5% of 2M shares is 100,000 shares per day, times \$50 is \$5M. With 200 names: $200 \times 5\text{M} = 1\text{B}$. This is a ceiling: if you also need to *exit* within a day, or if signals cluster in the same names on the same day, practical capacity is lower.

Common mistake: sizing on shares outstanding or market cap instead of traded volume; liquidity, not company size, sets capacity.

### case_study-010 [medium]

You must buy 200,000 shares of a \$40 stock. It trades 2 million shares a day and has 2% daily volatility. Use the square-root impact rule of thumb, cost ≈ daily vol × √(order size / daily volume), applied to each day's trading. Compare the impact cost of doing it all today versus splitting it evenly over two days. What does splitting cost you in return?

#### Solution

**One day: about 63 bps (≈ \$50,600). Two days: about 45 bps (≈ \$35,800). Splitting saves ≈ \$15,000 but exposes the unfilled half to an extra day of price risk.**

Notional is \$8M.

- One day: $2\% \times \sqrt{200{,}000/2{,}000{,}000} = 2\% \times 0.316 = 0.632\%$.
- Two days of 100,000: each day $2\% \times \sqrt{0.05} = 0.447\%$, and that applies to the whole notional in total.

The trade-off is timing risk: the half traded tomorrow carries one day of 2% volatility on \$4M, a standard deviation of about \$80,000, far larger than the \$15,000 expected saving. Whether to split depends on your risk aversion and on whether your alpha decays by tomorrow.

Common mistake: assuming impact is linear in size, in which case splitting would save nothing.

### case_study-011 [medium]

A backtest shows an annualized Sharpe ratio of 1.2 over 3 years of daily data. (a) Roughly what is the t-statistic of the mean return? (b) The researcher tried 20 variants and is reporting the best. Using a Bonferroni correction at 5%, what Sharpe would the best variant need over 3 years to be convincing?

#### Solution

**(a) t ≈ 2.1 (p ≈ 0.04). (b) About 1.75.**

(a) The t-stat of the mean is approximately $SR_{\text{annual}}\sqrt{T_{\text{years}}} = 1.2\sqrt{3} \approx 2.08$, two-sided $p \approx 0.038$. Marginal even for a single test.

(b) With 20 tries, Bonferroni requires $p < 0.05/20 = 0.0025$, i.e. $|t| > 3.02$. So $SR > 3.02/\sqrt{3} \approx 1.75$.

The reported 1.2 is well within what the best of 20 noise strategies could produce. Get more data, or hold out a truly unseen period.

Common mistake: computing the t-stat from the number of daily observations ($\sqrt{756}$) with the *annual* Sharpe, which inflates it by a factor of about 16.

### case_study-012 [hard]

A stock trades at \$50 and will pay a \$1 dividend in 6 months. The 1-year European 50-strike call is \$5.50 and the put is \$3.20. The continuously compounded rate is 5%. Is there an arbitrage? Give the trade and the profit in today's money.

#### Solution

**Yes. The call is rich by about \$0.84: sell the call, buy the put, buy the stock, and borrow the rest.**

Parity with a known dividend: $C - P = S - PV(D) - Ke^{-rT}$.

- $PV(D) = 1 \times e^{-0.05 \times 0.5} \approx 0.9753$.
- $Ke^{-rT} = 50e^{-0.05} \approx 47.5615$.
- Fair $C - P = 50 - 0.9753 - 47.5615 \approx 1.4632$.

Market $C - P = 2.30$, so the call is rich (or the put cheap) by $\approx 0.8368$.

Trade today: sell call (+5.50), buy put (−3.20), buy stock (−50): net −47.70. Borrow 47.70. In 6 months the dividend (\$1) repays part of the loan. At expiry you deliver the stock for exactly \$50 via the call or the put. The PV of what you receive ($0.9753 + 47.5615 = 48.5368$) exceeds the 47.70 you paid by \$0.84 per share.

Common mistake: ignoring the dividend, which puts fair $C - P$ at 2.44 and makes it look like the *put* is rich, reversing the trade.

### case_study-013 [easy]

You are short 20 put contracts (100 shares each), each put with delta −0.30. The stock falls \$1.50. Ignoring gamma and other Greeks, what is your approximate P&L?

#### Solution

**About −\$900.**

A short put has positive delta: $-20 \times 100 \times (-0.30) = +600$ share-equivalents. A \$1.50 fall costs $600 \times 1.50 = 900$. The P&L is really a bit worse than this, because a short option is short gamma and your delta grows as the stock falls.

Common mistake: treating "short" plus a negative delta as a negative position and concluding you made money on the drop.

### case_study-014 [medium]

A backtest picks stocks from *today's* index membership and tests them over the past 10 years. As a toy model: of 100 stocks that were in the index 10 years ago, 90 are still there and returned +50% each over the period; 10 were removed after falling 80%. Equal weight, no rebalancing. What does the survivor-only backtest show versus the true return?

#### Solution

**Survivor-only: +50%. True: +37%. Survivorship bias adds 13 percentage points.**

True return: $0.9 \times 50\% + 0.1 \times (-80\%) = 45\% - 8\% = 37\%$. Selecting on today's members drops exactly the losers, so the backtest shows +50%.

The fix is point-in-time universe data: at each rebalance date, use the members *as of that date*, including names that later delisted, with their delisting returns.

Common mistake: thinking survivorship bias only matters for small caps; any universe chosen with hindsight has it, and strategies that buy cheap or distressed names are hit hardest.

### case_study-015 [hard]

In the Avellaneda–Stoikov market-making model, your reservation price is $r = s - q\gamma\sigma^2(T-t)$ and the optimal total spread around it is $\delta = \gamma\sigma^2(T-t) + \frac{2}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right)$. The mid is $s = 100$, you are long $q = 5$ units, risk aversion $\gamma = 0.1$, $\sigma = 2$ (price units per unit time), $T - t = 0.5$, and order-arrival decay $k = 1.5$. Compute your bid and ask. What is unusual about the ask?

#### Solution

**Reservation price 99.00, spread ≈ 1.49, so bid ≈ 98.25 and ask ≈ 99.75. The ask is below the 100 mid.**

- $r = 100 - 5(0.1)(4)(0.5) = 100 - 1 = 99$.
- $\delta = 0.1(4)(0.5) + 20\ln(1 + 0.0667) = 0.2 + 20(0.06454) \approx 1.491$.
- Quotes: $99 \pm 0.745$, i.e. 98.25 / 99.75.

With 5 units of inventory, the model is willing to sell below the market mid, since the inventory risk you shed is worth more than the half-spread you give up. In practice you would also check this against the best bid: an ask at 99.75 could cross the book, and you might simply hit bids instead.

Common mistake: adding the inventory adjustment (moving quotes *up* when long), which accumulates more inventory.
