-- Habilitar a extensao vetorial (para o RAG)
create extension if not exists vector;

-- Tabela de Usuarios (Perfil)
create table if not exists public.users (
  id uuid references auth.users on delete cascade primary key,
  name text,
  grade_level text,
  long_term_memory text,
  whatsapp_number text
);

-- Tabela de Progresso (Notas dos SPAs)
create table if not exists public.student_progress (
  id uuid default gen_random_uuid() primary key,
  user_id uuid references public.users(id) on delete cascade not null,
  subject_id text,
  score numeric,
  habilidade text,
  dificuldade text,
  objeto text,
  tipo text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Tabela de Sessoes de Chat
create table if not exists public.sessions (
  id uuid default gen_random_uuid() primary key,
  user_id uuid references public.users(id) on delete cascade not null,
  title text default 'Nova Conversa',
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Tabela de Historico de Mensagens do Chat
create table if not exists public.messages (
  id uuid default gen_random_uuid() primary key,
  session_id uuid references public.sessions(id) on delete cascade not null,
  role text not null,
  content text not null,
  image_url text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Tabela de Documentos (RAG / Base de Conhecimento)
create table if not exists public.documents (
  id bigserial primary key,
  content text,
  metadata jsonb,
  embedding vector(1024)
);

-- Funcao de Busca Vetorial (RAG)
create or replace function match_documents (
  query_embedding vector(1024),
  match_count int default null,
  filter jsonb default '{}'
) returns table (
  id bigint,
  content text,
  metadata jsonb,
  similarity float
)
language plpgsql
as $`$
begin
  return query
  select
    documents.id,
    documents.content,
    documents.metadata,
    1 - (documents.embedding <=> query_embedding) as similarity
  from documents
  where metadata @> filter
  order by documents.embedding <=> query_embedding
  limit match_count;
end;
$$;

-- Tabela de Feedbacks e Relatos de Erros da Plataforma Mob.me
create table if not exists public.feedback_reports (
  id uuid default gen_random_uuid() primary key,
  user_id uuid references public.users(id) on delete set null,
  session_id uuid references public.sessions(id) on delete set null,
  type text not null, -- 'bug' ou 'suggestion'
  category text,
  description text not null,
  user_name text,
  user_email text,
  metadata jsonb,
  status text default 'pending', -- 'pending', 'analyzed', 'resolved'
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);
