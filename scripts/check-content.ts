// Runnable check for the lesson-file parsing logic — no network/DB needed.
// Run with: npm run check-content
import { readFileSync, readdirSync, existsSync } from "fs";
import path from "path";
import { parseLessonFile } from "./parse-lesson";

const ROOT = path.resolve(__dirname, "..");
const CONTENT_ROOT = path.join(ROOT, "supabase", "seed", "content");
const MODULES_JSON = path.join(ROOT, "supabase", "seed", "modules.json");

interface ModuleSeed {
  stage: number;
  slug: string;
  lesson_count: number;
}

function main() {
  const modules: ModuleSeed[] = JSON.parse(readFileSync(MODULES_JSON, "utf-8"));
  let failures = 0;
  let totalChecked = 0;

  for (const mod of modules) {
    const dir = path.join(CONTENT_ROOT, `stage-${mod.stage}`, mod.slug);
    if (!existsSync(dir)) {
      console.log(`  (skip) ${mod.slug}: no content directory yet`);
      continue;
    }

    const files = readdirSync(dir).filter((f) => f.endsWith(".md")).sort();

    if (files.length !== mod.lesson_count) {
      console.error(
        `FAIL ${mod.slug}: expected ${mod.lesson_count} lesson files, found ${files.length}`
      );
      failures++;
    }

    const seenOrders = new Set<number>();
    for (const file of files) {
      totalChecked++;
      try {
        const lesson = parseLessonFile(path.join(dir, file));
        if (seenOrders.has(lesson.order)) {
          throw new Error(`duplicate order ${lesson.order}`);
        }
        seenOrders.add(lesson.order);
      } catch (err) {
        console.error(`FAIL ${mod.slug}/${file}: ${(err as Error).message}`);
        failures++;
      }
    }
    console.log(`  OK ${mod.slug}: ${files.length} lessons parse cleanly`);
  }

  console.log(`\nChecked ${totalChecked} lesson files, ${failures} failures.`);
  if (failures > 0) process.exit(1);
}

main();
