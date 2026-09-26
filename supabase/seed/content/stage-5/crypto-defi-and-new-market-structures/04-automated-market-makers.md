---
title: "Automated Market Makers: Constant Product Pricing and Impermanent Loss"
order: 4
est_minutes: 34
---

## Theory

In Market Makers and Liquidity (Stage 2), a market maker was a firm that posts bids and asks, manages inventory, and adjusts quotes as the market moves. Decentralized finance (**DeFi**) replaced that firm, for many trading pairs, with a formula running in a smart contract. This lesson derives the most common formula, what it implies for the price a trader gets, and what it costs the people who supply the liquidity.

### Step 1: A pool instead of an order book

An **automated market maker** (AMM) is a smart contract holding reserves of two tokens, say $x$ units of token X (ETH) and $y$ units of token Y (a dollar stablecoin). Anyone can trade against the pool: put some X in, take some Y out, or the reverse. Nobody posts quotes. The contract computes the price from its reserves with a fixed rule.

The reserves come from **liquidity providers** (LPs), who deposit both tokens and receive a share of the pool, plus a share of the trading fees. So an LP is doing the job of a market maker, but passively: they never choose a quote.

### Step 2: The constant product rule

The most common rule says a trade must keep the product of the reserves unchanged (ignoring fees):

$$x \cdot y = k$$

Start with numbers. A pool holds $x = 1000$ ETH and $y = 2000000$ stablecoins, so $k = 2 \times 10^{9}$. A trader sells 10 ETH into the pool. After the trade, the pool must hold $x' = 1010$ ETH and $y'$ stablecoins with $1010 \cdot y' = 2 \times 10^{9}$, so $y' \approx 1980198.02$. The trader receives the difference, $2000000 - 1980198.02 = 19801.98$, an average price of about 1980.20 per ETH.

In general, putting $\Delta x$ into the pool pays out

$$\Delta y = y - \frac{k}{x + \Delta x} = \frac{y\,\Delta x}{x + \Delta x}$$

### Step 3: The pool's price and price impact

The **spot price** of X in terms of Y is the rate for an infinitesimally small trade. Differentiating $\Delta y$ at $\Delta x = 0$:

$$p = \frac{dy}{dx}\bigg|_{\Delta x = 0} = \frac{y}{x}$$

Our pool quotes $2000000/1000 = 2000$. The **average execution price** of a trade of size $\Delta x$ is

$$\frac{\Delta y}{\Delta x} = \frac{y}{x + \Delta x} = p \cdot \frac{1}{1 + \Delta x / x}$$

So the relative shortfall versus spot, the **slippage**, is about $\Delta x / x$ for small trades: selling 1% of the pool's ETH costs about 1%. After the trade, the new spot price is

$$p' = \frac{y'}{x'} = \frac{k}{(x + \Delta x)^2} = p\left(\frac{x}{x + \Delta x}\right)^{2}$$

so the pool's quoted price moves by about $2\Delta x/x$, twice the slippage the trader paid on average. This is **price impact** from the Slippage and Market Impact lesson, except here it is an exact, public formula rather than something estimated from data. The only way to reduce it is a deeper pool (larger $x$ and $y$).

![Constant-product curve: spot price is the tangent slope, and selling 100 ETH slides along the curve from 2,000 to 1,653](/diagrams/stage-5/crypto-defi-and-new-market-structures/04-constant-product-curve.svg)

### Step 4: Fees

Pools charge a fee, commonly between 0.05% and 1% of the input, which stays in the pool and belongs to the LPs. With fee rate $\phi$, only $(1 - \phi)\Delta x$ counts in the pricing formula:

$$\Delta y = \frac{y\,(1 - \phi)\Delta x}{x + (1 - \phi)\Delta x}$$

while the pool keeps the whole $\Delta x$. So $k$ grows slightly with every trade, and that growth is the LPs' fee income.

### Step 5: How arbitrage keeps the pool honest

The pool does not know the "true" price. If ETH trades at 2,100 on centralized exchanges while the pool quotes 2,000, arbitrageurs buy ETH from the pool (pushing $y/x$ up) until the pool price matches the outside market, up to the fee. So the pool's price follows the market *because* arbitrageurs trade against it. Keep this in mind for Step 7: every arbitrage trade is profitable for the arbitrageur, which means it is costly for someone. That someone is the LP.

### Step 6: What the LP holds as the price moves

Suppose the outside price moves and arbitrage brings the pool's price to $p$. The pool still satisfies $xy = k$ and $y/x = p$. Solving those two equations:

$$x = \sqrt{k/p}, \qquad y = \sqrt{k p}$$

The pool's value in units of Y is $V_{\text{pool}} = p\,x + y = 2\sqrt{k p}$.

Notice what happened: as ETH's price rises, the pool holds *less* ETH ($x$ falls like $1/\sqrt{p}$). The pool automatically sells ETH as it goes up and buys ETH as it goes down. It is a contrarian rebalancer that always trades against the move.

### Step 7: Impermanent loss, derived

Compare the LP with someone who simply held the initial tokens. Start at price $p_0$ with reserves $x_0$, $y_0 = p_0 x_0$, so $k = x_0 y_0$. Let the price move to $p = r\,p_0$, where $r$ is the **price ratio**.

- **Hold value:** $V_{\text{hold}} = p\,x_0 + y_0 = r p_0 x_0 + p_0 x_0 = y_0(1 + r)$.
- **Pool value:** $V_{\text{pool}} = 2\sqrt{k p} = 2\sqrt{x_0 y_0 \cdot r p_0} = 2\sqrt{r}\,\sqrt{x_0 p_0 \cdot y_0} = 2\sqrt{r}\,y_0$.

The ratio minus one is the **impermanent loss** (IL):

$$\text{IL}(r) = \frac{V_{\text{pool}}}{V_{\text{hold}}} - 1 = \frac{2\sqrt{r}}{1 + r} - 1$$

Check a number: if ETH quadruples ($r = 4$), $\text{IL} = 2 \cdot 2 / 5 - 1 = -0.2$, so the LP has 20% less than a holder. Properties worth memorizing:

- $\text{IL}(r) \le 0$ always, with equality only at $r = 1$ (by the AM-GM inequality, $2\sqrt{r} \le 1 + r$).
- It is symmetric in log-price: $\text{IL}(r) = \text{IL}(1/r)$.
- Near $r = 1$, a Taylor expansion in $u = \ln r$ gives $\text{IL} \approx -u^2/8$, so the loss is *quadratic* in the price move.

"Impermanent" means the loss disappears if the price returns to $p_0$. It becomes permanent when the LP withdraws at a different price.

![LP value 2âˆšr vs holding 1+r: equal only at r = 1 and lagging in both directions](/diagrams/stage-5/crypto-defi-and-new-market-structures/04-lp-vs-hold.svg)

### Step 8: The LP as a short-volatility position

A loss that is quadratic in the move is the payoff profile of a **short option position**. Being an LP is economically like selling volatility (Options, Greeks and Volatility, Stage 2): you are short gamma, since the pool keeps buying as the price falls and selling as it rises, and you are paid a stream of fees in exchange, which plays the role of theta. The LP makes money when fees exceed the losses from price movement, which happens in pairs with high trading volume relative to their volatility. A stablecoin-to-stablecoin pool, with $r$ always near 1, is almost pure fee income; a pool of a volatile token against a stablecoin is a genuine volatility bet.

## Examples

### Example 1: Swaps of increasing size

Pool of 1,000 ETH and 2,000,000 stablecoins (spot 2,000), fee 0.3%:

```python
import numpy as np

def swap_x_for_y(x, y, dx, fee=0.003):
    """Sell dx of X into an x*y=k pool; return dy received and new reserves."""
    dx_eff = dx * (1 - fee)
    dy = y * dx_eff / (x + dx_eff)
    return dy, x + dx, y - dy

x, y = 1_000.0, 2_000_000.0              # 1,000 ETH and 2,000,000 USDC -> spot 2000
for dx in [1, 10, 50, 100]:
    dy, x1, y1 = swap_x_for_y(x, y, dx)
    avg = dy / dx
    print(f"sell {dx:>3} ETH: get {dy:12,.2f} USDC  avg price {avg:8.2f}  "
          f"new spot {y1/x1:8.2f}")
```

```
sell   1 ETH: get     1,992.01 USDC  avg price  1992.01  new spot  1996.01
sell  10 ETH: get    19,743.16 USDC  avg price  1974.32  new spot  1960.65
sell  50 ETH: get    94,965.95 USDC  avg price  1899.32  new spot  1814.32
sell 100 ETH: get   181,322.18 USDC  avg price  1813.22  new spot  1653.34
```

A 1 ETH trade pays essentially only the 0.3% fee. A 100 ETH trade (10% of the pool) gets an average price about 9.3% below spot, and moves the pool price by about 17%. Large orders are therefore split across pools or routed through aggregators, the on-chain equivalent of the execution algorithms from Stage 2.

### Example 2: The impermanent loss curve

```python
import numpy as np

r = np.array([0.25, 0.5, 0.8, 1.0, 1.25, 2.0, 4.0])
il = 2 * np.sqrt(r) / (1 + r) - 1
for ri, ili in zip(r, il):
    print(f"price ratio {ri:4.2f}: IL = {ili:+.2%}")
```

```
price ratio 0.25: IL = -20.00%
price ratio 0.50: IL = -5.72%
price ratio 0.80: IL = -0.62%
price ratio 1.00: IL = +0.00%
price ratio 1.25: IL = -0.62%
price ratio 2.00: IL = -5.72%
price ratio 4.00: IL = -20.00%
```

The symmetry $\text{IL}(r) = \text{IL}(1/r)$ is visible: halving and doubling cost the same. Small moves cost little (0.62% for a 25% move), large moves cost a lot. Check the quadratic approximation at $r = 1.25$: $u = \ln 1.25 \approx 0.2231$, so $-u^2/8 \approx -0.0062$. It matches.

![Impermanent loss vs price ratio on a log scale: âˆ’5.72% at halving or doubling, âˆ’20% at a quarter or four times](/diagrams/stage-5/crypto-defi-and-new-market-structures/04-impermanent-loss.svg)

### Example 3: Does the LP beat holding?

An LP deposits into an ETH/stablecoin pool. Over a year, ETH doubles ($r = 2$) and the LP's share of fees adds 8% of the initial position value. Measured against holding, IL costs 5.72% of the hold value. In units of the initial value $V_0 = 2y_0$: hold value is $y_0(1 + 2) = 1.5V_0$, pool value before fees is $2\sqrt{2}\,y_0 \approx 1.4142V_0$, and fees add $0.08V_0$, for a total of about $1.4942V_0$. The LP ends slightly *behind* the holder (by about 0.39% of the hold value), even though they earned 8% in fees and made money in absolute terms. Had ETH gone sideways, the same fees would have been pure profit.

## Problems

**Problem 1.** A pool holds 500 ETH and 1,000,000 stablecoins with no fee. A trader buys ETH by paying in 50,000 stablecoins. How much ETH do they receive, what is their average price, and what is the pool's new spot price?

**Problem 2.** Show that, with no fees, the product $xy$ after a swap equals $k$ exactly, using the formula $\Delta y = y\Delta x/(x + \Delta x)$. Then explain in one sentence why fees make $k$ grow.

**Problem 3.** Compute the impermanent loss for price ratios $r = 1.44$, $r = 2.25$ and $r = 0.64$.

**Problem 4.** Using $\text{IL} \approx -u^2/8$ with $u = \ln r$, suppose the log-price of ETH follows a random walk with annual volatility $\sigma$. Show that the expected IL over a short horizon $T$ is approximately $-\sigma^2 T/8$. For $\sigma = 0.8$, what annual fee yield (as a fraction of position value) must the LP earn to break even over one year, to this approximation?

**Problem 5.** An LP deposits into a pool at price $p_0 = 2000$ with 10 ETH and 20,000 stablecoins. The price moves to 1,000 and stays there. How many ETH and stablecoins does the LP's share of the pool contain (ignore fees)? Compare the value with simply holding.

## Solutions

**Solution 1.** Here the trader puts in Y and takes out X, so $\Delta x = x\,\Delta y/(y + \Delta y) = 500 \times 50000/1050000 \approx 23.8095$ ETH. Average price: $50000/23.8095 = 2100$ per ETH (versus a spot of 2,000, so 5% slippage, matching $\Delta y/y = 5\%$). New reserves: $x' \approx 476.1905$, $y' = 1050000$, new spot $1050000/476.1905 = 2205$, about 10% above the old spot.

**Solution 2.** After the swap, $x' = x + \Delta x$ and $y' = y - \frac{y\Delta x}{x + \Delta x} = \frac{y(x + \Delta x) - y\Delta x}{x + \Delta x} = \frac{xy}{x + \Delta x}$. So $x'y' = xy = k$. With fees, the output is computed as if only $(1 - \phi)\Delta x$ entered, but the pool keeps the full $\Delta x$, so its X reserve ends higher than the constant-product curve requires, and $x'y' > k$.

**Solution 3.** $r = 1.44$: $\sqrt{r} = 1.2$, $\text{IL} = 2.4/2.44 - 1 \approx -0.0164$, about $-1.64\%$. $r = 2.25$: $\sqrt{r} = 1.5$, $\text{IL} = 3/3.25 - 1 \approx -0.0769$, about $-7.69\%$. $r = 0.64$: $\sqrt{r} = 0.8$, $\text{IL} = 1.6/1.64 - 1 \approx -0.0244$, about $-2.44\%$. Note that $r = 0.64$ is a 36% fall, whose reciprocal is $1.5625$, a bigger move in log terms than $r = 1.44$, hence the bigger loss.

**Solution 4.** If $u = \ln r$ over horizon $T$ has mean approximately 0 and variance $\sigma^2 T$, then $E[u^2] \approx \sigma^2 T$, so $E[\text{IL}] \approx -E[u^2]/8 = -\sigma^2 T/8$. This is the same structure as the gamma P&L of a short option: expected loss proportional to variance. For $\sigma = 0.8$ and $T = 1$: $0.64/8 = 0.08$. The LP needs about 8% a year of fee income to break even against holding. (For moves this large the quadratic approximation is rough, but the order of magnitude is right.)

**Solution 5.** Initially $k$ for the LP's share is $10 \times 20000 = 200000$. At $p = 1000$: $x = \sqrt{200000/1000} = \sqrt{200} \approx 14.142$ ETH and $y = \sqrt{200000 \times 1000} = \sqrt{2 \times 10^{8}} \approx 14142.1$ stablecoins. Value: $14.142 \times 1000 + 14142.1 \approx 28284.3$. Holding: $10 \times 1000 + 20000 = 30000$. The LP has about 5.72% less, matching $\text{IL}(0.5)$. The pool bought ETH all the way down, which is exactly the wrong thing to do in a falling market.
