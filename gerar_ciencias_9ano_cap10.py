# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 10
Objeto de Conhecimento: Ideias evolucionistas: Lamarck e Darwin
Habilidade BNCC: EF09CI10
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Qual é a definição científica aceita pela biologia contemporânea para o conceito de evolução biológica?",
         ["O processo contínuo de modificação e diversificação das espécies ao longo do tempo através das gerações a partir de ancestrais comuns.",
          "A transformação abrupta e intencional de um animal em outro durante sua fase de crescimento individual.",
          "A marcha linear e inevitável de todos os seres vivos em direção à perfeição física absoluta.",
          "O surgimento espontâneo de novas espécies a partir de matéria orgânica em decomposição.",
          "A preservação estática e inalterada de todos os organismos desde a criação inicial da Terra."],
         "A",
         "A evolução biológica expressa a descendência com modificação das populações ao longo das eras geológicas a partir de ancestrais comuns."),

        # 2
        ("Qual naturalista francês publicou em 1809 a obra 'Filosofia Zoológica', tornando-se o pioneiro a apresentar uma teoria sistemática sobre a evolução das espécies?",
         ["Jean-Baptiste Lamarck.",
          "Charles Darwin.",
          "Gregor Mendel.",
          "Carl von Linné (Lineu).",
          "Georges Cuvier."],
         "A",
         "Lamarck formulou a primeira teoria transformista coerente em 1809, propondo a evolução contra o fixismo vigente."),

        # 3
        ("Em que consiste a denominada 'Lei do Uso e Desuso' formulada na teoria evolutiva de Jean-Baptiste Lamarck?",
         ["O uso frequente e contínuo de um órgão fortalece-o e desenvolve-o, enquanto a falta de uso prolongada atrofia-o gradualmente.",
          "Os organismos escolhem conscientemente quais genes serão transmitidos aos seus descendentes meióticos.",
          "O ambiente seleciona exclusivamente os animais mais agressivos e musculosos da alcateia.",
          "A reprodução sexuada mistura os fluidos corporais gerando filhos com caracteres intermediários fixos.",
          "As espécies permanecem imutáveis ao longo do tempo independentemente do esforço físico diário."],
         "A",
         "A Lei do Uso e Desuso propunha que a solicitação mecânica constante desenvolvia o órgão e a ausência de uso provocava sua atrofia."),

        # 4
        ("Segundo o postulado lamarckista da 'Herança dos Caracteres Adquiridos', o que ocorreria com as modificações corporais desenvolvidas por um organismo ao longo de sua vida?",
         ["Seriam automaticamente transmitidas aos seus descendentes biológicos através da reprodução.",
          "Seriam eliminadas imediatamente pelo sistema imunológico antes da fecundação.",
          "Ficariam restritas apenas aos descendentes do sexo masculino em todas as gerações.",
          "Desapareceriam completamente assim que o indivíduo atingisse a velhice.",
          "Seriam substituídas por fósseis de calcário formados no tecido ósseo."],
         "A",
         "Lamarck acreditava que as alterações somáticas adquiridas em vida por uso ou desuso eram transmitidas à geração seguinte."),

        # 5
        ("Qual experimento biológico clássico conduzido pelo pesquisador August Weismann no final do século XIX refutou categoricamente a hipótese lamarckista da herança dos caracteres adquiridos?",
         ["Cortar a cauda de ratos por mais de vinte gerações consecutivas em laboratório, observando que todos os filhotes continuavam nascendo com caudas normais.",
          "Cruzar ervilhas de sementes verdes e amarelas em canteiros de mosteiro.",
          "Cultivar bactérias em frascos de vidro com caldos nutritivos esterilizados.",
          "Colocar mariposas claras e escuras sobre troncos de árvores pintados de branco.",
          "Injetar veneno de serpente em cavalos para produzir soro antiofídico."],
         "A",
         "Weismann demonstrou que amputações somáticas (cortar a cauda dos ratos) não alteram o plasma germinativo, de modo que os filhotes sempre nasciam com cauda íntegra."),

        # 6
        ("A bordo de qual navio hidrográfico britânico o jovem naturalista Charles Darwin realizou uma expedição de circum-navegação científica ao redor do mundo entre 1831 e 1836?",
         ["HMS Beagle.",
          "HMS Titanic.",
          "Santa Maria.",
          "Nautilus.",
          "Mayflower."],
         "A",
         "Darwin viajou como naturalista a bordo do HMS Beagle, explorando a América do Sul, a Austrália e o arquipélago de Galápagos."),

        # 7
        ("Qual arquipélago vulcânico situado no Oceano Pacífico equatoriano foi decisivo para os estudos de Charles Darwin sobre a especiação de tartarugas terrestres e tentilhões?",
         ["Ilhas Galápagos.",
          "Ilhas Canárias.",
          "Arquipélago de Fernando de Noronha.",
          "Ilhas Malvinas.",
          "Ilhas Baleares."],
         "A",
         "As Ilhas Galápagos abrigavam fauna endêmica adaptada às condições de cada ilha, fornecendo pistas vitais para a teoria da seleção natural."),

        # 8
        ("Qual ensaio socioeconômico sobre o crescimento geométrico da população humana frente ao crescimento aritmético dos alimentos influenciou Charles Darwin a conceber a 'luta pela existência' na natureza?",
         ["O 'Ensaio sobre o Princípio da População', de Thomas Malthus.",
          "A 'Riqueza das Nações', de Adam Smith.",
          "O 'Contrato Social', de Jean-Jacques Rousseau.",
          "O 'Discurso sobre o Método', de René Descartes.",
          "O 'Capital', de Karl Marx."],
         "A",
         "A obra demográfica de Thomas Malthus inspirou Darwin a perceber que os recursos limitados forçam uma competição constante pela sobrevivência entre os seres vivos."),

        # 9
        ("Qual mecanismo evolutivo central postulado por Charles Darwin e Alfred Wallace explica a adaptação dos seres vivos às condições do meio ambiente?",
         ["Seleção Natural.",
          "Uso e desuso intencional.",
          "Geração espontânea contínua.",
          "Deriva radioativa continental.",
          "Herança dos caracteres somáticos adquiridos."],
         "A",
         "A Seleção Natural é o mecanismo diretor da evolução, favorecendo a sobrevivência e reprodução dos organismos mais adaptados ao ambiente."),

        # 10
        ("Qual naturalista britânico, trabalhando no arquipélago Malaio, chegou de forma totalmente independente à mesma teoria da evolução por seleção natural em 1858?",
         ["Alfred Russel Wallace.",
          "Charles Lyell.",
          "Joseph Hooker.",
          "Thomas Henry Huxley.",
          "Richard Owen."],
         "A",
         "Alfred Russel Wallace concebeu de maneira independente o princípio da seleção natural, comunicando suas conclusões a Darwin em 1858."),

        # 11
        ("Em qual ano histórico foi publicada a obra-prima fundadora da biologia evolutiva moderna de Charles Darwin, 'A Origem das Espécies'?",
         ["1859.",
          "1809.",
          "1900.",
          "1953.",
          "1776."],
         "A",
         "A obra 'A Origem das Espécies por Meio da Seleção Natural' foi publicada por Charles Darwin em 24 de novembro de 1859."),

        # 12
        ("Qual é a diferença primordial entre a visão de Lamarck e a de Darwin sobre o papel desempenhado pelo meio ambiente na evolução biológica?",
         ["Para Lamarck o meio ambiente induz e força as modificações nos organismos; para Darwin o meio ambiente atua como filtro selecionando as variações pré-existentes.",
          "Para Darwin o meio ambiente altera o genoma dos animais por telepatia; para Lamarck o ambiente é totalmente inerte.",
          "Lamarck afirmava que as espécies nunca mudam, enquanto Darwin dizia que elas mudam a cada eclipse lunar.",
          "Ambos tinham visões idênticas, discordando apenas sobre o tempo de gestação das baleias.",
          "Para Darwin o ambiente cria órgãos novos conforme a necessidade, enquanto Lamarck defendia a seleção dos mais fortes."],
         "A",
         "No lamarckismo o ambiente é indutor direto da mudança adaptativa; no darwinismo o ambiente é um agente seletivo de variações pré-existentes."),

        # 13
        ("Como se denominam os restos ou vestígios mineralizados preservados em rochas sedimentares de organismos que habitaram o planeta Terra em eras geológicas passadas?",
         ["Fósseis.",
          "Metamorfismos.",
          "Magmas vulcânicos.",
          "Sedimentos calcários puros.",
          "Cristais de quartzo hialino."],
         "A",
         "Fósseis são testemunhos materiais da vida do passado preservados em rochas (ossos, dentes, conchas, pegadas ou impressões)."),

        # 14
        ("O fóssil do Archaeopteryx, que possuía cauda óssea com vértebras, dentes na boca e penas nas asas, é considerado um célebre exemplo de:",
         ["Fóssil de transição evolutiva entre répteis dinossauros e aves.",
          "Fóssil de mamífero marinho carnívoro gigante.",
          "Mineral formado pela fusão de lava vulcânica recente.",
          "Organismo vegetal marinho petrificado em carvão.",
          "Fóssil falso esculpido na Idade Média."],
         "A",
         "O Archaeopteryx combina traços anatômicos típicos de répteis dinossauros e aves modernas, ilustrando a transição filogenética."),

        # 15
        ("Como são denominadas na anatomia comparada as estruturas biológicas em espécies distintas que compartilham a mesma origem embrionária e óssea ancestral, embora possam desempenhar funções diferentes na vida adulta?",
         ["Órgãos homólogos.",
          "Órgãos análogos.",
          "Órgãos vestigiais.",
          "Órgãos anômalos.",
          "Órgãos atróficos."],
         "A",
         "Órgãos homólogos resultam de divergência evolutiva a partir de um ancestral comum, compartilhando plano estrutural e origem embriológica básica."),

        # 16
        ("O braço humano, a pata dianteira do cavalo, a nadadeira peitoral da baleia e a asa do morcego compartilham exatamente a mesma organização óssea básica herdada de um ancestral comum. Essas estruturas são classificadas como:",
         ["Homólogas, resultantes de divergência evolutiva.",
          "Análogas, resultantes de convergência adaptativa.",
          "Vestigiais, que perderam totalmente sua função mecânica.",
          "Artificiais, induzidas pela seleção feita por agricultores.",
          "Acidentais, geradas por recombinações cromossômicas sem parentesco."],
         "A",
         "Compartilhar a mesma anatomia óssea fundamental (úmero, rádio, ulna, carpo) denota homologia e ancestralidade comum."),

        # 17
        ("As asas de uma ave e as asas de uma borboleta desempenham a mesma função biológica (o voo), mas possuem origens embriológicas e anatômicas totalmente distintas. Essas estruturas são denominadas:",
         ["Órgãos análogos, resultantes de convergência evolutiva.",
          "Órgãos homólogos, resultantes de ancestralidade direta recente.",
          "Estruturas vestigiais, que não possuem utilidade funcional.",
          "Órgãos mutantes, derivados de radiações ionizantes solares.",
          "Anomalias congênitas, restritas a climas tropicais úmidos."],
         "A",
         "Órgãos análogos desempenham funções semelhantes por adaptação ao mesmo meio (convergência), mas possuem origens embriológicas diferentes."),

        # 18
        ("No corpo humano, o apêndice cecal vermiforme e o cóccix são estruturas que perderam sua função ancestral original e encontram-se reduzidas, sendo denominadas:",
         ["Estruturas vestigiais.",
          "Órgãos análogos.",
          "Cromátides homólogas.",
          "Centrossomos atróficos.",
          "Loci mutagênicos."],
         "A",
         "Estruturas vestigiais são resquícios anatômicos atrofiados que eram funcionais em ancestrais evolutivos remotos."),

        # 19
        ("Ao comparar o DNA e a sequência de aminoácidos de proteínas homólogas (como o citocromo c e a hemoglobina) entre humanos e chimpanzés, constata-se uma similaridade molecular de quase 99%. Essa evidência comprova:",
         ["Um parentesco evolutivo muito próximo e o compartilhamento de um ancestral comum recente.",
          "Que os chimpanzés foram gerados em laboratório a partir de células humanas.",
          "Que o homem descende diretamente dos macacos modernos atuais.",
          "Que o código genético se modifica a cada geração de mamíferos.",
          "Que os chimpanzés comem os mesmos alimentos que os humanos."],
         "A",
         "O elevado grau de homologia molecular no DNA e nas proteínas atesta uma divergência filogenética muito recente a partir de um ancestral comum."),

        # 20
        ("Qual afirmação expressa com fidelidade a postura de Charles Darwin a respeito da origem evolutiva da espécie humana?",
         ["Os seres humanos e os grandes primatas africanos compartilham um ancestral comum extinto que viveu há milhões de anos.",
          "O ser humano descende diretamente do chimpanzé contemporâneo existente nos zoológicos.",
          "A espécie humana surgiu por mutação instantânea de um gorila adulto na savana.",
          "Os seres humanos foram criados de forma totalmente isolada e não possuem parentesco com os demais animais.",
          "A evolução humana encerrou-se definitivamente na Pré-História sem deixar vestígios genéticos."],
         "A",
         "A evolução humana não é descendência de macacos modernos, mas divergência de linhagens irmãs a partir de um ancestral comum primata.")
    ]

    questoes_intermediarias = [
        # 21
        ("O caso do melanismo industrial das mariposas da espécie Biston betularia na Inglaterra do século XIX é um exemplo emblemático da seleção natural em tempo real. Por que a proporção de mariposas de cor escura aumentou expressivamente nas áreas industrializadas?",
         ["A fuligem das fábricas escureceu os troncos das árvores, fazendo com que as mariposas claras ficassem muito visíveis aos pássaros predadores e fossem predadas mais intensamente que as escuras camufladas.",
          "A fumaça do carvão forçou as mariposas claras a absorverem fuligem para transformar seus genes em pretos.",
          "As mariposas escuras desenvolveram asas maiores por esforço contínuo de voar contra o vento das chaminés.",
          "O calor liberado pelas caldeiras matou todos os embriões das mariposas de coloração clara.",
          "As mariposas claras migraram todas para outros países da Europa fugindo da poluição urbana."],
         "A",
         "A poluição por fuligem alterou o substrato de camuflagem (árvores), favorecendo a sobrevivência diferencial das mariposas escuras contra pássaros predadores."),

        # 22
        ("Como Jean-Baptiste Lamarck explicaria originalmente o surgimento do pescoço longo nas girafas atuais?",
         ["Ancestrais de pescoço curto esticavam constantemente o pescoço para alcançar as folhas do topo das copas; pelo uso contínuo, o pescoço alongou-se ligeiramente e essa característica adquirida foi transmitida aos filhotes sucessivamente.",
          "Girafas de pescoço longo sempre existiram prontas e imutáveis desde a origem da Terra.",
          "Houve uma mutação genética induzida por radiação solar cósmica nos cromossomos de um único macho reprodutor.",
          "As girafas nasciam com variações aleatórias no pescoço e aquelas com pescoço mais longo sobreviveram melhor às secas.",
          "As girafas fêmeas escolhiam machos de pernas longas gerando cruzamentos artificiais selecionados por criadores."],
         "A",
         "A hipótese lamarckista postulava o esforço contínuo (uso) esticando o pescoço e a transmissão dessa alteração adquirida à progênie."),

        # 23
        ("Como Charles Darwin explicou o fato de as girafas modernas possuírem pescoço longo, sob a ótica da Seleção Natural?",
         ["Na população ancestral já existia variabilidade natural no comprimento do pescoço; em períodos de escassez alimentar, os indivíduos com pescoço ligeiramente mais longo alcançavam folhas mais altas, sobreviviam mais e deixavam maior número de descendentes com essa característica.",
          "O esforço diário das girafas esticou seus ossos cervicais e alterou o DNA de suas células germinativas.",
          "As girafas alimentavam-se exclusivamente de gramíneas rasteiras e o pescoço cresceu por desuso das vértebras.",
          "O clima seco da savana gerou mutações intencionais que aumentaram o número de vértebras cervicais das girafas.",
          "As girafas de pescoço curto transformaram-se instantaneamente em zebras para evitar a extinção."],
         "A",
         "No modelo darwiniano a variabilidade de pescoço pré-existia na população; a escassez alimentar selecionou os indivíduos mais aptos (pescoço longo), que se reproduziram mais."),

        # 24
        ("Quando uma pessoa utiliza antibióticos de forma incorreta ou interrompe o tratamento antes do prazo estipulado pelo médico, cepas de bactérias resistentes podem proliferar. Qual explicação expressa o mecanismo evolutivo darwiniano desse fenômeno médico?",
         ["O antibiótico não induziu a resistência; ele atuou como agente seletivo que eliminou as bactérias sensíveis, permitindo que as raras bactérias já portadoras de mutações de resistência pré-existentes sobrevivessem e se multiplicassem.",
          "As bactérias aprenderam a neutralizar o antibiótico por esforço contínuo e passaram essa habilidade às filhas.",
          "O antibiótico penetrou nas bactérias e transformou seus ribossomos em enzimas de imunidade adquirida.",
          "A baixa temperatura do corpo humano faz com que os antibióticos percam a eficácia após 48 horas.",
          "As bactérias sensíveis sofreram mutações induzidas pelo remédio para se tornarem resistentes."],
         "A",
         "O antibiótico exerce pressão seletiva sobre a variabilidade pré-existente da população bacteriana, selecionando clones mutantes resistentes."),

        # 25
        ("Ao visitar as diferentes ilhas do arquipélago de Galápagos, Darwin catalogou 13 espécies de tentilhões que divergiam no formato do bico. Essa diversificação anatômica de uma única espécie ancestral imigrante em múltiplos nichos ecológicos especializados é um exemplo de:",
         ["Radiação adaptativa (divergência evolutiva).",
          "Convergência adaptativa (analogia).",
          "Fixismo geológico continental.",
          "Herança de caracteres somáticos adquiridos.",
          "Fossilização instantânea por calcificação."],
         "A",
         "A ocupação de diferentes nichos tróficos (sementes duras, insetos, cactos) a partir de uma linhagem fundadora comum exemplifica a radiação adaptativa."),

        # 26
        ("Tubarões (peixes cartilaginosos) e golfinhos (mamíferos marinhos) pertencem a classes de vertebrados amplamente distintas, mas compartilham corpos hidrodinâmicos fusiformes semelhantes e nadadeiras dorsais estabilizadoras. Esse fenômeno é explicado evolutivamente por:",
         ["Convergência evolutiva, na qual a pressão seletiva do mesmo ambiente aquático favoreceu formas anatômicas hidrodinâmicas semelhantes em linhagens sem parentesco recente direto.",
          "Homologia direta, pois golfinhos e tubarões descendem de um ancestral tetrápode terrestre recente.",
          "Deriva genética aleatória provocada pelo aumento da salinidade dos oceanos.",
          "Herança do uso contínuo das escamas que transformaram o pelo dos golfinhos em cartilagem.",
          "Mutação induzida pela ingestão contínua de algas microscópicas planctônicas."],
         "A",
         "Estruturas análogas com corpo fusiforme resultam de convergência adaptativa diante das mesmas pressões físicas de locomoção na água."),

        # 27
        ("Qual foi a grande lacuna teórica na formulação original da teoria de Charles Darwin em 1859, que só pôde ser respondida no século XX com o nascimento da genética molecular?",
         ["Darwin não conseguia explicar a origem primária da variabilidade biológica entre os indivíduos nem os mecanismos moleculares de herança das características aos descendentes.",
          "Darwin não sabia que os animais necessitavam de oxigênio gasoso para realizar respiração celular.",
          "Darwin desconhecia a existência de fósseis e acreditava que a Terra tinha apenas seis mil anos de idade.",
          "Darwin afirmava que todas as plantas eram incapazes de se reproduzir sexuadamente.",
          "Darwin supunha que as tartarugas marinhas não pertenciam ao grupo dos vertebrados."],
         "A",
         "Darwin desconhecia os trabalhos de Mendel, a estrutura do DNA e as mutações gênicas, não sabendo como a variabilidade surgia e era herdada."),

        # 28
        ("Por que a afirmação biológica de que a seleção natural resulta na 'sobrevivência do mais apto' NÃO deve ser confundida com a 'vitória do mais forte ou do mais agressivo'?",
         ["Porque na evolução a aptidão biológica (fitness) mede-se pela capacidade reprodutiva de deixar descendentes férteis no ambiente específico, o que frequentemente favorece a camuflagem, economia de energia ou cooperação social em vez da agressividade bruta.",
          "Porque os animais mais fortes são invariavelmente extintos pelos predadores carnívoros.",
          "Porque na natureza nenhum organismo compete por alimento ou parceiros reprodutivos.",
          "Porque a agressividade atrai predadores voadores que atacam apenas os animais musculosos.",
          "Porque todos os seres vivos possuem exatamente a mesma expectativa de vida e taxa reprodutiva."],
         "A",
         "Aptidão evolutiva é o sucesso reprodutivo diferencial (deixar descendência viável), dependendo de características adaptadas ao nicho e não de força bruta."),

        # 29
        ("A presença de fendas branquiais faríngeas e de uma cauda pós-anal transitória em embriões precoces de peixes, anfíbios, répteis, aves e mamíferos humanos constitui uma sólida evidência de:",
         ["Embriologia comparada, comprovando o parentesco evolutivo e o compartilhamento de um plano corporal derivado de um ancestral comum vertebrado aquático.",
          "Fixismo embrionário, provando que todos os animais se transformam em peixes na fase adulta.",
          "Mutação patológica causada pela ingestão de água contaminada pelas fêmeas grávidas.",
          "Degradação celular provocada pelo atrito do cordão umbilical com a placenta.",
          "Lamarckismo puro, no qual os embriões nadam dentro do útero hipertrofiando guelras temporárias."],
         "A",
         "A semelhança dos estágios ontogenéticos iniciais entre vertebrados (embriologia comparada) evidencia a herança de genes de desenvolvimento ancestral."),

        # 30
        ("Em florestas tropicais úmidas, diversas espécies de insetos inofensivos possuem colorações e desenhos corporais idênticos aos de vespas venenosas ou serpentes corais peçonhentas, afastando pássaros predadores. Essa adaptação evolutiva é denominada:",
         ["Mimetismo batesiano.",
          "Camuflagem criomórfica.",
          "Aposematismo endotérmico.",
          "Comensalismo estrito.",
          "Mutualismo obrigatório."],
         "A",
         "No mimetismo batesiano, uma espécie inofensiva mimetiza o padrão visual de uma espécie tóxica ou perigosa, usufruindo da proteção contra predadores."),

        # 31
        ("Certos anfíbios anuros da família Dendrobatidae possuem cores extremamente berrantes e contrastantes (amarelo vivo, azul elétrico ou vermelho) associadas a toxinas cutâneas mortais. Esse padrão de alerta visual que adverte os predadores sobre a alta toxicidade do animal é chamado de:",
         ["Coloração de advertência (Aposematismo).",
          "Mimetismo mülleriano.",
          "Camuflagem por homogeneidade de fundo.",
          "Dimorfismo sexual forçado.",
          "Evolução reticulada reversa."],
         "A",
         "O aposematismo consiste na exibição de cores vivas e contrastantes que servem de aviso e advertência visual de perigo ou toxicidade aos predadores."),

        # 32
        ("Qual é o motivo pelo qual a aplicação contínua e indiscriminada do mesmo inseticida químico em uma lavoura agrícola de soja costuma perder progressivamente a sua eficácia ao longo das safras?",
         ["A aplicação repetida elimina os insetos suscetíveis e seleciona positivamente os raros indivíduos já portadores de mutações de desintoxicação metabólica, que se reproduzem gerando populações inteiramente resistentes.",
          "O inseticida estimula o sistema nervoso dos insetos tornando-os mais fortes e vorazes.",
          "Os insetos aprendem conscientemente a evitar o contato com as folhas pulverizadas.",
          "O calor do sol neutraliza os compostos químicos do veneno transformando-os em adubo foliar.",
          "O veneno induz os insetos a realizarem metamorfose acelerada para a fase de pupa eterna."],
         "A",
         "A seleção natural atua fixando linhagens de pragas resistentes à medida que os indivíduos vulneráveis são eliminados repetidamente pelo inseticida."),

        # 33
        ("Ao comparar a sequência de 104 aminoácidos da proteína citocromo c humano com a de outros animais, verifica-se que o humano difere em apenas 1 aminoácido em relação ao macaco Rhesus, em 12 aminoácidos em relação ao cavalo e em 44 aminoácidos em relação ao tubarão. O que essa divergência bioquímica crescente demonstra?",
         ["O grau de divergência molecular é proporcional ao tempo geológico decorrido desde o último ancestral comum compartilhado com cada espécie.",
          "O sangue humano não possui afinidade evolutiva com nenhum outro vertebrado.",
          "Os cavalos descendem diretamente dos macacos Rhesus que perderam os dedos.",
          "As proteínas celulares humanas são sintetizadas sem intervenção de aminoácidos essenciais.",
          "Os tubarões sofreram mutações induzidas pelo sal marinho que destruíram seu citocromo c."],
         "A",
         "A diferença no número de aminoácidos funciona como relógio molecular: quanto mais distante o parentesco filogenético, maior o acúmulo de mutações neutras."),

        # 34
        ("Durante uma expedição na Patagônia argentina, Charles Darwin desenterrou fósseis petrificados de Glyptodon (tatus gigantes encouraçados) e de Megatherium (preguiças terrestres gigantes extintas). A semelhança anatômica desses fósseis com as espécies vivas menores de tatus e preguiças atuais que habitavam a mesma região levou Darwin a deduzir a:",
         ["Lei da Sucessão dos Tipos (continuidade biológica espaço-temporal entre fósseis e organismos vivos locais a partir de ancestrais comuns).",
          "Teoria da geração espontânea a partir de carcaças minerais pré-históricas.",
          "Comprovação de que as espécies migram instantaneamente através do centro da Terra.",
          "Inexistência de parentesco entre animais que habitaram continentes diferentes.",
          "Origem alienígena da fauna sul-americana no período Quaternário."],
         "A",
         "A semelhança regional entre fósseis extintos e fauna atual na América do Sul evidenciou a descendência modificada no tempo dentro da mesma região geográfica."),

        # 35
        ("Na ilha de Galápagos de vegetação rasteira abundante, as tartarugas gigantes possuem carapaças em forma de cúpula e pescoço curto. Já nas ilhas áridas, onde o alimento consiste em cactos altos, as tartarugas possuem carapaças em forma de sela de montaria com abertura frontal ampla e pescoço longo. Essa diferenciação fenotípica entre as ilhas reflete:",
         ["Adaptação por seleção natural esculpida pelas pressões alimentares de cada microambiente insular.",
          "A ação de cirurgias plásticas realizadas pelos primeiros marinheiros exploradores.",
          "A alimentação das tartarugas que amoleceu suas carapaças com cálcio mineral.",
          "O desuso da carapaça nas ilhas secas que a transformou em sela de couro.",
          "A chegada de espécies completamente diferentes trazidas por furacões marinhos."],
         "A",
         "A carapaça em sela permite esticar o pescoço para cima para comer cactos nas ilhas secas; carapaça em cúpula protege o pastoreio rasteiro em ilhas úmidas."),

        # 36
        ("Por que a teoria da evolução biológica rejeita categoricamente o conceito de que as espécies vivas evoluem em uma 'escada linear de progresso rumo à perfeição' tendo o ser humano no topo?",
         ["A evolução assemelha-se a uma árvore densamente ramificada (filogenia), na qual todas as espécies vivas contemporâneas estão adaptadas aos seus respectivos nichos, sem hierarquia de superioridade biológica.",
          "Porque os seres humanos são a única espécie do planeta que não possui DNA cromossômico.",
          "Porque as bactérias unicelulares são os organismos mais perfeitos e imortais da biosfera.",
          "Porque a extinção elimina invariavelmente todas as espécies mais complexas a cada século.",
          "Porque a evolução biológica ocorre exclusivamente nos oceanos e nunca em terra firme."],
         "A",
         "A evolução é ramificada (cladogênese), sem teleologia ou meta de 'progresso' humano; cada organismo vivo atual é adaptado com sucesso ao seu meio."),

        # 37
        ("O fenômeno do Darwinismo Social, proposto no século XIX por intelectuais como Herbert Spencer para justificar o imperialismo europeu, a exploração colonial e o racismo com base na 'sobrevivência do mais apto', é julgado pela ciência contemporânea como:",
         ["Uma deturpação ideológica e pseudocientífica que extrapolou indevidamente leis biológicas naturais para justificar opressões sociais humanas sem base científica.",
          "Uma lei matemática exata que comprova a superioridade biológica de certas etnias humanas.",
          "O ápice da teoria da seleção natural plenamente ratificada pela genética molecular atual.",
          "Um protocolo sanitário médico que erradicou doenças infecciosas no continente africano.",
          "Uma teoria botânica que estuda o crescimento de orquídeas e samambaias em estufas."],
         "A",
         "O darwinismo social foi uma apropriação indevida e racista da biologia para legitimar desigualdades sociais, categoricamente rechaçada pela ciência moderna."),

        # 38
        ("Cobras e serpentes são répteis desprovidos de patas. Contudo, em algumas espécies primitivas como jiboias e pítons, encontram-se minúsculos esporões ósseos internos articulados na região pélvica correspondentes a resquícios de fêmur e bacia. Esse fato anatômico comprova que:",
         ["As serpentes descendem de répteis ancestrais com quatro patas (tetrápodes) que sofreram redução e perda locomotora ao longo da evolução.",
          "As serpentes estão desenvolvendo patas novas pelo uso contínuo de esporões na areia.",
          "Os esporões servem para captar sinais de ondas de rádio emitidos pelo sol.",
          "As jiboias resultaram do cruzamento de lagartos com peixes ósseos carnívoros.",
          "Os ossos pélvicos são restos de presas engolidas que não foram digeridas pelo estômago."],
         "A",
         "A presença de vestígios ósseos pélvicos e femorais confirma a descendência de répteis tetrápodes ancestrais."),

        # 39
        ("A seleção artificial praticada por agricultores e criadores de animais há milhares de anos — gerando raças tão contrastantes de cães como o Poodle, o Pastor Alemão e o Chihuahua a partir do lobo cinzento ancestral (*Canis lupus*) — serviu a Charles Darwin como uma analogia fundamental para sustentar que:",
         ["Se o ser humano consegue produzir variedades tão diversas selecionando características favoráveis em poucas gerações, a natureza atuando sobre um tempo imenso produz todas as espécies pela seleção natural.",
          "Todas as raças de cães foram criadas prontas e imutáveis por forças sobrenaturais estáticas.",
          "A seleção feita pelo homem modifica os cromossomos por indução química intencional.",
          "Os animais domésticos não possuem parentesco com os animais selvagens das florestas.",
          "O meio ambiente nunca interfere na sobrevivência ou na reprodução das espécies vivas."],
         "A",
         "A seleção artificial foi o argumento empírico de Darwin no primeiro capítulo de 'A Origem das Espécies' para demonstrar a plasticidade e o poder da seleção cumulativa."),

        # 40
        ("Em populações de insetos que vivem em ilhas oceânicas varridas por ventos marinhos fortíssimos, observa-se uma proporção incomumente elevada de espécies com asas atrofiadas ou ápteras (sem asas). Sob o prisma da seleção natural darwiniana, esse fato explica-se porque:",
         ["Insetos com asas grandes que tentavam voar eram arrastados pelos ventos fortes para o mar e morriam afogados, enquanto insetos sem asas permaneciam no solo, sobreviviam e deixavam descendentes.",
          "O vento frio congelou as asas dos insetos impedindo que suas células germinativas se desenvolvessem.",
          "Os insetos decidiram não usar mais as asas e essa atrofia adquirida foi herdada pelas larvas.",
          "A água salgada do mar atraiu os insetos voadores que se transformaram em camarões marinhos.",
          "A falta de ar atmosférico na ilha impediu que as traqueias dos insetos respirassem."],
         "A",
         "Em ilhas oceânicas ventosas, voar é desvantajoso (arraste para o mar); indivíduos ápteros têm vantagem adaptativa e são selecionados positivamente.")
    ]

    questoes_dificeis = [
        # 41
        ("Considere duas espécies de animais não aparentadas que vivem em habitats aquáticos similares: o Ictiossauro (um réptil marinho extinto da Era Mesozoica) e o Golfinho (um mamífero placentário moderno). Ambos exibem perfil corpóreo fusiforme hidrodinâmico, nadadeiras peitorais em forma de remo e nadadeira caudal vertical ou horizontal. Sob a ótica da biologia evolutiva e da anatomia comparada, como se classificam essas semelhanças morfológicas e qual é o mecanismo que as originou?",
         ["São estruturas análogas decorrentes de Convergência Evolutiva (evolução convergente), na qual pressões seletivas aquáticas análogas selecionaram fenótipos hidrodinâmicos semelhantes em linhagens sem parentesco próximo.",
          "São estruturas homólogas decorrentes de Divergência Evolutiva, comprovando que golfinhos descendem diretamente de ictiossauros mesozoicos.",
          "São órgãos vestigiais sem utilidade funcional que atrofiaram pelo desuso prolongado da locomoção terrestre.",
          "São adaptações decorrentes da transmissão somática de caracteres adquiridos por natação vigorosa contínua.",
          "São anomalias genéticas provocadas por hibridização forçada entre répteis e mamíferos aquáticos."],
         "A",
         "Identificar a filogenia divergente dos grupos: o ictiossauro é um réptil amniota do clado Diapsida extinto, enquanto o golfinho é um mamífero cetáceo do clado Synapsida que descende de quadrúpedes terrestres secundariamente adaptados ao mar.",
         "Explicar a convergência evolutiva: linhagens independentes colonizaram o mesmo ambiente hidrodinâmico; a seleção natural favoreceu de forma independente soluções mecânicas semelhantes para reduzir o arrasto hidrodinâmico na água (analogia por evolução convergente)."),

        # 42
        ("A borboleta monarca (Danaus plexippus) armazena glicosídeos cardiotóxicos em seu organismo obtidos durante a fase de lagarta que a tornam amarga e altamente emética para pássaros predadores. A borboleta vice-rei (Limenitis archippus), que coexiste no mesmo bioma, também é impalatável e tóxica, e desenvolveu um padrão alar de coloração preta e alaranjada praticamente idêntico ao da monarca. Esse fenômeno evolutivo no qual duas ou mais espécies impalatáveis e perigosas compartilham a mesma coloração de advertência é classificado como:",
         ["Mimetismo Mülleriano, no qual ambas as espécies são verdadeiramente tóxicas e compartilham o mesmo sinal de aviso aposemático, acelerando o aprendizado de aversão dos predadores locais.",
          "Mimetismo Batesiano, no qual uma espécie inofensiva e comestível engana predadores imitando uma espécie venenosa.",
          "Camuflagem homotípica, na qual os animais imitam a textura de folhas secas em decomposição.",
          "Mutualismo trófico, no qual as borboletas alimentam ativamente os pássaros da floresta.",
          "Evolução saltatória não adaptativa induzida por compostos químicos pesticidas."],
         "A",
         "Diferenciar os tipos clássicos de mimetismo: no mimetismo batesiano apenas uma das espécies é perigosa (o modelo) e a mímica é inofensiva (parasitismo do sinal).",
         "Identificar o Mimetismo Mülleriano: ambas as espécies (monarca e vice-rei) são impalatáveis e reforçam mutuamente o mesmo sinal de alerta aposemático; como o predador aprende a evitar o padrão após comer indivíduos de qualquer uma das espécies, o custo individual de predação de ambas é reduzido."),

        # 43
        ("Em um arquipélago isolado, um biólogo analisa a morfologia de tentilhões e constata que em uma ilha onde coexistem duas espécies de tentilhões granívoros (Geospiza fortis e Geospiza fuliginosa), as médias dos tamanhos dos bicos são marcadamente distintas (bicos maiores em G. fortis e bicos menores em G. fuliginosa). Em contrapartida, em ilhas onde cada uma das espécies vive completamente isolada da outra, o tamanho médio de seus bicos é intermediário e muito similar. Esse fenômeno ecológico-evolutivo é denominado:",
         ["Deslocamento de Caracteres (Character Displacement), impulsionado pela competição interespecífica por recursos que seleciona a divergência morfológica em simpatria.",
          "Princípio da Exclusão Competitiva com extinção total e imediata de uma das populações.",
          "Deriva genética puramente neutra sem interferência de pressões seletivas de nicho.",
          "Evolução reticulada por hibridização intencional assistida por fatores climáticos.",
          "Herança de caracteres adquiridos pelo esforço de quebrar sementes resistentes."],
         "A",
         "Compreender a competição interespecífica por recursos limitados em simpatria (quando duas espécies convivem na mesma área geográfica): a sobreposição na dieta de sementes gera intensa pressão competitiva mútua.",
         "Explicar o deslocamento de caracteres: indivíduos com bicos divergentes exploram tamanhos de sementes diferentes, diminuindo a sobreposição de nicho e a competição; ao longo das gerações a seleção natural acentua as diferenças anatômicas entre as espécies simpátricas."),

        # 44
        ("Considere a célebre frase do geneticista Theodosius Dobzhansky: 'Nada na biologia faz sentido, a não ser à luz da evolução'. No âmbito da medicina contemporânea e da patologia humana, qual das seguintes condições clínicas ilustra a permanência de um alelo genético letal em homozigose mantido em alta frequência na população devido à pressão de seleção natural de uma doença infecciosa?",
         ["A Anemia Falciforme e sua correlação biogeográfica com a proteção natural de heterozigotos contra a Malária letal.",
          "A Miopia humana condicionada pela leitura em ambientes fechados com luz artificial.",
          "O Raquitismo infantil gerado pela carência crônica de calciferol na alimentação diária.",
          "O Escorbuto decorrente da deficiência nutricional severa de ácido ascórbico em marinheiros.",
          "A Fratura traumática de fêmur provocada por quedas em idosos osteoporóticos."],
         "A",
         "Identificar a causa evolutiva da persistência de alelos deletérios: a anemia falciforme é uma patologia monogênica grave em homozigose (HbS/HbS).",
         "Correlacionar com a seleção natural: o alelo HbS persiste em frequências elevadas em regiões tropicais porque indivíduos heterozigotos (HbA/HbS) possuem hemácias que impedem a proliferação severa do protozoário Plasmodium falciparum, garantindo sobrevivência à malária e consagrando a Vantagem do Heterozigoto."),

        # 45
        ("Ao estudar a evolução dos cetáceos a partir do registro fóssil de mamíferos artiodáctilos terrestres (como o Pakicetus e o Ambulocetus do Eoceno há cerca de 50 milhões de anos), os paleontólogos identificaram a presença de uma estrutura óssea exclusiva do tornozelo: o 'astrágalo com tróclea dupla'. A presença dessa estrutura fóssil comprova indiscutivelmente que:",
         ["As baleias e golfinhos compartilham ancestralidade evolutiva comum direta com ungulados artiodáctilos terrestres (como hipopótamos, camelos e bovinos).",
          "Os cetáceos são peixes ósseos primitivos que desenvolveram pulmões por esforço respiratório.",
          "O astrágalo duplo era uma barbatana utilizada para filtrar krill marinho nas praias primitivas.",
          "Os mamíferos aquáticos foram gerados por clonagem celular a partir de esqueletos de focas.",
          "As baleias descendem exclusivamente de répteis ictiossauros que adquiriram glândulas mamárias."],
         "A",
         "Identificar a sinapomorfia óssea diagnóstica: o astrágalo de tróclea dupla é uma sinapomorfia morfológica exclusiva do grupo dos artiodáctilos.",
         "Concluir o parentesco evolutivo dos cetáceos: a presença do astrágalo de tróclea dupla em fósseis de cetáceos com membros posteriores (como Pakicetus e Ambulocetus) confirmou a hipótese filogenética molecular de que os cetáceos evoluíram de ancestrais artiodáctilos terrestres que regressaram ao mar, sendo os hipopótamos seus parentes vivos mais próximos (clado Cetartiodactyla)."),

        # 46
        ("Em um experimento de biologia evolutiva experimental, uma população clonal homogênea de bactérias Escherichia coli é cultivada em meio mínimo com glicose limitante. Após 2.000 gerações, surgem duas subpopulações morfológicas distintas e estáveis: uma com colônias pequenas de crescimento lento mas com alta eficiência energética, e outra com colônias grandes de crescimento rápido mas com menor rendimento por molécula de glicose. Esse experimento demonstra que:",
         ["A evolução adaptativa e a especiação simpátrica podem ocorrer mesmo a partir de um único clone ancestral por acúmulo de novas mutações espontâneas submetidas à seleção natural.",
          "O meio de cultura gerou mutações intencionais que ensinaram as bactérias a sintetizarem glicose pura.",
          "As bactérias sofreram hibridização meiótica com fungos microscópicos do ar do laboratório.",
          "A evolução biológica só se manifesta em organismos vertebrados diploides superiores.",
          "A ausência de oxigênio destrói o genoma bacteriano provocando degeneração somática irreversível."],
         "A",
         "Avaliar a dinâmica da evolução experimental (como nos experimentos de Richard Lenski com E. coli): mutações espontâneas surgem continuamente na replicação celular sem necessidade de reprodução sexuada.",
         "Concluir sobre a especiação e diversificação de nicho: diferentes mutações conferem estratégias metabólicas alternativas competitivas; a seleção natural atua sobre essas variantes divergentes, propiciando coexistência e divergência populacional mesmo em ambiente uniforme."),

        # 47
        ("Um paleontólogo analisa duas camadas sedimentares sobrepostas em um cânion geológico: na camada inferior mais antiga (Estrato 1) encontram-se fósseis de trilobitas e peixes primitivos sem mandíbula (Agnatha); na camada superior mais jovem (Estrato 2) encontram-se fósseis de dinossauros terópodes e coníferas gimnospermas. O Princípio da Sucessão Faunística e da Superposição Estratigráfica permite deduzir que:",
         ["O Estrato 1 depositou-se cronologicamente antes do Estrato 2, documentando a substituição temporal de faunas marinhas paleozoicas por ecossistemas terrestres mesozoicos mais recentes.",
          "Ambas as camadas formaram-se simultaneamente no mesmo ano durante uma erupção vulcânica única.",
          "O Estrato 2 é mais antigo que o Estrato 1 em decorrência do peso físico das rochas superiores.",
          "Os dinossauros do Estrato 2 transformaram-se diretamente em trilobitas do Estrato 1 por desuso das patas.",
          "Os fósseis não guardam qualquer relação cronológica com a idade real das formações rochosas."],
         "A",
         "Aplicar os princípios geológicos de Nicolau Steno e William Smith: na ausência de dobramentos tectônicos anômalos, os estratos sedimentares inferiores são mais antigos que os superiores.",
         "Correlacionar com a história evolutiva da vida: o registro fóssil preserva a sucessão temporal irreversível da biosfera; formas marinhas primitivas do início da Era Paleozoica precedem a radiação de amniotas terrestres da Era Mesozoica."),

        # 48
        ("A Síndrome da Imunodeficiência Adquirida (AIDS) é causada pelo vírus HIV, um retrovírus que sofre mutações com frequência altíssima em razão dos frequentes erros de emparelhamento cometidos pela enzima Transcriptase Reversa. Essa taxa de mutação extrema confere ao vírus qual vantagem adaptativa contra os tratamentos antirretrovirais e as defesas do sistema imune?",
         ["Produz enorme diversidade e heterogeneidade de variantes virais (quase-espécies) dentro do mesmo paciente, selecionando rapidamente vírus mutantes resistentes a medicamentos antirretrovirais administrados isoladamente.",
          "Impede que o vírus infecte qualquer célula humana com receptores CD4.",
          "Converte as partículas virais em bactérias benéficas que sintetizam anticorpos plasmáticos.",
          "Reduz a replicação viral a zero absoluto quando a temperatura corporal atinge 37 graus Celsius.",
          "Elimina a necessidade de invadir células hospedeiras para realizar o ciclo reprodutivo."],
         "A",
         "Compreender a dinâmica evolutiva de patógenos de alta taxa de mutação: a transcriptase reversa do HIV não possui atividade de revisão (proofreading), gerando milhares de variantes genéticas por dia no paciente.",
         "Explicar a evolução de resistência farmacológica: essa imensa variabilidade pré-existente garante que mutantes resistentes a um fármaco isolado surjam quase inevitavelmente; por essa razão a terapia combinada tríplice ('coquetel antirretroviral') é mandatória, pois a probabilidade de uma mutação simultânea contra três fármacos de alvos distintos é estatisticamente desprezível."),

        # 49
        ("O pássaro cuco-comum (Cuculus canorus) é um parasita de ninhada obrigatório: a fêmea põe seus ovos em ninhos de outras espécies de aves canoras hospedeiras. Ao longo das eras geológicas, os ovos do cuco evoluíram para mimetizar de forma milimétrica os padrões de manchas e cores dos ovos do hospedeiro, enquanto o hospedeiro desenvolveu acuidade visual aprimorada para detectar e ejetar ovos estranhos do ninho. Essa dinâmica recíproca na qual a evolução de uma espécie força a evolução adaptativa da outra é denominada:",
         ["Coevolução e 'Corrida Armamentista Evolutiva' (Hipótese da Rainha Vermelha).",
          "Competição intraespecífica destrutiva por recursos tróficos idênticos.",
          "Mimetismo de refúgio por isolamento gamético pós-zigótico.",
          "Deriva genética aleatória com fixação de alelos letais deletérios.",
          "Endossimbiose primária com transferência horizontal de cromossomos."],
         "A",
         "Definir Coevolução: processo no qual duas ou mais espécies exercem pressões seletivas mútuas e recíprocas sobre a trajetória adaptativa de suas populações.",
         "Compreender a Hipótese da Rainha Vermelha de Van Valen: a relação parasita-hospedeiro opera como uma corrida armamentista contínua; cada nova adaptação do parasita (ex: ovos miméticos) seleciona contra-adaptações no hospedeiro (discriminação visual apurada), exigindo evolução contínua para manter a coexistência."),

        # 50
        ("Em um arquipélago, uma espécie de lagarto terrestre continental colonizou quatro ilhas com ambientes muito diferentes. Ao longo de 500.000 anos de isolamento geográfico completo em cada ilha, a seleção natural e a deriva genética atuaram de forma independente em cada população. Quando o nível do mar baixou e os lagartos das diferentes ilhas voltaram a ter contato físico, eles já eram incapazes de cruzar e produzir descendentes férteis entre si. Esse desfecho biológico consolida a ocorrência de:",
         ["Especiação Alopátrica através do estabelecimento de mecanismos de Isolamento Reprodutivo.",
          "Convergência evolutiva pura sem alteração na fertilidade dos indivíduos.",
          "Fixismo anatômico por conservação de cariótipos ancestrais imutáveis.",
          "Extinção terminal definitiva de todas as linhagens de répteis insulares.",
          "Herança de caracteres somáticos adquiridos pela salinidade marítima."],
         "A",
         "Analisar o modelo clássico de Especiação Alopátrica de Ernst Mayr: o isolamento geográfico (barreira física) impede o fluxo gênico entre as populações separadas.",
         "Explicar a barreira de isolamento reprodutivo: com o tempo, o acúmulo de mutações, pressões seletivas distintas e deriva genética diferenciam o genoma das populações; o isolamento reprodutivo (incompatibilidade genética, anatômica ou comportamental) consolida o surgimento de novas espécies biológicas plenas."),

        # 51
        ("Considere o gene regulador HOX (genes homeóticos), responsável pelo posicionamento espacial anteroposterior das partes do corpo durante a embriogênese animal. Ao comparar a sequência de DNA da região Homeobox entre insetos (Drosophila) e mamíferos (Homo sapiens), verifica-se uma conservação de sequência extraordinária com mais de 70% de identidade. Esse fato biológico fundamental sustenta:",
         ["A Teoria da Biologia do Desenvolvimento Evolutivo (Evo-Devo), comprovando que todos os animais de simetria bilateral herdaram um conjunto ancestral conservado de 'genes mestres' de arquitetura corporal.",
          "Que as moscas sofreram infecção por vírus humanos no laboratório experimental.",
          "Que os seres humanos descendem diretamente das moscas-das-frutas primitivas.",
          "Que o desenvolvimento embrionário independe de proteínas ou de ácidos nucleicos.",
          "Que os genes HOX são formados exclusivamente por moléculas de lipídios fosfatados."],
         "A",
         "Compreender os alicerces da biologia evolutiva do desenvolvimento (Evo-Devo): genes homeóticos (HOX) coordenam o padrão corporal ao longo do eixo cefalocaudal em todos os animais bilaterais.",
         "Concluir sobre a homologia genética ancestral: a incrível conservação de sequência entre filos tão distantes (Arthropoda e Chordata) comprova que o plano de desenvolvimento corporal foi estabelecido em um ancestral comum ancestral (Urbilateria) há mais de 550 milhões de anos no Pré-Cambriano."),

        # 52
        ("A cauda colorida exuberante e pesada do pavão macho (*Pavo cristatus*) atrai predadores carnívoros e prejudica a fuga aerodinâmica da ave, configurando um evidente custo de sobrevivência física. Contudo, essa característica mantém-se na população porque as fêmeas selecionam ativamente para acasalamento apenas os machos com as caudas mais vistosas e simétricas. Esse mecanismo evolutivo específico de seleção diferencial é classificado como:",
         ["Seleção Sexual (com base na 'Hipótese do Sinal Honesto' de boa qualidade genética e imunológica).",
          "Seleção Artificial planejada por avicultores industriais para exposições ornamentais.",
          "Seleção Disruptiva catastrófica induzida por agentes infecciosos respiratórios.",
          "Deriva Genética neutra decorrente de efeito de gargalo populacional extremo.",
          "Herança de caracteres adquiridos por dança de corte repetitiva nos arbustos."],
         "A",
         "Compreender a Seleção Sexual postulada por Darwin: além da seleção para sobrevivência física, existe a competição direta por parceiros sexuais (seleção intrassexual e intersexual).",
         "Explicar a Teoria do Sinal Honesto (Amotz Zahavi): caudas exuberantes e simétricas são custosas energeticamente e demandam um sistema imune impecável para resistir a parasitas; ao escolher machos com caudas vistosas, a fêmea seleciona genes saudáveis para seus descendentes, compensando o custo ecológico do ornamento."),

        # 53
        ("Ao analisar a evolução do olho dos animais vertebrados e do olho dos polvos e lulas (moluscos cefalópodes), verifica-se uma assombrosa semelhança anatômica macroscópica: ambos possuem córnea, íris, pupila móvel, lente cristalina e retina. Contudo, na retina dos vertebrados os fotorreceptores estão invertidos voltados para o fundo gerando um 'ponto cego' por onde passa o nervo óptico, enquanto nos cefalópodes os fotorreceptores estão orientados diretamente para a luz sem ponto cego. A explicação evolutiva correta para essa diferença estrutural interna é:",
         ["O olho dos vertebrados e o dos cefalópodes são órgãos análogos resultantes de convergência evolutiva, originados independentemente por invaginações embrionárias distintas em ancestrais remotos.",
          "O olho dos polvos derivou diretamente de uma mutação que curou a cegueira em lagartos marinhos.",
          "O olho humano sofreu atrofia por desuso em cavernas e inverteu a retina na Idade da Pedra.",
          "Ambos os órgãos são estritamente homólogos e descendem de um anfíbio de quatro olhos.",
          "Os moluscos possuem retina invertida por nadarem no fundo arenoso dos oceanos."],
         "A",
         "Diferenciar a origem embriológica do olho nos dois grupos: nos vertebrados a retina projeta-se como uma evaginação direta do diencéfalo neural; nos cefalópodes o olho desenvolve-se a partir de invaginações do ectoderma epidérmico.",
         "Concluir sobre a convergência funcional: pressões ópticas idênticas no ambiente terrestre e marinho moldaram soluções de câmera escura com lentes semelhantes (órgãos análogos), mas com arquitetura de fiação retiniana independente."),

        # 54
        ("Em uma bacia hidrográfica isolada, uma espécie ancestral de peixe de água doce colonizou uma caverna subterrânea completamente escura há centenas de milhares de anos. A população cavernícola atual é totalmente cega e desprovida de olhos funcionais, conservando apenas resquícios de nervos ópticos não conectados. Sob a luz da biologia evolutiva moderna, qual foi o principal motor adaptativo que levou à perda dos olhos nesses peixes?",
         ["A manutenção e síntese de tecido ocular e de células fotorreceptoras no cérebro possuem elevado custo metabólico de oxigênio e ATP; na escuridão permanente onde os olhos são inúteis, indivíduos com mutações de redução ocular economizaram energia vital em benefício de outros órgãos sensoriais, sendo selecionados favoravelmente.",
          "O desuso contínuo dos olhos na escuridão atrofiou a estrutura e essa atrofia física foi herdada pelas larvas.",
          "As rochas pontiagudas da caverna arrancaram os olhos dos primeiros peixes por abrasão mecânica.",
          "A água escura da caverna possui toxinas ácidas que dissolvem o colágeno das lentes oculares.",
          "Os peixes optaram por perder a visão para que o cérebro pudesse ouvir melhor os morcegos."],
         "A",
         "Rejeitar o erro conceitual lamarckista do 'desuso que apaga o órgão': a atrofia em vida não altera os gametas.",
         "Explicar a pressão seletiva energética em cavernas: tecidos neurais como retina e lobos ópticos consomem cerca de 15% da taxa metabólica basal do animal; em cavernas onde o alimento é extremamente escasso, mutações que silenciam o desenvolvimento ocular poupam preciosa energia metabólica que é redirecionada para a linha lateral sensorial e olfato, conferindo grande vantagem seletiva aos mutantes cegos."),

        # 55
        ("Na teoria de especiação por seleção ecológica, a Seleção Disruptiva atua quando os indivíduos portadores de fenótipos intermediários são desfavorecidos em relação aos indivíduos portadores de fenótipos extremos em um mesmo ambiente. Se uma população de tentilhões possuir aves com bicos pequenos (aptas a sementes macias), médios e grandes (aptas a sementes duras), e uma seca extrema eliminar completamente as sementes médias, o que ocorrerá com a distribuição populacional sob seleção disruptiva?",
         ["A frequência de indivíduos com bicos médios diminuirá drasticamente, enquanto as frequências de indivíduos com bicos pequenos e bicos grandes aumentarão, gerando uma distribuição bimodal que pode conduzir à especiação.",
          "Todos os pássaros da população transformar-se-ão instantaneamente em aves carnívoras de garras afiadas.",
          "A população inteira migrará para o polo sul em busca de sementes congeladas.",
          "A média do tamanho dos bicos permanecerá perfeitamente inalterada por equilíbrio termodinâmico.",
          "Todos os tentilhões morrerão no mesmo dia sem deixar nenhum sobrevivente na ilha."],
         "A",
         "Definir a dinâmica da Seleção Disruptiva: ao contrário da seleção estabilizadora (que favorece o fenótipo médio) ou direcional (que desloca a curva para um extremo), a disruptiva penaliza os indivíduos medianos.",
         "Explicar a bimodalidade: indivíduos com bico médio não são eficientes em nenhum dos dois tipos de alimento disponíveis; aves com extremos morfológicos (bicos pequenos e bicos grandes) sobrevivem melhor, dividindo a curva em dois picos populacionais divergentes."),

        # 56
        ("A presença da enzima Lactase na vida adulta é um traço genético que permite a digestão eficiente da lactose do leite de vaca em seres humanos adultos. Em populações ancestrais de pastores de gado bovino na Europa e no leste africano, alelos para persistência da lactase foram fortemente selecionados positivamente nos últimos 8.000 anos. Esse fenômeno evolutivo constitui um exemplo de:",
         ["Coevolução Gene-Cultura, onde uma prática cultural humana (o pastoreio de gado e consumo de leite) criou uma nova e poderosa pressão de seleção natural sobre o genoma das populações.",
          "Lamarckismo puro, no qual beber leite de vaca durante a infância modificou as histonas do DNA adulto.",
          "Fixismo somático restrito a climas frios de montanhas alpinas.",
          "Mimetismo batesiano digestivo entre bactérias intestinais e células humanas.",
          "Mutação degenerativa provocada pelo excesso de cálcio nos ossos dos pastores."],
         "A",
         "Compreender a Coevolução Gene-Cultura: a invenção da pecuária leiteira há cerca de 8 mil anos introduziu uma nova fonte de alimento líquida e rica em nutrientes em períodos de escassez.",
         "Explicar a seleção positiva: indivíduos adultos portadores de mutações regulatórias que mantinham o gene da lactase ativo após o desmame apresentaram enorme vantagem de sobrevivência nutricional, multiplicando a frequência do alelo de persistência da lactase nas populações pastoris."),

        # 57
        ("Ao comparar o genoma completo de fósseis de Homens de Neandertal (Homo neanderthalensis) com o genoma de populações humanas contemporâneas (Homo sapiens), a paleogenética constatou que todos os seres humanos atuais não africanos (europeus, asiáticos e indígenas americanos) carregam cerca de 1% a 2% de DNA neandertalense. Esse fato comprova inequivocamente:",
         ["Que ocorreu hibridização e fluxo gênico fértil (cruzamento com descendência fértil) entre Homo sapiens e Neandertais na Eurásia após a saída dos humanos modernos da África.",
          "Que os neandertais eram chimpanzés que foram domesticados pelos humanos primitivos.",
          "Que os seres humanos modernos descendem exclusivamente dos neandertais sem relação com a África.",
          "Que o DNA dos fósseis foi contaminado por bactérias do solo de sepultamento europeu.",
          "Que os neandertais ainda vivem isolados em florestas densas do norte da Rússia."],
         "A",
         "Analisar as descobertas de paleogenômica de Svante Pääbo (Prêmio Nobel de 2022): o sequenciamento de DNA antigo de ossos neandertais de mais de 40 mil anos revelou introgresso gênica no genoma humano.",
         "Concluir sobre a história evolutiva humana: quando grupos de Homo sapiens migraram para fora da África há cerca de 60 mil anos, encontraram populações neandertais no Oriente Médio e Europa; ocorreram cruzamentos fecundos pontuais cujos fragmentos genômicos foram integrados e persistiram nas populações não africanas atuais."),

        # 58
        ("A Teoria Neutra da Evolução Molecular, proposta pelo geneticista japonês Motoo Kimura em 1968, postula que em nível molecular (DNA e proteínas) a imensa maioria das substituições de nucleotídeos ao longo das eras geológicas é:",
         ["Evolutivamente neutra, ou seja, não afeta a aptidão biológica do organismo e é fixada ou perdida nas populações primordialmente por Deriva Genética aleatória, e não por seleção natural positiva.",
          "Provocada por mutações dirigidas conscientemente pelo cérebro do animal.",
          "Exclusivamente deletéria e causa a extinção imediata de qualquer espécie em que ocorra.",
          "Causada pela rotação da Terra em torno do Sol em períodos de inverno rigoroso.",
          "Limitada às células musculares do coração sem atingir os cromossomos sexuais."],
         "A",
         "Compreender a Teoria Neutra de Kimura: ela não contesta a seleção natural morfológica em nível macroscópico, mas demonstra que a nível de sequências de DNA a maioria das mutações é sinônima ou conservativa.",
         "Explicar o papel da Deriva Genética: por não conferirem vantagem nem desvantagem seletiva expressiva, a taxa de fixação de mutações neutras depende fundamentalmente da taxa de mutação e do acaso da amostragem em populações finitas, sendo o alicerce matemático dos relógios moleculares."),

        # 59
        ("Fósseis da formação de Burgess Shale (Canadá), datados do período Cambriano (há cerca de 505 milhões de anos), revelam uma profusão espantosa de planos corporais bizarros de animais invertebrados (como Opabinia de cinco olhos e tromba frontal, e Hallucigenia com espinhos dorsais). Esse episódio geológico de rápida emergência e diversificação da maioria dos filos animais modernos é conhecido na paleontologia como:",
         ["A Explosão do Cambriano.",
          "A Extinção em Massa do Permiano-Triássico.",
          "O Grande Impacto Meteórico de Yucatán.",
          "A Glaciação Total da Terra Bola de Neve.",
          "A Formação do Supercontinente Pangeia."],
         "A",
         "Identificar o marco cronológico do início do Fanerozoico: há cerca de 540 a 500 milhões de anos ocorreu um aumento rápido na diversidade de animais pluricelulares dotados de carapaças minerais e olhos complexos.",
         "Classificar o evento biológico: esse intervalo de rápida radiação adaptativa e inovação anatômica em estratos marinhos é consagrado como a Explosão Cambriana."),

        # 60
        ("Um grupo de biólogos estuda a frequência do alelo que confere resistência ao veneno de escorpião em camundongos do deserto. Em uma população de 10.000 camundongos em Equilíbrio de Hardy-Weinberg (p^2 + 2pq + q^2 = 1), a frequência do alelo recessivo de suscetibilidade (a) é de q = 0,2. Qual é a frequência percentual esperada de camundongos heterozigotos resistentes (Aa) nessa população?",
         ["32% (2pq = 2 * 0,8 * 0,2 = 0,32).",
          "64% (p^2 = 0,8 * 0,8 = 0,64).",
          "4% (q^2 = 0,2 * 0,2 = 0,04).",
          "16% (2pq = 0,16).",
          "80% (p = 0,80)."],
         "A",
         "Calcular a frequência do alelo dominante p: sabendo que p + q = 1, temos p = 1 - q = 1 - 0,2 = 0,8.",
         "Calcular a frequência genotípica dos heterozigotos 2pq pelo modelo de Hardy-Weinberg: 2pq = 2 * (0,8) * (0,2) = 2 * 0,16 = 0,32 = 32%. Em 10.000 camundongos, espera-se encontrar exatamente 3.200 indivíduos heterozigotos portadores.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Ideias evolucionistas: Lamarck e Darwin"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI10"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-10-ideias-evolucionistas-lamarck-darwin/ebooks/ef09ci10.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "evolução biológica"')
    linhas.append('  - "Lamarckismo"')
    linhas.append('  - "lei do uso e desuso"')
    linhas.append('  - "Darwinismo"')
    linhas.append('  - "seleção natural"')
    linhas.append('  - "evidências da evolução"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. Biologia das Populações. 4. ed. São Paulo: Moderna, 2016."')
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "DARWIN, Charles. A Origem das Espécies por Meio da Seleção Natural. Tradução de John Green. São Paulo: Martin Claret, 2014."')
    linhas.append('  - "FUTUYMA, Douglas J.; KIRKPATRICK, Mark. Evolução. 4. ed. Porto Alegre: Artmed, 2021."')
    linhas.append('  - "RIDLEY, Mark. Evolução. 3. ed. Porto Alegre: Artmed, 2006."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Ideias Evolucionistas: Lamarck e Darwin\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI10 | dificuldade: basico | objeto: Ideias evolucionistas: Lamarck e Darwin -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI10 | dificuldade: intermediario | objeto: Ideias evolucionistas: Lamarck e Darwin -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI10 | dificuldade: dificil | objeto: Ideias evolucionistas: Lamarck e Darwin -->")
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
    linhas.append("- AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. **Biologia das Populações**. 4. ed. São Paulo: Moderna, 2016.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- DARWIN, Charles. **A Origem das Espécies por Meio da Seleção Natural**. Tradução de John Green. São Paulo: Martin Claret, 2014.")
    linhas.append("- FUTUYMA, Douglas J.; KIRKPATRICK, Mark. **Evolução**. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("- RIDLEY, Mark. **Evolução**. 3. ed. Porto Alegre: Artmed, 2006.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 10!")

if __name__ == "__main__":
    main()
