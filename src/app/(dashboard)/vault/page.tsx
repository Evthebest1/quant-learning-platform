import Link from "next/link";
import { getSupabaseClient } from "@/lib/supabase/server";
import { getVisitorId } from "@/lib/visitor";
import { getProjectProgress } from "@/lib/queries/projects";
import { EmptyState } from "@/components/ui/EmptyState";

export const dynamic = "force-dynamic";

const STATUS_LABEL: Record<string, string> = {
  not_started: "Not started",
  in_progress: "In progress",
  done: "Done",
};

export default async function VaultPage() {
  const supabase = getSupabaseClient();
  const [{ data: projects, error }, progress] = await Promise.all([
    supabase
      .from("projects")
      .select("id, slug, title, description_md, tools_tags, milestones")
      .order("id"),
    getProjectProgress(await getVisitorId()),
  ]);
  if (error) throw error;

  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Project Vault</h1>
      {!projects || projects.length === 0 ? (
        <div className="mt-6">
          <EmptyState
            title="No projects yet"
            description="Run the seed script to load the 10 project briefs."
          />
        </div>
      ) : (
        <div className="mt-6 grid gap-4 sm:grid-cols-2">
          {projects.map((p) => {
            const mine = progress.get(p.id);
            const status = mine?.status ?? "not_started";
            const labels = (p.milestones as { label: string }[]).map((m) => m.label);
            const done = labels.filter((l) => mine?.done_milestones.includes(l)).length;
            return (
            <Link
              key={p.id}
              href={`/vault/${p.slug}`}
              className="block border border-border bg-surface p-4 transition hover:border-accent"
            >
              <div className="flex items-center justify-between font-mono text-xs">
                <span className="uppercase tracking-widest text-accent">
                  {STATUS_LABEL[status] ?? status}
                </span>
                <span className="text-muted">
                  {done}/{labels.length} milestones
                </span>
              </div>
              <p className="mt-1 text-sm font-medium text-foreground">
                {p.title}
              </p>
              <p className="mt-1 text-xs text-muted">{p.description_md}</p>
              <div className="mt-3 flex flex-wrap gap-1.5">
                {(p.tools_tags as string[]).map((t) => (
                  <span key={t} className="border border-border px-1.5 py-0.5 font-mono text-[11px] text-muted">
                    {t}
                  </span>
                ))}
              </div>
            </Link>
            );
          })}
        </div>
      )}
    </div>
  );
}
