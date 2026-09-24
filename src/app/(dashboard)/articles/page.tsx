import Link from "next/link";
import { getSupabaseClient } from "@/lib/supabase/server";
import { EmptyState } from "@/components/ui/EmptyState";
import { TOPIC_LABELS } from "@/lib/articles";

export const dynamic = "force-dynamic";

export default async function ArticlesPage({
  searchParams,
}: {
  searchParams: Promise<{ tag?: string }>;
}) {
  const { tag } = await searchParams;
  const supabase = getSupabaseClient();
  let query = supabase
    .from("articles")
    .select("id, slug, title, published_date, topic_tag")
    .order("published_date", { ascending: false });
  if (tag) query = query.eq("topic_tag", tag);
  const { data: articles, error } = await query;
  if (error) throw error;

  const chip = (label: string, value?: string) => {
    const active = tag === value;
    return (
      <Link
        key={label}
        href={value ? `/articles?tag=${value}` : "/articles"}
        className={`border px-3 py-1 font-mono text-xs transition ${
          active
            ? "border-accent bg-accent/10 text-accent"
            : "border-border text-muted hover:border-accent hover:text-foreground"
        }`}
      >
        {label}
      </Link>
    );
  };

  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Articles</h1>
      <div className="mt-4 flex flex-wrap gap-2">
        {chip("All")}
        {Object.entries(TOPIC_LABELS).map(([value, label]) => chip(label, value))}
      </div>
      {!articles || articles.length === 0 ? (
        <div className="mt-6">
          <EmptyState
            title="No articles here"
            description="Nothing matches this topic yet."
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
                {a.topic_tag ? ` · ${TOPIC_LABELS[a.topic_tag] ?? a.topic_tag}` : ""}
              </p>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
