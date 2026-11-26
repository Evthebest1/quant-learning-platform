import "server-only";
import { getSupabaseClient } from "@/lib/supabase/server";
import { getVisitorId } from "@/lib/visitor";
import type { LessonRow, ModuleRow } from "@/types/db";

export async function getLessonBySlug(moduleSlug: string, lessonSlug: string) {
  const supabase = getSupabaseClient();

  const { data: courseModule, error: moduleError } = await supabase
    .from("modules")
    .select("*")
    .eq("slug", moduleSlug)
    .maybeSingle();
  if (moduleError) throw moduleError;
  if (!courseModule) return null;

  const { data: lesson, error: lessonError } = await supabase
    .from("lessons")
    .select("*")
    .eq("module_id", courseModule.id)
    .eq("slug", lessonSlug)
    .maybeSingle();
  if (lessonError) throw lessonError;
  if (!lesson) return null;

  const { data: completion } = await supabase
    .from("progress_lessons")
    .select("lesson_id")
    .eq("visitor_id", await getVisitorId())
    .eq("lesson_id", lesson.id)
    .maybeSingle();

  return {
    module: courseModule as ModuleRow,
    lesson: lesson as LessonRow,
    isComplete: !!completion,
  };
}

export interface ChapterLesson {
  slug: string;
  title: string;
  order_in_module: number;
  isComplete: boolean;
}

export async function getModuleLessons(
  moduleId: number
): Promise<ChapterLesson[]> {
  const supabase = getSupabaseClient();

  const { data: lessons, error } = await supabase
    .from("lessons")
    .select("id, slug, title, order_in_module")
    .eq("module_id", moduleId)
    .order("order_in_module", { ascending: true });
  if (error) throw error;
  const rows = lessons ?? [];

  const { data: done } = await supabase
    .from("progress_lessons")
    .select("lesson_id")
    .eq("visitor_id", await getVisitorId())
    .in(
      "lesson_id",
      rows.map((l) => l.id)
    );
  const doneIds = new Set((done ?? []).map((d) => d.lesson_id));

  return rows.map((l) => ({
    slug: l.slug,
    title: l.title,
    order_in_module: l.order_in_module,
    isComplete: doneIds.has(l.id),
  }));
}

interface AdjacentRef {
  moduleSlug: string;
  lessonSlug: string;
}

export async function getAdjacentLessons(
  moduleId: number,
  orderInModule: number
): Promise<{ prev: AdjacentRef | null; next: AdjacentRef | null }> {
  const supabase = getSupabaseClient();

  const { data: modules } = await supabase
    .from("modules")
    .select("id, stage, order_in_stage, slug")
    .order("stage", { ascending: true })
    .order("order_in_stage", { ascending: true });

  const moduleList = modules ?? [];
  const moduleOrder = new Map(moduleList.map((m, i) => [m.id, i]));
  const moduleSlugById = new Map(moduleList.map((m) => [m.id, m.slug]));

  const { data: lessons } = await supabase
    .from("lessons")
    .select("id, module_id, order_in_module, slug");

  const sorted = (lessons ?? []).slice().sort((a, b) => {
    const ma = moduleOrder.get(a.module_id) ?? 0;
    const mb = moduleOrder.get(b.module_id) ?? 0;
    if (ma !== mb) return ma - mb;
    return a.order_in_module - b.order_in_module;
  });

  const currentIndex = sorted.findIndex(
    (l) => l.module_id === moduleId && l.order_in_module === orderInModule
  );
  if (currentIndex === -1) return { prev: null, next: null };

  const prevRow = currentIndex > 0 ? sorted[currentIndex - 1] : null;
  const nextRow =
    currentIndex < sorted.length - 1 ? sorted[currentIndex + 1] : null;

  return {
    prev: prevRow
      ? {
          moduleSlug: moduleSlugById.get(prevRow.module_id)!,
          lessonSlug: prevRow.slug,
        }
      : null,
    next: nextRow
      ? {
          moduleSlug: moduleSlugById.get(nextRow.module_id)!,
          lessonSlug: nextRow.slug,
        }
      : null,
  };
}
