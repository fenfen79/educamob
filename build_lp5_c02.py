# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 02: Acentuação Gráfica de Oxítonas, Paroxítonas e Proparoxítonas
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-02-acentuacao-grafica-prosodia\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp03-acentuacao-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "acentuacao-grafica-oxitonas-paroxitonas-proparoxitonas"
HAB = "EF05LP03"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Toda palavra falada tem uma sílaba pronunciada com mais força. Essa força sonora natural chama-se:",
        "a": "Acento tônico ou fonético.",
        "b": "Ponto final de encerramento.",
        "c": "Letra maiúscula inicial.",
        "d": "Sinal gráfico de cedilha.",
        "e": "Sílaba separada por travessão.",
        "res": "Alternativa (A). Acento tônico é a proeminência acústica natural de uma sílaba em relação às outras na fala."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Como se classifica uma palavra cuja sílaba tônica é a última, como em café e caju?",
        "a": "Proparoxítona.",
        "b": "Oxítona.",
        "c": "Paroxítona.",
        "d": "Monossílabo átono.",
        "e": "Dígrafo vocálico.",
        "res": "Alternativa (B). Oxítona é a palavra cuja última sílaba é pronunciada com maior intensidade (ca-fé, ca-ju)."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Quando a sílaba mais forte da palavra é a penúltima, como em janela e caderno, temos uma:",
        "a": "Oxítona acentuada.",
        "b": "Frase interrogativa.",
        "c": "Paroxítona.",
        "d": "Proparoxítona.",
        "e": "Palavra sem vogal.",
        "res": "Alternativa (C). Paroxítona é o vocábulo cuja sílaba tônica recai na penúltima sílaba (ja-ne-la, ca-der-no)."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Em palavras como médico, lâmpada e árvore, a sílaba mais forte é a antepenúltima. Elas são chamadas de:",
        "a": "Oxítonas de timbre aberto.",
        "b": "Paroxítonas terminadas em O.",
        "c": "Monossílabos átonos.",
        "d": "Proparoxítonas.",
        "e": "Conjunções coordenativas.",
        "res": "Alternativa (D). Proparoxítona é a palavra cuja sílaba tônica é a antepenúltima (mé-di-co, lâm-pa-da)."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Qual é a regra geral absoluta da língua portuguesa para a acentuação das palavras proparoxítonas?",
        "a": "Apenas as proparoxítonas terminadas em consoante levam acento.",
        "b": "Nenhuma proparoxítona pode receber sinal gráfico.",
        "c": "Acentuam-se somente se forem nomes próprios de pessoas.",
        "d": "Levam acento apenas quando estão no plural.",
        "e": "Todas as proparoxítonas são obrigatoriamente acentuadas.",
        "res": "Alternativa (E). A regra mais simples e soberana do português é: 100% das palavras proparoxítonas recebem acento gráfico."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Palavras formadas por apenas uma sílaba pronunciada com força e sentido próprio, como pé e sol, são chamadas de:",
        "a": "Monossílabos tônicos.",
        "b": "Monossílabos átonos.",
        "c": "Oxítonas com duas vogais.",
        "d": "Sintagmas sem núcleo.",
        "e": "Hiatos de uma letra.",
        "res": "Alternativa (A). Monossílabos tônicos têm autonomia sonora e de sentido na frase (pá, pé, nó, sol, mar)."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Acentuam-se os monossílabos tônicos que terminam em quais vogais fundamentais, seguidas ou não de S?",
        "a": "Terminados em -I(s) e -U(s).",
        "b": "Terminados em -A(s), -E(s) e -O(s).",
        "c": "Terminados apenas na consoante R.",
        "d": "Terminados em ditongos nasais.",
        "e": "Terminados exclusivamente em Z.",
        "res": "Alternativa (B). Acentuam-se os monossílabos tônicos terminados em -a(s), -e(s) e -o(s), como pá, pé, nó."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Por qual critério fonológico monossílabos fortes como ti, tu e quis são grafados sem sinal gráfico?",
        "a": "Porque são palavras estrangeiras do inglês.",
        "b": "Porque não têm vogal na escrita.",
        "c": "Porque monossílabos terminados em I e U não levam acento.",
        "d": "Porque são verbos flexionados no passado.",
        "e": "Porque faltou espaço no teclado para acentuar.",
        "res": "Alternativa (C). A regra ortográfica estabelece que monossílabos tônicos terminados em I ou U não são acentuados."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Palavras oxítonas de duas ou mais sílabas recebem acento gráfico quando terminam em:",
        "a": "Apenas em consoantes como R, L e Z.",
        "b": "Somente nas letras I e U tônicas.",
        "c": "Em qualquer sílaba iniciada por H.",
        "d": "-A(s), -E(s), -O(s), -EM e -ENS.",
        "e": "Exclusivamente no dígrafo RR.",
        "res": "Alternativa (D). As oxítonas são acentuadas quando terminam em -a(s), -e(s), -o(s), -em e -ens (maracujá, você, cipó, além, parabéns)."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Vocábulos oxítonos como saci, abacaxi, bambu e urubu dispensam o acento gráfico na escrita porque:",
        "a": "A última sílaba delas é sempre fraca.",
        "b": "Possuem a letra B ou a letra S no início.",
        "c": "Foram inventadas recentemente na internet.",
        "d": "São palavras com apenas duas letras.",
        "e": "Oxítonas terminadas em I e U não levam acento.",
        "res": "Alternativa (E). As oxítonas terminadas em I e U são naturalmente fortes no final e não recebem acento gráfico."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Identifique abaixo qual paroxítona leva acento agudo por sua terminação na consoante L:",
        "a": "Fácil.",
        "b": "Papel.",
        "c": "Lençol.",
        "d": "Farol.",
        "e": "Azul.",
        "res": "Alternativa (A). 'Fácil' é paroxítona terminada em L, recebendo acento agudo. Papel, lençol e azul são oxítonas."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "No caso de vocábulos terminados na consoante R, como caráter e repórter, qual é a justificativa de acentuação?",
        "a": "Oxítonas terminadas em consoante R.",
        "b": "Paroxítonas terminadas na consoante R.",
        "c": "Proparoxítonas com quatro sílabas.",
        "d": "Monossílabos de som muito forte.",
        "e": "Palavras sem sílaba tônica identificada.",
        "res": "Alternativa (B). Paroxítonas terminadas na consoante R recebem acento gráfico obrigatório (ca-rá-ter, re-pór-ter)."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Qual regra explica o acento agudo na palavra tórax?",
        "a": "É uma oxítona que termina na letra X.",
        "b": "É uma proparoxítona com vogal nasal.",
        "c": "É uma paroxítona terminada na letra X.",
        "d": "É um verbo com duas formas no presente.",
        "e": "É uma palavra herdada da língua guarani.",
        "res": "Alternativa (C). Acentuam-se as palavras paroxítonas terminadas na consoante X (tó-rax, lá-tex)."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Dentre as regras especiais de paroxítonas, o que motiva o acento gráfico em táxi e lápis?",
        "a": "Terminam na consoante Z.",
        "b": "São proparoxítonas curtas.",
        "c": "Possuem ditongo nasal na primeira sílaba.",
        "d": "São paroxítonas terminadas em -I ou -IS.",
        "e": "Aparecem sempre no início de parágrafos.",
        "res": "Alternativa (D). Acentuam-se as paroxítonas terminadas em -i ou -is (tá-xi, lá-pis, tê-nis)."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Vocábulos como vírus e bônus trazem acento na penúltima sílaba em razão de:",
        "a": "Serem oxítonas com som de S no meio.",
        "b": "Terem a mesma pronúncia de palavras inglesas.",
        "c": "Não possuírem consoantes em suas sílabas.",
        "d": "Serem nomes próprios de planetas distantes.",
        "e": "Serem paroxítonas terminadas em -US.",
        "res": "Alternativa (E). Paroxítonas terminadas na terminação atípica -us recebem acento gráfico (ví-rus, bô-nus)."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Palavras corriqueiras do nosso dia a dia, como história, família e água, recebem acento gráfico porque são:",
        "a": "Paroxítonas terminadas em ditongo oral.",
        "b": "Oxítonas terminadas em vogais nasais.",
        "c": "Monossílabos tônicos compostos.",
        "d": "Palavras que começam com a letra H.",
        "e": "Adjetivos pátrios derivados de cidades.",
        "res": "Alternativa (A). Paroxítonas terminadas em ditongo oral (crescente ou decrescente) são obrigatoriamente acentuadas."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Na formação de hiatos, o que explica o acento agudo em saúde, baú e país?",
        "a": "São monossílabos átonos sem autonomia.",
        "b": "Formam hiato tônico sozinhas ou com S na sílaba.",
        "c": "Vêm logo após uma consoante muda.",
        "d": "Ficam no final de frases interrogativas.",
        "e": "Rimam obrigatoriamente com a palavra café.",
        "res": "Alternativa (B). Acentuam-se o I e o U tônicos que formam hiato com a vogal anterior, sozinhos ou com S na sílaba."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Por qual motivo a palavra rainha não recebe acento gráfico, mesmo tendo a letra I forte em hiato?",
        "a": "Porque é uma palavra oxítona terminada em A.",
        "b": "Porque tem mais de cinco consoantes juntas.",
        "c": "Porque o I tônico é seguido pelo dígrafo NH.",
        "d": "Porque é o feminino da palavra rei.",
        "e": "Porque a letra R inicial perdeu o acento.",
        "res": "Alternativa (C). O I tônico em hiato seguido pelo dígrafo NH não recebe acento gráfico (ra-i-nha, ba-i-nha)."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Qual sinal gráfico diferencia a frase 'ele tem um livro' de 'eles têm muitos livros'?",
        "a": "O ponto de interrogação no final.",
        "b": "A vírgula separando o sujeito.",
        "c": "O acento agudo aberto na letra E.",
        "d": "O acento circunflexo indicador de plural.",
        "e": "As aspas duplas no início da linha.",
        "res": "Alternativa (D). O verbo ter no plural recebe acento circunflexo diferencial (ele tem -> eles têm) para marcar o sujeito plural."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Qual dos sinais diacríticos a seguir é usado para indicar que uma vogal tônica tem som aberto, como em avó e café?",
        "a": "O acento circunflexo fechado.",
        "b": "O til nasalizador ondulado.",
        "c": "O hífen de ligação de termos.",
        "d": "O ponto e vírgula estilístico.",
        "e": "O acento agudo (´).",
        "res": "Alternativa (E). O acento agudo indica que a vogal tônica possui timbre aberto (avó, café) ou as vogais tônicas i e u."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Observe as palavras: sábia, sabia e sabiá. Como a mudança da posição da sílaba tônica altera a classe dessas palavras?",
        "a": "'Sábia' é adjetivo paroxítono, 'sabia' é verbo e 'sabiá' é pássaro oxítono.",
        "b": "As três palavras são verbos conjugados no mesmo tempo.",
        "c": "'Sabiá' é proparoxítona e 'sábia' é oxítona sem acento.",
        "d": "Nenhuma das três palavras possui acento na norma culta.",
        "e": "'Sabia' é uma ave e 'sabiá' significa pessoa inteligente.",
        "res": "Alternativa (A). Sábia (paroxítona em ditongo) é adjetivo; sabia (paroxítona em a) é verbo saber; sabiá (oxítona em a) é o pássaro."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "No par hífen e hifens, observamos a perda do acento gráfico no plural porque:",
        "a": "O plural anula a regra das oxítonas na língua.",
        "b": "'Hífen' termina em -N e 'hifens' termina em -ENS (paroxítona não acentuada).",
        "c": "A letra S do plural absorve todo o som da palavra.",
        "d": "Trata-se de um erro antigo mantido sem explicação.",
        "e": "Palavras no plural nunca podem receber acento gráfico.",
        "res": "Alternativa (B). Paroxítonas em -n são acentuadas (hífen); no plural terminam em -ens, como nuvens e homens, ficando sem acento."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Ao unir o verbo comprar e o pronome o, formamos comprá-lo. Por que essa forma verbal recebe acento agudo?",
        "a": "Porque todo pronome exige acento na palavra anterior.",
        "b": "Porque o verbo se transformou em uma proparoxítona.",
        "c": "Porque a forma 'com-prá' virou oxítona terminada na vogal A.",
        "d": "Porque a letra L atua como vogal tônica fechada.",
        "e": "Porque o infinitivo perdeu o som de R no meio da frase.",
        "res": "Alternativa (C). Ao perder o R final diante de -lo, a forma restante com-prá é uma oxítona terminada em A, exigindo acento agudo."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Na construção vender + a = vendê-la, qual é a justificativa para o acento circunflexo na forma verbal?",
        "a": "A palavra resultante virou monossílabo átono.",
        "b": "O pronome feminino obriga o uso do til sonoro.",
        "c": "A vogal E passou a soar como som aberto de café.",
        "d": "A forma 'ven-dê' é uma oxítona terminada em E com som fechado.",
        "e": "O verbo está conjugado no tempo futuro do pretérito.",
        "res": "Alternativa (D). A forma ven-dê é oxítona terminada em E de timbre fechado, recebendo acento circunflexo antes do pronome."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Ao juntar abrir + a = abri-la, não colocamos acento gráfico na forma verbal. Por que isso acontece?",
        "a": "Porque o verbo abrir é uma palavra irregular sem raiz.",
        "b": "Porque a consoante L bloqueia qualquer tipo de acento.",
        "c": "Porque a forma abri-la é classificada como paroxítona.",
        "d": "Porque palavras terminadas com pronome não têm tônica.",
        "e": "Porque a forma 'a-bri' é oxítona terminada em I, sem acento.",
        "res": "Alternativa (E). A forma resultante a-bri é oxítona terminada em I; pela regra geral das oxítonas, terminações em I não levam acento."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Compare: 'Ontem ele não pôde vir' e 'Hoje ele pode vir'. Qual é o papel do acento circunflexo em pôde?",
        "a": "Diferencia o pretérito perfeito (passado) do presente do indicativo.",
        "b": "Indica que o sujeito da frase está no plural.",
        "c": "Mostra que a ação do verbo ainda vai acontecer amanhã.",
        "d": "Transforma o verbo de ação em substantivo comum.",
        "e": "Serve para alongar a leitura da letra O na estrofe.",
        "res": "Alternativa (A). O acento circunflexo diferencial em 'pôde' indica o passado (pretérito perfeito), distinguindo de 'pode' (presente)."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Em 'Vou pôr o casaco para sair por aí', o que justifica o acento na primeira ocorrência?",
        "a": "A primeira é preposição e a segunda é conjunção.",
        "b": "'Pôr' com acento é verbo (colocar) e 'por' sem acento é preposição.",
        "c": "A segunda palavra está escrita com erro gráfico.",
        "d": "O acento serve para marcar que a frase terminou.",
        "e": "'Pôr' é um adjetivo e 'por' é um pronome pessoal.",
        "res": "Alternativa (B). O acento circunflexo diferencial em 'pôr' distingue o verbo (colocar) da preposição átona 'por'."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Na concordância de 'o aluno mantém' versus 'os alunos mantêm', qual regra fundamenta os acentos?",
        "a": "O singular usa acento circunflexo e o plural usa agudo.",
        "b": "As duas formas estão incorretas segundo a norma culta.",
        "c": "O singular usa agudo (mantém) e o plural usa circunflexo (mantêm).",
        "d": "O acento agudo indica passado e o circunflexo indica futuro.",
        "e": "A forma do plural perde as vogais no final da frase.",
        "res": "Alternativa (C). Verbos derivados de ter/vir recebem acento agudo na 3ª pessoa do singular e circunflexo na 3ª do plural."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Por que a imensa maioria das paroxítonas terminadas em -A, -E e -O (como mesa, livro e parede) não tem acento gráfico?",
        "a": "Porque o alfabeto proíbe acentos nessas consoantes.",
        "b": "Porque são palavras que vieram da língua francesa.",
        "c": "Porque o som dessas palavras é sempre muito baixo.",
        "d": "Porque a maioria do vocabulário é paroxítona (princípio da economia).",
        "e": "Porque só as palavras proparoxítonas existem no idioma.",
        "res": "Alternativa (D). Cerca de 80% das palavras do português são paroxítonas terminadas em A, E e O; para não sobrecarregar o texto, não se acentuam."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "As palavras órfão e bênção apresentam acento agudo e acento circunflexo na primeira sílaba. Por quê?",
        "a": "Porque o til anula a tonicidade das palavras.",
        "b": "Porque são oxítonas terminadas em ditongo oral.",
        "c": "Porque são palavras monossilábicas tônicas.",
        "d": "Porque a letra B e a letra O atraem o acento agudo.",
        "e": "Porque são paroxítonas terminadas em -ÃO (ditongo nasal).",
        "res": "Alternativa (E). Paroxítonas terminadas em -ão recebem acento na sílaba tônica (ór-fão, bên-ção); o til atua como marcador nasal."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que lâmpada e relâmpago recebem acento circunflexo e não acento agudo na antepenúltima sílaba?",
        "a": "Porque a vogal tônica tem som fechado e nasal antes de M.",
        "b": "Porque o acento agudo só pode ser usado em oxítonas.",
        "c": "Porque o acento circunflexo é obrigatório em todas as palavras.",
        "d": "Porque a letra P puxa o som agudo para fora da palavra.",
        "e": "Porque são palavras com mais de dez letras no total.",
        "res": "Alternativa (A). O acento circunflexo indica que a vogal da sílaba tônica tem timbre fechado ou nasal (lâm-pa-da, re-lâm-pa-go)."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Examinando as formas juiz e juízes, por qual razão a acentuação gráfica incide unicamente no plural?",
        "a": "O plural das palavras sempre perde o acento gráfico.",
        "b": "Em juízes o I fica sozinho na sílaba; em juiz o I divide a sílaba com Z.",
        "c": "A letra Z atrai o acento agudo para a primeira vogal.",
        "d": "A palavra juiz é uma proparoxítona de três sílabas.",
        "e": "As duas palavras pertencem a línguas diferentes.",
        "res": "Alternativa (B). Em ju-í-zes o I tônico fica sozinho na sílaba em hiato (acentua-se); em ju-iz o I termina com Z na sílaba (não se acentua)."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "De acordo com as regras ortográficas vigentes, por que a palavra feiura não é mais acentuada?",
        "a": "Porque a letra U nunca pode receber acento gráfico.",
        "b": "Porque feiura é classificada como oxítona de duas sílabas.",
        "c": "Porque o U tônico paroxítono vem após o ditongo decrescente 'ei'.",
        "d": "Porque a palavra deixou de existir nos dicionários.",
        "e": "Porque todas as palavras com a letra F perderam acento.",
        "res": "Alternativa (C). Pelo Acordo Ortográfico, as paroxítonas com I ou U tônicos precedidos por ditongo decrescente não levam acento (fei-u-ra)."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "No estudo dos substantivos terminados em -um e -uns, como álbum e álbuns, qual regra atua?",
        "a": "São oxítonas terminadas em consoante nasal M.",
        "b": "Apresentam acento circunflexo fechado na última letra.",
        "c": "São proparoxítonas de quatro sílabas poéticas.",
        "d": "São paroxítonas terminadas em -UM e -UNS.",
        "e": "Têm a primeira sílaba com som de consoante muda.",
        "res": "Alternativa (D). Acentuam-se as palavras paroxítonas terminadas em -um e -uns (ál-bum, ál-buns, fó-rum, fó-runs)."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "No estudo das terminações raras, por que vocábulos como bíceps e tríceps recebem acento gráfico?",
        "a": "Porque são verbos no modo imperativo afirmativo.",
        "b": "Porque terminam com a vogal E de som aberto.",
        "c": "Porque são oxítonas com três consoantes juntas.",
        "d": "Porque possuem ditongo oral na última sílaba.",
        "e": "Porque são paroxítonas terminadas na consoante dupla -PS.",
        "res": "Alternativa (E). Paroxítonas terminadas no encontro consonantal atípico -ps levam acento gráfico (bí-ceps, trí-ceps, fór-ceps)."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Para classificar uma palavra como oxítona, paroxítona ou proparoxítona, como devemos fazer a contagem das sílabas?",
        "a": "Sempre do final da palavra em direção ao início (da direita para esquerda).",
        "b": "Sempre da primeira sílaba em direção ao final da frase.",
        "c": "Contando apenas o número de consoantes escritas.",
        "d": "Medindo o tamanho da palavra em centímetros na régua.",
        "e": "Observando se a palavra termina com ponto final.",
        "res": "Alternativa (A). A classificação prosódica faz-se em contagem regressiva: última (oxítona), penúltima (paroxítona), antepenúltima (proparoxítona)."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Nas palavras avó e avô, qual é a diferença expressa pelos acentos agudo e circunflexo?",
        "a": "O agudo indica som nasal e o circunflexo som brando.",
        "b": "O agudo indica som aberto (avó) e o circunflexo som fechado (avô).",
        "c": "Os dois acentos indicam exatamente o mesmo som sonoro.",
        "d": "O acento circunflexo mostra que a palavra é uma pergunta.",
        "e": "O acento agudo transforma a palavra em verbo no passado.",
        "res": "Alternativa (B). O acento agudo marca a vogal aberta (/ɔ/ em avó) e o circunflexo marca a vogal fechada (/o/ em avô)."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Comparando 'o armazém' com 'o homem', por que apenas a primeira palavra recebe acento?",
        "a": "Porque 'homem' é proparoxítona e 'armazém' é monossílabo.",
        "b": "Porque 'armazém' é uma palavra de origem indígena tupi.",
        "c": "'Armazém' é oxítona em -EM (acentuada) e 'homem' é paroxítona em -EM.",
        "d": "Porque a letra H no início de homem anula o acento gráfico.",
        "e": "Porque palavras terminadas em M nunca levam acento.",
        "res": "Alternativa (C). Oxítonas em -em levam acento (ar-ma-zém); paroxítonas em -em não levam acento (ho-mem, nu-vem, or-dem)."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Na terminologia médica e científica, por que palavras como oxigênio e estômago são acentuadas?",
        "a": "São oxítonas terminadas em vogais nasais.",
        "b": "Possuem hiato tônico na última sílaba escrita.",
        "c": "São paroxítonas terminadas na consoante R.",
        "d": "São palavras proparoxítonas (antepenúltima sílaba tônica).",
        "e": "Foram criadas por poetas barrocos no século passado.",
        "res": "Alternativa (D). Oxigênio (o-xi-gê-ni-o / proparoxítona eventual), estômago e quilômetro são proparoxítonas e devem ser acentuadas."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual é a importância principal dos acentos gráficos para quem está lendo um texto?",
        "a": "Decorar a página do livro com sinais geométricos.",
        "b": "Substituir o uso de letras maiúsculas no início.",
        "c": "Permitir que o texto ocupe mais linhas na impressão.",
        "d": "Tornar as frases mais longas e difíceis de entender.",
        "e": "Orientar a pronúncia correta e evitar confusão de significados.",
        "res": "Alternativa (E). Os acentos orientam o leitor quanto à sílaba tônica e ao timbre vocálico, impedindo ambiguidades e erros de leitura."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Em um poema lemos: 'A mulher _____ não _____ que o _____ cantava.' Como preencher os espaços com o trio correpondente?",
        "a": "Sábia (adjetivo), sabia (verbo) e sabiá (pássaro).",
        "b": "Sabiá (pássaro), sábia (adjetivo) e sabia (verbo).",
        "c": "Sabia (verbo), sabia (verbo) e sábia (adjetivo).",
        "d": "Sábia (adjetivo), sabiá (pássaro) e sabia (verbo).",
        "e": "Sabia (verbo), sábia (adjetivo) e sabiá (pássaro).",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A primeira lacuna exige o adjetivo paroxítono 'sábia' (com acento no ditongo); a segunda exige a forma verbal paroxítona 'sabia' (sem acento).\n\n- **Etapa 2:** A terceira lacuna requer o substantivo oxítono 'sabiá' (com acento na última sílaba terminada em A)."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Um estudante consultou o dicionário e viu hífen com acento, mas hifens sem acento. Como explicar essa aparente contradição?",
        "a": "O dicionário cometeu um erro de digitação ao imprimir o plural.",
        "b": "'Hífen' termina em N (paroxítona acentuada); 'hifens' termina em -ens (não acentuada).",
        "c": "Palavras paroxítonas perdem o acento quando vão para o plural.",
        "d": "A letra S final absorve a força da sílaba tônica da palavra.",
        "e": "O acento agudo só é permitido em vocábulos de uma sílaba.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A palavra singular 'hífen' é paroxítona terminada em -N, enquadrando-se na regra de acentuação de consoantes atípicas.\n\n- **Etapa 2:** No plural, a terminação passa a ser '-ens' (hi-fens), seguindo o mesmo padrão de jovens e nuvens, que não levam acento."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "No bilhete estava escrito: 'Ontem ele não pode ir ao treino, mas hoje ele pode.' O que precisa ser corrigido na frase?",
        "a": "As duas formas verbais deveriam ser escritas com acento agudo.",
        "b": "A segunda forma deveria receber o acento circunflexo (pôde).",
        "c": "A primeira forma deveria ter acento circunflexo (pôde) por indicar passado.",
        "d": "Deveria ser usado o verbo poder no tempo futuro com til.",
        "e": "A palavra 'ontem' deveria ser trocada pela palavra 'amanhã'.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A forma 'pôde' (com acento circunflexo) indica a 3ª pessoa do singular do pretérito perfeito (passado).\n\n- **Etapa 2:** Como a primeira oração refere-se a 'ontem', deve-se grafar 'pôde'; a segunda oração refere-se a 'hoje', mantendo 'pode' sem acento."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Em um cartaz escolar lemos: 'Vamos proteger as arvores e economizar agua.' Quais correções de acentuação devem ser feitas?",
        "a": "Manter as palavras sem acento, pois cartazes dispensam sinais.",
        "b": "Colocar acento circunflexo em água e acento til em árvores.",
        "c": "Colocar acento agudo na última sílaba de árvores e de água.",
        "d": "Acentuar 'árvores' (proparoxítona) e 'água' (paroxítona em ditongo).",
        "e": "Colocar cedilha na letra G de água e hífen no meio de árvores.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A palavra 'árvores' é proparoxítona (ár-vo-res) e deve ser obrigatoriamente acentuada pela regra geral.\n\n- **Etapa 2:** A palavra 'água' é paroxítona terminada em ditongo oral crescente (á-gua), devendo receber acento agudo na sílaba tônica."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Ao substituir 'Nós precisamos repor os livros na estante' pelo pronome correspondente, qual é a forma verbal correta?",
        "a": "Precisamos repor-los com hífen simples.",
        "b": "Precisamos reporlos sem acento gráfico.",
        "c": "Precisamos repó-los com acento agudo aberto.",
        "d": "Precisamos repol-os com a letra L colada.",
        "e": "Precisamos repô-los com acento circunflexo.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O verbo 'repor' perde a consoante R final ao ligar-se ao pronome os, que assume a forma ligada ao verbo '-los'.\n\n- **Etapa 2:** A forma resultante 're-pô' é oxítona terminada na vogal O de timbre fechado, exigindo acento circunflexo: 'repô-los'."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Compare: maracujá (acentuada) e saci (sem acento). Sendo ambas oxítonas, o que justifica a diferença de acentuação gráfica?",
        "a": "Oxítonas em A levam acento; oxítonas em I não são acentuadas.",
        "b": "'Saci' é um personagem folclórico e palavras mágicas não têm acento.",
        "c": "'Maracujá' tem quatro sílabas e 'saci' tem apenas duas sílabas.",
        "d": "A consoante C em saci impede a colocação de qualquer sinal.",
        "e": "As oxítonas só são acentuadas quando terminam com a letra R.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Pela regra das oxítonas, acentuam-se vocábulos terminados em -a(s), -e(s), -o(s), -em e -ens (maracujá).\n\n- **Etapa 2:** As oxítonas terminadas em -i e -u são naturalmente tônicas na fala, não recebendo acento na escrita (saci, urubu)."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Em uma lista temos: baú, açaí e rainha. Por que as duas primeiras levam acento e a terceira não recebe acento?",
        "a": "'Rainha' é paroxítona em A e as outras duas são monossílabos.",
        "b": "Em baú e açaí o hiato está isolado; em rainha o I é seguido de NH.",
        "c": "'Açaí' é de origem tupi e 'rainha' veio da língua inglesa.",
        "d": "A consoante R de rainha anula o acento gráfico da vogal seguinte.",
        "e": "Todas as palavras da lista deveriam ter sido acentuadas.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Em 'ba-ú' e 'a-ça-í', as vogais U e I formam hiato tônico sozinhas na sílaba, recebendo acento agudo.\n\n- **Etapa 2:** Em 'ra-i-nha', embora haja hiato tônico, a vogal I é seguida pelo dígrafo nasalizador NH, dispensando o sinal gráfico."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Na oração: 'Os professores _____ muitas ideias e sempre _____ nos ajudar', como preencher com ter e vir no plural?",
        "a": "Tem (sem acento) e vem (sem acento).",
        "b": "Tém (com agudo) e vém (com agudo).",
        "c": "Têm (com circunflexo) e vêm (com circunflexo).",
        "d": "Teem (com dois E) e veem (com dois E).",
        "e": "Têm (com circunflexo) e vem (sem acento).",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O sujeito 'os professores' está na 3ª pessoa do plural, exigindo formas verbais plurais concordantes.\n\n- **Etapa 2:** Os verbos ter e vir recebem acento circunflexo diferencial na 3ª pessoa do plural: 'eles têm' e 'eles vêm'."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Um grupo de alunos organizou palavras em três colunas: 1. café; 2. lápis; 3. lâmpada. Qual é a sequência prosódica correta?",
        "a": "1. Paroxítona; 2. Proparoxítona; 3. Oxítona.",
        "b": "1. Proparoxítona; 2. Oxítona; 3. Paroxítona.",
        "c": "1. Monossílabo; 2. Ditongo; 3. Hiato tônico.",
        "d": "1. Oxítona; 2. Paroxítona; 3. Proparoxítona.",
        "e": "1. Oxítona; 2. Oxítona; 3. Proparoxítona.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Em 'ca-fé' a tônica é a última (oxítona); em 'lá-pis' a tônica é a penúltima (paroxítona).\n\n- **Etapa 2:** Em 'lâm-pa-da' a tônica é a antepenúltima (proparoxítona), configurando a sequência correta: oxítona, paroxítona, proparoxítona."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Em uma receita culinária lemos: 'Adicione duas colheres de acucar e mexa bem.' Como corrigir e justificar a palavra acucar?",
        "a": "Escrever 'acuçar' com cedilha e sem acento agudo.",
        "b": "Escrever 'açúcare' com acento circunflexo na letra E.",
        "c": "Manter sem acento porque palavras de comida não usam sinais.",
        "d": "Escrever 'açúcar' com acento porque é uma oxítona em R.",
        "e": "Escrever 'açúcar' com acento porque é paroxítona terminada em R.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A palavra possui a sílaba tônica na penúltima posição (a-çú-car), classificando-se como paroxítona.\n\n- **Etapa 2:** Paroxítonas terminadas na consoante R recebem acento gráfico obrigatório (açúcar, caráter, repórter)."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Ao preencher a frase: 'Ele passou _____ aqui para _____ o vaso na mesa', quais palavras devemos utilizar?",
        "a": "Por (preposição sem acento) e pôr (verbo com acento circunflexo).",
        "b": "Pôr (verbo com acento) e por (preposição sem acento).",
        "c": "Pôr (com acento circunflexo) em ambas as lacunas.",
        "d": "Por (sem acento gráfico) em ambas as lacunas.",
        "e": "Pór (com acento agudo) e por (sem acento).",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A primeira lacuna exige a preposição átona 'por' indicadora de lugar (passou por aqui), grafada sem acento.\n\n- **Etapa 2:** A segunda lacuna exige o verbo infinitivo 'pôr' (colocar), que mantém o acento circunflexo diferencial."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Na aula de ciências surgiram os termos vírus, tórax e fígado. Qual é a regra que justifica o acento de cada um?",
        "a": "Os três termos são proparoxítonas com mais de três sílabas.",
        "b": "'Vírus' (paroxítona em -us), 'tórax' (em -x) e 'fígado' (proparoxítona).",
        "c": "Todos são monossílabos fortes terminados em consoante.",
        "d": "'Fígado' é oxítona em O e os outros dois são hiatos.",
        "e": "São palavras herdadas do inglês que mantêm o sinal gráfico.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'Vírus' termina em -us e 'tórax' termina em -x, sendo paroxítonas de terminações atípicas acentuadas.\n\n- **Etapa 2:** 'Fígado' tem a sílaba tônica na antepenúltima posição (fí-ga-do), sendo proparoxítona acentuada pela regra geral."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Por que a palavra lírio recebe acento agudo, enquanto a palavra navio não recebe sinal gráfico?",
        "a": "Porque 'navio' é oxítona e 'lírio' é monossílabo.",
        "b": "Porque a consoante V impede o uso de acentos gráficos.",
        "c": "'Lírio' termina em ditongo oral; em 'navio' o I e o O formam hiato em A.",
        "d": "Porque 'lírio' é uma flor e nomes de plantas exigem acento.",
        "e": "As duas palavras deveriam ser grafadas sem nenhum acento.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Em 'lí-rio', as vogais finais formam ditongo oral crescente na mesma sílaba, exigindo acento na paroxítona.\n\n- **Etapa 2:** Em 'na-vi-o', as vogais se separam em hiato (vi-o), resultando em paroxítona terminada na vogal O, que não se acentua."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "No diálogo: 'A _____ de Lucas fez biscoitos e o _____ dele contou histórias', como grafar os avós do menino?",
        "a": "Avô (avó feminina) e avó (avô masculino).",
        "b": "Avó (com circunflexo) e avô (com acento agudo).",
        "c": "Avos (sem acento) e avos (sem acento).",
        "d": "Avó (com acento agudo) e avô (com acento circunflexo).",
        "e": "Avô (com til) e avó (com cedilha).",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A primeira lacuna refere-se à avó (timbre aberto da vogal O), exigindo o acento agudo 'avó'.\n\n- **Etapa 2:** A segunda lacuna refere-se ao avô (timbre fechado da vogal O), exigindo o acento circunflexo 'avô'."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Palavras como ruim e juiz possuem a letra I pronunciada com força em hiato, mas não levam acento gráfico. Por quê?",
        "a": "Porque são palavras proparoxítonas com vogais nasais.",
        "b": "Porque o acento agudo foi proibido em palavras com duas sílabas.",
        "c": "Porque são substantivos próprios que não aceitam acentuação.",
        "d": "Porque a vogal I só pode ser acentuada se vier acompanhada de NH.",
        "e": "Porque a letra I divide a sílaba com M ou Z (não está sozinha nem com S).",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A regra do hiato exige que a vogal I tônica esteja sozinha na sílaba ou acompanhada unicamente de S.\n\n- **Etapa 2:** Em 'ru-im' a vogal divide a sílaba com M e em 'ju-iz' divide com Z, bloqueando a aplicação do acento gráfico."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Na placa da escola estava escrito 'Saida de emergência'. Qual correção é necessária de acordo com a norma culta?",
        "a": "Escrever 'Saída' com acento agudo na letra I por ser hiato tônico isolado.",
        "b": "Manter sem acento porque placas públicas dispensam pontuação.",
        "c": "Escrever 'Sáida' com acento agudo na letra A inicial.",
        "d": "Colocar acento circunflexo na letra I de saída.",
        "e": "Trocar a letra S inicial pelo dígrafo SS dobrado.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na divisão silábica 'sa-í-da', a vogal I tônica fica completamente isolada na sílaba após hiato.\n\n- **Etapa 2:** Preenchendo as condições da regra do hiato (isolada na sílaba e sem NH seguinte), deve receber acento agudo: 'saída'."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Analisando 'o pote contém' e 'os potes contêm', que sinal diacrítico diferencia o singular do plural?",
        "a": "O acento agudo indica pretérito e o circunflexo indica futuro.",
        "b": "No singular de verbos derivados usa-se agudo; no plural usa-se circunflexo.",
        "c": "A forma com circunflexo está incorreta segundo o novo acordo.",
        "d": "O acento circunflexo indica que o sujeito é uma pergunta.",
        "e": "O acento agudo é usado apenas diante da palavra açúcar.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O verbo 'conter' deriva do verbo primitivo 'ter', devendo marcar a distinção de número entre singular e plural.\n\n- **Etapa 2:** Na 3ª pessoa do singular usa-se acento agudo (ele contém); na 3ª pessoa do plural usa-se acento circunflexo (eles contêm)."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Ao comparar os monossílabos dó e dor, ambos pronunciados com força, por qual motivo apenas dó recebe acento gráfico?",
        "a": "Porque 'dó' é uma nota musical e 'dor' é um sentimento.",
        "b": "Porque palavras com a letra R nunca podem ser pronunciadas.",
        "c": "Acentuam-se monossílabos em -O(s); monossílabos em -R não levam acento.",
        "d": "Porque a consoante D atrai o acento apenas antes de vogais sozinhas.",
        "e": "As duas palavras deveriam ser grafadas sem nenhum sinal diacrítico.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A regra dos monossílabos tônicos abrange exclusivamente as terminações em -a(s), -e(s) e -o(s) (dó, pó, nó).\n\n- **Etapa 2:** Monossílabos terminados em consoantes como R, L ou Z (dor, sol, mar, paz) não são acentuados graficamente."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Palavras como história, ciência e série são acentuadas. Qual regra e conceito fonológico justificam essa escrita?",
        "a": "São oxítonas que terminam com a letra A maiúscula.",
        "b": "Possuem encontro consonantal inseparável na primeira sílaba.",
        "c": "São proparoxítonas com vogais nasais no meio da frase.",
        "d": "São paroxítonas terminadas em ditongo oral crescente.",
        "e": "São verbos no modo imperativo com pronome oblíquo.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Em 'his-tó-ria', 'ci-ên-cia' e 'sê-rie', a sílaba tônica recai na penúltima posição antes de duas vogais juntas.\n\n- **Etapa 2:** Pela regra ortográfica, toda palavra paroxítona terminada em ditongo oral (crescente ou decrescente) deve ser acentuada."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Associe: 1. café, cipó; 2. lâmpada, árvore; 3. fácil, tórax; 4. saúde, baú. Qual sequência de regras corresponde?",
        "a": "1. Hiatos; 2. Monossílabos; 3. Oxítonas; 4. Paroxítonas.",
        "b": "1. Paroxítonas; 2. Proparoxítonas; 3. Oxítonas; 4. Hiatos.",
        "c": "1. Monossílabos; 2. Oxítonas; 3. Proparoxítonas; 4. Hiatos.",
        "d": "1. Oxítonas; 2. Paroxítonas; 3. Proparoxítonas; 4. Hiatos.",
        "e": "1. Oxítonas; 2. Proparoxítonas; 3. Paroxítonas; 4. Hiatos tônicos.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Grupo 1 são oxítonas em E e O; Grupo 2 são proparoxítonas (todas acentuadas).\n\n- **Etapa 2:** Grupo 3 são paroxítonas em L e X; Grupo 4 são hiatos tônicos com U em sílaba própria (sa-ú-de, ba-ú)."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões...")

assert len(questions) == 60, f"Total incorreto: {len(questions)}"

gabs = [q["gab"] for q in questions]
cont_gabs = Counter(gabs)
print(f"Distribuição de Gabaritos: {dict(cont_gabs)}")
for letra in ["A", "B", "C", "D", "E"]:
    assert cont_gabs[letra] == 12, f"Letra {letra} não tem 12 ocorrências (tem {cont_gabs[letra]})"

# Checa repetição consecutiva (max streak <= 3)
streak = 1
for i in range(1, len(gabs)):
    if gabs[i] == gabs[i-1]:
        streak += 1
        assert streak <= 3, f"Streak de {gabs[i]} maior que 3 na questão {i+1}"
    else:
        streak = 1

# Checa limites de caracteres (5º Ano: Enunciado <= 340, Alternativas <= 150)
for q in questions:
    q_id = q["id"]
    enunc = q["enunciado"]
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars)"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars)"

# Checa similaridade entre enunciados
enuncs = [(q["id"], q["enunciado"]) for q in questions]
too_similar = []
for i in range(len(enuncs)):
    for j in range(i + 1, len(enuncs)):
        id1, t1 = enuncs[i]
        id2, t2 = enuncs[j]
        ratio = difflib.SequenceMatcher(None, t1, t2).ratio()
        if ratio >= 0.55:
            too_similar.append((id1, id2, ratio, t1, t2))

if too_similar:
    print(f"ALERTA: {len(too_similar)} pares com similaridade >= 55%:")
    for id1, id2, r, t1, t2 in too_similar:
        print(f" - [{id1} e {id2}] {r:.1%}: '{t1[:50]}' vs '{t2[:50]}'")
    for id1, id2, r, t1, t2 in too_similar:
        assert r < 0.60, f"Similaridade excessiva ({r:.1%}) entre questão {id1} e {id2}"

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

# Montagem do Conteúdo Markdown
lines = []
lines.append("---")
lines.append('série: "5º Ano"')
lines.append('disciplina: "Língua Portuguesa"')
lines.append('unidade_temática: "Análise linguística/semiótica (Ortografização)"')
lines.append('objeto_de_conhecimento: "Acentuação Gráfica de Oxítonas, Paroxítonas e Proparoxítonas"')
lines.append('ebook_fonte: "ef05lp03-acentuacao.md"')
lines.append('habilidades: "EF05LP03"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Acentuação Gráfica", "Oxítonas", "Paroxítonas", "Proparoxítonas", "Monossílabos Tônicos", "Hiato Tônico", "Acento Diferencial"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Gramática Normativa da Língua Portuguesa (Rocha Lima); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Moderna Gramática Portuguesa (Evanildo Bechara); Dicionário Houaiss da Língua Portuguesa."')
lines.append("---\n")

lines.append("# Exercícios: Acentuação Gráfica de Oxítonas, Paroxítonas e Proparoxítonas\n")

for q in questions:
    q_id = q["id"]
    if q_id == 1:
        lines.append("## Nível Básico (Questões 01-20)\n")
    elif q_id == 21:
        lines.append("## Nível Intermediário (Questões 21-40)\n")
    elif q_id == 41:
        lines.append("## Nível Difícil (Questões 41-60)\n")

    lines.append(f"<!-- id: q{q_id:02d} | tipo: multipla-escolha | habilidade: {HAB} | dificuldade: {q['dif']} | objeto: {OBJETO_SLUG} -->")
    lines.append(f"### Questão {q_id}")
    lines.append(f"{q['enunciado']}\n")
    lines.append(f"- (A) {q['a']}")
    lines.append(f"- (B) {q['b']}")
    lines.append(f"- (C) {q['c']}")
    lines.append(f"- (D) {q['d']}")
    lines.append(f"- (E) {q['e']}\n")
    lines.append(f"> **Gabarito:** {q['res']}\n")

lines.append("## Referências\n")
lines.append("- BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.")
lines.append("- BRASIL. Presidência da República. Manual de Redação da Presidência da República. 3. ed. rev. e atual. Brasília: Presidência da República, 2018.")
lines.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017.")
lines.append("- HOUAISS, Antônio; VILLAR, Mauro de Salles. Dicionário Houaiss da Língua Portuguesa. Rio de Janeiro: Objetiva, 2009.")
lines.append("- ROCHA LIMA, Carlos Henrique da. Gramática Normativa da Língua Portuguesa. 53. ed. Rio de Janeiro: José Olympio, 2016.")

md_content = "\n".join(lines)

with open(TEMP_FILE, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"--> Arquivo rascunho salvo em: {TEMP_FILE}")
print("--> Acionando validador_educamob.py contra o destino final...")

res = subprocess.run(["python", VALIDATOR, TEMP_FILE, DEST_FILE], capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print("STDERR:", res.stderr)

if res.returncode == 0:
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 02 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)
