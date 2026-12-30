create table teachers (
  teacher_id bigint generated always as identity primary key,
  username text unique not null,
  password_hash text not null,
  name text not null
);

create table students (
  student_id bigint generated always as identity primary key,
  name text not null,
  face_embedding jsonb,
  voice_embedding jsonb
);

create table subjects (
  subject_id bigint generated always as identity primary key,
  subject_code text unique not null,
  name text not null,
  section text,
  teacher_id bigint not null references teachers on delete cascade
);

create table subject_students (
  subject_id bigint references subjects on delete cascade,
  student_id bigint references students on delete cascade,
  primary key (subject_id, student_id)
);

create table attendance_logs (
  log_id bigint generated always as identity primary key,
  subject_id bigint not null references subjects on delete cascade,
  student_id bigint not null references students on delete cascade,
  marked_at timestamptz not null default now(),
  is_present boolean not null default false
);

alter table teachers enable row level security;
alter table students enable row level security;
alter table subjects enable row level security;
alter table subject_students enable row level security;
alter table attendance_logs enable row level security;

grant usage on schema public to service_role;

grant select, insert, update, delete on
  public.teachers,
  public.students,
  public.subjects,
  public.subject_students,
  public.attendance_logs
to service_role;alter table attendance_logs add column lecture_no int not null default 1;
alter table students add column roll_no text unique;


create table deletion_requests (
  request_id bigint generated always as identity primary key,
  student_id bigint not null references students on delete cascade,
  reason text not null,
  status text not null default 'pending',
  created_at timestamptz not null default now()
);

alter table deletion_requests enable row level security;

grant select, insert, update on public.deletion_requests to service_role;
alter table students add column email text; alter table teachers add column email text;


create table correction_requests (
  request_id bigint generated always as identity primary key,
  log_id bigint not null references attendance_logs on delete cascade,
  student_id bigint not null references students on delete cascade,
  reason text not null,
  status text not null default 'pending',
  created_at timestamptz not null default now()
);

alter table correction_requests enable row level security;

grant select, insert, update on public.correction_requests to service_role;

