import { login } from "./actions";

export default async function LoginPage({
  searchParams,
}: {
  searchParams: Promise<{ from?: string; error?: string }>;
}) {
  const { from, error } = await searchParams;

  return (
    <main className="flex min-h-screen items-center justify-center px-4">
      <div className="w-full max-w-sm border border-border bg-surface p-8">
        <p className="font-mono text-xs uppercase tracking-widest text-muted">
          Quant Desk
        </p>
        <h1 className="mt-2 text-xl font-semibold text-foreground">
          Enter password
        </h1>
        <form action={login} className="mt-6 space-y-4">
          <input type="hidden" name="from" value={from ?? "/roadmap"} />
          <input
            type="password"
            name="password"
            autoFocus
            required
            autoComplete="current-password"
            className="w-full border border-border bg-background px-3 py-2 font-mono text-sm text-foreground outline-none focus:border-accent"
            placeholder="••••••••"
          />
          {error && <p className="text-sm text-danger">Incorrect password.</p>}
          <button
            type="submit"
            className="w-full bg-accent px-3 py-2 text-sm font-medium text-accent-foreground transition hover:opacity-90"
          >
            Unlock
          </button>
        </form>
      </div>
    </main>
  );
}
