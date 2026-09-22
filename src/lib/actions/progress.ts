"use server";

import { revalidatePath } from "next/cache";
import { getSupabaseClient } from "@/lib/supabase/server";

export async function markLessonComplete(
  lessonId: number,
  moduleSlug: string,
  lessonSlug: string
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
  lessonSlug: string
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
