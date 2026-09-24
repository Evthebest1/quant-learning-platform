"use client";

import { useState, useSyncExternalStore, useTransition } from "react";
import { recordPracticeResult } from "@/lib/actions/practice";

const proseClass =
  "prose-lesson prose prose-invert max-w-none prose-pre:border prose-pre:border-border prose-pre:bg-transparent prose-pre:p-0";

// Which of today's problems were already graded lives in localStorage, so a
// reload doesn't let the same problem be counted twice.
export function PracticeCard({
  storageKey,
  label,
  difficulty,
  promptHtml,
  solutionHtml,
}: {
  storageKey: string;
  label: string;
  difficulty: string;
  promptHtml: string;
  solutionHtml: string;
}) {
  const saved = useSyncExternalStore(
    () => () => {},
    () => {
      try {
        return localStorage.getItem(storageKey);
      } catch {
        return null;
      }
    },
    () => null
  );
  const [graded, setGraded] = useState<"correct" | "missed" | null>(null);
  const result = graded ?? (saved === "correct" || saved === "missed" ? saved : null);
  const [isPending, startTransition] = useTransition();

  const grade = (correct: boolean) =>
    startTransition(async () => {
      await recordPracticeResult(correct);
      const value = correct ? "correct" : "missed";
      setGraded(value);
      try {
        localStorage.setItem(storageKey, value);
      } catch {}
    });

  return (
    <section className="border border-border bg-surface">
      <div className="flex items-center justify-between border-b border-border px-4 py-2">
        <p className="font-mono text-xs uppercase tracking-widest text-accent">{label}</p>
        <p className="font-mono text-xs text-muted">{difficulty}</p>
      </div>
      <div className={`${proseClass} px-4 py-4`} dangerouslySetInnerHTML={{ __html: promptHtml }} />
      <details className="border-t border-border">
        <summary className="cursor-pointer select-none px-4 py-3 font-mono text-xs uppercase tracking-widest text-muted hover:text-accent">
          Show solution
        </summary>
        <div className={`${proseClass} border-t border-border px-4 py-4`} dangerouslySetInnerHTML={{ __html: solutionHtml }} />
        <div className="flex items-center gap-3 border-t border-border px-4 py-3">
          {result ? (
            <p className={`font-mono text-xs ${result === "correct" ? "text-accent" : "text-danger"}`}>
              {result === "correct" ? "Solved ✓" : "Missed — it'll come back around"}
            </p>
          ) : (
            <>
              <button
                type="button"
                disabled={isPending}
                onClick={() => grade(true)}
                className="border border-accent bg-accent px-3 py-1.5 text-sm font-medium text-accent-foreground transition hover:opacity-90 disabled:opacity-50"
              >
                Got it
              </button>
              <button
                type="button"
                disabled={isPending}
                onClick={() => grade(false)}
                className="border border-border px-3 py-1.5 text-sm text-muted transition hover:border-danger hover:text-danger disabled:opacity-50"
              >
                Missed it
              </button>
            </>
          )}
        </div>
      </details>
    </section>
  );
}
