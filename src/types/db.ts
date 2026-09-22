export interface ModuleRow {
  id: number;
  stage: number;
  order_in_stage: number;
  name: string;
  slug: string;
  est_hours: number | null;
  lesson_count: number;
  track_note: string | null;
}

export interface LessonRow {
  id: number;
  module_id: number;
  order_in_module: number;
  title: string;
  slug: string;
  theory_md: string;
  examples_md: string;
  problems_md: string;
  solutions_md: string;
  est_minutes: number | null;
}

export interface ProgressLessonRow {
  lesson_id: number;
  completed_at: string;
}

export interface ProgressModuleRow {
  module_id: number;
  started_at: string | null;
  completed_at: string | null;
}

export interface ArticleRow {
  id: number;
  slug: string;
  title: string;
  published_date: string;
  topic_tag: string | null;
  body_md: string;
}

export type PracticeCategory =
  | "mental_math"
  | "probability"
  | "brainteaser"
  | "coding"
  | "case_study";

export type PracticeDifficulty = "easy" | "medium" | "hard";

export interface PracticeProblemRow {
  id: number;
  category: PracticeCategory;
  difficulty: PracticeDifficulty;
  prompt_md: string;
  solution_md: string;
}

export interface PracticeLogRow {
  id: number;
  date: string;
  problems_attempted: number;
  problems_correct: number;
}

export type ProjectStatus = "not_started" | "in_progress" | "done";

export interface ProjectRow {
  id: number;
  slug: string;
  title: string;
  description_md: string;
  brief_md: string;
  tools_tags: string[];
  status: ProjectStatus;
  milestones: { label: string; done: boolean }[];
  notes_md: string;
}

export interface ProjectNotebookCellRow {
  id: number;
  project_id: number;
  order_in_project: number;
  code: string;
  last_output: string | null;
  updated_at: string;
}

// Convenience shapes used by the roadmap/lesson UI (module or lesson joined
// with derived progress state).
export interface ModuleWithProgress extends ModuleRow {
  started_at: string | null;
  completed_at: string | null;
  completed_lesson_count: number;
}
