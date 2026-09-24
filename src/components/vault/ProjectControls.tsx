"use client";

import { useState, useTransition } from "react";
import { saveNotes, setProjectStatus, toggleMilestone } from "@/lib/actions/projects";
import type { ProjectStatus } from "@/types/db";

const STATUS_OPTIONS: { value: ProjectStatus; label: string }[] = [
  { value: "not_started", label: "Not started" },
  { value: "in_progress", label: "In progress" },
  { value: "done", label: "Done" },
];

export function ProjectControls({
  slug,
  status,
  milestones,
  notes,
}: {
  slug: string;
  status: ProjectStatus;
  milestones: { label: string; done: boolean }[];
  notes: string;
}) {
  const [isPending, startTransition] = useTransition();
  const [draft, setDraft] = useState(notes);
  const [saved, setSaved] = useState(notes);
  const doneCount = milestones.filter((m) => m.done).length;

  return (
    <div className="space-y-8">
      <section>
        <label htmlFor="status" className="font-mono text-xs uppercase tracking-widest text-accent">
          Status
        </label>
        <select
          id="status"
          value={status}
          disabled={isPending}
          onChange={(e) =>
            startTransition(() => setProjectStatus(slug, e.target.value as ProjectStatus))
          }
          className="mt-2 block w-full border border-border bg-surface px-3 py-2 text-sm text-foreground"
        >
          {STATUS_OPTIONS.map((o) => (
            <option key={o.value} value={o.value}>
              {o.label}
            </option>
          ))}
        </select>
      </section>

      <section>
        <h2 className="font-mono text-xs uppercase tracking-widest text-accent">
          Milestones · {doneCount}/{milestones.length}
        </h2>
        <ul className="mt-2 space-y-2">
          {milestones.map((m, i) => (
            <li key={m.label}>
              <label className="flex cursor-pointer items-start gap-2 text-sm">
                <input
                  type="checkbox"
                  checked={m.done}
                  disabled={isPending}
                  onChange={() => startTransition(() => toggleMilestone(slug, i))}
                  className="mt-1 accent-[var(--accent)]"
                />
                <span className={m.done ? "text-muted line-through" : "text-foreground"}>{m.label}</span>
              </label>
            </li>
          ))}
        </ul>
      </section>

      <section>
        <label htmlFor="notes" className="font-mono text-xs uppercase tracking-widest text-accent">
          Notes
        </label>
        <textarea
          id="notes"
          value={draft}
          rows={8}
          onChange={(e) => setDraft(e.target.value)}
          placeholder="Findings, bugs, ideas…"
          className="mt-2 block w-full resize-y border border-border bg-surface px-3 py-2 text-sm text-foreground"
        />
        <button
          type="button"
          disabled={isPending || draft === saved}
          onClick={() =>
            startTransition(async () => {
              await saveNotes(slug, draft);
              setSaved(draft);
            })
          }
          className="mt-2 border border-accent bg-accent px-3 py-1.5 text-sm font-medium text-accent-foreground transition hover:opacity-90 disabled:opacity-40"
        >
          {draft === saved ? "Saved" : "Save notes"}
        </button>
      </section>
    </div>
  );
}
