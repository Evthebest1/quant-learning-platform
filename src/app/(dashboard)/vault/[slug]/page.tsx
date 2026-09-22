import { notFound } from "next/navigation";
import { getSupabaseClient } from "@/lib/supabase/server";
import { renderLessonMarkdown } from "@/lib/markdown";

export const dynamic = "force-dynamic";

export default async function ProjectPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const supabase = getSupabaseClient();
  const { data: project, error } = await supabase
    .from("projects")
    .select("*")
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw error;
  if (!project) notFound();

  const briefHtml = await renderLessonMarkdown(project.brief_md);

  return (
    <article>
      <h1 className="text-xl font-semibold text-foreground">{project.title}</h1>
      <div
        className="prose-lesson prose prose-invert mt-6 max-w-none"
        dangerouslySetInnerHTML={{ __html: briefHtml }}
      />
    </article>
  );
}
