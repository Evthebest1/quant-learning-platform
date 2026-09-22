"use client";

export default function DashboardError({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  return (
    <div className="border border-danger/40 bg-surface p-6">
      <p className="font-mono text-xs uppercase tracking-widest text-danger">
        Something went wrong
      </p>
      <p className="mt-2 text-sm text-foreground">{error.message}</p>
      <p className="mt-2 text-xs text-muted">
        If this mentions Supabase, check that NEXT_PUBLIC_SUPABASE_URL and
        SUPABASE_SERVICE_ROLE_KEY are set in .env.local (and in Vercel, once
        deployed).
      </p>
      <button
        type="button"
        onClick={reset}
        className="mt-4 border border-border px-3 py-1.5 text-sm text-muted transition hover:text-foreground"
      >
        Try again
      </button>
    </div>
  );
}
