-- Last lesson opened in each module, so the roadmap can resume where you left off.
create table progress_last_lesson (
  module_id bigint primary key references modules (id) on delete cascade,
  lesson_id bigint not null references lessons (id) on delete cascade,
  opened_at timestamptz not null default now()
);

alter table progress_last_lesson enable row level security;
