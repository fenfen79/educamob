# -*- coding: utf-8 -*-
import re, os, subprocess, sys, random
import subs_ef06ma22_23
from fix_batch3_by_qnum import add_etapas_to_diff, rebalance_content, refs

src_path = 'content/fundamental-2/6-ano/matematica/cap-15-retas-paralelas-perpendiculares/ebooks/ef06ma22-ef06ma23-exercicios.md'
with open(src_path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update ebook_fonte
ebs = [f for f in os.listdir(os.path.dirname(src_path)) if f.endswith('.md') and not f.endswith('exercicios.md')]
if ebs:
    text = re.sub(r'ebook_fonte:\s*["\']?(.*?)["\']?\s*$', f'ebook_fonte: "{", ".join(ebs)}"', text, flags=re.MULTILINE)

# 2. Split into tokens
tokens = re.split(r'(<!-- id: q\d+[^>]*-->)', text)

def update_q_block(body, q_num, new_prompt=None, new_options=None):
    m_gab = re.search(r'\n+\*\*Gabarito:\*\*', body)
    if not m_gab:
        print(f"NO GABARITO IN Q{q_num}!")
        return body
    gab_pos = m_gab.start()
    before_gab = body[:gab_pos]
    after_gab = body[gab_pos:]
    
    m_opt = re.search(r'\n([ \t]*[aA][\)\.]\s+.*)', before_gab)
    if not m_opt:
        print(f"NO OPTIONS IN Q{q_num}!")
        return body
        
    prompt_part = before_gab[:m_opt.start()]
    options_part = before_gab[m_opt.start():]
    
    if new_prompt is not None:
        prompt_part = f"\n### Questão {q_num}\n" + new_prompt.strip() + "\n"
            
    if new_options is not None:
        options_part = '\n' + '\n'.join([f'{chr(97+k)}) {new_options[k].strip()}' for k in range(5)])
        
    return prompt_part + options_part + '\n\n' + after_gab.lstrip()

# Prompts
prompts = {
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
    57: subs_ef06ma22_23.subs_22_23[34][1],
    60: subs_ef06ma22_23.subs_22_23[40][1],
}

# Options
options = {
    34: [
        "O conceito de perpendicularismo deixaria de existir na geometria.",
        "As retas paralelas passariam a se cruzar em um ponto no mesmo plano.",
        "O conceito plano de retas seria extrapolado para o espaço 3D, tornando-se retas reversas não coplanares.",
        "Todas as retas tornariam-se coincidentes e indistinguíveis.",
        "O ângulo entre retas perpendiculares mudaria para 180 graus."
    ],
    39: [
        "Manter apenas o esquadro solto na folha sem nenhum apoio de régua.",
        "Girar o transferidor em ângulos alternados a cada linha traçada.",
        "Fixar a régua na margem como trilho horizontal e deslizar o esquadro apoiado nela, traçando as dez perpendiculares paralelas entre si.",
        "Usar o compasso para traçar arcos sem definir linhas de base.",
        "Desenhar todas as retas a mão livre sem instrumentos de medição."
    ],
    40: [
        "Na exclusão total de eixos cartesianos nos programas de desenho.",
        "No uso de grelhas magnéticas virtuais (Snap), onde eixos paralelos e perpendiculares são travados com precisão matemática pelo software.",
        "Na dependência da firmeza da mão do usuário sobre o mouse.",
        "Na substituição de retas por curvas aproximadas pelo computador.",
        "No fato de que computadores não conseguem desenhar ângulos retos."
    ],
    47: [
        "Serão losangos perfeitos porque a lâmina autocompensa o corte no retorno.",
        "Elas ficarão com retas oblíquas em suas bordas e não formarão o retângulo de ângulos retos nos vértices exigidos.",
        "O erro de 0,5° é desprezível e as folhas continuam perfeitamente retangulares.",
        "As folhas assumirão o formato de trapézios com lados curvos.",
        "O bloco será transformado em uma figura tridimensional sem faces planas."
    ],
    48: [
        "A reta R3 continuará perfeitamente paralela à parede P.",
        "A rota R3 manterá o paralelismo com a parede P sem sofrer alterações.",
        "A reta R3 deixará de ser paralela à parede P e acabará cruzando-a, pois a mudança de 5° quebrou o paralelismo.",
        "O robô passará a andar em círculos concêntricos fechados.",
        "A trajetória R3 se tornará perpendicular à parede P imediatamente."
    ],
    49: [
        "R e S devem cruzar T em ângulos de 60° e 120°.",
        "As retas R e S só se cruzarão fora do terreno.",
        "R e S devem formar o mesmo ângulo (por exemplo, 90°) com a reta transversal T (ângulos correspondentes congruentes).",
        "A cal utilizada deve ter densidade uniforme em toda a extensão.",
        "Nenhuma das outras alternativas é correta."
    ],
    50: [
        "As agulhas vizinhas compensarão o desvio automaticamente mantendo o paralelismo.",
        "A costura 7 interceptará a costura vizinha 8 ao longo do tecido, pois retas coplanares não paralelas são concorrentes.",
        "As dez costuras continuarão estritamente paralelas.",
        "As costuras formarão quadrados perfeitos sem defeitos.",
        "O desvio de 1° não afeta o paralelismo entre as retas."
    ],
    51: [
        "Não, pois retas perpendiculares à base nunca são paralelas entre si.",
        "Sim, porque retas concorrentes à base são paralelas entre si.",
        "Sim: se duas retas em um mesmo plano são perpendiculares a uma mesma reta guia, elas são paralelas entre si.",
        "Não, pois dependerá da habilidade manual de cada desenhista.",
        "Sim, mas apenas em distâncias menores que cinco metros."
    ],
    52: [
        "Sim, a precisão visual do desenhista garante o ângulo reto.",
        "Não; sem o travamento por ferramenta ou comando de precisão, não há garantia matemática de ângulo reto de 90°.",
        "Sim, pois qualquer reta oblíqua é perpendicular a eixos ortogonais.",
        "Sim, a impressão no papel garante a perpendicularidade.",
        "Não, programas de computador não realizam cálculos de geometria."
    ],
    54: [
        "A Reta C permanecer estática enquanto a Reta T se move livremente.",
        "A Reta C girar de forma aleatória e independente.",
        "A Reta C girar no mesmo sentido com a mesma variação angular da Reta T, mantendo o ângulo de 90° entre elas.",
        "As duas retas passarem a coincidir em todos os seus pontos.",
        "A Reta T passar a ser paralela à Reta C em vez de perpendicular."
    ],
    55: [
        "A medição visual dos operários sem o uso de instrumentos de precisão.",
        "A verificação da largura do asfalto ao longo da pista.",
        "A aferição com gabarito rígido (esquadro de construção de 90°) apoiado no ponto de cruzamento das vias.",
        "O alinhamento do sol em relação às vias no horário do meio-dia.",
        "O uso de uma corda esticada sem verificação de ângulos."
    ],
    56: [
        "Porque o esquadro desliza livremente sem manter ângulos fixos.",
        "Pois a inclinação do cateto do esquadro é transladada sem alteração ao longo da régua guia, mantendo o mesmo ângulo com a base.",
        "Porque retas desenhadas com instrumentos sempre se cruzam no infinito.",
        "Pois a folha de papel é flexível e altera a curvatura das retas.",
        "Por propriedades físicas não geométricas do material plástico."
    ],
    57: [
        "Retas concorrentes oblíquas (não perpendiculares), pois se cruzam formando ângulos diferentes de 90°.",
        "Retas estritamente paralelas que jamais se interceptam.",
        "Retas concorrentes perpendiculares com ângulo de 90°.",
        "Retas coincidentes que ocupam a mesma posição no plano.",
        "Retas reversas situadas em planos espaciais distintos."
    ],
    58: [
        "O teorema de que retas concorrentes nunca formam ângulos congruentes.",
        "O postulado euclidiano de que uma transversal que corta retas paralelas forma ângulos correspondentes congruentes.",
        "A propriedade de que retas paralelas sempre se curvam com o horizonte.",
        "A regra de que ângulos correspondentes são sempre suplementares.",
        "O axioma de que retas no plano só admitem ângulos retos."
    ],
    59: [
        "Aumentar o zoom da tela até que os eixos pareçam retos.",
        "Mudar a cor das retas para vermelho indicando ortogonalidade.",
        "Usar a ferramenta de construção paramétrica de reta perpendicular (ângulo fixo de 90°).",
        "Ajustar a posição manualmente pelo teclado sem usar comandos específicos.",
        "Reiniciar o software toda vez que uma reta for movimentada."
    ],
    60: [
        "Um ângulo raso de 180 graus.",
        "Um ângulo agudo menor que 45 graus.",
        "Um ângulo reto de exatamente 90 graus.",
        "Um ângulo obtuso entre 90 e 180 graus.",
        "Um ângulo nulo de zero graus."
    ]
}

for q in range(1, 61):
    p = prompts.get(q)
    o = options.get(q)
    if p or o:
        tokens[2*q] = update_q_block(tokens[2*q], q, new_prompt=p, new_options=o)

content = ''.join(tokens)

# Add etapas
content = add_etapas_to_diff(content)

# Add refs if missing
if '## Referências' not in content:
    content = content.strip() + '\n' + refs

# Rebalance gabarito
content = rebalance_content(content)

with open('temp_draft.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved temp_draft.md. Running validator...", flush=True)
res = subprocess.run(['python', '-X', 'utf8', 'validador_educamob.py', 'temp_draft.md', src_path], capture_output=True, text=True)
print(res.stdout, flush=True)
if res.returncode == 0:
    print("SUCCESS! EXIT CODE 0!", flush=True)
else:
    print("FAILED with code", res.returncode, flush=True)
