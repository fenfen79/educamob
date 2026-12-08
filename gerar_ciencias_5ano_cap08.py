# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios do Capítulo 08 de Ciências do 5º Ano.
Habilidade BNCC: EF05CI10
Objeto: Constelações, cartografia celeste e visibilidade sazonal
"""

import sys
import subprocess

def main():
    tmp = "temp_draft.md"
    dest = "content/fundamental-1/5-ano/ciencias/cap-08-constelacoes-mapas-celestes/ebooks/ef05ci10-exercicios.md"

    lines = []
    # Frontmatter
    lines.append("---")
    lines.append('série: "5º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Constelações, cartografia celeste e visibilidade sazonal"')
    lines.append('habilidades: "EF05CI10"')
    lines.append('ebook_fonte: "content/fundamental-1/5-ano/ciencias/cap-08-constelacoes-mapas-celestes/ebooks/ef05ci10.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao:')
    lines.append('  basico: 20')
    lines.append('  intermediario: 20')
    lines.append('  dificil: 20')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: Constelações, Cartografia Celeste e Visibilidade Sazonal")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "O que é uma constelação de acordo com a definição científica oficial da União Astronômica Internacional (UAI)?",
            ["Uma das 88 regiões ou setores delimitados na esfera celeste contendo todas as estrelas e corpos daquela área.", "Um grupo de estrelas que viajam grudadas fisicamente pelo espaço cósmico.", "Uma estrela solitária muito brilhante que pisca perto da Lua cheia.", "Um desenho que astrônomos pintam com lasers nas nuvens da atmosfera.", "Um planeta rochoso que gira em volta do Sol produzindo luz própria."],
            "A",
            "Para a Astronomia moderna, constelações são as 88 regiões oficiais em que a esfera celeste foi dividida com fronteiras precisas."
        ),
        (
            "Identifique a menor constelação oficial em área celeste, muito famosa e marcante no céu noturno do Hemisfério Sul:",
            ["O Cruzeiro do Sul (Crux).", "A Ursa Maior.", "A constelação de Órion.", "O Cisne.", "Pégaso."],
            "A",
            "O Cruzeiro do Sul é a menor das 88 constelações em extensão territorial celeste, sendo símbolo astronômico do céu austral."
        ),
        (
            "Como são denominadas popularmente no Brasil as três estrelas alinhadas que compõem o cinturão da constelação de Órion?",
            ["Três Marias.", "Três Reis Magos.", "Guardiãs da Cruz.", "Estrelas de Magalhães.", "Olhos de Touro."],
            "A",
            "As estrelas Alnitak, Alnilam e Mintaka formam o cinturão de Órion, consagradas na cultura brasileira como as Três Marias."
        ),
        (
            "Indique qual movimento da Terra em torno do Sol é o principal responsável por fazer com que as constelações visíveis à noite mudem ao longo dos meses:",
            ["Translação.", "Rotação.", "Precessão dos equinócios.", "Nutação do eixo.", "Maré oceânica."],
            "A",
            "A translação da Terra muda continuamente a orientação do lado noturno no espaço cósmico ao longo dos 365 dias do ano."
        ),
        (
            "Qual constelação majestosa e fácil de reconhecer é considerada o símbolo típico do céu noturno de verão no Hemisfério Sul?",
            ["Órion.", "Escorpião.", "Sagitário.", "Leão.", "Águia."],
            "A",
            "No verão do Hemisfério Sul, o lado noturno da Terra aponta para Órion e Cão Maior, tornando-as constelações dominantes da estação."
        ),
        (
            "Aponte a constelação marcante com formato de cauda curvada e coração avermelhado que domina as noites límpidas de inverno no Brasil:",
            ["Escorpião.", "Cruzeiro do Norte.", "Baleia.", "Gêmeos.", "Caranguejo."],
            "A",
            "A constelação de Escorpião, com a supergigante vermelha Antares no centro, atinge seu ápice de visibilidade no inverno austral."
        ),
        (
            "De que forma é chamada a ilusão visual que faz parecer que todas as estrelas estão incrustadas a uma mesma distância em uma cúpula celeste oca?",
            ["Esfera celeste aparente.", "Horizonte geográfico.", "Linha do Equador.", "Órbita elíptica.", "Cinturão de asteroides."],
            "A",
            "A esfera celeste é um modelo visual aparente decorrente da ausência de percepção humana de profundidade para distâncias astronômicas."
        ),
        (
            "Cite o instrumento cartográfico circular móvel em papel que simula o céu visível para uma dada data e hora em certa latitude:",
            ["Planisfério celeste.", "Telescópio refletor.", "Bússola magnética.", "Barômetro.", "Cronômetro digital."],
            "A",
            "O planisfério móvel possui uma janela oval giratória que mostra quais estrelas e constelações estão acima do horizonte naquele instante."
        ),
        (
            "Qual fator ambiental negativo provocado pelo excesso de iluminação artificial nas grandes cidades impede a visualização da maioria das estrelas a olho nu?",
            ["Poluição luminosa.", "Chuva ácida.", "Inversão térmica.", "Camada de ozônio.", "Efeito estufa."],
            "A",
            "A luz artificial mal direcionada dispersa-se na atmosfera, criando um clarão de fundo que ofusca o brilho das estrelas mais tênues."
        ),
        (
            "No Cruzeiro do Sul, quantas estrelas principais formam o desenho característico da cruz visível a olho nu?",
            ["Cinco estrelas.", "Três estrelas.", "Sete estrelas.", "Doze estrelas.", "Vinte estrelas."],
            "A",
            "O desenho da cruz é composto por 4 estrelas nos vértices da haste e do braço menor, mais a quinta estrela modesta, a 'Intrometida'."
        ),
        (
            "Identifique a supergigante vermelha brilhante localizada no ombro do caçador mítico na constelação de Órion:",
            ["Betelgeuse.", "Rigel.", "Sirius.", "Vega.", "Canopus."],
            "A",
            "Betelgeuse é uma supergigante vermelha fria e massiva no ombro oriental de Órion, destacando-se pelo seu brilho alaranjado."
        ),
        (
            "Como é denominada a estrela supergigante azul e muito energética situada no pé da constelação de Órion, oposta a Betelgeuse?",
            ["Rigel.", "Aldebaran.", "Antares.", "Capella.", "Arcturus."],
            "A",
            "Rigel é uma supergigante azul extremamente luminosa e quente que brilha intensamente no pé ocidental do caçador Órion."
        ),
        (
            "Qual é a estrela individual mais brilhante de todo o céu noturno visível a olho nu, localizada na constelação do Cão Maior?",
            ["Sirius.", "Sol.", "Estrela Polar.", "Próxima Centauri.", "Deneb."],
            "A",
            "Sirius (Alfa Canis Majoris) é a estrela mais brilhante da abóbada celeste noturna devido à sua alta luminosidade e proximidade da Terra."
        ),
        (
            "Aponte como os navegadores utilizam o Cruzeiro do Sul para encontrar o ponto cardeal Sul:",
            ["Prolongando 4,5 vezes a haste maior da cruz para baixo até o Polo Sul Celeste e descendo na vertical ao horizonte.", "Seguindo a linha do braço menor da cruz em direção ao topo da montanha.", "Apontando o dedo para a estrela Intrometida e caminhando para a esquerda.", "Esperando a cruz sumir do céu para saber onde fica o Norte.", "Alinhando a haste da cruz com a Lua cheia à meia-noite."],
            "A",
            "A linha que une a estrela do topo ao pé da cruz, estendida 4,5 vezes, atinge o Polo Sul Celeste, cuja projeção vertical no solo marca o Sul."
        ),
        (
            "Quais são as duas estrelas brilhantes vizinhas que apontam infalivelmente em direção ao verdadeiro Cruzeiro do Sul?",
            ["Alfa e Beta do Centauro (as Guardiãs da Cruz).", "As Três Marias de Órion.", "Castor e Pólux em Gêmeos.", "Sirius e Procyon.", "Antares e Shaula em Escorpião."],
            "A",
            "Rigil Kentaurus e Hadar (Alfa e Beta do Centauro) são as famosas 'guardiãs' que ajudam a confirmar a identificação do Cruzeiro do Sul."
        ),
        (
            "Em relação à distância real das estrelas de uma constelação até a Terra, é correto afirmar cientificamente que:",
            ["Elas estão a distâncias cósmicas profundamente diferentes de nós, apenas parecendo próximas por efeito de perspectiva.", "Todas estão situadas a exatamente cem quilômetros da superfície da Terra.", "Ficam amarradas por cordas magnéticas que mantêm o desenho estável.", "Estão coladas na mesma folha de vidro sólida que envolve o planeta.", "Giram juntas em torno da Lua em órbitas perfeitamente circulares."],
            "A",
            "As estrelas de uma constelação não têm ligação física real entre si, estando espalhadas a dezenas ou centenas de anos-luz de profundidade."
        ),
        (
            "Como é chamado um desenho popular aparente de estrelas que não é uma das 88 constelações oficiais (como as Três Marias)?",
            ["Asterismo.", "Galáxia espiral.", "Supernova.", "Buraco negro.", "Quasar."],
            "A",
            "Asterismos são padrões estelares reconhecíveis contidos dentro de uma ou mais constelações oficiais, sem status de fronteira oficial da UAI."
        ),
        (
            "Qual constelação indígena importante descrita pela etnoastronomia Tupi-Guarani utiliza manchas escuras da Via Láctea e anuncia a estação chuvosa?",
            ["Constelação da Ema (Guyra Nhandu).", "Constelação do Dragão Alado.", "Carro de Apolo.", "Caranguejo Dourado.", "Cavalo de Fogo."],
            "A",
            "A Constelação da Ema abrange manchas escuras de poeira e estrelas na Via Láctea austral e marcava a transição climática para os povos indígenas."
        ),
        (
            "Por que os habitantes de países da Europa ou América do Norte não conseguem ver o Cruzeiro do Sul de suas cidades?",
            ["Porque a curvatura esférica da Terra oculta as constelações austrais abaixo do horizonte das latitudes boreais.", "Porque o Cruzeiro do Sul é uma estrela que só brilha em países tropicais quentes.", "Porque a luz das estrelas do sul é engolida pelo calor da linha do Equador.", "Porque o Cruzeiro do Sul se apaga durante a noite nos outros continentes.", "Porque as leis internacionais proíbem observar estrelas do outro hemisfério."],
            "A",
            "A esfericidade da Terra faz com que o horizonte local de observadores do Hemisfério Norte bloqueie a visão de astros próximos ao polo celeste sul."
        ),
        (
            "Qual aplicativo digital ou simulador 3D gratuito é amplamente utilizado em computadores para explorar o céu noturno em tempo real?",
            ["Stellarium.", "Photoshop.", "Excel.", "Calculadora.", "Bloco de Notas."],
            "A",
            "O Stellarium é um software planetário de código aberto que reproduz o céu realista em 3D para qualquer ponto da Terra e época histórica."
        )
    ]

    intermediarias = [
        (
            "Em uma aula de campo sobre observação do céu, um estudante pergunta por que vemos a constelação de Órion no início da noite em janeiro, mas não conseguimos enxergá-la no início da noite em julho. A resposta astronômica correta é:",
            [
                "Em julho, a Terra está em outro ponto de sua órbita e Órion fica do mesmo lado do céu em que o Sol está brilhando, sendo ofuscada pela claridade diurna.",
                "Em julho, as estrelas de Órion viajam para outra galáxia para fugir do frio do inverno da Terra.",
                "Em julho, a atmosfera da Terra congela no espaço cósmico bloqueando a passagem da luz das Três Marias.",
                "Em janeiro, a Terra para de rodar permitindo que as estrelas do verão fiquem paradas no zênite.",
                "Em julho, o brilho da Lua cheia destrói as estrelas de Órion transformando-as em poeira estelar."
            ],
            "A",
            "Com a translação terrestre, o lado noturno da Terra em julho aponta para Escorpião; Órion fica no céu diurno e é ofuscada pela luz solar."
        ),
        (
            "Ao comparar duas estrelas da constelação do Cruzeiro do Sul, constata-se que a estrela Rubídea ($\gamma \text{ Crucis}$) está a cerca de 88 anos-luz da Terra, enquanto a estrela de Magalhães ($\alpha \text{ Crucis}$) situa-se a aproximadamente 320 anos-luz. Essa discrepância de distâncias comprova empiricamente que:",
            [
                "As constelações são arranjos puramente visuais e bidimensionais no céu, e suas estrelas não formam sistemas estelares fisicamente ligados no espaço.",
                "A estrela Rubídea foi criada antes da estrela de Magalhães pela explosão de uma mesma supernova.",
                "O Cruzeiro do Sul é um cometa gigante que viaja em linha reta em direção ao centro do Sistema Solar.",
                "A distância em anos-luz não tem relação com o espaço cósmico, medindo apenas o peso da estrela.",
                "As duas estrelas colidirão entre si daqui a poucos anos devido à força da gravidade do Sol."
            ],
            "A",
            "As estrelas de uma constelação estão espalhadas em profundidades cósmicas totalmente distintas, alinhando-se apenas na linha de visada da Terra."
        ),
        (
            "Um grupo de escoteiros perdeu-se em uma floresta no interior de Minas Gerais à noite e não possui bússola. Ao olharem para o céu, identificam com sucesso o Cruzeiro do Sul. Qual procedimento exato de cartografia celeste eles devem seguir para caminhar em direção ao Sul geográfico?",
            [
                "Medir visualmente o comprimento da haste maior da cruz, prolongá-la 4,5 vezes em linha reta na direção do pé da cruz e baixar uma linha vertical reta até o horizonte.",
                "Caminhar em direção à estrela mais brilhante da cruz e virar noventa graus para a direita.",
                "Seguir o braço menor da cruz até encontrar uma estrela cadente no chão da floresta.",
                "Olhar para a estrela Intrometida e andar sempre de costas para não tropeçar nas raízes.",
                "Aguardar a passagem do planeta Júpiter para iluminar o caminho com luz azul ultravioleta."
            ],
            "A",
            "O prolongamento de 4,5 vezes da haste maior determina a posição do Polo Sul Celeste; baixando uma vertical ao horizonte, acha-se o Sul geográfico."
        ),
        (
            "Diferencie conceitualmente uma 'Constelação Oficial' reconhecida pela União Astronômica Internacional de um 'Asterismo' tradicional:",
            [
                "A constelação oficial é uma região inteira da esfera celeste com limites geométricos precisos que engloba tudo em seu interior; o asterismo é apenas um desenho aparente formado por algumas estrelas brilhantes.",
                "A constelação oficial possui estrelas de verdade e o asterismo é formado por luzes artificiais de satélites terrestres.",
                "O asterismo foi criado por povos indígenas e a constelação oficial foi fabricada em laboratórios de física nuclear.",
                "A constelação oficial nunca muda de lugar enquanto o asterismo gira dez vezes mais rápido que a Terra.",
                "Não existe nenhuma diferença entre os dois termos, sendo palavras idênticas para a mesma definição matemática."
            ],
            "A",
            "A UAI padronizou 88 constelações que cobrem toda a esfera celeste; asterismos são apenas figuras populares sem delimitação formal de fronteiras."
        ),
        (
            "Em relação à constelação de Escorpião, a estrela Antares ($\alpha \text{ Scorpii}$) destaca-se pela sua cor nitidamente avermelhada e forte brilho. O nome 'Antares' tem origem na astronomia grega clássica e significa literalmente:",
            [
                "'Rival de Marte', devido à sua tonalidade vermelha intensa comparável à cor avermelhada do planeta Marte (Ares na mitologia grega).",
                "'Coração da Terra', por ser a estrela mais próxima do núcleo de ferro do nosso planeta.",
                "'Mãe da Lua', porque na antiguidade acreditava-se que a Lua nascia no interior da constelação.",
                "'Estrela de Fogo', em homenagem aos vulcões em erupção da costa do mar Mediterrâneo.",
                "'Guardiã do Sol', por acompanhar o Sol durante todas as horas da madrugada de inverno."
            ],
            "A",
            "Antares deriva de 'Anti-Ares' (o rival de Ares/Marte), em virtude de sua coloração rubra comparável ao brilho visual do planeta Marte."
        ),
        (
            "Por que os povos indígenas brasileiros (como os Tupi-Guarani) criaram constelações que incluíam não apenas pontos estelares brilhantes, mas também as grandes manchas escuras de poeira cósmica interestelar da Via Láctea?",
            [
                "Porque sob o céu límpido das florestas, a faixa da Via Láctea e suas nuvens moleculares escuras (nebulosas escuras) contrastavam nitidamente, formando silhuetas ricas de animais da fauna local como a Ema e o Cervo.",
                "Porque os indígenas não conseguiam enxergar a luz das estrelas devido à escuridão da mata fechada.",
                "Porque as manchas escuras eram consideradas fumaça produzida pelas fogueiras de aldeias vizinhas no céu.",
                "Porque na época pré-colombiana as estrelas não existiam no céu do Hemisfério Sul.",
                "Porque os povos originários acreditavam que as manchas escuras eram buracos por onde a chuva caía na Terra."
            ],
            "A",
            "A etnoastronomia indígena valorizou as silhuetas de poeira interestelar (como o Saco de Carvão e nuvens da Via Láctea), criando figuras zoomórficas ligadas aos ciclos ecológicos."
        ),
        (
            "Em um planisfério celeste móvel projetado para a latitude de Porto Alegre (Latitude cerca de $-30^\circ$), o observador ajusta a data para '15 de abril' e a hora para '20 horas'. A abertura oval do instrumento revelará:",
            [
                "A porção exata da esfera celeste que estará visível acima da linha do horizonte para aquele local, data e horário específicos.",
                "A quantidade de quilômetros que a Terra percorreu desde a época dos dinossauros.",
                "A previsão meteorológica informando se vai chover ou fazer sol no dia seguinte.",
                "O cardápio que o observador deve comer para conseguir enxergar os planetas do zodíaco.",
                "A rota secreta dos satélites espiões que orbitam a atmosfera em círculos fechados."
            ],
            "A",
            "A máscara oval do planisfério simula o horizonte local do observador para a latitude configurada, enquadrando as constelações visíveis naquele instante."
        ),
        (
            "Sob a ótica da astrofísica observacional, qual é a principal causa física da 'cintilação estelar' (o piscar aparente das estrelas a olho nu) e por que os planetas do Sistema Solar raramente cintilam?",
            [
                "As estrelas são fontes pontuais cuja luz é desviada pela turbulência de camadas de ar com diferentes temperaturas na atmosfera; planetas possuem discos angulares aparentes maiores que fazem a cintilação sofrer média compensatória.",
                "As estrelas acendem e apagam suas chamas nucleares a cada segundo para economizar hidrogênio cósmico.",
                "Os planetas são feitos de vidro polido que reflete a luz solar sem qualquer desvio óptico.",
                "A cintilação estelar é provocada pelo movimento das asas de pássaros noturnos voando na estratosfera.",
                "Os planetas não cintilam porque estão situados dentro da atmosfera terrestre e as estrelas estão fora."
            ],
            "A",
            "A refração atmosférica turbulenta desvia raios de luz de fontes puntiformes (estrelas); planetas têm diâmetro angular mensurável e suas flutuações se anulam."
        ),
        (
            "Em relação às 'Constelações Circumpolares' em um determinado local de latitude geográfica elevada no Hemisfério Sul (como no extremo sul da Argentina, latitude $-54^\circ$):",
            [
                "São constelações próximas ao Polo Sul Celeste cuja distância angular ao polo é menor que a latitude local, de modo que nunca se põem abaixo do horizonte em nenhuma noite do ano.",
                "São constelações que viajam em círculos ao redor do Sol apenas durante os meses de verão quente.",
                "São estrelas que caem na Terra em círculos e voltam para o céu quando o dia amanhece.",
                "São constelações que só podem ser vistas por pessoas que usam óculos circulares especiais.",
                "São formações estelares que evaporam quando o vento sul sopra forte sobre a cordilheira."
            ],
            "A",
            "Constelações circumpolares orbitam o polo celeste em arcos que nunca cruzam a linha do horizonte daquele observador, permanecendo visíveis ano todo."
        ),
        (
            "Ao observar a constelação de Órion, os estudantes notam uma mancha tênue e esfumaçada próxima ao cinturão das Três Marias. Com o auxílio de um telescópio amador, revela-se a espetacular 'Nebulosa de Órion' (M42). A natureza física dessa estrutura cósmica é:",
            [
                "Uma nuvem colossal de gás hidrogênio e poeira interestelar onde ocorre o colapso gravitacional e o nascimento de novas estrelas e sistemas planetários.",
                "Uma nuvem de chuva tóxica produzida pela queima de carvão mineral nos anéis de Saturno.",
                "Uma fogueira gigante acesa por astronautas que visitaram a constelação no século passado.",
                "Um buraco negro supermassivo que está engolindo todas as estrelas do Hemisfério Sul.",
                "Uma tempestade de areia que subiu do deserto do Saara e ficou presa no vácuo estelar."
            ],
            "A",
            "A Nebulosa de Órion (M42) é uma região H II de formação estelar ativa, berçário onde novas estrelas e discos protoplanetários condensam-se a partir de gás e poeira."
        ),
        (
            "A chamada 'Escala de Bortle' é utilizada por astrônomos profissionais e amadores em todo o mundo para:",
            [
                "Classificar numericamente a escuridão do céu noturno e o nível de impacto da poluição luminosa em determinado local de observação.",
                "Medir a temperatura em graus Celsius da superfície das supergigantes vermelhas.",
                "Calcular o peso em toneladas dos asteroides que orbitam entre Marte e Júpiter.",
                "Determinar a idade em anos dos fósseis encontrados em meteoritos caídos na Terra.",
                "Registrar a velocidade dos ventos solares que colidem contra o campo magnético terrestre."
            ],
            "A",
            "A Escala de Bortle vai de 1 (céu pristino perfeitamente escuro) a 9 (céu hiperpoluído do centro de metrópoles), quantificando a qualidade observacional."
        ),
        (
            "Em relação ao chamado 'Zodíaco Astronômico', qual é a sua definição física e geométrica na esfera celeste contemporânea?",
            [
                "A faixa angular de cerca de 18 graus de largura centralizada na Eclíptica pela qual transitam o Sol, a Lua e os planetas principais ao longo de suas órbitas.",
                "Um círculo mágico desenhado no céu para prever a sorte e a personalidade das pessoas que nascem em cada mês.",
                "Um conjunto de doze satélites artificiais lançados pela Nasa para vigiar as marés terrestres.",
                "Uma cadeia de montanhas lunares cujas sombras projetam desenhos de animais nas noites de eclipse.",
                "A rota percorrida pelos aviões comerciais para desviar das constelações perigosas durante voos noturnos."
            ],
            "A",
            "O Zodíaco é a faixa da esfera celeste que abrange o plano orbital dos corpos do Sistema Solar (a Eclíptica), contendo 13 constelações astronômicas."
        ),
        (
            "Dois observadores olham para o céu na mesma data e hora: o primeiro está em uma praia deserta no litoral da Bahia e o segundo no centro da cidade de São Paulo. Por que o primeiro observador consegue contar centenas de estrelas a mais na constelação do Cruzeiro do Sul e na Via Láctea?",
            [
                "Na praia deserta não há iluminação pública excessiva para espalhar luz na atmosfera, preservando o contraste e permitindo enxergar estrelas de magnitude aparente mais fraca.",
                "O ar da praia é feito de oxigênio puro que atua como uma lente de aumento telescópica natural.",
                "Em São Paulo as estrelas não conseguem brilhar porque o barulho dos carros assusta os fótons luminosos.",
                "A gravidade da praia atrai as estrelas para mais perto do solo facilitando a visão a olho nu.",
                "A cidade de São Paulo fica em outro planeta onde as constelações do Cruzeiro não existem."
            ],
            "A",
            "A poluição luminosa urbana eleva o brilho do fundo do céu, suprimindo o contraste e ocultando estrelas fracas (com magnitude superior a 3 ou 4)."
        ),
        (
            "Qual é o significado astronômico do termo 'Zênite' na mecânica observacional do céu noturno?",
            [
                "O ponto imaginário da esfera celeste localizado exatamente na vertical acima da cabeça do observador (ângulo de 90 graus com o horizonte).",
                "O ponto em que o Sol nasce no horizonte todas as manhãs de equinócio de primavera.",
                "A estrela mais distante já fotografada pelo telescópio espacial James Webb no Universo profundo.",
                "A linha reta que divide o planeta Terra em dois hemisférios matemáticos idênticos.",
                "O local subterrâneo onde as constelações descansam durante as horas claras do dia."
            ],
            "A",
            "O Zênite é o ponto do céu que intercepta a reta vertical perpendicular ao plano do horizonte no local onde o observador se encontra."
        ),
        (
            "Na constelação de Touro (vizinha a Órion), brilha um famoso aglomerado estelar aberto visível a olho nu como um pequeno grupo de joias cintilantes azuis. Trata-se das:",
            [
                "Plêiades (ou Sete Estrelo).",
                "Manchas de Magalhães.",
                "Luas de Galileu.",
                "Cauda do Escorpião.",
                "Nuvens de Oort."
            ],
            "A",
            "As Plêiades (M45) são um aglomerado estelar aberto jovem com centenas de estrelas quentes, famosas na cultura popular brasileira como o 'Sete Estrelo'."
        ),
        (
            "Por que os mapas celestes impressos para uso no campo têm o ponto cardeal 'Leste' posicionado à esquerda e o 'Oeste' à direita, ao contrário dos mapas geográficos convencionais de cidades e países?",
            [
                "Porque o mapa celeste é desenhado para ser segurado acima da cabeça do observador, olhando para cima em direção à abóbada do céu.",
                "Porque os astrônomos do passado cometeram um erro cartográfico e esqueceram de consertar os mapas modernos.",
                "Porque a Terra gira de trás para frente quando o observador viaja para o Hemisfério Sul.",
                "Porque o polo magnético da Terra inverte de posição todas as vezes que o Sol se põe no horizonte.",
                "Porque o Leste e o Oeste trocam de lugar durante a noite devido à atração gravitacional da Lua."
            ],
            "A",
            "Mapas geográficos olham para o chão (para baixo); cartas celestes olham para a cúpula do céu (para cima), o que inverte a projeção lateral Leste-Oeste."
        ),
        (
            "Em relação à 'Eclíptica', como ela é definida na cartografia celeste e qual a sua relação com os eclipses solares e lunares?",
            [
                "É o caminho aparente que o Sol traça na esfera celeste ao longo do ano (reflexo da órbita terrestre); os eclipses só acontecem quando a Lua cruza essa mesma linha nos nós orbitais.",
                "É uma fita de fogo invisível que liga o polo norte ao polo sul magnético da Terra.",
                "É a trajetória circular percorrida por cometas perigosos que colidem com a atmosfera a cada dez anos.",
                "É a linha que divide as estrelas quentes e azuis das estrelas frias e vermelhas da Via Láctea.",
                "É a fronteira oficial entre as 88 constelações modernas e os asterismos da antiguidade."
            ],
            "A",
            "A Eclíptica é o plano da órbita da Terra projetado no céu; os eclipses ocorrem estritamente quando a Lua cheia ou nova cruza a linha da eclíptica."
        ),
        (
            "Ao apontar a câmera de um smartphone equipado com giroscópio e GPS para o chão em direção aos pés durante a noite em um aplicativo planetário (como o SkyView), o aplicativo mostra constelações. Por que isso acontece?",
            [
                "O aplicativo calcula a posição tridimensional da esfera celeste inteira e mostra as constelações que estão brilhando do outro lado do planeta Terra sob os nossos pés.",
                "A câmera do smartphone possui raios X que conseguem atravessar milhares de quilômetros de rochas sólidas do solo.",
                "O smartphone está captando imagens de estrelas reais que caíram no núcleo de ferro derretido da Terra.",
                "Trata-se de uma falha de software que mistura fotos de satélites com a memória do aparelho telefônico.",
                "As constelações entram no solo durante o dia para descansar e saem pela atmosfera quando a noite chega."
            ],
            "A",
            "Softwares planetários calculam a esfera celeste em 360 graus por trigonometria esférica, mostrando astros que estão sob o horizonte físico local."
        ),
        (
            "Qual é a importância histórica e cultural de resgatar o conhecimento astronômico dos povos originários brasileiros nas aulas de Ciências?",
            [
                "Valorizar a ciência ancestral e as cosmologias indígenas, demonstrando que diferentes culturas desenvolveram métodos sofisticados e legítimos de leitura do céu para sua subsistência e calendário.",
                "Provar que os povos indígenas possuíam telescópios espaciais semelhantes ao telescópio Hubble.",
                "Substituir todos os conceitos da física moderna por rituais de feitiçaria meteorológica.",
                "Mostrar que os indígenas acreditavam que a Terra era plana e sustentada por tartarugas marinhas.",
                "Demonstrar que a Astronomia só começou a existir após o lançamento do primeiro satélite artificial."
            ],
            "A",
            "A arqueoastronomia e etnoastronomia indígena valorizam a pluralidade de saberes e mostram como povos tradicionais dominavam os ciclos astronômicos agrários."
        ),
        (
            "Em relação ao movimento das estrelas no céu noturno ao longo de uma mesma noite (de hora em hora), elas parecem nascer no Leste e se pôr no Oeste. Essa trajetória aparente noturna decorre de qual movimento real?",
            [
                "Do movimento de rotação da Terra em torno de seu próprio eixo imaginário de Oeste para Leste.",
                "Da translação da Terra ao redor do Sol completando uma volta a cada 365 dias.",
                "Do deslocamento das estrelas que viajam em bando pelo vácuo do espaço a cada madrugada.",
                "Da atração magnética exercida pelos oceanos sobre as constelações do horizonte.",
                "Da respiração dos ventos solares que empurram os pontos luminosos da atmosfera."
            ],
            "A",
            "A rotação terrestre de Oeste para Leste produz a ilusão de movimento diurno e noturno aparente de todos os astros em sentido oposto (Leste para Oeste)."
        )
    ]

    dificeis = [
        (
            r"A determinação precisa das distâncias estelares na galáxia fundamenta-se no método trigonométrico da Paralaxe Estelar Anual. Conforme a Terra translada em sua órbita elíptica ao redor do Sol com um semieixo maior de $1 \text{ Unidade Astronômica}$ ($1 \text{ UA} \approx 1{,}496 \times 10^8 \text{ km}$), uma estrela relativamente próxima aparenta oscilar angularmente em relação ao fundo de galáxias remotas ao longo de seis meses. O ângulo de paralaxe heliocêntrica ($p$, em segundos de arco) relaciona-se com a distância ($d$, em parsecs) pela equação geométrica $d = \frac{1}{p}$. Se a estrela Alfa do Centauro (Rigil Kentaurus) apresenta um ângulo de paralaxe anual de $p = 0{,}768''$, deduza o cálculo de sua distância em parsecs e anos-luz (sabendo que $1 \text{ pc} \approx 3{,}2616 \text{ anos-luz}$) e explique por que esse efeito de paralaxe era indetectável pelos astrônomos da Grécia Antiga que defendiam o modelo geocêntrico.",
            [
                r"A distância calculada é $d = \frac{1}{0{,}768} \approx 1{,}302 \text{ pc} \times 3{,}2616 \approx 4{,}25 \text{ anos-luz}$; os gregos antigos não detectavam essa oscilação angular porque as estrelas estão a distâncias cósmicas descomunais, gerando paralaxes subangulares minúsculas (< 1'') invisíveis ao olho nu sem instrumentação telescópica moderna, o que os levou a concluir erroneamente que a Terra estava imóvel.",
                "A distância é de 100 quilômetros da superfície terrestre; os gregos não detectavam a paralaxe porque viajavam até a estrela a pé durante o inverno.",
                "A estrela Alfa do Centauro fica colada na atmosfera terrestre a 20 metros acima das nuvens; os gregos antigos ignoravam isso por falta de óculos.",
                "O cálculo resulta em zero parsecs provando que as estrelas são projeções bidimensionais emitidas pelo fogo do centro da Terra.",
                "A paralaxe estelar é uma ilusão óptica decorrente do calor dos desertos que não obedece a nenhuma lei trigonométrica do Universo."
            ],
            "A",
            r"Geometria do triângulo de paralaxe heliocêntrica e dedução numérica: O semieixo maior da órbita terrestre ($1 \text{ UA}$) serve como linha de base trigonométrica de um triângulo retângulo cujo vértice oposto é a estrela alvo. Pela definição astronômica, um parsec ($1 \text{ pc}$) é a distância na qual uma base de $1 \text{ UA}$ subtende um ângulo de paralaxe de exatamente um segundo de arco ($1'' = \frac{1}{3.600}^\circ$). Aplicando a fórmula fundamental: $d = 1 / p = 1 / 0{,}768 \approx 1{,}302 \text{ parsecs}$. Convertendo para anos-luz pela constante astronômica: $d = 1{,}302 \times 3{,}2616 \approx 4{,}247 \text{ anos-luz}$ (ou cerca de $4{,}017 \times 10^{13} \text{ km}$).",
            r"Análise histórica e o dilema epistemológico da Grécia Antiga: Filósofos da Antiguidade como Aristóteles compreendiam que, se a Terra orbitasse o Sol no espaço, as posições relativas das estrelas fixas deveriam obrigatoriamente sofrer deslocamento angular aparente periódico ao longo das estações do ano (paralaxe estelar). Como os astrônomos gregos observavam o céu estritamente a olho nu — cuja acuidade visual humana máxima de resolução angular atinge cerca de $1' = 60''$ —, um ângulo de paralaxe inferior a um segundo de arco ($< 1''$) era mais de sessenta vezes menor que o limite biológico da visão humana. Sem conseguir detectar nenhum desvio paraláctico nas constelações ao longo dos meses e julgando inconcebível que as estrelas estivessem a distâncias incomensuravelmente astronômicas (centenas de milhares de vezes maiores que a órbita da Terra), eles deduziram logicamente, porém de forma errônea, que a Terra devia estar estacionária no centro do Universo (o modelo geocêntrico ptolomaico), teoria que perdurou por quase dois milênios até a primeira medição telescópica pioneira de Friedrich Bessel em 1838."
        ),
        (
            r"O eixo de rotação da Terra não aponta para uma direção eternamente estática no espaço cósmico. Em virtude do achatamento polar terrestre gerado pela força centrífuga de rotação e da atração gravitacional combinada da Lua e do Sol sobre a protuberância equatorial da Terra, o nosso planeta executa um movimento cônico lento denominado 'Precessão dos Equinócios', com um período de ciclo completo de cerca de 25.770 anos (o Ano Platônico). Sob a mecânica celeste e a cartografia estelar, quais são as consequências desse movimento precessional sobre a posição dos polos celestes e sobre as datas em que o Sol transita pelas constelações do Zodíaco astronômico contemporâneo?",
            [
                r"O eixo terrestre descreve um círculo de 23,5° de raio em torno do polo da eclíptica, alterando a estrela que atua como Estrela Polar e deslocando o ponto vernal ($\gamma$) ao longo da eclíptica à taxa de cerca de $50{,}3''$ por ano; isso gera uma defasagem de quase um mês inteiro entre os signos da astrologia antiga e as constelações astronômicas reais em que o Sol transita hoje.",
                "A precessão dos equinócios faz a Terra virar de cabeça para baixo a cada 50 anos congelando todos os oceanos equatoriais.",
                "O movimento precessional faz com que o Sol pare de nascer no leste e passe a orbitar o planeta Marte em linha reta.",
                "A atração da Lua faz a Terra encolher cinquenta por cento do seu raio a cada virada de milênio cósmico.",
                "Esse fenômeno é uma lenda mitológica medieval que não produz nenhuma alteração observável no céu estrelado."
            ],
            "A",
            r"Mecânica do torque gravitacional e dinâmica do giroscópio terrestre: A Terra não é uma esfera geométrica perfeita, mas um esferoide oblato com protuberância equatorial (raio equatorial cerca de 21 km maior que o polar). Como o plano do equador terrestre está inclinado em cerca de $23{,}44^\circ$ em relação ao plano da eclíptica (e a órbita lunar inclina-se cerca de $5^\circ$), as forças gravitacionais diferenciais exercidas pelo Sol e pela Lua atraem essa massa equatorial assimétrica com maior intensidade no lado voltado para o astro. Esse gradiente gera um torque restaurador líquido que tenta alinhar o plano equatorial com a eclíptica. Comportando-se como um giroscópio mecanicista em rápida rotação sobre si mesmo, o eixo de rotação não se deita, mas precessa lentamente em sentido retrógrado (de leste para oeste) em torno do eixo perpendicular à eclíptica com uma abertura angular de $2 \times 23{,}44^\circ \approx 47^\circ$.",
            r"Deriva cartográfica dos polos celestes e defasagem do Zodíaco: Ao longo do ciclo precessional de aproximadamente 25.772 anos, o Polo Norte Celeste traça uma trajetória circular na esfera celeste. Atualmente, ele aponta quase diretamente para a estrela Polaris ($\alpha \text{ Ursae Minoris}$); há cerca de 5.000 anos, apontava para Thuban ($\alpha \text{ Draconis}$), e daqui a cerca de 12.000 anos apontará para a supergigante Vega ($\alpha \text{ Lyrae}$). Concomitantemente, a interseção entre o equador celeste e a eclíptica — o Ponto Vernal ou Ponto de Áries ($\gamma$), que marca o equinócio de março — recua cerca de 50,3 segundos de arco por ano ($1^\circ$ a cada 71,6 anos). Quando os babilônios e gregos compilaram os signos do zodíaco há 2.500 anos, o equinócio de março coincidia com a constelação de Áries. Hoje, devido à precessão acumulada de mais de $30^\circ$, o Sol no início da primavera do Hemisfério Norte encontra-se na constelação astronômica de Peixes e desloca-se rumo a Aquário, demonstrando o completo anacronismo e a falsidade astronômica dos signos astrológicos da cultura de massa."
        ),
        (
            r"O brilho de uma estrela observado na Terra é expresso quantitativamente pela sua 'Magnitude Aparente' ($m$), uma escala logarítmica inversa formalizada matematicamente pelo astrônomo britânico Norman Pogson em 1856: $m_1 - m_2 = -2{,}5 \cdot \log_{10} \left( \frac{F_1}{F_2} \right)$, onde $F_1$ e $F_2$ representam os fluxos luminosos de radiação recebidos na superfície terrestre (em $\text{W/m}^2$). Considere a estrela Sirius ($m_1 = -1{,}44$, a mais brilhante do céu) e a estrela Pálida do Cruzeiro do Sul ($\epsilon \text{ Crucis}$, $m_2 = +3{,}56$). Calcule analiticamente a razão exata entre o fluxo de luz recebido de Sirius e o fluxo de luz recebido da estrela Pálida na Terra e explique o significado físico de uma diferença de 5 magnitudes na escala de Pogson.",
            [
                r"A diferença de magnitude é $\Delta m = 3{,}56 - (-1{,}44) = 5{,}00$; aplicando a equação de Pogson, $\frac{F_1}{F_2} = 10^{\frac{5{,}00}{2{,}5}} = 10^2 = 100$, demonstrando que Sirius entrega à Terra exatamente 100 vezes mais fluxo luminoso por unidade de área do que a estrela $\epsilon \text{ Crucis}$; por definição, uma diferença de 5 magnitudes corresponde precisamente a uma razão de fluxo luminoso de 100 para 1.",
                "A razão de fluxo é igual a 5 vezes, porque a escala de Pogson é linear direta sem logaritmos.",
                "Sirius é menos brilhante que a estrela Pálida porque números negativos indicam escuridão absoluta.",
                "A diferença de fluxo é nula porque todas as estrelas do Universo emitem a mesma quantidade de fótons por segundo.",
                "O cálculo comprova que a estrela Pálida é uma supernova que ilumina mil vezes mais que o Sol."
            ],
            "A",
            r"Fundamentação psicofísica e dedução matemática da escala de Pogson: No século II a.C., o astrônomo grego Hiparco catalogou as estrelas visíveis a olho nu em seis classes de brilho (magnitudes), onde as mais brilhantes eram classificadas como 'primeira magnitude' ($m=1$) e as mais fracas no limite da visibilidade humana eram de 'sexta magnitude' ($m=6$). No século XIX, psicofísicos descobriram a Lei de Weber-Fechner, que postula que a percepção sensorial humana de intensidade (como visão e audição) responde logaritmicamente ao estímulo físico. Em 1856, Norman Pogson observou que uma estrela clássica de primeira magnitude era cerca de 100 vezes mais luminosa em fluxo medido por fotômetros que uma de sexta magnitude ($\Delta m = 5$). Para fixar a escala, ele definiu que um intervalo de 5 magnitudes corresponde exatamente a uma razão de fluxo de 100:1 ($(\sqrt[5]{100})^{\Delta m} \approx 2{,}512^{\Delta m}$).",
            r"Resolução analítica e significado quantitativo: A equação de Pogson expressa: $m_1 - m_2 = -2{,}5 \cdot \log_{10}(F_1 / F_2) \implies \log_{10}(F_1 / F_2) = (m_2 - m_1) / 2{,}5$. Substituindo os valores da questão: $\Delta m = m_2 - m_1 = 3{,}56 - (-1{,}44) = 5{,}00$. Aplicando o expoente: $F_1 / F_2 = 10^{5{,}00 / 2{,}5} = 10^{2{,}0} = 100$. Isso demonstra com rigor físico-matemático absoluto que os fótons emitidos por Sirius atingem nossos olhos e detectores fotométricos na Terra com uma densidade de fluxo de energia cem vezes superior à de $\epsilon \text{ Crucis}$. Crucialmente, como a escala é inversa, magnitudes negativas (como Sirius $-1{,}44$, a Lua Cheia $-12{,}7$ e o Sol $-26{,}7$) denotam astros de brilho aparente formidável."
        ),
        (
            r"A cor e o espectro de radiação térmica de uma estrela estão diretamente conectados à sua temperatura termodinâmica de superfície efetiva ($T_{\text{eff}}$), conforme expresso pela Lei do Deslocamento de Wien para corpos negros ideais: $\lambda_{\text{pico}} \cdot T_{\text{eff}} = b$, onde $b \approx 2{,}898 \times 10^{-3} \text{ m}\cdot\text{K}$ é a constante de proporcionalidade de Wien e $\lambda_{\text{pico}}$ é o comprimento de onda em que a densidade de emissão monocromática é máxima. Compare a física da radiação da supergigante vermelha Betelgeuse em Órion ($T_{\text{eff}} \approx 3.500 \text{ K}$) com a da supergigante azul Rigel ($T_{\text{eff}} \approx 12.000 \text{ K}$), calculando seus comprimentos de onda de pico e explicando por que estrelas quentes aparentam ser azuladas e estrelas frias aparentam ser avermelhadas aos olhos humanos.",
            [
                r"Betelgeuse emite seu pico em $\lambda_{\text{pico}} \approx \frac{2{,}898 \times 10^{-3}}{3.500} \approx 828 \text{ nm}$ (na faixa do infravermelho próximo/borda vermelha do visível), exibindo cor avermelhada; Rigel emite seu pico em $\lambda_{\text{pico}} \approx \frac{2{,}898 \times 10^{-3}}{12.000} \approx 241 \text{ nm}$ (no ultravioleta/azul profundo), emitindo predominância de fótons de alta energia na faixa do azul e branco-azulada aos nossos olhos.",
                "Betelgeuse é vermelha porque está pegando fogo com oxigênio florestal e Rigel é azul porque é feita de gelo de água pura.",
                "A lei de Wien indica que as estrelas azuis são as mais frias do céu e as estrelas vermelhas são as mais quentes.",
                "A cor das estrelas depende exclusivamente da cor das nuvens que passam na frente da Lua durante o eclipse.",
                "Ambas as estrelas emitem no mesmo comprimento de onda verde puro que é distorcido pelos óculos dos astrônomos."
            ],
            "A",
            r"Fundamentação teórica da Lei de Planck e Deslocamento de Wien: Estrelas comportam-se com notável aproximação como radiadores térmicos perfeitos (corpos negros). A distribuição espectral de sua radiância é descrita pela Lei de Planck. Conforme a temperatura termodinâmica de superfície aumenta, a curva espectral não apenas se eleva verticalmente em radiância total (Lei de Stefan-Boltzmann, $F = \sigma T^4$), mas seu ponto máximo de emissão desloca-se progressivamente para comprimentos de onda mais curtos e energéticos. Derivando a função de Planck em relação a $\lambda$ e igualando a zero, obtém-se a Lei de Wien: $\lambda_{\text{pico}} = b / T$.",
            r"Cálculo comparativo e biofísica da percepção cromática: 1) Para Betelgeuse ($T = 3.500 \text{ K}$): $\lambda_{\text{pico}} = 2{,}898 \times 10^{-3} / 3.500 \approx 8{,}28 \times 10^{-7} \text{ m} = 828 \text{ nanômetros}$. O pico situa-se no infravermelho próximo; na região da luz visível (380 a 750 nm), a cauda de emissão declina acentuadamente do vermelho para o violeta. Os fotorreceptores da retina humana (cones L sensíveis ao vermelho) são muito mais ativados que os cones M e S, conferindo à estrela uma cor âmbar-avermelhada característica. 2) Para Rigel ($T = 12.000 \text{ K}$): $\lambda_{\text{pico}} = 2{,}898 \times 10^{-3} / 12.000 \approx 2{,}415 \times 10^{-7} \text{ m} = 241{,}5 \text{ nanômetros}$. O pico situa-se na faixa do ultravioleta profundo (UV-C); na faixa visível, a curva de emissão desce do azul/violeta para o vermelho, havendo abundância maciça de fótons azuis de alta energia ($h\nu$), estimulando simultaneamente os cones S e M da retina e produzindo a percepção de um azul-celeste brilhante e gélido."
        ),
        (
            r"O sistema de coordenadas equatoriais celestes é o padrão cartográfico internacional utilizado para mapear a posição exata de estrelas, galáxias e constelações na esfera celeste, sendo análogo ao sistema de coordenadas geográficas terrestres (Latitude e Longitude). Esse sistema projeta a geometria terrestre no espaço infinito, definindo a 'Declinação' ($\delta$, expressa em graus de $-90^\circ$ a $+90^\circ$) e a 'Ascensão Reta' ($\alpha$, expressa em horas, minutos e segundos de $0\text{h}$ a $24\text{h}$). Como o equador celeste e o Ponto Vernal ($\gamma$) são definidos como os eixos de referência fundamentais desse sistema e por que as coordenadas equatoriais das estrelas permanecem essencialmente fixas na escala de décadas, independentemente da rotação diária da Terra e da latitude do observador?",
            [
                r"O equador celeste é a projeção do equador terrestre no céu (onde $\delta = 0^\circ$) e a ascensão reta é medida a partir do Ponto Vernal ($\gamma$, cruzamento da eclíptica com o equador celeste no equinócio de março); as coordenadas são intrínsecas à esfera celeste e giram solidárias com as estrelas, mantendo-se imutáveis perante a rotação diária da Terra e permitindo catalogar astros de forma universal.",
                "A ascensão reta mede a velocidade do vento na atmosfera e a declinação mede a temperatura da estrela em graus Celsius.",
                "O ponto vernal é a cratera lunar onde todos os satélites de GPS pousam para sincronizar o horário mundial.",
                "As coordenadas equatoriais mudam a cada cinco minutos exigindo redesenhar todos os mapas celestes do mundo.",
                "O sistema de coordenadas celestes foi banido pela UAI sendo substituído por fotos de satélites no smartphone."
            ],
            "A",
            r"Geometria esférica do referencial equatorial celeste: A cartografia celeste requer um sistema inercial que não dependa da posição geográfica momentânea do observador no solo nem da rotação diária da Terra. Para tanto, projeta-se o centro de massa da Terra no centro da esfera celeste aparente. O plano do equador terrestre estende-se até o infinito, intersectando a esfera celeste no *Equador Celeste*. A Declinação ($\delta$) mede a distância angular perpendicular a partir do equador celeste em direção aos polos: positiva ($0^\circ \text{ a } +90^\circ$) em direção ao Polo Norte Celeste e negativa ($0^\circ \text{ a } -90^\circ$) em direção ao Polo Sul Celeste, funcionando exatamente como a latitude geográfica.",
            r"Ponto de referência fiducial e invariância do sistema: Para definir o meridiano de referência zero de longitude celeste, adota-se o *Ponto Vernal* ($\gamma$ ou Primeiro Ponto de Áries), que é o ponto geométrico nodal onde a órbita aparente do Sol (a Eclíptica) cruza o Equador Celeste no sentido sul-norte no equinócio de março. A Ascensão Reta ($\alpha$) é o arco angular medido sobre o equador celeste a partir do Ponto Vernal no sentido direto (para o leste), expressa em unidades de tempo ($0\text{h} \text{ a } 24\text{h}$, onde $1\text{h} = 15^\circ$), dividida em minutos e segundos de tempo. Como o Ponto Vernal e o equador celeste giram em perfeita sincronia com o referencial das estrelas fixas de fundo durante a rotação da Terra, a Ascensão Reta e a Declinação de uma estrela (como Betelgeuse: $\alpha = 05\text{h } 55\text{m}$, $\delta = +07^\circ 24'$) permanecem praticamente constantes ao longo de anos e séculos (sofrendo apenas ajustes mínimos por precessão e movimento próprio secular), servindo como o catálogo cartográfico universal definitivo para apontamento de telescópios e navegação espacial interplanetária."
        ),
        (
            r"Na física da instrumentação óptica astronômica, o poder de resolução angular de um telescópio amador utilizado para separar estrelas binárias visuais estreitas nas constelações (como separar as componentes Alfa Centauri A e B, ou as componentes da estrela dupla Albireo em Cisne) é estritamente limitado pelo fenômeno ondulatório da 'Difração da Luz' na borda circular da abertura da objetiva. De acordo com o Critério de Resolução de Rayleigh: $\theta_{\text{mín}} = 1{,}22 \cdot \frac{\lambda}{D}$, onde $\theta_{\text{mín}}$ é o ângulo limite de separação (em radianos), $\lambda$ é o comprimento de onda da luz observada e $D$ é o diâmetro da abertura (diâmetro do espelho ou lente do telescópio). Calcule analiticamente a resolução angular teórica (em segundos de arco) de um telescópio refletor amador com abertura de $D = 200 \text{ mm}$ ($0{,}2 \text{ m}$) operando no comprimento de onda de luz visível média ($\lambda = 550 \text{ nm} = 5{,}5 \times 10^{-7} \text{ m}$) e explique por que a turbulência atmosférica terrestre (seeing) impõe um teto prático à resolução no solo.",
            [
                r"O ângulo limite é $\theta_{\text{mín}} = 1{,}22 \cdot \frac{5{,}5 \times 10^{-7}}{0{,}2} \approx 3{,}355 \times 10^{-6} \text{ radianos} \approx 0{,}69''$ de arco; contudo, a turbulência térmica na atmosfera terrestre (seeing) borra e agita os discos de Airy das estrelas, limitando a resolução prática de qualquer telescópio no solo ao teto típico de $1''$ a $2''$, justificando o envio de telescópios espaciais como o Hubble e James Webb para fora da atmosfera.",
                "A resolução angular de qualquer telescópio é de 100 graus, permitindo enxergar as bandeiras na Lua a olho nu.",
                "O diâmetro da abertura não tem efeito na luz porque a difração só ocorre dentro de garrafas de vidro vazias.",
                "A turbulência atmosférica melhora a resolução do telescópio congelando a luz e eliminando todos os borrões.",
                "O critério de Rayleigh foi revogado pela física quântica demonstrando que a luz viaja em linha reta sem ondas."
            ],
            "A",
            r"Dedução da difração de Fraunhofer em abertura circular: Quando a frente de onda plana paralela procedente de uma estrela pontual distante atravessa a pupila de entrada circular de diâmetro $D$ de um telescópio, a interferência difrativa de Fraunhofer gera no plano focal uma figura de difração característica composta por um disco central luminoso (Disco de Airy) cercado por anéis concêntricos tênues. O primeiro mínimo de intensidade nula ocorre no ângulo $\theta$ que satisfaz $J_1(\pi D \theta / \lambda) = 0$, cuja primeira raiz é $\pi D \theta / \lambda = 3{,}8317$, resultando no clássico Critério de Rayleigh: $\theta_{\text{mín}} = 1{,}21966 \cdot \lambda / D$. Pelo critério, duas estrelas vizinhas são consideradas resolvidas como objetos distintos quando o centro do disco de Airy de uma coincide com o primeiro mínimo do disco da outra.",
            r"Cálculo numérico e a barreira do seeing atmosférico: Substituindo os valores: $\theta_{\text{mín}} = 1{,}22 \times \frac{5{,}5 \times 10^{-7} \text{ m}}{0{,}20 \text{ m}} = 3{,}355 \times 10^{-6} \text{ radianos}$. Convertendo para segundos de arco (onde $1 \text{ rad} = \frac{180 \times 3.600}{\pi} \approx 206.265''$): $\theta_{\text{mín}} = 3{,}355 \times 10^{-6} \times 206.265 \approx 0{,}692''$ de arco. Teoricamente, esse espelho de 20 cm resolveria estrelas binárias separadas por menos de 0,7 segundos de arco. No entanto, no solo terrestre, feixes de luz estelar atravessam quilômetros de ar atmosférico agitado por correntes de convecção térmica com gradientes contínuos de índice de refração. Essas células turbulentas deformam a frente de onda óptica em frações de milissegundo, transformando o disco de Airy em uma mancha borrada e trêmula (*seeing disk*) cujo diâmetro angular médio raramente cai abaixo de $1''$ a $1{,}5''$ mesmo em locais privilegiados. Isso anula a vantagem teórica de telescópios gigantes no solo para imagens de alta resolução direta sem sistemas avançados de óptica adaptativa e justifica o imenso investimento científico na colocação de observatórios no vácuo espacial absoluto."
        ),
        (
            r"No estudo da astrofísica estelar moderna, as estrelas das constelações são classificadas no Diagrama de Hertzsprung-Russell (Diagrama H-R), que mapeia a Luminosidade absoluta intrínseca das estrelas (ou Magnitude Absoluta $M$) em função de sua Temperatura Efetiva superficial ($T_{\text{eff}}$, ou Tipo Espectral O, B, A, F, G, K, M). Cerca de 90% de todas as estrelas conhecidas (incluindo o nosso Sol, uma estrela anã amarela G2V) encontram-se alinhadas ao longo de uma faixa diagonal contínua e estável denominada 'Sequência Principal'. Qual é a condição física e termonuclear fundamental que mantém uma estrela em equilíbrio hidrostático estável na Sequência Principal e em qual fase evolutiva dramática encontram-se as estrelas supergigantes Betelgeuse (em Órion) e Antares (em Escorpião) no Diagrama H-R?",
            [
                r"Na Sequência Principal, a estrela mantém o equilíbrio hidrostático perfeito sustentando a fusão nuclear termodinâmica de hidrogênio em hélio no seu núcleo estelar (cadeia próton-próton ou ciclo CNO); Betelgeuse e Antares já esgotaram todo o hidrogênio de seus núcleos, abandonaram a Sequência Principal e expandiram-se colossalmente na fase de supergigantes vermelhas fundindo hélio e elementos pesados em cascas, na iminência evolutiva de colapsarem e explodirem como supernovas de colapso de núcleo.",
                "A sequência principal é uma esteira rolante de ferro onde as estrelas viajam até caírem no centro da Terra.",
                "O Sol é uma supergigante vermelha que funde chumbo e ferro sólido no seu interior há cinquenta bilhões de anos.",
                "Betelgeuse e Antares são planetas gasosos que estão esfriando para se transformarem em cometas de gelo.",
                "O equilíbrio hidrostático significa que as estrelas são feitas de água líquida em ebulição térmica contínua."
            ],
            "A",
            r"Física do equilíbrio hidrostático e fusão nuclear de hidrogênio na Sequência Principal: Uma estrela é uma gigantesca esfera de plasma autogravitante mantida em perfeita homeostase mecânica pela equação do equilíbrio hidrostático: $dP/dr = -G M(r) \rho(r) / r^2$, onde o gradiente interno de pressão de gás e radiação para fora equilibra exatamente a colossal força atrativa gravitacional para dentro. Na Sequência Principal do Diagrama H-R, a fonte energética sustentável que alimenta essa pressão térmica durante bilhões de anos é a fusão termonuclear estável de núcleos de hidrogênio em núcleos de hélio ($4 ^1\text{H} \to ^4\text{He} + 2e^+ + 2\nu_e + 26{,}7 \text{ MeV}$) no caroço estelar superdenso e superaquecido ($T > 10^7 \text{ K}$), seja pela cadeia Próton-Próton (em estrelas de baixa massa) ou pelo Ciclo CNO catalítico (em estrelas massivas).",
            r"Evolução pós-sequência principal e o destino de Betelgeuse e Antares: Betelgeuse e Antares iniciaram suas vidas como estrelas azuis quentes e massivas ($M \approx 12 \text{ a } 18 \text{ massas solares}$). Devido à sua altíssima massa, queimaram seu hidrogênio central a taxas astronômicas em apenas alguns milhões de anos. Ao esgotarem o hidrogênio do núcleo, o caroço estelar de hélio colapsou gravitacionalmente, elevando a temperatura central a mais de $10^8 \text{ K}$ e deflagrando a queima de hélio pelo processo Triplo-Alfa ($3 ^4\text{He} \to ^{12}\text{C}$). A formidável liberação de energia térmica expandiu as camadas externas da estrela em centenas de milhões de quilômetros (o raio de Betelgeuse atinge mais de 700 a 900 vezes o raio solar, ultrapassando a órbita de Marte e Júpiter se estivesse no centro do Sistema Solar). Por expansão adiabática brutal, a temperatura superficial caiu para ~3.500 K (espectro M), posicionando-as no canto superior direito do Diagrama H-R como Supergigantes Vermelhas. Ambas encontram-se no estágio terminal avançado de fusão de elementos pesados em cascas concêntricas (hélio, carbono, oxigênio, néon, silício). Quando o caroço sintetizar ferro e níquel (onde as reações nucleares tornam-se endotérmicas), a pressão de radiação cessará em milissegundos e a estrela implodirá catastroficamente, explodindo como uma Supernova do Tipo II (colapso de núcleo), deixando como remanescente uma estrela de nêutrons ou um buraco negro estelar."
        ),
        (
            r"Na determinação da visibilidade estelar em noites escuras versus noites urbanas poluídas, o fluxo luminoso mínimo de uma estrela discernível pelo olho humano não adaptado define a 'Magnitude Limite a Olho Nu' ($NELM$, Naked-Eye Limiting Magnitude). Enquanto em um céu rural de deserto (Bortle 1 ou 2) a $NELM$ atinge magnitudes fracas de até $+6{,}5$ a $+7{,}0$, em um centro metropolitano poluído por luz artificial (Bortle 8 ou 9) a $NELM$ despenca para magnitudes brilhantes de apenas $+2{,}0$ a $+3{,}0$. Se a densidade estelar integrada da Via Láctea cresce exponencialmente com a magnitude conforme a relação empírica aproximada $N(m) \approx N_0 \cdot 10^{0{,}6 \cdot m}$ (onde $N(m)$ é o número total cumulativo de estrelas no céu mais brilhantes que a magnitude $m$), explique por que a perda de apenas 4 magnitudes no céu urbano reduz a contagem de estrelas visíveis de mais de 4.000 a 6.000 estrelas para menos de 20 a 50 pontos luminosos em toda a abóbada noturna.",
            [
                r"A relação volumétrica logarítmica dita que a cada aumento de magnitude incorpora-se uma casca esférica muito mais profunda do espaço; a perda de 4 magnitudes ($\Delta m = 4$) reduz o número cumulativo de estrelas por um fator teórico de $10^{0{,}6 \times 4} = 10^{2{,}4} \approx 251$ vezes, transformando um firmamento cintilante de milhares de estrelas em um céu urbano quase totalmente vazio onde apenas as estrelas de primeira magnitude conseguem vencer a poluição luminosa.",
                "A poluição luminosa queima fisicamente as estrelas do espaço apagando suas chamas atômicas para sempre.",
                "Em cidades grandes as estrelas viajam para o polo sul para não respirar a fumaça dos escapamentos de carros.",
                "A escala de Bortle é calculada contando o número de lâmpadas de postes que se quebram durante a chuva.",
                "A perda de magnitudes decorre da rotação da Terra que gira cem vezes mais rápido no centro das cidades."
            ],
            "A",
            r"Geometria estelar cumulativa e a dependência do fluxo luminoso: Em um modelo euclidiano estelar homogêneo infinito sem absorção interestelar, o fluxo de radiação estelar decai com o quadrado da distância ($F \propto 1/d^2 \implies d \propto F^{-1/2}$). Pela equação de Pogson, a magnitude é ligada ao fluxo por $F \propto 10^{-0{,}4 m}$, de modo que a distância máxima de detecção visual cresce exponencialmente com a magnitude limite: $d_{\text{máx}}(m) \propto 10^{0{,}2 m}$. Como o volume esférico espacial explorado pelo observador é proporcional ao cubo do raio de visada ($V \propto d_{\text{máx}}^3$), o número cumulativo de estrelas $N(m)$ até aquela magnitude limite escala rigorosamente com a potência de base dez: $N(m) \propto V \propto (10^{0{,}2 m})^3 = 10^{0{,}6 m}$.",
            r"Colapso visual numérico pela poluição luminosa urbana: Em um ambiente rural pristino de Escala de Bortle 1 ou 2, com $NELM \approx +6{,}5$, um observador humano com pupilas dilatadas a cerca de 7 mm e adaptado à escuridão consegue avistar cumulativamente em todo o hemisfério celeste cerca de 3.000 a 4.500 estrelas individuais simultâneas (totalizando cerca de 9.000 em toda a esfera celeste), além da estrutura contínua de milhões de estrelas não resolvidas da Via Láctea. Em contrapartida, no centro de uma megalópole com $NELM \approx +2{,}5$ (perda de $\Delta m = 4{,}0$), o fator de supressão numérico atinge: $N(6{,}5) / N(2{,}5) = 10^{0{,}6 \times 4{,}0} = 10^{2{,}4} \approx 251{,}2$. O número de estrelas visíveis acima do horizonte é dividido por mais de duzentas e cinquenta vezes! O observador urbano perde o acesso a todas as estrelas de 3ª, 4ª, 5ª e 6ª magnitude, restando no céu apenas os vértices brilhantes das constelações principais (como o triângulo do Cruzeiro sem a Intrometida, as Três Marias de Órion e Antares em Escorpião), empobrecendo drasticamente a experiência estética e o patrimônio científico cultural da humanidade."
        ),
        (
            r"O estudo da 'Etnoastronomia' contemporânea documentou que povos caçadores-coletores e agricultores tradicionais do Brasil desenvolveram sistemas calendáricos astronômicos de grande precisão baseados no 'Nascimento Heliacal' de constelações e asterismos. O nascimento heliacal de um astro ou constelação ocorre no primeiro dia do ano em que a estrela torna-se visível no horizonte leste na penumbra da alvorada, minutos antes do nascer do Sol, após semanas oculta pelo brilho solar. Descreva como o nascimento heliacal da constelação das Plêiades (o aglomerado estelar Seixu para os Tupi-Guarani) no início de junho marcava o ano novo indígena e o início da estação de preparo do solo e plantio da mandioca no planalto central brasileiro.",
            [
                r"O retorno visual das Plêiades no horizonte leste antes do amanhecer marcava o solstício de inverno e o início do ano civil e agrícola indígena, sincronizando com precisão o calendário comunitário com a época de queima da vegetação e semeadura antes da retomada das chuvas de primavera, evidenciando o domínio prático da mecânica celeste sem necessidade de relógios mecânicos.",
                "O nascimento heliacal ocorre quando uma estrela colide com o Sol gerando chamas que queimam a plantação de mandioca.",
                "As Plêiades eram consideradas deuses astronautas que pousavam na aldeia para colher milho com os guerreiros.",
                "O nascimento heliacal é uma ilusão de óptica provocada pela fumaça dos vulcões do mar Mediterrâneo.",
                "Os indígenas utilizavam o calendário astrológico grego de Ptolomeu traduzido para a língua tupi antiga."
            ],
            "A",
            r"Conceito astronômico e geometria do nascimento heliacal: Conforme a Terra translada em sua órbita, o Sol parece mover-se sobre a eclíptica a uma taxa média de cerca de $1^\circ$ por dia de oeste para leste em relação às estrelas de fundo. Quando o Sol encontra-se na mesma ascensão reta de um determinado asterismo ou constelação, o astro transita no céu durante o período diurno, ficando absolutamente invisível aos olhos humanos ofuscado pelo espalhamento de Rayleigh da luz solar na atmosfera. Conforme o Sol continua sua marcha aparente diária para o leste a cerca de $1^\circ$/dia, chega um momento crucial em que a estrela passa a nascer no horizonte leste minutos antes do Sol: trata-se do *Nascimento Heliacal* (*heliacal rising*), momento fugaz em que o astro reluz no céu crepuscular matutino logo acima da linha do horizonte antes de ser apagado pela aurora.",
            r"Aplicação calendárica e agroecológica na cultura Tupi-Guarani: Para os povos Tupi-Guarani, o aglomerado estelar das Plêiades é denominado *Seixu* (ou *Eichu*). Ao longo dos meses de abril e maio, o Seixu encontra-se invisível em conjunção solar. No início de junho (coincidindo com a aproximação do solstício de inverno no Hemisfério Sul), as Plêiades despontam no horizonte leste nos primeiros albores do amanhecer. Esse fenômeno de nascimento heliacal era celebrado como a chegada do 'Ano Novo Tupi-Guarani' (*Temoï*). Ele servia como um gatilho fenológico e ecológico infalível: sinalizava a chegada da época de seca e frio no sul/sudeste e planalto central brasileiro, período ideal para a derrubada e queima controlada da mata (*coivara*), preparo dos solos e plantio de variedades de mandioca e milho para que as mudas germinassem vigorosamente assim que as primeiras precipitações da estação chuvosa retornassem em outubro, demonstrando a perfeita fusão empírica entre astronomia observacional, botânica e sobrevivência coletiva ancestral."
        ),
        (
            r"Na determinação da visibilidade das constelações ao longo do ano, o conceito de 'Tempo Sideral Local' ($TSL$) e 'Ângulo Horário' ($H$) rege o instante exato em que uma estrela culmina no meridiano celeste local. Como a Terra gira sobre o seu próprio eixo de rotação em relação às estrelas distantes em um período de $23\text{h } 56\text{m } 04\text{s}$ (o Dia Sideral), enquanto o Dia Solar Médio convencional tem $24\text{h } 00\text{m } 00\text{s}$, deduza por que qualquer estrela ou constelação nasce no horizonte exatamente cerca de 4 minutos (mais precisamente 3 minutos e 56 segundos) mais cedo a cada dia consecutivo e como essa defasagem temporal acumulada ao longo de 30 dias ($~2 \text{ horas por mês}$) consolida a rotação sazonal das constelações ao longo do ano.",
            [
                r"Porque a Terra precisa girar cerca de $360{,}98^\circ$ para completar o dia solar de 24h e compensar seu avanço de $\sim 1^\circ$ por dia na órbita em torno do Sol; essa defasagem diária de 3m56s acumula 2 horas a cada mês (120 minutos), fazendo com que uma constelação que nascia às 22h em janeiro nasça às 20h em fevereiro e esteja em culminação meridiana no inverno.",
                "Porque o relógio da Terra sofre atrito mecânico com as marés oceânicas atrasando 4 minutos a cada volta completa.",
                "Porque a velocidade da luz desacelera no vácuo espacial durante a noite devido ao resfriamento do Sistema Solar.",
                "Porque os satélites de telecomunicações atrasam os sinais de rádio para sincronizar a internet nos continentes.",
                "Porque o Sol aumenta de tamanho 4 minutos a cada dia empurrando as constelações para trás."
            ],
            "A",
            r"Diferenciação física entre Dia Sideral e Dia Solar: O Dia Sideral é o intervalo de tempo necessário para que a Terra execute uma rotação completa de exatamente $360^\circ$ em torno de seu eixo polar em relação a um referencial inercial fixo no infinito (as estrelas distantes). Medições astrométricas precisas determinam sua duração em: $T_{\text{sid}} = 23\text{h } 56\text{m } 04{,}09\text{s} \approx 86.164{,}1 \text{ segundos}$. Enquanto a Terra completa essa rotação sobre si mesma, ela avança simultaneamente cerca de $1/365{,}25$ de sua órbita elíptica ao redor do Sol, deslocando-se um arco angular de aproximadamente $\Delta \theta = 360^\circ / 365{,}25 \approx 0{,}9856^\circ$ (quase um grau) em relação ao centro solar.",
            r"Dedução da defasagem diária e a rotação sazonal do céu: Para que o Sol volte a cruzar o meridiano local do observador (completando o Dia Solar de 24 horas = 86.400 segundos), a Terra precisa girar esse arco angular extra de cerca de $0{,}986^\circ$. Como a velocidade angular de rotação terrestre é de $15^\circ$ por hora (ou $1^\circ$ a cada 4 minutos), o tempo suplementar exigido é: $\Delta t = \frac{0{,}9856^\circ}{15^\circ/\text{h}} \times 60 \text{ min} \approx 3{,}94 \text{ minutos} = 3 \text{ minutos e } 56{,}4 \text{ segundos}$. Consequentemente, para um observador cujo relógio obedece ao tempo solar civil, o referencial das estrelas e constelações parece adiantar-se em 3 minutos e 56 segundos a cada ciclo solar de 24 horas. Ao longo de 30 dias consecutivos (um mês civil), essa defasagem acumula: $30 \times 3{,}94 \text{ min} \approx 118{,}2 \text{ minutos} \approx 2 \text{ horas}$. Uma constelação que cruza o meridiano às 22h no dia 1º de um mês culminará às 20h no dia 1º do mês seguinte, e às 10h da manhã seis meses depois (estando em pleno céu diurno ofuscada pelo Sol). Essa acumulação linear inexorável de 2 horas mensais completa exatamente 24 horas ao cabo de 12 meses ($12 \times 2\text{h} = 24\text{h}$), fechando a harmonia geométrica da visibilidade sazonal anual das constelações."
        ),
        (
            r"A cinemática estelar galáctica demonstra que as estrelas não estão imóveis no espaço cósmico, mas orbitam o centro da Via Láctea com velocidades de centenas de quilômetros por segundo. O vetor velocidade espacial de uma estrela decompõe-se na componente radial ($v_r$, paralela à linha de visada) e na velocidade tangencial ($v_t$, perpendicular à linha de visada), esta última mensurada como 'Movimento Próprio' angular secular ($\mu$, em segundos de arco por ano: $v_t = 4{,}74 \cdot \mu \cdot d$). Como o movimento próprio acumula deformações angulares perceptíveis ao longo de milênios, qual será o destino geométrico das constelações familiares como o Cruzeiro do Sul ou as Três Marias de Órion daqui a 50.000 ou 100.000 anos?",
            [
                r"Como as estrelas de uma constelação possuem vetores de velocidade espacial e distâncias tridimensionais inteiramente distintas, seus movimentos próprios individuais deformarão as linhas visuais gradualmente, fazendo com que as figuras familiares da cruz ou do caçador desvaneçam e deem lugar a arranjos geométricos completamente novos no céu futuro.",
                "As estrelas das constelações voarão em linha reta para dentro da atmosfera da Terra colidindo contra os polos magnéticos.",
                "As constelações permanecerão perfeitamente estáticas e imutáveis por trilhões de anos porque o Universo é rígido.",
                "O movimento próprio fará com que todas as estrelas do céu se juntem em um único ponto brilhante do tamanho da Lua.",
                "As estrelas de Órion estão presas por gravidade mútua e se moverão sempre desenhando o mesmo caçador para sempre."
            ],
            "A",
            r"Cinemática tridimensional estelar e velocidade tangencial: Cada estrela na vizinhança solar descreve uma órbita galáctica individual em torno do buraco negro supermassivo Sagittarius A*. O vetor velocidade tridimensional $\vec{v}$ projeta-se na linha de visada como velocidade radial ($v_r$, mensurada por desvio Doppler) e no plano do céu como velocidade tangencial ($v_t$). A velocidade tangencial traduz-se no deslocamento angular aparente denominado Movimento Próprio ($\mu = \sqrt{\mu_\alpha^2 \cos^2\delta + \mu_\delta^2}$, medido em milissegundos de arco por ano pelos satélites Hipparcos e Gaia). Pela relação trigonométrica estelar: $v_t = 4{,}74 \cdot \mu \cdot d$, onde $\mu$ está em segundos de arco/ano e a distância $d$ em parsecs.",
            r"Dissolução secular das constelações familiares: Como as estrelas que formam um asterismo (como as Três Marias ou o Cruzeiro do Sul) não possuem vínculo gravitacional entre si e encontram-se a profundidades distintas, seus vetores de movimento próprio apontam para direções aleatórias na esfera celeste com magnitudes desiguais. Na escala de uma vida humana (70-80 anos), esse deslocamento é imperceptível a olho nu (frações de segundo de arco). Contudo, na escala de tempo geológico e astronômico de dezenas de milênios, as distorções acumulam-se inexoravelmente. Em 50.000 anos, a estrela Rubídea ($\gamma \text{ Crucis}$, que está mais próxima de nós) terá se deslocado angularmente muito mais que a estrela de Magalhães ($\alpha \text{ Crucis}$), rompendo a simetria da cruz; a estrela Sirius terá se afastado e Betelgeuse terá explodido como supernova, transformando a constelação de Órion em uma figura irreconhecível e comprovando que as constelações são arranjos puramente efêmeros e transitórios na história cósmica."
        ),
        (
            r"A espectroscopia astronômica moderna permite medir com precisão a velocidade radial ($v_r$) das estrelas das constelações aplicando o Princípio Doppler-Fizeau às linhas espectrais atômicas de absorção de Fraunhofer: $\frac{\Delta \lambda}{\lambda_0} = \frac{v_r}{c}$, onde $\Delta \lambda = \lambda_{\text{obs}} - \lambda_0$ é o desvio no comprimento de onda, $\lambda_0$ é o comprimento de onda de repouso no laboratório e $c \approx 3 \times 10^5 \text{ km/s}$ é a velocidade da luz no vácuo. Se a linha de absorção de hidrogênio-alfa ($\text{H}\alpha$, $\lambda_0 = 656{,}28 \text{ nm}$) no espectro de Betelgeuse for observada no comprimento de onda $\lambda_{\text{obs}} = 656{,}326 \text{ nm}$, determine a velocidade radial dessa supergigante vermelha e classifique se ela está se aproximando ou se afastando do Sistema Solar.",
            [
                r"O desvio é positivo ($\Delta \lambda = +0{,}046 \text{ nm}$), configurando um desvio para o vermelho (redshift); a velocidade calculada é $v_r = c \cdot \frac{\Delta \lambda}{\lambda_0} = 300.000 \cdot \frac{0{,}046}{656{,}28} \approx +21 \text{ km/s}$, comprovando que Betelgeuse está se afastando do Sistema Solar a cerca de 21 km/s.",
                "O desvio é negativo indicando que Betelgeuse colidirá com a Terra na próxima semana a uma velocidade supersônica de 300 km/h.",
                "A velocidade radial é zero porque as estrelas de Órion não se movem na linha de visada do telescópio.",
                "O cálculo comprova que a estrela está girando em torno da Lua a uma velocidade dez vezes superior à velocidade da luz.",
                "As linhas de Fraunhofer medem apenas a temperatura da atmosfera e não guardam relação com a velocidade do astro."
            ],
            "A",
            r"Física ondulatória do Efeito Doppler relativístico/clássico para fótons: Quando uma fonte estelar emite radiação eletromagnética enquanto se desloca com velocidade radial $v_r$ em relação ao observador no referencial inercial, as frentes de onda sucessivas sofrem compressão espacial (se a fonte aproxima-se, gerando menor comprimento de onda / desvio para o azul - *blueshift*) ou distensão espacial (se a fonte afasta-se, gerando maior comprimento de onda / desvio para o vermelho - *redshift*). Para velocidades não relativísticas ($v_r \ll c$), a formulação linear de primeira ordem expressa com alta precisão: $z = \Delta \lambda / \lambda_0 = v_r / c$.",
            r"Resolução quantitativa e interpretação astrofísica: Calculando a variação do comprimento de onda da linha de absorção $\text{H}\alpha$ da série de Balmer: $\Delta \lambda = \lambda_{\text{obs}} - \lambda_0 = 656{,}326 \text{ nm} - 656{,}280 \text{ nm} = +0{,}046 \text{ nm}$. Como $\lambda_{\text{obs}} > \lambda_0$, o desvio é positivo (redshift espectral), indicando afastamento recíproco. Aplicando a equação de Doppler: $v_r = c \times (\Delta \lambda / \lambda_0) = 299.792{,}458 \text{ km/s} \times (0{,}046 / 656{,}28) \approx +21{,}01 \text{ km/s}$. Essa velocidade positiva de recessão de $\sim 21 \text{ km/s}$ reflete a dinâmica orbital intrínseca de Betelgeuse dentro do braço local de Órion na Via Láctea, demonstrando como a espectroscopia decompõe o movimento invisível das estrelas a olho nu."
        ),
        (
            r"A presença de grãos microscópicos de poeira cósmica no meio interestelar causa o fenômeno de 'Extinção Interestelar' e 'Avermelhamento Interestelar' da luz das estrelas que cruzam o plano galáctico da Via Láctea. Os grãos de poeira (compostos de silicatos, ferro e hidrocarbonetos aromáticos policíclicos com dimensões da ordem de 0,1 a 0,5 micrômetros) espalham e absorvem preferencialmente a luz de comprimentos de onda mais curtos (azul e ultravioleta) com muito maior eficácia que a luz de comprimentos de onda mais longos (vermelho e infravermelho). Como essa propriedade óptica explica a existência de nebulosas escuras célebres como o 'Saco de Carvão' encostado no Cruzeiro do Sul e por que os astrônomos utilizam telescópios espaciais infravermelhos (como o James Webb) para enxergar estrelas nascendo no interior dessas nuvens?",
            [
                r"O espalhamento preferencial de comprimentos de onda curtos pela poeira bloqueia a luz visível de estrelas de fundo criando manchas de escuridão total a olho nu (como o Saco de Carvão); os comprimentos de onda longos no infravermelho possuem tamanho maior que os grãos de poeira, sofrendo mínima extinção e atravessando a nuvem quase sem desvio, revelando as protoestrelas internas.",
                "O Saco de Carvão é um buraco físico na abóbada celeste por onde o ar da atmosfera vaza para o vácuo.",
                "A poeira interestelar é formada por cinzas de fogueiras industriais da Europa que subiram na época renascentista.",
                "Telescópios espaciais usam infravermelho porque a luz visível é proibida por leis internacionais de conservação espacial.",
                "As nebulosas escuras são feitas de carvão mineral sólido que poderá ser minerado por foguetes comerciais no futuro."
            ],
            "A",
            r"Física do espalhamento interestelar e a dependência com o comprimento de onda: O espalhamento de radiação eletromagnética por partículas sólidas microscópicas cujas dimensões geométricas são comparáveis ao comprimento de onda da luz incidente ($\sim 0{,}1 \text{ a } 0{,}5 \, \mu\text{m}$) é descrito pela teoria de espalhamento de Mie. A seção de choque de extinção ($C_{\text{ext}}$) é inversamente proporcional ao comprimento de onda ($\text{Extinção } A_\lambda \propto 1/\lambda$). Consequentemente, fótons de alta energia na faixa do azul e ultravioleta sofrem múltiplos espalhamentos e absorções ao transitarem por nuvens de gás e poeira interestelar, enquanto fótons na faixa do infravermelho próximo e médio prosseguem quase imperturbados.",
            r"Gênese do Saco de Carvão e transparência infravermelha: O 'Saco de Carvão' (*Coalsack*) é uma nuvem molecular fria e densa situada a cerca de 600 anos-luz da Terra na constelação do Cruzeiro do Sul. Sua densidade de coluna de grãos de poeira é tão elevada que a extinção visual total ($A_V$) ultrapassa 3 a 5 magnitudes ópticas, bloqueando mais de 95% a 99% de toda a luz visível das estrelas que residem atrás dela na Via Láctea, projetando uma mancha escura de silhueta contrastante a olho nu. Para perfurar essa barreira opaca, astrônomos operam telescópios em comprimentos de onda infravermelhos ($\lambda > 2 \text{ a } 10 \, \mu\text{m}$). Como o comprimento de onda da luz infravermelha é ordens de grandeza maior que o raio dos grãos de poeira interestelar ($\lambda \gg a$), os fótons infravermelhos contornam os grãos sem sofrer espalhamento difrativo. O meio interestelar torna-se opticamente transparente, permitindo que detectores de ponta fotografem com riqueza de detalhes os discos protoplanetários e protoestrelas em colapso gravitacional ativo ocultas no ventre da nebulosa."
        ),
        (
            r"Na astrofísica galáctica, os aglomerados estelares dividem-se em duas famílias com histórias evolutivas contrastantes: os 'Aglomerados Abertos' (ou Galácticos) e os 'Aglomerados Globulares'. Compare o aglomerado aberto das Plêiades (M45, na constelação de Touro) com o aglomerado globular Ômega Centauri (NGC 5139, na constelação do Centauro), analisando o número típico de estrelas componentes, sua idade estelar estimada, a população estelar metalizada (População I vs. População II) e sua localização espacial na morfologia da Via Láctea.",
            [
                r"As Plêiades são um aglomerado aberto jovem (~100 milhões de anos), contendo centenas de estrelas quentes de População I ricas em metais pesados, situado no disco galáctico; Ômega Centauri é um aglomerado globular ancião (> 12 bilhões de anos), contendo milhões de estrelas velhas de População II pobres em metais, orbitando no halo esférico galáctico.",
                "As Plêiades são formadas por planetas rochosos frios e Ômega Centauri é composto inteiramente por cometas de gelo de água.",
                "Ambos os aglomerados foram formados simultaneamente na mesma semana durante o nascimento do Sol há cinco bilhões de anos.",
                "Os aglomerados globulares contêm apenas três estrelas que giram em torno de uma lâmpada fluorescente interestelar.",
                "Aglomerados abertos orbitam fora da Via Láctea e aglomerados globulares ficam dentro da atmosfera da Terra."
            ],
            "A",
            r"Morfologia e dinâmica dos Aglomerados Abertos (População I): Aglomerados abertos como as Plêiades (M45) ou o aglomerado da Caixa de Joias (NGC 4755, no Cruzeiro do Sul) são sistemas gravitacionalmente frouxos compostos por algumas centenas a milhares de estrelas formadas a partir de uma mesma nuvem molecular gigante. Situam-se estritamente no disco fino da Via Láctea, onde ainda existe gás e poeira para sustentação de novas gerações estelares. Suas estrelas são jovens (idades típicas de $10^7 \text{ a } 10^8 \text{ anos}$), azuis e ricas em 'metais' (elementos mais pesados que o hélio sintetizados por supernovas pregressas, População I). Devido às forças de maré diferenciais da rotação galáctica, aglomerados abertos sofrem dispersão e dissolvem-se no disco em algumas centenas de milhões de anos.",
            r"Arquitetura fóssil dos Aglomerados Globulares (População II): Em radical contraste, aglomerados globulares como Ômega Centauri ou M13 são sistemas densamente empacotados e altamente ligados pela auto-gravidade, assumindo simetria esférica quase perfeita com raio central de poucos parsecs contendo de centenas de milhares a milhões de estrelas. Distribuem-se no halo esférico galáctico e bojo central. O mapeamento de seus Diagramas H-R revela um Ponto de Desvio (*Turn-off*) da Sequência Principal extremamente baixo, demonstrando que todas as estrelas de alta e média massa já morreram. As estrelas remanescentes são astros velhos de baixa massa com idades variando entre 11 e 13,5 bilhões de anos (surgidas logo após o Big Bang), caracterizadas por extrema pobreza em metais ($[\text{Fe/H}] < -1{,}5$, População II primordial), atuando como verdadeiros fósseis vivos que delimitam a idade mínima do próprio Universo."
        ),
        (
            r"A conversão analítica entre o sistema de Coordenadas Equatoriais ($\alpha, \delta$) e o sistema de Coordenadas Horizontais locais (Altura $h$ e Azimute $A$) fundamenta-se na resolução do 'Triângulo Astronômico' na esfera celeste por meio da Trigonometria Esférica. Os três vértices desse triângulo esférico fundamental são o Polo Celeste ($P$), o Zênite do observador ($Z$) e o Astro considerado ($X$). Pela Lei dos Cossenos para lados esféricos, a altura do astro ($h$, em graus) relaciona-se com a latitude do observador ($\phi$), a declinação do astro ($\delta$) e o ângulo horário ($H$) pela equação fundamental: $\sin(h) = \sin(\phi) \cdot \sin(\delta) + \cos(\phi) \cdot \cos(\delta) \cdot \cos(H)$. Deduza qual será a altura exata de uma estrela em sua passagem meridiana superior (culminação meridiana, onde $H = 0\text{h} \implies \cos(H) = 1$) para um observador situado em uma latitude $\phi$.",
            [
                r"Substituindo $\cos(H) = 1$, a identidade trigonométrica torna-se $\sin(h) = \sin(\phi)\sin(\delta) + \cos(\phi)\cos(\delta) = \cos(\phi - \delta) = \sin(90^\circ - |\phi - \delta|)$, resultando na clássica fórmula cartográfica de culminação: $h_{\text{máx}} = 90^\circ - |\phi - \delta|$ (ou $h_{\text{máx}} = 90^\circ - \phi + \delta$ para astros que culminam ao sul do zênite).",
                "A altura meridiana é sempre de exatamente 180 graus para qualquer estrela em qualquer lugar do planeta Terra.",
                "O seno da altura torna-se infinito provando que a estrela sai da esfera celeste e viaja para fora do espaço.",
                "A altura depende exclusivamente da velocidade do vento e da pressão barométrica medida no nível do mar.",
                "A equação demonstra que a estrela atinge o solo e enterra-se na areia durante a culminação meridiana."
            ],
            "A",
            r"Trigonometria esférica do Triângulo Astronômico: Na esfera celeste, as distâncias angulares entre vértices são arcos de círculos máximos. No triângulo esférico $PZX$: o lado $PZ$ (distância zenital do polo) mede $90^\circ - \phi$ (onde $\phi$ é a latitude do observador); o lado $PX$ (distância polar do astro) mede $90^\circ - \delta$ (onde $\delta$ é a declinação); o lado $ZX$ (distância zenital do astro, $z$) mede $90^\circ - h$ (onde $h$ é a altura sobre o horizonte); e o ângulo esférico no vértice do polo $P$ é o Ângulo Horário $H$. Aplicando a Lei dos Cossenos esférica para o lado $ZX$: $\cos(z) = \cos(PZ)\cos(PX) + \sin(PZ)\sin(PX)\cos(H)$. Substituindo os arcos complementares: $\cos(90^\circ - h) = \cos(90^\circ - \phi)\cos(90^\circ - \delta) + \sin(90^\circ - \phi)\sin(90^\circ - \delta)\cos(H) \implies \sin(h) = \sin(\phi)\sin(\delta) + \cos(\phi)\cos(\delta)\cos(H)$.",
            r"Resolução na culminação meridiana superior: Quando o astro atinge sua máxima altura angular no céu noturno, ele cruza o meridiano celeste local do observador. Nesse momento geométrico culminante, o Ângulo Horário é zero ($H = 0^\circ \implies \cos(0^\circ) = 1$). A equação simplifica-se elegantemente: $\sin(h) = \sin(\phi)\sin(\delta) + \cos(\phi)\cos(\delta)$. Pela identidade trigonométrica da soma e diferença de arcos: $\cos(A - B) = \cos(A)\cos(B) + \sin(A)\sin(B)$, temos que $\sin(h) = \cos(\phi - \delta)$. Como $\cos(\theta) = \sin(90^\circ - \theta)$, igualando os senos obtém-se diretamente: $h_{\text{máx}} = 90^\circ - |\phi - \delta|$. Essa equação de extrema elegância matemática permite aos navegadores marítimos deduzir instantaneamente sua latitude geográfica ($\phi$) no oceano medindo apenas a altura máxima de uma estrela de declinação conhecida ($\delta$) com um sextante durante a travessia meridiana."
        ),
        (
            r"A calibração das distâncias extragalácticas das constelações apoia-se decisivamente nas estrelas variáveis Cefeidas clássicas, cuja física foi desvendada pioneiramente pela astrônoma Henrietta Swan Leavitt em 1912 ao estudar placas fotográficas das Nuvens de Magalhães. Henrietta Leavitt descobriu uma correlação empírica linear rígida entre o logaritmo do Período de pulsação radial ($P$, em dias) e a Magnitude Absoluta média ($\langle M_V \rangle$): a célebre 'Relação Período-Luminosidade'. Qual é o mecanismo biofísico termodinâmico de válvula de opacidade (o mecanismo $\kappa$ da ionização do hélio) que faz as Cefeidas pulsarem periodicamente e por que essa relação consolidou essas estrelas como as 'velas padrão' primordiais que permitiram a Edwin Hubble provar que as nebulosas espirais eram galáxias independentes fora da Via Láctea?",
            [
                r"O mecanismo $\kappa$ decorre da ionização parcial do hélio ($He^+ \leftrightarrow He^{++}$) nas camadas subsuperficiais que retém calor na contração e expande a estrela por pressão térmica, resfriando-a e reiniciando a pulsação; como o período de pulsação escala diretamente com a massa e luminosidade intrínseca da estrela, medir o período revela sua magnitude absoluta $M$, permitindo calcular a distância exata pelo módulo de distância ($m - M = 5 \log d - 5$).",
                "As Cefeidas piscam porque a Lua passa na frente delas a cada 24 horas bloqueando a passagem de luz.",
                "O mecanismo $\kappa$ é uma reação nuclear de fusão de chumbo que ocorre dentro de buracos negros vizinhos.",
                "Henrietta Leavitt descobriu que as Cefeidas são estrelas artificiais construídas por civilizações extraterrestres.",
                "A pulsação das Cefeidas é provocada pela rotação da Terra que agita a luz estelar nas lentes dos telescópios."
            ],
            "A",
            r"Termodinâmica da pulsação estelar e o mecanismo $\kappa$: Na maioria das estrelas em repouso hidrostático estável, uma compressão das camadas externas aumenta a temperatura e diminui a opacidade do gás ($\kappa$), permitindo que o excesso de calor escape rapidamente e a estrela se reestabilize. Nas estrelas supergigantes que cruzam a 'Faixa de Instabilidade' do Diagrama H-R (como as Cefeidas), existe uma zona crítica de ionização parcial do hélio ($He^+ \to He^{++} + e^-$) em temperaturas de $\sim 40.000 \text{ K}$. Quando a estrela se contrai sob a gravidade, a compressão ioniza o hélio em vez de apenas aquecer o gás; os elétrons livres aprisionam fótons por absorção livre-livre, elevando drasticamente a opacidade ($\kappa$) em vez de diminuí-la. Essa camada de hélio ionizado atua como uma 'válvula de pressão' opaca que represa o fluxo radiativo estelar que vem do núcleo.",
            r"A Lei de Leavitt como vela padrão cósmica: A pressão térmica e de radiação acumulada sob a camada opaca supera a atração gravitacional, forçando as camadas superiores a se expandirem violentamente com velocidades de dezenas de quilômetros por segundo. Conforme a estrela expande-se além do equilíbrio, o gás despressuriza e esfria; o $He^{++}$ recombina-se com elétrons formando $He^+$, a opacidade desaba e a energia acumulada escapa para o espaço. Sem a sustentação da pressão, a gravidade volta a comprimir a estrela, reiniciando o ciclo de oscilação harmônica autossustentada. A física da oscilação dita que a frequência de pulsação fundamental é proporcional à raiz quadrada da densidade média ($P \propto 1/\sqrt{\bar{\rho}}$); como estrelas mais massivas e luminosas possuem raios colossais e densidades médias extremamente baixas, elas pulsam com períodos muito mais longos. Pela Lei de Leavitt ($\langle M_V \rangle \approx -2{,}76 \log(P) - 1{,}40$), basta ao astrônomo cronometrar o período de variação de brilho no telescópio para determinar com precisão cirúrgica a sua Luminosidade Absoluta real ($M$). Comparando $M$ com o brilho aparente medido ($m$), calcula-se a distância cósmica pelo módulo de distância ($d = 10^{\frac{m - M + 5}{5}} \text{ parsecs}$), técnica que permitiu a Hubble em 1924 calcular a distância de Andrômeda e expandir a fronteira do Universo em bilhões de anos-luz."
        ),
        (
            r"O fenômeno óptico clássico da 'Aberração Estelar da Luz', descoberto experimentalmente por James Bradley em 1728 enquanto tentava medir a paralaxe estelar da estrela Gamma Draconis, decorre da composição vetorial relativística clássica entre a velocidade finita de propagação da luz estelar ($c \approx 300.000 \text{ km/s}$) e a velocidade orbital de translação da Terra em torno do Sol ($v_{\text{orb}} \approx 29{,}8 \text{ km/s}$). Esse efeito faz com que a posição aparente de todas as estrelas descreva uma pequena elipse angular anual na esfera celeste. Qual é a amplitude máxima angular dessa aberração anual ($\theta \approx \frac{v_{\text{orb}}}{c}$) e qual foi o impacto epistemológico revolucionário dessa descoberta na consolidação definitiva do heliocentrismo copernicano?",
            [
                r"A amplitude máxima de aberração é $\theta \approx \frac{29{,}8 \text{ km/s}}{299.792 \text{ km/s}} \approx 9{,}94 \times 10^{-5} \text{ radianos} \approx 20{,}5''$ de arco; essa descoberta constituiu a primeira prova física experimental direta e irrefutável de que a Terra translada velozmente no espaço cósmico em torno do Sol, mais de um século antes da medição da primeira paralaxe estelar.",
                "A aberração estelar mede cinquenta graus de arco fazendo todas as constelações caírem no mar.",
                "O fenômeno de Bradley provou que a Terra é absolutamente imóvel e que a luz viaja com velocidade infinita.",
                "A aberração é uma ilusão que ocorre exclusivamente quando o astrônomo consome bebidas alcoólicas.",
                "A velocidade orbital da Terra é nula de acordo com a teoria ondulatória da aberração cromática."
            ],
            "A",
            r"Composição vetorial da velocidade da luz e cinemática de Bradley: O fenômeno da aberração pode ser compreendido visualmente pela analogia intuitiva da chuva vertical: quando uma pessoa caminha em passo rápido segurando um guarda-chuva sob chuva que cai na vertical, ela precisa inclinar o guarda-chuva para a frente em um pequeno ângulo $\theta$ para não se molhar, pois no seu referencial em movimento as gotas parecem vir inclinadas da sua frente. Da mesma forma, um telescópio instalado na Terra em movimento orbital com velocidade $\vec{v}_{\text{orb}}$ em relação ao referencial heliocêntrico precisa ser ligeiramente inclinado para a frente em relação à verdadeira linha geométrica de visada da estrela para que o feixe de fótons, que desce pelo tubo do instrumento com velocidade finita $\vec{c}$, atinja o centro da ocular sem colidir com as paredes internas do tubo.",
            r"Cálculo da constante de aberração e triunfo do modelo heliocêntrico: Pela trigonometria do triângulo de velocidades vetoriais: $\tan(\theta) = v_{\text{orb}} / c$. Como a razão $v_{\text{orb}} / c$ é muito menor que 1, aplica-se a aproximação de ângulos pequenos $\tan(\theta) \approx \theta \text{ (em radianos)}$: $\theta \approx \frac{29{,}78 \text{ km/s}}{299.792{,}458 \text{ km/s}} \approx 9{,}933 \times 10^{-5} \text{ radianos}$. Convertendo para segundos de arco: $\theta \approx 9{,}933 \times 10^{-5} \times 206.265'' \approx 20{,}49''$ de arco (a célebre *Constante de Aberração de Bradley*). Ao longo dos 365 dias do ano, conforme a Terra muda a direção de seu vetor velocidade $\vec{v}_{\text{orb}}$, cada estrela na esfera celeste aparenta descrever uma elipse com semieixo maior de $20{,}5''$ (que se torna um círculo perfeito no polo da eclíptica e um segmento de reta na eclíptica). Crucialmente, ao contrário da paralaxe (onde a defasagem atinge o máximo nos pontos de quadratura com a posição da Terra), a aberração está adiantada em $90^\circ$ de fase (proporcional ao vetor velocidade da Terra, que é tangente à órbita). A detecção precisa desse desvio de $20{,}5''$ em 1728 enterrou em definitivo o dogma do geocentrismo e provou a velocidade finita da luz sem qualquer margem para dúvidas teóricas."
        ),
        (
            r"O Cinturão de Gould constitui uma monumental estrutura em anel de gás molecular e estrelas jovens luminosas com cerca de 3.000 anos-luz de diâmetro, inclinada a cerca de 18° a 20° em relação ao plano médio do disco galáctico da Via Láctea, englobando muitas das constelações e associações estelares mais brilhantes do céu noturno visível (incluindo as estrelas jovens de Órion, Escorpião, Centauro, Cão Maior e Touro). Sob a astrofísica galáctica, qual é a origem dinâmica dessa superestrutura galáctica local e por que a presença do Sistema Solar nas imediações do interior do Cinturão de Gould nos concede um céu noturno excepcionalmente povoado por estrelas massivas de primeira magnitude?",
            [
                r"O anel originou-se há cerca de 30 a 50 milhões de anos pelo colapso de uma superbolha de gás em expansão detonada por uma série de supernovas no meio interestelar local; o Sistema Solar transita pelo interior dessa onda de formação estelar recente, o que nos cerca de supergigantes azuis e vermelhas e associações OB jovens que dominam visualmente o céu noturno da Terra.",
                "O Cinturão de Gould é uma muralha de poeira cósmica construída por alienígenas para esconder a Terra da galáxia de Andrômeda.",
                "O anel é formado exclusivamente por satélites de GPS que se chocaram na órbita de Júpiter gerando chamas.",
                "Essa superestrutura é uma ilusão causada pela luz da Lua refletida na calota polar da Antártida.",
                "O cinturão foi desenhado pelos astrônomos para separar as constelações pares das constelações ímpares do Zodíaco."
            ],
            "A",
            r"Origem dinâmica da superbolha e gatilhos de formação estelar: Estudos astrométricos e espectroscópicos revelam que o Cinturão de Gould é uma gigantesca onda expansiva anelar de formação estelar induzida. Há aproximadamente 30 a 50 milhões de anos, a colisão de uma nuvem de gás de alta velocidade com o disco galáctico ou a explosão sequencial de dezenas de supernovas massivas no centro da associação local de Centaurus-Lupus ejetou uma superbolha de vento estelar quente e plasma que se expandiu em casca supersônica pelo meio interestelar. Ao varrer o hidrogênio interestelar circundante, a frente de choque comprimiu nuvens moleculares gigantes nas bordas da bolha, deflagrando episódios síncronos de formação estelar colapsada em larga escala.",
            r"Geometria estelar local e exuberância visual do céu noturno: Deste colossal surto de nascimento estelar emanaram as principais Associações OB que hoje povoam o nosso firmamento: a Associação Órion OB1 (com Betelgeuse, Rigel e o berçário estelar da Nebulosa M42), a Associação Escorpião-Centauro (com Antares e as estrelas da cauda de Escorpião), e os aglomerados de Vela, Perseu e Touro. O plano desse anel encontra-se inclinado em cerca de $18^\circ$ em relação à linha média da Via Láctea. Coincidentemente, o nosso Sistema Solar, ao completar sua oscilação vertical pelo disco galáctico, ingressou nas vizinhanças internas dessa superestrutura há alguns milhões de anos. É exatamente essa proximidade geográfica cósmica com as estrelas jovens, hiperenergéticas e de altíssima luminosidade do Cinturão de Gould que proporciona aos observadores na Terra um céu noturno extraordinariamente salpicado de estrelas de primeira magnitude e supergigantes deslumbrantes que se destacam contra a Via Láctea."
        ),
        (
            r"No estudo das estrelas variáveis binárias eclipsantes, o sistema estelar de Algol ($\beta \text{ Persei}$, a célebre 'Estrela do Demônio' na constelação de Perseu) representou um enigma intrigante para a astrofísica do século XIX conhecido como o 'Paradoxo de Algol'. O sistema compõe-se de uma estrela da Sequência Principal luminosa de alta massa e quente (tipo B8V, com $\sim 3{,}2 \text{ massas solares}$) e de uma estrela secundária gigante/subgigante fria de baixa massa já bastante evoluída (tipo K0IV, com apenas $\sim 0{,}8 \text{ massas solares}$). Como a teoria clássica da evolução estelar postula que estrelas mais massivas evoluem e esgotam seu combustível nuclear muito mais rápido que estrelas menos massivas, qual é a resolução física termodinâmica do Paradoxo de Algol envolvendo a geometria dos 'Lobos de Roche' e a transferência de massa intercelular?",
            [
                r"A estrela subgigante atual de baixa massa era originalmente a mais massiva do par binário e evoluiu primeiro; ao expandir-se além de seu Lobo de Roche crítico, transferiu dezenas de porções de sua massa estelar para a estrela companheira através do ponto lagrangiano L1, invertendo a razão de massas do sistema e resolvendo o paradoxo.",
                "O paradoxo foi resolvido provando que Algol é uma estrela de ferro sólido que não queima combustível termonuclear.",
                "A estrela secundária absorveu todo o oxigênio do espaço tornando-se pequena e fria por congelamento direto.",
                "As duas estrelas colidiram no século XVIII e separaram-se novamente por repulsão eletrostática de prótons.",
                "A astronomia moderna descobriu que Algol é uma ilusão provocada por um planeta de chumbo do tamanho de Júpiter."
            ],
            "A",
            r"O Paradoxo evolutivo e a mecânica dos potenciais de Roche: Pelas leis fundamentais da astrofísica estelar, o tempo de permanência de uma estrela na Sequência Principal é inversamente proporcional a uma alta potência de sua massa ($t_{\text{MS}} \propto M / L \propto M^{-2{,}5 \text{ a } -3}$). Portanto, uma estrela de 3,2 massas solares deveria ter evoluído e morrido ordens de magnitude antes de uma estrela com 0,8 massas solares sequer dar sinais de envelhecimento. Em Algol, o cenário aparente é o inverso: a estrela de menor massa (0,8 $M_\odot$) já abandonou a Sequência Principal e tornou-se uma subgigante evoluída, enquanto a companheira mais massiva (3,2 $M_\odot$) ainda reside comodamente na Sequência Principal, configurando uma contradição gritante aos modelos estelares padrão.",
            r"Transferência de massa conservativa através do ponto de Lagrange L1: A resolução definitiva desse enigma foi formulada através da mecânica orbital restrita de três corpos aplicada a binárias cerradas. No sistema girante, as superfícies equipotenciais gravitacionais e centrífugas delineiam dois volumes em formato de gota em contato mútuo no ponto de sela lagrangiano $L_1$: os *Lobos de Roche*. Originalmente, a proto-secundária possuía cerca de 2,8 a 3,0 massas solares e a companheira apenas 1,0 $M_\odot$. A estrela mais massiva original evoluiu velozmente e esgotou o hidrogênio central, expandindo seu raio envelope de subgigante até preencher completamente o seu Lobo de Roche. Ao transbordar o lóbulo, o gás atmosférico superficial da estrela maior escoou em torrente supersônica através do bocal do ponto $L_1$ em direção à companheira, formando um disco de acreção. A estrela receptora incorporou mais de duas massas solares de plasma, engordando até atingir os atuais 3,2 $M_\odot$ e rejuvenescendo sua Sequência Principal, enquanto a doadora perdeu quase todo o seu envelope, restando como um caroço esgotado de 0,8 $M_\odot$, demonstrando a maravilhosa riqueza da dinâmica gravitacional dos sistemas estelares."
        ),
        (
            r"A escuridão profunda do céu noturno inspirou historicamente o clássico 'Paradoxo de Olbers' (formalizado pelo astrônomo alemão Heinrich Wilhelm Olbers em 1823): *Se o Universo fosse infinito em extensão espacial, eterno no tempo e uniformemente povoado por estrelas brilhantes estáticas, por que a noite é escura em vez de brilhar com a radiância ofuscante da superfície de uma estrela em todas as direções do firmamento?* Sob a moderna cosmologia e a astrofísica do modelo cosmológico padrão ($\Lambda\text{-CDM}$), como a finitude temporal da idade do Universo ($13{,}8 \text{ bilhões de anos}$), a velocidade finita de propagação da luz e a expansão métrica do espaço-tempo resolvem cabalmente o Paradoxo de Olbers?",
            [
                r"O paradoxo resolve-se porque o Universo tem uma idade temporal finita (13,8 bilhões de anos) e a luz viaja com velocidade finita, de modo que só podemos receber a luz de uma casca espacial finita (o Universo Observável), associado ao fato de que as estrelas têm tempo de vida finito e a expansão do espaço estica os comprimentos de onda de fótons cósmicos por redshift cosmológico, atenuando sua energia radiativa.",
                "A noite é escura porque todas as estrelas do Universo desligam suas lâmpadas atômicas exatamente às seis horas da tarde.",
                "A escuridão ocorre porque o ar atmosférico da Terra é uma tinta preta opaca que bloqueia a luz solar à noite.",
                "O paradoxo foi resolvido demonstrando que existem apenas cem estrelas reais em todo o espaço cósmico infinito.",
                "A escuridão do céu é uma ilusão biológica causada pelo sono que fecha os olhos humanos no período noturno."
            ],
            "A",
            r"Dedução matemática do Paradoxo de Olbers no modelo newtoniano infinito: Imagine o espaço euclidiano tridimensional infinito com densidade média homogênea de estrelas $n$ e luminosidade média $L$. Dividindo o espaço em cascas esféricas concêntricas de raio $r$ e espessura $dr$, o volume de cada casca é $dV = 4\pi r^2 dr$, contendo $dN = n \cdot 4\pi r^2 dr$ estrelas. O fluxo de luz de cada estrela que chega à Terra decai com o quadrado da distância ($F = L / (4\pi r^2)$). Portanto, a contribuição total de fluxo de luz de uma casca inteira é: $dF_{\text{total}} = dN \cdot F = (n \cdot 4\pi r^2 dr) \cdot \frac{L}{4\pi r^2} = n L \, dr$, uma constante independente do raio $r$. Integrando de $r = 0$ até o infinito: $F_{\text{noite}} = \int_0^\infty n L \, dr = \infty$. Em qualquer linha de visada que um observador olhasse, o olhar colidiria inevitavelmente com a superfície incandescente de uma estrela. O céu noturno deveria brilhar com a temperatura e a luminosidade da superfície do Sol, tornando a noite uma fornalha inviável para a vida.",
            r"Resolução cosmológica contemporânea definitiva: A cosmologia moderna resolveu o paradoxo demonstrando que as três premissas fundamentais de Olbers eram empiricamente falsas: 1) *O Universo não é estático nem eterno no tempo:* Ele emergiu há aproximadamente $13{,}8 \times 10^9 \text{ anos}$ a partir do Big Bang. Como a velocidade da luz no vácuo é rigorosamente finita ($c$), os fótons só tiveram tempo de percorrer uma distância máxima comóvel que delimita o Horizonte de Partículas do *Universo Observável*. A imensa maioria das estrelas hipotéticas de um espaço infinito encontra-se além do nosso horizonte de eventos e sua luz ainda não teve tempo hábil de alcançar a Terra. 2) *O tempo de vida das estrelas é finito:* Uma estrela queima seu hidrogênio em escalas de $10^6 \text{ a } 10^{10} \text{ anos}$; o estoque total de combustível nuclear no Universo é finamente limitado pela massa bariônica, sendo ordens de magnitude insuficiente para iluminar o espaço cósmico por completo. 3) *A expansão métrica do espaço-tempo:* Pela Lei de Hubble-Lemaître, o espaço expande-se; a luz emitida pelas primeiras galáxias e a Radiação Cósmica de Fundo em Micro-ondas (CMB) sofreram colossal desvio para o vermelho cosmológico ($z$), esticando seus comprimentos de onda da faixa visível superaquecida para a faixa de micro-ondas e rádio fria de apenas $2{,}725 \text{ Kelvin}$. A noite é escura porque o Universo é jovem, dinâmico, em expansão e temporariamente povoado por estrelas."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI10 | dificuldade: basico | objeto: constelacoes-cartografia-celeste-visibilidade-sazonal -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")

    # Processa as 20 questões intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI10 | dificuldade: intermediario | objeto: constelacoes-cartografia-celeste-visibilidade-sazonal -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")

    # Processa as 20 questões difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI10 | dificuldade: dificil | objeto: constelacoes-cartografia-celeste-visibilidade-sazonal -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append("- **Etapa 1:** " + et1)
        lines.append("- **Etapa 2:** " + et2)
        lines.append("")

    lines.append("## Referências")
    lines.append("- BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- CANALLE, João Batista Garcia. Astronomia no Ensino Fundamental: Um Guia para o Professor. Rio de Janeiro: UERJ, 2003.")
    lines.append("- FRAKNOI, Andrew; MORRISON, David; WOLFF, Sidney C. Astronomy. Houston: OpenStax - Rice University, 2016.")
    lines.append("- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 3. ed. São Paulo: Livraria da Física, 2014.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
