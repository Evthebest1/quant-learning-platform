"use server";

import { revalidatePath } from "next/cache";
import { getSupabaseClient } from "@/lib/supabase/server";
import { todayInParis } from "@/lib/practice";
import { getVisitorId } from "@/lib/visitor";

export async function recordPracticeResult(correct: boolean) {
  const supabase = getSupabaseClient();
  const date = todayInParis();
  const visitorId = await getVisitorId();
  const { data: row, error: readError } = await supabase
    .from("practice_log")
    .select("problems_attempted, problems_correct")
    .eq("visitor_id", visitorId)
    .eq("date", date)
    .maybeSingle();
  if (readError) throw readError;

  // ponytail: read-then-write, fine for one person clicking one button at a time.
  const { error } = await supabase.from("practice_log").upsert(
    {
      visitor_id: visitorId,
      date,
      problems_attempted: (row?.problems_attempted ?? 0) + 1,
      problems_correct: (row?.problems_correct ?? 0) + (correct ? 1 : 0),
    },
    { onConflict: "visitor_id,date" }
  );
  if (error) throw error;

  revalidatePath("/practice");
  revalidatePath("/progress");
}
