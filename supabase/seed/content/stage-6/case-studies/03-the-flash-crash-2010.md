---
title: "The Flash Crash (May 6, 2010): Liquidity Evaporation"
order: 3
est_minutes: 35
---

## Theory

On the afternoon of May 6, 2010, US stock prices fell roughly 5–6% in a few minutes, and the Dow Jones Industrial Average dropped nearly 1,000 points at its low — then most of the drop reversed within about 20 minutes. Some individual stocks traded for a penny; others printed at \$100,000 a share. No company's value changed in those minutes. What changed was **liquidity**: the willingness of anyone to stand on the other side of a trade. This lesson follows the official account in the joint report by the SEC and CFTC (the US securities and futures regulators), published later that year.

### Step 1: Liquidity is a choice, not a constant

Recall from Market Makers and Liquidity Provision that the bids and offers in the order book are mostly posted by intermediaries — market makers and high-frequency traders (HFTs) — who earn the spread in exchange for holding inventory for a short time. Nobody is obliged to keep posting those quotes (apart from minimal quoting obligations for designated market makers, which in 2010 could be met with absurd prices, as we'll see).

Intermediaries post quotes when they expect the spread to pay for their risks: **inventory risk** (the price moves while they hold a position) and **adverse selection** (the person trading with them knows something). When prices move violently and data looks unreliable, both risks explode, and the rational response is to widen quotes or step away entirely. The order book you see in calm times is therefore a *conditional* promise: it holds only as long as conditions stay calm.

### Step 2: The setup on May 6

The market was already nervous. The European sovereign debt crisis, centred on Greece, dominated the news, and US stocks were down a few percent by early afternoon, with volatility rising. Order books were thinner than usual.

At 2:32 pm Eastern time, a large mutual fund complex (the official report did not name it) started selling 75,000 **E-mini S&P 500 futures** contracts, worth roughly \$4.1 billion, to hedge an existing equity position. The E-mini (see Forwards and Futures: Locking In a Price) is the most liquid instrument tracking the S&P 500 index.

### Step 3: The execution algorithm

The seller used an automated **participation** algorithm (see Participation and POV: Trading With the Market's Rhythm) set to sell at a rate of 9% of the previous minute's trading volume, **with no limit on price and no limit on time**.

That sounds prudent: "never be more than 9% of the market." But the rule ties the selling speed to volume, not to price. If volume doubles, the algorithm sells twice as fast — whatever is causing the volume. According to the report, earlier sales of similar size by the same seller had taken hours; this one executed in about 20 minutes.

### Step 4: The "hot potato"

At first, HFTs and other intermediaries bought the contracts the seller offered. But they don't want to hold inventory for long (Inventory Risk), so within moments they began selling to each other and to anyone else — passing the same contracts back and forth. The report describes this as **"hot potato" trading**: in one 14-second window HFTs traded over 27,000 contracts among themselves and others while their net position grew by only about 200 contracts.

This created a vicious loop:

1. The seller's algorithm sells.
2. Intermediaries buy, then quickly resell, generating a burst of volume.
3. The algorithm sees high volume and sells faster.
4. Buyers willing to hold risk overnight (fundamental buyers) are scarce, so the price falls to find them.

Volume looked high, so liquidity looked plentiful. It wasn't. The **depth** available to absorb selling — the quantity resting on the bid — collapsed to a small fraction of its morning level.

![Hot-potato loop: the algorithm sells a share of volume, HFTs pass shares among themselves, volume bursts, the algorithm sells faster](/diagrams/stage-6/case-studies/03-flash-hot-potato-loop.svg)

### Step 5: The pause and the spread to individual stocks

At 2:45:28 pm, after the E-mini had fallen roughly 5% in a few minutes, the futures exchange's automatic safeguard paused E-mini trading for five seconds. That short pause let new buyers arrive and quotes rebuild, and futures prices began to recover.

Meanwhile the stress had spilled into individual stocks and exchange-traded funds (ETFs). Arbitrageurs linking futures, ETFs and stocks (see The Law of One Price) were suddenly facing wild price moves, delayed and inconsistent data feeds, and huge inventory risk. Many withdrew. For some stocks, the only bids left in the book were **stub quotes**: placeholder orders at absurd prices such as \$0.01, posted by market makers who had a technical obligation to quote but no intention of trading there. When market orders and triggered stop-loss orders (see Order Types: Market, Limit, Stop, and Beyond) arrived into those empty books, they filled at whatever was left. Shares of Accenture, a large consulting firm, traded at one cent; some other trades executed at \$100,000 per share on the offer side.

The Dow fell nearly 1,000 points (roughly 9%) at its low and recovered much of the drop within about 20 minutes; it closed the day down about 3%.

### Step 6: The aftermath

After the event, exchanges cancelled ("broke") trades executed more than 60% away from their prices just before the crash — over 20,000 trades in more than 300 securities, many of them ETFs. Trades that were merely 40% or 50% off stood, which illustrates how arbitrary such cutoffs are (Example 3).

Regulators then changed the rules:

- **Single-stock circuit breakers** were introduced within weeks, and later replaced by **Limit Up–Limit Down (LULD)**: each stock gets a price band around a recent reference price, and trading pauses briefly if the price tries to go outside it.
- **Stub quotes were effectively banned**: market makers must quote within a band around the current price.
- Rules for cancelling clearly erroneous trades were made more consistent, and the market-wide circuit breakers were revised.

In 2015, US authorities charged a UK-based trader, Navinder Sarao, with spoofing (placing large orders he intended to cancel) in the E-mini on that day and others; he later pleaded guilty. How much his activity contributed to the crash is still debated; the joint report's account centres on the large sell algorithm meeting a fragile, thin market.

### Step 7: The quant lessons

- **Volume is not liquidity.** Liquidity is depth at stable prices. Hot-potato volume is intermediaries passing risk around, not absorbing it.
- **Execution algorithms need price limits.** A participation rule with no price or time limit is a feedback loop waiting to happen (see Execution Algorithms). Every serious execution desk now sets limit prices, maximum speed, and pause conditions.
- **Market and stop orders are dangerous in thin markets.** A stop-loss becomes a market order, and a market order in an empty book fills at the stub (see Drawdowns and Stop-Losses on gap risk).
- **Liquidity withdrawal is rational and correlated.** Every market maker faces the same signals and steps back at the same time, which is why Liquidity Risk treats liquidity as something that vanishes in exactly the states where you need it.
- **Markets are linked.** Stress in index futures travelled to ETFs and single stocks within minutes through arbitrage relationships.

## Examples

Numbers in Examples 2 and 3 are **stylized and illustrative**.

### Example 1: The size and speed of the sell order

The E-mini contract is worth 50 times the S&P 500 index. With the index near 1,100:

$$75{,}000 \times 50 \times 1{,}100 = 4{,}125{,}000{,}000$$

about \$4.1 billion, consistent with the report. Each 1\% move in the index changes the value of this position by about $0.01 \times 4{,}125{,}000{,}000 \approx 41$ million dollars.

At a 9% participation rate, the time to finish depends only on market volume $V$ (contracts per minute): $T = 75{,}000/(0.09\,V)$.

- If $V = 20{,}000$: $T \approx 41.7$ minutes.
- If hot-potato trading doubles volume to $V = 40{,}000$: $T \approx 20.8$ minutes.

Doubling the churn among intermediaries halves the time the seller takes, even though no extra genuine buyers have arrived.

### Example 2: A normal book versus an evaporated book

A stock trades at \$40.00. Someone submits a **market sell order** for 20,000 shares.

**Normal book:** 5,000 shares bid at each cent: \$40.00, \$39.99, \$39.98, \$39.97. The order fills 5,000 at each level. Average price $= (40.00 + 39.99 + 39.98 + 39.97)/4 = 39.985$. Cost versus \$40.00: $20{,}000 \times 0.015 = 300$ dollars.

**Evaporated book:** market makers have pulled back. Only 200 shares are bid at each cent from \$40.00 down to \$39.81 (20 levels, 4,000 shares), and below that the only bid is a stub quote at \$0.01. The order fills:

- 4,000 shares at an average of \$39.905, worth $4{,}000 \times 39.905 = 159{,}620$ dollars;
- 16,000 shares at \$0.01, worth $160$ dollars.

Total proceeds \$159,780, an average of $159{,}780/20{,}000 \approx 7.99$ dollars per share. Versus the \$40.00 "price", the seller lost about $800{,}000 - 159{,}780 = 640{,}220$ dollars — over 2,000 times the cost in the normal book. The quoted price hadn't changed until the order hit; the depth behind it had.

![Fill price vs shares filled: a normal book fills near 40 dollars throughout, an evaporated book runs out after 4,000 shares and fills at a penny](/diagrams/stage-6/case-studies/03-flash-evaporated-book.svg)

### Example 3: The arbitrary line of a broken-trade rule

Suppose trades more than 60% away from the pre-crash reference price of \$40 are cancelled. The cutoff is $40 \times (1 - 0.60) = 16$ dollars.

- A sale at \$0.01 is $99.98\%$ below: **cancelled**; the seller gets the shares back.
- A sale at \$20 is $50\%$ below: **stands**; the seller has permanently lost \$20 a share.

The seller at \$20 was, in a sense, *less* unlucky in execution but ends up *worse* off than the seller at a penny. After 2010, regulators shifted from after-the-fact cancellation toward preventing such prints in the first place (price bands).

## Problems

**Problem 1.** A fund wants to hedge by selling 40,000 E-mini contracts with the S&P 500 at 1,200 (multiplier 50). (a) What is the notional value? (b) How much does the hedge gain if the index falls 2%?

**Problem 2.** An algorithm must sell 30,000 contracts at 9% of the previous minute's volume. (a) How long does it take if volume is 15,000 contracts per minute? (b) If volume doubles because intermediaries are passing contracts back and forth? (c) What single parameter would have stopped the algorithm from selling into a collapsing market?

**Problem 3.** The bid side of a book is: 300 shares at \$50.00, 200 at \$49.95, 200 at \$49.80, 100 at \$49.00, then a stub bid at \$0.05 for 10,000 shares. A stop-loss triggers a market sell of 1,000 shares. Compute the average fill price.

**Problem 4.** During the crash, one group of traders turned over about 27,000 contracts in 14 seconds while their net position changed by only about 200 contracts. Explain why an algorithm or risk model that measures liquidity by trading volume would have been misled.

**Problem 5.** Under a Limit Up–Limit Down style rule, a stock with a reference price of \$50 has a 5% price band. (a) What are the band limits? (b) What would happen to the market sell order in Problem 3's situation under this rule (qualitatively)? (c) What is the cost of such a rule to traders?

**Problem 6.** You run a market-making desk. Prices are falling 1% a minute and your market data feed from one venue is running several seconds behind the others. Explain, using inventory risk and adverse selection, why widening your quotes or withdrawing is rational — and why it makes the market worse.

## Solutions

**Solution 1.** (a) $40{,}000 \times 50 \times 1{,}200 = 2{,}400{,}000{,}000$, i.e. \$2.4 billion. (b) A short futures position gains when the index falls: $0.02 \times 2{,}400{,}000{,}000 = 48{,}000{,}000$, i.e. \$48 million.

**Solution 2.** (a) $30{,}000/(0.09 \times 15{,}000) \approx 22.2$ minutes. (b) $30{,}000/(0.09 \times 30{,}000) \approx 11.1$ minutes. (c) A **limit price** (never sell below a given level) — or, similarly, a maximum allowed price move before the algorithm pauses. A time floor (take at least an hour) would also have helped. Participation rate alone controls speed relative to volume, not the price you accept.

**Solution 3.** Fills: $300 \times 50.00 = 15{,}000$; $200 \times 49.95 = 9{,}990$; $200 \times 49.80 = 9{,}960$; $100 \times 49.00 = 4{,}900$; the remaining 200 shares hit the stub: $200 \times 0.05 = 10$. Total $= 39{,}860$ dollars for 1,000 shares, an average of \$39.86 — about 20\% below \$50, from just 200 shares falling through to the stub.

**Solution 4.** Volume counts every trade, including the same contracts changing hands repeatedly among intermediaries who don't want to hold them. Liquidity for a seller means someone willing to *absorb* the risk — a net buyer. 27,000 contracts of volume with only 200 of net absorption means almost none of that volume added capacity to take the seller's contracts. A volume-based measure (or a participation algorithm) reads that burst as "deep market" and speeds up, exactly when real depth is disappearing.

**Solution 5.** (a) $50 \times 0.95 = 47.50$ and $50 \times 1.05 = 52.50$ dollars. (b) The order could not execute below \$47.50. Instead of 200 shares printing at \$0.05, the stock would hit the lower band, and trading would pause briefly, giving liquidity providers time to return and reprice. (c) Costs: during the pause you cannot trade, even if you urgently need to (for example, to hedge); prices may gap at the reopen; and legitimate fast moves on real news are slowed down.

**Solution 6.** **Inventory risk:** every share you buy on a falling market is likely to be worth less a minute later; at 1% per minute, holding inventory is very costly, so you need a much wider spread to compensate. **Adverse selection:** with stale data, the traders hitting your quotes may be seeing the true, lower price on another venue; you are being picked off. Your stale quote is a free option for them (see The Spread and Adverse Selection). So widening or stepping back is individually rational. But every market maker sees the same signals and does the same thing simultaneously, so depth vanishes market-wide, and the remaining market orders fall through to much worse prices — liquidity withdrawal is correlated, which is exactly what turned a large sell order into a crash.
