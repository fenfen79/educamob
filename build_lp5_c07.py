# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 07: Coesão Textual: Substituições e Articuladores de Sentido
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
Linguagem simples, direta e adequada aos 10 anos (5º Ano EF1).
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-07-coesao-articuladores-anaforicos\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp27-coesao-articuladores-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "coesao-textual-substituicoes-articuladores"
HAB = "EF05LP27"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "A palavra 'texto' vem do latim e significa 'tecido'. Na escrita, o que faz as frases ficarem bem ligadas como os fios de um tecido?",
        "a": "A coesão e a coerência textual.",
        "b": "O tamanho grande das letras no caderno.",
        "c": "A repetição da mesma palavra em todas as linhas.",
        "d": "O uso exclusivo de frases sem nenhum verbo.",
        "e": "A ausência total de sinais de pontuação.",
        "res": "Alternativa (A). Um texto bem construído funciona como um tecido em que as ideias fazem sentido (coerência) e as palavras se ligam (coesão)."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando as ideias de um texto fazem sentido entre si, sem contradições nem absurdos lógicos, dizemos que o texto tem:",
        "a": "Apenas letras maiúsculas.",
        "b": "Coerência textual.",
        "c": "Falta de assunto.",
        "d": "Excesso de gírias.",
        "e": "Rimas poéticas.",
        "res": "Alternativa (B). A coerência é a lógica interna do texto, garantindo que as ideias combinem entre si e façam sentido para o leitor."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "O uso de pronomes, sinônimos e palavras de ligação para costurar uma frase à outra na superfície do texto chama-se:",
        "a": "Separação de sílabas.",
        "b": "Ordem alfabética.",
        "c": "Coesão textual.",
        "d": "Abreviatura de nomes.",
        "e": "Margem do parágrafo.",
        "res": "Alternativa (C). A coesão textual é a ligação visível entre palavras, frases e parágrafos por meio de pronomes, sinônimos e conectivos."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Em 'O cientista terminou a pesquisa. Ele dedicou dez anos ao estudo', a palavra 'Ele' foi usada para:",
        "a": "Mudar de assunto e falar de um jogador.",
        "b": "Fazer uma pergunta direta ao leitor.",
        "c": "Indicar o lugar onde fica o laboratório.",
        "d": "Retomar 'o cientista' sem precisar repetir o mesmo nome.",
        "e": "Negar que a pesquisa tenha terminado.",
        "res": "Alternativa (D). O pronome pessoal 'Ele' retoma o substantivo 'cientista' já citado antes, evitando a repetição cansativa da palavra."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Na frase 'Mariana e Pedro organizaram a feira. Eles convidaram toda a escola', qual palavra substitui 'Mariana e Pedro'?",
        "a": "Escola.",
        "b": "Feira.",
        "c": "Toda.",
        "d": "Convidaram.",
        "e": "Eles.",
        "res": "Alternativa (E). O pronome pessoal 'Eles' substitui os dois nomes citados na primeira frase ('Mariana e Pedro')."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "No trecho 'O incêndio atingiu a mata, mas os bombeiros apagaram o fogo rápido', a palavra 'fogo' evita repetir 'incêndio' por ser um:",
        "a": "Sinônimo (palavra de sentido parecido).",
        "b": "Antônimo (palavra de sentido contrário).",
        "c": "Verbo no tempo futuro.",
        "d": "Sinal de pontuação.",
        "e": "Conectivo de oposição.",
        "res": "Alternativa (A). Trocar 'incêndio' por 'fogo' é uma substituição por sinônimo, mantendo o mesmo assunto com vocabulário variado."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Palavras de sentido mais amplo e geral, como 'animal', 'veículo' e 'planta', que englobam seres específicos, são chamadas de:",
        "a": "Advérbios de dúvida.",
        "b": "Hiperônimos.",
        "c": "Interjeições de dor.",
        "d": "Frases nominais.",
        "e": "Reticências.",
        "res": "Alternativa (B). Hiperônimo é a palavra de sentido geral (como 'animal' ou 'veículo') que abrange vários termos mais específicos."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Palavras de sentido bem específico, como 'onça', 'bicicleta' e 'orquídea', dentro de um grupo maior, recebem o nome de:",
        "a": "Conjunções de tempo.",
        "b": "Hiperônimos gerais.",
        "c": "Hipônimos.",
        "d": "Pronomes pessoais.",
        "e": "Pontos finais.",
        "res": "Alternativa (C). Hipônimo é a palavra de significado mais específico ('onça' é hipônimo de 'felino' e de 'animal')."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Em 'Os atletas treinaram de manhã e conquistaram a medalha à tarde', o termo 'eles' não precisou ser escrito antes de 'conquistaram'. Essa omissão chama-se:",
        "a": "Repetição por eco.",
        "b": "Erro de ortografia.",
        "c": "Pergunta indireta.",
        "d": "Elipse.",
        "e": "Ironia com aspas.",
        "res": "Alternativa (D). A elipse ocorre quando deixamos de escrever uma palavra que o leitor consegue identificar facilmente pelo contexto."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Na frase 'Assim que a chuva parou, as crianças foram brincar no pátio', a expressão 'Assim que' indica uma relação de:",
        "a": "Oposição de ideias.",
        "b": "Lugar distante.",
        "c": "Comparação entre objetos.",
        "d": "Negação total.",
        "e": "Tempo.",
        "res": "Alternativa (E). Os conectivos 'assim que', 'quando' e 'depois que' indicam o momento ou tempo em que o fato aconteceu."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Em 'Não fomos ao passeio de bicicleta porque a tempestade molhou a pista', a palavra 'porque' introduz o:",
        "a": "Motivo ou causa de não termos ido ao passeio.",
        "b": "Lugar onde as bicicletas estavam guardadas.",
        "c": "Nome próprio do organizador do passeio.",
        "d": "Modo alegre como as crianças pedalaram.",
        "e": "Tempo futuro do próximo fim de semana.",
        "res": "Alternativa (A). O conectivo 'porque' explica a causa ou o motivo pelo qual o passeio não aconteceu."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Leia: 'Eles treinaram bastante, porém não venceram o jogo'. A palavra 'porém' expressa ideia de:",
        "a": "Soma de duas vitórias iguais.",
        "b": "Oposição ou quebra de expectativa.",
        "c": "Explicação do horário do treino.",
        "d": "Comparação entre dois esportes.",
        "e": "Lugar onde fica a quadra.",
        "res": "Alternativa (B). Conectivos como 'mas', 'porém' e 'contudo' indicam oposição ou contraste em relação ao que se esperava antes."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Em 'O solo da fazenda é muito fértil; portanto, a colheita será ótima', a palavra 'portanto' indica:",
        "a": "Dúvida sobre a qualidade da terra.",
        "b": "Tempo passado há muitos séculos.",
        "c": "Conclusão ou resultado lógico.",
        "d": "Oposição contra o trabalho no campo.",
        "e": "Substituição de um nome de animal.",
        "res": "Alternativa (C). 'Portanto', 'por isso' e 'logo' são conectivos que introduzem uma conclusão ou consequência lógica."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Na frase 'O jovem nadador deslizava pela água como um peixe veloz', a palavra 'como' estabelece uma relação de:",
        "a": "Causa de um acidente.",
        "b": "Negação da velocidade.",
        "c": "Conclusão do campeonato.",
        "d": "Comparação.",
        "e": "Oposição de horários.",
        "res": "Alternativa (D). O conectivo 'como' (assim como, tal qual) aproxima dois elementos para fazer uma comparação entre eles."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Em 'A escola reformou a biblioteca e também comprou novos computadores', a expressão 'e também' indica:",
        "a": "Contraste entre duas ideias opostas.",
        "b": "Motivo pelo qual a biblioteca fechou.",
        "c": "Dúvida sobre a compra dos aparelhos.",
        "d": "Tempo em que a aula começou.",
        "e": "Adição ou soma de informações.",
        "res": "Alternativa (E). Os articuladores 'e', 'também' e 'além disso' servem para somar ou adicionar novas informações ao texto."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Qual palavra geral (hiperônimo) pode substituir 'caravela' na frase seguinte sem repetir o mesmo termo?",
        "a": "Embarcação.",
        "b": "Automóvel.",
        "c": "Edifício.",
        "d": "Mamífero.",
        "e": "Ferramenta.",
        "res": "Alternativa (A). 'Embarcação' (ou 'navio') é o hiperônimo adequado para retomar a palavra específica 'caravela'."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Observe: 'O aviso urgente era este: todos devem sair da praia agora'. O pronome 'este' aponta para uma informação que:",
        "a": "Ficou escondida no capítulo anterior do livro.",
        "b": "Vai ser dita logo adiante, depois dos dois-pontos.",
        "c": "Nunca será revelada ao leitor da mensagem.",
        "d": "Indica apenas o nome de um animal marinho.",
        "e": "Nega a existência de perigo no mar.",
        "res": "Alternativa (B). O pronome demonstrativo 'este' anuncia e antecipa a informação que vem explicada logo após os dois-pontos."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Em 'O veterinário cuidou da onça-pintada. O felino logo melhorou', a palavra 'felino' retoma:",
        "a": "O veterinário.",
        "b": "O hospital.",
        "c": "A onça-pintada.",
        "d": "O remédio usado.",
        "e": "A floresta inteira.",
        "res": "Alternativa (C). O hiperônimo 'felino' refere-se diretamente à 'onça-pintada' citada na frase anterior."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Para ligar duas ideias opostas na frase 'Estudei bastante para a prova, _____ fiquei nervoso na hora', usamos o conectivo:",
        "a": "Portanto.",
        "b": "Porque.",
        "c": "Quando.",
        "d": "Mas.",
        "e": "Como.",
        "res": "Alternativa (D). Como há uma quebra de expectativa entre estudar bastante e ficar nervoso, usa-se o conectivo de oposição 'mas' (ou 'porém')."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Qual conectivo pode substituir 'porque' mantendo o mesmo sentido de causa em 'Fiquei em casa porque choveu forte'?",
        "a": "Porém.",
        "b": "Contudo.",
        "c": "Todavia.",
        "d": "Enquanto.",
        "e": "Já que.",
        "res": "Alternativa (E). As expressões 'já que', 'pois' e 'visto que' também indicam causa ou motivo, equivalendo a 'porque'."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Leia: 'A prefeitura reflorestou as margens do rio. Esse reflorestamento evitou enchentes'. Como o verbo 'reflorestou' foi retomado?",
        "a": "Pela transformação do verbo no substantivo 'reflorestamento' (nominalização).",
        "b": "Pelo uso de um pronome pessoal de primeira pessoa do singular.",
        "c": "Pela repetição idêntica do mesmo verbo no tempo passado.",
        "d": "Pelo apagamento total da ideia da primeira frase.",
        "e": "Pela troca do verbo por um ponto de interrogação.",
        "res": "Alternativa (A). Transformar uma ação verbal ('reflorestou') em um substantivo derivado ('reflorestamento') é um ótimo recurso de coesão chamado nominalização."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Por que a frase 'Lucas falou com Pedro que ele ia viajar amanhã' apresenta um problema de coesão?",
        "a": "Porque faltou repetir a palavra viajar três vezes na frase.",
        "b": "Porque o pronome 'ele' gera dúvida, não deixando claro se quem vai viajar é Lucas ou Pedro.",
        "c": "Porque nomes de meninos não podem aparecer juntos no mesmo período.",
        "d": "Porque o verbo 'viajar' só aceita pronomes femininos no plural.",
        "e": "Porque a palavra 'amanhã' impede o uso da preposição 'com'.",
        "res": "Alternativa (B). Quando há dois nomes masculinos antes, o pronome 'ele' fica ambíguo (duplo sentido), deixando o leitor sem saber a quem se refere."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Um aluno escreveu: 'Aí o menino correu, aí a mãe chamou, aí eles saíram'. Como melhorar esse trecho na escrita?",
        "a": "Trocando todos os 'aí' por 'tipo assim' em cada frase.",
        "b": "Apagando todos os verbos e deixando apenas a palavra 'aí'.",
        "c": "Substituindo o vício da fala 'aí' por conectivos de tempo variados, como 'em seguida', 'logo após' e 'finalmente'.",
        "d": "Repetindo a palavra 'menino' cinco vezes no lugar de 'aí'.",
        "e": "Colocando pontos de exclamação depois de cada palavra 'aí'.",
        "res": "Alternativa (C). Na escrita, devemos substituir repetições da fala informal ('aí', 'daí') por marcadores temporais claros ('em seguida', 'logo após')."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "De acordo com a gramática, por que o uso de 'onde' está incorreto em 'Na reunião onde decidimos as regras da gincana'?",
        "a": "Porque a palavra 'onde' só pode ser usada no final de perguntas.",
        "b": "Porque 'reunião' é uma palavra feminina e exige 'aonde' com crase.",
        "c": "Porque 'onde' indica tempo passado e 'reunião' indica futuro.",
        "d": "Porque 'onde' só deve ser usado para lugares físicos reais, e 'reunião' é um evento (o certo é 'na qual' ou 'em que').",
        "e": "Porque antes do verbo 'decidimos' é proibido usar qualquer conectivo.",
        "res": "Alternativa (D). O pronome 'onde' refere-se apenas a lugares físicos (ex: 'a casa onde moro'); para situações ou eventos, usa-se 'em que' ou 'na qual'."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Compare: 1. 'O projeto é caro, mas é importante.' e 2. 'O projeto é importante, mas é caro.' Qual ideia ganha mais força em cada frase?",
        "a": "Nas duas frases o autor defende que o projeto deve ser cancelado na hora.",
        "b": "Na frase 1 destaca-se o preço alto; na frase 2 destaca-se a importância.",
        "c": "O conectivo 'mas' anula todas as palavras que vêm depois dele.",
        "d": "Ambas as frases expressam apenas uma relação de tempo cronológico.",
        "e": "A ideia que vem depois do 'mas' ganha mais peso: a frase 1 destaca que é importante, e a 2 destaca o obstáculo de ser caro.",
        "res": "Alternativa (E). Nos conectivos de oposição ('mas', 'porém'), o argumento colocado depois do conectivo recebe a ênfase principal de quem fala."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Diferencie os conectivos em: I. 'O motorista freou porque o sinal fechou.' e II. 'O sinal fechou; portanto, o motorista freou.'",
        "a": "Na frase I, 'porque' indica a causa (motivo); na frase II, 'portanto' indica a conclusão (resultado).",
        "b": "Na frase I, 'porque' indica oposição; na frase II, 'portanto' indica lugar.",
        "c": "Em ambas as frases os conectivos indicam comparação entre carros.",
        "d": "Na frase I, 'porque' indica conclusão; na frase II, 'portanto' indica dúvida.",
        "e": "Nenhum dos dois conectivos estabelece relação lógica entre o sinal e o freio.",
        "res": "Alternativa (A). O sinal fechado é a causa introduzida por 'porque' (I), enquanto a freada do motorista é a conclusão lógica introduzida por 'portanto' (II)."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Observe a sequência: 'A rosa perfumava o jardim. Aquela flor encantava os visitantes, pois era a planta mais cuidada da casa'. As palavras 'rosa -> flor -> planta' mostram:",
        "a": "Uma lista de palavras com sentidos totalmente opostos (antônimos).",
        "b": "Uma escala do termo mais específico (hipônimo: rosa) para termos mais gerais (hiperônimos: flor e planta).",
        "c": "Um erro de repetição que deixa o texto cansativo e sem sentido.",
        "d": "O uso exclusivo de verbos no tempo futuro para criar suspense.",
        "e": "Uma troca de assunto da botânica para a mecânica de carros.",
        "res": "Alternativa (B). O autor partiu do termo específico ('rosa') e usou termos cada vez mais abrangentes ('flor' e 'planta') para manter a coesão sem repetir palavras."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Em 'O cachorro latiu no portão, correu pelo quintal e bebeu água', como a coesão evitou repetir 'o cachorro' três vezes?",
        "a": "Trocando a palavra cachorro pelo pronome 'nós' antes de cada verbo.",
        "b": "Mudando o sujeito para três animais diferentes ao longo da frase.",
        "c": "Usando a elipse (omissão de 'o cachorro' antes de 'correu' e 'bebeu') e ligando a última ação com 'e'.",
        "d": "Colocando pontos de interrogação depois de cada verbo da frase.",
        "e": "Transformando os verbos 'correu' e 'bebeu' em substantivos próprios.",
        "res": "Alternativa (C). Como o sujeito é o mesmo para as três ações, a omissão elegante ('elipse') evita repetir 'o cachorro' e deixa a leitura ágil."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Na frase 'Como estava chovendo muito, a partida de futebol foi adiada', a palavra 'Como' no início da frase tem o mesmo sentido de:",
        "a": "Porém (oposição).",
        "b": "Portanto (conclusão).",
        "c": "Talvez (dúvida).",
        "d": "Já que / Porque (causa).",
        "e": "Onde (lugar físico).",
        "res": "Alternativa (D). Quando aparece no início do período introduzindo o motivo de algo, o conectivo 'como' tem valor causal e equivale a 'já que' ou 'porque'."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Agora observe: 'O aluno montou a maquete exatamente como o professor ensinou'. Nesse caso, a palavra 'como' indica:",
        "a": "Causa de um problema escolar.",
        "b": "Oposição às regras da turma.",
        "c": "Tempo em que a aula terminou.",
        "d": "Lugar onde a maquete foi guardada.",
        "e": "Comparação ou conformidade com o modo ensinado pelo professor.",
        "res": "Alternativa (E). Aqui, 'como' mostra que a montagem seguiu o mesmo modelo ou maneira orientada pelo professor (comparação/conformidade)."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Qual problema ocorre no trecho: 'Choveu muito ontem. Não fui ao treino. O técnico ficou preocupado. Eu avisei por mensagem'?",
        "a": "Faltam conectivos para ligar as frases curtas e mostrar a relação de causa, consequência e oposição entre os fatos.",
        "b": "Há excesso de pronomes possessivos repetidos na mesma linha.",
        "c": "As frases são nominais e não possuem nenhum verbo conjugado.",
        "d": "O texto apresenta contradição lógica porque ninguém treina em dias de sol.",
        "e": "Todas as palavras pertencem à linguagem da matemática.",
        "res": "Alternativa (A). Frases soltas sem conectivos obrigam o leitor a adivinhar as conexões; o uso de 'por isso', 'mas' e 'porque' daria fluidez ao relato."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Em 'As abelhas polinizam as flores. Esse processo natural garante a produção de frutos', a expressão 'Esse processo natural' retoma:",
        "a": "Apenas a palavra isolada 'frutos'.",
        "b": "Toda a ideia anterior da polinização das flores feita pelas abelhas.",
        "c": "Um fato que ainda vai ser contado no próximo livro.",
        "d": "O nome científico dos agricultores da região.",
        "e": "Uma opinião contrária à preservação dos insetos.",
        "res": "Alternativa (B). Expressões resumitivas ('esse processo', 'essa atitude', 'esse fato') servem para retomar e resumir toda uma ação explicada na frase anterior."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Qual alternativa usa corretamente o pronome 'onde' de acordo com a norma culta?",
        "a": "Li o livro onde o autor fala sobre os planetas.",
        "b": "Lembro-me daquele domingo onde fomos ao cinema.",
        "c": "Visitamos a pequena cidade onde meu avô nasceu.",
        "d": "Tivemos uma conversa onde todos deram boas ideias.",
        "e": "Foi um momento feliz onde a turma comemorou a vitória.",
        "res": "Alternativa (C). 'A pequena cidade' é um lugar físico e geográfico real, sendo o único caso em que o uso de 'onde' está perfeito."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Na frase 'O menino queria tomar sorvete, _____ estava com dor de garganta', qual grupo de conectivos preenche a lacuna com o mesmo sentido?",
        "a": "Portanto, logo, por isso.",
        "b": "Porque, já que, visto que.",
        "c": "Quando, enquanto, assim que.",
        "d": "Mas, porém, contudo, no entanto.",
        "e": "E, além disso, também.",
        "res": "Alternativa (D). Há uma oposição entre o desejo de tomar sorvete e o impedimento da dor de garganta, exigindo conectivos adversativos ('mas, porém, contudo, no entanto')."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Em 'Enquanto a professora explicava o mapa, os alunos anotavam as capitais no caderno', o conectivo 'Enquanto' indica:",
        "a": "Dois fatos que nunca poderiam acontecer no mesmo dia.",
        "b": "Uma oposição feroz entre a professora e os estudantes.",
        "c": "A conclusão final de uma pesquisa de história.",
        "d": "O lugar exato onde os mapas foram comprados.",
        "e": "Duas ações acontecendo ao mesmo tempo (simultaneidade temporal).",
        "res": "Alternativa (E). O articulador temporal 'enquanto' indica que as duas ações ocorriam simultaneamente (no mesmo intervalo de tempo)."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que a frase 'Estudei muito para a prova e tirei uma nota baixa' fica mais clara se trocarmos o 'e' por 'mas'?",
        "a": "Porque 'mas' deixa claro para o leitor que a nota baixa foi uma quebra da expectativa de quem estudou muito.",
        "b": "Porque a palavra 'e' é proibida em frases que falam sobre escola.",
        "c": "Porque 'mas' indica o horário exato em que a prova começou.",
        "d": "Porque o conectivo 'mas' transforma a nota baixa em nota dez.",
        "e": "Porque 'e' só pode ligar nomes de frutas e objetos.",
        "res": "Alternativa (A). Quem estuda muito espera tirar nota boa; como o resultado foi o oposto, o conectivo 'mas' marca com precisão essa quebra de expectativa."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Assinale a opção em que a palavra destacada funciona como um hipônimo (termo mais específico) em relação a 'esporte':",
        "a": "Atividade física.",
        "b": "Natação.",
        "c": "Lazer humano.",
        "d": "Saúde corporal.",
        "e": "Movimento.",
        "res": "Alternativa (B). 'Natação' é uma modalidade específica dentro do grupo geral 'esporte', sendo portanto seu hipônimo."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Leia: 'Pedro entrou no quarto escuro. O irmão gritou assustado. Saiu correndo para a sala'. Qual é a dúvida causada pela elipse na última frase?",
        "a": "Não sabemos em qual cômodo da casa eles estavam.",
        "b": "Não sabemos se o quarto estava claro ou escuro.",
        "c": "Como há dois personagens antes (Pedro e o irmão), apagar o sujeito de 'Saiu correndo' não deixa claro quem correu.",
        "d": "A palavra 'sala' foi repetida muitas vezes no mesmo parágrafo.",
        "e": "O verbo 'entrou' está no tempo futuro.",
        "res": "Alternativa (C). A elipse só funciona bem quando o leitor sabe exatamente quem praticou a ação; quando há troca de personagens, é preciso indicar quem saiu correndo."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Em um problema de matemática: 'João tinha 20 figurinhas. Depois que ganhou 10 da avó, deu metade ao primo'. Os conectivos ajudam a:",
        "a": "Decorar a tabuada de multiplicar por nove.",
        "b": "Ignorar os números e ler apenas as letras maiúsculas.",
        "c": "Começar a conta dividindo 20 por 10 antes de somar.",
        "d": "Entender a ordem certa dos passos: primeiro somar as 10 que ganhou (total 30) e depois dividir ao meio (15).",
        "e": "Transformar a pergunta de matemática em um poema.",
        "res": "Alternativa (D). Os articuladores temporais ('depois que') guiam a ordem lógica em que as operações matemáticas devem ser resolvidas."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual conectivo preenche corretamente a lacuna de adição em: 'A horta escolar produz verduras frescas; _____, ensina os alunos a cuidar da terra'?",
        "a": "Porém.",
        "b": "Contudo.",
        "c": "Portanto.",
        "d": "Porque.",
        "e": "Além disso.",
        "res": "Alternativa (E). A expressão 'Além disso' soma um segundo benefício da horta escolar ao primeiro benefício já citado."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Reescreva sem repetições: 'As baleias vivem nos oceanos. As baleias são grandes. As baleias respiram por pulmões'. Qual versão é a mais coesa?",
        "a": "'As baleias são grandes animais que vivem nos oceanos e respiram por pulmões.'",
        "b": "'As baleias vivem nos oceanos, as baleias são grandes, porém as baleias respiram.'",
        "c": "'Elas vivem lá porque as baleias são aves que respiram nos oceanos.'",
        "d": "'Os oceanos são grandes; portanto, as baleias não respiram por pulmões.'",
        "e": "'As baleias, as baleias e as baleias vivem nos oceanos com pulmões.'",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O nome 'As baleias' é mantido apenas uma vez no início e retomado pelo hiperônimo 'animais' e pelo pronome 'que'.\n\n- **Etapa 2:** As duas ações ('vivem nos oceanos' e 'respiram por pulmões') são unidas pelo conectivo aditivo 'e' com omissão elegante do sujeito."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Analise o trecho: 'O navegador olhava a caravela no porto. A embarcação era forte, e aquele meio de transporte cruzaria o mar'. Que recurso foi usado?",
        "a": "Repetição da mesma palavra nos três períodos.",
        "b": "Substituição gradual do termo específico ('caravela') por termos cada vez mais gerais ('embarcação' e 'meio de transporte').",
        "c": "Uso exclusivo de conectivos de oposição para negar a viagem.",
        "d": "Troca do nome do navio por antônimos de sentido oposto.",
        "e": "Omissão de todos os verbos das três frases.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O texto apresenta primeiro o hipônimo específico ('caravela').\n\n- **Etapa 2:** Para não repetir a palavra, retoma o mesmo objeto usando hiperônimos em escala crescente de abrangência ('embarcação' -> 'meio de transporte')."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Compare a direção da referência: 1. 'Pedro chegou cedo; ele trouxe o mapa.' / 2. 'Desejo apenas isto: que todos sejam felizes.' Qual é a diferença?",
        "a": "Na frase 1 o pronome aponta para frente; na frase 2 o pronome aponta para trás.",
        "b": "Em ambas as frases os pronomes apontam apenas para fora do texto.",
        "c": "Na frase 1, 'ele' retoma um nome já dito ('Pedro'); na frase 2, 'isto' anuncia algo que será dito logo depois.",
        "d": "Na frase 1 há um conectivo de conclusão; na frase 2 há um conectivo de oposição.",
        "e": "Nenhuma das duas frases utiliza pronomes para ligar as ideias.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Na frase 1, o pronome 'ele' olha para trás no texto para recuperar 'Pedro' (movimento de retomada).\n\n- **Etapa 2:** Na frase 2, o demonstrativo 'isto' olha para frente, antecipando a explicação após os dois-pontos ('que todos sejam felizes')."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Como podemos reescrever 'A diretora encontrou a aluna e disse que ela ganhou o prêmio' para deixar 100% claro que a aluna foi a vencedora?",
        "a": "'A diretora encontrou a aluna e disse que ela mesma diretora ganhou o prêmio.'",
        "b": "'Ela encontrou ela e disse que ela ganhou o prêmio ontem.'",
        "c": "'A diretora encontrou a aluna, porém ninguém ganhou o prêmio.'",
        "d": "'A diretora encontrou a aluna e informou que a jovem estudante ganhou o prêmio.'",
        "e": "'A diretora encontrou a aluna onde ela ganhou o prêmio.'",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O pronome 'ela' na frase original podia referir-se tanto à diretora quanto à aluna, gerando dúvida.\n\n- **Etapa 2:** Ao substituir 'ela' pela expressão equivalente 'a jovem estudante', elimina-se a dúvida e mantém-se a coesão sem repetir 'aluna'."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Em Ciências: 'Quando os fungos decompõem folhas secas, os nutrientes voltam ao solo; portanto, as plantas crescem melhor'. Os dois conectivos indicam:",
        "a": "Oposição e dúvida.",
        "b": "Comparação e negação.",
        "c": "Lugar e adição.",
        "d": "Conclusão e oposição.",
        "e": "Tempo ('Quando') e conclusão/consequência ('portanto').",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O conectivo 'Quando' situa o momento em que ocorre a ação dos fungos decompositores no ambiente.\n\n- **Etapa 2:** O conectivo 'portanto' introduz o resultado lógico desse processo natural, que é o melhor crescimento das plantas."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Observe: 1. 'Os cidadãos economizaram água.' -> 2. 'Essa _____ salvou a represa da cidade.' Qual substantivo derivado do verbo completa a coesão?",
        "a": "Economia.",
        "b": "Chuva.",
        "c": "Embarcação.",
        "d": "Polinização.",
        "e": "Velocidade.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A primeira frase traz a ação expressa pelo verbo 'economizaram'.\n\n- **Etapa 2:** Pela nominalização, transformamos o verbo 'economizar' no substantivo abstrato correspondente ('Essa economia') para retomar todo o fato anterior."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Leia as frases: I. 'Naquela gaveta _____ guardei meu diário.' e II. 'Naquela época _____ morávamos no interior.' Como preencher com 'onde' ou 'em que'?",
        "a": "I. em que (proibido onde); II. onde.",
        "b": "I. onde (lugar físico); II. em que (tempo).",
        "c": "I. onde; II. onde.",
        "d": "I. porém; II. portanto.",
        "e": "I. quando; II. onde.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'Naquela gaveta' indica um espaço físico concreto, aceitando perfeitamente o pronome 'onde'.\n\n- **Etapa 2:** 'Naquela época' refere-se a tempo (e não a lugar físico), exigindo o uso de 'em que' (ou 'quando')."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Por que a frase 'O time jogou muito bem, porque perdeu de goleada' apresenta uma falha grave de coerência e coesão?",
        "a": "Porque a palavra 'time' não pode ser sujeito de dois verbos.",
        "b": "Porque faltou colocar uma vírgula entre 'time' e 'jogou'.",
        "c": "Porque jogar bem não é a causa da derrota; a quebra de expectativa pede conectivo de oposição ('mas' ou 'porém') e não 'porque'.",
        "d": "Porque o verbo 'perdeu' deveria estar no tempo futuro.",
        "e": "Porque em textos sobre futebol só se pode usar o conectivo 'portanto'.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O conectivo 'porque' indica causa, dando a entender de modo ilógico que jogar bem provocou a derrota.\n\n- **Etapa 2:** Como jogar bem e perder são ideias que contrastam, a coerência exige um conectivo de oposição: 'O time jogou muito bem, mas perdeu'."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Em História: 'A Coroa aumentou os impostos sobre o ouro; _____, os moradores de Minas Gerais organizaram uma revolta'. Qual opção mantém a lógica?",
        "a": "Porém (oposição).",
        "b": "Enquanto (tempo simultâneo).",
        "c": "Tal qual (comparação).",
        "d": "Por isso / Portanto (conclusão e consequência do aumento dos impostos).",
        "e": "Antes que (tempo anterior).",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O aumento dos impostos foi o fato motivador (causa) que gerou a insatisfação na região das minas.\n\n- **Etapa 2:** A revolta foi o desfecho resultante desse aumento, devendo ser introduzida por um articulador conclusivo ('por isso' ou 'portanto')."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Analise: 'Comprei laranjas, maçãs e bananas na feira. Coloquei todas essas frutas na cesta'. Que relação existe entre os termos destacados?",
        "a": "'Frutas' é o hipônimo específico e 'laranjas' é o hiperônimo geral.",
        "b": "São palavras antônimas que indicam sentidos contrários.",
        "c": "São conectivos de oposição que travam o avanço do texto.",
        "d": "Trata-se de uma elipse em que os nomes das frutas foram apagados.",
        "e": "'Laranjas, maçãs e bananas' são hipônimos específicos que foram reunidos e retomados pelo hiperônimo geral 'essas frutas'.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Na primeira frase, o autor lista três elementos específicos do mesmo grupo ('laranjas, maçãs e bananas' — hipônimos).\n\n- **Etapa 2:** Na segunda frase, utiliza o termo mais amplo ('essas frutas' — hiperônimo) para retomar os três itens de uma só vez com perfeição coesiva."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Um redator quer unir: Facto 1: 'A biblioteca ganhou cem livros novos.' / Fato 2: 'O espaço de leitura ficou mais silencioso.' Qual frase soma os dois?",
        "a": "'A biblioteca ganhou cem livros novos e, além disso, o espaço de leitura ficou mais silencioso.'",
        "b": "'A biblioteca ganhou cem livros novos, porém o espaço de leitura ficou mais silencioso.'",
        "c": "'A biblioteca ganhou cem livros novos porque o espaço de leitura ficou mais silencioso.'",
        "d": "'Antes que a biblioteca ganhasse cem livros novos, o espaço não existia.'",
        "e": "'A biblioteca ganhou cem livros novos como um peixe nada no rio.'",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Os dois fatos trazem qualidades positivas sobre a biblioteca que se complementam.\n\n- **Etapa 2:** O uso de 'e, além disso,' estabelece uma relação de adição (soma de argumentos favoráveis) com clareza e fluidez."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Leia: 'O leão-marinho descansava nas pedras. O animal aquático olhava as ondas, mas os turistas não assustaram o mamífero'. Quais termos retomam 'leão-marinho'?",
        "a": "Pedras e ondas.",
        "b": "O animal aquático e o mamífero.",
        "c": "Os turistas e o mar.",
        "d": "Descansava e olhava.",
        "e": "Nas e mas.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Para evitar escrever 'leão-marinho' três vezes no mesmo período, o autor recorreu à substituição por hiperônimos.\n\n- **Etapa 2:** Tanto 'O animal aquático' quanto 'o mamífero' referem-se exatamente ao leão-marinho apresentado no início."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Qual alternativa reescreve 'Não saímos de casa porque a rua estava alagada' invertendo a ordem para usar um conectivo de conclusão?",
        "a": "'A rua estava alagada, porém não saímos de casa.'",
        "b": "'Não saímos de casa embora a rua estivesse alagada.'",
        "c": "'A rua estava alagada; portanto, não saímos de casa.'",
        "d": "'Saímos de casa quando a rua ficou toda alagada.'",
        "e": "'A rua estava alagada como um dia de sol forte.'",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Na frase original, a causa ('porque a rua estava alagada') vinha depois do efeito ('Não saímos de casa').\n\n- **Etapa 2:** Ao colocar a causa primeiro ('A rua estava alagada'), introduzimos o resultado com o conectivo conclusivo 'portanto'."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "No trecho: 'A turma plantou vinte árvores no pátio, _____ cuidou dos canteiros de flores e, _____, limpou toda a horta', quais conectivos organizam a sequência?",
        "a": "Porém / porque.",
        "b": "Onde / contudo.",
        "c": "Todavia / portanto.",
        "d": "Em seguida / finalmente.",
        "e": "Embora / mas.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O texto narra três etapas sucessivas de um mutirão escolar no pátio.\n\n- **Etapa 2:** Os articuladores temporais 'em seguida' (para a segunda etapa) e 'finalmente' (para a última etapa) organizam a ordem das ações sem usar 'aí'."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Identifique a frase em que a palavra 'como' foi empregada com sentido de CAUSA (motivo) e pode ser trocada por 'já que':",
        "a": "A menina desenhava flores como uma artista profissional.",
        "b": "Montamos o brinquedo exatamente como dizia o manual.",
        "c": "O cachorro corria pelo gramado como um raio veloz.",
        "d": "Como você conseguiu resolver esse enigma tão rápido?",
        "e": "Como o ônibus atrasou vinte minutos, chegamos depois do início do filme.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Nas opções A, B e C, 'como' indica comparação ou conformidade; na opção D, introduz uma pergunta sobre o modo.\n\n- **Etapa 2:** Na opção E, 'Como o ônibus atrasou' apresenta o motivo do atraso ao cinema, equivalendo perfeitamente a 'Já que o ônibus atrasou'."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Leia: 'Os pesquisadores descobriram uma nova espécie de sapo na Amazônia. A _____ foi comemorada em todo o país'. Qual palavra faz a nominalização correta?",
        "a": "Descoberta (substantivo formado a partir do verbo 'descobriram').",
        "b": "Pesquisadores (repetição do sujeito no plural).",
        "c": "Amazônia (repetição do nome da floresta).",
        "d": "Comemorada (repetição do verbo final).",
        "e": "Anfíbio (troca pelo nome científico do sapo).",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na primeira oração, a ação central é expressa pelo verbo 'descobriram'.\n\n- **Etapa 2:** Para retomar todo esse acontecimento na frase seguinte, transforma-se o verbo 'descobrir' no substantivo 'A descoberta'."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Um aluno escreveu: 'O sol é uma estrela gelada feita de gelo; portanto, ilumina e aquece a Terra'. Esse trecho tem coesão, mas falha na:",
        "a": "Pontuação do ponto e vírgula antes do conectivo.",
        "b": "Coerência textual, pois apresenta uma contradição absurda com a realidade (algo feito de gelo não aquece a Terra).",
        "c": "Falta de verbos conjugados nas duas orações do período.",
        "d": "Ausência de letras maiúsculas nos nomes próprios.",
        "e": "Repetição da palavra 'estrela' dez vezes na mesma linha.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Embora o conectivo 'portanto' esteja bem colocado gramaticalmente (coesão), as ideias entram em choque lógico.\n\n- **Etapa 2:** Dizer que o Sol é gelado e ao mesmo tempo aquece a Terra fere a coerência textual (o sentido e a lógica do texto)."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Assinale a alternativa que apresenta corretamente a relação entre cada conectivo e o sentido que ele constrói no texto:",
        "a": "'Portanto' indica tempo; 'quando' indica oposição; 'mas' indica causa.",
        "b": "'Porque' indica conclusão; 'porém' indica adição; 'e' indica dúvida.",
        "c": "'Assim que' indica tempo; 'visto que' indica causa; 'contudo' indica oposição; 'logo' indica conclusão.",
        "d": "'Como' indica apenas lugar; 'onde' indica apenas tempo futuro.",
        "e": "'Além disso' indica negação; 'todavia' indica comparação.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** 'Assim que' situa o tempo da ação, enquanto 'visto que' introduz a causa ou justificativa de um fato.\n\n- **Etapa 2:** 'Contudo' marca oposição (como 'mas/porém'), e 'logo' introduz a conclusão lógica (como 'portanto')."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Em 'O ipê-amarelo floresceu na praça. A bela árvore atraiu muitos pássaros para seus galhos', quais recursos de coesão foram combinados?",
        "a": "Uso de antônimos e conectivos de oposição.",
        "b": "Repetição do nome ipê-amarelo e omissão de todos os verbos.",
        "c": "Uso do pronome 'onde' para tempo e ponto de interrogação.",
        "d": "Substituição pelo hiperônimo ('A bela árvore') e uso do pronome possessivo ('seus') retomando a mesma planta.",
        "e": "Troca do sujeito por um veículo de transporte marítimo.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O termo específico 'ipê-amarelo' é retomado na segunda frase pelo seu hiperônimo 'árvore' ('A bela árvore').\n\n- **Etapa 2:** Em seguida, o pronome possessivo 'seus' ('seus galhos') mantém a referência ligada à mesma árvore sem repetição."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Leia: 'As abelhas produzem mel e polinizam as lavouras. Se esses insetos sumirem, faltarão alimentos; por isso, devemos protegê-los'. Os termos destacados são:",
        "a": "Três conectivos que indicam tempo passado distante.",
        "b": "Três palavras que negam a importância das abelhas na natureza.",
        "c": "Três adjetivos que rimam no final dos versos.",
        "d": "Três pronomes que anunciam o nome de um peixe.",
        "e": "Harmonia coesiva: hiperônimo ('esses insetos'), conectivo de conclusão ('por isso') e pronome ('-los') retomando as abelhas.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** 'Esses insetos' retoma 'As abelhas' por meio de um hiperônimo, e o pronome '-los' em 'protegê-los' recupera novamente esses insetos.\n\n- **Etapa 2:** O articulador 'por isso' amarra o raciocínio com uma conclusão lógica de preservação ambiental."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 07)...")

assert len(questions) == 60, f"Total incorreto: {len(questions)}"

gabs = [q["gab"] for q in questions]
cont_gabs = Counter(gabs)
print(f"Distribuição de Gabaritos: {dict(cont_gabs)}")
for letra in ["A", "B", "C", "D", "E"]:
    assert cont_gabs[letra] == 12, f"Letra {letra} não tem 12 ocorrências (tem {cont_gabs[letra]})"

streak = 1
for i in range(1, len(gabs)):
    if gabs[i] == gabs[i-1]:
        streak += 1
        assert streak <= 3, f"Streak de {gabs[i]} maior que 3 na questão {i+1}"
    else:
        streak = 1

for q in questions:
    q_id = q["id"]
    enunc = q["enunciado"]
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars): {enunc}"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars): {alt_txt}"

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

prefixos = []
for _, txt in enuncs:
    palavras = txt.split()
    if len(palavras) >= 3:
        prefixo = " ".join([re.sub(r'[^\w\s]', '', p).lower() for p in palavras[:3]])
        prefixos.append(prefixo)
cont_pref = Counter(prefixos)
top_pref, top_qtd = cont_pref.most_common(1)[0]
print(f"Prefixo mais comum: '{top_pref}' ({top_qtd} vezes)")
assert top_qtd <= 6, f"Prefixo '{top_pref}' repetiu {top_qtd} vezes (máximo 6)"

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

lines = []
lines.append("---")
lines.append('série: "5º Ano"')
lines.append('disciplina: "Língua Portuguesa"')
lines.append('unidade_temática: "Análise linguística/semiótica (Ortografização)"')
lines.append('objeto_de_conhecimento: "Coesão Textual: Substituições e Articuladores de Sentido"')
lines.append('ebook_fonte: "ef05lp27-coesao-articuladores.md"')
lines.append('habilidades: "EF35LP08, EF05LP27"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Coesão Textual", "Coesão Referencial", "Retomada e Antecipação", "Substituição por Sinônimos", "Hiperônimos e Hipônimos", "Elipse", "Conectivos e Conjunções", "Articuladores de Sentido"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); A Coesão Textual (Ingedore Villaça Koch); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Texto e Coerência (Ingedore Koch & Luiz Carlos Travaglia); Gramática Normativa da Língua Portuguesa (Rocha Lima)."')
lines.append("---\n")

lines.append("# Exercícios: Coesão Textual: Substituições e Articuladores de Sentido\n")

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
lines.append("- KOCH, Ingedore Grunfeld Villaça. A Coesão Textual. 22. ed. São Paulo: Contexto, 2014.")
lines.append("- KOCH, Ingedore Grunfeld Villaça; TRAVAGLIA, Luiz Carlos. Texto e Coerência. 13. ed. São Paulo: Cortez, 2011.")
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
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 07 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)
