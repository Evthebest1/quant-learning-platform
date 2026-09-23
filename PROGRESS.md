# Project Status

Read `quant-platform-spec.md` (full spec — schema, curriculum, pages) and
`how-to-build-websites-CLAUDE (1).md` (process standards) as source of truth
before making changes.

## Phase 1: complete — live in production

**Live URL**: https://quant-learning-platform-flax.vercel.app (password:
see bottom of this file). Deployed via Vercel CLI, connected to the GitHub
repo (`vercel git connect` ran automatically during `vercel link`), so
**every future `git push` to `master` auto-deploys**. Vercel CLI is
authenticated on this machine (`vercel whoami` → `evanbudd08-4506`), project
is `budeva/quant-learning-platform`, already linked (`.vercel/` dir exists,
gitignored) — no need to re-link or re-auth in a fresh session.

Supabase project is live: `https://zzfmwholqtxgufncfazo.supabase.co`. Schema
migration has been run, all 29 modules + 44 Stage 1 lessons are seeded.
Verified end-to-end in a real browser against production: login, roadmap
(real progress numbers), a lesson page (real KaTeX-rendered content), and
the mark-complete action (progress bar updates live) all work correctly.

- Full Next.js 16 app (App Router, TypeScript, Tailwind v4) scaffolded,
  building cleanly (`npm run build`, `npx tsc --noEmit`, `npm run lint` all
  pass as of the last commit).
- Password gate via signed session cookie (`src/proxy.ts` — Next 16 renamed
  `middleware.ts` to `proxy.ts`), no Supabase Auth, no client-side Supabase
  session at all.
- DB schema (`supabase/migrations/0001_init_schema.sql`) run and seeded
  against the real Supabase project.
- Roadmap (map/list toggle), lesson template (KaTeX + Shiki), nav, and
  empty-state shells for articles/practice/vault/progress all built.
- All 44 Stage 1 lessons written (Calculus, Probability, Linear Algebra,
  Python, Statistics) and put through two QA passes:
  1. Formatting/rendering — custom scripts actually render every lesson
     through the real KaTeX pipeline; found and fixed a systemic bug
     (unescaped `$`/`%` inside math breaking delimiter pairing).
  2. Mathematical/code correctness — an independent reviewer per module
     re-derived every worked example/solution by hand; for Python, actually
     executed every snippet via Pyodide. Found and fixed 32 real errors
     (mostly Python numeric-output claims). See git log for the two
     "correctness review" / "polish" commits for full detail.
- Content-QA scripts (all via `npm run <name>`): `check-content`,
  `check-math-render`, `check-problems`, `preview-lesson -- <path>`.

## Nothing blocked

GitHub, Supabase, and Vercel are all set up and authenticated on this
machine — a fresh session can push, query the live DB, and deploy without
asking Evan for anything else. If Evan wants to change the site password or
rotate a key, that's the only kind of thing that needs his input now.

To deploy a change manually instead of waiting on git-push auto-deploy:
`vercel --prod --yes` from the project root.

## CURRENT STATE / NEXT STEPS (read this first)

Evan reviewed Stage 1 live: tone/writing approved ("really good"), with one
change request — Theory sections should be **more progressive and
beginner-friendly** (explicit "Step 1, Step 2…" scaffolding, one idea at a
time, define terms before use, intuition/simple number before formula,
~900–1600 words). He then said to apply that to all of Stage 1 and build
Stage 2. **The old "content gate" is lifted for Stage 2**; Stages 3–7,
articles, practice bank, and vault are still not written (build order in
`quant-platform-spec.md` §6; same phased approach — but Evan has approved the
style now, so continue stage by stage).

Done this session (all committed, NOT yet seeded to Supabase):
- All 44 Stage 1 Theory sections rewritten in the new style (Examples/
  Problems/Solutions untouched).
- All 42 Stage 2 lessons written in `supabase/seed/content/stage-2/`
  (the-instrument-map 8, market-microstructure 9,
  no-arbitrage-and-pricing-logic 8, options-greeks-and-volatility 9,
  exotic-and-structured-products 8).
- `scripts/seed.ts` and `check-content.ts` now walk `stage-N/` dirs
  (previously hardcoded stage-1). All 86 lessons pass `check-content`,
  `check-math-render`, `check-problems`.

**Do these next, in order:**
1. **Correctness review of Stage 2 (NOT DONE).** Five review agents were
   dispatched (one per module, plus one spot-check of new numeric claims in
   the revised Stage 1 Theory sections) but all died with an API rate-limit
   error (session limit, reset 3:10pm Europe/Paris) before doing anything —
   no edits were made by them. Re-dispatch them: for each Stage 2 module,
   have an agent re-derive every worked example/solution and check
   financial facts/signs (Greeks signs/ranges, barrier logic, put-call
   parity, cost-of-carry, etc.), fixing in place; plus one agent verifying
   new numeric mini-examples in Stage 1 Theory. This pass found 32 real
   errors in Stage 1 last time, so don't skip it.
2. Re-run `npm run check-math-render` and `check-content`/`check-problems`
   after any agent edits (agents re-introduce LaTeX bugs — see below).
3. `npm run seed` (upsert; uses `.env.local`, already has real Supabase
   creds) to push Stage 1 revisions + Stage 2 to the live DB. Verify in the
   browser (roadmap should show Stage 2 modules clickable; a lesson renders).
   Site auto-deploys on push but content is in the DB, so seeding is what
   updates it.
4. Tell Evan to read Stage 2; then continue Stage 3 (Quantitative Core:
   stochastic processes, time series, portfolio theory & risk, rates/credit/
   fixed income, optimization) using the same pipeline: define lesson lists
   per module (spec gives only counts, see `supabase/seed/modules.json`),
   dispatch one writing agent per module in parallel, then fix-scripts →
   check scripts → correctness-review agents → seed.

## Content authoring pipeline lessons (important)

- Lesson format: `supabase/seed/content/stage-N/<module-slug>/NN-slug.md`,
  YAML frontmatter (title, order, est_minutes) + exactly four headings
  `## Theory`, `## Examples`, `## Problems`, `## Solutions`. Problems are
  `**Problem N.**`, solutions `**Solution N.**`.
- **Recurring LaTeX bug (remark-math + KaTeX):** a bare `$` used for
  currency, or `\$` used INSIDE an open `$...$` span, or an unescaped `%`
  inside math, breaks delimiter pairing and silently garbles prose. Agents
  reintroduce it constantly and their self-reports of "clean" are NOT
  reliable (Market Microstructure claimed clean; had 100+ instances). Always
  run, until every one reports 0 fixes: `npx tsx scripts/fix-math-currency-inside.ts`,
  `fix-math-dollars.ts`, `fix-math-percent.ts`, then `npm run check-math-render`
  (fails on KaTeX errors and on 20+-letter "mashed" runs). Some typos
  (missing/extra `$`) still need manual fixes; the render check pinpoints them.
  Prefer prose `\$250` outside math, bare numbers inside math.
- Theory revision/authoring agents sometimes also re-break lines outside
  their scope; always diff/check after.
- Tell agents the LaTeX rules explicitly, but verify independently.

## Key architectural decisions (don't re-litigate without a real reason)

- Auth: single shared password (`SITE_PASSWORD` env var) → HMAC-signed
  session cookie via Web Crypto. No Supabase Auth sign-in flow.
- Roadmap graph: custom SVG layout computed by formula
  (`src/lib/roadmap-layout.ts`), not a graph library.
- Rendering: KaTeX for math, Shiki (via `rehype-pretty-code`) for code,
  Recharts for any future charts.
- Content lives in Postgres (schema in the migration file), authored as one
  markdown file per lesson under
  `supabase/seed/content/stage-N/<module-slug>/NN-lesson-slug.md`, loaded via
  `scripts/seed.ts`.
- RLS is enabled on every table with zero policies — defense in depth, since
  all real access goes through the service-role key (which bypasses RLS).

## Site password

`gamma-delta-2317` — already in `.env.local`. Evan can change it anytime;
it's just an env var.
