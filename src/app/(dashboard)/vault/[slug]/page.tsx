import Link from "next/link";
import { notFound } from "next/navigation";
import { getSupabaseClient } from "@/lib/supabase/server";
import { getVisitorId } from "@/lib/visitor";
import { getProjectProgress } from "@/lib/queries/projects";
import { renderLessonMarkdown } from "@/lib/markdown";
import { Notebook } from "@/components/vault/Notebook";
import { ProjectControls } from "@/components/vault/ProjectControls";
import type { ProjectRow } from "@/types/db";

export const dynamic = "force-dynamic";

// The brief's "## Starter code" python block seeds the first notebook cell.
function starterCode(brief: string): string {
  const section = brief.split(/^## Starter code\s*$/m)[1] ?? "";
  return section.match(/```python\s*\n([\s\S]*?)```/)?.[1]?.trimEnd() ?? "";
}

export default async function ProjectPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const supabase = getSupabaseClient();
  const { data, error } = await supabase
    .from("projects")
    .select("*")
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw error;
  if (!data) notFound();
  const project = data as ProjectRow;
  const visitorId = await getVisitorId();
  const mine = (await getProjectProgress(visitorId)).get(project.id);

  const cellsRes = await supabase
    .from("project_notebook_cells")
    .select("id, code, last_output")
    .eq("visitor_id", visitorId)
    .eq("project_id", project.id)
    .order("order_in_project")
    .order("id");
  if (cellsRes.error) throw cellsRes.error;
  let cells = cellsRes.data;
  if (!cells?.length) {
    const { data: created, error: insertError } = await supabase
      .from("project_notebook_cells")
      .insert({
        visitor_id: visitorId,
        project_id: project.id,
        order_in_project: 0,
        code: starterCode(project.brief_md),
      })
      .select("id, code, last_output");
    if (insertError) throw insertError;
    cells = created;
  }

  const briefHtml = await renderLessonMarkdown(project.brief_md);

  return (
    <article>
      <Link href="/vault" className="font-mono text-xs text-muted hover:text-accent">
        ← Vault
      </Link>
      <h1 className="mt-2 text-xl font-semibold text-foreground">{project.title}</h1>
      <p className="mt-1 text-sm text-muted">{project.description_md}</p>
      <div className="mt-2 flex flex-wrap gap-1.5">
        {project.tools_tags.map((t) => (
          <span key={t} className="border border-border px-2 py-0.5 font-mono text-xs text-muted">
            {t}
          </span>
        ))}
      </div>

      <div className="mt-8 grid gap-10 lg:grid-cols-[1fr_280px]">
        <div
          className="prose-lesson prose prose-invert max-w-none min-w-0 prose-pre:border prose-pre:border-border prose-pre:bg-transparent prose-pre:p-0"
          dangerouslySetInnerHTML={{ __html: briefHtml }}
        />
        <aside className="lg:sticky lg:top-6 lg:self-start">
          <ProjectControls
            slug={project.slug}
            status={mine?.status ?? "not_started"}
            milestones={project.milestones.map((m) => ({
              label: m.label,
              done: !!mine?.done_milestones.includes(m.label),
            }))}
            notes={mine?.notes_md ?? ""}
          />
        </aside>
      </div>

      <div className="mt-12">
        <Notebook projectId={project.id} initialCells={cells ?? []} />
      </div>
    </article>
  );
}
