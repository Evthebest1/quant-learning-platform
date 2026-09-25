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

### case_study-016 [easy]

You make markets in a stock whose fair value you estimate at \$50.00. Your normal quote is 20 cents wide, centered on fair value. You currently hold a long inventory of 4,000 shares, and your rule is to shift the center of your quote down 2 cents per 1,000 shares of long inventory. What bid and ask do you show?

#### Solution

**Bid \$49.82, ask \$50.02.**

Skew: 4 × 2 cents = 8 cents, so the quote center moves from \$50.00 to \$49.92. Half the width (10 cents) on each side gives \$49.82 / \$50.02. Skewing down makes you more likely to be lifted at the ask (selling down inventory) and less likely to be hit at the bid (buying more), while the quote stays 20 cents wide throughout.

Common mistake: skewing only the ask down and leaving the bid at fair value, which narrows the market on one side and changes your risk instead of just re-centering it.

### case_study-017 [medium]

You are long 20 contracts (100 shares each) of a call with delta 0.50 and gamma 0.04 per share. The stock rises \$4. Using a delta-gamma approximation, what is your P&L?

#### Solution

**About +\$4,640.**

Per-share P&L from a delta-gamma expansion is $\Delta \times \delta S + \tfrac{1}{2}\Gamma(\delta S)^2 = 0.50(4) + 0.5(0.04)(4^2) = 2.00 + 0.32 = 2.32$. With 20 contracts × 100 shares = 2,000 shares of exposure, total P&L is about $2.32 \times 2{,}000 = 4{,}640$.

Common mistake: using only delta ($0.50 \times 4 \times 2{,}000 = 4{,}000$) and dropping the gamma term, which understates the gain on a long-gamma position when the stock makes a sizeable move.

### case_study-018 [hard]

A stock has 1-year European options at two strikes, with continuously compounded rate $r = 4\%$: the 50-strike call is \$12.00 and put is \$4.00; the 60-strike call is \$7.50 and put is \$7.80. A box spread (long the 50-call, short the 60-call, long the 60-put, short the 50-put) pays exactly the strike width, \$10, at expiry no matter where the stock ends up. What should the box cost today, what does it actually cost to put on, and is there an arbitrage?

#### Solution

**Fair value is about \$9.61; the box actually costs \$8.30 to put on — it's cheap by about \$1.31 today (roughly \$1.36 at expiry).**

The box is riskless: at expiry the 50/60 call spread and the 60/50 put spread together are always worth $60 - 50 = 10$ regardless of the stock price, so its fair price today is the present value $10e^{-rT} = 10e^{-0.04} \approx 9.608$.

Cost to establish it: pay the 50-call, receive the 60-call, pay the 60-put, receive the 50-put:

$$12.00 - 7.50 + 7.80 - 4.00 = 8.30.$$

Since 8.30 is less than the fair value of 9.61, buy the box: it costs 8.30 today and is worth 10 for certain at expiry, a locked-in profit of about $9.608 - 8.30 = 1.31$ in today's dollars (equivalently, $10 - 8.30e^{0.04} \approx 1.36$ at expiry).

Common mistake: comparing the 8.30 cost directly to the 10 payoff and calling the profit \$1.70, ignoring that the \$8.30 is tied up (and could earn the risk-free rate) for a year.

### case_study-019 [easy]

You have an edge on a bet that pays even money (win the bet size, lose the bet size), with a 55% chance of winning. What fraction of your bankroll does the Kelly criterion recommend betting?

#### Solution

**10% of bankroll.**

For an even-money bet, the Kelly fraction is $f^* = p - q = 2p - 1 = 2(0.55) - 1 = 0.10$.

Common mistake: betting the full "edge" (win probability minus 50%, i.e. 5%) instead of doubling it — the even-money Kelly formula is $2p-1$, not $p - 0.5$.

### case_study-020 [medium]

A backtest assumes it can fill an order that is 30% of a day's volume at the day's VWAP, no impact modeled. Using the square-root rule of thumb, cost ≈ daily volatility × √(order size ÷ daily volume), with 2% daily volatility, what is the realistic impact cost of trading 30% of ADV in a day, and how does that participation rate compare to a sane limit?

#### Solution

**Realistic impact is about 1.1% of notional — and 30% of ADV is roughly triple what a well-run desk would trade in a day.**

$$2\% \times \sqrt{0.30} = 2\% \times 0.548 \approx 1.095\%.$$

A cost like that, paid on every trade the backtest makes, is easily large enough to erase a strategy's edge if it wasn't modeled. Desks generally cap single-day participation well under 10% of ADV (see the 5% rule used for capacity sizing) specifically because impact grows with the square root of size — at 30% of ADV you're paying for liquidity you don't actually have.

Common mistake: assuming a VWAP fill assumption is "conservative enough" and skipping an impact estimate entirely, because VWAP sounds like an achievable average rather than a fill you had to push the market to get.

### case_study-021 [easy]

A \$5,000,000 portfolio has daily return volatility of 1.5%. Assuming normal returns and zero mean, what is the 1-day 99% VaR?

#### Solution

**About \$174,450.**

$$2.326 \times 0.015 \times 5{,}000{,}000 \approx 174{,}450.$$

The 99% one-sided normal quantile, 2.326, converts a standard deviation of daily P&L into the loss you'd expect to exceed only 1% of the time.

Common mistake: using the 95% quantile (1.645) out of habit, which understates the loss (about \$123,375) relative to what was actually asked.

### case_study-022 [medium]

You must sell 500,000 shares of a stock (average daily volume 5,000,000 shares, daily volatility 2%) over the next two trading days. There's no near-term catalyst in the name itself, but a Fed announcement in three days could move the whole market (and your stock with it) by roughly 3% in either direction, unrelated to your reason for selling. Using the square-root impact rule, compare spreading the order over two days versus the market risk of not being done before the Fed event, and decide.

#### Solution

**Finish over the two days as planned — the ~3% macro risk on unsold shares dwarfs the impact-cost saving from trading any slower.**

Splitting 500,000 shares (10% of ADV) evenly over two days means trading 5% of ADV per day: impact $\approx 2\% \times \sqrt{0.05} \approx 0.447\%$ of notional, versus $2\% \times \sqrt{0.10} \approx 0.632\%$ if rushed into one day — a difference of well under 1 percentage point either way. Against that, holding any meaningful chunk of the position past the Fed announcement exposes it to an expected-zero but 3%-standard-deviation move that has nothing to do with your alpha and isn't compensated. The impact-cost math argues for a couple of extra days to trade patiently; the event-risk math argues for being flat before the event. Both point to finishing within the two days already planned, not stretching further to save a few extra basis points of impact.

Common mistake: treating "lower impact cost" as the only consideration and recommending a slower, multi-day schedule that leaves shares exposed straight through a binary macro event.

### case_study-023 [hard]

You're asked to sanity-check a market maker's claimed \$300 million annual profit in SPY options. Assume: SPY options trade about 2,000,000 contracts/day; this market maker is on one side of about 25\% of that volume; their average captured edge, after adverse selection, is 1.5 cents per share (one contract = 100 shares); and there are 252 trading days/year. Does \$300 million pass a back-of-envelope check?

#### Solution

**Roughly, yes — the back-of-envelope estimate is about \$189 million, and \$300 million is only about 1.6× that, the same order of magnitude.**

Contracts touched per day: $2{,}000{,}000 \times 0.25 = 500{,}000$. Edge per contract is $1.5 \times 100 = 150$ cents (\$1.50). Daily P&L: $500{,}000 \times 1.50 = 750{,}000$, i.e. \$750,000. Annual: $750{,}000 \times 252 \approx 189{,}000{,}000$, about \$189 million.

\$300M isn't absurd next to a \$189M estimate built on rough inputs — a slightly higher market share, a slightly wider captured edge, or volume growth late in the year would close the gap. But it's on the high side of this estimate, so before accepting it you'd want to pressure-test the 25% market-share and 1.5-cent edge assumptions specifically, since the answer is roughly linear in both.

Common mistake: treating "doesn't match exactly" as "the number is wrong" — a Fermi estimate is a sanity check for order of magnitude (is it \$20M, \$200M, or \$2B?), not a precise forecast; 1.6× is a pass, 16× would not be.

### case_study-024 [easy]

A strategy wins 55% of trades, averaging +\$200 on wins and −\$180 on losses. What is the expected P&L per trade?

#### Solution

**+\$29 per trade.**

$$E[\text{P\&L}] = 0.55(200) + 0.45(-180) = 110 - 81 = 29.$$

A positive win rate isn't enough on its own — the average win, average loss, and win rate all have to be combined; a 55% win rate with a bad win/loss size ratio can still be a losing strategy.

Common mistake: concluding "55% win rate, so it's profitable" without weighting by the size of wins and losses.

### case_study-025 [medium]

You quote a stock with a half-spread of 4 cents. From markout analysis, 25% of the orders that hit you are informed, and an informed trade moves the price 20 cents against you on average afterward. Uninformed trades carry no subsequent move. What is your expected P&L per trade, and what half-spread would break even?

#### Solution

**Expected P&L is −1 cent per trade; break-even half-spread is 5 cents (a 10-cent spread).**

Every trade earns the half-spread $h$, and informed trades additionally cost 20 cents:

$$E[\text{P\&L}] = h - 0.25 \times 20 = 4 - 5 = -1 \text{ cent}.$$

Setting $h - 5 = 0$ gives $h = 5$ cents.

Common mistake: computing the adverse-selection cost incorrectly by forgetting it's simply "fraction informed × size of the move against you," and instead blending in the uninformed share of trades a second time.

### case_study-026 [easy]

You are long 50 call contracts (100 shares each), delta 0.40 per share. The stock rises \$2. Ignoring gamma, what is your approximate P&L?

#### Solution

**About +\$4,000.**

$$50 \times 100 \times 0.40 \times 2 = 4{,}000.$$

Delta tells you the option position's instantaneous share-equivalent exposure; multiply contracts × shares/contract × delta × the price move.

Common mistake: forgetting the 100-share multiplier per contract and understating the P&L by a factor of 100.

### case_study-027 [easy]

A non-dividend stock trades at \$80. With interest rates at zero, the European 80-strike call (1 month) trades at \$4.50 and the put at \$3.00. Is there an arbitrage? If so, give the trade and the locked-in profit per share.

#### Solution

**Yes: sell the call, buy the put, buy the stock, locking in \$1.50 per share.**

With $r = 0$, parity requires $C - P = S - K = 80 - 80 = 0$. The market has $C - P = 1.50$, so the call is rich. The conversion (short call, long put, long stock) costs $-4.50 + 3.00 + 80 = 78.50$ today. At expiry the position is worth exactly the strike, \$80, whichever way the stock moves. Profit: $80 - 78.50 = 1.50$.

Common mistake: buying the call and selling the put instead (the reverse conversion), which locks in a \$1.50 loss rather than a gain.

### case_study-028 [medium]

A strategy has expected excess return of 12% per year and volatility of 24%, returns roughly normal. (a) What leverage does Kelly recommend? (b) What long-run growth rate does full Kelly deliver, and what does half-Kelly deliver?

#### Solution

**(a) Leverage about 2.08×. (b) Full Kelly grows at about 12.5% per year; half-Kelly at about 9.4%.**

Kelly fraction: $f^* = \mu/\sigma^2 = 0.12/0.24^2 = 0.12/0.0576 \approx 2.083$. Growth at fraction $f$ is $g(f) = f\mu - \tfrac{1}{2}f^2\sigma^2$.

- Full Kelly: $g(f^*) = \mu^2/(2\sigma^2) = 0.0144/0.1152 = 0.125$.
- Half Kelly ($f = 1.042$): $g \approx 0.09375$, exactly 75% of the full-Kelly growth rate — a general property of half-Kelly.

Common mistake: computing $f^*$ correctly but then applying it to the Sharpe ratio ($\mu/\sigma = 0.5$) instead of $\mu/\sigma^2$ when reporting leverage.

### case_study-029 [hard]

A strategy backtest runs at 3× leverage (equity 1, position 3, borrowed 2, financing ignored for simplicity) with no margin calls modeled. The broker's maintenance margin requires equity ÷ position value ≥ 25%. If the unlevered portfolio falls by $R$, the levered equity ratio is $\dfrac{1-3R}{3(1-R)}$. At what unlevered drawdown $R$ does a margin call trigger, and does the backtest's largest historical (unlevered) drawdown of 18% breach it?

#### Solution

**A margin call triggers at an unlevered drawdown of about 11.1% — well inside the backtest's own 18% max drawdown, so yes, it breaches it.**

Set the ratio to the 25% maintenance level:

$$\frac{1-3R}{3(1-R)} = 0.25 \implies 1-3R = 0.75(1-R) \implies R = \frac{0.25}{2.25} \approx 0.1111.$$

The backtest's historical 18% drawdown is larger than 11.1%, meaning that if this strategy had actually been run at 3× leverage through its own worst historical period, the broker would have forced a liquidation partway through the drawdown — almost certainly near the bottom, at the worst possible time. A backtest that applies leverage after the fact, without modeling this, overstates both the return (you never actually hold through the recovery) and understates the risk.

Common mistake: assuming leverage just multiplies the drawdown by the same factor (tripling an 18% drawdown to 54% and checking only whether *that* wipes out the account), rather than checking the maintenance-margin trigger, which fires much earlier.

### case_study-030 [medium]

A portfolio holds long \$3,000,000 of stock A (25\% annual vol) and long \$2,000,000 of stock B (25% annual vol), historical correlation 0.3. (a) What is the portfolio's annual dollar volatility? (b) In a crash, correlation rises to 0.9. Recompute, and how much does risk increase?

#### Solution

**(a) About \$1.02 million per year. (b) About \$1.22 million per year, up roughly 20%.**

Dollar vols: $\sigma_A = 0.25 \times 3{,}000{,}000 = 750{,}000$, $\sigma_B = 0.25 \times 2{,}000{,}000 = 500{,}000$. For a long-only combination, variance is $\sigma_A^2 + \sigma_B^2 + 2\rho\sigma_A\sigma_B$.

- $\rho = 0.3$: $\sqrt{750{,}000^2 + 500{,}000^2 + 2(0.3)(750{,}000)(500{,}000)} \approx 1{,}018{,}600$.
- $\rho = 0.9$: $\sqrt{750{,}000^2 + 500{,}000^2 + 2(0.9)(750{,}000)(500{,}000)} \approx 1{,}219{,}600$, an increase of about 19.7%.

Unlike a hedged pair (where rising correlation *helps*), a long-only book gets riskier exactly when diversification breaks down in a crash — the moment you'd most want the two positions to behave differently, they move together instead.

Common mistake: using the hedged/pair-trade formula ($-2\rho\sigma_A\sigma_B$) for a long-only book, which would show risk *falling* as correlation rises.

### case_study-031 [easy]

You need to buy 10,000 shares of a stock quoted \$50.00 bid / \$50.04 ask, with no urgency (no short-term alpha decay). Would you cross the spread with a market order, or work the order passively? Roughly how much is at stake per share?

#### Solution

**Work it passively — roughly 4 cents a share, or about \$400 on the order, is at stake.**

Crossing with a market order pays the ask, about 2 cents above the \$50.02 mid. Posting passively near the bid and waiting to be filled can instead earn roughly the half-spread — a swing of about 4 cents/share (the full spread) between paying it and earning it, or about \$400 on 10,000 shares. With no urgency, there's no reason to pay for immediacy you don't need; urgency (and the risk of not getting filled) is exactly what justifies crossing the spread.

Common mistake: assuming a market order is always "safer" because it guarantees execution, without weighing that guarantee against its cost when there's no time pressure.

### case_study-032 [easy]

Fermi-estimate: roughly how many shares of S&P 500 stocks trade in the US per day, in aggregate? Use average daily dollar volume of about \$500 billion and an average S&P 500 share price of about \$150.

#### Solution

**About 3.3 billion shares per day.**

$$\frac{500{,}000{,}000{,}000}{150} \approx 3.33 \times 10^9 \text{ shares}.$$

The estimate is only as good as its inputs — dollar volume and average price both move around — but dividing aggregate dollar volume by a representative price is the right first move for this kind of estimate, and the answer should be checked against known reference points (e.g. total US equity volume, which is in this same ballpark) rather than trusted blindly.

Common mistake: skipping the sanity check against a known reference number and reporting whatever the arithmetic gives, even if it's off by an order of magnitude.

### case_study-033 [medium]

Two independent strategies show a return correlation of 0.30 over 60 months, purely by chance. What R² does this imply, and is 0.30 statistically distinguishable from zero at this sample size? Use $t = r\sqrt{n-2}/\sqrt{1-r^2}$.

#### Solution

**$R^2 = 0.09$ (9% of variance "explained"), and yes — $t \approx 2.40$, which is statistically significant at the 5% level despite the small R².**

$$t = \frac{0.30\sqrt{58}}{\sqrt{1-0.09}} = \frac{0.30 \times 7.616}{0.954} \approx 2.40.$$

With 58 degrees of freedom, that clears the roughly 2.0 threshold for two-sided 5% significance. The lesson is that "statistically significant" and "practically meaningful" are different claims: a correlation that's real (not noise) can still explain very little of what's going on — here, 91% of the variance in one strategy's returns is unrelated to the other's.

Common mistake: treating "R² is small" and "not statistically significant" as the same conclusion — they answer different questions.

### case_study-034 [hard]

Using the Avellaneda–Stoikov reservation price $r = s - q\gamma\sigma^2(T-t)$ and optimal spread $\delta = \gamma\sigma^2(T-t) + \frac{2}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right)$: mid $s = 200$, you are short $q = -8$ units, risk aversion $\gamma = 0.05$, $\sigma = 3$, $T-t = 0.25$, order-arrival decay $k = 1.2$. Compute your bid and ask. What is unusual about the bid?

#### Solution

**Reservation price 200.90, spread ≈ 1.745, so bid ≈ 200.03 and ask ≈ 201.77. The bid sits above the 200 mid.**

- $r = 200 - (-8)(0.05)(9)(0.25) = 200 + 0.9 = 200.9$.
- $\delta = 0.05(9)(0.25) + \frac{2}{0.05}\ln(1+0.0417) = 0.1125 + 40(0.0408) \approx 1.745$.
- Quotes: $200.9 \pm 0.873$, i.e. 200.03 / 201.77.

Being short 8 units, the model shifts both quotes up to attract sellers (to cover) and discourage further shorting — and the pull is strong enough that even the *bid* ends up above the mid. In practice you'd check this against the best bid in the market: a bid at 200.03 could be inside the touch and simply not compete, so you'd lift offers instead if you needed inventory back urgently.

Common mistake: shifting quotes down when short (mirroring the long-inventory intuition), which would only add to the short position instead of covering it.

### case_study-035 [medium]

You are long 100 contracts (100 shares each) of a straddle, vega 0.12 per share per vol point (1%). Implied vol rises from 25% to 29%. Approximate the vega P&L.

#### Solution

**About +\$4,800.**

Vega P&L per share is $\text{vega} \times \Delta\text{vol (in points)} = 0.12 \times 4 = 0.48$. With $100 \times 100 = 10{,}000$ shares of exposure, total P&L is about $0.48 \times 10{,}000 = 4{,}800$.

Common mistake: using the *percentage change* in vol (29/25 − 1 ≈ 16%) instead of the change in vol *points* (4) — vega is quoted per point of implied vol, not per percent change in implied vol.

### case_study-036 [easy]

A non-dividend stock trades at \$30. With interest rates at zero, the European 30-strike call (1 month) trades at \$1.80 and the put at \$3.20. Is there an arbitrage? If so, give the trade and the locked-in profit per share.

#### Solution

**Yes: buy the call, sell the put, sell the stock short, locking in \$1.40 per share.**

Fair parity at $r = 0$ requires $C - P = S - K = 0$; the market shows $C - P = 1.80 - 3.20 = -1.40$, so the put is rich relative to the call. The reverse conversion (long call, short put, short stock) brings in $-1.80 + 3.20 + 30 = 31.40$ today. At expiry you must deliver the stock to close the short, at exactly the strike, \$30, either by exercising your call or being assigned on your short put. Profit: $31.40 - 30 = 1.40$.

Common mistake: doing the standard conversion (sell call, buy put, buy stock) instead of the reverse, which loses \$1.40 because it's the put, not the call, that's mispriced here.

### case_study-037 [hard]

Your backtest estimates $\mu = 10\%$ annual excess return and $\sigma = 20\%$, and you size at full Kelly using the point estimate, $f^* = \mu/\sigma^2 = 2.5\times$. Your estimate of $\mu$ has a standard error large enough that the true $\mu$ could easily be only 5%. If the true $\mu$ is 5%, what growth rate does your 2.5× position actually deliver — and what would the correctly-sized position have delivered?

#### Solution

**At 2.5× leverage sized for a 10% edge, the actual growth rate with a true 5% edge is exactly 0% — you take on all the volatility of leverage for none of the long-run growth. Correctly sized (1.25×) for the true 5% edge, growth would be about 3.1%.**

Growth at fraction $f$ against a true $\mu$ is $g(f) = f\mu - \tfrac{1}{2}f^2\sigma^2$. With $f = 2.5$ and true $\mu = 0.05$:

$$g(2.5) = 2.5(0.05) - 0.5(2.5)^2(0.04) = 0.125 - 0.125 = 0.$$

The correctly sized fraction for $\mu=0.05$ is $f^*_{\text{true}} = 0.05/0.04 = 1.25$, giving $g(1.25) = 0.05^2/(2 \times 0.04) \approx 0.03125$.

Kelly sizing assumes you *know* $\mu$; in practice it's estimated with error, and the growth penalty for overbetting isn't gentle — it can erase the entire edge, or worse, turn it negative, which is exactly why desks run well below full Kelly.

Common mistake: assuming growth degrades gracefully and proportionally to the sizing error, rather than checking that it can fall all the way to zero (or below) from overbetting on an overestimated $\mu$.

### case_study-038 [easy]

A junior's backtest of a strategy that fully turns over the portfolio every day shows 15% annual return gross of costs. The average bid-ask spread is 8 bps, and no commissions or fees are modeled. Roughly what does the spread alone cost annually, and does the strategy still look attractive?

#### Solution

**About 20.2% per year in spread costs alone — more than the entire 15% gross return, so no, it's a net loser.**

Full daily turnover means paying roughly the spread (8 bps) on the round trip essentially every trading day:

$$8 \text{ bps} \times 252 \approx 2{,}016 \text{ bps} \approx 20.2\%.$$

A 15% gross return can't survive that, before even adding commissions, financing, or market impact beyond the quoted spread. High turnover multiplies small per-trade costs into a large annual drag, which is why gross returns are close to meaningless for high-turnover strategies without a real cost model.

Common mistake: comparing the 8 bps spread to the 15% *annual* return directly (it looks tiny) instead of first multiplying it by how many times per year it's paid.

### case_study-039 [easy]

Two long positions, each \$1,000,000 with 15% annual volatility. If their correlation is 1.0, what is the combined position's annual dollar volatility? If it's 0?

#### Solution

**Perfectly correlated: \$300,000. Uncorrelated: about \$212,100.**

Each leg's dollar vol is $0.15 \times 1{,}000{,}000 = 150{,}000$. For a long-only combination:

- $\rho = 1$: $\sigma_A + \sigma_B = 150{,}000 + 150{,}000 = 300{,}000$ (volatilities simply add).
- $\rho = 0$: $\sqrt{150{,}000^2 + 150{,}000^2} = 150{,}000\sqrt{2} \approx 212{,}100$.

Diversification only reduces risk below the simple sum when positions aren't perfectly correlated — two long positions in the same direction never diversify all the way to zero, unlike a hedge.

Common mistake: assuming two \$1M, 15\%-vol positions always combine to \$300,000 of risk, regardless of correlation, rather than recognizing that's only the $\rho = 1$ upper bound.

### case_study-040 [medium]

Comparing venues for an urgent order: on the lit exchange, you cross the spread for a certain 3 cents/share (relative to mid). In a dark pool, you might get the midpoint (0 cents relative to mid) but are filled only 40% of the time; the other 60% goes to the lit exchange later at an expected 4 cents/share (wider, since the market may be moving). Which is cheaper in expectation: lit directly, or dark first?

#### Solution

**Trying dark first is cheaper in expectation: about 2.4 cents/share versus 3 cents/share on the lit exchange, a savings of about 0.6 cents/share.**

$$E[\text{cost}] = 0.4(0) + 0.6(4) = 2.4 \text{ cents/share}.$$

The comparison has to be done in expectation, weighing the *probability* of each outcome against its cost, not just comparing the best-case dark fill to the lit price. It also ignores the downside case that the later lit fill could be a lot worse than 4 cents if the market moves adversely while you wait on the dark pool — a real consideration this expected-value comparison doesn't capture.

Common mistake: comparing the dark pool's best case (0 cents) directly to the lit cost (3 cents) and concluding dark is "obviously" better by the full 3 cents, ignoring the 60% chance of a worse, delayed fill.

### case_study-041 [easy]

A market maker captures an average of half the spread, 2 cents, on each filled order. The stock trades 2,000,000 shares/day, and the market maker's quotes are filled on about 15% of that volume. Roughly what's the gross daily spread-capture P&L, before adverse selection?

#### Solution

**About \$6,000/day.**

Volume captured: $0.15 \times 2{,}000{,}000 = 300{,}000$ shares. Gross P&L: $300{,}000 \times 0.02 = 6{,}000$ dollars.

This is gross of adverse selection — the informed-flow cost has to be netted against it before you know whether the desk is actually profitable.

Common mistake: reporting this gross number as the market maker's actual daily profit, without subtracting the adverse-selection losses that come with the same flow.

### case_study-042 [medium]

A quant tests a new execution algo against the old one separately on 8 different stocks (not pooled), and finds a "statistically significant" (p < 0.05) improvement on 1 of the 8, no significant difference on the other 7. Should the desk switch to the new algo firm-wide on this evidence?

#### Solution

**No — with 8 independent tests at the 5% level, finding 1 "significant" result is exactly what pure chance predicts, even with no real effect.**

Expected false positives under 8 independent null tests: $8 \times 0.05 = 0.4$, so observing 1 is unremarkable. A Bonferroni correction for 8 tests would require $p < 0.05/8 = 0.00625$ for that one result to be convincing on its own — a much higher bar than the p < 0.05 it actually cleared.

Common mistake: treating each of the 8 tests as if it were the *only* test run, ignoring that testing many stocks separately (instead of pooling the data or requiring replication) inflates the chance of a spurious "win."

### case_study-043 [medium]

You cap your inventory so that a 1-day 99% loss stays within a \$40,000 risk budget. The stock is \$25 with 2% daily volatility (\$0.50/share). What is the maximum number of shares you can hold?

#### Solution

**About 34,400 shares.**

$$\text{max shares} = \frac{40{,}000}{2.326 \times 0.50} \approx \frac{40{,}000}{1.163} \approx 34{,}400.$$

The risk budget divided by (z-score × per-share dollar volatility) gives the position size at which the 99% VaR of the position exactly equals the budget.

Common mistake: dividing the risk budget by the stock's price (\$25) instead of its per-share dollar *volatility*, which sizes for notional exposure rather than actual risk.

### case_study-044 [easy]

You risk 1% of your \$200,000 account per trade. Your stop-loss is \$0.50 away from your entry price. How many shares can you buy?

#### Solution

**4,000 shares.**

Risk amount: $0.01 \times 200{,}000 = 2{,}000$. Shares: $2{,}000 / 0.50 = 4{,}000$.

Position size is set by dividing the dollar amount you're willing to lose by the distance (in price) to where you'd actually get stopped out — not by how much capital you have available to deploy.

Common mistake: sizing off the account size and a target position weight (e.g. "5% of the account") instead of off the stop distance, which decouples the trade's risk from the account's risk budget.

### case_study-045 [medium]

You are long a call with delta 0.60 on a 1,000-share-equivalent position, delta-hedged by shorting 600 shares. The stock rises \$3 and the option's delta rises to 0.75. How many more shares must you sell to stay hedged, and if the stock later reverts to its original price (delta back to 0.60), what does the round trip earn from rebalancing alone (ignore financing and theta)?

#### Solution

**Sell 150 more shares to rehedge; if the stock reverts, buying those 150 back nets about \$450.**

Target short at the new delta: $0.75 \times 1{,}000 = 750$ shares, versus the current 600, so sell an additional 150 shares — at the higher price, $S_0 + 3$.

If the stock reverts to $S_0$, delta reverts to 0.60, so you buy back those same 150 shares at $S_0$ to unwind. You sold at $S_0+3$ and bought at $S_0$: profit $= 150 \times 3 = 450$.

This is gamma scalping: being long gamma means your hedge naturally sells into strength and buys into weakness, capturing profit on round trips — but it isn't free, since it's funded by paying theta on the option position the rest of the time.

Common mistake: rehedging by buying more shares as the stock rises (treating rising delta like rising inventory to offload), which is backwards — a bigger *short* is needed as delta grows on a long call.

### case_study-046 [medium]

A stock trades at \$40 and will pay a \$0.50 dividend in 3 months. With rates at 0%, the 6-month 40-strike call is \$3.20 and the put is \$2.30. Is there an arbitrage? Give the trade and the profit per share.

#### Solution

**Yes: sell the call, buy the put, buy the stock, and borrow the cost — locking in \$1.40 per share.**

With a known dividend and $r=0$, fair parity is $C - P = S - D - K = 40 - 0.50 - 40 = -0.50$. The market shows $C - P = 3.20 - 2.30 = 0.90$, so the call is rich relative to fair by $0.90 - (-0.50) = 1.40$.

Trade today: sell call (+3.20), buy put (−2.30), buy stock (−40): net −39.10, borrowed at $r=0$. The \$0.50 dividend received in 3 months can pay down the loan, leaving \$38.60 owed at expiry. At expiry you deliver the stock for exactly \$40 via whichever option is exercised. Profit: $40 - 38.60 = 1.40$.

Common mistake: ignoring the dividend and computing fair $C-P$ as 0, which understates the mispricing (and, with a bigger dividend, could even flip which side looks rich).

### case_study-047 [easy]

A strategy achieves a Sharpe ratio of 2.5 in-sample, over the exact same 2 years of data used to choose its 5 parameters via a grid search over 500 combinations. What's the main problem here, and what should you ask for before trusting this number?

#### Solution

**This is data snooping / overfitting: the parameters were chosen specifically because they performed well on this data, so the in-sample Sharpe is close to meaningless on its own.**

Searching 500 parameter combinations on the same 2 years of data all but guarantees that *some* combination will look great by chance, even for a strategy with no real edge — the more combinations you try, the more likely one gets lucky. Before trusting the 2.5, ask for genuine out-of-sample performance (data the parameters were never fit on, ideally a later time period) or walk-forward validation, and expect the number to come down substantially.

Common mistake: treating a high in-sample Sharpe as evidence of skill rather than as, potentially, the predictable byproduct of trying 500 things and reporting the best one.

### case_study-048 [medium]

An \$8,000,000 portfolio has daily return volatility of 1%. Compute the 1-day 95% VaR, the 1-day 99% VaR, and the 5-day 95% VaR (assume independent daily returns).

#### Solution

**1-day 95% ≈ \$131,600. 1-day 99\% ≈ \$186,080. 5-day 95% ≈ \$294,300.**

- 1-day 95%: $1.645 \times 0.01 \times 8{,}000{,}000 \approx 131{,}600$.
- 1-day 99%: $2.326 \times 0.01 \times 8{,}000{,}000 \approx 186{,}080$.
- 5-day 95%: $131{,}600 \times \sqrt{5} \approx 294{,}300$.

The confidence level changes the z-score; the horizon scales the whole number by $\sqrt{\text{days}}$, assuming no autocorrelation and a static position.

Common mistake: scaling the 99% number by $\sqrt{5}$ when asked for the 5-day 95% figure, mixing up which VaR belongs to which confidence level.

### case_study-049 [hard]

You regress your strategy's daily returns on the market's daily returns over 2 years (504 observations): beta = 0.35 (SE 0.10), alpha = 0.02%/day (SE 0.015%). (a) Is beta significantly different from 0? From 1? (b) Is the daily alpha significant, what does it annualize to, and is *that* significant?

#### Solution

**(a) Beta is significantly different from both 0 (t ≈ 3.5) and 1 (t ≈ −6.5) — a real, but genuinely low-beta, exposure. (b) Daily alpha is not significant (t ≈ 1.33); it annualizes to about 5.0%, but that headline number is not significant either, because annualizing scales both the estimate and its standard error by the same factor.**

(a) $t_{\beta=0} = 0.35/0.10 = 3.5$; $t_{\beta=1} = (0.35-1)/0.10 = -6.5$. Both comfortably exceed 2 in magnitude.

(b) $t_\alpha = 0.02/0.015 \approx 1.33$, below the roughly 1.96 threshold for 5% significance. Annualized, $\alpha \approx 0.02\% \times 252 \approx 5.04\%$ — but annualizing a rate estimate multiplies *both* the point estimate and its standard error by the same constant (252), so the t-statistic is unchanged at about 1.33. The attractive-looking "5% a year" is not statistically distinguishable from zero over this 2-year sample.

Common mistake: annualizing the alpha estimate but scaling its standard error by $\sqrt{252}$ (the convention for annualizing return *volatility*) instead of by 252 (the correct convention for a rate estimate that already has its own standard error) — this changes the apparent significance of a number that hasn't actually changed.

### case_study-050 [medium]

Fermi-estimate the total daily notional value of US equity options trading. Options volume is roughly 45,000,000 contracts/day, each covering 100 shares, at an average underlying price (weighted across all options activity) of roughly \$120. How does this compare to the roughly \$500 billion/day of underlying equity dollar volume?

#### Solution

**About \$540 billion/day in options notional — comparable to, even slightly larger than, the roughly \$500 billion/day traded in the underlying stocks themselves.**

$$45{,}000{,}000 \times 100 \times 120 = 540{,}000{,}000{,}000.$$

That the derivatives market's notional activity rivals or exceeds the cash equity market it's derived from is a genuinely useful sanity-check figure — it says options aren't a small side market, and flow in one can meaningfully move the other (e.g. via dealer hedging).

Common mistake: forgetting the 100-share contract multiplier and reporting a notional two orders of magnitude too small.

### case_study-051 [hard]

Your desk's 5-minute markout shows: after you buy, the price tends to fall another 4 cents on average; after you sell, the price tends to rise another 3 cents on average. You buy at your bid, \$99.95, and sell at your ask, \$100.05 (mid \$100.00, so the quoted half-spread is 5 cents each side). What is your effective P&L per round trip (one buy, one sell), combining spread capture and adverse-selection markout?

#### Solution

**About +3 cents per round trip — profitable, but only because the 10-cent quoted spread is bigger than the 7-cent adverse-selection cost.**

Naive spread capture on a round trip is the full quoted spread: $100.05 - 99.95 = 0.10$. But the markout says both trades cost you relative to where the price ends up shortly after: the buy is later worth 4 cents less, and the sell is later worth 3 cents more than where you sold it (i.e. you sold too cheap by 3 cents). Netting these against the spread already captured:

$$0.10 - 0.04 - 0.03 = 0.03 \text{ per round trip}.$$

This is the standard decomposition of *realized* spread into quoted spread minus adverse-selection cost — the quoted spread is what you can theoretically earn if the price never moves; the markout is how much of that gets given back to informed counterparties.

Common mistake: adding the markout losses to the spread capture (10 + 4 + 3 = 17 cents) instead of subtracting them, treating "the price moved after my trade" as extra profit rather than a cost.

### case_study-052 [medium]

Stock: bid \$24.99 / ask \$25.01. Rates at 0%. Call: bid \$2.05 / ask \$2.15. Put: bid \$1.80 / ask \$1.90. Accounting for real bid-ask spreads (buy at the ask, sell at the bid), is there still a profitable put-call-parity arbitrage?

#### Solution

**Yes — about \$0.14 per share, even after crossing all three spreads.**

To do the conversion (sell the call, buy the put, buy the stock), you sell the call at its bid, buy the put at its ask, and buy the stock at its ask:

$$-2.05 + 1.90 + 25.01 = 24.86.$$

At expiry you deliver the stock for the strike, \$25, via whichever option is exercised. Profit: $25 - 24.86 = 0.14$ per share.

Real-world parity arbitrage has to clear transaction costs on every leg, not just the theoretical mid-to-mid mispricing — a textbook-looking mispricing can vanish, or even reverse sign, once real bid-ask spreads are applied to each leg in the direction that actually costs you money.

Common mistake: computing the arbitrage using mid prices ($C-P = 2.10-1.85=0.25$ vs. fair $0$) and concluding there's a 25-cent edge, without checking whether it survives real execution costs.

### case_study-053 [hard]

You are long 200 contracts (100 shares each) of a 3-month straddle on a \$60 stock, delta-hedged (delta ≈ 0), with gamma 0.03/share, vega 0.10/share per vol point, and theta −\$0.08/share per day. Overnight, the stock moves \$2.50 and implied vol falls from 30% to 27%. Approximate the day's P&L.

#### Solution

**About −\$5,725 — the vega loss from falling implied vol outweighs the gamma gain from the stock's move.**

Shares of exposure: $200 \times 100 = 20{,}000$. Per share:

- Gamma P&L: $\tfrac{1}{2}(0.03)(2.50)^2 = 0.09375$.
- Vega P&L: $0.10 \times (27-30) = -0.30$.
- Theta: $-0.08$.

Total per share: $0.09375 - 0.30 - 0.08 = -0.28625$. Total: $-0.28625 \times 20{,}000 \approx -5{,}725$.

A long-straddle book isn't just long gamma — it's also long vega, and a vol crush can easily swamp a favorable spot move. The stock moving \$2.50 looks like it should help a long-gamma position, but the 3-point drop in implied vol costs more than three times what the move earned.

Common mistake: computing only the gamma-vs-theta trade-off (as in a pure gamma-scalping scenario) and forgetting that a straddle also carries a large, separate vega exposure that can dominate the day's P&L.

### case_study-054 [medium]

A strategy shows Sharpe 2.0 in-sample over 5 years, but only Sharpe 0.4 out-of-sample over the next 2 years (walked forward, no re-fitting). Is some decay normal, and roughly what does the out-of-sample number itself look like statistically? Would you deploy it?

#### Solution

**Some decay from in-sample to out-of-sample is normal, but this drop is a red flag: the out-of-sample Sharpe is barely distinguishable from noise (t ≈ 0.57), so most of the in-sample 2.0 was likely overfitting.**

Approximate t-statistic for the out-of-sample mean: $t \approx SR\sqrt{T_{\text{years}}} = 0.4\sqrt{2} \approx 0.57$, corresponding to a two-sided p-value around 0.57 — essentially indistinguishable from a strategy with no edge at all over this window.

In-sample Sharpes are optimistic by construction (the strategy or its parameters were chosen partly because they worked on that data), so *some* fall-off is expected and not itself alarming. A fall this large, to a number this statistically weak, suggests the in-sample edge was mostly an artifact of fitting, not a real, persistent effect — don't deploy on this evidence without a longer or independent out-of-sample track record.

Common mistake: treating "still positive Sharpe out-of-sample" as validation, without checking whether that positive number is even statistically different from zero.

### case_study-055 [hard]

You must sell 1,000,000 shares of a \$50 stock; ADV is 4,000,000 shares. Permanent impact is linear: each 1\% of ADV sold permanently moves the price 0.02\%, and — because it builds up linearly over the execution — its *average* effect on your execution price is half of its final cumulative value. Temporary impact (paid only on the shares traded that instant) follows $1.5\% \times \sqrt{\text{participation rate}}$. Trading at a constant 20% of ADV per day, how many days does it take, and what's the total cost in cents/share?

#### Solution

**1.25 days; total cost is about 46 cents/share (≈ \$460,000), split roughly 12.5 cents of permanent impact and 33.5 cents of temporary impact.**

Days: $1{,}000{,}000 / (0.20 \times 4{,}000{,}000) = 1.25$.

Permanent impact: total shares sold are $1{,}000{,}000/4{,}000{,}000 = 25\%$ of ADV, so the final cumulative permanent move is $0.02\% \times 25 = 0.5\%$; averaged over the execution (half of the final value) that's $0.25\%$ of \$50, or 12.5 cents/share.

Temporary impact at 20% participation: $1.5\% \times \sqrt{0.20} \approx 0.671\%$ of \$50, or about 33.5 cents/share — paid on every share traded, since it doesn't average down the way permanent impact does.

Total: $12.5 + 33.5 = 46.0$ cents/share, or about $0.46 \times 1{,}000{,}000 = 460{,}000$ dollars.

Common mistake: applying the same halving convention to *both* impact terms (or to neither) — permanent impact averages because it's a persistent price level shift building up over the trade; temporary impact doesn't, because it's paid fresh on each incremental slice.

### case_study-056 [medium]

You allocate a \$100,000 (1-day 99% VaR) risk budget equally across 4 uncorrelated strategies. Each has a daily volatility of 1.5% per dollar invested. How much capital can you allocate to each, and in total?

#### Solution

**About \$716,500 per strategy, about \$2.87 million in total.**

Each strategy gets a \$25,000 VaR budget. Solving $2.326 \times 0.015 \times \text{Capital} = 25{,}000$:

$$\text{Capital} = \frac{25{,}000}{2.326 \times 0.015} \approx 716{,}500.$$

Across 4 strategies: $4 \times 716{,}500 \approx 2{,}866{,}000$. This total assumes each strategy's VaR budget is respected independently; because the strategies are uncorrelated, the *firm's* total VaR is actually less than the simple sum of the four \$25,000 budgets, so there's some slack left on the table by allocating this way rather than optimizing jointly.

Common mistake: dividing the \$100,000 budget by the 1.5% volatility directly without the z-score, which overstates allocatable capital by a factor of roughly 2.3.

### case_study-057 [hard]

Your normal-model 1-day 99% VaR is \$500,000. Your book (short options) has return skew $S = -0.5$ and excess kurtosis $K = 3$. The Cornish-Fisher adjustment for a non-normal quantile is:

$$z_{CF} = z + \frac{z^2-1}{6}S + \frac{z^3-3z}{24}K - \frac{2z^3-5z}{36}S^2$$

with $z = 2.326$ for 99%. By what percentage does the normal model understate the true 99% VaR, and what is the adjusted VaR?

#### Solution

**The normal model understates VaR by about 10.3%; the adjusted VaR is about \$551,400.**

With $z = 2.326$, $z^2 = 5.412$, $z^3 = 12.59$:

$$z_{CF} = 2.326 + \frac{4.412}{6}(-0.5) + \frac{5.612}{24}(3) - \frac{13.55}{36}(0.25) \approx 2.565.$$

That's about a 10.3% increase over the plain normal $z$ of 2.326. Since VaR scales linearly with $z$ for a fixed volatility, the adjusted VaR is about $500{,}000 \times (2.565/2.326) \approx 551{,}400$.

Negative skew and excess kurtosis — typical of a short-options or short-volatility book — mean tail losses are both more likely and larger than a normal distribution predicts, so using $z=2.326$ unadjusted systematically understates risk for exactly the books where fat tails matter most.

Common mistake: applying the Cornish-Fisher adjustment to a *long*-volatility book (positive skew) using the same sign convention and concluding risk is also understated, when positive skew actually pushes the adjustment the other way.

### case_study-058 [medium]

A firm has 50 traders, each with a daily P&L standard deviation of \$20,000, roughly uncorrelated across traders, and a mean daily P&L of \$2,000 each. Roughly what's the firm's total daily P&L standard deviation, and what's the approximate chance the whole firm loses money on a given day (assume roughly normal returns)?

#### Solution

**Firm-level daily volatility is about \$141,400; despite a positive expected P&L of \$100,000/day, there's still roughly a 24% chance of a losing day.**

Uncorrelated traders: $\sigma_{\text{firm}} = \sqrt{50} \times 20{,}000 \approx 141{,}400$. Mean: $50 \times 2{,}000 = 100{,}000$.

$$z = \frac{0 - 100{,}000}{141{,}400} \approx -0.707 \implies P(\text{loss}) \approx 24\%.$$

Diversifying across many roughly-uncorrelated traders shrinks *relative* volatility (the mean grows linearly with $N$, volatility only with $\sqrt{N}$), which is why the firm is profitable on average — but it doesn't come close to eliminating day-to-day loss risk, even with 50 traders.

Common mistake: assuming that because the mean is positive and there are "many" traders, daily losses are rare — the risk-reduction from diversification is real but partial, not a guarantee.

### case_study-059 [hard]

A 3-year (756 daily observations) backtest shows an annualized Sharpe of 1.5. Using $SE(SR_{\text{annual}}) \approx \sqrt{\dfrac{1+0.5\,SR_{\text{daily}}^2}{N}} \times \sqrt{252}$ (with $SR_{\text{daily}} = SR_{\text{annual}}/\sqrt{252}$), construct an approximate 95% confidence interval for the true annualized Sharpe.

#### Solution

**Roughly [0.37, 2.63] — a very wide range for a full 3-year backtest.**

$SR_{\text{daily}} = 1.5/\sqrt{252} \approx 0.0945$.

$$SE_{\text{daily}} = \sqrt{\frac{1+0.5(0.0945)^2}{756}} \approx 0.0365, \quad SE_{\text{annual}} = 0.0365\sqrt{252} \approx 0.579.$$

95% CI: $1.5 \pm 1.96(0.579) \approx [0.37, 2.63]$.

A point estimate of 1.5 is statistically consistent with anything from a mediocre strategy (0.37) to an exceptional one (2.63) at 95% confidence, using only daily data over 3 years. This is why a single multi-year backtest, even a long one by industry standards, rarely pins down a Sharpe ratio precisely — longer samples, out-of-sample validation, or independent replication all matter more than squeezing another decimal out of one number.

Common mistake: treating a single point-estimate Sharpe ratio as a precise, fixed property of a strategy rather than a noisy statistic with its own (often very wide) confidence interval.

### case_study-060 [easy]

A volatile stock has a wide 20-cent spread. You place a limit order to buy at the bid, it gets filled, and the stock immediately drops another 15 cents. What does this suggest about your fill, and is getting filled on a passive bid always good news for a buyer?

#### Solution

**No — a passive fill, especially one followed by an adverse move, is a sign you may have been adversely selected, not necessarily a sign of a good price.**

A resting bid gets filled when someone is willing to sell to you *right now*, often because they have a reason to (news, a bigger seller working through the book, information you don't have). The 15-cent drop right after your fill is a classic markout signature of adverse selection: the aggressive seller was informed, and you were the liquidity that absorbed it. Posting passive liquidity means you get filled disproportionately often exactly when the market is about to move against you — that's the structural cost of offering to trade at a fixed price and waiting.

Common mistake: treating "my limit order got filled" as unambiguously good news (you got your price!) without checking what happened to the price immediately afterward.
