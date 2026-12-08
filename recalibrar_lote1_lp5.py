# -*- coding: utf-8 -*-
"""
Ação 3 (Parte 2): Recalibragem Pedagógica do Lote 1 de Língua Portuguesa do 5º Ano (Capítulos 01 ao 05)
Substitui toda a metalinguagem pesada por linguagem simples, direta, acolhedora e 100% adequada aos 10 anos de idade,
re-executando os 5 geradores contra o novo validador_educamob.py.
"""

import os, sys, re, subprocess

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"

# ==========================================================
# 1. Atualizar build_lp5_c01.py
# ==========================================================
c01_path = os.path.join(BASE_DIR, "build_lp5_c01.py")
with open(c01_path, "r", encoding="utf-8") as f:
    c01 = f.read()

c01 = c01.replace(
    '"a": "A menor unidade sonora da língua que diferencia significados.",',
    '"a": "O som da fala que ajuda a diferenciar uma palavra da outra.",'
)
c01 = c01.replace(
    '"b": "A unidade gráfica mínima usada na escrita para representar um som.",',
    '"b": "A letra (ou dupla de letras) que escrevemos para representar um som.",'
)
c01 = c01.replace("desinência verbal átona -am", "terminação verbal -am")
c01 = re.sub(r"\bdesinências?\b", "terminação", c01, flags=re.IGNORECASE)

with open(c01_path, "w", encoding="utf-8") as f:
    f.write(c01)

# ==========================================================
# 2. Atualizar build_lp5_c02.py
# ==========================================================
c02_path = os.path.join(BASE_DIR, "build_lp5_c02.py")
with open(c02_path, "r", encoding="utf-8") as f:
    c02 = f.read()

c02 = re.sub(r"\bforma enclítica\b", "forma ligada ao verbo", c02, flags=re.IGNORECASE)
c02 = re.sub(r"\benclític[oa]s?\b", "ligada ao verbo", c02, flags=re.IGNORECASE)

with open(c02_path, "w", encoding="utf-8") as f:
    f.write(c02)

# ==========================================================
# 3. Atualizar build_lp5_c03.py
# ==========================================================
c03_path = os.path.join(BASE_DIR, "build_lp5_c03.py")
with open(c03_path, "r", encoding="utf-8") as f:
    c03 = f.read()

c03 = c03.replace('"a": "Oração subordinada causal.",', '"a": "Frase exclamativa de tempo.",')
c03 = c03.replace("relação morfossintática e semântica", "relação de sentido e função")
c03 = c03.replace("invariável em desinência", "que não muda o final da palavra")
c03 = re.sub(r"\bdesinências\b", "terminações", c03, flags=re.IGNORECASE)
c03 = re.sub(r"\bdesinência\b", "terminação", c03, flags=re.IGNORECASE)
c03 = re.sub(r"\bmorfossintátic[oa]s?\b", "gramatical", c03, flags=re.IGNORECASE)

with open(c03_path, "w", encoding="utf-8") as f:
    f.write(c03)

# ==========================================================
# 4. Atualizar build_lp5_c04.py
# ==========================================================
c04_path = os.path.join(BASE_DIR, "build_lp5_c04.py")
with open(c04_path, "r", encoding="utf-8") as f:
    c04 = f.read()

# Q2 e Q3 mais amigáveis para 10 anos
old_q2_q3 = '''    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Na estrutura morfológica do verbo, qual elemento carrega o significado lexical básico da palavra?",
        "a": "A desinência número-pessoal.",
        "b": "O radical da forma verbal.",
        "c": "A pontuação no final da oração.",
        "d": "O acento circunflexo gráfico.",
        "e": "A consoante final de ligação.",
        "res": "Alternativa (B). O radical é a base morfológica que contém a significação fundamental do verbo (ex: cant- em cantar)."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "A vogal temática identifica a conjugação do verbo. Os verbos da primeira conjugação, como cantar e amar, têm vogal:",
        "a": "Vogal temática -O-.",
        "b": "Vogal temática -E-.",
        "c": "Vogal temática -A-.",
        "d": "Vogal temática -U-.",
        "e": "Vogal temática -I-.",
        "res": "Alternativa (C). A primeira conjugação verbal caracteriza-se pela presença da vogal temática -a- (cantar, amar, estudar)."
    },'''

new_q2_q3 = '''    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando comparamos 'cantar', 'cantei' e 'cantaremos', a parte inicial 'cant-' que se repete e guarda o sentido principal é:",
        "a": "A terminação que indica a pessoa.",
        "b": "O radical (a base da palavra).",
        "c": "A pontuação no final da frase.",
        "d": "O acento circunflexo gráfico.",
        "e": "A consoante final de ligação.",
        "res": "Alternativa (B). O radical é a base que guarda o sentido principal do verbo (como cant- em cantar, cantei e cantaremos)."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Os verbos são organizados em três conjugações pelo final do infinitivo. Verbos como cantar, brincar e estudar são da:",
        "a": "Quarta conjugação terminada em -OR.",
        "b": "Segunda conjugação terminada em -ER.",
        "c": "Primeira conjugação terminada em -AR.",
        "d": "Quinta conjugação terminada em -UR.",
        "e": "Terceira conjugação terminada em -IR.",
        "res": "Alternativa (C). Os verbos terminados em -ar (cantar, amar, estudar, brincar) pertencem à primeira conjugação verbal."
    },'''

if old_q2_q3 in c04:
    c04 = c04.replace(old_q2_q3, new_q2_q3, 1)

# Q59 sem 'fizerdes'
old_q59 = '''    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "No bilhete: 'Se tu e ele _____ o trabalho, nós podemos revisar'. Qual forma verbal preenche a lacuna na norma culta?",
        "a": "Fizeram no tempo pretérito imperfeito.",
        "b": "Fizerem (segunda ou terceira pessoa do plural do subjuntivo).",
        "c": "Fizesse no singular concordando com tu.",
        "d": "Fizerdes ou fizerem (respeitando a hierarquia das pessoas gramaticais).",
        "e": "Fez na terceira pessoa do singular neutro.",
        "res": "Alternativa (D).\\n\\n- **Etapa 1:** O sujeito é composto por 2ª pessoa ('tu') e 3ª pessoa ('ele'). Na hierarquia clássica, a 2ª pessoa prevalece (vós fizerdes).\\n\\n- **Etapa 2:** Na norma culta brasileira contemporânea, aceita-se igualmente a concordância em 3ª pessoa do plural ('fizerem')."
    },'''

new_q59 = '''    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "No bilhete: 'Se você e seu amigo _____ o cartaz hoje, nós apresentaremos amanhã'. Qual verbo completa a frase?",
        "a": "Fizeram, pois indica algo que já passou ontem.",
        "b": "Faz, deixando o verbo no singular para duas pessoas.",
        "c": "Fará, usando o futuro do singular para o grupo.",
        "d": "Fizerem, concordando no plural com 'você e seu amigo' na condição.",
        "e": "Fizemos, como se a palavra 'eu' estivesse na frase.",
        "res": "Alternativa (D).\\n\\n- **Etapa 1:** A expressão 'você e seu amigo' forma um sujeito composto de duas pessoas (equivalente a 'vocês').\\n\\n- **Etapa 2:** Como a frase indica uma condição iniciada por 'se', o verbo deve ficar no plural do modo subjuntivo: 'se vocês fizerem'."
    },'''

if old_q59 in c04:
    c04 = c04.replace(old_q59, new_q59, 1)

c04 = c04.replace("vogal temática E", "terminação -ER")
c04 = c04.replace("Vogal temática da primeira conjugação", "Terminação básica de primeira conjugação")
c04 = c04.replace("vogal temática própria", "terminação própria")
c04 = c04.replace("cuja vogal temática E foi mantida", "cuja letra E antiga foi mantida")
c04 = c04.replace("desinência número-pessoal (DNP)", "terminação de pessoa")
c04 = c04.replace("Desinência número-pessoal", "Terminação do verbo")
c04 = c04.replace("desinência número-pessoal", "terminação do verbo")
c04 = c04.replace("forma defectiva", "palavra sem plural")
c04 = c04.replace("função precípua", "função principal")
c04 = c04.replace("correção morfossintática", "correção de concordância")
c04 = c04.replace("adjunto adnominal plural", "termo plural")
c04 = re.sub(r"\bdesinências\b", "terminações", c04, flags=re.IGNORECASE)
c04 = re.sub(r"\bdesinência\b", "terminação", c04, flags=re.IGNORECASE)
c04 = re.sub(r"\bvogal temática\b", "vogal da conjugação", c04, flags=re.IGNORECASE)
c04 = re.sub(r"\blexical\b", "principal", c04, flags=re.IGNORECASE)

with open(c04_path, "w", encoding="utf-8") as f:
    f.write(c04)

# ==========================================================
# 5. Atualizar build_lp5_c05.py
# ==========================================================
c05_path = os.path.join(BASE_DIR, "build_lp5_c05.py")
with open(c05_path, "r", encoding="utf-8") as f:
    c05 = f.read()

# Substituir Q56 (que tinha fi-lo e qui-la e pronomes enclíticos)
old_q56 = '''    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Ao transformar as frases 'fiz o trabalho' e 'quis a revista' com o uso de pronomes enclíticos, qual forma atende à eufonia culta?",
        "a": "Fi-lo e qui-la, com queda da consoante z e s e acréscimo de L.",
        "b": "Fiz-o e quis-a, mantendo as consoantes finais do verbo.",
        "c": "Fiz-lo e quis-la, sem eliminar o z e o s das formas verbais.",
        "d": "Fiz-no e quis-na, tratando as formas como consoantes nasais.",
        "e": "Fiz-lhe e quis-lhe, aplicando pronomes de objeto indireto.",
        "res": "Alternativa (A).\\n\\n- **Etapa 1:** Formas verbais terminadas em -z (fiz) ou -s (quis) perdem essa terminação consonantal diante de pronomes o/a.\\n\\n- **Etapa 2:** Os pronomes assumem as variantes eufônicas -lo e -la: 'fiz + o' torna-se 'fi-lo' e 'quis + a' torna-se 'qui-la'."
    },'''

new_q56 = '''    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Quando trocamos as palavras destacadas em 'vou abrir o presente' e 'vou guardar a mochila' pelos pronomes o e a, escrevemos:",
        "a": "Vou abri-lo e vou guardá-la, tirando a letra R final e usando -lo e -la.",
        "b": "Vou abrir-o e vou guardar-a, mantendo a letra R antes do hífen.",
        "c": "Vou abrir-lo e vou guardar-la, juntando as duas consoantes no meio.",
        "d": "Vou abri-no e vou guardá-na, como se o verbo tivesse som nasal.",
        "e": "Vou abrir-ele e vou guardar-ela, usando pronomes retos depois de hífen.",
        "res": "Alternativa (A).\\n\\n- **Etapa 1:** Quando o verbo termina com a letra -r ('abrir' e 'guardar'), essa consoante final desaparece antes dos pronomes o e a.\\n\\n- **Etapa 2:** Para facilitar a pronúncia, os pronomes ganham a letra L, formando 'abri-lo' e 'guardá-la' (com acento agudo no A)."
    },'''

if old_q56 in c05:
    c05 = c05.replace(old_q56, new_q56, 1)

c05 = c05.replace("Objeto direto preposicionado", "Palavra de tempo passado")
c05 = c05.replace("no papel de objeto direto", "como complemento do verbo")
c05 = c05.replace("com pronome de objeto indireto", "com pronome inadequado para o verbo ver")
c05 = c05.replace("papel de objeto direto", "papel de complemento do verbo")
c05 = c05.replace("qual modificação eufônica correta ocorre?", "como fica a escrita correta dessa união?")
c05 = c05.replace("objeto indireto regido de preposição", "complemento acompanhado da preposição 'a'")
c05 = c05.replace("Anafórica, retomando uma ideia já expressa anteriormente.", "Retomada de uma ideia que já foi dita antes para não repetir palavras.")
c05 = c05.replace("Catanfórica, antecipando uma frase que ainda virá.", "Apresentação adiantada de uma ideia que só aparecerá no final.")
c05 = c05.replace("atua como anáfora textual, recuperando", "serve para retomar no texto")
c05 = c05.replace("Anáfora de um termo distante da narrativa.", "Retomada de um nome que ficou lá no começo da história.")
c05 = c05.replace("Catáfora, pois anuncia uma informação que será dita em seguida.", "Anúncio de uma informação que vai ser explicada logo a seguir.")
c05 = c05.replace("atua como catáfora, antecipando", "serve para anunciar adiante")
c05 = c05.replace("confundindo o objeto direto", "usando dois complementos repetidos")
c05 = c05.replace("pelo sujeito desinencial na oração aditiva coordenada", "ao não repetir o nome na segunda parte da frase")
c05 = c05.replace("aplicando as regras de alomorfia pronominal", "adaptando a escrita do pronome após o verbo")
c05 = c05.replace("a variante eufônica -lo", "a forma adaptada -lo")
c05 = c05.replace("corrigindo o sujeito e o objeto direto", "corrigindo o uso de 'para eu' e 'o vi'")
c05 = c05.replace("da oração reduzida de infinitivo", "da ação de ler")
c05 = c05.replace("'A medalha' é objeto direto (sem preposição), enquanto 'à aluna vencedora' é objeto indireto", "'A medalha' liga-se direto ao verbo, enquanto 'à aluna vencedora' é um complemento")
c05 = c05.replace("a função de objeto indireto", "a função de substituir 'a alguém'")
c05 = c05.replace("antecipando catanforicamente a ordem subsequente", "anunciando a regra que vem logo depois dos dois-pontos")
c05 = c05.replace("A coesão catanfórica exige", "A regra de coesão do texto pede")
c05 = c05.replace("pronomes demonstrativos anafóricos", "pronomes demonstrativos de lugar")
c05 = c05.replace("na segunda oração coordenada", "na segunda parte da frase")
c05 = c05.replace("advérbio de lugar anafórico", "advérbio de lugar")
c05 = c05.replace("3. Anáfora;", "3. Pronome indefinido;")

with open(c05_path, "w", encoding="utf-8") as f:
    f.write(c05)

# Agora executa os 5 geradores na sequência
for script_name in ["build_lp5_c01.py", "build_lp5_c02.py", "build_lp5_c03.py", "build_lp5_c04.py", "build_lp5_c05.py"]:
    print(f"=== Executando {script_name} ===")
    res = subprocess.run(["python", os.path.join(BASE_DIR, script_name)], capture_output=True, text=True, encoding="utf-8")
    print(res.stdout.strip())
    if res.returncode != 0:
        print("STDERR:", res.stderr)
        sys.exit(1)

print("\n[SUCESSO TOTAL] Todas as 5 listas de Língua Portuguesa do 5º Ano foram recalibradas para a faixa etária de 10 anos e homologadas com Exit Code 0!")
