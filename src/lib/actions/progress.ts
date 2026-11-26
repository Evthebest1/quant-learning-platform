"use server";

import { revalidatePath } from "next/cache";
import { getSupabaseClient } from "@/lib/supabase/server";
import { getVisitorId } from "@/lib/visitor";

export async function markLessonComplete(
  lessonId: number,
  moduleSlug: string,
  lessonSlug: string,
) {
  const supabase = getSupabaseClient();
  const { error } = await supabase
    .from("progress_lessons")
    .upsert(
      { visitor_id: await getVisitorId(), lesson_id: lessonId },
      { onConflict: "visitor_id,lesson_id" },
    );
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
    .eq("visitor_id", await getVisitorId())
    .eq("lesson_id", lessonId);
  if (error) throw error;

  revalidatePath(`/roadmap/${moduleSlug}/${lessonSlug}`);
  revalidatePath("/roadmap");
  revalidatePath("/progress");
}

// Called on every lesson page load so the roadmap can resume here. Errors are
// ignored: resume is a nicety and must never break the lesson.
export async function recordLessonOpened(moduleId: number, lessonId: number) {
  const supabase = getSupabaseClient();
  await supabase
    .from("progress_last_lesson")
    .upsert(
      {
        visitor_id: await getVisitorId(),
        module_id: moduleId,
        lesson_id: lessonId,
        opened_at: new Date().toISOString(),
      },
      { onConflict: "visitor_id,module_id" },
    );
}
