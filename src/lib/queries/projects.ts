import "server-only";
import { getSupabaseClient } from "@/lib/supabase/server";
import type { ProjectStatus } from "@/types/db";

export interface ProjectProgress {
  status: ProjectStatus;
  done_milestones: string[];
  notes_md: string;
}

// This visitor's status/milestones/notes, keyed by project id. Projects with
// no row yet are simply not started.
export async function getProjectProgress(
  visitorId: string,
): Promise<Map<number, ProjectProgress>> {
  const { data, error } = await getSupabaseClient()
    .from("project_progress")
    .select("project_id, status, done_milestones, notes_md")
    .eq("visitor_id", visitorId);
  if (error) throw error;
  return new Map((data ?? []).map((r) => [r.project_id as number, r as ProjectProgress]));
}
