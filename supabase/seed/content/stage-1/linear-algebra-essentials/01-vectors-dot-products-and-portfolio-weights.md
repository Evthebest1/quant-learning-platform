---
title: "Vectors, Dot Products, and Portfolio Weights"
order: 1
est_minutes: 25
---

## Theory

Let's start with the single object you'll use more than any other in this whole curriculum: the vector.

**Step 1: what a vector actually is.** Before any formula, picture something concrete. Say you hold four positions — Apple, Nvidia, a Treasury bond ETF, and cash. You could describe your holdings in a sentence ("40 thousand in Apple, 25 thousand in Nvidia..."), but math wants that same information written as an ordered list of numbers:

$$v = \begin{bmatrix} 40{,}000 \\ 25{,}000 \\ 20{,}000 \\ 15{,}000 \end{bmatrix}$$

That list — four numbers, one slot per asset, in a fixed order you chose — is a vector. Formally: a **vector** is an ordered list of numbers. Nothing more exotic is going on yet. Forget any physics-class image of an arrow in space for now; in this course, a vector is simply a container for related numbers, one number per "thing" you're tracking.

The word "ordered" is doing real work here. A vector isn't a bag of numbers you can shuffle — position 1 always means AAPL, position 2 always means NVDA, and so on, for this vector and for every other vector you ever compare against it. Swap positions 1 and 2, and you no longer have the same portfolio; you have a different one where the Apple money is mislabeled as Nvidia. Fixed order is what lets two different vectors talk to each other meaningfully — you'll rely on that constantly below.

**Step 2: turning dollar amounts into weights.** The dollar vector above tells you sizes, but it doesn't directly tell you *proportions* — and proportions are usually what you actually reason about ("I'm 40% in Apple"). To get there, divide every entry by the total portfolio value. Here the total is \$100,000 (40,000 + 25,000 + 20,000 + 15,000), so:

$$w = \begin{bmatrix} 0.40 \\ 0.25 \\ 0.20 \\ 0.15 \end{bmatrix}$$

This new vector is called a **weight vector**, and it has one defining property worth checking by hand: its entries sum to 1 (0.40 + 0.25 + 0.20 + 0.15 = 1.00). That's not a coincidence — dividing every piece by the whole, then adding the pieces back up, always returns you to 1, because you've just re-expressed "the whole" as "100% of itself, split into fractions." Every portfolio you will ever analyze — a stat-arb book, a risk-parity fund, a plain 60/40 — is, underneath, a weight vector sitting on top of a list of assets.

**Step 3: the two operations you need before anything else — addition and scaling.** These are simple enough that it's tempting to rush past them, but they're the seed of everything that follows, so do them once, carefully. You add two vectors **entry by entry**: add the first entries together, the second entries together, and so on. You **scale** a vector by multiplying every entry by the same number. Want to double every position size in your book? Compute $2w$ — multiply each entry of $w$ by 2. Want to merge two smaller books into one combined book? Add their dollar vectors entry by entry, asset by asset.

*Why this matters beyond the mechanics:* the moment you can add and scale vectors, you can describe a portfolio as a **linear combination** — some amount of this position, plus some amount of that position. That single scale-and-add idea is the seed of factor exposures in lesson 3 and hedging in lesson 4. Treat it as "too obvious to matter" now, and those later lessons will feel like brand-new ideas instead of the same idea wearing a bigger outfit.

**Step 4: the dot product — built from a concrete number first.** Here is the one operation that does more work in quant finance than any other piece of linear algebra, so let's build it slowly instead of dropping the formula first.

Suppose you own 3 shares of a stock trading at \$4, and 2 shares of another trading at 6. You already know, without any new notation, that your total value is $(3)(4) + (2)(6) = 12 + 12 = 24$ dollars: multiply each holding's share count by its price, then add the results together. That, in full, is the dot product — you just computed one without a name for it.

Now the formal definition, which should feel like a label for something you already just did. For two vectors $a$ and $b$ of the same length $n$, the **dot product** is:

$$a \cdot b = a^T b = \sum_{i=1}^n a_i b_i$$

Read the summation as an instruction: multiply the first entries of $a$ and $b$ together, multiply the second entries together, ..., multiply the $n$-th entries together, then add every one of those products up. One number comes out, no matter how long the vectors are.

There's also a geometric story worth knowing exists: the dot product relates to the angle between the two vectors via $a \cdot b = \|a\|\|b\|\cos\theta$, and it measures how much two vectors point in the same direction. You'll meet that angle relationship again once orthogonality comes up in Step 7. But day to day on a desk, you'll use the dot product in the plainer arithmetic sense above — it's a **weighted sum**.

**Step 5: the payoff — expected portfolio return is a dot product.** This is the reason the lesson exists. Suppose $w$ is your weight vector (Step 2) and $r$ is a vector of expected or realized returns for the same assets, listed in the same order. Then your portfolio's return is:

$$R_p = w^T r = \sum_{i=1}^n w_i r_i$$

Read it in words before you read it in symbols: multiply each asset's weight by that asset's return, then add all those products together. That's genuinely all "portfolio return" means. Whether you hold 4 assets or 4,000, the calculation never changes shape — it's always the dot product of the weight vector and the return vector. This is exactly why quants stop thinking of a portfolio as "a pile of individual trades" and start thinking of it as a single vector living in a space with one dimension per asset in the universe: once you have $w$ and $r$ as vectors, the entire performance number collapses into one dot product.

**Step 6: measuring the size of a vector — the norm.** Sometimes you don't care about direction or composition, you just want "how big is this vector overall?" The **norm** (length) of a vector answers that, and it's built directly on the dot product you just learned: take the dot product of a vector with itself, then take the square root.

$$\|v\| = \sqrt{v \cdot v} = \sqrt{\sum_i v_i^2}$$

Squaring every entry, adding them up, and taking the square root is the same rule that finds the length of the diagonal of a rectangle (Pythagoras) — the norm is exactly that idea extended to as many dimensions as you have entries.

For a weight vector specifically, quants usually skip the square root and work with the **squared norm**, $\|w\|^2 = \sum_i w_i^2$, because that makes a genuinely useful comparison possible: it's a crude but effective concentration measure, the basis of the Herfindahl index used to gauge how diversified — or concentrated — a portfolio is. At one extreme, an equal-weight portfolio across $n$ names has $\|w\|^2 = n\times(1/n)^2 = 1/n$, shrinking as you spread across more names; at the other, a portfolio that's 100% one name has $\|w\|^2=1$, the largest this measure can reach.

![Two weight vectors compared: a concentrated 60/30/10 split has a much higher squared norm than an equal-weight split](/diagrams/stage-1/linear-algebra-essentials/01-portfolio-concentration.svg)

So: small squared norm means diversified, squared norm near 1 means concentrated in a few names — the chart above makes that gap concrete for a 3-asset book. You'll meet this squared-term structure again in lesson 8, where portfolio variance itself is built from exactly this kind of machinery.

**Step 7: orthogonality — when the dot product is exactly zero.** One special case of the dot product deserves its own name, because it shows up constantly in risk management. Two vectors are called **orthogonal** when their dot product equals zero: $a \cdot b = 0$.

Why should a zero dot product mean anything to a trader? Translate it back into the weighted-sum picture from Step 4: if $a \cdot b = 0$, then whatever positive contributions some paired entries make, other paired entries exactly cancel out. In trading terms, this is the precise mathematical definition of "market-neutral with respect to a factor." If your position vector has a zero dot product with a factor-exposure vector, your net exposure to that factor is exactly zero — not "small," exactly zero.

A dollar-neutral long/short book is built exactly this way: its position vector's dot product with the "all ones" vector $\mathbf{1}$ is zero, $p^T\mathbf{1}=0$, meaning the longs and the shorts cancel out in dollar terms.

![A four-name long/short book with longs in orange and shorts in blue, summing to exactly zero net exposure](/diagrams/stage-1/linear-algebra-essentials/01-dollar-neutral-book.svg)

Keep that construction in mind — it reappears once matrices and factor models arrive next lesson.

**The desk-level takeaway.** Every time you hear "portfolio return," "portfolio exposure," or "net exposure to X," someone is computing a dot product, whether or not they use that word. Skip getting genuinely fluent with $w^T r$ now — comfortable enough to compute it by hand for 3 or 4 entries without hesitating — and matrix multiplication in the next lesson (which is nothing but a bundle of dot products, run many times over) will feel like a brand-new topic instead of the same skill, scaled up.

## Examples

**Example 1 — Basic dot product.**
Let $a = \begin{bmatrix} 2 \\ -1 \\ 3 \end{bmatrix}$ and $b = \begin{bmatrix} 4 \\ 5 \\ -2 \end{bmatrix}$.

$$a \cdot b = (2)(4) + (-1)(5) + (3)(-2) = 8 - 5 - 6 = -3$$

*Why this matters on a desk:* this is the exact arithmetic you run, entry by entry, whenever you compute a weighted sum of anything — P&L contributions, factor loadings, risk contributions. Get comfortable doing it by hand for 3-4 entries; for real books it's just the same loop run thousands of times.

**Example 2 — Portfolio return from weights and returns.**
You run a 3-asset portfolio with weights $w = \begin{bmatrix} 0.5 \\ 0.3 \\ 0.2 \end{bmatrix}$ (50% in Asset A, 30% in Asset B, 20% in Asset C). Over the month, the assets returned $r = \begin{bmatrix} 0.08 \\ -0.02 \\ 0.05 \end{bmatrix}$ (8%, -2%, 5%).

$$R_p = w^T r = (0.5)(0.08) + (0.3)(-0.02) + (0.2)(0.05) = 0.04 - 0.006 + 0.01 = 0.044$$

Your portfolio returned 4.4% for the month.

*Why this matters on a desk:* this is literally the formula behind every "portfolio performance" number you'll ever see on a risk report. Attribution reports just break this same sum into pieces — Asset A "contributed" 4.0 percentage points, Asset B contributed -0.6, Asset C contributed 1.0, and they sum to 4.4%.

**Example 3 — Checking dollar-neutrality with a dot product.**
A long/short book has positions (in $ thousands) $p = \begin{bmatrix} 100 \\ 60 \\ -80 \\ -80 \end{bmatrix} across four names. Check whether the book is dollar-neutral by taking the dot product with the all-ones vector $\mathbf{1} = \begin{bmatrix}1\\1\\1\\1\end{bmatrix}$:

$$p \cdot \mathbf{1} = 100 + 60 - 80 - 80 = 0$$

The book is exactly dollar-neutral — gross longs ($160k) equal gross shorts ($160k).

*Why this matters on a desk:* risk managers check net exposure constraints exactly this way — a dot product against a vector of 1's (or against a sector/factor indicator vector) is the fastest way to verify a neutrality constraint is actually being respected in real time.

## Problems

**Problem 1.** Compute the dot product of $a = \begin{bmatrix} 1 \\ 6 \\ -2 \end{bmatrix}$ and $b = \begin{bmatrix} 3 \\ -1 \\ 4 \end{bmatrix}$.

**Problem 2.** A portfolio holds dollar amounts $v = \begin{bmatrix} 30{,}000 \\ 50{,}000 \\ 20{,}000 \end{bmatrix}$ across three assets. Compute the weight vector $w$.

**Problem 3.** Using the weight vector from Problem 2 and expected returns $r = \begin{bmatrix} 0.10 \\ 0.04 \\ -0.06 \end{bmatrix}$, compute the expected portfolio return $w^T r$.

**Problem 4.** Compute the Euclidean norm $\|v\|$ of $v = \begin{bmatrix} 3 \\ 4 \\ 0 \end{bmatrix}$, and the squared norm $\|w\|^2$ of the weight vector $w = \begin{bmatrix} 0.6 \\ 0.3 \\ 0.1 \end{bmatrix}$. Which of two portfolios is more concentrated: this one, or an equal-weight portfolio across the same 3 assets?

**Problem 5.** A long/short book has positions $p = \begin{bmatrix} 120 \\ -50 \\ -70 \\ 40 \\ -40 \end{bmatrix}$ (in \$ thousands). Is the book dollar-neutral? If not, what is the net dollar exposure?

**Problem 6 (harder, finance-flavored).** You manage a portfolio with weights $w = \begin{bmatrix} 0.25 \\ 0.25 \\ 0.25 \\ 0.25 \end{bmatrix}$ across four assets. Asset 4 is a hedge with returns that are the exact opposite of Asset 1's, i.e., if Asset 1 returns $x$, Asset 4 returns $-x$. Show algebraically (using the dot product formula for portfolio return) why any return realization of Asset 1, call it $x$, contributes zero net effect to $R_p$ from the combined Asset 1 + Asset 4 position, regardless of the value of $x$. Then compute $R_p$ if Asset 2 returns 6% and Asset 3 returns -2% (Asset 1 = $x$, Asset 4 = $-x$, for any $x$).

## Solutions

**Solution 1.**
$$a \cdot b = (1)(3) + (6)(-1) + (-2)(4) = 3 - 6 - 8 = -11$$

**Solution 2.**
Total portfolio value: $30{,}000 + 50{,}000 + 20{,}000 = 100{,}000$.
$$w = \begin{bmatrix} 30{,}000/100{,}000 \\ 50{,}000/100{,}000 \\ 20{,}000/100{,}000 \end{bmatrix} = \begin{bmatrix} 0.30 \\ 0.50 \\ 0.20 \end{bmatrix}$$
Check: $0.30 + 0.50 + 0.20 = 1.00$. Good.

**Solution 3.**
$$w^T r = (0.30)(0.10) + (0.50)(0.04) + (0.20)(-0.06) = 0.030 + 0.020 - 0.012 = 0.038$$
Expected portfolio return is 3.8%.

**Solution 4.**
$$\|v\| = \sqrt{3^2 + 4^2 + 0^2} = \sqrt{9+16+0} = \sqrt{25} = 5$$
$$\|w\|^2 = 0.6^2 + 0.3^2 + 0.1^2 = 0.36 + 0.09 + 0.01 = 0.46$$
Compare to equal weight across 3 assets: $w_{eq} = (1/3, 1/3, 1/3)$, so $\|w_{eq}\|^2 = 3 \times (1/3)^2 = 1/3 \approx 0.333$.
Since $0.46 > 0.333$, the given portfolio ($0.6/0.3/0.1$) is more concentrated than the equal-weight portfolio.

**Solution 5.**
$$p \cdot \mathbf{1} = 120 - 50 - 70 + 40 - 40 = 0$$
Step by step: $120 - 50 = 70$; $70 - 70 = 0$; $0 + 40 = 40$; $40 - 40 = 0$.
The book is dollar-neutral — net exposure is \$0.

**Solution 6.**
Write out the contribution of positions 1 and 4 to $R_p = w^T r$:
$$w_1 r_1 + w_4 r_4 = (0.25)(x) + (0.25)(-x) = 0.25x - 0.25x = 0$$
This is zero for *any* value of $x$, because the two weights are equal (both 0.25) and the returns are exact negatives of each other. Algebraically, whatever Asset 1 contributes, Asset 4 subtracts back out exactly — that's the definition of a perfect hedge at equal weight.
Now with Asset 2 = 6% and Asset 3 = -2%:
$$R_p = 0 + (0.25)(0.06) + (0.25)(-0.02) = 0.015 - 0.005 = 0.010$$
$R_p = 1.0\%$, entirely driven by Assets 2 and 3, regardless of what $x$ turns out to be. This is the algebraic backbone of hedge construction: pair positions so their weighted contributions cancel, and your portfolio return becomes insensitive to that risk source.
