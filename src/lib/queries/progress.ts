import type { ModuleWithProgress } from "@/lib/queries/modules";

// Fixed curriculum design totals — not derived from what's currently seeded,
// since most stages have module rows but no lessons yet. 238, not spec §5.1's
// headline "234": the per-module lesson counts listed there (8+10+8+9+9=44
// for Stage 1 alone, not the stated 40) sum to 238, and modules.json follows
// those per-module numbers since they're the more granular source of truth.
export const CURRICULUM_TOTAL_LESSONS = 238;
export const CURRICULUM_TOTAL_MODULES = 29;

export function getOverallProgress(modules: ModuleWithProgress[]) {
  return {
    completedLessons: modules.reduce((s, m) => s + m.completedLessonCount, 0),
    totalLessons: CURRICULUM_TOTAL_LESSONS,
    completedModules: modules.filter((m) => m.isComplete).length,
    totalModules: CURRICULUM_TOTAL_MODULES,
  };
}
