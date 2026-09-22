import { renderLessonMarkdown } from "@/lib/markdown";
import { SolutionReveal } from "./SolutionReveal";

const proseClass =
  "prose-lesson prose prose-invert max-w-none prose-pre:border prose-pre:border-border prose-pre:bg-transparent prose-pre:p-0";

export async function LessonContent({
  theoryMd,
  examplesMd,
  problemsMd,
  solutionsMd,
}: {
  theoryMd: string;
  examplesMd: string;
  problemsMd: string;
  solutionsMd: string;
}) {
  const [theoryHtml, examplesHtml, problemsHtml, solutionsHtml] =
    await Promise.all([
      renderLessonMarkdown(theoryMd),
      renderLessonMarkdown(examplesMd),
      renderLessonMarkdown(problemsMd),
      renderLessonMarkdown(solutionsMd),
    ]);

  return (
    <div className="space-y-10">
      <section>
        <h2 className="mb-3 font-mono text-xs uppercase tracking-widest text-accent">
          Theory
        </h2>
        <div className={proseClass} dangerouslySetInnerHTML={{ __html: theoryHtml }} />
      </section>
      <section>
        <h2 className="mb-3 font-mono text-xs uppercase tracking-widest text-accent">
          Examples
        </h2>
        <div className={proseClass} dangerouslySetInnerHTML={{ __html: examplesHtml }} />
      </section>
      <section>
        <h2 className="mb-3 font-mono text-xs uppercase tracking-widest text-accent">
          Problems
        </h2>
        <div className={proseClass} dangerouslySetInnerHTML={{ __html: problemsHtml }} />
      </section>
      <SolutionReveal html={solutionsHtml} />
    </div>
  );
}
