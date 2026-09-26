---
title: "Probability Foundations: Sample Spaces, Events, and Axioms"
order: 1
est_minutes: 25
---

## Theory

Every model you'll ever build on a trading desk — a volatility surface, a fill-probability estimate, a risk limit — is a probability statement wearing a disguise. Before we can disguise anything, we need the bare skeleton: what a probability actually *is*, formally, and what rules it's forced to obey. This sounds pedantic. It isn't. Half the "intuitive" probability mistakes that blow up desks (miscounting outcomes, double-counting overlapping events, confusing "and" with "or") trace back to skipping this chapter. We'll build the whole framework one small piece at a time, starting from a single coin flip and ending at the exact rules a trading desk's risk numbers have to obey.

**Step 1: Start with an experiment.** Anything with an uncertain outcome counts — a coin flip, tomorrow's close-to-close return on SPY, whether a given limit order fills in the next second. Before you can say anything mathematical about uncertainty, you first need to nail down, in plain words, exactly what the "menu" of possible outcomes is. That menu has a name.

**Step 2: The sample space.** The **sample space**, denoted $\Omega$ (the Greek letter omega), is simply the set of every possible outcome of the experiment. Take the simplest possible case: flip one coin. There are two possible outcomes, heads or tails, so $\Omega = \{H, T\}$. Roll a die, and $\Omega = \{1,2,3,4,5,6\}$ — six possible outcomes, nothing more exotic than that. Now scale up to something a trading desk actually cares about: a stock's daily return. Here $\Omega$ is (in a continuous model) the entire real number line, or in practice some bounded range once you account for circuit breakers — but the idea is identical to the coin flip, just with infinitely many possible outcomes instead of two.

Why insist on writing this down explicitly, even for something as trivial as a coin? Because two properties have to hold, and it's astonishingly easy to violate them without noticing:

- **Exhaustive**: every possible outcome has to be somewhere in $\Omega$. Leave one out, and you've built a model that literally cannot describe part of reality.
- **Mutually exclusive**: exactly one outcome happens per trial — the elements of $\Omega$ can't overlap.

Here's what goes wrong if you skip this check. A common desk mistake is defining $\Omega$ for "market direction tomorrow" as $\{\text{up}, \text{down}\}$ and forgetting "unchanged." That's a fine simplification if all you need is a coarse directional model — but it's fatal if you're pricing a binary option that pays out specifically on "up," because now your sample space silently excludes a real possible outcome, and every probability you compute from it is quietly wrong.

**Step 3: Events.** Once you have a sample space, you can start asking questions about it — "did the die come up even?", "did the stock close up more than 2%?" Each such question corresponds to a subset of $\Omega$: the collection of outcomes for which the answer is "yes." That subset is called an **event**. Rolling an even number, for the die example above, is the event $E = \{2,4,6\}$, a subset of $\Omega = \{1,...,6\}$. "The stock closes up more than 2%" is an event carved out of the continuous sample space of returns — a whole interval of the real line, rather than a handful of discrete points.

Because events are just sets, everything you already know about combining sets carries over directly to combining probabilistic statements: union ($\cup$, meaning "or"), intersection ($\cap$, meaning "and"), and complement (written ${}^c$, meaning "not"). Concretely: if $A$ is "roll is even" and $B$ is "roll is at least 4," then $A \cup B$ is "roll is even OR at least 4," $A \cap B$ is "roll is even AND at least 4," and $A^c$ is "roll is not even." Nothing new is being invented here — this is ordinary set logic, just relabeled for probability.

**Step 4: The axioms — the legal rules a probability has to obey.** Now we can finally ask: what makes a number $P(E)$ a *valid* probability for an event $E$? Before stating this formally, build the intuition with a plain example. If a fair coin has $P(H) = 0.5$, that number has to behave sensibly: it can't be negative (a "-20% chance" is meaningless), the probability of *something* happening has to be 100%, and if you break "something happens" into non-overlapping pieces, their probabilities have to add up correctly. Kolmogorov's three axioms are exactly this intuition, made precise. A function $P$ mapping events to numbers is a valid probability measure if and only if it satisfies all three, one at a time:

1. **Non-negativity**: $P(E) \geq 0$ for every event $E$. (No probability is ever negative.)
2. **Normalization**: $P(\Omega) = 1$. Something in the sample space happens, with certainty — probability 1 is the mathematical way of saying "guaranteed."
3. **Countable additivity**: for any sequence of *mutually exclusive* events $E_1, E_2, \ldots$ (no overlap between any of them), the probability of "at least one of these happens" is just the sum of their individual probabilities: $$P\left(\bigcup_{i} E_i\right) = \sum_i P(E_i).$$

That's the entire legal foundation. Everything else — every formula you'll ever use in this course — is a theorem you can derive from these three rules, not a new assumption you have to take on faith.

**Step 5: Your first derived rule — the complement.** Watch how axioms 2 and 3 combine to hand you something new. Take any event $E$ and its complement $E^c$ ("not $E$"). These two events are mutually exclusive (an outcome can't both be in $E$ and not in $E$) and exhaustive (together they cover all of $\Omega$). Axiom 3 then says $P(E) + P(E^c) = P(\Omega)$, and axiom 2 says the right-hand side is exactly 1. Rearranging: $$P(E^c) = 1 - P(E).$$ This is the **complement rule**, and it's not a separate axiom — it's a direct, two-line consequence of the ones you already have.

**Step 6: A trickier derived rule — combining overlapping events.** Axiom 3 only applies cleanly when events don't overlap. But what if you want $P(A \cup B)$ when $A$ and $B$ *do* overlap? Naively adding $P(A) + P(B)$ double-counts the overlap, so you have to subtract it back out once. Formalized, this is the **addition rule**: $$P(A \cup B) = P(A) + P(B) - P(A \cap B).$$

![Two overlapping circles for events A and B, with the overlap region P(A∩B)=0.2 shared between them](/diagrams/stage-1/probability-and-distributions/01-addition-rule-venn.svg)

With $P(A)=P(B)=0.5$ and $P(A\cap B)=0.2$, the shaded overlap is exactly the piece that gets counted once in $A$ and once again in $B$ — subtract it out once and you get $P(A\cup B)=0.8$, not the naive $1.0$.

**Why traders care about getting this exactly right.** Every risk model, every P&L distribution, every "probability of touching this level" number a desk quotes is only as trustworthy as the sample space and event definitions underneath it. When a quant says "there's a 15% chance we breach the stop before expiry," that number is meaningless unless the sample space (all possible price paths), the event (the subset of paths that touch the stop), and the measure $P$ (which probability model — real-world or risk-neutral, historical or implied) have all been specified precisely. Sloppy event definitions are how people end up with probabilities that don't sum to one, or "probabilities" above 1 or below 0 — a dead giveaway that someone violated an axiom without noticing.

There's also a subtler, very desk-relevant point buried in axiom 3: **additivity only holds for mutually exclusive events.** A classic trading error is treating correlated risk events as if they were independent additive slices — for example, assuming the probability of "credit spreads widen" plus the probability of "equity vol spikes" gives you the probability of "a risk-off event," when in reality these events overlap heavily (they tend to happen together). Skipping Step 6's subtraction is exactly the mistake the addition rule exists to prevent, and it's a mistake that shows up in real risk reports, not just homework.

**One last, important distinction.** Notice that nothing in the axioms tells you where the numbers $P(E)$ actually come from. The axioms are consistency rules, not a recipe for assigning probabilities to "Fed cuts 50bp in December" or "this stock reports earnings above consensus." That assignment — from historical frequency, from a model, from subjective judgment, from market-implied prices — is a modeling choice layered on top of this mathematical scaffolding. Keeping that separation in your head (axioms = grammar, probability assignment = the sentence you choose to say) will save you from a lot of confused arguments about "true" probabilities later in this course, especially once we get to risk-neutral pricing.

## Examples

**Example 1 — Counting outcomes correctly.**
A fair six-sided die is rolled once. Let $A$ = "roll is even" = $\{2,4,6\}$ and $B$ = "roll is at least 4" = $\{4,5,6\}$. Find $P(A \cup B)$.

Setup: $\Omega = \{1,...,6\}$, each outcome has probability $1/6$ by symmetry (this itself is a modeling assumption, not an axiom).
$P(A) = 3/6$, $P(B) = 3/6$. $A \cap B = \{4,6\}$, so $P(A \cap B) = 2/6$.
$$P(A \cup B) = P(A) + P(B) - P(A\cap B) = \tfrac{3}{6} + \tfrac{3}{6} - \tfrac{2}{6} = \tfrac{4}{6} = \tfrac{2}{3}.$$
*Why this matters on a desk*: this is the exact same arithmetic you use when combining overlapping risk scenarios — add the pieces, then subtract back the double-counted overlap.

**Example 2 — Defining the sample space for a trading event.**
A market maker is quoting a two-sided market. In the next minute, define the event space for "which side gets hit": $\Omega = \{\text{bid hit}, \text{offer hit}, \text{neither hit}, \text{both hit}\}$. Suppose historical data gives $P(\text{bid hit}) = 0.35$, $P(\text{offer hit}) = 0.35$, $P(\text{both hit}) = 0.05$. What's $P(\text{at least one side hit})$?

Let $A$ = bid hit, $B$ = offer hit. $P(A \cup B) = 0.35 + 0.35 - 0.05 = 0.65$, so $P(\text{neither}) = 1 - 0.65 = 0.35$.
*Why this matters on a desk*: correctly accounting for "both hit" (you get run over on both sides — happens more than you'd think in fast markets) keeps your inventory model from underestimating how often you get two-way flow simultaneously.

**Example 3 — Complement rule for tail risk.**
A risk model says the probability that a portfolio's daily loss stays within its VaR limit is 0.99. What's the probability of a VaR breach on any given day, and over a 250-day trading year, what's the *expected* number of breach days (not yet the probability of a specific count — that needs Example material from Lesson 5)?

$P(\text{breach}) = 1 - 0.99 = 0.01$ by the complement rule. Over 250 independent days, expected breaches $= 250 \times 0.01 = 2.5$ days.
*Why this matters on a desk*: this is precisely how VaR model "backtesting" works — regulators and risk managers count actual breach days against this baseline to judge if your model is honest.

## Problems

**Problem 1.** A trading strategy is classified each day into exactly one of: "win," "loss," "flat." Over a long history, $P(\text{win}) = 0.45$, $P(\text{loss}) = 0.40$. What is $P(\text{flat})$, and what is $P(\text{not a loss})$?

**Problem 2.** Let $A$ = "stock A closes up" and $B$ = "stock B closes up" on a given day, with $P(A) = 0.55$, $P(B) = 0.50$, and $P(A \cap B) = 0.35$. Find $P(A \cup B)$ and $P(\text{neither closes up})$.

**Problem 3.** Explain, using the axioms, why it is impossible for a valid probability measure to assign $P(A) = 0.7$ and $P(A^c) = 0.4$ to complementary events $A$ and $A^c$.

**Problem 4.** A risk desk defines three events on daily portfolio P&L: $L$ = "loss exceeds 1M," $M$ = "loss exceeds 5M," $S$ = "loss exceeds 10M." Note that $S \subset M \subset L$. If $P(L) = 0.08$, $P(M) = 0.02$, $P(S) = 0.004$, find $P(1M < \text{loss} \le 5M)$ and $P(5M < \text{loss} \le 10M)$.

**Problem 5 (brainteaser).** Three traders, Alice, Bob, and Carol, each independently guess whether tomorrow's close will be higher or lower than today's (no "unchanged" allowed in their model, though the real market allows it). Carefully define a sample space $\Omega$ for the triple of guesses, state how many elements it has, and identify the event "at least two of the three guess 'higher'" as a subset of $\Omega$, listing its elements.

**Problem 6 (finance-flavored, harder).** A quant claims: "There's a 60% chance the Fed cuts rates this meeting, a 55% chance the S&P closes higher this week, and a 25% chance neither happens." Using only the axioms and the addition rule, determine whether these three numbers are logically consistent with each other, and if not, explain precisely which axiom or rule is violated.

## Solutions

**Solution 1.**
"Win," "loss," "flat" are mutually exclusive and exhaustive (they partition $\Omega$), so by axiom 3, $P(\text{win}) + P(\text{loss}) + P(\text{flat}) = 1$.
$0.45 + 0.40 + P(\text{flat}) = 1 \Rightarrow P(\text{flat}) = 0.15$.
\$P(\text{not a loss}) = 1 - P(\text{loss}) = 1 - 0.40 = 0.60\$ (this also equals win + flat = 0.45 + 0.15, a good consistency check).

**Solution 2.**
$P(A \cup B) = P(A) + P(B) - P(A \cap B) = 0.55 + 0.50 - 0.35 = 0.70$.
"Neither closes up" is the complement of $A \cup B$: $P(\text{neither}) = 1 - 0.70 = 0.30$.

**Solution 3.**
By axiom 3 applied to the partition $\{A, A^c\}$ of $\Omega$: $P(A) + P(A^c) = P(\Omega) = 1$ (axiom 2). If $P(A) = 0.7$, consistency forces $P(A^c) = 0.3$, not $0.4$. Assigning $0.4$ would give $P(A) + P(A^c) = 1.1 \ne 1$, directly violating the normalization axiom. No valid probability measure can produce this pair.

**Solution 4.**
Since $S \subset M \subset L$, the events "loss in $(1M, 5M]$" equals $M^c \cap L$ (in $L$ but not in $M$), and by the subset relationship, $P(M^c \cap L) = P(L) - P(M)$ (this is a direct consequence of additivity applied to the partition of $L$ into $M$ and $L \setminus M$).
$P(1M < \text{loss} \le 5M) = P(L) - P(M) = 0.08 - 0.02 = 0.06$.
$P(5M < \text{loss} \le 10M) = P(M) - P(S) = 0.02 - 0.004 = 0.016$.
(And as a bonus consistency check, $P(\text{loss} > 10M) = P(S) = 0.004$, and all four disjoint pieces — under 1M, the two middle bands, and over \$10M — must sum to 1.)

**Solution 5.**
Each trader guesses "higher" (H) or "lower" (L), so $\Omega$ is the set of ordered triples over $\{H,L\}$: $\Omega = \{HHH, HHL, HLH, HLL, LHH, LHL, LLH, LLL\}$, giving $|\Omega| = 2^3 = 8$ elements, consistent with the multiplication principle for three independent binary choices.
"At least two guess higher" means 2 or 3 H's in the triple: $\{HHH, HHL, HLH, LHH\}$ — 4 elements out of 8.

**Solution 6.**
Let $A$ = "Fed cuts," $B$ = "S&P closes higher this week," with $P(A) = 0.60$, $P(B) = 0.55$, and $P(\text{neither}) = P((A\cup B)^c) = 0.25$, so $P(A \cup B) = 1 - 0.25 = 0.75$.
Check against the addition rule: $P(A \cup B) = P(A) + P(B) - P(A \cap B) \Rightarrow 0.75 = 0.60 + 0.55 - P(A \cap B) \Rightarrow P(A \cap B) = 0.40$.
This is logically consistent as long as $0.40$ is itself a valid probability (it is: between 0 and 1, and it doesn't exceed either $P(A) = 0.60$ or $P(B) = 0.55$, since an intersection can never be more probable than either individual event — a set can't be "more contained" than the smaller of the two sets containing it). So the three numbers *are* consistent; the exercise is to verify by solving for the implied overlap and checking it against these bounds, rather than assuming inconsistency without doing the algebra. If the quant had instead claimed $P(\text{neither}) = 0.05$, forcing $P(A\cap B) = 0.20 - $ still fine — but had they claimed numbers forcing $P(A \cap B) > \min(P(A), P(B))$ or $P(A\cap B) < 0$, *that* would violate probability's monotonicity property (itself derivable from the axioms), and you'd know immediately one of the three headline numbers was wrong.
