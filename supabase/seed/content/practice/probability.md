### probability-001 [easy]

Roll two fair six-sided dice. What is the probability that the product of the two numbers is even?

#### Solution

**$3/4 = 0.75$**

The product is odd only when both dice are odd: $(1/2)(1/2) = 1/4$. So $P(\text{even}) = 1 - 1/4 = 3/4$.

### probability-002 [easy]

Flip three fair coins. What is the probability of getting exactly two heads?

#### Solution

**$3/8 = 0.375$**

There are $\binom{3}{2} = 3$ arrangements with two heads out of $2^3 = 8$ equally likely outcomes.

### probability-003 [easy]

You roll a fair die repeatedly until you get a 5 or a 6. What is the expected number of rolls, including the final one?

#### Solution

**$3 = 3.0$**

Each roll succeeds with probability $p = 2/6 = 1/3$. The number of rolls is geometric, so $E[N] = 1/p = 3$.

### probability-004 [easy]

Draw one card from a standard 52-card deck. What is the probability that it is a heart or a face card (J, Q, K)?

#### Solution

**$11/26 \approx 0.4231$**

Inclusion-exclusion: 13 hearts + 12 face cards − 3 face hearts = 22 cards. $22/52 = 11/26$.

### probability-005 [easy]

Roll two fair dice. What is the probability that the larger of the two numbers is exactly 4?

#### Solution

**$7/36 \approx 0.1944$**

$P(\max \le 4) = (4/6)^2 = 16/36$ and $P(\max \le 3) = 9/36$. The difference is $7/36$.

### probability-006 [easy]

An urn holds 4 red and 6 blue balls. You draw two balls without replacement. What is the probability that you get one of each color?

#### Solution

**$8/15 \approx 0.5333$**

Favorable pairs: $4 \cdot 6 = 24$. Total pairs: $\binom{10}{2} = 45$. $24/45 = 8/15$.

### probability-007 [easy]

A condition affects 1 in 100 people. A screening test flags 90 of every 100 people who have it, and wrongly flags 5 of every 100 people who don't. Someone tests positive. What is the probability they actually have the condition?

#### Solution

**$2/13 \approx 0.1538$**

Bayes:

$$P(D \mid +) = \frac{0.01 \cdot 0.9}{0.01 \cdot 0.9 + 0.99 \cdot 0.05} = \frac{0.009}{0.0585} = \frac{2}{13}.$$

The false positives from the large healthy group swamp the true positives.

### probability-008 [easy]

A game pays you the square of a single fair die roll in dollars (roll a 4, collect \$16). What is the fair price to play?

#### Solution

**$91/6 \approx 15.17$ (dollars)**

$E[X^2] = (1 + 4 + 9 + 16 + 25 + 36)/6 = 91/6$. Note this is larger than $(E[X])^2 = 12.25$; the gap is the variance.

### probability-009 [easy]

Roll two fair dice. What is the probability that the sum is at least 10?

#### Solution

**$1/6 \approx 0.1667$**

Sum 10: 3 ways, sum 11: 2 ways, sum 12: 1 way. $6/36 = 1/6$.

### probability-010 [easy]

You are dealt 5 cards from a standard 52-card deck. What is the probability that your hand contains no aces?

#### Solution

**$35673/54145 \approx 0.6588$**

Choose all 5 cards from the 48 non-aces:

$$\frac{\binom{48}{5}}{\binom{52}{5}} = \frac{1712304}{2598960} = \frac{35673}{54145}.$$

### probability-011 [easy]

You flip a fair coin until the first head appears. What is the probability that this takes an odd number of flips?

#### Solution

**$2/3 \approx 0.6667$**

Let $q$ be the answer. Either the first flip is heads (probability $1/2$), or the first two flips are tails and the game restarts with the same parity: $q = 1/2 + (1/4)q$, so $q = 2/3$.

### probability-012 [easy]

$X$ and $Y$ are independent and uniform on $[0, 1]$. What is $P(X + Y < 1/2)$?

#### Solution

**$1/8 = 0.125$**

The region $x + y < 1/2$ in the unit square is a right triangle with legs $1/2$, so its area is $(1/2)(1/2)(1/2) = 1/8$.

### probability-013 [easy]

Roll three fair dice. What is the probability that all three show different numbers?

#### Solution

**$5/9 \approx 0.5556$**

$\dfrac{6 \cdot 5 \cdot 4}{6^3} = \dfrac{120}{216} = \dfrac{5}{9}$.

### probability-014 [easy]

Four people are picked at random. Assuming each birth month is equally likely and independent, what is the probability that all four were born in different months?

#### Solution

**$55/96 \approx 0.5729$**

$\dfrac{12 \cdot 11 \cdot 10 \cdot 9}{12^4} = \dfrac{11880}{20736} = \dfrac{55}{96}$.

### probability-015 [easy]

What is the variance of a single roll of a fair six-sided die?

#### Solution

**$35/12 \approx 2.9167$**

$E[X^2] = 91/6$ and $E[X] = 7/2$, so $\text{Var}(X) = 91/6 - 49/4 = 35/12$.

### probability-016 [easy]

You pay \$1 to roll a fair die. If it shows a 6, you receive \$5 (and nothing otherwise). What is your expected profit per play?

#### Solution

**$-1/6 \approx -0.1667$ (dollars)**

Expected payout is $5 \cdot (1/6) = 5/6$. Subtract the \$1 cost: $5/6 - 1 = -1/6$. To break even the payout on a 6 would need to be \$6.

### probability-017 [easy]

Flip four fair coins. What is the probability of getting at least as many heads as tails?

#### Solution

**$11/16 = 0.6875$**

You need 2, 3, or 4 heads: $\binom{4}{2} + \binom{4}{3} + \binom{4}{4} = 6 + 4 + 1 = 11$ outcomes out of 16.

### probability-018 [easy]

A stick of length 1 is broken at a single uniformly random point. What is the expected length of the longer piece?

#### Solution

**$3/4 = 0.75$**

With break point $X$, the longer piece is $\max(X, 1 - X)$, which is uniform on $[1/2, 1]$. Its mean is $3/4$.

### probability-019 [easy]

Two points are chosen independently and uniformly on $[0, 1]$. What is the probability that they are within $1/3$ of each other?

#### Solution

**$5/9 \approx 0.5556$**

The complement $|X - Y| \ge 1/3$ is two corner triangles, each with legs $2/3$, total area $(2/3)^2 = 4/9$. So the answer is $1 - 4/9 = 5/9$.

### probability-020 [easy]

Roll four fair dice. What is the probability that the sum is exactly 14?

#### Solution

**$73/648 \approx 0.1127$**

Enumerating all $6^4 = 1296$ outcomes gives 146 with sum 14 (14 is the most likely sum, since the mean is also 14). $146/1296 = 73/648$.

### probability-021 [medium]

Flip a fair coin repeatedly. What is the expected number of flips until the pattern HTH first appears?

#### Solution

**$10 = 10.0$**

Track the longest matching prefix. With $E_0, E_1, E_2$ the expected remaining flips after matching "", "H", "HT":

- $E_0 = 1 + \tfrac12 E_1 + \tfrac12 E_0$
- $E_1 = 1 + \tfrac12 E_1 + \tfrac12 E_2$
- $E_2 = 1 + \tfrac12 \cdot 0 + \tfrac12 E_0$ (a T after HT resets)

Solving gives $E_0 = 10$. Compare HTT, which takes 8: HTH overlaps with itself, so failures cost more.

### probability-022 [medium]

Flip a fair coin repeatedly. Which appears first, HHT or HTT? Give the probability that HHT appears first.

#### Solution

**$2/3 \approx 0.6667$**

Both patterns need an H to start. From "H": if the next flip is H you have HH, and HHT is now guaranteed to arrive before HTT (any run of H's ends in HHT). If it's T you have "HT": next T gives HTT (lose), next H puts you back at "H". So $p = \tfrac12 \cdot 1 + \tfrac12 \cdot \tfrac12 p$, giving $p = 2/3$.

### probability-023 [medium]

A gambler starts with \$3 and bets \$1 at a time, winning each bet with probability 0.6. They stop on reaching \$7 or \$0. What is the probability they reach \$7?

#### Solution

**$1539/2059 \approx 0.7475$**

Gambler's ruin with $r = q/p = 2/3$:

$$P = \frac{1 - r^3}{1 - r^7} = \frac{19/27}{2059/2187} = \frac{1539}{2059}.$$

### probability-024 [medium]

Same setup as a fair game: start at \$3, bet \$1 per round at even odds with win probability $1/2$, stop at \$0 or \$7. What is the expected number of rounds played?

#### Solution

**$12 = 12.0$**

For a fair walk from $i$ with absorbing barriers at $0$ and $N$, the expected duration is $i(N - i) = 3 \cdot 4 = 12$. (Check: $D_i = 1 + \tfrac12 D_{i-1} + \tfrac12 D_{i+1}$ with $D_0 = D_N = 0$ is solved by $i(N-i)$.)

### probability-025 [medium]

You roll a fair die until every face has appeared at least once. What is the expected number of rolls?

#### Solution

**$147/10 = 14.7$**

After seeing $k$ distinct faces, the wait for a new one is geometric with success probability $(6-k)/6$. Summing:

$$\frac{6}{6} + \frac{6}{5} + \frac{6}{4} + \frac{6}{3} + \frac{6}{2} + \frac{6}{1} = 6 \cdot H_6 = \frac{147}{10}.$$

### probability-026 [medium]

You roll a fair die until you get two 6s in a row. What is the expected number of rolls?

#### Solution

**$42 = 42.0$**

Let $E_0$ be expected rolls from scratch and $E_1$ after a single 6.

- $E_0 = 1 + \tfrac16 E_1 + \tfrac56 E_0$
- $E_1 = 1 + \tfrac56 E_0$

The first gives $E_0 = 6 + E_1$; substituting, $E_0 = 7 + \tfrac56 E_0$, so $E_0 = 42$. In general, $p^{-1} + p^{-2} = 6 + 36$.

### probability-027 [medium]

A stick of length 1 is broken at two independent uniformly random points, giving three pieces. What is the expected length of the longest piece?

#### Solution

**$11/18 \approx 0.6111$**

For $n$ pieces from uniform spacings, the expected $k$-th smallest piece is $\frac{1}{n}\sum_{j=n-k+1}^{n} \frac{1}{j}$. For the longest of $n = 3$:

$$\frac{1}{3}\left(1 + \frac12 + \frac13\right) = \frac{1}{3} \cdot \frac{11}{6} = \frac{11}{18}.$$

(Monte Carlo confirms: about 0.611.)

### probability-028 [medium]

Draw four independent uniform numbers on $[0, 1]$. What is the expected value of their range (maximum minus minimum)?

#### Solution

**$3/5 = 0.6$**

For $n$ uniforms, $E[\max] = n/(n+1)$ and $E[\min] = 1/(n+1)$. With $n = 4$: $4/5 - 1/5 = 3/5$.

### probability-029 [medium]

A bag contains three coins: two fair and one with heads on both sides. You pick one at random and flip it twice, getting heads both times. What is the probability you picked the double-headed coin?

#### Solution

**$2/3 \approx 0.6667$**

$$P = \frac{\tfrac13 \cdot 1}{\tfrac13 \cdot 1 + \tfrac23 \cdot \tfrac14} = \frac{1/3}{1/2} = \frac{2}{3}.$$

### probability-030 [medium]

Flip a fair coin repeatedly. What is the probability that the third head occurs exactly on the fifth flip?

#### Solution

**$3/16 = 0.1875$**

Negative binomial: flip 5 must be heads, and the first 4 flips must contain exactly 2 heads. $\binom{4}{2}(1/2)^5 = 6/32 = 3/16$.

### probability-031 [medium]

You roll a fair die and are paid its face value in dollars. After seeing the first roll you may choose to reroll once, but then you must accept the second result. With optimal play, what is the game worth?

#### Solution

**$17/4 = 4.25$ (dollars)**

A reroll is worth $3.5$, so keep 4, 5, 6 and reroll 1, 2, 3:

$$\frac{3 \cdot 3.5 + 4 + 5 + 6}{6} = \frac{25.5}{6} = \frac{17}{4}.$$

### probability-032 [medium]

A standard deck is shuffled and you turn cards face up one at a time. What is the expected number of cards turned up to and including the first ace?

#### Solution

**$53/5 = 10.6$**

The 48 non-aces are split by the 4 aces into 5 gaps of equal expected size $48/5$. The first ace comes after the first gap: $48/5 + 1 = 53/5$.

### probability-033 [medium]

Flip a fair coin 10 times. A "run" is a maximal block of identical consecutive outcomes (e.g. HHTHH has 3 runs). What is the expected number of runs?

#### Solution

**$11/2 = 5.5$**

Runs $= 1 +$ (number of positions $i$ where flip $i+1$ differs from flip $i$). Each of the 9 adjacent pairs differs with probability $1/2$, so by linearity $E = 1 + 9/2 = 11/2$.

### probability-034 [medium]

$X$ and $Y$ are independent and uniform on $[0, 1]$. What is $P(XY < 1/2)$?

#### Solution

**$\dfrac{1 + \ln 2}{2} \approx 0.8466$**

For $x \le 1/2$ the condition always holds (area $1/2$). For $x > 1/2$ you need $y < 1/(2x)$:

$$\frac12 + \int_{1/2}^{1} \frac{1}{2x}\,dx = \frac12 + \frac{\ln 2}{2}.$$

### probability-035 [medium]

You roll a fair die repeatedly and keep a running total. What is the probability that the running total is ever exactly 10?

#### Solution

**$17492167/60466176 \approx 0.2893$**

Let $p_n$ be the probability of ever hitting $n$. Then $p_0 = 1$ and, conditioning on the last roll before hitting $n$,

$$p_n = \frac16 \sum_{k=1}^{6} p_{n-k} \quad (p_{m} = 0 \text{ for } m < 0).$$

Iterating up to $n = 10$ gives the fraction above. For large $n$, $p_n$ tends to $1/3.5 = 2/7 \approx 0.2857$.

### probability-036 [medium]

A family has two children. Each child is independently a boy or girl with probability $1/2$ and is equally likely to be born on any of the 7 days of the week. You learn that at least one of the children is a boy born on a weekend (Saturday or Sunday). What is the probability that both children are boys?

#### Solution

**$6/13 \approx 0.4615$**

Each child is a "weekend boy" with probability $1/7$, so $P(\text{at least one}) = 1 - (6/7)^2 = 13/49$. Both are boys and at least one is a weekend boy: $\tfrac14\left(1 - (5/7)^2\right) = 6/49$. Ratio: $6/13$. The extra detail pushes the answer from $1/3$ toward $1/2$.

### probability-037 [medium]

A game pays \$2 or costs you \$1, each with probability $1/2$. You play it 100 times independently. What are the expected total profit and its standard deviation, and what is the probability that you end with a net loss?

#### Solution

**Mean \$50, SD \$15; $P(\text{loss}) = \sum_{w=0}^{33} \binom{100}{w} 2^{-100} \approx 0.000437$**

Per play: mean $0.5$, variance $E[X^2] - 0.25 = 2.5 - 0.25 = 2.25$. Over 100 plays: mean 50, variance 225, SD 15. With $W$ wins, profit is $2W - (100 - W) = 3W - 100$, negative iff $W \le 33$. The exact binomial tail is about 0.000437 (a normal approximation, $3.3$ SDs below the mean, gives a similar order of magnitude).

### probability-038 [medium]

An urn starts with 1 red and 1 blue ball. Repeatedly draw a ball at random, then return it along with one extra ball of the same color. After 10 draws, what is the probability that exactly 5 of the draws were red?

#### Solution

**$1/11 \approx 0.0909$**

For this Pólya urn, any specific sequence with $k$ reds out of $n$ draws has probability $\frac{k!\,(n-k)!}{(n+1)!}$. Multiplying by $\binom{n}{k}$ gives $\frac{1}{n+1}$ for every $k$: the number of reds is uniform on $\{0, \dots, 10\}$.

### probability-039 [medium]

Ten balls are thrown independently and uniformly at random into 5 boxes. What is the expected number of empty boxes?

#### Solution

**$1048576/1953125 \approx 0.5369$**

A given box stays empty with probability $(4/5)^{10}$. By linearity over the 5 boxes: $5 \cdot (4/5)^{10} = 4^{10}/5^9$.

### probability-040 [medium]

Eight distinct numbers are placed in random order. A position is a "record" if its number is larger than every number before it (the first position always counts). What is the expected number of records?

#### Solution

**$761/280 \approx 2.7179$**

Position $k$ is a record iff it holds the largest of the first $k$ numbers, which has probability $1/k$. Summing: $H_8 = 1 + \tfrac12 + \dots + \tfrac18 = 761/280$.

### probability-041 [medium]

Roll two fair dice. Let $M$ be the larger number and $m$ the smaller. What is $E[M \cdot m]$?

#### Solution

**$49/4 = 12.25$**

$M \cdot m$ is always equal to the product of the two dice, and the dice are independent, so $E[Mm] = E[X]E[Y] = 3.5^2 = 49/4$. No need to compute the distributions of the max and min.

### probability-042 [medium]

Shuffle a standard deck and turn cards over until the first red card. What is the expected number of black cards turned over before it?

#### Solution

**$26/27 \approx 0.963$**

Each black card is equally likely to fall in any of the 27 gaps created by the 26 red cards, so it lands before the first red with probability $1/27$. By linearity: $26/27$.

### probability-043 [medium]

Two players take turns rolling a fair die, and the first to roll a 6 wins. What is the probability that the player who rolls first wins?

#### Solution

**$6/11 \approx 0.5455$**

Let $p$ be the first player's win probability. They win immediately with $1/6$; if both miss (probability $25/36$) the game restarts. $p = 1/6 + (25/36)p$, so $p = (1/6)/(11/36) = 6/11$.

### probability-044 [medium]

A coin's heads probability $p$ is itself unknown and drawn uniformly from $[0, 1]$. You flip it 3 times and get 3 heads. What is the probability the next flip is heads?

#### Solution

**$4/5 = 0.8$**

The posterior density is proportional to $p^3$. So

$$P(\text{H}) = \frac{\int_0^1 p^4\,dp}{\int_0^1 p^3\,dp} = \frac{1/5}{1/4} = \frac{4}{5},$$

which is Laplace's rule $(k+1)/(n+2)$.

### probability-045 [medium]

What is the probability that a random 5-card poker hand is a full house (three of one rank and two of another)?

#### Solution

**$6/4165 \approx 0.00144$**

Choose the triple rank and suits: $13 \binom{4}{3}$; then the pair rank and suits: $12 \binom{4}{2}$. That's $3744$ hands out of $\binom{52}{5} = 2598960$, which simplifies to $6/4165$.

### probability-046 [medium]

A two-state weather model: a sunny day is followed by a sunny day with probability 0.8, and a rainy day is followed by a sunny day with probability 0.4. (a) If today is sunny, what is the probability that it is sunny two days from now? (b) What is the long-run fraction of sunny days?

#### Solution

**(a) $18/25 = 0.72$; (b) $2/3 \approx 0.6667$**

(a) Sunny-sunny-sunny plus sunny-rainy-sunny: $0.8 \cdot 0.8 + 0.2 \cdot 0.4 = 0.72$.

(b) At stationarity the flows balance: $\pi_S \cdot 0.2 = \pi_R \cdot 0.4$, so $\pi_S = 2\pi_R$ and $\pi_S = 2/3$.

### probability-047 [hard]

Keep drawing independent uniform numbers on $[0, 1]$ until their running sum exceeds 2. What is the expected number of draws?

#### Solution

**$e^2 - e \approx 4.6708$**

Let $m(t)$ be the expected number of draws to exceed $t$. For $0 \le t \le 1$, $m(t) = e^t$ (the classic result, giving $e$ at $t = 1$). For $1 \le t \le 2$, conditioning on the first draw gives $m'(t) = m(t) - m(t-1)$, so $m'(t) = m(t) - e^{t-1}$ with $m(1) = e$. The solution is $m(t) = e^t - (t-1)e^{t-1}$, so $m(2) = e^2 - e$. (Monte Carlo: about 4.671.)

### probability-048 [hard]

You roll a fair die and may stop and take the face value in dollars, or roll again. You may roll at most three times in total, and you must accept the third roll if you get that far. What is the value of the game under optimal play, and what is the strategy?

#### Solution

**$14/3 \approx 4.667$ (dollars)**

Work backward. With one roll left the value is $3.5$. With two rolls left, keep 4 or more: value $17/4 = 4.25$. With three rolls left, keep only a 5 or 6 (since $4 < 4.25$):

$$\frac{5 + 6 + 4 \cdot 4.25}{6} = \frac{28}{6} = \frac{14}{3}.$$

Strategy: on roll 1 keep 5 or 6; on roll 2 keep 4, 5, 6; take roll 3.

### probability-049 [hard]

You play a push-your-luck dice game. Each roll of a fair die either adds its face value to your pot (on a 1 through 5) or, on a 6, wipes out your pot and ends the game with nothing. Before any roll you may stop and bank your pot. What stopping rule maximizes your expected payout, and what is the game worth?

#### Solution

**Stop once the pot is 15 or more; value $\approx 6.154$ (exactly $2893395172951/470184984576$)**

Rolling again from pot $t$ changes the expectation by $\frac16(1+2+3+4+5) - \frac16 t = \frac{15 - t}{6}$, so rolling is favorable exactly when $t < 15$ (indifferent at 15). A backward dynamic program over pot sizes confirms the one-step rule is optimal and gives $V(0) \approx 6.1537$. Note the value is much smaller than 15: you often bust on the way.

### probability-050 [hard]

A trader starts with 10 units of capital and makes a sequence of 1-unit bets, each won with probability 0.45 and lost otherwise. They stop at 20 units or at 0. What is the probability of reaching 20?

#### Solution

**$\dfrac{9^{10}}{9^{10} + 11^{10}} = 3486784401/29424209002 \approx 0.1185$**

Gambler's ruin with $r = q/p = 11/9$:

$$P = \frac{1 - r^{10}}{1 - r^{20}} = \frac{1}{1 + r^{10}} = \frac{9^{10}}{9^{10} + 11^{10}}.$$

A 5-point edge against you turns a coin flip (0.5 for a fair game) into roughly 1 in 8.

### probability-051 [hard]

In the same setup (start at 10, win probability 0.45 per 1-unit bet, stop at 0 or 20), what is the expected number of bets placed?

#### Solution

**$1122532010000/14712104501 \approx 76.30$**

For $p \ne q$ the expected duration from $i$ with target $N$ is

$$D_i = \frac{i}{q - p} - \frac{N}{q - p} \cdot P(\text{reach } N) = \frac{10}{0.1} - \frac{20}{0.1}(0.1185) \approx 76.30.$$

Compare 100 bets for the fair game ($i(N-i)$): the drift ends the game faster. (Monte Carlo: about 76.4.)

### probability-052 [hard]

Flip a fair coin repeatedly. What is the expected number of flips until both the pattern HH and the pattern TT have appeared (not necessarily in that order)?

#### Solution

**$9 = 9.0$**

After the first flip, the sequence alternates until the first doubled pair (HH or TT). Every flip after the first repeats the previous one with probability $1/2$, so the first doubled pair arrives after $1 + 2 = 3$ flips on average. By symmetry say it was HH, so the last flip is H and you still need TT. Let $E_H$ and $E_T$ be the expected remaining flips to TT given the last flip:

- $E_H = 1 + \tfrac12 E_H + \tfrac12 E_T$
- $E_T = 1 + \tfrac12 E_H$

Solving gives $E_H = 6$. Total $3 + 6 = 9$.

### probability-053 [hard]

Alice flips 11 fair coins and Bob flips 10 fair coins. What is the probability that Alice gets strictly more heads than Bob?

#### Solution

**$1/2 = 0.5$**

Set aside Alice's last coin. After 10 coins each, either Alice leads ($P = a$), Bob leads (also $a$, by symmetry), or they tie ($1 - 2a$). Alice ends strictly ahead if she already led, or they tied and her last coin is heads: $a + \tfrac12(1 - 2a) = \tfrac12$. (Exact enumeration of all $2^{21}$ outcomes confirms.)

### probability-054 [hard]

A roulette wheel has 37 slots; a bet on red wins even money with probability $18/37$. A player uses a doubling strategy with a \$63 bankroll: bet \$1, and after each loss double the bet (1, 2, 4, 8, 16, 32), stopping at the first win. Six straight losses wipe out the bankroll. What is the probability of ruin, and the expected profit of one session?

#### Solution

**Ruin: $(19/37)^6 \approx 0.01834$; expected profit $\approx -0.1735$ dollars (exactly $-445209975/2565726409$)**

Any win before the bankroll runs out nets exactly \$1. So

$$E = 1 \cdot \left(1 - (19/37)^6\right) - 63 \cdot (19/37)^6 = 1 - 64\,(19/37)^6 \approx -0.1735.$$

The strategy converts many small wins into rare large losses; it cannot change the sign of the edge. With a fair coin ($p = 1/2$) the same formula gives exactly 0.

### probability-055 [hard]

A bug sits at one corner of a cube and walks along edges. At each step it moves to one of the three adjacent corners uniformly at random. What is the expected number of steps to reach the diagonally opposite corner for the first time?

#### Solution

**$10 = 10.0$**

Group corners by distance to the target: 3 (start), 2, 1, 0.

- $E_3 = 1 + E_2$
- $E_2 = 1 + \tfrac13 E_3 + \tfrac23 E_1$
- $E_1 = 1 + \tfrac23 E_2$ (one of three neighbors is the target)

Substituting: $E_2 = 1 + \tfrac13(1 + E_2) + \tfrac23(1 + \tfrac23 E_2)$ gives $E_2 = 9$, so $E_3 = 10$.

### probability-056 [hard]

A company's true value to its current owner is $V$, uniform on $[0, 1]$ (in millions), known only to the owner. If you acquire it, your management makes it worth $1.5V$ to you. You make a single take-it-or-leave-it offer $b$; the owner accepts if and only if $b \ge V$. What offer maximizes your expected profit, and what is that profit?

#### Solution

**Offer $0$; every positive offer has expected profit $-b^2/4 < 0$**

For $0 < b \le 1$, the owner accepts when $V \le b$, and then $V$ is uniform on $[0, b]$ with mean $b/2$, worth $0.75b$ to you. So

$$E[\text{profit}] = \int_0^b (1.5v - b)\,dv = 0.75b^2 - b^2 = -\frac{b^2}{4}.$$

This is adverse selection: acceptance tells you the company is worth little.

### probability-057 [hard]

Roll a fair die repeatedly as long as each roll is strictly greater than the previous one. The game ends on the first roll that is not strictly greater (that roll counts). What is the expected total number of rolls?

#### Solution

**$(7/6)^6 = 117649/46656 \approx 2.5216$**

Use $E[N] = \sum_{k \ge 0} P(N > k)$. $N > k$ means the first $k$ rolls are strictly increasing, which happens for $\binom{6}{k}$ of the $6^k$ sequences (choose the set; only one ordering works). So

$$E[N] = \sum_{k=0}^{6} \binom{6}{k} \left(\frac16\right)^k = \left(1 + \frac16\right)^6$$

by the binomial theorem.

### probability-058 [hard]

Roll a pair of dice repeatedly. What is the probability that a sum of 7 appears before both a sum of 6 and a sum of 8 have appeared?

#### Solution

**$63/88 \approx 0.7159$**

Only sums 6, 7, 8 matter, with weights 5, 6, 5 (out of 36). First relevant roll: a 7 (probability $6/16$) wins. Otherwise (probability $10/16$) you've seen one of 6 or 8 and now need the other (weight 5) before a 7 (weight 6); the 7 wins that race with probability $6/11$. So

$$P = \frac{6}{16} + \frac{10}{16} \cdot \frac{6}{11} = \frac{66 + 60}{176} = \frac{63}{88}.$$

### probability-059 [hard]

In craps, you win immediately if the first roll of two dice totals 7 or 11 and lose on 2, 3, or 12. Any other total becomes your "point"; you then roll until you hit the point again (win) or roll a 7 (lose). What is the probability of winning?

#### Solution

**$244/495 \approx 0.4929$**

Immediate win: $8/36$. For a point with $w$ ways to roll (3 for 4 or 10, 4 for 5 or 9, 5 for 6 or 8), you win with probability $w/(w + 6)$:

$$\frac{8}{36} + 2\left[\frac{3}{36} \cdot \frac{3}{9} + \frac{4}{36} \cdot \frac{4}{10} + \frac{5}{36} \cdot \frac{5}{11}\right] = \frac{244}{495}.$$

The house edge is $1 - 2 \cdot 244/495 \approx 1.41$ cents per dollar.

### probability-060 [hard]

An urn contains 3 red and 7 blue balls. You draw without replacement until all 3 red balls have been drawn. What is the expected number of draws?

#### Solution

**$33/4 = 8.25$**

The answer is the expected position of the last red ball in a random ordering of 10 balls, i.e. the maximum of 3 positions chosen uniformly from $\{1, \dots, 10\}$. The expected maximum of $k$ positions from $n$ is $k(n+1)/(k+1) = 3 \cdot 11/4 = 33/4$. Equivalently, the 7 blue balls fall into 4 gaps with $7/4$ each on average, and only the gap after the last red goes undrawn: $10 - 7/4 = 33/4$.
