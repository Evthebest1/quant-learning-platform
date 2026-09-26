---
title: "Convexity"
order: 4
est_minutes: 30
---

## Theory

Duration treats the price–yield relationship as a straight line. It isn't one, and in Lesson 1 we already saw a price that fell 2.78 points for one 1% move and only 2.67 for the next. **Convexity** measures that curvature. It plays the same role for bonds that gamma plays for options: the second-order correction that matters when moves are large, and a property that traders pay for.

### Step 1: See the error duration makes

Take a 10-year, 5% annual-coupon bond at a 5% annual yield. It's a par bond, $P = 100$, with modified duration $D_{\text{mod}} = 7.7217$. Duration predicts a change of $\pm 7.72$ for a 100 bp move in either direction. Now reprice exactly:

- Yield up to 6%: the true change is **−7.36**, so the loss is *smaller* than predicted.
- Yield down to 4%: the true change is **+8.11**, so the gain is *bigger* than predicted.

Duration is wrong in the *same direction* both times: it underestimates the bond's value. That's the signature of a curve that bends upward, a **convex** function. The straight tangent line (duration) always sits below the curve (the true price).

### Step 2: Why the curve bends

Here's an intuition that uses only what you already know. Duration is itself a function of yield. When yields rise, distant cash flows get discounted harder, so they lose weight in the PV-weighted average, and duration *falls*. The bond becomes less sensitive as it loses value. When yields fall, far cash flows gain weight and duration *rises*, so the bond becomes more sensitive as it gains value. A position whose sensitivity shrinks as it loses and grows as it gains is exactly the "long gamma" shape from options.

### Step 3: The second-order Taylor expansion

In Stage 1 you learned that a smooth function can be approximated by its Taylor series: $f(x+h) \approx f(x) + f'(x)h + \tfrac12 f''(x)h^2$. Apply it to price as a function of yield, then divide by $P$:

$$
\frac{\Delta P}{P} \approx \frac{1}{P}\frac{dP}{dy}\Delta y + \frac{1}{2}\cdot\frac{1}{P}\frac{d^2P}{dy^2}(\Delta y)^2
$$

The first term is $-D_{\text{mod}}\,\Delta y$ from Lesson 3. **Convexity** is the second one, defined as:

$$
C = \frac{1}{P}\frac{d^2 P}{dy^2}
$$

This gives the standard two-term approximation:

$$
\frac{\Delta P}{P} \approx -D_{\text{mod}}\,\Delta y + \frac{1}{2} C \,(\Delta y)^2
$$

Notice that $(\Delta y)^2$ is always positive. For an ordinary bond $C > 0$, so the convexity term *adds* value whether yields go up or down. That's the algebraic version of Step 1.

### Step 4: The formula for an annual-coupon bond

Differentiate $P = \sum_t CF_t (1+y)^{-t}$ twice with respect to $y$. The first derivative brings down $-t$, and the second brings down $-(t+1)$:

$$
C = \frac{1}{P}\sum_{t=1}^{n} \frac{t(t+1)\,CF_t}{(1+y)^{t+2}}
$$

(This is for annual compounding. With semi-annual compounding the same idea works period by period, but you must be careful with units. In practice most desks compute convexity numerically by bumping the yield up and down, which avoids convention errors.) Its units are "years squared," so its numbers look big: for our 10-year par bond, $C = 74.9977$.

### Step 5: Check the approximation

Run the comparison for several moves:

```python
import numpy as np

def price(c, y, n, face=100):
    t = np.arange(1, n + 1)
    cf = np.full(n, face * c); cf[-1] += face
    return np.sum(cf / (1 + y) ** t)

def convexity(c, y, n, face=100):
    t = np.arange(1, n + 1)
    cf = np.full(n, face * c); cf[-1] += face
    return np.sum(t * (t + 1) * cf / (1 + y) ** (t + 2)) / price(c, y, n, face)

c, y, n = 0.05, 0.05, 10
P0, D, C = price(c, y, n), 7.7217, convexity(c, y, n)   # D_mod from Lesson 3 formula
print(f"C = {C:.4f}")
for dy in [0.01, -0.01, 0.02, -0.02]:
    exact = price(c, y + dy, n) - P0
    dur = -D * dy * P0
    both = dur + 0.5 * C * dy**2 * P0
    print(f"dy={dy:+.2f}  exact={exact:+.4f}  duration={dur:+.4f}  dur+cvx={both:+.4f}")
```

```
C = 74.9977
dy=+0.01  exact=-7.3601  duration=-7.7217  dur+cvx=-7.3467
dy=-0.01  exact=+8.1109  duration=+7.7217  dur+cvx=+8.0967
dy=+0.02  exact=-14.0472  duration=-15.4434  dur+cvx=-13.9434
dy=-0.02  exact=+17.0604  duration=+15.4434  dur+cvx=+16.9434
```

For a 100 bp move, duration alone misses by about 0.36 to 0.39 points, and adding convexity cuts the error to about 0.01. For 200 bp, duration misses by 1.4 to 1.6 points, and convexity still gets within about 0.10 to 0.12. For a 1 bp move the correction is negligible.

![The 10-year par bond's exact price-vs-yield curve alongside two approximations: a duration-only straight line that visibly separates from the curve away from 5%, and a duration-plus-convexity curve that hugs the exact curve almost everywhere](/diagrams/stage-3/rates-credit-and-fixed-income/04-duration-vs-convexity-approximation.svg)

That's why DV01 works fine for everyday hedging, and convexity starts to matter on big days and for long bonds.

### Step 6: What drives convexity

For a zero-coupon bond maturing at $T$ (annual compounding) the formula collapses to $C = T(T+1)/(1+y)^2$. At 4%, a 5-year zero has $C = 27.74$, a 10-year zero has 101.70 and a 30-year zero has 859.84. Convexity grows roughly with maturity **squared**, while duration grows only linearly. Long bonds are where convexity lives.

The other lever is *how spread out* the cash flows are. Compare two portfolios with the same modified duration of 9.62 (at a 4% yield):

- **Bullet:** all money in a 10-year zero. $C = 101.70$.
- **Barbell:** 55.6% (by value) in a 2-year zero and 44.4% in a 20-year zero. $C = 175.67$.

![A bar chart comparing convexity for two portfolios with the same modified duration: a bullet (10-year zero) at 101.7, and a barbell (2-year plus 20-year zeros) at 175.7 — noticeably taller](/diagrams/stage-3/rates-credit-and-fixed-income/04-bullet-vs-barbell-convexity.svg)

Same first-order risk, but the barbell has far more convexity, because squaring puts extra weight on the far-out 20-year cash flow. Portfolio convexity is the value-weighted average of the components' convexities, just like duration.

### Step 7: Convexity isn't free

If the barbell has the same duration and more convexity, it beats the bullet on *any* big parallel move. So why would anyone hold the bullet? Because markets price the advantage in. The more convex portfolio typically offers a **lower yield**, and you give up that carry every day in exchange for doing better on large moves. It's exactly the options trade-off: long gamma costs theta. A trader "buying convexity" is betting that rates will move more than the market expects. A trader "selling convexity" is collecting yield and betting on calm.

### Step 8: Negative convexity, the mortgage problem

Not everything is positively convex. A US **mortgage-backed security** passes homeowners' payments through to investors, and homeowners can refinance when rates fall. So when yields drop, the bond's cash flows get repaid early at par, just when you wanted to keep them, and the price gain is capped. That's **negative convexity**: the price curve bends the wrong way, and you lose more on rises than you gain on falls. Mortgage investors hedge by selling Treasuries as rates rise, which can push rates up further. Big convexity-hedging flows are a well-known amplifier of bond sell-offs.

## Examples

**Example 1: Estimating a large move on a 30-year zero.**
A 30-year zero at a 4% annual yield has $P = 30.8319$, $D_{\text{mod}} = 30/1.04 = 28.8462$ and $C = 30 \times 31/1.04^2 = 859.84$. For $+100$ bp: duration alone predicts $-28.8462 \times 0.01 \times 30.8319 = -8.8938$. Adding convexity gives $-8.8938 + 0.5 \times 859.84 \times 0.0001 \times 30.8319 = -7.5683$. The exact change is $-7.6941$. *Why this matters on a desk:* for long-dated bonds a duration-only risk report can overstate losses by more than a point on a 100 bp day. Pension funds holding 30-year paper care about this term.

**Example 2: A small move, where convexity barely matters.**
For the 10-year par bond, a 10 bp rise gives an exact change of $-0.7684$. Duration alone gives $-0.7722$, and with convexity $-0.7684$. The correction is about 0.004, well under a tick. *Why this matters on a desk:* on a normal day DV01 is all you need, and convexity is a second-order effect that builds up over big moves or long horizons.

**Example 3: Bullet vs barbell.**
Using the numbers in Step 6: in a 100 bp parallel move, the barbell's convexity term is $\tfrac12 \times 175.67 \times 0.0001 = 0.00878$ of value (0.88%), against $\tfrac12 \times 101.70 \times 0.0001 = 0.00509$ (0.51%) for the bullet. That's an advantage of about 0.37% of portfolio value. If the barbell yields, say, 10 bp less per year, the break-even is roughly one such 100 bp move every 3.7 years. *Why this matters on a desk:* portfolio managers make this exact "yield vs convexity" judgement when choosing a curve structure.

## Problems

**Problem 1.** A bond has $P = 100$, $D_{\text{mod}} = 6.5$ and $C = 55$. Estimate the percentage price change for yield moves of $+150$ bp and $-150$ bp. Why aren't the two answers symmetric?

**Problem 2.** Compute the convexity of a 5-year zero-coupon bond at a 4% annual yield using $C = T(T+1)/(1+y)^2$. Compare it with the 10-year zero's 101.70. By roughly what factor did convexity grow when maturity doubled?

**Problem 3.** A 5-year, 6% annual-coupon bond trades at par (yield 6%). Its modified duration is 4.2124 and convexity is 22.9187. Estimate its price after a 100 bp rise using (a) duration alone and (b) duration plus convexity.

**Problem 4.** Explain in words why a callable bond (one the issuer can repay early at par) has *negative* convexity at low yields.

**Problem 5.** Two portfolios have identical market value and modified duration. Portfolio X has convexity 90 and yields 4.20%. Portfolio Y has convexity 60 and yields 4.35%. Over one year, which would you expect to do better if yields don't move? If yields move 150 bp in either direction? Show a rough calculation for the second case.

## Solutions

**Solution 1.** For $+150$ bp: $-6.5 \times 0.015 + 0.5 \times 55 \times 0.015^2 = -0.0975 + 0.0061875 = -0.0913$, about $-9.13\%$. For $-150$ bp: $+0.0975 + 0.0061875 = +0.1037$, about $+10.37\%$. They aren't symmetric because the convexity term is positive in both cases (it depends on $(\Delta y)^2$). It cuts the loss and adds to the gain.

**Solution 2.** $C = 5 \times 6/1.04^2 = 30/1.0816 = 27.74$. The 10-year has $C = 101.70$, about 3.7 times more when maturity doubled. That's close to the factor of 4 you'd expect from growth roughly in $T^2$ (exactly $110/30 = 3.67$, because $T(T+1)$ rather than $T^2$).

**Solution 3.** (a) $\Delta P \approx -4.2124 \times 0.01 \times 100 = -4.2124$, giving a price of 95.79. (b) Add $0.5 \times 22.9187 \times 0.0001 \times 100 = 0.1146$, so $\Delta P \approx -4.0978$ and the price is about 95.90. Exact repricing at 7% gives $6 \times [1 - 1.07^{-5}]/0.07 + 100/1.07^5 = 95.8998$. Duration plus convexity (95.9022) is within 0.003 of it, while duration alone is off by 0.11.

**Solution 4.** When yields fall well below the coupon, the issuer can refinance more cheaply, so it will call the bond at par. Investors know this, so the price can't rise much above the call price however far yields fall. Duration shrinks exactly when yields drop (the expected life gets shorter). So the price–yield curve flattens out on the left side and bends *downward* instead of upward. You capture less upside than a straight line predicts, which is negative convexity. The investor has effectively sold the issuer an option, and the higher coupon is the premium.

**Solution 5.** If yields don't move, Y wins: it earns 15 bp more carry (4.35% vs 4.20%). With a 150 bp move either way, the convexity term is $\tfrac12 C (0.015)^2$. For X that's $0.5 \times 90 \times 0.000225 = 0.010125$ (1.01%), and for Y it's $0.5 \times 60 \times 0.000225 = 0.00675$ (0.68%). X gains about 0.34% more from convexity, which beats Y's 0.15% carry advantage, so X does better. Break-even is where $\tfrac12 \times 30 \times (\Delta y)^2 = 0.0015$, i.e. $\Delta y = 0.01$, a 100 bp move over the year.
