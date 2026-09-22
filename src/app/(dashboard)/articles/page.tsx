import Link from "next/link";
import { getSupabaseClient } from "@/lib/supabase/server";
import { EmptyState } from "@/components/ui/EmptyState";

export const dynamic = "force-dynamic";

export default async function ArticlesPage() {
  const supabase = getSupabaseClient();
  const { data: articles, error } = await supabase
    .from("articles")
    .select("id, slug, title, published_date, topic_tag")
    .order("published_date", { ascending: false });
  if (error) throw error;

  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Articles</h1>
      {!articles || articles.length === 0 ? (
        <div className="mt-6">
          <EmptyState
            title="No articles yet"
            description="104 weekly articles are generated in a later build phase, once Stage 1 lesson quality is proven out."
          />
        </div>
      ) : (
        <div className="mt-6 divide-y divide-border border border-border bg-surface">
          {articles.map((a) => (
            <Link
              key={a.id}
              href={`/articles/${a.slug}`}
              className="block px-4 py-3 transition hover:bg-background"
            >
              <p className="text-sm font-medium text-foreground">{a.title}</p>
              <p className="font-mono text-xs text-muted">
                {a.published_date}
                {a.topic_tag ? ` · ${a.topic_tag}` : ""}
              </p>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
