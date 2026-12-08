# -*- coding: utf-8 -*-
import re, os, subprocess, sys, random
import subs_ef06ma31_32
from fix_batch3_by_qnum import add_etapas_to_diff, rebalance_content, refs

src_path = 'content/fundamental-2/6-ano/matematica/cap-21-tabelas-graficos/ebooks/ef06ma31-ma32-exercicios.md'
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

# Prompts map
prompts = {
    22: subs_ef06ma31_32.subs_31_32[0][1],
    29: subs_ef06ma31_32.subs_31_32[1][1],
    33: subs_ef06ma31_32.subs_31_32[2][1],
    34: subs_ef06ma31_32.subs_31_32[3][1],
    35: subs_ef06ma31_32.subs_31_32[4][1],
    37: subs_ef06ma31_32.subs_31_32[6][1],
    38: subs_ef06ma31_32.subs_31_32[7][1],
    39: subs_ef06ma31_32.subs_31_32[8][1],
    40: subs_ef06ma31_32.subs_31_32[10][1],
    41: subs_ef06ma31_32.subs_31_32[13][1],
    42: subs_ef06ma31_32.subs_31_32[14][1],
    44: subs_ef06ma31_32.subs_31_32[15][1],
    45: subs_ef06ma31_32.subs_31_32[16][1],
    47: subs_ef06ma31_32.subs_31_32[17][1],
    48: subs_ef06ma31_32.subs_31_32[18][1],
    49: subs_ef06ma31_32.subs_31_32[19][1],
    50: subs_ef06ma31_32.subs_31_32[20][1],
    52: subs_ef06ma31_32.subs_31_32[21][1],
    53: subs_ef06ma31_32.subs_31_32[22][1],
    54: subs_ef06ma31_32.subs_31_32[23][1],
    55: subs_ef06ma31_32.subs_31_32[25][1],
    56: subs_ef06ma31_32.subs_31_32[26][1],
    57: subs_ef06ma31_32.subs_31_32[27][1],
    58: subs_ef06ma31_32.subs_31_32[28][1],
    59: subs_ef06ma31_32.subs_31_32[29][1],
    60: subs_ef06ma31_32.subs_31_32[30][1],
}

# Options map
options = {
    36: [
        "Porque os gráficos priorizam a representação visual intuitiva de tendências e padrões gerais sobre a precisão de dados tabulares.",
        "Pois o software padrão é imune e rejeita números muito fracionados de habitantes na tentativa de desenhar barras.",
        "Porque a categorização humana é interpretada pela matemática puramente como uma variável não-numérica ordinal.",
        "Porque gráficos de colunas agrupadas colapsam com frequências relativas compostas apenas por elementos únicos.",
        "Pela incapacidade técnica do painel em carregar um eixo que superasse o número fixo de um habitante."
    ],
    39: [
        "Exatamente 135 pessoas transitam diariamente na instituição impulsionadas pelo uso de veículos automotores particulares.",
        "Fica atestado de modo quantitativo que 120 docentes transitam diariamente com o auxílio exclusivo de bicicletas.",
        "Que o uso de ônibus é numericamente superior entre alunos do que entre professores.",
        "Descrevem de forma irrefutável um panorama de 135 pessoas caminhando a pé pelas calçadas do campus universitário.",
        "Que as frotas de grandes automotores compõem uma grande matriz de transporte coletivo exclusiva para o corpo docente."
    ],
    40: [
        "Assumirá a forma de um horizonte pacífico esticado horizontalmente, o qual certificará que o lucro se manteve estagnado.",
        "A inclinação apresentará um avanço íngreme empinando a linha, refletindo assim um cenário vigoroso de crescimento contínuo.",
        "Uma linha descendente indicando queda de 30,00 reais no faturamento.",
        "Uma curva que distorce a escala linear do gráfico de linhas.",
        "Pontos descontinuados que impedem o traçado temporal."
    ],
    54: [
        "Trata-se de uma variável numérica contínua, sendo impossível desenhá-la em um gráfico de setores.",
        "Trata-se de uma variável numérica discreta absoluta que deveria ser expressa em um gráfico de dispersão cartesiana.",
        "É uma variável qualitativa nominal, já que os números servem como nomes soltos sem nenhuma hierarquia matemática.",
        "A idade agrupada em intervalos passa a se comportar como variável categórica ordinal (dados agrupados em classes).",
        "As faixas etárias são sempre variáveis dependentes, sendo obrigatório o uso de gráficos de barras verticais simples."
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
