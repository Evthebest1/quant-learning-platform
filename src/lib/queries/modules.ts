import "server-only";
import { getSupabaseClient } from "@/lib/supabase/server";
import type { ModuleRow } from "@/types/db";

export interface ModuleWithProgress extends ModuleRow {
  isComplete: boolean;
  completedLessonCount: number;
  seededLessonCount: number;
  resumeLessonSlug: string | null;
}

export async function getModulesWithProgress(): Promise<
  ModuleWithProgress[]
> {
  const supabase = getSupabaseClient();

  const { data: modules, error: modulesError } = await supabase
    .from("modules")
    .select("*")
    .order("stage", { ascending: true })
    .order("order_in_stage", { ascending: true });
  if (modulesError) throw modulesError;

  const { data: progressModules, error: progressError } = await supabase
    .from("progress_modules")
    .select("module_id, completed_at");
  if (progressError) throw progressError;

  const { data: lessons, error: lessonsError } = await supabase
    .from("lessons")
    .select("id, module_id, order_in_module, slug");
  if (lessonsError) throw lessonsError;

  const { data: progressLessons, error: progressLessonsError } =
    await supabase.from("progress_lessons").select("lesson_id");
  if (progressLessonsError) throw progressLessonsError;

  // Table from migration 0002; if it hasn't been created yet, just resume at
  // each module's first lesson.
  const { data: lastOpened } = await supabase
    .from("progress_last_lesson")
    .select("module_id, lesson_id");
  const lastLessonByModule = new Map(
    (lastOpened ?? []).map((row) => [row.module_id, row.lesson_id])
  );

  const completedModuleIds = new Set(
    (progressModules ?? [])
      .filter((row) => row.completed_at != null)
      .map((row) => row.module_id)
  );

  const completedLessonIds = new Set(
    (progressLessons ?? []).map((row) => row.lesson_id)
  );

  const lessonsByModule = new Map<number, typeof lessons>();
  for (const lesson of lessons ?? []) {
    const list = lessonsByModule.get(lesson.module_id) ?? [];
    list.push(lesson);
    lessonsByModule.set(lesson.module_id, list);
  }

  return (modules ?? []).map((m: ModuleRow) => {
    const moduleLessons = (lessonsByModule.get(m.id) ?? []).slice().sort(
      (a, b) => a.order_in_module - b.order_in_module
    );
    const completedLessonCount = moduleLessons.filter((l) =>
      completedLessonIds.has(l.id)
    ).length;

    const lastId = lastLessonByModule.get(m.id);
    const resumeLesson =
      moduleLessons.find((l) => l.id === lastId) ?? moduleLessons[0];

    return {
      ...m,
      isComplete: completedModuleIds.has(m.id),
      completedLessonCount,
      seededLessonCount: moduleLessons.length,
      resumeLessonSlug: resumeLesson?.slug ?? null,
    };
  });
}

export async function getModuleBySlug(
  slug: string
): Promise<ModuleRow | null> {
  const supabase = getSupabaseClient();
  const { data, error } = await supabase
    .from("modules")
    .select("*")
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw error;
  return data;
}
