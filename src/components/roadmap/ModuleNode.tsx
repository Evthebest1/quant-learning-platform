import Link from "next/link";
import { NODE_WIDTH, NODE_HEIGHT } from "@/lib/roadmap-layout";
import type { ModuleWithProgress } from "@/lib/queries/modules";

export function ModuleNode({
  module,
  x,
  y,
  isStartHere,
}: {
  module: ModuleWithProgress;
  x: number;
  y: number;
  isStartHere: boolean;
}) {
  const hasContent = module.seededLessonCount > 0;

  const borderClass = module.isComplete
    ? "border-accent bg-accent/10"
    : isStartHere
      ? "border-accent"
      : "border-border";

  const content = (
    <div
      className={`flex h-full w-full flex-col justify-center border ${borderClass} bg-surface px-3 py-1.5 text-xs transition ${
        hasContent ? "hover:border-accent" : "opacity-60"
      }`}
    >
      {isStartHere && (
        <span className="mb-0.5 font-mono text-[9px] uppercase tracking-wide text-accent">
          Start here
        </span>
      )}
      <span className="line-clamp-2 font-medium leading-tight text-foreground">
        {module.name}
      </span>
      <span className="mt-0.5 font-mono text-[10px] text-muted">
        {hasContent
          ? `${module.completedLessonCount}/${module.seededLessonCount} lessons`
          : "coming soon"}
      </span>
    </div>
  );

  return (
    <foreignObject x={x} y={y} width={NODE_WIDTH} height={NODE_HEIGHT}>
      {hasContent && module.resumeLessonSlug ? (
        <Link
          href={`/roadmap/${module.slug}/${module.resumeLessonSlug}`}
          className="block h-full w-full"
        >
          {content}
        </Link>
      ) : (
        content
      )}
    </foreignObject>
  );
}
