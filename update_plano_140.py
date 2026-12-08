# -*- coding: utf-8 -*-
with open('plano_educamob_escola_digital.md', 'r', encoding='utf-8') as f:
    text = f.read()

novo_item = """
140. Produção e Homologação do Lote 9 de Listas de Exercícios de História EM (Capítulos 45 ao 49 — Abertura do Eixo V: Cultura, Ideologias, Ciência e Sociedade no Antropoceno) ✅ Concluído
- **Data de Homologação:** 17 de Novembro de 2026.
- **Escopo Executado:** Capítulos 45 ao 49 do componente História — Ensino Médio (Volume Único / Eixo V: Cultura, Ideologias, Ciência e Sociedade no Antropoceno):
  1. *Capítulo 45:* Humanismo e Renascimento Cultural: Antropocentrismo, Perspectiva e a Ruptura Moderna (`em-his-c45-humanismo-renascimento-cultural-antropocentrismo-ruptura-moderna-exercicios.md` — 60 questões).
  2. *Capítulo 46:* As Reformas Religiosas e a Fratura da Cristandade Ocidental (`em-his-c46-reformas-religiosas-fratura-cristandade-ocidental-exercicios.md` — 60 questões).
  3. *Capítulo 47:* O Século das Luzes: O Racionalismo Iluminista, a Enciclopédia e as Liberdades (`em-his-c47-seculo-luzes-racionalismo-iluminista-enciclopedia-liberdades-exercicios.md` — 60 questões).
  4. *Capítulo 48:* A Ciência do Século XIX: Positivismo, Higienismo, Darwinismo Social e Eugênia (`em-his-c48-ciencia-seculo-xix-positivismo-higienismo-darwinismo-social-exercicios.md` — 60 questões).
  5. *Capítulo 49:* Vanguardas Europeias e o Modernismo no Brasil: A Semana de 1922 e a Identidade Nacional (`em-his-c49-vanguardas-europeias-modernismo-brasil-semana-1922-exercicios.md` — 60 questões).
- **Métricas do Lote e Status Global:**
  - **Total de Exercícios do Lote 9:** 300 novas questões de múltipla escolha (5 listas × 60 questões, totalizando 1.500 alternativas).
  - **PROGRESSO GLOBAL DE HISTÓRIA EM:** 49 de 54 listas homologadas (2.940 de 3.240 questões — **90,7%** de todo o Ensino Médio de História).
  - **Conformidade Técnica Rígida:** Balanceamento estrito de gabaritos (exatamente 12 A, 12 B, 12 C, 12 D e 12 E por lista), resoluções em três etapas com scaffolding para as 20 questões difíceis de cada capítulo, zero cifrão (`R$`), zero termos pedantes e aprovação com Exit Code 0 no validador oficial.
"""

# Let's append novo_item to the text
text = text.rstrip() + "\n" + novo_item

with open('plano_educamob_escola_digital.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("plano_educamob_escola_digital.md atualizado com o Item 140!")
