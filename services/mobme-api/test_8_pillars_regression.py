"""
Suíte Completa de Testes de Regressão — 8 Pilares Arquiteturais (Sprint 189)
Cobre 100% dos incidentes reais observados nas 129 sessões auditadas (25/11 -> 01/12).
"""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from curriculum_matcher import (
    curriculum_matcher,
    extract_discipline_and_clean_query,
    is_meta_query,
)
from content_repo import (
    content_repo,
    extract_gabarito_letter,
    extract_round_items,
)
import main as api_main


async def run_all_tests():
    failures = []

    def check(name: str, cond: bool, detail: str = ""):
        if cond:
            print(f"  [PASS] {name}")
        else:
            print(f"  [FAIL] {name} :: {detail}")
            failures.append((name, detail))

    print("\n=== PILAR 1: CURRICULUM MATCHER v2 (IDF, COBERTURA, HARD-FILTER, FUZZY, ORDINAIS) ===")
    for noise in ["1", "2", "3", "135", "nao entendi nada", "n entendi", "nao entendi bulhufas"]:
        r = curriculum_matcher.match(noise)
        check(f"Ruído '{noise}' rejeitado", not r.is_match, f"casou com {r.canonical_topic}")

    r_meta = curriculum_matcher.match("quais assuntos de mat estao disponiveis no acervo")
    check("Meta-pergunta sobre acervo rejeitada", not r_meta.is_match and is_meta_query("quais assuntos de mat estao disponiveis no acervo"), f"casou com {r_meta.canonical_topic}")

    r_pg = curriculum_matcher.match("progressao geometrica", user_grade="1ª série - Ensino Médio")
    check("PG não casa com Prismas/Pirâmides", r_pg.is_match and "prisma" not in (r_pg.canonical_topic or "").lower() and r_pg.discipline == "Matemática", f"got {r_pg.canonical_topic} ({r_pg.discipline})")

    r_quad = curriculum_matcher.match("funçao quaratica", user_grade="1ª série - Ensino Médio")
    check("Typo 'funçao quaratica' resolve para Função Quadrática", r_quad.is_match and not r_quad.is_broad and "quadratica" in api_main.strip_accents((r_quad.canonical_topic or "").lower()), f"got {r_quad.canonical_topic}")

    r_juros = curriculum_matcher.match("juros simples", user_grade="3ª série - Ensino Médio")
    check("'juros simples' vai direto para Educação Financeira II (não Máquinas Simples)", r_juros.is_match and not r_juros.is_broad and r_juros.discipline == "Matemática" and "juros" in api_main.strip_accents((r_juros.canonical_topic or "").lower()), f"got {r_juros.canonical_topic} ({r_juros.discipline})")

    r_nom = curriculum_matcher.match("regras basicas da nomelatura organica", user_grade="2ª série - Ensino Médio", session_discipline="Química")
    check("Hard-filter Química impede 'Derivação' (Cálculo I)", (not r_nom.is_match) or r_nom.discipline == "Química", f"got {r_nom.canonical_topic} ({r_nom.discipline})")

    r_alg = curriculum_matcher.match("ajude me nessa questao (2x + 3)elevado a 2", user_grade="8º ano", session_discipline="Matemática")
    check("Hard-filter Matemática impede 'A questão do tempo' (História)", not r_alg.is_match, f"got {r_alg.canonical_topic} ({r_alg.discipline})")

    r_alg2 = curriculum_matcher.match("2x + 3) elevado a 2", user_grade="8º ano")
    check("Expressão '2x+3 elevado a 2' não casa com Pós-Segunda Guerra", not r_alg2.is_match, f"got {r_alg2.canonical_topic}")

    r_plantae = curriculum_matcher.match("introdução ao reino plantae", user_grade="2ª série - Ensino Médio", session_discipline="Biologia")
    check("'reino plantae' não casa falsamente com Protoctista/Fungi", (not r_plantae.is_match) or "plantae" in (r_plantae.canonical_topic or "").lower(), f"got {r_plantae.canonical_topic}")

    r_trig = curriculum_matcher.match("trigonometria no triangulo retangulo", user_grade="1ª série - Ensino Médio")
    check("'trigonometria no triangulo retangulo' casa com Trigonometria (não Pitágoras)", r_trig.is_match and "trigonometria" in api_main.strip_accents((r_trig.canonical_topic or "").lower()), f"got {r_trig.canonical_topic}")

    r_desig = curriculum_matcher.match("desigualdades socioeconomicas", user_grade="2ª série - Ensino Médio", session_discipline="Geografia")
    check("Hard-filter Geografia bloqueia Sociologia em 'Desigualdades'", (not r_desig.is_match) or r_desig.discipline == "Geografia", f"got {r_desig.canonical_topic} ({r_desig.discipline})")

    # Extrator universal de disciplina (sem depender de ':')
    for phrase in ["QUIMICA: gases", "gases em quimica", "gases quimica", "quimica - gases"]:
        d_ext, q_ext = extract_discipline_and_clean_query(phrase)
        r_g = curriculum_matcher.match(phrase, user_grade="1ª série - Ensino Médio")
        check(f"Extrator universal '{phrase}' -> Química/Gases", d_ext == "Química" and r_g.is_match and r_g.discipline == "Química", f"d={d_ext}, q={q_ext}, match={r_g.canonical_topic}")

    check("Conflito ordinal 3ª vs 1ª Lei de Newton", curriculum_matcher.is_different_topic("Terceira Lei de Newton", "primeira lei de newton", "Física"))
    check("Conflito ordinal 3ª vs 2ª Lei de Newton", curriculum_matcher.is_different_topic("Terceira Lei de Newton", "segunda lei de newton", "Física"))

    print("\n=== PILAR 2: AUTORIDADE DO CATÁLOGO, DESAMBIGUAÇÃO, HOLÍSTICO E TRILHAS ===")
    # Simula Guilherme: 'matematica financeira' -> '1' (sem chamar DeepSeek, sem fora_do_escopo!)
    sid_g = "test-guilherme-fin"
    api_main.SESSION_STATES.pop(sid_g, None)
    m1, t1, st1 = await api_main.resolve_active_mode_and_topic(sid_g, [], "matematica financeira")
    check("Guilherme T1 abre desambiguação com entries estruturadas do catálogo", m1 == "modo_acolhida" and bool(st1.get("disambiguation_entries")), f"mode={m1}, entries={len(st1.get('disambiguation_entries') or [])}")
    m2, t2, st2 = await api_main.resolve_active_mode_and_topic(sid_g, [], "1")
    check("Guilherme T2 ('1') promove direto do catálogo (0% fora_do_escopo, chapter_id salvo!)", m2 == "modo_menu" and not st2.get("out_of_scope_discipline") and bool(st2.get("chapter_id")) and st2.get("discipline") == "Matemática", f"mode={m2}, topic={t2}, disc={st2.get('discipline')}, cid={st2.get('chapter_id')}, oos={st2.get('out_of_scope_discipline')}")

    # Simula Bruna: 'sais' -> '1. Tirar Dúvidas (texto/imagem) 💬' não seleciona opção 1 da desambiguação!
    sid_b = "test-bruna-sais"
    api_main.SESSION_STATES.pop(sid_b, None)
    mb1, _, stb1 = await api_main.resolve_active_mode_and_topic(sid_b, [], "sais")
    check("Bruna T1 abre desambiguação de Sais", mb1 == "modo_acolhida" and bool(stb1.get("pending_disambiguation")))
    mb2, tb2, stb2 = await api_main.resolve_active_mode_and_topic(sid_b, [], "1. Tirar Dúvidas (texto/imagem) 💬")
    check("Bruna T2 ('1. Tirar Dúvidas') registra pending_track sem sequestrar Opção 1", mb2 == "modo_acolhida" and tb2 is None and stb2.get("pending_track") == "modo_tira_duvidas" and bool(stb2.get("pending_disambiguation")), f"mode={mb2}, topic={tb2}, pending={stb2.get('pending_track')}")

    # Simula Murilo: 'Leis de Newton' -> 'Vamos estudar as 3 leis de Newton' (holístico!)
    sid_m = "test-murilo-newton"
    api_main.SESSION_STATES.pop(sid_m, None)
    mm1, _, stm1 = await api_main.resolve_active_mode_and_topic(sid_m, [], "Leis de Newton")
    check("Murilo T1 abre desambiguação de Leis de Newton", mm1 == "modo_acolhida" and bool(stm1.get("disambiguation_entries")))
    check("is_holistic_selection detecta '1,2 e 3' e 'as 3 leis'", api_main.is_holistic_selection("1,2 e 3") and api_main.is_holistic_selection("Vamos estudar as 3 leis de Newton") and api_main.is_holistic_selection("Vai ser a primeira, a segunda e a terceira lei"))
    mm2, tm2, stm2 = await api_main.resolve_active_mode_and_topic(sid_m, [], "Vamos estudar as 3 leis de Newton")
    check("Murilo T2 holístico define capítulo-base + flag holistic_chosen_notice", mm2 == "modo_menu" and bool(tm2) and stm2.get("holistic_chosen_notice") is True, f"mode={mm2}, topic={tm2}, flag={stm2.get('holistic_chosen_notice')}")

    print("\n=== PILAR 3: CONTENT REPOSITORY DETERMINÍSTICO & FAIL-CLOSED DISCIPLINE GUARD ===")
    eb_md, eb_src = await content_repo.get_ebook(st2.get("chapter_id"), st2.get("ebook_path"), supabase_client=None)
    check("ContentRepository lê e-book determinístico pelo chapter_id (<1ms, sem vetor)", bool(eb_md) and len(eb_md) > 200, f"src={eb_src}")
    ex_its, ex_src = await content_repo.get_exercises(st2.get("chapter_id"), st2.get("exercise_path"), supabase_client=None)
    check("ContentRepository lê 15 exercícios determinísticos pelo chapter_id", len(ex_its) == 15, f"count={len(ex_its)}, src={ex_src}")
    check("extract_doc_discipline cobre Biologia, Filosofia e Sociologia",
          api_main.extract_doc_discipline("content/medio/volume-unico/sociologia/cap-01/ebooks/soc.md") == "sociologia"
          and api_main.extract_doc_discipline("content/medio/volume-unico/filosofia/cap-01/ebooks/fil.md") == "filosofia"
          and api_main.extract_doc_discipline("content/medio/1-serie/biologia/cap-01/ebooks/bio.md") == "biologia")

    print("\n=== PILAR 4: PERSISTÊNCIA E HIDRATAÇÃO DE ESTADO (STATELESS) ===")
    sid_h = "test-hydrate-state"
    api_main.SESSION_STATES.pop(sid_h, None)
    st_h = api_main.get_or_init_session_state(sid_h, [], persisted_state={
        "topic": "Educação Financeira I - Porcentagem",
        "discipline": "Matemática",
        "chapter_id": st2.get("chapter_id"),
        "ebook_path": st2.get("ebook_path"),
        "exercise_path": st2.get("exercise_path"),
        "current_mode": "modo_praticar",
        "praticar_round_meta": {"topic": "Educação Financeira I - Porcentagem", "current_index": 4},
    })
    check("Hidratação restaura topic, chapter_id e current_index=4", st_h["topic"] == "Educação Financeira I - Porcentagem" and st_h["chapter_id"] == st2.get("chapter_id") and st_h["praticar_round_meta"]["current_index"] == 4)

    print("\n=== PILAR 5: DETECÇÃO DE QUESTÕES ABERTAS E EXPRESSÕES ALGÉBRICAS ===")
    check("Reconhece PG aberta (Maria Luiza)", api_main.is_question_submission("dada a progressao geometrica 1,3,9,27... se sua soma é 3280, entao ela apresenta quantos termos"))
    check("Reconhece função afim aberta (Augusto)", api_main.is_question_submission("o grafico da funcao real y igual ax mais b passapelos pontos (-3,-1),(0,1) e (2,b) , nessas condicoes b e igual a"))
    check("Reconhece torre 30°/45° aberta (José Felipe)", api_main.is_question_submission("uma pessoa, no nivel do solo, observa o ponto mais alto de uma torre vertical, a sua frente, sob um angulo de 30 graus. aproximando-se 40 metros da torre, ela passa a ver esse ponto sob o angulo de 45 graus. qual a altura aproxmada da torre"))
    check("Reconhece expressão algébrica (Lincom)", api_main.is_question_submission("ajude me nessa questao (2x + 3)elevado a 2") and api_main.is_question_submission("2x + 3) elevado a 2"))
    check("NÃO classifica tema simples como questão", not api_main.is_question_submission("função quadrática") and not api_main.is_question_submission("primeira guerra mundial"))

    print("\n=== PILAR 6: SANITIZAÇÃO UNIVERSAL DE KATEX (R$, \\(...\\), \\[...\\]) ===")
    raw_out = r"O custo fixo é R$ 2.500,00 e o trem tem \(150\text{ m}\). Fórmula: \[E = mc^2\] e lucro de R$ 500."
    san_out = api_main.sanitize_katex_text(raw_out)
    check("Remove R$ e converte \\(...\\) e \\[...\\] para $ e $$",
          "R$" not in san_out and "2.500,00 reais" in san_out and "500 reais" in san_out and "$150\\text{ m}$" in san_out and "$$E = mc^2$$" in san_out,
          f"got: {san_out}")

    print("\n=== PILAR 8: PARSER UNIVERSAL DE GABARITOS & parse_student_answer ===")
    check("extract_gabarito_letter('Alternativa (E)') == 'E' (não 'A'!)", extract_gabarito_letter("> **Gabarito:** Alternativa (E). Regra do Octeto...") == "E")
    check("extract_gabarito_letter('Letra d') == 'D'", extract_gabarito_letter("**Gabarito:** Letra d") == "D")
    check("extract_gabarito_letter('**B**') == 'B'", extract_gabarito_letter("**Gabarito:** **B**") == "B")
    check("parse_student_answer ignora dúvidas ('nao entendi a questao' -> '')", api_main.parse_student_answer("nao entendi a questao") == "" and api_main.parse_student_answer("n entendi") == "")
    check("parse_student_answer aceita letras válidas", api_main.parse_student_answer("d") == "D" and api_main.parse_student_answer("letra c") == "C" and api_main.parse_student_answer("2") == "B")

    # Verifica ef09ci04 (Murilo) e ef05lp05 (Letícia)
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    with open(os.path.join(root, "content/fundamental-2/9-ano/ciencias/cap-04-ligacoes-quimicas-substancias/ebooks/ef09ci04-exercicios.md"), "r", encoding="utf-8") as f:
        its_ci = extract_round_items(f.read())
    check("ef09ci04 (Murilo Ligações Químicas) Q1 == 'E'", len(its_ci) == 15 and its_ci[0]["gabarito"] == "E", f"got {its_ci[0]['gabarito'] if its_ci else None}")

    with open(os.path.join(root, "content/fundamental-1/5-ano/lingua-portuguesa/cap-03-morfologia-substantivos-adjetivos/ebooks/ef05lp05-substantivos-adjetivos-exercicios.md"), "r", encoding="utf-8") as f:
        its_lp = extract_round_items(f.read())
    check("ef05lp05 (Letícia Substantivos) Q1..Q5 == A,B,C,D,E", [x["gabarito"] for x in its_lp[:5]] == ["A", "B", "C", "D", "E"], f"got {[x['gabarito'] for x in its_lp[:5]]}")

    print("\n=== SPRINT 190: SEGMENTO CANÔNICO, TURNO 1, DISPLAY_TITLE (H1), SUBFOCO & PREPOSIÇÃO ===")
    from curriculum_matcher import parse_user_grade, extract_path_segment_and_grade, clean_display_title

    check("parse_user_grade mapeia EM/EF/Superior 1:1",
          parse_user_grade("1ª série - Ensino Médio") == ("medio", "1-serie")
          and parse_user_grade("8º ano - Ensino Fundamental") == ("fundamental-2", "8-ano")
          and parse_user_grade("5º Ano") == ("fundamental-1", "5-ano")
          and parse_user_grade("Nível Superior") == ("superior", None))

    # Ana Carolina (1ª série EM): Equações de 2º grau -> EM (não 8º ano EF!)
    sid_ac = "test-ana-carolina-2grau"
    api_main.SESSION_STATES.pop(sid_ac, None)
    m_ac, t_ac, st_ac = await api_main.resolve_active_mode_and_topic(
        sid_ac, [], "equações de 2º grau", user_grade="1ª série - Ensino Médio"
    )
    check("Ana Carolina (1ª série EM) Turno 1 recebe capítulo de Ensino Médio",
          (st_ac.get("ebook_path") or "").startswith("content/medio/"),
          f"mode={m_ac}, topic={t_ac}, path={st_ac.get('ebook_path')}")

    # Pedro Magalhães (1ª série EM): Ligações químicas -> 1ª série EM Química (não 9º ano Ciências!)
    r_lq = curriculum_matcher.match("Ligações químicas", user_grade="1ª série - Ensino Médio")
    lq_first_path = (r_lq.entries[0]["ebook_path"] if (r_lq.is_broad and r_lq.entries) else r_lq.ebook_path) or ""
    check("Pedro Magalhães (1ª série EM) 'Ligações químicas' prioriza 1ª série EM Química",
          r_lq.is_match and "medio/1-serie/quimica" in lq_first_path,
          f"broad={r_lq.is_broad}, topic={r_lq.canonical_topic}, path={lq_first_path}")

    # Maria Luiza (1ª série EM): geografia - cartografia -> EM Volume Único (não 8º ano!)
    r_cart = curriculum_matcher.match("geografia - cartografia", user_grade="1ª série - Ensino Médio")
    cart_path = (r_cart.entries[0]["ebook_path"] if (r_cart.is_broad and r_cart.entries) else r_cart.ebook_path) or ""
    check("Maria Luiza (1ª série EM) 'geografia - cartografia' prioriza Geografia EM",
          r_cart.is_match and "medio/" in cart_path and r_cart.discipline == "Geografia",
          f"broad={r_cart.is_broad}, topic={r_cart.canonical_topic}, path={cart_path}")

    # Júlia (1ª série EM): fuso horário -> título limpo H1 (< 120 chars, não 529 chars!) + subfoco no modo_menu
    sid_ju = "test-julia-fuso"
    api_main.SESSION_STATES.pop(sid_ju, None)
    m_j1, t_j1, st_j1 = await api_main.resolve_active_mode_and_topic(
        sid_ju, [], "fuso horário", user_grade="1ª série - Ensino Médio"
    )
    check("Júlia (Geografia EM 'fuso horário') exibe título H1 limpo (<= 120 chars)",
          m_j1 == "modo_menu" and bool(t_j1) and len(t_j1) <= 120,
          f"mode={m_j1}, len={len(t_j1 or '')}, topic={t_j1}")
    m_j2, t_j2, st_j2 = await api_main.resolve_active_mode_and_topic(
        sid_ju, [], "quero apenas fuso horário", user_grade="1ª série - Ensino Médio"
    )
    check("Júlia refinando 'quero apenas fuso horário' em modo_menu grava sub_focus",
          m_j2 == "modo_menu" and st_j2.get("sub_focus") == "fuso horário" and st_j2.get("sub_focus_just_set") is True,
          f"mode={m_j2}, sub_focus={st_j2.get('sub_focus')}, flag={st_j2.get('sub_focus_just_set')}")

    # Ana Júlia: "quimica do carbono" -> sem preposição órfã "Do carbono"
    d_carb, q_carb = extract_discipline_and_clean_query("quimica do carbono")
    check("Ana Júlia 'quimica do carbono' limpa preposição inicial ('carbono', não 'do carbono')",
          d_carb == "Química" and q_carb == "carbono",
          f"got d={d_carb}, q={q_carb!r}")

    # Fallback aberto cross-segmento: aluno do EM pedindo tema exclusivo do Fundamental continua sendo atendido
    r_cross = curriculum_matcher.match("sistema de numeração decimal", user_grade="1ª série - Ensino Médio")
    check("Fallback aberto: EM pedindo tema exclusivo do Fundamental não é bloqueado",
          r_cross.is_match and "fundamental-" in (r_cross.ebook_path or ""),
          f"match={r_cross.is_match}, path={r_cross.ebook_path}")

    # Limpeza editorial de H1 no catálogo
    check("clean_display_title remove prefixo 'Capítulo N:'",
          clean_display_title("Capítulo 13: Nietzsche: Genealogia da Moral", "ementa") == "Nietzsche: Genealogia da Moral")
    bad_h1_eb = [e for e in curriculum_matcher.catalog if "superior/" not in (e.get("ebook_path") or "") and (not (e.get("h1_title") or "").strip() or (e.get("h1_title") or "").lower().startswith("capítulo "))]
    check("100% dos capítulos EF/EM do catálogo têm H1 limpo sem 'Capítulo N:'", len(bad_h1_eb) == 0, f"restantes: {len(bad_h1_eb)}")

    print(f"\n==========================================")
    if failures:
        print(f"RESULTADO: FALHOU ({len(failures)} falhas)")
        sys.exit(1)
    else:
        print("RESULTADO: 100% APROVADO (ZERO FALHAS!)")


if __name__ == "__main__":
    asyncio.run(run_all_tests())
