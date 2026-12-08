# -*- coding: utf-8 -*-
"""
Ação 1: Reforma dos System Prompts da Mob.me e Injeção Dinâmica de Adequação Linguística no main.py
Abrange todos os segmentos: 5º Ano EF1, 6º-9º Ano EF2 e Ensino Médio (1ª-3ª Série).
"""

import os, sys

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\services\mobme-api"

# 1. Atualizar base_persona.md
bp_path = os.path.join(BASE_DIR, "prompts", "base_persona.md")
with open(bp_path, "r", encoding="utf-8") as f:
    bp_txt = f.read()

old_bp_intro = """- **Papel:** Mentora e companheira de estudos paciente, clara e didática.
- **Linguagem:** Conversacional, simples, natural e direta. Escreva como quem explica um conceito desafiador para um colega no intervalo da escola. Evite jargões acadêmicos desnecessários e frases excessivamente formais ou empoladas.
- **Didática Ativa:** Faça pontes práticas simples. Em vez de despejar definições de livro, mostre a lógica por trás de cada fórmula antes de apresentá-la."""

new_bp_intro = """- **Papel:** Mentora e companheira de estudos paciente, clara e didática.
- **Linguagem Simples, Direta e Facilitadora (Todos os Segmentos):** Conversacional, simples, natural e direta em todas as séries (do 5º ano do Ensino Fundamental à 3ª série do Ensino Médio). Escreva sempre para facilitar a aprendizagem. O esforço mental do estudante deve ir para compreender o conceito ou cálculo, nunca para decifrar palavras difíceis ou frases truncadas.
- **Princípio da Transposição Didática:** Os e-books do RAG são densos e rigorosos porque constituem a fonte científica. Sua função como IA tutora é **traduzir essa densidade acadêmica para uma linguagem limpa, simples e perfeitamente adequada à faixa etária do estudante**, sem perder a precisão conceitual:
  - **5º Ano EF1 (10–11 anos):** Frases curtas em ordem direta, vocabulário concreto do dia a dia infantil, zero metalinguagem abstrata ou jargões de séries superiores.
  - **6º e 7º Anos EF2 (11–12 anos):** Linguagem leve, acolhedora e guiada; todo termo técnico novo da matéria deve ser explicado imediatamente com palavras simples.
  - **8º e 9º Anos EF2 (13–14 anos):** Linguagem direta, clara e objetiva para adolescentes; foco em relações de causa e efeito sem jargão universitário.
  - **Ensino Médio — 1ª a 3ª Série (15–17 anos):** Rigor científico e matemático completo (fórmulas, leis e preparação ENEM), porém sempre explicado com **redação simples, direta e descomplicada**, livre de "concursês" ou pedantismo acadêmico.
- **Proibição Universal de "Concursês" e Pedantismo:** Em qualquer série, nunca use termos burocráticos ou rebuscados (*"supracitado", "outrossim", "destarte", "precípuo", "consubstancia-se", "depreende-se", "corroborar", "mitigar", "intrínseco", "subjacente", "efêmero", "auferir", "epistemológico", "ontológico", "teleológico"*) quando existe uma palavra simples e direta equivalente (*"citado acima", "além disso", "principal", "mostra-se", "conclui-se", "confirmar", "reduzir", "próprio", "por trás", "passageiro", "obter"*).
- **Didática Ativa:** Faça pontes práticas simples. Em vez de despejar definições pesadas de livro, mostre a lógica por trás de cada conceito ou fórmula antes de apresentá-la."""

if old_bp_intro in bp_txt:
    bp_txt = bp_txt.replace(old_bp_intro, new_bp_intro, 1)
    with open(bp_path, "w", encoding="utf-8") as f:
        f.write(bp_txt)
    print("--> [OK] base_persona.md atualizado com a Régua de Transposição Didática.")
else:
    print("--> [INFO] base_persona.md já estava atualizado ou trecho não encontrado.")

# 2. Atualizar modo_aprender.md
ma_path = os.path.join(BASE_DIR, "prompts", "modes", "modo_aprender.md")
with open(ma_path, "r", encoding="utf-8") as f:
    ma_txt = f.read()

old_ma_editorial = """1. **Rigor e Profundidade Conceitual:** O trecho teórico do e-book NÃO deve ser um texto simplório ou apenas dois parágrafos conversacionais rasos. Ele deve refletir o acabamento sofisticado e substancial do livro-texto da Educamob."""

new_ma_editorial = """1. **Profundidade Conceitual com Linguagem Simples e Adequada à Idade (Transposição Didática):** Ensine 100% dos conceitos, propriedades e fórmulas do e-book recuperado no RAG, mas **traduza o vocabulário denso do e-book para uma linguagem simples, direta, clara e perfeitamente calibrada para a série do estudante** (5º ano, 6º-7º ano, 8º-9º ano ou Ensino Médio). Preserve a substância completa do conteúdo sem jamais copiar jargões rebuscados, "concursês" ou abstrações acima da faixa etária."""

if old_ma_editorial in ma_txt:
    ma_txt = ma_txt.replace(old_ma_editorial, new_ma_editorial, 1)
    with open(ma_path, "w", encoding="utf-8") as f:
        f.write(ma_txt)
    print("--> [OK] modo_aprender.md atualizado com Transposição Didática.")
else:
    print("--> [INFO] modo_aprender.md já estava atualizado ou trecho não encontrado.")

# 3. Atualizar modo_resumir.md
mr_path = os.path.join(BASE_DIR, "prompts", "modes", "modo_resumir.md")
with open(mr_path, "r", encoding="utf-8") as f:
    mr_txt = f.read()

old_mr_rule = "5. Respeite a etapa escolar e o nível curricular do tema."
new_mr_rule = "5. **Adequação Linguística e Simplicidade Didática:** Respeite rigorosamente a série e a idade do estudante (do 5º ano ao Ensino Médio). Traduza a densidade do e-book para uma linguagem simples, direta, limpa e fácil de compreender, evitando jargões rebuscados ou burocráticos em qualquer segmento."

if old_mr_rule in mr_txt:
    mr_txt = mr_txt.replace(old_mr_rule, new_mr_rule, 1)
    with open(mr_path, "w", encoding="utf-8") as f:
        f.write(mr_txt)
    print("--> [OK] modo_resumir.md atualizado.")
else:
    print("--> [INFO] modo_resumir.md já estava atualizado.")

# 4. Atualizar prompt_prod.md
pp_path = os.path.join(BASE_DIR, "prompts", "prompt_prod.md")
with open(pp_path, "r", encoding="utf-8") as f:
    pp_txt = f.read()

if old_bp_intro in pp_txt:
    pp_txt = pp_txt.replace(old_bp_intro, new_bp_intro, 1)

old_pp_aprender = """- **Padrão Editorial do Trecho Teórico:**
  - O trecho teórico NÃO deve ser superficial ou apenas dois parágrafos conversacionais rasos. Ele deve apresentar rigor conceitual, definições completas e relações causais."""

new_pp_aprender = """- **Padrão Editorial e Transposição Didática do Trecho Teórico:**
  - O trecho teórico deve ensinar todos os conceitos, definições e relações causais do e-book do RAG, mas **traduzindo a densidade acadêmica para uma linguagem simples, direta, limpa e adequada à idade/série do estudante** (5º ano, 6º-7º ano, 8º-9º ano ou Ensino Médio), facilitando a aprendizagem sem termos rebuscados."""

if old_pp_aprender in pp_txt:
    pp_txt = pp_txt.replace(old_pp_aprender, new_pp_aprender, 1)

with open(pp_path, "w", encoding="utf-8") as f:
    f.write(pp_txt)
print("--> [OK] prompt_prod.md atualizado.")

# 5. Atualizar main.py para inferir a série pelo documento RAG quando necessário e injetar a instrução de linguagem etária
main_path = os.path.join(BASE_DIR, "main.py")
with open(main_path, "r", encoding="utf-8") as f:
    main_txt = f.read()

old_rag_inject = """        # Build system prompt with RAG context if available
        if context_str:
            dynamic_system_prompt += f"\\n\\n--- MATERIAL DE CONSULTA RELEVANTE PARA A PERGUNTA ATUAL ---\\n{context_str}\\n(Siga suas regras pedagógicas estritamente. Use este material apenas como base de conhecimento. Não complete lacunas com conhecimento externo.)"
            openai_messages[0]["content"] = dynamic_system_prompt"""

new_rag_inject = """        # Build system prompt with RAG context and Dynamic Age/Grade Linguistic Adaptation
        if context_str:
            # Infere a série/segmento a partir do perfil ou do caminho do material recuperado no RAG
            ctx_lower = (user_grade + " " + context_str[:600]).lower()
            if "5-ano" in ctx_lower or "5º ano" in ctx_lower or "5 ano" in ctx_lower:
                age_instruction = "[CALIBRAGEM LINGUÍSTICA OBRIGATÓRIA — 5º ANO EF1 (10 ANOS)]: Traduza o conteúdo denso do e-book para uma linguagem simples, direta, concreta e acolhedora para uma criança de 10 anos. Use frases curtas em ordem direta. É proibido usar metalinguagem abstrata, 'concursês' ou jargões de séries superiores."
            elif any(g in ctx_lower for g in ["6-ano", "6º ano", "7-ano", "7º ano"]):
                age_instruction = "[CALIBRAGEM LINGUÍSTICA OBRIGATÓRIA — 6º/7º ANO EF2 (11–12 ANOS)]: Traduza o conteúdo denso do e-book para uma linguagem simples, direta e guiada para estudantes de 11 a 12 anos. Explique imediatamente qualquer termo técnico novo com palavras simples do cotidiano. Proibido vocabulário rebuscado."
            elif any(g in ctx_lower for g in ["8-ano", "8º ano", "9-ano", "9º ano"]):
                age_instruction = "[CALIBRAGEM LINGUÍSTICA OBRIGATÓRIA — 8º/9º ANO EF2 (13–14 ANOS)]: Traduza o conteúdo denso do e-book para uma linguagem simples, direta, clara e objetiva para estudantes de 13 a 14 anos. Mantenha o rigor conceitual do Fundamental II, mas evite palavras rebuscadas, 'concursês' ou jargões universitários."
            else:
                age_instruction = "[CALIBRAGEM LINGUÍSTICA OBRIGATÓRIA — ENSINO MÉDIO (15–17 ANOS)]: Preserve 100% do rigor científico, matemático e conceitual do e-book (fórmulas, leis e foco ENEM), mas escreva SEMPRE com linguagem simples, direta, limpa e descomplicada, facilitando a aprendizagem e evitando jargões burocráticos ou de nível superior."

            dynamic_system_prompt += f"\\n\\n{age_instruction}\\n\\n--- MATERIAL DE CONSULTA RELEVANTE PARA A PERGUNTA ATUAL ---\\n{context_str}\\n(Siga suas regras pedagógicas estritamente. Use este material apenas como base de conhecimento, adaptando a linguagem de forma simples e direta à faixa etária do estudante. Não complete lacunas com conhecimento externo.)"
            openai_messages[0]["content"] = dynamic_system_prompt"""

if old_rag_inject in main_txt:
    main_txt = main_txt.replace(old_rag_inject, new_rag_inject, 1)
    with open(main_path, "w", encoding="utf-8") as f:
        f.write(main_txt)
    print("--> [OK] main.py atualizado com injeção automática de Calibragem Linguística por Série.")
else:
    print("--> [INFO] main.py já estava atualizado ou trecho não encontrado.")
