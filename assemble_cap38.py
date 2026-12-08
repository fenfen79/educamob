# -*- coding: utf-8 -*-
"""
Script de montagem e validação do Capítulo 38 de Biologia:
Fisiologia Humana III: Sistema Circulatório, Ciclo Cardíaco, Hemodinâmica, Coagulação e Resposta Imunológica
"""

import os
import sys
import re
import subprocess
from collections import Counter
import cap38_basico
import cap38_inter
import cap38_dificil

def build_exercicios():
    dest_path = "content/medio/volume-unico/biologia/cap-38-fisiologia-humana-circulacao-imunidade/ebooks/em-bio-c38-obj1-fisiologia-humana-circulacao-imunidade-exercicios.md"
    temp_draft = "temp_draft.md"

    md = []
    # Frontmatter
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Biologia"')
    md.append('objeto_de_conhecimento: "Fisiologia Humana III: Sistema Circulatório, Ciclo Cardíaco, Hemodinâmica, Coagulação e Resposta Imunológica"')
    md.append('ebook_fonte: "em-bio-c38-obj1-fisiologia-humana-circulacao-imunidade.md"')
    md.append('habilidades: "EM13CNT202, EM13CNT302"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Lista de Exercícios: Fisiologia Humana III — Sistema Circulatório, Hemodinâmica e Imunobiologia")
    md.append("")

    # Nível Básico (Questões 1-20)
    md.append("## Nível Básico (Questões 1-20)")
    md.append("")
    for q in cap38_basico.q_basico:
        num = q['numero']
        num_str = f"{num:02d}"
        hab = q.get('habilidade', 'EM13CNT202')
        gab = q['gabarito'].upper()
        enunciado = q['enunciado'].strip()
        resp_correta = q[gab].strip()

        md.append(f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: fisiologia-humana-circulacao-imunidade -->")
        md.append(f"### Questão {num}")
        md.append("")
        md.append(enunciado)
        md.append("")
        for alt in ['A', 'B', 'C', 'D', 'E']:
            md.append(f"{alt.lower()}) {q[alt].strip()}")
        md.append("")
        md.append(f"**Gabarito:** {gab}")
        md.append(f"- **Justificativa:** A alternativa correta é a letra {gab} ({resp_correta}).")
        md.append("")

    # Nível Intermediário (Questões 21-40)
    md.append("## Nível Intermediário (Questões 21-40)")
    md.append("")
    for q in cap38_inter.q_inter:
        num = q['numero']
        num_str = f"{num:02d}"
        hab = q.get('habilidade', 'EM13CNT202')
        gab = q['gabarito'].upper()
        enunciado = q['enunciado'].strip()
        resp_correta = q[gab].strip()

        md.append(f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: fisiologia-humana-circulacao-imunidade -->")
        md.append(f"### Questão {num}")
        md.append("")
        md.append(enunciado)
        md.append("")
        for alt in ['A', 'B', 'C', 'D', 'E']:
            md.append(f"{alt.lower()}) {q[alt].strip()}")
        md.append("")
        md.append(f"**Gabarito:** {gab}")
        md.append(f"- **Justificativa:** A alternativa correta é a letra {gab} ({resp_correta}).")
        md.append("")

    # Nível Difícil (Questões 41-60)
    md.append("## Nível Difícil (Questões 41-60)")
    md.append("")
    for q in cap38_dificil.q_dificil:
        num = q['numero']
        num_str = f"{num:02d}"
        hab = q.get('habilidade', 'EM13CNT202')
        gab = q['gabarito'].upper()
        enunciado = q['enunciado'].strip()

        res_detalhada = cap38_dificil.resolucoes_dificil.get(num, "")
        res_detalhada = res_detalhada.replace("\\n", "\n")

        md.append(f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: fisiologia-humana-circulacao-imunidade -->")
        md.append(f"### Questão {num}")
        md.append("")
        md.append(enunciado)
        md.append("")
        for alt in ['A', 'B', 'C', 'D', 'E']:
            md.append(f"{alt.lower()}) {q[alt].strip()}")
        md.append("")
        md.append(f"**Gabarito:** {gab}")
        md.append("**Resolução Detalhada:**")
        md.append(res_detalhada)
        md.append("")

    # Referências
    md.append("## Referências")
    md.append("")
    md.append("1. ABBAS, Abul K.; LICHTMAN, Andrew H.; PILLAI, Shiv. *Imunologia Celular e Molecular*. 9. ed. Rio de Janeiro: Elsevier, 2019.")
    md.append("2. AIRES, Margarida de Mello. *Fisiologia*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    md.append("3. BERNE, Robert M.; LEVY, Matthew N.; KOEPPEN, Bruce M.; STANTON, Bruce A. *Fisiologia*. 6. ed. Rio de Janeiro: Elsevier, 2009.")
    md.append("4. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    md.append("5. GUYTON, Arthur C.; HALL, John E. *Tratado de Fisiologia Médica*. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    md.append("")

    conteudo = "\n".join(md)

    # 1. Auditoria Preventiva de Gabaritos
    gabs = re.findall(r'\*\*Gabarito:\*\*\s*([A-E])', conteudo)
    print(f"Total de Gabaritos detectados: {len(gabs)}")
    counts = Counter(gabs)
    print(f"Contagem por letra: {counts}")
    if len(gabs) != 60 or any(c != 12 for c in counts.values()):
        print("[ERRO CRÍTICO] Gabaritos não balanceados perfeitamente em 12 A-E!")
        sys.exit(1)

    # 2. Auditoria Preventiva de R$
    if "R$" in conteudo:
        print("[ERRO CRÍTICO] Símbolo 'R$' detectado no conteúdo gerado!")
        idx = conteudo.find("R$")
        print(conteudo[max(0, idx-50):idx+50])
        sys.exit(1)

    # 3. Auditoria Preventiva de Termos Pedantes / Proibidos
    padroes_pedantes = [
        r"\bsupracitad[oa]s?\b", r"\boutrossim\b", r"\bdestarte\b", r"\bprecípu[oa]s?\b",
        r"\bconsubstancia\w*\b", r"\bdepreende-se\b", r"\bassertiva\b", r"\bmormente\b",
        r"\bno\s+tocante\s+a\b", r"\batinente\w*\b", r"\bconcernente\w*\b", r"\bdirimir\b",
        r"\benseja\w*\b", r"\bauferir\b", r"\bprescind\w*\b", r"\bimprescind\w*\b",
        r"\binexor\w*\b", r"\bidiossincra\w*\b", r"\banátema\b", r"\bprerrogativa\w*\b",
        r"\bcorrobor\w*\b", r"\bintrínsec[oa]s?\b", r"\bextrínsec[oa]s?\b", r"\bdicotomi\w*\b",
        r"\bsubjacente\w*\b", r"\befêmer[oa]s?\b", r"\bmitigar\b", r"\bfomentar\b",
        r"\bhegemônic\w*\b", r"\bepistemológic\w*\b", r"\bontológico\w*\b", r"\baxiológic\w*\b",
        r"\bteleológico\w*\b", r"\bhermenêutic\w*\b", r"\bpropedêutico\w*\b", r"\bvernáculo\b"
    ]
    for pat in padroes_pedantes:
        m = re.search(pat, conteudo, re.IGNORECASE)
        if m:
            print(f"[ERRO CRÍTICO] Termo proibido detectado: '{m.group(0)}'!")
            idx = conteudo.lower().find(m.group(0).lower())
            print(conteudo[max(0, idx-50):idx+50])
            sys.exit(1)

    # 4. Auditoria de Closed-World (Epônimos e Hífens)
    with open("content/medio/volume-unico/biologia/cap-38-fisiologia-humana-circulacao-imunidade/ebooks/em-bio-c38-obj1-fisiologia-humana-circulacao-imunidade.md", "r", encoding="utf-8") as f:
        ebook_txt = f.read()

    compounds = set(re.findall(r'\b[A-Z][a-z]+-[A-Z][a-z]+\b', conteudo))
    for c in compounds:
        if c not in ebook_txt:
            print(f"[ERRO CRÍTICO] Termo composto com hífen não pareado com e-book: {c}")
            sys.exit(1)

    print("[AUDITORIA INTERNA APROVADA] Todas as 60 questões atendem rigorosamente às travas pedagógicas!")

    # Escrever no rascunho temporário
    with open(temp_draft, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário salvo com sucesso ({len(conteudo)} bytes).")

    # Invocar o validador educamob
    cmd = [sys.executable, "validador_educamob.py", temp_draft, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO TOTAL] Cap 38 validado e homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    build_exercicios()
