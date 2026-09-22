export function ProgressBar({
  completedLessons,
  totalLessons,
  completedModules,
  totalModules,
}: {
  completedLessons: number;
  totalLessons: number;
  completedModules: number;
  totalModules: number;
}) {
  const pct =
    totalLessons > 0
      ? Math.round((completedLessons / totalLessons) * 100)
      : 0;

  return (
    <div className="mb-6">
      <div className="flex items-baseline justify-between font-mono text-xs text-muted">
        <span>{pct}% complete</span>
        <span>
          {completedLessons}/{totalLessons} lessons · {completedModules}/
          {totalModules} modules
        </span>
      </div>
      <div className="mt-1 h-1.5 w-full bg-border">
        <div
          className="h-full bg-accent transition-all"
          style={{ width: `${pct}%` }}
        />
      </div>
    </div>
  );
}
