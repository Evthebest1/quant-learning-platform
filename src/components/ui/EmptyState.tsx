export function EmptyState({
  title,
  description,
}: {
  title: string;
  description: string;
}) {
  return (
    <div className="border border-dashed border-border bg-surface px-6 py-16 text-center">
      <p className="font-mono text-xs uppercase tracking-widest text-accent">
        Coming soon
      </p>
      <h2 className="mt-2 text-lg font-medium text-foreground">{title}</h2>
      <p className="mx-auto mt-2 max-w-md text-sm text-muted">{description}</p>
    </div>
  );
}
