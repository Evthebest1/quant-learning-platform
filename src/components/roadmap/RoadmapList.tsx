import Link from "next/link";
import type { ModuleWithProgress } from "@/lib/queries/modules";

const STAGE_NAMES = [
  "Foundations",
  "Markets & Instruments",
  "Quantitative Core",
  "Trading Systems & Execution",
  "Data & Machine Learning",
  "Desk Reality",
  "Career & Edge",
];

export function RoadmapList({ modules }: { modules: ModuleWithProgress[] }) {
  const stages = Array.from(new Set(modules.map((m) => m.stage))).sort(
    (a, b) => a - b
  );

  return (
    <div className="space-y-6">
      {stages.map((stage) => (
        <div key={stage}>
          <h3 className="font-mono text-xs uppercase tracking-widest text-muted">
            Stage {stage} · {STAGE_NAMES[stage - 1]}
          </h3>
          <div className="mt-2 divide-y divide-border border border-border bg-surface">
            {modules
              .filter((m) => m.stage === stage)
              .sort((a, b) => a.order_in_stage - b.order_in_stage)
              .map((m) => {
                const hasContent = m.seededLessonCount > 0;
                const href =
                  hasContent && m.resumeLessonSlug
                    ? `/roadmap/${m.slug}/${m.resumeLessonSlug}`
                    : undefined;
                const row = (
                  <div className="flex items-center justify-between px-4 py-3">
                    <div>
                      <p className="text-sm font-medium text-foreground">
                        {m.name}
                      </p>
                      <p className="font-mono text-xs text-muted">
                        {hasContent
                          ? `${m.completedLessonCount}/${m.seededLessonCount} lessons`
                          : "coming soon"}
                      </p>
                    </div>
                    {m.isComplete && (
                      <span className="font-mono text-xs text-accent">
                        done
                      </span>
                    )}
                  </div>
                );
                return href ? (
                  <Link
                    key={m.id}
                    href={href}
                    className="block transition hover:bg-background"
                  >
                    {row}
                  </Link>
                ) : (
                  <div key={m.id} className="opacity-60">
                    {row}
                  </div>
                );
              })}
          </div>
        </div>
      ))}
    </div>
  );
}
