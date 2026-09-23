# Project Status

Read `quant-platform-spec.md` (full spec — schema, curriculum, pages) and
`how-to-build-websites-CLAUDE (1).md` (process standards) as source of truth
before making changes.

## Phase 1: built, verified, pushed — blocked only on Evan's Supabase/Vercel setup

- Full Next.js 16 app (App Router, TypeScript, Tailwind v4) scaffolded,
  building cleanly (`npm run build`, `npx tsc --noEmit`, `npm run lint` all
  pass as of the last commit).
- Password gate via signed session cookie (`src/proxy.ts` — Next 16 renamed
  `middleware.ts` to `proxy.ts`), no Supabase Auth, no client-side Supabase
  session at all.
- DB schema written (`supabase/migrations/0001_init_schema.sql`) — **not yet
  run against a real database** (see "Blocked on" below).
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

## Blocked on (needs Evan — see SETUP.md for his exact steps)

- **Supabase**: no project connected yet. `.env.local` has
  `NEXT_PUBLIC_SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` blank. Can't run
  the migration, can't seed, can't test any DB-backed page until Evan
  provides these (or fills them in himself).
- **Vercel**: not deployed. Needs the Supabase keys first, plus either Evan
  connects Vercel's GitHub integration himself (simplest — no access needed
  from Claude), or authorizes the `vercel` CLI locally so Claude can deploy
  directly in a future session.
- **GitHub**: nothing blocked — private repo `Evthebest1/quant-learning-platform`
  is set up, pushed, and `gh` CLI is authenticated on this machine.

## Explicit content gate — do not skip

Stages 2–7 (189 more lessons), the 104 articles, the practice problem bank,
and the 10 project-vault entries are **deliberately not written yet**. This
was an explicit checkpoint Evan approved in the original plan: prove Stage
1's quality/tone/format, get his sign-off, *then* scale up. Do not generate
this content until he's reviewed Stage 1 and said to proceed — jumping ahead
risks a large volume of content in an unapproved voice/format.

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
