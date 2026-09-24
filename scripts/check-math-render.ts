// Renders every seeded lesson's four sections through the real KaTeX
// pipeline and fails if any produces a katex-error span — the definitive
// check for math-rendering correctness (format validation in check-content
// only checks that the four headings exist, not that the math inside them
// is valid).
import { readdirSync, readFileSync, statSync } from "fs";
import path from "path";
import matter from "gray-matter";
import { parseLessonFile } from "./parse-lesson";
import { renderLessonMarkdown } from "../src/lib/markdown";

const CONTENT_ROOT = path.resolve(__dirname, "..", "supabase", "seed", "content");

function walk(dir: string): string[] {
  let files: string[] = [];
  for (const entry of readdirSync(dir)) {
    const full = path.join(dir, entry);
    if (statSync(full).isDirectory()) files = files.concat(walk(full));
    else if (entry.endsWith(".md")) files.push(full);
  }
  return files;
}

function extractErrors(html: string): string[] {
  const errors: string[] = [];
  const pattern = /title="(ParseError:[^"]*)"/g;
  let match: RegExpExecArray | null;
  while ((match = pattern.exec(html))) {
    errors.push(match[1].replace(/&#x27;/g, "'"));
  }
  return errors;
}

// A mis-paired math span (e.g. a stray currency "$" swallowing prose into
// math mode) often parses "successfully" — KaTeX just renders each word as
// a separate math variable with no inter-word spacing. That doesn't throw a
// ParseError, so catch it independently: strip tags/whitespace-bearing
// elements and look for a run of 20+ letters with no space, which is never
// a real English word or math variable.
function findMashedRuns(html: string): string[] {
  const plainText = html
    .replace(/<annotation[\s\S]*?<\/annotation>/g, "") // raw TeX source, not rendered text
    .replace(/<pre[\s\S]*?<\/pre>/g, "") // code blocks: long identifiers like RandomForestClassifier are fine
    .replace(/<code[\s\S]*?<\/code>/g, "") // inline code
    .replace(/<[^>]+>/g, "");
  const matches = plainText.match(/[A-Za-z]{20,}/g) ?? [];
  return matches;
}

// A stray/missing "$" that happens to pair up with the next one renders as
// short valid math, so neither check above sees it. Math never spans lines
// in these files (display $$ blocks aside), so an odd count of unescaped "$"
// on a prose line is always a delimiter bug.
function findUnbalancedLines(source: string): string[] {
  const bad: string[] = [];
  let inCode = false;
  source.split("\n").forEach((line, i) => {
    if (line.trimStart().startsWith("```")) {
      inCode = !inCode;
      return;
    }
    if (inCode) return;
    const stripped = line.replaceAll("\\$", "").replace(/`[^`]*`/g, "").replaceAll("$$", "");
    if ((stripped.match(/\$/g) ?? []).length % 2) bad.push(`line ${i + 1}: ${line.slice(0, 100)}`);
  });
  return bad;
}

async function main() {
  const files = walk(CONTENT_ROOT).sort();
  let totalErrors = 0;

  for (const file of files) {
    const unbalanced = findUnbalancedLines(readFileSync(file, "utf-8"));
    if (unbalanced.length > 0) {
      totalErrors += unbalanced.length;
      console.error(`FAIL ${path.relative(CONTENT_ROOT, file)} [unbalanced $]:`);
      for (const l of unbalanced) console.error(`  ${l}`);
    }

    // Lessons render per section; articles/practice/projects render whole.
    let sections: [string, string][];
    if (path.relative(CONTENT_ROOT, file).startsWith("stage-")) {
      const lesson = parseLessonFile(file);
      sections = [
        ["Theory", lesson.theory_md],
        ["Examples", lesson.examples_md],
        ["Problems", lesson.problems_md],
        ["Solutions", lesson.solutions_md],
      ];
    } else {
      sections = [["Body", matter(readFileSync(file, "utf-8")).content]];
    }

    for (const [name, md] of sections) {
      const html = await renderLessonMarkdown(md);
      const errors = extractErrors(html);
      const mashed = findMashedRuns(html);
      if (errors.length > 0 || mashed.length > 0) {
        totalErrors += errors.length + mashed.length;
        console.error(`FAIL ${path.relative(CONTENT_ROOT, file)} [${name}]:`);
        for (const err of errors) console.error(`  parse error: ${err}`);
        for (const run of mashed) console.error(`  mashed run: ${run}`);
      }
    }
  }

  console.log(`\nRendered ${files.length} content files. ${totalErrors} KaTeX parse errors found.`);
  if (totalErrors > 0) process.exit(1);
}

main();
