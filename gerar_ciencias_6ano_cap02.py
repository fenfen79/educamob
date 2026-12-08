# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos de Ciências do 6º Ano - Capítulo 02:
Objeto de Conhecimento: Transformações químicas e evidências reacionais
Habilidade: EF06CI02
Destino: content/fundamental-2/6-ano/ciencias/cap-02-transformacoes-quimicas/ebooks/ef06ci02-exercicios.md
"""

import sys
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-02-transformacoes-quimicas/ebooks/ef06ci02-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Transformações químicas e evidências reacionais"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-02-transformacoes-quimicas/ebooks/ef06ci02.md"')
    lines.append('habilidades: "EF06CI02"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios: Transformações Químicas e Evidências Reacionais")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual das seguintes ocorrências cotidianas exemplifica uma transformação puramente física da matéria?",
            [
                "O derretimento de cubos de gelo expostos ao calor ambiente sobre uma bancada.",
                "O cozimento prolongado de um ovo de galinha em água fervente.",
                "A queima completa de um palito de fósforo riscado na lixa da caixa.",
                "O enferrujamento gradual de um prego de ferro esquecido na chuva.",
                "O azedamento espontâneo do leite fresco deixado fora da geladeira."
            ],
            "A",
            "A fusão do gelo altera apenas o estado de agregação da substância água (de sólido para líquido), mantendo intactas as moléculas de H2O sem formação de novos compostos químicos."
        ),
        (
            "Em uma reação química, como são denominadas cientificamente as substâncias iniciais que entram em contato para reagir?",
            [
                "Reagentes.",
                "Produtos finais.",
                "Precipitados insolúveis.",
                "Catalisadores inertes.",
                "Soluções saturadas."
            ],
            "A",
            "Os reagentes são as substâncias originais presentes no início de uma reação que sofrem rearranjo atômico para formar os produtos."
        ),
        (
            "Ao cortar uma maçã fresca ao meio e deixá-la exposta ao ar, observa-se que a polpa escurece gradativamente. Qual evidência macroscópica comprova essa transformação química?",
            [
                "A alteração espontânea de coloração provocada pela oxidação enzimática da fruta.",
                "A emissão contínua de luz visível no escuro pelo tecido vegetal cortado.",
                "A ebulição tumultuosa com bolhas de vapor na superfície do fruto.",
                "A diminuição drástica da temperatura da maçã para valores abaixo de zero.",
                "A perda imediata de metade do volume original da fruta em segundos."
            ],
            "A",
            "A mudança de coloração é uma evidência macroscópica clássica de transformação química decorrente da formação de novos pigmentos escuros (melaninas)."
        ),
        (
            "Quando misturamos pó de bicarbonato de sódio com vinagre em um copo transparente, surge uma intensa efervescência. O que causa diretamente essas bolhas?",
            [
                "A liberação rápida de gás dióxido de carbono formado na reação química.",
                "O aquecimento súbito do líquido que atinge cem graus Celsius instantaneamente.",
                "A evaporação exclusiva de toda a água líquida presente na mistura.",
                "A quebra mecânica das moléculas de vidro da parede interna do copo.",
                "A absorção do ar da sala pelo bicarbonato transformando-o em vácuo."
            ],
            "A",
            "A efervescência resulta da formação do gás dióxido de carbono (CO2) na reação de neutralização entre o bicarbonato e o ácido acético do vinagre."
        ),
        (
            "Como é classificada uma transformação química que libera calor espontaneamente para o ambiente ao seu redor?",
            [
                "Reação exotérmica.",
                "Reação endotérmica.",
                "Fenômeno físico isotérmico.",
                "Mudança de fase atérmica.",
                "Condensação adiabática."
            ],
            "A",
            "Reações exotérmicas são aquelas que liberam energia térmica para as vizinhanças durante a formação dos produtos, aquecendo o sistema."
        ),
        (
            "Durante a queima de uma fita metálica de magnésio em laboratório, nota-se um clarão branco extremamente brilhante. Qual evidência de reação química manifesta-se nesse evento?",
            [
                "Emissão de radiação luminosa visível (luminescência reacional).",
                "Formação exclusiva de água líquida incolor no fundo do frasco.",
                "Desaparecimento total de todos os átomos participantes sem deixar vestígios.",
                "Congelamento imediato do ar atmosférico circundante em gelo seco.",
                "Resfriamento espontâneo do metal para temperaturas polares negativas."
            ],
            "A",
            "A liberação de energia sob a forma de luz visível intensa (quimiluminescência/incandescência) comprova a oxidação violenta do magnésio metálico."
        ),
        (
            "Rasgar uma folha de caderno escolar em dezenas de pequenos pedaços milimétricos representa:",
            [
                "Um fenômeno puramente físico, pois a celulose do papel não teve sua identidade química alterada.",
                "Uma reação química complexa, pois gerou novos elementos químicos no ambiente.",
                "Uma combustão lenta, pois o atrito da tesoura consome a matéria do papel.",
                "Uma fusão celular, pois o papel passou irreversivelmente para o estado líquido.",
                "Uma síntese orgânica, pois surgiram novas moléculas de polímeros sintéticos."
            ],
            "A",
            "O corte ou rasgo mecânico apenas altera o tamanho e a forma física do material, mantendo a composição química molecular inalterada."
        ),
        (
            "Quem formulou o célebre princípio da conservação da massa afirmando que em um sistema fechado a massa dos reagentes é igual à dos produtos?",
            [
                "Antoine Laurent de Lavoisier.",
                "Isaac Newton.",
                "Galileu Galilei.",
                "Charles Darwin.",
                "Gregor Mendel."
            ],
            "A",
            "Lavoisier comprovou experimentalmente a Lei da Conservação da Massa no século XVIII através de pesagens precisas em sistemas selados."
        ),
        (
            "O que acontece com os átomos das substâncias reagentes durante o desenrolar de uma reação química comum?",
            [
                "Eles se reorganizam em novos arranjos de ligações, sem serem destruídos nem criados.",
                "Eles se desintegram completamente virando energia pura que desaparece do universo.",
                "Eles mudam de elemento químico transformando ferro em ouro espontaneamente.",
                "Eles aumentam de tamanho e peso até explodirem em partículas subatômicas.",
                "Eles permanecem imóveis e congelados sem participar do processo transformativo."
            ],
            "A",
            "Em reações químicas comuns, os átomos sofrem rearranjo molecular: ligações existentes se rompem e novas ligações se formam, preservando o número e tipo de átomos."
        ),
        (
            "No cozimento de um bolo no forno doméstico, a massa líquida cresce, doura e torna-se fofa e sólida. Por que esse processo é uma transformação química?",
            [
                "Porque o calor induz reações entre fermento, farinha e açúcares, gerando novas substâncias com sabor e textura irreversíveis.",
                "Porque a massa apenas perdeu água por evaporação sem sofrer alteração molecular.",
                "Porque os ingredientes foram apenas misturados mecanicamente sem intervenção do calor.",
                "Porque o bolo pode retornar espontaneamente ao estado de massa crua líquida ao esfriar.",
                "Porque as moléculas de farinha transformaram-se em cristais de gelo sob alta temperatura."
            ],
            "A",
            "O cozimento envolve desnaturação proteica, caramelização de açúcares e liberação de gases pelo fermento, constituindo uma transformação química irreversível."
        ),
        (
            "Ao pingar gotas de tintura de iodo sobre uma fatia de pão ou batata, a coloração marrom do reagente torna-se quase preta ou azul-escura. O que esse teste indica?",
            [
                "Uma reação química de complexação que revela a presença de amido no alimento.",
                "Que o pão foi contaminado por bactérias patogênicas que absorveram o iodo.",
                "A dissolução física pura do pão no líquido alcoólico do frasco de iodo.",
                "O congelamento imediato das moléculas de carboidrato na superfície da fatia.",
                "A queima do pão gerando cinzas de carvão puro pela alta temperatura do iodo."
            ],
            "A",
            "A viragem de cor para azul-escuro resulta da reação química em que moléculas de iodo alojam-se nas hélices da cadeia de amido presente no amiláceo."
        ),
        (
            "Se misturarmos duas soluções líquidas incolores e imediatamente surgir uma substância sólida que afunda no recipiente, como os químicos chamam esse sólido?",
            [
                "Precipitado insolúvel.",
                "Solvente volátil.",
                "Gás liquefeito.",
                "Catalisador gasoso.",
                "Plasma condutor."
            ],
            "A",
            "Precipitado é o termo técnico para o sólido insolúvel formado pela reação entre espécies dissolvidas que atinge o limite de solubilidade e se separa da fase líquida."
        ),
        (
            "Qual das opções abaixo apresenta um exemplo claro de reação química endotérmica que absorve calor das vizinhanças?",
            [
                "A ativação de uma bolsa térmica instantânea de primeiros socorros de nitrato de amônio que esfria o local machucado.",
                "A queima da chama de um fogão a gás natural aquecendo uma panela com sopa.",
                "A explosão de fogos de artifício iluminando o céu noturno em festas populares.",
                "A queima de carvão vegetal em brasa acesa em uma churrasqueira doméstica.",
                "O funcionamento de um motor automotivo que aquece o radiador do veículo."
            ],
            "A",
            "A dissolução reativa do nitrato de amônio na água absorve calor do meio circundante, reduzindo a temperatura externa bruscamente."
        ),
        (
            "Por que a formação de ferrugem em um portão de ferro exposto à umidade e ao ar é considerada uma reação química?",
            [
                "Porque o ferro metálico reage com o oxigênio e a água gerando óxido de ferro hidratado, uma substância completamente nova.",
                "Porque o portão apenas mudou de formato geométrico sob o impacto da chuva forte.",
                "Porque a água da chuva dissolveu o ferro transformando o portão em líquido incolor.",
                "Porque o ferro metálico derreteu pelo calor do Sol voltando ao estado original à noite.",
                "Porque o vento transportou poeira avermelhada que grudou no portão sem reagir."
            ],
            "A",
            "A oxidação do ferro metálico forma um novo composto com composição, coloração castanha e fragilidade mecânica distintas do metal puro."
        ),
        (
            "Em uma vela acesa, ocorrem tanto fenômenos físicos quanto químicos. Qual evento corresponde especificamente à transformação química?",
            [
                "A queima da parafina no pavio produzindo gás carbônico, água e liberando calor e luz.",
                "O derretimento da parafina sólida próxima à chama transformando-se em cera líquida.",
                "O escorrimento da cera líquida pela lateral da vela em direção à base.",
                "O endurecimento da parafina derretida ao atingir partes mais frias da vela.",
                "A deformação do formato do bastão de cera devido ao peso da gravidade."
            ],
            "A",
            "A combustão da parafina reagindo com o O2 atmosférico é a reação química; as mudanças de estado sólido-líquido da cera são fenômenos puramente físicos."
        ),
        (
            "Um estudante dissolve 10 gramas de sal de cozinha em 100 gramas de água pura. Qual é a massa final da solução resultante em um béquer?",
            [
                "Exatamente 110 gramas, comprovando a conservação da matéria na dissolução física.",
                "Menos de 100 gramas, pois o sal destrói a massa da água ao dissolver-se.",
                "Mais de 150 gramas, pois o sal cria matéria nova ao entrar em contato com o líquido.",
                "Exatamente 10 gramas, pois toda a água evapora instantaneamente no processo.",
                "Zero gramas, pois as duas substâncias se anulam mutuamente no sistema."
            ],
            "A",
            "A massa total é a soma algébrica das massas dos componentes ($100\\text{ g} + 10\\text{ g} = 110\\text{ g}$), preservando a massa total do sistema."
        ),
        (
            "Qual é a diferença essencial entre as bolhas de água fervendo em uma panela e as bolhas formadas ao jogar um comprimido efervescente na água?",
            [
                "As bolhas da fervura são de vapor d'água por mudança física, enquanto no comprimido as bolhas são de gás carbônico gerado por reação química.",
                "As bolhas da fervura resultam de uma reação nuclear, enquanto as do comprimido são bolhas de ar capturadas pelo vento.",
                "As bolhas da fervura resfriam a água, enquanto as do comprimido aquecem o copo a duzentos graus Celsius.",
                "Não existe nenhuma diferença, pois em ambos os casos ocorre exatamente a mesma reação de combustão da água.",
                "As bolhas da panela são sólidas e afundam, enquanto as do comprimido são de nitrogênio puro."
            ],
            "A",
            "A fervura é a vaporização da própria substância H2O provocada por aquecimento; a efervescência do comprimido é a formação química de um novo gás (CO2) em meio aquoso."
        ),
        (
            "A respiração celular que ocorre dentro das mitocôndrias de nossas células consome glicose e oxigênio para liberar energia. Esse processo biológico é:",
            [
                "Uma reação química vital que converte reagentes orgânicos em dióxido de carbono, água e energia celular.",
                "Um fenômeno estritamente físico similar à passagem do ar pelos pulmões.",
                "Uma mudança de estado físico que congela o sangue no interior dos tecidos.",
                "Um processo inerte no qual as moléculas de glicose não sofrem nenhuma modificação estrutural.",
                "Uma evaporação biológica em que os carboidratos se transformam em vapor dentro da boca."
            ],
            "A",
            "A respiração celular é um complexo conjunto de transformações químicas redox que degradam nutrientes para síntese de ATP liberando CO2 e H2O."
        ),
        (
            "Quando um frasco lacrado contendo reagentes químicos explode espontaneamente ao ser misturado, que evidência primária de reação química se manifesta de forma enérgica?",
            [
                "A produção abrupta de grandes volumes de gás acompanhada de forte expansão térmica e liberação de calor.",
                "A condensação maciça de todo o ar do ambiente que vira gelo instantaneamente.",
                "O aumento da força da gravidade que atrai objetos da mesa para o centro do frasco.",
                "A desintegração de todos os elétrons atômicos sem nenhuma pressão gasosa.",
                "A purificação do vidro do frasco que se transforma em diamante puro polido."
            ],
            "A",
            "Explosões químicas decorrem da geração ultrarrápida de gases em alta temperatura, provocando expansão volumétrica destrutiva e ondas de choque."
        ),
        (
            "Por que o apodrecimento de uma fruta deixada em uma fruteira é classificado como uma transformação química?",
            [
                "Porque microrganismos decompõem as moléculas orgânicas originais, gerando novas substâncias com odores desagradáveis e alteração de textura.",
                "Porque a fruta apenas mudou de posição física sob o peso do ar da cozinha.",
                "Porque as sementes da fruta sugaram toda a gravidade da casca sem formar novas moléculas.",
                "Porque a fruta apenas se resfriou virando gelo por processo puramente físico de congelamento.",
                "Porque a fruta pode voltar a ficar fresca e verde se for colocada de cabeça para baixo."
            ],
            "A",
            "A putrefação e decomposição são processos químicos mediados por enzimas e micróbios que degradam carboidratos e proteínas em aminas, ácidos e gases sulfurados."
        )
    ]

    intermediarias = [
        (
            "Considere a queima completa de um pedaço de carvão de 12 g na presença de 32 g de oxigênio em um reator fechado hermeticamente. De acordo com a Lei de Lavoisier, qual será a massa de dióxido de carbono obtida?",
            [
                "Exatamente 44 g de dióxido de carbono.",
                "Apenas 20 g, pois parte da massa se converte em calor que escapa da matéria.",
                "Mais de 60 g, pois a chama gera matéria espontânea durante a combustão.",
                "Apenas 12 g, pois o gás oxigênio não possui peso mensurável na balança.",
                "Zero gramas, pois todo o carvão se aniquila virando energia invisível."
            ],
            "A",
            "Pela Lei de Lavoisier: Massa dos reagentes = Massa dos produtos. Assim, 12 g de C + 32 g de O2 = 44 g de CO2 formado no sistema fechado."
        ),
        (
            "Se o mesmo experimento de queima do carvão for repetido em um prato aberto sobre a bancada, a balança registrará uma massa sólida final muito menor do que 12 g. Por que isso não viola a Lei de Lavoisier?",
            [
                "Porque o dióxido de carbono produzido é um gás que escapou livremente para a atmosfera, deixando de ser pesado na balança aberta.",
                "Porque a Lei de Lavoisier só se aplica a líquidos e nunca a compostos que queimam em fogo.",
                "Porque os átomos de carbono foram convertidos em calor e deixaram de existir no universo físico.",
                "Porque a gravidade do ar atmosférico empurrou a balança para cima falseando o resultado.",
                "Porque o oxigênio do ar absorveu a massa do carvão sem gerar nenhuma molécula nova."
            ],
            "A",
            "Em sistemas abertos, produtos voláteis ou gasosos dissipam-se no ambiente externo. A massa total do universo continua constante, mas o recipiente aberto perde matéria gasosa."
        ),
        (
            "Em um experimento clássico, mistura-se uma solução transparente de nitrato de chumbo com uma solução incolor de iodeto de potássio. Imediatamente surge um sólido amarelo-ouro brilhante. Esse fenômeno comprova que:",
            [
                "Ocorreu uma reação química com formação do precipitado insolúvel iodeto de chumbo e mudança evidente de cor.",
                "Ocorreu apenas a evaporação instantânea da água que deixou o corante de chumbo puro no fundo.",
                "Houve uma transformação física de congelamento das moléculas de potássio líquido em ouro.",
                "As duas substâncias se repeliram magneticamente sem quebrar nenhuma ligação química original.",
                "O vidro do frasco reagiu com o ar transformando-se em pó amarelo sob o calor da luz."
            ],
            "A",
            "A precipitação do iodeto de chumbo (PbI2, sólido insolúvel amarelo) a partir de duas soluções transparentes é uma comprovação inequívoca de reação química por precipitação."
        ),
        (
            "A queima do gás butano de um isqueiro produz dióxido de carbono gasoso e vapor de água. Em termos termoquímicos e de ligações químicas, por que essa reação libera calor para o ambiente?",
            [
                "Porque a energia liberada na formação das novas ligações nos produtos é superior à energia consumida na quebra das ligações dos reagentes.",
                "Porque as moléculas de butano se fundem com o nitrogênio do ar liberando calor de fusão física pura.",
                "Porque o oxigênio atmosférico se desintegra em partículas radioativas que aquecem a chama.",
                "Porque o gás queima apenas quando absorve frio extremo da atmosfera circundante.",
                "Porque a queima consome energia destruindo completamente os átomos participantes da reação."
            ],
            "A",
            "Em reações exotérmicas, o balanço de entalpia é negativo: a formação de fortes ligações C=O e O-H nos produtos libera mais energia do que a necessária para cindir as ligações C-H, C-C e O=O dos reagentes."
        ),
        (
            "Qual das opções a seguir descreve corretamente a atuação de um indicador ácido-base natural, como o extrato aquoso de repolho roxo?",
            [
                "Ele contém moléculas de antocianina que alteram sua estrutura química e sua cor de acordo com o pH da substância em que é adicionado.",
                "Ele apenas dissolve a sujeira do meio tornando qualquer líquido transparente como água filtrada.",
                "Ele congela o líquido ácido transformando o recipiente em um bloco de gelo avermelhado sólido.",
                "Ele atua como um combustível que entra em combustão ao tocar qualquer base líquida incolor.",
                "Ele absorve as moléculas de água transformando o suco de limão em pedra pura instantaneamente."
            ],
            "A",
            "As antocianinas sofrem rearranjos estruturais e protonação reversível em diferentes concentrações de íons H+, modificando sua absorção óptica e evidenciando a reação ácido-base."
        ),
        (
            "Durante a eletrólise da água, aplica-se corrente elétrica e recolhem-se os gases hidrogênio e oxigênio em tubos separados. Por que esse processo é uma transformação química e não uma simples evaporação?",
            [
                "Porque as ligações covalentes H-O das moléculas de água foram rompidas, originando novas substâncias elementares simples (H2 e O2).",
                "Porque a água apenas mudou de fase líquida para fase de vapor mantendo a fórmula H2O intacta.",
                "Porque a eletricidade apenas esquentou a panela até a água ferver como em um fogão comum.",
                "Porque o recipiente perdeu elétrons sem alterar a composição química da água líquida restante.",
                "Porque a eletrólise é um método de centrifugação física que separa os átomos por densidade mecânica."
            ],
            "A",
            "A eletrólise cinde quimicamente a molécula de H2O gerando substâncias inteiramente distintas com propriedades químicas e de combustibilidade novas (gás H2 e gás O2)."
        ),
        (
            "Ao colocar uma fita de cobre avermelhada em uma solução aquosa incolor de nitrato de prata, nota-se que a solução fica azulada e surgem cristais brilhantes de prata aderidos ao cobre. O que esse fenômeno demonstra?",
            [
                "Uma reação de oxirredução onde o cobre metálico doa elétrons aos íons de prata, oxidando-se e precipitando a prata metálica.",
                "Um fenômeno físico em que a prata apenas derreteu cobrindo o cobre por capilaridade térmica.",
                "A dissolução do vidro do tubo que liberou íons de chumbo pintando o cobre de cor de prata.",
                "Uma vaporização rápida em que o cobre virou gás azul empurrando o nitrato para fora do tubo.",
                "A aniquilação mútua dos elementos químicos que formaram um vácuo no interior do frasco."
            ],
            "A",
            "Trata-se de uma reação de simples troca (deslocamento): Cu(s) + 2 Ag+(aq) -> Cu2+(aq) [azul] + 2 Ag(s) [cristais prateados]."
        ),
        (
            "Uma barra de ferro de 56 g é deixada em ambiente aberto e úmido até enferrujar por completo, transformando-se em óxido de ferro hidratado. Ao pesar a barra enferrujada, a balança marca 80 g. Como se explica esse ganho de massa?",
            [
                "O ferro reagiu com oxigênio e água do ar atmosférico, cujas massas foram incorporadas à nova substância sólida pesada na balança.",
                "O ferro duplicou de peso espontaneamente violando o princípio universal de Lavoisier.",
                "A balança quebrou devido à atração gravitacional anormal provocada pela poeira da ferrugem.",
                "O ferro absorveu poeira radioativa pesada vinda do espaço cósmico que dobrou seu peso.",
                "A água da chuva perdeu sua densidade e se transformou em átomos pesados de chumbo sólido."
            ],
            "A",
            "A ferrugem é produto da combinação do ferro com o oxigênio e a água atmosféricos; os 24 g adicionais correspondem à massa do oxigênio e da água incorporados na formação do óxido."
        ),
        (
            "A digestão do amido pela enzima ptialina (amilase salivar) na cavidade bucal humana transforma macromoléculas em maltose. Esse evento é classificado como:",
            [
                "Uma transformação química enzimática de hidrólise que quebra ligações glicosídicas gerando açúcares menores.",
                "Um processo físico idêntico à mastigação mecânica realizada exclusivamente pelos dentes molares.",
                "Uma mudança de estado físico que congela o bolo alimentar antes da deglutição esofágica.",
                "Uma evaporação biológica em que os carboidratos se transformam em vapor dentro da boca.",
                "Uma combustão celular violenta com liberação de chamas e fumaça no esôfago superior."
            ],
            "A",
            "A digestão enzimática cinde ligações químicas de polímeros biológicos mediante hidrólise, configurando transformação química fundamental para a nutrição."
        ),
        (
            "Em uma aula prática, um aluno mistura cal virgem (óxido de cálcio, CaO) com água líquida em um frasco de vidro. O frasco esquenta tanto que a água entra em ebulição espontânea. O que ocorreu termoquimicamente?",
            [
                "Uma reação exotérmica violenta de hidratação do óxido formando hidróxido de cálcio com intensa liberação de calor.",
                "Uma reação endotérmica que resfriou o vidro forçando o frasco a absorver chamas do ar da sala.",
                "Uma simples dissolução física em que nenhuma ligação atômica foi formada ou quebrada.",
                "A desintegração física do cálcio que perdeu seus nêutrons por decaimento alfa instantâneo.",
                "A transformação da água em óleo inflamável que entrou em combustão sem presença de oxigênio."
            ],
            "A",
            "A reação CaO + H2O -> Ca(OH)2 é fortemente exotérmica (libera cerca de 65 kJ/mol), liberando energia suficiente para ferver o solvente."
        ),
        (
            "Por que os alimentos guardados dentro de uma geladeira demoram muito mais tempo para estragar do que quando deixados à temperatura ambiente?",
            [
                "Porque a baixa temperatura reduz a energia cinética das moléculas, diminuindo a velocidade das reações químicas e biológicas de decomposição.",
                "Porque a geladeira elimina todo o oxigênio do seu interior criando um vácuo perfeito de conservação.",
                "Porque o motor da geladeira emite radiações magnéticas que congelam os átomos de carbono para sempre.",
                "Porque o frio transforma todos os alimentos em pedras de minério inerte que não contêm água.",
                "Porque os microrganismos sofrem combustão espontânea instantânea ao entrarem em contato com o ar refrigerado."
            ],
            "A",
            "A velocidade de qualquer reação química depende da temperatura (teoria das colisões e equação de Arrhenius): temperaturas baixas reduzem colisões efetivas retardando o apodrecimento."
        ),
        (
            "O fenômeno da bioluminescência observado em vaga-lumes e certos peixes abissais decorre de:",
            [
                "Uma reação química de oxidação da molécula de luciferina catalisada pela enzima luciferase com emissão de luz fria.",
                "Um aquecimento corporal de mais de mil graus Celsius que faz o abdômen do inseto pegar fogo.",
                "Um reflexo puramente físico da luz solar armazenada nos ossos do animal durante o dia.",
                "A presença de pedras radioativas de urânio incrustadas na pele do animal marinho.",
                "A descarga elétrica contínua similar a um raio de tempestade preso no intestino do inseto."
            ],
            "A",
            "A bioluminescência é uma transformação bioquímica eficiente de oxidação da luciferina que converte quase 100% da energia química em luz sem perdas térmicas nocivas."
        ),
        (
            "A fotossíntese realizada pelas plantas verdes sob a luz do Sol converte água e gás carbônico em glicose e oxigênio. Do ponto de vista energético, esse processo é:",
            [
                "Endotérmico (ou endergônico), pois absorve a energia luminosa solar para sintetizar matéria orgânica rica em energia química.",
                "Exotérmico puro, pois as plantas aquecem a atmosfera da Terra queimando açúcares durante o dia.",
                "Um fenômeno estritamente físico similar à absorção de água por uma esponja sintética seca.",
                "Uma reação de queima de biomassa que consome oxigênio para extinguir a luz do Sol nas folhas.",
                "Um processo isotérmico inerte onde nenhuma ligação química entre carbono e oxigênio é alterada."
            ],
            "A",
            "A fotossíntese é o principal processo endergônico da biosfera: estoca energia solar nas ligações químicas da glicose a partir de moléculas de baixa energia (CO2 e H2O)."
        ),
        (
            "Quando adicionamos fermento biológico à massa de pão, por que a massa 'cresce' após descansar por uma hora em local aquecido?",
            [
                "Porque leveduras vivas realizam fermentação alcoólica, liberando gás dióxido de carbono que fica aprisionado nas redes elásticas de glúten da massa.",
                "Porque a farinha absorve oxigênio do ar e duplica de peso atômico por proliferação mineral.",
                "Porque a água da massa evapora em altas temperaturas empurrando a massa para os lados mecanicamente.",
                "Porque o fermento reage com o alumínio da bacia derretendo o metal em gás hidrogênio tóxico.",
                "Porque os grãos de amido quebram a gravidade da Terra flutuando para o alto espontaneamente."
            ],
            "A",
            "A fermentação converte açúcares em etanol e CO2 gasoso; o gás expande alvéolos dentro da rede proteica de glúten, aumentando o volume físico da massa."
        ),
        (
            "A água sanitária doméstica (solução de hipoclorito de sódio) tem o poder de descolorir manchas coloridas de tecidos. Como ela atua nesse processo?",
            [
                "Através de uma reação química de oxidação que destrói as duplas ligações conjugadas responsáveis pela absorção de cor do cromóforo da mancha.",
                "Através de uma raspagem mecânica microscópica que arranca as fibras do tecido por atrito térmico.",
                "Através de uma mudança de fase pura que congela o corante transformando-o em vidro incolor.",
                "Através da absorção física do corante para o interior do núcleo dos átomos de hidrogênio da água.",
                "Através da produção de calor extremo que queima o tecido transformando a mancha em cinzas secas."
            ],
            "A",
            "O hipoclorito é um agente oxidante enérgico: rompe ligações químicas em grupos cromóforos coloridos, convertendo-os em compostos incolores solúveis em água."
        ),
        (
            "Considere a reação entre magnésio metálico sólido e ácido clorídrico aquoso: Mg(s) + 2 HCl(aq) -> MgCl2(aq) + H2(g). Quais duas evidências macroscópicas distintas podem ser observadas simultaneamente nessa reação?",
            [
                "Efervescência vigorosa devido ao desprendimento de gás hidrogênio e aquecimento espontâneo do tubo por ser uma reação exotérmica.",
                "Emissão de luz verde fosforescente contínua e resfriamento do frasco para valores abaixo de zero.",
                "Solidificação de todo o líquido em uma pedra de magnésio pura e escurecimento do ar da sala.",
                "Desaparecimento do gás oxigênio do ambiente e congelamento do ácido nas paredes do tubo.",
                "Formação de um líquido vermelho brilhante que atrai ímãs e evaporação total sem resíduo."
            ],
            "A",
            "A reação de ataque ácido a metais alcalinoterrosos produz borbulhamento tumultuoso (H2 gasoso desprendendo-se) e forte liberação de calor (delta H < 0)."
        ),
        (
            "Em laboratório, queima-se uma vela fixada sobre uma cuba com água e cobre-se a vela com um copo emborcado. Após alguns segundos, a chama se apaga e o nível de água sobe dentro do copo. Por que a chama se extingue?",
            [
                "Porque o gás oxigênio disponível no volume fechado do copo foi consumido pela reação de combustão da parafina.",
                "Porque a água líquida da cuba subiu por teletransporte químico apagando a chama por afogamento.",
                "Porque a queima gerou um vácuo absoluto que destruiu a gravidade no interior do recipiente de vidro.",
                "Porque o pavio da vela cansou-se mecanicamente e recolheu-se para o interior do bloco de cera.",
                "Porque o dióxido de carbono reagiu com o vidro do copo transformando a chama em eletricidade."
            ],
            "A",
            "A combustão é mantida pelo oxigênio (comburente). Ao esgotar o O2 presente no ar confinado do copo, a reação química cessa por falta de reagente essencial."
        ),
        (
            "A formação de estalagmites e estalactites no teto e chão de cavernas calcárias resulta da seguinte reação: Ca(HCO3)2(aq) -> CaCO3(s) + CO2(g) + H2O(l). Que tipo de processo químico ocorre nesse ambiente?",
            [
                "Uma reação de decomposição em que o bicarbonato solúvel perde gás carbônico e precipita o carbonato de cálcio sólido insolúvel.",
                "Uma fusão vulcânica de rochas que derretem pelo calor extremo do centro do planeta Terra.",
                "Um fenômeno estritamente físico de congelamento de estalagmites de gelo seco no teto da caverna.",
                "Uma reação de combustão de calcário com liberação de labaredas subterrâneas de gás metano.",
                "Uma sublimação pura do chumbo dissolvido que se condensa em formato de agulhas minerais."
            ],
            "A",
            "A perda lenta de CO2 para o ar da caverna desloca o equilíbrio químico, precipitando o CaCO3 insolúvel que forma as monumentais estruturas geológicas."
        ),
        (
            "Um prego de ferro foi colocado em um tubo de ensaio contendo água fervida e selado com uma camada de óleo por cima. Após semanas, o prego não enferrujou. Por que a ferrugem não se formou?",
            [
                "Porque a fervura expulsou o oxigênio dissolvido da água e o óleo impediu a entrada de novo ar, demonstrando que a oxidação exige oxigênio e água simultaneamente.",
                "Porque o óleo dissolveu o ferro do prego transformando-o em um metal nobre imune a qualquer alteração.",
                "Porque a água quente destrói para sempre a capacidade do ferro de conduzir eletricidade atômica.",
                "Porque o prego absorveu nitrogênio do vidro que criou uma couraça impenetrável contra a água.",
                "Porque sem a presença de luz solar direta nenhum metal consegue realizar reações no universo."
            ],
            "A",
            "A corrosão eletroquímica do ferro depende estritamente do oxigênio atmosférico (receptor de elétrons) em meio aquoso; isolando-se o O2, a oxidação é impedida."
        ),
        (
            "Ao queimar açúcar de mesa (sacarose, C12H22O11) em uma colher de metal sobre a chama, o açúcar primeiro derrete, depois escurece virando caramelo e por fim queima virando uma crosta preta e fumaça com odor característico. As etapas desse experimento representam:",
            [
                "Primeiro um fenômeno físico (fusão do açúcar) seguido por sucessivas transformações químicas (decomposição térmica, caramelização e combustão).",
                "Exclusivamente fenômenos físicos reversíveis de mudança de estado que retornam ao açúcar branco ao esfriar.",
                "Exclusivamente reações nucleares de fissão dos átomos de carbono pela chama do fogão a gás.",
                "Uma dissolução do açúcar na própria colher metálica formando uma liga de ferro com sacarose pura.",
                "Uma purificação do açúcar que remove as impurezas deixando o adoçante cem por cento cristalino."
            ],
            "A",
            "A fusão inicial é uma mudança de estado físico reversível; o escurecimento subsequente e a carbonização são reações químicas irreversíveis que rompem as moléculas de açúcar formando carvão e vapor."
        )
    ]

    dificeis = [
        (
            r"Em um calorímetro de bomba hermeticamente selado de capacidade calorífica desprezível, realiza-se a queima completa de 1,60 g de gás metano ($\text{CH}_4$, massa molar $16\text{ g/mol}$) com excesso de gás oxigênio ($\text{O}_2$), de acordo com a equação termoquímica: $\text{CH}_4(g) + 2\,\text{O}_2(g) \longrightarrow \text{CO}_2(g) + 2\,\text{H}_2\text{O}(l)$, cuja entalpia padrão de combustão é $\Delta H^\circ = -890\text{ kJ/mol}$. A energia térmica liberada na reação é transferida integralmente para 1.000 g de água líquida pura contida no calorímetro (calor específico da água: $c = 4{,}18\text{ J}/(\text{g}\cdot^\circ\text{C})$). Calcule a quantidade de matéria (em mols) de metano queimado, a energia térmica total liberada pela reação (em Joules) e a elevação de temperatura ($\Delta T$) sofrida pela massa de água.",
            [
                r"Queimou-se 0,10 mol de metano liberando 89.000 Joules (89 kJ) de energia térmica; a elevação de temperatura da água foi de aproximadamente 21,3 graus Celsius.",
                "Queimou-se 1,6 mol de metano liberando 890 Joules; a água elevou sua temperatura em 100 graus Celsius instantaneamente.",
                "Queimou-se 0,01 mol de metano absorvendo 89.000 Joules de calor; a água congelou a zero graus Celsius.",
                "Queimou-se 10 mols de metano gerando 8,9 Joules; a elevação térmica foi de apenas 0,02 graus Celsius.",
                "Queimou-se 0,5 mol de metano sem liberação de energia de acordo com a conservação termodinâmica de Lavoisier."
            ],
            "A",
            r"Cálculo estequiométrico e energético da combustão: A quantidade de matéria de metano queimado é calculada por: $n = \frac{m}{M} = \frac{1{,}60\text{ g}}{16{,}0\text{ g/mol}} = 0{,}10\text{ mol de CH}_4$. Como a entalpia de combustão molar é $\Delta H^\circ = -890\text{ kJ/mol}$, a quantidade total de calor liberado para a água pelo sistema reagente é: $Q = n \cdot |\Delta H^\circ| = 0{,}10\text{ mol} \times 890\text{ kJ/mol} = 89{,}0\text{ kJ} = 89.000\text{ Joules}$.",
            r"Aplicação da calorimetria e variação térmica da água: Pela equação fundamental da calorimetria: $Q = m_{\text{água}} \cdot c \cdot \Delta T$. Substituindo os valores conhecidos ($Q = 89.000\text{ J}$, $m_{\text{água}} = 1.000\text{ g}$ e $c = 4{,}18\text{ J}/(\text{g}\cdot^\circ\text{C})$): $89.000 = (1.000) \times (4{,}18) \times \Delta T \implies 89.000 = 4.180 \cdot \Delta T \implies \Delta T = \frac{89.000}{4.180} \approx 21{,}29^\circ\text{C} \approx 21{,}3^\circ\text{C}$. A água aquece em $21{,}3^\circ\text{C}$ comprovando experimentalmente que a combustão de hidrocarbonetos é fortemente exotérmica."
        ),
        (
            r"Um recipiente rígido indeformável e hermeticamente fechado de volume $10{,}0\text{ L}$ contém inicialmente $0{,}40\text{ mol}$ de gás monóxido de carbono ($\text{CO}$) e $0{,}20\text{ mol}$ de gás oxigênio ($\text{O}_2$) a $300\text{ K}$. Uma faísca elétrica induz a reação completa de combustão: $2\,\text{CO}(g) + \text{O}_2(g) \longrightarrow 2\,\text{CO}_2(g)$. Sabendo que toda a mistura reage estequiometricamente formando $\text{CO}_2$ gasoso e que o calor liberado eleva a temperatura interna do reator para $600\text{ K}$, determine a pressão inicial ($P_1$) e a pressão final ($P_2$) no interior do recipiente rígido (adotando $R = 0{,}082\text{ atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$).",
            [
                r"A pressão inicial era de 1,476 atm e a pressão final estabilizou em 1,968 atm, pois a contração molar gasosa de 3 para 2 mols foi compensada pela duplicação da temperatura absoluta.",
                "A pressão inicial era de 10,0 atm e a pressão final caiu para zero atm porque todo o gás virou líquido no fundo.",
                "A pressão inicial era de 0,50 atm e a pressão final aumentou para 20,0 atm devido ao consumo do oxigênio atmosférico.",
                "A pressão inicial e a final são rigorosamente idênticas a 1,00 atm porque o volume do frasco rígido não se alterou.",
                "A pressão final explodiu para 100 atm inviabilizando o equilíbrio físico de gases no recipiente indeformável."
            ],
            "A",
            r"Cálculo da pressão inicial e da estequiometria reacional: No estado inicial: $n_1 = n_{\text{CO}} + n_{\text{O}_2} = 0{,}40 + 0{,}20 = 0{,}60\text{ mol}$ de gases a $T_1 = 300\text{ K}$ em $V = 10{,}0\text{ L}$. Pela equação dos gases ideais: $P_1 = \frac{n_1 R T_1}{V} = \frac{0{,}60 \times 0{,}082 \times 300}{10{,}0} = \frac{14{,}76}{10{,}0} = 1{,}476\text{ atm}$. Pela estequiometria ($2\,\text{CO} + 1\,\text{O}_2 \to 2\,\text{CO}_2$), $0{,}40\text{ mol}$ de $\text{CO}$ reagem exatamente com $0{,}20\text{ mol}$ de $\text{O}_2$, formando $n_2 = 0{,}40\text{ mol}$ de $\text{CO}_2(g)$ puro.",
            r"Cálculo da pressão final com elevação térmica: No estado final, o número de mols de gás diminuiu de $0{,}60$ para $0{,}40\text{ mol}$ (contração molar de volume), porém a temperatura dobrou para $T_2 = 600\text{ K}$. Calculando a pressão final no mesmo volume de $10{,}0\text{ L}$: $P_2 = \frac{n_2 R T_2}{V} = \frac{0{,}40 \times 0{,}082 \times 600}{10{,}0} = \frac{19{,}68}{10{,}0} = 1{,}968\text{ atm}$. A pressão final é superior à inicial porque o efeito da expansão térmica superou o efeito da contração na quantidade de moléculas gasosas."
        ),
        (
            r"Em uma bancada de química, investiga-se a velocidade da reação entre grânulos de mármore (carbonato de cálcio, $\text{CaCO}_3$) e solução de ácido clorídrico: $\text{CaCO}_3(s) + 2\,\text{HCl}(aq) \longrightarrow \text{CaCl}_2(aq) + \text{H}_2\text{O}(l) + \text{CO}_2(g)\uparrow$. No Experimento I, utiliza-se uma pedra maciça de mármore de $10{,}0\text{ g}$. No Experimento II, utilizam-se os mesmos $10{,}0\text{ g}$ de mármore finamente triturados em pó impalpável. Mantendo idênticas as concentrações de ácido, volumes e temperaturas, por que o Experimento II completa a liberação de todo o $\text{CO}_2$ em apenas 40 segundos, enquanto o Experimento I leva 15 minutos?",
            [
                r"A trituração em pó fragmenta a matéria aumentando exponencialmente a área de superfície de contato exposta aos choques efetivos das moléculas de ácido, elevando drasticamente a frequência de colisões favoráveis e a velocidade da transformação química.",
                "O pó de mármore adquire mais elétrons da bancada transformando-se em um elemento radioativo ultrarreativo.",
                "A pedra maciça resfria o ácido clorídrico até o ponto de congelamento paralisando as moléculas no tubo.",
                "O ácido clorídrico atua como um fenômeno físico que apenas dissolve pedras quando o calcário é moído.",
                "A Lei de Lavoisier proíbe reações químicas em pedras maciças permitindo apenas reações em suspensões finas."
            ],
            "A",
            r"A teoria cinética das colisões e a área superficial de sólidos: Para que uma transformação química ocorra em sistemas heterogêneos sólido-líquido, os íons hidrônio ($\text{H}_3\text{O}^+$) do ácido clorídrico precisam colidir fisicamente com a superfície do cristal de $\text{CaCO}_3$. Em um bloco maciço de mármore de $10\text{ g}$, mais de $95\%$ dos átomos de cálcio e carbonato encontram-se 'enterrados' no núcleo da rocha, completamente inacessíveis ao solvente e ao reagente ácido.",
            r"Cálculo geométrico e cinético da pulverização: Ao triturar a pedra em milhões de micropartículas esféricas de pó, a área superficial total exposta de contato multiplica-se por centenas de vezes para a mesmíssima massa de $10\text{ g}$. Com uma área interfacial monumental, a frequência de colisões moleculares efetivas com energia superior à Energia de Ativação ($E_a$) dispara por unidade de tempo, acelerando a velocidade reacional em mais de vinte vezes sem alterar a estequiometria ou a quantidade final de $\text{CO}_2$ sintetizado."
        ),
        (
            r"A Lei da Conservação da Massa de Lavoisier e a Lei das Proporções Definidas de Proust regem as relações ponderais em reações químicas. Considere a síntese da ferrugem simples: $4\,\text{Fe}(s) + 3\,\text{O}_2(g) \longrightarrow 2\,\text{Fe}_2\text{O}_3(s)$. Sabe-se experimentalmente que exatos $112\text{ g}$ de ferro metálico puro reagem completamente com $48\text{ g}$ de gás oxigênio puro formando $160\text{ g}$ de óxido de ferro (III). Se um estudante colocar $140\text{ g}$ de ferro metálico em contato com apenas $48\text{ g}$ de oxigênio em um vaso selado, qual será a massa de óxido de ferro (III) produzida e qual será a massa do reagente em excesso que restará sem reagir?",
            [
                r"Serão produzidos exatamente 160 g de óxido de ferro (III), restando 28 g de ferro metálico em excesso como reagente excedente, pois o oxigênio é o reagente limitante da reação.",
                "Serão produzidos 188 g de óxido de ferro (III) sem deixar nenhum reagente sobrando na câmara.",
                "Serão produzidos apenas 48 g de óxido de ferro (III) porque o ferro destrói a massa do oxigênio presente.",
                "Serão produzidos 300 g de óxido de ferro (III) gerando matéria nova a partir do calor da ferrugem.",
                "Nenhuma quantidade de óxido será formada porque reações de ferrugem exigem quantidades rigorosamente infinitas de oxigênio."
            ],
            "A",
            r"Identificação do reagente limitante pela Lei de Proust: Pela proporção fixa estabelecida pela equação e dados empíricos: a razão estequiométrica em massa de ferro para oxigênio é $\frac{m_{\text{Fe}}}{m_{\text{O}_2}} = \frac{112\text{ g}}{48\text{ g}} \approx 2{,}333$. Como dispomos de apenas $48\text{ g}$ de $\text{O}_2$, todo esse oxigênio consumirá impreterivelmente exatos $112\text{ g}$ de ferro. O oxigênio atua como *reagente limitante* (esgota-se primeiro e dita o rendimento máximo da reação).",
            r"Determinação da massa de produto e excesso por Lavoisier: Aplicando a conservação de massa aos reagentes consumidos: $112\text{ g de Fe consumido} + 48\text{ g de O}_2 = 160\text{ g de Fe}_2\text{O}_3$ formado. A massa de ferro restante em excesso é calculada pela diferença entre o ferro inicial e o ferro que efetivamente reagiu: $m_{\text{excesso}} = 140\text{ g} - 112\text{ g} = 28\text{ g de ferro metálico puro}$. A massa total do sistema permanece inalterada ($160\text{ g de produto} + 28\text{ g de ferro residual} = 188\text{ g} = 140\text{ g} + 48\text{ g}$ iniciais)."
        ),
        (
            r"Em um estudo de equilíbrio químico aquoso, adiciona-se gota a gota uma solução de hidróxido de sódio ($\text{NaOH}$) a um tubo contendo uma solução incolor de sulfato de cobre ($\text{CuSO}_4$). Inicialmente surge um precipitado gelatinoso azul-claro de hidróxido de cobre: $\text{Cu}^{2+}(aq) + 2\,\text{OH}^-(aq) \longrightarrow \text{Cu(OH)}_2(s)\downarrow$. Em seguida, aquece-se o tubo de ensaio em bico de Bunsen até a fervura branda. O precipitado azul-claro transforma-se rapidamente em um pó preto denso de óxido cúprico ($\text{CuO}$): $\text{Cu(OH)}_2(s) \xrightarrow{\Delta} \text{CuO}(s) + \text{H}_2\text{O}(l)$. Como esses dois passos reacionais consecutivos devem ser classificados quimicamente?",
            [
                r"O primeiro passo é uma reação de dupla troca com formação de precipitado insolúvel; o segundo passo é uma reação de decomposição térmica (pirólise) com mudança evidente de cor de azul para preto.",
                "Ambos os passos são fenômenos físicos reversíveis de dissolução de corantes industriais.",
                "O primeiro passo é uma combustão orgânica e o segundo é uma eletrólise com quebra atômica de oxigênio.",
                "O primeiro passo é uma evaporação da água e o segundo é uma fusão do cobre metálico em ouro preto.",
                "Nenhum dos passos envolve transformação química pois o cobre permanece na forma de íons livres inalterados."
            ],
            "A",
            r"Análise do primeiro passo reacional de precipitação: A mistura dos eletrólitos solúveis $\text{CuSO}_4$ e $\text{NaOH}$ em água promove o encontro dos cátions $\text{Cu}^{2+}$ com ânions $\text{OH}^-$. O produto formado, hidróxido de cobre (II) [$\text{Cu(OH)}_2$], possui produto de solubilidade extremamente baixo ($K_{ps} \approx 2{,}2 \times 10^{-20}$), insolubilizando-se e manifestando a evidência clássica de precipitação com turvação e aspecto coloidal azul.",
            r"Análise do segundo passo de decomposição por termólise: Ao fornecer energia térmica ($\Delta$) à suspensão aquosa, as moléculas sólidas de hidróxido de cobre (II) desidratam-se internamente: as ligações $\text{Cu}-\text{OH}$ sofrem rearranjo eliminando uma molécula de água líquida e originando óxido cúprico sólido ($\text{CuO}$). Como o $\text{CuO}$ absorve todos os comprimentos de onda da luz visível, o sólido exibe cor negra opaca, atestando uma reação química de decomposição térmica com viragem radical de coloração."
        ),
        (
            r"A queima de fogos de artifício em celebrações de Ano Novo encanta o público com cores espetaculares: vermelho vívido, verde brilhante, amarelo dourado e azul celeste. Do ponto de vista da física quântica e da química de reações de combustão pirotécnica, qual é o mecanismo atômico exato que dá origem a essas cores diferenciadas no céu?",
            [
                r"A reação exotérmica de combustão da pólvora aquece sais inorgânicos específicos excitando elétrons para níveis de energia superiores; ao retornarem espontaneamente para orbitais de menor energia, os elétrons emitem fótons com comprimentos de onda característicos de cada elemento químico.",
                "A explosão quebra os núcleos dos átomos de oxigênio liberando feixes de luz solar armazenada no interior dos prótons.",
                "A cor depende unicamente da velocidade com que o foguete sobe em relação à força magnética da Terra.",
                "Os fogos contêm lanternas de LED miniaturizadas que se acendem quando a fita de pólvora queima.",
                "A fumaça preta da queima reflete o calor das nuvens transformando o céu em um prisma óptico puramente mecânico."
            ],
            "A",
            r"Termoquímica pirotécnica e excitação eletrônica: A combustão vigorosa e confinada da pólvora (mistura de nitrato de potássio, enxofre e carvão) atinge temperaturas superiores a $1.500^\circ\text{C}$ em frações de segundo. Essa gigantesca liberação de energia térmica colide com os átomos dos sais metálicos misturados à carga (como cloreto de estrôncio para o vermelho, cloreto de bário para o verde, sódio para o amarelo e sais de cobre para o azul), promovendo elétrons para níveis de energia quânticos mais distantes do núcleo.",
            r"O modelo de Bohr e a emissão eletromagnética de fótons: Os elétrons excitados encontram-se em um estado termodinamicamente instável e decaem espontaneamente de volta aos seus estados fundamentais em intervalos de nanosegundos. Pela equação de Planck-Einstein: $\Delta E = h \cdot \nu = \frac{h \cdot c}{\lambda}$, a energia precisa da diferença entre os dois níveis quânticos é emitida na forma de um fóton de luz com frequência $\nu$ e comprimento de onda $\lambda$ específicos, projetando linhas de emissão características no espectro visível que dão cor à evidência luminosa da reação."
        ),
        (
            r"Um frasco aberto contendo $100{,}0\text{ g}$ de solução de ácido clorídrico ($\text{HCl}$) a $5\%$ é posicionado sobre uma balança de alta sensibilidade. Em seguida, adicionam-se $5{,}00\text{ g}$ de bicarbonato de sódio sólido ($\text{NaHCO}_3$). A balança marca inicialmente $105{,}00\text{ g}$. Ocorre intensa efervescência de $\text{CO}_2$ e, após o término completo das bolhas, a leitura da balança estabiliza-se em exatamente $102{,}38\text{ g}$. Considerando a conservação da massa, calcule a massa de gás carbônico que escapou para a atmosfera e determine a massa de bicarbonato que efetivamente reagiu (adotando as massas molares: $\text{NaHCO}_3 = 84\text{ g/mol}$ e $\text{CO}_2 = 44\text{ g/mol}$).",
            [
                r"Escaparam 2,62 g de CO2 gasoso; e a massa de bicarbonato que reagiu foi de exatamente 5,00 g (todo o reagente consumido, com rendimento estequiométrico de 100%).",
                "Escaparam 10,0 g de CO2 e apenas 1,00 g de bicarbonato reagiu, acumulando resíduo insolúvel no fundo.",
                "Não houve escape de gás algum; a diminuição de peso decorreu da destruição de elétrons pela acidez do meio.",
                "Escaparam 5,00 g de vapor de ácido e nenhum dióxido de carbono foi gerado na efervescência.",
                "A perda de massa de 2,62 g violou a Lei de Lavoisier demonstrando que reações de efervescência aniquilam matéria."
            ],
            "A",
            r"Determinação da massa de gás efluente por balanço material: A perda de leitura na balança em um frasco aberto decorre exclusivamente da massa de produtos que deixam a fase líquida sob a forma de gás volátil. Aplicando o balanço de massa: $m_{\text{gás escapado}} = m_{\text{inicial total}} - m_{\text{final}} = 105{,}00\text{ g} - 102{,}38\text{ g} = 2{,}62\text{ g de CO}_2$ desprendido no ar ambiente.",
            r"Verificação estequiométrica da quantidade de bicarbonato: A equação reacional balanceada é: $\text{NaHCO}_3(s) + \text{HCl}(aq) \to \text{NaCl}(aq) + \text{H}_2\text{O}(l) + \text{CO}_2(g)\uparrow$. A estequiometria molar é de $1 : 1$. A quantidade de matéria de $\text{CO}_2$ formado é: $n_{\text{CO}_2} = \frac{2{,}62\text{ g}}{44{,}0\text{ g/mol}} \approx 0{,}05954\text{ mol}$. Como a proporção com o bicarbonato é $1 : 1$, a quantidade de $\text{NaHCO}_3$ consumido é também $0{,}05954\text{ mol}$. Multiplicando pela massa molar do sal: $m_{\text{NaHCO}_3} = 0{,}05954\text{ mol} \times 84{,}0\text{ g/mol} \approx 5{,}00\text{ g}$. Todo o bicarbonato de sódio adicionado reagiu completamente, confirmando com rigor analítico a Lei da Conservação da Massa."
        ),
        (
            r"O escurecimento de frutas cortadas como maçãs, peras e bananas decorre da atividade da enzima polifenoloxidase (PPO), que catalisa a oxidação de compostos fenólicos na presença do oxigênio atmosférico gerando orto-quinonas, as quais polimerizam espontaneamente formando pigmentos escuros de melanina: $\text{Compostos Fenólicos} + \text{O}_2 \xrightarrow{\text{PPO}} \text{Orto-quinonas} \longrightarrow \text{Melaninas (escurecimento)}$. Para impedir esse fenômeno em saladas de frutas, cozinheiros costumam espremer suco de limão fresco sobre as fatias. Qual é a dupla justificativa bioquímica e termodinâmica que torna o suco de limão um agente inibidor tão eficaz?",
            [
                r"O ácido cítrico reduz drasticamente o pH do meio desidratando e desnaturando a enzima polifenoloxidase fora de sua faixa ótima de atividade, enquanto o ácido ascórbico (vitamina C) atua como antioxidante preferencial, reduzindo as quinonas de volta a fenóis incolores antes de polimerizarem.",
                "O suco de limão cria uma película física impenetrável de óleo que impede que a gravidade encoste na fruta.",
                "O limão aquece a maçã a mais de oitenta graus Celsius cozinhando a polpa e destruindo os carboidratos.",
                "O ácido do limão é uma base forte que transforma as moléculas de água da maçã em cristais de sal de cozinha.",
                "O limão atua exclusivamente congelando a polpa da fruta por processo mecânico de abaixamento térmico."
            ],
            "A",
            r"Mecanismo cinético de inibição por pH e desnaturação enzimática: A polifenoloxidase é uma proteína globular cujo sítio catalítico depende de íons cobre binucleares ($\text{Cu}^{2+}$) coordenados a resíduos de histidina. Essa enzima opera com velocidade máxima em pH neutro a ligeiramente ácido ($6{,}0 \text{ a } 7{,}0$). O suco de limão fresco é rico em ácido cítrico ($\text{C}_6\text{H}_8\text{O}_7$), que despenca o pH da superfície do fruto para valores entre $2{,}0$ e $2{,}5$. Essa acidez extrema altera o estado de protonação dos aminoácidos essenciais, desestabilizando as pontes de hidrogênio e provocando a desnaturação conformacional irreversível da PPO.",
            r"Ação antioxidante de oxirredução competitiva do ácido ascórbico: O limão contém alta concentração de ácido ascórbico ($\text{C}_6\text{H}_8\text{O}_6$, Vitamina C), que possui potencial padrão de redução inferior ao das quinonas intermediárias. O ácido ascórbico atua como agente redutor de sacrifício: ele consome o oxigênio livre dissolvido e, caso alguma quinona venha a ser formada pela PPO, a vitamina C transfere elétrons instantaneamente de volta para ela, regenerando o composto difenólico original incolor e oxidando-se a ácido desidroascórbico. A reação de polimerização que formaria a melanina escura é completamente bloqueada."
        ),
        (
            r"A decomposição catalítica da água oxigenada (peróxido de hidrogênio, $\text{H}_2\text{O}_2$) na presença de dióxido de manganês sólido ($\text{MnO}_2$) processa-se velozmente: $2\,\text{H}_2\text{O}_2(aq) \xrightarrow{\text{MnO}_2} 2\,\text{H}_2\text{O}(l) + \text{O}_2(g)\uparrow$. Sabendo que o $\text{MnO}_2$ atua estritamente como um catalisador inorgânico heterogêneo, qual é o seu papel cinético na barreira de Energia de Ativação ($E_a$) e o que acontece com a massa de $\text{MnO}_2$ pesada na balança antes e após o término da reação?",
            [
                r"O catalisador fornece um caminho mecanístico alternativo com menor Energia de Ativação aumentando a velocidade da reação, sendo recuperado quimicamente intacto com exatamente a mesma massa original ao final do processo.",
                "O catalisador consome sua própria massa para gerar gás oxigênio desaparecendo totalmente do sistema.",
                "O catalisador altera a entalpia global da reação tornando um processo endotérmico em exotérmico.",
                "O catalisador duplica de massa ao absorver átomos de hidrogênio da água oxigenada por fissão nuclear.",
                "O catalisador desacelera a formação de produtos impedindo que a água oxigenada atinja o estado de equilíbrio."
            ],
            "A",
            r"Ação catalítica sobre a Energia de Ativação ($E_a$): A reação espontânea de decomposição do $\text{H}_2\text{O}_2$ em água e oxigênio é termodinamicamente favorável ($\Delta G < 0$), porém ocorre de forma imperceptivelmente lenta à temperatura ambiente devido à elevada barreira energética de cisão da ligação peróxido ($\text{O}-\text{O}$). As partículas sólidas de $\text{MnO}_2$ oferecem sítios ativos superficiais onde as moléculas de $\text{H}_2\text{O}_2$ adsorvem-se quimicamente, enfraquecendo as ligações e diminuindo a Energia de Ativação global ($E_a$).",
            r"Invariabilidade de massa e identidade de catalisadores: Por definição termodinâmica e cinética rigorosa, os catalisadores participam dos complexos ativados intermediários, mas são regenerados integralmente no último passo elementar da cadeia reacional. Portanto, se filtrarmos a suspensão ao final da efervescência tumultuosa, lavarmos os cristais escuros de $\text{MnO}_2$ e os secarmos em estufa, a balança registrará com precisão analítica exatamente a mesma massa adicionada inicialmente, comprovando que catalisadores não são reagentes consumidos nem produtos da transformação."
        ),
        (
            r"Considere a reação reversível de síntese industrial da amônia desenvolvida por Fritz Haber e Carl Bosch: $\text{N}_2(g) + 3\,\text{H}_2(g) \rightleftharpoons 2\,\text{NH}_3(g)$, cujo processo direto é exotérmico ($\Delta H^\circ = -92\text{ kJ/mol}$). De acordo com o Princípio de Le Chatelier, quais alterações de temperatura e pressão hidrostática aplicada favorecem o deslocamento do equilíbrio químico no sentido da formação de maior rendimento molar do produto amônia?",
            [
                r"Abaixamento de temperatura (favorecendo o sentido exotérmico) e elevação acentuada de pressão mecânica (favorecendo o lado de menor volume molar gasoso).",
                "Aumento simultâneo de temperatura extrema e diminuição de pressão para valores de vácuo quase absoluto.",
                "Manutenção da temperatura em mil graus Celsius e eliminação completa do gás nitrogênio dos reagentes.",
                "Aplicação de baixíssima pressão com resfriamento abaixo do zero absoluto sem uso de vasos de pressão.",
                "A alteração de pressão e temperatura não afeta a síntese da amônia pois gases não respondem a perturbações físicas."
            ],
            "A",
            r"Perturbação térmica e Princípio de Le Chatelier: A síntese da amônia a partir de seus elementos constituintes libera calor ($\Delta H < 0$). De acordo com Le Chatelier, ao resfriar o sistema (abaixar a temperatura), o equilíbrio busca compensar a retirada de energia térmica deslocando-se no sentido da reação direta (exotérmica), o que favorece termodinamicamente a formação de $\text{NH}_3$. Contudo, na indústria opera-se em temperatura intermediária ($\sim 450^\circ\text{C}$) com catalisador de ferro para assegurar que a velocidade cinética não se torne excessivamente lenta.",
            r"Perturbação volumétrica e barométrica: Analisando o número de mols de gás nos dois membros da equação estequiométrica: nos reagentes temos $1\text{ mol de N}_2 + 3\text{ mols de H}_2 = 4\text{ mols de gás}$; nos produtos temos apenas $2\text{ mols de gás NH}_3$. Pela hipótese de Avogadro, $4\text{ volumes}$ de gás convertem-se em apenas $2\text{ volumes}$ de gás. Ao elevar drasticamente a pressão mecânica de confinamento (valores industriais entre $150\text{ e } 250\text{ atmosferas}$), o sistema alivia a tensão externa comprimindo-se em direção ao lado que ocupa menor volume gasoso, deslocando o equilíbrio vigorosamente para a direita e maximizando a produção de amônia."
        ),
        (
            r"Em um calorímetro adiabático selado, misturam-se $50{,}0\text{ mL}$ de solução aquosa de ácido clorídrico ($\text{HCl}$) $1{,}0\text{ mol/L}$ com $50{,}0\text{ mL}$ de solução aquosa de hidróxido de sódio ($\text{NaOH}$) $1{,}0\text{ mol/L}$, ambos inicialmente a $22{,}0^\circ\text{C}$. Ocorre a reação de neutralização: $\text{H}^+(aq) + \text{OH}^-(aq) \longrightarrow \text{H}_2\text{O}(l)$, cuja entalpia molar de neutralização é $\Delta H_{\text{neut}}^\circ = -57{,}3\text{ kJ/mol}$. Adotando a densidade da solução final como $1{,}00\text{ g/mL}$ (massa total $100\text{ g}$) e calor específico $c = 4{,}18\text{ J}/(\text{g}\cdot^\circ\text{C})$, qual é a temperatura máxima atingida pela mistura líquida no interior do frasco?",
            [
                r"A temperatura final atinge aproximadamente 28,9 graus Celsius, registrando uma elevação térmica de cerca de 6,9 graus Celsius decorrente do calor de neutralização liberado.",
                "A temperatura final atinge cem graus Celsius fervendo todo o líquido em vapor instantâneo.",
                "A temperatura cai para zero grau Celsius congelando o sal formado no fundo do calorímetro.",
                "A temperatura final permanece em 22,0 graus Celsius porque reações de neutralização são rigorosamente atérmicas.",
                "A temperatura dispara para mais de quinhentos graus Celsius derretendo a parede plástica do frasco adiabático."
            ],
            "A",
            r"Cálculo estequiométrico da quantidade de calor liberado: A quantidade de matéria de íons reagentes é dada por: $n = C \cdot V = 1{,}0\text{ mol/L} \times 0{,}050\text{ L} = 0{,}050\text{ mol de H}^+$ e $0{,}050\text{ mol de OH}^-$. Como a neutralização forma $0{,}050\text{ mol de H}_2\text{O}$ e a entalpia é de $-57{,}3\text{ kJ/mol}$, o calor total desprendido na reação é: $Q = n \cdot |\Delta H^\circ| = 0{,}050\text{ mol} \times 57.300\text{ J/mol} = 2.865\text{ Joules}$.",
            r"Cálculo da elevação térmica da massa líquida: O calor liberado é absorvido pelos $100\text{ g}$ de solução aquosa ($m = 100{,}0\text{ g}$). Pela equação calorimétrica: $Q = m \cdot c \cdot \Delta T \implies 2.865 = (100) \times (4{,}18) \times \Delta T \implies 2.865 = 418 \cdot \Delta T \implies \Delta T = \frac{2.865}{418} \approx 6{,}85^\circ\text{C}$. Somando essa elevação à temperatura inicial: $T_{\text{final}} = 22{,}0^\circ\text{C} + 6{,}85^\circ\text{C} = 28{,}85^\circ\text{C} \approx 28{,}9^\circ\text{C}$, comprovando que neutralizações ácido-base são espontaneamente exotérmicas."
        ),
        (
            r"A combustão completa da glicose no organismo animal é expressa por: $\text{C}_6\text{H}_{12}\text{O}_6(s) + 6\,\text{O}_2(g) \longrightarrow 6\,\text{CO}_2(g) + 6\,\text{H}_2\text{O}(l)$, com $\Delta H^\circ = -2.800\text{ kJ/mol}$. Se um atleta consome uma barra energética contendo $36{,}0\text{ g}$ de glicose pura (massa molar $180\text{ g/mol}$) e seu organismo oxida integralmente essa quantidade durante uma corrida, qual é a quantidade de matéria em mols de oxigênio consumida, o volume de $\text{CO}_2$ gasoso exalado nas CNTP (volume molar $22{,}4\text{ L/mol}$) e a energia térmica total liberada pelo metabolismo?",
            [
                r"Consumiram-se 1,20 mol de oxigênio, exalaram-se 26,88 L de dióxido de carbono nas CNTP e foram liberados 560 kJ de energia metabólica.",
                "Consumiram-se 6,0 mols de oxigênio, exalaram-se 100 L de gás carbônico e foram liberados 2.800 kJ de calor.",
                "Consumiu-se zero mol de oxigênio porque a glicose decompõe-se espontaneamente sem auxílio respiratório.",
                "Consumiram-se 0,2 mol de oxigênio liberando apenas 28 kJ de calor que resfriam o corpo humano.",
                "Foram exalados 500 litros de oxigênio gasoso comprovando que a respiração gera ar para a atmosfera."
            ],
            "A",
            r"Cálculo estequiométrico dos mols de glicose e oxigênio: A massa de glicose ingerida corresponde a: $n_{\text{glicose}} = \frac{36{,}0\text{ g}}{180\text{ g/mol}} = 0{,}20\text{ mol}$. Pela proporção estequiométrica da equação balanceada ($1 : 6$), cada mol de glicose exige $6\text{ mols de O}_2$ para queima completa: $n_{\text{O}_2} = 0{,}20\text{ mol} \times 6 = 1{,}20\text{ mol de O}_2$ consumido.",
            r"Determinação do volume gasoso e calor metabólico: A produção de gás carbônico é de $6\text{ mols de CO}_2$ por mol de glicose, totalizando $n_{\text{CO}_2} = 1{,}20\text{ mol}$. Nas CNTP, o volume gasoso ideal ocupado é: $V_{\text{CO}_2} = n \cdot V_m = 1{,}20\text{ mol} \times 22{,}4\text{ L/mol} = 26{,}88\text{ L de CO}_2$. A energia metabólica total desprendida é dada pela fração molar: $Q = 0{,}20\text{ mol} \times 2.800\text{ kJ/mol} = 560\text{ kJ}$, comprovando como transformações químicas oxidativas sustentam o trabalho biológico muscular."
        ),
        (
            r"Ao adicionar lascas de zinco metálico ($\text{Zn}$) a uma solução ácida de sulfato de cobre ($\text{CuSO}_4$, cor azul brilhante), observa-se que a solução vai gradativamente perdendo o tom azul até tornar-se completamente incolor, enquanto o zinco recobre-se de um pó avermelhado escuro: $\text{Zn}(s) + \text{Cu}^{2+}(aq) \longrightarrow \text{Zn}^{2+}(aq) + \text{Cu}(s)$. Qual é a interpretação físico-química aprofundada para o desaparecimento da cor azul da solução aquosa?",
            [
                r"A cor azul era conferida exclusivamente pelos íons de cobre hidratados Cu2+ que possuem orbitais 'd' incompletos capazes de absorver comprimentos de onda de luz visível; ao serem reduzidos a cobre metálico sólido neutro, deixam a solução aquosa, enquanto os íons Zn2+ formados possuem orbitais 'd' totalmente preenchidos que não absorvem luz visível, gerando uma solução incolor.",
                "A cor azul sumiu porque os átomos de água foram destruídos pela acidez tornando o líquido invisível.",
                "O zinco absorveu toda a luz do ambiente como um buraco negro térmico impedindo a reflexão luminosa.",
                "O ácido sulfúrico evapora espontaneamente arrastando os corantes azuis pelo bico do tubo de ensaio.",
                "A solução tornou-se incolor porque o oxigênio atmosférico se fundiu aos elétrons livres do cobre."
            ],
            "A",
            r"Origem quântica da coloração de íons de transição: Os íons $\text{Cu}^{2+}$ em meio aquoso formam o complexo octaédrico $[\text{Cu(H}_2\text{O)}_6]^{2+}$. Pela Teoria do Campo Cristalino, a configuração eletrônica do cobre (II) é $[\text{Ar}]\,3d^9$. Como os orbitais $d$ estão parcialmente preenchidos com um elétron desemparelhado, transições eletrônicas $d-d$ absorvem fótons na faixa do espectro vermelho-alaranjado ($~600-700\text{ nm}$), transmitindo ao olho humano a cor complementar azul-celeste brilhante.",
            r"Oxirredução e descoloração por preenchimento de subnível: Durante a reação espontânea de transferência de elétrons, cada átomo de zinco neutro doa dois elétrons: $\text{Zn}^0 \to \text{Zn}^{2+} + 2e^-$, e cada íon cobre consome esses elétrons: $\text{Cu}^{2+} + 2e^- \to \text{Cu}^0(s)$. Os íons $\text{Zn}^{2+}$ gerados possuem configuração de subnível $d$ saturado: $[\text{Ar}]\,3d^{10}$. Sem orbitais $d$ vazios disponíveis para transições de campo cristalino sob energia da luz visível, as soluções aquosas de zinco não absorvem luz no visível, tornando a fase líquida estritamente incolor à medida que os íons $\text{Cu}^{2+}$ são extraídos do meio na forma de metal sólido precipitado."
        ),
        (
            r"O teste forense clássico do 'Luminol' ($\text{C}_8\text{H}_7\text{N}_3\text{O}_2$) é aplicado por peritos criminais para identificar manchas invisíveis de sangue em cenas de homicídio. Sob condições oxidantes em meio alcalino com peróxido de hidrogênio, o ferro presente no grupo 'heme' da hemoglobina sanguínea atua como catalisador, convertendo o luminol no ânion 3-aminoftalato no estado eletrônico singlete excitado ($S_1$). Ao retornar ao estado fundamental ($S_0$), a molécula emite um brilho azulado intenso ($\lambda \approx 425\text{ nm}$). Qual princípio termodinâmico distingue a quimiluminescência do luminol da incandescência emitida por um carvão em brasa?",
            [
                r"A quimiluminescência do luminol é uma emissão de 'luz fria' em que a energia de reação química é diretamente canalizada para a excitação de orbitais eletrônicos moleculares, enquanto a incandescência do carvão decorre exclusivamente da radiação térmica de corpo negro induzida por temperaturas elevadíssimas.",
                "A luz do luminol é gerada pela quebra radioativa dos átomos de ferro da hemoglobina sem intervenção química.",
                "O carvão em brasa emite luz fria sem produzir nenhuma energia térmica perceptível ao toque.",
                "O teste de luminol é um fenômeno puramente físico de fosforescência que depende do reflexo do Sol.",
                "A reação do luminol destrói a conservação de energia porque gera luz sem queimar nenhum combustível molecular."
            ],
            "A",
            r"Mecanismo molecular da quimiluminescência do luminol: A oxidação catalítica do luminol pelo complexo ferro-heme rompe o anel diaza com liberação de uma molécula termodinamicamente ultraestável de gás nitrogênio ($\text{N}_2$). O enorme excedente de energia livre da reação ($\Delta G < 0$) não é dissipado como calor cinético vibracional nas vizinhanças; em vez disso, ele é retido intramolecularmente na forma de energia de excitação de elétrons $\pi$ do produto ânion 3-aminoftalato, que nasce diretamente em um estado quântico eletrônico excitado.",
            r"Comparação termodinâmica com a incandescência: Na incandescência clássica de um corpo negro (como a brasa de carvão ou o filamento de tungstênio), a luz visível é meramente a cauda de alta energia de uma distribuição estatística contínua de Planck decorrente de agitação térmica extrema ($T > 800^\circ\text{C}$). Já no luminol, a emissão de fótons ocorre à temperatura ambiente ($25^\circ\text{C}$) sem nenhum aquecimento perceptível ('luz fria'): o retorno radiativo do estado excitado emite um pacote discreto de energia eletromagnética de comprimento de onda azul ($\sim 425\text{ nm}$), demonstrando a conversão direta de energia de ligação química em fótons ópticos visíveis."
        ),
        (
            r"Um técnico de laboratório deseja preparar $200\text{ mL}$ de uma solução diluída de ácido sulfúrico ($\text{H}_2\text{SO}_4$) a partir do ácido concentrado ($98\%$ de pureza). O protocolo de segurança química institucional enfatiza de forma categórica: 'NUNCA ADICIONE ÁGUA AO ÁCIDO; SEMPRE ADICIONE O ÁCIDO LENTAMENTE SOBRE A ÁGUA COM AGITAÇÃO CONSTANTE'. Qual fundamento físico-químico rigoroso baseado na termodinâmica de dissolução e hidratação molecular sustenta esse protocolo mandatório de biossegurança?",
            [
                r"A hidratação do ácido sulfúrico é uma reação extremamente exotérmica que libera calor monumental; ao pingar água sobre o ácido denso, a água menos densa ferve instantaneamente na interface e espirra ácido sulfúrico fervente e corrosivo sobre o operador; ao adicionar o ácido denso sobre a água abundante, o grande volume aquoso absorve o calor sem sofrer ebulição explosiva.",
                "A água reage nuclearmente com o enxofre gerando gás hélio explosivo que quebra o béquer de vidro.",
                "O ácido sulfúrico congela instantaneamente ao tocar a água virando agulhas pontiagudas de gelo perfurante.",
                "A ordem dos fatores não tem nenhuma relevância técnica sendo apenas uma tradição sem comprovação empírica.",
                "O contato do ácido com a água destrói a gravidade do frasco fazendo os dois líquidos flutuarem pela sala."
            ],
            "A",
            r"Termoquímica da hidratação e capacidade calorífica da água: O ácido sulfúrico concentrado possui afinidade colossal por água devido à solvatação e ionização de seus prótons ($\Delta H_{\text{hid}} \approx -95\text{ kJ/mol}$). A água pura possui elevado calor específico ($c = 4{,}18\text{ J}/(\text{g}\cdot^\circ\text{C})$) e atua como um excepcional 'sumidouro' térmico quando está em grande volume, conseguindo dissipar o calor da adição lenta sem atingir sua temperatura de ebulição.",
            r"Mecânica dos fluidos e a explosão de vapor por densidade: O ácido sulfúrico concentrado é um líquido altamente viscoso e muito denso ($\rho \approx 1{,}84\text{ g/cm}^3$), enquanto a água possui densidade de $1{,}00\text{ g/cm}^3$. Se adicionarmos água sobre ácido concentrado: a água, por ser menos densa, forma uma fina lâmina flutuante sobre a superfície do ácido. A gigantesca quantidade de calor liberada na interface aquece essa pequena película de água para além de $100^\circ\text{C}$ em milissegundos. A água entra em ebulição explosiva repentina, projetando gotículas de ácido sulfúrico fumegante no rosto e olhos do químico. Ao inverter a operação adicionando o ácido denso em fio sobre a água agitada, o ácido afunda e dissipa o calor suavemente em todo o volume líquido com total segurança."
        ),
        (
            r"No processo industrial de queima da cal para produção de cimento Portland, realiza-se a calcinação do calcário puro em fornos rotativos operando a mais de $900^\circ\text{C}$: $\text{CaCO}_3(s) \xrightarrow{\Delta} \text{CaO}(s) + \text{CO}_2(g)\uparrow$. A decomposição térmica possui entalpia padrão de reação $\Delta H^\circ = +178\text{ kJ/mol}$ e variação de entropia $\Delta S^\circ = +160\text{ J}/(\text{mol}\cdot\text{K})$. Pela equação da Energia Livre de Gibbs ($\Delta G^\circ = \Delta H^\circ - T \Delta S^\circ$), determine a temperatura termodinâmica mínima em Kelvin a partir da qual a decomposição do calcário torna-se espontânea ($\Delta G^\circ \le 0$) a 1 atm de pressão.",
            [
                r"A decomposição torna-se espontânea a partir de aproximadamente 1.112,5 Kelvin (cerca de 839,5 graus Celsius), temperatura em que o termo tracionado pela entropia supera a barreira entálpica endotérmica.",
                "A decomposição é espontânea em qualquer temperatura inclusive a zero absoluto porque reações endotérmicas ocorrem sozinhas.",
                "A decomposição exige uma temperatura mínima de cem mil Kelvin inviabilizando qualquer produção industrial de cimento.",
                "A decomposição só ocorre em temperaturas negativas abaixo de duzentos Kelvin de acordo com a regra de Gibbs.",
                "A temperatura calculada é de zero Kelvin comprovando que o carbonato de cálcio decompõe-se espontaneamente no vácuo."
            ],
            "A",
            r"Fundamentação termodinâmica da espontaneidade reacional: Uma transformação química ocorre espontaneamente a pressão e temperatura constantes quando a variação da Energia Livre de Gibbs é negativa ($\Delta G^\circ < 0$). Pela clássica equação de Willard Gibbs: $\Delta G^\circ = \Delta H^\circ - T \Delta S^\circ$. Como a reação de calcinação é endotérmica ($\Delta H^\circ > 0$), o processo é energeticamente desfavorável no zero absoluto. Contudo, como ocorre geração de um mol de gás carbônico a partir de reagente puramente sólido, a desordem do sistema cresce grandemente ($\Delta S^\circ > 0$).",
            r"Cálculo analítico do limiar de temperatura de inversão: O limiar termodinâmico de equilíbrio ocorre exatamente quando $\Delta G^\circ = 0 \implies \Delta H^\circ - T_{\text{eq}} \Delta S^\circ = 0 \implies T_{\text{eq}} = \frac{\Delta H^\circ}{\Delta S^\circ}$. Convertendo a entalpia para Joules para compatibilizar as unidades: $\Delta H^\circ = 178\text{ kJ/mol} = 178.000\text{ J/mol}$; e $\Delta S^\circ = 160\text{ J}/(\text{mol}\cdot\text{K})$. Calculando: $T_{\text{eq}} = \frac{178.000}{160} = 1.112{,}5\text{ K}$. Convertendo para a escala Celsius: $T(^\circ\text{C}) = 1.112{,}5 - 273{,}15 \approx 839{,}35^\circ\text{C} \approx 839{,}5^\circ\text{C}$. Acima de $1.112{,}5\text{ K}$ ($~840^\circ\text{C}$), o produto $T \Delta S^\circ$ torna-se maior em magnitude do que $\Delta H^\circ$, tornando $\Delta G^\circ$ estritamente negativo e permitindo a decomposição contínua do calcário nas indústrias cimenteiras."
        ),
        (
            r"Em um motor automotivo movido a etanol hidratado ($\text{C}_2\text{H}_5\text{OH}$), ocorre a reação de combustão completa: $\text{C}_2\text{H}_5\text{OH}(l) + 3\,\text{O}_2(g) \longrightarrow 2\,\text{CO}_2(g) + 3\,\text{H}_2\text{O}(g)$. Utilizando as seguintes energias médias de ligação aproximadas: $\text{C}-\text{C}: 348\text{ kJ/mol}$, $\text{C}-\text{H}: 413\text{ kJ/mol}$, $\text{C}-\text{O}: 358\text{ kJ/mol}$, $\text{O}-\text{H}: 463\text{ kJ/mol}$, $\text{O}=\text{O}: 498\text{ kJ/mol}$, $\text{C}=\text{O}: 799\text{ kJ/mol}$, calcule o balanço total de energia consumida na quebra de ligações dos reagentes, o balanço de energia liberada na formação das novas ligações dos produtos e o $\Delta H$ estimado de combustão para um mol de etanol.",
            [
                r"A quebra nos reagentes consome 4.728 kJ, a formação nos produtos libera 5.974 kJ, resultando em um Delta H de combustão fortemente exotérmico de aproximadamente -1.246 kJ/mol.",
                "A quebra consome 10.000 kJ e a formação libera apenas 2.000 kJ resultando em Delta H endotérmico de +8.000 kJ/mol.",
                "O Delta H calculado é rigorosamente zero kJ/mol comprovando que motores a combustão não geram energia térmica.",
                "A formação de ligações não libera calor sendo uma regra válida apenas para elementos radioativos da tabela periódica.",
                "A energia liberada é de apenas 50 kJ/mol inviabilizando o uso de etanol como biocombustível automotivo no Brasil."
            ],
            "A",
            r"Balanço de quebra de ligações nos reagentes (processo endotérmico, $\Delta H_1 > 0$): Na molécula de etanol ($\text{CH}_3-\text{CH}_2-\text{OH}$), quebram-se: $5$ ligações $\text{C}-\text{H}$ ($5 \times 413 = 2.065\text{ kJ}$), $1$ ligação $\text{C}-\text{C}$ ($348\text{ kJ}$), $1$ ligação $\text{C}-\text{O}$ ($358\text{ kJ}$) e $1$ ligação $\text{O}-\text{H}$ ($463\text{ kJ}$), totalizando $3.234\text{ kJ}$ no combustível. Nas moléculas de oxigênio ($3\,\text{O}_2$), quebram-se: $3$ ligações $\text{O}=\text{O}$ ($3 \times 498 = 1.494\text{ kJ}$). Somando todos os reagentes: $\Delta H_{\text{quebra}} = +3.234 + 1.494 = +4.728\text{ kJ/mol}$ absorvidos para desmantelar os reagentes em átomos isolados.",
            r"Balanço de formação de ligações nos produtos (processo exotérmico, $\Delta H_2 < 0$): Nas duas moléculas de $\text{CO}_2$ ($\text{O}=\text{C}=\text{O}$), formam-se: $2 \times 2 = 4$ ligações duplas $\text{C}=\text{O}$ ($4 \times 799 = 3.196\text{ kJ}$). Nas três moléculas de água ($\text{H}-\text{O}-\text{H}$), formam-se: $3 \times 2 = 6$ ligações simples $\text{O}-\text{H}$ ($6 \times 463 = 2.778\text{ kJ}$). Somando a energia liberada na formação: $\Delta H_{\text{formação}} = -(3.196 + 2.778) = -5.974\text{ kJ/mol}$. O balanço global da transformação química é: $\Delta H_{\text{reação}} = \Delta H_{\text{quebra}} + \Delta H_{\text{formação}} = +4.728 - 5.974 = -1.246\text{ kJ/mol}$. A energia liberada supera a consumida, atestando o vigor exotérmico do etanol veicular."
        ),
        (
            r"A formação de chuva ácida decorre da queima de combustíveis fósseis ricos em enxofre em usinas termelétricas e veículos automotores. O dióxido de enxofre gasoso ($\text{SO}_2$) liberado sofre oxidação atmosférica a trióxido de enxofre ($\text{SO}_3$), que em seguida reage com a água líquida das gotículas de nuvem: $\text{SO}_3(g) + \text{H}_2\text{O}(l) \longrightarrow \text{H}_2\text{SO}_4(aq)$. Quando essa chuva com pH próximo a 4 atinge monumentos históricos e estátuas de mármore esculpidas em carbonato de cálcio ($\text{CaCO}_3$), ocorre a seguinte corrosão química: $\text{CaCO}_3(s) + \text{H}_2\text{SO}_4(aq) \longrightarrow \text{CaSO}_4(s) + \text{H}_2\text{O}(l) + \text{CO}_2(g)\uparrow$. Por que essa reação destrói os detalhes das esculturas e por que a formação do sulfato de cálcio ($\text{CaSO}_4$, gesso) na superfície do mármore piora a degradação física do monumento?",
            [
                r"Porque a reação consome o carbonato de cálcio sólido transformando-o em gesso quebradiço e mais volumoso, que absorve umidade e expande-se estruturalmente, rachando e esfarelando os detalhes da escultura além de desprender gás carbônico.",
                "Porque o ácido sulfúrico aquece o mármore a dois mil graus Celsius derretendo a estátua em lava vulcânica.",
                "Porque o sulfato de cálcio atrai relâmpagos contínuos das nuvens que eletrocutam a estrutura de mármore.",
                "Porque a chuva ácida congela o calcário transformando a rocha em cubos de gelo puro que derretem no verão.",
                "A chuva ácida na verdade preserva o mármore selando a pedra com uma camada de diamante impenetrável."
            ],
            "A",
            r"Mecanismo de ataque ácido e dissolução do carbonato: O mármore é constituído pelo mineral calcita ($\text{CaCO}_3$), estável em meio neutro. Ao receber a deposição úmida de ácido sulfúrico carreado pela precipitação ácida, os íons $\text{H}_3\text{O}^+$ reagem com os íons carbonato insolúveis na superfície da rocha. A reação consome o mineral original, liberando água e gás dióxido de carbono que efervesce imperceptivelmente na atmosfera, desbastando as camadas milimétricas superficiais esculpidas pelo artista.",
            r"Transformação mineralógica em gesso e estresse mecânico expansivo: O produto remanescente na rocha é o sulfato de cálcio di-hidratado ($\text{CaSO}_4 \cdot 2\text{H}_2\text{O}$, gesso). O sulfato de cálcio possui volume molar muito superior ao da calcita pura original ($\sim 74\text{ cm}^3/\text{mol}$ contra $\sim 37\text{ cm}^3/\text{mol}$). Conforme o gesso cristaliza-se nos poros e fendas do mármore, essa expansão volumétrica de quase $100\%$ exerce gigantesca pressão mecânica interna contra as paredes dos microcanais da rocha. Associado à maior solubilidade do gesso em água, as camadas externas formam crostas negras e friáveis que se descascam com a força do vento e da chuva, apagando irreversivelmente a anatomia facial e os relevos artísticos de monumentos milenares."
        ),
        (
            r"Em um sistema fechado contendo gás nitrogênio e gás hidrogênio em equilíbrio químico com amônia a $450^\circ\text{C}$: $\text{N}_2(g) + 3\,\text{H}_2(g) \rightleftharpoons 2\,\text{NH}_3(g)$, a constante de equilíbrio em termos de concentrações molares vale $K_c = 0{,}50\text{ (mol/L)}^{-2}$. Em um dado instante de amostragem no interior do reator industrial, as concentrações molares medidas são: $[\text{N}_2] = 2{,}0\text{ mol/L}$, $[\text{H}_2] = 1{,}0\text{ mol/L}$ e $[\text{NH}_3] = 3{,}0\text{ mol/L}$. Calcule o Quociente Reacional ($Q_c$) para essas concentrações instantâneas, compare-o com a constante $K_c$ e preveja em qual sentido a transformação química se processará espontaneamente para restabelecer o equilíbrio termodinâmico.",
            [
                r"O quociente reacional é Qc = 4,5; como Qc é estritamente maior que Kc (4,5 > 0,50), o sistema não está em equilíbrio e reagirá espontaneamente no sentido inverso (para a esquerda), consumindo amônia e gerando mais N2 e H2 até atingir Kc.",
                "O quociente reacional é Qc = 0,50 e o sistema já se encontra em perfeito repouso termodinâmico sem nenhuma variação molar.",
                "O quociente reacional é Qc = 0,10 e o sistema desloca-se exclusivamente para a direita gerando 100% de amônia sólida.",
                "O quociente reacional é infinito demonstrando que as leis de equilíbrio químico deixam de valer sob temperaturas elevadas.",
                "O quociente reacional é negativo indicando que as moléculas de gás estão sendo destruídas por fissão nuclear."
            ],
            "A",
            r"Dedução e cálculo algébrico do Quociente Reacional ($Q_c$): O quociente reacional possui a mesmíssima formulação matemática da constante de equilíbrio, mas é computado utilizando concentrações em um instante arbitrário qualquer fora do equilíbrio: $Q_c = \frac{[\text{NH}_3]^2}{[\text{N}_2] \cdot [\text{H}_2]^3}$. Substituindo os valores instantâneos medidos no reator: $Q_c = \frac{(3{,}0)^2}{(2{,}0) \times (1{,}0)^3} = \frac{9{,}0}{2{,}0 \times 1{,}0} = 4{,}5\text{ (mol/L)}^{-2}$.",
            r"Análise termodinâmica de deslocamento em direção ao equilíbrio: Comparando o valor instantâneo com a constante termodinâmica: $Q_c = 4{,}5 > K_c = 0{,}50$. Isso demonstra que existe um excesso relativo de produtos ($\text{NH}_3$) em relação aos reagentes no numerador. Para que a razão reacional diminua de $4{,}5$ até alcançar o patamar estável de $K_c = 0{,}50$, o numerador deve decrescer e o denominador deve aumentar. Pela termodinâmica química, a reação líquida processa-se espontaneamente no sentido inverso ($\text{para a esquerda}$: $2\,\text{NH}_3 \to \text{N}_2 + 3\,\text{H}_2$), decompondo parte da amônia até que as concentrações alcancem novos valores estáveis regidos pela constante $K_c$."
        ),
        (
            r"Considere a reação eletroquímica redox espontânea que ocorre em uma célula galvânica clássica de Daniell operando em condições padrão ($25^\circ\text{C}$, $1\text{ atm}$, concentração $1{,}0\text{ mol/L}$): $\text{Zn}(s) + \text{Cu}^{2+}(aq) \longrightarrow \text{Zn}^{2+}(aq) + \text{Cu}(s)$. Sabendo que os potenciais padrão de redução são $E^\circ(\text{Cu}^{2+}/\text{Cu}) = +0{,}34\text{ V}$ e $E^\circ(\text{Zn}^{2+}/\text{Zn}) = -0{,}76\text{ V}$, e que a constante de Faraday é $F = 96.485\text{ C/mol}$, calcule a Força Eletromotriz padrão ($\Delta E^\circ$) da pilha e a variação da Energia Livre de Gibbs padrão ($\Delta G^\circ$) da reação em Joules (pela equação $\Delta G^\circ = -n \cdot F \cdot \Delta E^\circ$), explicando a relação direta entre a voltagem medida e a espontaneidade da transformação química.",
            [
                r"A Força Eletromotriz é de +1,10 V e a variação de energia livre de Gibbs é de aproximadamente -212.267 Joules (-212,3 kJ/mol); o valor estritamente negativo de Delta G confirma com rigor termodinâmico a espontaneidade natural da transformação química de oxirredução.",
                "A Força Eletromotriz é de zero Volts e a variação de Gibbs é de +500 kJ/mol comprovando que pilhas nunca funcionam sozinhas.",
                "A Força Eletromotriz é de -0,42 V gerando corrente reversa que recarrega a pilha sem consumir reagentes.",
                "A Força Eletromotriz é de +100 V e o Delta G vale zero Joules de acordo com a conservação da massa de Lavoisier.",
                "A Força Eletromotriz é infinita porque os elétrons do zinco viajam na velocidade da luz pelo fio condutor."
            ],
            "A",
            r"Cálculo da diferença de potencial elétrico da pilha ($\Delta E^\circ$): Em uma pilha de Daniell, o zinco possui menor potencial de redução que o cobre ($-0{,}76\text{ V} < +0{,}34\text{ V}$), oxidando-se no ânodo (polo negativo): $\text{Zn}(s) \to \text{Zn}^{2+}(aq) + 2e^-$. Os íons cúpricos reduzem-se no cátodo (polo positivo): $\text{Cu}^{2+}(aq) + 2e^- \to \text{Cu}(s)$. A Força Eletromotriz padrão é calculada por: $\Delta E^\circ = E^\circ_{\text{cátodo}} - E^\circ_{\text{ânodo}} = (+0{,}34\text{ V}) - (-0{,}76\text{ V}) = +0{,}34 + 0{,}76 = +1{,}10\text{ Volts}$.",
            r"Conexão termodinâmica com a Energia Livre de Gibbs: O trabalho elétrico máximo que a reação química de oxirredução pode transferir para o circuito externo é expresso pelo produto da carga elétrica total pela diferença de potencial. Em um mol da reação global de Daniell, transitam exatamente $n = 2\text{ mols de elétrons}$. Pela célebre relação termodinâmica de Nernst-Gibbs: $\Delta G^\circ = -n \cdot F \cdot \Delta E^\circ$. Substituindo os parâmetros: $\Delta G^\circ = -(2\text{ mol}) \times (96.485\text{ C/mol}) \times (1{,}10\text{ J/C}) = -2 \times 96.485 \times 1{,}10 = -212.267\text{ Joules} \approx -212{,}3\text{ kJ/mol}$. Como $\Delta E^\circ > 0$, o valor de $\Delta G^\circ$ resulta forçosamente negativo ($\Delta G^\circ < 0$), o que constitui a comprovação termodinâmica exata e inequívoca de que os elétrons fluem espontaneamente do zinco para o cobre, convertendo energia química de ligação em corrente elétrica útil para alimentar dispositivos eletrônicos."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI02 | dificuldade: basico | objeto: transformacoes-quimicas-evidencias -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI02 | dificuldade: intermediario | objeto: transformacoes-quimicas-evidencias -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI02 | dificuldade: dificil | objeto: transformacoes-quimicas-evidencias -->")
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
    lines.append("- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M. Química: A Ciência Central. 12. ed. São Paulo: Pearson, 2014.")
    lines.append("- KOTZ, John C.; TREICHEL, Paul M.; TOWNSEND, John R.; TREICHEL, David A. Química Geral e Reações Químicas. 9. ed. São Paulo: Cengage Learning, 2015.")
    lines.append("- MORTIMER, Eduardo F.; MACHADO, Andréa H. Química para o Ensino Médio: Matéria e Energia. São Paulo: Scipione, 2011.")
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
