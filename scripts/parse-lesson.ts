import { readFileSync } from "fs";
import path from "path";
import matter from "gray-matter";

export const REQUIRED_SECTIONS = [
  "Theory",
  "Examples",
  "Problems",
  "Solutions",
] as const;

export interface ParsedLesson {
  slug: string;
  title: string;
  order: number;
  est_minutes: number | null;
  theory_md: string;
  examples_md: string;
  problems_md: string;
  solutions_md: string;
}

export function splitSections(
  body: string
): Record<(typeof REQUIRED_SECTIONS)[number], string> {
  const pattern = /^##\s+(Theory|Examples|Problems|Solutions)\s*$/gm;
  const matches = [...body.matchAll(pattern)];

  if (matches.length !== REQUIRED_SECTIONS.length) {
    throw new Error(
      `Expected exactly the 4 sections (${REQUIRED_SECTIONS.join(
        ", "
      )}), found ${matches.length} matching headings.`
    );
  }

  const result: Partial<Record<(typeof REQUIRED_SECTIONS)[number], string>> =
    {};

  matches.forEach((match, i) => {
    const sectionName = match[1] as (typeof REQUIRED_SECTIONS)[number];
    const start = match.index! + match[0].length;
    const end = i + 1 < matches.length ? matches[i + 1].index! : body.length;
    result[sectionName] = body.slice(start, end).trim();
  });

  for (const section of REQUIRED_SECTIONS) {
    if (!result[section]) {
      throw new Error(`Missing or empty section: ## ${section}`);
    }
  }

  return result as Record<(typeof REQUIRED_SECTIONS)[number], string>;
}

export function parseLessonFile(filePath: string): ParsedLesson {
  const raw = readFileSync(filePath, "utf-8");
  const { data, content } = matter(raw);
  const sections = splitSections(content);
  const filename = path.basename(filePath, ".md");
  const slug = filename.replace(/^\d+-/, "");

  if (typeof data.title !== "string" || typeof data.order !== "number") {
    throw new Error(
      `Invalid frontmatter in ${filePath}: needs a string "title" and a numeric "order".`
    );
  }

  return {
    slug,
    title: data.title,
    order: data.order,
    est_minutes: typeof data.est_minutes === "number" ? data.est_minutes : null,
    theory_md: sections.Theory,
    examples_md: sections.Examples,
    problems_md: sections.Problems,
    solutions_md: sections.Solutions,
  };
}
