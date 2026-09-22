# Setup — pick up here

Phase 1 is built: the app scaffold, auth gate, DB schema, roadmap, lesson
template, and all 44 Stage 1 lessons (Calculus, Probability, Linear Algebra,
Python, Statistics) are written, checked, and pushed to GitHub
(`Evthebest1/quant-learning-platform`, private). Nothing could be deployed or
seeded into a real database overnight because that needs your Supabase
project and its keys, which only you can create.

## What you need to do (about 5 minutes)

1. **Create a Supabase project** at supabase.com (free tier) if you haven't
   already — any region, any name.
2. **Run the schema**: open the Supabase dashboard → SQL Editor → paste the
   contents of `supabase/migrations/0001_init_schema.sql` → run it.
3. **Get your keys**: Project Settings → API → copy the Project URL and the
   `service_role` key (not the `anon` key).
4. **Fill in `.env.local`** in the project root (already gitignored):
   ```
   NEXT_PUBLIC_SUPABASE_URL=<your project URL>
   SUPABASE_SERVICE_ROLE_KEY=<your service_role key>
   ```
5. **Seed Stage 1 content**: `npm run seed` (from the project folder). This
   loads all 29 modules' metadata plus the 44 written Stage 1 lessons into
   your database.
6. **Run it locally**: `npm run dev`, open http://localhost:3000, log in with
   the password below.
7. **Deploy**: push is already done (GitHub is up to date). Connect the repo
   to Vercel (vercel.com → New Project → import from GitHub), add the same
   two env vars plus `SITE_PASSWORD` and `SESSION_SECRET` (copy both from
   `.env.local`) in Vercel's project settings, deploy.

## Your site password

```
gamma-delta-2317
```

Change it anytime by editing `SITE_PASSWORD` in `.env.local` (and in Vercel
after deploying) — it's just an env var, not stored anywhere else.

## What to review

Read a few Stage 1 lessons once it's seeded and running — theory, examples,
problems, solutions, math rendering, tone. This is the deliberate checkpoint
from the plan: **Stages 2–7, the 104 articles, the practice bank, and the 10
project-vault entries are intentionally not written yet**, so you can sign
off on the format/voice/quality before I generate ~200 more lessons in that
same style. If anything about the content should change (tone, depth, more
or fewer examples, etc.), tell me and I'll adjust before scaling up.

Two content-QA scripts I built are worth knowing about for that review:
- `npm run check-content` — validates every lesson file's structure (right
  number of files, all four required sections present).
- `npm run check-math-render` — actually renders every lesson through the
  real KaTeX pipeline and flags broken math or garbled text. (This caught and
  I fixed a real bug overnight: unescaped `$` and `%` characters inside math
  expressions were corrupting rendered text in about a third of the 44
  lessons — all fixed and re-verified, but worth knowing the check exists for
  future content batches.)
- `npm run preview-lesson -- <path-to-lesson.md>` — renders one lesson file
  to `preview.html` standalone, no database needed, useful for spot-checking
  new content as it's written.

## Not done yet (by design, per the approved plan)

- Stages 2–7 (189 more lessons), 104 articles, 150–200 practice problems, the
  10 project-vault briefs, and the Pyodide notebook — all deferred until you
  approve Stage 1.
- Vercel deployment itself — needs your Supabase keys first, and I don't have
  a connected Vercel account in this session to do it for you.
- Custom domain — you chose the free `*.vercel.app` subdomain, so nothing
  else needed there.
