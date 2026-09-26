---
title: "MEV and On-Chain Arbitrage: Front-Running, Sandwiches and DEX-CEX Arbitrage"
order: 7
est_minutes: 34
---

## Theory

On a traditional exchange, the matching engine processes orders in the order they arrive, and a broker who trades ahead of a client's order is breaking the law. On a public blockchain, pending transactions are visible to everyone before they execute, and whoever builds the next block chooses their order. The profit available from choosing, inserting or excluding transactions is called **MEV**, for **maximal extractable value**. This lesson explains where MEV comes from, derives the math of the most notorious form (the sandwich attack on an AMM), and then covers the most important and least controversial form: arbitrage between decentralized and centralized exchanges.

### Step 1: The mempool and who orders transactions

When you submit a transaction, it does not execute immediately. It waits in the **mempool**, a public waiting room of pending transactions that network participants share with each other. Every few seconds, a block producer picks transactions from the mempool, puts them in some order, and publishes the block.

Two facts follow:

1. **Your intent is public before it executes.** A pending swap reveals the pool, the direction, the size and your **slippage tolerance** (the worst price you will accept, encoded as a minimum amount out).
2. **Order is for sale.** Transactions include a **priority fee** (a tip to the block producer). Higher tips generally get earlier placement. On Ethereum, specialized **searchers** find profitable orderings and bundle them, **builders** assemble full blocks from bundles, and validators pick the block that pays them the most. MEV is competed for in an auction, and most of it ends up paid to validators as tips.

Compare with Stage 2 Market Microstructure: there, latency (being faster) determined who traded first. Here, bidding determines it, and the order within a block is decided all at once.

![Pipeline from user transaction through the public mempool, searchers, builders and the validator who picks the best block](/diagrams/stage-5/crypto-defi-and-new-market-structures/07-mev-supply-chain.svg)

### Step 2: The three main kinds of MEV

- **Arbitrage.** A large swap moves an AMM pool's price away from other venues (Lesson 4, Step 5). A searcher places a trade right after it to bring the price back, capturing the gap. This is useful to the market: it keeps prices aligned.
- **Liquidations.** When a lending position's HF drops below 1 (Lesson 5), the first liquidator to act earns the bonus. Searchers compete to be first in the block after the price update.
- **Sandwiching.** A searcher sees a victim's pending swap, trades in the same direction just *before* it (front-run), lets the victim trade at a worse price, then trades back just *after* it (back-run). This extracts value directly from the victim.

The first two exist in traditional markets in some form. The third is the MEV that users actually pay for.

### Step 3: Sandwich math, step by step

Take a pool with reserves $x$ of token X (a stablecoin) and $y$ of token Y (ETH), fee $\phi$. A victim will pay $v$ of X to buy ETH. Without interference, they receive

$$\text{out}_0 = \frac{y(1 - \phi)v}{x + (1 - \phi)v}$$

The attacker inserts three transactions in the order: attacker buys, victim buys, attacker sells.

1. **Front-run:** the attacker pays $a$ of X, receives $e_a$ ETH. The pool now has more X and less ETH, so ETH is more expensive.
2. **Victim:** the victim pays $v$ at this worse price and gets $\text{out}_1 < \text{out}_0$. Their purchase pushes ETH's price up further.
3. **Back-run:** the attacker sells $e_a$ ETH back into the pool at the now higher price, receiving more X than the $a$ they paid.

The attacker's profit is the X they get back minus $a$, minus fees paid twice, minus gas and the tip. The victim's loss is the extra price they paid. The key constraint is the victim's slippage tolerance: if $\text{out}_1$ falls below the victim's minimum, the victim's transaction **reverts** (fails) and the attacker is left with two trades that simply cost fees. So the attacker chooses $a$ as large as possible while keeping $\text{out}_1$ just above the victim's minimum. A **wide slippage tolerance is an invitation**: it tells attackers exactly how much they can take.

Intuition first, before the code: the victim's own trade is what moves the price in the attacker's favour. The attacker is effectively buying just before a known buy order and selling just after it, the classic front-running pattern, made possible and risk-free by seeing the order in advance and controlling the ordering.

![Pool price bars: 2,000 at start, raised by the attacker's buy, raised further by the victim, then lowered by the attacker's sell](/diagrams/stage-5/crypto-defi-and-new-market-structures/07-sandwich-prices.svg)

### Step 4: Defenses

- **Tight slippage tolerances** limit how much can be extracted, at the cost of more failed transactions when markets move.
- **Private order flow:** sending transactions directly to builders through private relays instead of the public mempool, so searchers never see them.
- **Batch auctions and intent-based trading:** users sign an *intent* ("I want at least this much ETH for this many dollars") and solvers compete to fill it, with all orders in a batch settled at a uniform price, which removes the ordering advantage.
- **Splitting large orders**, which reduces the price impact any single trade creates.

### Step 5: DEX-CEX arbitrage

Most price discovery for major pairs happens on centralized exchanges, where trading is continuous and fast. AMM pools only update when someone trades against them. So when the CEX price moves, the pool is **stale**, and an arbitrageur trades against it until the pool's price matches the CEX.

How big is the optimal trade? Ignore fees first. The pool has $x$ of stablecoin and $y$ of ETH, $k = xy$, and quotes $x/y$ per ETH. The CEX price is $p$. The arbitrageur buys ETH from the pool until the pool's price equals $p$. From Lesson 4, the reserves at price $p$ are

$$y' = \sqrt{k/p}, \qquad x' = \sqrt{k p}$$

The arbitrageur takes $y - y'$ ETH, pays $x' - x$ stablecoins, and sells the ETH on the CEX at $p$. Profit:

$$\Pi = p(y - y') - (x' - x) = x + p\,y - 2\sqrt{k p}$$

This is always $\ge 0$ (AM-GM again: $x + p y \ge 2\sqrt{x \cdot p y}$), with equality only when the pool already quotes $p$. With a fee $\phi$, the arbitrage is only worth doing once the pool price is more than about $\phi$ away from $p$, so the pool lags the market inside a band of width about the fee.

### Step 6: Who pays for arbitrage? The LPs

Every arbitrage profit comes from the pool. The LPs sold ETH to the arbitrageur at the stale price, below the market. This loss has a name, **loss-versus-rebalancing** (LVR): the gap between what the LPs' pool earned and what they would have earned by making the same trades at market prices. It is the flow version of impermanent loss from Lesson 4 and, like it, it scales with the asset's variance. It is the main reason being an LP in volatile pairs is hard to make profitable, and it is why newer AMM designs try to recapture arbitrage value for LPs (for example by auctioning the right to arbitrage first, or by adjusting fees with volatility).

### Step 7: What this means for a quant

On-chain trading is a transparent but adversarial environment. Your pending transactions are information that others will trade on. Execution quality depends not just on price impact (Lesson 4) but on how your order reaches the block. And the most reliable edge on-chain, DEX-CEX arbitrage, is a low-latency, highly competitive business where most of the profit ends up paid to validators through the tip auction: the arbitrageur keeps only what they don't have to bid away.

## Examples

### Example 1: A sandwich with no slippage limit

Pool: 5,000,000 stablecoins and 2,500 ETH (price 2,000), fee 0.3%. The victim buys ETH with 100,000; the attacker front-runs with 200,000:

```python
import numpy as np

def buy_y(x, y, dx, fee=0.003):
    """Pay dx of X into the pool, receive Y. Returns (dy, new_x, new_y)."""
    dxe = dx * (1 - fee)
    dy = y * dxe / (x + dxe)
    return dy, x + dx, y - dy

x, y = 5_000_000.0, 2_500.0      # USDC and ETH reserves -> 2000 USDC per ETH
victim_in = 100_000.0             # victim pays 100k USDC for ETH

clean_out, _, _ = buy_y(x, y, victim_in)

a = 200_000.0                     # attacker front-runs with 200k USDC
eth_a, x1, y1 = buy_y(x, y, a)
eth_v, x2, y2 = buy_y(x1, y1, victim_in)
usdc_back, x3, y3 = buy_y(y2, x2, eth_a)   # sell ETH back: roles swapped
print(f"victim ETH without attack: {clean_out:.4f}")
print(f"victim ETH with attack:    {eth_v:.4f}  (loss {1 - eth_v/clean_out:.2%})")
print(f"attacker profit: {usdc_back - a:,.2f} USDC before gas")
```

```
victim ETH without attack: 48.8754
victim ETH with attack:    45.2273  (loss 7.46%)
attacker profit: 6,406.12 USDC before gas
```

The victim gets 7.46% less ETH. If they had set no meaningful minimum (a slippage tolerance of 10%, say), the attack goes through and the attacker earns about 6,400 before gas and tips. The same function is reused for the back-run by swapping the roles of the reserves, since selling ETH means paying Y into the pool to receive X.

### Example 2: The slippage tolerance caps the attack

Now the victim sets a 1% tolerance: they accept no less than 99% of the quoted 48.8754 ETH. The attacker searches for the most profitable front-run that doesn't make the victim's trade revert:

```python
import numpy as np

def buy_y(x, y, dx, fee=0.003):
    dxe = dx * (1 - fee)
    dy = y * dxe / (x + dxe)
    return dy, x + dx, y - dy

x, y, v = 5_000_000.0, 2_500.0, 100_000.0
min_out = 0.99 * buy_y(x, y, v)[0]         # victim tolerates 1% slippage

def sandwich(a):
    eth_a, x1, y1 = buy_y(x, y, a)
    eth_v, x2, y2 = buy_y(x1, y1, v)
    if eth_v < min_out:
        return np.nan                       # victim's trade would revert
    usdc_back, _, _ = buy_y(y2, x2, eth_a)
    return usdc_back - a

sizes = np.arange(0, 60_001, 1_000.0)
profits = np.array([sandwich(a) for a in sizes])
best = np.nanargmax(profits)
print(f"best front-run: {sizes[best]:,.0f} USDC, profit {profits[best]:,.2f} USDC")
print(f"largest allowed front-run: {sizes[~np.isnan(profits)].max():,.0f} USDC")
```

```
best front-run: 25,000 USDC, profit 845.85 USDC
largest allowed front-run: 25,000 USDC
```

The optimum sits right at the constraint (to the resolution of the 1,000 grid): the attacker pushes the victim exactly to their limit. Tightening tolerance from "anything goes" to 1% cut the extractable profit from about 6,400 to about 850, and after gas and a competitive tip, possibly to nothing. On a 100,000 trade, 1% is still up to 1,000 of potential loss, which is why large traders avoid the public mempool entirely.

![Attacker profit vs front-run size: rising without limit, but a 1% slippage tolerance caps it at a 25k front-run earning 859](/diagrams/stage-5/crypto-defi-and-new-market-structures/07-front-run-size.svg)

### Example 3: Sizing a DEX-CEX arbitrage

Same pool (price 2,000); the CEX price jumps to 2,100. Ignoring fees:

```python
import numpy as np

x, y = 5_000_000.0, 2_500.0      # pool: USDC, ETH -> pool price 2000
p_cex = 2100.0                   # ETH trades at 2100 on a centralized exchange
k = x * y
y_new = np.sqrt(k / p_cex)        # ETH left in the pool once its price is 2100
x_new = k / y_new
eth_bought = y - y_new
usdc_paid = x_new - x
profit = eth_bought * p_cex - usdc_paid
print(f"buy {eth_bought:.4f} ETH from pool for {usdc_paid:,.2f} USDC")
print(f"sell on CEX for {eth_bought * p_cex:,.2f} USDC; profit {profit:,.2f} USDC")
```

```
buy 60.2498 ETH from pool for 123,475.38 USDC
sell on CEX for 126,524.62 USDC; profit 3,049.23 USDC
```

Check with the closed form: $x + p y - 2\sqrt{kp} = 5000000 + 5250000 - 2\sqrt{1.25 \times 10^{10} \times 2100} \approx 10250000 - 10246950.77 = 3049.23$. The 3,049 is exactly what the pool's LPs lost to the stale price: that is LVR in one trade. In practice, competing arbitrageurs bid much of it away as priority fees.

## Problems

**Problem 1.** Explain why a sandwich attack needs the victim's transaction to be visible *before* execution, and why the attacker's front-run and back-run must be in the same block as the victim's trade.

**Problem 2.** A pool has 1,000,000 stablecoins and 500 ETH, no fee. The CEX price is 1,800. Which way does the arbitrageur trade? Compute the arbitrage profit with the formula $\Pi = x + p y - 2\sqrt{k p}$.

**Problem 3.** For the same pool, show that the post-arbitrage reserves satisfy $x'/y' = p$ and $x' y' = k$.

**Problem 4.** A trader buying with 50,000 stablecoins in a pool must choose a slippage tolerance. Give one argument for a tight tolerance (0.1%) and one for a loose one (3%). What can they do to avoid the trade-off altogether?

**Problem 5.** Show that the no-fee arbitrage profit $\Pi(p) = x + p y - 2\sqrt{k p}$ is approximately $\frac{y}{4 p_0}(p - p_0)^2$ for $p$ near the pool price $p_0 = x/y$. What does the quadratic dependence tell you about how LP losses to arbitrage scale with volatility?

## Solutions

**Solution 1.** The attacker must know the victim's direction, size and slippage limit to design a profitable front-run; that information exists only in the pending transaction in the mempool. The three trades must be in the same block, in the order front-run, victim, back-run, because otherwise other traders could act in between: the attacker's price advantage from the front-run would be arbitraged away, or the victim's trade would already have executed. Controlling the ordering within one block (by paying the builder) makes the whole sequence risk-free apart from the chance the bundle is not included.

**Solution 2.** The pool price is $1000000/500 = 2000$, above the CEX price, so ETH is expensive in the pool: the arbitrageur buys ETH on the CEX and sells it into the pool. $k = 5 \times 10^{8}$, $kp = 9 \times 10^{11}$, $\sqrt{kp} \approx 948683.30$. $\Pi = 1000000 + 1800 \times 500 - 2 \times 948683.30 = 1900000 - 1897366.60 \approx 2633.40$. The formula works in either direction: the arbitrageur sells about $\sqrt{k/p} - 500 \approx 527.046 - 500 = 27.046$ ETH into the pool.

**Solution 3.** $x' = \sqrt{kp}$ and $y' = \sqrt{k/p}$. Then $x'/y' = \sqrt{kp}/\sqrt{k/p} = \sqrt{p^2} = p$ and $x'y' = \sqrt{kp \cdot k/p} = \sqrt{k^2} = k$. Numerically: $x' \approx 948683.30$, $y' \approx 527.046$, ratio 1,800, product $5 \times 10^{8}$.

**Solution 4.** Tight: it caps the value a sandwich can extract at about 0.1% of the trade (about 50 here). Loose: in a fast-moving market, a tight limit may cause the transaction to revert, wasting gas and missing the trade; a loose one almost always executes. To avoid the trade-off, submit through a private relay so searchers never see the pending transaction, or use an intent-based or batch-auction venue where solvers compete to fill the order and ordering cannot be exploited.

**Solution 5.** Write $\Pi(p) = x + p y - 2\sqrt{k}\sqrt{p}$. At $p_0 = x/y$: $\Pi(p_0) = x + x - 2\sqrt{xy \cdot x/y} = 2x - 2x = 0$. First derivative: $\Pi'(p) = y - \sqrt{k}/\sqrt{p}$, which at $p_0$ is $y - \sqrt{xy}\sqrt{y/x} = y - y = 0$. Second derivative: $\Pi''(p) = \frac{1}{2}\sqrt{k}\,p^{-3/2}$, which at $p_0$ equals $\frac{1}{2}\sqrt{xy}\,(y/x)^{3/2} = \frac{y^2}{2x} = \frac{y}{2p_0}$. Taylor: $\Pi \approx \frac{1}{2}\cdot\frac{y}{2p_0}(p - p_0)^2 = \frac{y}{4p_0}(p - p_0)^2$. Check against Example 3: $\frac{2500}{4 \times 2000} \times 100^2 = 3125$, close to the exact 3,049. Because the loss is quadratic in the price move, its expected value over many moves scales with the variance of price changes: double the volatility and LPs lose about four times as much to arbitrage, which fees must compensate.
