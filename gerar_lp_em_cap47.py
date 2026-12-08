# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 47: O Naturalismo no Brasil: O Determinismo Cientificista, Zoomorfização e as Patologias Coletivas em Aluísio Azevedo e Contemporâneos
Objeto de Conhecimento: O Naturalismo no Brasil: O Determinismo Cientificista, Zoomorfização e as Patologias Coletivas em Aluísio Azevedo e Contemporâneos
E-book Fonte: em-lp-c47-obj1-naturalismo-aluisio-azevedo-adolfo-caminha-pompeia.md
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
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A formulação teórica que concebeu o romance como um laboratório experimental e o escritor como cientista anatomista foi desenvolvida por:",
        "alternativas": {
            "a": "Émile Zola, em sua obra teórica 'O Romance Experimental'.",
            "b": "Hippolyte Taine, no estudo sobre o determinismo do meio e da raça.",
            "c": "Auguste Comte, em seus ensaios sobre o Positivismo e a física social.",
            "d": "Cesare Lombroso, em tratados médicos sobre a criminologia e a frenologia.",
            "e": "Charles Darwin, em pesquisas empíricas sobre a seleção natural das espécies."
        },
        "gabarito": "a",
        "resolucao": "Em 1880, o escritor francês Émile Zola publicou 'O Romance Experimental', obra na qual defendeu a aplicação do método experimental da medicina e da fisiologia à criação literária."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Segundo a teoria determinista formulada pelo pensador francês Hippolyte Taine, o comportamento do ser humano é fatalmente determinado por:",
        "alternativas": {
            "a": "Três forças conjugadas: o Meio físico/social, a Raça/hereditariedade e o Momento histórico.",
            "b": "O livre-arbítrio individual iluminado pela oração espiritual e pelas graças divinas.",
            "c": "O alinhamento místico dos astros e signos do zodíaco no instante do nascimento.",
            "d": "A vontade consciente do governante soberano expressa em decretos de lei marcial.",
            "e": "Os votos de castidade e abnegação material firmados em templos monásticos medievais."
        },
        "gabarito": "a",
        "resolucao": "Hippolyte Taine estabeleceu a tríade determinista: o Meio (ambiente físico e social), a Raça (carga genética) e o Momento (circunstância histórica de sua época)."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O procedimento estilístico típico do Naturalismo que descreve comportamentos, impulsos e traços humanos por meio de analogias com o reino animal chama-se:",
        "alternativas": {
            "a": "Zoomorfização.",
            "b": "Prosopopeia mitológica.",
            "c": "Hipérbato clássico.",
            "d": "Eufemismo cortês.",
            "e": "Sinédoque gramatical."
        },
        "gabarito": "a",
        "resolucao": "A zoomorfização (ou animalização) consiste em descrever as personagens humanas sob termos e comportamentos animais (macho, fêmea, cio, focinhar, rastejar), ressaltando a primazia dos instintos biológicos."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O romance de combate social que marca a introdução oficial do Naturalismo na literatura brasileira em 1881 intitula-se:",
        "alternativas": {
            "a": "'O Mulato', de Aluísio Azevedo.",
            "b": "'O Ateneu', de Raul Pompéia.",
            "c": "'Bom-Crioulo', de Adolfo Caminha.",
            "d": "'Memórias de um Sargento de Milícias', de Manuel Antônio de Almeida.",
            "e": "'Iracema', de José de Alencar."
        },
        "gabarito": "a",
        "resolucao": "Publicado em 1881 em São Luís do Maranhão, 'O Mulato', de Aluísio Azevedo, é considerado o romance pioneiro do Naturalismo brasileiro, denunciando o preconceito racial provinciano."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A obra-prima máxima do Naturalismo brasileiro, publicada por Aluísio Azevedo em 1890 retratando a vida coletiva em uma estalagem carioca, é:",
        "alternativas": {
            "a": "'O Cortiço'.",
            "b": "'Casa de Pensão'.",
            "c": "'O Homem'.",
            "d": "'Lívia'.",
            "e": "'O Coruja'."
        },
        "gabarito": "a",
        "resolucao": "'O Cortiço' (1890) é a obra monumental de Aluísio Azevedo, considerada a expressão mais perfeita da estética naturalista nas letras brasileiras."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Em 'O Cortiço', a estalagem de cem casinhas de aluguel erguida no bairro de Botafogo é descrita pelo narrador como:",
        "alternativas": {
            "a": "Um verdadeiro organismo vivo que respira, fermenta, transpira e atua como protagonista coletivo.",
            "b": "Um palácio renascentista silencioso onde nobres da corte descansavam durante os bailes régios.",
            "c": "Um quartel de infantaria britânica dotado de estrita disciplina militar e dormitórios climatizados.",
            "d": "Um templo budista dedicado a rituais de meditação solitária e jejuns prolongados.",
            "e": "Um monumento arqueológico indígena intacto construído antes da chegada da esquadra de Cabral."
        },
        "gabarito": "a",
        "resolucao": "O cortiço é animado pelo narrador: ele acorda abrindo janelas como bocas, fermenta e adquire os traços de um monstro biológico dinâmico que devora e molda seus moradores."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A personagem de 'O Cortiço' que exemplifica a tese determinista da corrupção moral pelo meio tropical e pela sensualidade do samba é:",
        "alternativas": {
            "a": "O operário português Jerônimo.",
            "b": "O fidalgo comendador Miranda.",
            "c": "O estudante seminarista Sérgio.",
            "d": "O diretor Aristarco de Ramos.",
            "e": "O grumete loiro Aleixo."
        },
        "gabarito": "a",
        "resolucao": "Jerônimo chega ao Brasil como trabalhador dedicado e fiel, mas sob o influxo do clima quente, do álcool e da paixão física por Rita Baiana, assassina o rival e torna-se vadio."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O proprietário da venda, da pedreira e das casinhas de 'O Cortiço', que simboliza a ambição cega pela acumulação de riqueza, é:",
        "alternativas": {
            "a": "João Romão.",
            "b": "Firmo.",
            "c": "Henrique.",
            "d": "Américo.",
            "e": "Cândido Neves."
        },
        "gabarito": "a",
        "resolucao": "João Romão é o comerciante português avarento e inescrupuloso que rouba materiais, explora empregados e constrói seu império financeiro à custa de traições e usura."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A quitandeira escravizada de 'O Cortiço' que ajuda João Romão a construir sua fortuna trabalhando sem descanso e se suicida ao ser delatada à polícia é:",
        "alternativas": {
            "a": "Bertoleza.",
            "b": "Rita Baiana.",
            "c": "Piedade.",
            "d": "Dona Estela.",
            "e": "Florinda."
        },
        "gabarito": "a",
        "resolucao": "Bertoleza acreditava ter sido alforriada por João Romão; quando este decide casar-se com uma jovem rica e a entrega de volta ao cativeiro, ela corta o próprio ventre com a faca de cozinha."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Em 'O Cortiço', o vizinho aristocrata cuja presença em um belo sobrado desperta a inveja e a ambição de ascensão social de João Romão é:",
        "alternativas": {
            "a": "O negociante Miranda.",
            "b": "O Dr. Simão Bacamarte.",
            "c": "O Major Vidigal.",
            "d": "O marinheiro Amaro.",
            "e": "O Conselheiro Aires."
        },
        "gabarito": "a",
        "resolucao": "Miranda é o comerciante português que possui título de comendador e vive no sobrado vizinho com a esposa Estela e a filha Zulmira, tornando-se o modelo de prestígio invejado por João Romão."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O capoeirista mulato, amante de Rita Baiana e rival amoroso do português Jerônimo em 'O Cortiço', chama-se:",
        "alternativas": {
            "a": "Firmo.",
            "b": "Leonardo.",
            "c": "Prudêncio.",
            "d": "Túlio.",
            "e": "Arnaldo."
        },
        "gabarito": "a",
        "resolucao": "Firmo é o capoeira ágil que toca violão e namora Rita Baiana; entra em violento confronto físico com Jerônimo e acaba sendo assassinado pelo português em uma emboscada."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O célebre romance memorialista 'O Ateneu' (1888), ambientado em um internato escolar carioca, foi escrito por:",
        "alternativas": {
            "a": "Raul Pompéia.",
            "b": "Aluísio Azevedo.",
            "c": "Adolfo Caminha.",
            "d": "Machado de Assis.",
            "e": "Inglês de Sousa."
        },
        "gabarito": "a",
        "resolucao": "Raul Pompéia (1863-1895) é o autor de 'O Ateneu', romance magistral que recria com olhar crítico e hipersensível o ambiente fechado de um colégio aristocrático."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Em 'O Ateneu', a frase célebre dita pelo pai do protagonista ao deixá-lo no portão do colégio é:",
        "alternativas": {
            "a": "'Vais encontrar o mundo, disse-me meu pai à porta do Ateneu. Coragem para a luta!'",
            "b": "'Lembra-te de que a glória das armas é o único dever sagrado da nobreza cristã.'",
            "c": "'Volta vitorioso com medalhas de ouro ou nunca mais pisarás no limiar de minha casa.'",
            "d": "'Estuda a gramática latina para seres ordenado sacerdote na catedral metropolitana.'",
            "e": "'Guarda o dinheiro das mensalidades e abre uma casa comercial na praça do comércio.'"
        },
        "gabarito": "a",
        "resolucao": "A abertura de 'O Ateneu' consagra a frase do pai de Sérgio, que estabelece a tese da obra: o internato não é um refúgio didático calmo, mas uma miniatura violenta do mundo real de disputas."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O diretor soberano, vaidoso e autoritário que comanda com teatralidade o Colégio Ateneu chama-se:",
        "alternativas": {
            "a": "Aristarco Argolo de Ramos.",
            "b": "Simão Bacamarte.",
            "c": "Bento Santiago.",
            "d": "Major Vidigal.",
            "e": "Lobo Neves."
        },
        "gabarito": "a",
        "resolucao": "Aristarco é o proprietário e diretor do Ateneu, figura imponente e exibicionista que personifica o marketing hipócrita e o autoritarismo da elite imperial."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O romance 'Bom-Crioulo' (1895), considerado pioneiro ao trazer a temática homossexual para a literatura de ficção, foi escrito por:",
        "alternativas": {
            "a": "Adolfo Caminha.",
            "b": "Aluísio Azevedo.",
            "c": "Raul Pompéia.",
            "d": "Cruz e Sousa.",
            "e": "Olavo Bilac."
        },
        "gabarito": "a",
        "resolucao": "O escritor e oficial da Marinha Adolfo Caminha (1867-1897) escreveu 'Bom-Crioulo', romance de forte audácia temática publicado no início da República."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A grande novidade e ousadia temática trazida por 'Bom-Crioulo' à literatura de sua época foi a abordagem central de:",
        "alternativas": {
            "a": "Uma relação homoafetiva aberta entre dois homens (o marinheiro Amaro e o grumete Aleixo).",
            "b": "Uma expedição científica pelos glaciares da Antártida financiada pela marinha de guerra.",
            "c": "A colonização militar de ilhas desabitadas do Oceano Pacífico pela esquadra brasileira.",
            "d": "A invenção de submarinos nucleares armados para combater piratas em portos africanos.",
            "e": "O cotidiano bucólico de pastores que cultivavam oliveiras nas serras da província do Rio Grande."
        },
        "gabarito": "a",
        "resolucao": "'Bom-Crioulo' foi o primeiro romance na literatura brasileira e um dos primeiros no mundo ocidental a colocar o amor homossexual masculino no primeiro plano da trama."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Em 'Bom-Crioulo', os dois marinheiros cujo envolvimento amoroso conduz ao desenlace trágico são:",
        "alternativas": {
            "a": "O marinheiro negro Amaro e o grumete branco Aleixo.",
            "b": "O comandante Custódio e o timoneiro Barata.",
            "c": "O piloto Miranda e o cozinheiro Jerônimo.",
            "d": "O sargento Vidigal e o cabo Leonardo.",
            "e": "O voluntário Pedro e o alferes Paulo."
        },
        "gabarito": "a",
        "resolucao": "Amaro (chamado de Bom-Crioulo, ex-escravo de compleição atlética) apaixona-se pelo jovem e franzino grumete Aleixo, alugando um quarto em terra para viverem juntos."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O pavor social e sanitário que mobilizava as classes dominantes do Rio de Janeiro no final do século XIX e que se reflete em 'O Cortiço' decorria de:",
        "alternativas": {
            "a": "Epidemias recorrentes de febre amarela, cólera e varíola atribuídas à insalubridade das habitações coletivas.",
            "b": "Invasões armadas de tropas da marinha francesa exigindo o pagamento de dívidas aduaneiras.",
            "c": "Terremotos de grande magnitude que destruíam os diques de proteção da Baía de Guanabara.",
            "d": "A escassez generalizada de café nos mercados mundiais provocada por pragas agrícolas.",
            "e": "A proibição de importação de livros didáticos em virtude de acordos diplomáticos com a Inglaterra."
        },
        "gabarito": "a",
        "resolucao": "A elite carioca temia as epidemias tropicais anuais; médicos higienistas consideravam os cortiços focos de miasmas e contaminação biológica e moral para a cidade."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O desfecho trágico e apocalíptico do Colégio Ateneu no romance de Raul Pompéia concretiza-se através de:",
        "alternativas": {
            "a": "Um incêndio devastador provocado deliberadamente pelo aluno revoltado Américo.",
            "b": "Um bombardeio naval ordenado por almirantes legalistas durante a Revolta da Armada.",
            "c": "A falência bancária provocada pelo desvio de mensalidades pelo tesoureiro da escola.",
            "d": "A interdição sanitária do prédio pela polícia médica após surto de peste bubônica.",
            "e": "Uma inundação repentina causada pelo transbordamento do Rio Carioca na estação das chuvas."
        },
        "gabarito": "a",
        "resolucao": "No final de 'O Ateneu', o colégio é consumido pelas chamas provocadas pelo estudante Américo, reduzindo a cinzas o império pedagógico e as glórias ilusórias de Aristarco."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Ao comparar os cenários do Realismo machadiano e do Naturalismo de Aluísio Azevedo, observa-se que:",
        "alternativas": {
            "a": "Machado focaliza os salões e gabinetes da burguesia e corte, enquanto Aluísio desce aos cortiços e à plebe urbana.",
            "b": "Machado retrata exclusivamente aldeias indígenas, enquanto Aluísio ambienta suas tramas no interior dos pampas.",
            "c": "Machado escreve sobre batalhas medievais na Escócia, enquanto Aluísio foca expedições de bandeirantes paulistas.",
            "d": "Ambos os autores recusam qualquer cenário urbano e situam seus livros em mosteiros isolados da Europa.",
            "e": "Machado aborda operários fabris do porto, enquanto Aluísio escreve biografias formais de imperadores romanos."
        },
        "gabarito": "a",
        "resolucao": "A espacialidade reflete as diferenças estéticas: Machado investiga a alta corte, a política imperial e a classe proprietária; o Naturalismo de Aluísio mergulha na promiscuidade das habitações populares coletivas."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Relações de causa-efeito, comparação entre modelos e contextualização socioliterária.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Na descrição do despertar do cortiço, o narrador de Aluísio Azevedo afirma que a massa humana fervilhava como 'um formigueiro assanhado sobre um monte de esterco'. Esse recurso visa:",
        "alternativas": {
            "a": "Reduzir a população periférica à escala de insetos repugnantes, enfatizando o primado biológico e a degradação ambiental.",
            "b": "Elogiar a organização harmônica e a cooperação voluntária dos trabalhadores comunitários da cidade.",
            "c": "Provar que os habitantes da estalagem possuíam profundos conhecimentos de entomologia e agronomia moderna.",
            "d": "Ironizar o descaso da monarquia portuguesa perante a exportação de produtos agrícolas para o exterior.",
            "e": "Copiar a poesia pastoral clássica do Arcadismo italiano sem acrescentar nenhum elemento de denúncia urbana."
        },
        "gabarito": "a",
        "resolucao": "A metáfora do formigueiro sobre esterco é o ápice da zoomorfização naturalista: os homens perdem sua individualidade espiritual e são rebaixados a seres biológicos rastejantes gerados pelo meio pútrido."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Na cena do samba em 'O Cortiço', o violão arrebentado de Firmo e os meneios sensuais de Rita Baiana exercem sobre Jerônimo o efeito de:",
        "alternativas": {
            "a": "Um catalisador químico e fisiológico que desperta seus instintos sexuais reprimidos, rompendo suas amarras morais europeias.",
            "b": "Uma lição acadêmica sobre a história dos instrumentos de corda nas cortes renascentistas de Lisboa.",
            "c": "Um motivo de vergonha e repugnância que o faz retornar imediatamente com sua esposa para o norte de Portugal.",
            "d": "Um incentivo patriótico para que ele se aliste voluntariamente como soldado da infantaria da Guarda Nacional.",
            "e": "Uma revelação mística cristã que o conduz ao sacerdócio franciscano e ao desapego de bens materiais."
        },
        "gabarito": "a",
        "resolucao": "O Naturalismo trata o desejo como reação hormonal e fisiológica incontrolável: o calor, os aromas de suor e a música sincopada operam como forças irresistíveis que desmoronam a temperança civilizada de Jerônimo."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "No encerramento de 'O Cortiço', logo após provocar o suicídio da escravizada Bertoleza, João Romão recebe uma comissão abolicionista que o homenageia. A ironia dessa cena denuncia:",
        "alternativas": {
            "a": "A hipocrisia e a farsa da sociedade burguesa, que condecora como filantropo um explorador cruel responsável pela morte da companheira negra.",
            "b": "A competência da polícia imperial que investigou com rapidez o paradeiro dos verdadeiros assassinos de Bertoleza.",
            "c": "O arrependimento sincero do taverneiro que decide fundar asilos para escravizados libertos da província.",
            "d": "A vitória dos ideais socialistas e a distribuição gratuita das casinhas do cortiço entre os operários da pedreira.",
            "e": "A proibição total do comércio de carnes e peixes na capital imperial por determinação judicial."
        },
        "gabarito": "a",
        "resolucao": "Aluísio Azevedo constrói um desfecho de implacável crítica social: enquanto o cadáver ensanguentado de Bertoleza jaz no chão, os cavalheiros da corte batem palmas para João Romão, evidenciando o cinismo das elites."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A caracterização de Rita Baiana em 'O Cortiço' sintetiza a visão do determinismo oitocentista sobre a mulher mestiça brasileira ao associá-la a:",
        "alternativas": {
            "a": "Uma força sensual avassaladora, ligada aos ritmos da terra tropical e capaz de dominar a racionalidade dos homens brancos.",
            "b": "Uma nobre dama aristocrática tímida e reclusa que obedecia cegamente aos manuais de etiqueta de salões parisienses.",
            "c": "Uma guerreira mitológica grega armada de escudo e lança que liderava exércitos em batalhas oceânicas.",
            "d": "Uma professora primária austera que combatia a prática de danças e cantigas populares nas ruas do Rio de Janeiro.",
            "e": "Uma comerciante estrangeira que recusava qualquer contato físico com moradores do bairro de Botafogo."
        },
        "gabarito": "a",
        "resolucao": "Rita Baiana encarna o estereótipo naturalista do trópico: descrita como fêmea instintiva, aromática e magnética, sua presença catalisa a perda do autocontrole dos homens europeus que se aproximam dela."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A divisão espacial entre o sobrado fidalgo de Miranda e o cortiço de João Romão representa no romance a tensão entre:",
        "alternativas": {
            "a": "A aristocracia tradicional com títulos nobiliárquicos e o capitalismo burguês emergente baseado na exploração popular.",
            "b": "As colônias agrícolas alemãs do sul e os engenhos de açúcar decadentes da Zona da Mata pernambucana.",
            "c": "Os fortes militares costeiros e as aldeias indígenas isoladas nos sertões do Ceará.",
            "d": "Os portos marítimos mercantis britânicos e as fazendas de gado bovino do interior de Minas Gerais.",
            "e": "Os monastérios beneditinos de oração e as escolas públicas primárias laicas fundadas pelo Império."
        },
        "gabarito": "a",
        "resolucao": "O sobrado de Miranda (prestígio social, título de comendador, fidalguia) e o cortiço de João Romão (lama, dinheiro acumulado, dinamismo capitalista) travam uma disputa que culmina no casamento de João Romão com a herdeira do sobrado."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Quando o narrador de 'O Cortiço' se refere a Jerônimo e Rita Baiana como 'o macho' e 'a fêmea', ele adota uma linguagem informada por:",
        "alternativas": {
            "a": "Conceitos da biologia evolucionista e da zoologia, anulando a dimensão espiritual e moral do relacionamento amoroso.",
            "b": "Regras da poesia trovadoresca galego-portuguesa dedicadas ao amor cortês das cantigas de amor medievais.",
            "c": "Doutrinas eclesiásticas tridentinas que exigiam a separação rigorosa de homens e mulheres nos lares.",
            "d": "Manuais de pedagogia militar britânicos voltados ao treinamento físico de soldados das tropas navais.",
            "e": "Tratados de astronomia renascentista que descreviam a rotação dos planetas ao redor do sol."
        },
        "gabarito": "a",
        "resolucao": "O léxico biológico ('macho', 'fêmea', 'cio') cumpre a tese cientificista de que a atração sexual humana é, em última instância, idêntica à reprodução animal dos mamíferos, despida de espiritualidade transcendental."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Em 'O Ateneu', o microcosmo do colégio interno dirigido por Aristarco funciona alegoricamente como representação de:",
        "alternativas": {
            "a": "A sociedade brasileira do Segundo Reinado, marcada pela hipocrisia das elites, pelo clientelismo e pela submissão do fraco ao forte.",
            "b": "Uma república operária autônoma onde todos os estudantes exerciam a democracia direta e participativa.",
            "c": "Um quartel de treinamento guerrilheiro voltado à libertação armada de colônias europeias na África.",
            "d": "Um templo monástico onde se preservavam intactos os valores da cavalaria andante do rei Artur.",
            "e": "Uma fazenda modelo de café voltada à substituição voluntária da mão de obra escrava pelo trabalho livre assalariado."
        },
        "gabarito": "a",
        "resolucao": "Raul Pompéia concebeu o Ateneu como um espelho deformador e cruel da sociedade imperial: a tirania de Aristarco, as bajulações dos alunos ricos e as violências sofridas pelos mais fracos reproduzem a ordem social externa."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A teoria da criminologia positivista de Cesare Lombroso exerceu influência direta sobre a prosa naturalista brasileira ao postular que:",
        "alternativas": {
            "a": "Certos indivíduos nascem predestinados à delinquência e ao crime devido a anomalias físicas e anatômicas hereditárias.",
            "b": "O crime é uma invenção artificial das leis jurídicas que não causa nenhum prejuízo material à coletividade.",
            "c": "A criminalidade pode ser eliminada instantaneamente por meio da prática diária de leitura de poemas líricos.",
            "d": "Todos os seres humanos possuem a mesma bondade natural inata que nunca se altera sob nenhuma circunstância.",
            "e": "Os delitos violentos devem ser perdoados pelo Estado desde que o infrator pague fiança aos bancos da corte."
        },
        "gabarito": "a",
        "resolucao": "Lombroso defendia a tese do 'criminoso nato', afirmando que a mandíbula proeminente, a assimetria craniana e traços físicos atávicos indicavam a predisposição inata para o crime, tese assimilada pelos naturalistas da época."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A destruição policial violenta do célebre cortiço Cabeça de Porco pelo prefeito Barata Ribeiro em 1893 guarda conexão histórica com 'O Cortiço' porque:",
        "alternativas": {
            "a": "Espelha a política higienista das elites que expulsava os pobres das áreas centrais do Rio, forçando a ocupação dos primeiros morros e favelas.",
            "b": "Comprova que as habitações coletivas eram protegidas pelo governo monárquico como patrimônio histórico nacional.",
            "c": "Demonstra o fracasso dos planos de imigração europeia subsidiada para as lavouras cafeeiras do interior paulista.",
            "d": "Resultou na concessão de indenizações financeiras vultosas aos ex-escravizados pelo Ministério da Fazenda.",
            "e": "Determinou a extinção definitiva de todas as corporações policiais militares da cidade do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "A demolição do Cabeça de Porco em 1893 desalojou milhares de trabalhadores pobres, que subiram o Morro da Providência (a primeira favela carioca), comprovando como a ficção de Aluísio capturava o drama real da segregação urbana."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "No romance 'Bom-Crioulo', a atração amorosa entre homens é tratada pelo narrador de Adolfo Caminha sob a ótica da época como:",
        "alternativas": {
            "a": "Uma patologia médica e aberração biológica impulsionada pelo confinamento militar em alto-mar e pela bebida alcoólica.",
            "b": "Um sacramento espiritual sublime abençoado pelos bispos da congregação dos jesuítas na corte imperial.",
            "c": "Um direito civil moderno regulamentado em cláusulas pétreas pela Constituição Republicana de 1891.",
            "d": "Uma estratégia militar planejada pelos comandantes de navios de guerra para elevar a coragem dos marinheiros.",
            "e": "Um jogo dramático inofensivo encenado por atores de companhias teatrais itinerantes de passagem pelo porto."
        },
        "gabarito": "a",
        "resolucao": "Embora pioneiro na representação do amor homossexual, Adolfo Caminha estava preso à cosmovisão médica determinista do século XIX, classificando o desejo como doença, tara fisiológica e desvio fatal da natureza."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A descrição detalhada dos castigos com a chibata sofridos pelo marinheiro Amaro a bordo da corveta em 'Bom-Crioulo' cumpre o papel de:",
        "alternativas": {
            "a": "Denunciar a brutalidade dos métodos disciplinares e a herança escravocrata preservada nas forças armadas do início da República.",
            "b": "Exaltar o heroísmo dos oficiais que mantinham a ordem naval com base nos manuais de cavalaria britânicos.",
            "c": "Comprovar que os marinheiros negros recebiam salários generosos e promoções imediatas por mérito técnico.",
            "d": "Justificar a legalidade da tortura física como método moderno de reeducação pedagógica de voluntários da marinha.",
            "e": "Divertir o público leitor com relatos cômicos e farsescos sobre as rotinas de limpeza do convés da embarcação."
        },
        "gabarito": "a",
        "resolucao": "Caminha expõe com crueza a permanência da violência física do tronco e da chibata sobre corpos negros na Marinha republicana, antecipando em quinze anos a insurreição histórica da Revolta da Chibata (1910)."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A linguagem de Raul Pompéia em 'O Ateneu' ultrapassa a frieza do romance experimental clássico ao incorporar traços de:",
        "alternativas": {
            "a": "Impressionismo sensorial e Expressionismo grotesco, com metáforas carregadas de subjetivismo e atmosfera nervosa.",
            "b": "Crônica jornalística esportiva despretensiosa com foco em regatas e partidas de futebol nos fins de semana.",
            "c": "Fábula infantil medieval rimada em redondilhas com animais falantes que ensinam moral cristã aos jovens.",
            "d": "Tratado militar de navegação à vela com tabelas matemáticas de velocidade e ventos da costa atlântica.",
            "e": "Manuais forenses de redação jurídica oficial de petições para julgamento de litígios comerciais de café."
        },
        "gabarito": "a",
        "resolucao": "Raul Pompéia não é um naturalista mecânico: sua prosa é hipersensível, poética, expressionista e deformadora, capturando as impressões fugazes da memória ferida de Sérgio diante da hipocrisia do internato."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A trajetória da jovem Pombinha em 'O Cortiço' — que passa de moça pura e letrada a prostituta de luxo — exemplifica a tese naturalista de que:",
        "alternativas": {
            "a": "O meio promíscuo e corruptor do cortiço contamina inevitavelmente até as criaturas de melhor índole e educação.",
            "b": "O estudo formal e o domínio da escrita impedem qualquer desvio moral na vida dos habitantes da periferia.",
            "c": "As famílias ricas de Botafogo adotavam jovens pobres para garantir seu ingresso em conventos europeus.",
            "d": "A emancipação feminina no século XIX decorria exclusivamente de decisões judiciais tomadas em tribunais da corte.",
            "e": "A leitura de romances românticos tornava as jovens imunes a doenças infecciosas e influências ambientais."
        },
        "gabarito": "a",
        "resolucao": "Pombinha era a esperança de elevação do cortiço por saber ler e escrever; contudo, a atração física exercida pela cortesã Léonie e a atmosfera sensual do meio corrompem sua inocência, demonstrando o poder determinista do ambiente."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "No romance naturalista, a soberania moral do indivíduo é constantemente negada porque as ações das personagens decorrem de:",
        "alternativas": {
            "a": "Impulsos fisiológicos inconscientes, necessidades biológicas da carne e pressões esmagadoras do meio físico.",
            "b": "Decisões racionais e altruístas baseadas em estudos profundos de tratados de filosofia ética alemã.",
            "c": "Mandamentos teológicos transmitidos por aparições de anjos que fiscalizam as condutas cotidianas na corte.",
            "d": "Conselhos imparciais dados por juízes de paz que pacificavam brigas familiares em audiências públicas.",
            "e": "Planejamentos financeiros elaborados por contadores para garantir a aposentadoria precoce dos operários."
        },
        "gabarito": "a",
        "resolucao": "O Naturalismo abole o livre-arbítrio: as personagens agem empurradas pela fome, pelo desejo sexual, pela fúria ou pelo instinto de conservação, funcionando como autômatos biológicos condicionados pelo meio."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Em contraposição ao Naturalismo biológico de Aluísio Azevedo, o Realismo de Machado de Assis investiga preferencialmente:",
        "alternativas": {
            "a": "As motivações psicológicas sutis, o autoengano, a vaidade social e a dubiedade moral dos indivíduos.",
            "b": "As anomalias anatômicas do crânio e as características genéticas transmitidas pelos laços de sangue familiar.",
            "c": "A temperatura e a umidade do ar como fatores determinantes de epidemias contagiosas nos portos.",
            "d": "A agressividade dos instintos carnais em brigas coletivas entre operários em praças de feira.",
            "e": "Os métodos laboratoriais de dissecação de cadáveres humanos em hospitais militares de campanha."
        },
        "gabarito": "a",
        "resolucao": "Machado não adota o determinismo biológico nem disseca vícios fisiológicos grosseiros; sua lupa volta-se para a alma, para a máscara social, para a hipocrisia bem-educada e para a ironia das relações de poder."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O casamento planejado entre o taverneiro João Romão e a jovem Zulmira, filha do fidalgo Miranda, representa no enredo de 'O Cortiço':",
        "alternativas": {
            "a": "A aliança entre o capital mercantil acumulado com usura e o prestígio nobiliárquico tradicional da sociedade imperial.",
            "b": "O triunfo do amor romântico desinteressado que supera todas as diferenças financeiras entre os amantes.",
            "c": "A falência irremediável das finanças de João Romão que é obrigado a trabalhar como empregado de Miranda.",
            "d": "A exigência eclesiástica que proibia o comércio de gêneros alimentícios por homens que permanecessem solteiros.",
            "e": "A celebração da abolição irrestrita da escravidão com a doação das terras da pedreira aos cativos da paróquia."
        },
        "gabarito": "a",
        "resolucao": "O enlace entre João Romão e Zulmira sela o pacto de classes do Segundo Reinado: o dinheiro sujo do cortiço compra o brasão nobiliárquico do comendador Miranda, legitimando o novo rico nos salões da corte."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A personagem Marciana, lavadeira negra de gênio explosivo apelidada de 'Bruxa', cumpre na dinâmica de 'O Cortiço' o papel de:",
        "alternativas": {
            "a": "Personificar a violência instintiva e a histeria desencadeadas pelas condições precárias e conflituosas da vida na estalagem.",
            "b": "Representar a santa virtuosa que mantinha a concórdia entre todas as vizinhas com orações em dias de tempestade.",
            "c": "Atuar como a médica formada que aplicava vacinas contra febre amarela nos operários da pedreira de Botafogo.",
            "d": "Exercer a função de juíza de paz encarregada de distribuir alforrias concedidas pela imperatriz Teresa Cristina.",
            "e": "Liderar a comissão de damas da alta sociedade que organizava bazares beneficentes nas portas das igrejas."
        },
        "gabarito": "a",
        "resolucao": "Marciana é a personificação da fúria histérica e descontrolada: vive em atrito com as vizinhas, descarrega acessos de violência sobre a filha Florinda e representa o desequilíbrio psíquico forjado pelo meio insalubre."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "As teses pseudocientíficas do final do século XIX defendidas por médicos como Nina Rodrigues no Brasil associavam a miscigenação racial a:",
        "alternativas": {
            "a": "Teorias racistas de degeneração física e instabilidade psicológica, hoje totalmente repudiadas pela ciência moderna.",
            "b": "A garantia biológica de imunidade perpétua a todas as infecções virais tropicais conhecidas na época.",
            "c": "A superioridade intelectual dos povos americanos em relação às academias de ciências da Europa ocidental.",
            "d": "A erradicação definitiva de crimes e conflitos armados no território de todas as províncias do país.",
            "e": "O aumento compulsório da expectativa média de vida de toda a população trabalhadora do campo."
        },
        "gabarito": "a",
        "resolucao": "O racismo cientificista do século XIX via na mestiçagem a causa de supostas anomalias biológicas e fraquezas morais, premissas ideológicas falsas que contaminaram os romances naturalistas da época."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A derrocada da portuguesa Piedade em 'O Cortiço', após ser abandonada por Jerônimo por causa de Rita Baiana, culmina em:",
        "alternativas": {
            "a": "Sua degradação pelo alcoolismo crônico, pela perda do juízo e pela mendicância pelas ruas da capital.",
            "b": "Seu retorno triunfal a Lisboa onde se consagra como cantora de ópera no Teatro Nacional de São Carlos.",
            "c": "Seu casamento milionário com o comendador Miranda após o falecimento da esposa deste.",
            "d": "Sua nomeação como diretora do primeiro colégio público de meninas da paróquia de Botafogo.",
            "e": "Sua liderança em uma revolta armada de operários pedreiros contra os proprietários de terras da região."
        },
        "gabarito": "a",
        "resolucao": "Piedade simboliza a destruição da família imigrante: despedaçada pela traição e sem forças para lutar contra o meio, entrega-se à cachaça, perde a dignidade e termina vagando embriagada pelas sarjetas."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A pompa exibicionista com que o diretor Aristarco conduz os exames públicos e as solenidades no Colégio Ateneu visa principalmente a:",
        "alternativas": {
            "a": "Alimentar sua própria vaidade megalômana e impressionar as famílias ricas da corte para manter o prestígio financeiro da escola.",
            "b": "Distribuir bolsas de estudo gratuitas para os filhos de carpinteiros e operários do cais do porto.",
            "c": "Garantir o anonimato de suas ações para evitar perseguições de facções políticas republicanas rivais.",
            "d": "Treinar os estudantes em métodos secretos de espionagem para atuar em embaixadas do Império no exterior.",
            "e": "Preparar o internato para a conversão compulsória em seminário religioso da ordem dos oratorianos."
        },
        "gabarito": "a",
        "resolucao": "Aristarco é o mestre da encenação e das aparências: utiliza discursos inflamados, banquetes e condecorações públicas para seduzir os pais aristocratas, mascarando a mediocridade e a violência interna de seu estabelecimento."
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
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Examine a descrição das bicas de lavar em 'O Cortiço' e a zoomorfização da massa de lavadeiras. Avalie o procedimento estético em duas etapas:",
        "alternativas": {
            "a": "O texto desconstrói a individualidade dos moradores, rebaixando o trabalho humano a uma atividade mecânica e biológica de sobrevivência coletiva.",
            "b": "O fragmento celebra a autonomia operária como modelo de gestão cooperativa sustentável imune a conflitos sociais.",
            "c": "A descrição foca exclusivamente o preço do sabão e das bacias para instruir comerciantes de secos e molhados do cais.",
            "d": "A cena cumpre a função de exaltar a pureza imaculada e virginal das donzelas pobres da periferia carioca.",
            "e": "O narrador abandona a ficção para transcrever relatórios de inspeção sanitária emitidos pelo Senado da Câmara do Rio."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o rebaixamento zoológico: os seres humanos não são retratados em sua subjetividade individual, mas como engrenagens biológicas ('um formigueiro assanhado') que agem por reflexos coletivos condicionados pelo calor e pela necessidade.\n- **Etapa 2:** Analisar a ideologia higienista: Aluísio Azevedo compartilha o olhar patologizante da elite burguesa da época, enxergando a habitação coletiva como um viveiro bacteriológico onde a promiscuidade e o contato físico degradam a condição humana."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A metamorfose de Jerônimo sob o impacto do meio tropical em 'O Cortiço' demanda uma análise determinista em duas etapas:",
        "alternativas": {
            "a": "A dieta, o calor e a atração física operam uma reprogramação fisiológica que anula sua moral europeia, ilustrando a vitória do meio sobre o indivíduo.",
            "b": "O imigrante enriquece rapidamente e retorna a Portugal para fundar companhias industriais têxteis com apoio da coroa.",
            "c": "A transformação do personagem decorre de uma decisão voluntária e filosófica inspirada em leituras do Iluminismo francês.",
            "d": "Jerônimo é vítima de veneno químico colocado na cachaça por comerciantes concorrentes da pedreira de Botafogo.",
            "e": "A narrativa prova que o clima quente dos trópicos fortalece a virtude cristã e a lealdade conjugal dos colonos europeus."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear os agentes da corrupção biológica: o café forte, a cachaça, a comida condimentada e a música sensual atuam sobre o corpo de Jerônimo, quebrando a disciplina do trabalhador sóbrio do clima temperado.\n- **Etapa 2:** Reconhecer a aplicação da tese determinista: para Aluísio Azevedo, o europeu não resiste à 'selvageria' inebriante do trópico; ao trocar Piedade por Rita Baiana e o trabalho pela vadiagem, Jerônimo materializa a tese de que o ambiente físico e social subjuga fatalmente a cultura e a moral do sujeito."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A tragédia do suicídio de Bertoleza em confronto com a comenda abolicionista entregue a João Romão exige reflexão em duas etapas críticas:",
        "alternativas": {
            "a": "O episódio escancara que a riqueza burguesa se ergueu sobre a pilhagem do corpo escravizado, desmascarando o abolicionismo de fachada das elites.",
            "b": "A morte da personagem é apresentada como um acidente doméstico sem nenhuma conotação com as disputas de classe ou etnia.",
            "c": "A cena comprova a imparcialidade das forças policiais do império que cumpriam mandados judiciais com urbanidade cristã.",
            "d": "A comissão abolicionista descobre a farsa de João Romão no mesmo instante e o conduz preso para as masmorras da corte.",
            "e": "O suicídio de Bertoleza simboliza a reconciliação pacífica entre senhores de terras e ex-cativos após a Lei Áurea."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desvendar a crueldade da acumulação primitiva: João Romão explorou a força de trabalho, o dinheiro e o afeto de Bertoleza para enriquecer; ao atingir o ápice de sua ambição, descarta a companheira negra como se fosse um objeto incômodo.\n- **Etapa 2:** Condenar a farsa moral das classes dirigentes: a entrada em cena dos distintos cavalheiros abolicionistas para prestar homenagem ao explorador no exato instante em que o sangue de Bertoleza escorre na cozinha é o golpe mais virulento de Aluísio Azevedo contra a hipocrisia da elite imperial brasileira."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A desconstrução da inocência infantil no internato aristocrático em 'O Ateneu' articula duas etapas de investigação sociológica:",
        "alternativas": {
            "a": "O colégio funciona como máquina disciplinar violenta que extingue a ingenuidade de Sérgio, forçando-o a aprender o clientelismo e a traição.",
            "b": "O internato proporciona uma vivência pedagógica democrática na qual professores e estudantes compartilham o poder igualmente.",
            "c": "A instituição foca exclusivamente o treinamento atlético de nadadores profissionais para representar o Brasil nas Olimpíadas.",
            "d": "A narrativa demonstra que o isolamento doméstico torna os jovens imunes a qualquer sentimento de inveja ou covardia.",
            "e": "Os estudantes do Ateneu dedicavam-se unicamente à contemplação de gravuras sacras e à cópia manual de tratados em latim."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a perda da pureza infantil: ao ingressar no colégio aos onze anos, Sérgio descobre que a sobrevivência depende de alianças fisiológicas, da adulação de protetores mais velhos e da hipocrisia de grupo.\n- **Etapa 2:** Compreender a metáfora do microcosmo: Raul Pompéia demonstra que o sistema educacional da elite imperial não educava para a virtude, mas treinava os jovens burgueses na arte cínica de dominar, mentir e pisar no semelhante para triunfar na vida pública."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A avaliação crítica de 'Bom-Crioulo' no contexto da literatura oitocentista brasileira desdobra-se em duas etapas históricas:",
        "alternativas": {
            "a": "A obra revela coragem inédita ao trazer a homoafetividade para o centro do romance, embora permaneça prisioneira do jargão médico patologizante da época.",
            "b": "O livro é um manifesto anarquista que incitava os marinheiros a sabotarem todos os navios de guerra da recém-fundada República.",
            "c": "A narrativa confirma a tese de que a homossexualidade era inexistente nas forças armadas do final do século XIX.",
            "d": "O autor utiliza a trama apenas como pretexto didático para ensinar termos náuticos e nós de marinharia aos leitores jovens.",
            "e": "O romance foi aclamado por bispos e sacerdotes da corte como modelo sagrado de literatura moral e edificante."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o pioneirismo temático audacioso: Adolfo Caminha rompeu o tabu absoluto da época ao narrar com crueza a atração amorosa e física entre dois marinheiros em um meio militar hostil.\n- **Etapa 2:** Identificar os limites ideológicos de seu tempo: por estar imbuído do cientificismo naturalista, o autor trata o desejo entre iguais como 'tara', 'monstruosidade' e desequilíbrio biológico, demonstrando a contradição entre a ousadia temática e os preconceitos vigentes no século XIX."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A conexão entre a representação estética de 'O Cortiço' e as reformas urbanísticas higienistas da virada do século no Rio articula duas etapas:",
        "alternativas": {
            "a": "A literatura amplificou o medo burguês da contaminação sanitária e moral, fornecendo justificativa simbólica para as demolições e expulsão dos pobres.",
            "b": "O romance estimulou as autoridades municipais a investirem na conservação dos cortiços como patrimônio da arquitetura colonial.",
            "c": "A obra convenceu o governo republicano a construir palácios de mármore gratuitos para os lavadores de pedreira de Botafogo.",
            "d": "Os textos de Aluísio Azevedo levaram à extinção das faculdades de medicina e à proibição da teoria dos germes no país.",
            "e": "A narrativa comprovou a inexistência de focos de mosquitos e epidemias infecciosas na capital durante o verão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear o imaginário do contágio: ao retratar o cortiço como foco de miasmas, promiscuidade e violência, Aluísio alimentou o pânico das classes dirigentes diante das classes populares urbanas.\n- **Etapa 2:** Identificar a ressonância política e espacial: esse pavor sanitário legitimou campanhas policiais e reformas urbanas higienistas (como a destruição do Cabeça de Porco em 1893 e a Reforma Pereira Passos em 1904), que derrubaram habitações populares e empurraram a população pobre para os morros."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A dinâmica de ascensão de João Romão em confronto com o fidalgo Miranda em 'O Cortiço' é interpretada em duas etapas sociológicas:",
        "alternativas": {
            "a": "A força predatória da acumulação capitalista absorve e subordina os antigos símbolos da nobreza tradicional decadente.",
            "b": "A nobreza agrária tradicional expulsa os comerciantes portugueses do comércio urbano do Segundo Reinado.",
            "c": "O comércio de secos e molhados do cortiço vai à falência diante da concorrência de lojas de departamentos francesas.",
            "d": "Miranda renuncia ao seu título nobiliárquico para se tornar operário assalariado na pedreira de João Romão.",
            "e": "Os dois vizinhos concordam em doar todos os seus bens imobiliários para a Santa Casa de Misericórdia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar os modelos sociais: Miranda encarna o prestígio ocioso, dependente da herança e da fachada aristocrática; João Romão encarna o capital primitivo voraz, que poupa cada centavo e explora a mão de obra até o esgotamento.\n- **Etapa 2:** Compreender a simbiose de classes: no final, o fidalgo falido precisa do dinheiro novo do taverneiro, e o taverneiro precisa do verniz social do fidalgo, demonstrando como a burguesia emergente consolida seu poder aliando-se às velhas elites decadentes."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A crítica científica contemporânea desconstrói o determinismo de Hippolyte Taine adotado no Naturalismo em duas etapas avaliativas:",
        "alternativas": {
            "a": "A genética e as ciências sociais desmentiram a existência de 'raças' com predisposições morais inatas, provando que o determinismo era ideologia racista.",
            "b": "As pesquisas modernas confirmaram integralmente que o clima tropical é a causa primária e única do analfabetismo no hemisfério sul.",
            "c": "Os sociólogos atuais comprovaram que a anatomia craniana de Cesare Lombroso define com precisão o caráter de qualquer ser humano.",
            "d": "Os cientistas de hoje defendem que o ambiente físico e as estrelas do zodíaco determinam fatalmente o sucesso profissional dos jovens.",
            "e": "A biologia molecular ratificou que moradores de habitações coletivas possuem código genético idêntico ao de animais roedores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmistificar o determinismo biológico racial: a genética moderna comprovou que o conceito de 'raça humana' não tem fundamento biológico e que nenhuma herança sanguínea condiciona a moral, o caráter ou a inteligência de um grupo étnico.\n- **Etapa 2:** Contextualizar a função ideológica das teorias do século XIX: as teses de Taine serviram para justificar o imperialismo colonial europeu e a exclusão dos povos colonizados e escravizados, sendo hoje compreendidas como construções ideológicas datadas e superadas."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A singularidade estilística de Raul Pompéia ao descrever as personagens e o colégio em 'O Ateneu' requer exame em duas etapas poéticas:",
        "alternativas": {
            "a": "O autor utiliza a hipérbole, a caricatura grotesca e a deformação sensorial para traduzir o trauma da memória ferida do protagonista Sérgio.",
            "b": "O texto adota a objetividade fotográfica e fria de um catálogo de equipamentos escolares para evitar emoções no leitor.",
            "c": "O narrador emprega exclusivamente versos decassílabos rimados com rimas emparelhadas para compor uma elegia pastoril bucólica.",
            "d": "A narrativa transcreve sem alterações as atas das reuniões pedagógicas redigidas pelos secretários da Faculdade de Direito.",
            "e": "O livro é redigido sob a forma de cartas comerciais em língua alemã trocadas entre diretores de colégios suíços."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o expressionismo da forma: Pompéia não pinta retratos neutros; ele distorce e amplia os traços das figuras (o diretor Aristarco é uma estátua colossal e vaidosa; os colegas são monstros, feras ou bajuladores), antecipando a pintura expressionista.\n- **Etapa 2:** Compreender a motivação psíquica da prosa: o estilo barroco, tenso e sensorial reflete a dor da criança hipersensível que foi atirada ao universo hostil do internato, tornando a linguagem uma catarse poética contra a violência sofrida."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A figura de Rita Baiana em 'O Cortiço' e a construção do estereótipo da mulata na literatura brasileira demandam análise crítica em duas etapas:",
        "alternativas": {
            "a": "A literatura naturalista exalta a beleza e a vitalidade da mulher mestiça, mas a aprisiona na chave redutora do exotismo sensual e do instinto desmedido.",
            "b": "A personagem foi inspirada em tratados de filosofia política iluminista e personifica a luta sindical dos pedreiros de Botafogo.",
            "c": "A autora concebeu Rita Baiana como uma princesa herdeira de dinastias da corte portuguesa exilada nos trópicos.",
            "d": "A mulher mulata é retratada na obra como uma freira de clausura que dedicou sua existência ao silêncio em mosteiros rurais.",
            "e": "O romance defende a segregação racial absoluta e a proibição legal do samba nas comemorações populares da corte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o fascínio magnético exercido pela personagem: Rita Baiana é a energia vital de 'O Cortiço', dona de seu corpo, de sua dança e de suas escolhas afetivas, representando a exuberância da cultura popular mestiça.\n- **Etapa 2:** Problematizar a lente reducionista da época: ao tratar a mulher negra e mestiça sob o prisma exclusivo da volúpia carnal, da 'fêmea no cio' e do 'feitiço da terra', a narrativa reforça o estereótipo que desumaniza e hiperssexualiza os corpos de mulheres não brancas."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "No assassinato de Firmo por Jerônimo em 'O Cortiço', a influência do determinismo biológico e da criminologia positivista revela-se em duas etapas:",
        "alternativas": {
            "a": "O homicídio é descrito como uma colisão inevitável de machos disputando a fêmea no cio, despido de culpa moral ou julgamento ético.",
            "b": "O crime resulta de um duelo de cavalaria nobre regulamentado pelas leis de honra dos fidalgos medievais europeus.",
            "c": "A morte é planejada por uma junta de advogados para receber indenizações financeiras de apólices de seguro marítimo.",
            "d": "O confronto foi uma encenação cômica de rua na qual nenhum dos participantes sofreu ferimentos corporais graves.",
            "e": "O tribunal do júri absolve Jerônimo após comprovar que a vítima havia ingerido substâncias tóxicas por vontade própria."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Descrever o combate sob a ótica zoológica: o enfrentamento mortal entre o português abrasileirado e o capoeirista mulato é narrado como a luta feroz de predadores pelo território e pela posse da parceira reprodutiva.\n- **Etapa 2:** Evidenciar o amoralismo naturalista: o narrador relata o golpe de faca e o sangue com frieza anatômica, demonstrando que no reino da pura biologia instintiva não há espaço para a moral cristã ou para o remorso sentimental."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O fogo que consome o Colégio Ateneu nas páginas finais do romance de Raul Pompéia adquire sentido alegórico desdobrado em duas etapas:",
        "alternativas": {
            "a": "O incêndio opera como catástrofe purificadora que aniquila o templo da hipocrisia pedagógica e consagra a revolta contra a tirania de Aristarco.",
            "b": "O sinistro foi um descuido acidental de funcionários da cozinha sem nenhum valor simbólico para o enredo da narrativa.",
            "c": "As chamas permitiram ao diretor dobrar o valor das mensalidades e reconstruir o prédio com mármore italiano importado.",
            "d": "O fogo destruiu apenas os dormitórios dos alunos pobres, preservando intactos os salões nobres de festas e recepções.",
            "e": "O desfecho comprova a necessidade de fundação de brigadas de bombeiros voluntários treinados pelas forças armadas britânicas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o ato de revolta: ao incendiar o colégio, o aluno Américo vinga todos os estudantes humilhados e destrói fisicamente o monumento edificado sobre a vaidade autoritária do diretor.\n- **Etapa 2:** Apreender o simbolismo apocalíptico: as cinzas do Ateneu simbolizam o colapso iminente da própria sociedade do Segundo Reinado (o romance foi publicado em 1888, ano da Abolição e véspera da República), varrendo a pompa de uma ordem aristocrática corrupta e decadente."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A representação do trabalho manual na pedreira e nas bicas de lavagem em 'O Cortiço' distingue a obra da prosa machadiana em duas etapas:",
        "alternativas": {
            "a": "Enquanto Machado foca a ociosidade dos salões da elite, Aluísio expõe o esforço físico bruto, o suor, as ferramentas e o desgaste corporal dos operários.",
            "b": "Machado descreve minuciosamente o corte de granito na pedreira, enquanto Aluísio ignora qualquer atividade produtiva popular.",
            "c": "Ambos os romancistas defendem a monarquia absolutista e recusam abordar o cotidiano das cidades do século XIX.",
            "d": "Aluísio Azevedo escreve sobre a diplomacia imperial europeia, ao passo que Machado foca marinheiros de caravelas coloniais.",
            "e": "Os dois autores consideram o trabalho assalariado como atividade indigna de tratamento estético em obras de arte literária."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a materialidade do labor em Aluísio: as marretas rachando a pedra, as mãos cheias de calos, a água ensaboada e o cansaço dos corpos expostos ao sol constituem a matéria-prima visceral de 'O Cortiço'.\n- **Etapa 2:** Contrastar com a atmosfera machadiana: em Machado de Assis, a classe dominante vive do rendimento de títulos e do trabalho servil alheio ('não comprar o pão com o suor do rosto'), enquanto o Naturalismo de Aluísio mergulha na esteira produtiva real da cidade em transformação."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "O desfecho trágico de Amaro em 'Bom-Crioulo' — o marinheiro que assassina o grumete Aleixo por ciúme e desespero — demanda análise em duas etapas dramáticas:",
        "alternativas": {
            "a": "A paixão frustrada combinada à marginalização social e ao desamparo institucional culmina na explosão incontrolável da violência cega.",
            "b": "O marinheiro comete o crime para roubar moedas de ouro que Aleixo guardava em um cofre no interior da corveta militar.",
            "c": "O protagonista é condecorado pelo ministro da marinha e promovido a comandante-geral da esquadra brasileira no Atlântico.",
            "d": "O assassinato resulta de ordens secretas expedidas por tribunais militares da corte para eliminar desertores de guerra.",
            "e": "A narrativa finaliza com a reconciliação pacífica de todos os marinheiros durante uma festa carnavalesca no porto do Rio."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a dor do abandono: traído por Aleixo, que se envolve com a senhoria do quarto (Dona Carolina), e perseguido pela polícia militar da Marinha, Amaro vê seu mundo afetivo desmoronar completamente.\n- **Etapa 2:** Evidenciar o desenlace naturalista: destituído de cidadania, sem canais de amparo e tomado pela fúria de seus instintos feridos, o 'Bom-Crioulo' mata aquele a quem amava, selando a visão trágica da época de que paixões marginais estavam condenadas ao desfecho violento e autodestrutivo."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A transformação de Pombinha em cortesã sofisticada em 'O Cortiço' expressa a tese naturalista da adaptação ao meio em duas etapas:",
        "alternativas": {
            "a": "A jovem compreende que a pureza moral é uma fraqueza no meio hostil e utiliza a própria beleza e astúcia para explorar os homens e vencer socialmente.",
            "b": "A personagem enlouquece completamente e passa a residir em um hospital de caridade gerido por freiras na serra de Petrópolis.",
            "c": "A moça é resgatada por seu noivo legítimo e constrói uma família exemplar dedicada a trabalhos voluntários na paróquia.",
            "d": "A protagonista perde a capacidade de ler e escrever em virtude de uma febre contraída nas águas contaminadas das bicas.",
            "e": "O narrador condena Pombinha à morte na forca por ter roubado as economias guardadas na gaveta de João Romão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar a fragilidade inicial: enquanto era a donzela tímida e ingênua, Pombinha sofria com o casamento infeliz imposto pela mãe e com as dores da menstruação tardia.\n- **Etapa 2:** Adaptar-se às leis do ecossistema: ao romper com os escrúpulos morais e aceitar as regras do jogo do cortiço, Pombinha torna-se fria, calculista e dominadora, mostrando que na ótica de Zola e Aluísio os indivíduos sobrevivem corrompendo-se e adaptando-se à voracidade do meio ambiente."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "Ao transpor o modelo do 'romance experimental' de Émile Zola para a realidade brasileira do século XIX, Aluísio Azevedo operou em duas etapas críticas:",
        "alternativas": {
            "a": "Aplicou o método clínico de observação social, adaptando a tese europeia às peculiaridades do calor tropical, da mestiçagem e do cativeiro escravocrata.",
            "b": "Copiou literalmente nomes de ruas e bairros de Paris sem ambientar nenhuma de suas cenas no território da cidade do Rio de Janeiro.",
            "c": "Recusou qualquer influência da ciência experimental, adotando o misticismo medieval das cantigas de gesta espanholas.",
            "d": "Proibiu o uso de diálogos coloquiais em sua prosa para obedecer aos ditames da gramática latina clássica eclesial.",
            "e": "Substituiu as teorias deterministas pelo espiritismo kardecista como fundamento único das condutas de seus personagens."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Assimilar a metodologia zoliana: Aluísio Azevedo assume a postura de médico patologista social, concebendo a trama como uma experiência de laboratório onde as variáveis do meio e da hereditariedade são testadas rigorosamente.\n- **Etapa 2:** Enraizar a ficção no contexto nacional: em vez de mineradores franceses na neve (como em 'Germinal'), Aluísio insere na equação experimental o sol inclemente dos trópicos, a sensualidade da mulata, o peso da escravidão e o choque étnico entre portugueses e brasileiros na capital do Segundo Reinado."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A representação das tensões disciplinares da marinha de guerra em 'Bom-Crioulo' adquire relevância historiográfica em duas etapas:",
        "alternativas": {
            "a": "O romance expõe o abismo entre marinheiros negros açoitados e oficiais brancos aristocratas, prefigurando as demandas reais da Revolta da Chibata.",
            "b": "A obra celebra a harmonia e o respeito aos direitos humanos vigentes nas tripulações da armada imperial brasileira.",
            "c": "O texto narra a introdução pioneira de computadores de bordo e armas automáticas nas embarcações da esquadra de guerra.",
            "d": "O autor omite quaisquer menções a castigos corporais para não prejudicar as relações diplomáticas com a coroa britânica.",
            "e": "O livro prova que a escravidão foi plenamente superada e esquecida em todas as instituições militares brasileiras após 1888."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Testemunhar a violência institucional de época: como ex-oficial da Marinha, Adolfo Caminha conhecia por dentro os suplícios físicos da chibata aplicados rotineiramente pela oficialidade branca contra marinheiros e foguistas de maioria negra.\n- **Etapa 2:** Antecipar a revolta histórica: ao narrar o ódio represado e a revolta de Amaro contra a desumanização nos porões da corveta, 'Bom-Crioulo' revelou as fraturas sociais que explodiriam historicamente em 1910 no motim liderado por João Cândido contra os castigos corporais na esquadra."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A perda da empatia e a desumanização das relações em 'O Cortiço' manifestam-se no comportamento coletivo dos moradores em duas etapas estruturais:",
        "alternativas": {
            "a": "A luta cotidiana pela sobrevivência embrutece os indivíduos, convertendo o espaço coletivo em uma arena predatória de disputas e indiferença mútua.",
            "b": "Os operários e lavadeiras unem-se em assembleias solidárias e dividem igualmente todos os alimentos e roupas produzidos.",
            "c": "A comunidade organiza saraus líricos noturnos para arrecadar fundos e custear estudos universitários de jovens na Europa.",
            "d": "Os moradores recusam a venda de bebidas alcoólicas e adotam o vegetarianismo compulsório em todas as casinhas.",
            "e": "A vizinhança funda o primeiro tribunal de justiça restaurativa da América Latina para solucionar pequenas desavenças de rua."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o impacto da penúria material: na visão naturalista, a miséria e a insalubridade não geram virtude ou solidariedade fraterna; pelo contrário, acirram o egoísmo mais feroz e a lei do mais forte por espaço, água nas bicas e comida.\n- **Etapa 2:** Evidenciar o colapso dos laços humanos: quando Jerônimo abandona Piedade, quando Marciana agride Florinda ou quando João Romão entrega Bertoleza à escravidão, o cortiço assiste a tudo com passividade ou curiosidade morbosa, demonstrando a degradação ética produzida pelo meio adverso."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "A postura do narrador em terceira pessoa nos romances naturalistas de Aluísio Azevedo e Adolfo Caminha é avaliada criticamente em duas etapas:",
        "alternativas": {
            "a": "Ele adota uma pose de observador clínico e neutro, mas seu discurso trai os preconceitos raciais e o pavor de classe da burguesia letrada da época.",
            "b": "O narrador confessa abertamente que inventou todas as personagens após sonhar com deuses da mitologia nórdica.",
            "c": "Ele atua como defensor público gratuito dos operários, exigindo aumento salarial imediato nas páginas finais do romance.",
            "d": "A voz narrativa é conduzida diretamente pelo escravo foragido que relata suas memórias da fuga em diário íntimo em verso.",
            "e": "O narrador recusa o uso da terceira pessoa e escreve a narrativa inteiramente em segunda pessoa do plural (vós)."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmascarar a pretensa neutralidade científica: os romancistas naturalistas afirmavam atuar como cientistas isentos registrando fatos de laboratório sem paixão ou julgamento moral subjetivo.\n- **Etapa 2:** Revelar a contaminação ideológica do olhar: na prática, ao descrever personagens negras e populares como 'monstros', 'vermes' ou 'animais no cio', o narrador expressa o asco, o medo e a ideologia discriminatória da elite intelectual branca oitocentista perante a massa trabalhadora mestiça."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "naturalismo-aluisio-azevedo-adolfo-caminha-pompeia",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio, a leitura crítica das obras do Naturalismo brasileiro proporciona duas etapas de reflexão cidadã:",
        "alternativas": {
            "a": "Compreender a denúncia contundente da exploração das classes populares e desconstruir criticamente as teorias racistas pseudocientíficas do passado.",
            "b": "Aprender receitas químicas caseiras para dedetização de edifícios antigos nas cidades do litoral atlântico.",
            "c": "Decorar dados métricos de cortiços para prestar exames de engenharia sanitária e concursos de agrimensura militar.",
            "d": "Defender a volta da censura prévia sobre livros de ficção que abordem temas de violência ou sexualidade humana.",
            "e": "Substituir o estudo de línguas contemporâneas pela memorização compulsória de regras de pontuação de tratados em latim arcaico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Valorizar a dimensão documental e de protesto: ao retratar a vida das lavadeiras, pedreiros, escravizados e marinheiros excluídos, os romances naturalistas colocam a desigualdade social e a opressão no centro do debate histórico e estético nacional.\n- **Etapa 2:** Formar para o combate ao preconceito: ao identificar como a ciência da época foi distorcida para legitimar o racismo, a homofobia e a misoginia, o jovem estudante desenvolve anticorpos críticos contra discursos autoritários modernos e afirma os direitos humanos e a dignidade incondicional de todos os sujeitos."
    }
]

# Matriz determinística padrão 20 para balanceamento perfeito (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def aplicar_balanceamento(questoes):
    assert len(GABARITO_ALVO) == 60
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 47: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "O Naturalismo no Brasil: O Determinismo Cientificista, Zoomorfização e as Patologias Coletivas em Aluísio Azevedo e Contemporâneos"')
    md.append('ebook_fonte: "em-lp-c47-obj1-naturalismo-aluisio-azevedo-adolfo-caminha-pompeia.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Naturalismo no Brasil: O Determinismo Cientificista, Zoomorfização e as Patologias Coletivas em Aluísio Azevedo e Contemporâneos")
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
    md.append("- AZEVEDO, Aluísio. *O Cortiço*. Edição crítica com introdução e notas de Antonio Candido. São Paulo: Martins Fontes, 2005.")
    md.append("- BOSI, Alfredo. *História Concisa da Literatura Brasileira*. 50. ed. São Paulo: Cultrix, 2015.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *De Cortiço a Cortiço*. In: *O Discurso e a Cidade*. 3. ed. Rio de Janeiro: Ouro sobre Azul, 2004.")
    md.append("- ZOLA, Émile. *O Romance Experimental*. Tradução de Ítalo Caroni. São Paulo: Perspectiva, 1982.")
    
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
    draft_path = "temp_draft_lp_em_c47.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-47-naturalismo-determinismo-social/ebooks/em-lp-c47-obj1-naturalismo-aluisio-azevedo-adolfo-caminha-pompeia-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 47 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()
