---
title: "Theta Is the Rent on Gamma"
topic_tag: "derivatives"
---

Beginners usually learn the Greeks as a list: delta is sensitivity to price, gamma is the change in delta, theta is time decay, vega is sensitivity to volatility. Four separate facts to memorize. That framing hides the most important relationship in options trading: gamma and theta are two sides of the same coin. If you own gamma, you pay theta. If you collect theta, you are short gamma. There is no way to get one without the other, and the exchange rate between them is set by implied volatility.

## The one-line version

For a delta-hedged option with zero interest rates, Black-Scholes implies

$$\Theta = -\tfrac{1}{2}\,\Gamma\,S^2\,\sigma^2$$

where $\Theta$ is the option's time decay per year, $\Gamma$ its gamma, $S$ the stock price and $\sigma$ the implied volatility. Read it as a sentence: the rent you pay for holding gamma equals one half of gamma, times the square of the expected move. (With nonzero rates, an extra term appears for the financing of the hedge, but the gamma-theta link is the core.)

Why must this hold? Because otherwise there would be a free lunch. A delta-hedged option with lots of gamma and no theta would make money on every move and lose nothing while waiting. Markets price that away: the option's value decays at exactly the rate needed to offset the average gamma gains, if the stock moves the way implied volatility predicts.

## A worked day

Use a position of three-month at-the-money calls on 1,000 shares of a \$100 stock, priced at 20\% implied volatility. Its gamma is about 40 (the position's delta changes by 40 shares per \$1 move). Converting the theta formula to a per-trading-day figure by dividing the annual number by 252:

$$\Theta_{\text{day}} = -\tfrac{1}{2} \times 40 \times 100^2 \times 0.20^2 / 252 \approx -31.7$$

So you pay about \$31.70 per trading day to hold the position.

What do you earn? The gamma P&L for a day in which the stock moves by $\Delta S$ is roughly $\tfrac{1}{2}\Gamma(\Delta S)^2$. Three possible days:

| Daily move | Gamma gain | Minus rent | Net |
|---|---|---|---|
| \$0.50 | \$5 | \$31.70 | about -\$27 |
| \$1.26 | \$31.70 | \$31.70 | about \$0 |
| \$2.50 | \$125 | \$31.70 | about +\$93 |

The breakeven move is \$1.26, and it is no coincidence: $100 \times 0.20 / \sqrt{252} \approx 1.26$. That is the one-day standard deviation implied by 20% annual volatility. The option is priced so that, if the stock moves exactly as much as implied volatility says, the rent and the gains cancel.

Putting both pieces together gives the daily P&L of a delta-hedged option:

$$\text{P\&L}_{\text{day}} \approx \tfrac{1}{2}\,\Gamma\,S^2 \left( r_{\text{day}}^2 - \sigma^2\,\Delta t \right)$$

where $r_{\text{day}}$ is the day's percentage return and $\Delta t = 1/252$. You are long the realized squared move and short the implied squared move. That is the whole game.

## Landlords and tenants

The analogy of rent makes the two sides clear.

- **The gamma buyer is the tenant.** They pay rent (theta) every day in exchange for the right to profit from movement. Quiet days are pure cost. Wild days pay for many quiet ones.
- **The theta seller is the landlord.** They collect rent every day. Quiet days are pure income. A single violent day can cost them a month of rent, because their losses grow with the square of the move while their income is fixed.

Neither side is structurally smarter. Which side wins depends only on whether realized volatility ends up above or below the implied volatility used to set the rent. Selling options "because theta is free money" misunderstands the trade: you are being paid to carry short gamma, and the payment is fair only if the market's volatility estimate is too high.

## Rent rises near expiry

Gamma and theta both depend on time to expiry, and for at-the-money options they grow as expiry approaches. For the same \$100 stock, 20% volatility, and a position on 1,000 shares:

| Time to expiry | Position gamma | Theta per trading day |
|---|---|---|
| 1 year | about 20 | about -\$16 |
| 3 months | about 40 | about -\$32 |
| 1 month | about 69 | about -\$55 |
| 1 week | about 144 | about -\$114 |

Gamma roughly scales like $1/\sqrt{T}$, and theta follows it. Short-dated at-the-money options are high-rent, high-gamma instruments: huge sensitivity to the next move, steep daily decay. Long-dated options are cheap to hold per day but respond sluggishly to moves. This is why traders who want to express a view on the next few days of movement use short-dated options, and why sellers of short-dated options can see very large swings in their P&L.

## Where the identity breaks down

The rent relationship is exact only inside the model. In practice:

- **Implied volatility changes.** If implied volatility moves, the option's value changes through vega, independently of gamma and theta. A long-dated option position is mostly a vega bet; the gamma-theta trade-off dominates for short-dated options.
- **Moves are lumpy.** A stock that gaps 5% overnight delivers all its gamma gain at once, and you cannot rehedge in the middle of the gap. The squared-move formula still captures the total, but the path matters for anyone trying to manage risk.
- **Hedging is discrete.** You capture gamma only when you rehedge. Hedging once a day measures daily moves; intraday swings that reverse before the close are invisible to you. The delta-hedging article covers the resulting error.
- **Weekends and holidays.** Options decay over calendar time, but stocks mostly move on trading days. Desks differ on how they allocate theta over weekends, which is one reason Friday and Monday P&L can look odd.

## Using the idea

Whenever you look at an option position, ask two questions: am I long or short gamma, and how much rent am I paying or collecting per day? Then compare the breakeven move ($S \sigma / \sqrt{252}$ per day) with how much you actually expect the stock to move. That comparison, not the direction of the stock, is what determines whether a delta-hedged option trade makes money. The "Options, Greeks & Volatility" module derives the Greeks formally; this identity is the thread that ties them together.

## Takeaways

- For a delta-hedged option (zero rates), theta equals minus one half of gamma times the squared implied move: $\Theta = -\tfrac{1}{2}\Gamma S^2 \sigma^2$.
- Long gamma means paying daily rent; short gamma means collecting it.
- The breakeven daily move is the implied one-day standard deviation, $S\sigma/\sqrt{252}$.
- Delta-hedged P&L is roughly realized squared move minus implied squared move, scaled by gamma.
- Gamma and theta both grow sharply for at-the-money options as expiry approaches.
