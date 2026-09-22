"use client";

import { useTransition } from "react";
import {
  markLessonComplete,
  markLessonIncomplete,
} from "@/lib/actions/progress";

export function MarkCompleteButton({
  lessonId,
  moduleSlug,
  lessonSlug,
  isComplete,
}: {
  lessonId: number;
  moduleSlug: string;
  lessonSlug: string;
  isComplete: boolean;
}) {
  const [isPending, startTransition] = useTransition();

  return (
    <button
      type="button"
      disabled={isPending}
      onClick={() =>
        startTransition(async () => {
          if (isComplete) {
            await markLessonIncomplete(lessonId, moduleSlug, lessonSlug);
          } else {
            await markLessonComplete(lessonId, moduleSlug, lessonSlug);
          }
        })
      }
      className={`border px-4 py-2 text-sm font-medium transition disabled:opacity-50 ${
        isComplete
          ? "border-accent bg-accent/10 text-accent hover:bg-accent/20"
          : "border-accent bg-accent text-accent-foreground hover:opacity-90"
      }`}
    >
      {isComplete ? "Completed ✓" : "Mark complete"}
    </button>
  );
}
