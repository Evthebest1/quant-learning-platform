"use server";

import { revalidatePath } from "next/cache";
import { getSupabaseClient } from "@/lib/supabase/server";

export async function markLessonComplete(
  lessonId: number,
  moduleSlug: string,
  lessonSlug: string,
) {
  const supabase = getSupabaseClient();
  const { error } = await supabase
    .from("progress_lessons")
    .upsert({ lesson_id: lessonId }, { onConflict: "lesson_id" });
  if (error) throw error;

  revalidatePath(`/roadmap/${moduleSlug}/${lessonSlug}`);
  revalidatePath("/roadmap");
  revalidatePath("/progress");
}

export async function markLessonIncomplete(
  lessonId: number,
  moduleSlug: string,
  lessonSlug: string,
) {
  const supabase = getSupabaseClient();
  const { error } = await supabase
    .from("progress_lessons")
    .delete()
    .eq("lesson_id", lessonId);
  if (error) throw error;

  revalidatePath(`/roadmap/${moduleSlug}/${lessonSlug}`);
  revalidatePath("/roadmap");
  revalidatePath("/progress");
}

// Called on every lesson page load so the roadmap can resume here. Errors are
// ignored: a missing table (migration 0002 not run) must not break the lesson.
export async function recordLessonOpened(moduleId: number, lessonId: number) {
  const supabase = getSupabaseClient();
  await supabase
    .from("progress_last_lesson")
    .upsert(
      {
        module_id: moduleId,
        lesson_id: lessonId,
        opened_at: new Date().toISOString(),
      },
      { onConflict: "module_id" },
    );
}
