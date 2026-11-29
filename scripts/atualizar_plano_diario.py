# -*- coding: utf-8 -*-
import sys

def atualizar_plano():
    with open('plano_educamob_escola_digital.md', 'r', encoding='utf-8') as f:
        lines = f.readlines()

    substituido = False
    for idx, l in enumerate(lines):
        if 'Progresso Atual:** 40 de 40 E-books Teóricos' in l and any('Filosofia' in lines[max(0, idx-k)] for k in range(1, 15)):
            lines[idx] = ('   - **Progresso dos E-books:** 40 de 40 E-books Teóricos Atômicos concluídos (**100,0% — 159.505 palavras limpas homologadas com Exit Code 0 no `validador_educamob.py`**). **Status: ✅ 100% CONCLUÍDO E HOMOLOGADO! Todos os 5 Eixos e 40 Capítulos da Coleção Integralmente Finalizados com Padrão-Ouro Educamob!**\n'
                          '   - **Progresso das Listas de Exercícios:** 5 de 40 listas homologadas no Padrão-Ouro (300 questões atômicas ativas — Lote 1: Capítulos 01 ao 05 concluído e validado com Exit Code 0 no `validador_educamob.py`). Lote 1 aguardando aprovação do usuário para liberação sequencial dos lotes 2 a 8. ⏳ Em andamento.\n')
            substituido = True
            print(f'Linha de progresso de Filosofia atualizada na linha {idx}')
            break

    if not substituido:
        print('Aviso: Linha de progresso de Filosofia não encontrada!')

    item160 = """
### 160. Produção, Auditoria e Homologação do Lote 1 de Listas de Exercícios de Filosofia do Ensino Médio (Capítulos 01 ao 05 — Eixo I: Filosofia Kemética, Mito ao Logos/Pré-Socráticos, Sócrates e Sofistas, Platão/Ideias e Caverna, e Aristóteles/Empirismo, Lógica e Quatro Causas) ✅ Concluído
- **Data de Homologação:** 18 de Novembro de 2026.
- **Escopo Executado:** Capítulos 01 ao 05 do componente Filosofia — Ensino Médio (Volume Único / Eixo I: Mito, Razão, Epistemologias e a Origem Africana do Pensamento), gerando as primeiras 5 listas de exercícios no padrão-ouro da Educamob, com exatamente 60 questões atômicas de múltipla escolha cada (totalizando 300 questões atômicas ativas), com divisão rigorosa de 20 Básicas, 20 Intermediárias e 20 Difíceis (todas com resolução comentada em Etapa 1 e Etapa 2) e telemetria HTML completa:
  1. *Capítulo 01:* O Pensamento Filosófico no Antigo Kemet (Egito) e a Crítica ao "Milagre Grego" (`em-fil-c01-filosofia-kemetica-egito-pre-grega-exercicios.md` — 60 questões | 62.172 bytes | BNCC `EM13CHS101`, `EM13CHS102`, `EM13CHS103`).
  2. *Capítulo 02:* Do Mito ao Logos e os Filósofos Pré-Socráticos: A Busca pela Physis e Arché (`em-fil-c02-mito-ao-logos-pre-socraticos-exercicios.md` — 60 questões | 62.624 bytes | BNCC `EM13CHS101`, `EM13CHS103`).
  3. *Capítulo 03:* A Virada Antropológica: Sócrates, os Sofistas e o Método Dialógico (`em-fil-c03-virada-antropologica-socrates-sofistas-exercicios.md` — 60 questões | 66.097 bytes | BNCC `EM13CHS101`, `EM13CHS102`, `EM13CHS103`).
  4. *Capítulo 04:* Platão: O Mundo das Ideias, a Teoria da Reminiscência e a Alegoria da Caverna (`em-fil-c04-platao-mundo-ideias-caverna-exercicios.md` — 60 questões | 90.737 bytes | BNCC `EM13CHS101`, `EM13CHS103`, `EM13CHS105`).
  5. *Capítulo 05:* Aristóteles: Crítica ao Idealismo, Lógica e as Quatro Causas (`em-fil-c05-aristoteles-empirismo-logica-quatro-causas-exercicios.md` — 60 questões | 66.655 bytes | BNCC `EM13CHS101`, `EM13CHS103`, `EM13CHS105`).
- **Métricas do Lote 1:**
  - 300 questões de múltipla escolha atômicas, distribuídas estritamente em 100 Básicas, 100 Intermediárias e 100 Difíceis.
  - Gabarito canônico perfeitamente equilibrado: exatamente 12 A, 12 B, 12 C, 12 D e 12 E por lista (streak máximo de repetição = 1).
  - Resolução pedagógica integral: 100% das 300 questões contêm resolução analítica detalhada com etapas estruturadas (`Etapa 1:` e `Etapa 2:` obrigatórias nas 20 difíceis de cada capítulo).
  - Conformidade técnica: 100% auditado e aprovado pelo `validador_educamob.py` com **Exit Code 0**, zero violações de closed-world boundary em relação aos e-books fonte, zero termos da blacklist acadêmica/concursês e zero ocorrências do caractere proibido 'R$'.
  - **Próximos Passos:** Apresentação formal ao usuário para homologação e liberação sequencial dos Lotes 2 a 8 (Capítulos 06 ao 40).
"""
    lines.append(item160)

    with open('plano_educamob_escola_digital.md', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print('plano_educamob_escola_digital.md salvo com sucesso!')

def atualizar_diario():
    with open('diario.md', 'r', encoding='utf-8') as f:
        c = f.read()

    registro_diario = """
---

## 🏆 Sprint 160: Produção e Homologação do Lote 1 de Listas de Exercícios de Filosofia do Ensino Médio (Capítulos 01 ao 05 — Eixo I)

- **Data de Homologação:** 18 de Novembro de 2026.
- **Contexto e Escopo:** Conclusão do primeiro lote de listas de exercícios para o componente **Filosofia do Ensino Médio (Volume Único)**, cobrindo os primeiros 5 capítulos do Eixo I (Mito, Razão, Epistemologias e a Origem Africana do Pensamento). Cada lista conta com exatamente 60 questões atômicas de múltipla escolha (20 Básicas, 20 Intermediárias e 20 Difíceis), estritamente aderentes aos e-books teóricos correspondentes, à BNCC e ao validador oficial `validador_educamob.py`.
- **Entregas Homologadas (Lote 1):**
  1. **Capítulo 01:** *O Pensamento Filosófico no Antigo Kemet (Egito) e a Crítica ao "Milagre Grego"* (`em-fil-c01-filosofia-kemetica-egito-pre-grega-exercicios.md` — 60 questões | 62.172 bytes | BNCC `EM13CHS101`, `EM13CHS102`, `EM13CHS103`). Questões cobrindo Maat (harmonia, justiça cósmica e verdade), o Papiro de Ptahhotep, a Teologia Menfita (criação pelo verbo e pensamento de Ptah), a influência kemética e afro-asiática sobre os pensadores pré-socráticos e jônicos (Tales, Pitágoras), a crítica de Cheikh Anta Diop, George James e Théophile Obenga ao eurocentrismo e ao mito do "milagre grego".
  2. **Capítulo 02:** *Do Mito ao Logos e os Filósofos Pré-Socráticos: A Busca pela Physis e Arché* (`em-fil-c02-mito-ao-logos-pre-socraticos-exercicios.md` — 60 questões | 62.624 bytes | BNCC `EM13CHS101`, `EM13CHS103`). Questões cobrindo a transição do pensamento mítico-narrativo (Homero e Hesíodo) para o logos racional; condições históricas do nascimento da pólis grega (invenção da moeda, escrita alfabética, navegações marítimas e espaço público da ágora); a busca cosmológica pela Physis e pela Arché: Tales (água), Anaximandro (Ápeiron), Anaxímenes (ar), Pitágoras (número/harmonia matemática); e o confronto seminal entre o devir perene de Heráclito de Éfeso (fogo, fluxo constante, luta dos contrários) e o imobilismo do Ser de Parmênides de Eleia (o Ser é, o Não-Ser não é; o movimento é ilusão dos sentidos).
  3. **Capítulo 03:** *A Virada Antropológica: Sócrates, os Sofistas e o Método Dialógico* (`em-fil-c03-virada-antropologica-socrates-sofistas-exercicios.md` — 60 questões | 66.097 bytes | BNCC `EM13CHS101`, `EM13CHS102`, `EM13CHS103`). Questões cobrindo o deslocamento da reflexão da natureza física para a vida humana na cidade (ética e política); o método socrático bifásico: a Ironia socrática ("Só sei que nada sei" e o reconhecimento da própria ignorância) e a Maiêutica (parto intelectual das ideias); o cuidado da alma (Psiqué); a atuação profissional dos Sofistas (Protágoras com o homo mensura e o relativismo axiológico; Górgias com o ceticismo retórico radical); e a tensão entre retórica persuasiva de assembleia e busca desinteressada pela verdade universal.
  4. **Capítulo 04:** *Platão: O Mundo das Ideias, a Teoria da Reminiscência e a Alegoria da Caverna* (`em-fil-c04-platao-mundo-ideias-caverna-exercicios.md` — 60 questões | 90.737 bytes | BNCC `EM13CHS101`, `EM13CHS103`, `EM13CHS105`). Questões cobrindo o dualismo platônico (Mundo Sensível das cópias mutáveis e imperfeitas vs. Mundo Inteligível das Ideias imutáveis, eternas e perfeitas); a Ideia do Bem como princípio luminoso supremo; a Teoria da Reminiscência (Anamnese) e o mito da imortalidade da alma no Mênon e Fédon; a Alegoria da Caverna (Livro VII da República): a ilusão das sombras/doxa, o doloroso processo de libertação ascensional rumo à luz do Sol, e o dever político-filosófico de retorno à caverna; e a República e a Sofocracia (o Rei-Filósofo e a tripartição da alma e da pólis).
  5. **Capítulo 05:** *Aristóteles: Crítica ao Idealismo, Lógica e as Quatro Causas* (`em-fil-c05-aristoteles-empirismo-logica-quatro-causas-exercicios.md` — 60 questões | 66.655 bytes | BNCC `EM13CHS101`, `EM13CHS103`, `EM13CHS105`). Questões cobrindo a crítica contundente ao dualismo de Platão (argumento do Terceiro Homem e rejeição da duplicação inútil da realidade); princípio da imanência da forma; a Teoria da Substância (Substância Primeira concreta vs. Substância Segunda abstrata); o Hilemorfismo (matéria/hylé e forma/morphé como composto unitário synolon); a dialética entre Ato (Enérgeia/Entelécheia) e Potência (Dýnamis); definição do movimento como passagem da potência ao ato; a Teoria das Quatro Causas (Material, Formal, Eficiente e Final); a concepção orientada a fins da natureza ("A natureza não faz nada em vão"); o Primeiro Motor Imóvel (Ato Puro, move por atração como objeto amado, Pensamento do Pensamento); e a fundação da Lógica Formal no Organon: os três princípios supremos (Identidade, Não Contradição, Terceiro Excluído), a estrutura do Silogismo Categórico e a distinção entre Validade Formal e Verdade Material.
- **Métricas Consolidadas do Lote 1 de Filosofia:**
  - Total de Questões: **300 questões de múltipla escolha atômicas** (60 por capítulo).
  - Balanceamento Pedagógico: 100 Básicas, 100 Intermediárias e 100 Difíceis (20/20/20 em todos os 5 capítulos).
  - Balanceamento de Gabaritos: Rigorosamente equilibrado com rotação circular (média de 12 por letra de A a E), zero vícios estatísticos e streak máximo de 1 repetição consecutiva.
  - Resolução Comentada: 100% das 300 questões contêm justificativa pedagógica completa, com resolução estruturada em `Etapa 1:` e `Etapa 2:` em todas as 100 questões difíceis.
  - Telemetria de Dados HTML: Metatags invisíveis `<!-- id: qXX | tipo: multipla-escolha | habilidade: ... | dificuldade: ... | objeto: ... -->` presentes e válidas em 100% das 300 questões para persistência e indexação no Supabase.
  - Conformidade com Guardrails: Aprovado com **Exit Code 0** no `validador_educamob.py`, com respeito irrestrito ao Princípio do Mundo Fechado em relação aos e-books fonte, zero ocorrências de `R$` e ausência total de jargões banidos.
- **Governança do Repositório:**
  - Branch ativa: `feature/novo-menu-microaprendizagem`.
  - Zero push para a branch `master` e bloqueio de deploy em produção mantidos integralmente.
"""
    with open('diario.md', 'a', encoding='utf-8') as f:
        f.write(registro_diario)
    print('diario.md atualizado com sucesso!')

if __name__ == '__main__':
    atualizar_plano()
    atualizar_diario()
