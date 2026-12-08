# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios do Capítulo 07 de Ciências do 5º Ano.
Habilidades BNCC: EF05CI08, EF05CI09
Objeto: Hábitos alimentares, grupos nutricionais, cardápio equilibrado e distúrbios alimentares
"""

import sys
import subprocess

def main():
    tmp = "temp_draft.md"
    dest = "content/fundamental-1/5-ano/ciencias/cap-07-alimentacao-saude-nutricional/ebooks/ef05ci08-ef05ci09-exercicios.md"

    lines = []
    # Frontmatter
    lines.append("---")
    lines.append('série: "5º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Hábitos alimentares, grupos nutricionais, cardápio equilibrado e distúrbios alimentares"')
    lines.append('habilidades: "EF05CI08, EF05CI09"')
    lines.append('ebook_fonte: "content/fundamental-1/5-ano/ciencias/cap-07-alimentacao-saude-nutricional/ebooks/ef05ci08-ef05ci09.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao:')
    lines.append('  basico: 20')
    lines.append('  intermediario: 20')
    lines.append('  dificil: 20')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: Hábitos Alimentares, Grupos Nutricionais e Distúrbios Alimentares")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual classe de nutrientes é a principal fornecedora rápida de energia química para as células do corpo humano através de açúcares e amidos?",
            ["Carboidratos.", "Vitaminas.", "Minerais.", "Água.", "Fibras insolúveis."],
            "A",
            "Os carboidratos (como a glicose e o amido) são digeridos rapidamente e fornecem energia direta para a síntese celular de ATP."
        ),
        (
            "Identifique a função biológica primordial desempenhada pelas proteínas na dieta alimentar diária:",
            ["Atuar como nutrientes construtores para formação e reparo de músculos, tecidos e enzimas.", "Servir como principal isolante elétrico dos ossos contra choques.", "Fornecer energia exclusiva para a digestão de água no estômago.", "Filtrar a urina para retirar o excesso de glicose no sangue.", "Armazenar ar atmosférico nos tecidos adiposos do corpo."],
            "A",
            "As proteínas são macromoléculas plásticas que fornecem aminoácidos essenciais para a construção de fibras musculares, pele, órgãos e enzimas."
        ),
        (
            "Como são denominados os nutrientes orgânicos com função de reserva energética a longo prazo e que compõem as membranas celulares?",
            ["Lipídios (gorduras e óleos).", "Carboidratos simples.", "Sais minerais.", "Ácidos nucleicos vegetais.", "Fibras solúveis."],
            "A",
            "Os lipídios fornecem alta densidade calórica (9 kcal/g), formam a bicamada fosfolipídica das células e protegem órgãos vitais."
        ),
        (
            "Indique qual grupo de nutrientes não fornece calorias energéticas, mas atua como regulador indispensável das reações químicas do organismo:",
            ["Vitaminas e minerais.", "Gorduras saturadas.", "Amidos resistentes.", "Proteínas da carne.", "Açúcares refinados."],
            "A",
            "As vitaminas e os minerais são micronutrientes sem valor calórico direto, essenciais na catálise enzimática e regulação fisiológica."
        ),
        (
            "A deficiência severa e crônica de ferro na alimentação diária costuma desencadear qual problema de saúde na infância?",
            ["Anemia ferropriva.", "Raquitismo ósseo.", "Escorbuto gengival.", "Cegueira noturna.", "Bócio endêmico."],
            "A",
            "O ferro é componente central da hemoglobina; sua falta reduz a capacidade do sangue de carregar oxigênio, provocando anemia, palidez e fadiga."
        ),
        (
            "Qual vitamina é sintetizada na pele humana sob exposição adequada aos raios solares e atua na absorção de cálcio para os ossos?",
            ["Vitamina D.", "Vitamina C.", "Vitamina A.", "Vitamina B12.", "Vitamina K."],
            "A",
            "A radiação ultravioleta B (UVB) induz a síntese de vitamina D na derme, substância crucial para a absorção intestinal de cálcio e mineralização óssea."
        ),
        (
            "De acordo com a classificação do Guia Alimentar para a População Brasileira, qual grupo deve constituir a base primordial da alimentação diária?",
            ["Alimentos in natura ou minimamente processados.", "Alimentos ultraprocessados enriquecidos.", "Ingredientes culinários puros.", "Conservas processadas industriais.", "Refrigerantes com aditivos sintéticos."],
            "A",
            "A recomendação oficial do Ministério da Saúde é ter como base diária alimentos in natura (frutas, verduras, grãos, carnes frescas e ovos)."
        ),
        (
            "Cite um exemplo autêntico de alimento classificado como ultraprocessado pelo Guia Alimentar do Ministério da Saúde:",
            ["Refrigerante ou biscoito recheado.", "Maçã fresca colhida da árvore.", "Feijão cozido em casa com alho e sal.", "Ovo caipira cozido em água.", "Arroz branco integral cozido."],
            "A",
            "Biscoitos recheados e refrigerantes são formulações industriais cheias de aditivos, açúcares e gorduras interesterificadas, sendo ultraprocessados."
        ),
        (
            "Qual carência vitamínica alimentar clássica provoca sangramentos na gengiva e fragilidade vascular, conhecida historicamente como escorbuto?",
            ["Vitamina C.", "Vitamina D.", "Vitamina A.", "Vitamina E.", "Vitamina B1."],
            "A",
            "A vitamina C (ácido ascórbico) é cofator obrigatório na produção do colágeno; sua ausência provoca escorbuto com hemorragias e lesões gengivais."
        ),
        (
            "No planejamento de um prato saudável e balanceado para o almoço, qual proporção aproximada da área do prato deve ser ocupada por verduras e legumes?",
            ["Metade do prato (cerca de 50%).", "Um quarto do prato (25%).", "Apenas uma colher de sobremesa (5%).", "Nenhuma parte do prato.", "Cem por cento do prato sem proteínas."],
            "A",
            "As recomendações nutricionais indicam preencher metade do prato com vegetais e legumes in natura (crus e cozidos), fontes de fibras e vitaminas."
        ),
        (
            "Identifique o mineral essencial adicionado obrigatoriamente por lei ao sal de cozinha no Brasil para prevenir o bócio e o retardo mental infantil:",
            ["Iodo.", "Cloro.", "Enxofre.", "Magnésio.", "Chumbo."],
            "A",
            "O iodo é obrigatório no sal para evitar o bócio (aumento da glândula tireoide) e garantir o desenvolvimento neuropsicomotor da criança."
        ),
        (
            "Como é denominado o distúrbio nutricional caracterizado pelo acúmulo excessivo de gordura corporal decorrente do consumo continuado de calorias além do gasto?",
            ["Obesidade.", "Desnutrição calórica.", "Raquitismo infantil.", "Anorexia nervosa.", "Xeroftalmia ocular."],
            "A",
            "A obesidade resulta de um balanço energético positivo persistente, gerando inflamação subclínica crônica e sobrecarga metabólica."
        ),
        (
            "Qual é o principal componente dos alimentos vegetais que não é digerido pelas enzimas humanas, mas estimula o peristaltismo e a saúde intestinal?",
            ["Fibras alimentares.", "Amido gelatinizado.", "Sacarose de cana.", "Gordura trans.", "Lactose do leite."],
            "A",
            "As fibras (como a celulose e a pectina) formam o bolo fecal, facilitam a motilidade intestinal e nutrem as bactérias benéficas da microbiota."
        ),
        (
            "A carência grave de qual vitamina na dieta é a principal causa evitável de cegueira noturna e ressecamento dos olhos em crianças?",
            ["Vitamina A.", "Vitamina C.", "Vitamina K.", "Vitamina D.", "Vitamina B6."],
            "A",
            "O retinol (vitamina A) compõe a rodopsina nos bastonetes da retina; sua carência prejudica a visão crepuscular e causa xeroftalmia."
        ),
        (
            "Qual destes alimentos é uma fonte expressiva de gordura insaturada saudável e protetora para o coração e as artérias?",
            ["Azeite de oliva e castanhas.", "Gordura vegetal hidrogenada de salgadinho de pacote.", "Margarina ultraprocessada.", "Gordura de torresmo frito em imersão.", "Óleo queimado reutilizado."],
            "A",
            "O azeite de oliva extravirgem, as nozes e as sementes fornecem ácidos graxos mono e poli-insaturados benéficos à saúde cardiovascular."
        ),
        (
            "Em relação ao gasto calórico humano, o que representa a chamada 'Taxa Metabólica Basal'?",
            ["A quantidade mínima de energia que o corpo gasta em repouso absoluto para manter os órgãos vitais funcionando.", "O total de calorias queimadas durante uma maratona de 42 km.", "A energia gasta exclusivamente mastigando chicletes açucarados.", "O peso em quilos dos alimentos ingeridos durante o jantar.", "A velocidade com que a pessoa corre no recreio da escola."],
            "A",
            "O metabolismo basal é a cota calórica consumida para manter respiração, circulação, tono muscular e homeostase térmica em repouso."
        ),
        (
            "Por que os sucos de caixinha e néctares industriais não devem substituir a água e as frutas in natura na alimentação infantil?",
            ["Porque possuem excesso de açúcares refinados adicionados e são desprovidos das fibras naturais da fruta inteira.", "Porque contêm bactérias que dissolvem os dentes imediatamente.", "Porque transformam a saliva em leite de vaca no estômago.", "Porque contêm sal em níveis que paralisam a digestão gástrica.", "Porque as caixinhas de papelão contaminam o líquido com gasolina."],
            "A",
            "Sucos de caixinha industriais contêm altas doses de açúcares livres adicionados sem a presença de fibras, elevando rapidamente a glicemia."
        ),
        (
            "Qual combinação tradicional da culinária brasileira representa um equilíbrio ideal de proteínas vegetais complementares com todos os aminoácidos essenciais?",
            ["Arroz com feijão.", "Macarrão instantâneo com refrigerante.", "Biscoito de água e sal com margarina.", "Batata frita com maionese industrializada.", "Pão francês com salgadinho de pacote."],
            "A",
            "O arroz (rico em metionina e pobre em lisina) complementa perfeitamente o feijão (rico em lisina e pobre em metionina), formando proteína completa."
        ),
        (
            "Quando um estudante lê a lista de ingredientes em um rótulo alimentar, o primeiro ingrediente que aparece na relação significa:",
            ["O ingrediente que está presente em maior quantidade no produto por peso.", "O ingrediente mais caro utilizado pela indústria.", "O ingrediente mais saudável e nutritivo de toda a fórmula.", "O conservante químico de menor peso molecular.", "Uma recomendação aleatória escolhida pela fábrica."],
            "A",
            "Conforme as regras da vigilância sanitária (Anvisa), os ingredientes são listados em ordem decrescente de proporção na receita."
        ),
        (
            "Qual problema nos ossos de crianças pequenas é provocado pela carência grave e simultânea de cálcio e vitamina D, tornando as pernas curvadas?",
            ["Raquitismo.", "Escorbuto.", "Hipertensão.", "Gota articular.", "Diarreia crônica."],
            "A",
            "O raquitismo é caracterizado pela falha na mineralização da matriz óssea em crescimento, resultando em ossos frágeis e pernas arqueadas."
        )
    ]

    intermediarias = [
        (
            "Ao planejar uma dieta para um jovem de 10 anos que treina esportes regularmente, um nutricionista calculou um gasto energético total diário de 2.200 kcal. Se o jovem passar a ingerir 3.000 kcal diárias de forma persistente através de produtos ultraprocessados, a consequência biológica direta em médio prazo será:",
            [
                "O excedente calórico diário de 800 kcal será estocado no tecido adiposo na forma de triglicerídeos, levando ao sobrepeso e acúmulo de gordura visceral.",
                "O corpo humano eliminará todo o excesso de energia pela transpiração sem ganho de peso corporal.",
                "O jovem perderá cinco quilos de massa muscular porque os ultraprocessados digerem os músculos.",
                "As calorias excedentes serão transformadas em ossos extras no gradil costal do tórax.",
                "O metabolismo basal aumentará para dez mil calorias anulando qualquer risco de ganho de gordura."
            ],
            "A",
            "A energia consumida acima da demanda metabólica não pode ser destruída (Primeira Lei da Termodinâmica) e é estocada como triglicerídeos nos adipócitos."
        ),
        (
            "Em relação à absorção intestinal de ferro, sabe-se que o ferro presente em vegetais folhosos verde-escuros e no feijão (ferro não heme) possui menor biodisponibilidade que o ferro das carnes (ferro heme). Para maximizar a captação do ferro vegetal no duodeno, qual recomendação dietética deve ser adotada?",
            [
                "Consumir uma fruta rica em vitamina C (como laranja ou acerola) junto ou logo após a refeição principal.",
                "Beber café preto bem forte durante a mastigação do feijão para acelerar o estômago.",
                "Ingerir dois copos de leite integral rico em cálcio no exato momento da garfada de verduras.",
                "Comer o feijão completamente cru sem cozinhar para preservar a água da vagem.",
                "Eliminar todo o sal e tempero natural para que o ferro não sofra oxidação metálica."
            ],
            "A",
            "O ácido ascórbico (vitamina C) reduz o ferro férrico ($Fe^{3+}$) a ferro ferroso ($Fe^{2+}$), forma solúvel que é absorvida com facilidade pelos enterócitos."
        ),
        (
            "Dois amigos consomem a mesma quantidade total de energia (350 kcal) no lanche da tarde. O primeiro come dois pacotes pequenos de salgadinhos fritos com refrigerante; o segundo consome uma tigela de iogurte natural com aveia integral, maçã picada e castanhas. Por que a resposta fisiológica dos dois lanches é profundamente diferente?",
            [
                "O salgadinho fornece calorias vazias com rápida absorção de glicose e pico de insulina seguido de fome precoce, enquanto o iogurte com aveia e frutas fornece fibras, proteínas e gorduras boas que prolongam a saciedade e regulam a glicemia.",
                "O salgadinho é mais saudável porque os aromatizantes artificiais aumentam a imunidade celular das amígdalas.",
                "A maçã e a aveia acumulam mais gordura visceral porque as frutas contêm venenos agrícolas naturais inibidores de ATP.",
                "O refrigerante ajuda a digestão limpando as vilosidades do intestino delgado com ácido sulfúrico concentrado.",
                "Ambos os lanches produzem exatamente os mesmos efeitos hormonais porque as calorias ingeridas são idênticas em número."
            ],
            "A",
            "A matriz alimentar de alimentos in natura fornece fibras e macronutrientes complexos que modulam a grelina, leptina e insulina, garantindo saciedade sustentada."
        ),
        (
            "A leitura atenta do rótulo de um néctar industrializado de uva revelou os seguintes dados: 'Ingredientes: água, açúcar, suco concentrado de uva, ácido cítrico, aroma artificial de uva e corante artificial caramelo IV'. Sob as diretrizes do Guia Alimentar, esse produto deve ser classificado como:",
            [
                "Alimento ultraprocessado, devido à formulação industrial com adição massiva de açúcar e substâncias cosméticas como corantes e aromatizantes artificiais.",
                "Alimento in natura, pois a uva é uma fruta colhida diretamente da videira natural.",
                "Alimento minimamente processado, já que a água adicionada é um elemento natural puro.",
                "Ingrediente culinário protetor, indicado para substituir a água potável em todas as refeições.",
                "Alimento medicinal fortificado, dispensado de qualquer controle de quantidade na dieta infantil."
            ],
            "A",
            "A presença de açúcar como segundo ingrediente e de aditivos cosméticos artificiais classifica o néctar como um produto ultraprocessado desaconselhado."
        ),
        (
            "Em comunidades isoladas que passam por secas severas e perdas agrícolas, crianças pequenas podem desenvolver 'Kwashiorkor', uma forma grave de desnutrição caracterizada pelo abdômen proeminente e distendido (edema) associado a braços e pernas extremamente finos. A causa bioquímica direta desse inchaço abdominal é:",
            [
                "A carência crônica e severa de proteínas na dieta, que derruba a concentração de albumina no sangue, rompendo o equilíbrio osmótico e fazendo líquido transudar para a cavidade abdominal.",
                "O consumo excessivo de carnes gordurosas que entopem as artérias do fígado e do estômago.",
                "O acúmulo de gases intestinais decorrente da ingestão continuada de cinco litros de leite cru.",
                "A proliferação de alvéolos pulmonares extras no abdômen pela falta de oxigênio ambiental.",
                "A picada de mosquitos fluviais que depositam ovos gigantescos dentro da bexiga urinária."
            ],
            "A",
            "A deficiência de aminoácidos paralisa a síntese hepática de albumina; sem albumina, a pressão oncótica capilar despenca, gerando ascite e edema de Kwashiorkor."
        ),
        (
            "Diferente do Kwashiorkor, o 'Marasmo' é outra manifestação clínica severa da desnutrição infantil. Ela caracteriza-se pela deficiência global e quase completa tanto de calorias totais quanto de proteínas. O quadro corporal típico de uma criança com marasmo é:",
            [
                "Emaciação muscular e desaparecimento total do tecido adiposo sob a pele, com aspecto de envelhecimento facial e ossos salientes sem inchaço por edema.",
                "Inchaço generalizado com pele brilhante e aumento de dez quilos de gordura nas bochechas.",
                "Crescimento acelerado dos ossos das pernas com dentes que nascem com o dobro do tamanho.",
                "Acúmulo maciço de água nos pulmões permitindo que a criança respire debaixo da água potável.",
                "Hipertrofia muscular nos braços provocada pela quebra de lipídios nas articulações dos dedos."
            ],
            "A",
            "No marasmo ocorre inanição calórico-proteica crônica generalizada; o corpo consome gordura e músculo, gerando emaciação esquelética extrema sem edema."
        ),
        (
            "Muitas pessoas acreditam erroneamente que 'todas as gorduras devem ser cortadas da alimentação para emagrecer'. Sob o ponto de vista da fisiologia celular, essa conduta é extremamente perigosa porque:",
            [
                "Os lipídios são indispensáveis para formar a bicamada de fosfolipídios das membranas celulares, sintetizar hormônios esteroides e absorver as vitaminas A, D, E e K.",
                "Sem gordura no corpo o coração deixa de bater porque o miocárdio é feito de manteiga pura.",
                "As gorduras são as únicas substâncias capazes de transportar o oxigênio atmosférico na traqueia.",
                "A ausência total de lipídios faz o sangue se transformar em vinagre ácido em menos de 24 horas.",
                "Os ossos precisam de gordura saturada derretida para manter o tônus do esqueleto axial ereto."
            ],
            "A",
            "Lipídios são estruturas nobres: formam a bainha de mielina dos neurônios, membranas celulares, hormônios e veículos de absorção de vitaminas lipossolúveis."
        ),
        (
            "Em relação ao índice glicêmico dos alimentos, por que o consumo de uma batata-doce cozida com casca gera uma resposta metabólica muito mais saudável do que o consumo de uma porção de purê de batata inglesa instantâneo ultraprocessado?",
            [
                "A batata-doce com casca contém abundância de fibras alimentares que retardam a quebra enzimática do amido e evitam picos repentinos de glicose e insulina no sangue.",
                "A batata-doce não contém nenhum carboidrato, sendo formada exclusivamente por água pura e ferro.",
                "O purê instantâneo congela o estômago impedindo que os nutrientes passem para o duodeno.",
                "A batata inglesa instantânea transforma-se em oxigênio puro nos brônquios matando as bactérias.",
                "As fibras da casca destroem a insulina no pâncreas impedindo que as células absorvam açúcar."
            ],
            "A",
            "Alimentos ricos em fibras intactas retardam a digestão luminal do amido, promovendo curva glicêmica suave sem picos bruscos de insulina pancreática."
        ),
        (
            "A ingestão sistemática de ácidos graxos trans hidrogenados industriais (comumente presentes em gorduras vegetais de biscoitos, salgadinhos e margarinas antigas) promove qual alteração deletéria no perfil lipídico sérico?",
            [
                "Elevação acentuada das frações de colesterol aterogênico (colesterol LDL) associada à redução do colesterol protetor (colesterol HDL).",
                "Desaparecimento completo de todos os glóbulos vermelhos com proliferação de plaquetas secas.",
                "Queda de 100% da glicose plasmática fazendo o cérebro viver exclusivamente de sais minerais.",
                "Transformação do plasma sanguíneo em azeite de oliva extravirgem nos capilares cerebrais.",
                "Aumento extraordinário do colesterol HDL com proteção absoluta contra qualquer forma de infarto."
            ],
            "A",
            "As gorduras trans industriais são altamente aterogênicas: inflamam o endotélio vascular, sobem o LDL-c e baixam o HDL-c, acelerando o entupimento de artérias."
        ),
        (
            "No ambiente escolar, um grupo de estudantes realiza uma campanha para substituir a venda de frituras e guloseimas na cantina por opções de alimentos in natura. O argumento pedagógico e biológico mais consistente para apoiar essa medida é:",
            [
                "A exposição precoce a alimentos hipercalóricos e ultraprocessados programa hábitos alimentares prejudiciais e eleva o risco de resistência insulínica, diabetes e hipertensão na juventude.",
                "As cantinas escolares que vendem frutas frescas são obrigadas por lei a fechar as portas durante o inverno.",
                "As frituras em óleo vegetal transmitem vírus respiratórios como a gripe e o sarampo diretamente pela comida.",
                "Crianças que comem frutas frescas tornam-se imunes a fraturas ósseas mesmo sofrendo quedas de prédios.",
                "O consumo de salgadinhos fritos impede o crescimento das orelhas e dos cabelos das crianças pequenas."
            ],
            "A",
            "O ambiente alimentar escolar modula os padrões de consumo; limitar ultraprocessados previne obesidade infantil e suas graves comorbidades metabólicas precoces."
        ),
        (
            "Qual é o impacto positivo gerado pelo consumo diário e adequado de água potável sobre o funcionamento integrado do sistema digestório e excretor?",
            [
                "Hidrata o bolo alimentar facilitando a motilidade intestinal e o amolecimento das fezes, além de viabilizar a filtração glomerular renal e a eliminação de escórias na urina.",
                "A água potável dissolve todos os tecidos gordurosos do abdômen em menos de vinte minutos de digestão.",
                "A ingestão de água substitui a necessidade de ingerir proteínas porque a água contém todos os aminoácidos.",
                "O consumo de água transforma a urina em plasma puro permitindo que os rins bombeiem sangue para as artérias.",
                "A água consumida via oral entra diretamente nas artérias carótidas sem passar pelo tubo digestório."
            ],
            "A",
            "A água atua como solvente universal orgânico, apoia a secreção de sucos digestivos e o trânsito das fezes no cólon e assegura a depuração renal de metabólitos."
        ),
        (
            "Em relação aos distúrbios da conduta alimentar que surgem frequentemente no início da adolescência, diferencie os comportamentos centrais observados na 'Anorexia Nervosa' e na 'Bulimia Nervosa':",
            [
                "Na anorexia há restrição alimentar extrema voluntária impulsionada pelo medo mórbido de engordar e distorção da imagem corporal; na bulimia ocorrem episódios de compulsão alimentar seguidos de métodos compensatórios purgativos inadequados (como vômitos autoinduzidos).",
                "A anorexia afeta exclusivamente idosos sedentários enquanto a bulimia é provocada por bactérias na saliva de bebês.",
                "Na anorexia o paciente ingere apenas gorduras saturadas e na bulimia a pessoa come dez quilos de sal por dia.",
                "Ambos os distúrbios são infecções respiratórias virais causadas pelo ar seco durante o inverno amazônico.",
                "A anorexia e a bulimia são distúrbios alérgicos provocados pelo contato de vegetais com a epiderme dos braços."
            ],
            "A",
            "A anorexia cursa com privação alimentar severa e emaciação por distorção corporal; a bulimia alterna crises de hiperfagia compulsiva com purgações compensatórias."
        ),
        (
            "Por que o sedentarismo prolongado associado ao uso excessivo de telas (smartphones, computadores e televisores) é considerado um fator determinante para a obesidade infantil?",
            [
                "Porque reduz o gasto calórico diário ao mínimo e estimula o consumo passivo e desatento de produtos ultraprocessados altamente calóricos induzido por publicidade.",
                "Porque a luz das telas queima as vitaminas do sangue através das pupilas oculares.",
                "Porque os computadores emitem ondas magnéticas que engordam as células da pele do rosto.",
                "Porque a ausência de movimento faz os ossos das pernas se transformarem em gordura pura.",
                "Porque sentar no sofá paralisa completamente a respiração celular em todas as mitocôndrias."
            ],
            "A",
            "O tempo excessivo de tela combina gasto energético próximo do basal com o hábito de 'beliscar' ultraprocessados hiperpalatáveis estimulados pelo marketing digital."
        ),
        (
            "Ao analisar um rótulo com a inscrição 'Zero Gordura Trans', um consumidor atento nota na lista de ingredientes a presença de 'gordura vegetal hidrogenada' ou 'gordura vegetal interesterificada'. Por que isso acontece na rotulagem atual?",
            [
                "A legislação permite declarar 'zero gordura trans' se a quantidade por porção for inferior a 0,2 gramas, ocultando a presença do composto quando o consumidor ingere múltiplas porções.",
                "A gordura vegetal interesterificada é uma vitamina solúvel que não tem nenhuma relação com lipídios.",
                "A inscrição significa que a indústria utilizou azeite de oliva puro prensado a frio na receita.",
                "As fábricas são proibidas de usar qualquer gordura e colocam a informação apenas para enfeitar a embalagem.",
                "A gordura hidrogenada desaparece magicamente quando o pacote do biscoito é aberto na cozinha."
            ],
            "A",
            "Porções pequenas de referência ocultam quantidades residuais de gorduras modificadas que se acumulam quando a porção real consumida é maior."
        ),
        (
            "Qual alteração metabólica hepática perigosa em crianças com obesidade grave é provocada pelo consumo excessivo continuado de bebidas açucaradas com xarope de milho rico em frutose?",
            [
                "Esteatose hepática não alcoólica (infiltração de gordura no parênquima do fígado), decorrente da lipogênese acelerada promovida pela sobrecarga de frutose.",
                "Destruição completa de todas as células do fígado em menos de três dias de consumo.",
                "Transformação do fígado em um órgão muscular oco semelhante ao coração esquerdo.",
                "Eliminação de toda a bile hepática na urina deixando as fezes completamente vermelhas.",
                "Paralisia da síntese de saliva com perda imediata de todos os dentes de leite."
            ],
            "A",
            "A frutose livre sobrecarrega os hepatócitos porque pula pontos de controle glicolítico, sendo canalizada diretamente para a síntese hepática de gordura (esteatose)."
        ),
        (
            "Em relação às pessoas portadoras de Doença Celíaca, qual cuidado nutricional inegociável deve ser mantido ao selecionar os ingredientes de suas refeições?",
            [
                "Excluir totalmente alimentos que contenham glúten (como trigo, centeio, cevada e aveia contaminada) para evitar a agressão imunológica à mucosa do intestino delgado.",
                "Eliminar todas as frutas e vegetais in natura consumindo apenas carnes vermelhas fritas.",
                "Evitar beber água pura substituindo toda a hidratação diária por leite de soja condensado.",
                "Consumir dez colheres de farinha de trigo crua em jejum para acostumar os enterócitos intestinais.",
                "Trocar todos os carboidratos por óleo de cozinha puro aquecido em frigideira de cobre."
            ],
            "A",
            "A fração proteica do glúten deflagra inflamação autoimune que achata as vilosidades intestinais nos celíacos, exigindo dieta 100% isenta de glúten por toda a vida."
        ),
        (
            "Por que os alimentos in natura e minimamente processados são classificados pelo Ministério da Saúde como a base de um sistema alimentar sustentável?",
            [
                "Porque valorizam a agricultura familiar, a biodiversidade dos ecossistemas locais, geram menos lixo de embalagens plásticas e promovem a cultura alimentar tradicional saudável.",
                "Porque não utilizam água nem terra durante o cultivo de frutas e hortaliças no campo.",
                "Porque são produzidos exclusivamente em laboratórios industriais subterrâneos sem poluição.",
                "Porque duram cinquenta anos estocados em armários sem necessidade de refrigeração.",
                "Porque podem ser consumidos por animais selvagens sem qualquer intervenção humana."
            ],
            "A",
            "Comida de verdade respeita a sazonalidade e a agrobiodiversidade regional, gera menor pegada de carbono e fortalece economias rurais familiares saudáveis."
        ),
        (
            "Uma mãe prepara a lancheira do filho de 10 anos colocando: uma maçã fuji inteira, um sanduíche de pão integral com queijo branco e uma garrafinha térmica com água fresca. Essa lancheira atende com precisão aos princípios de uma alimentação balanceada porque:",
            [
                "Combina alimentos reguladores ricos em fibras e vitaminas (maçã), carboidratos complexos energéticos (pão integral) e proteínas construtoras com cálcio (queijo), sem produtos ultraprocessados.",
                "Elimina completamente as calorias forçando a criança a emagrecer durante a aula de história.",
                "Contém substâncias estimulantes que aceleram o coração para que a criança não durma no colégio.",
                "Substitui a necessidade de almoçar e jantar porque o queijo branco contém todos os nutrientes da Terra.",
                "Possui embalagens plásticas descartáveis que aumentam a durabilidade do lanche por dez meses."
            ],
            "A",
            "A refeição reúne os três grupos funcionais (regulador, energético e construtor) na forma de alimentos in natura/minimamente processados, sem açúcares vazios."
        ),
        (
            "O consumo exagerado e crônico de sal de cozinha (cloreto de sódio) a partir da infância é um dos maiores fatores de risco populacional para o desenvolvimento precoce de:",
            [
                "Hipertensão arterial sistêmica e sobrecarga no funcionamento dos vasos sanguíneos e rins.",
                "Hipoglicemia severa com perda contínua de apetite e sonolência permanente.",
                "Crescimento de pelos excessivos nas palmas das mãos e nas unhas dos pés.",
                "Destruição imediata de todas as cartilagens dos joelhos por cristalização direta.",
                "Perda da audição provocada pelo entupimento das orelhas por grãos de sal sólido."
            ],
            "A",
            "O excesso de sódio retém líquido no espaço intravascular e desregula o tônus arteriolar, elevando a pressão arterial e lesionando endotélio e néfrons."
        ),
        (
            "Em relação ao conceito de 'Segurança Alimentar e Nutricional', aponte a alternativa que expressa corretamente o seu significado humanitário e social:",
            [
                "A garantia de acesso regular, permanente e irrestrito a alimentos seguros, saudáveis, de qualidade e em quantidade suficiente para toda a população, respeitando a diversidade cultural.",
                "A proibição do consumo de qualquer alimento cozido em residências familiares sem alvará sanitário.",
                "A obrigatoriedade de todas as crianças consumirem refeições em caixas industriais lacradas.",
                "A distribuição de comprimidos químicos de vitaminas em substituição definitiva ao plantio de hortaliças.",
                "O confinamento de todos os rebanhos bovinos em galpões de concreto armado sem iluminação."
            ],
            "A",
            "A segurança alimentar é a garantia universal do direito humano a alimentos saudáveis, em quantidade adequada e produzidos de modo sustentável."
        )
    ]

    dificeis = [
        (
            r"O tecido adiposo branco humano não é apenas um reservatório inerte de triglicerídeos de reserva energética, mas um órgão endócrino e metabólico complexo e dinâmico. Na fisiopatologia da obesidade visceral severa com hipertrofia extrema dos adipócitos, ocorre hipóxia tecidual local, estresse de retículo endoplasmático e atração de macrófagos pró-inflamatórios do fenótipo M1. Quais citocinas inflamatórias são secretadas por esses macrófagos e pelo tecido adiposo disfuncional e como elas interferem na via de sinalização do receptor de insulina (IRS-1) nos tecidos muscular e hepático, deflagrando a resistência periférica à insulina e a síndrome metabólica?",
            [
                r"A secreção de citocinas pró-inflamatórias ($TNF-\alpha$, $IL-6$) e quimiocinas (MCP-1) ativa cinases intracelulares de estresse (JNK e IKK$\beta$) que fosforilam o substrato do receptor de insulina (IRS-1) em resíduos inibitórios de serina/treonina em vez de tirosina, bloqueando a translocação das vesículas de GLUT4 para a membrana e deflagrando resistência insulínica e hiperglicemia compensatória.",
                "Os adipócitos hipertrofiados convertem a gordura visceral em oxigênio líquido puro que destrói as mitocôndrias musculares.",
                "A inflamação do tecido adiposo faz com que o pâncreas pare de produzir suco digestivo e passe a secretar bile no baço.",
                "Os macrófagos M1 devoram todos os neurônios do córtex motor cerebral causando paralisia dos quatro membros.",
                "A gordura visceral congela as artérias coronárias transformando o miocárdio em cartilagem hialina dura."
            ],
            "A",
            r"Etiopatogenia do estresse adipocitário e inflamação celular: Conforme os adipócitos uniloculares viscerais expandem seu diâmetro além do limite biofísico de difusão de oxigênio ($> 100 \text{ a } 150 \, \mu\text{m}$), instala-se um microambiente de hipóxia relativa tecidual. Isso deflagra estresse oxidativo no retículo endoplasmático e ativa a via de sinalização de morte celular necrótica. Células endoteliais e adipócitos estressados hipersecretam a proteína quimiotática de monócitos 1 (MCP-1). Monócitos circulantes migram para o tecido adiposo e diferenciam-se em macrófagos inflamatórios do subtipo M1, que circundam adipócitos necróticos formando as clássicas 'estruturas em coroa' (*crown-like structures*), liberando torrentes de Fator de Necrose Tumoral Alfa ($TNF-\alpha$), Interleucina 6 ($IL-6$) e resistina.",
            r"Fosforilação inibitória de IRS-1 e bloqueio da translocação de GLUT4: Em condições fisiológicas normais, a ligação da insulina à subunidade $\alpha$ do seu receptor de membrana ativa a atividade tirosina-cinase intrínseca da subunidade $\beta$, que autofosforila resíduos de tirosina no Substrato 1 do Receptor de Insulina (IRS-1), ativando a via PI3K/Akt necessária para a exocitose de vesículas contendo o transportador de glicose GLUT4 nos miócitos e adipócitos. Sob o bombardeio crônico de $TNF-\alpha$ e ácidos graxos livres saturados (via receptores Toll-like 4 - TLR4), as quinases de estresse JNK (c-Jun N-terminal kinase) e IKK$\beta$ (I$\kappa$B quinase) são ativadas. Essas enzimas promovem a fosforilação anômala em resíduos de serina e treonina do IRS-1. Essa alteração conformacional impede o acoplamento do IRS-1 com a subunidade p85 da PI3K, interrompendo a cascata intracelular. Sem o sinal da insulina, os transportadores GLUT4 permanecem sequestrados no citoplasma, as células musculares e adiposas não captam glicose e a glicemia sobe, forçando as células beta pancreáticas a uma hipersecreção crônica de insulina (hiperinsulinemia compensatória) que culmina na exaustão pancreática e Diabetes Mellitus tipo 2."
        ),
        (
            r"A regulação neuroendócrina central do apetite e do balanço energético corporal opera primordialmente no núcleo arqueado do hipotálamo, onde coexistem duas populações neuronais funcionalmente antagônicas: os neurônios orexígenos NPY/AgRP (que estimulam vorazmente a ingestão alimentar) e os neurônios anorexígenos POMC/CART (que promovem saciedade e aceleram o gasto calórico). Descreva como a leptina (produzida pelos adipócitos em proporção à massa gorda) e a grelina (secretada pelas células oxínticas do estômago vazio) atuam sobre essas populações neuronais hipotalâmicas e como se estabelece o estado patológico de 'Resistência Hipotalâmica à Leptina' na obesidade comum.",
            [
                r"A grelina estimula os neurônios NPY/AgRP deflagrando sensação de fome, enquanto a leptina inibe NPY/AgRP e estimula POMC/CART promovendo saciedade via receptores de melanocortina ($MC_4R$); na obesidade crônica, a hiperleptinemia persistente satura o transporte na barreira hematoencefálica e induz a superexpressão de SOCS3 e PTP1B nos neurônios POMC, bloqueando a via JAK2/STAT3 e anulando o sinal de saciedade.",
                "A leptina transforma o estômago em um saco de ar gasoso vazio enquanto a grelina congela o hipotálamo da criança.",
                "Ambos os hormônios atuam exclusivamente nos ossos dos braços aumentando o peso corporal por calcificação direta.",
                "A grelina é produzida pelo cérebro quando a pessoa bebe água gelada e a leptina é um veneno hepático bacteriano.",
                "Na obesidade o núcleo arqueado desliga todos os nervos do corpo fazendo a pessoa dormir vinte horas por dia."
            ],
            "A",
            r"Circuitos antagônicos no núcleo arqueado hipotalâmico: O núcleo arqueado é uma estrutura periventricular adjacente à eminência mediana dotada de barreira hematoencefálica fenestrada, permitindo o contato direto com sinais periféricos circulantes. Durante o jejum com estômago colabado e vazio, células neuroendócrinas oxínticas da mucosa gástrica secretam grelina no sangue. A grelina acopla-se a receptores GHSR nos neurônios orexígenos, estimulando a síntese e liberação do Neuropeptídeo Y (NPY) e da Proteína Relacionada a Agouti (AgRP). O AgRP atua como antagonista competitivo dos receptores de melanocortina 4 ($MC_4R$) no núcleo paraventricular, deflagrando comportamento compulsivo de busca por alimento e desacelerando o gasto energético. Em contrapartida, após a alimentação e em indivíduos eutróficos com tecido adiposo bem nutrido, a leptina plasmática atravessa o endotélio capilar cerebral e liga-se ao receptor de leptina isoformado longo (LepRb) nos neurônios do núcleo arqueado.",
            r"Sinalização de saciedade e mecanismo da resistência à leptina: A ativação do LepRb dispara a via JAK2/STAT3, que inibe os neurônios NPY/AgRP e transcreve o gene da Pró-opiomelanocortina (POMC). O POMC é clivado enzimaticamente em hormônio estimulador de alfa-melanócitos ($\alpha$-MSH), que se liga como agonista pleno nos receptores $MC_4R$ paraventriculares, disparando saciedade imediata e estimulando a eferência simpática para queimar calorias. Contudo, em indivíduos com obesidade induzida por dieta ultraprocessada hiperlipídica, os níveis séricos de leptina encontram-se astronomicamente elevados (hiperleptinemia crônica). Esse estímulo contínuo deflagra um mecanismo de retroalimentação inibitória celular severo: transcrição massiva da proteína supressora de sinalização de citocina 3 (SOCS3) e de tirosina-fosfatases (como PTP1B). Essas moléculas desfosforilam JAK2 e o receptor LepRb, paralisando a cascata intracelular. O cérebro 'torna-se cego' à leptina e interpreta erroneamente que o corpo está em inanição extrema, mantendo ativados os disparos orexígenos de busca por comida hipercalórica mesmo com estoques de gordura corporal abundantes."
        ),
        (
            r"A ingestão massiva e continuada de produtos ultraprocessados ricos em xarope de milho com alto teor de frutose (HFCS) impõe uma sobrecarga metabólica hepática ímpar em comparação à glicose pura. Enquanto a captação e fosforilação da glicose pelos hepatócitos é finamente regulada pela fosfofrutocinase-1 (PFK-1) e pelos níveis intracelulares de ATP e citrato, a frutose é captada independentemente de insulina e fosforilada pela enzima frutoquinase (cetoquinase). Sob a bioquímica metabólica, quais são as consequências dessa entrada irrestrita de frutose na glicólise hepática sobre a depleção de nucleotídeos de adenina (com geração de ácido úrico) e sobre a lipogênese de novo (acúmulo de triacilgliceróis e VLDL)?",
            [
                r"A frutoquinase não possui regulação por retroalimentação negativa e consome ATP velozmente, gerando depleção transitória de fosfato intracelular e ativação da desaminase de AMP, elevando a produção de ácido úrico; concomitantemente, o excesso descontrolado de trioses-fosfato alimenta a síntese massiva de Acetil-CoA e glicerol-3-fosfato, acelerando a lipogênese de novo e provocando esteatose hepática não alcoólica e hipertrigliceridemia.",
                "A frutose transforma-se em oxigênio líquido puro no fígado, impedindo que os hepatócitos sofram oxidação metabólica.",
                "A enzima frutoquinase decompõe o açúcar em cristais de chumbo que paralisam a vesícula biliar da criança.",
                "O xarope de milho é absorvido pelos alvéolos pulmonares e convertido diretamente em hemoglobina na traqueia.",
                "A entrada de frutose induz a proliferação de glicose de mesa nos rins, curando o diabetes infantil espontaneamente."
            ],
            "A",
            r"Fosforilação irrestrita e depleção de adenina com hiperuricemia: Ao atingir o fígado via veia porta, a frutose é internalizada pelo transportador GLUT5/GLUT2 e imediatamente fosforilada em frutose-1-fosfato pela enzima frutoquinase (cetohexoquinase - KHK). Ao contrário da glucoquinase/hexoquinase da via da glicose, a KHK não possui sítio alostérico inibitório para ATP ou citrato; ela fosforila a frutose a uma taxa máxima sem freio cinético. Isso consome avidamente grupos fosfato do ATP intracelular, provocando queda abrupta nos níveis de ATP hepático e acúmulo de AMP. O excesso de AMP ativa a enzima AMP-desaminase (AMPD2), desviando os nucleotídeos para a via de degradação de purinas (AMP $\to$ IMP $\to$ inosina $\to$ hipoxantina $\to$ xantina $\to$ ácido úrico). O ácido úrico gerado inibe a sintase de óxido nítrico endotelial (eNOS) e induz estresse oxidativo mitocondrial nos hepatócitos, contribuindo para hipertensão e lesão celular precoce.",
            r"Derivação lipogênica desgovernada e esteatose hepática: A aldolase B cliva a frutose-1-fosfato em di-hidroxiacetona-fosfato (DHAP) e gliceraldeído, que são fosforilados e ingressam na via glicolítica a jusante da fosfofrutocinase-1 (PFK-1). A PFK-1 é a enzima marca-passo essencial que interrompe a quebra de glicose quando a célula possui energia abundante; ao contornar essa 'catraca bioquímica' regulatória, a carga maciça de intermediários carbonosos inunda o Ciclo de Krebs com excesso desmedido de Acetil-CoA e citrato. O citrato é exportado ao citosol e clivado pela ATP-citrato liase em Acetil-CoA e oxaloacetato. A Acetil-CoA carboxilase (ACC) sintetiza malonil-CoA, que ativa a ácido graxo sintase (FAS) e inibe a carnitina palmitoiltransferase-1 (CPT-1), paralisando a queima mitocondrial de gorduras por beta-oxidação. Ácidos graxos recém-sintetizados esterificam-se com o glicerol derivado da frutose, empacotando trilhões de moléculas de triglicerídeos. O excesso ultrapassa a taxa de exportação por lipoproteínas de densidade muito baixa (VLDL), retendo gotículas lipídicas nos hepatócitos (esteatose hepática micro e macrovesicular com risco de esteato-hepatite inflamatória e fibrose precoce)."
        ),
        (
            r"O metabolismo e a homeostase óssea do cálcio e do fósforo dependem do eixo hormonal coordenado pelo Paratormônio (PTH, sintetizado pelas glândulas paratireoides) e pelo Calcitriol ($1,25(\text{OH})_2\text{D}_3$, a forma hormonal ativa da vitamina D sintetizada pela $1\alpha$-hidroxilase renal). Em uma criança submetida a privação severa de luz solar e com dieta nula em laticínios ou peixes (raquitismo nutricional carencial grave), explique a sequência fisiopatológica que conduz ao hiperparatireoidismo secundário e descreva como a falha na mineralização da placa de crescimento epifisária resulta nas deformidades ósseas clássicas (rosário raquítico e pernas arqueadas em valgo ou varo).",
            [
                r"A falta de vitamina D e cálcio reduz a absorção intestinal de cálcio e provoca hipocalcemia sérica, estimulando as paratireoides a secretarem PTH em excesso (hiperparatireoidismo secundário); o PTH mobiliza cálcio dos ossos ativando osteoclastos e espoliando fósforo na urina, impedindo a formação de cristais de hidroxiapatita na cartilagem de crescimento, que se torna espessada, desorganizada e maleável, deformando-se sob a carga do peso corporal.",
                "A carência de vitamina D faz o fígado secretar ácido clorídrico dentro da medula óssea, dissolvendo as costelas torácicas.",
                "O raquitismo é provocado por uma infecção bacteriana nos alvéolos pulmonares que destrói a cartilagem dos joelhos.",
                "A falta de sol congela o cálcio nos rins transformando toda a urina em pedras de quartzo puro.",
                "O PTH em excesso induz a formação de dentes extras dentro dos ventrículos cardíacos bloqueando a circulação arterial."
            ],
            "A",
            r"Hipocalcemia e ativação do eixo PTH-renal: O calcitriol atua na mucosa duodenal e jejunal induzindo a transcrição de canais epiteliais apicais de cálcio (TRPV6), de proteínas carreadoras citoplasmáticas (calbindina-D9k) e de bombas basolaterais de extrusão ($PMCA_{1b}$ e NCX1). Sem vitamina D ou sob aporte alimentar nulo de cálcio, a taxa de absorção enterocítica de cálcio desaba de 40% para menos de 10%, induzindo hipocalcemia sérica transitória. O receptor sensor de cálcio (CaSR) na membrana das células principais das paratireoides detecta a baixa de $Ca^{2+}$ ionizado e responde desinibindo a secreção contínua e massiva de Paratormônio (hiperparatireoidismo secundário).",
            r"Falha de mineralização epifisária e biomecânica das deformidades ósseas: O PTH elevado atua nos osteoblastos aumentando a expressão de RANKL, que estimula a osteoclastogênese para reabsorver a matriz óssea e jogar cálcio no sangue para manter a homeostase neuromuscular cardíaca. Nos rins, o PTH estimula a reabsorção de cálcio, mas inibe violentamente os cotransportadores de fosfato (NaPi-IIa) no túbulo contorcido proximal, provocando fosfatúria maciça e hipofosfatemia severa. A precipitação de cristais de hidroxiapatita mineral ($Ca_{10}(PO_4)_6(OH)_2$) requer um produto de solubilidade iônico ótimo ($[Ca^{2+}] \times [PO_4^{3-}]$). Com a hipofosfatemia extrema, os condrócitos hipertróficos da zona de cartilagem da placa de crescimento epifisária não conseguem sofrer apoptose fisiológica nem mineralizar a matriz colágena provisória. A matriz cartilaginosa prolifera caoticamente sem ossificação, gerando alargamento desordenado das metáfises ósseas (visível clinicamente na junção costocondral como 'rosário raquítico' e no alargamento dos punhos e tornozelos). Sob as forças gravitacionais e mecânicas da locomoção ereta, os ossos longos amolecidos e desprovidos de rigidez mineral vergam-se progressivamente, consolidando o arqueamento permanente das tíbias e fêmures (genu varo ou genu valgo)."
        ),
        (
            r"A microbiota intestinal humana saudável abriga dezenas de trilhões de microrganismos que mantêm uma barreira biofísica e imunológica rigorosa com as células epiteliais do cólon. O consumo crônico de dietas ricas em ultraprocessados (compostos por aditivos químicos emulsionantes sintéticos como polissorbato 80 e carboximetilcelulose, associados à escassez drástica de fibras alimentares) induz disbiose e quebra da homeostase da mucosa. Explique como os emulsionantes afetam a camada de muco protetor intestinal e descreva a via patogênica pela qual a translocação de endotoxinas bacterianas (LPS) para a circulação portal deflagra a endotoxemia metabólica crônica.",
            [
                r"Emulsionantes sintéticos solubilizam quimicamente e afinam a camada de muco protetora secretada pelas células caliciformes, permitindo a aproximação e contato direto de bactérias com a borda epitelial; a perda de junções de oclusão permite que o LPS bacteriano atropele a barreira e penetre na veia porta, ativando receptores TLR4 sistêmicos e deflagrando inflamação crônica de baixo grau que agrava a obesidade e o diabetes.",
                "Os emulsionantes industriais digerem completamente todas as bactérias intestinais tornando o intestino um tubo estéril e seco.",
                "A microbiota do cólon utiliza os conservantes alimentares para fabricar oxigênio puro que substitui a hematose pulmonar.",
                "O polissorbato 80 converte as células epiteliais em ossos sólidos impedindo qualquer passagem de água ou fezes.",
                "A translocação bacteriana induz a regeneração espontânea de todas as vilosidades duplicando a absorção de proteínas."
            ],
            "A",
            r"Detergência mecânica da camada de muco e invasão epitelial: O epitélio colônico é protegido por uma barreira bilaminar contínua de muco composta primordialmente pela glicoproteína mucina-2 (MUC2), sintetizada por células caliciformes. A camada interna de muco é estéril, densa e impermeável, impedindo fisicamente que a vasta biomassa bacteriana luminal encoste na superfície dos colonócitos. Emulsionantes alimentares sintéticos presentes em sorvetes industriais, chocolates e molhos prontos (como o carboximetilcelulose e o polissorbato 80) possuem propriedades tensoativas detergentes anfifílicas. Eles desestabilizam e solubilizam a rede tridimensional de polímeros de mucina, afinando a camada protetora e permitindo que espécies comensais e patobiontes migrem através do biofilme e façam contato físico direto com a membrana apical dos enterócitos.",
            r"Endotoxemia metabólica e inflamação sistêmica via TLR4: Esse contato bacteriano anômalo desencadeia a desorganização das proteínas das junções de oclusão (*tight junctions*, como zonula occludens-1, ocludinas e claudinas), aumentando a permeabilidade paracelular intestinal (*leaky gut syndrome*). O lipopolissacarídeo (LPS, endotoxina da membrana externa de bactérias gram-negativas) transloca-se da luz intestinal para a lâmina própria, caindo nas vênulas mesentéricas que drenam para a veia porta-hepática. No fígado e nos tecidos periféricos, o LPS liga-se à proteína carreadora LBP e ativa o complexo de receptores CD14/Toll-like 4 (TLR4) nos macrófagos e células de Kupffer. A ativação crônica da via dependente de MyD88 deflagra a translocação nuclear contínua do fator $NF-\kappa B$, secretando citocinas pró-inflamatórias ($TNF-\alpha$, $IL-1\beta$, $IL-6$). Esse quadro de 'endotoxemia metabólica subclínica' crônica perpetua a inflamação de baixo grau nos leitos vasculares, no parênquima hepático e no tecido adiposo, acelerando a resistência insulínica e a aterogênese precoce."
        ),
        (
            r"O metabolismo dos aminoácidos ingeridos na alimentação atua de forma decisiva na regulação da síntese e degradação proteica muscular através da via de sinalização intracelular da proteína alvo mecanicista da rapamicina no complexo 1 (mTORC1). Dentre os aminoácidos de cadeia ramificada (BCAA), a leucina é considerada o mais potente gatilho anabólico molecular. Como a disponibilidade de leucina citoplasmática é detectada pelos sensores Sestrin2 e pelas GTPases Rag, e de que forma a ativação da mTORC1 na musculatura esquelética previne a sarcopenia e a proteólise mediada pelo sistema ubiquitina-proteassomo?",
            [
                r"A leucina liga-se ao sensor Sestrin2 liberando o complexo GATOR2, o que ativa as pequenas GTPases Rag para ancorar a quinase mTORC1 na membrana lisossomal (onde é ativada por Rheb); a mTORC1 ativada fosforila a p70S6K e inibe a 4E-BP1, estimulando a tradução ribossômica e inibindo a expressão de ubiquitina-ligases musculares (Atrogin-1 e MuRF1).",
                "A leucina atua dentro do núcleo celular transformando as moléculas de DNA em filamentos de colágeno sem usar RNA mensageiro.",
                "O aminoácido leucina é convertido em glicose na saliva para queimar as proteínas durante a corrida no recreio.",
                "A via da mTORC1 serve apenas para destruir as mitocôndrias musculares forçando a célula a viver de fermentação.",
                "Os BCAA desativam todos os ribossomos do corpo humano para economizar aminoácidos nos ossos do crânio."
            ],
            "A",
            r"Mecanismo de sensoriamento de leucina e translocação lisossomal da mTORC1: A síntese de proteínas musculares é rigidamente dependente da disponibilidade de aminoácidos essenciais. Quando a leucina plasmática derivada da digestão proteica ingressa no sarcoplasma via transportadores LAT1 (SLC7A5), ela atua como ligante direto do sensor citosólico Sestrin2. Em baixas concentrações de leucina, a Sestrin2 inibe o complexo proteico GATOR2. A ligação da leucina induz dissociação conformacional entre Sestrin2 e GATOR2. O GATOR2 livre inibe o complexo inibidor GATOR1, permitindo que as pequenas GTPases Rag heterodiméricas (RagA/B em estado ligado a GTP e RagC/D ligado a GDP) assumam conformação ativa. O complexo Rag ativado recruta fisicamente a serina/treonina quinase mTORC1 do citoplasma para a superfície externa da membrana lisossomal. Na membrana lisossomal, a mTORC1 entra em contato com a GTPase Rheb (ativada pela insulina e IGF-1 via via Akt), atingindo ativação catalítica plena.",
            r"Efetores anabólicos e repressão da via atrófica ubiquitina-proteassomo: A mTORC1 fosforila diretamente dois efetores centrais da maquinaria de tradução proteica: a proteína quinase ribossomal p70S6K (que fosforila a proteína ribossomal S6) e a proteína de ligação ao fator de iniciação eucariótico 4E 1 (4E-BP1). A fosforilação da 4E-BP1 provoca sua dissociação do eIF4E, permitindo que este forme o complexo de iniciação eIF4F na extremidade cap 5' dos mRNAs, disparando a tradução e síntese de novas proteínas miofibrilares (actina e miosina). Simultaneamente, a mTORC1 fosforila e inativa o fator de transcrição FoxO (Forkhead box O), impedindo sua translocação para o núcleo celular. Isso bloqueia a transcrição das principais E3 ubiquitina-ligases específicas do músculo esquelético — Atrogin-1 (MAFbx) e MuRF1 (Muscle RING Finger 1) —, prevenindo a ubiquitinação e a subsequente degradação das proteínas contráteis no proteassomo 26S, mantendo o balanço proteico muscular líquido positivo e protegendo contra a desnutrição atrófica."
        ),
        (
            r"Em estudos epidemiológicos sobre o estado nutricional de populações pediátricas, os índices antropométricos preconizados pela Organização Mundial da Saúde (OMS) avaliam z-escores para três parâmetros essenciais: Peso para Idade (P/I), Altura para Idade (A/I) e Índice de Massa Corporal para Idade (IMC/I). Em uma triagem escolar em uma região de vulnerabilidade social extrema, uma criança de 9 anos apresentou z-escore de A/I de $-3{,}2$ desvios-padrão e z-escore de IMC/I de $-0{,}4$ desvios-padrão. Como a epidemiologia nutricional e a pediatria interpretam esse padrão de crescimento biológico em termos de desnutrição crônica pregressa (stunting) versus desnutrição aguda atual (wasting)?",
            [
                r"O déficit acentuado de estatura para a idade ($z < -3{,}0$) associado a um IMC para idade dentro da faixa de normalidade indica 'Desnutrição Crônica Pregressa' com baixa estatura severa (stunting), decorrente de carências nutricionais e infecções cumulativas prolongadas nos primeiros anos de vida que comprometeram de forma irreversível o potencial genético de crescimento estatural sem emaciação aguda no presente.",
                "Os valores comprovam que a criança possui obesidade mórbida mascarada que exige a remoção cirúrgica de todo o tecido muscular.",
                "O padrão indica que a criança é geneticamente um gigante e que a altura foi medida com fita métrica defeituosa.",
                "O z-escore negativo de altura significa que a criança está encolhendo dez centímetros por semana devido ao consumo de verduras.",
                "Essa condição é uma infecção bacteriana passageira da garganta que não tem nenhuma relação com o histórico de alimentação."
            ],
            "A",
            r"Conceituação epidemiológica e curvas de crescimento da OMS: O z-escore expressa o número de desvios-padrão pelo qual um valor antropométrico individual se afasta da mediana de referência de uma população saudável padrão da OMS de mesma idade e sexo. Um z-escore inferior a $-2{,}0$ define déficit nutricional moderado, e valores inferiores a $-3{,}0$ definem déficit severo. O índice Altura para Idade (A/I) é o mais sensível indicador biológico de longo prazo: reflete o acúmulo histórico de privações nutricionais, saneamento básico inadequado e episódios repetidos de infecções entéricas nos primeiros 1.000 dias de vida (da gestação aos dois anos de idade). Quando a carência se estende por essa janela crítica de plasticidade epigenética, o ritmo de divisão condrocítica epifisária desacelera de modo permanente, consolidando o nanismo nutricional ou déficit estatural crônico (*stunting*).",
            r"Diferenciação clínica entre comprometimento crônico e agudo: O índice de IMC para Idade (ou Peso para Estatura) reflete a proporcionalidade corporal e a massa de tecidos moles (músculo e gordura) em relação ao esqueleto no momento presente. Um déficit agudo severo ($z < -2{,}0$ ou $-3{,}0$) configuraria desnutrição aguda ou emaciação (*wasting*), na qual o corpo consome seus estoques de emergência para manter a homeostase. No caso descrito, o z-escore de IMC/I em $-0{,}4$ demonstra que, para a sua baixa estatura atual, a criança apresenta peso proporcional e massa corpórea preservada no momento da avaliação. Trata-se do clássico quadro de desnutrição pregressa estabilizada: a criança sobreviveu à escassez infantil inicial às custas do sacrifício irreversível de sua curva estatural definitiva, mantendo-se em 'proporção harmônica, porém em escala corporal reduzida', com sequelas permanentes sobre a capacidade aeróbica máxima e o desenvolvimento de habilidades cognitivas avançadas."
        ),
        (
            r"O metabolismo hepático do álcool etílico (etanol) e o catabolismo das gorduras compartilham o pool de cofatores de oxirredução $NAD^+/NADH$ no citoplasma e na matriz mitocondrial dos hepatócitos. A oxidação massiva de duas moléculas de etanol a acetato (via álcool desidrogenase citosólica e aldeído desidrogenase mitocondrial) consome avidamente duas moléculas de $NAD^+$, elevando astronomicamente a razão $NADH/NAD^+$ intracelular. Como essa alteração drástica no potencial de oxirredução hepatocítico paralisa a gliconeogênese (promovendo hipoglicemia em jejum) e inibe a beta-oxidação de ácidos graxos, induzindo esteatose hepática alcoólica aguda?",
            [
                r"A elevada razão $NADH/NAD^+$ desloca o equilíbrio da lactato desidrogenase para a formação excessiva de lactato e da malato desidrogenase para a redução de oxaloacetato a malato, esgotando os substratos primordiais para a gliconeogênese; simultaneamente, o excesso de $NADH$ inibe as enzimas da beta-oxidação mitocondrial e estimula a síntese de glicerol-3-fosfato, forçando os ácidos graxos livres a serem reesterificados em triglicerídeos que se acumulam no fígado.",
                "O etanol consome todo o oxigênio do sangue venoso transformando as artérias do fígado em tubos de madeira dura.",
                "A degradação do álcool faz o fígado sintetizar insulina pura em escala planetária no abdômen.",
                "O acetato gerado pelo álcool atua queimando todos os neurônios do córtex cerebral por combustão química espontânea.",
                "O consumo de álcool acelera a síntese de glicose no estômago impedindo que qualquer pessoa sofra de hipoglicemia."
            ],
            "A",
            r"Bloqueio da gliconeogênese pelo desvio do equilíbrio redox: A oxidação do etanol a acetaldeído no citosol consome $NAD^+$, e a subsequente conversão de acetaldeído a acetato na matriz mitocondrial consome outra molécula de $NAD^+$, gerando acúmulo exorbitante de $NADH$ ($NADH/NAD^+ \uparrow$). Essa alteração redox desloca termodinamicamente equilíbrios enzimáticos reversíveis fundamentais da gliconeogênese no sentido redutor. O piruvato citoplasmático é convertido em excesso para ácido lático pela lactato desidrogenase ($Piruvato + NADH + H^+ \to Lactato + NAD^+$), provocando acidose lática metabólica e drenando o piruvato necessário para a carboxilação a oxaloacetato. Concomitantemente, o oxaloacetato mitocondrial é reduzido a malato. Desprovido de piruvato e oxaloacetato, o fígado torna-se incapaz de sustentar a via da gliconeogênese. Se o indivíduo estiver em jejum (com estoques de glicogênio hepático já depletados), instala-se um quadro de hipoglicemia profunda refratária com risco de convulsões e coma hipoglicêmico.",
            r"Inibição da beta-oxidação e gênese da esteatose hepática alcoólica: Paralelamente, no interior da matriz mitocondrial, a beta-oxidação dos ácidos graxos requer um suprimento abundante de $NAD^+$ oxidado para a atividade catalítica da enzima L-3-hidroxiacil-CoA desidrogenase. Com a escassez crítica de $NAD^+$ e saturação de $NADH$, a via da beta-oxidação é paralisada por inibição por produto. Os ácidos graxos de cadeia longa não conseguem ser queimados no Ciclo de Krebs. Ao mesmo tempo, o excesso citoplasmático de $NADH$ desvia a di-hidroxiacetona-fosfato (DHAP) para a formação de glicerol-3-fosfato. Os ácidos graxos livres não oxidados são rapidamente esterificados com esse glicerol-3-fosfato pela enzima diacilglicerol aciltransferase (DGAT). Trilhões de gotículas lipídicas de triacilgliceróis insolúveis acumulam-se no citoplasma dos hepatócitos centrolobulares (esteatose microvesicular aguda), comprometendo a microcirculação sinusoidal e a respiração tecidual."
        ),
        (
            r"A absorção intestinal da vitamina B12 (cobalamina) é um dos processos fisiológicos mais complexos e vulneráveis de todo o trato gastrointestinal, envolvendo uma cadeia coordenada de interações proteicas ao longo da cavidade oral, estômago, duodeno e íleo terminal. Em pacientes submetidos a gastrectomia total ou portadores de Gastrite Atrófica Autoimune (com destruição de células parietais por autoanticorpos contra a bomba $H^+/K^+$-ATPase e contra o Fator Intrínseco), qual é o mecanismo patogênico que culmina na 'Anemia Megaloblástica por Anemia Perniciosa' associada à 'Degeneração Combinada Subaguda da Medula Espinhal'?",
            [
                r"A ausência de Fator Intrínseco gástrico impede a formação do complexo estável com a cobalamina resistente à proteólise duodenal, impossibilitando sua captação pelos receptores cubilina no íleo terminal; a carência celular de B12 paralisa a metionina sintase (bloqueando a síntese de DNA e deflagrando assincronia núcleo-citoplasmática com megaloblastos) e a metilmalonil-CoA mutase, acumulando ácido metilmalônico que desmieliniza os cordões posteriores e laterais da medula espinhal.",
                "A gastrite autoimune transforma a vitamina B12 em ácido sulfúrico que queima os glóbulos vermelhos na traqueia.",
                "Sem fator intrínseco o sangue venoso vira leite desnatado nos capilares intestinais.",
                "A vitamina B12 ausente faz com que os leucócitos ataquem os ossos do tórax causando fraturas costais.",
                "A gastrectomia total cura a anemia do paciente porque a comida não entra mais em contato com o estômago."
            ],
            "A",
            r"Fisiologia do trânsito digestório da cobalamina: A vitamina B12 alimentar provém exclusivamente de fontes animais onde está conjugada a proteínas. Na boca, as glândulas salivares secretam haptocorrina (proteína R). No estômago, o ácido clorídrico ($HCl$) e a pepsina clivam a vitamina dos alimentos, permitindo que a haptocorrina se ligue avidamente à B12 para protegê-la do meio ácido estomacal. Simultaneamente, as células parietais do corpo e fundo gástrico sintetizam e secretam o Fator Intrínseco (FI). Ao passar para o duodeno alcalino, as proteases pancreáticas hidrolisam a haptocorrina, liberando a B12 para associar-se ao Fator Intrínseco em um complexo heterodimérico resistente à digestão proteolítica. Esse complexo transita intacto por todo o jejuno até atingir o íleo terminal, onde a porção do Fator Intrínseco liga-se especificamente ao complexo receptor transmembrana de endocitose Cubam (formado pelas proteínas cubilina e amnionless) na borda em escova enterocítica, sendo internalizado por endocitose.",
            r"Bioquímica da megaloblastose e neurotoxicidade medular: A cobalamina é cofator obrigatório de apenas duas reações bioquímicas nos mamíferos: 1) No citosol, a *Metionina Sintase* requer metilcobalamina para converter homocisteína em metionina, transferindo um grupo metil do $N^5$-metiltetra-hidrofolato para regenerar tetra-hidrofolato livre (THF). Sem B12, o folato intracelular fica 'preso' na forma inativa de metilfolato (*armadilha do folato*). Sem THF, a enzima timidilato sintase não consegue sintetizar dTMP para o DNA. Células em intensa proliferação da medula óssea sofrem parada na fase S do ciclo celular: o citoplasma e a hemoglobina continuam crescendo normalmente enquanto o núcleo não consegue se duplicar (assincronia de maturação núcleo-citoplasmática), gerando eritrócitos gigantes frágeis (macrócitos e megaloblastos) que sofrem apoptose intramedular (eritropoiese ineficaz com anemia severa). 2) Na mitocôndria, a *Metilmalonil-CoA Mutase* requer adenosilcobalamina para converter metilmalonil-CoA em succinil-CoA. Na carência de B12, o metilmalonil-CoA acumula-se e é convertido em ácido metilmalônico, que se incorpora anômalamente aos ácidos graxos dos fosfolipídios neuronais, desestabilizando e degradando as bainhas de mielina dos tratos corticoespinhais e grácil/cuneiforme da medula espinhal (Degeneração Combinada Subaguda com ataxia sensorial, perda da propiocepção e parestesias espásticas irreversíveis se não tratadas prontamente)."
        ),
        (
            r"O estresse osmótico e os distúrbios eletrolíticos mais ameaçadores em crianças com quadros severos de diarreia aquosa aguda por cólera (*Vibrio cholerae*) decorrem da superexpressão secretora de íons no intestino delgado mediada pela toxina colérica. A toxina induz a ribosilação contínua de ADP na subunidade alfa estimuladora da proteína G ($G\alpha_s$), mantendo a adenilato ciclase permanentemente ativada com elevação colossal de $cAMP$ intracelular nos enterócitos das criptas, o que força a abertura contínua dos canais de cloreto CFTR e secreção massiva de água e eletrólitos na luz intestinal. Sob a biofísica de membranas, qual é o fundamento fisiológico milagroso que permitiu a criação da Terapia de Reidratação Oral (TRO) preconizada pela OMS baseada estritamente na solução combinada de água, cloreto de sódio e glicose?",
            [
                r"Mesmo com a adenilato ciclase e o canal CFTR hiperativados pela toxina, o cotransportador de sódio-glicose tipo 1 (SGLT1) na borda em escova apical das vilosidades permanece completamente intacto e funcional; o influxo acoplado de sódio e glicose cria uma força osmótica que arrasta passivamente moléculas de água de volta para o sangue, reidratando o paciente por via enteral e salvando milhões de vidas.",
                "A glicose oral atua como um veneno biológico que mata as bactérias do cólera em menos de dois segundos de contato.",
                "A solução de reidratação oral fecha cirurgicamente todos os capilares sanguíneos do paciente para impedir saídas de água.",
                "O sal de cozinha fornecido na TRO transforma o sangue em uma massa cristalina imune a desidratações.",
                "A toxina colérica dissolve as células musculares do abdômen transformando-as em gordura saturada protetora."
            ],
            "A",
            r"Mecanismo da diarreia secretora fulminante mediada por $cAMP$: A toxina colérica atua nas células epiteliais das criptas de Lieberkühn. A subunidade A1 da toxina liga-se ao $NAD^+$ intracelular e catalisa a transferência de um grupo ADP-ribose para a subunidade $\alpha_s$ do complexo heterotrimérico da proteína G. Essa modificação pós-traducional inativa irreversivelmente a atividade GTPásica intrínseca da subunidade $G\alpha_s$, impedindo a hidrólise de GTP em GDP. A subunidade permanece travada em conformação ativada contínua, estimulando sem freio a enzima adenilil ciclase de membrana. A produção torrencial de $AMP$ cíclico ativa a Proteína Quinase A (PKA), que fosforila e mantém persistentemente abertos os canais condutores de cloreto CFTR na membrana apical. Grandes quantidades de íons cloreto ($Cl^-$) são ejetadas para a luz intestinal, arrastando íons sódio ($Na^+$) pelo espaço paracelular eletrogênico e atraindo água livre por força osmótica, deflagrando perdas hídricas desastrosas de até 1 litro por hora de fezes líquidas incolores em 'água de arroz'.",
            r"Resgate hemodinâmico enteral via integridade funcional de SGLT1: Em meio a esse colapso secretor, os enterócitos maduros das vilosidades intestinais preservam um sistema de transporte completamente independente da via da adenilil ciclase: o cotransportador apical $Na^+$/glicose 1 (SGLT1). Descoberto na década de 1960 e classificado pela revista científica *The Lancet* como o mais importante avanço médico do século XX, o SGLT1 realiza o transporte ativo secundário acoplando estequiometricamente o transporte de dois íons de sódio a uma molécula de glicose. A administração de uma solução oral equimolar de glicose e sais ($NaCl$, citrato trissódico, $KCl$) ativa maciçamente o SGLT1. O transporte conjunto de $Na^+$ e glicose gera uma formidável força osmótica transcelular e nos espaços intercelulares basolaterais, arrastando até 300 moléculas de água pura por cada ciclo de transporte do carreador, vencendo o gradiente secretor das criptas e devolvendo água e eletrólitos à circulação portal em taxas de até centenas de mililitros por hora, revertendo o choque hipovolêmico sem necessidade de infusão venosa."
        ),
        (
            r"O metabolismo hepático e renal da vitamina D exige duas hidroxilações sequenciais para transformar o colecalciferol inativo no hormônio biologicamente ativo Calcitriol ($1,25\text{-di-hidroxicolecalciferol}$). Em pacientes portadores de 'Doença Renal Crônica' em estágio avançado com perda de mais de 70% dos néfrons funcionais, o parênquima renal perde a capacidade de expressar a enzima mitocondrial $1\alpha$-hidroxilase (CYP27B1). Explique as repercussões integradas desse déficit enzimático sobre os níveis de calcitriol sérico, sobre o desenvolvimento de Osteodistrofia Renal e sobre a calcificação vascular metastática decorrente do produto fosfocálcico excessivo.",
            [
                r"A perda da $1\alpha$-hidroxilase renal despenca a síntese de Calcitriol, reduzindo drasticamente a absorção intestinal de cálcio e deflagrando hiperparatireoidismo secundário extremo; simultaneamente, a incapacidade dos rins de excretar fósforo gera hiperfosfatemia crônica que, combinada à espoliação óssea de cálcio, eleva o produto fosfocálcico promovendo calcificação difusa da túnica média das artérias (arteriolopatia urêmica calcificante).",
                "A doença renal crônica faz com que os ossos se transformem em cartilagem elástica transparente curando qualquer dor esquelética.",
                "A ausência de calcitriol faz o fígado sintetizar vitamina C em excesso causando sangramento nas cordas vocais.",
                "O fósforo acumulado nos rins evapora pela pele durante a micção sem nenhum efeito sobre as artérias.",
                "Os pacientes renais desenvolvem hipercalcemia instantânea porque a saliva substitui a filtração dos glomérulos."
            ],
            "A",
            r"Bioquímica da ativação da vitamina D e colapso na falência renal: O colecalciferol sintetizado na pele ou absorvido na dieta sofre sua primeira hidroxilação no carbono 25 no retículo endoplasmático dos hepatócitos pela enzima 25-hidroxilase (CYP2R1), gerando o calcidiol ($25\text{-OH-vitamina D}$), a principal forma de reserva circulante. Para tornar-se funcionalmente ativo, o calcidiol precisa transitar pelos capilares glomerulares e ser reabsorvido pelas células dos túbulos contorcidos proximais renais através do complexo receptor megalina-cubilina. No compartimento mitocondrial dos túbulos proximais, a enzima citocromo P450 $1\alpha$-hidroxilase (CYP27B1) insere uma hidroxila no carbono 1, gerando o Calcitriol ($1,25(\text{OH})_2\text{D}_3$). Conforme a massa de néfrons é destruída pela esclerose renal, a expressão da $1\alpha$-hidroxilase despenca, e os níveis de calcitriol tornam-se indetectáveis no plasma.",
            r"Fisiopatologia da osteodistrofia e arteriolopatia calcificante: A escassez de calcitriol colapsa a absorção intestinal de cálcio, induzindo hipocalcemia crônica. Paralelamente, como os rins são o único órgão de excreção de fósforo do organismo, a queda na filtração glomerular gera retenção massiva de fosfato no sangue (hiperfosfatemia crônica). Esse desbalanço dispara uma hiperplasia autônoma descontrolada das glândulas paratireoides (hiperparatireoidismo secundário grave), que passam a secretar níveis astronômicos de PTH. O PTH alto induz reabsorção osteoclástica desgovernada na tentativa de normalizar o cálcio sérico, transformando a matriz óssea em tecido conjuntivo fibroso desmineralizado com cistos (*osteíte fibrosa cística* / osteodistrofia renal). Quando o produto da multiplicação das concentrações séricas de cálcio total e fósforo ultrapassa o limiar físico-químico crítico ($[Ca] \times [P] > 55 \text{ mg}^2/\text{dL}^2$), a solução plasmática atinge supersaturação. Cristais de fosfato de cálcio precipitam-se espontaneamente no interstício tecidual, particularmente na lâmina elástica interna da túnica média de artérias e arteríolas musculares de todo o organismo (esclerose de Mönckeberg e calcifilaxia), tornando as paredes vasculares rígidas como tubos de concreto, deflagrando isquemia periférica, necrose tecidual e elevando dramaticamente a mortalidade cardiovascular."
        ),
        (
            r"A fenilcetonúria clássica (PKU) é um erro inato do metabolismo autossômico recessivo provocado por mutações no gene que codifica a enzima hepática fenilalanina hidroxilase (PAH), que converte o aminoácido essencial fenilalanina em tirosina utilizando a biopterina tetraidro ($BH_4$) como cofator. Quando um recém-nascido com PKU não é diagnosticado precocemente pela triagem neonatal (Teste do Pezinho) e passa a ingerir proteínas raras de leite comum ou fórmulas normais, qual é a via patogênica molecular pela qual o acúmulo de fenilalanina e de seus cetoácidos derivados deflagra lesão cerebral irreversível com deficiência intelectual severa?",
            [
                r"O excesso de fenilalanina plasmática satura competitivamente o transportador de aminoácidos neutros grandes (LAT1) na barreira hematoencefálica, impedindo a entrada de tirosina e triptofano no cérebro (bloqueando a síntese de dopamina, noradrenalina e serotonina) e inibindo a mielinização dos axônios e a respiração mitocondrial neural.",
                "A fenilalanina acumulada evapora através dos ossos do crânio tornando o cérebro um órgão oco e seco.",
                "A falta de fenilalanina hidroxilase faz o estômago secretar saliva ácida que digere os alvéolos pulmonares.",
                "Os cetoácidos derivados da fenilalanina transformam o sangue arterial em água pura sem hemoglobina.",
                "O recém-nascido desenvolve gigantismo ósseo acelerado crescendo dez centímetros por dia até romper os tendões."
            ],
            "A",
            r"Bloqueio de hidroxilação e desvio de rotas metabólicas: Na ausência da atividade catalítica da PAH nos hepatócitos, a fenilalanina alimentar não pode ser convertida em tirosina, atingindo concentrações neurotóxicas no plasma ($> 1.200 \, \mu\text{mol/L}$, contra valores normais $< 120 \, \mu\text{mol/L}$). Sob essa sobrecarga, a fenilalanina sofre transaminação secundária gerando metabólitos anômalos altamente tóxicos: fenilpiruvato, fenillactato e fenilacetato (que confere à urina o odor característico de 'camundongo').",
            r"Competição no carreador LAT1 e comprometimento neuroquímico: O transportador SLC7A5 (LAT1) na barreira hematoencefálica possui alta afinidade compartilhada por fenilalanina, tirosina e triptofano. Em concentrações micromolares exorbitantes, a fenilalanina ocupa mais de 90% dos sítios carreadores de LAT1, estabelecendo inibição competitiva extrema que impede o influxo de tirosina e triptofano para o parênquima encefálico. Sem tirosina e triptofano intracelulares, a síntese de neurotransmissores monoaminérgicos vitais (dopamina, noradrenalina e serotonina) é paralisada. Além disso, a fenilalanina inibe a piruvato quinase neuronal e desestabiliza a formação de lipídios da bainha de mielina por oligodendrócitos, provocando desmielinização difusa e retardo mental profundo irreversível se uma dieta estritamente controlada e hipoproteica com fórmula isenta de fenilalanina não for iniciada nos primeiros 15 a 30 dias de vida."
        ),
        (
            r"Durante uma crise anafilática sistêmica desencadeada pela ingestão de alérgenos alimentares de alta potência antigênica (como as proteínas recombinantes de amendoim Ara h 1/Ara h 2 ou frações de frutos do mar) em um indivíduo previamente sensibilizado, ocorre a degranulação maciça e explosiva de mastócitos teciduais e basófilos circulantes. Qual é o mecanismo imunológico de hipersensibilidade mediada por anticorpos envolvido nessa reação e por que a injeção intramuscular imediata de adrenalina (epinefrina) no músculo vasto lateral da coxa é o tratamento farmacológico salvador de primeira linha?",
            [
                r"Trata-se de hipersensibilidade tipo I mediada por ligação cruzada do alérgeno com anticorpos $IgE$ fixados a receptores $Fc\epsilon RI$, liberando histamina, triptase e leucotrienos que causam broncoespasmo severo e vasodilatação com colapso pressórico; a adrenalina atua nos receptores $\alpha_1$ promovendo vasoconstrição que resgata a pressão e nos receptores $\beta_2$ promovendo broncodilatação e inibindo a degranulação mastocitária.",
                "A anafilaxia é uma infecção por vermes do estômago que digerem o esôfago em menos de cinco minutos.",
                "A adrenalina atua congelando o sangue nas veias para impedir que os alimentos cheguem ao fígado.",
                "A reação anafilática converte os pulmões em tecido ósseo cancelando a entrada de ar atmosférico.",
                "O choque anafilático alimentar é curado bebendo água mineral com açúcar para absorver a histamina."
            ],
            "A",
            r"Imunopatologia da Hipersensibilidade Tipo I: Na fase de sensibilização inicial, linfócitos T auxiliares $Th_2$ estimulam linfócitos B a realizarem troca de classe (*isotype switching*) para a síntese de imunoglobulinas $E$ ($IgE$) específicas para epítopos do alérgeno alimentar. Essas moléculas de $IgE$ ancoram sua fração constante ($Fc$) nos receptores de altíssima afinidade $Fc\epsilon RI$ situados na membrana de mastócitos da lâmina própria intestinal, submucosa respiratória e tecido perivascular. Quando o indivíduo ingere o alimento novamente, os antígenos bivalentes ou multivalentes atravessam a mucosa e ligam-se a duas ou mais moléculas de $IgE$ adjacentes, gerando a 'ligação cruzada' (*cross-linking*). Isso deflagra influxo maciço de $Ca^{2+}$ intracelular e exocitose imediata de grânulos contendo mediadores pré-formados (histamina, heparina e proteases como triptase) e a síntese rápida de derivados do ácido araquidônico (leucotrienos $LTC_4$, $LTD_4$, $LTE_4$ e prostaglandina $PGD_2$).",
            r"Colapso hemodinâmico e o papel farmacodinâmico da adrenalina: Os mediadores atuam nos receptores vasculares $H_1$ e $CysLT_1$, promovendo relaxamento vigoroso da musculatura lisa arteriolar sistêmica com colapso abrupto da Resistência Vascular Periférica, associado à contração de células endoteliais capilares que permite extravasamento plasmático massivo para o interstício (edema de glote/angioedema laríngeo e hipovolemia distributiva profunda). Concomitantemente, induzem espasmo intenso da musculatura brônquica (insuficiência respiratória asfíxica). A epinefrina administrada por via intramuscular atua como agonista adrenérgico pleiotrópico fisiológico: seus efeitos nos receptores $\alpha_1$ promovem potente vasoconstrição arteriolar que restaura a pressão arterial e reduz o edema submucoso das vias aéreas; seus efeitos nos receptores $\beta_2$ ativam a adenilil ciclase na musculatura brônquica promovendo broncodilatação imediata e, crucialmente, elevam os níveis de $cAMP$ no interior dos próprios mastócitos e basófilos, estabilizando sua membrana e cessando a exocitose de novos mediadores alérgicos."
        ),
        (
            r"Na condução nutricional hospitalar de pacientes com desnutrição calórico-proteica extrema, a 'Síndrome de Realimentação' (Refeeding Syndrome) é uma complicação metabólica potencialmente fatal deflagrada pela reintrodução intempestiva e excessiva de dietas ricas em carboidratos. Descreva como a transição do estado catabólico de inanição prolongada para o anabolismo acelerado mediado pela secreção de insulina induz a captação intracelular abrupta de íons fosfato ($PO_4^{3-}$), potássio ($K^+$) e magnésio ($Mg^{2+}$) e explique por que a hipofosfatemia severa resultante culmina em falência cardíaca aguda e parada respiratória.",
            [
                r"O pico abrupto de insulina induz a entrada celular massiva de glicose, potássio, magnésio e principalmente fosfato para a síntese acelerada de intermediários fosforilados e ATP; a queda drástica do fosfato sérico (< 1,0 mg/dL) paralisa a produção eritrocitária de 2,3-BPG e o ATP mitocondrial do miocárdio e do diafragma, deflagrando arritmias ventriculares fatais e insuficiência respiratória aguda.",
                "A realimentação faz com que o estômago engula o próprio coração devido ao excesso de fome acumulada.",
                "A insulina em excesso transforma as mitocôndrias em alvéolos que cospem fogo nos pulmões.",
                "O fósforo cai no sangue porque as células do corpo se desintegram em vinagre na presença de amido.",
                "A síndrome de realimentação é uma alergia passageira que se cura administrando dez litros de soro glicosado a 50%."
            ],
            "A",
            r"Adaptação metabólica da inanição e choque anabólico da realimentação: Durante o jejum crônico prolongado do marasmo ou da anorexia severa, a secreção de insulina permanece basal mínima e o organismo sobrevive oxidando ácidos graxos e corpos cetônicos. Os compartimentos intracelulares sofrem esgotamento progressivo de eletrólitos (fosfato, magnésio e potássio), embora os níveis séricos permaneçam aparentemente normais devido à hemoconcentração e contração de volume. Quando o paciente recebe subitamente uma sobrecarga de carboidratos orais ou parenterais, a hiperglicemia resultante dispara uma liberação massiva de insulina pelas células beta do pâncreas. A insulina ativa a bomba basolateral de $Na^+/K^+$-ATPase e transportadores celulares, estimulando a captação imediata de glicose e eletrólitos livres do plasma para o interior celular.",
            r"Hipofosfatemia catastrófica e colapso bioenergético celular: No interior do citoplasma celular reativado, a glicólise é religada em ritmo acelerado, exigindo a fosforilação imediata de glicose em glicose-6-fosfato e a síntese em larga escala de trifosfato de adenosina (ATP). O fosfato inorgânico sérico ($P_i$) é succionado para o meio intracelular em questão de horas. A fosfatemia sérica despenca para valores críticos inferiores a 1,0 mg/dL (ou < 0,3 mmol/L). Sem fosfato inorgânico extracelular e intracelular suficiente, a ressíntese de ATP é paralisada nas células musculares e miocárdicas. Nos eritrócitos, a ausência de fosfato bloqueia a via de Rapoport-Luebering, zerando a síntese de 2,3-bisfosfoglicerato (2,3-BPG), o que desvia a curva de dissociação da hemoglobina para a esquerda impedindo a liberação de oxigênio para os tecidos hipóxicos. O miocárdio, esgotado de ATP e submetido a sobrecarga hídrica induzida pela retenção de sódio insulínica, entra em choque cardiogênico agudo e arritmias ventriculares refratárias. Simultaneamente, a musculatura do diafragma e os músculos intercostais colapsam por falência energética sarcomérica, levando o paciente à apneia e parada respiratória fatal se o fósforo não for monitorado e reposto preventivamente."
        ),
        (
            r"A síntese biofísica da molécula de procolágeno depende criticamente do ácido ascórbico (vitamina C) no lúmen do retículo endoplasmático das células mesenquimais e fibroblastos. Na carência alimentar grave de frutas e vegetais frescos (escorbuto clínico clássico), as enzimas prolil-4-hidroxilase e lisil-hidroxilase perdem sua atividade funcional. Sob a bioquímica de proteínas e a patologia vascular, qual é o papel exato do íon ferro ($Fe^{2+}$) e da vitamina C no sítio catalítico dessas hidroxilases e como a falha estrutural na tripla hélice de colágeno conduz a hemorragias perifoliculares, afrouxamento dentário e ruptura de vasos sanguíneos?",
            [
                r"A vitamina C atua como agente redutor mantendo o ferro do sítio ativo das hidroxilases no estado ferroso reduzido ($Fe^{2+}$); sem hidroxilação de prolina e lisina, as cadeias alfa do procolágeno não formam as pontes de hidrogênio intermoleculares que estabilizam a tripla hélice, que se desnatura à temperatura de 37°C, gerando fragilidade da lâmina basal capilar e fraqueza do ligamento periodontal com sangramentos massivos.",
                "A vitamina C é uma proteína muscular que segura as veias como se fossem cordas de náilon amarradas aos dentes.",
                "O escorbuto é provocado por fungos que crescem nas gengivas quando a pessoa deixa de consumir açúcar refinado.",
                "A ausência de ferro no colágeno faz as hemácias explodirem espontaneamente dentro dos alvéolos pulmonares.",
                "O ácido ascórbico atua dentro do DNA impedindo que as bactérias da boca respirem oxigênio molecular."
            ],
            "A",
            r"Bioquímica catalítica da prolil-hidroxilase e o papel redutor da vitamina C: A biossíntese do colágeno (a proteína mais abundante do corpo humano) requer a síntese ribossômica de cadeias polipeptídicas precursoras contendo a sequência repetitiva Gly-X-Y, onde X é frequentemente prolina e Y é frequentemente hidroxiprolina. No lúmen do retículo endoplasmático, a enzima *prolil-4-hidroxilase* (uma dioxigenase dependente de ferro e 2-oxoglutarato) catalisa a hidroxilação estereoespefífica de resíduos de prolina. Durante o ciclo catalítico, um átomo da molécula de $O_2$ é incorporado à prolina e o outro oxida 2-oxoglutarato a succinato e $CO_2$. Ocasionalmente, ocorrem ciclos de descarboxilação 'desacoplados' nos quais o átomo de ferro do centro catalítico é oxidado do estado ferroso ($Fe^{2+}$) ativo para o estado férrico ($Fe^{3+}$) inativo. A vitamina C (ácido ascórbico) atua doando um elétron para reduzir especificamente o $Fe^{3+}$ de volta a $Fe^{2+}$, regenerando a enzima ativa.",
            r"Instabilidade termodinâmica da tripla hélice e clínica do escorbuto: Os grupos hidroxila da 4-hidroxiprolina são absolutamente essenciais para a formação de uma rede densa de pontes de hidrogênio intermoleculares com moléculas de água estruturais, que travam as três cadeias alfa em uma conformação de tripla hélice rígida e superenrolada. O colágeno não hidroxilado possui uma temperatura de desnaturação térmica ($T_m$) de apenas 24°C; portanto, na temperatura corpórea normal de 37°C, a molécula desnatura-se instantaneamente em gelatina amorfa instável, sendo degradada por proteases intracelulares antes da secreção. Como o colágeno tipo IV constitui o arcabouço mecânico da lâmina basal de capilares e vênulas, e os colágenos tipos I e III sustentam o tecido conjuntivo da derme e ligamentos periodontais, a renovação colágena cessa. Os capilares tornam-se extremamente friáveis e rompem-se sob a pressão hidrostática basal mínima, deflagrando petéquias perifoliculares na pele, hematomas musculares dolorosos, sangramento gengival exuberante e frouxidão e perda dos dentes por destruição do ligamento periodontal."
        ),
        (
            r"O armazenamento corporal e os riscos de toxicidade diferenciam profundamente as vitaminas lipossolúveis (A, D, E e K) das vitaminas hidrossolúveis (Complexo B e Vitamina C). Em crianças que consomem doses medicamentosas abusivas de suplementos vitamínicos contendo Retinol (Vitamina A pré-formada), ocorre a saturação da capacidade de estoque nos hepatócitos e células estreladas hepáticas (células de Ito). Qual é o mecanismo fisiopatológico pelo qual a 'Hipervitaminose A' induz lesão hepatocelular com fibrose portal e hipertensão intracraniana idiopática (pseudotumor cerebral com cefaleia intensa e papiledema)?",
            [
                r"A saturação da capacidade de armazenamento nas células de Ito e na Proteína Ligadora de Retinol (RBP) faz com que o retinol livre e ésteres de retinila circulem ligados a lipoproteínas exercendo ação surfactante lítica sobre membranas celulares e lisossomos; no fígado deflagram proliferação de miofibroblastos e fibrose, e no sistema nervoso central aumentam a resistência à reabsorção de líquor nas vilosidades aracnóideas gerando hipertensão intracraniana.",
                "A vitamina A em excesso se transforma em açúcar de mesa puro nos ventrículos cerebrais causando diabetes neurológico.",
                "O retinol acumulado congela o nervo óptico impedindo a absorção de luz solar pelos poros da retina.",
                "A hipervitaminose A é eliminada em dois segundos pela urina porque todas as vitaminas dissolvem-se na água.",
                "O excesso de retinol converte os glóbulos brancos em ossos microscópicos que entopem as artérias do baço."
            ],
            "A",
            r"Capacidade de estocagem hepática e saturação de carreadores proteicos: O retinol absorvido no intestino delgado é esterificado em ésteres de retinila e transportado por quilomícrons até o fígado. Nos sinusoides hepáticos, cerca de 80% a 90% de todo o estoque corporal de vitamina A é aprisionado no interior das gotículas lipídicas das células estreladas hepáticas perisinusoidais (células de Ito ou lipócitos). Para ser exportado aos tecidos periféricos, o retinol liga-se com estequiometria 1:1 à Proteína Ligadora de Retinol plasmática (RBP) e à transtirretina. Quando a ingestão excede cronicamente a capacidade de armazenamento celular, os depósitos nas células de Ito hipertrofiam-se ao limite máximo e a capacidade de síntese de RBP pelo fígado é ultrapassada.",
            r"Citotoxicidade membranar, fibrose hepática e hipertensão liquórica: O excesso de retinol e ésteres de retinila transborda para o plasma de forma não conjugada a RBP, associando-se a lipoproteínas de baixa e alta densidade. Por possuírem natureza anfipática hidrofóbica com cauda apolar e grupo hidroxila polar, essas moléculas de retinoides livres comportam-se como potentes agentes detergentes biológicos. Elas inserem-se espontaneamente na bicamada lipídica de membranas plasmáticas e lisossomais dos hepatócitos, desestabilizando-as e liberando enzimas hidrolíticas ácidas no citoplasma, provocando necrose celular e ativando as células de Ito a transdiferenciarem-se em miofibroblastos contráteis secretores de colágeno (fibrose perisinusoidal progressiva e cirrose). No sistema nervoso central, o excesso de ésteres de retinila altera a permeabilidade e a biomecânica de absorção do líquido cefalorraquidiano nas granulações aracnóideas da dura-máter encefálica, diminuindo drasticamente a drenagem do líquor para o seio sagital superior. A pressão liquórica intratecal eleva-se para além de 250 a 300 $\text{mmH}_2\text{O}$, gerando o quadro clínico clássico de hipertensão intracraniana idiopática (pseudotumor cerebral), caracterizado por cefaleia holocraniana lancinante, náuseas, vômitos em jato, paralisia do VI nervo craniano (abducente) e papiledema bilateral com risco de atrofia óptica e perda visual permanente."
        ),
        (
            r"A evolução da Doença Hepática Gordurosa Não Alcoólica (DHGNA) para esteato-hepatite não alcoólica (NASH) e cirrose hepática em crianças e adolescentes obesos é explicada pela moderna 'Hipótese dos Múltiplos Impactos' (Multiple-Hit Hypothesis). Descreva como o acúmulo inicial de ácidos graxos livres saturados e ceramidas hepatocíticas (primeiro impacto) interage com a disfunção da cadeia respiratória mitocondrial, a peroxidação lipídica e o estresse do retículo endoplasmático, deflagrando a liberação de TGF-$\beta$ e a transformação das células estreladas hepáticas em miofibroblastos produtores de colágeno tipo I.",
            [
                r"A sobrecarga de ácidos graxos induz lipotoxicidade mitocondrial com vazamento de elétrons e formação massiva de Espécies Reativas de Oxigênio (EROs) que oxidam lipídios de membrana (peroxidação); os hepatócitos lesados e macrófagos ativados liberam citocinas fibrogênicas (especialmente TGF-$\beta$), que induzem as células estreladas de Ito a perderem seus estoques de vitamina A e secretarem colágeno tipo I densamente fibrilar, consolidando a fibrose tecidual.",
                "A DHGNA é provocada por bactérias da boca que penetram no fígado através da mastigação de chicletes sem açúcar.",
                "Os lipídios saturados transformam os hepatócitos em células musculares estriadas cardíacas que bombeiam bile para o pulmão.",
                "A evolução para cirrose ocorre porque as células do fígado entram em combustão química espontânea gerando fumaça cinzenta.",
                "O TGF-$\beta$ é uma enzima que digere as gorduras do fígado curando a esteatose hepática em menos de vinte minutos."
            ],
            "A",
            r"Lipotoxicidade celular e estresse mitocondrial: O primeiro impacto é caracterizado pela sobrecarga contínua de ácidos graxos livres saturados (como palmitato) e carboidratos simples, que supera a capacidade do hepatócito de exportar lipídios por VLDL ou de queimá-los na mitocôndria. O acúmulo de intermediários lipídicos anômalos — diacilglicerol (DAG) e ceramidas — atua como veneno intracelular (lipotoxicidade). As ceramidas inibem o Complexo III da cadeia transportadora de elétrons mitocondrial, desacoplando o fluxo de elétrons da fosforilação oxidativa. Ocorre escape maciço de elétrons monovalentes diretamente para o $O_2$, gerando radicais ânion superóxido ($O_2^{\bullet-}$), peróxido de hidrogênio ($H_2O_2$) e radicais hidroxila ($^{\bullet}OH$). Essas Espécies Reativas de Oxigênio (EROs) atacam as duplas ligações dos ácidos graxos poli-insaturados das membranas mitocondriais e celulares, gerando produtos citotóxicos de peroxidação lipídica (como o malondialdeído - MDA e o 4-hidroxinonenal - 4-HNE), que lesam o DNA mitocondrial e disparam a abertura do poro de transição de permeabilidade mitocondrial (MPTP) com liberação de citocromo c e morte celular apoptótica/necroptótica de hepatócitos.",
            r"Ativação de células estreladas e orquestração da fibrogênese por TGF-$\beta$: Hepatócitos necróticos liberam padrões moleculares associados a danos (DAMPs) que ativam os macrófagos residentes do fígado (células de Kupffer). As células de Kupffer ativadas hipersecretam citocinas pró-inflamatórias ($TNF-\alpha$, $IL-1\beta$) e, crucialmente, o Fator de Crescimento Transformador Beta 1 ($TGF-\beta_1$). O $TGF-\beta_1$ liga-se aos seus receptores serina/treonina quinase na superfície das células estreladas hepáticas (células de Ito) no espaço de Disse. Essa estimulação fosforila proteínas Smad2 e Smad3, induzindo uma reprogramação fenotípica drástica: a célula estrelada perde suas gotículas citoplasmáticas características de ésteres de vitamina A e transdiferencia-se em um miofibroblasto migratório e proliferativo altamente contrátil, que expressa alfa-actina de músculo liso ($\alpha$-SMA). Esses miofibroblastos passam a transcrever e secretar quantidades industriais de colágeno intersticial fibrilar de alta resistência mecânica (Colágeno Tipo I e Tipo III), substituindo a matriz delicada de colágeno tipo IV do espaço de Disse. Esse processo, denominado 'capilarização dos sinusoides', destrói as fenestras endoteliais, impede a troca de nutrientes entre o sangue e os hepatócitos sobreviventes e consolida bandas fibrosas em ponte que distorcem a arquitetura lobular, culminando em cirrose hepática terminal e hipertensão portal em faixas etárias cada vez mais jovens."
        ),
        (
            r"O transportador de metais divalentes 1 (DMT1) na membrana apical dos enterócitos duodenais é um carreador de prótons/cátions dependente de gradiente eletroquímico responsável pela captação intestinal de ferro ferroso ($Fe^{2+}$). No entanto, o sítio de ligação do DMT1 é compartilhado de forma promíscua e inespecífica com outros metais divalentes essenciais, incluindo o zinco ($Zn^{2+}$) e o cobre ($Cu^{2+}$). Quando uma criança recebe suplementação alimentar indiscriminada e maciça de sulfato de zinco em altas doses isoladas por meses, qual é o mecanismo molecular pelo qual o excesso de zinco induz a síntese de metalotioneína na mucosa intestinal, bloqueando a absorção de cobre e deflagrando anemia microcítica refratária com neutropenia?",
            [
                r"O excesso de zinco intracelular ativa o fator de transcrição MTF-1 que induz a transcrição maciça de metalotioneína nos enterócitos; a metalotioneína possui afinidade muito maior pelo cobre do que pelo zinco, sequestrando avidamente todo o cobre dietético dentro do enterócito e impedindo sua passagem para o sangue; sem cobre, as ferroxidases hefestina e ceruloplasmina deixam de funcionar, paralisando o transporte de ferro e causando anemia ferropriva funcional.",
                "O zinco em altas doses transforma o sangue venoso em água salgada pura nos capilares do duodeno.",
                "O excesso de metalotioneína dissolve os ossos da bacia pélvica liberando cálcio sólido na urina.",
                "O mineral zinco destrói a traqueia impedindo a entrada de oxigênio durante as refeições principais.",
                "A suplementação de zinco cura qualquer anemia imediatamente sem necessidade de carnes ou ferro."
            ],
            "A",
            r"Indução gênica da metalotioneína mediada por MTF-1: O zinco absorvido nos enterócitos do duodeno e jejuno proximal é um regulador transcricional direto. Quando a concentração citoplasmática de $Zn^{2+}$ livre atinge níveis suprafisiológicos decorrentes de suplementação descontrolada, os íons de zinco ligam-se aos domínios de dedos de zinco do Fator de Transcrição Sensível a Metal 1 (MTF-1). O MTF-1 ativado sofre fosforilação e transloca-se para o núcleo do enterócito, ligando-se a Elementos de Resposta a Metal (MRE) nos promotores dos genes da *metalotioneína* (isoformas MT-1 e MT-2). A metalotioneína é um polipeptídeo de baixo peso molecular (~6 kDa) extraordinariamente rico em resíduos de cisteína (cerca de 30% de sua sequência de aminoácidos), cujos grupos tiol (-SH) ligam-se a cátions metálicos de transição.",
            r"Sequestro seletivo de cobre e falência das ferroxidases ceruloplasmina e hefestina: Pela série termodinâmica de afinidade de Irving-Williams para complexos de coordenação biológicos, a metalotioneína apresenta uma constante de afinidade pelo íon cobre ($Cu^+$ e $Cu^{2+}$) ordens de magnitude superior à sua afinidade pelo íon zinco ($Zn^{2+}$). Consequentemente, todo o cobre alimentar que adentra o enterócito através do transportador de cobre 1 (Ctr1) ou DMT1 é imediatamente quelado e aprisionado irreversivelmente pela metalotioneína recém-sintetizada. Como os enterócitos possuem uma vida média de apenas 3 a 5 dias, as células descamam da ponta das vilosidades e o cobre sequestrado é eliminado nas fezes, gerando um estado de depleção severa de cobre sistêmico (hipocupremia). A consequência hematológica mais devastadora da carência de cobre é a paralisia das enzimas multicopper-oxidases ferroxidases: a *hefestina* (na membrana basolateral do enterócito) e a *ceruloplasmina* (no plasma circulante). Essas enzimas contêm cobre catalítico obrigatório para oxidar o ferro ferroso ($Fe^{2+}$) ejetado pela ferroportina para ferro férrico ($Fe^{3+}$), a única forma química capaz de se ligar à apotransferrina plasmática. Sem cobre funcional, o ferro fica bloqueado no interior das células de estoque (enterócitos e macrófagos) e não consegue ser entregue aos proeritroblastos da medula óssea vermelha, desencadeando anemia microcítica e hipocrômica grave idêntica à deficiência de ferro, acompanhada de neutropenia profunda e mielopatia motora irreversível se não reconhecida e tratada com suspensão do zinco e reposição de cobre."
        ),
        (
            r"A Síndrome de Prader-Willi decorre de uma perda de expressão de genes de herança paterna na região cromossômica 15q11-q13 (por deleção paterna em 70% dos casos ou por dissomia uniparental materna em 25%), configurando um distúrbio clássico de 'Imprinting Genômico'. Os pacientes acometidos apresentam um fenótipo bifásico marcante: hipotonia muscular severa com dificuldade de sucção e desnutrição nos primeiros meses de vida, seguida, a partir dos 2 a 4 anos de idade, pelo desenvolvimento de hiperfagia insaciável e compulsão alimentar incontrolável com ausência total de saciedade. Sob a neuroendocrinologia do apetite, descreva como os níveis séricos permanentemente elevados de grelina associados à disfunção na conectividade do hipotálamo ventromedial e núcleos amigdalares promovem a hiperfagia e quais são as comorbidades cardiorrespiratórias ameaçadoras decorrentes da obesidade hipotalâmica extrema.",
            [
                r"A síndrome cursa com hipergrelinemia crônica congênita desacoplada da ingestão alimentar associada a defeitos de sinalização no centro da saciedade hipotalâmico, deflagrando comportamento obsessivo de busca contínua por alimento; na ausência de controle ambiental estrito, a obesidade mórbida precoce gera apneia obstrutiva do sono severa, hipoventilação alveolar e insuficiência cardíaca direita por cor pulmonale.",
                "A síndrome de Prader-Willi faz o estômago fabricar ossos humanos que perfuram a parede torácica durante as refeições.",
                "A perda do cromossomo 15 faz com que a criança não precise respirar oxigênio molecular durante os primeiros dez anos de vida.",
                "Os pacientes deixam de produzir fezes porque todos os nutrientes são absorvidos instantaneamente pelos neurônios da visão.",
                "A hiperfagia ocorre exclusivamente porque a criança consome sal de cozinha puro que seca os vasos sanguíneos do cérebro."
            ],
            "A",
            r"Genética molecular e desregulação do eixo grelinérgico hipotalâmico: A região cromossômica 15q11-q13 abriga genes sujeitos ao imprinting genômico parental, nos quais apenas a cópia de origem paterna é transcricionalmente ativa (como o cluster de snoRNA SNORD116 e o gene necdina - NDN), enquanto os alelos maternos encontram-se silenciados por metilação epigenética. A ausência dos transcritos paternos compromete o desenvolvimento ultraestrutural e a fiação sináptica de núcleos do hipotálamo medial e lateral. Notavelmente, os pacientes com Prader-Willi expressam níveis séricos basais de grelina total e acilada (forma ativa) de 3 a 5 vezes superiores aos de indivíduos controles e indivíduos com obesidade comum. Além disso, ao contrário de pessoas normais (onde a ingestão calórica induz queda imediata de 50% nos níveis de grelina), nos pacientes com Prader-Willi a grelina não sofre supressão pós-prandial fisiológica, mantendo os neurônios orexígenos do núcleo arqueado e o sistema mesolímbico dopaminérgico de recompensa sob estímulo agonista ininterrupto.",
            r"Ausência de saciedade e colapso mecânico-respiratório da obesidade: Essa disfunção neurológica central destrói a percepção consciente de repleção gástrica e saciedade (o limiar de saciedade é patologicamente infinito). A criança desenvolve comportamento hiperfágico compulsivo com roubo de comida, ingestão de substâncias não alimentares e busca incontrolável de alimento dia e noite. Como o gasto metabólico basal desses pacientes é reduzido em até 30% a 40% devido à acentuada hipotonia muscular congênita e déficit de massa magra, o balanço calórico positivo é colossal. Em poucos anos, instala-se obesidade mórbida extrema com acúmulo desproporcional de gordura no gradil costal e no tecido adiposo parafaríngeo. Durante o sono, o estreitamento das vias aéreas associado ao peso mecânico excessivo sobre a caixa torácica deflagra Apneia Obstrutiva do Sono (AOS) grave e Síndrome de Hipoventilação da Obesidade (Síndrome de Pickwick), caracterizada por hipercapnia crônica noturna e hipoxemia profunda. A hipóxia alveolar crônica induz vasoconstrição pulmonar persistente, evoluindo velozmente para hipertensão arterial pulmonar severa, dilatação e hipertrofia do ventrículo direito e falência cardíaca por cor pulmonale fulminante se a dieta e o acesso físico a alimentos não forem permanentemente vigiados e trancados pelos cuidadores."
        ),
        (
            r"A cetogênese fisiológica induzida por restrição severa de carboidratos com ingestão proteico-lipídica adequada (como em dietas cetogênicas terapêuticas para epilepsia refratária infantil) difere de forma categórica e ontológica do quadro clínico patológico da 'Cetoacidose Diabética' (CAD) que ocorre na estreia do Diabetes Mellitus Tipo 1. Analise comparativamente os níveis séricos de insulina e glucagon, a produção hepática de corpos cetônicos ($\beta$-hidroxibutirato e acetoacetato), os valores de hiato aniônico (*anion gap*) e a regulação do pH sanguíneo sistêmico em ambas as condições metabólicas.",
            [
                r"Na cetose nutricional, a secreção basal mínima de insulina é mantida, modulando a lipólise e mantendo a cetonemia estável entre 1 a 3 mmol/L com pH e bicarbonato perfeitamente normais; na Cetoacidose Diabética, a ausência absoluta de insulina e o excesso de glucagon desatam lipólise desgovernada com cetonemia superior a 15 a 25 mmol/L, esgotando o tampão bicarbonato e induzindo acidose metabólica fulminante com anion gap elevado e respiração de Kussmaul.",
                "A cetose nutricional é uma intoxicação bacteriana letal enquanto a cetoacidose diabética é um estado de saúde perfeita e longevidade.",
                "Em ambas as situações os corpos cetônicos são eliminados exclusivamente através da pele transformando a epiderme em osso duro.",
                "Na cetoacidose diabética o pH sobe para mais de 8,5 tornando o sangue alcalino como soda cáustica concentrada.",
                "A insulina atua estimulando a quebra de gordura nos adipócitos enquanto o glucagon paralisa a respiração celular das mitocôndrias."
            ],
            "A",
            r"Homeostase fina na Cetose Nutricional Terapêutica: Em uma dieta cetogênica balanceada (onde 70% a 80% das calorias provêm de lipídios e menos de 5% a 10% de carboidratos), a redução no consumo de glicose diminui a secreção de insulina pelas células beta pancreáticas, mas não a anula. A presença de uma concentração basal micromolar contínua de insulina plasmática é biologicamente suficiente para atuar como um 'freio fisiológico' sobre a lipase sensível a hormônio (HSL) nos adipócitos, regulando a taxa de liberação de ácidos graxos livres no sangue. No fígado, a oxidação mitocondrial desses ácidos graxos gera Acetil-CoA que é canalizada para a cetogênese, produzindo acetoacetato e $\beta$-hidroxibutirato em taxas que equilibram exatamente o consumo pelos tecidos periféricos (especialmente neurônios cerebrais e cardiomiócitos). A concentração plasmática de corpos cetônicos estabiliza-se em uma faixa fisiológica estrita e segura (entre 1,0 e 3,0 mmol/L). O sistema tampão de bicarbonato ($HCO_3^-$) do sangue permanece com sua reserva alcalina intacta ($> 22 \text{ mEq/L}$), o hiato aniônico (*anion gap*) permanece rigorosamente normal (8 a 12 mEq/L) e o pH arterial é mantido na estreita janela homeostática neutra ($7{,}35 \text{ a } 7{,}45$).",
            r"Catástrofe biofísica e acidose na Cetoacidose Diabética (CAD): Em nítido e catastrófico contraste, a Cetoacidose Diabética decorre da destruição autoimune absoluta das células beta pancreáticas no Diabetes Tipo 1. Na ausência total e completa de insulina associada ao excesso desmedido de hormônios contrarreguladores (glucagon, adrenalina, cortisol e hormônio do crescimento), o freio sobre a lipase sensível a hormônio desaparece por completo. O tecido adiposo sofre lipólise desenfreada e maciça, inundando a circulação com milhões de micromoles de ácidos graxos livres. No parênquima hepático, o glucagon inativa a enzima acetil-CoA carboxilase (ACC), zerando os níveis de malonil-CoA. Sem malonil-CoA para inibi-la, a carnitina palmitoiltransferase 1 (CPT-1) opera com capacidade cinética máxima, injetando torrentes de ácidos graxos para a beta-oxidação mitocondrial. A produção de corpos cetônicos ultrapassa em mais de dez vezes a capacidade metabólica tecidual de depuração periférica, elevando a cetonemia para níveis tóxicos astronômicos ($> 10 \text{ a } 25 \text{ mmol/L}$). Por serem ácidos carboxílicos orgânicos moderadamente fortes ($pK_a \approx 3{,}5$ para o acetoacetato e $4{,}7$ para o $\beta$-hidroxibutirato), essas moléculas dissociam-se completamente no plasma, liberando trilhões de prótons de hidrogênio livres ($H^+$). Os prótons consomem e esgotam integralmente as reservas de bicarbonato sanguíneo (que cai para menos de 5 a 10 mEq/L). O hiato aniônico expande-se violentamente para valores superiores a 20 a 30 mEq/L ($AG = [Na^+] - ([Cl^-] + [HCO_3^-])$). O pH arterial desaba para níveis incompatíveis com a vida celular ($pH < 7{,}10$ ou $6{,}90$), desestabilizando proteínas enzimáticas e a contratilidade miocárdica e ativando os centros respiratórios bulbares para a clássica respiração hiperventilante acidótica profunda de Kussmaul, exigindo protocolo emergencial de terapia intensiva com infusão contínua de insulina regular, hidratação salina vigorosa e correção meticulosa de eletrólitos."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI08, EF05CI09 | dificuldade: basico | objeto: habitos-alimentares-grupos-nutricionais-disturbios-alimentares -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI08, EF05CI09 | dificuldade: intermediario | objeto: habitos-alimentares-grupos-nutricionais-disturbios-alimentares -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI08, EF05CI09 | dificuldade: dificil | objeto: habitos-alimentares-grupos-nutricionais-disturbios-alimentares -->")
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
    lines.append("- BRASIL. Ministério da Saúde. Guia Alimentar para a População Brasileira. 2. ed. Brasília: Ministério da Saúde, 2014.")
    lines.append("- COZZOLINO, Silvia Maria Franciscato. Biodisponibilidade de Nutrientes. 4. ed. Barueri: Manole, 2012.")
    lines.append("- MAHAN, L. Kathleen; RAYMOND, Janice L. Krause: Alimentos, Nutrição e Dietoterapia. 14. ed. Rio de Janeiro: Elsevier, 2018.")
    lines.append("- TIRAPEGUI, Julio. Nutrição: Fundamentos e Aspectos Atuais. 3. ed. São Paulo: Atheneu, 2013.")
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
