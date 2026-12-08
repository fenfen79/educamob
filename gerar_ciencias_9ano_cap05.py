# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 05
Objeto de Conhecimento: Funções inorgânicas e reações químicas
Habilidade BNCC: EF09CI05
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Segundo a definição clássica proposta pelo químico Svante Arrhenius, qual íon característico é liberado como único cátion quando um ácido entra em contato com água e sofre ionização?",
         ["Íon hidrogênio (H+), que em meio aquoso se associa formando o hidrônio (H3O+).",
          "Íon hidroxila (OH-), responsável pelas propriedades adstringentes da solução.",
          "Cátion sódio (Na+), que confere salinidade imediata à mistura aquosa.",
          "Ânion cloreto (Cl-), que confere caráter fortemente corrosivo aos tecidos orgânicos.",
          "Cátion amônio (NH4+), característico de compostos voláteis e desengordurantes."],
         "A",
         "Os ácidos de Arrhenius são substâncias moleculares que em solução aquosa sofrem ionização liberando como cátion exclusivo o íon H+ (ou H3O+)."),

        # 2
        ("Qual é a definição estrita de base (ou hidróxido) segundo a teoria da dissociação eletrolítica de Arrhenius?",
         ["Composto que em solução aquosa dissocia-se liberando exclusivamente a hidroxila (OH-) como ânion.",
          "Substância molecular que doa prótons para espécies alcalinas presentes na água.",
          "Substância iônica binária que reage com oxigênio produzindo calor intenso e vapor.",
          "Composto insolúvel que precipita no fundo do frasco sem alterar o pH da solução.",
          "Molécula que neutraliza apenas sais neutros sem interagir com compostos ácidos."],
         "A",
         "As bases de Arrhenius dissociam-se em água liberando como único ânion o grupo funcional hidroxila (OH-)."),

        # 3
        ("Ao provar alimentos como o limão, a laranja azeda ou o vinagre comercial, qual sensação gustativa típica revela a presença de substâncias ácidas?",
         ["Sabor azedo característico resultante da interação dos íons H+ com as papilas gustativas.",
          "Sensação adstringente ou amarrativa que resseca a mucosa oral.",
          "Gosto amargo profundo semelhante ao de folhas de boldo ou cascas de árvores.",
          "Sabor salgado acentuado característico da precipitação de cristais minerais.",
          "Percepção untuosa e escorregadia nos lábios provocada pela hidrólise de lipídios."],
         "A",
         "O sabor azedo é a percepção gustativa natural desencadeada pela presença de íons H+ provenientes de ácidos."),

        # 4
        ("Que característica tátil marcante pode ser percebida ao manipular inadvertidamente soluções diluídas de hidróxidos metálicos como o hidróxido de sódio?",
         ["Sensação untuosa e escorregadia ao toque devido à reação de saponificação dos ácidos graxos cutâneos.",
          "Sensação de aspereza imediata decorrente da abrasão mineral superficial.",
          "Frio congelante instantâneo provocado por uma reação endotérmica violenta.",
          "Rigidez epidérmica instantânea com formação de carapaça calcária seca.",
          "Absorção completa e imediata do ar atmosférico sem qualquer alteração táctil."],
         "A",
         "As bases conferem sensação untuosa/escorregadia pois reagem saponificando as gorduras naturais da epiderme."),

        # 5
        ("Na escala padrão de potencial hidrogeniônico (pH) a 25 °C, que faixa numérica caracteriza rigorosamente uma solução ácida?",
         ["Valores estritamente menores que 7,0.",
          "Valores situados entre 7,0 e 8,5.",
          "Valores rigorosamente iguais a 7,0.",
          "Valores compreendidos entre 7,1 e 14,0.",
          "Valores infinitamente superiores a 14,0."],
         "A",
         "A 25 °C, soluções com pH menor que 7 apresentam concentração de H+ superior à de OH-, caracterizando acidez."),

        # 6
        ("A água quimicamente pura e destilada mantida a 25 °C exibe que valor referencial de pH, indicando perfeita neutralidade química?",
         ["pH igual a 7,0, onde a concentração de íons H+ iguala rigorosamente a de OH-.",
          "pH igual a 0,0, indicando ausência total de cátions dissolvidos.",
          "pH igual a 14,0, atestando pureza e saturação iônica máxima.",
          "pH igual a 3,5, característico de solventes polares estáveis.",
          "pH igual a 10,0, gerado pela ionização forçada de hidrogênios moleculares."],
         "A",
         "O pH neutro a 25 °C é 7,0, no qual [H+] = [OH-] = 10^-7 mol/L."),

        # 7
        ("Qual é o comportamento do indicador ácido-base sintético fenolftaleína quando adicionado a uma solução fortemente alcalina como a soda cáustica?",
         ["Adquire coloração rosa carmim ou avermelhada intensa em faixas de pH superiores a 8,2.",
          "Permanece completamente límpido e incolor sem sofrer qualquer alteração cromática.",
          "Fica azul escuro brilhante semelhante à solução de sulfato de cobre.",
          "Torna-se amarelo canário fluorescente por precipitação oxidativa.",
          "Gera um precipitado preto fuliginoso insolúvel no fundo do béquer."],
         "A",
         "A fenolftaleína é incolor em meio ácido/neutro e adquire tonalidade rosa viva/carmim em meio básico (pH > 8,2)."),

        # 8
        ("O papel de tornassol azul, ao ser mergulhado em uma alíquota de vinagre ou suco de limão, exibe qual alteração visual imediata?",
         ["Muda sua coloração para vermelho, sinalizando a presença de acidez no meio líquido.",
          "Intensifica o tom de azul cobalto pela liberação maciça de íons hidroxila.",
          "Fica completamente transparente, dissolvendo sua fibra de celulose.",
          "Adquire pigmentação esmeralda intensa decorrente da perda de elétrons.",
          "Torna-se castanho escuro por formação imediata de fuligem superficial."],
         "A",
         "O papel de tornassol fica vermelho em meio ácido e azul em meio básico."),

        # 9
        ("Qual é a definição química fundamental de um óxido no âmbito da química inorgânica?",
         ["Composto binário formado por exatamente dois elementos, sendo o oxigênio o mais eletronegativo.",
          "Substância ternária contendo hidrogênio, oxigênio e um metal representativo.",
          "Molécula que libera exclusivamente hidroxilas quando aquecida a altas temperaturas.",
          "Composto cristalino formado exclusivamente pela fusão de gases nobres.",
          "Substância puramente molecular derivada da quebra térmica de hidrocarbonetos lineares."],
         "A",
         "Óxidos são substâncias binárias (dois elementos) onde o oxigênio é o átomo de maior eletronegatividade."),

        # 10
        ("Qual dos compostos inorgânicos a seguir representa um sal amplamente utilizado na culinária e preservação tradicional de alimentos?",
         ["Cloreto de sódio (NaCl).",
          "Ácido sulfúrico (H2SO4).",
          "Hidróxido de sódio (NaOH).",
          "Dióxido de carbono (CO2).",
          "Gás metano (CH4)."],
         "A",
         "O cloreto de sódio (NaCl) é o sal de cozinha padrão, formado por cátions Na+ e ânions Cl-."),

        # 11
        ("O ácido clorídrico (HCl) diluído desempenha papel fisiológico vital no organismo humano ao atuar como constituinte principal de qual secreção digestiva?",
         ["Suco gástrico secretado pelas células da mucosa estomacal.",
          "Saliva liberada pelas glândulas parótidas na cavidade bucal.",
          "Bile hepática armazenada na vesícula para emulsificação de lipídios.",
          "Suco pancreático alcalino secretado no duodeno.",
          "Fluido lacrimal produzido para lubrificação e defesa ocular."],
         "A",
         "O HCl é o ácido presente no suco gástrico estomacal, fundamental para a digestão de proteínas e barreira antimicrobiana."),

        # 12
        ("Qual produto comercial de limpeza pesada, famoso por sua ação cáustica e capacidade de desentupir encanamentos de esgoto gordurosos, tem como princípio ativo o hidróxido de sódio (NaOH)?",
         ["Soda cáustica.",
          "Ácido muriático.",
          "Água oxigenada.",
          "Sal amargo.",
          "Cal de caiação."],
         "A",
         "A soda cáustica comercial é constituída primordialmente por hidróxido de sódio (NaOH), uma base forte corrosiva."),

        # 13
        ("Em termos genéricos, que reagentes e produtos participam invariavelmente de uma reação inorgânica de neutralização total clássica?",
         ["Um ácido reage com uma base, produzindo um sal e água líquida.",
          "Dois sais reagem entre si, produzindo um óxido gasoso insolúvel.",
          "Um metal nobre reage com oxigênio, produzindo exclusivamente cinzas minerais.",
          "Uma base reage com água pura, originando vapores de gás carbônico e amônia.",
          "Um ácido se decompõe isoladamente, gerando chamas espontâneas e calor."],
         "A",
         "A neutralização clássica ocorre entre um ácido e uma base, gerando sal e água (Ácido + Base -> Sal + Água)."),

        # 14
        ("Como se classifica uma reação química na qual duas substâncias simples ou compostas se combinam originando um único produto mais complexo (A + B -> AB)?",
         ["Reação de síntese ou adição.",
          "Reação de decomposição ou análise.",
          "Reação de simples troca ou deslocamento.",
          "Reação de dupla troca com precipitação.",
          "Reação de neutralização forçada."],
         "A",
         "A junção de dois ou mais reagentes formando um único produto constitui uma reação de síntese ou adição."),

        # 15
        ("Quando uma única substância reagente sofre degradação por aquecimento, eletricidade ou luz, fragmentando-se em duas ou mais substâncias mais simples (AB -> A + B), temos uma reação de:",
         ["Análise ou decomposição.",
          "Síntese ou combinação direta.",
          "Simples troca metálica.",
          "Precipitação de soluto saturado.",
          "Combustão de cadeia linear."],
         "A",
         "A quebra de um único reagente gerando múltiplos produtos mais simples caracteriza uma reação de análise ou decomposição."),

        # 16
        ("A equação Zn(s) + 2 HCl(aq) -> ZnCl2(aq) + H2(g) exemplifica com perfeição qual tipo fundamental de transformação química inorgânica?",
         ["Reação de simples troca ou deslocamento.",
          "Reação de síntese catalítica.",
          "Reação de dupla troca salina.",
          "Reação de decomposição térmica.",
          "Reação de calcinação de minério."],
         "A",
         "Uma substância simples (Zn) desloca o hidrogênio de uma substância composta (HCl), configurando simples troca."),

        # 17
        ("Na transformação representada por AgNO3(aq) + NaCl(aq) -> AgCl(s) + NaNO3(aq), observa-se a mútua permuta de cátions e ânions entre dois compostos, correspondendo a uma reação de:",
         ["Dupla troca.",
          "Síntese direta.",
          "Deslocamento simples.",
          "Análise fotoquímica.",
          "Sublimação reversível."],
         "A",
         "Duas espécies compostas permutando seus pares iônicos para produzir dois novos compostos definem uma dupla troca."),

        # 18
        ("Que óxido gasoso, liberado na respiração celular dos seres vivos e na combustão de combustíveis fósseis, reage com água líquida formando ácido carbônico?",
         ["Dióxido de carbono (CO2).",
          "Óxido de cálcio (CaO).",
          "Monóxido de ferro (FeO).",
          "Óxido de magnésio (MgO).",
          "Gás hidrogênio (H2)."],
         "A",
         "O dióxido de carbono (CO2) é um óxido ácido que, ao se dissolver em água, produz o ácido carbônico (H2CO3)."),

        # 19
        ("O extrato de repolho roxo funciona como um eficiente indicador ácido-base natural caseiro porque suas células contêm qual classe de pigmentos orgânicos sensíveis ao pH?",
         ["Antocianinas.",
          "Clorofilas a e b.",
          "Carotenoides lipossolúveis.",
          "Ficobilinas algáceas.",
          "Hemoglobinas vegetais."],
         "A",
         "As antocianinas são pigmentos vegetais cuja estrutura molecular muda de conformação e cor conforme a concentração de H+ do meio."),

        # 20
        ("Qual fórmula molecular identifica o ácido sulfúrico, composto inorgânico essencial na indústria pesada e empregado como solução eletrolítica em baterias automotivas de chumbo?",
         ["H2SO4.",
          "H2O.",
          "NaOH.",
          "CaCO3.",
          "NH3."],
         "A",
         "H2SO4 é a fórmula molecular oficial do ácido sulfúrico, um ácido diprótico forte e denso.")
    ]

    questoes_intermediarias = [
        # 21
        ("Um estudante de química preparou duas soluções aquosas transparentes de mesma concentração molar a 25 °C: uma de vinagre comercial (ácido acético) e outra de soda cáustica (hidróxido de sódio). Ao testá-las com fita de indicador universal, que valores aproximados de pH ele encontrou, respectivamente?",
         ["pH em torno de 3 para o vinagre e pH em torno de 13 para a soda cáustica.",
          "pH igual a 7 para ambos por serem solúveis e límpidos.",
          "pH em torno de 12 para o vinagre e pH em torno de 2 para a soda cáustica.",
          "pH igual a 0 para a soda cáustica e pH igual a 14 para o vinagre.",
          "pH em torno de 8 para o vinagre e pH em torno de 6 para a soda cáustica."],
         "A",
         "O vinagre é uma solução aquosa ácida fraca (pH ~ 3) e a soda cáustica é uma solução fortemente básica (pH ~ 13 a 14)."),

        # 22
        ("Por que a escala de potencial hidrogeniônico (pH) é conceituada como uma função logarítmica decimal da concentração de íons H+ em solução?",
         ["Porque cada variação de 1 unidade inteira no pH equivale a uma alteração de 10 vezes na concentração efetiva de íons hidrogênio.",
          "Porque a temperatura do líquido multiplica a basicidade por um fator proporcional à massa atômica do soluto.",
          "Porque os íons dissociados perdem elétrons em progressão geométrica exponencial contínua.",
          "Porque permite expressar apenas números negativos referentes ao potencial redox absoluto.",
          "Porque impede que solventes aquosos conduzam correntes elétricas de alta voltagem."],
         "A",
         "Como pH = -log10[H+], a variação de uma unidade na escala expressa uma variação de uma ordem de grandeza (10 vezes) na acidez."),

        # 23
        ("Ao comparar uma solução 'X' de pH = 2 com uma solução 'Y' de pH = 5, quantas vezes a solução 'X' é mais ácida que a solução 'Y'?",
         ["1.000 vezes mais ácida, pois há uma diferença de 3 unidades logarítmicas (10 elevado a 3).",
          "3 vezes mais ácida, correspondendo à subtração direta dos valores (5 menos 2).",
          "30 vezes mais ácida, multiplicando a diferença de unidades pela dezena base.",
          "100 vezes mais ácida, já que o fator de diluição dobra a cada nível numérico.",
          "Exatamente 15 vezes mais ácida, calculada pelo produto direto das grandezas."],
         "A",
         "A diferença é de 5 - 2 = 3 unidades de pH. Sendo escala logarítmica de base 10, a razão é de 10^3 = 1.000 vezes mais íons H+ livres."),

        # 24
        ("A cal virgem ou cal viva (óxido de cálcio, CaO) reage violentamente com água líquida em canteiros de obras liberando expressiva quantidade de calor e gerando cal hidratada segundo a equação: CaO(s) + H2O(l) -> Ca(OH)2(s). Como se classifica essa reação química e qual a função do produto obtido?",
         ["Reação de síntese (ou adição), e o produto obtido pertence à função inorgânica base.",
          "Reação de decomposição térmica, e o produto obtido pertence à função inorgânica sal.",
          "Reação de simples troca, e o produto gerado pertence à família dos ácidos fortes.",
          "Reação de oxidação puramente física, cujo produto obtido é um óxido anfótero neutro.",
          "Reação de dupla troca com precipitação de gás nobre ionizado."],
         "A",
         "Dois reagentes se unem gerando um único produto (síntese) e Ca(OH)2 é o hidróxido de cálcio, pertencente à função base."),

        # 25
        ("Na queima de combustíveis fósseis ricos em enxofre (como carvão mineral e óleo diesel não purificado), ocorre emissão maciça de SO2 e SO3 na atmosfera. Ao reagir com gotículas de vapor d'água nas nuvens, o trióxido de enxofre origina ácido sulfúrico: SO3(g) + H2O(l) -> H2SO4(aq). Por essa razão, o SO3 é corretamente enquadrado como:",
         ["Um óxido ácido (ou anidrido), capaz de gerar ácido ao reagir com a água.",
          "Um óxido básico que precipita bases insolúveis nas camadas atmosféricas.",
          "Um sal neutro hidratado que atua condensando aerossóis marinhos.",
          "Uma base fraca de Arrhenius rica em grupamentos hidroxila livres.",
          "Um óxido neutro inerte que não interage com a água em condições normais."],
         "A",
         "O SO3 é um óxido formado por ametal com elevado estado de oxidação que reage com água produzindo ácido, sendo classificado como óxido ácido."),

        # 26
        ("Por que a água da chuva que cai em áreas florestais completamente isoladas e intocadas pela atividade industrial humana apresenta pH natural ligeiramente ácido (em torno de 5,6) e não neutro (7,0)?",
         ["Devido à dissolução natural do dióxido de carbono (CO2) atmosférico nas gotas de chuva, formando ácido carbônico fraco (H2CO3).",
          "Em virtude da evaporação maciça de minerais pesados provenientes de rochas ígneas vulcânicas.",
          "Por causa da liberação espontânea de vapores de ácido clorídrico pelos estômatos das folhas vegetais.",
          "Pelo fato de os relâmpagos consumirem todo o oxigênio da troposfera e ionizarem a água.",
          "Porque a água da chuva pura perde todos os seus prótons no atrito aerodinâmico durante a queda."],
         "A",
         "O CO2 natural da atmosfera reage com a água formando ácido carbônico (CO2 + H2O <=> H2CO3), conferindo acidez natural leve (pH ~ 5,6)."),

        # 27
        ("Um técnico agrícola analisa uma amostra de solo de cerrado que apresenta pH = 4,8 e elevada concentração de íons alumínio tóxicos. Para neutralizar a acidez e viabilizar o plantio de soja, qual procedimento químico consagrado ele deve prescrever?",
         ["Aplicação de calcário moído contendo carbonato de cálcio (CaCO3) e óxido de cálcio (CaO), processo denominado calagem.",
          "Irrigação intensiva com solução aquosa de ácido muriático industrial para dissolver as impurezas.",
          "Pulverização maciça de sulfato de cobre anidro para abaixar ainda mais o índice hidrogeniônico.",
          "Dispersão de areia pura de quartzo silicoso para blindar fisicamente as raízes das plantas.",
          "Injeção subterrânea de gás dióxido de enxofre comprimido para acidificar os nutrientes minerais."],
         "A",
         "A calagem utiliza compostos de cálcio básicos/alcalinos (CaCO3 e CaO) para elevar o pH do solo ácido e neutralizar íons tóxicos."),

        # 28
        ("Ao ingerir uma suspensão medicinal de leite de magnésia contendo hidróxido de magnésio [Mg(OH)2] para aliviar a sensação de azia no estômago, ocorre uma reação química cujo sal resultante é:",
         ["Cloreto de magnésio (MgCl2), acompanhado pela formação de água.",
          "Sulfato de cálcio (CaSO4), com desprendimento imediato de vapores de enxofre.",
          "Carbonato de sódio (Na2CO3), que reduz a temperatura estomacal.",
          "Nitrato de potássio (KNO3), que acelera os movimentos peristálticos.",
          "Óxido ferroso (FeO), que sedimenta no fundo do trato gastrointestinal."],
         "A",
         "A neutralização entre Mg(OH)2 e o ácido estomacal HCl produz sal solúvel e água: Mg(OH)2 + 2 HCl -> MgCl2 + 2 H2O."),

        # 29
        ("Considere a reação: 2 H2O2(aq) -> 2 H2O(l) + O2(g), que ocorre espontaneamente de forma acelerada na presença de luz ou de catalisadores enzimáticos (como a catalase). Essa transformação é tipificada como:",
         ["Reação de decomposição (análise) fotoquímica ou catalítica.",
          "Reação de síntese inorgânica por absorção de radiação infravermelha.",
          "Reação de dupla troca com deslocamento de hidretos metálicos.",
          "Reação de neutralização ácido-base com formação de sal hidratado.",
          "Reação de oxidação em que nenhum átomo sofre redistribuição de elétrons."],
         "A",
         "O peróxido de hidrogênio (reagente único) fragmenta-se em água e gás oxigênio (múltiplos produtos), configurando decomposição."),

        # 30
        ("Em uma aula prática de laboratório, adiciona-se uma fita limpa de cobre metálico avermelhado a um béquer contendo solução incolor de nitrato de prata [AgNO3]. Pouco tempo depois, o líquido adquire tom azulado e cristais brilhantes de prata metálica [Ag] precipitam sobre a fita: Cu(s) + 2 AgNO3(aq) -> Cu(NO3)2(aq) + 2 Ag(s). Como se classifica essa reação?",
         ["Simples troca ou deslocamento, fundamentada na maior reatividade química do cobre frente à prata.",
          "Dupla troca endotérmica, resultante da saturação de precipitados de nitrato.",
          "Síntese inorgânica assistida por solvente orgânico polar.",
          "Decomposição fotoquímica dos cátions cúpricos em solução aquosa concentrada.",
          "Neutralização salina sem variação de números de oxidação atômica."],
         "A",
         "O cobre simples desloca a prata da substância composta originando nitrato de cobre(II) e prata metálica livre (simples troca)."),

        # 31
        ("O que ocorre com a concentração de íons hidrogênio [H+] em uma solução aquosa quando o seu valor de pH é elevado de 3 para 6 após a adição gradativa de uma base?",
         ["A concentração de íons H+ diminui 1.000 vezes em relação ao valor original.",
          "A concentração de íons H+ triplica em magnitude absoluta de soluto.",
          "A concentração de íons H+ aumenta exatamente 300 vezes no recipiente.",
          "A concentração de íons H+ permanece inalterada, modificando-se apenas a densidade.",
          "A concentração de íons H+ cai para zero absoluto, extinguindo qualquer molécula de água."],
         "A",
         "Subir o pH de 3 para 6 significa tornar a solução menos ácida. A diferença de 3 unidades logarítmicas reduz [H+] em 10^3 = 1.000 vezes."),

        # 32
        ("Qual das alternativas a seguir expressa a fórmula química correta do sal bicarbonato de sódio, amplamente utilizado na culinária como fermento e na medicina como antiácido?",
         ["NaHCO3.",
          "Na2SO4.",
          "NaNO3.",
          "CaCO3.",
          "NH4Cl."],
         "A",
         "NaHCO3 é a fórmula representativa do hidrogenocarbonato de sódio, comercialmente chamado de bicarbonato de sódio."),

        # 33
        ("Ao borbulhar dióxido de carbono [CO2] em uma solução límpida de água de cal [hidróxido de cálcio, Ca(OH)2], a mistura rapidamente fica esbranquiçada e turva. A equação química que traduz essa reação e o composto responsável pela turbidez são:",
         ["CO2(g) + Ca(OH)2(aq) -> CaCO3(s) + H2O(l), sendo o carbonato de cálcio o precipitado esbranquiçado insolúvel.",
          "CO2(g) + Ca(OH)2(aq) -> CaO(s) + H2CO3(aq), sendo a cal virgem o composto turvo gerado.",
          "CO2(g) + Ca(OH)2(aq) -> Ca(HCO3)2(aq), sendo um sal completamente solúvel que não forma sólidos.",
          "CO2(g) + Ca(OH)2(aq) -> CaCl2(aq) + O2(g), sendo o cloreto de cálcio o responsável pela cor leitosa.",
          "CO2(g) + Ca(OH)2(aq) -> CaH2(s) + CO(g), sendo o hidreto metálico o precipitado escuro."],
         "A",
         "A reação entre o óxido ácido CO2 e a base Ca(OH)2 gera carbonato de cálcio insolúvel (CaCO3), que precipita turvando a solução."),

        # 34
        ("Que característica química distingue a dissociação iônica de uma base metálica da ionização sofrida por um ácido molecular em meio aquoso?",
         ["A base já possui íons pré-formados em seu retículo cristalino que apenas se separam na água, enquanto o ácido é molecular e sofre quebra de ligações covalentes para originar íons novos.",
          "A base necessita de catalisadores metálicos para quebrar suas moléculas, enquanto o ácido se dissolve sem interagir com a água.",
          "A base perde todos os seus elétrons de valência para o solvente, ao passo que o ácido absorve nêutrons livres.",
          "A dissociação da base consome água líquida transformando-a em oxigênio, enquanto o ácido gera hidróxido de sódio.",
          "Ambos os processos são idênticos em nível molecular, sem qualquer diferença estrutural de ligação prévia."],
         "A",
         "Bases são compostos iônicos (seus íons pré-existem e sofrem dissociação), enquanto ácidos são moleculares (ligações covalentes sofrem ionização)."),

        # 35
        ("Uma solução aquosa de cloreto de amônio [NH4Cl], sal formado pela neutralização de ácido forte (HCl) com base fraca (NH4OH), quando testada com papel tornassol, exibe caráter ligeiramente ácido (pH < 7). Qual fenômeno explica esse comportamento?",
         ["Hidrólise salina do cátion amônio (NH4+), que reage com moléculas de água liberando íons H+ livres na solução.",
          "Precipitação espontânea de amônia gasosa tóxica que neutraliza os ânions cloreto.",
          "Evaporação acelerada das moléculas de solvente concentrando íons oxigênio no béquer.",
          "Decomposição radioativa natural dos núcleos de nitrogênio presentes na estrutura salina.",
          "Conversão forçada do sal em ácido sulfúrico concentrado por contato atmosférico."],
         "A",
         "O cátion NH4+ hidrolisa na água: NH4+ + H2O <=> NH3 + H3O+, liberando íons hidrônio e acidificando o meio."),

        # 36
        ("Por que a mistura de ácido clorídrico [HCl] com hidróxido de sódio [NaOH] em proporções estequiométricas rigorosas resulta em uma solução com pH estritamente igual a 7,0 a 25 °C?",
         ["Porque tanto o cátion Na+ quanto o ânion Cl- derivam de eletrólitos fortes e não sofrem hidrólise apreciável em água líquida.",
          "Porque os íons formam uma liga metálica insolúvel que blinda a passagem de elétrons.",
          "Porque a água gerada na reação consome todos os sais por combustão rápida.",
          "Porque a temperatura da reação sobe instantaneamente para o ponto de ebulição do soluto.",
          "Porque ocorre precipitação total dos dois elementos no formato de cristais de ouro falso."],
         "A",
         "O sal NaCl provém de base forte e ácido forte; seus íons não hidrolisam a água, mantendo o pH perfeitamente neutro (7,0 a 25 °C)."),

        # 37
        ("Na reação de dupla troca entre nitrato de chumbo(II) e iodeto de potássio: Pb(NO3)2(aq) + 2 KI(aq) -> PbI2(s) + 2 KNO3(aq), observa-se o surgimento de um precipitado amarelo vivo. Qual é o fator determinante para a ocorrência espontânea dessa reação em fase aquosa?",
         ["A formação de um produto insolúvel (precipitado PbI2) que desloca irreversivelmente o equilíbrio da transformação química.",
          "A liberação maciça de gás iodeto inflamável para a atmosfera do laboratório.",
          "O desprendimento de calor radioativo capaz de fundir o vidro do frasco reagente.",
          "A formação de uma substância volátil de odor adocicado que se dispersa no ar.",
          "O consumo integral de todas as moléculas de água líquida presentes no solvente."],
         "A",
         "Reações de dupla troca em meio aquoso ocorrem favoravelmente quando há formação de produto insolúvel (precipitado), gás ou eletrólito fraco."),

        # 38
        ("Qual dos compostos inorgânicos a seguir é classificado como um óxido básico típico, capaz de reagir vigorosamente com ácidos inorgânicos para formar sal e água?",
         ["Óxido de magnésio (MgO).",
          "Dióxido de carbono (CO2).",
          "Trióxido de enxofre (SO3).",
          "Pentóxido de difósforo (P2O5).",
          "Tetraóxido de dinitrogênio (N2O4)."],
         "A",
         "O óxido de magnésio (MgO) é formado por metal alcalinoterroso ligado ao oxigênio, caracterizando um óxido básico."),

        # 39
        ("Ao adicionar gotas de fenolftaleína em quatro tubos de ensaio contendo: (1) vinagre, (2) água sanitária diluída, (3) suco de limão e (4) água destilada neutra, em qual(is) tubo(s) haverá mudança de cor para a tonalidade rosa carmim?",
         ["Apenas no tubo 2, pois a água sanitária contém hipoclorito de sódio de caráter alcalino (pH > 8,2).",
          "Nos tubos 1 e 3, devido à presença exclusiva de ácidos carboxílicos e minerais.",
          "Apenas no tubo 4, por se tratar de substância purificada sem eletrólitos.",
          "Em todos os tubos igualmente, pois o indicador reage com qualquer solvente polar.",
          "Em nenhum dos tubos, pois a fenolftaleína só adquire cor na presença de metais nobres."],
         "A",
         "Apenas o tubo 2 (água sanitária) possui meio alcalino com pH > 8,2 suficiente para virar a fenolftaleína para rosa."),

        # 40
        ("Qual das fórmulas a seguir expressa a composição química do gesso comercial e mineral amplamente utilizado na confecção de molduras decorativas e na imobilização médica ortopédica de fraturas?",
         ["Sulfato de cálcio di-hidratado (CaSO4 . 2 H2O).",
          "Carbonato de sódio deca-hidratado (Na2CO3 . 10 H2O).",
          "Nitrato de potássio anidro (KNO3).",
          "Hidróxido de bário hexahidratado (Ba(OH)2 . 6 H2O).",
          "Cloreto de prata insolúvel (AgCl)."],
         "A",
         "O gesso mineral e ortopédico é quimicamente constituído pelo sal sulfato de cálcio hidratado (CaSO4 . 2 H2O).")
    ]

    questoes_dificeis = [
        # 41
        ("Em um laboratório de toxicologia, um analista precisa neutralizar completamente 500 mL de uma solução aquosa residual de ácido clorídrico [HCl] cuja concentração hidrogeniônica é de 0,1 mol/L (pH = 1,0). Ele dispõe de hidróxido de sódio sólido [NaOH] de pureza 100% (massa molar = 40 g/mol). Qual massa exata de NaOH deverá ser pesada e solubilizada para neutralizar integralmente essa solução, alcançando pH rigorosamente igual a 7,0 a 25 °C?",
         ["2,0 gramas de NaOH.",
          "4,0 gramas de NaOH.",
          "20,0 gramas de NaOH.",
          "0,4 gramas de NaOH.",
          "8,0 gramas de NaOH."],
         "A",
         "Determinar a quantidade em mols de íons H+ presentes na solução ácida: como n = C * V, temos n(H+) = 0,1 mol/L * 0,500 L = 0,05 mol de HCl.",
         "Aplicar a estequiometria da reação de neutralização total HCl + NaOH -> NaCl + H2O: a proporção molar é de 1:1, exigindo 0,05 mol de NaOH. A massa correspondente é m = n * MM = 0,05 mol * 40 g/mol = 2,0 g de NaOH."),

        # 42
        ("Um estudante misturou 200 mL de uma solução aquosa de ácido nítrico [HNO3] com concentração 0,05 mol/L com 300 mL de uma solução aquosa de hidróxido de potássio [KOH] de concentração 0,05 mol/L. Considerando os volumes aditivos e a temperatura fixa em 25 °C, qual será o caráter químico e o valor do pH da solução final resultante?",
         ["Solução básica (alcalina), apresentando pH = 12,0.",
          "Solução perfeitamente neutra, com pH = 7,0.",
          "Solução ácida moderada, exibindo pH = 2,0.",
          "Solução fortemente ácida, apresentando pH = 1,0.",
          "Solução anfótera instável, oscilando em pH = 9,5."],
         "A",
         "Calcular o número de mols de ácido e de base misturados: n(HNO3) = 0,05 mol/L * 0,200 L = 0,010 mol de H+; n(KOH) = 0,05 mol/L * 0,300 L = 0,015 mol de OH-.",
         "Identificar o excesso de reagente e o volume final: a reação 1:1 consome 0,010 mol de cada espécie, restando um excesso de 0,015 - 0,010 = 0,005 mol de íons OH- em um volume final de 0,500 L. A concentração de hidroxila é [OH-] = 0,005 mol / 0,500 L = 0,010 mol/L = 10^-2 mol/L, o que resulta em pOH = 2 e pH = 14 - 2 = 12,0 (solução básica)."),

        # 43
        ("Esculturas históricas renascentistas talhadas em mármore puro [carbonato de cálcio, CaCO3] situadas a céu aberto em centros urbanos industrializados sofrem severo desgaste erosivo decorrente do contato contínuo com a chuva ácida contendo ácido sulfúrico [H2SO4]. A equação química balanceada que representa essa reação e a explicação termodinâmica para a degradação acelerada do monumento são:",
         ["CaCO3(s) + H2SO4(aq) -> CaSO4(s) + H2O(l) + CO2(g), na qual o ácido forte desloca o ácido fraco gerando efervescência de gás carbônico e sulfato de cálcio poroso e quebradiço.",
          "CaCO3(s) + H2SO4(aq) -> Ca(OH)2(s) + SO3(g) + C(s), na qual ocorre queima do carbono mineral gerando fuligem escura aderente.",
          "CaCO3(s) + H2SO4(aq) -> CaH2(s) + SO2(g) + 2 O2(g), provocando fusão do bloco calcário por desprendimento de chama.",
          "CaCO3(s) + H2SO4(aq) -> CaS(s) + 3 H2O(l) + CO(g), na qual há redução completa do enxofre a sulfeto metálico inflamável.",
          "CaCO3(s) + H2SO4(aq) -> Ca(HCO3)2(aq) + SO2(g), que solidifica o mármore aumentando indefinidamente sua massa rochosa."],
         "A",
         "Analisar a interação entre um carbonato insolúvel e um ácido inorgânico forte: o ácido sulfúrico reage com o carbonato de cálcio formando sulfato de cálcio, água líquida e desprendimento de gás dióxido de carbono.",
         "Avaliar o impacto estrutural no mármore: a liberação contínua de bolhas de CO2(g) aliada à conversão da matriz rígida de calcário em gesso friável e mais solúvel (CaSO4) esfarela a rocha, corroendo detalhes artísticos de monumentos históricos."),

        # 44
        ("Considere uma alíquota de 100 mL de vinagre contendo 6,0 g de ácido acético (CH3COOH, massa molar = 60 g/mol). Sabendo que o ácido acético é um monoácido fraco cujo grau de ionização na referida diluição é de apenas 1% (alfa = 0,01) a 25 °C, qual é a concentração efetiva de íons hidrogênio [H+] em mol/L e o pH resultante dessa solução de vinagre?",
         ["[H+] = 0,01 mol/L, correspondendo a um pH = 2,0.",
          "[H+] = 1,0 mol/L, correspondendo a um pH = 0,0.",
          "[H+] = 0,1 mol/L, correspondendo a um pH = 1,0.",
          "[H+] = 0,001 mol/L, correspondendo a um pH = 3,0.",
          "[H+] = 0,0001 mol/L, correspondendo a um pH = 4,0."],
         "A",
         "Calcular a molaridade analítica do ácido acético no vinagre: n(ácido) = 6,0 g / 60 g/mol = 0,10 mol. Em 100 mL (0,100 L), a concentração molar é C = 0,10 mol / 0,100 L = 1,0 mol/L.",
         "Determinar a concentração de íons H+ livres aplicando o grau de ionização: [H+] = alfa * C = 0,01 * 1,0 mol/L = 10^-2 mol/L (0,01 mol/L). Como pH = -log10[H+], temos pH = -log10(10^-2) = 2,0."),

        # 45
        ("Em um teste cego de identificação inorgânica, um perito forense recebe quatro frascos transparentes rotulados apenas com as letras W, X, Y e Z contendo soluções aquosas incolores a 25 °C: hidróxido de sódio [NaOH], ácido clorídrico [HCl], cloreto de sódio [NaCl] e bicarbonato de sódio [NaHCO3]. Ao adicionar fita de pH universal e realizar borbulhamento em água de cal, ele registrou: (W) pH = 7,0 sem liberação de gás; (X) pH = 1,5 com forte efervescência ao contato com carbonatos; (Y) pH = 13,0; e (Z) pH = 8,5 com liberação de CO2 ao reagir com ácido. Qual é a correta identidade dos frascos?",
         ["W = NaCl; X = HCl; Y = NaOH; Z = NaHCO3.",
          "W = NaOH; X = NaCl; Y = HCl; Z = NaHCO3.",
          "W = NaHCO3; X = NaOH; Y = NaCl; Z = HCl.",
          "W = HCl; X = NaHCO3; Y = NaOH; Z = NaCl.",
          "W = NaCl; X = NaOH; Y = HCl; Z = NaHCO3."],
         "A",
         "Analisar as propriedades de acidez e neutralidade dos quatro compostos: NaCl provém de ácido forte e base forte gerando pH rigorosamente neutro (pH = 7,0, identificando W). O HCl é ácido inorgânico forte (pH = 1,5, que ataca carbonatos liberando CO2, identificando X).",
         "Distinguir as duas soluções alcalinas restantes: o hidróxido de sódio é uma base forte altamente dissociada (pH = 13,0, identificando Y), enquanto o bicarbonato de sódio é um sal de hidrólise básica fraca com ânion carbonato ativo (pH = 8,5 e efervescência ao receber ácido, identificando Z). Portanto, a sequência correta é W = NaCl, X = HCl, Y = NaOH, Z = NaHCO3."),

        # 46
        ("O processo industrial Haber-Bosch sintetiza gás amônia através da equação termoquímica: N2(g) + 3 H2(g) -> 2 NH3(g). Ao ser dissolvida em água líquida para fabricação de amoníaco de limpeza doméstica, a amônia reage gerando a espécie hidróxido de amônio [NH4OH], caracterizada por sofrer dissociação com liberação de íons hidroxila. Como se classificam estruturalmente as duas transformações descritas, respectivamente?",
         ["A primeira é uma reação de síntese direta entre substâncias simples, e a segunda é uma hidratação que produz uma base fraca e volátil de Arrhenius.",
          "Ambas são reações de dupla troca inorgânica envolvendo sais precipitados de metais pesados.",
          "A primeira é uma reação de decomposição endotérmica e a segunda é uma oxidação que forma óxido ácido insolúvel.",
          "A primeira é um deslocamento simples de halogênios e a segunda é uma polimerização catalítica de álcoois.",
          "Ambas são reações nucleares de fissão induzida por nêutrons lentos."],
         "A",
         "Examinar os reagentes e produtos da formação da amônia: duas substâncias simples moleculares (gás nitrogênio e gás hidrogênio) combinam-se formando um único produto mais complexo (NH3), definindo uma reação clássica de síntese ou adição.",
         "Examinar a dissolução e equilíbrio da amônia em água: NH3 + H2O <=> NH4+ + OH-, originando o hidróxido de amônio, uma base de Arrhenius molecular, fraca e instável que atua como agente desengordurante na limpeza doméstica."),

        # 47
        ("Uma indústria farmacêutica descarregou acidentalmente 1.000 litros de efluente contendo ácido sulfúrico [H2SO4] com concentração molar 0,05 mol/L em um tanque de contenção. Para evitar autuação ambiental, os engenheiros precisam neutralizar todo o ácido adicionando cal hidratada sólida [hidróxido de cálcio, Ca(OH)2, pureza 100%, massa molar = 74 g/mol] até neutralização completa. Qual a massa mínima necessária de Ca(OH)2?",
         ["3,70 quilogramas de Ca(OH)2.",
          "7,40 quilogramas de Ca(OH)2.",
          "1,85 quilogramas de Ca(OH)2.",
          "37,0 quilogramas de Ca(OH)2.",
          "0,74 quilogramas de Ca(OH)2."],
         "A",
         "Calcular a quantidade em mols de ácido sulfúrico no tanque: n(H2SO4) = C * V = 0,05 mol/L * 1.000 L = 50 mols de H2SO4. Como o H2SO4 é diprótico, 50 mols de ácido fornecem 100 mols de íons H+.",
         "Estabelecer a estequiometria com o hidróxido de cálcio: Ca(OH)2 também é uma dibase (libera 2 íons OH- por unidade). A equação de neutralização é H2SO4 + Ca(OH)2 -> CaSO4 + 2 H2O (proporção 1:1). Logo, são necessários exatamente 50 mols de Ca(OH)2. A massa requerida é m = 50 mol * 74 g/mol = 3.700 g = 3,70 kg."),

        # 48
        ("A queima de carvão mineral pulverizado em usinas termoelétricas libera dióxido de carbono [CO2] e trióxido de enxofre [SO3]. Para remover esses gases ácidos antes do lançamento pelas chaminés, as indústrias utilizam lavadores de gases contendo leite de cal [suspensão aquosa de Ca(OH)2]. As equações químicas que traduzem a retenção desses poluentes por precipitação são:",
         ["CO2(g) + Ca(OH)2(aq) -> CaCO3(s) + H2O(l) e SO3(g) + Ca(OH)2(aq) -> CaSO4(s) + H2O(l).",
          "CO2(g) + Ca(OH)2(aq) -> CaO(s) + H2CO3(aq) e SO3(g) + Ca(OH)2(aq) -> CaS(s) + 2 O2(g).",
          "CO2(g) + Ca(OH)2(aq) -> Ca(HCO3)2(aq) e SO3(g) + Ca(OH)2(aq) -> CaSO3(g) + H2(g).",
          "CO2(g) + Ca(OH)2(aq) -> CaCl2(aq) + O2(g) e SO3(g) + Ca(OH)2(aq) -> Ca(NO3)2(aq) + H2O(l).",
          "CO2(g) + Ca(OH)2(aq) -> CaH2(s) + CO(g) e SO3(g) + Ca(OH)2(aq) -> CaO(s) + SO2(g)."],
         "A",
         "Identificar a natureza dos reagentes gasosos e da suspensão básica: tanto CO2 quanto SO3 são óxidos ácidos que reagem com bases de Arrhenius de acordo com a reação geral óxido ácido + base -> sal + água.",
         "Escrever os produtos precipitados insolúveis: o CO2 reage com o Ca(OH)2 formando carbonato de cálcio sólido (CaCO3) e água. O SO3 reage com o Ca(OH)2 produzindo sulfato de cálcio sólido (CaSO4, gesso) e água, imobilizando o enxofre e o carbono na forma de tortas minerais retidas nos filtros da usina."),

        # 49
        ("A acidificação dos oceanos é uma grave consequência ambiental do aumento antropogênico do CO2 na atmosfera terrestre. Ao dissolver-se na água do mar, o CO2 desencadeia equilíbrios químicos sucessivos que reduzem a disponibilidade de íons carbonato [CO3^(2-)], comprometendo a síntese de conchas e esqueletos de corais constituídos de CaCO3. As reações encadeadas fundamentais que explicam esse fenômeno são:",
         ["CO2 + H2O <=> H2CO3 <=> H+ + HCO3-; os íons H+ liberados reagem com os íons CO3^(2-) livres formando HCO3-, reduzindo a saturação mineral de carbonato de cálcio.",
          "CO2 + H2O <=> CH4 + O2; o metano formado consome oxigênio e sufoca as colônias de corais marinhos.",
          "CO2 + H2O <=> H2SO4; o ácido sulfúrico precipita o cloreto de sódio em rochas marinhas gigantescas.",
          "CO2 + H2O <=> NaOH + HCl; a formação de soda cáustica eleva o pH marinho para valores tóxicos próximos de 14.",
          "CO2 + H2O <=> CaCO3; o dióxido de carbono transforma diretamente a água pura em blocos compactos de gesso fóssil."],
         "A",
         "Acompanhar as etapas de ionização do ácido carbônico nos oceanos: o CO2 gasoso reage com a água formando H2CO3, que se dissocia liberando prótons H+ e íons bicarbonato (HCO3-).",
         "Explicar a escassez de carbonato para calcificação biológica: o excesso de íons H+ protona os ânions carbonato dissolvidos (H+ + CO3^(2-) <=> HCO3-), diminuindo drasticamente a concentração de CO3^(2-) livre necessária para que corais, moluscos e plâncton sintetizem suas carapaças de CaCO3."),

        # 50
        ("Em um experimento de termoquímica inorgânica, um estudante adiciona 10,0 g de cloreto de amônio sólido [NH4Cl] a 100 mL de água destilada a 25 °C em um calorímetro. Ao dissolver o sal com agitação, ele observa que a temperatura do sistema cai imediatamente para 18 °C. Qual é a classificação termodinâmica dessa dissolução e que tipo de sal é o cloreto de amônio quanto à sua origem ácido-base?",
         ["Processo endotérmico (absorve calor do meio), sendo o NH4Cl um sal originado da neutralização de ácido forte (HCl) com base fraca (NH4OH).",
          "Processo exotérmico (libera calor para o ambiente), sendo o NH4Cl um sal neutro derivado de base forte com ácido fraco.",
          "Reação nuclear espontânea, sendo o NH4Cl um óxido básico formado por fusão atômica.",
          "Processo adiabático sem variação de entalpia, sendo o NH4Cl uma base metálica altamente corrosiva.",
          "Reação fotoquímica irreversível que decompõe a água em vapor superaquecido."],
         "A",
         "Interpretar a queda de temperatura registrada pelo termômetro: uma redução térmica no calorímetro (de 25 °C para 18 °C) indica que a dissociação/solvatação dos íons absorveu calor do solvente vizinho, constituindo um processo endotérmico.",
         "Identificar a origem do sal inorgânico: o cloreto de amônio (NH4Cl) provém da combinação entre o ácido clorídrico (HCl, ácido forte) e o hidróxido de amônio (NH4OH, base fraca), gerando em solução aquosa um meio ligeiramente ácido por hidrólise do cátion amônio."),

        # 51
        ("Durante uma aula experimental de eletroquímica e ligações químicas, um professor testa a condutividade elétrica de três sistemas líquidos utilizando um circuito com lâmpada: (I) Água destilada pura; (II) Cloreto de sódio sólido seco fundido a alta temperatura; (III) Ácido clorídrico molecular puro gasoso dissolvido em água líquida. Em quais sistemas a lâmpada acenderá com brilho intenso?",
         ["Apenas nos sistemas II e III, pela existência efetiva de íons livres com mobilidade de carga elétrica.",
          "Apenas no sistema I, pois a água destilada pura conduz corrente por fluxo de nêutrons.",
          "Exclusivamente no sistema II, já que os ácidos moleculares jamais conduzem eletricidade em solvente aquoso.",
          "Nos três sistemas de forma idêntica, pois qualquer substância líquida conduz eletricidade livremente.",
          "Em nenhum dos sistemas, já que a condução elétrica requer obrigatoriamente fios de cobre metálico contínuos."],
         "A",
         "Examinar a disponibilidade de portadores de carga livre em cada meio: a água destilada pura (I) é uma substância molecular que apresenta autoionização extremamente diminuta ([H+] = [OH-] = 10^-7 mol/L), insuficiente para acender a lâmpada.",
         "Analisar os sistemas condutores II e III: o NaCl fundido (II) possui íons Na+ e Cl- em estado de livre mobilidade após quebra do retículo cristalino pelo calor. O HCl em água (III) sofre ionização completa liberando H+ e Cl- hidratados. Ambos contêm abundância de íons livres, conduzindo corrente e acendendo a lâmpada intensamente."),

        # 52
        ("Para desentupir um tubo de ensaio contendo incrustações insolúveis de hidróxido de ferro(III) [Fe(OH)3, precipitado ferruginoso avermelhado], um laboratorista decide adicionar uma solução aquosa concentrada de ácido clorídrico [HCl]. A equação balanceada da reação e a justificativa para a dissolução do sólido são:",
         ["Fe(OH)3(s) + 3 HCl(aq) -> FeCl3(aq) + 3 H2O(l); a reação de neutralização converte a base insolúvel no sal cloreto de ferro(III), que é altamente solúvel em água.",
          "Fe(OH)3(s) + HCl(aq) -> FeH3(s) + Cl2(g) + H2O(l); o hidreto gerado sublima limpando o vidro.",
          "Fe(OH)3(s) + 2 HCl(aq) -> FeO(s) + 2 Cl-(aq) + H2(g); o óxido precipita no fundo do tubo sem reagir.",
          "Fe(OH)3(s) + 3 HCl(aq) -> Fe(s) + 3 HClO(aq); o ferro elementar sedimenta na forma de pó metálico magnético.",
          "Fe(OH)3(s) + HCl(aq) -> Fe(OH)2Cl(s) + H2O(l); forma um sal básico ainda mais aderente às paredes."],
         "A",
         "Escrever a estequiometria entre a base de ferro e o ácido clorídrico: o hidróxido de ferro(III) reage com três equivalentes de ácido clorídrico: Fe(OH)3 + 3 HCl -> FeCl3 + 3 H2O.",
         "Compreender a mudança de solubilidade envolvida: a base insolúvel (precipitado) é neutralizada gerando cloreto de ferro(III) [FeCl3], um sal iônico muito solúvel em água líquida que passa inteiramente para a fase aquosa límpida, desobstruindo o frasco."),

        # 53
        ("Ao realizar a eletrólise ígnea do cloreto de sódio [NaCl fundido a seco sem água a aproximadamente 800 °C], obtém-se sódio metálico [Na(s)] no cátodo e gás cloro tóxico [Cl2(g)] no ânodo: 2 NaCl(l) -> 2 Na(s) + Cl2(g). Como se enquadra essa transformação quanto à classificação inorgânica e ao consumo de energia externa?",
         ["Reação de decomposição (análise) eletrolítica, que necessita obrigatoriamente de fornecimento contínuo de energia elétrica externa para ocorrer.",
          "Reação de síntese exotérmica que liberta energia calorífica de forma totalmente espontânea.",
          "Reação de simples troca fotocatalisada que ocorre na escuridão sem consumo de corrente.",
          "Reação de dupla troca salina onde não há transferência de elétrons entre os átomos.",
          "Reação de combustão espontânea assistida por catalisador orgânico insolúvel."],
         "A",
         "Analisar o reagente e os produtos gerados: uma única substância reagente (NaCl) é decomposta em duas substâncias simples mais fundamentais (Na metálico e Cl2 gasoso), enquadrando-se como reação de decomposição ou análise.",
         "Determinar a natureza energética do processo: por ser um processo não espontâneo (eletrólise), demanda imposição de uma diferença de potencial elétrico externo com fluxo forçado de elétrons, caracterizando eletrólise ígnea."),

        # 54
        ("O tampão bicarbonato/ácido carbônico no sangue humano opera na faixa fisiológica rigorosa de pH entre 7,35 e 7,45. Se um indivíduo entrar em quadro de hiperventilação pulmonar decorrente de crise de ansiedade, exalando excessivamente dióxido de carbono [CO2], o que ocorrerá com o equilíbrio químico sanguíneo (CO2 + H2O <=> H2CO3 <=> H+ + HCO3-) e qual distúrbio metabólico será instalado?",
         ["O equilíbrio desloca-se para a esquerda para repor o CO2 perdido, consumindo íons H+ e elevando o pH sanguíneo acima de 7,45, caracterizando uma Alcalose Respiratória.",
          "O equilíbrio desloca-se para a direita acumulando íons H+, reduzindo o pH abaixo de 7,0 e instalando uma Acidose Metabólica crônica.",
          "O equilíbrio permanece totalmente inerte, pois gases atmosféricos não se dissolvem no plasma sanguíneo de mamíferos.",
          "O ácido carbônico precipita imediatamente na forma de cristais de diamante que obstruem os capilares alveolares.",
          "A concentração de oxigênio no sangue cai a zero instantaneamente por combustão espontânea das hemácias."],
         "A",
         "Aplicar o Princípio de Le Chatelier à remoção do reagente gasoso: a hiperventilação reduz bruscamente a pressão parcial de CO2 dissolvido nos capilares pulmonares, forçando o deslocamento do sistema em equilíbrio para o lado esquerdo (CO2 + H2O).",
         "Avaliar o impacto na acidez e na saúde do indivíduo: ao deslocar para a esquerda, íons H+ e HCO3- combinam-se formando H2CO3 que se converte em CO2 e água. A perda de íons H+ livres diminui a acidez do sangue, elevando o pH acima do limiar fisiológico de 7,45 e deflagrando o quadro clínico de Alcalose Respiratória."),

        # 55
        ("Uma indústria siderúrgica remove impurezas de sílica [dióxido de silício, SiO2, um óxido com características ácidas] presentes no minério de ferro nos altos-fornos adicionando calcário [CaCO3]. No interior do forno em temperaturas superiores a 900 °C, o CaCO3 decompõe-se em cal virgem [CaO, óxido básico] e CO2. Em seguida, a cal reage com a sílica fundida formando a escória silicatada líquida [CaSiO3]. As duas reações inorgânicas sucessivas são classificadas como:",
         ["Primeira: decomposição térmica (calcinação); Segunda: síntese (ou adição) inorgânica entre óxido básico e óxido ácido.",
          "Primeira: simples troca eletrolítica; Segunda: dupla troca com combustão gasosa.",
          "Ambas são reações de neutralização aquosa em meio diluído de solventes polares.",
          "Primeira: síntese direta; Segunda: análise fotoquímica acelerada por radiação gama.",
          "Ambas são precipitações hidrotérmicas irreversíveis sem qualquer variação entálpica."],
         "A",
         "Analisar a primeira etapa: CaCO3(s) -> CaO(s) + CO2(g). Uma única substância decompõe-se pelo calor em duas espécies mais simples, configurando decomposição térmica ou pirólise (calcinação).",
         "Analisar a segunda etapa: CaO(s) + SiO2(s) -> CaSiO3(l). O óxido básico (CaO) combina-se diretamente com o óxido ácido (SiO2) para produzir um único sal silicatado (CaSiO3, a escória líquida sobrenadante), caracterizando uma reação de síntese ou adição inorgânica."),

        # 56
        ("Em um laboratório, dispõe-se de quatro sais sólidos: cloreto de sódio [NaCl], acetato de sódio [CH3COONa], cloreto de amônio [NH4Cl] e carbonato de cálcio [CaCO3]. Ao adicionar volumes iguais desses sais separadamente a béqueres com água destilada neutra a 25 °C e medir os respectivos pHs das soluções sobrenadantes, um aluno registrou valores iguais a 7,0; 8,8; 5,1 e 9,2. Qual é a correlação exata entre os sais e os valores de pH observados?",
         ["NaCl (7,0); NH4Cl (5,1); CH3COONa (8,8); CaCO3 (9,2).",
          "NaCl (5,1); NH4Cl (7,0); CH3COONa (9,2); CaCO3 (8,8).",
          "NaCl (9,2); NH4Cl (8,8); CH3COONa (5,1); CaCO3 (7,0).",
          "NaCl (7,0); NH4Cl (9,2); CH3COONa (5,1); CaCO3 (8,8).",
          "NaCl (8,8); NH4Cl (5,1); CH3COONa (7,0); CaCO3 (9,2)."],
         "A",
         "Analisar a hidrólise de cada sal individual: o NaCl não sofre hidrólise (sal neutro, pH = 7,0). O NH4Cl provém de ácido forte (HCl) e base fraca (NH4OH), cujo cátion amônio hidrolisa acidificando a solução (pH = 5,1).",
         "Avaliar os sais de caráter alcalino: o CH3COONa deriva de ácido acético fraco e base forte NaOH, hidrolisando o acetato e gerando meio básico (pH = 8,8). O CaCO3 é sal de ácido carbônico muito fraco e base Ca(OH)2 moderadamente forte, gerando solução sobrenadante alcalina com pH = 9,2. Assim, a ordem correta é NaCl (7,0), NH4Cl (5,1), CH3COONa (8,8) e CaCO3 (9,2)."),

        # 57
        ("Considere as seguintes afirmações sobre a condutividade e classificação inorgânica: (1) O gás clorídrico [HCl gasoso puro e anidro] liquefeito a baixíssima temperatura conduz eletricidade livremente por conter íons metálicos; (2) O hidróxido de potássio [KOH] é uma base forte solúvel que dissocia integralmente seus íons em água; (3) O monóxido de carbono [CO] e o monóxido de nitrogênio [NO] são óxidos neutros que não reagem tipicamente com água, ácidos ou bases. Quais afirmações são cientificamente verdadeiras?",
         ["Apenas as afirmações 2 e 3 são verdadeiras.",
          "Apenas as afirmações 1 e 2 são verdadeiras.",
          "Apenas as afirmações 1 e 3 são verdadeiras.",
          "Todas as afirmações (1, 2 e 3) são absolutamente verdadeiras.",
          "Nenhuma das três afirmações é cientificamente aceita."],
         "A",
         "Avaliar a afirmação 1: o HCl é uma substância exclusivamente molecular com ligações covalentes polares. Em sua forma pura e anidra (mesmo liquefeito), não possui íons livres e não conduz eletricidade; a ionização só se manifesta em solventes aquosos polares. Logo, a afirmativa 1 é falsa.",
         "Avaliar as afirmações 2 e 3: o KOH é hidróxido de metal alcalino, altamente solúvel e de dissociação total, sendo base forte (2 verdadeira). Os óxidos CO, NO e N2O são óxidos neutros clássicos que não reagem com água para formar ácidos nem com bases para formar sais (3 verdadeira). Portanto, apenas as assertivas 2 e 3 são verdadeiras."),

        # 58
        ("Um técnico químico realiza a precipitação seletiva de cátions de prata em uma solução de 250 mL contendo AgNO3 0,02 mol/L. Para garantir a precipitação quantitativa de todo o cloreto de prata [AgCl(s), Kps extremamente baixo], ele adiciona lentamente solução de cloreto de cálcio [CaCl2] de concentração 0,01 mol/L. Qual volume mínimo da solução de CaCl2 deverá ser despejado para alcançar a estequiometria exata de equivalência iônica?",
         ["250 mL de solução de CaCl2.",
          "500 mL de solução de CaCl2.",
          "125 mL de solução de CaCl2.",
          "1.000 mL de solução de CaCl2.",
          "50 mL de solução de CaCl2."],
         "A",
         "Calcular a quantidade em mols de cátions Ag+ na solução inicial: n(Ag+) = C * V = 0,02 mol/L * 0,250 L = 0,005 mol de Ag+.",
         "Estabelecer a demanda por ânions cloreto e calcular o volume da fonte CaCl2: a precipitação segue a equação Ag+ + Cl- -> AgCl(s), exigindo 0,005 mol de Cl-. Cada mol de CaCl2 fornece 2 mols de Cl- (concentração de cloreto = 2 * 0,01 = 0,02 mol/L). O volume necessário é V = n / C(Cl-) = 0,005 mol / 0,02 mol/L = 0,250 L = 250 mL."),

        # 59
        ("A ferrugem que corrói estruturas de ferro expostas ao ar úmido é formada primordialmente por óxido de ferro(III) hidratado [Fe2O3 . x H2O]. Em ambientes marinhos litorâneos com maresia rica em gotículas de aerossóis de cloreto de sódio [NaCl], a velocidade da corrosão do ferro é multiplicada por muitas vezes. Qual é o papel físico-químico do sal marinho nesse processo inorgânico degradante?",
         ["O cloreto de sódio dissolvido na fina película de umidade superficial atua como eletrólito forte, aumentando enormemente a condutividade iônica do meio e acelerando a transferência redox de elétrons.",
          "O íon sódio reage com o oxigênio atmosférico gerando chamas espontâneas que fundem a barra de ferro.",
          "O sal transforma o ferro metálico em um polímero elástico impermeável a gases.",
          "O cloreto dissocia o núcleo atômico do ferro transformando-o em chumbo esponjoso.",
          "A presença de sal impede a condensação de água, tornando o ar seco e corrosivo."],
         "A",
         "Analisar o mecanismo eletroquímico da corrosão de metais ferrosos: a oxidação do ferro (Fe -> Fe2+ + 2 e-) e a redução concomitante do oxigênio requerem transporte contínuo de cargas elétricas através da película líquida condensada sobre a superfície do metal.",
         "Identificar a função aceleradora do NaCl: a água pura é péssima condutora de eletricidade; no entanto, ao dissolver o sal marinho (NaCl), a água adquire enorme concentração de íons livres (Na+ e Cl-), diminuindo drasticamente a resistência ôhmica da célula eletroquímica e disparando a taxa de oxidação e formação de ferrugem."),

        # 60
        ("Deseja-se preparar uma solução tampão ácido acético/acetato de sódio em que a concentração molar de ácido acético [CH3COOH, Ka = 1,8 x 10^-5] seja exatamente igual à concentração molar do sal acetato de sódio [CH3COONa]. Aplicando a equação de Henderson-Hasselbalch [pH = pKa + log([Sal] / [Ácido])], qual será o pH exato dessa solução tampão (dado: log(1,8) = 0,26)?",
         ["pH = 4,74.",
          "pH = 7,00.",
          "pH = 5,00.",
          "pH = 3,26.",
          "pH = 8,74."],
         "A",
         "Calcular o valor de pKa do ácido acético: pKa = -log10(Ka) = -log10(1,8 x 10^-5) = -(log10(1,8) + log10(10^-5)) = -(0,26 - 5) = 5 - 0,26 = 4,74.",
         "Aplicar a condição de equimolaridade na equação de Henderson-Hasselbalch: como [Sal] = [Ácido], a razão [Sal]/[Ácido] = 1, e log10(1) = 0. Dessa forma, pH = pKa + 0 = 4,74. O sistema funciona como um tampão eficiente mantendo a acidez estável nessa faixa.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Funções inorgânicas e reações químicas"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI05"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-05-funcoes-inorganicas-reacoes-quimicas/ebooks/ef09ci05.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "funções inorgânicas"')
    linhas.append('  - "ácidos e bases de Arrhenius"')
    linhas.append('  - "sais e óxidos"')
    linhas.append('  - "escala de pH"')
    linhas.append('  - "reações químicas"')
    linhas.append('  - "neutralização"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018."')
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "BROWN, Theodore L. et al. Química: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016."')
    linhas.append('  - "KOTZ, John C.; TREICHEL, Paul M.; TOWNSEND, John R. Química Geral e Reações Químicas. 9. ed. São Paulo: Cengage Learning, 2015. v. 1."')
    linhas.append('  - "RUSSELL, John B. Química Geral. 2. ed. São Paulo: Makron Books, 1994. v. 1."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Funções Inorgânicas e Reações Químicas\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI05 | dificuldade: basico | objeto: Funções inorgânicas e reações químicas -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # INTERMEDIÁRIAS 21 a 40
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enun, alts, gab, exp) in enumerate(questoes_intermediarias, 21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI05 | dificuldade: intermediario | objeto: Funções inorgânicas e reações químicas -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # DIFÍCEIS 41 a 60
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enun, alts, gab, et1, et2) in enumerate(questoes_dificeis, 41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI05 | dificuldade: dificil | objeto: Funções inorgânicas e reações químicas -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}\n")

    linhas.append("## Referências\n")
    linhas.append("- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- BROWN, Theodore L. et al. **Química: A Ciência Central**. 13. ed. São Paulo: Pearson Education do Brasil, 2016.")
    linhas.append("- KOTZ, John C.; TREICHEL, Paul M.; TOWNSEND, John R. **Química Geral e Reações Químicas**. 9. ed. São Paulo: Cengage Learning, 2015. v. 1.")
    linhas.append("- RUSSELL, John B. **Química Geral**. 2. ed. São Paulo: Makron Books, 1994. v. 1.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso!")

if __name__ == "__main__":
    main()
