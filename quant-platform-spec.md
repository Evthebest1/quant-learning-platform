# Build Spec: Personal Quant Trading Learning Platform

## 0. Context & Intent

This is a personal, single-user learning platform for a quant/trading education path
(math, code, markets, and trading practice). It is an **original curriculum and
original design**, not a clone of any existing product. Do not import, scrape, or
reference any third-party site's content, copy, or structure during this build —
all lesson content, articles, and copywriting should be generated fresh based on
the spec below.

The end user (Evan) is a French-American student with a strong math background,
building this for long-term personal study and to build real projects for his
CV/portfolio. He will use this daily/weekly for months.

**Everything in this build must run at $0 ongoing cost.** Free tiers only:
Vercel free tier, Supabase free tier, Pyodide (client-side, no server cost), no
paid APIs called at runtime.

---

## 1. Tech Stack

- **Frontend:** Next.js (App Router), TypeScript, Tailwind CSS
- **Backend/DB/Auth:** Supabase (Postgres + Supabase Auth)
- **Deployment:** Vercel (private project, not publicly listed)
- **In-browser code execution:** Pyodide (WASM Python), for the project vault's
  notebook environment — runs entirely client-side, zero backend compute cost
- **Charts/visualizations:** Recharts or D3 (for the roadmap node-graph view and
  any data viz in lessons/projects)
- **Access control:** Single shared password gate (not full multi-user auth) —
  a simple password-protected middleware/session cookie is sufficient. Supabase
  Auth can still be used for the underlying DB rows (single fixed user), but no
  public signup flow is needed.

---

## 2. Design System

- **Theme:** Dark, minimal, technical — a "quant desk / terminal" aesthetic.
  Think monospace accents for data/numbers, high-contrast dark background,
  restrained accent color (e.g. a single cyan, amber, or green accent — pick one
  and use it consistently for progress bars, active states, links).
- **Typography:** A clean sans-serif for UI text (e.g. Inter), monospace for
  code, numbers, and stats (e.g. JetBrains Mono).
  Google Fonts.
- Avoid generic "AI-generated SaaS" look: no purple/blue gradient hero, no
  generic rounded-card-with-shadow template feel. Favor flat surfaces, sharp
  edges or minimal rounding, clear grid structure, dense information display
  appropriate for a technical/trading audience.
- Reference the frontend-design skill/guidance available in the build
  environment for specific execution.

---

## 3. Information Architecture / Pages

1. **/login** — password gate
2. **/roadmap** (home after login) — the main map view
   - Node-graph visualization of all 29 modules across 7 stages, connected by
     soft-prerequisite lines (recommended order shown via connecting lines,
     but nothing is locked — all modules clickable/enterable at any time)
   - Toggle: Map view / List view
   - Overall progress bar: X% · N/234 lessons · N/29 modules
   - "Start here" highlight on the first not-yet-started module in
     recommended order
3. **/roadmap/[module]/[lesson]** — lesson page
   - Theory writeup, worked examples, practice problems, solutions (collapsible/
     revealed on demand), "mark complete" action, prev/next lesson nav
4. **/articles** — archive of pre-generated weekly articles (see §5)
   - List/grid, filterable by topic tag, newest first
5. **/articles/[slug]** — article detail page
6. **/practice** — daily practice / drill mode
   - Mixed rotation: quant mental math, probability puzzles, brainteasers,
     coding problems, case-study style questions
   - Streak counter (consecutive days practiced), problems-solved counter
   - "Today's set" (e.g. 5-10 problems) regenerated/rotated daily from a bank
7. **/vault** — project vault index
   - 10 seeded projects (see §6), each with status (not started / in progress /
     done), short description, tags (tools/skills used)
8. **/vault/[project]** — project workspace
   - Spec/brief (goal, requirements, suggested approach, stretch goals)
   - Milestone checklist
   - Notes field (freeform, persisted)
   - In-browser Python notebook (Pyodide) — cells, run button, persisted cell
     history per project
   - Resources/data links relevant to that project
9. **/progress** — stats dashboard
   - Lessons completed, modules completed, streak, problems solved, projects
     completed/in-progress, simple charts over time

---

## 4. Database Schema (Supabase/Postgres) — draft, refine as needed

```
modules (id, stage, order_in_stage, name, slug, est_hours, lesson_count, track_note)
lessons (id, module_id, order_in_module, title, slug, theory_md, examples_md,
         problems_md, solutions_md, est_minutes)
progress_lessons (lesson_id, completed_at)
progress_modules (module_id, started_at, completed_at)
articles (id, slug, title, published_date, topic_tag, body_md)
practice_problems (id, category, difficulty, prompt_md, solution_md)
practice_log (id, date, problems_attempted, problems_correct)
projects (id, slug, title, description_md, brief_md, tools_tags, status,
          milestones jsonb, notes_md)
project_notebook_cells (id, project_id, order_in_project, code, last_output, updated_at)
```

Single-user app: no need for row-level multi-tenant complexity, but still use
Supabase Auth session so RLS policies are simple ("only the authenticated user
can read/write").

---

## 5. Content Generation Plan

### 5.1 Curriculum — 7 Stages, 29 Modules, 234 Lessons

**Stage 1 — Foundations (5 modules, 40 lessons)**
1. Calculus for Trading — 8
2. Probability & Distributions — 10
3. Linear Algebra Essentials — 8
4. Python for Quants — 9
5. Statistics & Inference — 9

**Stage 2 — Markets & Instruments (5 modules, 42 lessons)**
6. The Instrument Map — 8
7. Market Microstructure — 9
8. No-Arbitrage & Pricing Logic — 8
9. Options, Greeks & Volatility — 9
10. Exotic & Structured Products — 8

**Stage 3 — Quantitative Core (5 modules, 44 lessons)**
11. Stochastic Processes — 9
12. Time Series Analysis — 8
13. Portfolio Theory & Risk — 9
14. Rates, Credit & Fixed Income — 9
15. Optimization Methods — 9

**Stage 4 — Trading Systems & Execution (5 modules, 39 lessons)**
16. Statistical Arbitrage & Signals — 8
17. Execution Algorithms — 7
18. Market Making Mechanics — 8
19. Backtesting & Strategy Evaluation — 8
20. Risk Management in Practice — 8

**Stage 5 — Data & Machine Learning (4 modules, 32 lessons)**
21. Financial Data Engineering — 8
22. Machine Learning for Trading — 9
23. Deep Learning & Sequence Models — 8
24. Crypto, DeFi & New Market Structures — 7

**Stage 6 — Desk Reality (2 modules, 12 lessons)**
25. How Trading Desks Actually Work — 6
26. Case Studies — 6

**Stage 7 — Career & Edge (3 modules, 25 lessons)**
27. Quant Interview Mastery — 12
28. Building Your Track Record — 5
29. Daily Practice Bank (meta-module feeding /practice) — 8

Soft prerequisites: recommended order follows stage/module numbering above;
represent this as directed edges in the roadmap graph, but every module/lesson
is clickable and open regardless of completion state elsewhere.

Each lesson = theory writeup + 2-3 worked examples + 4-6 practice problems +
full solutions. Written fresh, original explanations and problem sets — do not
copy problems or phrasing from any existing course or platform.

### 5.2 Articles

Pre-generate **104 articles** (2 years, weekly cadence) at build time — written
once, stored in the DB/seed data, no runtime API calls. Topics should span
markets, trading concepts, math/stat concepts, career, and light current-events-
style "how would a trader think about X" pieces (evergreen, not tied to real
dated events). Tag each with a topic category for filtering.

### 5.3 Practice Bank

Seed a bank of at least 150-200 practice problems across categories (mental
math, probability puzzles, brainteasers, coding problems, case studies) with
difficulty tags, enough that daily rotation doesn't repeat for months.

### 5.4 Project Vault — 10 Seed Projects

1. Options Pricer (Black-Scholes + binomial tree, Greeks calculator)
2. Backtesting Engine (from scratch, avoid lookahead bias, walk-forward testing)
3. Pairs Trading Strategy (cointegration-based stat arb)
4. Portfolio Optimizer (Markowitz mean-variance, efficient frontier)
5. Risk Model (VaR/CVaR, factor-based risk decomposition)
6. Market-Making Simulator (simple order book, quote logic, inventory risk)
7. Statistical Arbitrage Signal Generator (factor construction, signal testing)
8. Yield Curve Construction Tool (bootstrapping, interpolation)
9. Trading Journal Analyzer (ingest trade logs, compute PnL stats, behavioral
   patterns)
10. Volatility Surface Builder (implied vol across strikes/expiries, interpolation)

Each project entry needs: goal description, concrete requirements list,
suggested approach/steps, stretch goals, and starter notes on what
tools/libraries fit (numpy/pandas/scipy typically, all Pyodide-compatible).

---

## 6. Build Order (suggested phases for Claude Code to execute)

1. Scaffold Next.js + Tailwind + Supabase project, password-gate middleware
2. Build DB schema + seed script structure (empty tables first)
3. Build roadmap page (map view + list view) against seeded module data
   (can start with just module/stage metadata, lessons empty)
4. Build lesson page template, generate + seed Stage 1 content fully as a
   proof of content quality before generating the rest
5. Once lesson format is approved, generate remaining 189 lessons across
   Stages 2-7 in batches
6. Build articles list/detail pages, generate and seed 104 articles
7. Build practice page + seed practice problem bank
8. Build project vault index + workspace page, integrate Pyodide notebook,
   write all 10 project briefs
9. Build progress/stats dashboard
10. Final pass: navigation polish, responsive check, deploy to Vercel

---

## 7. Explicit Non-Goals / Constraints

- No paid API calls at runtime (no live LLM calls from the deployed app)
- No multi-user signup system — single password-gated user
- No content, structure, naming, or design copied from any existing paid
  learning platform — this curriculum and its wording must be original
- Keep the entire stack on free tiers (Vercel, Supabase, Pyodide)
