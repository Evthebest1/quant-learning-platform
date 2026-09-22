import { getOverallProgress } from "@/lib/queries/progress";
import { getSupabaseClient } from "@/lib/supabase/server";

export const dynamic = "force-dynamic";

export default async function ProgressPage() {
  const progress = await getOverallProgress();
  const supabase = getSupabaseClient();

  const { count: projectsInProgress } = await supabase
    .from("projects")
    .select("*", { count: "exact", head: true })
    .eq("status", "in_progress");
  const { count: projectsDone } = await supabase
    .from("projects")
    .select("*", { count: "exact", head: true })
    .eq("status", "done");
  const { data: practiceLog } = await supabase
    .from("practice_log")
    .select("problems_correct");

  const problemsSolved = (practiceLog ?? []).reduce(
    (sum, row) => sum + row.problems_correct,
    0
  );
  const pct =
    progress.totalLessons > 0
      ? Math.round((progress.completedLessons / progress.totalLessons) * 100)
      : 0;

  const stats = [
    { label: "Overall progress", value: `${pct}%` },
    {
      label: "Lessons completed",
      value: `${progress.completedLessons}/${progress.totalLessons}`,
    },
    {
      label: "Modules completed",
      value: `${progress.completedModules}/${progress.totalModules}`,
    },
    { label: "Problems solved", value: String(problemsSolved) },
    { label: "Projects in progress", value: String(projectsInProgress ?? 0) },
    { label: "Projects completed", value: String(projectsDone ?? 0) },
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
    </div>
  );
}
