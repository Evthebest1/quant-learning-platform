import { getOverallProgress } from "@/lib/queries/progress";
import { getModulesWithProgress } from "@/lib/queries/modules";
import { getSupabaseClient } from "@/lib/supabase/server";
import { getVisitorId } from "@/lib/visitor";
import { getPracticeStats, todayInParis } from "@/lib/practice";
import { LessonsOverTime, PracticePerDay } from "@/components/progress/ProgressCharts";

export const dynamic = "force-dynamic";

const STAGE_NAMES = [
  "Foundations",
  "Markets & Instruments",
  "Quantitative Core",
  "Trading Systems & Execution",
  "Data & Machine Learning",
  "Desk Reality",
  "Career & Edge",
];

function shiftDay(iso: string, days: number) {
  return new Date(Date.parse(`${iso}T00:00:00Z`) + days * 86400000).toISOString().slice(0, 10);
}

export default async function ProgressPage() {
  const today = todayInParis();
  const supabase = getSupabaseClient();
  const visitorId = await getVisitorId();
  const [modules, practice, lessonsRes, projectsRes] = await Promise.all([
    getModulesWithProgress(),
    getPracticeStats(today),
    supabase
      .from("progress_lessons")
      .select("completed_at")
      .eq("visitor_id", visitorId)
      .order("completed_at"),
    supabase.from("project_progress").select("status").eq("visitor_id", visitorId),
  ]);
  const progress = getOverallProgress(modules);
  if (lessonsRes.error) throw lessonsRes.error;
  if (projectsRes.error) throw projectsRes.error;

  const projects = projectsRes.data ?? [];
  const pct = Math.round((progress.completedLessons / progress.totalLessons) * 100);

  // Cumulative lessons by (Paris) day, from the first completion to today.
  const perDay = new Map<string, number>();
  for (const row of lessonsRes.data ?? []) {
    const day = todayInParis(new Date(row.completed_at));
    perDay.set(day, (perDay.get(day) ?? 0) + 1);
  }
  const lessonSeries: { date: string; total: number }[] = [];
  if (perDay.size) {
    let total = 0;
    for (let d = [...perDay.keys()].sort()[0]; d <= today; d = shiftDay(d, 1)) {
      total += perDay.get(d) ?? 0;
      lessonSeries.push({ date: d.slice(5), total });
    }
  }

  const logByDate = new Map(practice.log.map((r) => [r.date as string, r]));
  const practiceSeries = Array.from({ length: 30 }, (_, i) => {
    const d = shiftDay(today, i - 29);
    const row = logByDate.get(d);
    return {
      date: d.slice(5),
      correct: row?.problems_correct ?? 0,
      attempted: row?.problems_attempted ?? 0,
    };
  });

  const stages = STAGE_NAMES.map((name, i) => {
    const ms = modules.filter((m) => m.stage === i + 1);
    return {
      name,
      stage: i + 1,
      done: ms.reduce((s, m) => s + m.completedLessonCount, 0),
      total: ms.reduce((s, m) => s + m.lesson_count, 0),
    };
  });

  const count = (status: string) => projects.filter((p) => p.status === status).length;
  const stats = [
    { label: "Overall progress", value: `${pct}%` },
    { label: "Lessons completed", value: `${progress.completedLessons}/${progress.totalLessons}` },
    { label: "Modules completed", value: `${progress.completedModules}/${progress.totalModules}` },
    { label: "Practice streak", value: `${practice.streak}d` },
    { label: "Problems solved", value: String(practice.solved) },
    { label: "Projects done / active", value: `${count("done")} / ${count("in_progress")}` },
  ];

  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Progress</h1>
      <div className="mt-6 grid grid-cols-2 gap-4 sm:grid-cols-3">
        {stats.map((s) => (
          <div key={s.label} className="border border-border bg-surface p-4">
            <p className="font-mono text-2xl text-accent">{s.value}</p>
            <p className="mt-1 text-xs text-muted">{s.label}</p>
          </div>
        ))}
      </div>

      <section className="mt-10">
        <h2 className="font-mono text-xs uppercase tracking-widest text-accent">By stage</h2>
        <div className="mt-3 space-y-3">
          {stages.map((s) => (
            <div key={s.stage}>
              <div className="flex justify-between text-xs">
                <span className="text-foreground">
                  {s.stage}. {s.name}
                </span>
                <span className="font-mono text-muted">
                  {s.done}/{s.total}
                </span>
              </div>
              <div
                className="mt-1 h-1.5 bg-border"
                role="progressbar"
                aria-label={`Stage ${s.stage} progress`}
                aria-valuenow={s.done}
                aria-valuemax={s.total}
              >
                <div
                  className="h-full bg-accent"
                  style={{ width: `${s.total ? (s.done / s.total) * 100 : 0}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </section>

      <div className="mt-10 grid gap-8 lg:grid-cols-2">
        <section className="min-w-0 border border-border bg-surface p-4">
          <h2 className="font-mono text-xs uppercase tracking-widest text-accent">
            Lessons completed over time
          </h2>
          {lessonSeries.length ? (
            <div className="mt-4">
              <LessonsOverTime data={lessonSeries} />
            </div>
          ) : (
            <p className="mt-4 text-sm text-muted">Complete a lesson to start the chart.</p>
          )}
        </section>
        <section className="min-w-0 border border-border bg-surface p-4">
          <h2 className="font-mono text-xs uppercase tracking-widest text-accent">
            Practice solved · last 30 days
          </h2>
          <div className="mt-4">
            <PracticePerDay data={practiceSeries} />
          </div>
        </section>
      </div>
    </div>
  );
}
