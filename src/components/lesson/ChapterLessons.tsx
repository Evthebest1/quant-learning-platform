import Link from "next/link";
import type { ChapterLesson } from "@/lib/queries/lessons";

export function ChapterLessons({
  moduleSlug,
  currentSlug,
  lessons,
}: {
  moduleSlug: string;
  currentSlug: string;
  lessons: ChapterLesson[];
}) {
  const index = lessons.findIndex((l) => l.slug === currentSlug);

  return (
    <details className="mt-4 border border-border bg-surface">
      <summary className="cursor-pointer px-4 py-2 font-mono text-xs text-muted hover:text-foreground">
        Lesson {index + 1} of {lessons.length} · All lessons in this chapter
      </summary>
      <ol className="divide-y divide-border border-t border-border">
        {lessons.map((l, i) => {
          const isCurrent = l.slug === currentSlug;
          const row = (
            <>
              <span className="w-6 shrink-0 font-mono text-xs text-muted">
                {i + 1}
              </span>
              <span className="flex-1">{l.title}</span>
              {l.isComplete && (
                <span className="font-mono text-xs text-accent">✓</span>
              )}
            </>
          );
          return (
            <li key={l.slug}>
              {isCurrent ? (
                <div
                  aria-current="page"
                  className="flex items-center gap-3 px-4 py-2 text-sm text-accent"
                >
                  {row}
                </div>
              ) : (
                <Link
                  href={`/roadmap/${moduleSlug}/${l.slug}`}
                  className="flex items-center gap-3 px-4 py-2 text-sm text-foreground transition hover:bg-background"
                >
                  {row}
                </Link>
              )}
            </li>
          );
        })}
      </ol>
    </details>
  );
}
