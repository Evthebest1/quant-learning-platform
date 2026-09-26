---
title: "Credit Risk: Default Probabilities and Spreads"
order: 8
est_minutes: 32
---

## Theory

Until now every bond has been treated as certain to pay. Stage 2 introduced **credit risk**, the chance that the issuer doesn't, and noted that riskier issuers pay higher yields. This lesson makes that quantitative. We'll build a simple model of *when* default happens and *how much* you lose, and connect both to the one number the market quotes: the **credit spread**. The payoff is a rule of thumb that every credit trader carries around, **spread ≈ λ(1 − R)**.

All rates in this lesson use **continuous compounding**, so a risk-free zero paying 100 at $T$ costs $100e^{-rT}$.

### Step 1: The credit spread is the extra yield for default risk

The **credit spread** of a corporate bond is its yield minus the yield of a risk-free bond (government bond or swap curve) with the same maturity. If a 5-year corporate bond yields 5.2% and the 5-year government yields 4.0%, the spread is 1.2%, or 120 bp. The spread is the market's price for bearing that issuer's default risk (plus some liquidity and risk premium, which we'll come back to). Our goal is to explain the 120 bp in terms of two ingredients: how *likely* default is, and how *bad* it is when it happens.

### Step 2: The hazard rate, default as a steady risk per year

The simplest model says: in each small time interval $dt$, if the firm hasn't defaulted yet, it defaults with probability $\lambda\,dt$. The constant $\lambda$ is the **hazard rate** (also called the default intensity). With $\lambda = 0.02$, a surviving firm has roughly a 2% chance of defaulting over the next year.

It's the same maths as radioactive decay, or continuous discounting. The **survival probability** to time $t$ is:

$$
S(t) = e^{-\lambda t}
$$

The cumulative **probability of default** by $t$ is $PD(t) = 1 - e^{-\lambda t}$.

With $\lambda = 0.02$: $S(1) = 0.980199$, so a 1.98% chance of default in the first year. $S(5) = 0.904837$, so 9.52% by year 5. $S(10) = 0.818731$, so 18.13% by year 10.

![The survival curve S(t)=e^(-0.02t) declining smoothly from 100% toward 75% over 15 years, with the shaded gap above it — the cumulative default probability — widening steadily](/diagrams/stage-3/rates-credit-and-fixed-income/08-survival-probability-curve.svg)

Two probabilities that people often mix up:

- The **conditional** probability of defaulting in year 5, *given survival to year 4*, is $1 - e^{-0.02} = 1.98\%$. It's the same every year, because the hazard is constant.
- The **unconditional** probability of defaulting during year 3, seen from today, is $S(2) - S(3) = 0.960789 - 0.941765 = 1.90\%$. It's slightly smaller, because you have to survive to year 2 first.

### Step 3: Recovery, because default isn't a total loss

When a company defaults, bondholders usually get *something* back: they have a claim on the firm's remaining assets (the priority order from Stage 2). The **recovery rate** $R$ is the fraction of face value recovered. Senior unsecured corporate bonds have historically recovered roughly 40% on average, and 40% is the market's standard assumption. It varies a lot by seniority and industry, though. The **loss given default** is $1 - R$.

The **expected loss** over a period combines the two ingredients:

$$
\text{Expected loss} = PD \times (1 - R) \times \text{Exposure}
$$

On a 10 million exposure with $\lambda = 0.025$ and $R = 0.4$, the one-year expected loss is $10{,}000{,}000 \times (1 - e^{-0.025}) \times 0.6 \approx 148{,}141$.

### Step 4: Pricing a risky zero with zero recovery

Start with the cleanest case. A zero-coupon bond pays 100 at $T$ if the issuer survives, and nothing if it defaults ($R = 0$). Its risk-neutral value is the risk-free discount times the survival probability:

$$
P_{\text{risky}} = 100\,e^{-rT} \cdot e^{-\lambda T} = 100\,e^{-(r+\lambda)T}
$$

The bond is priced as if it were risk-free but discounted at $r + \lambda$. So its yield is $r + \lambda$ and the **spread is exactly $\lambda$**. With $r = 0.03$, $\lambda = 0.02$ and $T = 5$: $100e^{-0.25} = 77.8801$, compared with $100e^{-0.15} = 86.0708$ for the risk-free zero.

### Step 5: Adding recovery gives the credit triangle

Now let holders recover $R$ of face if default happens. To keep things simple, assume it's paid at maturity. The bond pays 100 with probability $S(T)$ and $100R$ with probability $1 - S(T)$:

$$
P_{\text{risky}} = 100\,e^{-rT}\left[S(T) + R\,(1 - S(T))\right]
$$

With $r = 0.03$, $\lambda = 0.02$, $R = 0.4$ and $T = 5$, the price is $81.1564$. Its yield spread over the risk-free zero is $-\ln(81.1564/86.0708)/5 = 0.011758$, or 117.6 bp.

Compare that with the simple product $\lambda(1 - R) = 0.02 \times 0.6 = 0.012$, or 120 bp. They're very close. That's the **credit triangle**:

$$
s \approx \lambda\,(1 - R)
$$

The intuition: each year you face roughly a $\lambda$ chance of losing a fraction $(1-R)$ of your money. To break even on average, you need roughly $\lambda(1 - R)$ of extra yield per year. The approximation becomes *exact* when recovery is paid at the time of default as a fraction of market value, and in the CDS set-up of the next lesson. With other recovery conventions it's off by a few basis points, as above.

### Step 6: Running it backwards, implied default probabilities

The triangle is most useful turned around. Given a spread and an assumed recovery, the **market-implied hazard rate** is:

$$
\lambda \approx \frac{s}{1 - R}
$$

A 200 bp spread with $R = 0.4$ implies $\lambda = 0.02/0.6 = 0.0333$. That's a 1-year PD of $1 - e^{-0.0333} = 3.28\%$ and a 5-year PD of $1 - e^{-0.1667} = 15.35\%$. Traders do this conversion in their heads: "300 over, 40 recovery, about 5% a year."

### Step 7: Market-implied vs historical default rates

Here's the surprise. Historical data for investment-grade issuers often shows 5-year default rates around 1–2%, which corresponds to hazard rates of about 0.3% a year. Yet their spreads might be 100 bp, implying $\lambda \approx 1.7\%$ at 40% recovery, several times higher. The gap is the **credit risk premium**. Spreads also pay for the risk of defaults clustering in recessions (exactly when investors can least afford losses), for illiquidity, and for the risk of spreads widening. So spread-implied $\lambda$ is a *risk-neutral* quantity: the right one for pricing and hedging, and the wrong one to read as a forecast. It's the same distinction as forwards vs expected future rates in Lesson 2.

### Step 8: How credit desks use this

- **Relative value:** convert every bond's spread into an implied hazard rate on a common recovery assumption, then compare issuers and maturities on a like-for-like basis.
- **Term structure:** a *term structure* of hazard rates (different $\lambda$ for each period) is bootstrapped from spreads at several maturities, exactly like Lesson 5 but with survival probabilities in place of discount factors.
- **Risk:** a credit desk's key sensitivity is **CS01**, the P&L for a 1 bp widening in spread. It's the credit counterpart of DV01.

## Examples

**Example 1: From spread to default probability.**
A 5-year bond trades 200 bp over government bonds. Assuming $R = 0.4$: $\lambda = 0.0333$, so the market-implied 5-year default probability is 15.35%. If you instead assumed $R = 0.2$, you'd get $\lambda = 0.02/0.8 = 0.025$ and a 5-year PD of $1 - e^{-0.125} = 11.75\%$. *Why this matters on a desk:* implied PDs depend heavily on the recovery assumption. That's why distressed-debt investors spend so much effort estimating recovery, which often matters more than the default probability itself.

**Example 2: Pricing a risky zero with recovery.**
The risk-free rate is 4% (continuous), the issuer's hazard rate is 3%, recovery is 50% (paid at maturity) and the bond is a 3-year zero. $S(3) = e^{-0.09} = 0.913931$. Price $= 100e^{-0.12}[0.913931 + 0.5 \times 0.086069] = 84.8752$. With zero recovery it would be $100e^{-0.21} = 81.0584$. The spread with recovery is $-\ln(0.913931 + 0.5 \times 0.086069)/3 = 146.6$ bp, close to $\lambda(1-R) = 150$ bp. *Why this matters on a desk:* this is the core of every "reduced-form" credit model, and real pricing libraries just add coupons and a time-varying $\lambda$.

**Example 3: Expected loss on a loan book.**
A bank lends 10 million to a firm with $\lambda = 2.5\%$ and expects 40% recovery. One-year expected loss $\approx 10{,}000{,}000 \times 0.024690 \times 0.6 \approx 148{,}141$. The bank must charge at least about 1.5% above its funding cost just to break even on average, and more to be paid for the risk. *Why this matters on a desk:* this is the logic behind loan pricing and regulatory capital. The spread is not profit. Most of it pays for expected losses.

## Problems

**Problem 1.** A 3-year CDS-equivalent spread is 150 bp and recovery is assumed at 40%. Find the implied hazard rate and the 3-year cumulative default probability.

**Problem 2.** A 10-year corporate bond yields 180 bp over government bonds. Assuming 30% recovery, compute the implied hazard rate and the 10-year survival probability.

**Problem 3.** With a constant hazard rate $\lambda = 0.01$: (a) what is the probability of surviving 10 years? (b) What is the unconditional probability of defaulting *during* year 10? (c) What is the probability of defaulting in year 10 given survival to year 9?

**Problem 4.** Two bonds from the same issuer have the same maturity. A senior bond has expected recovery 60% and a subordinated bond has expected recovery 20%. If the senior bond's spread is 80 bp, estimate the subordinated bond's spread. State your assumption.

**Problem 5.** A student says: "This bond's spread implies a 15% chance of default over 5 years, but historically only 3% of similar firms defaulted. So the bond is massively cheap and I should buy it." Explain what's wrong with the reasoning.

## Solutions

**Solution 1.** $\lambda = 0.015/0.6 = 0.025$ (2.5% per year). $PD(3) = 1 - e^{-0.075} = 0.072257$, about 7.23%.

**Solution 2.** $\lambda = 0.018/0.7 = 0.025714$. $S(10) = e^{-0.25714} = 0.773258$, so a 77.3% chance of surviving 10 years (a 22.7% implied chance of default).

**Solution 3.** (a) $S(10) = e^{-0.1} = 0.904837$. (b) $S(9) - S(10) = e^{-0.09} - e^{-0.1} = 0.913931 - 0.904837 = 0.009094$, about 0.91%. (c) $1 - e^{-0.01} = 0.00995$, about 1.00%. It's the same every year under a constant hazard rate. (c) is larger than (b) because (b) also requires surviving the first nine years.

**Solution 4.** Assume both bonds share the same hazard rate: default is an issuer event, and both default together. From the senior bond, $\lambda \approx 0.008/(1 - 0.6) = 0.02$. The subordinated spread is then $\approx 0.02 \times (1 - 0.2) = 0.016$, or 160 bp. The whole difference comes from loss given default (80% vs 40%), which doubles the spread.

**Solution 5.** The spread-implied 15% is a **risk-neutral** probability. It includes the credit risk premium (compensation for defaults clustering in bad times), a liquidity premium, and compensation for mark-to-market risk. The 3% historical figure is a real-world frequency. A large gap is *normal* and doesn't show the bond is mispriced: most bonds show it. To call the bond cheap you'd need its spread to be wide *relative to comparable bonds* (same rating, sector and maturity), or a strong reason to think the risk premium is unusually high right now. And even then, holding it means bearing exactly the recession-linked risk that the premium pays for.
