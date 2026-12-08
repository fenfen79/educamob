# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def main():
    dest = r"content/medio/2-serie/quimica/cap-01-dispersoes-e-solubilidade/ebooks/dispersoes-e-solubilidade-exercicios.md"
    tmp = "temp_draft.md"
    
    # Frontmatter
    lines = [
        "---",
        'série: "2ª Série"',
        'disciplina: "Química"',
        'objeto_de_conhecimento: "Sistemas Dispersos, Soluções, Solubilidade e Curvas de Solubilidade"',
        'ebook_fonte: "content/medio/2-serie/quimica/cap-01-dispersoes-e-solubilidade/ebooks/qui2-c01-obj1-sistemas-dispersos-coloides.md"',
        'habilidades: ["EM13CNT101", "EM13CNT202", "EM13CNT301", "EM13CNT307"]',
        'total_exercicios: 60',
        'distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"',
        'status_revisao: "pendente"',
        "---",
        "",
        "# Exercícios - Dispersões, Coloides e Solubilidade",
        "",
        "## Nível Básico",
        ""
    ]
    
    # Vamos gerar as questões básicas 1 a 20
    basicas = [
        # q01
        (
            "Em físico-química, uma dispersão é definida como qualquer sistema formado por duas ou mais substâncias em que uma delas se encontra distribuída na outra. A substância que se encontra espalhada na forma de partículas e a fase contínua preponderante são denominadas, respectivamente, de:",
            [
                "Solvente e soluto.",
                "Disperso e dispergente.",
                "Precipitado e sobrenadante.",
                "Filtro e filtrado.",
                "Reagente e produto."
            ],
            "b",
            "Em qualquer sistema disperso, a fase dividida em partículas é chamada de disperso (ou fase dispersa), enquanto o meio contínuo no qual ela se distribui é denominado dispergente (ou fase de dispersão)."
        ),
        # q02
        (
            "O critério internacionalmente padronizado pela físico-química para classificar uma dispersão em solução verdadeira, coloide ou suspensão baseia-se exclusivamente no(a):",
            [
                "Estado físico macroscópico apresentado pelo meio dispergente.",
                "Ponto de fusão e de ebulição das substâncias componentes.",
                "Diâmetro médio das partículas que constituem o disperso.",
                "Coloração visível emitida pela amostra sob luz solar.",
                "Comportamento químico ácido ou básico dos componentes."
            ],
            "c",
            "A classificação das dispersões fundamenta-se no tamanho médio (diâmetro efetivo) das partículas dispersas: soluções verdadeiras (< 1 nm), coloides (entre 1 nm e 1000 nm) e suspensões (> 1000 nm)."
        ),
        # q03
        (
            "Nas soluções verdadeiras, as partículas dispersas apresentam diâmetro médio inferior a 1 nm. Em decorrência dessa dimensão submicroscópica, uma solução verdadeira homogênea apresenta como característica:",
            [
                "Sedimentação espontânea e rápida das partículas sob a gravidade terrestre.",
                "Retenção imediata de todo o soluto ao atravessar papel de filtro comum.",
                "Impossibilidade de separar o soluto por simples filtração em papel de filtro.",
                "Espalhamento nítido e visível de um feixe de luz que atravesse o líquido.",
                "Presença de aglomerados celulares visíveis a olho nu."
            ],
            "c",
            "Como o soluto em uma solução verdadeira é formado por íons ou moléculas individuais (< 1 nm), ele atravessa livremente os poros do papel de filtro comum e de membranas, não podendo ser retido por filtração mecânica."
        ),
        # q04
        (
            "Durante uma demonstração de óptica em laboratório, um professor incidiu um feixe de luz laser através de dois recipientes de vidro transparentes: o frasco A (água com cloreto de sódio dissolvido) e o frasco B (água com algumas gotas de leite). O trajeto luminoso ficou visível e brilhante apenas no frasco B. Esse fenômeno é conhecido como:",
            [
                "Efeito Doppler.",
                "Efeito Fotoelétrico.",
                "Efeito Tyndall.",
                "Movimento Browniano.",
                "Efeito Joule."
            ],
            "c",
            "O espalhamento lateral da luz provocado por partículas coloidais (de diâmetro comparável ao comprimento de onda da luz visível) é denominado Efeito Tyndall, ausente em soluções verdadeiras."
        ),
        # q05
        (
            "Ao observar uma gota de tinta nanquim ou fumaça ao ultramicroscópio, nota-se que as partículas coloidais realizam um movimento contínuo, rápido e em zigue-zague. Essa agitação incessante e aleatória decorre de:",
            [
                "Atração gravitacional exercida pelo centro da Terra.",
                "Bombardeamento cinético desigual pelas moléculas do meio dispergente.",
                "Correntes elétricas espontâneas geradas pelos elétrons livres.",
                "Reações nucleares espontâneas de fissão atômica.",
                "Pressão atmosférica agindo exclusivamente na superfície superior."
            ],
            "b",
            "O Movimento Browniano é o movimento caótico e perpétuo das partículas coloidais resultante das colisões térmicas irregulares e assimétricas das moléculas do solvente contra as partículas do disperso."
        ),
        # q06
        (
            "Os sistemas coloidais são classificados de acordo com o estado físico do disperso e do dispergente. Um aerossol líquido é constituído rigorosamente por:",
            [
                "Um líquido disperso no interior de outro líquido imiscível.",
                "Um gás disperso no interior de um líquido viscoso.",
                "Microgotículas de líquido dispersas em um meio dispergente gasoso.",
                "Um sólido finamente dividido disperso em uma matriz sólida.",
                "Partículas sólidas microscópicas suspensas em meio aquoso."
            ],
            "c",
            "Aerossóis líquidos são coloides formados por gotículas líquidas microscópicas dispersas em um gás, como se observa na neblina, cerração e nuvens."
        ),
        # q07
        (
            "A maionese caseira tradicional é produzida a partir da mistura vigorosa de óleo vegetal e vinagre ou suco de limão aquoso, adicionando-se gema de ovo para manter o sistema estável. Em físico-química, a maionese é classificada como:",
            [
                "Solução verdadeira gasosa.",
                "Suspensão grosseira sedimentável.",
                "Emulsão estabilizada por agente tensoativo.",
                "Espuma sólida elastômera.",
                "Gel desidratado inorgânico."
            ],
            "c",
            "A maionese é uma clássica emulsão (líquido disperso em outro líquido imiscível), estabilizada pela lecitina presente na gema de ovo, que atua como agente emulsificante."
        ),
        # q08
        (
            "A gelatina comercial pronta para consumo é um exemplo típico de coloide no estado de gel. A estrutura microscópica característica de um gel consiste em:",
            [
                "Gotículas de gás presas sob pressão no interior de um sólido.",
                "Líquido aprisionado no interior de uma rede tridimensional elástica de cadeias sólidas.",
                "Partículas metálicas sólidas dispersas livremente em solvente orgânico volátil.",
                "Moléculas isoladas de gás dispersas uniformemente em meio líquido.",
                "Cristais visíveis precipitados no fundo de um frasco aberto."
            ],
            "b",
            "Em um gel, as macromoléculas sólidas formam uma malha ou rede tridimensional entrelaçada que retém o líquido em seus interstícios, conferindo aspecto semissólido e elástico."
        ),
        # q09
        (
            "A água é considerada o solvente universal em nosso planeta devido à sua abundância e capacidade de dissolver uma enorme variedade de substâncias. Essa extraordinária capacidade de solvatação da água decorre de:",
            [
                "Sua geometria linear e total ausência de dipolo elétrico permanente.",
                "Sua estrutura molecular fortemente polar e elevada constante dielétrica.",
                "Seu caráter estritamente apolar capaz de dissolver hidrocarbonetos.",
                "Sua reduzida capacidade de estabelecer ligações de hidrogênio.",
                "Sua densidade ser superior à do chumbo metálico em temperatura ambiente."
            ],
            "b",
            "A água apresenta geometria angular, momento dipolar acentuado e elevada constante dielétrica, o que lhe permite atrair íons e moléculas polares e solvatá-los eficientemente."
        ),
        # q10
        (
            "A regra geral empírica que orienta os químicos na previsão qualitativa da solubilidade mútua entre substâncias afirma que 'semelhante dissolve semelhante'. Com base nesse princípio, espera-se que o iodo sólido ($I_2$), composto puramente apolar, dissolva-se preferencialmente em:",
            [
                "Água destilada purificada.",
                "Solução aquosa concentrada de ácido clorídrico.",
                "Tetracloreto de carbono ($CCl_4$), um solvente apolar.",
                "Solução aquosa de hidróxido de sódio.",
                "Glicerol puro, solvente altamente hidrofílico."
            ],
            "c",
            "Substâncias apolares como o iodo molecular ($I_2$) interagem por forças de dispersão de London e dissolvem-se com facilidade em solventes igualmente apolares, como o tetracloreto de carbono ($CCl_4$)."
        ),
        # q11
        (
            "Em físico-química, o Coeficiente de Solubilidade ($C_S$) de um soluto em um determinado solvente representa a:",
            [
                "Massa mínima de solvente necessária para evaporar todo o soluto presente.",
                "Velocidade em segundos com que o soluto se funde na ausência de calor.",
                "Quantidade máxima de soluto capaz de se dissolver em dada massa de solvente a temperatura fixada.",
                "Temperatura na qual o soluto sofre combustão instantânea na presença de oxigênio.",
                "Concentração de íons hidrogênio gerada na dissociação iônica do soluto."
            ],
            "c",
            "O coeficiente de solubilidade é a grandeza que expressa a quantidade máxima de soluto que pode ser dissolvida em uma quantidade padronizada de solvente (usualmente 100 g de água) em temperatura e pressão determinadas."
        ),
        # q12
        (
            "Considere que o coeficiente de solubilidade de determinado sal seja de $40\\,\\text{g}$ por $100\\,\\text{g}$ de água a $25\\,^\\circ\\text{C}$. Se um laboratorista dissolver completamente $25\\,\\text{g}$ desse sal em $100\\,\\text{g}$ de água a essa temperatura, a solução obtida será classificada como:",
            [
                "Saturada com corpo de fundo.",
                "Supersaturada instável.",
                "Insaturada (ou não saturada).",
                "Heterogênea trifásica.",
                "Coloidal opalescente."
            ],
            "c",
            "Como a massa de soluto adicionada (25 g) é estritamente inferior ao limite máximo admitido pelo coeficiente de solubilidade (40 g para 100 g de água), a solução é insaturada."
        ),
        # q13
        (
            "Uma solução saturada de nitrato de potássio contendo corpo de fundo sólido encontra-se em repouso em temperatura constante. Nesse sistema material em equilíbrio dinâmico, verifica-se que:",
            [
                "A dissolução cessou totalmente e o precipitado não interage com a água.",
                "A velocidade de dissolução do sólido iguala-se à velocidade de cristalização dos íons.",
                "O soluto em solução continua diminuindo espontaneamente a cada minuto.",
                "A água passa gradativamente a evaporar mesmo em frasco fechado.",
                "A concentração da fase líquida aumenta continuamente sem limite."
            ],
            "b",
            "No equilíbrio dinâmico de uma solução saturada com precipitado, os processos microscópicos continuam ocorrendo com taxas rigorosamente iguais: velocidade de dissolução = velocidade de cristalização."
        ),
        # q14
        (
            "Uma solução supersaturada é um sistema fascinante e peculiar em laboratório. Sobre esse tipo de sistema, é correto afirmar que ele:",
            [
                "Contém quantidade de soluto inferior à sua capacidade de solubilização normal.",
                "Apresenta estabilidade termodinâmica infinita sob qualquer condição de manuseio.",
                "É metaestável e precipita o excesso de soluto ao ser perturbado por um cristal-semente.",
                "Nunca pode ser preparado a partir de substâncias sólidas solúveis em água.",
                "Contém obrigatoriamente duas fases visíveis a olho nu em repouso."
            ],
            "c",
            "A solução supersaturada é metaestável; ela retém temporariamente mais soluto dissolvido que o limite de saturação, e qualquer vibração ou adição de um cristal germe provoca a precipitação imediata do excesso."
        ),
        # q15
        (
            "Ao analisar um gráfico de solubilidade em função da temperatura, nota-se que a solubilidade do nitrato de potássio ($KNO_3$) em água aumenta expressivamente com a elevação da temperatura. Isso evidencia que a sua dissolução aquosa é um processo:",
            [
                "Exotérmico, com liberação contínua de calor para a vizinhança.",
                "Endotérmico, ocorrendo com absorção de calor do ambiente.",
                "Atermico, sem qualquer variação na entalpia do sistema.",
                "De fusão nuclear a quente com quebra do núcleo atômico.",
                "Espontaneamente explosivo em temperaturas inferiores a zero grau."
            ],
            "b",
            "Quando a solubilidade de um sal aumenta com o aumento da temperatura, o processo de dissolução absorve calor (dissolução endotérmica, $\\Delta H > 0$), sendo favorecido termicamente segundo o Princípio de Le Chatelier."
        ),
        # q16
        (
            "Diferente da maioria dos sais, o sulfato de cério $[Ce_2(SO_4)_3]$ apresenta uma curva de solubilidade descendente, isto é, sua solubilidade em água diminui à medida que o sistema é aquecido. Pode-se concluir que a dissolução desse composto é:",
            [
                "Endotérmica com absorção líquida de energia.",
                "Exotérmica com liberação líquida de calor.",
                "Indiferente a qualquer mudança de pressão e temperatura.",
                "Impossível em meio aquoso líquido.",
                "Acelerada unicamente pela incidência de radiação gama."
            ],
            "b",
            "Se o aumento de temperatura reduz a solubilidade de uma substância, significa que o calor atua como um 'produto' da dissolução, caracterizando um processo exotérmico ($\\Delta H < 0$)."
        ),
        # q17
        (
            "Em dias quentes de verão, peixes em lagos rasos costumam nadar próximos à superfície e demonstrar sinais de estresse respiratório. Esse comportamento biológico decorre do fato físico-químico de que a solubilidade do gás oxigênio ($O_2$) em água:",
            [
                "Aumenta exponencialmente com o aquecimento da coluna de água.",
                "Diminui sensivelmente à medida que a temperatura da água se eleva.",
                "Permanece inalterada independentemente de variações térmicas.",
                "Supera a solubilidade do cloreto de sódio sob qualquer condição.",
                "Converte o oxigênio em nitrogênio atômico gasoso tóxico."
            ],
            "b",
            "A solubilidade de gases em líquidos é um processo predominantemente exotérmico; logo, com a elevação da temperatura da água, o oxigênio dissolvido desprende-se para a atmosfera, reduzindo a oxigenação dos corpos hídricos."
        ),
        # q18
        (
            "Ao abrir uma garrafa de refrigerante sob pressão, ouve-se um silvo característico e formam-se inúmeras bolhas de gás carbônico ($CO_2$) que sobem rapidamente pelo líquido. Esse fenômeno é explicado pela Lei de Henry, a qual estabelece que a solubilidade de um gás em um líquido é:",
            [
                "Inversamente proporcional à massa de água do recipiente.",
                "Diretamente proporcional à pressão parcial do referido gás sobre o líquido.",
                "Completamente nula em sistemas submetidos a pressões elevadas.",
                "Independente de quaisquer forças de pressão aplicadas no frasco.",
                "Diretamente proporcional à velocidade de rotação do planeta."
            ],
            "b",
            "A Lei de Henry postula que, a temperatura constante, a solubilidade em massa de um gás em um líquido é diretamente proporcional à pressão parcial exercida por esse gás sobre o solvente ($S = k_H \\cdot P$)."
        ),
        # q19
        (
            "Deseja-se separar os componentes de uma mistura heterogênea formada por água e terra arenosa em suspensão. O método físico de separação imediato, simples e mais adequado a ser empregado no laboratório escolar é:",
            [
                "Cromatografia em coluna de fase reversa.",
                "Filtração por papel de filtro comum após sedimentação.",
                "Destilação fracionada em temperatura ultraelevada.",
                "Diálise osmótica com membrana semipermeável.",
                "Eletroforese com gel de poliacrilamida."
            ],
            "b",
            "Por ser uma suspensão grosseira com partículas maiores que 1000 nm, as partículas de terra arenosa ficam retidas nos poros do papel de filtro comum de laboratório, permitindo a separação rápida por filtração."
        ),
        # q20
        (
            "O leite de magnésia é um produto farmacêutico muito utilizado como antiácido estomacal. Na embalagem, há a orientação expressa 'agite bem antes de usar'. Essa instrução é necessária porque o leite de magnésia é:",
            [
                "Uma solução verdadeira límpida que se decompõe na presença de luz.",
                "Uma suspensão aquosa de hidróxido de magnésio que sedimenta com o tempo.",
                "Um gel elástico estéril que não pode entrar em contato com o ar ambiente.",
                "Um aerossol gasoso altamente pressurizado em lata selada.",
                "Uma emulsão de óleo puro em álcool absoluto isenta de sólidos."
            ],
            "b",
            "O leite de magnésia é uma suspensão aquosa de hidróxido de magnésio $[Mg(OH)_2]$, sólido pouco solúvel cujas partículas se depositam no fundo do frasco pela ação da gravidade se mantidas em repouso."
        )
    ]
    
    for i, (enunc, alts, gab, resol) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: dispersoes-e-solubilidade -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Intermediário")
    lines.append("")

    # Intermediárias 21 a 40
    intermediarias = [
        # q21
        (
            "O coeficiente de solubilidade de um sal hipotético $X$ em água a $20\\,^\\circ\\text{C}$ é de $35\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Um estudante adiciona exatamente $70\\,\\text{g}$ desse sal em um béquer contendo $300\\,\\text{g}$ de água a $20\\,^\\circ\\text{C}$ e agita bem. Sobre o sistema final obtido, é correto afirmar que:",
            [
                "Todo o sal se dissolveu e a solução final permaneceu insaturada.",
                "Formou-se uma solução saturada com $35\\,\\text{g}$ de precipitado no fundo.",
                "Formou-se uma solução saturada sem corpo de fundo, no limite exato de saturação.",
                "Ocorreu precipitação de $105\\,\\text{g}$ de sal que não puderam ser dissolvidos.",
                "O solvente evaporou espontaneamente devido à alta concentração de soluto."
            ],
            "a",
            "A capacidade máxima de dissolução em 300 g de água a 20 °C é calculada por proporção direta: em 100 g de água dissolvem-se 35 g de sal; em 300 g dissolvem-se $3 \\times 35\\,\\text{g} = 105\\,\\text{g}$. Como foram adicionados apenas 70 g de sal, toda a massa se dissolveu completamente e a solução é insaturada."
        ),
        # q22
        (
            "Em um experimento de solubilidade, determinou-se que o coeficiente de solubilidade do cloreto de amônio ($NH_4Cl$) a $70\\,^\\circ\\text{C}$ é de $60\\,\\text{g}$ por $100\\,\\text{g}$ de água. Se forem adicionados $150\\,\\text{g}$ de $NH_4Cl$ em um frasco com $200\\,\\text{g}$ de água a $70\\,^\\circ\\text{C}$, qual será a massa de sal que permanecerá no fundo sem se dissolver?",
            [
                "Nenhum sal precipita, pois a solução é insaturada.",
                "$15\\,\\text{g}$ de precipitado.",
                "$30\\,\\text{g}$ de precipitado.",
                "$60\\,\\text{g}$ de precipitado.",
                "$90\\,\\text{g}$ de precipitado."
            ],
            "c",
            "Para 200 g de água a 70 °C, a massa máxima de $NH_4Cl$ que se dissolve é de $2 \\times 60\\,\\text{g} = 120\\,\\text{g}$. Foram adicionados 150 g de sal; portanto, a massa não dissolvida (corpo de fundo) será $150\\,\\text{g} - 120\\,\\text{g} = 30\\,\\text{g}$."
        ),
        # q23
        (
            "Um químico dissolveu $80\\,\\text{g}$ de um sal $Y$ em $200\\,\\text{g}$ de água a $80\\,^\\circ\\text{C}$, obtendo uma solução homogênea saturada. Em seguida, resfriou lentamente esse sistema até $20\\,^\\circ\\text{C}$. Sabendo que o coeficiente de solubilidade do sal $Y$ a $20\\,^\\circ\\text{C}$ é de $22\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$, a massa de sal cristalizada no fundo do recipiente a $20\\,^\\circ\\text{C}$ será de:",
            [
                "$22\\,\\text{g}$.",
                "$36\\,\\text{g}$.",
                "$44\\,\\text{g}$.",
                "$58\\,\\text{g}$.",
                "$80\\,\\text{g}$."
            ],
            "b",
            "A 20 °C, 100 g de água dissolvem 22 g de sal; logo, os 200 g de água presentes dissolvem no máximo $2 \\times 22\\,\\text{g} = 44\\,\\text{g}$. Como inicialmente havia 80 g de sal dissolvidos, a massa que cristaliza e se deposita no fundo após o resfriamento é $80\\,\\text{g} - 44\\,\\text{g} = 36\\,\\text{g}$."
        ),
        # q24
        (
            "Analise a tabela com os valores de coeficiente de solubilidade do nitrato de sódio ($NaNO_3$) em $100\\,\\text{g}$ de água em função da temperatura:\n\n| Temperatura (°C) | 0 | 20 | 40 | 60 | 80 |\n|---|---|---|---|---|---|\n| Solubilidade (g / 100 g H2O) | 73 | 88 | 104 | 124 | 148 |\n\nCom base nesses dados, ao preparar um sistema com $110\\,\\text{g}$ de $NaNO_3$ em $100\\,\\text{g}$ de água a $60\\,^\\circ\\text{C}$, a solução resultante será:",
            [
                "Saturada com $14\\,\\text{g}$ de corpo de fundo.",
                "Insaturada, com capacidade de dissolver mais $14\\,\\text{g}$ de soluto.",
                "Supersaturada altamente instável.",
                "Saturada com exatamente $24\\,\\text{g}$ de precipitado no fundo.",
                "Heterogênea coloidal com retenção em papel de filtro."
            ],
            "b",
            "A 60 °C, o coeficiente de solubilidade é 124 g por 100 g de água. Como foram dissolvidos 110 g em 100 g de água, a solução é insaturada e ainda tem capacidade de dissolver mais $124\\,\\text{g} - 110\\,\\text{g} = 14\\,\\text{g}$ de nitrato de sódio."
        ),
        # q25
        (
            "A purificação do sangue em pacientes com insuficiência renal crônica por meio da hemodiálise baseia-se no princípio da diálise de sistemas coloidais. Nesse processo médico, a membrana semipermeável dialisadora atua:",
            [
                "Retendo água e liberando hemácias e proteínas diretamente na urina artificial.",
                "Permitindo a passagem de toxinas de baixo peso molecular (ureia e íons) e retendo coloides e células.",
                "Destruindo as partículas coloidais do sangue por oxidação eletrolítica rápida.",
                "Bloqueando a passagem de qualquer substância dissolvida menor que 0,1 nm.",
                "Precipitando todo o cálcio plasmático para esterilizar o circuito extracorpóreo."
            ],
            "b",
            "A diálise é a filtração de partículas micromoleculares (soluções verdadeiras, como ureia, creatinina e sais) através de membranas semipermeáveis, as quais retêm as macromoléculas e agregados coloidais (como proteínas plasmáticas e células sanguíneas)."
        ),
        # q26
        (
            "O sabão comum atua eficientemente na limpeza de tecidos engordurados porque suas moléculas apresentam uma estrutura anfipática (ou anfifílica). Isso significa que as moléculas do sabão possuem:",
            [
                "Dois polos positivamente carregados que repelem qualquer matéria graxa.",
                "Uma extremidade polar hidrofílica e uma longa cauda apolar lipofílica.",
                "Uma constituição exclusivamente formada por átomos metálicos neutros.",
                "Comportamento puramente insolúvel tanto em água quanto em solventes orgânicos.",
                "Capacidade de quebrar as moléculas de água gerando gás oxigênio livre."
            ],
            "b",
            "Moléculas de sabão são sais de ácidos graxos com uma cauda carbônica longa apolar (hidrofóbica/lipofílica, que interage com a gordura) e uma cabeça iônica polar (hidrofílica, que interage com a água), formando micelas coloidais estáveis."
        ),
        # q27
        (
            "Em processos industriais de tintas, a tixotropia é uma propriedade reológica altamente valorizada. Um fluido tixotrópico é aquele que:",
            [
                "Solidifica-se irreversivelmente assim que é submetido a agitação vigorosa.",
                "Torna-se mais fluido (menor viscosidade) sob agitação mecânica e recupera o estado viscoso em repouso.",
                "Emite luz visível na ausência de qualquer fonte de iluminação externa.",
                "Evapora instantaneamente à temperatura ambiente sem deixar resíduo.",
                "Apresenta coeficiente de solubilidade infinito em solventes apolares."
            ],
            "b",
            "A tixotropia é a transição reversível gel-sol provocada pelo cisalhamento mecânico: sob a ação do pincel ou rolo a tinta torna-se fluida e fácil de espalhar, voltando a ficar viscosa na parede em repouso, evitando escorrimentos."
        ),
        # q28
        (
            "A curva de solubilidade de um sal $Z$ indica que a $10\\,^\\circ\\text{C}$ solubilizam-se $15\\,\\text{g}$ em $100\\,\\text{g}$ de água e a $50\\,^\\circ\\text{C}$ solubilizam-se $55\\,\\text{g}$ em $100\\,\\text{g}$ de água. Qual a quantidade mínima de água necessária para dissolver totalmente $110\\,\\text{g}$ do sal $Z$ a $50\\,^\\circ\\text{C}$?",
            [
                "$100\\,\\text{g de H}_2\\text{O}$.",
                "$150\\,\\text{g de H}_2\\text{O}$.",
                "$200\\,\\text{g de H}_2\\text{O}$.",
                "$250\\,\\text{g de H}_2\\text{O}$.",
                "$300\\,\\text{g de H}_2\\text{O}$."
            ],
            "c",
            "A 50 °C, 100 g de água dissolvem 55 g de sal Z. Para dissolver 110 g de sal (o dobro), será necessária exatamente a massa em dobro de solvente: $2 \\times 100\\,\\text{g} = 200\\,\\text{g de H}_2\\text{O}$."
        ),
        # q29
        (
            "Uma amostra de $250\\,\\text{g}$ de solução aquosa saturada de sulfato de cobre ($CuSO_4$) a $60\\,^\\circ\\text{C}$ contém $50\\,\\text{g}$ de sal dissolvido. O coeficiente de solubilidade do $CuSO_4$ nessa temperatura, expresso em gramas de soluto por $100\\,\\text{g}$ de água, vale:",
            [
                "$20\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$.",
                "$25\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$.",
                "$30\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$.",
                "$40\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$.",
                "$50\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$."
            ],
            "b",
            "A massa total da solução é de 250 g, com 50 g de soluto. Portanto, a massa de água presente é $250\\,\\text{g} - 50\\,\\text{g} = 200\\,\\text{g de H}_2\\text{O}$. O coeficiente de solubilidade por 100 g de água é calculado por proporção: se 200 g de água contêm 50 g de sal, 100 g de água contêm $50 / 2 = 25\\,\\text{g de CuSO}_4$."
        ),
        # q30
        (
            "Em usinas termelétricas e siderúrgicas, grandes volumes de água são captados de rios para resfriamento de turbinas e devolvidos ao leito fluvial em temperaturas mais elevadas. Esse descarte aquecido provoca poluição térmica, cujo principal impacto químico imediato na vida aquática é a:",
            [
                "Acidificação extrema da água com redução instantânea do pH para zero.",
                "Diminuição da concentração de gás oxigênio dissolvido pela redução de sua solubilidade.",
                "Precipitação imediata de todos os sais minerais e cloretos presentes no rio.",
                "Transformação da água fluvial em uma dispersão coloidal opaca de gelatina.",
                "Elevação da concentração de sais dissolvidos além de 80% em peso."
            ],
            "b",
            "Como a dissolução de gases na água é um processo exotérmico, o aumento da temperatura do rio reduz a solubilidade do gás oxigênio ($O_2$), levando à hipóxia (asfixia) de peixes e degradação do ecossistema aquático."
        ),
        # q31
        (
            "Mergulhadores profissionais que realizam imersões profundas respiram misturas gasosas contendo hélio e oxigênio (heliox) em vez de ar comprimido comum com nitrogênio. Essa substituição preventiva deve-se ao fato de o nitrogênio gasoso ($N_2$):",
            [
                "Sofrer combustão instantânea na circulação sanguínea durante o mergulho.",
                "Apresentar alta solubilidade nos lipídios dos tecidos sob alta pressão, causando narcose e embolia na descompressão.",
                "Ser completamente insolúvel e não conseguir ser inalado pelos pulmões.",
                "Transformar o sangue humano em um gel rígido e insolúvel.",
                "Reagir com a água do plasma formando ácido nítrico concentrado."
            ],
            "b",
            "Sob elevadas pressões no fundo do mar, o $N_2$ dissolve-se em alta quantidade nos tecidos e sangue (Lei de Henry), provocando a 'embriaguez das profundezas' (narcose por nitrogênio) e, em descompressão rápida, formando bolhas perigosas que causam a doença da descompressão (embolia)."
        ),
        # q32
        (
            "Considere as seguintes dispersões cotidianas: I - Sangue fresco; II - Solução aquosa de glicose; III - Água com terra em agitação; IV - Fumaça de queimada florestal. São classificadas como sistemas coloidais apenas:",
            [
                "I e II.",
                "I e IV.",
                "II e III.",
                "III e IV.",
                "I, II e IV."
            ],
            "b",
            "O sangue fresco (células e proteínas plasmáticas dispersas) e a fumaça florestal (aerossol sólido de fuligem no ar) são coloides típicos. A glicose em água é uma solução verdadeira e a água com terra é uma suspensão."
        ),
        # q33
        (
            "Em estações de tratamento de água (ETA), adiciona-se sulfato de alumínio e cal hidratada na etapa de coagulação/floculação. A função desse procedimento químico é:",
            [
                "Neutralizar o oxigênio dissolvido para evitar proliferação de algas aeróbicas.",
                "Desestabilizar e aglutinar as partículas coloidais de argila e impurezas em flocos maiores que sedimentam.",
                "Destilar a água por evaporação forçada sob baixa pressão atmosférica.",
                "Converter toda a água potável em uma dispersão coloidal fluorescente.",
                "Aumentar o coeficiente de solubilidade de metais tóxicos para que não precipitem."
            ],
            "b",
            "A coagulação neutraliza as cargas elétricas superficiais das partículas coloidais de argila (que naturalmente se repelem), permitindo que elas se choquem e agreguem em flocos densos de $Al(OH)_3$ (floculação), que decantam por gravidade."
        ),
        # q34
        (
            "O coeficiente de solubilidade do cloreto de potássio ($KCl$) a $30\\,^\\circ\\text{C}$ é de $37\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Se prepararmos uma mistura com $200\\,\\text{g}$ de água e $90\\,\\text{g}$ de $KCl$ a essa temperatura, a porcentagem em massa de sal que ficará depositada no fundo em relação à massa total de sal adicionada é de aproximadamente:",
            [
                "10,0%.",
                "17,8%.",
                "25,0%.",
                "37,0%.",
                "82,2%."
            ],
            "b",
            "Em 200 g de água dissolvem-se $2 \\times 37\\,\\text{g} = 74\\,\\text{g}$ de $KCl$. Como foram colocados 90 g de sal, a massa não dissolvida no fundo é $90\\,\\text{g} - 74\\,\\text{g} = 16\\,\\text{g}$. A fração percentual em relação aos 90 g adicionados é $(16 / 90) \\times 100\\% \\approx 17,78\\%$."
        ),
        # q35
        (
            "Um béquer contém uma solução transparente e incolor de tiossulfato de sódio. Ao tocar levemente a superfície da solução com a ponta de uma espátula contendo um único microcristal do mesmo sal, observa-se a rápida cristalização de uma grande massa sólida no interior do recipiente. A solução original antes do toque da espátula era:",
            [
                "Uma suspensão aquosa grosseira.",
                "Uma solução insaturada diluída.",
                "Uma solução saturada sem corpo de fundo.",
                "Uma solução supersaturada metaestável.",
                "Um aerossol líquido altamente volátil."
            ],
            "d",
            "A cristalização rápida provocada pela introdução de um cristal-semente (semeadura) é a prova inequívoca de que o sistema se encontrava em estado supersaturado metaestável, com soluto em excesso dissolvido temporariamente."
        ),
        # q36
        (
            "As curvas de solubilidade que apresentam um ponto de inflexão nítido (mudança abrupta na inclinação da reta ou curva), como a do sulfato de sódio ($Na_2SO_4$), indicam a ocorrência de:",
            [
                "Mudança no estado de hidratação do sal sólido em equilíbrio com a solução.",
                "Decomposição do sal em sódio metálico e gás enxofre inflamável.",
                "Inversão do sentido de rotação da luz polarizada pelo solvente.",
                "Fusão atômica dos íons sódio com os núcleos de oxigênio da água.",
                "Evaporação completa da água presente no frasco fechado."
            ],
            "a",
            "Pontos de inflexão em curvas de solubilidade indicam transição de fases no soluto sólido em equilíbrio, como a desidratação de uma forma hidratada: o decaidrato ($Na_2SO_4 \\cdot 10H_2O$, dissolução endotérmica) transforma-se na forma anidra ($Na_2SO_4$, dissolução exotérmica)."
        ),
        # q37
        (
            "A técnica de precipitação eletrostática de Cottrell utilizada em chaminés de indústrias e termoelétricas serve para reter partículas sólidas e fumaça antes do lançamento na atmosfera. O princípio físico desse dispositivo fundamenta-se:",
            [
                "Na flotação de coloides por injeção de gás nitrogênio liquefeito.",
                "Na atração de partículas coloidais carregadas eletricamente em direção a eletrodos de polaridade oposta.",
                "Na evaporação térmica da fuligem transformando-a em gás hélio inerte.",
                "Na filtração em membranas de celulose por gravidade natural.",
                "Na centrifugação de gases em rotações superiores a 500.000 rpm."
            ],
            "b",
            "As partículas coloidais da fumaça possuem cargas elétricas adquiridas por adsorção ou atrito. No precipitador de Cottrell, um campo elétrico de alta voltagem atrai essas partículas para eletrodos de carga oposta, onde elas se descarregam e se aglutinam, caindo por gravidade."
        ),
        # q38
        (
            "Considere que a solubilidade do gás oxigênio em água pura a $1\\,\\text{atm}$ de $O_2$ puro e $20\\,^\\circ\\text{C}$ seja de $44\\,\\text{mg} / \\text{L}$. Sabendo que a fração molar do oxigênio no ar atmosférico seco é de aproximadamente $0,20$ (pressão parcial de $0,20\\,\\text{atm}$ ao nível do mar), a solubilidade do $O_2$ em água em contato com o ar atmosférico nessa mesma temperatura vale:",
            [
                "$4,4\\,\\text{mg} / \\text{L}$.",
                "$8,8\\,\\text{mg} / \\text{L}$.",
                "$22,0\\,\\text{mg} / \\text{L}$.",
                "$44,0\\,\\text{mg} / \\text{L}$.",
                "$88,0\\,\\text{mg} / \\text{L}$."
            ],
            "b",
            "Pela Lei de Henry, a solubilidade é diretamente proporcional à pressão parcial do gás: $S = k_H \\cdot P_{O2}$. Se a 1 atm de oxigênio puro a solubilidade é 44 mg/L, sob pressão parcial de 0,20 atm teremos $S = 44\\,\\text{mg/L} \\times 0,20 = 8,8\\,\\text{mg / L}$."
        ),
        # q39
        (
            "Ao misturar vigorosamente água, vinagre e azeite de oliva em um frasco e deixá-lo em repouso sobre a bancada por alguns minutos, o sistema rapidamente se separa em duas camadas visíveis. Para transformar esse sistema em uma emulsão estável no preparo de molhos culinários, deve-se adicionar:",
            [
                "Mais azeite de oliva virgem aquecido.",
                "Um sal inorgânico insolúvel como sulfato de bário.",
                "Uma substância tensoativa emulsificante, como mostarda ou gema de ovo.",
                "Gás carbônico pressurizado sob baixa temperatura.",
                "Solução aquosa concentrada de ácido sulfúrico."
            ],
            "c",
            "A mostarda ou a gema de ovo contêm agentes emulsificantes naturais (lecitina, proteínas) que diminuem a tensão interfacial entre água e óleo, estabilizando as micelas da emulsão e impedindo a coalescência."
        ),
        # q40
        (
            "Em um frasco fechado contendo $500\\,\\text{g}$ de água a $25\\,^\\circ\\text{C}$, adicionam-se $200\\,\\text{g}$ de cloreto de sódio ($NaCl$). Sabendo que o coeficiente de solubilidade do $NaCl$ nessa temperatura é de $36\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$, qual é a massa total da fase líquida homogênea saturada (solução sobrenadante descartando o precipitado)?",
            [
                "$180\\,\\text{g}$.",
                "$500\\,\\text{g}$.",
                "$680\\,\\text{g}$.",
                "$700\\,\\text{g}$.",
                "$720\\,\\text{g}$."
            ],
            "c",
            "Em 500 g de água dissolvem-se no máximo $5 \\times 36\\,\\text{g} = 180\\,\\text{g}$ de $NaCl$. A massa de sal excedente ($200 - 180 = 20\\,\\text{g}$) deposita-se no fundo. Portanto, a fase líquida homogênea (água + soluto dissolvido) tem massa total de $500\\,\\text{g de água} + 180\\,\\text{g de sal dissolvido} = 680\\,\\text{g}$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: intermediario | objeto: dispersoes-e-solubilidade -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Difícil")
    lines.append("")

    # Difíceis 41 a 60 (com Etapa 1 e Etapa 2)
    dificeis = [
        # q41
        (
            "Um laboratório farmacêutico dispõe de $400\\,\\text{g}$ de uma solução aquosa saturada de um princípio ativo $W$ a $60\\,^\\circ\\text{C}$, na qual o coeficiente de solubilidade é de $60\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. A solução é resfriada até $20\\,^\\circ\\text{C}$, temperatura em que o coeficiente de solubilidade de $W$ cai para $25\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. A massa do princípio ativo que cristaliza e se deposita no fundo a $20\\,^\\circ\\text{C}$ é de:",
            [
                "$35,0\\,\\text{g}$.",
                "$50,0\\,\\text{g}$.",
                "$87,5\\,\\text{g}$.",
                "$140,0\\,\\text{g}$.",
                "$150,0\\,\\text{g}$."
            ],
            "c",
            "Determinação das massas de soluto e de água na solução saturada inicial a 60 °C.\nA 60 °C, cada 100 g de água dissolvem 60 g de soluto, totalizando 160 g de solução saturada. Em 400 g de solução, temos:\n$$\\text{Massa de água} = \\frac{400 \\times 100}{160} = 250\\,\\text{g de H}_2\\text{O}$$\n$$\\text{Massa de soluto } W = 400 - 250 = 150\\,\\text{g de } W$$",
            "Cálculo da massa de soluto que permanece dissolvida e da massa cristalizada a 20 °C.\nA 20 °C, 100 g de água dissolvem 25 g de W. Para 250 g de água, a capacidade máxima é:\n$$\\text{Massa dissolvida a } 20\\,^\\circ\\text{C} = 2,5 \\times 25\\,\\text{g} = 62,5\\,\\text{g}$$\nA massa que cristaliza por resfriamento é a diferença entre o soluto inicial e o que permanece dissolvido:\n$$\\text{Massa cristalizada} = 150\\,\\text{g} - 62,5\\,\\text{g} = 87,5\\,\\text{g}$$"
        ),
        # q42
        (
            "Dois béqueres, identificados como 1 e 2, contêm água em temperaturas distintas. No béquer 1 há $150\\,\\text{g}$ de água a $30\\,^\\circ\\text{C}$ ($C_S = 40\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$) e adicionam-se $50\\,\\text{g}$ do sal $A$. No béquer 2 há $250\\,\\text{g}$ de água a $70\\,^\\circ\\text{C}$ ($C_S = 80\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$) e adicionam-se $220\\,\\text{g}$ do mesmo sal $A$. Misturam-se os conteúdos dos dois béqueres em um frasco maior e mantém-se a temperatura final do sistema em $50\\,^\\circ\\text{C}$ ($C_S = 60\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$). A massa de sal que precipitará no frasco final a $50\\,^\\circ\\text{C}$ vale:",
            [
                "$10\\,\\text{g}$.",
                "$20\\,\\text{g}$.",
                "$30\\,\\text{g}$.",
                "$40\\,\\text{g}$.",
                "$50\\,\\text{g}$."
            ],
            "c",
            "Totalização de massa de solvente e de soluto adicionadas no frasco final.\n$$\\text{Massa total de água} = 150\\,\\text{g} + 250\\,\\text{g} = 400\\,\\text{g de H}_2\\text{O}$$\n$$\\text{Massa total do sal } A = 50\\,\\text{g} + 220\\,\\text{g} = 270\\,\\text{g}$$",
            "Cálculo da capacidade máxima a 50 °C e determinação do corpo de fundo.\nA 50 °C, 100 g de água dissolvem 60 g do sal A. Em 400 g de água, a solubilidade máxima é:\n$$\\text{Capacidade máxima} = 4 \\times 60\\,\\text{g} = 240\\,\\text{g do sal } A$$\nComo foram introduzidos 270 g de sal, a massa excedente que precipita como corpo de fundo é:\n$$\\text{Massa precipitada} = 270\\,\\text{g} - 240\\,\\text{g} = 30\\,\\text{g}$$"
        ),
        # q43
        (
            "A curva de solubilidade de um sal inorgânico $M$ indica os seguintes dados: a $25\\,^\\circ\\text{C}$, $C_S = 30\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$; a $85\\,^\\circ\\text{C}$, $C_S = 90\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Uma mistura contendo $180\\,\\text{g}$ do sal $M$ e $300\\,\\text{g}$ de água é aquecida até $85\\,^\\circ\\text{C}$ até dissolução completa. Em seguida, a solução é resfriada até $25\\,^\\circ\\text{C}$. Para redissolver totalmente o precipitado formado a $25\\,^\\circ\\text{C}$, mantendo a temperatura constante em $25\\,^\\circ\\text{C}$, o volume mínimo adicional de água (densidade $= 1,0\\,\\text{g/mL}$) que deve ser adicionado ao frasco é de:",
            [
                "$100\\,\\text{mL}$.",
                "$200\\,\\text{mL}$.",
                "$300\\,\\text{mL}$.",
                "$400\\,\\text{mL}$.",
                "$500\\,\\text{mL}$."
            ],
            "c",
            "Cálculo do corpo de fundo formado a 25 °C.\nA 25 °C, os 300 g de água originais dissolvem no máximo $3 \\times 30\\,\\text{g} = 90\\,\\text{g}$ de sal. Como foram colocados 180 g de sal, a massa precipitada no fundo é:\n$$\\text{Massa precipitada} = 180\\,\\text{g} - 90\\,\\text{g} = 90\\,\\text{g do sal } M$$",
            "Cálculo do volume de água necessário para dissolver os 90 g precipitados.\nSabendo que a 25 °C cada 30 g de sal exigem 100 g de água, a massa de água requerida para dissolver os 90 g de precipitado é:\n$$\\text{Massa de água necessária} = \\frac{90 \\times 100}{30} = 300\\,\\text{g de H}_2\\text{O}$$\nComo a densidade da água é $1,0\\,\\text{g/mL}$, o volume a ser acrescentado é de $300\\,\\text{mL}$."
        ),
        # q44
        (
            "A técnica de cristalização fracionada é empregada para separar dois sais, $P$ e $Q$, presentes em uma mesma amostra. A $80\\,^\\circ\\text{C}$, os coeficientes de solubilidade são: Sal $P = 120\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$ e Sal $Q = 40\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. A $20\\,^\\circ\\text{C}$, os coeficientes são: Sal $P = 30\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$ e Sal $Q = 35\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Uma mistura sólida formada por $100\\,\\text{g}$ do sal $P$ e $30\\,\\text{g}$ do sal $Q$ é totalmente dissolvida em $100\\,\\text{g}$ de água a $80\\,^\\circ\\text{C}$. Ao resfriar o sistema até $20\\,^\\circ\\text{C}$, observa-se que:",
            [
                "Ambos os sais cristalizam conjuntamente, obtendo-se uma mistura heterogênea.",
                "O sal $P$ cristaliza com $70\\,\\text{g}$ de precipitado puro, enquanto o sal $Q$ permanece totalmente dissolvido.",
                "O sal $Q$ precipita com $5\\,\\text{g}$, enquanto o sal $P$ permanece totalmente em solução.",
                "O sal $P$ cristaliza com $90\\,\\text{g}$ e o sal $Q$ cristaliza com $10\\,\\text{g}$.",
                "Nenhum sólido se deposita, resultando em uma solução límpida insaturada."
            ],
            "b",
            "Análise do comportamento do Sal Q a 20 °C.\nO sistema possui 100 g de água e 30 g do sal Q. A 20 °C, o coeficiente de solubilidade de Q é de $35\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Como a massa de Q presente (30 g) é inferior a 35 g, todo o sal Q permanece dissolvido, sem precipitar.",
            "Análise do comportamento do Sal P a 20 °C e determinação do precipitado.\nA 20 °C, 100 g de água dissolvem no máximo 30 g do sal P. Como há 100 g do sal P na mistura, o excedente irá cristalizar:\n$$\\text{Massa precipitada de } P = 100\\,\\text{g} - 30\\,\\text{g} = 70\\,\\text{g}$$\nAssim, obtém-se 70 g do sal P cristalizado em estado de alta pureza, ilustrando a separação por cristalização fracionada."
        ),
        # q45
        (
            "Em uma indústria química, prepara-se uma solução evaporando parte da água de um lote aquoso. Dispõe-se de $600\\,\\text{g}$ de uma solução insaturada de sulfato de potássio ($K_2SO_4$) a $50\\,^\\circ\\text{C}$ com concentração em massa igual a $10\\%$. Deseja-se aquecer a mistura até $100\\,^\\circ\\text{C}$ e evaporar água até obter uma solução exatamente saturada a $100\\,^\\circ\\text{C}$. Sabendo que o coeficiente de solubilidade do $K_2SO_4$ a $100\\,^\\circ\\text{C}$ é de $25\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$, a massa de água que deve ser evaporada é de:",
            [
                "$150\\,\\text{g}$.",
                "$240\\,\\text{g}$.",
                "$300\\,\\text{g}$.",
                "$420\\,\\text{g}$.",
                "$480\\,\\text{g}$."
            ],
            "c",
            "Identificação das massas de soluto e de água na solução inicial a 10%.\n$$\\text{Massa de } K_2SO_4 = 10\\% \\text{ de } 600\\,\\text{g} = 60\\,\\text{g}$$\n$$\\text{Massa de água inicial} = 600\\,\\text{g} - 60\\,\\text{g} = 540\\,\\text{g de H}_2\\text{O}$$",
            "Cálculo da massa de água necessária para saturação a 100 °C e da água a evaporar.\nA 100 °C, cada 25 g de sal requerem 100 g de água para formar solução saturada. Para dissolver os 60 g de sal:\n$$\\text{Massa de água final necessária} = \\frac{60 \\times 100}{25} = 240\\,\\text{g de H}_2\\text{O}$$\nA massa de água que deve ser evaporada é a diferença entre a água inicial e a final:\n$$\\text{Água a evaporar} = 540\\,\\text{g} - 240\\,\\text{g} = 300\\,\\text{g}$$"
        ),
        # q46
        (
            "Uma solução aquosa de dicromato de potássio ($K_2Cr_2O_7$) foi submetida a um ciclo térmico. A $60\\,^\\circ\\text{C}$, o coeficiente de solubilidade é de $45\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$; a $20\\,^\\circ\\text{C}$, é de $12\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Partindo de $290\\,\\text{g}$ de uma solução saturada a $60\\,^\\circ\\text{C}$, ela é resfriada a $20\\,^\\circ\\text{C}$ e o sólido precipitado é separado por filtração rápida. A massa de solução saturada límpida remanescente (filtrado) após a separação é de:",
            [
                "$145\\,\\text{g}$.",
                "$200\\,\\text{g}$.",
                "$224\\,\\text{g}$.",
                "$245\\,\\text{g}$.",
                "$266\\,\\text{g}$."
            ],
            "c",
            "Cálculo das massas de água e soluto na solução saturada inicial a 60 °C.\nA 60 °C, 100 g de água dissolvem 45 g de sal, gerando 145 g de solução saturada. Em 290 g de solução saturada (o dobro de 145 g), temos:\n$$\\text{Massa de água} = 2 \\times 100 = 200\\,\\text{g de H}_2\\text{O}$$\n$$\\text{Massa de } K_2Cr_2O_7 = 2 \\times 45 = 90\\,\\text{g}$$",
            "Cálculo do filtrado (massa da solução sobrenadante a 20 °C).\nA 20 °C, 100 g de água retêm 12 g de soluto. Para os 200 g de água presentes:\n$$\\text{Massa de soluto dissolvido a } 20\\,^\\circ\\text{C} = 2 \\times 12 = 24\\,\\text{g}$$\nA massa do filtrado é a soma da água com o soluto que permaneceu dissolvido:\n$$\\text{Massa da solução final} = 200\\,\\text{g de água} + 24\\,\\text{g de soluto} = 224\\,\\text{g}$$"
        ),
        # q47
        (
            "O sulfato de cálcio di-hidratado ($CaSO_4 \\cdot 2H_2O$, gesso) apresenta baixa solubilidade aquosa, cerca de $0,20\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$ a $20\\,^\\circ\\text{C}$. Uma indústria de construção civil descarta em uma lagoa de decantação $500\\,\\text{L}$ de água contendo $1,80\\,\\text{kg}$ de sulfato de cálcio em suspensão agitada. Considerando a densidade da água igual a $1,0\\,\\text{kg/L}$, após repouso prolongado a $20\\,^\\circ\\text{C}$, a porcentagem em massa do gesso descartado que ficará retida como sedimento no fundo da lagoa é de:",
            [
                "20,0%.",
                "44,4%.",
                "55,6%.",
                "72,2%.",
                "88,9%."
            ],
            "b",
            "Cálculo da capacidade máxima de dissolução de gesso no volume de água.\nO volume de 500 L de água corresponde a 500 kg de água ($500.000\\,\\text{g}$). Como $100\\,\\text{g}$ dissolvem $0,20\\,\\text{g}$ de sal, a capacidade máxima de dissolução é:\n$$\\text{Massa dissolvida} = \\frac{500.000}{100} \\times 0,20\\,\\text{g} = 1.000\\,\\text{g} = 1,00\\,\\text{kg}$$",
            "Cálculo da massa precipitada e da porcentagem retida no fundo.\nForam descartados 1,80 kg de gesso. A massa que não se dissolve e sedimenta é:\n$$\\text{Massa sedimentada} = 1,80\\,\\text{kg} - 1,00\\,\\text{kg} = 0,80\\,\\text{kg}$$\nA porcentagem de gesso no fundo em relação ao total adicionado é:\n$$\\text{Porcentagem} = \\frac{0,80}{1,80} \\times 100\\% \\approx 44,44\\%$$"
        ),
        # q48
        (
            "Em águas profundas do oceano, a solubilidade do gás carbônico ($CO_2$) é consideravelmente maior do que na superfície marinha, o que influencia a dissolução das carapaças calcárias de corais formadas por carbonato de cálcio ($CaCO_3$). Essa maior solubilidade subaquática do $CO_2$ decorre conjuntamente de:",
            [
                "Temperaturas mais elevadas e pressões parciais reduzidas no fundo do mar.",
                "Ausência total de cloreto de sódio dissolvido na zona abissal profunda.",
                "Baixas temperaturas das águas profundas aliadas a elevadas pressões hidrostáticas.",
                "Presença exclusiva de organismos fotossintetizantes microscópicos.",
                "Radiação ultravioleta solar que penetra intensamente até o assoalho marinho."
            ],
            "c",
            "Análise do efeito da temperatura sobre a dissolução de gases.\nA dissolução do $CO_2$ em água é um processo termodinamicamente exotérmico. De acordo com o Princípio de Le Chatelier, temperaturas mais frias (características das profundezas oceânicas) deslocam o equilíbrio no sentido da dissolução, aumentando a quantidade de gás dissolvido.",
            "Análise do efeito da pressão hidrostática (Lei de Henry).\nÀ medida que a profundidade aumenta, a pressão hidrostática exercida pela coluna de água eleva-se dramaticamente. Pela Lei de Henry, a solubilidade dos gases é diretamente proporcional à pressão; a combinação de alta pressão e baixa temperatura maximiza a concentração de ácido carbônico, tornando as águas profundas corrosivas para carapaças de carbonato de cálcio."
        ),
        # q49
        (
            "Um béquer contém $200\\,\\text{g}$ de água a $90\\,^\\circ\\text{C}$ com $160\\,\\text{g}$ de cloreto de bário ($BaCl_2$) dissolvido, formando uma solução límpida e saturada. O sistema é deixado esfriar até $30\\,^\\circ\\text{C}$. Dados os coeficientes de solubilidade do $BaCl_2$: a $90\\,^\\circ\\text{C}$, $C_S = 80\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$; a $30\\,^\\circ\\text{C}$, $C_S = 38\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Se a solução for resfriada com cuidado extremo sem formar precipitado, obtém-se uma solução supersaturada. Caso se adicione a seguir um cristal de $BaCl_2$, a massa de sal que cristalizará instantaneamente é de:",
            [
                "$42\\,\\text{g}$.",
                "$76\\,\\text{g}$.",
                "$84\\,\\text{g}$.",
                "$98\\,\\text{g}$.",
                "$122\\,\\text{g}$."
            ],
            "c",
            "Cálculo da capacidade máxima de saturação a 30 °C.\nEm 200 g de água a 30 °C, a quantidade máxima estável de $BaCl_2$ que pode ficar dissolvida é calculada por:\n$$\\text{Massa dissolvida máxima} = 2 \\times 38\\,\\text{g} = 76\\,\\text{g}$$",
            "Cálculo da massa que cristaliza após a semeadura.\nA solução continha originalmente 160 g de sal dissolvido em estado supersaturado metaestável. Ao introduzir o cristal-semente, o excesso precipita até que reste apenas a quantidade correspondente à saturação:\n$$\\text{Massa cristalizada} = 160\\,\\text{g} - 76\\,\\text{g} = 84\\,\\text{g}$$"
        ),
        # q50
        (
            "A eletrólise e o tratamento de efluentes frequentemente utilizam o fenômeno da eletroforese para desestabilizar e remover coloides industriais. A eletroforese consiste na migração de partículas coloidais sob a influência de um campo elétrico externo. Esse fenômeno comprova que as partículas coloidais:",
            [
                "São compostas exclusivamente por núcleos atômicos desprovidos de elétrons.",
                "Possuem cargas elétricas líquidas superficiais, adquiridas por ionização ou adsorção de íons.",
                "Apresentam densidade rigorosamente igual a zero em qualquer solvente polar.",
                "Não sofrem colisões cinéticas com as moléculas do meio dispergente.",
                "Têm diâmetro necessariamente inferior ao raio de um átomo de hidrogênio."
            ],
            "b",
            "Origem das cargas elétricas na superfície das micelas coloidais.\nAs partículas coloidais adquirem carga elétrica superficial por dissociação de grupos funcionais ionizáveis em sua superfície ou por adsorção seletiva de cátions ou ânions presentes na solução durante a sua síntese.",
            "Princípio da migração eletroforética.\nQuando submetidas a uma diferença de potencial elétrico (ddp), as partículas coloidais carregadas positivamente migram em direção ao polo negativo (cátodo), e as partículas carregadas negativamente migram para o polo positivo (ânodo). Esse comportamento permite separá-las e neutralizá-las para coagulação em tratamentos industriais."
        ),
        # q51
        (
            "Três sais de potássio têm seus coeficientes de solubilidade em água avaliados a $40\\,^\\circ\\text{C}$:\n- Sal 1: Cloreto de potássio ($KCl$), $C_S = 40\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$;\n- Sal 2: Brometo de potássio ($KBr$), $C_S = 75\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$;\n- Sal 3: Iodeto de potássio ($KI$), $C_S = 160\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$.\nEm três frascos contendo $50\\,\\text{g}$ de água a $40\\,^\\circ\\text{C}$ cada, adicionam-se $30\\,\\text{g}$ do Sal 1, $40\\,\\text{g}$ do Sal 2 e $75\\,\\text{g}$ do Sal 3, respectivamente. A classificação das soluções dos frascos 1, 2 e 3 é, na ordem:",
            [
                "Saturada com corpo de fundo, saturada com corpo de fundo e insaturada.",
                "Insaturada, insaturada e saturada com corpo de fundo.",
                "Saturada sem corpo de fundo, insaturada e supersaturada.",
                "Saturada com corpo de fundo, insaturada e insaturada.",
                "Todas as três soluções encontram-se insaturadas."
            ],
            "a",
            "Cálculo das capacidades máximas de dissolução para 50 g de água a 40 °C:\n- Sal 1 ($KCl$): $0,5 \\times 40 = 20\\,\\text{g}$.\n- Sal 2 ($KBr$): $0,5 \\times 75 = 37,5\\,\\text{g}$.\n- Sal 3 ($KI$): $0,5 \\times 160 = 80\\,\\text{g}$.",
            "Comparação com as massas de soluto adicionadas:\n- Frasco 1: adicionou-se 30 g (capacidade 20 g) $\\rightarrow$ saturada com 10 g de precipitado.\n- Frasco 2: adicionou-se 40 g (capacidade 37,5 g) $\\rightarrow$ saturada com 2,5 g de precipitado.\n- Frasco 3: adicionou-se 75 g (capacidade 80 g) $\\rightarrow$ insaturada (dissolve tudo)."
        ),
        # q52
        (
            "Em um experimento didático sobre curvas de solubilidade, um estudante adiciona $95\\,\\text{g}$ de nitrato de sódio ($NaNO_3$) em $100\\,\\text{g}$ de água e aquece até $50\\,^\\circ\\text{C}$, observando uma solução homogênea límpida. Sabendo que o coeficiente de solubilidade do $NaNO_3$ a $50\\,^\\circ\\text{C}$ é de $114\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$ e a $10\\,^\\circ\\text{C}$ é de $80\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$, ao resfriar a solução até $10\\,^\\circ\\text{C}$ e filtrar o precipitado formado, qual é a fração percentual de nitrato de sódio que permaneceu dissolvida na água a $10\\,^\\circ\\text{C}$ em relação ao total adicionado inicialmente?",
            [
                "15,8%.",
                "25,0%.",
                "75,5%.",
                "84,2%.",
                "100,0%."
            ],
            "d",
            "Determinação do estado da solução a 10 °C e da massa de soluto retida.\nA 10 °C, 100 g de água retêm no máximo 80 g de $NaNO_3$. Como foram adicionados 95 g inicialmente, o sistema a 10 °C apresentará 80 g dissolvidos na fase líquida e $95 - 80 = 15\\,\\text{g}$ precipitados como corpo de fundo.",
            "Cálculo da porcentagem de soluto que permaneceu em solução.\nA massa dissolvida a 10 °C é de 80 g em relação aos 95 g totais introduzidos:\n$$\\text{Fração dissolvida} = \\frac{80}{95} \\times 100\\% \\approx 84,21\\%$$\nAssim, aproximadamente 84,2% do sal permaneceu em solução aquosa."
        ),
        # q53
        (
            "Durante a fabricação de cerveja e bebidas carbonatadas, o controle da dissolução de $CO_2$ é fundamental para a qualidade sensorial do produto. Considere que a constante de Henry ($k_H$) para o $CO_2$ em água a $25\\,^\\circ\\text{C}$ seja de $3,4 \\times 10^{-2}\\,\\text{mol} / (\\text{L} \\cdot \\text{atm})$. Se o envase da garrafa for feito sob uma pressão de gás carbônico puro de $3,0\\,\\text{atm}$, a concentração em quantidade de matéria (molaridade) de $CO_2$ dissolvido no equilíbrio a essa temperatura será de:",
            [
                "$1,13 \\times 10^{-2}\\,\\text{mol/L}$.",
                "$6,80 \\times 10^{-2}\\,\\text{mol/L}$.",
                "$1,02 \\times 10^{-1}\\,\\text{mol/L}$.",
                "$3,40 \\times 10^{-1}\\,\\text{mol/L}$.",
                "$1,02\\,\\text{mol/L}$."
            ],
            "c",
            "Enunciação da Lei de Henry em termos de concentração molar.\nA Lei de Henry expressa que a concentração molar de um gás dissolvido em um líquido é o produto de sua constante de proporcionalidade pela sua pressão parcial:\n$$C = k_H \\cdot P_{CO2}$$",
            "Cálculo da concentração molar de gás carbônico na garrafa.\nSubstituindo os valores fornecidos no enunciado:\n$$C = (3,4 \\times 10^{-2}\\,\\text{mol} / (\\text{L} \\cdot \\text{atm})) \\times 3,0\\,\\text{atm} = 0,102\\,\\text{mol/L} = 1,02 \\times 10^{-1}\\,\\text{mol/L}$$"
        ),
        # q54
        (
            "Um químico precisa preparar uma solução saturada de cloreto de potássio ($KCl$) a $40\\,^\\circ\\text{C}$ ($C_S = 40\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$) a partir de uma solução saturada que já possui $20\\,\\text{g}$ de corpo de fundo em $300\\,\\text{g}$ de água a $20\\,^\\circ\\text{C}$ ($C_S = 34\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$). Ao aquecer esse sistema fechado de $20\\,^\\circ\\text{C}$ até $40\\,^\\circ\\text{C}$, qual será a situação final do sal no frasco?",
            [
                "O corpo de fundo dissolver-se-á totalmente e a solução a 40 °C será insaturada.",
                "O corpo de fundo aumentará para 38 g de precipitado.",
                "Todo o corpo de fundo se dissolverá e a solução ficará exatamente saturada sem precipitado.",
                "O corpo de fundo diminuirá para 2 g de precipitado.",
                "Haverá formação de duas fases líquidas imiscíveis transparentes."
            ],
            "d",
            "Determinação da massa total de soluto presente no sistema original a 20 °C.\nA 20 °C, 300 g de água dissolvem $3 \\times 34 = 102\\,\\text{g}$ de $KCl$. Como há 20 g de precipitado no fundo, a massa total de sal dentro do frasco é:\n$$\\text{Massa total de } KCl = 102\\,\\text{g} + 20\\,\\text{g} = 122\\,\\text{g}$$",
            "Cálculo da capacidade máxima a 40 °C e análise do estado final.\nA 40 °C, 300 g de água conseguem dissolver até $3 \\times 40 = 120\\,\\text{g}$ de $KCl$. Como há 122 g no total, a massa dissolvida será de 120 g e restará no fundo:\n$$\\text{Precipitado a } 40\\,^\\circ\\text{C} = 122\\,\\text{g} - 120\\,\\text{g} = 2\\,\\text{g}$$"
        ),
        # q55
        (
            "Em processos de tratamento de petróleo cru, a água encontra-se emulsionada no óleo em microgotículas estáveis devido à presença de asfaltenos e resinas naturais que agem como tensoativos. Para desestabilizar essa emulsão de água em óleo e permitir a separação das fases, adicionam-se agentes desemulsificantes. A ação físico-química dos desemulsificantes baseia-se em:",
            [
                "Aumentar a viscosidade do óleo para impedir qualquer movimentação das gotículas de água.",
                "Deslocar os agentes tensoativos da interface água-óleo, promovendo a coalescência das gotas de água.",
                "Converter as gotículas de água em gás oxigênio e hidrogênio por eletrólise espontânea.",
                "Congelar a fase oleosa sem alterar a temperatura da água.",
                "Diminuir o ponto de ebulição do petróleo para provocar evaporação imediata."
            ],
            "b",
            "Papel dos tensoativos naturais na estabilização da emulsão.\nOs asfaltenos e resinas formam um filme elástico e rígido ao redor das microgotículas de água dispersas no óleo, criando uma barreira mecânica e eletrostática que impede que as gotas colidam e se juntem.",
            "Mecanismo de desestabilização por coalescência.\nOs desemulsificantes químicos possuem afinidade interfacial superior; eles penetram na interface e desmantelam o filme protetor dos asfaltenos, permitindo que as microgotículas se fundam (coalescência) em gotas maiores e mais densas, que decantam e se separam da camada de petróleo por gravidade."
        ),
        # q56
        (
            "Em um frasco térmico fechado, misturam-se $100\\,\\text{g}$ de uma solução saturada de nitrato de potássio ($KNO_3$) a $80\\,^\\circ\\text{C}$ ($C_S = 170\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$) com $100\\,\\text{g}$ de água pura a $80\\,^\\circ\\text{C}$. Em seguida, a temperatura do sistema é resfriada para $20\\,^\\circ\\text{C}$ ($C_S = 32\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$). A massa de $KNO_3$ cristalizada a $20\\,^\\circ\\text{C}$ vale aproximadamente:",
            [
                "$19,2\\,\\text{g}$.",
                "$32,0\\,\\text{g}$.",
                "$42,5\\,\\text{g}$.",
                "$63,0\\,\\text{g}$.",
                "$91,8\\,\\text{g}$."
            ],
            "a",
            "Determinação das massas de soluto e água nos 100 g de solução saturada a 80 °C.\nA 80 °C, 100 g de água dissolvem 170 g de sal, gerando 270 g de solução saturada. Em 100 g dessa solução:\n$$\\text{Massa de soluto } KNO_3 = \\frac{100 \\times 170}{270} \\approx 63,0\\,\\text{g}$$\n$$\\text{Massa de água inicial} = 100 - 63,0 = 37,0\\,\\text{g}$$",
            "Cálculo da massa total de água e determinação do precipitado a 20 °C.\nAdicionando-se 100 g de água pura, a massa total de água torna-se $37,0 + 100 = 137,0\\,\\text{g de H}_2\\text{O}$. A 20 °C, 100 g de água dissolvem 32 g de sal. Em 137 g de água, a solubilidade máxima é:\n$$\\text{Massa dissolvida} = 1,37 \\times 32\\,\\text{g} \\approx 43,84\\,\\text{g}$$\nA massa que cristaliza é a diferença em relação aos 63,0 g de sal presentes:\n$$\\text{Massa cristalizada} = 63,0\\,\\text{g} - 43,84\\,\\text{g} \\approx 19,16\\,\\text{g} \\approx 19,2\\,\\text{g}$$"
        ),
        # q57
        (
            "A curva de solubilidade de um sal hidratado $X \\cdot nH_2O$ mostra que sua solubilidade a $15\\,^\\circ\\text{C}$ é de $20\\,\\text{g}$ de sal anidro por $100\\,\\text{g}$ de água. Um laboratorista preparou uma solução dissolvendo $60\\,\\text{g}$ do sal anidro em $250\\,\\text{g}$ de água a $60\\,^\\circ\\text{C}$. Ao resfriar o recipiente até $15\\,^\\circ\\text{C}$, quanto tempo levará para a temperatura atingir o equilíbrio não é informado, mas verifica-se a formação de corpo de fundo. Qual a massa máxima adicional de água a $15\\,^\\circ\\text{C}$ que deve ser vertida para dissolver exatamente todo o precipitado?",
            [
                "$20\\,\\text{g de H}_2\\text{O}$.",
                "$50\\,\\text{g de H}_2\\text{O}$.",
                "$100\\,\\text{g de H}_2\\text{O}$.",
                "$150\\,\\text{g de H}_2\\text{O}$.",
                "$300\\,\\text{g de H}_2\\text{O}$."
            ],
            "b",
            "Cálculo da capacidade de dissolução e do precipitado a 15 °C.\nA 15 °C, 100 g de água dissolvem 20 g de sal. Em 250 g de água, a solubilidade máxima é:\n$$\\text{Capacidade máxima} = 2,5 \\times 20\\,\\text{g} = 50\\,\\text{g}$$\nComo foram adicionados 60 g de sal, a massa precipitada no fundo é:\n$$\\text{Precipitado} = 60\\,\\text{g} - 50\\,\\text{g} = 10\\,\\text{g}$$",
            "Cálculo da água adicional requerida para dissolver os 10 g precipitados.\nSabendo que a 15 °C cada 20 g de sal demandam 100 g de água, a massa de água necessária para dissolver os 10 g de precipitado é:\n$$\\text{Água necessária} = \\frac{10 \\times 100}{20} = 50\\,\\text{g de H}_2\\text{O}$$"
        ),
        # q58
        (
            "Em uma estação de tratamento de efluentes de tinturaria industrial, a água residuária apresenta uma dispersão coloidal azul intensa contendo micelas de corante aniônico com cargas superficiais negativas. Para clarificar o efluente por coagulação, compara-se a eficiência dos eletrólitos $NaCl$, $CaCl_2$ e $Al_2(SO_4)_3$. De acordo com a Regra de Schulze-Hardy, o coagulante mais eficiente e o motivo dessa eficiência são:",
            [
                "$NaCl$, pois o íon sódio possui menor raio atômico e penetra mais rápido nas micelas.",
                "$CaCl_2$, pois o íon cálcio possui caráter oxidante que quebra os anéis aromáticos do corante.",
                "$Al_2(SO_4)_3$, pois o cátion alumínio ($Al^{3+}$) possui maior carga elétrica positiva, exercendo poder coagulante muito superior.",
                "$NaCl$, porque o ânion cloreto repele as micelas forçando a precipitação por gravidade.",
                "$Al_2(SO_4)_3$, pois o ânion sulfato neutraliza os cátions sódio da solução tornando-a neutra."
            ],
            "c",
            "Enunciado da Regra de Schulze-Hardy para sistemas coloidais.\nA Regra de Schulze-Hardy estabelece que a capacidade de coagular um sol coloidal é determinada pelo íon do eletrólito que possui carga de sinal oposto à das partículas coloidais, e seu poder coagulante cresce exponencialmente com a valência desse íon.",
            "Comparação da valência dos cátions coagulantes.\nComo as partículas de corante são aniônicas (cargas negativas), o agente coagulante efetivo é o cátion da solução. Comparando os cátions $Na^+$, $Ca^{2+}$ e $Al^{3+}$, o íon alumínio trivalente ($Al^{3+}$) apresenta o maior poder de neutralização de cargas, necessitando de uma concentração infinitamente menor para desestabilizar e flocular o coloide."
        ),
        # q59
        (
            "Uma solução aquosa de sacarose (açúcar de mesa, $C_{12}H_{22}O_{11}$) e uma dispersão coloidal aquosa de amido de milho foram preparadas com a mesma porcentagem em massa de soluto. Submeteram-se ambas as amostras a dois testes: I - Incidência de laser vermelho lateral; II - Filtração em membrana semipermeável com poros de $5\\,\\text{nm}$. Os resultados observados foram:",
            [
                "Na sacarose, o feixe de laser é visível e o soluto é retido na membrana; no amido, o feixe é invisível e o amido atravessa livremente.",
                "Em ambas as amostras, o laser fica perfeitamente visível e nenhum componente é retido pela membrana.",
                "Na sacarose, o feixe de laser é invisível e a sacarose atravessa a membrana; no amido, o feixe de laser é nítido e o amido fica retido na membrana.",
                "Em ambas as amostras, o laser não é espalhado e ambos os solutos são completamente retidos pela membrana.",
                "No amido, a solução se decompõe quimicamente gerando gás metano inflamável."
            ],
            "c",
            "Comportamento da solução de sacarose (solução verdadeira).\nA molécula de sacarose tem dimensão de cerca de 0,9 nm (< 1 nm). Portanto, forma uma solução verdadeira: não espalha a luz (Efeito Tyndall ausente, feixe invisível) e atravessa facilmente poros de membranas dialisadoras de 5 nm.",
            "Comportamento da dispersão de amido (coloide macromolecular).\nO amido é um polissacarídeo formado por macromoléculas com tamanhos na faixa de 10 a centenas de nanômetros (coloide). Suas dimensões espalham a luz incidente (Efeito Tyndall nítido) e impedem sua passagem através dos poros de 5 nm da membrana semipermeável, ficando totalmente retido."
        ),
        # q60
        (
            "A $100\\,^\\circ\\text{C}$, o coeficiente de solubilidade de um sal $T$ é de $150\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$, e a $20\\,^\\circ\\text{C}$ é de $30\\,\\text{g} / 100\\,\\text{g de H}_2\\text{O}$. Uma solução saturada sem corpo de fundo é preparada a $100\\,^\\circ\\text{C}$ utilizando $500\\,\\text{g}$ de água. Em seguida, evapora-se $200\\,\\text{g}$ de água da solução a quente e, logo após, o sistema é resfriado até $20\\,^\\circ\\text{C}$. A massa de sal $T$ que precipitará ao final do processo é de:",
            [
                "$360\\,\\text{g}$.",
                "$500\\,\\text{g}$.",
                "$660\\,\\text{g}$.",
                "$720\\,\\text{g}$.",
                "$750\\,\\text{g}$."
            ],
            "c",
            "Cálculo da massa de sal dissolvida na solução inicial a 100 °C.\nA 100 °C, 100 g de água dissolvem 150 g de sal T. Em 500 g de água, a massa total de sal dissolvida é:\n$$\\text{Massa de sal } T = 5 \\times 150\\,\\text{g} = 750\\,\\text{g}$$",
            "Cálculo da capacidade de solubilização a 20 °C após evaporação e determinação do precipitado.\nEvaporaram-se 200 g de água; logo, a massa de água remanescente é $500\\,\\text{g} - 200\\,\\text{g} = 300\\,\\text{g de H}_2\\text{O}$. A 20 °C, 100 g de água dissolvem 30 g de sal. Em 300 g de água remanescentes, a massa que pode permanecer dissolvida é:\n$$\\text{Massa dissolvida a } 20\\,^\\circ\\text{C} = 3 \\times 30\\,\\text{g} = 90\\,\\text{g}$$\nA massa de sal que cristaliza e precipita é:\n$$\\text{Massa precipitada} = 750\\,\\text{g} - 90\\,\\text{g} = 660\\,\\text{g}$$"
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: dificil | objeto: dispersoes-e-solubilidade -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"- **Etapa 1:** {et1}")
        lines.append(f"- **Etapa 2:** {et2}")
        lines.append("")

    lines.append("## Referências")
    lines.append("- ATKINS, Peter; JONES, Loretta. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    lines.append("- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. Química: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.")
    lines.append("- FELTRE, Ricardo. Química: Físico-Química (Volume 2). 6. ed. São Paulo: Moderna, 2004.")
    lines.append("- RUSSELL, John B. Química Geral. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994.")
    lines.append("- USBERCO, João; SALVADOR, Edgard. Química: Físico-Química (Volume 2). 14. ed. São Paulo: Saraiva, 2014.")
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
