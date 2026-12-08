# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 13
Objeto de Conhecimento: Biotecnologia e bioética
Habilidade BNCC: EF09CI13
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Na engenharia genética clássica, como são denominadas as enzimas bacterianas especializadas que atuam como 'tesouras moleculares', cortando a dupla hélice de DNA em sequências palindrômicas específicas?",
         ["Enzimas de restrição (endonucleases de restrição).",
          "DNA Polimerases de elongação.",
          "Amilases salivares digestivas.",
          "Lipases pancreáticas ativas.",
          "Topoisomerases de condensação mitótica."],
         "A",
         "Enzimas de restrição cortam o DNA em sítios de reconhecimento específicos, gerando fragmentos utilizáveis na clonagem molecular."),

        # 2
        ("Qual enzima molecular atua como uma 'cola química', unindo covalentemente fragmentos de DNA de origens biológicas diferentes através da reconstituição das ligações fosfodiéster?",
         ["DNA Ligase.",
          "RNA Polimerase II.",
          "Helicase citoplasmática.",
          "Protease ácida.",
          "Ribonuclease viral."],
         "A",
         "A DNA Ligase sela os cortes na cadeia fosfato-açúcar do DNA, unindo fragmentos complementares na tecnologia do DNA recombinante."),

        # 3
        ("O que são os plasmídeos bacterianos frequentemente utilizados pela biotecnologia como vetores de clonagem de genes exógenos?",
         ["Pequenas moléculas circulares acessórias de DNA bacteriano extracromossômico capazes de replicação autônoma.",
          "Grandes proteínas insolúveis que compõem a parede celular das bactérias gram-positivas.",
          "Cílios microscópicos utilizados exclusivamente para natação em ambientes alcalinos.",
          "Vesículas lipídicas que armazenam glicogênio no interior do retículo rugoso.",
          "Toxinas inorgânicas sintetizadas por fungos unicelulares em decomposição."],
         "A",
         "Plasmídeos são anéis de DNA acessório presentes em bactérias, ideais para receber genes estranhos e atuar como vetores genéticos."),

        # 4
        ("Qual é a distinção conceitual científica rigorosa entre um Organismo Geneticamente Modificado (OGM) e um Transgênico?",
         ["Todo transgênico é um OGM que recebeu genes funcionais de outra espécie diferente; nem todo OGM é transgênico, pois o OGM pode apenas ter tido genes próprios silenciados ou alterados sem inserção de DNA de outra espécie.",
          "Transgênicos são exclusivamente bactérias e OGMs são exclusivamente plantas agrícolas.",
          "OGMs ocorrem espontaneamente na natureza sem interferência humana e transgênicos são criados em estufas.",
          "Transgênicos são organismos que não possuem DNA em suas células somáticas.",
          "Não há nenhuma diferença, sendo termos exatamente idênticos em toda a biologia molecular."],
         "A",
         "Transgênico é uma classe específica de OGM que incorporou genes exógenos de uma espécie biológica distinta."),

        # 5
        ("Como as bactérias geneticamente modificadas produzem em larga escala o hormônio insulina humana idêntico para o tratamento de pessoas com diabetes mellitus?",
         ["O gene humano da insulina é inserido no plasmídeo bacteriano e, devido à universalidade do código genético, a bactéria transcreve e traduz a proteína humana perfeitamente funcional.",
          "As bactérias são alimentadas com pâncreas de porco e sintetizam insulina por fermentação láctica.",
          "O calor dos biorreatores funde os ribossomos bacterianos em células pancreáticas humanas artificiais.",
          "O DNA bacteriano é destruído e substituído por sangue humano doado por hospitais.",
          "As bactérias sofrem mutações induzidas por raios X que as transformam em células endócrinas humanas."],
         "A",
         "A universalidade do código genético permite que bactérias leiam o mRNA humano e produzam insulina com idêntica sequência de aminoácidos."),

        # 6
        ("Qual é a modificação genética presente nas lavouras do chamado 'Milho Bt' e 'Algodão Bt' amplamente cultivados na agricultura global?",
         ["A inserção de genes da bactéria de solo Bacillus thuringiensis, que fazem a planta sintetizar proteínas cristalinas (Cry) tóxicas exclusivamente para lagartas pragas agrícolas.",
          "A adição de genes de peixes do Ártico para impedir o congelamento das espigas durante geadas de inverno.",
          "A introdução de clorofila marinha para acelerar o crescimento do milho durante a noite sem luz.",
          "A alteração nas raízes que passam a absorver ouro metálico diluído nos lençóis freáticos.",
          "O aumento forçado do teor de cafeína nas sementes para acelerar a colheita mecânica."],
         "A",
         "Plantas Bt produzem a endotoxina Cry da bactéria Bacillus thuringiensis, que paralisa o trato digestivo de lagartas mastigadoras ao ingerirem a folha."),

        # 7
        ("O que é o 'Arroz Dourado' (Golden Rice), desenvolvido pela engenharia genética humanitária para combater carências nutricionais infantis em países em desenvolvimento?",
         ["Uma variedade de arroz geneticamente modificada para sintetizar e acumular beta-caroteno (pró-vitamina A) no grão comestível, prevenindo a cegueira infantil.",
          "Um grão de arroz banhado com uma fina camada mineral de pirita metálica de ferro.",
          "Uma planta que produz grãos adocicados ricos em açúcar mascavo e lipídios saturados.",
          "Um arroz resistente à subida do nível do mar que cresce diretamente em água salgada pura.",
          "Uma semente que elimina a necessidade de cozimento e água potável para consumo humano."],
         "A",
         "O Golden Rice foi geneticamente transformado para biossintetizar pró-vitamina A (beta-caroteno) no endosperma, combatendo a hipovitaminose A."),

        # 8
        ("Qual revolucionária ferramenta de edição genômica de precisão cirúrgica, descoberta pelas cientistas Jennifer Doudna e Emmanuelle Charpentier, utiliza um RNA-guia e a endonuclease Cas9?",
         ["Sistema CRISPR-Cas9.",
          "Eletroforese em gel de agarose.",
          "Reação em Cadeia da Polimerase (PCR).",
          "Cromatografia líquida de alta pressão.",
          "Técnica de DNA fingerprinting forense."],
         "A",
         "O sistema CRISPR-Cas9 atua como um editor molecular guiado por RNA, cortando e permitindo reescrever sequências de DNA com extrema precisão."),

        # 9
        ("Qual foi o primeiro mamífero da história clonado com sucesso a partir do núcleo de uma célula somática adulta diferenciada, nascido na Escócia em 1996?",
         ["A ovelha Dolly.",
          "A cadela Laika.",
          "A camundonga Vitória.",
          "A bezerra Bella.",
          "A macaca Tetra."],
         "A",
         "A ovelha Dolly foi clonada pelo Instituto Roslin através da transferência nuclear de uma célula mamária de ovelha adulta para um óvulo anucleado."),

        # 10
        ("Como se denomina a técnica clássica de clonagem utilizada para gerar embriões através da fusão de um núcleo somático diploide com um óvulo anucleado?",
         ["Transferência Nuclear de Células Somáticas (SCNT).",
          "Fertilização in vitro convencional (FIV).",
          "Inseminação artificial intrauterina.",
          "Biocombustão catalítica assistida.",
          "Hibridização molecular por Southern Blot."],
         "A",
         "A Transferência Nuclear de Células Somáticas (SCNT) consiste em retirar o núcleo de um óvulo e substituí-lo pelo núcleo de uma célula somática diploide."),

        # 11
        ("Qual é a diferença fundamental de finalidade entre a Clonagem Reprodutiva e a Clonagem Terapêutica?",
         ["A clonagem reprodutiva visa gerar um indivíduo nascido completo implantando o embrião no útero; a clonagem terapêutica não gera bebês e utiliza o embrião precoce in vitro apenas para extrair células-tronco para medicina regenerativa.",
          "A clonagem terapêutica produz cópias de dinossauros extintos e a reprodutiva produz bactérias.",
          "A clonagem reprodutiva só pode ser feita em vegetais e a terapêutica em peixes de aquário.",
          "Ambas são exatamente a mesma coisa e geram bebês humanos em incubadoras artificiais.",
          "A clonagem terapêutica consiste na vacinação em massa de crianças com vírus inativados."],
         "A",
         "A clonagem reprodutiva objetiva o nascimento de um organismo clônico; a terapêutica obtém linhagens de células-tronco embrionárias pluripotentes para terapia celular."),

        # 12
        ("Qual dos quatro princípios fundamentais da Bioética estabelece o direito inalienável de o paciente tomar decisões livres e esclarecidas sobre seu corpo por meio do Termo de Consentimento Livre e Esclarecido (TCLE)?",
         ["Princípio da Autonomia.",
          "Princípio da Beneficência.",
          "Princípio da Não Maleficência.",
          "Princípio da Justiça distributiva.",
          "Princípio da Imutabilidade genética."],
         "A",
         "O princípio da Autonomia garante a autodeterminação moral do paciente em aceitar ou recusar procedimentos médicos com base em informações transparentes."),

        # 13
        ("Qual princípio da Bioética sintetiza o dever histórico da medicina clássica expresso pelo aforismo latino 'Primum non nocere' (Primeiro, não causar dano intencional ao paciente)?",
         ["Princípio da Não Maleficência.",
          "Princípio da Autonomia.",
          "Princípio da Justiça.",
          "Princípio da Eficácia financeira.",
          "Princípio da Preponderância tecnológica."],
         "A",
         "O princípio da Não Maleficência estabelece a obrigação moral primária de evitar infligir intencionalmente dor, lesão ou danos aos indivíduos."),

        # 14
        ("Qual princípio bioético exige que os benefícios do progresso científico e das novas terapias sejam distribuídos de forma equitativa na sociedade, evitando que apenas elites ricas tenham acesso a curas genéticas?",
         ["Princípio da Justiça (ou Equidade).",
          "Princípio da Autonomia individual.",
          "Princípio da Não Maleficência estrita.",
          "Princípio da Beneficência direta.",
          "Princípio da Soberania estatal absoluta."],
         "A",
         "O princípio da Justiça aborda a justa alocação de recursos de saúde e o acesso universal aos benefícios da inovação biotecnológica."),

        # 15
        ("Qual órgão colegiado federal brasileiro, vinculado ao Ministério da Ciência, Tecnologia e Inovação, é responsável pela avaliação técnica de biossegurança de qualquer OGM no Brasil?",
         ["Comissão Técnica Nacional de Biossegurança (CTNBio).",
          "Instituto Nacional de Metrologia, Qualidade e Tecnologia (Inmetro).",
          "Agência Nacional do Petróleo (ANP).",
          "Conselho Federal de Medicina Veterinária (CFMV).",
          "Superintendência da Zona Franca de Manaus (Suframa)."],
         "A",
         "A CTNBio é o órgão técnico oficial que analisa a biossegurança e emite pareceres vinculantes sobre liberação de transgênicos no Brasil."),

        # 16
        ("De acordo com a Lei de Biossegurança brasileira (Lei nº 11.105/2005), qual prática biomédica é terminantemente PROIBIDA e considerada crime no território nacional?",
         ["A clonagem humana para fins reprodutivos.",
          "A utilização de bactérias recombinantes para produzir insulina em biorreatores.",
          "O cultivo de milho resistente a insetos com aprovação da CTNBio.",
          "O sequenciamento genético do DNA de vírus patogênicos em hospitais.",
          "A aplicação de vacinas de RNA mensageiro aprovadas pela Anvisa."],
         "A",
         "A Lei de Biossegurança brasileira veda taxativamente a clonagem reprodutiva de seres humanos, tipificando-a como crime."),

        # 17
        ("Qual símbolo visual padronizado é obrigatório por lei nos rótulos de alimentos embalados no Brasil que contenham mais de 1% de ingredientes derivados de plantas transgênicas?",
         ["Um triângulo equilátero amarelo com a letra 'T' maiúscula preta no centro.",
          "Um círculo verde com uma folha de árvore branca estampada.",
          "Uma cruz vermelha bordada com contorno prateado.",
          "Um quadrado azul com um pictograma de microscópio eletrônico.",
          "Uma estrela dourada de cinco pontas com a inscrição OGM."],
         "A",
         "O decreto de rotulagem brasileiro exige o triângulo amarelo com a letra 'T' para informar o consumidor sobre a presença de ingredientes transgênicos."),

        # 18
        ("Por que a ingestão alimentar de alimentos transgênicos (como milho ou soja geneticamente modificados) NÃO altera o DNA das células do corpo humano que os consome?",
         ["Porque durante a digestão gástrica e intestinal todo o DNA do alimento é completamente quebrado e hidrolisado por ácidos e enzimas em nucleotídeos e bases simples desoxigenadas, que são absorvidos como nutrientes normais.",
          "Porque os genes transgênicos evaporam assim que o alimento entra em contato com a saliva bucal.",
          "Porque o estômago humano possui um campo magnético que destrói ácidos nucleicos vegetais.",
          "Porque as células humanas rejeitam qualquer molécula que contenha nitrogênio em sua composição.",
          "Porque os alimentos transgênicos não contêm nenhuma molécula de DNA em suas células."],
         "A",
         "O sistema digestório digere o DNA dos alimentos indiscriminadamente em nucleotídeos simples, os quais não possuem capacidade de penetrar e alterar o genoma humano."),

        # 19
        ("O que são as chamadas 'Células-Tronco Pluripotentes Induzidas' (células iPS), desenvolvidas em laboratório pelo cientista japonês Shinya Yamanaka (Nobel de Medicina de 2012)?",
         ["Células adultas somáticas maduras (como da pele) que foram geneticamente reprogramadas no laboratório para retornarem ao estado embrionário indiferenciado, sem necessidade de destruir embriões humanos.",
          "Células bacterianas que produzem anticorpos monoclonais contra o vírus da gripe.",
          "Células sanguíneas congeladas que se transformam exclusivamente em neurônios cerebrais.",
          "Tecidos vegetais de orquídeas que realizam fotossíntese no interior de órgãos de mamíferos.",
          "Células cancerígenas imortalizadas utilizadas na produção de colágeno cosmético."],
         "A",
         "As células iPS são geradas pela indução de fatores de transcrição em células adultas, readquirindo pluripotência celular e contornando o dilema ético do uso de embriões."),

        # 20
        ("Qual foi a principal preocupação bioética mundial desencadeada em 2018 pelo caso do cientista chinês He Jiankui, que utilizou CRISPR para editar embriões humanos gerando duas meninas nascidas ('bebês CRISPR')?",
         ["A edição foi realizada na linhagem germinativa (embriões), introduzindo modificações que serão transmitidas a todas as gerações futuras sem consentimento e sem segurança contra efeitos fora do alvo (off-target).",
          "O cientista clonou um mamute pré-histórico no centro de uma cidade universitária populosa.",
          "O experimento impediu que as crianças aprendessem a falar o idioma materno nativo.",
          "O procedimento transformou o tipo sanguíneo das crianças em água destilada estéril.",
          "O cientista vendeu os embriões em leilões comerciais na internet para empresas de cosméticos."],
         "A",
         "A edição em linhagem germinativa humana viola moratórias éticas internacionais porque altera permanentemente o genoma herditário da descendência sem segurança clínica consolidada.")
    ]

    questoes_intermediarias = [
        # 21
        ("Em relação à tecnologia CRISPR-Cas9, como o complexo enzimático consegue localizar uma mutação pontual específica em meio aos três bilhões de pares de bases do genoma humano sem cortar o DNA aleatoriamente?",
         ["O RNA-guia sintético (sgRNA) é desenhado com uma sequência de nucleotídeos rigorosamente complementar ao trecho-alvo do gene defeituoso, pareando por pontes de hidrogênio e posicionando a enzima Cas9 no local exato do corte.",
          "A enzima Cas9 emite pulsos sonoros ultrassônicos que ecoam nos pares de bases de guanina.",
          "O sistema utiliza ímãs microscópicos de ferro que atraem os cromossomos pelo centrômero.",
          "A enzima percorre o núcleo celular queimando todos os genes que não possuem cor azul.",
          "O RNA-guia é guiado por correntes elétricas geradas pela membrana dos lisossomos."],
         "A",
         "A especificidade cirúrgica do CRISPR decorre da complementaridade de bases entre o RNA-guia sintético (sgRNA) e a sequência-alvo de DNA a ser editada."),

        # 22
        ("A ovelha Dolly, embora tenha nascido saudável, desenvolveu problemas de saúde prematuros (como artrite severa) e faleceu com apenas seis anos de idade, metade da expectativa de vida média de sua espécie. A análise citogenética de seu DNA revelou qual anomalia celular explicativa desse envelhecimento precoce?",
         ["Seus cromossomos apresentavam telômeros anomalamente curtos desde o nascimento, refletindo a idade biológica e o desgaste replicativo da célula mamária adulta da ovelha doadora de 6 anos.",
          "O genoma de Dolly perdeu todas as suas moléculas de adenina durante a gestação no útero.",
          "Dolly nasceu com o dobro do número normal de cromossomos homólogos por fusão meiótica.",
          "O citoplasma de suas células não possuía ribossomos funcionais para síntese proteica.",
          "As mitocôndrias de Dolly foram destruídas por enzimas proteolíticas da glândula mamária."],
         "A",
         "Como o núcleo doador proveio de uma ovelha adulta de 6 anos, seus telômeros já haviam sofrido encurtamento replicativo, transferindo esse relógio biológico envelhecido ao clone."),

        # 23
        ("Um dos maiores desafios ecológicos decorrentes do cultivo contínuo e em larga escala de monoculturas de soja tolerante ao herbicida glifosato (Soja RR) é o surgimento do fenômeno das 'superervas resistentes'. Sob a ótica da biologia evolutiva neodarwiniana, qual mecanismo explica esse surgimento?",
         ["A aplicação repetida e maciça do mesmo herbicida químico seleciona positivamente biótipos raros de plantas daninhas que já possuíam mutações pré-existentes de tolerância ao defensivo, multiplicando populações de ervas que o glifosato não consegue mais matar.",
          "O herbicida fertiliza as ervas daninhas transformando-as em plantas com raízes carnívoras gigantes.",
          "A soja transgênica doa seus genes intencionalmente para as ervas daninhas por telepatia vegetal.",
          "O glifosato altera a temperatura do solo forçando mutações dirigidas em todas as plantas da lavoura.",
          "As ervas daninhas aprendem a metabolizar o veneno através de treinamento fisiológico somático."],
         "A",
         "A intensa pressão de seleção química contínua elimina plantas daninhas vulneráveis e seleciona biótipos mutantes resistentes (como o capim-amargoso resistente a glifosato)."),

        # 24
        ("A terapia gênica aprovada para anemia falciforme baseada em CRISPR-Cas9 (terapia Casgevy) atua inativando o gene repressor BCL11A nas células-tronco da medula óssea do próprio paciente. Qual é o mecanismo biofísico que promove a cura clínica dos sintomas de dor e falcização nesse tratamento?",
         ["A desativação do gene BCL11A reativa a síntese de hemoglobina fetal saudável (que normalmente é desligada após o nascimento), a qual substitui a hemoglobina mutante defeituosa e impede a deformação das hemácias em foice.",
          "O tratamento destrói todas as hemácias do sangue do paciente substituindo-as por plaquetas azuis.",
          "A enzima Cas9 atua costurando mecanicamente a membrana das hemácias para torná-las rígidas.",
          "O procedimento transforma o ferro do sangue em ouro coloidal inalterável por desoxigenação.",
          "O gene repressor é convertido em uma enzima antibiótica que elimina bactérias no baço."],
         "A",
         "Ao desligar o repressor BCL11A, a célula volta a produzir hemoglobina fetal (HbF), que dilui a hemoglobina S mutante e impede a polimerização falcêmica em situações de baixa oxigenação."),

        # 25
        ("Por que a utilização da ferramenta CRISPR-Cas9 para editar células somáticas adultas (como células da medula óssea ou células da retina) para curar doenças genéticas graves é amplamente aceita pela bioética médica, enquanto a edição em células da linhagem germinativa humana (óvulos, espermatozoides e embriões) é vedada por moratórias internacionais?",
         ["Porque alterações em células somáticas tratam exclusivamente o paciente vivo sem transmitir as modificações aos seus futuros filhos, enquanto intervenções na linhagem germinativa alteram o genoma herdado por todas as gerações futuras sem consentimento e com riscos hereditários imprevisíveis.",
          "Porque as células somáticas não possuem núcleo nem cromossomos celulares.",
          "Porque os embriões humanos são imunes a qualquer corte enzimático por endonucleases.",
          "Porque a edição em células somáticas custa milhares de vezes menos do que a edição embrionária.",
          "Porque a linhagem germinativa humana é composta exclusivamente por moléculas de RNA puro."],
         "A",
         "Edições somáticas limitam-se ao indivíduo tratado; edições germinativas alteram irreversivelmente a linhagem reprodutiva de toda a descendência futura, gerando riscos eugenistas e éticos inaceitáveis."),

        # 26
        ("Em 2005, o Supremo Tribunal Federal (STF) do Brasil julgou a Ação Direta de Inconstitucionalidade (ADI 3510) que questionava a autorização legal para o uso de células-tronco embrionárias em pesquisas científicas no país, prevista na Lei de Biossegurança. O STF confirmou por maioria a constitucionalidade da lei sob a condição de que:",
         ["Os embriões humanos utilizados sejam inviáveis ou estejam congelados há mais de 3 anos em clínicas de reprodução assistida, com consentimento expresso e formal dos genitores, sem qualquer finalidade comercial de venda de tecidos.",
          "Os cientistas sejam obrigados a implantar todos os embriões restantes em mães de aluguel estatais.",
          "Os experimentos sejam realizados exclusivamente com embriões de espécies de primatas selvagens.",
          "As pesquisas sejam conduzidas sob sigilo militar sem divulgação de resultados para a sociedade.",
          "Todos os embriões congelados sejam doados compulsoriamente a empresas farmacêuticas estrangeiras."],
         "A",
         "A Lei 11.105/2005 e a decisão histórica do STF autorizam a pesquisa com células-tronco de embriões humanos inviáveis ou congelados há mais de 3 anos descartados por casais, mediante consentimento ético."),

        # 27
        ("O que é o risco de 'efeitos fora do alvo' (off-target effects) na aplicação clínica da edição genética mediada por CRISPR-Cas9?",
         ["A possibilidade de a enzima Cas9, guiada pelo sgRNA, cortar acidentalmente trechos de DNA em locais não planejados do genoma com sequências semelhantes, podendo inativar genes supressores de tumor e desencadear câncer no paciente.",
          "O risco de o paciente desenvolver alergia à água potável após o tratamento genético.",
          "A chance de o vírus bacteriófago multiplicar-se nos ossos longos da perna do indivíduo.",
          "A possibilidade de os olhos do paciente mudarem espontaneamente para a cor violeta fluorescente.",
          "A transformação forçada de células normais em bactérias gram-negativas anaeróbias."],
         "A",
         "Efeitos off-target ocorrem quando a Cas9 reconhece e cliva sítios genômicos não pretendidos que apresentam parcial homologia com o RNA-guia, gerando mutações acidentais perigosas."),

        # 28
        ("Qual é o fundamento ético do Termo de Consentimento Livre e Esclarecido (TCLE) exigido compulsoriamente em pesquisas biomédicas com seres humanos e testes clínicos de vacinas e terapias gênicas no Brasil?",
         ["Assegurar que o voluntário da pesquisa compreenda plenamente os objetivos, procedimentos, riscos potenciais e benefícios do estudo, manifestando sua adesão de forma autônoma e voluntária sem coerção e podendo retirar seu consentimento a qualquer momento sem penalidades.",
          "Garantir que a empresa farmacêutica fique isenta de qualquer responsabilidade legal em caso de morte do voluntário.",
          "Obrigar o paciente a pagar todos os custos laboratoriais de revelação de exames de sangue.",
          "Impedir que o paciente tenha acesso a qualquer advogado ou órgão de imprensa durante o tratamento.",
          "Transferir todos os bens materiais do voluntário para o patrimônio da universidade pesquisadora."],
         "A",
         "O TCLE é a materialização jurídica do princípio da Autonomia, garantindo decisão voluntária, esclarecida e revogável do participante da pesquisa."),

        # 29
        ("A tecnologia de marcadores moleculares de DNA (como STRs e SNPs) permitiu desvendar um caso célebre de biopirataria no século XIX: o contrabando de dezenas de milhares de sementes de seringueira (*Hevea brasiliensis*) da Amazônia para o Jardim Botânico de Kew em Londres pelo britânico Henry Wickham em 1876. Esse ato histórico causou qual impacto geopolítico e socioeconômico no Brasil?",
         ["O colapso econômico do ciclo da borracha na Amazônia brasileira, pois as mudas contrabandeadas deram origem a plantações industriais britânicas muito mais produtivas na Malásia e Ásia, destruindo a soberania extrativista nacional.",
          "A erradicação imediata da malária em toda a Bacia Amazônica através de pesticidas ingleses.",
          "A compra da Amazônia pelo Império Britânico por valores astronômicos em moedas de prata.",
          "A transformação da seringueira em uma planta invasora tóxica no interior de Minas Gerais.",
          "A duplicação imediata das exportações brasileiras de látex para os Estados Unidos."],
         "A",
         "O contrabando de Wickham (marco histórico de biopirataria) viabilizou plantações coloniais britânicas no sudeste asiático livres de fungos locais, levando o Ciclo da Borracha brasileiro à ruína econômica total."),

        # 30
        ("Por que os testes laboratoriais e clínicos para aprovação de uma nova vacina ou terapia gênica são estruturados em fases rigorosas sucessivas (Fase Pré-Clínica em animais, Fase 1 em voluntários saudáveis, Fase 2 de dosagem e Fase 3 em milhares de pessoas)?",
         ["Para assegurar a conformidade com os princípios da Beneficência e Não Maleficência, comprovando primeiro a segurança toxicológica e ausência de efeitos adversos graves antes de avaliar a eficácia imunológica em grande escala populacional.",
          "Para postergar o lançamento do produto no mercado até que as empresas concorrentes entrem em falência.",
          "Para justificar a cobrança de preços abusivos dos pacientes mais vulneráveis no sistema público.",
          "Para garantir que a vacina seja aplicada exclusivamente em animais de grande porte em zoológicos.",
          "Para aguardar que o vírus sofra mutações que anulem a necessidade de imunização."],
         "A",
         "As etapas clínicas escalonadas protegem voluntários contra toxicidade precoce e asseguram validação estatística robusta de segurança e eficácia terapêutica."),

        # 31
        ("Em relação à bioética da reprodução humana assistida, qual é o dilema ético suscitado pela técnica de Diagnóstico Genético Pré-Implantacional (PGD) associada à fertilização in vitro?",
         ["O risco de a técnica ser utilizada não apenas para evitar doenças genéticas hereditárias letais severas, mas derivar para práticas eugenistas de seleção de características estéticas, sexo do bebê ou traços comportamentais ('bebês sob medida').",
          "A impossibilidade física de os óvulos serem fecundados fora do útero de mamíferos.",
          "O fato de a fertilização in vitro gerar invariavelmente apenas bebês com anomalias cardíacas congênitas.",
          "A obrigatoriedade de todos os embriões gerados serem clonados antes da implantação uterina.",
          "A conversão de óvulos fertilizados em células vegetais produtoras de clorofila."],
         "A",
         "O PGD evita embriões portadores de doenças monogênicas graves, mas acende alertas bioéticos sobre a tentação eugenista de seleção de traços fúteis ou desenho sob encomenda."),

        # 32
        ("Qual é o principal risco ambiental associado ao chamado 'Fluxo Gênico por Polinização Cruzada' entre lavouras de milho ou algodão transgênicos e plantações tradicionais crioulas vizinhas cultivadas por comunidades agrícolas tradicionais?",
         ["A contaminação genética das variedades crioulas ancestrais preservadas por gerações, com perda irreversível do patrimônio de agrobiodiversidade local e riscos jurídicos de cobrança de royalties de patentes sobre os agricultores familiares.",
          "A esterilização permanente de todas as abelhas do bioma por excesso de pólen adocicado.",
          "A queima espontânea das plantações vizinhas por reação exotérmica de folhas transgênicas.",
          "O surgimento de árvores gigantescas que bloqueiam a passagem do sol em todo o município.",
          "A transformação forçada do milho tradicional em feijão preto transgênico."],
         "A",
         "O fluxo de pólen via vento contamina o genoma de milhos crioulos ancestrais adaptados localmente, ameaçando a conservação da agrobiodiversidade e a autonomia dos agricultores."),

        # 33
        ("A técnica de Bioprospecção consiste na busca sistemática e científica de novos compostos químicos, enzimas e genes com potencial farmacêutico, cosmético ou industrial em organismos da biodiversidade nativa. Quando uma universidade descobre que o veneno da jararaca brasileira (*Bothrops jararaca*) contém peptídeos que deram origem ao medicamento anti-hipertensivo Captopril, temos um exemplo histórico de:",
         ["Uso bem-sucedido da bioprospecção científica gerando fármacos vitais que salvam milhões de vidas de cardiopatas em todo o mundo.",
          "Poluição biológica deliberada com extermínio em massa de serpentes venenosas nativas.",
          "Transgenia forçada aplicada a répteis para produção de leite enriquecido com veneno.",
          "Especiação simpátrica instantânea provocada por substâncias químicas anti-hipertensivas.",
          "Clonagem reprodutiva acidental de répteis peçonhentos em laboratórios farmacêuticos."],
         "A",
         "O Captopril foi desenvolvido a partir de estudos pioneiros do farmacologista brasileiro Sérgio Ferreira sobre o fator potenciador da bradicinina no veneno da jararaca, clássico da bioprospecção."),

        # 34
        ("O que é o fenômeno da 'Depressão por Outbreeding' (desadaptação por cruzamento exógeno) que pode ocorrer quando indivíduos geneticamente modificados ou de cativeiro cruzam com populações selvagens nativas adaptadas localmente?",
         ["A quebra de complexos gênicos coadaptados que foram selecionados ao longo de milênios para o ambiente local específico, resultando em híbridos com menor fertilidade e menor sobrevivência no meio natural.",
          "O aumento extraordinário da velocidade de corrida dos animais selvagens que escapam de predadores.",
          "A imunidade imediata de todas as espécies contra qualquer vírus ou parasita da floresta.",
          "A conversão de predadores carnívoros em animais herbívoros mastigadores de grama rasteira.",
          "O desaparecimento definitivo de todos os cromossomos homólogos nos núcleos celulares."],
         "A",
         "O cruzamento com linhagens selecionadas artificialmente pode desestruturar combinações alélicas locais essenciais à adaptação ao clima ou parasitas daquele habitat específico."),

        # 35
        ("Na bioética das pesquisas com animais de laboratório (camundongos, ratos e coelhos), o Princípio dos 3Rs formulado por Russell e Burch (1959) é o padrão internacional obrigatório de bem-estar animal. O que estabelecem os 3Rs em pesquisas científicas?",
         ["Replacement (Substituição por métodos alternativos in vitro/computacionais sempre que possível), Reduction (Redução do número de animais ao mínimo estatisticamente necessário) e Refinement (Refinamento de procedimentos para minimizar dor, estresse e sofrimento com anestesia adequada).",
          "Reproduction, Radiation e Resistance aplicados a mamíferos de grande porte em cativeiro.",
          "Replication, Reversion e Radiation aplicados ao isolamento de vírus da febre amarela.",
          "Resistência, Recombinação e Rotação de culturas em fazendas experimentais de soja.",
          "Reciclagem de frascos plásticos, Redução de reagentes e Reutilização de agulhas cirúrgicas."],
         "A",
         "O princípio dos 3Rs rege a ética da experimentação animal: substituir por cultura celular/computador, reduzir o número amostral e refinar técnicas para mitigar o sofrimento."),

        # 36
        ("Por que a produção industrial de vacinas de DNA e de RNA mensageiro sintético representa um salto tecnológico colossal em velocidade de fabricação frente aos métodos tradicionais de vacinas de vírus atenuados ou inativados?",
         ["Vacinas de mRNA não demandam o cultivo lento e complexo de vírus vivos em ovos embrionados ou biorreatores celulares; sua síntese é uma reação bioquímica química enzimática rápida in vitro, permitindo formular novas vacinas em semanas após o sequenciamento genético do patógeno.",
          "Vacinas de mRNA dispensam o uso de seringas e agulhas, sendo administradas por ondas de rádio.",
          "Vacinas de mRNA permanecem ativas no corpo do paciente por duzentos anos consecutivos.",
          "A tecnologia de mRNA transforma todas as bactérias do intestino em anticorpos protetores.",
          "As vacinas genéticas eliminam a necessidade de o sistema imune produzir linfócitos B."],
         "A",
         "A síntese in vitro de mRNA é puramente química e enzimática a partir de um molde digital de DNA, dispensando cultivo biológico demorado de patógenos vivos e acelerando a resposta pandêmica."),

        # 37
        ("Em 1975, cientistas pioneiros da engenharia genética reuniram-se na histórica Conferência de Asilomar (Califórnia) para discutir os rumos da recém-descoberta tecnologia do DNA recombinante. Qual foi a atitude histórica e ética adotada pelos próprios cientistas nessa reunião?",
         ["Eles decretaram uma moratória voluntária internacional autorregulada, paralisando temporariamente as pesquisas mais arriscadas até que protocolos de contenção física e barreiras biológicas de biossegurança laboratorial fossem formalmente estabelecidos para evitar o escape de microrganismos recombinantes patogênicos perigosos para a sociedade.",
          "Eles decidiram patentear todos os seres vivos do planeta em nome de empresas privadas americanas.",
          "Eles aprovaram a liberação imediata e sem controle de vírus recombinantes na atmosfera.",
          "Eles declararam que a ciência não deve prestar contas à sociedade nem obedecer a leis civis.",
          "Eles proibiram a publicação de qualquer artigo científico sobre ácidos nucleicos no mundo."],
         "A",
         "A Conferência de Asilomar foi um marco seminal de responsabilidade ética em que os próprios pesquisadores interromperam seus experimentos para formular regras de biossegurança para a tecnologia nascente."),

        # 38
        ("Qual é o mecanismo pelo qual a terapia celular com células CAR-T (Chimeric Antigen Receptor T-cell) revoluciona o tratamento de certos cânceres sanguíneos (como leucemias e linfomas refratários)?",
         ["Linfócitos T do próprio paciente são coletados, geneticamente modificados em laboratório com um gene sintético que os faz expressar um receptor quimérico que reconhece proteínas específicas da superfície da célula tumoral, e reinfundidos no paciente como um 'exército vivo' teleguiado que destrói as células cancerígenas.",
          "A terapia congela o tumor primário utilizando nitrogênio líquido estéril aplicado nas veias.",
          "As células CAR-T convertem os tumores em tecidos adiposos inofensivos armazenados no fígado.",
          "O tratamento queima as células malignas por feixes de luz infravermelha colimada.",
          "A terapia substitui todo o sangue do paciente por plasma de doadores imunizados."],
         "A",
         "A terapia CAR-T reprograma geneticamente as células de defesa do próprio paciente para que adquiram receptores quiméricos de alta precisão contra antígenos tumorais específicos (ex: CD19)."),

        # 39
        ("Considere o caso hipotético de uma empresa que exige o teste genético de sequenciamento de DNA completo como pré-requisito para contratação de funcionários ou para concessão de planos de saúde privados, recusando candidatos portadores de alelos que aumentam o risco estatístico de câncer ou Alzheimer na velhice. Essa conduta corporativa é repudiada pela Bioética e pelas declarações da UNESCO por configurar:",
         ["Discriminação Genética e Violação da Privacidade e Autonomia Humana.",
          "Aplicação legítima da seleção natural darwiniana no mercado corporativo.",
          "Prática de medicina preventiva exemplar recomendada pela Organização Mundial da Saúde.",
          "Uso adequado de marcadores moleculares para promoção da saúde pública no trabalho.",
          "Cumprimento estrito das metas de sustentabilidade ecológica de empresas modernas."],
         "A",
         "A Declaração Universal sobre o Genoma Humano da UNESCO veta a discriminação genética em seguros e empregos, assegurando que o patrimônio genético individual não seja base para exclusão social."),

        # 40
        ("A biofortificação agronômica é uma vertente da biotecnologia que visa enriquecer alimentos básicos cultivados com micronutrientes essenciais através de melhoramento genético clássico ou transgenia. Além do Golden Rice (vitamina A), exemplos de biofortificação no Brasil desenvolvidos pela Embrapa incluem:",
         ["Feijão e mandioca com teores aumentados de ferro e zinco bioabsorvíveis para combater a anemia ferropriva na infância em regiões de vulnerabilidade social.",
          "Café com teor reduzido de cafeína para consumo exclusivo por recém-nascidos.",
          "Alface enriquecida com metais pesados para purificação de solos arenosos.",
          "Soja com altos teores de sal marinho para evitar a necessidade de salgar alimentos na cozinha.",
          "Laranja sem vitamina C cultivada exclusivamente para pacientes alérgicos a frutas cítricas."],
         "A",
         "A Embrapa desenvolveu cultivares biofortificados de mandioca, milho, arroz e feijão com maiores teores de ferro, zinco e carotenoides para combater a 'fome oculta' de micronutrientes no Brasil.")
    ]

    questoes_dificeis = [
        # 41
        ("Em um laboratório de clonagem molecular, um pesquisador deseja inserir o gene humano da insulina (com 1.500 pares de bases) em um vetor de expressão plasmidial circular de 4.000 pares de bases. O gene possui um único sítio de corte para a enzima de restrição EcoRI em cada uma de suas extremidades, e o plasmídeo possui um único sítio de clivagem para EcoRI localizado no meio do gene marcador de resistência ao antibiótico ampicilina (ampR). O plasmídeo também contém intacto o gene de resistência à canamicina (kanR). Após tratar o gene e o vetor com EcoRI, aplicar a DNA Ligase e transformar bactérias sensíveis a antibióticos, qual perfil de crescimento e seleção em placas de cultura identifica com precisão as bactérias que incorporaram com sucesso o plasmídeo recombinante funcional?",
         ["Crescimento positivo em meio contendo canamicina E ausência de crescimento (sensibilidade) em meio contendo ampicilina (Inativação Insercional do gene ampR).",
          "Crescimento positivo em placas com ambos os antibióticos simultaneamente (ampicilina e canamicina).",
          "Incapacidade de crescer em qualquer meio de cultura mesmo na ausência de antibióticos.",
          "Crescimento em placas contendo apenas ampicilina e morte em placas contendo canamicina.",
          "Resistência espontânea a todos os tipos de vírus bacteriófagos do laboratório."],
         "A",
         "Compreender a técnica de seleção por Inativação Insercional: o sítio de clonagem da enzima EcoRI localiza-se dentro da sequência codificadora do gene de resistência à ampicilina.",
         "Identificar o fenótipo recombinante: a inserção do gene da insulina rompe e desativa a matriz de leitura da resistência à ampicilina (a bactéria torna-se sensível a ampicilina), enquanto o gene kanR permanece íntegro (resistente à canamicina). Portanto, colônias que crescem em canamicina mas morrem em ampicilina carregam o plasmídeo recombinante desejado."),

        # 42
        ("A tecnologia de Edição de Bases (Base Editing) e de Edição Primária (Prime Editing), derivadas do CRISPR-Cas9, utilizam uma nuclease Cas9 modificada cataliticamente inativa ou parcialmente clivadora (Cas9 nickase - nCas9) conjugada a uma enzima de citidina ou adenina desaminase. Qual é a principal vantagem biofísica e de segurança celular dessa nova geração de ferramentas moleculares em comparação com o CRISPR-Cas9 convencional para terapia gênica in vivo?",
         ["Elas conseguem realizar a troca cirúrgica de uma única base nitrogenada (como converter C em T ou A em G) sem provocar a quebra da dupla fita do DNA (DSBs), reduzindo drasticamente o risco de inserções e deleções aleatórias deletérias (indels) e translocações cromossômicas perigosas.",
          "Elas não utilizam moléculas de RNA-guia para localizar o gene mutado.",
          "Elas eliminam a necessidade de utilizar aminoácidos essenciais na tradução celular.",
          "Elas conseguem ressuscitar células que já sofreram morte por necrose liquefativa.",
          "Elas duplicam o comprimento dos cromossomos tornando o paciente imune ao envelhecimento."],
         "A",
         "Analisar as limitações do CRISPR convencional: a clivagem da dupla fita (Double-Strand Breaks - DSBs) ativa vias de reparo celulares propensas a erros (NHEJ), gerando inserções e deleções aleatórias (indels) indesejadas e translocações cromossômicas.",
         "Explicar a vantagem dos editores de base (David Liu et al.): ao converter quimicamente uma base em outra diretamente na fita simples sem cortar as duas fitas da dupla hélice, os editores de base corrigem mutações pontuais patogênicas com altíssima fidelidade e segurança contra aberrações genômicas."),

        # 43
        ("Considere o sistema de Acionamento Gênico Sintético (Gene Drive) baseado em CRISPR-Cas9, projetado por biotecnologistas para erradicar mosquitos vetores de doenças tropicais (como o Aedes aegypti transmissor da Dengue ou Anopheles transmissor da Malária) através da disseminação forçada de um alelo que torna fêmeas estéreis. Qual é a particularidade genética que faz com que um gene drive desafie as Leis de Mendel clássicas de hereditariedade?",
         ["O cassete CRISPR converte ativamente o alelo selvagem no cromossomo homólogo na fita mutante durante a meiose, fazendo com que o gene modificado seja herdado por quase 100% dos descendentes em vez dos 50% mendelianos esperados, espalhando-se rapidamente por toda a espécie selvagem.",
          "O gene drive atua exclusivamente por clonagem assexuada em fêmeas virgens.",
          "A modificação impede que os mosquitos realizem respiração celular na água de poças.",
          "O gene transforma os ovos dos mosquitos em larvas fósseis petrificadas em calcário.",
          "A técnica exige a pulverização de antibióticos sobre os rios para funcionar no meio ambiente."],
         "A",
         "Compreender a quebra da herança mendeliana padrão pelo Gene Drive: em cruzamento heterozigoto normal (Aa), o alelo mutante 'a' seria transmitido a apenas 50% da prole (herança mendeliana equilibrada).",
         "Explicar o mecanismo de conversão homóloga: o sistema CRISPR integrado corta o alelo homólogo selvagem 'A'; a célula utiliza o alelo com o gene drive como molde de reparo, convertendo heterozigotos em homozigotos no início do desenvolvimento e assegurando transmissão quase universal (>95%) para as gerações seguintes (Superherança com dilemas ecológicos globais de biossegurança)."),

        # 44
        ("Em um caso clássico de bioética médica e autonomia do paciente, uma paciente de 25 anos, plenamente lúcida e orientada, sofre um traumatismo após um acidente de trânsito que provocou anemia hemorrágica severa. Por convicções religiosas profundas e informadas, a paciente e sua família declaram recusa categórica a receber transfusões de sangue alogênico de terceiros, exigindo o emprego de terapias alternativas disponíveis no hospital (como recuperadores intraoperatórios de células sanguíneas autológicas Cell Saver, ácido tranexâmico e expansores plasmáticos não biológicos). A equipe médica deve fundamentar sua conduta primariamente em qual princípio bioético?",
         ["Princípio da Autonomia, respeitando a decisão lúcida e informada do paciente sobre seu corpo e integridade moral, empregando todas as alternativas médicas de hemostasia sem imposição paternalista coercitiva.",
          "Princípio da Soberania Hospitalar, que autoriza médicos a utilizarem a força física para conter o paciente.",
          "Princípio da Beneficência Financeira, que estipula o menor custo para a seguradora de saúde privada.",
          "Princípio da Não Maleficência Estrita, que obriga a transfusão mesmo contra a vontade do cidadão lúcido.",
          "Princípio da Universalidade da Ciência, que anula qualquer crença filosófica em pronto-socorros."],
         "A",
         "Avaliar a autodeterminação moral do paciente capaz: indivíduos adultos lúcidos têm o direito constitucional e bioético de tomar decisões sobre seu plano terapêutico com base em seus valores existenciais.",
         "Concluir sobre a conduta médica moderna e decisões judiciais do STF: a medicina moderna utiliza o conceito de Patient Blood Management (PBM), empregando técnicas conservadoras de sangue altamente eficientes que respeitam a autonomia do paciente com excelência técnica sem paternalismo autoritário."),

        # 45
        ("A técnica de Silenciamento Gênico por RNA de Interferência (RNAi), descoberta por Andrew Fire e Craig Mello (Nobel de Medicina de 2006), utiliza pequenas moléculas de RNA de fita dupla (dsRNA) que, ao entrarem na célula, são clivadas pela enzima Dicer em pequenos RNAs de interferência (siRNAs). O complexo enzimático RISC incorpora esses siRNAs e degrada especificamente moléculas de RNA mensageiro complementares. Na agricultura, o RNAi é utilizado para:",
         ["Desenvolver plantas transgênicas que produzem dsRNA específico contra genes vitais de pragas agrícolas mastigadoras: ao comer a folha, o inseto ingere o RNAi que silencia seus próprios genes essenciais, morrendo de forma extremamente seletiva sem afetar insetos polinizadores úteis.",
          "Transformar folhas de soja em madeira de lei de alta densidade estrutural.",
          "Eliminar a necessidade de realizar fotossíntese nas lavouras em dias chuvosos.",
          "Impedir que as raízes das plantas absorvam água líquida em solos encharcados.",
          "Colorir as espigas de milho com pigmentos fluorescentes visíveis do espaço sideral."],
         "A",
         "Compreender a aplicação do RNAi no manejo de pragas: moléculas de dsRNA são desenhadas com sequências exclusivas de genes vitais da espécie-praga (ex: lagarta da raiz do milho).",
         "Explicar a biossegurança e seletividade: outros organismos benéficos (como abelhas e joaninhas) não possuem aquela sequência específica em seu genoma e não sofrem degradação de transcritos; além disso, o RNAi degrada-se rapidamente no solo sem resíduos tóxicos químicos sintéticos persistentes."),

        # 46
        ("Considere os estudos de rastreamento genético molecular de variedades de soja e milho no Brasil. Uma cooperativa de agricultores ecológicos constata que 5% das plantas de uma lavoura de milho crioulo tradicional ancestral testaram positivo para a proteína Cry1Ab (típica do Milho Bt transgênico). A análise demonstrou que as sementes plantadas eram puras e que a propriedade vizinha a 150 metros cultiva milho Bt comercial. O fenômeno que causou essa presença de transgenes na lavoura crioula e a medida preventiva técnica padronizada para contê-lo são, respectivamente:",
         ["Fluxo gênico por dispersão de pólen anemófilo (transportado pelo vento); a medida regulatória mandatória é a manutenção de distâncias mínimas de isolamento espacial e bordaduras com fileiras de milho convencional não transgênico.",
          "Mutação pontual espontânea induzida pela luz solar; a medida é a cobertura da lavoura com lonas plásticas pretas.",
          "Deriva genética neutra de solo; a medida é o uso de fertilizantes químicos à base de sulfato de bário.",
          "Especiação simpátrica instantânea; a medida é a colheita antecipada das espigas no inverno.",
          "Herança de caracteres adquiridos por dessecação foliar; a medida é a irrigação noturna intensiva."],
         "A",
         "Identificar a causa do fluxo gênico no milho: o milho (Zea mays) é uma espécie de fecundação cruzada com polinização anemófila predominante (pólen leve transportado por correntes de ar por dezenas de metros).",
         "Aplicar a resolução normativa da CTNBio: a coexistência entre lavouras convencionais/crioulas e transgênicas exige faixas de isolamento físico espacial (como 100 metros livres ou 20 metros associados a no mínimo 10 fileiras de milho convencional como barreira filtrante) para evitar a fertilização cruzada inadvertida."),

        # 47
        ("A terapia gênica ex vivo com vetores retrovirais ou lentivirais integra o gene terapêutico diretamente no DNA genômico de células-tronco do paciente. Nos primeiros ensaios clínicos históricos na década de 1990 para tratar a Imunodeficiência Combinada Grave (SCID-X1 / 'Meninos da Bolha'), algumas crianças foram curadas da imunodeficiência, mas desenvolveram posteriormente leucemia linfoblástica aguda. Análises genômicas comprovaram que essa grave complicação médica decorreu do fenômeno de:",
         ["Mutagênese Insercional, na qual o vetor viral integrou seu DNA acidentalmente nas proximidades de um proto-oncogene celular (como o gene LMO2), ativando sua transcrição aberrante e desregulando o controle da proliferação celular.",
          "Contaminação do sangue por bactérias anaeróbias presentes na solução fisiológica do hospital.",
          "Perda de todas as moléculas de transferrina que transportam ferro para a medula óssea.",
          "Transformação dos linfócitos em células vegetais produtoras de celulose no baço.",
          "Ruptura dos ribossomos nucleares por ingestão de antibióticos com suco de laranja."],
         "A",
         "Compreender a mutagênese por inserção genômica aleatória: os vetores gama-retrovirais primitivos integravam seu DNA aleatoriamente, com preferência perigosa por promotores e regiões ativas de transcrição gênica.",
         "Explicar a leucemogênese: quando o promotor forte do vetor inseriu-se ao lado do proto-oncogene LMO2, causou sua superexpressão desgovernada, gerando proliferação clonal leucêmica; essa tragédia levou ao desenvolvimento de vetores lentivirais autosilenciáveis (SIN) de nova geração muito mais seguros."),

        # 48
        ("Na clonagem reprodutiva de mamíferos por SCNT (Transferência Nuclear de Células Somáticas), uma das principais causas do baixíssimo índice de nascimentos viáveis (frequentemente inferior a 2% de sucesso) e das frequentes malformações fetais congênitas reside no fenômeno de:",
         ["Reprogramação Epigenética Incompleta ou Imperfeita, na qual os padrões de metilação de DNA e modificações de histonas da célula somática doadora adulta não são totalmente 'apagados' e reconfigurados pelo citoplasma do óvulo hospedeiro para o estado embrionário totipotente natural.",
          "Destruição imediata de todas as pontes de hidrogênio da dupla hélice de DNA pelo pulso elétrico.",
          "Perda irreversível do código genético que se transforma em uma sequência de carboidratos.",
          "Falta de ferro na água mineral consumida pelas fêmeas durante o período de gestação.",
          "Incompatibilidade meiótica absoluta entre células do mesmo tecido de órgãos de mamíferos."],
         "A",
         "Compreender a barreira epigenética do desenvolvimento embrionário: células somáticas maduras possuem padrões rígidos de metilação e cromatina fechada específicos de sua função terminal.",
         "Explicar o fracasso na clonagem por SCNT: o citoplasma do óvulo possui apenas algumas horas para desmetilar e remodelar todo o genoma adulto doador de volta ao estado de zigoto totipotente; falhas nesse processo mantêm genes embrionários silenciados e genes adultos expressos fora de época, deflagrando placentas anômalas e morte perinatal frequente."),

        # 49
        ("A Quimera Genética Humana-Animal é uma linha de pesquisa de ponta que visa injetar células-tronco pluripotentes humanas em blastocistos de suínos modificados geneticamente para não desenvolverem certos órgãos (como pâncreas ou rim), com o objetivo de gerar órgãos humanos funcionais no interior de porcos para transplantes salvadores (xenotransplante autólogo). Qual é o dilema bioético mais complexo e sensível debatido pelos comitês de ética em relação a essa tecnologia?",
         ["O risco de as células-tronco humanas migrarem e se diferenciarem inadvertidamente no cérebro ou nos gametas sexuais do animal quimérico, gerando um suíno com graus imprevistos de consciência ou humanização neural e com espermatozoides de origem humana.",
          "A possibilidade de os rins humanos desenvolverem escamas de peixe quando implantados em porcos.",
          "O perigo de a carne suína perder seu sabor culinário característico após o experimento.",
          "O risco de o porco aprender a voar e escapar das instalações de biossegurança do biotério.",
          "A transformação do animal em um organismo fotossintetizante que não consome ração."],
         "A",
         "Identificar a fronteira bioética de quimeras interespécies: a pluripotência das células humanas permite que elas contribuam teoricamente para qualquer tecido embrionário.",
         "Avaliar a barreira moral da consciência e gametogênese: para mitigar o dilema de gerar animais com células neurais humanas ou gametas humanos no trato reprodutor suíno, comitês internacionais exigem a edição prévia de genes de diferenciação neural nas células humanas antes da injeção no blastocisto."),

        # 50
        ("Considere a análise forense de um local de crime onde uma gota microscópica de sangue de 5 microlitros foi coletada em uma lâmina de vidro. Para obter o perfil genético de DNA do suspeito, a equipe pericial utiliza uma sequência metodológica rigorosa de três etapas biotecnológicas sucessivas: (1) Extração de DNA; (2) Amplificação em milhões de cópias de 20 regiões STRs por PCR; e (3) Separação dos fragmentos por Eletroforese Capilar com detecção por fluorescência. Qual é o fundamento físico-químico da Eletroforese Capilar que permite separar com precisão milimétrica fragmentos de DNA que diferem por apenas uma única base de tamanho?",
         ["O DNA possui carga elétrica líquida negativa uniforme em pH neutro (conferida pelos grupos fosfato) e, ao ser submetido a um campo elétrico através de um polímero de malha microscópica, migra em direção ao polo positivo (ânodo) com velocidade inversamente proporcional ao seu tamanho molecular físico (fragmentos menores migram mais velozmente).",
          "O DNA possui carga positiva e viaja em direção ao cátodo atraído por forças gravitacionais magnéticas.",
          "Os fragmentos de DNA são separados pela cor de suas bases nitrogenadas sob luz infravermelha.",
          "A eletroforese aquece o líquido até que as fitas de DNA maiores evaporem completamente.",
          "Os fragmentos menores ficam presos nas paredes do tubo e apenas os maiores conseguem sair."],
         "A",
         "Compreender a eletroforese de ácidos nucleicos: a relação carga/massa do DNA é constante em solução aquosa em virtude da repetição uniforme do grupo fosfato carregado negativamente (PO4^(3-)).",
         "Explicar a separação por tamanho no capilar: a matriz polimérica líquida atua como uma peneira molecular de fricção hidrodinâmica; moléculas menores encontram menor resistência e viajam mais rápido até a janela do laser detector, permitindo discriminação de alelos de STRs com resolução de um par de bases."),

        # 51
        ("O medicamento experimental Nusinersen (Spinraza), utilizado no tratamento da Atrofia Muscular Espinhal (AME), é composto por um Oligonucleotídeo Antissenso (ASO). Ele liga-se especificamente ao pré-mRNA do gene SMN2 no núcleo dos neurônios motores. O mecanismo biotecnológico pelo qual esse oligonucleotídeo reverte a degeneração neuronal é:",
         ["Modulação do Splicing alternativo: ele bloqueia um sinal de silenciamento no pré-mRNA impedindo a exclusão do éxon 7, fazendo com que o gene SMN2 passe a transcrever um mRNA completo que traduz a proteína funcional SMN em níveis terapêuticos vitais.",
          "Corte da dupla fita de DNA através de queima térmica molecular de histonas.",
          "Transformação dos neurônios motores em células ósseas impermeáveis a toxinas.",
          "Digestão imediata de todos os ribossomos celulares do cérebro do paciente.",
          "Substituição de todo o genoma neuronal por cromossomos de bactérias marinhas."],
         "A",
         "Compreender os Oligonucleotídeos Antissenso (ASOs): são pequenas fitas sintéticas de ácidos nucleicos modificados quimicamente que se ligam com alta especificidade a sequências de RNA mensageiro ou pré-mRNA.",
         "Explicar o mecanismo na AME: na AME, o gene principal SMN1 está deletado e o gene secundário SMN2 exclui o éxon 7 por splicing anômalo; o Nusinersen mascara o repressor de splicing, forçando a inclusão do éxon 7 e restabelecendo a produção da proteína SMN funcional indispensável à sobrevivência dos neurônios da medula."),

        # 52
        ("A Lei de Patentes brasileira (Lei Federal nº 9.279/1996), em consonância com a jurisprudência internacional sobre propriedade intelectual em biotecnologia, estabelece uma distinção imperativa entre 'invenção' e 'descoberta de elementos naturais'. De acordo com o Artigo 10 dessa lei, o que NÃO pode ser patenteado no Brasil?",
         ["O todo ou parte de seres vivos naturais e materiais biológicos encontrados na natureza, inclusive o genoma ou germoplasma de qualquer espécie viva, e os processos biológicos puramente naturais.",
          "Máquinas agrícolas automatizadas desenvolvidas por indústrias nacionais de tratores.",
          "Processos químicos industriais de síntese de polímeros plásticos recicláveis.",
          "Equipamentos eletrônicos de sequenciamento genético por nanoporos.",
          "Medicamentos sintéticos totalmente sintetizados em laboratórios farmacêuticos."],
         "A",
         "Compreender os limites da patenteabilidade biológica no Brasil: elementos da natureza (genes naturais, sequências de DNA humano, plantas ou animais selvagens) são descobertas e patrimônio comum, não invenções.",
         "Diferenciar a matéria patenteável: apenas processos biotecnológicos modificados pelo intelecto humano que envolvam atividade inventiva e aplicação industrial que não contrariem a ordem pública e moral podem ser objeto de patente, barrando a apropriação predatória de genes naturais de espécies nativas."),

        # 53
        ("No tratamento de queimaduras corporais graves de terceiro grau com perda total da espessura da pele, a bioengenharia de tecidos desenvolveu curativos biológicos e enxertos tridimensionais utilizando a pele de tilápia-do-nilo (*Oreochromis niloticus*) descelularizada e esterilizada por radiação gama. A utilização biomédica da pele desse peixe fundamenta-se biofisicamente em:",
         ["Sua elevada concentração de colágeno tipos I e III com alta resistência à tração e excelente umidade que mimetiza a matriz dérmica humana, acelerando a cicatrização, reduzindo a dor e evitando trocas dolorosas de curativos.",
          "Sua capacidade de realizar fotossíntese sobre as feridas queimadas do paciente.",
          "A presença de escamas ósseas que blindam o paciente contra radiações solares infravermelhas.",
          "A liberação contínua de antibióticos químicos industriais nas artérias musculares.",
          "A transformação da derme do peixe em células musculares cardíacas ativas."],
         "A",
         "Compreender a inovação médica desenvolvida por pesquisadores do Ceará (Universidade Federal do Ceará - UFC): a pele de tilápia possui colágeno estruturado e propriedades de barreira hidrofílica excelentes.",
         "Explicar a biocompatibilidade clínica: após esterilização radiológica contra microrganismos, a matriz acelular adere à lesão atuando como uma derme temporária biológica que diminui a perda de líquidos e a contaminação bacteriana com alta aceitação tecidual humana."),

        # 54
        ("Considere a tecnologia de Vacinas de Vetor Viral Não Replicante (como as vacinas da Oxford/AstraZeneca e Johnson & Johnson contra a COVID-19). Um adenovírus inofensivo de chimpanzé geneticamente modificado para ser incapaz de se replicar em células humanas é utilizado como um 'cavalo de Troia' microscópico. A função biológica desse vetor é:",
         ["Transportar o gene de DNA codificador da proteína Spike do coronavírus para o interior do núcleo da célula humana, onde o gene é transcrito em mRNA e traduzido nos ribossomos para induzir imunidade humoral e celular protetora.",
          "Destruir todos os vírus que estiverem circulando na corrente sanguínea do paciente por fagocitose.",
          "Injetar adenovírus vivos na corrente sanguínea para causar febre terapêutica contínua.",
          "Substituir o DNA nuclear do paciente pelo genoma de primatas africanos.",
          "Neutralizar o oxigênio celular para paralisar temporariamente as funções celulares."],
         "A",
         "Compreender a plataforma de vetores adenovirais: o adenovírus modificado serve exclusivamente como veículo de entrega de DNA (cápsula delivery).",
         "Explicar a cascata imunológica: ao penetrar na célula hospedeira, o DNA da proteína Spike é transcrito no núcleo em mRNA pelo maquinário celular, migra para o citoplasma e é traduzido em antígenos Spike que acionam linfócitos B (anticorpos neutralizantes) e linfócitos T citotóxicos sem causar doença."),

        # 55
        ("Na agricultura sustentável, o controle biológico de pragas utiliza organismos vivos (predadores, parasitoides ou fungos entomopatogênicos) para controlar insetos nocivos sem aplicação de inseticidas químicos. Um exemplo amplamente utilizado no Brasil é a liberação inundativa da microvespa parasitóide *Trichogramma pretiosum* em lavouras de milho e soja. A ação biológica dessa microvespa consiste em:",
         ["Parasitar e depositar seus próprios ovos no interior dos ovos das lagartas pragas (como a Helicoverpa), impedindo que as lagartas eclodam e destruam as folhas da lavoura.",
          "Devorar mecanicamente as espigas de milho maduras para acelerar o processo de colheita.",
          "Injetar toxinas químicas que dissolvem o solo ao redor das raízes de ervas daninhas.",
          "Polinizar flores exclusivamente durante as noites de geada de inverno no sul do país.",
          "Mudar a coloração das folhas de milho para tons azulados que espantam pássaros."],
         "A",
         "Compreender o parasitoidismo no Manejo Integrado de Pragas (MIP): Trichogramma é um parasitoide de ovos de lepidópteros de alta especificidade biológica.",
         "Explicar a eficiência agronômica: ao colocar seus ovos dentro do ovo da praga, a larva da vespa consome o embrião da lagarta antes que ele nasça e cause desfolha, eliminando a praga no estágio inicial sem contaminar o ecossistema com defensivos sintéticos."),

        # 56
        ("A técnica de Eletroporação de Células consiste na aplicação de pulsos elétricos breves de alta voltagem em uma suspensão contendo células e moléculas de DNA exógeno. Qual é o fenômeno físico na membrana plasmática que viabiliza a entrada do material genético na célula durante esse procedimento de engenharia genética?",
         ["A desestabilização e abertura temporária de microporos reversíveis na bicamada lipídica da membrana celular pela diferença de potencial elétrico, permitindo a entrada passiva de moléculas de DNA.",
          "A quebra irreversível e definitiva de todos os fosfolipídios com dissolução total da célula.",
          "A fusão forçada do núcleo celular com os ribossomos da parede externa.",
          "A evaporação instantânea da água intracelular que atrai o DNA por vácuo mecânico.",
          "A atração eletrostática que solidifica o citoplasma em um bloco mineral impermeável."],
         "A",
         "Compreender o mecanismo biofísico da eletroporação: campos elétricos transitórios superam a rigidez dielétrica da membrana plasmática fosfolipídica.",
         "Explicar a formação de poros hidrofílicos: criam-se microporos transitórios com permeabilização temporária que permite a macromoléculas polares e carregadas negativamente (como plasmídeos e oligonucleotídeos) cruzar a barreira de membrana antes do fechamento espontâneo dos poros."),

        # 57
        ("A Síndrome de Lynch é uma doença hereditária que predispõe ao câncer de intestino causada por mutações em genes de reparo do DNA. Uma mulher de 28 anos, assintomática, cujo pai faleceu precocemente de câncer colorretal, realiza um teste de sequenciamento genético preventivo que comprova que ela herdou a mutação patogênica no gene MSH2. Diante desse diagnóstico preditivo, qual é a conduta médica e bioética orientada?",
         ["Instituir um programa de vigilância clínica precoce personalizada (como colonoscopias periódicas anuais a partir dos 20-25 anos) e oferecer aconselhamento genético para familiares, salvando sua vida através da remoção profilática de pólipos pré-cancerosos antes que se tornem tumores malignos.",
          "Encaminhar a paciente imediatamente para uma cirurgia de transplante de coração de emergência.",
          "Isolar a paciente em uma enfermaria de doenças infecciosas contagiosas por tempo indeterminado.",
          "Prescrever antibióticos bactericidas em doses cavalares para neutralizar o gene MSH2.",
          "Descartar o resultado do teste genético para não causar estresse emocional desnecessário."],
         "A",
         "Compreender o valor da medicina preventiva personalizada: testes genéticos preditivos em oncogenética identificam indivíduos de alto risco hereditário antes do surgimento clínico de tumores.",
         "Concluir o benefício clínico segundo a bioética: rastreamento colonoscópico precoce detecta e extirpa lesões polipoides em estágio pré-invasivo, reduzindo em mais de 70% a mortalidade por câncer em portadores da Síndrome de Lynch, evidenciando o triunfo do diagnóstico genético aliado à autonomia e beneficência médica."),

        # 58
        ("A utilização da bactéria *Agrobacterium tumefaciens* é um dos métodos clássicos mais eficientes de transgenia em plantas dicotiledôneas. Na natureza, essa bactéria de solo causa a doença da galha-da-coroa ao transferir um segmento de seu plasmídeo Ti (o T-DNA) para o núcleo da célula vegetal. Como os biotecnologistas utilizam esse mecanismo natural na engenharia genética agrícola?",
         ["Eles 'desarmam' o plasmídeo Ti removendo os genes bacterianos causadores do tumor e inserem no lugar o gene de interesse agronômico desejado, utilizando a bactéria como um veículo de entrega natural para integrar estavelmente o novo gene no cromossomo da planta.",
          "Eles infectam as lavouras para matar todas as plantas da plantação com tumores massivos.",
          "Eles transformam as bactérias em partículas de poeira radioativa que fertilizam o solo.",
          "Eles utilizam a bactéria para colorir as folhas de alface com pigmentos fosforescentes de vaga-lumes.",
          "Eles fundem a bactéria com minhocas para acelerar a drenagem de águas pluviais."],
         "A",
         "Compreender o sistema de Agrobacterium como vetor natural: A. tumefaciens é uma engenheira genética natural capaz de transferir DNA entre reinos (de bactéria para planta).",
         "Explicar a engenharia do plasmídeo Ti desarmado: cientistas substituem os oncogenes e genes de opina da região do T-DNA pelo gene de interesse (ex: resistência a insetos ou estresse hídrico) e um gene marcador, preservando as sequências de borda reconhecidas pela maquinaria de transferência vir, resultando em plantas transgênicas férteis sem formação de galhas."),

        # 59
        ("A utilização de nanopartículas lipídicas (LNPs) como carreadores em formulações farmacêuticas de vacinas de RNA mensageiro resolveu um obstáculo molecular histórico que impedia a utilização clínica do mRNA há décadas. Qual é esse obstáculo biofísico que tornava o mRNA puro inviável para aplicação direta no corpo?",
         ["O RNA mensageiro nu de fita simples é uma molécula altamente instável que seria degradada em fração de segundos por enzimas ribonucleases (RNases) abundantes nos tecidos corporais humanos antes de conseguir cruzar a membrana celular carregada negativamente.",
          "O mRNA puro congela instantaneamente a temperatura ambiente de 25 graus Celsius.",
          "O mRNA possui densidade metálica pesada que afundaria os vasos sanguíneos no leito muscular.",
          "O mRNA humano não possui pontes de hidrogênio e evapora em contato com o oxigênio.",
          "O mRNA puro reage com a queratina do músculo explodindo em chamas de calor."],
         "A",
         "Analisar as barreiras à entrega de mRNA terapêutico: o mRNA nu é hidrofílico, policatiônico e extremamente instável, sendo clivado quase instantaneamente por RNases extracelulares ubíquas.",
         "Explicar a função protetora das LNPs: as nanopartículas lipídicas encapsulam e blindam o mRNA contra degradação enzimática e, por sua natureza lipofílica, fundem-se à membrana plasmática das células humanas por endocitose, liberando o mRNA diretamente no citosol para tradução imediata nos ribossomos."),

        # 60
        ("Em um comitê de ética hospitalar, debate-se a destinação de embriões humanos supranumerários criopreservados resultantes de ciclos de fertilização in vitro que foram abandonados pelos genitores há mais de cinco anos e sem contato. À luz dos marcos legais da Lei de Biossegurança brasileira e dos princípios de Bioética de Beauchamp e Childress, qual destinação é juridicamente válida e eticamente respaldada para esses embriões inviáveis ou descontinuados?",
         ["A doação consentida para pesquisas científicas regulamentadas com células-tronco embrionárias pluripotentes voltadas à medicina regenerativa ou o descarte ético seguro, vedada qualquer comercialização, implantação reprodutiva clandestina ou edição eugenista.",
          "A venda leiloada dos embriões para clínicas particulares de estética facial.",
          "A implantação obrigatória dos embriões em qualquer mulher internada no hospital sem seu consentimento.",
          "O congelamento eterno compulsory com cobrança de multas confiscatórias da família.",
          "A transferência dos embriões para laboratórios de armas biológicas governamentais."],
         "A",
         "Compreender a regulamentação do Artigo 5º da Lei 11.105/2005 e do STF: autoriza a utilização de embriões inviáveis ou congelados há mais de 3 anos para fins de pesquisa e terapia celular com consentimento dos genitores.",
         "Concluir à luz dos princípios bioéticos: essa destinação cumpre o princípio da Beneficência (gerar conhecimento para cura de patologias graves como Parkinson e lesões medulares) e da Não Maleficência, rejeitando taxativamente qualquer mercantilização, clonagem humana ou desrespeito à dignidade da vida.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Biotecnologia e bioética"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI13"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-13-biotecnologia-transgenicos-bioetica/ebooks/ef09ci13.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "biotecnologia"')
    linhas.append('  - "DNA recombinante"')
    linhas.append('  - "transgênicos"')
    linhas.append('  - "CRISPR-Cas9"')
    linhas.append('  - "clonagem reprodutiva e terapêutica"')
    linhas.append('  - "bioética"')
    linhas.append('  - "Lei de Biossegurança"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "ALBERTS, Bruce et al. Biologia Molecular da Célula. 6. ed. Porto Alegre: Artmed, 2017."')
    linhas.append('  - "BRASIL. Lei nº 11.105, de 24 de março de 2005. Lei de Biossegurança. Diário Oficial da União, Brasília, DF, 2005."')
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "DOUDNA, Jennifer A.; STERNBERG, Samuel H. A Fenda na Criação: A Edição Genética e o Poder Impensável de Controlar a Evolução. Rio de Janeiro: Intrínseca, 2018."')
    linhas.append('  - "GRIFFITHS, Anthony J. F. et al. Introdução à Genética. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: A Revolução da Biotecnologia e a Bioética\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI13 | dificuldade: basico | objeto: Biotecnologia e bioética -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI13 | dificuldade: intermediario | objeto: Biotecnologia e bioética -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI13 | dificuldade: dificil | objeto: Biotecnologia e bioética -->")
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
    linhas.append("- ALBERTS, Bruce et al. **Biologia Molecular da Célula**. 6. ed. Porto Alegre: Artmed, 2017.")
    linhas.append("- BRASIL. **Lei nº 11.105, de 24 de março de 2005**. Lei de Biossegurança. Diário Oficial da União, Brasília, DF, 28 mar. 2005.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- DOUDNA, Jennifer A.; STERNBERG, Samuel H. **A Fenda na Criação: A Edição Genética e o Poder Impensável de Controlar a Evolução**. Rio de Janeiro: Intrínseca, 2018.")
    linhas.append("- GRIFFITHS, Anthony J. F. et al. **Introdução à Genética**. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 13!")

if __name__ == "__main__":
    main()
