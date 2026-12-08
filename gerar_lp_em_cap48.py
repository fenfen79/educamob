# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 48: Parnasianismo e Simbolismo: O Rigor da Forma Esculpida versus a Musicalidade e a Transcendência Negra
Objeto de Conhecimento: Parnasianismo e Simbolismo: O Rigor da Forma Esculpida versus a Musicalidade e a Transcendência Negra
E-book Fonte: em-lp-c48-obj1-parnasianismo-bilac-simbolismo-cruz-e-sousa.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis com Etapas 1 e 2)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re
from collections import Counter

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação conceitual direta, 1 passo cognitivo.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O princípio estético central do Parnasianismo, que propunha a autonomia absoluta da poesia desvinculada de pregações políticas ou morais, denominava-se:",
        "alternativas": {
            "a": "A Arte pela Arte (l'art pour l'art).",
            "b": "O Teatro do Oprimido social.",
            "c": "A Poesia Práxis experimental.",
            "d": "O Romantismo Social e Abolicionista.",
            "e": "O Misticismo Transcendental Cósmico."
        },
        "gabarito": "a",
        "resolucao": "Os poetas parnasianos defenderam o ideal da 'Arte pela Arte', segundo o qual o poema deve bastar a si mesmo em sua perfeição formal plástica, sem servir a causas ideológicas ou confessionais."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Os poetas da estética parnasiana costumavam comparar o ofício laborioso da criação poética ao trabalho manual de:",
        "alternativas": {
            "a": "Um ourives que lapida joias de ouro ou um escultor de mármore.",
            "b": "Um profeta místico que entra em transe durante rituais religiosos.",
            "c": "Um guerreiro medieval em combates sangrentos de cavalaria.",
            "d": "Um marinheiro audacioso que navega por oceanos desconhecidos.",
            "e": "Um agricultor humilde que planta sementes em hortas comunitárias."
        },
        "gabarito": "a",
        "resolucao": "O Parnasianismo rejeita a inspiração divina ou desabafo sentimental; a composição do verso é concebida como artesanato rigoroso, similar à lapidação de joias ou à escultura clássica."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O livro inaugural que marca o início oficial do movimento parnasiano na literatura brasileira, publicado em 1882 por Teófilo Dias, foi:",
        "alternativas": {
            "a": "'Fanfarras'.",
            "b": "'Broquéis'.",
            "c": "'Missal'.",
            "d": "'Mármores'.",
            "e": "'Via Láctea'."
        },
        "gabarito": "a",
        "resolucao": "A obra 'Fanfarras' (1882), de Teófilo Dias, é considerada tradicionalmente o ponto de partida do Parnasianismo no cenário literário brasileiro."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A consagrada Tríade Parnasiana brasileira que dominou a cena literária no final do século XIX era formada por:",
        "alternativas": {
            "a": "Olavo Bilac, Alberto de Oliveira e Raimundo Correia.",
            "b": "Cruz e Sousa, Alphonsus de Guimaraens e Augusto dos Anjos.",
            "c": "Gonçalves Dias, Álvares de Azevedo e Castro Alves.",
            "d": "José de Alencar, Manuel Antônio de Almeida e Machado de Assis.",
            "e": "Mário de Andrade, Oswald de Andrade e Manuel Bandeira."
        },
        "gabarito": "a",
        "resolucao": "A tríade máxima do Parnasianismo nacional reuniu os poetas Olavo Bilac, Alberto de Oliveira e Raimundo Correia."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O poeta aclamado pelo público como o 'Príncipe dos Poetas Brasileiros', autor do célebre poema-manifesto 'Profissão de Fé', foi:",
        "alternativas": {
            "a": "Olavo Bilac.",
            "b": "Alberto de Oliveira.",
            "c": "Raimundo Correia.",
            "d": "Cruz e Sousa.",
            "e": "Alphonsus de Guimaraens."
        },
        "gabarito": "a",
        "resolucao": "Olavo Bilac (1865-1918) foi eleito o Príncipe dos Poetas em 1907 por votação popular promovida pela revista Fon-Fon, autor do canônico 'Profissão de Fé'."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O poeta parnasiano considerado o mais ortodoxo e frio do grupo, notabilizado por sonetos descritivos como 'Vaso Grego' e 'Vaso Chinês', foi:",
        "alternativas": {
            "a": "Alberto de Oliveira.",
            "b": "Olavo Bilac.",
            "c": "Raimundo Correia.",
            "d": "Cruz e Sousa.",
            "e": "Teófilo Dias."
        },
        "gabarito": "a",
        "resolucao": "Alberto de Oliveira (1857-1937) destacou-se pela impassibilidade extrema e pela descrição minuciosa e plástica de objetos artísticos inanimados de rara beleza."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O poeta parnasiano cuja produção expressa profunda melancolia filosófica e reflexão sobre a dor oculta, autor de 'Mal Secreto' e 'As Pombas', foi:",
        "alternativas": {
            "a": "Raimundo Correia.",
            "b": "Alberto de Oliveira.",
            "c": "Olavo Bilac.",
            "d": "Alphonsus de Guimaraens.",
            "e": "Adolfo Caminha."
        },
        "gabarito": "a",
        "resolucao": "Raimundo Correia (1859-1911) combinou o rigor métrico parnasiano com um tom reflexivo e desiludido sobre a fragilidade e a falsidade dos sentimentos humanos."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A poetisa brasileira que se consagrou pelo rigor métrico e pela perfeita impassibilidade clássica de sua obra 'Mármores' (1895) foi:",
        "alternativas": {
            "a": "Francisca Júlia.",
            "b": "Cecília Meireles.",
            "c": "Auta de Souza.",
            "d": "Rachel de Queiroz.",
            "e": "Maria Firmina dos Reis."
        },
        "gabarito": "a",
        "resolucao": "Francisca Júlia da Silva (1871-1920) foi a voz feminina mais brilhante do Parnasianismo, admirada pela crítica de sua época por sua métrica impecável e impassibilidade marmórea."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Na teoria da versificação parnasiana, define-se como 'rima rica' aquela que ocorre entre:",
        "alternativas": {
            "a": "Palavras pertencentes a classes gramaticais diferentes (por exemplo, um verbo rimando com um substantivo).",
            "b": "Palavras da mesma classe gramatical (como dois verbos no infinitivo).",
            "c": "Palavras escritas na língua francesa clássica sem acentos gráficos.",
            "d": "Termos de gírias populares utilizados em conversas de botequim.",
            "e": "Vocábulos idênticos repetidos no final de todas as estrofes do poema."
        },
        "gabarito": "a",
        "resolucao": "A rima rica exige virtuosismo gramatical: rimam-se palavras de classes distintas (verbo com substantivo: canta/planta; adjetivo com pronome: bela/ela), em oposição à rima pobre."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O verso alexandrino, amplamente cultivado pelos poetas parnasianos em seus sonetos solenes, caracteriza-se por conter exatamente:",
        "alternativas": {
            "a": "Doze sílabas poéticas, tradicionalmente divididas ao meio por uma cesura na sexta sílaba.",
            "b": "Dez sílabas poéticas com acentuação exclusiva na primeira e na nona sílaba.",
            "c": "Sete sílabas poéticas na métrica popular das redondilhas maiores medievais.",
            "d": "Quatorze versos rimados distribuídos em três tercetos e um quarteto.",
            "e": "Cinco sílabas métricas em compasso rítmico de parlendas infantis."
        },
        "gabarito": "a",
        "resolucao": "O verso alexandrino (dodecassílabo clássico) possui 12 sílabas métricas divididas simetricamente em dois hemistíquios de seis sílabas através de uma pausa rítmica (cesura)."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O marco cronológico inaugural do Simbolismo na literatura brasileira ocorreu no ano de 1893 com a publicação simultânea das obras:",
        "alternativas": {
            "a": "'Missal' e 'Broquéis', de João da Cruz e Sousa.",
            "b": "'Fanfarras' e 'Mármores', de Teófilo Dias e Francisca Júlia.",
            "c": "'O Cortiço' e 'O Mulato', de Aluísio Azevedo.",
            "d": "'Memórias Póstumas de Brás Cubas' e 'Quincas Borba', de Machado de Assis.",
            "e": "'Os Sertões' e 'Canaã', de Euclides da Cunha e Graça Aranha."
        },
        "gabarito": "a",
        "resolucao": "Em 1893, Cruz e Sousa publicou no Rio de Janeiro 'Missal' (poemas em prosa) e 'Broquéis' (poemas em verso), inaugurando a estética simbolista no país."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A máxima 'A música antes de tudo' (De la musique avant toute chose), que norteou a revolução estética dos simbolistas, foi formulada pelo poeta francês:",
        "alternativas": {
            "a": "Paul Verlaine.",
            "b": "Émile Zola.",
            "c": "Hippolyte Taine.",
            "d": "Auguste Comte.",
            "e": "Victor Hugo."
        },
        "gabarito": "a",
        "resolucao": "Paul Verlaine postulou a primazia absoluta da musicalidade sobre a lógica descritiva em seu célebre poema 'Art Poétique' (Arte Poética)."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A figura de linguagem que combina impressões de múltiplos sentidos humanos (como visão, audição, tato e olfato) em uma mesma expressão denomina-se:",
        "alternativas": {
            "a": "Sinestesia.",
            "b": "Pleonasmo vicioso.",
            "c": "Antítese barroca.",
            "d": "Hipérbole épica.",
            "e": "Elipse sintática."
        },
        "gabarito": "a",
        "resolucao": "A sinestesia é a fusão sensorial típica do Simbolismo (ex.: 'vozes veludosas', 'grito rubro', 'música fria'), conectando percepções fisiológicas distintas."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O hábito gráfico recorrente na poesia simbolista de grafar palavras comuns com letra inicial maiúscula (como a Dor, a Morte, o Infinito) tinha como finalidade:",
        "alternativas": {
            "a": "Conferir dimensão alegórica, mística e sagrada aos conceitos existenciais e cósmicos.",
            "b": "Avisar aos tipógrafos do jornal que as frases terminavam naquelas palavras.",
            "c": "Substituir o ponto final por letras maiúsculas para poupar espaço gráfico nas páginas.",
            "d": "Copiar a ortografia das leis civis e tributárias da Primeira República brasileira.",
            "e": "Indicar que aqueles termos deveriam ser cantados em tom cômico e descontraído."
        },
        "gabarito": "a",
        "resolucao": "As maiúsculas alegorizantes simbolistas sacralizam termos abstratos, elevando conceitos como Dor, Mistério, Morte e Beleza ao estatuto de entidades místicas transcendentais."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O poeta simbolista catarinense, homem negro e filho de escravizados libertos, consagrado pela crítica como o 'Cisne Negro', foi:",
        "alternativas": {
            "a": "João da Cruz e Sousa.",
            "b": "Alphonsus de Guimaraens.",
            "c": "Castro Alves.",
            "d": "Lima Barreto.",
            "e": "Tobias Barreto."
        },
        "gabarito": "a",
        "resolucao": "Cruz e Sousa (1861-1898) é a voz maior do Simbolismo no Brasil, alcunhado de 'Cisne Negro' e 'Dante Negro' por sua lírica cósmica dilacerada pelo sofrimento e pelo racismo."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Durante sua juventude em Santa Catarina, o poeta Cruz e Sousa enfrentou as barreiras do preconceito racial de sua época ao ser:",
        "alternativas": {
            "a": "Impedido de tomar posse no cargo de promotor público em Laguna unicamente pela cor de sua pele.",
            "b": "Banido do território brasileiro por decreto militar emitido por forças navais da esquadra.",
            "c": "Proibido de aprender a ler e escrever nas escolas mantidas por congregações religiosas.",
            "d": "Condenado a trabalhos forçados nas pedreiras de mármore do sul da província.",
            "e": "Obrigado a servir como timoneiro em navios corsários que viajavam para as ilhas Malvinas."
        },
        "gabarito": "a",
        "resolucao": "Em 1881, nomeado promotor público da comarca de Laguna pelo presidente da província, Cruz e Sousa foi rejeitado por políticos locais racistas devido à sua cor negra."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O poeta mineiro de Mariana que se destacou no Simbolismo por seu misticismo católico e pelo luto perpétuo pela amada Constança foi:",
        "alternativas": {
            "a": "Alphonsus de Guimaraens.",
            "b": "Olavo Bilac.",
            "c": "Alberto de Oliveira.",
            "d": "Bernardo Guimarães.",
            "e": "Cláudio Manuel da Costa."
        },
        "gabarito": "a",
        "resolucao": "Alphonsus de Guimaraens (1870-1921) construiu uma obra marcada pela espiritualidade mariana, atmosfera medieval de igrejas históricas e pela dor da morte de sua noiva Constança."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O poema-manifesto de abertura da obra 'Broquéis' (1893), de Cruz e Sousa, inicia-se com a célebre invocação:",
        "alternativas": {
            "a": "'Ó Formas alvas, brancas, Formas claras / De luares, de neves, de neblinas!...'",
            "b": "'Invejo o ourives quando escreve: / Imito o amor...'",
            "c": "'Ouvir estrelas! Certo, perdeste o senso!'",
            "d": "'Era um sonho dantesco... o tombadilho / Que das lanternas avermelha o brilho...'",
            "e": "'Minha terra tem palmeiras, / Onde canta o Sabiá...'"
        },
        "gabarito": "a",
        "resolucao": "'Antífona' é o poema que abre 'Broquéis', sintetizando a estética simbolista com sua exaltação das formas brancas, diáfanas e fluidas do mistério cósmico."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Nos versos 'Vozes veladas, veludosas vozes, / Volúpias dos violões, vozes veladas', Cruz e Sousa emprega intensivamente o recurso da:",
        "alternativas": {
            "a": "Aliteração da consoante /v/ para criar efeito melódico e sonoro.",
            "b": "Rima pobre em verbos da primeira conjugação terminados em ar.",
            "c": "Ironia cômica voltada à paródia dos costumes burgueses cariocas.",
            "d": "Métrica livre e versos brancos sem ritmo musical definido.",
            "e": "Narrativa de ação militar em alto-mar entre esquadras navais."
        },
        "gabarito": "a",
        "resolucao": "A repetição calculada da consoante fricativa /v/ nesses versos de 'Antífona' é um dos mais célebres exemplos de aliteração musical da literatura em língua portuguesa."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Considerando os objetivos estéticos de cada corrente, é correto afirmar sobre a oposição entre Parnasianismo e Simbolismo que:",
        "alternativas": {
            "a": "O Parnasianismo prioriza a perfeição descritiva visível e a razão, enquanto o Simbolismo prioriza a música e a sugestão do invisível.",
            "b": "O Parnasianismo busca o verso livre sem rima, enquanto o Simbolismo exige sonetos alexandrinos rígidos.",
            "c": "O Parnasianismo foca temas religiosos medievais, enquanto o Simbolismo cultiva deuses da Grécia antiga.",
            "d": "O Parnasianismo apoiava a revolta armada proletária, enquanto o Simbolismo defendia a monarquia absolutista.",
            "e": "Ambos os movimentos recusavam o uso de rimas e pregavam o retorno à poesia indígena tupi pura."
        },
        "gabarito": "a",
        "resolucao": "O Parnasianismo apoia-se na clareza plástica, na descrição formal e no controle racional; o Simbolismo subordina o texto à musicalidade, buscando sugerir o mistério imaterial da alma e do cosmo."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Relações de causa-efeito, comparação entre modelos e contextualização socioliterária.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No poema 'Profissão de Fé', ao declarar que 'Torce, aprimora, alteia, lima / A frase', Olavo Bilac define a produção poética como:",
        "alternativas": {
            "a": "Um esforço artesanal disciplinado e paciente que esculpe a linguagem para eliminar qualquer imperfeição métrica.",
            "b": "Um arrebatamento místico e espontâneo gerado pelo consumo de bebidas alcoólicas na boemia noturna.",
            "c": "Um desabafo confessional romântico de lágrimas e lamentos existenciais diante do amor não correspondido.",
            "d": "Uma tarefa burocrática realizada por secretários judiciais para registrar transações financeiras.",
            "e": "Uma pregação cívica panfletária para incentivar greves operárias nas linhas de bonde da capital."
        },
        "gabarito": "a",
        "resolucao": "A poética de Bilac concebe o poema como produto do trabalho consciente: os verbos de ação física ('torce', 'aprimora', 'alteia', 'lima') ressaltam o labor paciente do artesão da palavra."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No famoso soneto 'Ouvir Estrelas', de Olavo Bilac, a resposta do eu lírico ('Pois só quem ama pode ter ouvido / Capaz de ouvir e de entender estrelas') demonstra que:",
        "alternativas": {
            "a": "A poesia de Bilac ultrapassa a frieza impassível do Parnasianismo estrito, incorporando vibração lírica e comoção amorosa profunda.",
            "b": "O poeta acreditava na astrologia medieval e consultava horóscopos antes de publicar seus livros de sonetos.",
            "c": "O autor sofria de alucinações auditivas provocadas pelo trabalho noturno em tipografias insalubres.",
            "d": "O texto constitui um tratado astronômico empírico apresentado perante o Observatório Nacional do Rio de Janeiro.",
            "e": "O sonetista parodiava as convenções científicas para divertir os frequentadores de cafés da Rua do Ouvidor."
        },
        "gabarito": "a",
        "resolucao": "Embora adotasse o rigor formal do soneto e das rimas ricas, Bilac distingue-se pela intensidade apaixonada de seu lirismo, afastando-se da impassibilidade gélida dos parnasianos ortodoxos."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No soneto 'Mal Secreto', Raimundo Correia constrói uma reflexão desiludida sobre a condição humana ao afirmar que:",
        "alternativas": {
            "a": "A maioria dos homens disfarça suas dores e angústias íntimas sob o riso social e aparências de prosperidade.",
            "b": "As enfermidades físicas contagiosas devem ser tratadas em segredo absoluto para evitar o isolamento familiar.",
            "c": "A riqueza material obtida no comércio de café garante a verdadeira paz de espírito ao fidalgo da corte.",
            "d": "A prática de exercícios militares fortalece o caráter moral e extingue as fraquezas da alma humana.",
            "e": "O estudo da matemática pura elimina qualquer sentimento de tristeza no espírito dos jovens letrados."
        },
        "gabarito": "a",
        "resolucao": "O poema contrasta o riso exterior das pessoas nos salões com o pranto secreto que corrói seus corações, formulando uma visão cética e amarga sobre a falsidade das máscaras sociais."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A recusa inicial da crítica da época em acreditar que os sonetos impecáveis de Francisca Júlia haviam sido escritos por uma mulher jovem revela:",
        "alternativas": {
            "a": "O machismo e o preconceito patriarcal da elite intelectual da época, que julgava as mulheres incapazes de rigor técnico e intelectual.",
            "b": "O sucesso de campanhas pedagógicas que incentivavam a publicação exclusiva sob pseudônimos estrangeiros.",
            "c": "A proibição governamental da circulação de livros de poesia durante o estado de sítio militar.",
            "d": "A certeza jurídica dos tipógrafos de que mulheres não sabiam ler os manuais de ortografia da Academia.",
            "e": "A concordância unânime de que a poesia de temática mitológica era um privilégio concedido pelo clero católico."
        },
        "gabarito": "a",
        "resolucao": "O meio literário oitocentista, dominado por homens, associava a escrita feminina ao sentimentalismo ingênuo; a frieza plástica e a perfeição de Francisca Júlia chocaram a crítica e desafiaram esses preconceitos."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A recorrência obsessiva de imagens ligadas à cor branca (neve, marfim, lírios, alabastro, luar) na poesia de Cruz e Sousa expressa:",
        "alternativas": {
            "a": "O anseio trágico de libertação espiritual e purificação da dor em oposição ao cativeiro e ao preconceito sofrido pela carne negra.",
            "b": "O entusiasmo infantil com a chegada do inverno europeu vivenciado pelo poeta em viagens à Suíça.",
            "c": "A adesão voluntária aos dogmas do Parnasianismo francês que proibia o uso de cores quentes nos sonetos.",
            "d": "A prescrição médica de alimentos lácteos para o tratamento de afecções respiratórias em sanatórios.",
            "e": "Uma homenagem solene à arquitetura das igrejas caiadas de branco do litoral sul de Santa Catarina."
        },
        "gabarito": "a",
        "resolucao": "Como demonstrou Antonio Candido, a obsessão pelo branco em Cruz e Sousa não é fuga alienada, mas a transfiguração estética da dor do homem negro emparedado pelo racismo da sociedade brasileira."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No antológico soneto 'Ismália', de Alphonsus de Guimaraens, a imagem da donzela que se atira da torre simboliza:",
        "alternativas": {
            "a": "A cisão existencial entre a carne presa à Terra e a alma que atinge a transcendência mística ao buscar a lua no céu e a lua no mar.",
            "b": "Um acidente trágico decorrente de sonambulismo crônico durante a celebração da vigília pascal.",
            "c": "A punição severa aplicada pelos tribunais monárquicos contra jovens rebeldes nas províncias mineiras.",
            "d": "Uma crítica satírica às lendas medievais de princesas encantadas em castelos abandonados da Europa.",
            "e": "O aprendizado das primeiras técnicas de mergulho aquático em rios fluviais da Bacia do Rio Doce."
        },
        "gabarito": "a",
        "resolucao": "Ismália corporifica a dualidade platônica e mística simbolista: enlouquecida de beleza, seu corpo afunda no mar enquanto sua alma sobe ao céu, unindo as duas metades da lua em uma síntese etérea."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No texto em prosa lírica 'Emparedado', de Cruz e Sousa, a metáfora das paredes de pedra e das muralhas cegas traduz:",
        "alternativas": {
            "a": "A experiência sufocante do isolamento social, do racismo e da incompreensão imposta aos intelectuais negros pela elite de sua época.",
            "b": "A construção de fortalezas militares defensivas na Baía de Guanabara para combater invasões estrangeiras.",
            "c": "A rotina disciplinar dos pedreiros que trabalhavam nas reformas viárias da capital federal.",
            "d": "O fechamento compulsório de bibliotecas e casas editoriais durante as greves operárias do porto.",
            "e": "A arquitetura simétrica dos conventos beneditinos onde se recolhiam os filósofos parnasianos."
        },
        "gabarito": "a",
        "resolucao": "Em 'Emparedado', Cruz e Sousa descreve a condição do homem de cor que estuda e cria arte genial, mas encontra pela frente as muralhas intransponíveis do preconceito de classe e de raça."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No célebre soneto 'Vaso Chinês', Alberto de Oliveira descreve minuciosamente uma peça oriental de porcelana com o objetivo de:",
        "alternativas": {
            "a": "Consagrar a contemplação estática e impassível do objeto artístico, dissociando a poesia de paixões humanas ou problemas sociais.",
            "b": "Incentivar a importação de manufaturas cerâmicas de Cantão através da rota mercantil marítima do Pacífico.",
            "c": "Criticar o luxo dos barões do café que compravam louças finas enquanto mantinham o trabalho escravo nas fazendas.",
            "d": "Narrar a viagem de diplomatas do Império do Brasil enviados em missão oficial perante a dinastia Qing na Ásia.",
            "e": "Provar a superioridade da escultura em gesso nacional sobre a tradição milenar das olarias orientais."
        },
        "gabarito": "a",
        "resolucao": "Em 'Vaso Chinês', Alberto de Oliveira atinge o ápice do descritivismo parnasiano: a estrofe fixa a cor, o desenho de dragões e a forma perfeita do vaso, afirmando a arte desinteressada e autônoma."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A postura do Parnasianismo em relação à ciência e à razão do século XIX caracteriza-se por:",
        "alternativas": {
            "a": "Harmonizar-se com o espírito positivista da época, valorizando a contenção racional e o método rigoroso na criação artística.",
            "b": "Rejeitar qualquer uso da lógica formal e defender a magia cabalística medieval como única fonte de verdade.",
            "c": "Exigir a destruição das máquinas a vapor e o retorno imediato à economia agrária do feudalismo europeu.",
            "d": "Preconizar o anarquismo armado e a abolição de todas as instituições jurídicas da República Velha.",
            "e": "Subordinar todas as decisões de métrica e rima aos decretos expedidos pelo Papa na corte do Vaticano."
        },
        "gabarito": "a",
        "resolucao": "O Parnasianismo é a expressão poética do racionalismo de sua época: busca leis objetivas de composição, precisão vocabular e clareza anatômica, recusando desvarios místicos ou sobrenaturais."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A conexão estética entre o Simbolismo literário e o Impressionismo musical de Claude Debussy fundamenta-se no fato de que ambos:",
        "alternativas": {
            "a": "Substituem o contorno nítido e a descrição rígida pela fluidez harmônica, sugerindo atmosferas etéreas e estados de alma.",
            "b": "Exigem a obediência estrita às regras matemáticas da polifonia sacra do século dezesseis.",
            "c": "Compõem hinos militares patrióticos com fanfarras de trombetas para comemoração de vitórias bélicas.",
            "d": "Rejeitam o uso de instrumentos musicais nos teatros e priorizam apenas discursos declamados sem ritmo.",
            "e": "Limitam suas apresentações públicas às catedrais góticas da Inglaterra no período medieval."
        },
        "gabarito": "a",
        "resolucao": "Debussy operou na música o mesmo que os poetas simbolistas fizeram no verso: acordes nebulosos, quebra das resoluções tonais clássicas e valorização do timbre para evocar mistério e sugestão sensorial."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A revolta espiritual dos poetas simbolistas contra o positivismo do final do século XIX apoiava-se na convicção de que:",
        "alternativas": {
            "a": "A realidade empírica visível e a ciência materialista não respondem aos anseios profundos da alma e ao mistério do cosmos.",
            "b": "O avanço das indústrias elétricas havia eliminado todas as desigualdades econômicas nas cidades do país.",
            "c": "Os hospitais modernos deveriam fechar as portas para que os doentes fossem tratados apenas com banhos de lua.",
            "d": "A imprensa periódica diária era um instrumento infalível que dizia sempre a verdade absoluta aos cidadãos.",
            "e": "Os métodos laboratoriais de dissecação atestavam com precisão o peso e a cor da alma dos seres humanos."
        },
        "gabarito": "a",
        "resolucao": "O Simbolismo reagiu contra a pretensão positivista de reduzir o universo a engrenagens mecânicas e matéria mensurável, resgatando a transcendência, o inconsciente, o sofrimento metafísico e o sonho."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A rápida consagração do Parnasianismo nos círculos do poder no Brasil da Primeira República deveu-se em grande medida a:",
        "alternativas": {
            "a": "Sua adoção pela elite burocrática e pela Academia Brasileira de Letras como símbolo de civilidade, sofisticação e ordem institucional.",
            "b": "Seu compromisso revolucionário em distribuir terras férteis aos operários imigrantes das fazendas de café.",
            "c": "Sua recusa sistemática em utilizar palavras dicionarizadas para adotar exclusivamente dialetos regionais.",
            "d": "Seu apelo irresistível junto às camadas populares analfabetas que cantavam sonetos em feiras livres.",
            "e": "A perseguição judicial movida pelos diplomatas britânicos contra qualquer escritor que utilizasse versos livres."
        },
        "gabarito": "a",
        "resolucao": "A República oligárquica adotou o Parnasianismo como sua vitrine estética: a forma esculpida, a erudição vocabular e a solenidade dos sonetos serviam perfeitamente aos rituais de consagração dos bacharéis da época."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A biografia de Cruz e Sousa, marcada pela pobreza e pela exclusão dos postos públicos de prestígio no Rio republicano, atesta na análise sociológica:",
        "alternativas": {
            "a": "O abandono sistemático e a segregação imposta à população negra e aos intelectuais afrodescendentes após a abolição formal de 1888.",
            "b": "O sucesso das políticas públicas de cotas e incentivo cultural implementadas pelos marechais da presidência.",
            "c": "A inexistência de conflitos raciais no Brasil em decorrência da harmonia entre antigos senhores e libertos.",
            "d": "A preferência dos ministros da fazenda em apoiar artistas plásticos nascidos no interior do nordeste.",
            "e": "O enriquecimento imediato de todos os autores de livros poéticos que publicavam obras na imprensa da capital."
        },
        "gabarito": "a",
        "resolucao": "Florestan Fernandes demonstrou que a abolição foi puramente jurídica; os libertos e seus filhos não tiveram acesso à cidadania real, e o calvário de Cruz e Sousa é a prova viva do racismo estrutural da Primeira República."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A predileção dos parnasianos pelo soneto em versos decassílabos heroicos justificava-se tecnicamente porque esse metro:",
        "alternativas": {
            "a": "Oferece nobreza rítmica com acentuação rigorosa na sexta e décima sílabas, demonstrando o domínio virtuosístico do autor sobre a forma.",
            "b": "Facilita a improvisação repentista de cantadores em disputas de viola no interior do sertão.",
            "c": "Exige o uso exclusivo de palavras proparoxítonas no início de todos os quartetos do poema.",
            "d": "Dispensa qualquer preocupação com a contagem de sílabas poéticas ou harmonia melódica.",
            "e": "Foi criado pelos poetas modernistas de 1922 para combater o academicismo da imprensa imperial."
        },
        "gabarito": "a",
        "resolucao": "O decassílabo heroico (com ictus na 6ª e 10ª sílabas) é o verso solene por excelência da lírica clássica em língua portuguesa (cultivado por Camões), exigindo disciplina métrica infalível."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A atmosfera poética dos versos de Alphonsus de Guimaraens distingue-se no Simbolismo por incorporar de forma marcante:",
        "alternativas": {
            "a": "O repicar dos sinos coloniais, os cânticos de ladainhas marianas e a celebração da donzela pura sepultada prematuramente.",
            "b": "O barulho ensurdecedor de motores a vapor e locomotivas nas novas estações ferroviárias britânicas.",
            "c": "A zombaria agressiva contra autoridades eclesiásticas e governadores das províncias mineradoras.",
            "d": "A exaltação do comércio atacadista de tecidos e cereais na praça financeira da capital.",
            "e": "O culto a divindades marinhas da mitologia grega em portos de pesca do Mediterrâneo."
        },
        "gabarito": "a",
        "resolucao": "A lírica de Alphonsus respira a tradição mística e fúnebre de Mariana e Ouro Preto: o som fúnebre dos sinos de bronze, a dor pelo falecimento de Constança e a oração à Virgem Maria conferem-lhe suavidade etérea inconfundível."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O recurso frequente a deuses olímpicos, vasos de jaspe e estátuas de mármore na poesia de Alberto de Oliveira revela:",
        "alternativas": {
            "a": "Uma busca de universalidade clássica e beleza pura que se afastava deliberadamente da realidade e dos conflitos do Brasil contemporâneo.",
            "b": "O projeto nacionalista de valorização das florestas nativas e da culinária típica das populações ribeirinhas.",
            "c": "Uma campanha política de apoio ao retorno da corte régia portuguesa para o território da cidade do Rio de Janeiro.",
            "d": "A intenção de incentivar escavações arqueológicas no leito do Rio São Francisco em busca de ânforas romanas.",
            "e": "A necessidade de divulgar o comércio de cerâmicas produzidas nas fábricas do interior de São Paulo."
        },
        "gabarito": "a",
        "resolucao": "Ao eleger o mundo grego e helênico como modelo estético, o Parnasianismo isolava-se em uma torre de marfim, contemplando formas antigas e imutáveis enquanto o país vivia as convulsões do pós-abolição e da República recém-nascida."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A assonância, outro recurso sonoro fundamental cultivado pelos simbolistas, caracteriza-se pela:",
        "alternativas": {
            "a": "Repetição harmônica de sons vocálicos (vogais abertas ou nasais) ao longo dos versos, reforçando a melodia do poema.",
            "b": "Omissão obrigatória de todas as consoantes fricativas nos quartetos do soneto clássico.",
            "c": "Inclusão de numerais em algarismos romanos no início de cada linha de estrofe.",
            "d": "Tradução simultânea dos vocábulos poéticos para dialetos indígenas latino-americanos.",
            "e": "Ruptura intencional do ritmo para criar sons estridentes e desagradáveis ao ouvido."
        },
        "gabarito": "a",
        "resolucao": "Enquanto a aliteração repete consoantes, a assonância repete vogais idênticas ou semelhantes, tecendo a tessitura harmônica do verso simbolista (a musicalidade verlaineana)."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Na série de sonetos de 'Via Láctea', de Olavo Bilac, a contemplação das constelações e das estrelas opera como:",
        "alternativas": {
            "a": "Espelho da paixão amorosa do eu lírico, que busca no infinito do céu o consolo e a imensidão do seu próprio afeto.",
            "b": "Um guia empírico de coordenadas astronômicas para a navegação de embarcações cargueiras da armada imperial.",
            "c": "Uma zombaria satírica aos sacerdotes da igreja que condenavam o estudo das ciências exatas da natureza.",
            "d": "A comemoração da vitória de tropas da cavalaria nacional nas campanhas de fronteira do sul do país.",
            "e": "Um exercício métrico escolar sem nenhuma conotação de sentimento amoroso ou reflexão existencial."
        },
        "gabarito": "a",
        "resolucao": "Em 'Via Láctea', Bilac alcança o equilíbrio perfeito entre a arquitetura do soneto e a chama do lirismo cósmico-amoroso: as estrelas dialogam com o amante, tornando-se cúmplices de seu desespero e encantamento."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No livro 'Missal' (1893), Cruz e Sousa adota o gênero do poema em prosa para compor textos que se caracterizam por:",
        "alternativas": {
            "a": "Frases rítmicas cadenciadas, vocabulário sacralizado e imagens de forte densidade sensorial e metafísica.",
            "b": "Notícias jornalísticas objetivas com registro de cotações financeiras e dados de comércio exterior.",
            "c": "Capítulos de romance de cavalaria medieval com duelos entre cavaleiros andantes em torneios reais.",
            "d": "Tratados de botânica descritiva sobre espécies arbóreas raras coletadas nas serras catarinenses.",
            "e": "Sátiras farsescas sobre a corrupção de funcionários aduaneiros nas docas do cais do porto."
        },
        "gabarito": "a",
        "resolucao": "'Missal' é um marco da prosa poética simbolista brasileira: Cruz e Sousa subverte a linearidade da prosa tradicional e compõe orações laicas e visões cósmicas carregadas de ritmo, incenso e liturgia existencial."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A longa sobrevivência da estética parnasiana no Brasil, que dominou as instituições literárias até os anos 1920, fez com que ela se tornasse:",
        "alternativas": {
            "a": "O alvo principal dos ataques iconoclastas dos modernistas de 1922, como na célebre sátira 'Os Sapos' de Manuel Bandeira.",
            "b": "O estilo poético oficial adotado pelos governos operários na revolução industrial russa de 1917.",
            "c": "A linguagem exclusiva exigida nos laudos técnicos de engenheiros que construíram ferrovias nacionais.",
            "d": "A poesia cantada em coro por todos os marinheiros rebelados durante a revolta da armada de 1893.",
            "e": "O gênero lírico proibido pelas autoridades republicanas sob acusação de incentivar motins anarquistas."
        },
        "gabarito": "a",
        "resolucao": "Em 1922, o poema 'Os Sapos' de Manuel Bandeira parodiou impiedosamente os parnasianos ('Meu verso é bom / Enche o canteiro...'), combatendo a fixação cega nas regras métricas e na rima rica que asfixiava a liberdade criativa no Brasil."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Análise crítica aprofundada, situações-problema e resoluções em duas etapas lógicas.
    # Padrão: '- **Etapa 1:** ... \n- **Etapa 2:** ...'
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Examine a metáfora da ourivesaria no poema-manifesto 'Profissão de Fé', de Olavo Bilac. Considere a resolução em duas etapas analíticas:",
        "alternativas": {
            "a": "O poeta rejeita a inspiração emocional romântica e concebe a criação lírica como um artesanato físico de cinzelação técnica impecável.",
            "b": "O autor utiliza o poema para ensinar técnicas de joalheria a aprendizes de fundição de metais da Casa da Moeda.",
            "c": "A metáfora visa demonstrar a inutilidade de escrever livros em um país que necessitava de operários agrícolas rurais.",
            "d": "O texto comprova a submissão de Olavo Bilac aos dogmas teológicos medievais dos monges cistercienses.",
            "e": "O poeta declara que a poesia deve ser redigida espontaneamente em uma única tentativa sem revisões verbais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir o mito da inspiração romântica: Bilac recusa expressamente a ideia de que o poema nasce de um jorro incontrolável de lágrimas ou sentimentos confessados; o verso é fruto de esforço consciente e disciplinado.\n- **Etapa 2:** Afirmar o artesanato da forma pura: ao comparar a escrita ao trabalho do ourives que lima, aprimora e engasta a rima de ouro como rubi na estrofe, o autor sintetiza a ideologia parnasiana da perfeição plástica inegociável."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "Na terceira estrofe de 'Antífona' de Cruz e Sousa ('Vozes veladas, veludosas vozes...'), avalie a função da aliteração em duas etapas:",
        "alternativas": {
            "a": "A fricção consonantal em /v/ emula o sussurro do vento noturno, transformando o poema em partitura sonora de mistério e sinestesia.",
            "b": "A repetição de consoantes decorre de uma limitação do vocabulário do poeta que não encontrou palavras com outras letras.",
            "c": "Os versos visam unicamente treinar a dicção oratória de advogados em tribunais de julgamento criminal da corte.",
            "d": "A aliteração cumpre uma exigência legal da censura imperial que proibia o emprego de consoantes oclusivas bilabiais.",
            "e": "O poema imita o som de máquinas industriais a vapor operando em fábricas de fiação de algodão da Inglaterra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a semiótica sonora: a repetição da fricativa labiodental sonora /v/ produz um efeito físico contínuo de ar, simulando o sopro das rajadas de vento e o dedilhar suave das cordas de violões na penumbra.\n- **Etapa 2:** Compreender o projeto estético simbolista: ao priorizar a sugestão melódica sobre a informação conceitual nítida, Cruz e Sousa concretiza a diretriz de Verlaine ('a música antes de tudo'), erguendo uma atmosfera onírica inacessível à fria razão positivista."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A interpretação de Antonio Candido sobre a brancura em Cruz e Sousa requer uma análise desdobrada em duas etapas fundamentais:",
        "alternativas": {
            "a": "A obsessão pelo branco transfigura o trauma da segregação racial, convertendo o sofrimento do homem negro em metafísica cósmica de libertação.",
            "b": "O poeta adotou a temática da brancura por capricho de imitação subserviente de autores franceses sem nenhuma ligação com sua vida pessoal.",
            "c": "A cor branca simboliza a celebração ufanista da bandeira nacional republicana hasteada nas praças cívicas de Florianópolis.",
            "d": "O autor utilizava imagens de neve e marfim para disfarçar sua simpatia ideológica por facções monarquistas absolutistas.",
            "e": "A poética de Cruz e Sousa comprova que a população afrodescendente não enfrentava nenhum preconceito na sociedade de classes do país."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar a leitura reducionista: Antonio Candido demonstra que a abundância de termos alvos em Cruz e Sousa não expressa alienação ou desejo de negação da própria cor, mas o choque existencial do indivíduo negro enclausurado em um mundo hostil.\n- **Etapa 2:** Apreender a transcendência metafísica: a brancura límpida e etérea surge como o polo dialético oposto à escuridão do preconceito terreno, representando o anseio de libertação absoluta da carne torturada rumo à purificação espiritual nas alturas do cosmos."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No soneto 'Vaso Grego' de Alberto de Oliveira, o rigor da descrição formal é avaliado em duas etapas métricas e ideológicas:",
        "alternativas": {
            "a": "A escansão alexandrina com cesura regular e o foco na porcelana antiga consagram a poesia como monumento impassível contra a transitoriedade do tempo.",
            "b": "O poema celebra a bravura dos navegadores portugueses que cruzaram o Cabo das Tormentas no século quinze.",
            "c": "O soneto constitui uma denúncia agressiva contra a exploração dos ceramistas pobres que trabalhavam nas olarias do Rio.",
            "d": "O texto adota versos livres e rimas toantes modernas antecipando as diretrizes estéticas da Semana de Arte de 1922.",
            "e": "O autor descreve o objeto quebrado como símbolo da decadência moral definitiva de todas as civilizações ocidentais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a simetria técnica: Alberto de Oliveira constrói versos alexandrinos perfeitos, divididos ao meio na sexta sílaba (cesura), rimando com precisão de joalheria para emular a perfeição estática da peça descrita.\n- **Etapa 2:** Evidenciar o ideal da impassibilidade: ao focar a beleza fria do vaso grego despido de qualquer paixão humana passageira, o poeta ergue um fetiche estético que resiste aos séculos, cumprindo a meta parnasiana da arte imutável e autossuficiente."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A vertigem cósmica no desfecho de 'Ismália', de Alphonsus de Guimaraens, articula duas etapas de reflexão platônica e mística:",
        "alternativas": {
            "a": "A morte física é representada como libertação espiritual na qual a alma ascende ao céu enquanto o corpo mergulha nas águas, resolvendo a dualidade humana.",
            "b": "A narrativa poética condena a protagonista ao inferno de Dante por ter cometido suicídio contrariando mandamentos eclesiais.",
            "c": "O poema comprova a precisão das leis de refração óptica da luz lunar formuladas pelos astrônomos do Observatório Real.",
            "d": "A personagem acorda de um pesadelo e decide ingressar na vida política como deputada provincial em Mariana.",
            "e": "O texto constitui uma alegoria cívica sobre a emancipação econômica das colônias mineradoras perante a coroa de Lisboa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a cisão entre matéria e espírito: o soneto estrutura-se na oposição entre o peso do corpo na torre e o vôo imaterial do desejo, refletido na duplicação da lua ('a lua que estava no ar' e 'a lua que estava no mar').\n- **Etapa 2:** Decifrar a resolução transcendental: ao se atirar nas sombras da noite, Ismália não sofre uma queda vulgar; seu corpo afunda no mar (matéria) e sua alma atinge o céu (espírito puro), concretizando a suprema comunhão mística com o absoluto."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A vitória dominante do Parnasianismo sobre o Simbolismo na imprensa e nos salões da Primeira República decorre de duas etapas de análise institucional:",
        "alternativas": {
            "a": "O formalismo parnasiano atendia ao desejo de distinção elitista dos bacharéis republicanos, enquanto a nebulosidade simbolista soava hermética e perturbadora.",
            "b": "O Simbolismo foi proibido por decretos militares federais que censuravam qualquer menção à música ou sinestesias.",
            "c": "Os poetas simbolistas recusavam-se a publicar seus versos e destruíam voluntariamente todos os seus manuscritos originais.",
            "d": "A Academia Brasileira de Letras foi fundada exclusivamente por compositores de música clássica operística italiana.",
            "e": "O Parnasianismo defendia a revolução socialista popular, o que agradava aos operários das indústrias paulistas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a afinidade ideológica das elites com o Parnasianismo: a nova ordem republicana necessitava de respeitabilidade e civilidade letrada; a métrica límpida, as rimas ricas e o vocabulário dicionarizado conferiam status e prestígio social aos juristas e políticos no poder.\n- **Etapa 2:** Analisar a resistência ao Simbolismo: a poesia de Cruz e Sousa e Alphonsus, com seu misticismo, sua linguagem fragmentada e o incômodo testemunho da dor dos marginalizados, era vista pela sociedade pragmática como aberração mórbida e incompreensível."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O dilaceramento existencial expresso no ensaio poético 'Emparedado', de Cruz e Sousa, desdobra-se em duas etapas de denúncia social:",
        "alternativas": {
            "a": "O texto desconstrói o mito da democracia racial brasileira, retratando o homem negro letrado como um prisioneiro encurralado pela hipocrisia das elites.",
            "b": "A narrativa foca disputas territoriais de agrimensura entre fazendeiros de café do interior do estado de Minas Gerais.",
            "c": "O autor celebra o apoio financeiro irrestrito concedido aos poetas afrodescendentes pelo Senado Federal da República.",
            "d": "O relato descreve a construção das galerias de esgoto e águas pluviais do centro histórico da cidade do Rio de Janeiro.",
            "e": "O texto comprova a reconciliação pacífica de todas as etnias após a assinatura da Lei Áurea em maio de 1888."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmascarar a farsa da igualdade no pós-abolição: Cruz e Sousa demonstra que, embora o cativeiro legal tivesse acabado, a sociedade ergueu barreiras invisíveis e impiedosas de desconfiança contra qualquer homem negro que ousasse cultivar a inteligência e a arte refinada.\n- **Etapa 2:** Formular a tragédia do gênio enclausurado: ao se descrever emparedado pela incompreensão dos medíocres e pelo peso atávico de sua cor, o poeta transforma seu texto em um libelo contra o racismo estrutural da sociedade brasileira."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A maestria técnica de Francisca Júlia em 'Mármores' desafiou a ordem patriarcal de sua época. Examine essa ruptura em duas etapas críticas:",
        "alternativas": {
            "a": "A autora desmantelou o preconceito de que mulheres só produziam lírica sentimental, dominando com excelência a impassibilidade e o rigor alexandrino.",
            "b": "A poetisa renunciou à língua portuguesa para publicar exclusivamente em dialetos nórdicos medievais de pescadores.",
            "c": "A escritora defendeu o fechamento de todas as faculdades de direito para que os jovens se dedicassem à escultura de gesso.",
            "d": "A produção literária da autora restringiu-se a manuais de culinária e bordado doméstico para filhas de fazendeiros da corte.",
            "e": "A poeta confirmou a inferioridade intelectual feminina ao solicitar que Olavo Bilac corrigisse as rimas de todos os seus sonetos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir os estereótipos de gênero do século XIX: a crítica da época considerava a poesia feminina um desabafo ingênuo de lágrimas confessionais; Francisca Júlia demonstrou que a mulher possuía a mesma capacidade de cálculo geométrico e rigor métrico que os homens.\n- **Etapa 2:** Conquistar a autoridade canônica pelo mérito estético: ao esculpir sonetos de impassibilidade marmórea sobre musas clássicas e templos gregos, a escritora obrigou a crítica da capital a reconhecê-la como uma das maiores artistas plásticas do verso parnasiano no Brasil."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A correspondência estética entre a poesia de Cruz e Sousa e a música de Claude Debussy é interpretada em duas etapas de diálogo interdisciplinar:",
        "alternativas": {
            "a": "Ambos rejeitam a nitidez descritiva mecanicista em favor de timbres fluidos, aliterações e acordes etéreos que sugerem estados sensoriais fugazes.",
            "b": "Os dois criadores defendem a música militar de marcha com fanfarras patrióticas para desfiles cívicos nas capitais.",
            "c": "Ambos compõem óperas barrocas cômicas sobre a vida de comerciantes de gado bovino nas províncias do sul.",
            "d": "Os artistas concordam que as artes verbais e musicais devem subordinar-se aos teoremas de geometria do filósofo René Descartes.",
            "e": "Ambos utilizam melodias folclóricas indígenas brasileiras gravadas em cilindros mecânicos de fonógrafo da época."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a ruptura com o classicismo formal: assim como Debussy abandonou a cadência rígida da harmonia tradicional para criar tonalidades difusas, Cruz e Sousa rompeu com a descrição plástica objetiva para compor versos que operam pelo poder mágico da sugestão acústica.\n- **Etapa 2:** Evidenciar o ideal da atmosfera imaterial: tanto o compositor francês em 'Clair de Lune' quanto o poeta brasileiro em 'Antífona' buscam evocar o mistério noturno, os luares e as névoas invisíveis da alma, consagrando a aliança suprema entre a palavra poética e a partitura sinfônica."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No soneto 'Mal Secreto', de Raimundo Correia, a oposição entre o riso exterior e o choro íntimo articula duas etapas de sondagem moral:",
        "alternativas": {
            "a": "A poesia desmascara a hipocrisia da vida mundana, revelando que a dor existencial é uma chaga universal escondida sob a vaidade das convenções.",
            "b": "O texto comprova que a tristeza é uma doença infecciosa contagiosa que deve ser combatida com internação em asilos públicos.",
            "c": "O soneto conclui que apenas os mendigos e desocupados sofrem de angústia moral, enquanto os aristocratas vivem em perfeita paz.",
            "d": "O autor utiliza o poema para criticar a política aduaneira republicana que encarecia a importação de joias de prata.",
            "e": "O poeta aconselha os leitores a abandonarem a vida familiar para viver em solidão perpétua nos mosteiros do Tibete."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar a máscara e a essência: o soneto descreve com precisão os homens e mulheres que circulam pelos bailes com semblantes alegres e risos festivos, satisfazendo a exigência burguesa de sucesso e equilíbrio aparente.\n- **Etapa 2:** Desnudar a tragédia oculta: na chave de ouro dos tercetos finais, Raimundo Correia revela que, se todos pudessem contemplar o interior dos corações, veriam que sob o riso brilhante esconde-se um pranto desesperado e incurável, atestando o pessimismo parnasiano."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A sinestesia como figura primordial do Simbolismo rompe com a epistemologia positivista do século XIX em duas etapas conceituais:",
        "alternativas": {
            "a": "A fusão dos sentidos humanos nega a fragmentação mecanicista da ciência, restabelecendo a unidade holística e cósmica da percepção.",
            "b": "O recurso sinestésico comprova que a visão ótica é o único órgão sensorial legítimo para a experimentação de fenômenos físicos.",
            "c": "A mistura de sensações decorre de perturbações visuais passageiras causadas pela iluminação a gás nos cafés da capital.",
            "d": "A técnica tem como meta principal padronizar os manuais de treinamento militar de atiradores de elite da infantaria de marinha.",
            "e": "O procedimento foi concebido para facilitar o ensino de cálculos aritméticos elementares em escolas do ensino fundamental."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desafiar a compartimentação positivista: a ciência do final do século XIX pretendia isolar e medir cada faculdade humana separadamente; a sinestesia recusa essas fronteiras artificiais ao fundir visão, audição e tato em uma só intuição poética.\n- **Etapa 2:** Afirmar a teia das correspondências cósmicas: ao falar de um 'perfume aveludado' ou de um 'som branco', os simbolistas (inspirados na teoria das correspondências de Baudelaire) afirmam que o universo visível e o invisível comunicam-se através de afinidades secretas e misteriosas."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "O contraste entre a militância cívica de Olavo Bilac e o isolamento cósmico de Cruz e Sousa é examinado em duas etapas socioliterárias:",
        "alternativas": {
            "a": "Enquanto Bilac abraçou o papel de poeta civil e pedagogo da jovem República, Cruz e Sousa buscou na transcendência universal um refúgio contra o racismo.",
            "b": "Bilac recusava qualquer compromisso patriótico com a pátria, enquanto Cruz e Sousa compôs todos os hinos militares da armada.",
            "c": "Ambos os poetas defendiam a restauração imediata do cativeiro escravocrata e o banimento dos cidadãos analfabetos da capital.",
            "d": "Bilac viveu na miséria absoluta no interior de Minas, ao passo que Cruz e Sousa ocupou cargos de embaixador plenipotenciário do país.",
            "e": "Os dois autores consideravam que a literatura não tinha nenhum valor social e deveria ser extinta das bibliotecas escolares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a voz oficial de Olavo Bilac: plenamente integrado à elite carioca, Bilac colocou seu talento métrico a serviço do Estado republicano, compondo o 'Hino à Bandeira' e liderando a campanha pelo serviço militar obrigatório e pela alfabetização cívica.\n- **Etapa 2:** Analisar a condição marginal de Cruz e Sousa: rejeitado e excluído pelas instituições pelo estigma de sua cor, o 'Cisne Negro' não pôde ser o cantor oficial da pátria; sua resposta altiva foi transcender as fronteiras da política local e erguer um canto metafísico de alcance universal."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A função das maiúsculas alegorizantes nos versos de 'Broquéis' de Cruz e Sousa opera em duas etapas semânticas e estilísticas:",
        "alternativas": {
            "a": "As maiúsculas transformam conceitos abstratos em entidades vivas e sagradas, conferindo ao poema a dignidade de uma liturgia transcendental laica.",
            "b": "O procedimento foi um erro de paginação das oficinas tipográficas que esqueceram de ajustar os tipos móveis das máquinas.",
            "c": "O recurso visava facilitar a leitura noturna de oficiais do exército que fiscalizavam as fortificações durante o estado de sítio.",
            "d": "O poeta utilizava maiúsculas para homenagear nominalmente os generais da marinha de guerra que patrocinavam seus saraus.",
            "e": "As letras maiúsculas eram exigidas pelo código telegráfico internacional para envio de mensagens marítimas em código Morse."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Deslocar o signo do uso cotidiano: quando Cruz e Sousa escreve 'a Dor', 'o Mistério' ou 'o Infinito', ele retira a palavra de sua circulação banal e utilitária, dotando-a de profundidade existencial e gravidade espiritual.\n- **Etapa 2:** Instituir o ritual poético: o texto simbolista opera como uma missa ou liturgia sagrada da arte, onde cada termo grafado com maiúscula torna-se um totem cósmico perante o qual o leitor é convidado a uma atitude de contemplação e reverência."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No soneto 'Ouvir Estrelas', a tensão entre a forma parnasiana e a mensagem do eu lírico é decifrada em duas etapas poéticas:",
        "alternativas": {
            "a": "O poeta utiliza a estrutura rígida e perfeita do soneto decassílabo para defender a sensibilidade amorosa e o diálogo íntimo com o infinito cósmico.",
            "b": "O texto comprova que os autores parnasianos não acreditavam no amor e consideravam as estrelas pedras espaciais insignificantes.",
            "c": "A mensagem do soneto visa proibir a observação noturna do céu em virtude de superstições medievais populares.",
            "d": "O autor recusa qualquer diálogo com o interlocutor, encerrando o poema com uma fórmula de física mecânica newtoniana.",
            "e": "A forma do poema é um romance de cavalaria em prosa que narra a batalha entre guerreiros de constelações distantes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Dominar o aparato formal: Bilac constrói um soneto clássico impecável, com rimas ricas, métrica decassílaba e perfeita distribuição de estrofes, demonstrando o mais alto padrão de acabamento parnasiano.\n- **Etapa 2:** Desafiar a ortodoxia racionalista: no interior dessa jaula de ouro formal, o poeta afirma que só o amor confere a chave para decifrar a linguagem cósmica das estrelas, unindo o rigor plástico à mais comovente defesa da intuição afetiva humana."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A morte trágica de Cruz e Sousa em Minas e o transporte de seu caixão em um vagão de cavalos simbolizam em duas etapas a história do país:",
        "alternativas": {
            "a": "O descaso institucional e a violência do racismo estrutural que desumanizou os artistas e cidadãos negros na nascente República brasileira.",
            "b": "O cumprimento de protocolos sanitários modernos que exigiam o isolamento compulsório de todas as vítimas de pneumonia na capital.",
            "c": "A escolha voluntária e franciscana do poeta que exigiu expressamente em testamento ser sepultado sem nenhuma honra pública.",
            "d": "O colapso geral do sistema ferroviário imperial que não possuía trens de passageiros entre as províncias do sudeste.",
            "e": "A celebração carnavalesca de estudantes de medicina que transportavam troféus acadêmicos pelas estações do interior."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Testemunhar a humilhação material final: acometido de tuberculose e desamparado na miséria, o maior poeta simbolista da língua portuguesa faleceu sem recursos; seu corpo foi devolvido ao Rio em um vagão destinado a transportar animais de carga.\n- **Etapa 2:** Dimensionar o símbolo histórico: o episódio atesta de forma indelével como a República dos barões do café e dos generais tratava seus gênios não brancos, contrastando com as condecorações pomposas conferidas em vida aos bacharéis parnasianos da corte."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A convergência entre a devoção mariana e a dor do luto em Alphonsus de Guimaraens é avaliada em duas etapas teológicas e líricas:",
        "alternativas": {
            "a": "A figura da noiva falecida e a imagem da Virgem Maria fundem-se em um ideal de santidade etérea que consagra a fidelidade além da sepultura.",
            "b": "O poeta abandona o catolicismo romano para adotar os dogmas materialistas do cientificismo positivista europeu.",
            "c": "A dor pela perda da prima conduz o autor a planejar rebeliões armadas contra o governo municipal da cidade de Mariana.",
            "d": "O lirismo do poeta mineiro limita-se a transcrever dados de compras de sinos de bronze e cálices de prata para a catedral.",
            "e": "A poesia demonstra que a partida prematura da amada causou a imediata conversão do autor ao ceticismo niilista schopenhaueriano."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Articular a experiência biográfica com o misticismo: a morte de Constança aos dezessete anos não provocou desespero ateu em Alphonsus; o poeta transmutou o choque da perda em matéria de devoção espiritual perene.\n- **Etapa 2:** Sacralizar a figura amada: ao associar a noiva morta às dores e à pureza celestial de Nossa Senhora, o poeta ergue um monumento lírico de amor espiritualizado e imortal, no qual a saudade terrena é suavizada pela promessa da comunhão eterna nos céus."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A distinção técnica entre rimas pobres, ricas e preciosas na poética parnasiana é examinada criticamente em duas etapas normativas:",
        "alternativas": {
            "a": "A exigência de rimas entre classes gramaticais distintas e vocábulos raros servia como mecanismo de exibição de erudição vocabular e domínio técnico formal.",
            "b": "O cultivo de rimas ricas visava simplificar a memorização de versos por cidadãos analfabetos do meio rural.",
            "c": "As normas da versificação parnasiana foram criadas para proibir a inclusão de quaisquer palavras da língua portuguesa nos sonetos.",
            "d": "A preferência por rimas pobres decorria da carência de dicionários impressos nas tipografias da capital federal.",
            "e": "A rima preciosa exigia que todos os versos fossem finalizados com nomes de presidentes da República do Brasil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir a hierarquia métrica: o Parnasianismo desvalorizava as rimas fáceis (verbo com verbo: amar/cantar) e prestigiava as rimas ricas (verbo com substantivo: chora/aurora) e preciosas (combinações raras: estrela/vê-la), considerando-as prova de maestria artesanal.\n- **Etapa 2:** Analisar a função sociológica da regra: o domínio dessas sutilezas técnicas e vocabulares funcionava como passaporte de distinção intelectual entre os letrados, separando a elite acadêmica dos poetas populares que rimavam por intuição sem consultar dicionários."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "A recusa da descrição fotográfica objetiva pelos poetas simbolistas articula duas etapas estéticas de ruptura com o Naturalismo e o Parnasianismo:",
        "alternativas": {
            "a": "Eles substituem a definição direta pela sugestão mágica e pelo símbolo polissêmico, devolvendo à palavra o poder de evocar o inefável.",
            "b": "Os poetas simbolistas proibiram o uso de metáforas em seus livros para garantir que o texto fosse compreendido de imediato.",
            "c": "A literatura simbolista passou a utilizar fotografias e ilustrações coloridas para eliminar a necessidade de leitura dos versos.",
            "d": "Os autores exigiam que os poemas fossem lidos exclusivamente sob a luz solar do meio-dia para garantir a clareza das palavras.",
            "e": "A recusa da descrição decorria da proibição eclesiástica que impedia poetas de olharem para objetos inanimados de arte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Condenar a ilusão descritiva: como dizia Stéphane Mallarmé, 'nomear um objeto é destruir três quartos do prazer do poema, que consiste em adivinhar aos poucos; sugerir, eis o sonho'. Os simbolistas rejeitavam a pretensão realista de empalhar a realidade com palavras exatas.\n- **Etapa 2:** Abrir o portal para a polissemia cósmica: ao evocar através de sombras, perfumes, névoas e música, o poema simbolista transforma o leitor em coautor do mistério, permitindo que cada alma encontre na sugestão do símbolo sua própria ressonância espiritual."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No manifesto modernista de 1922, a denúncia contra o império parnasiano cristalizada no poema 'Os Sapos' de Manuel Bandeira ataca em duas etapas:",
        "alternativas": {
            "a": "O pedantismo estéril da forma rígida e das regras de concurso, proclamando a liberdade do verso e o resgate da sensibilidade humana viva.",
            "b": "O cultivo da língua portuguesa pelos parnasianos, propondo a adoção do latim arcaico como idioma oficial do Modernismo.",
            "c": "A falta de rigor métrico dos parnasianos, exigindo que todos os poemas tivessem trinta e seis estrofes com versos alexandrinos.",
            "d": "A temática operária e revolucionária dos sonetos de Bilac que ameaçava a tranquilidade das famílias aristocráticas da corte.",
            "e": "O uso de rimas ricas pelos poetas simbolistas que trabalhavam nas redações de jornais de São Paulo e Minas Gerais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Parodiar a camisa de força formal: ao colocar os parnasianos como 'sapos-cururus' que coaxam regras de métrica ('o meu verso é bom / dizei-me: não soa?'), Manuel Bandeira ridicularizou a idolatria cega à forma pela forma que vigorava há quatro décadas no país.\n- **Etapa 2:** Inaugurar a modernidade libertária: a Semana de Arte Moderna abriu as comportas para o verso livre, o coloquialismo brasileiro, o ritmo espontâneo e a quebra das estátuas frias, sepultando em definitivo o reinado do academicismo parnasiano."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "parnasianismo-bilac-simbolismo-cruz-e-sousa",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio, o estudo comparativo do embate entre Parnasianismo e Simbolismo proporciona duas etapas de reflexão cidadã:",
        "alternativas": {
            "a": "Compreender como formas estéticas refletem disputas históricas de poder e reconhecer o poder da arte na superação do preconceito e na afirmação da dignidade humana.",
            "b": "Memorizar o número exato de versos alexandrinos publicados no Rio de Janeiro para preenchimento de gabaritos em concursos burocráticos.",
            "c": "Exigir que todas as produções poéticas contemporâneas obedeçam compulsoriamente à métrica clássica decassílaba e às rimas ricas de Bilac.",
            "d": "Proibir a leitura de textos poéticos que abordem temas de espiritualidade ou desigualdade racial nas escolas públicas do país.",
            "e": "Declarar a obsolescência de estudos literários em benefício exclusivo de treinamentos mecânicos de planilhas financeiras empresariais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desenvolver o olhar crítico sobre a história cultural: o estudante compreende que o Parnasianismo e o Simbolismo não eram apenas brincadeiras de rima, mas expressavam o choque real entre a ordem burguesa triunfante e os clamores reprimidos da alma e dos excluídos no pós-abolição.\n- **Etapa 2:** Educar para a empatia e a justiça social: ao contemplar a grandeza poética de Cruz e Sousa forjada em meio ao preconceito racial e ao desamparo material, o educando reconhece o valor irredutível da diversidade, da resistência negra e da soberania da criação livre."
    }
]

# Matriz determinística padrão 20 para balanceamento perfeito (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def aplicar_balanceamento(questoes):
    assert len(GABARITO_ALVO) == 60
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 48: {dict(contagem)}")
    
    questoes_balanceadas = []
    for i, q in enumerate(questoes):
        nova_q = dict(q)
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"]
        
        if alvo != orig:
            novas_alt = dict(q["alternativas"])
            texto_correto = q["alternativas"][orig]
            texto_alvo = q["alternativas"][alvo]
            
            novas_alt[alvo] = texto_correto
            novas_alt[orig] = texto_alvo
            
            nova_q["alternativas"] = novas_alt
            nova_q["gabarito"] = alvo
        else:
            nova_q["alternativas"] = dict(q["alternativas"])
            nova_q["gabarito"] = orig
            
        questoes_balanceadas.append(nova_q)
        
    return questoes_balanceadas

def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "Parnasianismo e Simbolismo: O Rigor da Forma Esculpida versus a Musicalidade e a Transcendência Negra"')
    md.append('ebook_fonte: "em-lp-c48-obj1-parnasianismo-bilac-simbolismo-cruz-e-sousa.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: Parnasianismo e Simbolismo: O Rigor da Forma Esculpida versus a Musicalidade e a Transcendência Negra")
    md.append("")
    
    for i, q in enumerate(questoes, 1):
        if i == 1:
            md.append("## Nível Básico (Questões 1-20)")
            md.append("")
        elif i == 21:
            md.append("## Nível Intermediário (Questões 21-40)")
            md.append("")
        elif i == 41:
            md.append("## Nível Difícil (Questões 41-60)")
            md.append("")
            
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"### Questão {i}")
        md.append("")
        md.append(q["enunciado"])
        md.append("")
        for opt in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt}) {q['alternativas'][opt]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            md.append(f"**Resolução Detalhada:**")
            md.append(q["resolucao"])
        else:
            md.append(f"**Resolução:** {q['resolucao']}")
        md.append("")
        
    md.append("## Referências")
    md.append("")
    md.append("- BILAC, Olavo. *Poesias*. Edição comentada de Alexei Bueno. Rio de Janeiro: Nova Aguilar, 2006.")
    md.append("- BOSI, Alfredo. *História Concisa da Literatura Brasileira*. 50. ed. São Paulo: Cultrix, 2015.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *O Significado de Cruz e Sousa*. In: *Vários Escritos*. 4. ed. São Paulo: Duas Cidades; Ouro sobre Azul, 2004.")
    md.append("- SOUSA, Cruz e. *Poesia Completa*. Edição crítica com introdução e notas de Lauro Junkes. Florianópolis: Fundação Catarinense de Cultura, 1993.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = aplicar_balanceamento(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # 1. Checagem preventiva contra R$
    if "R$" in conteudo_md:
        raise ValueError("ERRO: Detectada menção a R$ no conteúdo!")
        
    # 2. Checagem preventiva contra Blacklist
    blacklist = [
        r'\bsupracitad\w*\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se que a assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno tocante a\b', r'\batinente\b',
        r'\bconcernente\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind[ií]ve\w*\b', r'\binexor[aá]ve\w*\b',
        r'\bidiossincrasi\w*\b', r'\ban[aá]tema\b', r'\bprerrogativ\w*\b',
        r'\bcorrobor\w*\b', r'\bintr[ií]nsec\w*\b', r'\bextr[ií]nsec\w*\b',
        r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b',
        r'\bmitig\w*\b', r'\bfoment\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bepistemol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\baxiol[oó]gic\w*\b',
        r'\bteleol[oó]gic\w*\b', r'\bhermen[eê]utic\w*\b', r'\bproped[eê]utic\w*\b',
        r'\bvern[aá]cul\w*\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b', r'\baqueloutro\b'
    ]
    for termo in blacklist:
        matches = re.findall(termo, conteudo_md, re.IGNORECASE)
        if matches:
            raise ValueError(f"ERRO: Detectado termo proibido da Blacklist: '{matches[0]}'")
            
    # 3. Checagem preventiva de diversidade de modelos
    prefixes = []
    for q in questoes:
        words = q["enunciado"].strip().split()
        prefix = " ".join(words[:3]).lower()
        prefixes.append(prefix)
    counts = Counter(prefixes)
    for p, c in counts.items():
        if c > 6:
            raise ValueError(f"ERRO: Falta de diversidade! Prefixo '{p}' repetiu-se {c} vezes (máximo permitido é 6).")
            
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c48.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-48-parnasianismo-simbolismo/ebooks/em-lp-c48-obj1-parnasianismo-bilac-simbolismo-cruz-e-sousa-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 48 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()
