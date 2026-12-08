# -*- coding: utf-8 -*-
"""
Script que atualiza o final do generate_cap46_clean.py para gerar temp_draft_c46.md diretamente
"""

with open('generate_cap46_clean.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's find where all_raw is defined
pos = text.find('all_raw = raw_data_basico + raw_data_inter + raw_data_dificil')
if pos == -1:
    print("ERRO: all_raw não encontrado!")
    exit(1)

prefix = text[:pos]

suffix = '''all_raw = raw_data_basico + raw_data_inter + raw_data_dificil
    
    processed_questions = []
    
    for i, data in enumerate(all_raw, start=1):
        target_gab = cycle[(i - 1) % 5]
        nivel = "basico" if i <= 20 else ("intermediario" if i <= 40 else "dificil")
        
        opts = {}
        distratores_list = list(data["distratores"])
        
        for letter in ["A", "B", "C", "D", "E"]:
            if letter == target_gab:
                opts[letter.lower()] = data["correta"]
            else:
                opts[letter.lower()] = distratores_list.pop(0)
                
        q_obj = {
            "num": i,
            "nivel": nivel,
            "hab": data["hab"],
            "enunciado": data["enunciado"],
            "opts": opts,
            "gabarito": target_gab,
        }
        if nivel in ["basico", "intermediario"]:
            q_obj["resolucao"] = data["resolucao"]
        else:
            q_obj["resolucao_etapas"] = data["resolucao_etapas"]
            
        processed_questions.append(q_obj)
        
    lines = []
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Ruptura Religiosa na Europa do Século XVI: A Crise Institucional e Moral do Clero Romano (Simonia e Venda de Indulgências); Martinho Lutero e a Reforma Luterana na Alemanha (As 95 Teses de Wittenberg, A Salvação pela Fé e a Livre Interpretação das Escrituras); João Calvino e a Teoria da Predestinação Absoluta (A Relação Histórica entre a Ética Calvinista e o Espírito do Capitalismo); O Cisma Anglicano de Henrique VIII na Inglaterra; A Contrarreforma Católica: O Concílio de Trento, O Tribunal do Santo Ofício da Inquisição, O Index Librorum Prohibitorum e a Criação da Companhia de Jesus."
ebook_fonte: "em-his-c46-reformas-religiosas-fratura-cristandade-ocidental.md"
habilidades: "EM13CHS101, EM13CHS102, EM13CHS104, EM13CHS501"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# A Ruptura Religiosa na Europa do Século XVI: A Crise Institucional e Moral do Clero Romano (Simonia e Venda de Indulgências); Martinho Lutero e a Reforma Luterana na Alemanha (As 95 Teses de Wittenberg, A Salvação pela Fé e a Livre Interpretação das Escrituras); João Calvino e a Teoria da Predestinação Absoluta (A Relação Histórica entre a Ética Calvinista e o Espírito do Capitalismo); O Cisma Anglicano de Henrique VIII na Inglaterra; A Contrarreforma Católica: O Concílio de Trento, O Tribunal do Santo Ofício da Inquisição, O Index Librorum Prohibitorum e a Criação da Companhia de Jesus.

"""
    lines.append(header)
    lines.append("## Nível Básico (Questões 1-20)\\n")
    for q in processed_questions:
        if q["num"] == 21:
            lines.append("## Nível Intermediário (Questões 21-40)\\n")
        elif q["num"] == 41:
            lines.append("## Nível Difícil (Questões 41-60)\\n")
            
        lines.append(f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: a-ruptura-religiosa-na-europa-do-seculo-xvi -->")
        lines.append(f"### Questão {q['num']:02d}\\n")
        lines.append(f"{q['enunciado']}\\n")
        for let in ["a", "b", "c", "d", "e"]:
            lines.append(f"{let}) {q['opts'][let]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito']}\\n")
        
        if q["nivel"] in ["basico", "intermediario"]:
            lines.append(f"**Resolução:**\\n{q['resolucao']}\\n")
        else:
            lines.append("**Resolução Detalhada:**")
            for e_idx, etapa in enumerate(q["resolucao_etapas"], start=1):
                lines.append(f"- **Etapa {e_idx}:** {etapa}")
            lines.append("")
            
    referencias = """## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- CALVINO, João. *As Institutas ou Instituição da Religião Cristã*. São Paulo: Cultura Cristã, 2006.
- DELUMEAU, Jean. *O Nascimento e a Afirmação da Reforma*. São Paulo: Pioneira, 1989.
- ELTON, G. R. *A Europa Durante a Reforma: 1517-1559*. Lisboa: Editorial Presença, 1982.
- HILL, Christopher. *O Eleito de Deus: Oliver Cromwell e a Revolução Inglesa*. São Paulo: Companhia das Letras, 1990.
- LUTERO, Martinho. *Da Liberdade do Cristão*. São Paulo: Unesp, 1998.
- PROSPERI, Adriano. *O Concílio de Trento: Uma Introdução Histórica*. São Paulo: Loyola, 2013.
- WEBER, Max. *A Ética Protestante e o "Espírito" do Capitalismo*. Tradução de José Marcos Mariani de Macedo. São Paulo: Companhia das Letras, 2004.
"""
    lines.append(referencias)
    
    conteudo = "\\n".join(lines)
    with open('temp_draft_c46.md', 'w', encoding='utf-8') as f_out:
        f_out.write(conteudo)
    print("temp_draft_c46.md gerado com sucesso!")

    # Verificacao de gabaritos
    from collections import Counter
    gabs = [q["gabarito"] for q in processed_questions]
    print("Contagem de gabaritos:", Counter(gabs))

if __name__ == '__main__':
    run()
'''

with open('generate_cap46_clean.py', 'w', encoding='utf-8') as f:
    f.write(prefix + suffix)

print("generate_cap46_clean.py corrigido com sucesso!")
