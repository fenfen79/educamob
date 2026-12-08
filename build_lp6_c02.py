# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 02
Objeto: Fonética e Fonologia: Fonemas, Letras, Dígrafos, Encontros Vocálicos e Acentuação Gráfica
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-02-fonetica-fonologia-encontros-acentuacao/ebooks/ef06lp11-fonetica-acentuacao-exercicios.md"

GABARITO = [
    # 1-20 (Básicas: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 21-40 (Intermediárias: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 41-60 (Difíceis: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise linguística/semiótica"
objeto_de_conhecimento: "Fonética e Fonologia: Fonemas, Letras, Dígrafos, Encontros Vocálicos e Acentuação Gráfica"
habilidades: "EF06LP11"
ebook_fonte: "ef06lp11-fonetica-acentuacao.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Fonética e Fonologia: Fonemas, Letras, Dígrafos, Encontros Vocálicos e Acentuação Gráfica

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "Qual é a diferença fundamental entre fonema e letra em nosso sistema de escrita?",
            [
                "Fonema é o som emitido na fala, enquanto letra é a representação gráfica visual desse som.",
                "Fonema é sempre uma vogal acentuada e letra é qualquer consoante muda.",
                "Fonema é a escrita impressa e letra é o som captado pelo microfone.",
                "Fonema e letra são termos idênticos para indicar as letras maiúsculas.",
                "Fonema só existe em palavras de origem indígena e letra nas palavras latinas."
            ],
            "O fonema é a unidade sonora (acústica) e a letra é o sinal gráfico que usamos para representá-lo na escrita."
        ),
        # Q02 (B)
        (
            "Em relação à contagem de letras e fonemas, o que ocorre com o vocábulo 'hoje'?",
            [
                "Possui quatro letras e quatro fonemas audíveis.",
                "Apresenta quatro letras e três fonemas, pois a letra H inicial não emite som.",
                "Contém três letras e quatro fonemas consonantais.",
                "Possui quatro letras e cinco fonemas vocálicos.",
                "Não possui fonemas porque termina com uma vogal átona."
            ],
            "A palavra 'hoje' tem 4 letras (h-o-j-e) e 3 fonemas (/o/ /j/ /e/), pois o H inicial é mudo."
        ),
        # Q03 (C)
        (
            "O que caracteriza a ocorrência de um dígrafo na língua portuguesa?",
            [
                "O encontro de duas vogais fortes pronunciadas em sílabas diferentes.",
                "A repetição de três consoantes idênticas em uma mesma frase.",
                "A união de duas letras que representam juntas um único fonema.",
                "A separação obrigatória de todas as sílabas em uma redação escolar.",
                "O uso de ponto-final no encerramento de frases interrogativas."
            ],
            "Dígrafo é o grupo de duas letras que simboliza um só som da fala (como ch, lh, nh, rr, ss)."
        ),
        # Q04 (D)
        (
            "No estudo da partição silábica, em qual vocábulo o dígrafo consonantal jamais pode ser dividido?",
            [
                "Carro (com rr).",
                "Pássaro (com ss).",
                "Nascer (com sc).",
                "Chave (com ch).",
                "Excepto (com xc)."
            ],
            "Os dígrafos 'ch', 'lh' e 'nh' nunca se separam na divisão de sílabas (cha-ve)."
        ),
        # Q05 (E)
        (
            "Como é classificado o encontro vocálico presente na palavra 'peixe'?",
            [
                "Hiato, porque as duas vogais ficam em sílabas separadas.",
                "Tritongo, pois reúne três vogais em uma única emissão de ar.",
                "Dígrafo consonantal, já que a letra X tem som de /ch/.",
                "Encontro consonantal perfeito entre o P e o X.",
                "Ditongo decrescente, formado por uma vogal seguida de semivogal na mesma sílaba."
            ],
            "Em 'pei-xe', temos uma vogal /e/ e uma semivogal /i/ na mesma sílaba, formando um ditongo decrescente."
        ),
        # Q06 (B)
        (
            "O que caracteriza um hiato na estrutura fonética de uma palavra?",
            [
                "A junção de duas consoantes na mesma sílaba sem nenhuma vogal.",
                "O encontro de duas vogais que pertencem a sílabas vizinhas e separadas.",
                "A fusão de três sons vocálicos em uma única emissão de voz.",
                "O desaparecimento total do som da última letra de uma oração.",
                "A presença de duas letras mudas no início do substantivo."
            ],
            "Hiato ocorre quando duas vogais aparecem juntas na palavra, mas ficam em sílabas distintas (ex.: sa-ú-de)."
        ),
        # Q07 (C)
        (
            "Ao pronunciar a palavra 'Paraguai', como classificamos o agrupamento sonoro existente no segmento final '-guai'?",
            [
                "Ditongo crescente oral.",
                "Hiato com acento agudo.",
                "Tritongo, formado por semivogal + vogal + semivogal.",
                "Dígrafo vocálico nasalizado.",
                "Encontro consonantal imperfeito."
            ],
            "Na sílaba '-guai', ocorrem a semivogal /u/, a vogal central /a/ e a semivogal /i/, formando tritongo."
        ),
        # Q08 (D)
        (
            "Como classificamos a palavra 'café' quanto à posição da sua sílaba tônica?",
            [
                "Proparoxítona, pois a primeira sílaba é a mais forte.",
                "Paroxítona, porque a penúltima sílaba soa com maior vigor.",
                "Monossílabo átono sem acento próprio.",
                "Oxítona, pois a última sílaba é a pronunciada com maior intensidade.",
                "Ditongo aberto sem tonicidade regular."
            ],
            "Palavras cuja última sílaba é a mais forte da pronúncia são oxítonas (ca-FÉ)."
        ),
        # Q09 (E)
        (
            "Qual motivo gramatical determina a acentuação obrigatória do vocábulo 'árvore'?",
            [
                "Porque termina com a vogal E seguida de consoante.",
                "Porque é uma oxítona terminada em sílaba aberta.",
                "Porque possui um ditongo nasal na sílaba do meio.",
                "Porque é uma palavra paroxítona terminada em vogal átona.",
                "Porque todas as palavras proparoxítonas da língua portuguesa são acentuadas."
            ],
            "A palavra 'ár-vo-re' é proparoxítona (antepenúltima sílaba tônica), e a regra manda acentuar todas elas."
        ),
        # Q10 (A)
        (
            "Qual é a regra que justifica o acento gráfico na palavra 'maracujá'?",
            [
                "Acentuam-se as oxítonas terminadas em A, E, O (seguidas ou não de S).",
                "Acentuam-se todas as paroxítonas terminadas em vogais abertas.",
                "Acentuam-se os hiatos formados pela letra A na última sílaba.",
                "Acentuam-se os monossílabos tônicos terminados em consoante líquida.",
                "Acentuam-se as palavras que contêm três fonemas iguais consecutivos."
            ],
            "'Maracujá' é oxítona terminada em 'a', enquadrando-se na regra geral das oxítonas terminadas em a(s), e(s), o(s)."
        ),
        # Q11 (C)
        (
            "No conjunto formado por 'tórax', 'fóssil' e 'repórter', qual norma fonética fundamenta o uso do acento gráfico?",
            [
                "Todas são oxítonas terminadas em ditongos nasais.",
                "Todas são monossílabos tônicos de som aberto.",
                "Todas são paroxítonas terminadas em consoantes específicas (X, L, R).",
                "Todas são proparoxítonas com encontro vocálico imperfeito.",
                "Todas apresentam hiato com a letra I na penúltima sílaba."
            ],
            "Paroxítonas terminadas em -x, -l, -r, entre outras terminações especiais, são obrigatoriamente acentuadas."
        ),
        # Q12 (D)
        (
            "Em 'saúde', qual princípio fonético rege a colocação do acento agudo sobre o núcleo tônico 'u'?",
            [
                "Por ser uma proparoxítona de origem grega.",
                "Por ser uma oxítona terminada em ditongo crescente.",
                "Por conter um dígrafo consonantal na primeira sílaba.",
                "Pela regra do hiato: o U tônico forma sílaba sozinho e não é seguido de NH.",
                "Pela regra dos monossílabos tônicos terminados em vogal fechada."
            ],
            "Em 'sa-ú-de', o 'u' é a segunda vogal do hiato, tônica, isolada na sílaba e sem 'nh' após, recebendo acento."
        ),
        # Q13 (E)
        (
            "Em qual dos grupos abaixo todas as palavras são paroxítonas?",
            [
                "Pé, pó, nó.",
                "Sofá, cipó, armazém.",
                "Lâmpada, médico, sábado.",
                "Urubu, tatu, saci.",
                "Janela, caderno, amigo."
            ],
            "Ja-NE-la, ca-DER-no e a-MI-go possuem a penúltima sílaba tônica, logo são paroxítonas (não acentuadas pela terminação em -o/-a)."
        ),
        # Q14 (A)
        (
            "Quantos fonemas encontramos no vocábulo 'táxi'?",
            [
                "Cinco fonemas, pois a letra X representa o som duplo /ks/.",
                "Quatro fonemas, correspondendo rigorosamente às quatro letras.",
                "Três fonemas, porque o X não tem som próprio antes de vogal.",
                "Dois fonemas, já que a primeira sílaba absorve a segunda.",
                "Seis fonemas, devido ao acento gráfico que dobra o fonema A."
            ],
            "Na palavra 'táxi' (t-á-x-i), a letra X soa como /ks/, totalizando 5 fonemas: /t/ /a/ /k/ /s/ /i/."
        ),
        # Q15 (B)
        (
            "Qual das palavras a seguir contém um exemplo de dígrafo vocálico nasal?",
            [
                "Prato.",
                "Canto.",
                "Braço.",
                "Livro.",
                "Pedra."
            ],
            "Em 'canto', as letras 'an' formam um dígrafo vocálico, representando o fonema vocálico nasal /ã/."
        ),
        # Q16 (D)
        (
            "A palavra 'país' recebe acento agudo. Qual palavra a seguir segue rigorosamente a mesma regra de acentuação?",
            [
                "Café.",
                "Mesa.",
                "Fácil.",
                "Saída.",
                "Página."
            ],
            "Tanto 'pa-ís' quanto 'sa-í-da' são acentuadas pela regra do hiato tônico (i tônico isolado na sílaba)."
        ),
        # Q17 (E)
        (
            "O que estabelece o Novo Acordo Ortográfico sobre os ditongos abertos 'éi' e 'ói' nas palavras paroxítonas?",
            [
                "Passaram a receber acento circunflexo em todas as sílabas.",
                "Devem ser grafados com duas letras maiúsculas seguidas.",
                "Tornaram-se proparoxítonas obrigatórias no vocabulário oficial.",
                "Mantiveram o acento agudo apenas se terminarem com a letra S.",
                "Perderam o acento gráfico, como em 'ideia', 'jiboia' e 'coreia'."
            ],
            "Nas paroxítonas, os ditongos abertos 'ei' e 'oi' não são mais acentuados (ex.: ideia, jiboia, heroico)."
        ),
        # Q18 (A)
        (
            "Por qual motivo os vocábulos 'herói' e 'chapéu' continuam mantendo seus acentos agudos?",
            [
                "Porque são palavras oxítonas com ditongos abertos na última sílaba.",
                "Porque são paroxítonas terminadas em consoante líquida.",
                "Porque possuem dígrafo vocálico em posição medial.",
                "Porque todos os nomes de personagens recebem acento por lei.",
                "Porque são proparoxítonas formadas por três sílabas abertas."
            ],
            "O Novo Acordo manteve o acento dos ditongos abertos (éi, éu, ói) em palavras oxítonas e monossílabos."
        ),
        # Q19 (B)
        (
            "Em qual das opções encontramos apenas monossílabos tônicos que devem receber acento gráfico?",
            [
                "Me, te, se.",
                "Pá, pé, pó.",
                "De, com, por.",
                "No, na, em.",
                "O, a, os."
            ],
            "Monossílabos tônicos terminados em -a(s), -e(s) e -o(s) são acentuados (pá, pé, pó)."
        ),
        # Q20 (C)
        (
            "Qual alternativa traz a correta divisão silábica da palavra 'sublinhar'?",
            [
                "Su-bli-nhar.",
                "Sub-li-n-har.",
                "Sub-li-nhar.",
                "Sublin-har.",
                "S-u-bli-nhar."
            ],
            "A consoante 'b' fica na sílaba anterior (sub-) e o dígrafo 'nh' permanece unido na última sílaba (-nhar)."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Ao investigar a correspondência acústica de 'chuva' e 'carro', qual é a contagem exata de letras e sons em cada vocábulo?",
            [
                "Chuva tem 5 letras e 4 fonemas; Carro tem 5 letras e 4 fonemas.",
                "Chuva tem 5 letras e 5 fonemas; Carro tem 5 letras e 5 fonemas.",
                "Chuva tem 4 letras e 5 fonemas; Carro tem 4 letras e 5 fonemas.",
                "Chuva tem 5 letras e 3 fonemas; Carro tem 5 letras e 3 fonemas.",
                "Chuva tem 6 letras e 4 fonemas; Carro tem 6 letras e 4 fonemas."
            ],
            "Ambas contêm dígrafos (ch e rr): 'chuva' tem 5 letras e 4 fonemas; 'carro' tem 5 letras e 4 fonemas."
        ),
        # Q22 (B)
        (
            "Compare os encontros vocálicos de 'noite' e 'poeta'. Como se classificam, respectivamente?",
            [
                "Tritongo e ditongo crescente oral.",
                "Ditongo decrescente (noi-te) e hiato (po-e-ta).",
                "Hiato em ambas as palavras com acento agudo.",
                "Dígrafo vocálico nasal em ambas as palavras.",
                "Ditongo crescente nasal e encontro consonantal."
            ],
            "Em 'noi-te' temos ditongo na mesma sílaba; em 'po-e-ta', as vogais 'o' e 'e' separam-se, formando hiato."
        ),
        # Q23 (C)
        (
            "Na oração 'O sábio sabia que a fruta era do sabiá', como a acentuação e a posição da sílaba tônica mudam o sentido?",
            [
                "Todas as três palavras são oxítonas sinônimas de pássaro.",
                "Sábio é oxítona, sabia é proparoxítona e sabiá é paroxítona.",
                "Sábio é paroxítona (adjetivo), sabia é paroxítona (verbo) e sabiá é oxítona (ave).",
                "A acentuação não afeta a classe gramatical nem a pronúncia dessas palavras.",
                "Todas são monossílabos tônicos que perderam o acento no Novo Acordo."
            ],
            "'SÁ-bio' é paroxítona; 'sa-BI-a' é paroxítona sem acento gráfico; 'sa-bi-Á' é oxítona com acento agudo."
        ),
        # Q24 (D)
        (
            "Ao examinar o trio 'médico', 'história' e 'também', como justificamos a acentuação de cada termo?",
            [
                "Todas são proparoxítonas terminadas em vogal temática.",
                "Oxítona terminada em O, paroxítona em A e monossílabo em EM.",
                "Hiatos sucessivos na sílaba central das três palavras.",
                "Proparoxítona (médico), paroxítona terminada em ditongo (história) e oxítona em EM (também).",
                "Monossílabos tônicos com ditongo aberto na terminação."
            ],
            "'Mé-di-co' é proparoxítona; 'his-tó-ria' termina em ditongo crescente; 'tam-bém' é oxítona em -em."
        ),
        # Q25 (E)
        (
            "Em qual das opções todas as palavras apresentam dígrafos consonantais que se separam na divisão de sílabas?",
            [
                "Chave, palha, ninho.",
                "Prato, cravo, bloco.",
                "Água, régua, quase.",
                "Pátria, glória, colégio.",
                "Carroça, pássaro, piscina."
            ],
            "Os dígrafos 'rr' (car-ro-ça), 'ss' (pás-sa-ro) e 'sc' (pis-ci-na) separam-se obrigatoriamente."
        ),
        # Q26 (B)
        (
            "Ao contrapor a forma 'fluido' (substância líquida ou gasosa) com 'fluído' (verbo no particípio), qual distinção silábica orienta o acento?",
            [
                "Fluido é proparoxítona e fluído é monossílabo átono.",
                "Fluido contém ditongo (flui-do) e fluído contém hiato tônico no I (flu-í-do).",
                "O Novo Acordo proibiu o acento em ambas as palavras sem exceção.",
                "Fluido é um adjetivo estrangeiro e fluído é uma interjeição.",
                "A acentuação decorre apenas da contagem de letras consoantes."
            ],
            "Em 'flui-do' o encontro ui é ditongo; em 'flu-í-do' o 'i' forma hiato tônico isolado na sílaba."
        ),
        # Q27 (C)
        (
            "Na frase 'Eles têm muitos livros, mas ele tem apenas um', por que o primeiro verbo leva acento circunflexo?",
            [
                "Porque o primeiro verbo é proparoxítono e o segundo é oxítono.",
                "Porque indica passado e o segundo indica futuro do presente.",
                "Pelo acento diferencial de número: 'têm' marca a 3ª pessoa do plural e 'tem' o singular.",
                "Por uma regra especial de hiato entre a consoante T e a vogal E.",
                "Porque o sujeito da oração é uma palavra feminina oculta."
            ],
            "O acento circunflexo diferencial em 'têm' (plural) distingue-se da forma singular 'tem'."
        ),
        # Q28 (D)
        (
            "Qual das palavras a seguir é acentuada por ser uma paroxítona terminada em ditongo oral?",
            [
                "Maracujá.",
                "Cafuné.",
                "Dominó.",
                "Colégio.",
                "Picolé."
            ],
            "'Co-lé-gio' é paroxítona com a sílaba tônica 'lé' e termina em ditongo oral crescente (-io)."
        ),
        # Q29 (E)
        (
            "Ao separar as sílabas da palavra 'desenhar', como tratamos o encontro 'nh'?",
            [
                "De-sen-h-ar, pois a letra H deve ficar isolada entre hifens.",
                "Des-enh-ar, agrupando as duas consoantes no início.",
                "D-e-se-nhar, separando todas as vogais da raiz.",
                "De-se-n-har, dividindo o dígrafo ao meio.",
                "De-se-nhar, mantendo o dígrafo 'nh' na mesma sílaba."
            ],
            "Os dígrafos 'ch', 'lh' e 'nh' pertencem à mesma sílaba e nunca podem ser fragmentados."
        ),
        # Q30 (A)
        (
            "Em qual palavra a letra X representa o mesmo fonema /z/ ouvido na palavra 'exame'?",
            [
                "Exemplo.",
                "Texto.",
                "Táxi.",
                "Peixe.",
                "Próximo."
            ],
            "Em 'exemplo' e 'exame', a letra X encontra-se entre vogais e soa com o fonema sonoro /z/."
        ),
        # Q31 (C)
        (
            "Considere o vocábulo 'enxaguar'. Qual encontro vocálico encontramos na sílaba final?",
            [
                "Hiato com vogal aberta.",
                "Ditongo decrescente nasal.",
                "Tritongo oral, formado pela sequência semivogal + vogal + semivogal.",
                "Dígrafo consonantal de pronúncia dupla.",
                "Monossílabo átono sem valor silábico."
            ],
            "Na sílaba '-guar', a sequência 'u-a-r' (com semivogal /w/ e vogal /a/) fecha a emissão fonética."
        ),
        # Q32 (D)
        (
            "Por qual razão as palavras 'leia' e 'estreia' não possuem mais acento agudo na língua portuguesa?",
            [
                "Porque viraram oxítonas na fala cotidiana dos brasileiros.",
                "Porque o acento agudo foi abolido de todas as palavras com quatro letras.",
                "Porque são proparoxítonas e agora recebem acento circunflexo.",
                "Porque o Novo Acordo retirou o acento dos ditongos abertos (ei, oi) em palavras paroxítonas.",
                "Porque o fonema central transformou-se em uma consoante surda."
            ],
            "Paroxítonas com ditongos abertos 'ei' e 'oi' (como estreia, assembleia, ideia) não são mais acentuadas."
        ),
        # Q33 (E)
        (
            "Em qual das alternativas todas as palavras são oxítonas que devem ser acentuadas graficamente?",
            [
                "Amor, papel, rapaz.",
                "Caju, saci, abacaxi.",
                "Mesa, cadeira, livro.",
                "Médico, física, lógica.",
                "Sofá, você, dominó."
            ],
            "So-FÁ, vo-CÊ e do-mi-NÓ são oxítonas terminadas em -a, -e e -o, recebendo acento obrigatório."
        ),
        # Q34 (A)
        (
            "Observe as palavras 'álbum' e 'vírus'. O que determina que ambas recebam acento agudo?",
            [
                "São paroxítonas com terminações especiais (-um e -us).",
                "São oxítonas terminadas em consoante nasalizada.",
                "São monossílabos tônicos de som fechado.",
                "São proparoxítonas com fonemas vocálicos dobrados.",
                "Possuem dígrafos consonantais na primeira sílaba."
            ],
            "As regras das paroxítonas determinam acento nos vocábulos terminados em -um/uns e -us."
        ),
        # Q35 (B)
        (
            "Na oração 'Ela comprou um livro de poemas na feira', qual é a classificação dos encontros em 'poemas' e 'feira'?",
            [
                "Poemas tem tritongo e feira tem hiato.",
                "Poemas tem hiato (po-e-mas) e feira tem ditongo decrescente (fei-ra).",
                "Ambas contêm dígrafos consonantais inseparáveis.",
                "Ambas possuem apenas encontros consonantais perfeitos.",
                "Poemas tem ditongo crescente e feira tem tritongo oral."
            ],
            "Em 'po-e-mas', as vogais 'o' e 'e' separam-se (hiato); em 'fei-ra', 'ei' forma ditongo decrescente."
        ),
        # Q36 (D)
        (
            "A palavra 'criança' possui quantas letras e quantos fonemas?",
            [
                "Sete letras e sete fonemas.",
                "Sete letras e cinco fonemas.",
                "Seis letras e seis fonemas.",
                "Sete letras e seis fonemas, pois 'an' é dígrafo vocálico nasal.",
                "Oito letras e quatro fonemas consonantais."
            ],
            "'Criança' tem 7 letras (c-r-i-a-n-ç-a); como 'an' forma um dígrafo vocálico (/ã/), totalizam-se 6 fonemas."
        ),
        # Q37 (E)
        (
            "Em relação à palavra 'paralelepípedo', qual afirmação está tecnicamente correta?",
            [
                "É uma oxítona terminada em vogal átona sem acento.",
                "É uma paroxítona que perdeu o acento com o Novo Acordo.",
                "Possui dois dígrafos vocálicos e três tritongos nasais.",
                "Não tem sílaba tônica por conter mais de seis letras.",
                "É uma proparoxítona, pois a sílaba tônica é a antepenúltima (-pí-)."
            ],
            "Pa-ra-le-le-PÍ-pe-do tem tonicidade na antepenúltima sílaba, sendo proparoxítona e acentuada."
        ),
        # Q38 (A)
        (
            "Por que a palavra 'rainha' não recebe acento agudo, mesmo tendo o I tônico após uma vogal?",
            [
                "Porque o I tônico do hiato é seguido pelo dígrafo 'nh'.",
                "Porque é uma proparoxítona de terminação nasal.",
                "Porque o Novo Acordo aboliu o acento em todas as palavras femininas.",
                "Porque o I não tem som na pronúncia do português.",
                "Porque a palavra termina com a letra A sem consoante final."
            ],
            "A regra do hiato proíbe expressamente o acento no 'i' ou 'u' tônico quando seguido pelo dígrafo 'nh' (ra-i-nha)."
        ),
        # Q39 (B)
        (
            "Considere a palavra 'guerra'. Quantos fonemas e dígrafos encontramos nela?",
            [
                "Seis letras, seis fonemas e nenhum dígrafo.",
                "Seis letras, quatro fonemas e dois dígrafos (gu e rr).",
                "Cinco letras, cinco fonemas e um ditongo crescente.",
                "Quatro letras, quatro fonemas e dois hiatos sucessivos.",
                "Seis letras, cinco fonemas e um encontro consonantal."
            ],
            "'Guerra' tem dois dígrafos: 'gu' (som de /g/) e 'rr' (som de /r/), resultando em 6 letras e 4 fonemas."
        ),
        # Q40 (C)
        (
            "Qual das palavras a seguir apresenta acento gráfico motivado pela mesma regra de 'bônus'?",
            [
                "Pólen.",
                "Tórax.",
                "Vênus.",
                "Caráter.",
                "Fácil."
            ],
            "'Bônus' e 'Vênus' são paroxítonas terminadas em -us, recebendo acento pela mesma regra fonética."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Faça a auditoria fonética da palavra 'quinquênio': quantas letras, fonemas e encontros vocálicos ela apresenta?",
            [
                "Apresenta 9 letras, 7 fonemas (dois dígrafos 'qu' e 'en') e termina em ditongo crescente.",
                "Apresenta 9 letras, 9 fonemas puros e nenhum encontro de vogais.",
                "Apresenta 8 letras, 6 fonemas e dois hiatos tônicos acentuados.",
                "Apresenta 10 letras, 5 fonemas e três tritongos sucessivos.",
                "Apresenta 9 letras, 8 fonemas e um encontro consonantal perfeito."
            ],
            "Alternativa (A).",
            "Contar as 9 letras (q-u-i-n-q-u-ê-n-i-o) e identificar o dígrafo 'in' e o dígrafo 'qu' antes de 'i', gerando 7 fonemas.",
            "Constatar que a terminação '-nio' forma um ditongo crescente em palavra paroxítona acentuada."
        ),
        # Q42 (B)
        (
            "Analise as palavras 'juiz' e 'juízes'. Por que a primeira não recebe acento e a segunda é acentuada?",
            [
                "Juiz é proparoxítona irregular e juízes é oxítona terminada em S.",
                "Em ju-iz o I forma sílaba com Z; em ju-í-zes o I fica sozinho na sílaba e é tônico.",
                "O Novo Acordo retirou o acento do singular e manteve apenas no plural.",
                "Juiz é monossílabo átono e juízes é ditongo decrescente fechado.",
                "Ambas deveriam ser acentuadas, ocorrendo erro gráfico no singular."
            ],
            "Alternativa (B).",
            "Verificar a regra do hiato: 'ju-iz' tem o I tônico acompanhado de 'z' na mesma sílaba, não levando acento.",
            "Observar que em 'ju-í-zes' a divisão silábica isola o 'í' tônico na sílaba, exigindo acento agudo."
        ),
        # Q43 (C)
        (
            "Examine as justificativas de acentuação: I. 'Pássaro' é proparoxítona. II. 'Jiboia' perdeu o acento por ser paroxítona com ditongo aberto. III. 'Têm' possui acento diferencial. Quais estão corretas?",
            [
                "Apenas a afirmação I está de acordo com as normas.",
                "Apenas as afirmações I e III são verdadeiras.",
                "Todas as afirmações I, II e III estão corretas conforme a ortografia oficial.",
                "Apenas a afirmação II reflete as regras do Acordo.",
                "Nenhuma das três afirmações possui embasamento gramatical."
            ],
            "Alternativa (C).",
            "Validar I (proparoxítona com acento obrigatório) e II (ditongo 'oi' paroxítono sem acento no Acordo).",
            "Confirmar III (acento circunflexo diferencial em 'têm' para indicar a 3ª pessoa do plural)."
        ),
        # Q44 (D)
        (
            "Considere o vocábulo 'psicólogo'. Como podemos analisar sua divisão silábica e classificação tônica?",
            [
                "Psi-có-lo-go; oxítona terminada em vogal aberta.",
                "P-si-có-lo-go; paroxítona terminada em hiato.",
                "Psi-co-lo-go; monossílabo com encontro consonantal.",
                "Psi-có-lo-go; proparoxítona com a sílaba tônica '-có-' acentuada obrigatoriamente.",
                "Psi-col-o-go; palavra átona de origem popular."
            ],
            "Alternativa (D).",
            "Dividir as sílabas mantendo 'psi-' unido na primeira sílaba: psi-có-lo-go.",
            "Identificar que a sílaba tônica é a antepenúltima (-có-), enquadrando-se como proparoxítona."
        ),
        # Q45 (E)
        (
            "Observe as palavras 'bainha' e 'campainha'. Por que o I tônico dessas palavras não recebe acento gráfico?",
            [
                "Porque são proparoxítonas terminadas em vogal temática nasal.",
                "Porque são oxítonas que possuem encontros vocálicos duplos.",
                "Porque o I forma sílaba com a consoante M oculta na raiz.",
                "Porque pertencem à lista de exceções dos ditongos crescentes da língua.",
                "Porque o I tônico do hiato é sucedido imediatamente pelo dígrafo consonantal 'nh'."
            ],
            "Alternativa (E).",
            "Realizar a partição silábica: ba-i-nha e cam-pa-i-nha, constatando a formação de hiato.",
            "Aplicar a restrição legal da regra do hiato: o 'i' não é acentuado antes do dígrafo 'nh'."
        ),
        # Q46 (B)
        (
            "Dadas as palavras: 1. 'chapéus'; 2. 'heróico' (grafia antiga); 3. 'assembleia'. Quais devem ser escritas com acento atualmente?",
            [
                "Todas as três devem manter seus acentos agudos intactos.",
                "Apenas a palavra 1 ('chapéus') recebe acento, pois é oxítona com ditongo aberto.",
                "Apenas as palavras 2 e 3 mantêm acento agudo.",
                "Nenhuma das três palavras pode receber acento gráfico.",
                "Apenas as palavras 1 e 3 devem ser acentuadas."
            ],
            "Alternativa (B).",
            "Lembrar que o Novo Acordo eliminou o acento dos ditongos abertos 'ei' e 'oi' em paroxítonas ('heroico', 'assembleia').",
            "Verificar que a regra manteve o acento dos ditongos abertos em oxítonas e monossílabos ('chapéus')."
        ),
        # Q47 (C)
        (
            "Analise a palavra 'sublinhado': qual é a correta separação silábica e o total de fonemas?",
            [
                "Su-bli-nha-do; 10 letras e 10 fonemas.",
                "Sub-lin-ha-do; 10 letras e 8 fonemas.",
                "Sub-li-nha-do; 10 letras e 9 fonemas (com dígrafo 'nh' contando como um fonema).",
                "Sub-li-nh-ado; 11 letras e 7 fonemas.",
                "Su-blin-ha-do; 10 letras e 6 fonemas."
            ],
            "Alternativa (C).",
            "Dividir em sílabas: sub-li-nha-do (o 'b' não tem vogal e fica na sílaba anterior).",
            "Contar as 10 letras e subtrair 1 pelo dígrafo 'nh', resultando em exatamente 9 fonemas."
        ),
        # Q48 (D)
        (
            "Em relação às palavras 'pôde' e 'pode', qual é a função do acento circunflexo empregado no primeiro termo?",
            [
                "Indicar que a palavra é uma proparoxítona antiga em desuso.",
                "Marcar que a primeira forma é um substantivo e a segunda um verbo.",
                "Indicar que se trata de uma palavra estrangeira adaptada ao português.",
                "Diferenciar o pretérito perfeito do indicativo (pôde) do presente do indicativo (pode).",
                "Sinalizar que a vogal O é pronunciada de forma aberta em frases afirmativas."
            ],
            "Alternativa (D).",
            "Identificar que se trata do acento circunflexo diferencial obrigatório mantido pelo Acordo.",
            "Reconhecer a distinção temporal: 'ele pôde ontem' (passado) contra 'ele pode hoje' (presente)."
        ),
        # Q49 (E)
        (
            "Considere a palavra 'averiguou'. Como se divide essa palavra em sílabas e que encontro vocálico se destaca na última?",
            [
                "A-ve-ri-gu-ou; hiato duplo na terminação verbal.",
                "A-ve-ri-guo-u; ditongo crescente na penúltima sílaba.",
                "Av-e-ri-guou; dígrafo consonantal na primeira emissão.",
                "A-veri-gu-ou; encontro vocálico nasalizado.",
                "A-ve-ri-guou; tritongo oral na sílaba final (semivogal + vogal + semivogal)."
            ],
            "Alternativa (E).",
            "Fazer a separação silábica da forma verbal: a-ve-ri-guou.",
            "Verificar que na sílaba '-guou' reúnem-se /w/ + /o/ + /w/ emitidos em um só impulso de voz (tritongo)."
        ),
        # Q50 (A)
        (
            "Ao comparar 'táxi', 'fixo' e 'anexo', o que essas palavras têm em comum quanto ao fonema representado pelo X?",
            [
                "Em todas elas a letra X representa o som duplo /ks/, somando mais fonemas que letras.",
                "Em todas elas a letra X tem o mesmo som de /ch/ ouvido em 'chave'.",
                "Em todas elas a letra X é muda e não conta como fonema audível.",
                "Em todas elas o X soa como o fonema sonoro /z/ de 'exame'.",
                "Em todas elas o X forma dígrafo vocálico com a vogal anterior."
            ],
            "Alternativa (A).",
            "Analisar a pronúncia do X nas três palavras: táxi (/taksi/), fixo (/fikso/) e anexo (/anekso/).",
            "Concluir que em todos esses vocábulos a letra X atua como dífono (1 letra que gera 2 fonemas: /ks/)."
        ),
        # Q51 (C)
        (
            "Por qual razão a palavra 'hífen' recebe acento agudo, mas o seu plural 'hifens' não deve ser acentuado?",
            [
                "Porque o plural virou oxítona por influência da letra S final.",
                "Porque nenhuma palavra no plural pode receber acento agudo no Brasil.",
                "Porque 'hífen' é paroxítona terminada em N, enquanto paroxítonas em -ens não são acentuadas.",
                "Porque o H inicial perde o valor no plural das palavras da língua.",
                "Porque a palavra no plural se transforma em um monossílabo átono."
            ],
            "Alternativa (C).",
            "Identificar a regra do singular: acentuam-se as paroxítonas terminadas em -n (hífen, pólen).",
            "Reconhecer a regra do plural: paroxítonas terminadas em -ens não levam acento (hifens, polens, jovens)."
        ),
        # Q52 (D)
        (
            "Considere o grupo: 'saúva', 'baú', 'ciúme'. Qual justificativa fonética unifica o acento gráfico de todas elas?",
            [
                "São todas palavras oxítonas terminadas em vogais abertas.",
                "São todas proparoxítonas que possuem encontro consonantal imperfeito.",
                "São monossílabos tônicos que terminam com a letra U forte.",
                "Apresentam o U tônico como segunda vogal de um hiato, sozinho na sílaba e sem NH posterior.",
                "Possuem ditongos crescentes que foram mantidos pelo Novo Acordo Ortográfico."
            ],
            "Alternativa (D).",
            "Dividir as sílabas: sa-ú-va, ba-ú, ci-ú-me.",
            "Confirmar que em todas elas o 'u' tônico forma hiato isolado na sílaba, sem 'nh', exigindo acento."
        ),
        # Q53 (E)
        (
            "Em qual alternativa encontramos rigorosamente a mesma relação fonema-letra presente na palavra 'ilha' (4 letras e 3 fonemas)?",
            [
                "Prato (5 letras e 5 fonemas).",
                "Hoje (4 letras e 4 fonemas).",
                "Fixo (4 letras e 5 fonemas).",
                "Sol (3 letras e 3 fonemas).",
                "Ninho (5 letras e 4 fonemas)."
            ],
            "Alternativa (E).",
            "Calcular o padrão de 'ilha': 4 letras e 3 fonemas devido ao dígrafo consonantal 'lh' (-1 fonema).",
            "Comparar com 'ninho': 5 letras e 4 fonemas devido ao dígrafo 'nh' (-1 fonema), mantendo a mesma razão estrutural."
        ),
        # Q54 (A)
        (
            "Avalie o vocábulo 'pólen'. Ao ser passado para o plural 'polens', o que a norma ortográfica estabelece?",
            [
                "Perde o acento gráfico, pois paroxítonas terminadas em -ens não são acentuadas.",
                "Mantém o acento agudo inalterado por ser palavra de raiz grega.",
                "Ganha acento circunflexo para marcar a presença do fonema nasal.",
                "Transforma-se em proparoxítona com acento na primeira vogal.",
                "Recebe hífen separador entre o radical e o sufixo pluralizador."
            ],
            "Alternativa (A).",
            "Lembrar que oxítonas em -ens recebem acento (armazéns), mas paroxítonas em -ens não (polens, homens).",
            "Concluir que na passagem para o plural a terminação -ens retira a necessidade do acento gráfico."
        ),
        # Q55 (B)
        (
            "Examine as palavras: 'criançada', 'passarinho' e 'foguete'. Quantos dígrafos encontramos no total desse trio?",
            [
                "Dois dígrafos no total.",
                "Quatro dígrafos no total: 'an' em criançada, 'ss' e 'nh' em passarinho, e 'gu' em foguete.",
                "Cinco dígrafos, pois a letra R sempre dobra de valor em palavras infantis.",
                "Apenas um dígrafo isolado na última palavra.",
                "Nenhum dígrafo, pois todas contêm encontros consonantais perfeitos."
            ],
            "Alternativa (B).",
            "Mapear os dígrafos em cada termo: 'an' (vocálico em criançada); 'ss' e 'nh' (em passarinho); 'gu' (em foguete).",
            "Somar os elementos identificados: 1 + 2 + 1 = 4 dígrafos no total."
        ),
        # Q56 (D)
        (
            "Analise as palavras 'órfão' e 'bênção'. Qual regra gramatical justifica a presença do acento agudo ou circunflexo?",
            [
                "São oxítonas terminadas em ditongo nasal de som aberto.",
                "São proparoxítonas que possuem o til na última sílaba.",
                "São monossílabos tônicos que receberam o til por razões estéticas.",
                "São paroxítonas terminadas em ditongo nasal (-ão), exigindo acento na sílaba tônica anterior.",
                "São palavras compostas por justaposição que perderam o hífen no Acordo."
            ],
            "Alternativa (D).",
            "Observar que a sílaba com til (-fão, -ção) é nasal, mas a sílaba tônica real é a penúltima (ÓR-, BÊN-).",
            "Reconhecer que paroxítonas terminadas em -ão/-ãs levam acento gráfico na sílaba tônica."
        ),
        # Q57 (E)
        (
            "Na frase 'O sabiá voou para o ipê amarelo', como classificamos as palavras 'sabiá' e 'ipê' quanto à acentuação?",
            [
                "Monossílabos tônicos terminados em vogal fechada.",
                "Paroxítonas terminadas em vogais nasais átonas.",
                "Proparoxítonas clássicas com encontro vocálico no meio.",
                "Palavras acentuadas pela regra do hiato tônico isolado.",
                "Oxítonas acentuadas por terminarem nas vogais A e E."
            ],
            "Alternativa (E).",
            "Verificar a tonicidade de ambas as palavras: sa-bi-Á e i-PÊ (última sílaba tônica).",
            "Aplicar a regra das oxítonas: levam acento as oxítonas terminadas em -a e -e (seguidas ou não de s)."
        ),
        # Q58 (A)
        (
            "Considere a palavra 'exceção'. Faça a contagem rigorosa de letras e fonemas desse vocábulo:",
            [
                "Apresenta 7 letras e 6 fonemas, pois 'xc' atua como dígrafo consonantal.",
                "Apresenta 7 letras e 7 fonemas, com pronúncia integral de cada letra.",
                "Apresenta 7 letras e 5 fonemas, pois 'xc' e 'ão' são consoantes mudas.",
                "Apresenta 8 letras e 6 fonemas com dois hiatos abertos.",
                "Apresenta 6 letras e 6 fonemas sem nenhum encontro consonantal."
            ],
            "Alternativa (A).",
            "Contar as letras de 'exceção': e-x-c-e-ç-ã-o (total de 7 letras).",
            "Notar que o grupo 'xc' produz um único som (/s/), reduzindo a contagem para 6 fonemas."
        ),
        # Q59 (B)
        (
            "Em relação ao vocábulo 'gratuito', por qual razão é incorreto colocar acento agudo na letra I?",
            [
                "Porque é uma proparoxítona que perdeu o acento com o Novo Acordo.",
                "Porque o encontro 'ui' forma um ditongo decrescente (gra-tui-to) e não um hiato.",
                "Porque palavras terminadas em O nunca recebem acento na língua portuguesa.",
                "Porque a letra G impede a acentuação de qualquer vogal na palavra.",
                "Porque se trata de um monossílabo átono sem força na pronúncia."
            ],
            "Alternativa (B).",
            "Compreender a correta divisão silábica: gra-tui-to (a sílaba tônica é 'tui', formando ditongo).",
            "Concluir que, não sendo hiato, a letra 'i' não fica isolada, sendo um erro crasso grafar com acento."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com precisão a lógica do sistema de acentuação gráfica na língua portuguesa?",
            [
                "Acentuam-se todas as palavras que possuem mais de duas sílabas na escrita.",
                "O acento serve apenas para enfeitar a escrita sem relação com a fala real.",
                "O sistema acentua as palavras que fogem ao padrão estatístico de tonicidade da língua (a maioria paroxítona sem terminação rara).",
                "Todas as oxítonas e paroxítonas do idioma devem levar obrigatoriamente acento agudo.",
                "O acento gráfico só é utilizado quando a frase termina com ponto de exclamação."
            ],
            "Alternativa (C).",
            "Observar que a maioria esmagadora das palavras em português é paroxítona terminada em -a, -e, -o, -em.",
            "Reconhecer que o sistema de regras acentua os casos excepcionais (todas as proparoxítonas, oxítonas em a/e/o e paroxítonas com fins raros)."
        ),
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_int, 1):
        idx = idx_offset + 20
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "intermediario"))
    # 41-60
    for idx_offset, (enunc, alts, res, et1, et2) in enumerate(q_data_dif, 1):
        idx = idx_offset + 40
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, (res, et1, et2), "dificil"))

    body = frontmatter
    current_sec = "basico"
    for q in all_q:
        idx, enunc, alts, gab, res_data, dif = q
        if dif == "intermediario" and current_sec == "basico":
            body += "\n## Nível Intermediário (Questões 21 a 40)\n\n"
            current_sec = "intermediario"
        elif dif == "dificil" and current_sec == "intermediario":
            body += "\n## Nível Difícil (Questões 41 a 60)\n\n"
            current_sec = "dificil"

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP11 | dificuldade: {dif} | objeto: fonetica-fonologia-encontros-acentuacao -->\n"
        body += tag
        body += f"### Questão {idx:02d}\n\n"
        body += f"{enunc}\n\n"
        body += f"a) {alts[0]}\n"
        body += f"b) {alts[1]}\n"
        body += f"c) {alts[2]}\n"
        body += f"d) {alts[3]}\n"
        body += f"e) {alts[4]}\n\n"
        body += f"> **Gabarito:** {gab}\n>\n"

        if dif in ("basico", "intermediario"):
            body += f"> **Resolução:** Alternativa ({gab}). {res_data}\n\n"
        else:
            res_txt, et1, et2 = res_data
            body += f"> **Resolução:** {res_txt}\n>\n"
            body += f"> - **Etapa 1:** {et1}\n>\n"
            body += f"> - **Etapa 2:** {et2}\n\n"

    body += """---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.
- BAGNO, Marcos. **Gramática Pedagógica do Português Brasileiro**. São Paulo: Parábola Editorial, 2012.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 6. ed. Rio de Janeiro: Lexikon, 2013.
- SILVA, Thaïs Cristófaro. **Fonética e Fonologia do Português**: Roteiro de Estudos e Guia de Exercícios. 10. ed. São Paulo: Contexto, 2010.
- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 38. ed. Rio de Janeiro: Nova Fronteira, 2015.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()
