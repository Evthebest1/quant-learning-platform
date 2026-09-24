---
title: "How to Learn the Math You Missed"
topic_tag: "career"
---

Almost everyone who gets serious about quant finance discovers holes in their math. Maybe your school skipped linear algebra. Maybe you did calculus but never understood why any of it worked. Maybe probability was a single chapter you crammed for a test. The good news is that the math quant work actually relies on is a finite, well-mapped set of topics, and an adult learner with a plan can close the gaps far faster than a school curriculum would suggest. The bad news is that most people approach it badly: they buy a thick textbook, start at page one, and quit by chapter three. Here is a better way.

## Start from what you need, not from the beginning

A textbook is written for someone who needs everything in order. You do not. You need the specific tools that quant work uses, plus whatever prerequisites those tools depend on. So work backwards.

The core toolkit for most quant roles is:

- **Probability:** random variables, expectation, variance, conditional probability, common distributions, the law of large numbers and the central limit theorem.
- **Statistics:** estimation, confidence intervals, hypothesis testing, and above all linear regression and its failure modes.
- **Linear algebra:** vectors, matrices, matrix multiplication, solving linear systems, eigenvalues and eigenvectors, covariance matrices.
- **Calculus:** derivatives, integrals, Taylor expansions, optimisation, and partial derivatives in several variables.

Later, depending on the role, you add stochastic processes, time series and optimisation. Stage 1 of this platform covers the core, and Stage 3 builds the next layer. Use that structure as your map.

When you hit something you do not understand, trace its prerequisites one step back, learn that, and return. This "just-in-time" approach keeps you motivated because every piece of math you learn has an immediate use.

## Understanding beats coverage

The biggest trap is confusing "I read the chapter" with "I can use this". Math is not learned by reading. It is learned by doing problems, getting them wrong, and figuring out why.

A useful test for any concept: can you explain it to a friend without notes, give a simple numerical example, and say when it applies and when it does not? If you can explain what variance measures, compute it for a fair die, and explain why adding two independent random variables adds their variances but adding two correlated ones does not, you understand variance. If you can only recite a formula, you do not yet.

This is also why interviewers can tell the difference so quickly. A candidate who understands expectation can solve unfamiliar problems with it. A candidate who memorised formulas freezes when the problem looks different.

## A practical routine

Here is a routine that works for self-taught learners:

1. **Get the intuition first.** Before the formal definition, find a picture, a simple example or a short video that shows what the idea is for. Do not skip this; it is what makes the formal version stick.
2. **Read the formal version carefully.** Slowly. Rewrite key definitions in your own words.
3. **Work examples by hand.** Not just read them. Cover the solution and try first.
4. **Do problems until they feel easy.** Then do a few harder ones.
5. **Implement it in code.** Simulate the central limit theorem. Compute eigenvalues of a covariance matrix and check them against a library. Code is an excellent lie detector for your understanding: if you cannot implement it, you do not understand it yet.
6. **Revisit after a few days.** Spaced review is what moves knowledge into long-term memory.

The code step deserves emphasis. For someone learning quant finance, Python is not a separate subject from math; it is a way to check and deepen the math. Simulating a random walk or a Monte Carlo estimate makes abstract results concrete, and it builds the programming skills you will need anyway.

## Deal with the emotional side

Adults returning to math often carry baggage: a teacher who made them feel slow, a bad grade that became a story about "not being a math person". That story is almost always false. Math ability is built by accumulated practice, and people who seem naturally good usually just started earlier or practised more.

Expect confusion. Being stuck is not evidence that you cannot do it; it is what learning math feels like, for everyone. When stuck, try these in order: reread the definition, work a smaller example, draw a picture, step away for a few hours, then look for a different explanation of the same idea. Different authors explain the same concept in very different ways, and sometimes the second or third explanation is the one that clicks.

## Use the right resources at the right level

Match material to your current level. A rigorous proof-based textbook is great once you have intuition and useless before. A visual, intuitive series is great at the start and insufficient once you need to solve real problems. A reasonable progression for any topic is: intuitive introduction, then a standard undergraduate text with exercises, then applied material that uses the topic in finance or data science.

Avoid the trap of endlessly collecting resources. Pick one main source per topic, finish it, and only add a second one to fill specific gaps.

## Measure progress honestly

Every few weeks, test yourself with problems you have not seen, under time pressure, without notes. The problem sets at the end of each lesson on this platform are designed for this. Track what you get wrong and why: a gap in understanding, a careless error, or a problem type you have never seen. Each needs a different fix.

## Takeaways

- Work backwards from the tools quant work actually uses, filling prerequisites just in time.
- Understanding means you can explain it, give an example, and know when it applies.
- Intuition first, then formal definitions, then hand-worked problems, then code.
- Being stuck is normal; change your angle of attack rather than concluding you cannot do it.
- One main resource per topic; test yourself regularly on unseen problems.
