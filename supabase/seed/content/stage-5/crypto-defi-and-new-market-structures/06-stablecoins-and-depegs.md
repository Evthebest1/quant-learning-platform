---
title: "Stablecoins: Peg Mechanisms, Arbitrage and Depegs"
order: 6
est_minutes: 30
---

## Theory

Stablecoins are the cash of crypto markets: the quote currency on exchanges, the collateral in perps, the asset borrowed in DeFi lending. A quant's working assumption is usually "1 stablecoin = 1 dollar". This lesson is about when that assumption is justified, what mechanism enforces it, and how to think about the price when it fails.

### Step 1: A peg is a promise plus an arbitrage

A **peg** is a target price, here 1 dollar. Nothing in a token's code can force its market price to 1. What *can* hold the price near 1 is an arbitrage that becomes profitable whenever it drifts away. So the right question for any stablecoin is: *who can create or destroy tokens at 1 dollar, and what backs that?* Every design answers it differently, and the answer determines how the coin behaves under stress.

![No-arbitrage band around 1 dollar: above it mint and sell, below it buy and redeem, pulling the price back](/diagrams/stage-5/crypto-defi-and-new-market-structures/06-peg-band.svg)

### Step 2: Fiat-backed stablecoins

The simplest design: a company holds reserves (bank deposits, short-term government bills, similar instruments) and issues one token per dollar held. Approved participants can **mint** (send 1 dollar, receive 1 token) and **redeem** (send 1 token, receive 1 dollar) directly with the issuer, usually for a small fee.

The peg arbitrage, with a fee $f$ on minting and redeeming:

- If the market price $P > 1 + f$: mint at $1 + f$, sell on the market at $P$. Selling pushes $P$ down.
- If $P < 1 - f$: buy on the market at $P$, redeem for $1 - f$. Buying pushes $P$ up.

So the price is held inside a **no-arbitrage band** $[1 - f, 1 + f]$, the same law-of-one-price argument as in Stage 2, with minting and redemption as the "conversion" between the two assets. The band can be wider in practice because redemption may be limited to large, verified clients, take a day or more (it goes through the banking system), and be unavailable on weekends.

The risks are about the reserves: are they really there, are they safe and liquid, and can the issuer be stopped from paying (a bank failure holding part of the reserves, a legal freeze)? A fiat-backed coin is economically a claim on a money-market-like portfolio run by one company.

### Step 3: Crypto-collateralized stablecoins

A second design avoids banks entirely. Users lock crypto collateral (e.g. ETH) in a smart contract and mint stablecoins against it, like the DeFi loans of Lesson 5 but where the "loan" is freshly created stablecoin. Because the collateral is volatile, the system requires **over-collateralization**: a minimum **collateral ratio** such as 150%, meaning at least 1.50 dollars of ETH locked per stablecoin minted. If the ratio falls below the minimum, the position is liquidated and the collateral auctioned to buy back and destroy the stablecoins.

The peg arbitrage here is indirect. When the coin trades below 1, borrowers can buy it cheaply to repay their debt (which is fixed at face value 1), which creates demand. When it trades above 1, anyone can lock collateral and mint new coins to sell. The system also adjusts a **stability fee** (the borrowing rate on minted coins) to push supply up or down. Holders are protected as long as liquidations keep every position overcollateralized; the danger is a crash so fast that collateral is worth less than the debt before it can be sold (the bad-debt scenario from Lesson 5). Many such systems also hold other stablecoins as reserves, which reintroduces dependence on the fiat-backed coins.

### Step 4: Algorithmic stablecoins

The third design tries to hold the peg with no hard reserves. A common version pairs the stablecoin with a second, volatile **governance token**. The protocol always lets you:

- Burn 1 stablecoin to receive 1 dollar's *worth* of newly minted governance token.
- Burn 1 dollar's worth of governance token to receive 1 stablecoin.

If the stablecoin trades at 0.97, you buy it, burn it, receive 1.00 of governance token and sell it: arbitrage profit, which lifts the stablecoin price. The mechanism works as long as the governance token can absorb the selling. The weakness is **reflexivity**: the governance token's value depends on confidence in the stablecoin. In a large redemption wave, each redemption mints new governance tokens that are immediately sold, the price falls, so each redemption mints *more* tokens, which falls further. If the stablecoin supply is large relative to the governance token's market value, this loop has no floor: a **death spiral**. The general lesson: a peg backed only by the value of a token whose value depends on the peg can hold in calm conditions and fail completely under stress.

![Death-spiral loop: redemptions mint governance tokens, selling them crushes their price, so the next redemption mints even more](/diagrams/stage-5/crypto-defi-and-new-market-structures/06-death-spiral.svg)

### Step 5: Pricing a stablecoin under doubt

When confidence wavers, a stablecoin trades like a short-term credit instrument, and the tools from Credit Risk, Default and Spreads in Stage 3 apply. Ignoring time value, the market price should be close to the expected redemption value:

$$P \approx E[\text{recovery per token}] = \sum_s \pi_s \, R_s$$

where the sum runs over scenarios $s$ with probabilities $\pi_s$ and recoveries $R_s$. A number: if the market believes there is a 90% chance the reserves are intact (recovery 1.00) and a 10% chance a part of them is lost, leaving 0.80 per token, then $P \approx 0.9 \times 1 + 0.1 \times 0.8 = 0.98$. If redemption will take a while (a frozen bank account, a bankruptcy process), discount it too: $P \approx E[R]\,e^{-yT}$ for a required yield $y$ over waiting time $T$. Distressed buyers demand a high $y$.

### Step 6: Why depegs are runs

Redemption is usually **first come, first served**: early redeemers are paid 1 in full, and any shortfall falls on those who wait. This is the structure of a bank run. Even holders who believe the reserves are *probably* fine have an incentive to exit early if they think others will. Typical depeg dynamics, stated generically:

1. A trigger: news about reserves, a large holder exiting, a sharp fall in collateral prices, or a failure at a partner institution.
2. Secondary market price drops below the redemption band as sellers outnumber arbitrageurs, especially if redemption is slow or restricted.
3. DeFi amplifies it: pools holding the coin are drained (stablecoin-to-stablecoin AMM pools end up full of the weak coin, Lesson 4), lending markets see borrowers race to borrow the healthy coin, and liquidations hit positions using the weak coin as collateral.
4. Resolution: either redemptions are honored and the price snaps back (arbitrageurs who bought at a discount earn the gap), or the shortfall is confirmed and the price settles near the recovery value.

For a desk, the key practical moves are: treat each stablecoin as a separate credit exposure, not as "dollars"; monitor secondary prices, pool balances and redemption flows; and know in advance which of your positions (collateral, perp margin, quote currency) are denominated in which coin.

## Examples

### Example 1: The arbitrage band in action

A fiat-backed coin charges 0.1% to mint or redeem. Band: $[0.999, 1.001]$. The market price falls to 0.995. An arbitrageur with redemption access buys 1,000,000 tokens for 995,000 dollars and redeems for $1000000 \times 0.999 = 999000$. Profit: 4,000 dollars, about 0.40%, as long as redemption is honored. The trade is only riskless if the issuer is solvent, which is why arbitrageurs step back exactly when doubts about solvency appear, letting the price fall further.

### Example 2: Implied probability of loss

A stablecoin trades at 0.94 after news that part of its reserves may be frozen. Analysts estimate that if the frozen part is lost, recovery is 0.85 per token; otherwise it is 1.00. Ignoring time value, $0.94 = (1 - \pi) \times 1 + \pi \times 0.85$, so $0.15\pi = 0.06$ and $\pi = 0.4$. The market is pricing a 40% chance of the bad scenario. A trader who believes the true probability is 10% expects $0.9 + 0.085 = 0.985$ and sees about 4.8% of expected upside ($0.985/0.94 - 1$). That view is a bet on the reserves, not an arbitrage.

### Example 3: A crypto-collateralized position under stress

A user locks 15 ETH at 2,000 (30,000 of collateral) and mints 18,000 stablecoins. Collateral ratio: $30000/18000 \approx 166.7\%$, above a 150% minimum. The ratio hits 150% when $15P = 1.5 \times 18000 = 27000$, i.e. at $P = 1800$, a 10% fall. Below that, the system auctions the ETH. If ETH gaps to 1,100, the collateral is worth 16,500, less than the 18,000 debt: the system has 1,500 of bad debt that must be covered by reserves or by diluting governance holders. If such losses are large system-wide, the stablecoin itself loses its backing and can depeg.

## Problems

**Problem 1.** A fiat-backed stablecoin charges 0.25% to mint and 0.25% to redeem. What is the no-arbitrage band? If the coin trades at 1.004, describe the arbitrage and its profit per million tokens.

**Problem 2.** A stablecoin trades at 0.97. Market participants see two scenarios: reserves intact (recovery 1.00) or a partial loss with recovery 0.70. What loss probability is implied? Ignore time value.

**Problem 3.** Holders expect to receive 0.95 per token but only after 6 months, and distressed buyers demand a 20% annual yield (continuous compounding). What price should the token trade at?

**Problem 4.** Explain in your own words why an algorithmic stablecoin backed by its own governance token is more fragile than a crypto-collateralized one backed by ETH at a 150% ratio, even though both are "backed by crypto".

**Problem 5.** A crypto-collateralized system requires a 150% collateral ratio. A position locks 8 ETH at 2,500 and mints 10,000 stablecoins. At what ETH price does it hit the minimum ratio? Below what price does it become bad debt?

## Solutions

**Solution 1.** Band: $[0.9975, 1.0025]$. At 1.004, the coin is above the band: mint 1,000,000 tokens by paying $1000000 \times 1.0025 = 1002500$ dollars, sell them at 1.004 for 1,004,000 dollars. Profit: 1,500 dollars per million tokens (0.15%), before market impact. Selling pushes the price back toward the top of the band.

**Solution 2.** $0.97 = (1 - \pi) + 0.7\pi = 1 - 0.3\pi$, so $\pi = 0.03/0.3 = 0.1$. The market implies a 10% probability of the loss scenario.

**Solution 3.** $P = 0.95\,e^{-0.2 \times 0.5} = 0.95\,e^{-0.1} \approx 0.95 \times 0.904837 \approx 0.8596$. Waiting six months at a distressed yield costs about 9 cents on top of the 5-cent expected loss.

**Solution 4.** In the ETH-backed design, the collateral's value comes from demand for ETH, which is largely independent of whether this particular stablecoin succeeds; over-collateralization means ETH can fall a third before backing is impaired, and liquidations sell ETH into a deep external market. In the algorithmic design, the "collateral" is the governance token, whose value exists mainly because people believe in the stablecoin. Redemptions pay out in newly minted governance tokens, which increases supply exactly when demand is collapsing. The backing shrinks as the need for it grows, so there is no stable floor, whereas the ETH-backed coin fails only if ETH itself crashes faster than liquidations can run.

**Solution 5.** Collateral value $8P$ must be at least $1.5 \times 10000 = 15000$, so the minimum ratio is hit at $P = 15000/8 = 1875$ (a 25% fall from 2,500). It becomes bad debt when collateral is worth less than debt: $8P < 10000$, i.e. $P < 1250$.
