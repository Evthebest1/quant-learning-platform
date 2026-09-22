// Renders one lesson markdown file through the real KaTeX/Shiki pipeline to
// a standalone HTML file, with no database needed — useful for spot-checking
// content quality as new stages get authored.
// Usage: npm run preview-lesson -- <path-to-lesson.md>
import { writeFileSync } from "fs";
import path from "path";
import { parseLessonFile } from "./parse-lesson";
import { renderLessonMarkdown } from "../src/lib/markdown";

async function main() {
  const filePath = process.argv[2];
  if (!filePath) {
    throw new Error("Usage: npm run preview-lesson -- <path-to-lesson.md>");
  }

  const lesson = parseLessonFile(path.resolve(filePath));
  const [theoryHtml, examplesHtml, problemsHtml, solutionsHtml] = await Promise.all([
    renderLessonMarkdown(lesson.theory_md),
    renderLessonMarkdown(lesson.examples_md),
    renderLessonMarkdown(lesson.problems_md),
    renderLessonMarkdown(lesson.solutions_md),
  ]);

  const html = `<!DOCTYPE html>
<html><head><meta charset="utf-8"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<style>
body { background:#0a0a0a; color:#e8e8e6; font-family: sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; line-height: 1.6; }
h2 { color: #f0a03c; text-transform: uppercase; font-size: 12px; letter-spacing: 0.1em; margin-top: 40px; }
pre { background:#161616; padding: 12px; overflow-x: auto; border: 1px solid #262626; }
code { font-family: monospace; }
</style>
</head><body>
<h1>${lesson.title}</h1>
<h2>Theory</h2>${theoryHtml}
<h2>Examples</h2>${examplesHtml}
<h2>Problems</h2>${problemsHtml}
<h2>Solutions</h2>${solutionsHtml}
</body></html>`;

  const outPath = path.resolve("preview.html");
  writeFileSync(outPath, html);
  console.log("Wrote", outPath);
}

main();
