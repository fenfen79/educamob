# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 01: Sistema de Escrita Alfabética, Regularidades Fonema-Grafema e Ortografia
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-01-sistema-escrita-ortografia\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp01-ortografia-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

# Objeto e Habilidades
OBJETO_SLUG = "sistema-escrita-alfabetica-ortografia"
HAB = "EF05LP01"

# 60 Questões estruturadas
questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "No estudo da língua escrita, aprendemos que letras e sons são conceitos diferentes. O que é um fonema?",
        "a": "O som da fala que ajuda a diferenciar uma palavra da outra.",
        "b": "O desenho da letra traçado no papel com lápis ou caneta.",
        "c": "Uma frase inteira com começo, meio e ponto final.",
        "d": "O nome da página do livro onde o texto foi impresso.",
        "e": "Um conjunto de três palavras com sentidos parecidos.",
        "res": "Alternativa (A). Fonema é o som abstrato da fala capaz de diferenciar palavras (como /b/ e /p/ em bala e pala)."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Na escrita alfabética, usamos grafemas para registrar os sons. O que é um grafema?",
        "a": "O som que sai pela boca quando lemos em voz alta.",
        "b": "A letra (ou dupla de letras) que escrevemos para representar um som.",
        "c": "O significado que encontramos ao abrir o dicionário.",
        "d": "A regra de pontuação no encerramento de um parágrafo.",
        "e": "O timbre da voz de quem está lendo uma poesia.",
        "res": "Alternativa (B). Grafema é a letra ou conjunto de letras (dígrafo) que representa um fonema na escrita."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Quando duas letras se juntam para representar um único som na palavra, chamamos esse encontro de:",
        "a": "Encontro vocálico com duas vogais.",
        "b": "Sílaba separada por hífen.",
        "c": "Dígrafo.",
        "d": "Paroxítona sem acento gráfico.",
        "e": "Pontuação expressiva de exclamação.",
        "res": "Alternativa (C). Dígrafo é o grupo de duas letras que representa apenas um fonema (ex: ch, lh, nh, rr, ss)."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Qual das palavras a seguir apresenta um exemplo clássico de dígrafo com duas letras iguais?",
        "a": "Janela aberta na sala.",
        "b": "Pato nadando no lago.",
        "c": "Copo de vidro limpo.",
        "d": "Carro novo na garagem.",
        "e": "Mesa de madeira clara.",
        "res": "Alternativa (D). A palavra 'carro' possui o dígrafo RR, no qual duas letras representam um único som vibrante forte."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Ao escrever palavras que começam com o som vibrante forte /r/, como rato e roupa, qual regra devemos seguir?",
        "a": "Devemos iniciar sempre com o dígrafo RR.",
        "b": "Devemos usar a letra R com acento circunflexo.",
        "c": "Devemos colocar um H mudo antes da letra R.",
        "d": "Devemos trocar a letra R pela letra L.",
        "e": "Devemos usar apenas uma letra R no início.",
        "res": "Alternativa (E). Nenhuma palavra da Língua Portuguesa começa com RR; no início de palavras usa-se apenas um R."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Quando a letra S aparece sozinha no meio de duas vogais, como em casa e mesa, que som ela produz?",
        "a": "O som sonoro de Z.",
        "b": "O som surdo de SS.",
        "c": "O som de CH chiado.",
        "d": "O som mudo de H.",
        "e": "O som oclusivo de T.",
        "res": "Alternativa (A). Em posição intervocálica (entre duas vogais), a letra S simples assume naturalmente o som de Z."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Para produzir o som surdo /s/ no meio de duas vogais, como em pássaro e osso, qual grafema devemos empregar?",
        "a": "Apenas uma letra S simples.",
        "b": "O dígrafo SS.",
        "c": "A letra Z com cedilha.",
        "d": "A letra X sem vogal.",
        "e": "O dígrafo RR dobrado.",
        "res": "Alternativa (B). Para manter o som surdo /s/ entre duas vogais, o sistema ortográfico exige o dígrafo SS."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Em qual das palavras abaixo a letra R representa um som brando (fraco) por estar sozinha entre duas vogais?",
        "a": "Rua comprida da cidade.",
        "b": "Terra molhada da chuva.",
        "c": "Pera madura da fruteira.",
        "d": "Barriga cheia de comida.",
        "e": "Rede armada na varanda.",
        "res": "Alternativa (C). Na palavra 'pera', a letra R está sozinha entre duas vogais, representando a vibração branda/fraca."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "A letra C tem o som de /s/ diante de quais vogais da nossa língua?",
        "a": "Apenas diante das vogais A e O.",
        "b": "Somente diante da vogal U.",
        "c": "Diante das consoantes M e N.",
        "d": "Diante das vogais E e I.",
        "e": "Apenas diante da letra H.",
        "res": "Alternativa (D). A letra C assume naturalmente o som de /s/ diante de E e I (como em cedo e cidade)."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Ao escrever palavras como cabeça, laço e açúcar, que sinal gráfico colocamos sob a letra C para marcar o som de /s/?",
        "a": "O acento agudo.",
        "b": "O acento circunflexo.",
        "c": "O til ondulado.",
        "d": "O travessão reto.",
        "e": "O sinal da cedilha (Ç).",
        "res": "Alternativa (E). A cedilha é colocada sob a letra C antes de A, O e U para marcar o som de /s/."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Sobre o uso da cedilha (Ç), qual das afirmações a seguir está absolutamente correta?",
        "a": "Nunca se usa cedilha no início de palavras nem antes de E e I.",
        "b": "A cedilha pode começar qualquer palavra da língua.",
        "c": "Usa-se cedilha em todas as palavras com som de Z.",
        "d": "A cedilha é obrigatória antes das letras E e I.",
        "e": "A cedilha substitui a letra S no início de frases.",
        "res": "Alternativa (A). A cedilha nunca inicia palavras e não é necessária antes de E e I, onde o C já soa como /s/."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "A letra G representa o som /ʒ/ (como em gente e girafa) quando antecede quais vogais?",
        "a": "Diante das vogais A e O.",
        "b": "Diante das vogais E e I.",
        "c": "Somente antes da vogal U.",
        "d": "Apenas diante de consoantes.",
        "e": "Antes do dígrafo RR.",
        "res": "Alternativa (B). A letra G assume o som de /ʒ/ (fricativo palatal) quando vem antes de E e I."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Para manter o som de /g/ de gato antes das vogais E e I, como em guerra e guia, qual conjunto usamos?",
        "a": "A letra J dobrada.",
        "b": "A letra C com cedilha.",
        "c": "O dígrafo GU.",
        "d": "A letra X maiúscula.",
        "e": "A letra Z minúscula.",
        "res": "Alternativa (C). O dígrafo GU preserva o som oclusivo velar /g/ diante das vogais E e I."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "No início de palavras como hoje, hora e homem, a letra H tem qual função sonora?",
        "a": "Produz um som forte de R.",
        "b": "Transforma a vogal em consoante.",
        "c": "Indica que a palavra é uma pergunta.",
        "d": "Não possui som próprio (é muda).",
        "e": "Faz a palavra soar como em inglês.",
        "res": "Alternativa (D). A letra H inicial não representa fonema no português moderno; é um registro histórico/etimológico."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Adjetivos formados a partir de substantivos para indicar abundância, como saboroso e corajosa, terminam com:",
        "a": "Sufixo -ozo grafado com Z.",
        "b": "Sufixo -oço com cedilha.",
        "c": "Sufixo -ocho com dígrafo CH.",
        "d": "Sufixo -oxo com a letra X.",
        "e": "Sufixo -oso ou -osa com a letra S.",
        "res": "Alternativa (E). Os sufixos adjetivais -oso e -osa são sempre grafados com S (ex: saboroso, corajosa, gostoso)."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Substantivos abstratos derivados de adjetivos, como beleza (de belo) e tristeza (de triste), são escritos com:",
        "a": "O sufixo -eza com a letra Z.",
        "b": "O sufixo -esa com a letra S.",
        "c": "O sufixo -eça com cedilha.",
        "d": "O sufixo -eja com a letra J.",
        "e": "O sufixo -exa com a letra X.",
        "res": "Alternativa (A). Substantivos abstratos que derivam de adjetivos recebem a terminação -eza com Z (belo -> beleza)."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Títulos femininos de nobreza e palavras que indicam nacionalidade, como princesa e chinesa, são grafados com:",
        "a": "O sufixo -eza com a letra Z.",
        "b": "O sufixo -esa com a letra S.",
        "c": "O sufixo -eça com cedilha.",
        "d": "O sufixo -eja com a letra J.",
        "e": "O sufixo -echa com CH.",
        "res": "Alternativa (B). Títulos de nobreza e nacionalidades femininas terminam com -esa com S (princesa, duquesa, francesa)."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Na escrita dos verbos no passado (pretérito), qual é a terminação da terceira pessoa do plural?",
        "a": "Terminação -ão com til sonoro.",
        "b": "Terminação -ou com vogal U.",
        "c": "Terminação -am com M final.",
        "d": "Terminação -ar no infinitivo.",
        "e": "Terminação -em com acento agudo.",
        "res": "Alternativa (C). No passado, os verbos na terceira pessoa do plural terminam em -am átono (ex: eles estudaram ontem)."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Para indicar ações que acontecerão amanhã ou na próxima semana (futuro do presente), qual terminação os verbos recebem na terceira pessoa do plural?",
        "a": "Terminação -am com M final.",
        "b": "Terminação -ia com hiato.",
        "c": "Terminação -ava com a letra V.",
        "d": "Terminação -ão com til forte.",
        "e": "Terminação -em sem acento.",
        "res": "Alternativa (D). No futuro do presente, a terceira pessoa do plural termina em -ão tônico (ex: eles estudarão amanhã)."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Ao comparar pato e bato, notamos que a troca da letra P pela letra B mudou o sentido. Isso acontece porque:",
        "a": "As duas letras são vogais abertas.",
        "b": "O desenho das duas letras é igual.",
        "c": "P e B são dígrafos da nossa língua.",
        "d": "As duas palavras não existem no idioma.",
        "e": "P e B representam fonemas diferentes.",
        "res": "Alternativa (E). P e B são fonemas consonantais distintos; a troca de um fonema por outro altera o significado da palavra."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Em uma frase, lemos: 'A viagem da turma foi alegre. Espero que todos viajem bem.' Por que a grafia mudou?",
        "a": "'Viagem' é substantivo feminino com G, e 'viajem' é forma do verbo viajar com J.",
        "b": "'Viagem' está no plural e 'viajem' está no singular.",
        "c": "O autor errou a escrita da segunda palavra no texto.",
        "d": "Palavras com a letra G não podem ser usadas em frases.",
        "e": "'Viajem' é um adjetivo e 'viagem' é uma interjeição.",
        "res": "Alternativa (A). 'Viagem' com G é substantivo comum; 'viajem' com J é conjugação do verbo viajar (presente do subjuntivo)."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Observe as palavras honra e genro. Por qual motivo elas são escritas com apenas uma letra R e não com RR?",
        "a": "Porque estão no final das frases de exemplo.",
        "b": "Porque o R vem logo após consoante de sílaba anterior.",
        "c": "Porque a letra R ali tem som fraco de pera.",
        "d": "Porque essas palavras vieram da língua francesa.",
        "e": "Porque a letra N foi apagada antes de imprimir.",
        "res": "Alternativa (B). Após consoante da sílaba anterior (como n, s ou l), o som vibrante forte é grafado com um único R."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Nas palavras peixe, caixa e ameixa, qual regra fonética e ortográfica explica o emprego da letra X?",
        "a": "Aparecem sempre no início de frases interrogativas.",
        "b": "Derivam diretamente de palavras indígenas com CH.",
        "c": "O som /ʃ/ é grafado com X logo após ditongo decrescente.",
        "d": "Terminam invariavelmente pela letra A maiúscula.",
        "e": "São substantivos próprios com duas sílabas.",
        "res": "Alternativa (C). Após ditongo decrescente (duas vogais na mesma sílaba, como ei e ai), o som /ʃ/ é grafado com X."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "As palavras enxada, enxame e enxugar são grafadas com X. Qual é a regra ortográfica que justifica essa escolha?",
        "a": "A letra X é obrigatória antes da consoante M.",
        "b": "Essas palavras são verbos no tempo pretérito.",
        "c": "O som de CH nunca pode aparecer no português.",
        "d": "Usa-se X após a sílaba inicial 'en-' em palavras primitivas.",
        "e": "São nomes de animais aquáticos do litoral.",
        "res": "Alternativa (D). Emprega-se a letra X após a sílaba inicial 'en-', desde que a palavra não derive de raiz com CH."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Apesar de começarem com 'en-', encher e encharcar são escritas com CH. Por que essa exceção acontece?",
        "a": "Porque o autor escolheu mudar a regra no verso.",
        "b": "Porque não existem palavras com X no dicionário.",
        "c": "Porque são palavras oxítonas com acento agudo.",
        "d": "Porque a letra X não se une com a vogal E.",
        "e": "Porque derivam de cheio e charco, que já têm CH.",
        "res": "Alternativa (E). Palavras derivadas preservam a grafia da raiz primitiva (cheio -> encher; charco -> encharcar)."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Ao analisar palavras iniciadas pela sílaba 'me-', como mexer e mexilhão, qual convenção ortográfica aplicamos?",
        "a": "Emprega-se a letra X após a sílaba inicial 'me-'.",
        "b": "Deve-se dobrar o dígrafo CH após a letra E.",
        "c": "Usa-se a letra J no lugar da letra X.",
        "d": "A letra M exige sempre dígrafo SS a seguir.",
        "e": "Substitui-se a letra X pela letra Z sonora.",
        "res": "Alternativa (A). Emprega-se a letra X após a sílaba inicial 'me-' (ex: mexer, mexilhão), com exceção de mecha de cabelo."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Como se explica a escrita dos verbos pesquisar (de pesquisa) e avisar (de aviso) com a letra S?",
        "a": "O sufixo verbal -izar com Z é proibido no Brasil.",
        "b": "O radical da palavra primitiva já possui a letra S.",
        "c": "Esses verbos indicam ações que ocorrem no futuro.",
        "d": "A letra S foi escolhida para soar como fonema /k/.",
        "e": "São verbos irregulares da terceira conjugação.",
        "res": "Alternativa (B). Quando a palavra primitiva já tem S no radical, o verbo derivado preserva a letra S (pesquisa -> pesquisar)."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Por que os verbos canalizar (de canal) e modernizar (de moderno) são grafados com a letra Z?",
        "a": "Porque as palavras primitivas tinham a letra S oculta.",
        "b": "Porque são formas verbais no modo imperativo.",
        "c": "Porque a palavra primitiva não tem S e ganha o sufixo -izar.",
        "d": "Porque a letra Z é obrigatória após qualquer vogal.",
        "e": "Porque expressam sentimentos de tristeza profunda.",
        "res": "Alternativa (C). Quando a base não tem S no radical, forma-se o verbo adicionando o sufixo derivacional -izar com Z."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Qual alternativa apresenta a justificativa correta para a grafia de riqueza e limpeza com a letra Z?",
        "a": "Derivam de substantivos masculinos com som de S.",
        "b": "São palavras oxítonas terminadas em vogal aberta.",
        "c": "Possuem ditongo decrescente na primeira sílaba.",
        "d": "São substantivos abstratos derivados de adjetivos com -eza.",
        "e": "Designam títulos de nobreza da realeza europeia.",
        "res": "Alternativa (D). Riqueza (de rico) e limpeza (de limpo) são substantivos abstratos derivados de adjetivos, recebendo -eza com Z."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "As palavras duquesa e baronesa indicam títulos nobres femininos. Por isso, são grafadas com:",
        "a": "A terminação -eza com a letra Z.",
        "b": "A terminação -eça com cedilha.",
        "c": "A terminação -eja com a letra J.",
        "d": "O dígrafo SS dobrado no meio.",
        "e": "A terminação -esa com a letra S.",
        "res": "Alternativa (E). Títulos de nobreza femininos recebem o sufixo -esa com S (duque -> duquesa; barão -> baronesa)."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que não podemos colocar cedilha nas palavras doce, cinema e tecido?",
        "a": "Porque diante de E e I a própria letra C já soa como /s/.",
        "b": "Porque a cedilha só pode ser colocada em verbos.",
        "c": "Porque são palavras de origem exclusivamente tupi.",
        "d": "Porque a letra C perde o som quando está no meio.",
        "e": "Porque o dicionário proíbe vogais após a letra C.",
        "res": "Alternativa (A). Diante de E e I, a letra C já tem som de /s/. A cedilha só é usada antes de A, O e U."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Palavras como pajé, canjica, jiló e maracujá são escritas com J. Qual é a justificativa para essa grafia?",
        "a": "Derivam do latim clássico falado em Roma.",
        "b": "São vocábulos de origem indígena (tupi) e africana.",
        "c": "Apresentam ditongo crescente na última sílaba.",
        "d": "São verbos conjugados na primeira pessoa.",
        "e": "Exigem a letra J para soar como som mudo.",
        "res": "Alternativa (B). Palavras de origem tupi, africana ou árabe são consagradas na ortografia com a letra J (pajé, canjica, jiló)."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Vocábulos herdados de línguas indígenas brasileiras, como abacaxi, xavante e xará, apresentam qual regra comum de grafia?",
        "a": "Serem palavras paroxítonas terminadas em R.",
        "b": "Terem sido criadas em programas de computador.",
        "c": "Serem de origem indígena ou africana assimiladas na língua com X.",
        "d": "Apresentarem o prefixo latino 'des-' no início.",
        "e": "Possuírem dígrafo consonantal inseparável.",
        "res": "Alternativa (C). Palavras de origem tupi ou iorubá são grafadas com X (abacaxi, xavante, xará)."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Substantivos como coragem, ferrugem e bagagem recebem a letra G na terminação porque:",
        "a": "A letra J não pode ser escrita antes da vogal E.",
        "b": "São adjetivos que qualificam objetos velhos.",
        "c": "Possuem som vibrante forte na primeira sílaba.",
        "d": "Substantivos terminados em -agem, -igem e -ugem usam G.",
        "e": "Todas rimam obrigatoriamente com palavras em Z.",
        "res": "Alternativa (D). Palavras terminadas em -agem, -igem e -ugem são grafadas com G (ex: coragem, ferrugem, bagagem; exceção: pajem)."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Vocábulos como colégio, relógio e refúgio são grafados com G. Qual é a regra geral para essa terminação?",
        "a": "Palavras com acento gráfico exigem a letra J.",
        "b": "O som /ʒ/ deve ser grafado com X nessas palavras.",
        "c": "A letra G só aparece no final de substantivos próprios.",
        "d": "São palavras oxítonas que terminam em consoante.",
        "e": "Palavras terminadas em -ágio, -égio, -ígio, -ógio, -úgio usam G.",
        "res": "Alternativa (E). Substantivos terminados em -ágio, -égio, -ígio, -ógio e -úgio são sempre grafados com G."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "No mural da escola lemos: 'Os alunos viajaram ontem e voltarão amanhã.' Qual é a diferença temporal observada?",
        "a": "'Viajaram' indica passado (pretérito) e 'voltarão' indica futuro.",
        "b": "As duas formas verbais indicam ações do presente.",
        "c": "'Viajaram' é futuro e 'voltarão' ocorreu na semana passada.",
        "d": "Os dois verbos estão errados segundo a norma culta.",
        "e": "'Voltarão' indica dúvida e 'viajaram' expressa certeza.",
        "res": "Alternativa (A). A terminação -am átona marca o pretérito (passado), enquanto a terminação -ão tônica marca o futuro."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Ao comparar as palavras caro e carro, percebemos que a quantidade de letras R altera o significado. Por quê?",
        "a": "Porque 'caro' é um verbo e 'carro' é um adjetivo pátrio.",
        "b": "Porque um R é som brando e RR é som forte entre vogais.",
        "c": "Porque o dígrafo RR torna a palavra uma pergunta.",
        "d": "Porque 'caro' tem três sílabas e 'carro' tem apenas uma.",
        "e": "Porque a letra O final muda de som em cada palavra.",
        "res": "Alternativa (B). Entre vogais, um R simples representa som brando (caro) e RR representa o som vibrante forte (carro)."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Em asa da ave e assa o bolo, qual é a diferença fonológica e ortográfica entre as duas palavras destacadas?",
        "a": "'Asa' tem som surdo e 'assa' tem som de Z suave.",
        "b": "As duas palavras têm sons iguais e significam a mesma coisa.",
        "c": "'Asa' com S soa como /z/ e 'assa' com SS soa como /s/ surdo.",
        "d": "'Assa' foi escrita com erro de digitação no cartaz.",
        "e": "'Asa' é uma palavra de origem africana e 'assa' é tupi.",
        "res": "Alternativa (C). O S simples entre vogais tem som de /z/ (asa), enquanto o dígrafo SS representa o som de /s/ surdo (assa)."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Ao analisar aviso -> avisar e fértil -> fertilizar, o que determina o uso de S no primeiro e Z no segundo verbo?",
        "a": "O número de letras presentes em cada substantivo.",
        "b": "A ordem alfabética das palavras na página do livro.",
        "c": "A preferência do autor do texto ao escrever o conto.",
        "d": "A presença de S no radical primitivo de aviso e ausência em fértil.",
        "e": "A regra de que verbos longos devem sempre terminar com Z.",
        "res": "Alternativa (D). Se a raiz tem S, o verbo mantém S (aviso -> avisar); se a raiz não tem S, usa-se o sufixo -izar com Z."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "A família das palavras homem, humano e humanidade preserva o H inicial em todas elas. Isso ocorre porque:",
        "a": "O som de H é forte no início de palavras derivadas.",
        "b": "Todas são adjetivos masculinos que rimam entre si.",
        "c": "A letra H indica que a palavra veio do idioma japonês.",
        "d": "O corretor automático exige a letra H para separar sílabas.",
        "e": "A tradição etimológica mantém a raiz histórica latina.",
        "res": "Alternativa (E). A preservação do H etimológico mantém a memória histórica da raiz latina compartilhada pela família de palavras."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "No bilhete do colega estava escrito: 'Fui até a caza do Lucas para pesquizar sobre a feira.' Como corrigir o texto?",
        "a": "Substituir 'caza' por 'casa' e 'pesquizar' por 'pesquisar'.",
        "b": "Manter 'caza' com Z e trocar apenas 'pesquizar' por 'pesquiçar'.",
        "c": "Escrever 'cassa' com SS dobrado e 'pesquisar' com X.",
        "d": "Substituir 'caza' por 'caça' com cedilha e manter 'pesquizar'.",
        "e": "Adicionar a letra H mudo no início de 'casa' e de 'pesquisa'.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A palavra 'casa' tem som de /z/, mas situa-se entre duas vogais, sendo grafada com a letra S simples.\n\n- **Etapa 2:** O verbo 'pesquisar' deriva do substantivo 'pesquisa', cujo radical já possui S, devendo manter essa letra."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Em uma redação, o aluno escreveu: 'Eles comerão todo o lanche ontem no recreio.' Por que há uma incorreção temporal?",
        "a": "Porque o verbo 'comer' não pode ser usado no plural.",
        "b": "Porque 'comerão' indica futuro, mas 'ontem' refere-se ao passado.",
        "c": "Porque o correto seria usar o dígrafo SS no meio do verbo.",
        "d": "Porque faltou colocar o acento agudo na letra E de comer.",
        "e": "Porque 'ontem' exige um verbo terminado em -ão com til.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A palavra 'ontem' situa a ação no pretérito (passado), exigindo a terminação átona paroxítona -am.\n\n- **Etapa 2:** A terminação -ão indica o futuro do presente (ação que ocorrerá amanhã); o correto seria escrever 'comeram'."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Um estudante precisa escrever no mural as palavras derivadas de certo e claro. Quais formas abstratas estão corretas?",
        "a": "Certesa e claresa, ambas grafadas com a letra S.",
        "b": "Certeça e clareça, ambas grafadas com a cedilha.",
        "c": "Certeza e clareza, ambas grafadas com o sufixo -eza (Z).",
        "d": "Certexa e clarexa, ambas grafadas com a letra X.",
        "e": "Certeja e clareja, ambas grafadas com a letra J.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** 'Certo' e 'claro' pertencem à classe gramatical dos adjetivos qualificadores.\n\n- **Etapa 2:** Substantivos abstratos que derivam de adjetivos recebem obrigatoriamente o sufixo -eza com Z (certeza, clareza)."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Ao completar a frase: 'Preparamos uma boa _____ para as férias e esperamos que eles _____ em paz', quais formas usar?",
        "a": "Viajem (com J) no primeiro espaço e viagem (com G) no segundo.",
        "b": "Viajem (com J) em ambos os espaços da oração.",
        "c": "Viagen (com N) no primeiro e viajem (com J) no segundo.",
        "d": "Viagem (com G) no primeiro espaço e viajem (com J) no segundo.",
        "e": "Viagem (com G) em ambos os espaços da oração.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O primeiro espaço é ocupado pelo substantivo feminino 'viagem', antecedido pelo determinante 'boa', grafado com G.\n\n- **Etapa 2:** O segundo espaço requer a forma flexionada do verbo 'viajar' (que eles viajem), que mantém o J de sua raiz."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Em uma lista de compras lemos: peixe, ameixa e feixe. Por que todas essas palavras são escritas com X e não com CH?",
        "a": "Porque todas são de origem indígena de povos da floresta.",
        "b": "Porque não existe a combinação CH no início de sílabas.",
        "c": "Porque são substantivos próprios de cidades brasileiras.",
        "d": "Porque a letra X é mais fácil de desenhar no caderno.",
        "e": "Porque o som /ʃ/ surge imediatamente após um ditongo.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Identificamos os ditongos decrescentes 'ei' em pei-xe, a-mei-xa e fei-xe.\n\n- **Etapa 2:** A regra ortográfica determina que, após ditongos, o som /ʃ/ é grafado obrigatoriamente com a letra X."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Por que a palavra enxada é grafada com X, enquanto a palavra encher é escrita com o dígrafo CH?",
        "a": "'Enxada' segue a regra do prefixo en-, e 'encher' deriva de cheio.",
        "b": "'Encher' é uma palavra nova criada pela internet com CH.",
        "c": "'Enxada' é um verbo e 'encher' é um substantivo comum.",
        "d": "As duas regras são iguais, mas o autor quis variar as letras.",
        "e": "'Enxada' veio do francês e 'encher' veio do espanhol.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A regra geral dita que após a sílaba inicial 'en-' emprega-se X (enxada, enxame).\n\n- **Etapa 2:** Porém, 'encher' provém da raiz primitiva 'cheio', preservando obrigatoriamente o dígrafo CH por derivação."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Três alunas nasceram no Japão, na China e na França. Ao escrevermos suas nacionalidades femininas, como devemos grafar?",
        "a": "Japoneza, chineza e franceza, com a letra Z no sufixo.",
        "b": "Japonesa, chinesa e francesa, com a letra S no sufixo.",
        "c": "Japoneça, chineça e franceça, com a cedilha no final.",
        "d": "Japonexa, chinexa e francexa, com a letra X no meio.",
        "e": "Japoneja, chineja e franceja, com a letra J no sufixo.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** As três palavras indicam origem, procedência ou nacionalidade feminina de países estrangeiros.\n\n- **Etapa 2:** O sufixo que forma adjetivos pátrios e procedências femininas é -esa grafado com S (japonesa, chinesa, francesa)."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Ao criar verbos derivados dos substantivos revisão e organização, qual par de verbos obedece às regras ortográficas?",
        "a": "Revizar (com Z) e organizar (com Z).",
        "b": "Revisar (com S) e organisar (com S).",
        "c": "Revisar (com S) e organizar (com Z).",
        "d": "Reviçar (com Ç) e organiçar (com Ç).",
        "e": "Revixar (com X) e organizal (com L).",
        "res": "Alternativa (C).\n\n- **Etapa 1:** 'Revisão' possui a consoante S em seu radical, devendo manter o S no verbo derivado 'revisar'.\n\n- **Etapa 2:** 'Organização' não possui S em sua base mórfica, recebendo o sufixo derivacional -izar com Z ('organizar')."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Em uma frase lemos genro e carro. Ambas têm o som vibrante forte de R. Por que a primeira usa um R e a segunda usa RR?",
        "a": "Porque 'genro' é paroxítona e 'carro' é oxítona com acento.",
        "b": "Porque 'carro' é uma palavra antiga e 'genro' foi criada agora.",
        "c": "Porque a letra N antes de 'genro' transforma o R em consoante fraca.",
        "d": "'Genro' tem R após consoante e 'carro' tem R entre duas vogais.",
        "e": "Porque não existem palavras na língua portuguesa com dois R.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Em 'carro', o som forte ocorre entre duas vogais (posição intervocálica), exigindo o dígrafo RR.\n\n- **Etapa 2:** Em 'genro', o som forte surge após a consoante N de sílaba anterior, bastando um único R para manter a força."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Ao ler os versos 'A menina erra o caminho / na era dos castelos', como se explica a diferença de significado entre erra e era?",
        "a": "'Erra' é um substantivo de tempo e 'era' é uma forma verbal no presente.",
        "b": "As duas palavras têm o mesmo significado e o autor apenas repetiu.",
        "c": "'Era' tem dígrafo forte e 'erra' tem som brando de arame.",
        "d": "'Erra' está no tempo futuro e 'era' indica uma dúvida passageira.",
        "e": "'Erra' tem RR forte (do verbo errar) e 'era' tem R brando (tempo/época).",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A forma 'erra' possui o dígrafo RR com som vibrante forte, indicando flexão do verbo errar (cometer engano).\n\n- **Etapa 2:** A forma 'era' possui um único R brando intervocálico, funcionando como substantivo temporal (época histórica)."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Em um cartaz escolar estava escrito: 'O çineasta filmou a çidade antiga.' Qual é a correção e a justificativa necessária?",
        "a": "Escrever cineasta e cidade, pois C antes de E e I não leva cedilha.",
        "b": "Trocar a letra C pela letra S dobrada em ambas as palavras.",
        "c": "Manter a cedilha e trocar a primeira vogal por uma letra U.",
        "d": "Escrever sineasta com S e manter çidade com cedilha.",
        "e": "Colocar acento circunflexo na letra I de ambas as palavras.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A letra C antecedendo as vogais E e I já representa por natureza fonética o som de /s/.\n\n- **Etapa 2:** O emprego de cedilha antes de E e I é um erro gráfico grave; a forma correta é 'cineasta' e 'cidade'."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "No laboratório de ciências, os alunos anotaram oxigênio e enxofre. Qual é a justificativa para a presença da letra X?",
        "a": "As duas palavras são verbos de ligação no presente.",
        "b": "São termos científicos consagrados pela tradição etimológica com X.",
        "c": "Foram inventadas ontem para substituir nomes em CH.",
        "d": "Terminam com a letra O sem acentuação gráfica.",
        "e": "Possuem o prefixo grego 'des-' escondido na raiz.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Na nomenclatura científica e técnica da química, vocábulos como 'oxigênio' e 'enxofre' derivam do grego e latim.\n\n- **Etapa 2:** Nesses casos de base etimológica estável, a fixação visual da letra X é preservada por convenção da comunidade científica."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Ao preparar uma receita, Marina hesitou entre tigela e jiló. Por que essas palavras usam letras diferentes para o som /ʒ/?",
        "a": "Porque 'jiló' é paroxítona e 'tigela' é oxítona acentuada.",
        "b": "Porque 'tigela' é um verbo e 'jiló' é um pronome pessoal.",
        "c": "Porque a concorrência entre G e J decorre da etimologia histórica.",
        "d": "Porque a letra G não pode ser usada em nomes de vegetais.",
        "e": "Porque uma das duas palavras está errada no dicionário.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Diante de E e I, tanto G quanto J concorrem para representar o mesmo fonema fricativo palatal /ʒ/.\n\n- **Etapa 2:** Por ser uma irregularidade ortográfica sem regra contextual única, a grafia é guiada pela etimologia (tigela do latim; jiló de origem africana)."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Analise o aviso: 'Desejamos uma ótima _____ a todos e esperamos que vocês _____ com calma.' Quais palavras completam o texto?",
        "a": "Viajem (com J) e viagem (com G).",
        "b": "Viajen (com N) e viajem (com J).",
        "c": "Viagem (com G) e viagem (com G).",
        "d": "Viagem (com G) e viajem (com J).",
        "e": "Viajem (com J) e viajem (com J).",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A primeira lacuna exige o substantivo comum 'viagem' (com G), determinado pelo adjetivo 'ótima'.\n\n- **Etapa 2:** A segunda lacuna é o predicado da oração 'vocês viajem' (forma do verbo viajar, com J, no presente do subjuntivo)."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Em um texto sobre amizade surgiram afetuoso e corajoso. Qual é a regra gramatical para a terminação desses adjetivos?",
        "a": "Adjetivos com mais de três sílabas terminam com Z.",
        "b": "Derivam de verbos de ação que terminam em -oço.",
        "c": "São palavras oxítonas que exigem o dígrafo SS.",
        "d": "A letra S foi usada para evitar o acento circunflexo.",
        "e": "Formam-se de substantivos com o sufixo adjetival -oso (S).",
        "res": "Alternativa (E).\n\n- **Etapa 1:** As palavras derivam dos substantivos 'afeto' e 'coragem' para indicar abundância de uma qualidade.\n\n- **Etapa 2:** O sufixo formador de adjetivos a partir de nomes é sempre grafado com a letra S (-oso/-osa: afetuoso, corajoso)."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Ao analisar marquesa e gentileza, por qual motivo a primeira termina com -esa (S) e a segunda com -eza (Z)?",
        "a": "'Marquesa' é título nobre feminino e 'gentileza' é substantivo de adjetivo.",
        "b": "'Gentileza' é um título de nobreza e 'marquesa' é um adjetivo comum.",
        "c": "As duas palavras pertencem à mesma classe e o autor quis variar.",
        "d": "'Marquesa' veio do latim e 'gentileza' veio da língua tupi.",
        "e": "'Gentileza' é oxítona e 'marquesa' é uma palavra proparoxítona.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** 'Marquesa' é o feminino do título 'marquês', devendo receber a terminação nobre -esa com S.\n\n- **Etapa 2:** 'Gentileza' deriva do adjetivo 'gentil', formando substantivo abstrato que exige o sufixo -eza com Z."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Em um livro de história encontramos as palavras história e herói. O que justifica a presença da letra H no início?",
        "a": "O som forte de consoante aspirada presente na fala diária.",
        "b": "A conservação etimológica herdada das raízes gregas e latinas.",
        "c": "A separação obrigatória entre o artigo e o substantivo.",
        "d": "A presença de uma vogal tônica logo após a letra H.",
        "e": "Uma regra moderna criada para enriquecer a pontuação.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Na pronúncia do português brasileiro moderno, o H inicial é uma letra mudo-fonética (sem valor acústico).\n\n- **Etapa 2:** A sua permanência na escrita é um critério etimológico, preservando a identidade visual das raízes históricas (historia, heros)."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Ao analisar corpo, copo, quero e quilo, como o sistema ortográfico representa o som /k/ diante de diferentes vogais?",
        "a": "Usa-se sempre a letra K em qualquer posição da palavra.",
        "b": "Usa-se QU antes de A e O, e usa-se C antes de E e I.",
        "c": "Usa-se C antes de A, O e U; usa-se o dígrafo QU antes de E e I.",
        "d": "Usa-se Ç com cedilha em todas as palavras com som de /k/.",
        "e": "Usa-se a letra G dobrada para representar o fonema /k/.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Diante das vogais posteriores e central (A, O, U), o som /k/ é representado pela letra C (copo, corpo, curto).\n\n- **Etapa 2:** Para manter esse mesmo som oclusivo diante de E e I, o código ortográfico exige o dígrafo QU (quero, quilo)."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Em uma notícia sobre o festival: 'Ontem os alunos cantaram no palco e amanhã dançarão.' O que justifica -am e -ão?",
        "a": "'Cantaram' está no futuro e 'dançarão' indica uma ação de ontem.",
        "b": "As duas formas verbais indicam ações habituais do presente.",
        "c": "O uso de -am decorre do som agudo e -ão decorre de uma dúvida.",
        "d": "A terminação -am marca o pretérito perfeito e -ão marca o futuro.",
        "e": "São formas verbais no modo subjuntivo que rimam na frase.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A forma paroxítona átona 'cantaram' (-am) vincula-se ao advérbio temporal 'ontem', indicando fato pretérito já concluído.\n\n- **Etapa 2:** A forma oxítona tônica 'dançarão' (-ão) vincula-se ao advérbio 'amanhã', caracterizando o futuro do presente."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Considere: 1. Adjetivo gera substantivo abstrato. 2. Palavra com S gera verbo. Quais terminações ortográficas correspondem?",
        "a": "1. Sufixo -esa (com S) e 2. Sufixo -izar (com Z).",
        "b": "1. Sufixo -eça (com Ç) e 2. Sufixo -isar (com S).",
        "c": "1. Sufixo -eja (com J) e 2. Sufixo -izar (com Z).",
        "d": "1. Sufixo -eza (com Z) e 2. Sufixo -izar (com Z).",
        "e": "1. Sufixo -eza (com Z) e 2. Sufixo -isar (com S).",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Substantivos abstratos originados de adjetivos recebem o sufixo -eza com Z (belo -> beleza; triste -> tristeza).\n\n- **Etapa 2:** Verbos derivados de termos primitivos cujo radical já contém a letra S mantêm esse S com a terminação -isar (aviso -> avisar; pesquisa -> pesquisar)."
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
lines.append('objeto_de_conhecimento: "Sistema de Escrita Alfabética, Regularidades Fonema-Grafema e Ortografia"')
lines.append('ebook_fonte: "ef05lp01-ortografia.md"')
lines.append('habilidades: "EF35LP12, EF35LP13, EF05LP01"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Sistema de Escrita", "Fonema e Grafema", "Dígrafos", "Regularidades Ortográficas", "Irregularidades", "Morfologia", "Sufixos"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Gramática Normativa da Língua Portuguesa (Rocha Lima); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Moderna Gramática Portuguesa (Evanildo Bechara); Dicionário Houaiss da Língua Portuguesa."')
lines.append("---\n")

lines.append("# Exercícios: Sistema de Escrita Alfabética, Regularidades Fonema-Grafema e Ortografia\n")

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
lines.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017.")
lines.append("- HOUAISS, Antônio; VILLAR, Mauro de Salles. Dicionário Houaiss da Língua Portuguesa. Rio de Janeiro: Objetiva, 2009.")
lines.append("- ROCHA LIMA, Carlos Henrique da. Gramática Normativa da Língua Portuguesa. 53. ed. Rio de Janeiro: José Olympio, 2016.")

md_content = "\n".join(lines)

# Salva no arquivo temporário
with open(TEMP_FILE, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"--> Arquivo rascunho salvo em: {TEMP_FILE}")
print("--> Acionando validador_educamob.py contra o destino final...")

res = subprocess.run(["python", VALIDATOR, TEMP_FILE, DEST_FILE], capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print("STDERR:", res.stderr)

if res.returncode == 0:
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 01 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)
