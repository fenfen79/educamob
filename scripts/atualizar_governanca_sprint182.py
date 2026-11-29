from pathlib import Path

diario_path = Path("diario.md")
plano_path = Path("plano_educamob_escola_digital.md")

entry_diario = """

---

## Rodada 182 — Sincronização e Ingestão Massiva em Produção (130 E-books Teóricos + 254 Listas de Exercícios / 20.546 Novos Chunks Vetorizados / Acervo 100% Sincronizado no Supabase pgvector e Live Reload em Produção) ✅ Concluído

- **Data de Execução:** 19 de Novembro de 2026.
- **Autorização de Governança:** Chave de segurança mandatória validada: `"AUTORIZO O DEPLOY EM PRODUÇÃO"`.
- **Status da Entrega:** 🏆 **100% Sincronizado com Sucesso Absoluto em Produção**.

### Escopo e Métricas Consolidadas

1. **Ingestão Teórica Massiva (`services/mobme-api/ingest.py`):**
   - **E-books Processados:** **130 e-books teóricos novos** (50 de Geografia, 40 de Filosofia e 40 de Sociologia — Ensino Médio Volume Único).
   - **Vetorização:** **5.396 fragmentos semânticos (chunks)** gerados via modelo `BAAI/bge-m3` (DeepInfra) e inseridos na tabela `documents` do PostgreSQL Supabase em micro-lotes de 5 registros (com índice HNSW ativo).
   - **Total Acumulado de E-books no Banco:** **990 e-books teóricos 100% indexados** (hashes MD5 salvos em `ingest_state.json`).
   - **Atualização Curricular Dinâmica:** Tabela `available_subjects` atualizada com o catálogo integral de 11 matérias ativas: `Biologia, Calculo-1, Ciencias, Filosofia, Fisica, Geografia, Historia, Lingua-portuguesa, Matematica, Quimica, Sociologia`.

2. **Ingestão Massiva de Listas de Exercícios (`services/mobme-api/ingest_exercicios.py`):**
   - **Listas Processadas:** **254 listas de exercícios** (Geografia [78], Filosofia [40], Sociologia [40], Matemática [37], Ciências [23], Física [20] e Química [16]).
   - **Vetorização de Questões:** **15.150 fragmentos atômicos (chunks)** gerados via DeepInfra `BAAI/bge-m3` e inseridos na tabela `documents` com fallback automático anti-timeout HNSW (`57014`).
   - **Tempo de Execução:** 70.38 minutos de operação contínua sem interrupções.
   - **Total Acumulado de Listas no Banco:** **841 listas de exercícios 100% indexadas** (hashes MD5 salvos em `ingest_state_exercicios.json`).

3. **Recarga Dinâmica em Produção (Live Reload sem Downtime):**
   - Endpoint `https://api.educamob.com.br/api/admin/reload-subjects` acionado com resposta `Status 200 OK`: `{"status":"success","message":"Matérias recarregadas na memória da API."}`.
   - Mob.me em produção atualizado em tempo real com todo o conhecimento teórico e banco de questões integrado.

- **Governança:**
  - Zero push para a branch `master`.
  - Conformidade estrita com todos os guardrails do workspace.
"""

entry_plano = """

### 182. Sincronização e Ingestão Massiva em Produção (130 E-books Teóricos + 254 Listas de Exercícios / 20.546 Novos Chunks Vetorizados / Acervo 100% Sincronizado no Supabase pgvector e Live Reload em Produção) ✅ Concluído
- **Data de Execução:** 19 de Novembro de 2026.
- **Autorização de Governança:** Chave de segurança validada: `"AUTORIZO O DEPLOY EM PRODUÇÃO"`.
- **Escopo e Entregas em Produção:**
  1. *Ingestão Teórica Massiva (`ingest.py`):* 130 novos e-books teóricos fatiados e indexados na tabela `documents` do Supabase via DeepInfra `BAAI/bge-m3` (5.396 chunks inseridos). Total acumulado: 990 e-books indexados. Tabela `available_subjects` sincronizada com 11 disciplinas ativas.
  2. *Ingestão de Exercícios Massiva (`ingest_exercicios.py`):* 254 listas de exercícios vetorizadas no Supabase (15.150 chunks indexados em 70.38 minutos). Total acumulado: 841 listas de exercícios 100% indexadas.
  3. *Live Reload sem Downtime:* Endpoint de produção `https://api.educamob.com.br/api/admin/reload-subjects` disparado com sucesso (HTTP 200 OK), recarregando o escopo curricular na memória da API.
- **Status Geral:** ✅ **BANCO DE DADOS DE PRODUÇÃO E MOTOR DE RAG 100% ATUALIZADOS E SINCRONIZADOS COM O DISCO LOCAL.**
"""

with open(diario_path, "a", encoding="utf-8") as f:
    f.write(entry_diario)
print("diario.md updated successfully!")

with open(plano_path, "a", encoding="utf-8") as f:
    f.write(entry_plano)
print("plano_educamob_escola_digital.md updated successfully!")
