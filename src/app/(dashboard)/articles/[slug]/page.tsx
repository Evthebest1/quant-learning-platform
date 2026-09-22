import { notFound } from "next/navigation";
import { getSupabaseClient } from "@/lib/supabase/server";
import { renderLessonMarkdown } from "@/lib/markdown";

export const dynamic = "force-dynamic";

export default async function ArticlePage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const supabase = getSupabaseClient();
  const { data: article, error } = await supabase
    .from("articles")
    .select("*")
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw error;
  if (!article) notFound();

  const html = await renderLessonMarkdown(article.body_md);

  return (
    <article>
      <p className="font-mono text-xs uppercase tracking-widest text-muted">
        {article.topic_tag}
      </p>
      <h1 className="mt-1 text-xl font-semibold text-foreground">
        {article.title}
      </h1>
      <p className="mt-1 font-mono text-xs text-muted">
        {article.published_date}
      </p>
      <div
        className="prose-lesson prose prose-invert mt-8 max-w-none"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    </article>
  );
}
