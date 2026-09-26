// Every ![alt](/diagrams/...) in content must exist and have alt text; every
// file in public/diagrams must be referenced (no orphans).
import { existsSync, readdirSync, readFileSync, statSync } from "fs";
import path from "path";

const ROOT = path.resolve(__dirname, "..");
const CONTENT = path.join(ROOT, "supabase", "seed", "content");
const PUBLIC = path.join(ROOT, "public");

function walk(dir: string, ext: string): string[] {
  if (!existsSync(dir)) return [];
  return readdirSync(dir).flatMap((e) => {
    const full = path.join(dir, e);
    return statSync(full).isDirectory() ? walk(full, ext) : e.endsWith(ext) ? [full] : [];
  });
}

const referenced = new Set<string>();
let failures = 0;
for (const file of walk(CONTENT, ".md")) {
  for (const m of readFileSync(file, "utf-8").matchAll(/!\[([^\]]*)\]\(([^)\s]+)\)/g)) {
    const [, alt, src] = m;
    const rel = path.relative(CONTENT, file);
    if (!src.startsWith("/diagrams/")) {
      console.error(`FAIL ${rel}: image outside /diagrams: ${src}`);
      failures++;
      continue;
    }
    referenced.add(src);
    if (!existsSync(path.join(PUBLIC, src))) {
      console.error(`FAIL ${rel}: missing ${src}`);
      failures++;
    }
    if (alt.trim().length < 10) {
      console.error(`FAIL ${rel}: alt text too short for ${src}`);
      failures++;
    }
  }
}
for (const f of walk(path.join(PUBLIC, "diagrams"), ".svg")) {
  const src = "/" + path.relative(PUBLIC, f).split(path.sep).join("/");
  if (!referenced.has(src)) {
    console.error(`FAIL orphan diagram: ${src}`);
    failures++;
  }
}
console.log(`\n${referenced.size} diagrams referenced, ${failures} failures.`);
if (failures) process.exit(1);
