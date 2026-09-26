import Link from "next/link";

interface AdjacentRef {
  moduleSlug: string;
  lessonSlug: string;
}

export function LessonNav({
  prev,
  next,
  compact = false,
}: {
  prev: AdjacentRef | null;
  next: AdjacentRef | null;
  compact?: boolean;
}) {
  return (
    <div
      className={`flex items-center justify-between text-sm ${
        compact ? "mt-3" : "mt-10 border-t border-border pt-4"
      }`}
    >
      {prev ? (
        <Link
          href={`/roadmap/${prev.moduleSlug}/${prev.lessonSlug}`}
          className="text-muted transition hover:text-foreground"
        >
          ← Previous lesson
        </Link>
      ) : (
        <span />
      )}
      {next ? (
        <Link
          href={`/roadmap/${next.moduleSlug}/${next.lessonSlug}`}
          className="text-muted transition hover:text-foreground"
        >
          Next lesson →
        </Link>
      ) : (
        <span className="text-muted">End of the course</span>
      )}
    </div>
  );
}
