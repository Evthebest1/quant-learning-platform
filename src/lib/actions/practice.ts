"use server";

import { revalidatePath } from "next/cache";
import { getSupabaseClient } from "@/lib/supabase/server";
import { todayInParis } from "@/lib/practice";

export async function recordPracticeResult(correct: boolean) {
  const supabase = getSupabaseClient();
  const date = todayInParis();
  const { data: row, error: readError } = await supabase
    .from("practice_log")
    .select("problems_attempted, problems_correct")
    .eq("date", date)
    .maybeSingle();
  if (readError) throw readError;

  // ponytail: read-then-write, fine for one user clicking one button at a time.
  const { error } = await supabase.from("practice_log").upsert(
    {
      date,
      problems_attempted: (row?.problems_attempted ?? 0) + 1,
      problems_correct: (row?.problems_correct ?? 0) + (correct ? 1 : 0),
    },
    { onConflict: "date" }
  );
  if (error) throw error;

  revalidatePath("/practice");
  revalidatePath("/progress");
}
