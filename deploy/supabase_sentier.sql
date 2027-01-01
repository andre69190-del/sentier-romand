-- Sentier Romand – Klasse gegen Klasse + Tageszähler für den KI-Prüfer (Supabase: https://supabase.arndt-software.de)
-- Einmal im Supabase Studio -> SQL Editor einfügen und "Run" klicken. Mehrfach ausführen schadet nicht.
-- Gespeichert werden KEINE Namen: nur Team-Code, Seite (0/1), Tag, eine zufällige Geräte-Kennung und die Zahl der Stationen.
-- Zeilen werden nach 30 Tagen gelöscht. Andere Projekte (ps_*, et_*, GeoQuest) werden nicht berührt.

create table if not exists public.sr_match (
  code text     not null check (code ~ '^[B-DF-HJ-NP-TV-Z2-9]{6}$'),
  week date     not null,
  day  date     not null,
  dev  uuid     not null,
  side smallint not null check (side in (0, 1)),
  n    smallint not null check (n between 0 and 30),
  primary key (code, week, dev, day)
);
create index if not exists sr_match_day on public.sr_match (day);
alter table public.sr_match enable row level security;
revoke all on public.sr_match from anon, authenticated;

create or replace function public.sr_today() returns date language sql stable set search_path = public as
$$ select (now() at time zone 'Europe/Zurich')::date $$;

-- Stand von dieser und letzter Woche: {"side":0|1|null,"now":[[Stationen,Personen],[..]],"last":[[..],[..]]}
create or replace function public.sr_match_get(p_code text, p_dev uuid default null)
returns json language sql stable security definer set search_path = public as $$
  with w as (select date_trunc('week', sr_today())::date as mo),
  s as (select g.k, i.side,
          coalesce((select sum(m.n) from sr_match m, w where m.code = p_code and m.side = i.side and m.week = w.mo - 7 * g.k), 0) as total,
          (select count(distinct m.dev) from sr_match m, w where m.code = p_code and m.side = i.side and m.week = w.mo - 7 * g.k) as people
        from generate_series(0, 1) g(k), generate_series(0, 1) i(side))
  select json_build_object(
    'side', (select m.side from sr_match m, w where m.code = p_code and m.dev = p_dev and m.week = w.mo limit 1),
    'now',  (select json_agg(json_build_array(total, people) order by side) from s where k = 0),
    'last', (select json_agg(json_build_array(total, people) order by side) from s where k = 1));
$$;

-- Meldet die Gesamtzahl der heute gewonnenen Stationen eines Geräts (höchstens 30 pro Tag). Doppeltes Senden zählt nicht doppelt.
create or replace function public.sr_match_add(p_code text, p_side integer, p_dev uuid, p_n integer)
returns json language plpgsql security definer set search_path = public as $$
declare t date := sr_today(); w date := date_trunc('week', sr_today())::date; s smallint;
begin
  if p_code !~ '^[B-DF-HJ-NP-TV-Z2-9]{6}$' or p_side not in (0, 1) or p_dev is null or p_n is null then raise exception 'bad_input' using errcode = '22023'; end if;
  delete from sr_match where day < t - 30;
  select side into s from sr_match where code = p_code and dev = p_dev and week = w limit 1;   -- Teamwechsel erst nächste Woche
  if s is null then
    if (select count(distinct dev) from sr_match where code = p_code and week = w) >= 80 then raise exception 'full' using errcode = '22023'; end if;
    if (select count(*) from sr_match where day = t) >= 20000 then raise exception 'busy' using errcode = '22023'; end if;
    s := p_side;
  end if;
  insert into sr_match (code, week, day, dev, side, n) values (p_code, w, t, p_dev, s, least(greatest(p_n, 0), 30))
    on conflict (code, week, dev, day) do update set n = greatest(sr_match.n, excluded.n);
  return sr_match_get(p_code, p_dev);
end $$;

revoke all on function public.sr_match_get(text, uuid) from public;
revoke all on function public.sr_match_add(text, integer, uuid, integer) from public;
grant execute on function public.sr_match_get(text, uuid) to anon, authenticated;
grant execute on function public.sr_match_add(text, integer, uuid, integer) to anon, authenticated;

-- KI-Prüfer: zählt nur Nachrichten pro Gerät und insgesamt pro Tag (schützt dein KI-Kontingent). Keine Gesprächsinhalte.
create table if not exists public.sr_exam_usage (
  day date not null, dev uuid not null, n integer not null default 0, primary key (day, dev)
);
alter table public.sr_exam_usage enable row level security;
revoke all on public.sr_exam_usage from anon, authenticated;

-- Gibt die neue Anzahl zurück, -1 = Gerät hat sein Tageslimit erreicht, -2 = Gesamtlimit des Tages erreicht
create or replace function public.sr_exam_count(p_dev uuid, p_lim integer, p_all integer)
returns integer language plpgsql security definer set search_path = public as $$
declare t date := sr_today(); c integer;
begin
  delete from sr_exam_usage where day < t - 30;
  if (select coalesce(sum(n), 0) from sr_exam_usage where day = t) >= p_all then return -2; end if;
  insert into sr_exam_usage (day, dev) values (t, p_dev) on conflict do nothing;
  select n into c from sr_exam_usage where day = t and dev = p_dev for update;
  if c >= p_lim then return -1; end if;
  update sr_exam_usage set n = n + 1 where day = t and dev = p_dev;
  return c + 1;
end $$;
revoke all on function public.sr_exam_count(uuid, integer, integer) from public, anon, authenticated;
grant execute on function public.sr_exam_count(uuid, integer, integer) to service_role;

notify pgrst, 'reload schema';
