import { readFileSync, readdirSync, existsSync } from "fs";
import path from "path";
import { createClient } from "@supabase/supabase-js";
import { parseLessonFile } from "./parse-lesson";

const ROOT = path.resolve(__dirname, "..");
const CONTENT_ROOT = path.join(ROOT, "supabase", "seed", "content", "stage-1");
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
    const moduleContentDir = path.join(CONTENT_ROOT, mod.slug);
    if (!existsSync(moduleContentDir)) continue; // not seeded yet (Stages 2-7)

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
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
