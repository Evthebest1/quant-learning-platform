// Verifies every lesson's Problems section has the same number of numbered
// problems as its Solutions section has numbered solutions — catches a
// plausible content-writing slip (a problem left unsolved, or a stray
// duplicate number) that the section-format check doesn't look for.
import { readdirSync, statSync } from "fs";
import path from "path";
import { parseLessonFile } from "./parse-lesson";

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

function extractNumbers(text: string, label: "Problem" | "Solution"): number[] {
  const pattern = new RegExp(`\\*\\*${label}\\s+(\\d+)`, "gi");
  const numbers: number[] = [];
  let match: RegExpExecArray | null;
  while ((match = pattern.exec(text))) numbers.push(Number(match[1]));
  return numbers;
}

function main() {
  const files = readdirSync(CONTENT_ROOT)
    .filter((d) => d.startsWith("stage-"))
    .flatMap((d) => walk(path.join(CONTENT_ROOT, d)))
    .sort();
  let failures = 0;

  for (const file of files) {
    const lesson = parseLessonFile(file);
    const problemNumbers = extractNumbers(lesson.problems_md, "Problem");
    const solutionNumbers = extractNumbers(lesson.solutions_md, "Solution");

    const problemSet = new Set(problemNumbers);
    const solutionSet = new Set(solutionNumbers);
    const missingSolutions = [...problemSet].filter((n) => !solutionSet.has(n));
    const extraSolutions = [...solutionSet].filter((n) => !problemSet.has(n));

    if (problemNumbers.length === 0) {
      console.error(`FAIL ${path.relative(CONTENT_ROOT, file)}: no numbered problems found`);
      failures++;
      continue;
    }

    if (missingSolutions.length > 0 || extraSolutions.length > 0) {
      console.error(
        `FAIL ${path.relative(CONTENT_ROOT, file)}: ${problemNumbers.length} problems, ${solutionNumbers.length} solutions` +
          (missingSolutions.length ? ` — missing solution(s) for: ${missingSolutions.join(", ")}` : "") +
          (extraSolutions.length ? ` — extra solution(s) with no problem: ${extraSolutions.join(", ")}` : "")
      );
      failures++;
    }
  }

  console.log(`\nChecked ${files.length} lesson files, ${failures} mismatches.`);
  if (failures > 0) process.exit(1);
}

main();
