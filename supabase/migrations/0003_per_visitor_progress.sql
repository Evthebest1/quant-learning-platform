-- Per-visitor progress. The site is public with no login: each browser gets a
-- random anonymous id (cookie "vid", set in src/proxy.ts) and every row of
-- user state is keyed by it. Existing user state is test data and is wiped.

-- Lesson completion
drop trigger if exists progress_lessons_sync on progress_lessons;
drop function if exists sync_progress_module();
drop table if exists progress_modules; -- module completion is now derived from lessons
truncate progress_lessons;
alter table progress_lessons drop constraint progress_lessons_pkey;
alter table progress_lessons add column visitor_id uuid not null;
alter table progress_lessons add primary key (visitor_id, lesson_id);

-- Last lesson opened per module
create table if not exists progress_last_lesson (
  module_id bigint not null references modules (id) on delete cascade,
  lesson_id bigint not null references lessons (id) on delete cascade,
  opened_at timestamptz not null default now()
);
truncate progress_last_lesson;
alter table progress_last_lesson drop constraint if exists progress_last_lesson_pkey;
alter table progress_last_lesson add column visitor_id uuid not null;
alter table progress_last_lesson add primary key (visitor_id, module_id);
alter table progress_last_lesson enable row level security;

-- Practice log
truncate practice_log;
alter table practice_log drop constraint practice_log_date_key;
alter table practice_log add column visitor_id uuid not null;
alter table practice_log add constraint practice_log_visitor_date_key unique (visitor_id, date);

-- Project status / milestones / notes move off the shared projects table
alter table projects drop column status;
alter table projects drop column notes_md;
update projects set milestones = (
  select coalesce(jsonb_agg(jsonb_build_object('label', m->>'label')), '[]')
  from jsonb_array_elements(milestones) m
);

create table project_progress (
  visitor_id uuid not null,
  project_id bigint not null references projects (id) on delete cascade,
  status text not null default 'not_started' check (
    status in ('not_started', 'in_progress', 'done')
  ),
  done_milestones text[] not null default '{}', -- milestone labels ticked
  notes_md text not null default '',
  primary key (visitor_id, project_id)
);
alter table project_progress enable row level security;

-- Notebook cells
truncate project_notebook_cells;
alter table project_notebook_cells add column visitor_id uuid not null;
create index project_notebook_cells_visitor_project
  on project_notebook_cells (visitor_id, project_id);
