import { readFileSync, readdirSync, existsSync } from "fs";
import path from "path";
import { createClient, type SupabaseClient } from "@supabase/supabase-js";
import matter from "gray-matter";
import { parseLessonFile } from "./parse-lesson";

const ROOT = path.resolve(__dirname, "..");
const CONTENT_ROOT = path.join(ROOT, "supabase", "seed", "content");
const MODULES_JSON = path.join(ROOT, "supabase", "seed", "modules.json");

interface ModuleSeed {
  stage: number;
  order_in_stage: number;
  name: string;
  slug: string;
  est_hours: number | null;
  lesson_count: number;
  track_note: string | null;
}

async function main() {
  const url = process.env.NEXT_PUBLIC_SUPABASE_URL;
  const serviceRoleKey = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !serviceRoleKey) {
    throw new Error(
      "Set NEXT_PUBLIC_SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in .env.local before seeding."
    );
  }

  const supabase = createClient(url, serviceRoleKey, {
    auth: { persistSession: false },
  });

  const modules: ModuleSeed[] = JSON.parse(readFileSync(MODULES_JSON, "utf-8"));

  console.log(`Seeding ${modules.length} modules...`);
  const { data: upsertedModules, error: moduleUpsertError } = await supabase
    .from("modules")
    .upsert(modules, { onConflict: "slug" })
    .select("id, slug");
  if (moduleUpsertError) throw moduleUpsertError;

  const moduleIdBySlug = new Map(
    (upsertedModules ?? []).map((m) => [m.slug, m.id])
  );

  let totalLessonsSeeded = 0;

  for (const mod of modules) {
    const moduleContentDir = path.join(CONTENT_ROOT, `stage-${mod.stage}`, mod.slug);
    if (!existsSync(moduleContentDir)) continue; // not seeded yet

    const moduleId = moduleIdBySlug.get(mod.slug);
    if (!moduleId) throw new Error(`Module ${mod.slug} was not upserted correctly.`);

    const files = readdirSync(moduleContentDir)
      .filter((f) => f.endsWith(".md"))
      .sort();
    console.log(`  ${mod.slug}: ${files.length} lesson files`);

    const lessonRows = files.map((file) => {
      const parsed = parseLessonFile(path.join(moduleContentDir, file));
      return {
        module_id: moduleId,
        order_in_module: parsed.order,
        title: parsed.title,
        slug: parsed.slug,
        theory_md: parsed.theory_md,
        examples_md: parsed.examples_md,
        problems_md: parsed.problems_md,
        solutions_md: parsed.solutions_md,
        est_minutes: parsed.est_minutes,
      };
    });

    const { error: lessonUpsertError } = await supabase
      .from("lessons")
      .upsert(lessonRows, { onConflict: "module_id,slug" });
    if (lessonUpsertError) throw lessonUpsertError;

    totalLessonsSeeded += lessonRows.length;
  }

  console.log(
    `Done. Seeded ${modules.length} modules and ${totalLessonsSeeded} lessons.`
  );

  await seedArticles(supabase);
  await seedPractice(supabase);
  await seedProjects(supabase);
}

type Client = SupabaseClient;

const mdFiles = (dir: string) =>
  existsSync(dir) ? readdirSync(dir).filter((f) => f.endsWith(".md")).sort() : [];

// Articles are written in 8 themed batches of 13 (001-013 markets, 014-026
// trading, ...). Interleave the batches across the weekly calendar so
// consecutive weeks rotate topics: batch g, item i -> week i*8 + g.
const FIRST_ARTICLE_MONDAY = Date.UTC(2024, 8, 30);

async function seedArticles(supabase: Client) {
  const dir = path.join(CONTENT_ROOT, "articles");
  const rows = mdFiles(dir).map((file) => {
    const n = Number(file.slice(0, 3));
    const { data, content } = matter(readFileSync(path.join(dir, file), "utf-8"));
    const week = ((n - 1) % 13) * 8 + Math.floor((n - 1) / 13);
    return {
      slug: file.slice(4, -3),
      title: data.title,
      topic_tag: data.topic_tag,
      published_date: new Date(FIRST_ARTICLE_MONDAY + week * 7 * 86400000)
        .toISOString()
        .slice(0, 10),
      body_md: content.trim(),
    };
  });
  if (!rows.length) return;
  const { error } = await supabase.from("articles").upsert(rows, { onConflict: "slug" });
  if (error) throw error;
  console.log(`Seeded ${rows.length} articles.`);
}

// practice/<category>.md: "### <category>-NNN [difficulty]" blocks, each with
// a "#### Solution" divider. The table has no natural key, so it's replaced
// wholesale; the daily rotation only depends on order within a category.
export function parsePracticeFile(category: string, md: string) {
  const blocks = md.split(/^### /m).slice(1);
  return blocks.map((block) => {
    const header = block.match(/^(\S+) \[(easy|medium|hard)\]\s*\n/);
    if (!header) throw new Error(`Bad practice header in ${category}: ${block.slice(0, 60)}`);
    const [prompt, solution, extra] = block.slice(header[0].length).split(/^#### Solution\s*$/m);
    if (solution === undefined || extra !== undefined) {
      throw new Error(`${header[1]}: expected exactly one "#### Solution"`);
    }
    return {
      category,
      difficulty: header[2],
      prompt_md: prompt.trim(),
      solution_md: solution.trim(),
    };
  });
}

async function seedPractice(supabase: Client) {
  const dir = path.join(CONTENT_ROOT, "practice");
  const rows = mdFiles(dir).flatMap((file) =>
    parsePracticeFile(file.slice(0, -3), readFileSync(path.join(dir, file), "utf-8"))
  );
  if (!rows.length) return;
  const { error: delError } = await supabase.from("practice_problems").delete().gte("id", 0);
  if (delError) throw delError;
  const { error } = await supabase.from("practice_problems").insert(rows);
  if (error) throw error;
  console.log(`Seeded ${rows.length} practice problems.`);
}

// Projects carry user state (status, notes, milestone ticks): only content
// fields are overwritten, and milestone "done" flags survive by label.
async function seedProjects(supabase: Client) {
  const dir = path.join(CONTENT_ROOT, "projects");
  const files = mdFiles(dir);
  if (!files.length) return;
  const { data: existing, error: readError } = await supabase
    .from("projects")
    .select("slug, milestones");
  if (readError) throw readError;
  const doneBySlug = new Map(
    (existing ?? []).map((p) => [
      p.slug as string,
      new Set((p.milestones as { label: string; done: boolean }[]).filter((m) => m.done).map((m) => m.label)),
    ])
  );

  const rows = files.map((file) => {
    const { data, content } = matter(readFileSync(path.join(dir, file), "utf-8"));
    const done = doneBySlug.get(data.slug) ?? new Set<string>();
    return {
      slug: data.slug,
      title: data.title,
      description_md: data.description,
      brief_md: content.trim(),
      tools_tags: data.tools_tags ?? [],
      milestones: (data.milestones as string[]).map((label) => ({ label, done: done.has(label) })),
    };
  });
  const { error } = await supabase.from("projects").upsert(rows, { onConflict: "slug" });
  if (error) throw error;
  console.log(`Seeded ${rows.length} projects.`);
}

if (require.main === module) main().catch((err) => {
  console.error(err);
  process.exit(1);
});
