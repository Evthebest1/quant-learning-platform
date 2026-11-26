"use server";

import { revalidatePath } from "next/cache";
import { getSupabaseClient } from "@/lib/supabase/server";
import { getVisitorId } from "@/lib/visitor";
import { getProjectProgress } from "@/lib/queries/projects";
import type { ProjectStatus } from "@/types/db";

const STATUSES: ProjectStatus[] = ["not_started", "in_progress", "done"];

function revalidate(slug: string) {
  revalidatePath(`/vault/${slug}`);
  revalidatePath("/vault");
  revalidatePath("/progress");
}

async function projectId(slug: string): Promise<number> {
  const { data, error } = await getSupabaseClient()
    .from("projects")
    .select("id")
    .eq("slug", slug)
    .single();
  if (error) throw error;
  return data.id;
}

async function upsertProgress(
  slug: string,
  patch: { status?: ProjectStatus; done_milestones?: string[]; notes_md?: string },
) {
  const visitorId = await getVisitorId();
  const id = await projectId(slug);
  const current = (await getProjectProgress(visitorId)).get(id);
  const { error } = await getSupabaseClient()
    .from("project_progress")
    .upsert(
      {
        visitor_id: visitorId,
        project_id: id,
        status: current?.status ?? "not_started",
        done_milestones: current?.done_milestones ?? [],
        notes_md: current?.notes_md ?? "",
        ...patch,
      },
      { onConflict: "visitor_id,project_id" },
    );
  if (error) throw error;
}

export async function setProjectStatus(slug: string, status: ProjectStatus) {
  if (!STATUSES.includes(status)) throw new Error("Invalid status");
  await upsertProgress(slug, { status });
  revalidate(slug);
}

export async function toggleMilestone(slug: string, label: string) {
  const visitorId = await getVisitorId();
  const current = (await getProjectProgress(visitorId)).get(await projectId(slug));
  const done = new Set(current?.done_milestones ?? []);
  if (done.has(label)) done.delete(label);
  else done.add(label);
  // Ticking the first milestone implies the project has started.
  const status = current?.status ?? "not_started";
  await upsertProgress(slug, {
    done_milestones: [...done],
    status: status === "not_started" && done.size ? "in_progress" : status,
  });
  revalidate(slug);
}

export async function saveNotes(slug: string, notes: string) {
  await upsertProgress(slug, { notes_md: notes });
  revalidatePath(`/vault/${slug}`);
}

export async function addCell(projectId: number, order: number, code = "") {
  const { data, error } = await getSupabaseClient()
    .from("project_notebook_cells")
    .insert({
      visitor_id: await getVisitorId(),
      project_id: projectId,
      order_in_project: order,
      code,
    })
    .select("id")
    .single();
  if (error) throw error;
  return data.id as number;
}

export async function saveCell(cellId: number, code: string, lastOutput: string | null) {
  const { error } = await getSupabaseClient()
    .from("project_notebook_cells")
    .update({ code, last_output: lastOutput, updated_at: new Date().toISOString() })
    .eq("id", cellId)
    .eq("visitor_id", await getVisitorId());
  if (error) throw error;
}

export async function deleteCell(cellId: number) {
  const { error } = await getSupabaseClient()
    .from("project_notebook_cells")
    .delete()
    .eq("id", cellId)
    .eq("visitor_id", await getVisitorId());
  if (error) throw error;
}
