// Whole-section reveal, not per-problem, and needs no JS — a native
// <details> element. Upgrade to per-problem reveal only if that's actually
// wanted later.
export function SolutionReveal({ html }: { html: string }) {
  return (
    <section>
      <details className="group border border-border bg-surface">
        <summary className="cursor-pointer select-none px-4 py-3 font-mono text-xs uppercase tracking-widest text-accent">
          Show solutions
        </summary>
        <div
          className="prose-lesson prose prose-invert max-w-none border-t border-border px-4 py-4 prose-pre:border prose-pre:border-border prose-pre:bg-transparent prose-pre:p-0"
          dangerouslySetInnerHTML={{ __html: html }}
        />
      </details>
    </section>
  );
}
