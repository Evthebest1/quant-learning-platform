import Link from "next/link";
import { getSupabaseClient } from "@/lib/supabase/server";
import { EmptyState } from "@/components/ui/EmptyState";

export const dynamic = "force-dynamic";

const STATUS_LABEL: Record<string, string> = {
  not_started: "Not started",
  in_progress: "In progress",
  done: "Done",
};

export default async function VaultPage() {
  const supabase = getSupabaseClient();
  const { data: projects, error } = await supabase
    .from("projects")
    .select("id, slug, title, description_md, status, tools_tags");
  if (error) throw error;

  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Project Vault</h1>
      {!projects || projects.length === 0 ? (
        <div className="mt-6">
          <EmptyState
            title="No projects yet"
            description="The 10 seed projects (options pricer, backtesting engine, portfolio optimizer, and more) plus the Pyodide notebook land in a later build phase."
          />
        </div>
      ) : (
        <div className="mt-6 grid gap-4 sm:grid-cols-2">
          {projects.map((p) => (
            <Link
              key={p.id}
              href={`/vault/${p.slug}`}
              className="block border border-border bg-surface p-4 transition hover:border-accent"
            >
              <p className="font-mono text-xs uppercase tracking-widest text-accent">
                {STATUS_LABEL[p.status] ?? p.status}
              </p>
              <p className="mt-1 text-sm font-medium text-foreground">
                {p.title}
              </p>
              <p className="mt-1 text-xs text-muted">{p.description_md}</p>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
