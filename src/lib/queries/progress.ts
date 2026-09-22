import "server-only";
import { getSupabaseClient } from "@/lib/supabase/server";

// Fixed curriculum design totals — not derived from what's currently seeded,
// since most stages have module rows but no lessons yet. 238, not spec §5.1's
// headline "234": the per-module lesson counts listed there (8+10+8+9+9=44
// for Stage 1 alone, not the stated 40) sum to 238, and modules.json follows
// those per-module numbers since they're the more granular source of truth.
export const CURRICULUM_TOTAL_LESSONS = 238;
export const CURRICULUM_TOTAL_MODULES = 29;

export async function getOverallProgress() {
  const supabase = getSupabaseClient();

  const { count: completedLessons, error: lessonsError } = await supabase
    .from("progress_lessons")
    .select("*", { count: "exact", head: true });
  if (lessonsError) throw lessonsError;

  const { count: completedModules, error: modulesError } = await supabase
    .from("progress_modules")
    .select("*", { count: "exact", head: true })
    .not("completed_at", "is", null);
  if (modulesError) throw modulesError;

  return {
    completedLessons: completedLessons ?? 0,
    totalLessons: CURRICULUM_TOTAL_LESSONS,
    completedModules: completedModules ?? 0,
    totalModules: CURRICULUM_TOTAL_MODULES,
  };
}
