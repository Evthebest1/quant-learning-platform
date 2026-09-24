---
title: "What Quant Interviewers Are Really Testing"
topic_tag: "career"
---

Most people prepare for quant interviews as if they were exams: memorise the classic puzzles, drill the standard probability questions, hope the one you get is one you know. That approach works up to a point, and then it fails, because interviewers are not mainly testing whether you know the answer. They are testing how you think when you do not. Understanding what they are actually looking for changes how you should prepare and how you should behave in the room.

## The puzzle is a pretext

Suppose an interviewer asks for the expected number of coin flips until you see two heads in a row. Many candidates have seen this. If you immediately say "six", the interviewer learns almost nothing, except that you have read the same books as everyone else. A good interviewer will then change the problem: three heads in a row, or heads-tails instead of heads-heads, or a biased coin. Now they see what they actually wanted to see: can you set up the recursion, reason about states, and check your answer?

This is the key insight. **The question is a window into your reasoning process.** Memorised answers close the window. So when you prepare, the goal is to learn the underlying methods (conditioning, symmetry, first-step analysis, linearity of expectation), not a list of solutions. The Stage 7 lessons on probability puzzles and Markov chains are built around exactly these methods.

## What they are scoring

Across firms and roles, interviewers tend to look for a similar handful of traits.

**Structured thinking.** Do you break a messy problem into pieces? Do you define your variables, state your assumptions and choose a method before diving into arithmetic? Saying "let me define the state as the number of consecutive heads so far" is worth more than silent scribbling followed by a number.

**Sanity checking.** Strong candidates check their answers against intuition and limiting cases. If the probability you computed is greater than one, or the expected value of a game is higher than the maximum possible payout, you should catch that yourself. Interviewers notice when you do, and notice much more when you do not.

**Calibration.** Can you estimate, and do you know how confident you are? Many trading interviews include questions like "give me a 90% confidence interval for the population of some country". The point is not the facts. It is whether your intervals are honest: wide when you are unsure, narrow when you know.

**Updating under new information.** Interviewers often add information midway, or tell you that you are wrong. They want to see whether you update smoothly or get defensive. Stubbornness is a serious red flag in trading, where the market tells you that you are wrong every day.

**Speed with accuracy.** Especially for trading roles, arithmetic speed matters. But fast and wrong is worse than slightly slower and right. The skill is knowing when an approximation is good enough.

**Communication.** Can you explain your reasoning so that someone else can follow and check it? On a desk, a correct idea you cannot explain is almost useless.

## Talking out loud is the skill

The most common mistake in quant interviews is silence. Candidates think hard, say nothing for two minutes, and then give an answer. Even if the answer is right, the interviewer has no evidence about the process. If the answer is wrong, there is nothing to give partial credit for, and no chance for the interviewer to nudge you back on track.

Practice narrating. Something like: "My first instinct is to condition on the first roll. If it is a six, then... otherwise we are back where we started, so the expected value satisfies this equation. Let me solve that and then sanity check with a small case." This feels awkward at first. It becomes natural with practice, and it is a massive advantage.

## Games reveal character

Market-making and betting games are common in trading interviews. You might be asked to make a two-sided market on the sum of some dice, and then the interviewer trades against you. They are watching several things at once:

- Is your initial market sensible, centred near the expected value with a reasonable width?
- When the interviewer buys from you repeatedly, do you realise they might know something and move your prices?
- Do you manage your position, or do you let it grow out of control?
- Do you stay calm and logical when you are losing?

The last point is the real test. The Stage 7 lesson on market-making games covers the mechanics, but the character part only comes from practising under mild pressure, ideally with friends playing the interviewer.

## Behavioural questions are not filler

Candidates often treat "why do you want to work here?" or "tell me about a mistake you made" as an afterthought. Firms do not. They want to know whether you are honest about your weaknesses, whether you learn from mistakes, and whether you actually understand what the job involves. A vague answer about "loving markets" is weak. A specific story about a project where you found your own error and what you changed afterwards is strong.

## How to prepare, concretely

- **Learn methods, not answers.** After solving any puzzle, ask what general technique it used and where else that technique applies.
- **Practise out loud.** Record yourself solving problems, or practise with a partner. Listen for long silences and unclear steps.
- **Vary the problem.** After solving a classic, change a parameter and solve it again.
- **Drill mental math daily**, briefly, so arithmetic stops consuming your attention.
- **Do mock interviews** with someone who will interrupt you, push back and tell you when you are wrong.
- **Prepare three or four real stories** about projects, mistakes and teamwork, with specific details.

## Takeaways

- Interviewers use puzzles to see your reasoning; memorised answers hide it.
- They score structure, sanity checks, calibration, updating, speed with accuracy and communication.
- Think out loud; silent correct answers earn less than visible, well-structured reasoning.
- Betting games test emotional control and adaptation as much as math.
- Prepare methods, practise variations, and rehearse honest, specific behavioural stories.
