-- Quant Learning Platform — initial schema
-- Run this once in the Supabase Dashboard SQL Editor (Project > SQL Editor).
-- Single-user app: all access happens server-side via the service-role key,
-- which bypasses RLS by design. RLS is still enabled on every table with zero
-- policies, so if the anon key is ever referenced client-side by mistake, the
-- database defaults to deny-everything instead of being world-readable.

create table modules (
  id bigint generated always as identity primary key,
  stage integer not null,
  order_in_stage integer not null,
  name text not null,
  slug text not null unique,
  est_hours numeric,
  lesson_count integer not null default 0,
  track_note text
);

create table lessons (
  id bigint generated always as identity primary key,
  module_id bigint not null references modules (id) on delete cascade,
  order_in_module integer not null,
  title text not null,
  slug text not null,
  theory_md text not null default '',
  examples_md text not null default '',
  problems_md text not null default '',
  solutions_md text not null default '',
  est_minutes integer,
  unique (module_id, slug)
);

create table progress_lessons (
  lesson_id bigint primary key references lessons (id) on delete cascade,
  completed_at timestamptz not null default now()
);

create table progress_modules (
  module_id bigint primary key references modules (id) on delete cascade,
  started_at timestamptz,
  completed_at timestamptz
);

create table articles (
  id bigint generated always as identity primary key,
  slug text not null unique,
  title text not null,
  published_date date not null,
  topic_tag text,
  body_md text not null default ''
);

create table practice_problems (
  id bigint generated always as identity primary key,
  category text not null check (
    category in ('mental_math', 'probability', 'brainteaser', 'coding', 'case_study')
  ),
  difficulty text not null check (difficulty in ('easy', 'medium', 'hard')),
  prompt_md text not null,
  solution_md text not null
);

create table practice_log (
  id bigint generated always as identity primary key,
  date date not null unique,
  problems_attempted integer not null default 0,
  problems_correct integer not null default 0
);

create table projects (
  id bigint generated always as identity primary key,
  slug text not null unique,
  title text not null,
  description_md text not null default '',
  brief_md text not null default '',
  tools_tags text[] not null default '{}',
  status text not null default 'not_started' check (
    status in ('not_started', 'in_progress', 'done')
  ),
  milestones jsonb not null default '[]',
  notes_md text not null default ''
);

create table project_notebook_cells (
  id bigint generated always as identity primary key,
  project_id bigint not null references projects (id) on delete cascade,
  order_in_project integer not null,
  code text not null default '',
  last_output text,
  updated_at timestamptz not null default now()
);

-- Keep progress_modules in sync with progress_lessons no matter what code
-- path writes to progress_lessons (the mark-complete action, a future admin
-- script, or the seed script).
create function sync_progress_module() returns trigger as $$
declare
  target_module_id bigint;
  total_lessons integer;
  completed_lessons integer;
begin
  select module_id into target_module_id
  from lessons
  where id = coalesce(new.lesson_id, old.lesson_id);

  select count(*) into total_lessons from lessons where module_id = target_module_id;
  select count(*) into completed_lessons
  from progress_lessons pl
  join lessons l on l.id = pl.lesson_id
  where l.module_id = target_module_id;

  insert into progress_modules (module_id, started_at, completed_at)
  values (
    target_module_id,
    case when completed_lessons > 0 then now() else null end,
    case when completed_lessons = total_lessons and total_lessons > 0 then now() else null end
  )
  on conflict (module_id) do update set
    started_at = coalesce(progress_modules.started_at, excluded.started_at),
    completed_at = case
      when completed_lessons = total_lessons and total_lessons > 0 then coalesce(progress_modules.completed_at, now())
      else null
    end;

  return coalesce(new, old);
end;
$$ language plpgsql;

create trigger progress_lessons_sync
after insert or delete on progress_lessons
for each row execute function sync_progress_module();

alter table modules enable row level security;
alter table lessons enable row level security;
alter table progress_lessons enable row level security;
alter table progress_modules enable row level security;
alter table articles enable row level security;
alter table practice_problems enable row level security;
alter table practice_log enable row level security;
alter table projects enable row level security;
alter table project_notebook_cells enable row level security;
