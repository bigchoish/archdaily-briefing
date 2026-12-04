-- Supabase 대시보드 > SQL Editor 에 붙여 넣고 Run 한 번.
-- 개인 보관함: 로그인한 사람은 자기 행만 읽고/쓰고/지울 수 있다.

create table if not exists public.saved (
  user_id  uuid not null default auth.uid() references auth.users on delete cascade,
  post_id  text not null,
  card     jsonb not null,
  saved_at timestamptz not null default now(),
  primary key (user_id, post_id)
);

alter table public.saved enable row level security;

create policy "own rows: read"   on public.saved for select to authenticated using (user_id = auth.uid());
create policy "own rows: insert" on public.saved for insert to authenticated with check (user_id = auth.uid());
create policy "own rows: delete" on public.saved for delete to authenticated using (user_id = auth.uid());

-- (선택) 회사 이메일만 보관 허용하려면 위 insert 정책 대신 아래를 쓴다. example.co.kr 를 회사 도메인으로 바꾼다.
-- drop policy "own rows: insert" on public.saved;
-- create policy "own rows: insert" on public.saved for insert to authenticated
--   with check (user_id = auth.uid() and (auth.jwt() ->> 'email') like '%@example.co.kr');
