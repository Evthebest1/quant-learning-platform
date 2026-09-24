---
title: "Reinforcement Learning for Execution: Promise vs Reality"
topic_tag: "ai-ml"
---

Reinforcement learning (RL) produced some of the most striking AI results of the past decade: agents that beat world champions at board games and video games by playing millions of rounds against themselves. It is natural to ask whether the same approach could learn to trade. The honest answer is that RL has a narrow but real role in one part of trading, execution, and a much weaker case almost everywhere else. This article explains why, and what the gap between promise and reality looks like.

## What reinforcement learning does

In RL, an agent observes a state, takes an action, receives a reward, and moves to a new state. Over many episodes it learns a policy, a rule for choosing actions, that maximizes total reward. Unlike supervised learning, nobody tells the agent the right answer at each step; it has to discover which sequences of actions lead to good outcomes.

Games are ideal for this because:

- The rules are fixed and known.
- A simulator can generate unlimited experience for free.
- The reward is unambiguous (win or lose).
- The agent's actions do not change the rules of the game.

Markets fail every one of these conditions to some degree. That is the core of the problem.

## Why execution is the most promising use

Execution is the task of buying or selling a given quantity over some period at the best possible price. The decision of what to trade has already been made; the question is how.

Suppose you need to buy 100,000 shares. The price when you received the order, the arrival price, is 50.00. If your average fill price is 50.06, you paid 6 cents per share more than arrival, which is 12 basis points or \$6,000 in total. This gap is called implementation shortfall, and minimizing it is the execution problem. The "Execution Algorithms" lessons cover the classic approaches.

Execution suits RL better than alpha prediction for several reasons:

- **The objective is clear.** Minimize shortfall, perhaps with a penalty for risk or for not finishing.
- **The horizon is short.** Minutes to hours, so you get many episodes of experience.
- **The state is rich and informative.** Order book depth, spread, recent trades, time remaining, and quantity remaining all carry real information about the cost of trading now versus later.
- **There is a strong baseline.** Schedules like TWAP (spread evenly over time) or VWAP (follow typical volume patterns) give a benchmark to beat, and even small improvements on large volumes are valuable.

An RL agent might learn, for example, to trade more aggressively when the spread is tight and depth is high on the opposite side, and to wait when the book is thin. These are sensible behaviors that a rules-based algorithm can also encode, but RL can potentially tune them across many conditions at once.

## The simulator problem

The biggest obstacle is that RL needs a simulator, and building a realistic market simulator is extremely hard.

The simplest approach replays historical order book data and lets the agent trade against it. But historical data shows what happened without your orders. If your agent places a large buy order, real sellers would react: some would pull their offers, others would raise prices, and high-frequency participants might detect your activity. A replay cannot capture any of that. The agent learns in a world where its trades have no market impact, and then it meets the real world where they do.

More sophisticated simulators model other participants as agents, or add statistical models of impact. These help, but every modelling assumption is something the RL agent can exploit. RL is very good at finding loopholes. If the simulator underestimates impact in some situation, the agent will learn to trade heavily in exactly that situation, and the strategy will fail live.

This is sometimes called the sim-to-real gap. In robotics, engineers can at least rely on physics being the same in simulation and reality. In markets, the "physics" is other people, and they are not in your simulator.

## Other practical problems

**Noisy rewards.** Execution cost on any single order is dominated by random price moves during the execution window. An agent that made a good decision can see a bad outcome and vice versa. It takes a very large number of episodes to separate policy quality from luck.

**Non-stationarity.** Market microstructure changes with volatility regimes, tick-size rules, and the behavior of other algorithms. A policy trained on last year's data may be tuned to conditions that no longer exist.

**Safety constraints.** A game-playing agent can explore wild strategies during training. An execution agent exploring in live markets costs real money and can create real disruption. Most exploration must happen in simulation, which brings back the simulator problem.

**Explainability and oversight.** Trading desks and regulators want to understand why an algorithm behaved as it did, especially if something goes wrong. A deep RL policy is hard to audit.

## Why RL for alpha is even harder

Using RL to decide what to trade, not just how, compounds every problem above. The reward signal (portfolio returns) is far noisier than execution cost, horizons are longer so there are fewer independent episodes, and you still cannot simulate how the market would respond to your strategy. Most claimed successes of RL trading agents in backtests reflect overfitting to one historical path. When you see one, ask: how many episodes of genuinely independent data did it train on, and how was the simulator validated?

## Where reality lands

In practice, RL tends to show up in execution as a component rather than a replacement: tuning parameters of an existing algorithm, choosing among a small set of well-understood tactics (post passively, cross the spread, wait), or deciding order placement within a larger schedule that a traditional model sets. Constraining the action space this way limits how much damage a flawed simulator can do and keeps the system explainable.

The improvements are typically measured in a few basis points of cost. That may sound small, but on large trading volumes, a few basis points is a meaningful amount of money. It is also a much more believable claim than an RL agent that learned to beat the market.

## Takeaways

- RL learns policies from trial and error; it excels when a perfect, cheap simulator exists.
- Execution is the most promising trading application: clear objective, short horizons, strong baselines.
- Replay-based simulators ignore your own market impact, and agents exploit simulator flaws.
- Noisy rewards, changing microstructure, and safety constraints limit what RL can learn.
- Realistic gains are a few basis points of execution cost, usually from RL tuning a constrained, explainable system.
