"use server";

import { revalidatePath } from "next/cache";
import { getSupabaseClient } from "@/lib/supabase/server";
import type { ProjectRow, ProjectStatus } from "@/types/db";

const STATUSES: ProjectStatus[] = ["not_started", "in_progress", "done"];

function revalidate(slug: string) {
  revalidatePath(`/vault/${slug}`);
  revalidatePath("/vault");
  revalidatePath("/progress");
}

export async function setProjectStatus(slug: string, status: ProjectStatus) {
  if (!STATUSES.includes(status)) throw new Error("Invalid status");
  const { error } = await getSupabaseClient()
    .from("projects")
    .update({ status })
    .eq("slug", slug);
  if (error) throw error;
  revalidate(slug);
}

export async function toggleMilestone(slug: string, index: number) {
  const supabase = getSupabaseClient();
  const { data, error: readError } = await supabase
    .from("projects")
    .select("status, milestones")
    .eq("slug", slug)
    .single();
  if (readError) throw readError;
  const project = data as Pick<ProjectRow, "status" | "milestones">;

  const milestones = project.milestones.map((m, i) =>
    i === index ? { ...m, done: !m.done } : m
  );
  // Ticking the first milestone implies the project has started.
  const status =
    project.status === "not_started" && milestones.some((m) => m.done)
      ? "in_progress"
      : project.status;
  const { error } = await supabase
    .from("projects")
    .update({ milestones, status })
    .eq("slug", slug);
  if (error) throw error;
  revalidate(slug);
}

export async function saveNotes(slug: string, notes: string) {
  const { error } = await getSupabaseClient()
    .from("projects")
    .update({ notes_md: notes })
    .eq("slug", slug);
  if (error) throw error;
  revalidatePath(`/vault/${slug}`);
}

export async function addCell(projectId: number, order: number, code = "") {
  const { data, error } = await getSupabaseClient()
    .from("project_notebook_cells")
    .insert({ project_id: projectId, order_in_project: order, code })
    .select("id")
    .single();
  if (error) throw error;
  return data.id as number;
}

export async function saveCell(cellId: number, code: string, lastOutput: string | null) {
  const { error } = await getSupabaseClient()
    .from("project_notebook_cells")
    .update({ code, last_output: lastOutput, updated_at: new Date().toISOString() })
    .eq("id", cellId);
  if (error) throw error;
}

export async function deleteCell(cellId: number) {
  const { error } = await getSupabaseClient()
    .from("project_notebook_cells")
    .delete()
    .eq("id", cellId);
  if (error) throw error;
}
