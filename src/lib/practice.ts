import "server-only";
import { getSupabaseClient } from "@/lib/supabase/server";
import { getVisitorId } from "@/lib/visitor";
import type { PracticeCategory, PracticeProblemRow } from "@/types/db";

export const CATEGORY_ORDER: PracticeCategory[] = [
  "mental_math",
  "probability",
  "brainteaser",
  "coding",
  "case_study",
];

export const CATEGORY_LABELS: Record<PracticeCategory, string> = {
  mental_math: "Mental math",
  probability: "Probability",
  brainteaser: "Brainteaser",
  coding: "Coding",
  case_study: "Case study",
};

// "Today" is Paris time, not the server's UTC, so the set flips at local midnight.
export function todayInParis(date = new Date()): string {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Paris" }).format(date);
}

function dayNumber(isoDate: string): number {
  return Math.floor(Date.parse(`${isoDate}T00:00:00Z`) / 86400000);
}

// Fixed-seed shuffle so difficulties mix instead of following file order.
function shuffled<T>(items: T[], seed: number): T[] {
  const out = [...items];
  let s = seed;
  for (let i = out.length - 1; i > 0; i--) {
    s = (Math.imul(s, 1103515245) + 12345) >>> 0;
    const j = s % (i + 1);
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

// One problem per category per day. Walking a fixed permutation means a
// category with n problems doesn't repeat for n days.
export async function getTodaysSet(date: string): Promise<PracticeProblemRow[]> {
  const supabase = getSupabaseClient();
  const { data, error } = await supabase
    .from("practice_problems")
    .select("*")
    .order("id");
  if (error) throw error;

  const day = dayNumber(date);
  return CATEGORY_ORDER.flatMap((category, i) => {
    const pool = (data as PracticeProblemRow[]).filter((p) => p.category === category);
    if (!pool.length) return [];
    return [shuffled(pool, 1000 + i)[day % pool.length]];
  });
}

export async function getPracticeStats(today: string) {
  const supabase = getSupabaseClient();
  const { data, error } = await supabase
    .from("practice_log")
    .select("date, problems_attempted, problems_correct")
    .eq("visitor_id", await getVisitorId())
    .order("date", { ascending: false });
  if (error) throw error;

  const practiced = new Set(
    (data ?? []).filter((r) => r.problems_attempted > 0).map((r) => r.date as string)
  );
  // A streak survives until the end of today even if today isn't done yet.
  let day = dayNumber(today);
  if (!practiced.has(today)) day -= 1;
  let streak = 0;
  while (practiced.has(new Date(day * 86400000).toISOString().slice(0, 10))) {
    streak++;
    day--;
  }

  const solved = (data ?? []).reduce((sum, r) => sum + r.problems_correct, 0);
  const attempted = (data ?? []).reduce((sum, r) => sum + r.problems_attempted, 0);
  return { streak, solved, attempted, log: data ?? [] };
}
