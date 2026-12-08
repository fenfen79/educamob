-- ============================================================================
-- Educamob / Mob.me — Migração Aditiva de Escala e Confiabilidade (Sprint 189)
-- 100% não-destrutiva e idempotente (segura para produção com zero downtime)
-- ============================================================================

-- 1. Pilar 4: Persistência estruturada de estado por sessão (elimina session_states.json monolítico)
ALTER TABLE public.chat_sessions
ADD COLUMN IF NOT EXISTS state JSONB DEFAULT '{}'::jsonb;

CREATE INDEX IF NOT EXISTS idx_chat_sessions_updated_state
ON public.chat_sessions (id)
WHERE state IS NOT NULL;

-- 2. Pilar 7: Persistência durável de feedbacks/relatos de erro enviados pelos estudantes
CREATE TABLE IF NOT EXISTS public.feedback_reports (
    id UUID PRIMARY KEY,
    type TEXT NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    user_id UUID NULL,
    user_name TEXT NULL,
    user_email TEXT NULL,
    session_id UUID NULL,
    metadata JSONB DEFAULT '{}'::jsonb,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_feedback_reports_created_at
ON public.feedback_reports (created_at DESC);

CREATE INDEX IF NOT EXISTS idx_feedback_reports_status
ON public.feedback_reports (status);

-- 3. Pilar 3: Repositório Cloud-Native de Capítulos Curriculares (Stateless + Atualização em 1s)
CREATE TABLE IF NOT EXISTS public.curriculum_chapters (
    chapter_id TEXT PRIMARY KEY,
    discipline TEXT NOT NULL,
    grade TEXT NULL,
    canonical_topic TEXT NOT NULL,
    h1_title TEXT NULL,
    keywords JSONB DEFAULT '[]'::jsonb,
    tokens JSONB DEFAULT '[]'::jsonb,
    ebook_path TEXT NULL,
    exercise_path TEXT NULL,
    ebook_markdown TEXT NULL,
    exercises_json JSONB NULL,
    content_hash TEXT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_curriculum_chapters_discipline
ON public.curriculum_chapters (discipline);
