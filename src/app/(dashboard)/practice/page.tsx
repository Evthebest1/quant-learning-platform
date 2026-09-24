import { EmptyState } from "@/components/ui/EmptyState";
import { PracticeCard } from "@/components/practice/PracticeCard";
import { renderLessonMarkdown } from "@/lib/markdown";
import {
  CATEGORY_LABELS,
  getPracticeStats,
  getTodaysSet,
  todayInParis,
} from "@/lib/practice";

export const dynamic = "force-dynamic";

export default async function PracticePage() {
  const today = todayInParis();
  const [problems, stats] = await Promise.all([
    getTodaysSet(today),
    getPracticeStats(today),
  ]);
  const rendered = await Promise.all(
    problems.map(async (p) => ({
      ...p,
      promptHtml: await renderLessonMarkdown(p.prompt_md),
      solutionHtml: await renderLessonMarkdown(p.solution_md),
    }))
  );

  const tiles = [
    { label: "Day streak", value: String(stats.streak) },
    { label: "Problems solved", value: String(stats.solved) },
    {
      label: "Hit rate",
      value: stats.attempted ? `${Math.round((stats.solved / stats.attempted) * 100)}%` : "—",
    },
  ];

  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Practice</h1>
      <p className="mt-1 font-mono text-xs text-muted">Today&apos;s set · {today}</p>
      <div className="mt-6 grid grid-cols-3 gap-4">
        {tiles.map((t) => (
          <div key={t.label} className="border border-border bg-surface p-4">
            <p className="font-mono text-2xl text-accent">{t.value}</p>
            <p className="mt-1 text-xs text-muted">{t.label}</p>
          </div>
        ))}
      </div>
      {rendered.length === 0 ? (
        <div className="mt-6">
          <EmptyState title="Practice bank not seeded yet" description="Run the seed script to load the problem bank." />
        </div>
      ) : (
        <div className="mt-6 space-y-6">
          {rendered.map((p) => (
            <PracticeCard
              key={p.id}
              storageKey={`practice:${today}:${p.id}`}
              label={CATEGORY_LABELS[p.category]}
              difficulty={p.difficulty}
              promptHtml={p.promptHtml}
              solutionHtml={p.solutionHtml}
            />
          ))}
        </div>
      )}
    </div>
  );
}
