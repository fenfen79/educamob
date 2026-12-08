# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios do Capítulo 06 de Ciências do 5º Ano.
Habilidade BNCC: EF05CI07
Objeto: Sistema circulatório, transporte de nutrientes e excreção celular
"""

import sys
import subprocess
import random

def main():
    tmp = "temp_draft.md"
    dest = "content/fundamental-1/5-ano/ciencias/cap-06-circulatorio-excrecao/ebooks/ef05ci07-exercicios.md"

    lines = []
    # Frontmatter
    lines.append("---")
    lines.append('série: "5º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Sistema circulatório, transporte de nutrientes e excreção celular"')
    lines.append('habilidades: "EF05CI07"')
    lines.append('ebook_fonte: "content/fundamental-1/5-ano/ciencias/cap-06-circulatorio-excrecao/ebooks/ef05ci07.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao:')
    lines.append('  basico: 20')
    lines.append('  intermediario: 20')
    lines.append('  dificil: 20')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: Sistema Circulatório, Transporte de Nutrientes e Excreção Celular")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual é o órgão muscular oco responsável por bombear o sangue por todo o corpo humano através de contrações contínuas e rítmicas?",
            ["O coração.", "O pulmão.", "O estômago.", "O fígado.", "O baço."],
            "A",
            "O coração atua como a bomba propulsora central do sistema cardiovascular, contraindo-se ritmicamente para impulsionar o sangue por toda a rede vascular."
        ),
        (
            "Identifique a principal função biológica desempenhada pelas hemácias (glóbulos vermelhos) na corrente sanguínea:",
            ["Transportar oxigênio dos pulmões para todas as células do corpo.", "Produzir anticorpos para destruir vírus e bactérias.", "Formar coágulos para fechar ferimentos na pele.", "Digerir as gorduras ingeridas no estômago.", "Filtrar a urina para eliminar o excesso de ureia."],
            "A",
            "As hemácias contêm hemoglobina, proteína rica em ferro que se liga reversivelmente ao oxigênio nos pulmões e o entrega às células de todos os órgãos."
        ),
        (
            "Como são denominados os vasos condutores que levam o sangue que sai dos ventrículos cardíacos em direção aos tecidos corporais?",
            ["Artérias.", "Veias.", "Capilares linfáticos.", "Brônquios.", "Ureteres."],
            "A",
            "As artérias são condutos vasculares elásticos e resistentes de alta pressão que transportam o sangue ejetado pelo coração em direção aos órgãos periféricos."
        ),
        (
            "Indique quais são os vasos microscópicos de parede delgada onde ocorrem efetivamente as trocas de substâncias entre o sangue e as células:",
            ["Capilares sanguíneos.", "Artérias calibrosas.", "Veias cavas.", "Dutos biliares.", "Traqueia."],
            "A",
            "Os capilares possuem calibre minúsculo e parede formada por uma única camada endotelial, permitindo a difusão direta de nutrientes, gases e escórias."
        ),
        (
            "Qual estrutura vascular é responsável por conduzir o sangue de volta dos tecidos periféricos em direção aos átrios do coração?",
            ["Veias.", "Artérias coronárias.", "Alvéolos.", "Néfrons.", "Linfonodos."],
            "A",
            "As veias coletam o sangue dos leitos capilares corporais e o reconduzem sob baixa pressão de volta às câmaras atriais do coração."
        ),
        (
            "Aponte os principais órgãos do sistema urinário encarregados de filtrar o sangue e produzir a urina para eliminar resíduos celulares:",
            ["Os rins.", "Os pulmões.", "Os intestinos.", "As glândulas salivares.", "Os ossos."],
            "A",
            "Os rins filtram o plasma sanguíneo continuamente, retirando escórias metabólicas como a ureia e o ácido úrico e regulando a água corporal na forma de urina."
        ),
        (
            "De que forma é chamada a fração líquida transparente e amarelada do sangue na qual as células sanguíneas ficam suspensas?",
            ["Plasma sanguíneo.", "Líquido sinovial.", "Bile hepática.", "Suco gástrico.", "Saliva."],
            "A",
            "O plasma constitui cerca de 55% do volume do sangue e é formado por 90% de água, além de proteínas, glicose, sais minerais e resíduos metabólicos dissolvidos."
        ),
        (
            "Cite os elementos figurados do sangue responsáveis diretos pela coagulação e interrupção de sangramentos em vasos lesionados:",
            ["Plaquetas (trombócitos).", "Leucócitos (glóbulos brancos).", "Hemácias (glóbulos vermelhos).", "Células musculares.", "Neurônios sensoriais."],
            "A",
            "As plaquetas são fragmentos celulares essenciais que se agregam no local de rompimento vascular, deflagrando a cascata que estanca hemorragias."
        ),
        (
            "No coração humano, quantas cavidades ou câmaras internas existem ao todo para a circulação do sangue?",
            ["Quatro câmaras: dois átrios e dois ventrículos.", "Duas câmaras: um átrio e um ventrículo.", "Três câmaras: dois átrios e um ventrículo.", "Cinco câmaras: três átrios e dois ventrículos.", "Seis câmaras: três átrios e três ventrículos."],
            "A",
            "O coração dos mamíferos e seres humanos possui 4 câmaras fechadas: dois átrios superiores que recebem o sangue e dois ventrículos inferiores que o ejetam."
        ),
        (
            "Qual é o principal resíduo gasoso tóxico produzido na respiração celular que o sangue recolhe dos tecidos e leva aos pulmões?",
            ["Dióxido de carbono (gás carbônico).", "Gás oxigênio puro.", "Gás nitrogênio atmosférico.", "Vapor de álcool etílico.", "Gás metano inflamável."],
            "A",
            "O dióxido de carbono ($CO_2$) é o subproduto gasoso da oxidação dos nutrientes nas mitocôndrias, sendo transportado pelo sangue até os alvéolos pulmonares."
        ),
        (
            "Identifique a substância nitrogenada residual fabricada no fígado a partir do metabolismo de proteínas que os rins filtram na urina:",
            ["Ureia.", "Clorofila vegetal.", "Amido resistente.", "Glicose pura.", "Celulose fibrosa."],
            "A",
            "A amônia liberada na quebra de aminoácidos é transformada no fígado em ureia, uma escória nitrogenada menos tóxica que é excretada pelos rins na urina."
        ),
        (
            "Como é chamado o canal tubular que transporta a urina recém-produzida nos rins até a bexiga urinária?",
            ["Ureter.", "Uretra.", "Esôfago.", "Intestino delgado.", "Laringe."],
            "A",
            "Cada rim conecta-se à bexiga urinária por meio de um conduto muscular denominado ureter, que conduz a urina por movimentos peristálticos."
        ),
        (
            "Qual órgão muscular elástico do sistema urinário armazena temporariamente a urina antes que ela seja eliminada para o meio externo?",
            ["Bexiga urinária.", "Fígado.", "Estômago.", "Coração.", "Pâncreas."],
            "A",
            "A bexiga urinária é uma bolsa com paredes musculares distensíveis cuja função é acumular a urina até o momento miccional."
        ),
        (
            "Aponte o canal responsável por conduzir a urina da bexiga urinária até a parte externa do organismo durante a micção:",
            ["Uretra.", "Ureter.", "Traqueia.", "Veia cava.", "Duto pancreático."],
            "A",
            "A uretra é o canal terminal do sistema excretor que comunica a bexiga com o exterior do corpo humano."
        ),
        (
            "Quais células sanguíneas especializadas têm como função primordial a defesa imunológica contra germes, bactérias e vírus invasores?",
            ["Leucócitos (glóbulos brancos).", "Hemácias anucleadas.", "Plaquetas de coagulação.", "Células da epiderme.", "Adipócitos da gordura."],
            "A",
            "Os glóbulos brancos ou leucócitos são os defensores do organismo, encarregados de fagocitar microrganismos invasores e produzir anticorpos neutralizantes."
        ),
        (
            "No trajeto da Pequena Circulação (circulação pulmonar), para qual órgão o ventrículo direito bombeia o sangue venoso?",
            ["Para os pulmões.", "Para os rins.", "Para os membros inferiores.", "Para o cérebro.", "Para o estômago."],
            "A",
            "A circulação pulmonar conduz o sangue do ventrículo direito para os pulmões pela artéria pulmonar, onde ocorre a hematose (oxigenação do sangue)."
        ),
        (
            "Durante a Grande Circulação (circulação sistêmica), qual vaso de grande calibre recebe o sangue oxigenado ejetado pelo ventrículo esquerdo?",
            ["Artéria aorta.", "Veia pulmonar.", "Veia jugular.", "Artéria pulmonar.", "Duto linfático."],
            "A",
            "A aorta é a maior artéria do organismo humano, ramificando-se a partir do ventrículo esquerdo para distribuir sangue arterial para todos os tecidos."
        ),
        (
            "Por qual motivo prático o sangue que transita pelas veias das pernas em direção ao coração não volta para baixo por causa da gravidade?",
            ["Porque as veias possuem valvas internas em semilua que forçam o fluxo em sentido unidirecional ascendente.", "Porque a pressão do ar externo empurra as pernas para cima.", "Porque o sangue venoso das pernas é gasoso e flutua sozinho.", "Porque as artérias puxam o sangue das veias com fios magnéticos.", "Porque a gravidade não afeta os líquidos que circulam dentro do corpo humano."],
            "A",
            "As valvas venosas abrem-se na direção do fluxo ascendente e fecham-se quando o sangue tenta refluir, garantindo a ascensão do sangue contra a gravidade."
        ),
        (
            "Em relação ao batimento cardíaco, como se chama o momento de contração muscular no qual o coração empurra o sangue para fora de suas câmaras?",
            ["Sístole.", "Diástole.", "Hematose.", "Micção.", "Peristaltismo."],
            "A",
            "A sístole é a fase de contração do miocárdio que esvazia as câmaras cardíacas, enquanto a diástole corresponde ao período de relaxamento e enchimento."
        ),
        (
            "Qual elemento químico essencial presente na hemoglobina é o responsável direto por fixar a molécula de oxigênio dentro dos glóbulos vermelhos?",
            ["Ferro.", "Cálcio.", "Iodo.", "Flúor.", "Chumbo."],
            "A",
            "O átomo de ferro ($Fe$) compõe o grupo heme da hemoglobina, propiciando a ligação química estável e reversível com o gás oxigênio ($O_2$)."
        )
    ]

    intermediarias = [
        (
            "Ao comparar anatomicamente a estrutura de uma artéria calibrosa e de uma veia correspondente, nota-se que as artérias possuem paredes muito mais espessas e ricas em fibras elásticas. Essa característica histológica e mecânica das artérias justifica-se porque:",
            [
                "Elas precisam suportar as fortes ondas de pressão pulsátil geradas pela sístole ventricular sem romper suas paredes.",
                "Elas realizam a absorção mecânica de água proveniente dos tecidos vizinhos por osmose.",
                "Elas precisam estocar todo o oxigênio corporal em forma de gás comprimido.",
                "Elas necessitam filtrar a urina antes que o sangue alcance os capilares corporais.",
                "Elas funcionam sem células musculares para diminuir o consumo de energia do coração."
            ],
            "A",
            "A parede elástica e muscular das artérias absorve a alta pressão intermitente do sangue ejetado pelo ventrículo e o converte em fluxo contínuo."
        ),
        (
            "Em um exame de urina de rotina em um indivíduo sadio em repouso, não são encontradas proteínas de grande porte nem glóbulos vermelhos. Isso ocorre na filtração renal porque:",
            [
                "A membrana de filtração dos glomérulos renais atua como uma peneira ultramicroscópica que barra elementos celulares e macromoléculas.",
                "As hemácias e proteínas evaporam dentro do córtex renal antes de ingressarem nos túbulos coletores.",
                "O coração recolhe todas as proteínas da urina através de veias linfáticas conectadas aos rins.",
                "Os néfrons convertem todas as células sanguíneas em ureia pura dissolvida na água.",
                "A urina é fabricada exclusivamente a partir da saliva ingerida que pula o estômago."
            ],
            "A",
            "A barreira de filtração glomerular nos néfrons impede a passagem de elementos figurados (hemácias, leucócitos) e grandes proteínas como a albumina."
        ),
        (
            "O sangue humano circula duas vezes pelo coração antes de completar um ciclo anatômico corporal inteiro. Ao retornar dos tecidos corporais com baixo teor de oxigênio, qual é o itinerário cardiovascular exato percorrido por esse fluxo?",
            [
                "Veias cavas $\to$ Átrio direito $\to$ Ventrículo direito $\to$ Artérias pulmonares $\to$ Pulmões.",
                "Veias pulmonares $\to$ Átrio esquerdo $\to$ Ventrículo esquerdo $\to$ Artéria aorta $\to$ Rins.",
                "Artéria aorta $\to$ Ventrículo direito $\to$ Átrio direito $\to$ Veia cava $\to$ Fígado.",
                "Veias cavas $\to$ Ventrículo esquerdo $\to$ Átrio esquerdo $\to$ Artérias carótidas $\to$ Encéfalo.",
                "Artérias pulmonares $\to$ Átrio direito $\to$ Ventrículo esquerdo $\to$ Veias pulmonares $\to$ Tecidos."
            ],
            "A",
            "O sangue venoso desoxigenado chega ao coração pelas veias cavas no átrio direito, passa ao ventrículo direito e é bombeado aos pulmões pelas artérias pulmonares."
        ),
        (
            "Durante a hematose nos alvéolos pulmonares, o sangue converte-se de venoso em arterial. Esse sangue arterial recém-oxigenado desemboca no coração através de quais vasos condutores?",
            [
                "Veias pulmonares, que entram diretamente no átrio esquerdo.",
                "Artérias pulmonares, que entram diretamente no ventrículo direito.",
                "Veias cavas, que penetram no átrio direito trazendo oxigênio puro.",
                "Artéria aorta, que recolhe o sangue oxigenado nos brônquios.",
                "Veias renais, que trazem o oxigênio purificado após a filtração da urina."
            ],
            "A",
            "Quatro veias pulmonares transportam o sangue arterializado dos pulmões até o átrio esquerdo do coração, onde terá início a circulação sistêmica."
        ),
        (
            "Sob a ótica do transporte celular integrado, como os nutrientes absorvidos nas vilosidades do intestino delgado conseguem alcançar uma célula da epiderme da testa?",
            [
                "Entram nos capilares do intestino, viajam pela veia porta ao fígado, alcançam o coração pelas veias cavas e são bombeados pela aorta e carótidas a todos os tecidos.",
                "Vazam do intestino para a cavidade abdominal e sobem pelo tórax através de evaporação térmica.",
                "São puxados diretamente pelos nervos cranianos através de correntes elétricas cerebrais.",
                "Caminham pela superfície externa da pele até serem absorvidos pelos poros da cabeça.",
                "São convertidos em ar na traqueia e expelidos em direção aos olhos durante a tosse."
            ],
            "A",
            "Os nutrientes absorvidos entram na microcirculação mesentérica, passam pelo fígado, ingressam no coração e são distribuídos pela rede arterial a todo o organismo."
        ),
        (
            "Em dias quentes de verão com realização de exercícios físicos intensos, uma pessoa sua bastante e observa que sua urina fica com volume bastante reduzido e coloração amarelo-escura. A explicação fisiológica para esse ajuste homeostático é:",
            [
                "Para compensar a perda de água pelo suor, os rins aumentam a reabsorção tubular de água de volta para o sangue, concentrando os resíduos em menor volume urinário.",
                "O calor queima a urina dentro da bexiga transformando-a em fumaça que sai pelos poros.",
                "Os rins fecham completamente os néfrons para economizar glicose muscular nas pernas.",
                "O suor elimina todas as hemácias do sangue deixando a urina sem nenhuma célula de defesa.",
                "O coração passa a filtrar a urina sozinho para evitar o superaquecimento do cérebro."
            ],
            "A",
            "Diante da perda de água pelo suor e da desidratação, o hormônio antidiurético (ADH) estimula a reabsorção de água nos túbulos renais, tornando a urina concentrada."
        ),
        (
            "Qual é a unidade morfofuncional microscópica dos rins encarregada de filtrar o sangue, realizar a reabsorção seletiva de substâncias úteis e excretar a urina?",
            [
                "O néfron.",
                "O alvéolo pulmonar.",
                "A vilosidade intestinal.",
                "O folículo piloso.",
                "O sarcômero muscular."
            ],
            "A",
            "Cada rim humano contém cerca de 1 milhão de néfrons, formados pelo corpúsculo renal (glomérulo) e túbulos que processam o filtrado para produzir urina."
        ),
        (
            "No processo de formação da urina nos néfrons, cerca de 99% da água e da glicose inicialmente filtradas no glomérulo não saem na urina final. Onde e como ocorre essa recuperação biológica?",
            [
                "Ocorre pela reabsorção tubular seletiva ao longo dos túbulos renais, onde transportadores devolvem substâncias vitais para os capilares peritubulares.",
                "Ocorre no interior da bexiga urinária por meio da mastigação mecânica da urina estagnada.",
                "Ocorre na uretra através da absorção de água pelos ossos da bacia pélvica.",
                "Ocorre na pele quando o sangue venoso transpira todo o açúcar excedente.",
                "Ocorre nos pulmões pela condensação de vapor de água e glicose nas cordas vocais."
            ],
            "A",
            "Ao longo dos túbulos renais (contorcido proximal, alça de Henle e contorcido distal), nutrientes como glicose e a imensa maioria da água são reabsorvidos ao sangue."
        ),
        (
            "Se um indivíduo apresentar deficiência crônica grave de ferro em sua alimentação, qual repercussão funcional direta sobre a dinâmica circulatória será observada?",
            [
                "Redução na síntese de hemoglobina, diminuindo a capacidade de transporte de oxigênio pelo sangue e causando fadiga generalizada (anemia ferropriva).",
                "Hipertrofia instantânea do músculo cardíaco permitindo correr sem respirar ar.",
                "Transformação de todas as veias do corpo em tubos ósseos impermeáveis e rígidos.",
                "Cessação definitiva da produção de urina com aumento de 50 litros de sangue.",
                "Perda imediata de todas as plaquetas e desaparecimento total do plasma sanguíneo."
            ],
            "A",
            "O ferro é átomo central do grupo prostético heme; sem ferro, a medula óssea não fabrica hemoglobina funcional em quantidade adequada, gerando anemia."
        ),
        (
            "Ao aferir a pressão arterial de um indivíduo sadio em repouso, obtém-se o valor padrão de 120 por 80 mmHg (milímetros de mercúrio). O que esses dois números representam em termos de mecânica cardíaca?",
            [
                "120 mmHg é a pressão sistólica máxima durante a contração do ventrículo esquerdo e 80 mmHg é a pressão diastólica mínima no relaxamento ventricular.",
                "120 mmHg é o número de batimentos por segundo e 80 mmHg é a quantidade de urina nos rins.",
                "120 mmHg é o peso do coração em gramas e 80 mmHg é a temperatura do sangue em graus Celsius.",
                "120 mmHg é a pressão das veias cavas e 80 mmHg é a velocidade da linfa nos brônquios.",
                "120 mmHg é a quantidade de oxigênio nos alvéolos e 80 mmHg é o total de hemácias no corpo."
            ],
            "A",
            "O valor superior reflete a pressão de pico nas artérias gerada pela sístole do ventrículo esquerdo; o inferior corresponde à pressão basal nas artérias na diástole."
        ),
        (
            "Em indivíduos que sofrem de 'Insuficiência Renal Aguda', os néfrons deixam de filtrar o sangue de modo satisfatório. A consequência clínica e bioquímica mais perigosa nos primeiros dias dessa condição é:",
            [
                "O acúmulo tóxico de escórias nitrogenadas (ureia e creatinina) e de potássio no sangue, provocando uremia severa e distúrbios no ritmo cardíaco.",
                "A transformação do sangue venoso em água pura com desaparecimento de todas as hemácias.",
                "A queimação de todos os alvéolos pulmonares pelo oxigênio acumulado nos braços.",
                "A perda imediata da capacidade de falar e a dissolução de todos os dentes da boca.",
                "A proliferação de milhões de novos corações na cavidade torácica do paciente."
            ],
            "A",
            "Sem filtração renal, substâncias tóxicas como ureia e eletrólitos como o potássio acumulam-se no plasma (síndrome urêmica), gerando risco de arritmias fatais."
        ),
        (
            "Por que o ventrículo esquerdo do coração possui uma parede muscular de miocárdio significativamente mais espessa e musculosa do que o ventrículo direito?",
            [
                "Porque o ventrículo esquerdo precisa exercer pressão muito maior para empurrar o sangue por toda a circulação sistêmica, contra a alta resistência vascular periférica.",
                "Porque o ventrículo esquerdo armazena os ossos do tórax para dar rigidez ao peito.",
                "Porque o ventrículo esquerdo precisa suportar o calor do estômago durante a digestão de gorduras.",
                "Porque o ventrículo esquerdo recebe o ar frio dos pulmões e precisa se proteger contra congelamento.",
                "Porque o ventrículo direito é apenas uma cavidade vazia decorativa sem miocárdio funcional."
            ],
            "A",
            "A circulação pulmonar (ventrículo direito) tem baixa resistência e curto trajeto; a circulação sistêmica (ventrículo esquerdo) exige vencer a resistência de todo o corpo."
        ),
        (
            "Quando um vaso sanguíneo sofre uma pequena laceração, uma série de reações bioquímicas é ativada em cascata. O resultado final dessa cascata é a conversão do fibrinogênio solúvel do plasma em:",
            [
                "Redes insolúveis de fibrina, que aprisionam hemácias e plaquetas para consolidar o coágulo hemostático.",
                "Cristais minerais de cálcio sólido que transformam a ferida em pedra calcária.",
                "Gotas de bile hepática pura para dissolver o ar em volta do ferimento.",
                "Camadas de queratina impermeável que descolam a pele do músculo lesionado.",
                "Moléculas de glicose pura que alimentam as bactérias da ferida aberta."
            ],
            "A",
            "O fibrinogênio solúvel é clivado pela trombina em monômeros de fibrina insolúvel, tecendo uma malha de fibras que ancora o coágulo e cessa a hemorragia."
        ),
        (
            "Em situações de repouso após uma grande refeição, o fluxo de sangue é redistribuído no corpo humano pelo sistema nervoso autônomo. Nesse momento, observa-se que:",
            [
                "O leito vascular dos órgãos digestórios dilata-se recebendo maior fluxo sanguíneo para apoiar a digestão e absorção de nutrientes.",
                "Todos os vasos sanguíneos do cérebro fecham-se por completo para que o estômago funcione sozinho.",
                "O coração para de bater temporariamente para economizar oxigênio durante a mastigação.",
                "Os rins eliminam todo o plasma em cinco minutos esvaziando o sistema circulatório.",
                "As artérias dos braços e pernas dobram de tamanho para resfriar a comida no estômago."
            ],
            "A",
            "O sistema parassimpático desvia o débito cardíaco preferencialmente para o leito esplâncnico (estômago, intestinos, pâncreas) para absorver os nutrientes."
        ),
        (
            "Identifique a rota percorrida por uma molécula de ureia eliminada por uma célula muscular do braço até a sua saída no vaso sanitário:",
            [
                "Célula muscular $\to$ Capilares $\to$ Veias $\to$ Coração $\to$ Artéria renal $\to$ Néfron $\to$ Ureter $\to$ Bexiga $\to$ Uretra.",
                "Célula muscular $\to$ Traqueia $\to$ Pulmão $\to$ Alvéolo $\to$ Brônquio $\to$ Boca $\to$ Nariz.",
                "Célula muscular $\to$ Estômago $\to$ Intestino grosso $\to$ Reto $\to$ Ânus.",
                "Célula muscular $\to$ Medula espinhal $\to$ Crânio $\to$ Olhos $\to$ Canal lacrimal.",
                "Célula muscular $\to$ Duto biliar $\to$ Fígado $\to$ Vesícula $\to$ Esôfago $\to$ Saliva."
            ],
            "A",
            "A ureia lançada no sangue venoso vai ao coração, é distribuída sistemicamente pelas artérias, alcança os rins via artéria renal, é filtrada nos néfrons e segue pela via urinária."
        ),
        (
            "O sistema circulatório humano é denominado 'completo' do ponto de vista fisiológico e evolutivo. Essa classificação deve-se ao fato de que:",
            [
                "Não ocorre mistura física entre o sangue venoso e o sangue arterial no coração, pois os septos interatrial e interventricular separam os dois lados.",
                "O sangue possui todos os tipos conhecidos de vitaminas e minerais dissolvidos no plasma.",
                "O coração humano possui válvulas mecânicas artificiais feitas de titânio biológico.",
                "As artérias e as veias realizam as mesmas funções idênticas sem nenhuma diferença anatômica.",
                "O sangue nunca sai do coração, permanecendo estocado nos ventrículos a vida inteira."
            ],
            "A",
            "A circulação completa impede a contaminação do sangue oxigenado pelo sangue desoxigenado nas cavidades cardíacas, maximizando a eficiência de entrega de $O_2$."
        ),
        (
            "Em relação à respiração celular, qual é a interdependência funcional existente entre o sistema circulatório e o sistema digestório?",
            [
                "O sistema digestório quebra e absorve os carboidratos na forma de glicose, e o sistema circulatório transporta essa glicose até as mitocôndrias de todas as células corporais.",
                "O sistema circulatório fabrica os dentes e a língua para que o sistema digestório possa triturar a comida.",
                "O sistema digestório bombeia o sangue e o sistema circulatório secreta a bile ácida no duodeno.",
                "O sangue digere as fibras alimentares diretamente dentro dos pulmões através dos capilares alveolares.",
                "Ambos os sistemas operam de maneira completamente independente e nunca trocam substâncias entre si."
            ],
            "A",
            "A digestão converte macromoléculas em monômeros absorvíveis; o sistema vascular capta esses monômeros nas vilosidades e os distribui a todas as células."
        ),
        (
            "Por que os pacientes que realizam hemodiálise necessitam desse tratamento médico especializado várias vezes por semana?",
            [
                "Porque seus rins perderam a capacidade de filtrar o sangue, exigindo que uma máquina externa remova toxinas metabólicas, ureia e excesso de água do organismo.",
                "Porque a hemodiálise serve para trocar o coração defeituoso por um coração novo sem cirurgia.",
                "Porque o tratamento substitui a respiração pulmonar em pacientes que não conseguem bocejar.",
                "Porque a máquina de hemodiálise produz oxigênio gasoso diretamente nos ossos da pessoa.",
                "Porque o procedimento adiciona bactérias digestivas vivas dentro das veias dos braços."
            ],
            "A",
            "Na insuficiência renal terminal crônica, a hemodiálise substitui a filtração dos néfrons por meio de um rim artificial que filtra o sangue com membranas de diálise."
        ),
        (
            "Como o sistema circulatório colabora diretamente com o controle da temperatura corporal humana (termorregulação) em um ambiente muito quente?",
            [
                "Promovendo a vasodilatação dos capilares sanguíneos da pele, o que aumenta o fluxo de sangue periférico e dissipa calor para o ambiente por irradiação.",
                "Congelando o sangue do interior do coração para resfriar os ossos da caixa torácica.",
                "Interrompendo todos os batimentos cardíacos para anular a produção de calor metabólico.",
                "Direcionando todo o sangue exclusivamente para o interior do estômago durante o calor.",
                "Destruindo metade das hemácias do sangue para reduzir a espessura do tecido vascular."
            ],
            "A",
            "A dilatação dos vasos cutâneos desvia sangue aquecido para a superfície do corpo, facilitando a perda de calor para o meio ambiente e apoiando o suor."
        ),
        (
            "No mecanismo de feedback homeostático, quando os rins percebem uma redução prolongada no fluxo de sangue que neles penetra (queda de pressão arterial), eles respondem:",
            [
                "Liberando sinais bioquímicos enzimáticos (renina) que induzem vasoconstrição arterial e retenção renal de sódio e água para restabelecer a pressão sistêmica.",
                "Parando de fabricar urina para sempre e dissolvendo os próprios ureteres no abdômen.",
                "Estimulando os pulmões a expulsar todo o ar tóxico retido na cavidade craniana.",
                "Convertendo o sangue venoso em gordura sólida nas veias cavas do pescoço.",
                "Empurrando a bexiga urinária para fora da cavidade pélvica através da uretra."
            ],
            "A",
            "A queda na perfusão renal ativa o sistema renina-angiotensina-aldosterona, provocando constrição vascular e retenção hidrossalina para recuperar a pressão arterial."
        )
    ]

    dificeis = [
        (
            r"O endotélio capilar e a lâmina basal glomerular dos rins formam uma barreira de filtração altamente seletiva dotada de propriedades biomecânicas e eletrostáticas. Essa barreira é composta pelo endotélio fenestrado, pela lâmina basal rica em heparansulfato negativamente carregado e pelos podócitos com fendas de filtração com diafragmas proteicos (nefrina e podocina). Na 'Síndrome Nefrótica', ocorre a perda imunológica das cargas negativas da lâmina basal e lesão dos podócitos. Sob a óptica da biofísica e da fisiopatologia renal, quais são as consequências diretas sobre a permeabilidade glomerular e sobre a pressão coloidosmótica (oncótica) do plasma sanguíneo?",
            [
                r"A perda da eletronegatividade da barreira glomerular abole a repulsão eletrostática contra a albumina sérica, resultando em proteinúria maciça; a queda drástica da concentração plasmática de albumina despenca a pressão coloidosmótica capilar sistêmica, provocando extravasamento maciço de líquido para o interstício e edema periférico generalizado (anasarca).",
                "A barreira glomerular calcifica-se impedindo a passagem de água, fazendo o volume de urina saltar para cinquenta litros de água pura a cada dez minutos.",
                "A lesão dos podócitos faz o sangue coagular em pedras dentro dos pulmões impedindo a respiração alveolar e a digestão de amido.",
                "A ausência de cargas elétricas atrai todo o oxigênio arterial para o interior da bexiga urinária, tornando o sangue hipóxico e efervescente.",
                "Os glomérulos passam a sintetizar glicose pura a partir do colesterol, eliminando a necessidade de ingestão alimentar de carboidratos."
            ],
            "A",
            r"Seletividade eletrostática e ultrafiltração glomerular: Em condições normais, a albumina plasmática possui raio molecular limítrofe (~3,6 nm) que permitiria sua filtração física parcial pelos poros de podócitos; entretanto, por possuir carga líquida negativa em pH fisiológico (pI $\approx 4{,}9$), ela é repelida eletrostaticamente pelas cargas aniônicas de sulfato de heparano da membrana basal glomerular. Na lesão podocitária (como na doença de lesão mínima ou glomerulopatia membranosa), o desnudamento dessas cargas negativas e a retração dos processos podocitários abrem caminho para a perda maciça de albumina na urina (proteinúria > 3,5 g/24h).",
            r"Equilíbrio de Starling e fisiopatologia do edema: A albumina é a principal responsável pela pressão coloidosmótica oncótica intravascular ($\pi_c \approx 28 \text{ mmHg}$), força que retém a água dentro dos capilares. Com a hipoalbuminemia severa decorrente da excreção urinária descontrolada, a $\pi_c$ desaba bruscamente para níveis inferiores a 15 mmHg. Rompe-se o equilíbrio de forças de Starling ($J_v = K_f [ (P_c - P_i) - \sigma (\pi_c - \pi_i) ]$), suplantando a drenagem linfática tecidual e transudando grandes volumes de plasma para os tecidos subcutâneos, periorbitais e cavidades serosas (ascite, derrame pleural e anasarca)."
        ),
        (
            r"A hemodinâmica do miocárdio e a contratilidade do ventrículo esquerdo são regidas pela Lei de Frank-Starling do Coração, que estabelece que, dentro de limites fisiológicos normais, quanto maior for o volume de sangue que retorna ao ventrículo durante a diástole (pré-carga/retorno venoso), maior será o estiramento das fibras miocárdicas e maior será a força de contração sistólica subsequente. Sob a ótica da biofísica sarcomérica, qual é o mecanismo molecular que fundamenta essa propriedade intrínseca do músculo cardíaco e o que ocorre quando o estiramento ultrapassa o limite ótimo fisiológico na miocardiopatia dilatada?",
            [
                r"O estiramento miocárdico moderado aproxima os filamentos finos de actina e grossos de miosina na distância tridimensional ideal para a formação máxima de pontes cruzadas e aumenta a sensibilidade da troponina C aos íons cálcio; contudo, na dilatação patológica excessiva, os filamentos desacoplam-se além da sobreposição ótima, colapsando a tensão gerada e deflagrando insuficiência cardíaca congestiva.",
                "O estiramento das fibras faz o miocárdio transformar suas mitocôndrias em alvéolos pulmonares microscópicos que geram oxigênio líquido puro.",
                "O coração estirado quebra as valvas cardíacas permitindo que o sangue venoso e o sangue arterial evaporem nos pulmões.",
                "A lei de Frank-Starling dita que corações muito cheios de sangue param de bater imediatamente para evitar o consumo de glicose pelos rins.",
                "O estiramento muscular faz com que os leucócitos da parede cardíaca ataquem e dissolvam os ossos do esterno para ganhar espaço torácico."
            ],
            "A",
            r"Base ultraestrutural sarcomérica de Frank-Starling: No sarcômero estriado miocárdico em repouso basal, o comprimento sarcomérico situa-se em torno de 1,8 a 2,0 $\mu\text{m}$, ligeiramente abaixo do ótimo de sobreposição de miofilamentos. O aumento do enchimento ventricular diastólico (maior volume diastólico final/pré-carga) distende os cardiomiócitos para cerca de 2,2 $\mu\text{m}$, otimizando geometricamente a aproximação lateral entre as cabeças de miosina e os sítios de ligação da actina (redução do espaçamento interfilamentos) e intensificando alostericamente a afinidade da troponina C pelos íons $Ca^{2+}$ citoplasmáticos, amplificando o volume sistólico ejetado.",
            r"Descompensação hemodinâmica na falência ventricular: Se o estiramento ventricular tornar-se cronicamente excessivo devido a sobrecarga volumétrica crônica ou miocardiopatia dilatada, o comprimento dos sarcômeros é forçado para além de 2,4 $\mu\text{m}$. Nessa conformação patológica, os filamentos finos de actina desprendem-se totalmente da zona central das pontes de miosina, ocorrendo desacoplamento mecânico. Conforme expresso pela curva de função ventricular descendente, a força contrátil sistólica desaba, a fração de ejeção cai drasticamente (< 35%), o sangue acumula-se retrogradamente nos pulmões gerando congestão e edema pulmonar agudo, e o débito cardíaco colapsa."
        ),
        (
            r"O aparelho justaglomerular renal, localizado no polo vascular de cada néfron no ponto de contato entre a arteríola aferente e o túbulo contorcido distal, atua como um complexo sensor mecanoquímico vital para a regulação sistêmica da pressão arterial e do volume plasmático. Descreva como as células da mácula densa e as células justaglomerulares reagem a uma queda na taxa de filtração glomerular decorrente de hemorragia grave e qual cascata endócrina é desencadeada até a produção de Angiotensina II e Aldosterona.",
            [
                r"A menor taxa de filtração reduz a entrega de cloreto de sódio ($NaCl$) à mácula densa, sinalizando às células justaglomerulares a secreção de renina na circulação; a renina cliva o angiotensinogênio hepático em Angiotensina I, convertida nos capilares pulmonares pela ECA em Angiotensina II, que induz potente vasoconstrição sistêmica e estimula o córtex adrenal a secretar aldosterona para retenção renal de sódio e água.",
                "A mácula densa congela a arteríola aferente impedindo que o sangue volte para o coração até que a pessoa ingira água do mar concentrada.",
                "As células renais produzem pepsina e ácido clorídrico diretamente no sangue para quebrar as hemácias venosas e fabricar oxigênio.",
                "O aparelho justaglomerular converte todo o plasma do rim em ureia sólida para fechar os ferimentos da hemorragia por cristalização.",
                "A queda de pressão faz o córtex adrenal secretar insulina em excesso para transformar a urina residual em glicogênio hepático."
            ],
            "A",
            r"Detecção mecanoquímica no néfron: Em vigência de choque hipovolêmico por hemorragia, a pressão de perfusão na arteríola aferente renal desaba, desacelerando a taxa de filtração glomerular (TFG). O fluxo tubular lento permite que o ramo espesso ascendente da alça de Henle reabsorva quase todo o soluto antes que ele alcance o túbulo distal; portanto, o fluido tubular que chega à mácula densa contém baixa concentração de $Na^+$ e $Cl^-$. Os cotransportadores $Na^+-K^+-2Cl^-$ da mácula densa captam menos íons, despolarizando a membrana e inibindo a liberação de adenosina, o que estimula por via de prostaglandinas ($PGE_2$) as células justaglomerulares vizinhas a secretarem a enzima renina na arteríola aferente.",
            r"Eixo hormonal sistêmico renina-angiotensina-aldosterona: A renina plasmática cliva o decapeptídeo angiotensinogênio (sintetizado pelo parênquima hepático), gerando a Angiotensina I. Nos leitos vasculares (primordialmente pelo endotélio capilar pulmonar), a Enzima Conversora de Angiotensina (ECA) converte Angiotensina I no octapeptídeo altamente biologicamente ativo Angiotensina II. A Angiotensina II atua nos receptores $AT_1$ promovendo vigorosa vasoconstrição arteriolar sistêmica (elevando a resistência periférica) e vasoconstrição seletiva da arteríola eferente glomerular (preservando a pressão capilar glomerular intrínseca e a filtração). Além disso, ela atua na zona glomerulosa do córtex da glândula adrenal promovendo a síntese de aldosterona, que estimula transportadores de sódio nos ductos coletores renais, promovendo retenção de água e sódio para restabelecer a volemia e a homeostase circulatória."
        ),
        (
            r"O transporte tubular renal na alça de Henle funciona por meio de um sofisticado sistema biofísico de multiplicação por contracorrente entre seus ramos descendente e ascendente, operando em estreita associação com a rede vascular dos 'vasa recta'. Como a permeabilidade diferencial desses ramos tubulares à água e aos eletrólitos estabelece um gradiente osmótico medular hiperosmolar profundo (atingindo até 1.200 mOsm/L na papila renal) e qual é a importância desse mecanismo na concentração da urina mediada pelo Hormônio Antidiurético (ADH)?",
            [
                r"O ramo descendente é altamente permeável à água e impermeável a solutos, enquanto o ramo ascendente espesso transporta ativamente $Na^+$, $K^+$ e $Cl^-$ para o interstício sendo impermeável à água; essa hiperosmolaridade medular acumulada permite que, sob ação do ADH, os ductos coletores reabsorvam água passivamente para o interstício concentrando a urina ao máximo.",
                "O ramo descendente bombeia oxigênio líquido puro para os ureteres enquanto o ramo ascendente absorve toda a ureia para fabricar glicose.",
                "A alça de Henle transforma o sangue em gelo cristalino para evitar a proliferação bacteriana no interior da bexiga urinária.",
                "O gradiente osmótico serve apenas para atrair leucócitos do baço e convertê-los em cálcio ósseo nas pirâmides renais.",
                "O sistema de contracorrente faz com que os rins eliminem 100% dos nutrientes ingeridos diretamente na uretra sem reabsorção."
            ],
            "A",
            r"Arquitetura funcional e permeabilidade seletiva da alça de Henle: O ramo descendente fino da alça de Henle expressa alta densidade de canais de aquaporina-1 (AQP-1) e quase nenhum transportador de íons, sendo altamente permeável à água e impermeável ao cloreto de sódio. Conforme o fluido mergulha na medula renal hiperosmolar, a água é extraída por osmose para o interstício e absorvida pelos vasa recta, concentrando o fluido tubular até ~1.200 mOsm/L na curvatura. Ao passar para o ramo ascendente espesso, o cenário inverte-se: o epitélio torna-se completamente impermeável à água e expressa vigorosamente o cotransportador apical $Na^+-K^+-2Cl^-$ (NKCC2), bombeando ativamente solutos para o interstício sem que a água o acompanhe.",
            r"Multiplicação osmótica e o papel regulador do ADH: A contínua extrusão de sal no ramo ascendente gera um gradiente transversal de cerca de 200 mOsm/L que é multiplicado longitudinalmente pelo fluxo em contracorrente, acumulando solutos na medula profunda e deixando o fluido que deixa a alça hipoosmolar (~100 mOsm/L). Esse interstício medular intensamente concentrado cria uma força motriz osmótica formidável. Quando o encéfalo detecta desidratação e a neuro-hipófise secreta o ADH (vasopressina), este liga-se a receptores $V_2$ basolaterais nos ductos coletores, inserindo canais de aquaporina-2 (AQP-2) em sua membrana apical. A água intraluminal atravessa avassaladoramente para o interstício medular hiperosmolar, gerando urina altamente concentrada e minimizando perdas hídricas corporais."
        ),
        (
            r"O choque séptico é uma manifestação extrema da resposta imune desregulada a uma infecção bacteriana sistêmica, caracterizada pelo extravasamento generalizado de toxinas microbianas (como o lipopolissacarídeo - LPS de bactérias gram-negativas) que ativam macrófagos e células endoteliais vasculares. Essas células liberam quantidades massivas de citocinas inflamatórias ($TNF-\alpha$, $IL-1$) que induzem a expressão ectópica da enzima óxido nítrico sintase induzível (iNOS) em todo o leito vascular arterial e capilar. Quais são as repercussões hemodinâmicas catastróficas desse processo sobre o tônus vascular, a resistência vascular periférica e a perfusão dos órgãos nobres?",
            [
                r"A síntese descontrolada de óxido nítrico deflagra vasodilatação arterial sistêmica extrema e refratária com colapso da resistência vascular periférica e hipotensão arterial severa; associada ao aumento patológico da permeabilidade capilar endotelial com extravasamento de plasma, a perfusão tecidual desaba, culminando em disfunção de múltiplos órgãos e falência renal aguda.",
                "O choque séptico provoca vasoconstrição total instantânea de todas as artérias corporais elevando a pressão arterial a mais de mil mmHg.",
                "A sepse faz com que os leucócitos devorem todo o miocárdio ventricular transformando o coração em um saco de ar gasoso vazio.",
                "As bactérias utilizam o óxido nítrico para congelar o plasma sanguíneo e transformá-lo em uma massa de açúcar sólida nas veias.",
                "A infecção interrompe a produção de urina porque as bactérias consomem toda a água corporal por respiração anaeróbia na bexiga."
            ],
            "A",
            r"Bioquímica endotelial e superexpressão de óxido nítrico: A ligação do LPS e citocinas inflamatórias aos receptores Toll-like (TLR4) ativa o fator de transcrição nuclear $NF-\kappa B$, induzindo a transcrição contínua da enzima iNOS nas células endoteliais e na musculatura lisa vascular. Diferente da isoforma constitutiva (eNOS), a iNOS produz quantidades micromolares contínuas de óxido nítrico ($NO$). O $NO$ difunde-se para a musculatura lisa vascular e estimula vigorosamente a guanilato ciclase solúvel, elevando os níveis intracelulares de $GMP$ cíclico ($cGMP$), ativando a proteína quinase G (PKG) e forçando a desfosforilação das cadeias leves de miosina com relaxamento muscular irreversível.",
            r"Colapso hemodinâmico e choque distributivo: Essa vasodilatação paralisante destrói o tônus vascular arteriolar em todos os órgãos simultaneamente, provocando queda vertical na Resistência Vascular Periférica Total (RPT). Concomitantemente, as citocinas desorganizam as junções aderentes endoteliais (VE-caderinas), permitindo que litros de plasma rico em albumina extravasem para o interstício (choque distributivo com hipovolemia relativa severa). Mesmo que o miocárdio tente compensar acelerando a frequência cardíaca (taquicardia), a pressão arterial média cai abaixo de 65 mmHg, cessando o gradiente de filtração glomerular nos rins e a perfusão coronariana e encefálica, desencadeando anóxia celular e falência orgânica múltipla refratária."
        ),
        (
            r"O sistema de condução intrínseco do coração humano é composto por uma rede especializada de células miocárdicas autoexcitáveis (nó sinoatrial, nó atrioventricular, feixe de His e fibras de Purkinje). Em um eletrocardiograma (ECG) convencional de doze derivações, o traçado elétrico clássico decompõe-se na onda P, no complexo QRS e na onda T. Sob a biofísica eletrofisiológica celular, correlacione cada uma dessas deflexões elétricas com a despolarização/repolarização das câmaras cardíacas e explique a função mecânica do atraso fisiológico de condução que ocorre no nó atrioventricular.",
            [
                r"A onda P reflete a despolarização dos átrios, o complexo QRS representa a rápida despolarização dos ventrículos e a onda T corresponde à repolarização ventricular; o atraso de condução no nó atrioventricular (~0,12 s) é crucial para permitir que os átrios completem sua contração mecânica e esvaziem todo o seu sangue nos ventrículos antes do início da sístole ventricular.",
                "A onda P representa o enchimento de ar nos pulmões, o complexo QRS indica a digestão de proteínas no estômago e a onda T é a filtração da urina.",
                "As ondas do ECG registram apenas o ruído mecânico do atrito das costelas contra a parede torácica durante a expiração forçada.",
                "A onda P representa a contração da bexiga urinária, o complexo QRS é o fechamento dos néfrons e a onda T indica a hemostasia das plaquetas.",
                "O atraso no nó atrioventricular serve para que o cérebro possa desligar o batimento cardíaco durante os períodos de sono profundo."
            ],
            "A",
            r"Eletrofisiologia iônica e gênese das ondas no ECG: O nó sinoatrial despolariza espontaneamente devido à corrente de marcapasso ($I_f$). A onda de despolarização varre o sincício atrial, registrada como a onda P no ECG de superfície. Ao atingir o nó atrioventricular (nó AV), a propagação do potencial de ação desacelera dramaticamente (de cerca de 1 m/s nos átrios para 0,05 m/s no nó AV) devido ao reduzido diâmetro das células nodais e à escassez de junções comunicantes (*gap junctions* conexina-43). Ultrapassado o nó AV, a onda ganha o feixe de His e a rede de Purkinje (velocidade de até 4 m/s), despolarizando maciçamente a musculatura ventricular de dentro para fora (endocárdio para epicárdio), gerando o complexo QRS. Por fim, a saída prolongada de íons potássio ($K^+$) na fase 3 do potencial miocárdico restaura o potencial de repouso dos ventrículos, desenhando a onda T de repolarização ventricular.",
            r"Acoplamento excitação-contração e sincronia hemodinâmica: A lentidão milimétrica da condução no nó atrioventricular gera um intervalo fisiológico (intervalo PR, de cerca de 120 a 200 milissegundos). Essa pausa temporal é um primor da biomecânica evolutiva: se os ventrículos despolarizassem instantaneamente junto com os átrios, eles contrairiam contra valvas atrioventriculares fechadas, interrompendo o ciclo hemodinâmico. O retardo permite que a contração mecânica atrial ('chute atrial') termine confortavelmente, ejetando os últimos 20% a 30% do volume diastólico final para os ventrículos relaxados. Somente após a perfeita repleção ventricular, a onda atinge o ápice do miocárdio ventricular, deflagrando a sístole vigorosa que fecha as valvas mitral e tricúspide e abre as semilunares rumo à aorta e pulmonar."
        ),
        (
            r"A formação de placas ateroscleróticas (aterosclerose) no endotélio das artérias coronárias é o mecanismo patogênico central da Cardiopatia Isquêmica e do Infarto Agudo do Miocárdio. O processo tem início com a disfunção endotelial provocada por fatores de risco (tabagismo, hipertensão, diabetes), permitindo a penetração e oxidação de partículas de lipoproteínas de baixa densidade ($LDL$) na camada íntima arterial. Como monócitos sanguíneos, macrófagos teciduais e células musculares lisas interagem na formação da placa de ateroma e qual evento físico-químico agudo culmina na oclusão trombótica total do vaso?",
            [
                r"Macrófagos fagocitam as partículas oxidadas de $LDL$ tornando-se células espumosas que formam a estria lipídica e liberam citocinas; células musculares lisas migram e secretam matriz colágena formando uma capa fibrosa; a ruptura mecânica dessa capa instável expõe o núcleo lipídico e fator tecidual subendotelial ao sangue, ativando adesão plaquetária maciça e a cascata de coagulação, formando um trombo oclusivo agudo.",
                "A aterosclerose é provocada por bactérias bucais que viajam pelas artérias coronárias e constroem dentes microscópicos dentro do miocárdio.",
                "O infarto agudo ocorre quando o paciente consome sal de cozinha puro que se cristaliza em blocos de halita dentro da artéria aorta.",
                "As placas de ateroma são formadas exclusivamente por bolhas de gás oxigênio retidas que explodem durante momentos de estresse físico.",
                "A camada íntima das artérias coronárias rompe-se porque os pulmões aspiram poeira de vidro que perfura o pericárdio parietal."
            ],
            "A",
            r"Imunopatogênese da placa ateromatosa: A retenção crônica de partículas de $LDL$ na camada subendotelial da túnica íntima submete os lipídios ao estresse oxidativo por radicais livres, gerando $ox-LDL$. O endotélio ativado expressa moléculas de adesão leucocitária (VCAM-1 e ICAM-1) e quimiocinas (MCP-1), atraindo monócitos circulantes que diapetesem para a íntima e diferenciam-se em macrófagos. Esses macrófagos expressam receptores *scavenger* (como CD36 e SR-A), englobando quantidades desmedidas de colesterol oxidado sem controle por retroalimentação negativa, transformando-se nas clássicas células espumosas (*foam cells*), que compõem o cerne lipídico necrótico.",
            r"Instabilidade de placa e trombose coronariana: Fatores quimiotáticos e fatores de crescimento estimulam células musculares lisas da túnica média a proliferarem e migrarem para a íntima, sintetizando colágeno para tecer uma capa fibrosa protetora sobre o cerne lipídico necrótico. No entanto, macrófagos ativados secretam metaloproteinases de matriz (MMPs) que degradam o colágeno intersticial, tornando a capa fibrosa tênue e instável. Submetida a picos de estresse de cisalhamento hemodinâmico, a capa fibrosa rompe-se ou sofre fissura. O sangue luminal entra em contato violento com o núcleo ateromatoso rico em fator tecidual pró-coagulante e colágeno subendotelial. As plaquetas aderem aos receptores $GP\,Ib/IX$ e ativam receptores $GP\,IIb/IIIa$, ligando-se à fibrina formada pela trombina. Um trombo hemostático maciço cresce em minutos no lúmen coronariano, bloqueando o fluxo sanguíneo distal, privando o miocárdio de oxigênio e desencadeando a necrose isquêmica transmural (infarto agudo do miocárdio)."
        ),
        (
            r"O catabolismo hepático de aminoácidos gera íons amônio ($NH_4^+$) extremamente neurotóxicos, cujo acúmulo no sangue causa encefalopatia hepática grave com edema cerebral e coma. Para evitar essa toxicidade sistêmica, os hepatócitos coordenam o Ciclo da Ureia (ou Ciclo da Ornitina), distribuído compartimentalmente entre a matriz mitocondrial e o citoplasma celular. Descreva sucintamente como o ciclo converte dois átomos de nitrogênio em uma molécula de ureia solúvel e atóxica, e explique por que a ureia é uma molécula perfeitamente adaptada para a excreção renal.",
            [
                r"O ciclo consome dois nitrogênios (um oriundo do amônio livre via Carbamoil-Fosfato Sintetase I mitocondrial e outro doado pelo aminoácido aspartato no citoplasma), condensando-os com bicarbonato para formar ureia; a ureia é uma molécula pequena, neutra, altamente solúvel e atóxica, que pode ser transportada no plasma em concentrações elevadas e filtrada livremente pelos néfrons.",
                "O ciclo da ureia ocorre dentro dos pulmões e utiliza o gás oxigênio para queimar as proteínas transformando-as em fumaça de dióxido de carbono.",
                "O fígado quebra o amônio em ferro puro que é transportado pelas veias para alimentar as hemácias do sangue venoso.",
                "Os hepatócitos utilizam a amônia para sintetizar ácido clorídrico concentrado que é lançado diretamente nas artérias renais.",
                "A amônia é convertida em ácido úrico sólido que se acumula no cérebro para dar firmeza às sinapses neuronais dos vertebrados."
            ],
            "A",
            r"Bioquímica compartmentalizada do Ciclo da Ureia: A amônia gerada pela desaminação oxidativa de aminoácidos (como glutamato) é canalizada na matriz mitocondrial dos hepatócitos. A enzima regulatória Carbamoil-Fosfato Sintetase I (CPS I), ativada alostericamente por N-acetilglutamato, consome duas moléculas de ATP para condensar o íon amônio ($NH_4^+$) com bicarbonato ($HCO_3^-$), sintetizando carbamoil-fosfato. Este doa seu grupo carbamoil à ornitina via ornitina transcarbamilase (OTC), gerando citrulina, que é exportada para o citoplasma. No citoplasma, a argininosuccinato sintetase condensa citrulina com aspartato (que doa o segundo nitrogênio da ureia). Em seguida, a argininosuccinato liase cliva o composto em fumarato (que alimenta o ciclo de Krebs) e arginina. Por fim, a arginase hidrolisa a arginina, liberando uma molécula de ureia e regenerando a ornitina, que retorna à mitocôndria para reiniciar o ciclo.",
            r"Propriedades físico-químicas e excreção renal da ureia: A ureia ($CO(NH_2)_2$) é um composto orgânico diamida perfeitamente adaptado para a excreção de escórias em vertebrados terrestres: é eletricamente neutra em pH corporal, não possui carga polar que desestabilize equilíbrios ácido-base, possui toxicidade celular ordens de grandeza inferior à da amônia livre e apresenta solubilidade extrema em água ($> 1.000 \text{ g/L}$). No plasma, ela trafega livremente sem necessidade de carreadores proteicos. Nos rins, a molécula de ureia é filtrada sem qualquer impedimento glomerular nos néfrons e sofre reabsorção e secreção controladas por carreadores específicos (UT-A1 e UT-A2 nos túbulos coletores), contribuindo de forma decisiva para a hiperosmolaridade do interstício medular profundo antes de ser eliminada na urina final."
        ),
        (
            r"Em pacientes portadores de Hipertensão Arterial Sistêmica crônica descontrolada, a sobrecarga de pressão imposta continuamente ao coração induz remodelamento miocárdico conhecido como 'Hipertrofia Ventricular Esquerda Concêntrica'. De acordo com a Lei de Laplace para estruturas esferoidais de paredes espessas ($\sigma = \frac{P \cdot r}{2h}$, onde $\sigma$ é a tensão sistólica na parede, $P$ é a pressão intraventricular, $r$ é o raio interno da cavidade e $h$ é a espessura da parede do miocárdio), qual é o objetivo adaptativo biofísico dessa resposta hipertrófica e por que, em longo prazo, ela se torna deletéria para a perfusão coronariana?",
            [
                r"O aumento da espessura parietal ($h$) serve para contrabalancear o aumento crônico da pressão sistólica ($P$) e normalizar a tensão parietal ($\sigma$); contudo, em longo prazo, o miocárdio espessado comprime mecanicamente os vasos coronarianos intramurais durante a sístole, eleva o consumo de oxigênio e reduz a complacência diastólica, deflagrando isquemia subendocárdica e insuficiência cardíaca diastólica.",
                "A hipertrofia concêntrica serve para esvaziar todo o sangue do coração permitindo que a pessoa viva sem batimentos cardíacos.",
                "O aumento da parede ventricular esquerda serve para resfriar as costelas que sofrem superaquecimento pela hipertensão arterial.",
                "A lei de Laplace dita que corações hipertrofiados transformam as artérias coronárias em tubos ósseos imunes a placas de ateroma.",
                "O miocárdio se espessa para absorver o oxigênio atmosférico diretamente através da musculatura torácica sem usar os pulmões."
            ],
            "A",
            r"Fundamentação biofísica de Laplace na hipertrofia concêntrica: A tensão na parede do miocárdio ($\sigma$) representa a pós-carga mecânica contra a qual as fibras musculares trabalham. Quando a resistência vascular sistêmica aumenta (hipertensão), a pressão intraventricular ($P$) necessária para abrir a valva aórtica salta de 120 para 180 ou 200 mmHg. Pela equação de Laplace ($\sigma = P \cdot r / 2h$), se a geometria permanecesse constante, a tensão $\sigma$ explodiria, inviabilizando a ejeção. Como resposta genômica ao estresse mecânico, os cardiomiócitos adicionam novos sarcômeros em paralelo, resultando em expressivo aumento na espessura da parede miocárdica ($h$). O aumento do denominador compensa a alta pressão $P$, restabelecendo a tensão parietal normal às custas de hipertrofia concêntrica.",
            r"Fisiopatologia da isquemia coronariana e disfunção diastólica: Embora normalize momentaneamente a pós-carga mecânica, essa hipertrofia cobra um preço metabólico desastroso. A neoformação de capilares coronarianos não acompanha a hipertrofia celular (descompasso angiogênico), aumentando a distância de difusão de oxigênio. As artérias coronárias perfundem o miocárdio ventricular esquerdo quase exclusivamente durante a diástole; com a parede ventricular extremamente rígida e não complacente, a pressão diastólica final do ventrículo esquerdo sobe bruscamente, comprimindo os leitos vasculares da camada subendocárdica e reduzindo o gradiente de perfusão coronariana ($P_{\text{aorta, diástole}} - P_{\text{VE, diástole}}$). O miocárdio entra em déficit energético crônico com fibrose intersticial reativa, culminando em arritmias ventriculares, angina pectoris aos mínimos esforços e insuficiência cardíaca com fração de ejeção preservada (ICFEp)."
        ),
        (
            r"A eritropoietina (EPO) é um hormônio glicoproteico produzido primordialmente pelas células intersticiais peritubulares do córtex renal em resposta a variações na oxigenação tecidual. Quando um indivíduo viaja para altitudes elevadas ou sofre de hipóxia crônica, como o fator de transcrição induzido por hipóxia (HIF-1) atua no núcleo das células renais estimulando a síntese de EPO e qual é a ação desse hormônio sobre os progenitores eritroides na medula óssea vermelha?",
            [
                r"Em hipóxia, a degradação proteassomal do HIF-1$\alpha$ é bloqueada pela inativação de prolil-hidroxilases dependentes de oxigênio, permitindo que o HIF-1 ative o promotor do gene da EPO; no compartimento medular, a EPO liga-se a receptores específicos de proeritroblastos impedindo sua apoptose e acelerando a diferenciação em reticulócitos e hemácias maduras.",
                "O HIF-1 estimula as células renais a transformar ureia em sangue novo diretamente no interior dos túbulos coletores da bexiga.",
                "A eritropoietina é secretada nos pulmões e atua destruindo os glóbulos vermelhos velhos para economizar oxigênio nos tecidos.",
                "O hormônio EPO converte as plaquetas em hemácias dentro do estômago sob estímulo do ácido clorídrico gástrico.",
                "Em altitudes elevadas o rim para de produzir urina e usa a água economizada para fabricar leucócitos na cavidade pélvica."
            ],
            "A",
            r"Sensor molecular de oxigênio renal e via HIF-1$\alpha$: As células fibroblásticas intersticiais do córtex renal funcionam como os mais precisos sensores de hipóxia do organismo. Em normóxia celular, enzimas prolil-hidroxilases (PHD) utilizam o oxigênio molecular ($O_2$) e 2-oxoglutarato para hidroxilar resíduos específicos de prolina na subunidade citoplasmática HIF-1$\alpha$. A proteína de von Hippel-Lindau (pVHL) reconhece a HIF-1$\alpha$ hidroxilada e atua como uma ubiquitina ligase E3, direcionando-a para destruição imediata no proteassomo 26S (meia-vida inferior a 5 minutos). Quando a $P_{O_2}$ peritubular cai, as enzimas PHD tornam-se inativas pela falta do substrato $O_2$. O HIF-1$\alpha$ estabiliza-se, acumula-se no citosol e transloca-se para o núcleo, dimerizando com a subunidade constitutiva HIF-1$\beta$ e ligando-se a Elementos de Resposta à Hipóxia (HRE) no promotor do gene da eritropoietina, deflagrando transcrição massiva de mRNA de EPO.",
            r"Eritropoiese medular e expansão da massa globular: A EPO glicosilada é secretada na circulação e atinge a medula óssea hematopoiética, ligando-se ao receptor transmembrana de eritropoietina (EPOR) na superfície das unidades formadoras de colônias eritroides (CFU-E) e proeritroblastos. Essa ligação deflagra a via de fosforilação JAK2/STAT5, que induz a transcrição de proteínas antiapoptóticas (como Bcl-xL), resgatando milhões de progenitores da morte celular programada. Esses precursores aceleram sua proliferação celular, acumulam centenas de milhões de moléculas de hemoglobina, expelem o núcleo celular e diferenciam-se em reticulócitos anucleados que entram na circulação sinusoidal em 3 a 5 dias. Ao maturar em eritrócitos funcionais, a concentração de hemoglobina e o hematócrito elevam-se, restabelecendo a capacidade de transporte de $O_2$ sanguíneo e completando o circuito de retroalimentação negativa homeostática."
        ),
        (
            r"Na microcirculação capilar sistêmica, a troca contínua de água e pequenos solutos entre o plasma intravascular e o líquido intersticial extravascular é descrita matematicamente pela Equação de Starling: $J_v = K_f \cdot [ (P_c - P_i) - \sigma \cdot (\pi_c - \pi_i) ]$, onde $P_c$ e $P_i$ são as pressões hidrostáticas capilar e intersticial, e $\pi_c$ e $\pi_i$ são as pressões coloidosmóticas oncóticas capilar e intersticial. O que ocorre com as forças hidrostáticas e com a dinâmica de filtração/reabsorção capilar em um indivíduo com 'Insuficiência Cardíaca Congestiva Direita', em que há estagnação venosa com elevação drástica da pressão nas veias cavas?",
            [
                r"A elevação da pressão venosa central transmite-se retrogradamente até a extremidade venosa dos capilares sistêmicos, elevando drasticamente a pressão hidrostática capilar ($P_c$); essa sobrecarga pressórica supera amplamente a pressão oncótica ($\pi_c$), intensificando a ultrafiltração de líquido para o interstício e gerando edema periférico gravitacional nas pernas e ascite hepática.",
                "A insuficiência cardíaca direita faz o sangue venoso secar completamente tornando os vasos sanguíneos vazios e transparentes.",
                "A pressão nas veias cavas desaba para zero absoluto impedindo que qualquer líquido saia dos capilares para os tecidos periféricos.",
                "O aumento da pressão venosa estimula os capilares a absorver todo o líquido das células transformando o corpo em um bloco desidratado.",
                "O coração direito passa a bombear sangue arterial puro para a bexiga urinária causando micção efervescente de oxigênio."
            ],
            "A",
            r"Transmissão retrógrada hemodinâmica na falência ventricular direita: Quando o ventrículo direito perde sua capacidade contrátil sistólica (seja por infarto de ventrículo direito ou por hipertensão pulmonar crônica/cor pulmonale), ele torna-se incapaz de ejetar o retorno venoso adequadamente. O sangue acumula-se no átrio direito, elevando a Pressão Venosa Central (PVC) de níveis basais normais (2 a 6 mmHg) para valores patológicos superiores a 15 ou 20 mmHg. Essa sobrepressão transmite-se retrogradamente pelas veias cavas superior e inferior até as vênulas e capilares periféricos de todo o território sistêmico.",
            r"Desbalanço de Starling e gênese do edema dependente e hepático: No leito microvascular, a extremidade venosa capilar — onde normalmente a pressão hidrostática ($P_c \approx 15 \text{ mmHg}$) é menor que a pressão oncótica ($\pi_c \approx 28 \text{ mmHg}$), favorecendo a reabsorção líquida — passa a registrar valores de $P_c$ que atingem 25 a 30 mmHg. Pela equação de Starling, a pressão líquida de filtração torna-se positiva ao longo de praticamente toda a extensão do capilar. O volume de fluido transudado excede em muito a capacidade de transporte dos vasos linfáticos. Sob ação da gravidade, o líquido acumula-se no tecido celular subcutâneo dos membros inferiores (edema maleolar e pré-tibial com sinal de cacifo positivo). Nos sinusoides hepáticos, onde o endotélio é fenestrado, o extravasamento massivo de linfa na cápsula de Glisson extravasa para o peritônio, gerando ascite e hepatomegalia congestiva dolosa."
        ),
        (
            r"A regulação fina do volume extracelular e da excreção renal de sódio é modulada reciprocamente por dois peptídeos natriuréticos primordiais: o Peptídeo Natriurético Atrial (ANP, liberado pelos cardiomiócitos atriais) e o Peptídeo Natriurético Cerebral ou Tipo B (BNP, sintetizado pelos ventrículos cardíacos). Em um paciente hipervolêmico com sobrecarga de volume circulante que distende mecanicamente as paredes dos átrios e ventrículos, qual é o mecanismo molecular e renal pelo qual o ANP promove a excreção acelerada de sódio e água (natriurese e diurese)?",
            [
                r"O ANP liga-se a receptores de membrana acoplados à guanilato ciclase (NPR-A), elevando o $cGMP$ intracelular que dilata a arteríola aferente e contrai a arteríola eferente glomerular (aumentando a filtração), inibe os canais de sódio nos ductos coletores renais e bloqueia a secreção de renina e aldosterona.",
                "O ANP fecha completamente todos os néfrons dos rins para impedir a perda de água corporal em situações de inchaço.",
                "Os peptídeos natriuréticos atuam convertendo as fezes em urina sólida no interior do intestino grosso para esvaziar o abdômen.",
                "O hormônio atrial destrói a parede da bexiga urinária permitindo que a urina extravase diretamente para a circulação arterial.",
                "O BNP atua no cérebro desligando a sede e forçando os pulmões a eliminar três litros de sangue gasoso por expiração."
            ],
            "A",
            r"Liberação neuroendócrina por estiramento mecânico: Quando a volemia excessiva ou a congestão miocárdica distendem os miócitos dos átrios cardíacos (alongamento mecânico por sobrecarga pressórica/volumétrica), grânulos secretórios atriais realizam exocitose do Peptídeo Natriurético Atrial (ANP), um peptídeo cíclico de 28 aminoácidos. Paralelamente, os ventrículos submetidos a estresse transmural sintetizam e clivam o proBNP, liberando o BNP biologicamente ativo.",
            r"Ação celular renal, hemodinâmica glomerular e natriurese: O ANP atua no receptor de natriurético tipo A (NPR-A) presente nas células glomerulares e tubulares, cujo domínio intracelular possui atividade enzimática guanilil ciclase intrínseca. A formação acelerada de $cGMP$ e a ativação da proteína quinase G (PKG) induzem vasodilatação seletiva da arteríola aferente glomerular combinada à vasoconstrição reflexa da arteríola eferente. Esse arranjo biomecânico eleva substancialmente a pressão hidrostática intraglomerular, aumentando expressivamente o ritmo de filtração glomerular (TFG). Concomitantemente nos túbulos contorcidos e ductos coletores medulares, o $cGMP$ inibe diretamente a reabsorção de sódio pelos canais epiteliais de sódio (ENaC) e bloqueia a síntese e exocitose de renina pelas células justaglomerulares e de aldosterona pela adrenal. O resultado coordenado é a natriurese profusa acompanhada por diurese osmótica de água livre, aliviando a sobrecarga volumétrica cardíaca."
        ),
        (
            r"O endotélio vascular é um órgão metabólico dinâmico que sintetiza e secreta agentes vasoativos antagônicos para modular o tônus e a integridade vascular: agentes vasodilatadores e antiagregantes (como o óxido nítrico - $NO$ e a prostaciclina - $PGI_2$) versus agentes vasoconstritores potentes (como a Endotelina-1 - ET-1). Em condições patológicas crônicas como a Hipertensão Arterial Pulmonar idiopática grave, como o desequilíbrio entre essas substâncias vasoativas conduz ao remodelamento vascular proliferativo com hipertrofia da camada média e obliteração dos ramos arteriolares pulmonares?",
            [
                r"Ocorre uma acentuada queda na biodisponibilidade de óxido nítrico e prostaciclina associada à superexpressão de Endotelina-1; a hiperativação dos receptores $ET_A$ e $ET_B$ na musculatura lisa vascular desencadeia vasoconstrição pulmonar persistente, proliferação desregulada de células musculares lisas e fibrose endotelial com formação de lesões plexiformes obliterantes.",
                "A endotelina-1 congela os brônquios impedindo que o ar entre nos pulmões, forçando o coração a bombear ar sólido.",
                "A queda do óxido nítrico faz o sangue venoso se transformar em ácido sulfúrico concentrado destruindo as costelas do tórax.",
                "A hipertensão pulmonar é provocada exclusivamente por cristais de açúcar que entopem as artérias dos braços do paciente.",
                "O desequilíbrio de prostaciclinas faz com que o parênquima pulmonar se transforme em músculo estriado esquelético voluntário."
            ],
            "A",
            r"Etiopatogenia endotelial da hipertensão pulmonar: Em indivíduos com susceptibilidade genética (mutações no receptor BMPR2) ou sob insultos inflamatórios endoteliais, as células endoteliais da vasculatura pulmonar sofrem disfunção severa. Há pronunciada redução na transcrição e fosforilação da sintase de óxido nítrico endotelial (eNOS) e da prostaciclina sintase, colapsando as vias protetoras dependentes de $cGMP$ e $cAMP$, que promovem relaxamento vascular e exercem ação antiproliferativa basal sobre a musculatura adjacente.",
            r"Ação mitogênica da Endotelina-1 e lesões vasculares plexiformes: Concomitantemente, as células vasculares pulmonares passam a superexpressar e hipersecretar a Endotelina-1 (ET-1), o mais potente peptídeo vasoconstritor conhecido. A ET-1 liga-se aos receptores transmembrana acoplados à proteína G $ET_A$ e $ET_B$ expressos nas células musculares lisas vasculares pulmonares, deflagrando influxo maciço de cálcio via $IP_3$ e ativando cascatas de quinases mitogênicas (MAPK/ERK). Em vez de manterem seu fenótipo contrátil quiescente, as células musculares lisas desdiferenciam-se em fenótipo proliferativo/secretor, hipertrofiando a túnica média arterial. Há proliferação descontrolada de fibroblastos na adventícia e oclusão concêntrica da luz vascular por lesões plexiformes glomerulares fibróticas, elevando a Resistência Vascular Pulmonar a níveis proibitivos e levando o ventrículo direito à falência por cor pulmonale."
        ),
        (
            r"A filtração de glicose nos néfrons do rim humano é um exemplo clássico de transporte com taxa máxima de transporte tubular ($T_m$). Sob a ótica da fisiologia dos túbulos contorcidos proximais, como os cotransportadores de sódio-glicose tipo 2 (SGLT2) e tipo 1 (SGLT1) atuam na reabsorção desse carboidrato, por que indivíduos saudáveis têm glicosúria nula e o que ocorre com a glicemia e com a urina em um paciente com Diabetes Mellitus descompensado cuja glicemia ultrapassa o limiar renal (~180 mg/dL)?",
            [
                r"Em indivíduos sadios com glicemia basal, a carga filtrada de glicose é inferior à capacidade máxima de transporte dos carreadores SGLT2/SGLT1, sendo 100% reabsorvida; quando a glicemia excede o limiar tubular (~180 a 200 mg/dL), os carreadores atingem sua saturação cinética ($T_m$), e a glicose excedente permanece na luz tubular atuando como diurético osmótico, gerando glicosúria profusa, poliúria osmótica e desidratação secundária.",
                "Os cotransportadores SGLT2 transformam a glicose filtrada em ácido clorídrico dentro da bexiga para queimar bactérias infecciosas.",
                "Em diabéticos a glicose sanguínea transforma-se em gordura pura que entope os ureteres impedindo qualquer saída de líquido.",
                "O rim sadio excreta 100% da glicose filtrada porque as células humanas não utilizam açúcar para obter energia metabólica.",
                "O limiar renal de glicose é infinito, de modo que nenhum ser humano elimina glicose na urina mesmo com dez mil mg/dL de sangue."
            ],
            "A",
            r"Bioquímica do transporte ativo secundário na borda em escova: No túbulo contorcido proximal (segmentos S1 e S2), o cotransportador apical SGLT2 (alta capacidade e baixa afinidade) acopla o influxo de um íon de $Na^+$ ao influxo termodinamicamente desfavorável de uma molécula de glicose contra gradiente de concentração, aproveitando o gradiente eletroquímico gerado pela bomba basolateral de $Na^+/K^+$-ATPase. O transportador SGLT1 (segmento S3) capta o restante dos resíduos de glicose com estequiometria 2:1. Na membrana basolateral, transportadores de difusão facilitada (GLUT2 e GLUT1) devolvem a glicose reabsorvida aos capilares peritubulares, garantindo glicosúria zero em indivíduos normoglicêmicos normais.",
            r"Cinética de saturação ($T_m$) e diurese osmótica no Diabetes Mellitus: A taxa máxima teórica de reabsorção de glicose no néfron adulto ($T_m$) é de aproximadamente 375 mg/min. Conforme a glicemia plasmática sobe além do limiar renal (~180 a 200 mg/dL), a carga filtrada de glicose ultrapassa a velocidade máxima de translocação dos carreadores SGLT2/1, ocorrendo saturação de Michaelis-Menten. A glicose não reabsorvida transita pelos túbulos distais e ductos coletores. Por ser um soluto osmolares osmoticamente ativo incapaz de ser reabsorvido nos segmentos a jusante, a glicose luminal exerce potente força osmótica coligativa que retém água contra os gradientes medulares. Isso deflagra glicosúria massiva, poliúria osmótica intensa (urina volumosa de até 5 a 8 litros/dia), noctúria, perda de eletrólitos e desidratação hiperosmolar profunda, ativando os centros hipotalâmicos de sede e gerando o clássico sintoma clínico de polidipsia."
        ),
        (
            r"A hemostasia primária e secundária depende estritamente da integridade estrutural e funcional do Fator de von Willebrand (vWF), uma grande glicoproteína multimérica sintetizada pelas células endoteliais (armazenada nos corpúsculos de Weibel-Palade) e pelos megacariócitos plaquetários. Na 'Doença de von Willebrand', a deficiência quantitativa ou qualitativa dessa molécula deflagra distúrbios hemorrágicos com sangramentos mucocutâneos espontâneos. Qual é o papel biomecânico duplo do vWF na adesão plaquetária sob alto estresse de cisalhamento e na estabilização do Fator VIII da coagulação plasmática?",
            [
                r"Sob alto estresse de cisalhamento arterial, os multímeros de vWF desenrolam-se ancorando o colágeno subendotelial ao receptor plaquetário $GP\,Ib/IX$, deflagrando a hemostasia primária; simultaneamente no plasma, o vWF atua como carreador específico protetor do Fator VIII da cascata de coagulação, protegendo-o de rápida degradação proteolítica prematura.",
                "O fator de von Willebrand atua dentro das hemácias transformando o oxigênio em ferro líquido para reparar feridas vasculares.",
                "A molécula de vWF serve apenas para coagular a urina dentro dos rins quando ocorre ingestão excessiva de água potável.",
                "Na ausência de vWF, os vasos sanguíneos convertem-se em ossos duros impedindo a circulação de sangue pelas extremidades.",
                "O vWF é uma enzima que digere as bactérias do sangue na Pequena Circulação sem qualquer interação com plaquetas."
            ],
            "A",
            r"Mecanotransdução e ancoragem na hemostasia primária: Quando o endotélio vascular de uma arteríola de alta velocidade de fluxo sofre uma lesão, o colágeno subendotelial das camadas íntima e média é exposto ao sangue circulante. Nessas condições de elevado estresse de cisalhamento hemodinâmico (*shear stress* $> 1.000 \text{ s}^{-1}$), as moléculas globulares do Fator de von Willebrand (vWF) sofrem transição conformacional mecanoquímica, distendendo-se em longos filamentos poliméricos ultralongos. O domínio A3 do vWF ancora firmemente nas fibras colágenas, enquanto seus múltiplos domínios A1 conectam-se avidamente ao complexo de glicoproteínas Ib-IX-V presente na membrana das plaquetas circulantes. Essa ligação de alta resistência funciona como uma 'âncora biológica' essencial que freia as plaquetas que transitam em alta velocidade, permitindo sua ativação e formação do tampão hemostático primário.",
            r"Proteção carreadora do Fator VIII e hemostasia secundária: Paralelamente à sua função adesiva mecânica, o vWF desempenha um papel chave na hemostasia secundária (cascata de coagulação): no plasma circulante, monômeros de vWF associam-se por afinidade não covalente ao Fator VIII (o cofator da tenase intrínseca). Se o Fator VIII circulasse livre no plasma sem o vWF, ele sofreria inativação proteolítica rápida mediada pela Proteína C ativada e pelo Fator Xa, com sua meia-vida caindo de 12 horas para menos de 1 a 2 horas. Na Doença de von Willebrand severa, além do defeito de adesão plaquetária, os níveis de Fator VIII caem acentuadamente por depuração acelerada, combinando diátese hemorrágica plaquetária (epistaxes, menorragias) com sangramentos profundos e alargamento do Tempo de Tromboplastina Parcial Ativada (TTPa)."
        ),
        (
            r"O sistema renina-angiotensina-aldosterona interage intensamente com a regulação ácido-base e com a homeostase do íon potássio ($K^+$) nos túbulos contorcidos distais e ductos coletores renais. Em pacientes portadores de 'Hiperaldosteronismo Primário' (Síndrome de Conn, frequentemente causada por um adenoma autônomo produtor de aldosterona no córtex adrenal), como a secreção contínua e autônoma de aldosterona afeta os canais de sódio (ENaC), as bombas $Na^+/K^+$-ATPase e as células intercaladas alfa, e quais alterações bioquímicas séricas de eletrólitos e pH são observadas?",
            [
                r"A aldosterona superexpressa canais ENaC e bombas $Na^+/K^+$-ATPase nas células principais (promovendo intensa retenção de sódio e espoliação de potássio) e estimula as bombas $H^+$-ATPase nas células intercaladas $\alpha$ (eliminando prótons na urina), deflagrando hipertensão arterial com hipocalemia severa e alcalose metabólica.",
                "O hiperaldosteronismo causa retenção de potássio e destruição total do sódio plasmático gerando acidose gástrica fatal.",
                "O adenoma adrenal faz com que os rins parem de filtrar água e passem a produzir ácido sulfúrico em vez de urina.",
                "A aldosterona em excesso congela as glândulas salivares da boca impedindo a digestão de carboidratos complexos.",
                "A síndrome de Conn transforma todas as hemácias do sangue em leucócitos gerando anemia aplástica instantânea."
            ],
            "A",
            r"Genômica celular da aldosterona nas células principais renais: A aldosterona lipossolúvel transpõe a membrana basolateral das células principais dos ductos coletores e liga-se ao Receptor Mineralocorticoide (MR) no citoplasma. O complexo ativado transloca-se ao núcleo e atua como fator de transcrição ativando a cinase induzida por glicocorticoide e soro (SGK1). A SGK1 fosforila e inativa a ubiquitina ligase Nedd4-2, prevenindo a degradação endocítica dos canais epiteliais de sódio (ENaC) na membrana apical. Além disso, ela induz a síntese e a atividade da bomba basolateral $Na^+/K^+$-ATPase. A captação eletrogênica acelerada de $Na^+$ da luz tubular para o sangue cria um lúmen intensamente eletronegativo, que atrai e expele íons potássio ($K^+$) para a urina através de canais apicais de potássio (ROMK e canais BK maxi-K).",
            r"Excreção de prótons nas células intercaladas alfa e alcalose metabólica: Concomitantemente, o potencial transepitelial eletronegativo intraluminal gerado pelo transporte de sódio estimula a atividade das células intercaladas alfa do ducto coletor. A aldosterona estimula diretamente a transcrição e exocitose de bombas apicais $H^+$-ATPase e transportadores basolaterais trocadores $Cl^-/HCO_3^-$ (AE1). Os prótons $H^+$ intracelulares são ejetados para o fluido tubular para tamponamento como amônio ($NH_4^+$) e acidez titulável, enquanto íons bicarbonato ($HCO_3^-$) novos são bombeados para a corrente sanguínea sistêmica. No hiperaldosteronismo autônomo primário, essa hiperatividade gera a tríade clínica clássica: retenção de sódio que expande o volume intravascular e deflagra hipertensão arterial refratária, hipocalemia grave ($K^+ < 3{,}0 \text{ mEq/L}$, com risco de fraqueza muscular e arritmias cardíacas ventriculares) e alcalose metabólica hipocalêmica sistêmica ($pH > 7{,}45$)."
        ),
        (
            r"A velocidade do fluxo sanguíneo varia de maneira inversamente proporcional à área de secção transversa combinada total do leito vascular em cada segmento do sistema circulatório ($v = \frac{Q}{A_{\text{total}}}$, onde $v$ é a velocidade de deslocamento, $Q$ é o débito cardíaco contínuo e $A_{\text{total}}$ é a soma das áreas de corte de todos os vasos paralelos daquele leito). Embora os capilares sejam os vasos de menor calibre individual (diâmetro de 5 a 10 micrômetros), por que a velocidade do sangue nos leitos capilares é a mais lenta de todo o sistema cardiovascular (cerca de 0,3 mm/s, contra 300 mm/s na aorta) e qual é a vantagem fisiológica dessa lentidão?",
            [
                r"Porque a soma das áreas transversais dos bilhões de capilares em paralelo atinge mais de 800 a 1.000 vezes a área da artéria aorta, reduzindo a velocidade linear ao mínimo para conceder tempo hábil de trânsito suficiente para a difusão completa de gases e nutrientes entre o sangue e as células.",
                "Porque o sangue nos capilares congela temporariamente durante a passagem pelos tecidos para conservar o oxigênio.",
                "Porque as paredes dos capilares são formadas por ossos ásperos que prendem as hemácias por atrito mecânico seco.",
                "Porque os capilares possuem válvulas musculares que fecham o vaso a cada milissegundo forçando o sangue a parar.",
                "Porque o coração desliga sua bomba sempre que o sangue arterial alcança os dedos das mãos e dos pés."
            ],
            "A",
            r"Hidrodinâmica do leito vascular e o princípio da continuidade: Pelo princípio físico da conservação da massa em fluidos incompressíveis (Equação da Continuidade de Bernoulli/Poiseuille), a vazão volumétrica ($Q$, o débito cardíaco de cerca de 5 L/min) deve ser idêntica em qualquer secção transversal perpendicular do sistema cardiovascular fechado. Como a velocidade linear média de fluxo ($v$) é calculada dividindo-se o débito constante pela área total combinada ($v = Q / A_{\text{total}}$), a velocidade depende estritamente da área transversal geométrica agregada de cada escalão vascular.",
            r"Maximização da área superficial e tempo de trânsito para a difusão de Fick: A artéria aorta é um tubo único com diâmetro de cerca de 2,5 cm e área de secção transversal de aproximadamente 3 a 5 $\text{cm}^2$, impondo altíssima velocidade de ejeção linear ($v \approx 30 \text{ a } 40 \text{ cm/s}$). Em contrapartida, embora cada capilar individual possua calibre microscópico diminuto, o organismo ramifica-se em uma malha com mais de 10 a 20 bilhões de capilares simultâneos em paralelo. A área combinada total desse labirinto vascular atinge impressionantes 2.500 a 3.000 $\text{cm}^2$. Pela equação da continuidade, a velocidade de escoamento desaba para menos de 0,3 milímetros por segundo ($0{,}03 \text{ cm/s}$). Essa desaceleração drástica assegura que cada hemácia permaneça nos capilares teciduais por cerca de 0,7 a 1,5 segundos (tempo de trânsito capilar), janela temporal ideal para que a difusão passiva de oxigênio, dióxido de carbono, glicose e aminoácidos alcance o perfeito equilíbrio osmótico e de Fick entre o plasma e o interstício celular."
        ),
        (
            r"Durante uma situação clínica de choque hipovolêmico descompensado com perda de mais de 35% da volemia corporal total, os barorreceptores arteriais de alta pressão localizados no seio carotídeo e no arco aórtico registram a queda abrupta da tensão vascular. Sob a neurofisiologia autonômica reflexa, como o centro vasomotor no bulbo encefálico processa essa perda de aferência barorreceptora e quais respostas simpáticas coordenadas são disparadas sobre a contratilidade cardíaca, a frequência de disparos do nó sinoatrial e as arteríolas periféricas dos órgãos não vitais?",
            [
                r"A redução do estiramento dos barorreceptores diminui os disparos inibitórios dos nervos glossofaríngeo e vago ao bulbo, desinibindo a eferência simpática toracolombar; isso deflagra taquicardia extrema mediada por receptores $\beta_1$, aumento da contratilidade ventricular e vasoconstrição arteriolar generalizada via receptores $\alpha_1$ na pele e vísceras, preservando o fluxo para cérebro e coronárias.",
                "Os barorreceptores carotídeos desligam o coração e estimulam os pulmões a absorver urina para recuperar o sangue perdido.",
                "O bulbo encefálico responde desativando todas as artérias cerebrais para que o sangue restante fique retido nas pernas.",
                "A perda de sangue faz com que os nervos cranianos secretem saliva diretamente na aorta para manter a pressão arterial.",
                "O centro vasomotor estimula a abertura imediata de todos os capilares corporais esvaziando a circulação em segundos."
            ],
            "A",
            r"Desinibição do centro cardiovascular bulbar pela via dos barorreceptores: Os barorreceptores arteriais no seio carotídeo (inervados pelo ramo sinusal do nervo glossofaríngeo - IX par) e no arco aórtico (nervo vago - X par) são mecanorreceptores sensíveis ao estiramento pulsátil da túnica média vascular. Em condições de pressão arterial normal, eles disparam trens contínuos de potenciais de ação até o núcleo do trato solitário (NTS) no bulbo encefálico. Os neurônios do NTS ativam interneurônios gabaérgicos inibitórios que modulam para baixo a área pressórica ventrolateral rostral (RVLM) simpática e estimulam o núcleo ambíguo parassimpático. Na hipovolemia severa, o estiramento parietal arterial cessa quase por completo, e os disparos aferentes colapsam. Sem os impulsos inibitórios do NTS, a RVLM sofre vigorosa desinibição reflexa imediata.",
            r"Descarga simpática maciça e redistribuição seletiva do débito cardíaco: O centro simpático RVLM deflagra uma torrente de disparos através da medula espinhal torácica e cadeias paravertebrais simpáticas, liberando noradrenalina nas sinapses pós-ganglionares e estimulando a medula adrenal a secretar adrenalina no sangue. No nó sinoatrial, a estimulação de receptores adrenérgicos $\beta_1$ acelera a corrente de marcapasso ($I_f$), elevando a frequência cardíaca (taquicardia sinusal $> 120 \text{ bpm}$). No miocárdio ventricular, receptores $\beta_1$ ativam a via $G_s/cAMP/PKA$, fosforilando canais de cálcio do tipo L e fosfolambano, maximizando o inotropismo e a fração de ejeção. Simultaneamente, nos leitos vasculares da pele, músculos em repouso, rins e trato gastrointestinal (leito esplâncnico), a estimulação de receptores $\alpha_1$ promove intensa vasoconstrição arteriolar. Essa contração periférica seletiva eleva a resistência vascular sistêmica e redistribui o débito cardíaco sobrevivente estritamente para os dois órgãos nobres vitais cujos vasos não respondem com vasoconstrição alfa-adrenérgica: o encéfalo e o miocárdio coronariano."
        ),
        (
            r"Na microcirculação dos rins, a taxa de filtração glomerular (TFG) é mantida surpreendentemente estável em uma faixa ampla de pressão arterial média sistêmica (entre 80 e 180 mmHg) graças ao fenômeno fisiológico da 'Autorregulação Renal'. Essa estabilidade hemodinâmica independe de estímulos neurais ou hormonais externos e é sustentada primariamente por dois mecanismos intrínsecos: o Mecanismo Miogênico vascular (Reflexo de Bayliss) e o Feedback Tubuloglomerular mediado pela mácula densa. Descreva o funcionamento biofísico desses dois mecanismos e explique por que a autorregulação é essencial para evitar o colapso por esgotamento osmótico e hidroeletrolítico.",
            [
                r"O mecanismo miogênico responde ao aumento de pressão parietal estirando a arteríola aferente e abrindo canais de cálcio mecano-sensíveis que promovem vasoconstrição reflexa imediata; o feedback tubuloglomerular detecta o aumento da entrega de $NaCl$ à mácula densa liberando adenosina que contrai a arteríola aferente, estabilizando a pressão capilar glomerular intrínseca e prevenindo a perda descontrolada de água e sais na urina.",
                "A autorregulação renal funciona fechando completamente a artéria aorta sempre que a pessoa faz esforço físico intenso.",
                "O reflexo miogênico converte os néfrons em células musculares estriadas voluntárias controladas pelo cérebro.",
                "O feedback tubuloglomerular utiliza a glicose da urina para queimar as gorduras da medula espinhal.",
                "A estabilidade da TFG ocorre porque o sangue não sofre nenhuma alteração de pressão quando entra nos rins."
            ],
            "A",
            r"Biomecânica celular do mecanismo miogênico (Reflexo de Bayliss): Quando a pressão arterial sistêmica sobe de 90 para 150 mmHg, a onda pressórica distende fisicamente a parede muscular lisa da arteríola aferente renal. Esse estiramento mecânico da membrana citoplasmática ativa diretamente canais catiônicos mecano-dependentes (como canais TRPC6 e canais de cálcio ativados por voltagem tipo L). O influxo de íons cálcio ($Ca^{2+}$) despolariza os miócitos vasculares e ativa a cinase da cadeia leve de miosina (MLCK), deflagrando potente contração da musculatura lisa arteriolar em frações de segundo. Pela Lei de Poiseuille ($R \propto 1/r^4$), a redução reflexa do raio arteriolar aferente ($r$) eleva a resistência vascular pré-glomerular, absorvendo o excesso de pressão sistêmica e impedindo que essa energia destrutiva atinja os delicados capilares glomerulares.",
            r"Mecanismo de feedback tubuloglomerular e preservação homeostática: Em complementaridade, se a TFG sofrer uma elevação transitória que escape ao reflexo miogênico, o maior volume de filtrado transita velozmente pela alça de Henle, reduzindo o tempo de reabsorção de solutos no ramo ascendente espesso. A urina tubular chega à mácula densa no início do túbulo distal com excesso de cloreto de sódio ($NaCl$). Os cotransportadores apicais NKCC2 da mácula densa captam mais íons, promovendo consumo acelerado de ATP intracelular e quebra em adenosina. A adenosina é secretada no polo vascular e atua em receptores $A_1$ na arteríola aferente, provocando influxo de cálcio e vasoconstrição arteriolar aferente seletiva, restaurando a TFG e a pressão capilar glomerular exatamente ao valor de repouso basal. Sem essa autorregulação intrínseca perfeita, qualquer elevação cotidiana na pressão (como levantar-se da cama ou caminhar) aumentaria a filtração glomerular de modo descomunal, sobrecarregando a capacidade tubular de reabsorção e esvaziando todo o volume plasmático e eletrolítico do corpo em poucas horas na forma de urina."
        ),
        (
            r"Em patologias de coagulação intravascular disseminada (CIVD) secundárias a picadas de serpentes peçonhentas (como o veneno da jararaca - *Bothrops jararaca*, rico em toxinas trombina-símile e ativadores do fator X) ou em septicemias severas, ocorre a ativação caótica e generalizada da cascata de coagulação dentro de capilares e arteríolas do corpo inteiro. Paradoxalmente, esses pacientes evoluem com quadros graves de hemorragias incontroláveis simultaneamente à trombose microvascular. Explique a fisiopatologia integrada dessa coagulopatia de consumo e como a deposição de redes de fibrina intravascular destrói mecanicamente os eritrócitos gerando anemia hemolítica microangiopática com esquizócitos.",
            [
                r"A ativação maciça e disseminada da trombina consome e esgota quase todas as plaquetas, fibrinogênio e fatores da coagulação plasmáticos em microtrombos teciduais generalizados, deixando o sangue incoagulável com risco de hemorragias letais; simultaneamente, os eritrócitos que transitam em alta velocidade colidem contra os filamentos de fibrina esticados na luz microvascular, sendo decepados mecanicamente em fragmentos celulares bizarros denominados esquizócitos.",
                "O veneno da jararaca transforma o sangue em ar comprimido que explode as veias e artérias pulmonares do paciente.",
                "A coagulopatia de consumo ocorre porque os leucócitos devoram todos os rins do indivíduo em menos de cinco minutos.",
                "Na CIVD o fígado para de produzir bile e passa a secretar pepsina pura dentro da artéria aorta e das coronárias.",
                "Os microtrombos formam-se exclusivamente no interior da bexiga urinária sem qualquer contato com os vasos sanguíneos."
            ],
            "A",
            r"Cascata de consumo hemostático e diátese hemorrágica paradoxal: O ingresso massivo de toxinas pró-coagulantes ou a liberação sistêmica descontrolada de Fator Tecidual por monócitos ativados cliva protrombina em trombina em escala planetária no organismo. A trombina converte livremente o fibrinogênio solúvel em redes microscópicas de fibrina na microcirculação de dezenas de órgãos simultaneamente (pulmões, rins, fígado e encéfalo). Esse processo consome vorazmente o pool disponível de plaquetas funcionais (trombocitopenia severa $< 20.000/\mu\text{L}$) e exaure os estoques de fibrinogênio, Fator V e Fator VIII da coagulação. Quando os multímeros de fibrina gerados ativam a plasmina na via fibrinolítica reativa para tentar lisar os microtrombos, produtos de degradação da fibrina e D-dímeros inundam o plasma, inibindo qualquer agregação plaquetária residual. Com a hemostasia esgotada, o paciente passa a sangrar profusamente por todos os sítios de punção venosa, mucosas e órgãos internos.",
            r"Mecânica de cisalhamento celular e anemia hemolítica microangiopática: Nos leitos capilares e arteriolares estenóticos ou parcialmente obstruídos pelos trombos, redes frouxas de filamentos insolúveis de fibrina cruzam transversalmente o lúmen vascular como lâminas microscópicas esticadas contra a corrente. As hemácias (eritrócitos flexíveis com diâmetro de $7{,}5 \, \mu\text{m}$), ejetadas com alta energia cinética pelo ventrículo esquerdo sob estresse de cisalhamento, chocam-se violentamente contra essa rede de malhas de fibrina. A força hemodinâmica do fluxo impulsiona a hemácia contra o fio de fibrina, cortando e decepando pedaços de sua membrana plasmática e citoplasma celular antes que a célula consiga se deformar. As membranas remanescentes selam-se rapidamente com morfologia dismórfica bizarra: células em formato de capacete, triângulos ou meias-luas pontiagudas, denominadas esquizócitos (*schistocytes*). Esses fragmentos celulares anômalos perdem a maleabilidade, sofrem hemólise intravascular e são rapidamente fagocitados nos cordões esplênicos do baço, deflagrando anemia hemolítica microangiopática severa com queda abrupta de hemoglobina, hiperbilirrubinemia indireta e elevação de desidrogenase lática (LDH)."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI07 | dificuldade: basico | objeto: sistema-circulatorio-transporte-nutrientes-excrecao-celular -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI07 | dificuldade: intermediario | objeto: sistema-circulatorio-transporte-nutrientes-excrecao-celular -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI07 | dificuldade: dificil | objeto: sistema-circulatorio-transporte-nutrientes-excrecao-celular -->")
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
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- GUYTON, Arthur C.; HALL, John E. Tratado de Fisiologia Médica. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    lines.append("- JUNQUEIRA, Luiz Carlos Uchoa; CARNEIRO, José. Histologia Básica: Texto e Atlas. 12. ed. Rio de Janeiro: Guanabara Koogan, 2013.")
    lines.append("- SILVERTHORN, Dee Unglaub. Fisiologia Humana: Uma Abordagem Integrada. 7. ed. Porto Alegre: Artmed, 2017.")
    lines.append("- TORTORA, Gerard J.; DERRICKSON, Bryan. Princípios de Anatomia e Fisiologia. 14. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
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
