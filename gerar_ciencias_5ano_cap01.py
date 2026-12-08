# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def main():
    dest = r"content/fundamental-1/5-ano/ciencias/cap-01-propriedades-materiais/ebooks/ef05ci01-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "5º Ano"',
        'disciplina: "Ciências"',
        'objeto_de_conhecimento: "Propriedades físicas dos materiais"',
        'ebook_fonte: "ef05ci01.md"',
        'habilidades: "EF05CI01"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — Propriedades Físicas dos Materiais",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    # 20 Questões Básicas (q01-q20)
    basicas = [
        (
            "Em Ciências, como definimos as propriedades físicas da matéria?",
            [
                "São características que só podem ser observadas quando a substância queima completamente.",
                "São atributos mensuráveis e observáveis sem que ocorra alteração na composição química fundamental.",
                "São transformações mágicas que criam novos elementos na natureza.",
                "São reações químicas irreversíveis que liberam gases coloridos.",
                "São qualidades exclusivas dos seres vivos vegetais."
            ],
            "B",
            "As propriedades físicas são atributos que podem ser medidos e observados sem alterar a identidade química da matéria, como densidade, cor, dureza e condutibilidade."
        ),
        (
            "Qual é a grandeza física que expressa a razão entre a massa de um corpo e o volume ocupado por ele?",
            [
                "Temperatura.",
                "Pressão atmosférica.",
                "Densidade.",
                "Viscosidade.",
                "Velocidade média."
            ],
            "C",
            "A densidade é definida matematicamente pela relação d = m / V, medindo o grau de empacotamento espacial da matéria."
        ),
        (
            "Se colocarmos uma gota de óleo de cozinha em um copo de água pura, o óleo flutua porque:",
            [
                "O óleo possui densidade menor do que a da água líquida.",
                "O óleo evapora instantaneamente em contato com o líquido.",
                "A água empurra todos os líquidos pesados para cima.",
                "O óleo reage quimicamente formando ar quente.",
                "A densidade do óleo é rigorosamente o dobro da água."
            ],
            "A",
            "Líquidos ou sólidos com densidade menor que a da água flutuam na superfície, conforme o princípio de empuxo hidrostático."
        ),
        (
            "Dentre os materiais abaixo, qual é classificado como um excelente condutor térmico?",
            [
                "Borracha sintética.",
                "Isopor (poliestireno expandido).",
                "Alumínio metálico.",
                "Cortiça vegetal.",
                "Madeira seca."
            ],
            "C",
            "Metais como o alumínio, cobre e ferro possuem elétrons livres que facilitam o transporte rápido de calor por condução."
        ),
        (
            "Por que os cabos de panelas costumam ser fabricados com baquelite, madeira ou silicone?",
            [
                "Porque esses materiais derretem rapidamente avisando que a comida está pronta.",
                "Porque funcionam como isolantes térmicos, evitando que a pessoa queime as mãos.",
                "Para atrair o calor da chama diretamente para o cabo.",
                "Porque são substâncias que geram eletricidade estática benéfica.",
                "Apenas por razões estéticas, sem qualquer função de segurança."
            ],
            "B",
            "Madeira, baquelite e silicone são maus condutores (isolantes) de calor, protegendo quem manuseia o utensílio contra queimaduras."
        ),
        (
            "Ao analisarmos um fio de energia elétrica residencial, notamos um núcleo metálico revestido por plástico. Qual é a função da capa plástica?",
            [
                "Aumentar a velocidade da corrente elétrica no metal.",
                "Atuar como isolante elétrico, prevenindo choques e curtos-circuitos.",
                "Resfriar o cobre para que ele não conduza eletricidade.",
                "Dissolver o metal quando houver queda de raio.",
                "Servir de combustível caso falte energia na rede."
            ],
            "B",
            "O plástico (PVC) é um isolante elétrico que impede que cargas elétricas escapem do condutor de cobre para o ambiente externo."
        ),
        (
            "Qual dos seguintes metais é atraído com grande força por um ímã comum de geladeira?",
            [
                "Ouro puro.",
                "Prata polida.",
                "Ferro metálico.",
                "Cobre maciço.",
                "Alumínio de latinha."
            ],
            "C",
            "O ferro é um material ferromagnético, possuindo forte interação atrativa com campos magnéticos externos."
        ),
        (
            "Um estudante aproximou um ímã de uma lata de refrigerante feita de alumínio e observou que ela não foi atraída. Isso ocorre porque o alumínio:",
            [
                "Não é um material ferromagnético.",
                "Perdeu toda a sua massa na fabricação.",
                "É um líquido disfarçado em formato de sólido.",
                "Só atrai ímãs se for colocado no congelador.",
                "Destrói o campo magnético de qualquer ímã."
            ],
            "A",
            "O alumínio é paramagnético, não apresentando atração perceptível por ímãs comuns de uso doméstico."
        ),
        (
            "Na preparação de uma limonada, o açúcar colocado na água desaparece visualmente após ser mexido. Esse processo físico é chamado de:",
            [
                "Combustão completa.",
                "Solubilidade ou dissolução.",
                "Solidificação forçada.",
                "Sublimação espontânea.",
                "Fermentação biológica."
            ],
            "B",
            "A solubilidade é a propriedade que permite a um soluto (açúcar) dissolver-se homogeneamente em um solvente (água)."
        ),
        (
            "Em uma solução de água com sal de cozinha dissolvido, quem atua como soluto e solvente, respectivamente?",
            [
                "A água é o soluto e o sal é o solvente.",
                "O sal é o soluto e a água é o solvente.",
                "Ambos são considerados solventes simultâneos.",
                "Ambos são classificados como solutos puros.",
                "Nenhum dos dois, pois se trata de uma suspensão heterogênea."
            ],
            "B",
            "O soluto é a substância que é dissolvida (sal), enquanto o solvente é o meio que dissolve (água)."
        ),
        (
            "Na escala de Mohs de dureza mineral, qual é o significado de um material ser mais 'duro' que outro?",
            [
                "Significa que ele nunca pode ser quebrado por uma martelada.",
                "Significa que ele resiste a ser riscado pela superfície do outro material.",
                "Indica que ele possui maior peso e volume que o outro.",
                "Mostra que ele derrete em temperaturas mais baixas.",
                "Representa a capacidade de se esticar sem arrebentar."
            ],
            "B",
            "Dureza em mineralogia é a resistência que a superfície de um material oferece ao ser riscada por outro."
        ),
        (
            "O mineral natural mais duro conhecido na Escala de Mohs é o:",
            [
                "Talco.",
                "Gesso.",
                "Quartzo.",
                "Diamante.",
                "Feldspato."
            ],
            "D",
            "O diamante ocupa o grau 10 na Escala de Mohs, sendo a substância natural de maior dureza na Terra."
        ),
        (
            "A propriedade mecânica que permite a uma mola de aço retornar ao seu comprimento inicial após ser esticada é a:",
            [
                "Elasticidade.",
                "Solubilidade.",
                "Magnetização permanente.",
                "Condutibilidade osmótica.",
                "Fragrância."
            ],
            "A",
            "A elasticidade é a propriedade que faz certos corpos recuperarem sua forma original após a remoção da força deformadora."
        ),
        (
            "A capacidade de um metal ser transformado em fios finos e compridos, como os fios de cobre da rede elétrica, é chamada de:",
            [
                "Maleabilidade.",
                "Ductilidade.",
                "Dureza superficial.",
                "Tenacidade à fratura.",
                "Viscosidade."
            ],
            "B",
            "A ductilidade é a propriedade que possibilita deformar materiais metálicos em fios delgados sem que ocorra ruptura."
        ),
        (
            "Quando um metal pode ser martelado ou prensado até se transformar em lâminas delgadas (como o papel alumínio), dizemos que ele possui:",
            [
                "Maleabilidade.",
                "Fragilidade.",
                "Solubilidade aquosa.",
                "Transparência óptica.",
                "Condutância ácida."
            ],
            "A",
            "A maleabilidade é a propriedade mecânica que permite laminar um sólido em folhas ou lâminas delgadas."
        ),
        (
            "Uma caixa térmica de isopor mantém os sucos gelados durante um passeio ao ar livre porque o isopor:",
            [
                "Fabrica gelo continuamente no seu interior.",
                "Retarda a transferência de calor do ambiente externo para dentro da caixa.",
                "Absorve todo o calor solar transformando-o em eletricidade.",
                "Destrói a energia térmica que tenta atravessar suas paredes.",
                "É um supercondutor que esfria as garrafas por radiação."
            ],
            "B",
            "O isopor aprisiona bolsas de ar que funcionam como isolante térmico, reduzindo drasticamente a condução de calor."
        ),
        (
            "Um bloco de chumbo afunda na água, enquanto uma rolha de cortiça do mesmo tamanho flutua. O fator físico responsável por essa diferença é a:",
            [
                "Densidade de cada material em relação à água.",
                "Cor escura apresentada pelo chumbo.",
                "Forma geométrica arredondada dos átomos da rolha.",
                "Velocidade do vento no local do experimento.",
                "Pressão de vapor da água sobre o chumbo."
            ],
            "A",
            "O chumbo possui densidade muito maior que a da água e afunda; a cortiça possui densidade bem menor e flutua."
        ),
        (
            "O que acontece com a densidade de um pedaço maciço de ferro quando o cortamos exatamente pela metade?",
            [
                "A densidade da metade cai para a quarta parte do valor inicial.",
                "A densidade permanece exatamente a mesma, pois é uma propriedade intensiva.",
                "A densidade dobra porque o ferro ficou menor e mais compacto.",
                "O ferro perde a densidade e se transforma em madeira.",
                "A densidade cai para zero, já que a massa diminuiu."
            ],
            "B",
            "A densidade é uma propriedade intensiva: ao dividir a massa por dois, o volume também é dividido por dois, mantendo a razão d = m / V inalterada."
        ),
        (
            "Por qual motivo utilizamos recipientes de vidro em experimentos científicos envolvendo aquecimento brando?",
            [
                "Porque o vidro queima com facilidade acelerando o teste.",
                "Porque o vidro é transparente e suporta variações térmicas sem reagir facilmente.",
                "Porque o vidro conduz eletricidade melhor do que o cobre.",
                "Porque o vidro atrai campos magnéticos da Terra.",
                "Para evitar que o líquido dentro dele evapore para sempre."
            ],
            "B",
            "O vidro borossilicato é inerte quimicamente, transparente e apresenta boa resistência a variações térmicas brandas."
        ),
        (
            "Dizer que um material é frágil em termos da ciência dos materiais significa que ele:",
            [
                "Rica qualquer outro mineral existente no planeta.",
                "Fratura ou quebra facilmente quando sofre um impacto mecânico seco.",
                "Dissolve-se em água em menos de um segundo.",
                "Não pode ser tocado por mãos humanas.",
                "Conduz eletricidade com altíssima resistência."
            ],
            "B",
            "Fragilidade mecânica é a baixa resistência ao impacto; materiais frágeis quebram-se sem sofrer deformação plástica apreciável."
        )
    ]
    
    # 20 Questões Intermediárias (q21-q40)
    intermediarias = [
        (
            "Um cientista recebeu três esferas sólidas idênticas em volume (10 cm³ cada), feitas de ferro, madeira e chumbo. Sabendo que o chumbo tem 113 g, o ferro 78 g e a madeira 6 g, qual esfera possui a maior densidade?",
            [
                "A esfera de madeira, pois é a mais leve e fácil de manusear.",
                "A esfera de ferro, pois é o metal mais magnético da tabela periódica.",
                "A esfera de chumbo, pois concentra maior quantidade de massa no mesmo volume.",
                "Todas possuem rigorosamente a mesma densidade, pois têm o mesmo volume.",
                "Não é possível determinar sem medir a temperatura da água."
            ],
            "C",
            "Como o volume é idêntico (10 cm³), a densidade é proporcional à massa. O chumbo possui 11,3 g/cm³, sendo o mais denso entre os três."
        ),
        (
            "Em uma cozinha industrial, duas colheres idênticas em tamanho — uma de metal e outra de madeira — foram deixadas dentro de uma panela com sopa fervente. Após 5 minutos, por que a colher de metal parece muito mais quente ao toque?",
            [
                "Porque o metal possui condutibilidade térmica muito maior, transmitindo calor rapidamente para a mão.",
                "Porque a madeira consome o calor da sopa e o transforma em gás oxigênio.",
                "Porque o metal produz calor próprio através de atrito nuclear.",
                "Porque a colher de madeira possui densidade dez vezes maior que a sopa.",
                "Porque os alimentos quentes repelem quimicamente o metal e atraem a madeira."
            ],
            "A",
            "Metais são ótimos condutores térmicos e transferem a energia térmica da sopa rapidamente até a extremidade da colher e para a pele."
        ),
        (
            "Durante a reforma de uma casa, o eletricista precisa substituir fios desencapados. Por que ele jamais deve usar fita adesiva comum de papel no lugar de fita isolante de PVC?",
            [
                "Porque o papel é um excelente condutor que aumenta o consumo na conta de luz.",
                "Porque a fita de PVC possui alta rigidez dielétrica e propriedades isolantes seguras contra choques.",
                "Porque a fita adesiva de papel evapora quando entra em contato com o ar ambiente.",
                "Porque o PVC atrai ímãs e protege a fiação contra tempestades solares.",
                "Porque o papel atrai insetos que se alimentam de cargas elétricas."
            ],
            "B",
            "A fita isolante de PVC é projetada com polímeros isolantes que suportam tensões elétricas sem romper a isolação, prevenindo choques e incêndios."
        ),
        (
            "Uma fábrica de reciclagem precisa separar pregos de ferro misturados a pedaços de canos de cobre e plástico picado. Qual propriedade física permite separar os pregos de forma rápida e eficiente?",
            [
                "Solubilidade em óleo vegetal.",
                "Magnetismo, utilizando um separador com ímã permanente ou eletroímã.",
                "Condutibilidade térmica a frio.",
                "Dureza na escala de Mohs.",
                "Cor dos materiais sob iluminação ultravioleta."
            ],
            "B",
            "O ferro é ferromagnético e é atraído pelo ímã, enquanto o cobre e o plástico não sofrem atração magnética, permitindo a separação seletiva."
        ),
        (
            "Considere dois copos com 100 mL de água pura a 25 graus Celsius. No copo 1 adiciona-se 10 g de sal e no copo 2 adiciona-se 10 g de areia fina. Ao misturar vigorosamente:",
            [
                "Ambos formam soluções homogêneas transparentes.",
                "O sal se dissolve formando uma solução homogênea, enquanto a areia permanece insolúvel no fundo.",
                "A areia se dissolve completamente e o sal evapora em forma de gás.",
                "Ambos reagem quimicamente e derretem os recipientes de vidro.",
                "A água se solidifica em pedra nos dois copos devido à reação."
            ],
            "B",
            "O cloreto de sódio é solúvel em água (solução homogênea), enquanto a sílica da areia é insolúvel, depositando-se como sedimento."
        ),
        (
            "Uma joalheira deseja confirmar se uma pedra preciosa é diamante autêntico ou vidro lapidado. Ela realiza um teste tentando riscar uma placa de quartzo (dureza 7). O diamante risca o quartzo facilmente porque:",
            [
                "O diamante possui dureza 10, sendo capaz de riscar minerais de dureza inferior.",
                "O diamante é um metal ferromagnético de alta condutibilidade.",
                "O vidro possui dureza maior do que qualquer pedra preciosa natural.",
                "O quartzo se dissolve instantaneamente ao toque do diamante.",
                "A densidade do diamante quebra as moléculas do quartzo quimicamente."
            ],
            "A",
            "Pelo princípio da escala de Mohs, um material risca qualquer outro que possua dureza inferior. O diamante (dureza 10) risca o quartzo (dureza 7)."
        ),
        (
            "Apesar de ser o mineral com a maior dureza superficial conhecida, um diamante pode se partir se for golpeado violentamente com um martelo de aço. Isso comprova que:",
            [
                "Dureza elevada não significa alta tenacidade mecânica a impactos.",
                "O diamante perde sua dureza se for retirado do subsolo.",
                "O aço do martelo possui dureza superior a 10 na escala de Mohs.",
                "A escala de Mohs foi criada para medir apenas gases e líquidos.",
                "O diamante se transforma em carvão mineral antes do impacto."
            ],
            "A",
            "Dureza é a resistência ao risco superficial. Tenacidade é a capacidade de resistir ao choque mecânico sem fraturar; o diamante é duro, mas frágil a impactos mecânicos secos."
        ),
        (
            "Em regiões muito frias do planeta, os pássaros costumam eriçar suas penas durante o inverno rigoroso. Qual é a explicação física para esse comportamento animal?",
            [
                "Aumentar o volume de ar aprisionado entre as penas, criando uma camada isolante térmica.",
                "Diminuir a densidade corporal para voar em direção ao espaço.",
                "Aumentar a condutibilidade térmica para perder calor rapidamente para a neve.",
                "Transformar a energia solar em eletricidade estática nas asas.",
                "Dissolver o gelo circundante através de magnetismo biológico."
            ],
            "A",
            "O ar confinado é um péssimo condutor (excelente isolante) de calor. Eriçando as penas, as aves retêm mais ar junto à pele, reduzindo a perda de calor corporal."
        ),
        (
            "Um fabricante de automóveis escolhe ligas de alumínio em vez de aço carbono maciço para produzir determinadas peças do motor. Essa escolha baseia-se no fato de o alumínio:",
            [
                "Ser um excelente combustível quando em contato com o ar.",
                "Possuir densidade sensivelmente menor, reduzindo o peso total do veículo e o consumo de energia.",
                "Apresentar atração magnética três vezes maior que o ferro.",
                "Dissolver-se facilmente em água facilitando a lavagem periódica.",
                "Ter dureza zero, facilitando o corte manual sem ferramentas."
            ],
            "B",
            "A densidade do alumínio (~2,7 g/cm³) é cerca de um terço da densidade do aço (~7,8 g/cm³), tornando os veículos mais leves e eficientes energeticamente."
        ),
        (
            "Um cubo de gelo de água pura flutua em um copo com água líquida, mas afunda quando colocado em um copo contendo álcool etílico puro. Esse fenômeno demonstra que:",
            [
                "A densidade do gelo é menor que a da água, mas é maior que a densidade do álcool.",
                "O gelo reage com o álcool transformando-se em gás carbônico pesado.",
                "O álcool possui densidade três vezes superior à da água do mar.",
                "O gelo perde toda a sua massa sólida ao entrar em contato com álcool.",
                "A água líquida empurra o gelo para baixo através de forças magnéticas."
            ],
            "A",
            "A densidade do gelo (~0,92 g/cm³) é inferior à da água (~1,00 g/cm³), flutuando nela; porém, é superior à do álcool (~0,79 g/cm³), fazendo-o afundar no álcool."
        ),
        (
            "Uma empresa de embalagens precisa produzir latas para refrigerantes e opta pelo alumínio. Além da leveza, qual propriedade mecânica viabiliza esticar e prensar o metal em folhas ultrafinas sem rasgar?",
            [
                "Elevada maleabilidade e ductilidade.",
                "Alta fragilidade e friabilidade mineral.",
                "Baixa solubilidade em solventes orgânicos apolares.",
                "Magnetismo ferromagnético natural.",
                "Resistência à gravidade terrestre."
            ],
            "A",
            "A maleabilidade permite estampar o metal em chapas delgadas e a ductilidade possibilita a conformação mecânica sem que a estrutura se rompa."
        ),
        (
            "Por que os mergulhadores utilizam cintos com blocos de chumbo quando mergulham no mar vestindo trajes de neoprene?",
            [
                "O neoprene aprisiona bolhas de ar e torna o mergulhador muito menos denso que a água, exigindo lastro de chumbo para compensar o empuxo.",
                "O chumbo atrai os peixes do fundo do oceano por magnetismo.",
                "O chumbo reage com o sal marinho aquecendo as pernas do mergulhador.",
                "Para evitar que a água do mar entre pelos pulmões por osmose.",
                "O neoprene derrete na água salgada se não houver metal em contato."
            ],
            "A",
            "O traje de neoprene é espumoso e muito menos denso que a água, gerando grande empuxo flutuante. O lastro de chumbo pesado aumenta a densidade média do conjunto para permitir a descida."
        ),
        (
            "Dois líquidos transparentes e imiscíveis, X e Y, foram colocados em uma proveta graduada. O líquido X (densidade 0,8 g/cm³) ficou na parte superior e o líquido Y (densidade 1,3 g/cm³) no fundo. Se lançarmos um objeto sólido de densidade 1,1 g/cm³, o que ocorrerá?",
            [
                "O sólido flutuará totalmente sobre o líquido X.",
                "O sólido afundará no líquido X e flutuará na interface sobre o líquido Y.",
                "O sólido afundará até o fundo da proveta, abaixo do líquido Y.",
                "O sólido se dissolverá instantaneamente gerando fogo.",
                "O sólido desaparecerá por evaporação quântica."
            ],
            "B",
            "Como a densidade do objeto (1,1 g/cm³) é maior que a de X (0,8 g/cm³), ele afunda em X; como é menor que a de Y (1,3 g/cm³), ele flutua sobre Y, estabilizando na interface."
        ),
        (
            "Em instalações de aquecimento solar residencial, a tubulação que serpenteia dentro das placas coletoras expostas ao sol é comumente feita de cobre e pintada de preto fosco. Isso se justifica porque:",
            [
                "O cobre tem alta condutibilidade térmica e a cor preta absorve eficientemente a radiação solar térmica.",
                "O cobre repele o calor e a cor preta resfria a água dos canos.",
                "O cobre é um isolante térmico que não deixa a água ferver.",
                "A cor preta serve unicamente para camuflar os canos contra pássaros.",
                "O cobre é mais barato e menos denso que o plástico descartável."
            ],
            "A",
            "A pintura preta maximiza a absorção da radiação solar térmica, e o cobre, sendo excelente condutor térmico, transfere rapidamente essa energia para a água que circula no tubo."
        ),
        (
            "Um cozinheiro derramou sem querer todo o sal na água fria e notou que uma quantidade considerável ficou depositada no fundo da panela, sem dissolver. O que ele pode fazer para dissolver esse excesso de sal usando apenas princípios físicos?",
            [
                "Resfriar a panela colocando-a no congelador por duas horas.",
                "Aquecer a água, pois o aumento de temperatura geralmente eleva o coeficiente de solubilidade de sólidos em líquidos.",
                "Aproximar um ímã potente da água salgada para retirar os íons.",
                "Pintar a panela de preto para aumentar a densidade do sal.",
                "Tampar a panela para diminuir a pressão atmosférica a zero."
            ],
            "B",
            "Para a grande maioria dos sais, o aumento da temperatura do solvente eleva o limite de solubilidade, permitindo dissolver o corpo de fundo."
        ),
        (
            "Por qual razão os ferros elétricos de passar roupas possuem a base de metal polido e a alça superior em plástico rígido?",
            [
                "Para que o calor flua velozmente para o tecido através da base metálica, enquanto a alça plástica isolante protege a mão do usuário.",
                "Para que o metal absorva a sujeira do tecido por magnetismo estático.",
                "Porque o plástico conduz mais eletricidade que o metal da base.",
                "Para tornar o aparelho o mais pesado possível a fim de quebrar os botões.",
                "Apenas para equilibrar o centro de gravidade do aparelho em repouso."
            ],
            "A",
            "A base metálica é condutora térmica para alisar a roupa; a alça plástica é isolante térmica e elétrica para garantir a segurança operacional de quem manuseia o ferro."
        ),
        (
            "Se adicionarmos algumas gotas de corante alimentício em um copo com água morna e em outro com água gelada sem mexer, a cor se espalha mais rapidamente no copo morno. A justificativa molecular para esse fato é:",
            [
                "A temperatura mais alta eleva a energia cinética e a agitação das moléculas de água, acelerando a difusão do soluto.",
                "A água morna possui densidade dez vezes maior que a água gelada.",
                "As moléculas de água gelada repelem o corante por forças magnéticas.",
                "O corante congela imediatamente no copo com água fria.",
                "A gravidade atua com mais força sobre substâncias aquecidas."
            ],
            "A",
            "Maior temperatura significa maior energia cinética média das moléculas, o que intensifica os choques intermoleculares e acelera o processo de dispersão/difusão física do corante."
        ),
        (
            "Um técnico em eletrônica utiliza uma chave de fenda com haste de aço e cabo emborrachado. Durante uma manutenção preventiva em uma placa com circuitos energizados, o cabo de borracha garante que:",
            [
                "A corrente elétrica não passe para o corpo do técnico, prevenindo acidentes por choque elétrico.",
                "A chave de fenda gere novos elétrons que recarreguem a bateria do circuito.",
                "A haste de aço derreta caso ocorra sobrecarga na rede.",
                "O magnetismo da placa atraia a ferramenta com o triplo de força.",
                "A ferramenta se torne imune à oxidação superficial."
            ],
            "A",
            "A borracha atua como isolante elétrico de alta resistência, impedindo que o fluxo de elétrons da rede alcance o corpo do profissional."
        ),
        (
            "Dois blocos maciços A e B possuem a mesma massa de 500 gramas. O bloco A é feito de chumbo e o bloco B é feito de isopor. Sobre o volume ocupado por eles, podemos afirmar com certeza que:",
            [
                "O bloco de isopor ocupa um volume imensamente maior que o bloco de chumbo.",
                "O bloco de chumbo ocupa o dobro do volume do bloco de isopor.",
                "Ambos ocupam rigorosamente o mesmo volume cúbico.",
                "O volume de ambos é zero porque eles são sólidos densos.",
                "Não é possível comparar volumes de materiais com massas iguais."
            ],
            "A",
            "Sendo d = m / V, temos V = m / d. Como o isopor tem densidade muito menor que o chumbo, 500 g de isopor demandam um volume dezenas de vezes maior que 500 g de chumbo."
        ),
        (
            "Um estudante colocou uma rolha de cortiça no fundo de uma bacia com água e a soltou. A rolha subiu imediatamente até a superfície. Em termos de forças físicas:",
            [
                "A força de empuxo exercida pela água sobre a rolha submersa superou o peso da rolha.",
                "A rolha foi atraída pelo ar atmosférico através de atração gravitacional reversa.",
                "A água empurrou a rolha para cima porque a cortiça se dissolveu na água.",
                "O peso da rolha aumentou bruscamente empurrando a água para os lados.",
                "A pressão atmosférica sugou a rolha para fora do líquido."
            ],
            "A",
            "Quando a densidade do corpo é menor que a do fluido circundante, o empuxo vertical para cima é maior que a força peso do objeto, resultando em aceleração ascendente até a flutuação."
        )
    ]
    
    # 20 Questões Difíceis (q41-q60)
    dificeis = [
        (
            "Um navio cargueiro transoceânico é construído predominantemente com milhares de toneladas de aço (densidade média do aço ~7,8 g/cm³). Apesar de o aço ser quase oito vezes mais denso que a água do mar (densidade ~1,03 g/cm³), o navio carregado flutua com segurança no oceano. Explique a fundamentação física desse fenômeno.",
            [
                "O navio flutua porque o aço marinho perde sua massa quando entra em contato com o sal presente no oceano.",
                "A embarcação flutua porque seu formato oco delimita um volume interno imenso preenchido por ar, tornando a densidade média global do navio menor que a da água do mar.",
                "A flutuação ocorre porque os motores do navio criam um campo magnético que repele a água do fundo do mar.",
                "O navio flutua unicamente graças à alta velocidade desenvolvida pelas suas hélices propulsoras.",
                "A densidade do aço se torna menor que a da água sempre que a temperatura do oceano está abaixo de 20 graus."
            ],
            "B",
            "Identificação da estrutura do navio: O navio não é um bloco maciço de aço, mas uma estrutura oca de grande envergadura contendo compartimentos de carga, cabines e tanques repletos de ar atmosférico de baixa densidade.",
            "Cálculo da densidade média global e equilíbrio hidrostático: A densidade média do sistema é calculada pela massa total dividida pelo volume total deslocado pelo casco. Como o volume oco é imenso, a densidade global do navio torna-se menor que a da água salgada. Consequentemente, o peso do volume de água deslocado (empuxo de Arquimedes) equilibra com perfeição a força peso de toda a embarcação."
        ),
        (
            "Um estudante de Ciências do 5º ano construiu um densímetro caseiro com um canudo de refrigerante fechado com massinha de modelar em uma das pontas. Ao colocar o canudo em um recipiente com água pura, a marca de equilíbrio ficou na marca de 6 cm de profundidade. Em seguida, ao transferir o mesmo densímetro para um recipiente com água saturada de sal de cozinha, ele notou que o canudo subiu, ficando imerso apenas até 4,5 cm. Qual é a interpretação física correta dessa observação experimental?",
            [
                "A água salgada é mais densa que a água pura, exigindo menor volume de líquido deslocado para gerar o empuxo suficiente para equilibrar o peso do canudo.",
                "O sal de cozinha penetrou na massinha de modelar e fez o canudo evaporar parcialmente.",
                "A água com sal tem densidade menor que a água destilada, fazendo o densímetro quase afundar por completo.",
                "O canudo flutuou mais alto porque os íons do sal atraíram magneticamente o plástico do canudo para o alto.",
                "O experimento falhou, pois um mesmo objeto sempre afunda exatamente à mesma profundidade em qualquer líquido existente."
            ],
            "A",
            "Análise da adição de soluto na densidade do solvente: A dissolução do cloreto de sódio na água insere massa de soluto sem aumentar proporcionalmente o volume na mesma taxa, elevando a densidade do líquido (a água salgada atinge densidades de cerca de 1,10 a 1,20 g/cm³, superior a 1,00 g/cm³ da água pura).",
            "Aplicação do Princípio de Arquimedes no equilíbrio flutuante: Para que o densímetro flutue em repouso, a força peso do instrumento deve ser exatamente igual ao empuxo exercido pelo líquido ($E = d \cdot V_{\text{imerso}} \cdot g$). Sendo o líquido mais denso ($d$ maior), um volume submerso menor ($V_{\text{imerso}}$ menor) já é suficiente para gerar o empuxo necessário, fazendo o canudo subir e marcar uma altura imersa inferior."
        ),
        (
            "Em uma feira de ciências, uma equipe preparou três cubos maciços e idênticos em dimensões externas (10 cm de lado, totalizando 1.000 cm³ de volume cada). O Cubo 1 é feito de madeira balsa maciça (densidade 0,15 g/cm³), o Cubo 2 é feito de cera de parafina (densidade 0,90 g/cm³) e o Cubo 3 é feito de concreto estrutural (densidade 2,40 g/cm³). Todos foram soltos suavemente em uma piscina de água doce (densidade 1,00 g/cm³). Analise o comportamento final de cada cubo no equilíbrio hidrostático.",
            [
                "Os Cubos 1 e 2 flutuam na superfície (com o Cubo 1 muito mais emerso que o Cubo 2), enquanto o Cubo 3 afunda totalmente até o fundo da piscina.",
                "Todos os três cubos afundam rapidamente porque possuem o mesmo volume cúbico de 1.000 cm³.",
                "O Cubo 3 flutua no topo porque sua densidade é maior, enquanto os Cubos 1 e 2 afundam até o chão da piscina.",
                "O Cubo 1 afunda, o Cubo 2 flutua totalmente fora da água e o Cubo 3 dissolve-se no cloro da piscina.",
                "Os três cubos permanecem exatamente no meio da coluna d'água sem subir nem descer."
            ],
            "A",
            "Comparação das densidades com a densidade padrão da água: A água doce possui densidade de 1,00 g/cm³. Corpos com densidade menor que 1,00 g/cm³ flutuam; corpos com densidade superior afundam por ação do peso maior que o empuxo máximo.",
            "Determinação da fração submersa de cada sólido: O Cubo 3 (2,40 g/cm³ > 1,00 g/cm³) afunda até o fundo. O Cubo 2 (0,90 g/cm³ < 1,00 g/cm³) flutua com 90% do seu volume submerso (apenas 10% emerso). O Cubo 1 (0,15 g/cm³ < 1,00 g/cm³) flutua com apenas 15% do seu volume mergulhado e 85% exposto fora da água, ficando notavelmente mais elevado na linha d'água."
        ),
        (
            "Um engenheiro de materiais precisa projetar uma garrafa térmica de alto desempenho capaz de manter café quente por mais de 12 horas. Ele projeta um recipiente com parede dupla de vidro espelhado separada por vácuo quase perfeito, com rolha de cortiça e tampa externa plástica. Qual é o papel físico específico de cada um desses elementos no controle da condutibilidade térmica e das trocas de calor?",
            [
                "O vácuo impede a condução e a convecção de calor, as superfícies espelhadas refletem a radiação térmica e a rolha atua como isolante contra trocas pelo topo.",
                "O vácuo serve unicamente para puxar o calor do ambiente e jogar dentro do café continuamente.",
                "As paredes espelhadas existem apenas para que o usuário possa enxergar seu reflexo antes de tomar o café.",
                "A rolha de cortiça aquece o café quimicamente através de reações exotérmicas com o vapor.",
                "O plástico da tampa funciona como condutor de calor para resfriar a garrafa por fora."
            ],
            "A",
            "Mecanismos de transferência de calor: O calor se propaga por condução (contato direto molécula a molécula), convecção (correntes ascendentes em fluidos) e radiação eletromagnética (ondas infravermelhas).",
            "Barreiras físicas implementadas no projeto: O vácuo entre as paredes não possui matéria, impedindo completamente a condução e a convecção. As paredes espelhadas refletem a radiação infravermelha de volta para o líquido, minimizando perdas radiativas. Por fim, a cortiça e o plástico da tampa são maus condutores, isolando a abertura superior."
        ),
        (
            "Em um experimento didático sobre propriedades dos materiais, misturou-se em um bequer: 200 mL de água líquida, 100 mL de óleo de soja, 20 gramas de limalha de ferro em pó e 10 gramas de pedrinhas de cortiça picada. Após repouso prolongado, a mistura estabilizou em camadas. Qual sequência de procedimentos físicos permite recuperar cada um dos quatro componentes puros na sua forma original?",
            [
                "Utilizar um ímã para retirar a limalha de ferro, recolher a cortiça flutuante com uma peneira e separar água e óleo usando um funil de decantação.",
                "Aquecer toda a mistura a 500 graus Celsius até que todos os quatro componentes evaporem juntos.",
                "Adicionar sabão em pó para dissolver o ferro e transformar o óleo em água doce pura.",
                "Colocar a mistura no congelador para que o ferro flutue e a cortiça afunde na pedra de gelo.",
                "Misturar sal de cozinha até que todos os materiais se transformem em um único líquido homogêneo."
            ],
            "A",
            "Identificação das propriedades específicas de cada constituinte: O ferro possui propriedades ferromagnéticas; a cortiça possui baixíssima densidade e flutua no topo do óleo; a água e o óleo são líquidos imiscíveis com densidades distintas (água ~1,0 g/cm³, óleo ~0,92 g/cm³).",
            "Encadeamento lógico de operações de separação física: Primeiro, aproxima-se um ímã envolto em plástico para atrair seletivamente o ferro (separação magnética). Em seguida, com uma peneira ou espátula, recolhe-se a cortiça sobrenadante (flotação). Por fim, o sistema bifásico água/óleo restante é vertido em um funil de decantação, drenando-se a água mais densa pelo registro inferior e retendo o óleo no funil."
        ),
        (
            "Durante um dia frio de inverno com temperatura ambiente de 10 graus Celsius, uma criança pisa descalça com um pé sobre o piso de cerâmica do banheiro e com o outro pé sobre um tapete de lã felpudo. A criança sente imediatamente uma sensação de frio intenso na cerâmica e de aconchego aquecido no tapete. Sabendo que tanto a cerâmica quanto o tapete estão exatamente na mesma temperatura ambiente de 10 graus, explique fisicamente essa sensação térmica.",
            [
                "A sensação ocorre porque a cerâmica possui condutibilidade térmica muito maior que a lã, roubando calor da pele dos pés com velocidade muito superior.",
                "A cerâmica é um termômetro natural que armazena frio e expulsa o calor para o solo.",
                "O tapete de lã produz ativamente calor elétrico através do atrito de suas fibras com a gravidade.",
                "A temperatura da cerâmica estava na verdade a zero graus absolutos, enquanto o tapete estava a 37 graus.",
                "A pele do pé humano não é capaz de detectar calor, apenas variações de pressão atmosférica."
            ],
            "A",
            "Conceito de equilíbrio térmico: Ambos os objetos estão em contato prolongado com o ar ambiente a 10 graus Celsius, logo possuem rigorosamente a mesma temperatura interna.",
            "Fisiologia térmica e taxa de fluxo de calor: A pele humana (a ~36 graus) não atua como termômetro de temperatura estática, mas como sensor de fluxo de calor ($dQ/dt$). Como a cerâmica é boa condutora térmica, ela drena calor da sola do pé com rapidez vertiginosa, provocando a sensação de frio agudo. A lã, cheia de ar ocluso, é excelente isolante térmico, reduzindo a taxa de perda de calor e mantendo a superfície da pele aquecida."
        ),
        (
            "Um grupo de estudantes preparou uma solução aquosa saturada de açúcar em água fervente (100 graus Celsius), adicionando sacarose até que nenhum cristal mais se dissolvesse. Ao deixar o bequer esfriar lentamente até 20 graus Celsius em uma bancada sem perturbação, o grupo observou a formação gradual de belos cristais transparentes de açúcar no fundo e nas paredes do vidro. Qual princípio científico explica essa cristalização por resfriamento?",
            [
                "A redução da temperatura diminuiu o coeficiente de solubilidade da água, fazendo com que o soluto que não pôde mais ser dissolvido precipitasse e formasse cristais organizados.",
                "O açúcar foi destruído pelo resfriamento e transformou-se em sal de cozinha no fundo do bequer.",
                "A água fria consumiu todo o açúcar transformando-o em vapor de oxigênio gasoso.",
                "O vidro do bequer liberou areia que contaminou o fundo do recipiente simulando açúcar.",
                "A gravidade da Terra dobrou de intensidade quando o líquido esfriou, puxando o açúcar dissolvido para baixo."
            ],
            "A",
            "Relação entre solubilidade e temperatura: A solubilidade da sacarose em água é fortemente endotérmica, aumentando expressivamente com o aquecimento (a 100 °C dissolve quase 500 g de açúcar por 100 mL de água; a 20 °C esse limite cai para cerca de 200 g por 100 mL).",
            "Dinâmica de precipitação e organização reticular: Ao esfriar sem evaporação drástica, a solução torna-se temporariamente supersaturada e instável. O excesso de soluto acima do novo limite de saturação a 20 °C deixa de ser solvatado pelas moléculas de água e se agrupa em uma rede cristalina sólida ordenada (corpo de fundo cristalino)."
        ),
        (
            "Um eletricista experiente precisa conectar fiação de alta corrente em uma subestação e examina as características dos condutores de cobre e alumínio. O cobre possui melhor condutibilidade elétrica que o alumínio, porém o alumínio é muito mais leve e possui custo menor por quilograma. Por qual razão técnica as linhas de transmissão aéreas de alta tensão nas estradas utilizam prioritariamente cabos de alumínio com alma de aço em vez de cabos de cobre maciço?",
            [
                "Porque o menor peso do alumínio evita a curvatura excessiva dos cabos e o tombamento das torres por peso mecânico, enquanto a alma de aço garante tenacidade mecânica.",
                "Porque o cobre não conduz eletricidade quando é exposto ao vento das estradas.",
                "Porque o alumínio atrai relâmpagos com força dez vezes menor que o cobre maciço.",
                "Porque o aço da alma derrete na chuva e forma uma capa impermeável de graxa condutora.",
                "Para evitar que as aves pousem nos cabos, já que pássaros têm medo de alumínio brilhante."
            ],
            "A",
            "Compensação entre propriedades elétricas e mecânicas: Embora o cobre seja mais condutor por unidade de volume, sua alta densidade (~8,9 g/cm³) faria com que cabos aéreos de centenas de metros se rompessem pelo próprio peso ou exigissem torres gigantescas a custos proibitivos.",
            "Estruturação do cabo compósito (CAA): O alumínio (~2,7 g/cm³) garante condução elétrica satisfatória com leveza excepcional, enquanto um núcleo interno de arames de aço de alta resistência mecânica à tração impede que o cabo se rompa com a tensão e o vento, otimizando custo, segurança e durabilidade."
        ),
        (
            "Uma fábrica de brinquedos educativos deseja criar um quebra-cabeça com peças geométricas que só se encaixem perfeitamente quando aproximadas pelos lados corretos, usando ímãs invisíveis embutidos no interior do plástico. O projetista precisa orientar os polos magnéticos das pastilhas de neodímio. Qual princípio do magnetismo rege essa montagem mecânica seletiva?",
            [
                "Polos magnéticos de mesmo nome (norte com norte ou sul com sul) se repelem, enquanto polos de nomes diferentes (norte com sul) se atraem mutuamente.",
                "Os ímãs atraem todos os plásticos que contêm corante azul e repelem corantes vermelhos.",
                "A força magnética atrai apenas substâncias gasosas que circulam dentro do brinquedo.",
                "O magnetismo do neodímio funciona apenas de dia, tornando o brinquedo seguro à noite.",
                "Dois polos norte magnéticos se unem com tanta força que se transformam em um único polo sul eterno."
            ],
            "A",
            "Lei fundamental das interações magnéticas (Dipolos magnéticos): Todo ímã possui dois polos inseparáveis denominados norte (N) e sul (S). Polos de natureza idêntica (N-N ou S-S) produzem forças de repulsão eletrodinâmica; polos opostos (N-S) manifestam atração mútua vigorosa.",
            "Aplicação no design de tolerância mecânica: Ao embutir ímãs com polaridades opostas nas faces complementares, as peças convergem e se atraem com facilidade. Se o usuário tentar forçar um encaixe invertido (mesmo polo), a barreira de repulsão magnética afasta as peças, guiando a criança intuitivamente para a solução espacial correta."
        ),
        (
            "Em uma aula prática de laboratório, um bloco de ferro maciço de 1.000 gramas e um cubo de chumbo maciço de 1.000 gramas foram colocados, cada um, dentro de recipientes idênticos contendo exatamente 500 mL de água. Sabendo que a densidade do ferro é 7,8 g/cm³ e a do chumbo é 11,3 g/cm³, o que o professor e os alunos observaram ao medir o nível final da água em cada recipiente?",
            [
                "O nível da água subiu mais no recipiente que recebeu o bloco de ferro, pois o ferro possui menor densidade e, portanto, ocupa maior volume que a mesma massa de chumbo.",
                "O nível da água subiu mais no recipiente do chumbo, pois o chumbo é um metal mais nobre e pesado.",
                "A água subiu rigorosamente a mesma altura nos dois copos porque ambos os blocos pesam exatamente 1.000 gramas.",
                "Nenhum dos dois recipientes sofreu elevação do nível de líquido porque os metais absorveram a água pura.",
                "A água do recipiente de chumbo transbordou por completo devido a uma reação de efervescência ácida."
            ],
            "A",
            "Relação inversa entre densidade e volume para massas iguais: A fórmula da densidade d = m / V implica que V = m / d. Para massas idênticas (1.000 g), quanto menor a densidade da substância, maior será o volume geométrico ocupado pelo corpo.",
            "Deslocamento volumétrico pelo Princípio de Arquimedes: O ferro possui volume V = 1000 / 7,8 ≈ 128,2 cm³, enquanto o chumbo ocupa V = 1000 / 11,3 ≈ 88,5 cm³. Sendo ambos corpos totalmente submersos, eles empurram para cima um volume de água rigorosamente igual aos seus volumes físicos. Logo, o ferro eleva o nível da água em ~128 mL, enquanto o chumbo eleva apenas ~88 mL."
        ),
        (
            "Uma equipe de resgate em montanhas nevadas precisa escolher um tecido para fabricar os trajes de emergência dos alpinistas. O tecido deve ser flexível, reter o calor do corpo impedindo a hipotermia e resistir ao atrito abrasivo das rochas pontiagudas. Analise as propriedades dos materiais envolvidos nessa especificação técnica.",
            [
                "O traje deve ter camada externa de náilon/poliéster de alta tenacidade mecânica contra atrito e forro interno com microfibras que aprisionam ar imóvel como isolante térmico.",
                "O traje deve ser feito de placas maciças de chumbo polido para atrair a luz solar por magnetismo.",
                "O traje deve ser montado com algodão hidrófilo molhado para acelerar a evaporação de calor da pele.",
                "O tecido precisa ser de borracha natural condutora de eletricidade estática para derreter o gelo circundante.",
                "O traje deve ser descartável e feito de vidro fino para permitir a passagem integral de raios ultravioleta."
            ],
            "A",
            "Identificação das exigências térmicas e mecânicas: O ambiente alpino impõe frio extremo (risco de hipotermia por perda condutiva e convectiva de calor) e severo desgaste por abrasão e tração em pedras ásperas.",
            "Composição multicamada funcional: A camada externa exige fibras poliméricas sintéticas (como cordura ou ripstop) que oferecem alta resistência à tração e baixa permeabilidade ao vento frio. A camada interna acolchoada (down ou plumas sintéticas) cria milhares de microalvéolos de ar confinado de baixíssima condutibilidade térmica, preservando o calor metabólico do atleta."
        ),
        (
            "Em uma marcenaria artesanal, um marceneiro precisa unir duas tábuas de jacarandá (uma madeira muito dura e densa) usando parafusos de aço. Ao tentar introduzir o parafuso diretamente com uma parafusadeira de alta rotação, a cabeça do parafuso espanou e a ponta quebrou dentro da madeira. Para resolver esse problema aplicando a física dos materiais, o marceneiro deve:",
            [
                "Fazer previamente um furo guia com broca fina para reduzir a resistência por atrito e passar um pouco de parafina (cera) na rosca como lubrificante sólido.",
                "Bater no jacarandá com um martelo até que a madeira se torne mole e perca sua densidade original.",
                "Aquecer o parafuso com um maçarico até ficar incandescente e pressioná-lo com a mão desprotegida.",
                "Substituir o jacarandá por uma folha de papel alumínio parafusada com pregos de borracha.",
                "Mergulhar as tábuas em água fervente por 48 horas até que o jacarandá se dissolva completamente."
            ],
            "A",
            "Análise do estresse mecânico de cisalhamento e atrito: O jacarandá apresenta alta densidade e elevada dureza transversal. A inserção direta de um parafuso gera monumental força de atrito e torque de torção que excede o limite elástico e a tenacidade ao cisalhamento da liga metálica do parafuso, partindo-o.",
            "Solução tecnológica fundamentada em propriedades físicas: A furação prévia remove o excesso de matéria vegetal densa, canalizando o caminho do corpo do parafuso. A cera de parafina atua como lubrificante redutor do coeficiente de atrito cinético entre o metal e a fibra celulósica, permitindo que a rosca corte e prenda a madeira sem estresse mecânico destrutivo."
        ),
        (
            "Durante uma experiência escolar, uma turma colocou um ovo cru fresco dentro de um copo com água doce e ele afundou imediatamente até o fundo. Em seguida, os alunos foram adicionando colheres de sal de cozinha e mexendo cuidadosamente. Após a quarta colher de sal, o ovo começou a se elevar lentamente e ficou flutuando no meio do copo. Por que isso ocorreu?",
            [
                "A dissolução progressiva do sal aumentou a densidade da água até que ela se tornou igual ou ligeiramente superior à densidade média do ovo fresco.",
                "O sal de cozinha penetrou na casca do ovo e consumiu a gema tornando o ovo completamente oco.",
                "A casca do ovo possui ímãs microscópicos que foram repelidos pelo sódio do sal marinho.",
                "A água salgada começou a ferver espontaneamente produzindo bolhas de gás que ergueram o ovo.",
                "O ovo aumentou de peso quatro vezes, e pela lei da gravidade, corpos pesados sobem na água."
            ],
            "A",
            "Massa volumétrica do ovo fresco: Um ovo cru intacto possui densidade média em torno de 1,08 g/cm³, sendo mais denso que a água doce pura (~1,00 g/cm³), razão pela qual afunda inicialmente em água comum.",
            "Modulação da densidade do meio pelo soluto: À medida que o sal é dissolvido homogeneamente, a massa total do líquido aumenta consideravelmente para o mesmo volume da solução. Quando a densidade da água salina atinge cerca de 1,08 g/cm³, o empuxo equilibra exatamente o peso do ovo; com mais sal, a densidade do meio supera a do ovo, que passa a flutuar na superfície."
        ),
        (
            "Um joalheiro artesanal funde sucata de ouro puro (ouro 24 quilates) e nota que ele é extremamente maleável e flexível, amassando facilmente com os dedos em anéis finos. Para comercializar joias duráveis que não se deformem com o uso cotidiano, o ourives adiciona proporções controladas de cobre e prata, criando o ouro 18 quilates. Qual é o fundamento da ciência dos materiais para a criação dessa liga metálica?",
            [
                "A inserção de átomos de diferentes tamanhos (cobre e prata) na rede cristalina do ouro dificulta o deslizamento dos planos atômicos, aumentando substancialmente a dureza e a resistência mecânica da liga.",
                "O cobre e a prata são pós mágicos que evaporam o ouro e criam um novo metal indestrutível.",
                "A mistura é feita apenas para deixar a joia com peso nulo para que ela flutue no ar.",
                "O ouro 18 quilates é menos resistente que o ouro puro, mas é usado porque derrete mais rápido no sol.",
                "O cobre transforma o ouro em um material ferromagnético que atrai moedas de ferro."
            ],
            "A",
            "Limitações estruturais de metais nobres puros: O ouro puro (24K) é um metal monoelementar com estrutura cristalina cúbica de faces centradas, onde planos regulares de átomos idênticos deslizam uns sobre os outros com facilidade sob esforços mecânicos, gerando extrema maleabilidade e baixa dureza.",
            "Endurecimento por solução sólida em ligas metálicas: Ao intercalar átomos de cobre e prata com raios atômicos ligeiramente distintos no retículo do ouro, criam-se distorções pontuais na rede cristalina. Essas distorções atuam como barreiras ao movimento das discordâncias atômicas, elevando expressivamente o limite de escoamento, a dureza e a durabilidade da joia (ouro 18K)."
        ),
        (
            "Em uma grande usina siderúrgica, uma esteira transporta minério de ferro extraído de uma mina, mas o lote vem contaminado com rochas comuns de sílica e calcário. Os engenheiros instalam um tambor magnético rotativo no final da esteira. Explique como a diferença nas propriedades magnéticas viabiliza a separação do minério puro.",
            [
                "Os minerais com ferro (ferromagnéticos) são atraídos e retidos pelo tambor magnético giratório e caem em uma caçamba separada, enquanto as rochas não magnéticas caem livremente pela gravidade.",
                "As rochas de calcário são atraídas pelo ímã com força tripla e o ferro é repelido para fora do galpão.",
                "O tambor magnético aquece o minério até virar líquido e a sílica flutua como vapor de água.",
                "O ímã destrói a gravidade sobre os minerais que não contêm ferro.",
                "Todos os materiais da esteira grudam igualmente no tambor e precisam ser raspados manualmente."
            ],
            "A",
            "Susceptibilidade magnética diferencial: O minério de ferro (como magnetita e hematita tratada) é fortemente atraído por campos magnéticos intensos. Por outro lado, minerais de ganga (como quartzo e calcita) são diamagnéticos e indiferentes ao ímã.",
            "Cinemática da separação no tambor: À medida que a esteira joga o material sobre o tambor rotativo dotado de ímãs internos, as pedras de ganga caem em trajetória parabólica direta pela gravidade em um funil dianteiro. As partículas de ferro são puxadas contra o tambor pela força magnética, acompanhando o giro até a parte traseira inferior onde o campo cessa, caindo em um compartimento isolado de minério concentrado."
        ),
        (
            "Ao encher uma bexiga de borracha com ar dos pulmões, ela se expande; ao soltar a abertura, o ar escapa velozmente e a bexiga volta ao seu tamanho diminuto original. Se esticarmos essa mesma bexiga com força excessiva além da conta, ela estoura repentinamente. Analise esse comportamento com base na elasticidade dos materiais poliméricos.",
            [
                "A borracha é um elastômero com alta elasticidade dentro de um limite de deformação reversível, mas se a força aplicada ultrapassar seu limite de resistência à tração, ocorre a ruptura das cadeias poliméricas.",
                "A bexiga volta ao formato original porque a borracha é um metal ferromagnético atraído pelo ar.",
                "O ar dentro da bexiga derrete a borracha transformando-a em líquido condutor térmico.",
                "A borracha não possui elasticidade; o que faz a bexiga desinflar é o magnetismo da Terra puxando o látex.",
                "A bexiga estoura porque o oxigênio do ar se transforma em fogo dentro de ambientes fechados."
            ],
            "A",
            "Estrutura molecular dos elastômeros: A borracha vulcanizada é formada por longas cadeias moleculares emaranhadas unidas por pontes de enxofre. Ao inflar a bexiga, as cadeias são desenroladas e tracionadas de forma elástica e reversível.",
            "Limite elástico e fratura mecânica: Se a deformação respeitar a faixa elástica, as forças restauradoras intermoleculares recolhem o material ao estado relaxado quando a pressão cai. Porém, ao inflar com volume excessivo, a tensão mecânica nas paredes supera a resistência última à tração do polímero, rompendo as ligações covalentes da rede e estilhaçando a bexiga."
        ),
        (
            "Em uma competição de barcos de papel alumínio na escola, os estudantes receberam uma mesma folha de papel alumínio de 30 cm x 30 cm (massa de aproximadamente 10 gramas). Um aluno amassou sua folha formando uma bolinha metálica compacta e bem apertada, e ela afundou na bacia de água. Outro aluno dobrou sua folha em formato de canoa com bordas altas, e ela flutuou carregando 150 gramas de moedas. O que fundamenta a diferença de flutuação entre as duas formas da mesma folha?",
            [
                "A bolinha compacta possui volume minúsculo e densidade média muito maior que a água, enquanto a canoa delimita um volume amplo de ar, gerando uma densidade média global muito menor.",
                "A canoa flutua porque a água tem medo de embarcações que possuem formato pontiagudo na proa.",
                "A bolinha amassada perdeu metade da sua massa original no momento do aperto manual.",
                "O alumínio em formato de canoa absorve a gravidade da Terra e se torna mais leve que o ar.",
                "As moedas dentro da canoa atuam como ímãs que repelem o fundo plástico da bacia escolar."
            ],
            "A",
            "Massa constante e volume variável: Ambos os alunos utilizaram a mesma massa de 10 gramas de alumínio. No entanto, a bolinha amassada expulsou o ar, aproximando sua densidade da densidade do alumínio puro (~2,7 g/cm³), que é maior que a da água (1,0 g/cm³), fazendo-a afundar.",
            "Geometria do casco e Princípio de Arquimedes: A canoa aberta delimita um espaço oco de centenas de centímetros cúbicos preenchido por ar. A densidade média do conjunto (canoa + ar + moedas) calculada por $M_{\text{total}} / V_{\text{total deslocado}}$ permanece abaixo de 1,00 g/cm³, gerando uma força de empuxo hidrostático suficiente para suportar a canoa e as moedas com grande estabilidade."
        ),
        (
            "Um cientista deseja isolar um cabo elétrico submarino de alta tensão que atravessará o oceano por centenas de quilômetros. O cabo precisa conduzir eletricidade no núcleo com mínima perda, resistir à corrosão salina, aguentar pressões esmagadoras no fundo marinho e não permitir que a corrente vaze para a água salgada condutora. Qual arquitetura de materiais atende com rigor a essa demanda?",
            [
                "Núcleo de cobre de alta pureza (condutor), isolamento dielétrico espesso de polietileno reticulado (XLPE), blindagem metálica de chumbo contra umidade e armadura de arames de aço contra esforços de tração.",
                "Núcleo de cortiça vegetal porosa envolvido por fita crepe de papel comum e barbante de algodão.",
                "Cabo feito inteiramente de ouro puro maciço sem qualquer cobertura de isolamento plástico.",
                "Cabo de vidro rígido oco preenchido com água oxigenada pressurizada.",
                "Fio de ferro fundido desencapado preso ao fundo marinho com pregos magnéticos enferrujados."
            ],
            "A",
            "Requisitos eletroquímicos e mecânicos subaquáticos: A água do mar é rica em íons dissolvidos, sendo um excelente condutor eletrolítico corrosivo. O cabo exige condutividade interna extrema e vedação dielétrica absoluta.",
            "Estrutura compósita multicamada de engenharia: O núcleo de cobre transporta a corrente com perdas mínimas. O polietileno reticulado (XLPE) garante rigidez dielétrica para dezenas de milhares de volts sem fuga. A capa estanque de chumbo impede a entrada de umidade, e os arames de aço externos garantem tenacidade contra a tração de lançamento e o atrito com as rochas do fundo do mar."
        ),
        (
            "Um estudante dissolveu 30 gramas de sal de cozinha em 100 mL de água e a solução ficou perfeitamente límpida. Ele colocou a mistura em um prato fundo e deixou ao sol durante três dias quentes e secos. Ao final do terceiro dia, toda a água havia desaparecido e o fundo do prato estava coberto por uma camada esbranquiçada de cristais de sal. O que esse experimento prova conclusivamente sobre a dissolução?",
            [
                "Prova que a dissolução é uma transformação puramente física e reversível, pois o sal manteve sua composição química inalterada após a evaporação do solvente.",
                "Prova que a água se transformou em sal de cozinha devido ao calor dos raios solares.",
                "Mostra que o sal e a água reagiram quimicamente e criaram uma substância radioativa inédita.",
                "Comprova que o sal é um líquido que se congela instantaneamente sob luz solar direta.",
                "Demonstra que o sol destrói os elétrons da água e transforma os minerais em gases tóxicos."
            ],
            "A",
            "Diferença entre fenômeno físico e transformação química: Em uma reação química, formam-se novas substâncias com quebra e formação de ligações covalentes ou iônicas irreversíveis por métodos mecânicos brandos.",
            "Conservação da identidade do soluto por evaporação física: A dissolução é um processo físico de dispersão molecular onde as moléculas de água apenas solvatam os íons $Na^+$ e $Cl^-$. Com o aquecimento solar, a água muda de estado físico (evapora), e os íons reconstituem a rede cristalina iônica original do cloreto de sódio com 100% de recuperação de massa."
        ),
        (
            "Em uma indústria aeroespacial, satélites em órbita sofrem variações térmicas violentas, oscilando entre +120 graus Celsius quando expostos diretamente à radiação solar e -150 graus Celsius quando na sombra da Terra. Para proteger os computadores de bordo e instrumentos óticos sensíveis contra o congelamento e o superaquecimento, os satélites são revestidos com mantas multicamadas douradas ou prateadas denominadas MLI (Multi-Layer Insulation). Qual é o princípio físico dessa proteção?",
            [
                "As folhas metalizadas finas de alta refletância bloqueiam e refletem a radiação térmica infravermelha, enquanto o vácuo espacial impede as perdas por condução e convecção.",
                "O ouro das mantas funciona como combustível nuclear que aquece o satélite na escuridão.",
                "As mantas atraem o ar do interior do satélite para criar nuvens de chuva protetoras no espaço.",
                "O plástico metalizado atua sugando o magnetismo das estrelas para alimentar as baterias solares.",
                "A cor dourada serve unicamente para que astronautas na Terra possam avistar o satélite a olho nu durante o dia."
            ],
            "A",
            "Termodinâmica no vácuo orbital: No vácuo do espaço exterior não existem partículas materiais para sustentar a transferência de calor por condução térmica ou convecção de fluidos; toda a troca de calor ocorre exclusivamente por radiação eletromagnética.",
            "Tecnologia de isolamento por mantas MLI: As mantas térmicas são compostas por várias películas de mylar ou kapton metalizadas a vácuo com alumínio ou ouro. As superfícies espelhadas apresentam emissividade térmica próxima de zero e altíssima refletância, refletindo os raios solares no lado iluminado e impedindo que o calor interno do satélite escape na forma de infravermelho quando no lado escuro."
        )
    ]
    
    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI01 | dificuldade: basico | objeto: propriedades-fisicas-dos-materiais -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI01 | dificuldade: intermediario | objeto: propriedades-fisicas-dos-materiais -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI01 | dificuldade: dificil | objeto: propriedades-fisicas-dos-materiais -->")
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
    lines.append("- ATKINS, Peter; JONES, Loretta. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 5. ed. Porto Alegre: Bookman, 2012.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Volume 1 - Mecânica. 10. ed. Rio de Janeiro: LTC, 2016.")
    lines.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    lines.append("- MORTIMER, Eduardo Fleury; MACHADO, Andréa Horta. Química: Ensino Médio - Volume Único. 2. ed. São Paulo: Scipione, 2011.")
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
