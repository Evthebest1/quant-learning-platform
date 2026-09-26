---
title: "DeFi Lending: Collateral, Health Factors and Liquidation Cascades"
order: 5
est_minutes: 32
---

## Theory

A bank decides whether to lend to you by looking at who you are. A DeFi lending protocol cannot: borrowers are anonymous addresses. So it lends only against collateral, enforces everything in code, and relies on outside traders to close risky loans. This lesson builds the protocol's rules from the ground up, derives the liquidation math, and shows how many individually sensible liquidations can add up to a crash.

### Step 1: A pooled lending market

A lending protocol is a smart contract holding pools of tokens. **Suppliers** deposit a token (say, a dollar stablecoin) and earn interest. **Borrowers** deposit a *different* token as **collateral** (say, ETH) and borrow from the pool. There is no fixed term: loans stay open until repaid or liquidated, and interest accrues continuously.

Why would anyone borrow dollars against ETH they already own? The same reasons people take a margin loan in Stage 2: to get leverage (borrow dollars, buy more ETH), to raise cash without selling (avoiding a taxable sale or keeping exposure), or to short (deposit stablecoins, borrow ETH, sell it).

### Step 2: Over-collateralization and loan-to-value

Because the borrower can walk away at no personal cost, every loan must be worth *less* than its collateral. Two parameters control this, set per collateral asset:

- **Loan-to-value (LTV):** the maximum you can borrow when opening a loan, as a fraction of collateral value. With 75% LTV and 20,000 of ETH, you can borrow up to 15,000.
- **Liquidation threshold (LT):** a higher fraction at which the loan becomes eligible for liquidation, e.g. 80%.

The gap between LTV and LT is a safety buffer so that a loan opened at the maximum isn't liquidated by the next small price wiggle. Riskier (more volatile, less liquid) collateral gets lower LTV and LT.

### Step 3: The health factor

Protocols summarize a position's safety in one number, the **health factor**:

$$\text{HF} = \frac{\sum_i C_i \, P_i \, \text{LT}_i}{D}$$

where $C_i$ is the amount of collateral asset $i$, $P_i$ its price, $\text{LT}_i$ its liquidation threshold, and $D$ the value of debt. The rule is simple: $\text{HF} \ge 1$ is safe; $\text{HF} < 1$ means anyone may liquidate the position.

A number first: 10 ETH at 2,000 with LT 80%, debt 12,000. $\text{HF} = 10 \times 2000 \times 0.8 / 12000 \approx 1.333$. For a single collateral asset, setting $\text{HF} = 1$ gives the **liquidation price**:

$$P_{\text{liq}} = \frac{D}{C \cdot \text{LT}}$$

Here $P_{\text{liq}} = 12000/8 = 1500$, a 25% fall. In general $P_{\text{liq}}/P = 1/\text{HF}$, so an HF of 1.333 means the collateral can fall by $1 - 1/1.333 = 25\%$. Traders think in exactly this way: "my HF is 1.25, so I survive a 20% drop."

The debt keeps accruing interest, so HF drifts down slowly even if prices don't move.

### Step 4: Who liquidates, and why they bother

No one at the protocol closes positions. Instead, *anyone* may repay part of an unhealthy loan and receive the borrower's collateral **at a discount**. The discount is the **liquidation bonus** $b$ (commonly 5% to 10%). The fraction of debt that can be repaid in one go is the **close factor** $c$ (commonly 50%).

If a liquidator repays $R = cD$ of debt when the collateral price is $P$, they receive

$$\text{collateral seized} = \frac{R(1 + b)}{P}$$

units of collateral, worth $R(1 + b)$. Their gross profit is $R \cdot b$, minus gas and the cost of selling the collateral. This is a competitive business: liquidation bots watch every position's HF and race to be first (a form of MEV, Lesson 7).

### Step 5: What liquidation does to the borrower

After a partial liquidation, collateral value falls from $V_C = C P$ to $V_C - R(1 + b)$ and debt from $D$ to $D - R$. The new health factor is

$$\text{HF}' = \frac{\text{LT}\,(V_C - R(1 + b))}{D - R}$$

Is the position healthier afterward? Compare with $\text{HF} = \text{LT}\,V_C/D$. Cross-multiplying, $\text{HF}' > \text{HF}$ exactly when $V_C > (1 + b)D$, i.e. when

$$\text{HF} > \text{LT}\,(1 + b)$$

With LT 0.8 and bonus 5%, the threshold is 0.84. A position that is liquidated promptly (HF just below 1) ends healthier. But a position whose HF gaps below 0.84, for example because the price fell sharply between blocks, gets *worse* with each liquidation, because every repayment strips more collateral value than debt. If collateral value falls below debt, the protocol is left with **bad debt**: a loss borne by suppliers or a protocol reserve. This is why prompt liquidation, and prices that don't gap, matter so much.

### Step 6: Interest rates set by utilization

There is no central bank or credit committee. Rates come from a formula in **utilization** $U = \text{borrowed}/\text{supplied}$. A typical "kinked" model:

$$r_{\text{borrow}}(U) = \begin{cases} s_1 \dfrac{U}{U^*} & U \le U^* \\[2mm] s_1 + s_2 \dfrac{U - U^*}{1 - U^*} & U > U^* \end{cases}$$

with a gentle slope $s_1$ up to an optimal utilization $U^*$ (e.g. 80%) and a very steep slope $s_2$ beyond it. The steep part exists to keep some cash in the pool: if $U$ hit 100%, suppliers could not withdraw. Suppliers earn $r_{\text{supply}} = r_{\text{borrow}} \cdot U \cdot (1 - \text{reserve factor})$, since only the borrowed part earns interest and the protocol keeps a slice.

![Borrow and supply rates vs utilization: gentle slope to the 80% kink, then a steep cliff, 34% at 90%](/diagrams/stage-5/crypto-defi-and-new-market-structures/05-kinked-rate-curve.svg)

### Step 7: Liquidation cascades

Now combine Steps 3 to 5 with market impact. Liquidators usually sell the seized collateral immediately to lock in their bonus. If many loans share the same collateral and have nearby liquidation prices, a price drop triggers liquidations, whose selling pushes the price down further, which pushes more loans below HF 1. This is the same feedback loop as perp liquidations in Lesson 3, now running across a public, transparent set of positions: anyone can read every loan's liquidation price on-chain, so quants build **liquidation heatmaps** showing how much collateral would be force-sold at each price level. Large clusters are potential accelerants for a sell-off. Example 2 simulates one.

## Examples

### Example 1: One liquidation, step by step

A borrower has 10 ETH and 15,000 of debt, LT 0.8. Liquidation price: $15000/(10 \times 0.8) = 1875$. ETH drops to 1,850.

- $\text{HF} = 10 \times 1850 \times 0.8/15000 = 14800/15000 \approx 0.9867$. Liquidatable.
- Close factor 50%: the liquidator repays $R = 7500$.
- Bonus 5%: they seize $7500 \times 1.05/1850 \approx 4.2568$ ETH, worth 7,875. Gross profit 375.
- Borrower after: collateral $10 - 4.2568 = 5.7432$ ETH, worth $18500 - 7875 = 10625$; debt 7,500.
- New HF: $10625 \times 0.8/7500 \approx 1.133$.

The borrower lost 375 to the liquidator (the bonus) and half their position, but is now safe. Since $0.9867 > 0.84$, the Step 5 test correctly predicts improvement.

### Example 2: A toy cascade

Five borrowers post ETH collateral (LT 0.8) against stablecoin debt. ETH is at 2,000 and all are healthy. An 8% shock hits. Each liquidation here is simplified to seize enough collateral to cover all of the debt plus a 5% bonus, and that ETH is dumped on the market, moving the price down 0.6% per ETH sold:

```python
import numpy as np

# Toy cascade: 5 borrowers, ETH collateral (units), USDC debt, liquidation threshold 0.8
collateral = np.array([10.0, 12.0, 8.0, 15.0, 20.0])
debt = np.array([15_000.0, 17_000.0, 11_000.0, 19_000.0, 24_000.0])
LT, bonus, impact = 0.80, 0.05, 0.006      # price falls 0.6% per ETH dumped
price = 2000.0 * 0.92                       # an initial 8% shock from 2000

liquidated = np.zeros(5, dtype=bool)
round_ = 0
while True:
    hf = collateral * price * LT / debt
    hit = (hf < 1) & ~liquidated
    if not hit.any():
        break
    round_ += 1
    seized = (debt[hit] * (1 + bonus) / price).sum()   # ETH taken and sold
    liquidated |= hit
    price *= (1 - impact) ** seized
    print(f"round {round_}: liquidate {hit.sum()} loans, dump {seized:5.2f} ETH, "
          f"price -> {price:7.2f}")
print(f"final price {price:.2f}, total drop {price/2000 - 1:.2%}")
```

```
round 1: liquidate 1 loans, dump  8.56 ETH, price -> 1747.62
round 2: liquidate 1 loans, dump 10.21 ETH, price -> 1643.43
round 3: liquidate 1 loans, dump  7.03 ETH, price -> 1575.37
round 4: liquidate 1 loans, dump 12.66 ETH, price -> 1459.77
round 5: liquidate 1 loans, dump 17.26 ETH, price -> 1315.73
final price 1315.73, total drop -34.21%
```

Before the shock, the most conservative borrower (HF 1.333) could survive a 25% fall on their own. The 8% shock alone liquidates only the first loan, yet the chain reaction drags the price down 34% and wipes out all five. The initial shock was modest; the *structure* of the positions did the damage. The impact parameter is exaggerated so the effect fits five loans, but the mechanism is exactly what happens in real markets with thousands.

![Staircase of ETH price: an 8% shock triggers liquidations that push the price through each next loan's line, ending at 1,316](/diagrams/stage-5/crypto-defi-and-new-market-structures/05-liquidation-cascade.svg)

### Example 3: Reading the rate curve

A stablecoin pool uses $s_1 = 4\%$, $U^* = 80\%$, $s_2 = 60\%$, reserve factor 10%. At $U = 50\%$: borrow rate $0.04 \times 0.5/0.8 = 0.025$, supply rate $0.025 \times 0.5 \times 0.9 = 0.01125$. At $U = 90\%$: borrow rate $0.04 + 0.60 \times 0.1/0.2 = 0.34$, supply rate $0.34 \times 0.9 \times 0.9 = 0.2754$. Crossing the kink takes the borrow rate from 2.5% to 34%. Such spikes attract new supply and push borrowers to repay, and a sudden jump in a pool's rate is itself a signal that something (a large short, a depeg, a run) is draining it.

## Problems

**Problem 1.** A borrower deposits 5 ETH at 3,000 (LT 0.825) and borrows 9,000. Compute the HF and the liquidation price. By what percentage can ETH fall before liquidation?

**Problem 2.** A position has two collaterals: 2 BTC at 40,000 with LT 0.75, and 20 ETH at 2,500 with LT 0.8. Debt is 80,000. Compute the HF. If ETH falls 20% and BTC is unchanged, what is the new HF?

**Problem 3.** Starting from $\text{HF}' = \text{LT}(V_C - R(1 + b))/(D - R)$, prove that $\text{HF}' > \text{HF}$ if and only if $\text{HF} > \text{LT}(1 + b)$ (assume $0 < R < D$).

**Problem 4.** A position has 10 ETH, debt 18,000, LT 0.8, bonus 8%. The price gaps from 2,500 straight to 2,000. Compute the HF, then the HF after a 50% liquidation. Did liquidation help? Is the position already bad debt?

**Problem 5.** Using the rate model of Example 3, find the utilization at which the supply rate first exceeds 10%.

## Solutions

**Solution 1.** Collateral value $5 \times 3000 = 15000$. $\text{HF} = 15000 \times 0.825/9000 = 12375/9000 = 1.375$. Liquidation price: $9000/(5 \times 0.825) = 9000/4.125 \approx 2181.82$. Allowed fall: $1 - 1/1.375 \approx 0.2727$, about 27.3%. Check: $2181.82/3000 \approx 0.7273$.

**Solution 2.** Weighted collateral: $2 \times 40000 \times 0.75 + 20 \times 2500 \times 0.8 = 60000 + 40000 = 100000$. $\text{HF} = 100000/80000 = 1.25$. After ETH falls 20% to 2,000: $60000 + 20 \times 2000 \times 0.8 = 60000 + 32000 = 92000$, so $\text{HF} = 92000/80000 = 1.15$. Diversified collateral cushions the hit: a 20% fall in half the collateral cut HF by 8%.

**Solution 3.** Both denominators are positive, so $\text{HF}' > \text{HF}$ means $\frac{V_C - R(1 + b)}{D - R} > \frac{V_C}{D}$ (the factor LT cancels). Cross-multiplying: $D V_C - D R(1 + b) > D V_C - R V_C$, i.e. $R V_C > R D (1 + b)$, i.e. $V_C > (1 + b) D$. Multiply both sides by $\text{LT}/D$: $\text{LT} V_C/D > \text{LT}(1 + b)$, which is $\text{HF} > \text{LT}(1 + b)$. Each step is reversible, so this is an "if and only if".

**Solution 4.** At 2,000: collateral value 20,000, $\text{HF} = 20000 \times 0.8/18000 \approx 0.889$. Threshold: $0.8 \times 1.08 = 0.864$. Since $0.889 > 0.864$, liquidation should help. Repay $R = 9000$, seize value $9000 \times 1.08 = 9720$ (4.86 ETH). Remaining collateral value $20000 - 9720 = 10280$, debt 9,000. $\text{HF}' = 10280 \times 0.8/9000 \approx 0.914$. It improved, but it is still below 1, so a second liquidation will follow. The position is not bad debt: collateral (20,000) still exceeds debt (18,000). Had the price gapped to below 1,800, the collateral would be worth less than the debt and the protocol would take a loss.

**Solution 5.** Below the kink the maximum supply rate is at $U = 0.8$: $0.04 \times 0.8 \times 0.9 = 0.0288$, under 10%. So the crossing is above the kink. For $U > 0.8$: $r_{\text{borrow}} = 0.04 + 3(U - 0.8)$ (since $0.60/0.2 = 3$), and $r_{\text{supply}} = (0.04 + 3(U - 0.8)) \times U \times 0.9$. Set equal to 0.1: $(3U - 2.36)\,U = 0.1111$, i.e. $3U^2 - 2.36U - 0.1111 = 0$. Then $U = \frac{2.36 + \sqrt{2.36^2 + 4 \times 3 \times 0.1111}}{6} = \frac{2.36 + \sqrt{5.5696 + 1.3333}}{6} = \frac{2.36 + 2.6274}{6} \approx 0.8312$. At about 83.1% utilization the supply rate reaches 10%: just past the kink, rates move very fast.
