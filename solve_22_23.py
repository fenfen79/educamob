# -*- coding: utf-8 -*-
import re, os, subprocess, sys, random
import subs_ef06ma22_23
from fix_batch3_by_qnum import add_etapas_to_diff, rebalance_content, refs, replace_prompt, replace_options

src_path = 'content/fundamental-2/6-ano/matematica/cap-15-retas-paralelas-perpendiculares/ebooks/ef06ma22-ef06ma23-exercicios.md'
with open(src_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update ebook_fonte
ebs = [f for f in os.listdir(os.path.dirname(src_path)) if f.endswith('.md') and not f.endswith('exercicios.md')]
if ebs:
    content = re.sub(r'ebook_fonte:\s*["\']?(.*?)["\']?\s*$', f'ebook_fonte: "{", ".join(ebs)}"', content, flags=re.MULTILINE)

# 2. Prompts Q41-Q60
prompts_map = {
    41: subs_ef06ma22_23.subs_22_23[3][1],
    43: subs_ef06ma22_23.subs_22_23[4][1],
    44: subs_ef06ma22_23.subs_22_23[5][1],
    45: subs_ef06ma22_23.subs_22_23[6][1],
    46: subs_ef06ma22_23.subs_22_23[7][1],
    47: subs_ef06ma22_23.subs_22_23[8][1],
    48: subs_ef06ma22_23.subs_22_23[9][1],
    49: subs_ef06ma22_23.subs_22_23[10][1],
    50: subs_ef06ma22_23.subs_22_23[12][1],
    51: subs_ef06ma22_23.subs_22_23[18][1],
    52: subs_ef06ma22_23.subs_22_23[23][1],
    53: subs_ef06ma22_23.subs_22_23[28][1],
    57: subs_ef06ma22_23.subs_22_23[34][1],
    58: subs_ef06ma22_23.subs_22_23[36][1],
    59: subs_ef06ma22_23.subs_22_23[38][1],
    60: subs_ef06ma22_23.subs_22_23[40][1],
}

for q, p in prompts_map.items():
    content = replace_prompt(content, q, p)

# 3. Specific Options replacements
# Q34:
content = replace_options(content, 34, [
    "O conceito de perpendicularismo deixaria de existir na matemática.",
    "As retas paralelas passariam a se cruzar em um ponto no mesmo plano.",
    subs_ef06ma22_23.subs_22_23[0][1],
    "Todas as retas tornariam-se coincidentes e indistinguíveis.",
    "O ângulo entre retas perpendiculares mudaria para 180 graus."
])

# Q39:
content = replace_options(content, 39, [
    "Manter apenas o esquadro solto na folha sem nenhum apoio de régua.",
    "Girar o transferidor em ângulos alternados a cada linha traçada.",
    subs_ef06ma22_23.subs_22_23[1][1],
    "Usar o compasso para traçar arcos sem definir linhas de base.",
    "Desenhar todas as retas a mão livre sem instrumentos de medição."
])

# Q40:
content = replace_options(content, 40, [
    "Na exclusão total de eixos cartesianos nos programas de desenho.",
    subs_ef06ma22_23.subs_22_23[2][1],
    "Na dependência da firmeza da mão do usuário sobre o mouse.",
    "Na substituição de retas por curvas aproximadas pelo computador.",
    "No fato de que computadores não conseguem desenhar ângulos retos."
])

# Q47:
content = replace_options(content, 47, [
    "Serão paralelogramos não retângulos, pois as bordas deixam de formar ângulos retos de 90°.",
    "As folhas manterão o formato retangular inalterado.",
    "O erro de 0,5° é desprezível e as folhas continuam perfeitamente retangulares.",
    "As folhas assumirão o formato de trapézios com lados curvos.",
    "O bloco será transformado em uma figura tridimensional sem faces planas."
])

# Q48:
content = replace_options(content, 48, [
    "A reta R3 continuará perfeitamente paralela à parede P.",
    "A rota R3 manterá o paralelismo com a parede P sem sofrer alterações.",
    "A reta R3 deixará de ser paralela à parede P e acabará cruzando-a, pois a mudança de 5° quebrou o paralelismo.",
    "O robô passará a andar em círculos concêntricos fechados.",
    "A trajetória R3 se tornará perpendicular à parede P imediatamente."
])

# Q49:
content = replace_options(content, 49, [
    "R e S devem cruzar T em ângulos de 60° e 120°.",
    "As retas R e S só se cruzarão fora do terreno.",
    "R e S devem formar o mesmo ângulo (por exemplo, 90°) com a reta transversal T (ângulos correspondentes congruentes).",
    "A cal utilizada deve ter densidade uniforme em toda a extensão.",
    "Nenhuma das outras alternativas é correta."
])

# Q50:
content = replace_options(content, 50, [
    "As agulhas vizinhas compensarão o desvio automaticamente mantendo o paralelismo.",
    "A costura 7 interceptará a costura vizinha 8 ao longo do tecido, pois retas coplanares não paralelas são concorrentes.",
    "As dez costuras continuarão estritamente paralelas.",
    "As costuras formarão quadrados perfeitos sem defeitos.",
    "O desvio de 1° não afeta o paralelismo entre as retas."
])

# Q51:
content = replace_options(content, 51, [
    "Não, pois retas perpendiculares à base nunca são paralelas entre si.",
    "Sim, porque retas concorrentes à base são paralelas entre si.",
    "Sim: se duas retas em um mesmo plano são perpendiculares a uma mesma reta guia, elas são paralelas entre si.",
    "Não, pois dependerá da habilidade manual de cada desenhista.",
    "Sim, mas apenas em distâncias menores que cinco metros."
])

# Q52:
content = replace_options(content, 52, [
    "Sim, a precisão visual do desenhista garante o ângulo reto.",
    "Não; sem o travamento por ferramenta ou comando de precisão, não há garantia matemática de ângulo reto de 90°.",
    "Sim, pois qualquer reta oblíqua é perpendicular a eixos ortogonais.",
    "Sim, a impressão no papel garante a perpendicularidade.",
    "Não, programas de computador não realizam cálculos de geometria."
])

# Q54:
content = replace_options(content, 54, [
    "A Reta C permanecer estática enquanto a Reta T se move livremente.",
    "A Reta C girar de forma aleatória e independente.",
    "A Reta C girar no mesmo sentido com a mesma variação angular da Reta T, mantendo o ângulo de 90° entre elas.",
    "As duas retas passarem a coincidir em todos os seus pontos.",
    "A Reta T passar a ser paralela à Reta C em vez de perpendicular."
])

# Q55:
content = replace_options(content, 55, [
    "A medição visual dos operários sem o uso de instrumentos de precisão.",
    "A verificação da largura do asfalto ao longo da pista.",
    "A aferição com gabarito rígido (esquadro de construção de 90°) apoiado no ponto de cruzamento das vias.",
    "O alinhamento do sol em relação às vias no horário do meio-dia.",
    "O uso de uma corda esticada sem verificação de ângulos."
])

# Q56:
content = replace_options(content, 56, [
    "Porque o esquadro desliza livremente sem manter ângulos fixos.",
    "Pois a inclinação do cateto do esquadro é transladada sem alteração ao longo da régua guia, mantendo o mesmo ângulo com a base.",
    "Porque retas desenhadas com instrumentos sempre se cruzam no infinito.",
    "Pois a folha de papel é flexível e altera a curvatura das retas.",
    "Por propriedades físicas não geométricas do material plástico."
])

# Q57:
content = replace_options(content, 57, [
    "Retas concorrentes oblíquas (não perpendiculares), pois se cruzam formando ângulos diferentes de 90°.",
    "Retas estritamente paralelas que jamais se interceptam.",
    "Retas concorrentes perpendiculares com ângulo de 90°.",
    "Retas coincidentes que ocupam a mesma posição no plano.",
    "Retas reversas situadas em planos espaciais distintos."
])

# Q58:
content = replace_options(content, 58, [
    "O teorema de que retas concorrentes nunca formam ângulos congruentes.",
    "O postulado euclidiano de que uma transversal que corta retas paralelas forma ângulos correspondentes congruentes.",
    "A propriedade de que retas paralelas sempre se curvam com o horizonte.",
    "A regra de que ângulos correspondentes são sempre suplementares.",
    "O axioma de que retas no plano só admitem ângulos retos."
])

# Q59:
content = replace_options(content, 59, [
    "Aumentar o zoom da tela até que os eixos pareçam retos.",
    "Mudar a cor das retas para vermelho indicando ortogonalidade.",
    "Usar a ferramenta de construção paramétrica de reta perpendicular (ângulo fixo de 90°).",
    "Ajustar a posição manualmente pelo teclado sem usar comandos específicos.",
    "Reiniciar o software toda vez que uma reta for movimentada."
])

# Q60:
content = replace_options(content, 60, [
    "Um ângulo raso de 180 graus.",
    "Um ângulo agudo menor que 45 graus.",
    "Um ângulo reto de exatamente 90 graus.",
    "Um ângulo obtuso entre 90 e 180 graus.",
    "Um ângulo nulo de zero graus."
])

# 4. Add etapas
content = add_etapas_to_diff(content)

# 5. Add refs if missing
if '## Referências' not in content:
    content = content.strip() + '\n' + refs

# 6. Rebalance gabarito
content = rebalance_content(content)

with open('temp_draft.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved temp_draft.md. Running validator on ef06ma22-ef06ma23...", flush=True)
res = subprocess.run(['python', '-X', 'utf8', 'validador_educamob.py', 'temp_draft.md', src_path], capture_output=True, text=True)
print(res.stdout, flush=True)
if res.returncode == 0:
    print("SUCCESS! EXIT CODE 0!", flush=True)
else:
    print("FAILED with code", res.returncode, flush=True)
