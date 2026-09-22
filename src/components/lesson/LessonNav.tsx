import Link from "next/link";

interface AdjacentRef {
  moduleSlug: string;
  lessonSlug: string;
}

export function LessonNav({
  prev,
  next,
}: {
  prev: AdjacentRef | null;
  next: AdjacentRef | null;
}) {
  return (
    <div className="mt-10 flex items-center justify-between border-t border-border pt-4 text-sm">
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
        <span className="text-muted">Nothing seeded past this yet</span>
      )}
    </div>
  );
}
