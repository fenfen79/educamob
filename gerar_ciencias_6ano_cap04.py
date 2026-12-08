# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos de Ciências do 6º Ano - Capítulo 04:
Objeto de Conhecimento: Materiais sintéticos, medicamentos e desenvolvimento tecnológico
Habilidade: EF06CI04
Destino: content/fundamental-2/6-ano/ciencias/cap-04-materiais-sinteticos-impactos/ebooks/ef06ci04-exercicios.md
"""

import sys
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-04-materiais-sinteticos-impactos/ebooks/ef06ci04-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Materiais sintéticos, medicamentos e desenvolvimento tecnológico"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-04-materiais-sinteticos-impactos/ebooks/ef06ci04.md"')
    lines.append('habilidades: "EF06CI04"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios: Materiais Sintéticos, Fármacos e Impactos Socioambientais")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual das seguintes matérias-primas é considerada um material natural obtido diretamente da natureza com pouca alteração física?",
            [
                "A madeira de eucalipto ou pinho cortada em tábuas para carpintaria.",
                "O plástico polietileno utilizado em sacolas de supermercado.",
                "A garrafa PET transparente de refrigerante carbonatado.",
                "O tecido sintético de náilon de jaquetas esportivas impermeáveis.",
                "O cano rígido de PVC utilizado em instalações de esgoto residencial."
            ],
            "A",
            "A madeira é um material biológico natural composto por celulose e lignina, enquanto plásticos como PE, PET, PVC e náilon são sintéticos."
        ),
        (
            "Em termos da química de materiais, como são denominadas as macromoléculas gigantescas formadas pela repetição contínua de pequenas unidades chamadas monômeros?",
            [
                "Polímeros.",
                "Átomos isolados.",
                "Gases nobres.",
                "Sais minerais simples.",
                "Prótons livres."
            ],
            "A",
            "Polímeros são macromoléculas estruturadas por cadeias de milhares de monômeros interligados por ligações covalentes estáveis."
        ),
        (
            "Qual é a principal fonte fóssil da qual a indústria petroquímica extrai monômeros para fabricar a grande maioria dos plásticos modernos?",
            [
                "O petróleo bruto e o gás natural.",
                "A água salgada dos oceanos polares.",
                "O ar atmosférico puro do campo.",
                "O calcário de cavernas subterrâneas.",
                "A areia de quartzo de praias marítimas."
            ],
            "A",
            "A cadeia de polímeros sintéticos tradicionais (como polietileno e polipropileno) é originada majoritariamente da nafta e derivados fósseis de petróleo e gás."
        ),
        (
            "Qual polímero plástico rígido e durável é amplamente utilizado na fabricação de tubulações de água e esgoto na construção civil?",
            [
                "Policloreto de vinila (PVC).",
                "Algodão hidrófilo puro.",
                "Borracha natural líquida.",
                "Papelão ondulado kraft.",
                "Lã de ovelha tosquiada."
            ],
            "A",
            "O PVC é um plástico sintético clorado de alta resistência mecânica, química e térmica, indispensável no saneamento básico."
        ),
        (
            "No final do século XIX, Felix Hoffmann sintetizou o ácido acetilsalicílico (Aspirina). Qual vegetal tradicional servia de inspiração natural para esse remédio?",
            [
                "A casca do salgueiro-branco (Salix alba).",
                "O fruto verde do coqueiro da praia.",
                "A polpa vermelha da melancia comum.",
                "A raiz tuberosa da mandioca brava.",
                "As folhas jovens do pé de feijão carioca."
            ],
            "A",
            "A casca do salgueiro continha salicina natural com ação analgésica, que foi acetilada quimicamente para criar a aspirina menos agressiva ao estômago."
        ),
        (
            "Quem descobriu a penicilina em 1928 ao observar que um bolor fúngico impedia o crescimento de bactérias em placas de Petri?",
            [
                "Alexander Fleming.",
                "Albert Einstein.",
                "Antoine Lavoisier.",
                "Charles Darwin.",
                "Galileu Galilei."
            ],
            "A",
            "O cientista escocês Alexander Fleming identificou que o fungo Penicillium notatum produzia uma substância antibacteriana, a penicilina."
        ),
        (
            "Qual é a principal função médica dos medicamentos classificados como antibióticos?",
            [
                "Combater infecções causadas por bactérias patogênicas no organismo.",
                "Curar resfriados comuns e gripes provocados exclusivamente por vírus.",
                "Aumentar a massa muscular de atletas em treinamentos de força.",
                "Tingir os cabelos e a pele humana de colorações brilhantes.",
                "Substituir a necessidade de beber água filtrada ao longo do dia."
            ],
            "A",
            "Antibióticos atuam inibindo a síntese de parede celular, proteínas ou DNA bacteriano, sendo inócuos contra infecções puramente virais."
        ),
        (
            "Qual benefício crucial a introdução de seringas plásticas descartáveis trouxe para os hospitais no século XX?",
            [
                "Redução drástica de infecções hospitalares cruzadas entre pacientes.",
                "Aumento das fraturas ósseas em enfermeiros durante as aplicações.",
                "Cura instantânea de todas as doenças genéticas hereditárias.",
                "Eliminação completa de qualquer sangramento durante cirurgias cardíacas.",
                "Transformação de medicamentos líquidos em comprimidos secos na agulha."
            ],
            "A",
            "O uso único descartável estéril eliminou a transmissão cruzada de patógenos (como hepatite B e HIV) comum em seringas de vidro mal esterilizadas."
        ),
        (
            "Por que os plásticos sintéticos comuns demoram séculos para se decompor quando descartados no meio ambiente?",
            [
                "Porque possuem ligações carbono-carbono muito estáveis para as quais a maioria dos microrganismos não possui enzimas degradadoras.",
                "Porque o oxigênio do ar atmosférico é repelido magneticamente pela superfície dos plásticos.",
                "Porque os plásticos são compostos por elementos radioativos pesados que congelam o solo.",
                "Porque a água da chuva é absorvida pelo plástico transformando-o em pedra pura.",
                "Porque o calor do Sol fortalece as moléculas plásticas tornando-as indestrutíveis no vácuo."
            ],
            "A",
            "A ausência evolutiva de enzimas biológicas eficientes contra cadeias poliméricas sintéticas saturadas confere recalcitrância de até 500 anos no ambiente."
        ),
        (
            "O que são microplásticos que hoje poluem rios, oceanos e a fauna marinha em escala global?",
            [
                "Fragmentos e partículas plásticas milimétricas ou microscópicas com diâmetro inferior a 5 milímetros.",
                "Grandes sacolas plásticas inteiras de mais de dois metros de comprimento.",
                "Pequenas bactérias marinhas vivas que se alimentam de petróleo puro.",
                "Pedras de calcário natural que flutuam na superfície da água doce.",
                "Gotas de óleo vegetal usadas no preparo de peixes fritos em restaurantes."
            ],
            "A",
            "Microplásticos são pequenas partículas poliméricas (menores que 5 mm) geradas pela quebra mecânica e foto-oxidação de resíduos plásticos maiores."
        ),
        (
            "Quando peixes e crustáceos ingerem microplásticos no mar e esses poluentes passam para as aves e humanos que os consomem, ocorre o fenômeno de:",
            [
                "Bioacumulação e biomagnificação ao longo das cadeias alimentares.",
                "Purificação biológica da carne dos animais marinhos comercializados.",
                "Fotossíntese animal nas escamas e guelras dos peixes abissais.",
                "Destilação natural de água potável no interior do estômago animal.",
                "Fusão atômica de hidrogênio no trato digestivo dos animais marinhos."
            ],
            "A",
            "Partículas não digeríveis e contaminantes químicos agregados bioacumulam-se nos tecidos e sobem na pirâmide alimentar até predadores de topo."
        ),
        (
            "O que é a resistência bacteriana a antibióticos que preocupa médicos e autoridades sanitárias mundiais?",
            [
                "A capacidade que algumas bactérias adquirem de sobreviver e multiplicar-se mesmo na presença de doses terapêuticas de antibióticos.",
                "A transformação de bactérias unicelulares em vírus gigantes que infectam computadores.",
                "O aumento da temperatura corporal humana para mais de cem graus Celsius.",
                "A imunidade que os antibióticos adquirem contra a água mineral engarrafada.",
                "A destruição total de todos os microrganismos benéficos da biosfera terrestre."
            ],
            "A",
            "A resistência antimicrobiana decorre de mutações e pressão seletiva que selecionam cepas imunes aos mecanismos de ação dos fármacos usuais."
        ),
        (
            "Qual prática cotidiana inadequada da população acelera diretamente o surgimento de superbactérias resistentes?",
            [
                "O uso indiscriminado de antibióticos por automedicação e o abandono precoce do tratamento antes do prazo médico prescrito.",
                "O consumo regular de água filtrada e alimentos cozidos em alta temperatura.",
                "A vacinação periódica de acordo com o calendário oficial de saúde pública.",
                "A prática diária de exercícios físicos ao ar livre e higiene pessoal.",
                "O armazenamento de alimentos frescos em geladeiras bem reguladas."
            ],
            "A",
            "Interromper o antibiótico antes do tempo elimina apenas as bactérias sensíveis, deixando as linhagens parcialmente resistentes vivas para se propagar."
        ),
        (
            "Em relação às embalagens plásticas de alimentos no supermercado, qual é o principal benefício técnico proporcionado por esses materiais?",
            [
                "Atuar como barreira física contra microrganismos, poeira e oxigênio, aumentando a durabilidade do produto.",
                "Transformar alimentos crus em comidas cozidas e quentes sem precisar de fogão.",
                "Eliminar o peso do alimento tornando as caixas cem por cento flutuantes no ar.",
                "Destruir todas as calorias do produto permitindo que as pessoas não engordem.",
                "Colorir os grãos de arroz e feijão de tons fluorescentes brilhantes no escuro."
            ],
            "A",
            "Filmes plásticos multicamadas criam barreiras gasosas e biológicas que estendem o shelf life de alimentos e minimizam o desperdício global."
        ),
        (
            "Qual é a matéria-prima utilizada na produção de bioplásticos biodegradáveis modernos como o PLA (poliácido lático)?",
            [
                "Recursos agrícolas vegetais renováveis como o amido de milho e a cana-de-açúcar.",
                "Metais pesados como o mercúrio líquido e o chumbo extraído de baterias velhas.",
                "Areia pura de quartzo aquecida a dois mil graus Celsius em fornos industriais.",
                "Gás freon clorofluorcarboneto extraído de geladeiras antigas desativadas.",
                "Resíduos de cinzas radioativas geradas no interior de reatores nucleares."
            ],
            "A",
            "O PLA é sintetizado a partir da fermentação bacteriana de açúcares vegetais (milho, beterraba, cana), gerando ácido lático polimerizável renovável."
        ),
        (
            "Por que o descarte de remédios vencidos ou sobras de antibióticos na pia ou no vaso sanitário é uma conduta ambientalmente incorreta?",
            [
                "Porque as estações de tratamento convencionais não eliminam esses fármacos, contaminando rios e selecionando bactérias resistentes na água.",
                "Porque os remédios vencidos explodem ao entrar em contato com os canos de PVC residenciais.",
                "Porque os comprimidos de medicamentos dissolvem a cerâmica da bacia sanitária em segundos.",
                "Porque o esgoto doméstico se transforma em petróleo cru puro entupindo as tubulações.",
                "Porque a água da privada evapora imediatamente congelando todo o encanamento do prédio."
            ],
            "A",
            "Resíduos farmacológicos no esgoto afetam a ictiofauna (feminilização de peixes por hormônios) e induzem resistência em micróbios ambientais."
        ),
        (
            "Qual o papel das vacinas na saúde pública contemporânea?",
            [
                "Estimular o sistema imunológico a produzir anticorpos e células de memória protetoras contra agentes infecciosos específicos.",
                "Curar infecções bacterianas graves em pacientes que já estão em fase terminal de pneumonia.",
                "Fornecer energia calórica rápida substituindo carboidratos e lipídios na dieta alimentar.",
                "Eliminar a necessidade de o corpo humano respirar oxigênio durante a noite de sono.",
                "Tornar as pessoas imunes a ferimentos mecânicos provocados por facas e vidros pontiagudos."
            ],
            "A",
            "Vacinas apresentam antígenos inativados ou fragmentos recombinantes, treinando o sistema imune profilaticamente sem causar a doença clínica."
        ),
        (
            "Em aviões comerciais e carros modernos, por que a substituição de chapas de aço pesado por plásticos de engenharia e fibra de carbono economiza combustível?",
            [
                "Porque reduz o peso total do veículo, exigindo menor gasto de energia dos motores para acelerar e manter o deslocamento.",
                "Porque os plásticos reagem com o ar atmosférico gerando gasolina espontânea no tanque.",
                "Porque a fibra de carbono atrai o magnetismo da pista puxando o avião para a frente.",
                "Porque o plástico torna o avião invisível para as correntes de ar frio da atmosfera.",
                "Porque peças plásticas não sofrem a força da gravidade terrestre quando estão em movimento."
            ],
            "A",
            r"A redução de massa estrutural ($F = m \cdot a$) diminui a demanda de empuxo e potência mecânica, reduzindo o consumo de querosene ou combustível fóssil."
        ),
        (
            "O Bisfenol A (BPA) é um composto químico utilizado na fabricação de certos policarbonatos e resinas que foi banido em mamadeiras infantis no Brasil porque:",
            [
                "Pode atuar como um desregulador endócrino mimetizando o hormônio estrogênio e interferindo no desenvolvimento biológico infantil.",
                "Faz as mamadeiras quebrarem sozinhas quando são lavadas com água morna da torneira.",
                "Transforma o leite materno em vinagre ácido em menos de três segundos após o contato.",
                "Torna o plástico extremamente pesado impossibilitando que os bebês levantem o recipiente.",
                "Emite luz fosforescente verde contínua que prejudica a visão das crianças no escuro."
            ],
            "A",
            "O BPA é um xenoestrógeno capaz de migrar para o alimento e ligar-se a receptores hormonais, alterando o sistema reprodutivo e metabólico."
        ),
        (
            "Qual é o objetivo central do conceito de 'Economia Circular' aplicado à gestão de materiais plásticos e sintéticos?",
            [
                "Eliminar o modelo linear de extrair-produzir-descartar, mantendo materiais em ciclos contínuos de reuso, reciclagem e redesenho sustentável.",
                "Proibir totalmente o uso de qualquer tipo de matéria sintética voltando à Idade da Pedra lascada.",
                "Exportar todo o lixo plástico do planeta Terra em naves espaciais para o planeta Marte.",
                "Queimar todos os resíduos plásticos a céu aberto nas praças das cidades para gerar cinzas puras.",
                "Enterrar os plásticos em florestas virgens para que a terra transforme o material em ouro."
            ],
            "A",
            "A Economia Circular propõe fluxos fechados de materiais onde produtos são desenhados para fácil desmontagem, reciclagem mecânica ou química."
        )
    ]

    intermediarias = [
        (
            "Considere a reação de polimerização por adição do gás etileno (C2H4) catalisada por Ziegler-Natta para formar o polietileno de alta densidade (PEAD): n CH2=CH2 -> -(CH2-CH2)n-. Sabendo que um polímero comercial possui grau de polimerização n = 10.000 (contendo dez mil unidades repetitivas do monômero etileno de massa molar 28 g/mol), qual é a massa molar aproximada dessa macromolécula sintética?",
            [
                "Aproximadamente 280.000 g/mol.",
                "Exatamente 28 g/mol.",
                "Cerca de 280 g/mol.",
                "Mais de dez milhões de g/mol.",
                "Zero g/mol pois polímeros não possuem massa."
            ],
            "A",
            "A massa molar média de um polímero linear é o produto do grau de polimerização pela massa do monômero: M = 10.000 x 28 g/mol = 280.000 g/mol."
        ),
        (
            "Em hospitais e clínicas de vacinação, por que certas vacinas e medicamentos biológicos (como insulina e anticorpos monoclonais) exigem armazenamento rigoroso na chamada 'cadeia de frio' (entre 2°C e 8°C)?",
            [
                "Porque são macromoléculas proteicas delicadas que sofrem desnaturação térmica e perda de sua conformação tridimensional ativa sob calor ambiente.",
                "Porque o frio congela as moléculas de vidro das ampolas tornando-as resistentes a impactos mecânicos.",
                "Porque a baixas temperaturas as bactérias contaminantes se transformam em vitaminas benéficas.",
                "Porque os medicamentos biológicos são inflamáveis e entrariam em combustão espontânea a 25 graus Celsius.",
                "Porque a cadeia de frio é uma exigência exclusivamente burocrática sem relação com a estabilidade molecular da droga."
            ],
            "A",
            "Proteínas e antígenos vacinais dependem de pontes de hidrogênio e arranjos terciários frágeis: o calor induz desnaturação conformacional e inativação irreversível."
        ),
        (
            "Qual é a diferença estrutural e ambiental decisiva entre um plástico comum à base de petróleo (como o polietileno, PE) e um bioplástico compostável certificado (como o poliácido lático, PLA)?",
            [
                "O PE possui cadeia carbônica exclusivamente apolar e recalcitrante a enzimas da biosfera, enquanto o PLA possui ligações éster hidrolisáveis que são clivadas por microrganismos em usinas de compostagem industrial em poucos meses.",
                "O PE dissolve-se completamente na água da chuva em vinte minutos, enquanto o PLA é indestrutível no meio ambiente.",
                "O PLA é fabricado a partir de resíduos de chumbo e o PE é produzido a partir de folhas verdes de couve.",
                "O PE emite radiação alfa tóxica ao ser tocado, enquanto o PLA atua como alimento nutritivo para crianças.",
                "Não existe nenhuma diferença estrutural sendo ambos rigorosamente idênticos em composição e degradação."
            ],
            "A",
            "O PLA é um poliéster alifático cujas ligações éster (-COO-) sofrem ataque hidrolítico por bactérias, convertendo-se em CO2, água e biomassa em compostagem."
        ),
        (
            "Na pecuária intensiva de corte e leite, o uso sistemático de antibióticos administrados em doses subterapêuticas contínuas na ração animal com o objetivo de acelerar o ganho de peso (promotores de crescimento) foi banido em dezenas de países porque:",
            [
                "Cria um ambiente ideal de seleção natural crônica de cepas bacterianas ultrarresistentes no trato intestinal dos animais, as quais contaminam a carne e o meio ambiente.",
                "Impede que os animais engordem porque os antibióticos dissolvem toda a gordura do gado.",
                "Faz os animais adquirirem coloração azul brilhante que impede a venda da carne no comércio.",
                "Gera dependência psicológica nos bois e porcos fazendo-os abandonar o pasto nativo.",
                "Transforma a carne dos animais em borracha sintética dura que não pode ser mastigada."
            ],
            "A",
            "Subdoses permanentes de antibióticos não eliminam a flora por completo, mas matam as bactérias sensíveis e selecionam mutantes resistentes que passam para o ambiente e humanos."
        ),
        (
            "Em cirurgias de implante ortopédico de quadril e joelho, utilizam-se próteses fabricadas com ligas biocompatíveis de titânio combinadas com componentes de polietileno de ultra-alto peso molecular (UHMWPE). Qual propriedade mecânica desse polímero sintético justifica seu uso articular?",
            [
                "Coeficiente de atrito extremamente baixo e extraordinária resistência ao desgaste por abrasão mecânica contínua nas articulações.",
                "Capacidade de evaporar suavemente dentro do corpo humano eliminando a prótese após seis meses.",
                "Facilidade de quebrar e esfarelar sob o peso corporal liberando cálcio nos ossos vizinhos.",
                "Adesão magnética aos tecidos musculares por indução de correntes elétricas estáticas.",
                "Cor branca reluzente que permite enxergar a articulação através da pele sem uso de raio-X."
            ],
            "A",
            "O UHMWPE possui cadeias com milhões de g/mol, conferindo lubricidade hidrodinâmica, absorção de choque e mínima taxa de desgaste por fricção articular."
        ),
        (
            "Em testes laboratoriais de microbiologia médica (antibiograma ou teste de suscetibilidade por difusão em disco de Kirby-Bauer), o que significa a presença de um 'halo de inibição' transparente ao redor de um pequeno disco impregnado com antibiótico sobre a cultura bacteriana?",
            [
                "Que a bactéria testada é suscetível (sensível) ao antibiótico, o qual difundiu pelo ágar e impediu o crescimento microbiano naquela área.",
                "Que a bactéria digeriu o antibiótico e utilizou o fármaco como nutriente para crescer mais rápido.",
                "Que o papel do disco pegou fogo espontaneamente queimando a placa de Petri de plástico.",
                "Que o antibiótico evaporou completamente sem entrar em contato com os microrganismos vizinhos.",
                "Que a cultura bacteriana é resistente e destruiu a molécula do medicamento instantaneamente."
            ],
            "A",
            "O diâmetro do halo sem crescimento indica sensibilidade da cepa ao fármaco: halos amplos atestam eficácia terapêutica; ausência de halo indica resistência total."
        ),
        (
            "Qual das opções a seguir apresenta um exemplo emblemático de polímero termorrígido (termofixo) que não derrete ao ser reaquecido e é amplamente utilizado em cabos de panelas e disjuntores elétricos devido à sua alta resistência térmica?",
            [
                "Baquelite (resina fenol-formaldeído).",
                "Polietileno de baixa densidade (sacolas).",
                "Poliéster de garrafas PET transparentes.",
                "Náilon de meias femininas elásticas.",
                "Polipropileno de canudos descartáveis."
            ],
            "A",
            "Termofixos como a baquelite possuem ligações cruzadas tridimensionais covalentes (*cross-links*) que não se fundem sob calor, degradando-se antes de amolecer."
        ),
        (
            "A produção de insulina humana por biotecnologia recombinante revolucionou o tratamento do diabetes mellitus. O método baseia-se na:",
            [
                "Inserção do gene humano codificador da insulina em plasmídeos bacterianos de Escherichia coli, que passam a sintetizar o hormônio idêntico em larga escala em biorreatores.",
                "Moagem fina de pâncreas de animais doentes misturados a solventes clorados industriais.",
                "Síntese puramente mineral a partir de cristais de enxofre e carvão mineral em laboratório seco.",
                "Extração de sucos digestivos de plantas carnívoras de florestas tropicais úmidas.",
                "Transformação de moléculas de glicose pura em proteínas por centrifugação ultrarrápida."
            ],
            "A",
            "A engenharia genética clona o cDNA da insulina humana em vetores bacterianos ou leveduras, permitindo biosíntese de proteína idêntica, pura e hipoalergênica."
        ),
        (
            "Por que os microplásticos secundários nos oceanos representam um risco químico ainda maior para a fauna do que apenas o bloqueio mecânico do trato digestivo dos animais?",
            [
                "Porque possuem alta área superficial apolar que adsorve poluentes orgânicos persistentes tóxicos (POPs como pesticidas organoclorados e PCBs) da água, concentrando essas toxinas antes de serem ingeridas.",
                "Porque os microplásticos se transformam em tubarões artificiais que devoram cardumes inteiros.",
                "Porque as partículas plásticas aquecem a água do oceano a mais de oitenta graus Celsius.",
                "Porque os microplásticos atraem raios de tempestade eletrocutando os corais marinhos.",
                "Porque os fragmentos poliméricos aniquilam as moléculas de H2O gerando vácuo nos mares."
            ],
            "A",
            "Superfícies hidrofóbicas poliméricas particuladas acumulam contaminantes lipofílicos ambientais por partição, atuando como veículos concentradores de substâncias cancerígenas."
        ),
        (
            "O Kevlar é uma poliaramida sintética de altíssima resistência mecânica à tração e ao impacto, sendo cinco vezes mais resistente que o aço em base de peso comparativo. Qual é a principal aplicação civil e policial desse material?",
            [
                "Fabricação de coletes à prova de balas, blindagens veiculares e capacetes táticos de proteção.",
                "Produção de sacolas plásticas descartáveis para empacotamento de verduras em feiras.",
                "Revestimento interno de canudos biodegradáveis de suco de caixinha infantil.",
                "Fabricação de giz branco para escrita em lousas escolares de sala de aula.",
                "Confecção de papel higiênico macio de folha dupla para uso sanitário doméstico."
            ],
            "A",
            "Cadeias alinhadas de poliaramidas unidas por densas pontes de hidrogênio dissipam energia cinética balística, compondo coletes e capacetes blindados."
        ),
        (
            "O descarte inadequado de pilhas e baterias de lítio e íons metálicos em lixões a céu aberto gera qual grave passivo ecotoxicológico?",
            [
                "Lixiviação de metais pesados tóxicos (como cádmio, níquel e chumbo) que contaminam o lençol freático e bioacumulam-se na cadeia alimentar.",
                "Geração de árvores metálicas que crescem no lixo e consomem todo o solo agrícola.",
                "Transformação de todo o lixo orgânico em diamante puro inutilizável comercialmente.",
                "Congelamento imediato do chorume que vira gelo seco polar em pleno verão tropical.",
                "Produção contínua de luz solar subterrânea que queima a raiz das plantas vizinhas."
            ],
            "A",
            "Componentes eletroquímicos liberam eletrólitos cáusticos e íons pesados neurotóxicos e teratogênicos nos solos e águas subterrâneas com recalcitrância perpétua."
        ),
        (
            "Em relação ao tratamento de dor crônica e cuidados paliativos oncológicos, qual classe farmacológica derivada da papoula do oriente (e seus análogos sintéticos potentes) atua no sistema nervoso central aliviando dores severas?",
            [
                "Opioides e opiáceos (morfina, codeína, tramadol e fentanil).",
                "Antibióticos beta-lactâmicos (penicilina e cefalosporina).",
                "Antiparasitários orais (albendazol e ivermectina).",
                "Antifúngicos tópicos (cetoconazol e fluconazol).",
                "Descongestionantes nasais derivados de mentol puro."
            ],
            "A",
            "Os opioides ligam-se a receptores mu-opioides no encéfalo e medula espinhal bloqueando vias nociceptivas, exigindo prescrição médica controlada pelo risco de tolerância."
        ),
        (
            "Qual é o impacto ecotoxicológico comprovado do descarte de medicamentos à base de hormônios sintéticos (como estrogênios de pílulas anticoncepcionais) em corpos hídricos que recebem esgoto doméstico não tratado?",
            [
                "Desregulação endócrina em populações de peixes machos, provocando feminilização, síntese anormal de vitelogenina e queda drástica na reprodução aquática.",
                "Aumento gigantesco no tamanho dos peixes que passam a pesar mais de duas toneladas cada.",
                "Morte instantânea de todas as plantas aquáticas por congelamento glacial forçado.",
                "Transformação da água do rio em leite de soja comestível para o gado da região.",
                "Eliminação completa de todas as algas do planeta Terra por asfixia celular química."
            ],
            "A",
            "O etinilestradiol age em concentrações de ng/L nos peixes, ligando-se a receptores estrogênicos e induzindo intersexo e declínio reprodutivo na ictiofauna fluvial."
        ),
        (
            "A reciclagem mecânica de plásticos pós-consumo (como garrafas PET e frascos de PEAD) enfrenta o fenômeno da 'degradação térmica' a cada ciclo de reprocessamento. Esse fenômeno consiste em:",
            [
                "Cisão progressiva de cadeias poliméricas induzida por calor e cisalhamento nos extrusores, reduzindo o peso molecular e a resistência mecânica do plástico reciclado.",
                "Transformação espontânea do plástico em ouro metálico que funde a alta temperatura.",
                "Evaporação de todos os átomos de carbono deixando apenas oxigênio gasoso na máquina.",
                "Aumento monumental da elasticidade do material transformando PET em borracha líquida pura.",
                "Destruição nuclear dos elétrons poliméricos que deixam de possuir massa atômica na balança."
            ],
            "A",
            "A extrusão sucessiva rompe macromoléculas (termo-oxidação e cisalhamento mecânico), diminuindo a viscosidade intrínseca e degradando propriedades mecânicas (downcycling)."
        ),
        (
            "Por que os materiais cerâmicos avançados e compósitos de matriz cerâmica são indispensáveis na confecção dos escudos térmicos de espaçonaves e naves espaciais que reentram na atmosfera da Terra?",
            [
                "Porque suportam temperaturas superiores a 1.500°C sem fundir, apresentando baixíssima condutividade térmica que blinda o interior do veículo contra o calor de atrito.",
                "Porque são combustíveis potentes que pegam fogo alimentando os motores da nave na descida.",
                "Porque são ímãs que repelem a atmosfera da Terra permitindo cair sem tocar no ar.",
                "Porque dissolvem o oxigênio do ar transformando o céu em vácuo absoluto de descida.",
                "Porque pesam dez vezes mais que o ferro puro garantindo que a nave despenque rápido."
            ],
            "A",
            "Cerâmicas de carbeto de silício e sílica refratária possuem pontos de fusão superiores a 2.000°C e resistem ao choque térmico colossal do plasma de reentrada atmosférica."
        ),
        (
            "O que caracteriza a tecnologia das vacinas modernas de RNA mensageiro (mRNA), como as desenvolvidas contra a COVID-19?",
            [
                "Elas entregam uma molécula sintética de mRNA encapsulada em nanopartículas lipídicas que orienta temporariamente as células do próprio indivíduo a produzirem a proteína viral inofensiva para treinar o sistema imune.",
                "Elas inserem vírus vivos perigosos que destroem as células musculares do braço vacinado.",
                "Elas modificam o DNA do núcleo humano transformando o paciente em uma planta geneticamente modificada.",
                "Elas contêm microchips metálicos conectados à rede de telefonia para monitoramento por satélite.",
                "Elas esterilizam o sangue da pessoa eliminando todas as hemácias por processo químico térmico."
            ],
            "A",
            "O mRNA sintético instrui ribossomos citoplasmáticos a traduzir a proteína Spike; o mRNA é degradado rapidamente pela célula e não altera o DNA genômico celular."
        ),
        (
            "Em relação ao uso de agrotóxicos e defensivos agrícolas sintéticos nas monoculturas industriais, qual impacto ecológico crítico decorre do declínio populacional de insetos polinizadores como as abelhas (Colony Collapse Disorder)?",
            [
                "Ameaça direta à segurança alimentar global e biodiversidade vegetal, pois cerca de 75% das culturas agrícolas de consumo humano dependem da polinização entomófila para frutificação.",
                "Aumento extraordinário na produção de mel que transborda e inunda os campos cultivados.",
                "Proliferação de flores silvestres que sufocam todas as plantações de soja e milho da região.",
                "Fim das pragas agrícolas que deixam de existir na ausência de insetos com asas.",
                "Transformação da atmosfera da Terra em gás carbônico puro por falta de zumbido no ar."
            ],
            "A",
            "Pesticidas neonicotinoides afetam o sistema nervoso de abelhas, desorientando colmeias e comprometendo a reprodução de angiospermas essenciais à dieta humana."
        ),
        (
            "Qual é a função primordial da Anvisa (Agência Nacional de Vigilância Sanitária) no Brasil antes de autorizar a comercialização de um novo medicamento sintético no mercado?",
            [
                "Avaliar rigorosamente ensaios clínicos com seres humanos que comprovem a eficácia terapêutica, segurança biológica e padrões de pureza fabril do fármaco.",
                "Garantir que o medicamento seja vendido a preços milionários para enriquecer acionistas privados.",
                "Impedir que remédios que curam doenças cheguem aos hospitais públicos do Sistema Único de Saúde.",
                "Fabricar todos os comprimidos no prédio da agência em Brasília usando prensas mecânicas manuais.",
                "Testar os comprimidos exclusivamente em peixes de aquário para verificar a coloração do vidro."
            ],
            "A",
            "A agência reguladora analisa ensaios clínicos (Fases I, II e III), perfil toxicológico e boas práticas de fabricação para assegurar a relação benefício-risco favorável da droga."
        ),
        (
            "O politetrafluoretileno (PTFE), popularmente comercializado sob o nome comercial de Teflon, é celebre por suas propriedades antiaderentes e de inércia química extrema. Qual característica atômica de suas ligações explica essa inércia?",
            [
                "A fortíssima ligação covalente carbono-flúor (C-F), que possui alta energia de dissociação e protege a cadeia carbônica com uma couraça eletronegativa densa.",
                "A presença de átomos de ouro metálico polidos que refletem as moléculas de gordura da panela.",
                "A reação do teflon com a água que gera fogo frio contínuo na superfície dos alimentos.",
                "A facilidade do teflon em derreter e misturar-se aos alimentos como ingrediente nutritivo.",
                "A atração gravitacional zero das moléculas de flúor que flutuam sem peso na frigideira."
            ],
            "A",
            "A ligação C-F é uma das ligações simples mais fortes da química orgânica (~485 kJ/mol); a densa nuvem eletrônica dos átomos de flúor blinda o esqueleto carbônico de ataques químicos."
        ),
        (
            "A logística reversa de embalagens plásticas e medicamentos pós-consumo instituída pela Política Nacional de Resíduos Sólidos (Lei nº 12.305/2010) atribui responsabilidade compartilhada a quais atores sociais?",
            [
                "Fabricantes, importadores, distribuidores, comerciantes e consumidores finais, estruturando pontos de coleta e destinação ambientalmente adequada.",
                "Exclusivamente aos garis e catadores individuais de rua sem apoio financeiro de indústrias.",
                "Exclusivamente aos hospitais que devem pagar todas as despesas de coleta domiciliar urbana.",
                "Aos pacientes idosos que devem queimar suas próprias embalagens em fornos domésticos.",
                "A órgãos governamentais estrangeiros que devem enviar caminhões ao Brasil para recolher o lixo."
            ],
            "A",
            "A responsabilidade compartilhada impõe que a cadeia produtiva financie canais de retorno de resíduos e que consumidores realizem a separação e entrega em pontos de coleta."
        )
    ]

    dificeis = [
        (
            r"Na engenharia de polimerização e síntese macromolecular, a Polimerização em Etapas (Policondensação) para síntese do Náilon-6,6 a partir de hexametilenodiamina e ácido adípico é governada pela clássica Equação de Wallace Carothers para monômeros bifuncionais estequiométricos: $\overline{X}_n = \frac{1}{1 - p}$, onde $\overline{X}_n$ é o Grau de Polimerização Numérico Médio (número médio de monômeros interligados na cadeia) e $p$ é a extensão fracionária da reação de esterificação/amidação (conversão dos grupos funcionais). Sabendo que o Náilon-6,6 comercial só atinge as extraordinárias propriedades mecânicas de tenacidade têxtil e resistência à tração quando alcança um grau de polimerização mínimo de $\overline{X}_n \ge 100$: calcule a conversão mínima fracionária ($p$) que a reação de policondensação industrial deve atingir em reatores de alta temperatura e explique por que a presença de apenas $1\%$ de impureza monofuncional inviabiliza a formação do polímero de engenharia.",
            [
                r"A conversão mínima deve ser p = 0,9900 (99,0% de todos os grupos amina e carboxila reagidos); impurezas monofuncionais atuam como terminadores de cadeia selando as extremidades ativas e limitando o crescimento macromolecular em valores incapazes de suportar esforços mecânicos.",
                "A conversão mínima deve ser p = 0,50 (50% de reação concluída) sendo suficiente para qualquer polímero sintético.",
                "A conversão mínima necessária é de p = 100,0 violando os limites termodinâmicos de balanço de massa.",
                "A equação de Carothers proíbe o uso de monômeros bifuncionais em indústrias químicas petroquímicas.",
                "O náilon atinge resistência máxima a zero por cento de reação sem necessidade de quebrar nenhuma ligação química."
            ],
            "A",
            r"Cálculo da conversão mínima fracionária pela Equação de Carothers: Para atingir um grau numérico médio de polimerização $\overline{X}_n = 100$: pela equação de Carothers para sistemas bifuncionais equivalentes ($A-A + B-B$): $\overline{X}_n = \frac{1}{1 - p} \implies 100 = \frac{1}{1 - p} \implies 1 - p = \frac{1}{100} = 0{,}01 \implies p = 1 - 0{,}01 = 0{,}9900$. Isso demonstra com rigor termodinâmico e cinético que a reação química de policondensação deve atingir pelo menos $99{,}0\%$ de conversão estequiométrica total para que as macromoléculas alcancem o comprimento exigido.",
            r"Terminação precoce e bloqueio estéreo-químico por impurezas monofuncionais: Se a mistura reacional contiver uma pequena fração de composto monofuncional (como ácido acético, que possui apenas uma função carboxila $-\text{COOH}$): quando uma molécula monofuncional reage com o terminal de uma cadeia crescente, a ponta resultante torna-se inerte, destituída de grupo funcional livre para dar continuidade ao encadeamento macromolecular (*chain capping*). Pela teoria da carência estequiométrica de Carothers modificada por Flory: a presença de mero $1\%$ de impureza monofuncional ($r = 0{,}99$) limita o grau de polimerização máximo possível a patamares medíocres ($\overline{X}_n < 40$), mesmo com conversão $p \to 1{,}00$. As moléculas permanecem como oligômeros curtos e quebradiços sem entrelaçamento físico, incapazes de originar fibras tenazes."
        ),
        (
            r"A farmacocinética de eliminação de antibióticos e medicamentos no organismo humano segue comumente uma cinética de primeira ordem regida pelo decaimento exponencial: $C(t) = C_0 \cdot e^{-k_e \cdot t}$, onde $C_0$ é a concentração plasmática inicial de pico ($\text{mg/L}$), $k_e$ é a constante de taxa de eliminação renal/hepática ($\text{h}^{-1}$) e $t$ é o tempo decorrido em horas. A meia-vida de eliminação plasmática é dada por $t_{1/2} = \frac{\ln(2)}{k_e} \approx \frac{0{,}693}{k_e}$. Um paciente hospitalizado recebe uma infusão intravenosa do antibiótico ciprofloxacino atingindo uma concentração de pico inicial de $C_0 = 4{,}0\text{ mg/L}$. Sabendo que a meia-vida do fármaco é de $t_{1/2} = 4{,}0\text{ horas}$ e que a Concentração Inibitória Mínima ($\text{MIC}$) necessária para matar a bactéria causadora da pneumonia no sangue é de $\text{MIC} = 0{,}25\text{ mg/L}$, calcule a constante $k_e$ (em $\text{h}^{-1}$) e determine analiticamente após quantas horas ($t$) a concentração do fármaco cairá para o limiar de $\text{MIC} = 0{,}25\text{ mg/L}$, explicando o fundamento farmacológico pelo qual a interrupção precoce das doses diárias seleciona superbactérias resistentes.",
            [
                r"A constante de eliminação é $k_e \approx 0{,}1733\text{ h}^{-1}$; a concentração atinge a MIC de 0,25 mg/L após exatamente 16,0 horas (4 meias-vidas); interromper o esquema posológico antes do tempo deixa concentrações residuais subterapêuticas no sangue que matam apenas bactérias fracas e selecionam clones mutantes resistentes.",
                "A constante de eliminação é zero e o antibiótico permanece no organismo para sempre em concentração eterna.",
                "A concentração cai abaixo da MIC em apenas dez segundos exigindo injeções contínuas a cada minuto.",
                "O tempo calculado é de cem horas e o antibiótico se transforma espontaneamente em glicose pura.",
                "A taxa de eliminação independe do fígado e dos rins de acordo com a conservação de massa de Lavoisier."
            ],
            "A",
            r"Cálculo analítico dos parâmetros farmacocinéticos de decaimento: A constante de velocidade de eliminação de primeira ordem é obtida diretamente da meia-vida plasmática: $k_e = \frac{\ln(2)}{t_{1/2}} = \frac{0{,}69315}{4{,}0\text{ h}} \approx 0{,}17329\text{ h}^{-1} \approx 0{,}1733\text{ h}^{-1}$. Para encontrar o tempo necessário para que a concentração plasmática despenque de $C_0 = 4{,}0\text{ mg/L}$ para $C(t) = 0{,}25\text{ mg/L}$: $\frac{C(t)}{C_0} = \frac{0{,}25}{4{,}0} = \frac{1}{16} = \left( \frac{1}{2} \right)^4$.",
            r"Determinação temporal e correlação com a pressão seletiva microbiológica: Como a razão de concentração corresponde exatamente a quatro reduções sucessivas por fator de dois ($2^4 = 16$), decorreram exatamente 4 meias-vidas: $t = 4 \times t_{1/2} = 4 \times 4{,}0\text{ h} = 16{,}0\text{ horas}$. (Ou pelo logaritmo neperiano: $0{,}25 = 4{,}0 \cdot e^{-0{,}1733 t} \implies \ln(0{,}0625) = -0{,}1733 t \implies -2{,}7726 = -0{,}1733 t \implies t \approx 16{,}0\text{ h}$). Se o paciente interrompe o tratamento antes dos 7 a 10 dias recomendados ou atrasa as doses diárias, os níveis séricos do antibiótico caem para a 'janela de seleção de mutantes' (faixa entre a concentração de prevenção de mutações e a MIC): nessa concentração submínima, as bactérias ordinárias mais sensíveis morrem, mas as raras subpopulações portadoras de bombas de efluxo ou mutações em enzimas gyrase sobrevivem, multiplicando-se vigorosamente e estabelecendo uma infecção secundária incurável por aquele fármaco."
        ),
        (
            r"A contaminação global dos oceanos por microplásticos representa uma rota crítica de bioacumulação trófica e exposição humana a desreguladores endócrinos. O Bisfenol A ($\text{BPA}$, $\text{C}_{15}\text{H}_{16}\text{O}_2$, massa molar $228\text{ g/mol}$) é um plastificante monomérico utilizado na produção de policarbonatos que exibe Coeficiente de Partição Octanol-Água de $\log K_{\text{ow}} \approx 3{,}40$ ($K_{\text{ow}} \approx 2.512$). Uma micropartícula de plástico no mar com volume de $1{,}0\text{ mm}^3$ e densidade de $1{,}05\text{ g/cm}^3$ adsorve BPA da água marinha (onde a concentração do poluente é de $1{,}0\text{ \mu g/L} = 1{,}0 \times 10^{-6}\text{ g/L}$) até o equilíbrio de partição interfacial: $C_{\text{plástico}} = K_{\text{ow}} \cdot C_{\text{água}}$. Calcule a concentração de BPA retida no interior da micropartícula plástica (em $\text{mg/kg}$ ou $\text{ppm}$) e determine quantas vezes essa concentração no plástico supera a concentração na água marinha ao redor, explicando por que os microplásticos atuam como 'superconcentradores' químicos de toxinas lipofílicas na cadeia trófica aquática.",
            [
                r"A concentração no microplástico atinge aproximadamente 2,51 mg/kg (2,51 ppm); essa concentração interna é mais de 2.500 vezes superior à concentração da água marinha circundante, comprovando que plásticos funcionam como esponjas hidrofóbicas que concentram compostos orgânicos persistentes nos tecidos de peixes e humanos.",
                "A concentração no plástico é de zero ppm porque plásticos não interagem com substâncias químicas aquosas.",
                "A concentração é de um milhão de ppm destruindo a matéria do oceano por dissolução atômica.",
                "O microplástico quebra o bisfenol em gás hélio puro de acordo com a conservação de energia.",
                "A concentração interna é dez vezes menor que na água comprovando a ação purificadora dos polímeros."
            ],
            "A",
            r"Cálculo da concentração de partição em equilíbrio interfacial: Pelo modelo de partição hidrofóbica com base no coeficiente octanol-água ($K_{\text{ow}} = 10^{3{,}40} \approx 2.511{,}89$): a concentração de equilíbrio do contaminante adsorvido na matriz polimérica apolar do plástico em contato com a fase aquosa é: $C_{\text{plástico}} = K_{\text{ow}} \cdot C_{\text{água}} = 2.511{,}89 \times (1{,}0 \times 10^{-6}\text{ g/L}) \approx 2{,}512 \times 10^{-3}\text{ g/L}$. Como a densidade do polímero é $\approx 1{,}05\text{ kg/L}$, convertendo para base de massa: $C_{\text{plástico}} = \frac{2{,}512 \times 10^{-3}\text{ g/L}}{1{,}05\text{ kg/L}} \approx 2{,}39 \times 10^{-3}\text{ g/kg} \approx 2{,}39\text{ mg/kg} \approx 2{,}4\text{ a } 2{,}5\text{ ppm}$.",
            r"Fundamentação ecotoxicológica do papel de carreador concentrador de poluentes: A razão entre a concentração no interior da partícula e a concentração na massa de água é expressa diretamente pelo coeficiente de partição: $\frac{C_{\text{plástico}}}{C_{\text{água}}} \approx 2.500$. Por possuírem esqueleto macromolecular predominantemente apolar (cadeias saturadas de carbono), os microplásticos comportam-se na água marinha exatamente como microgotas de óleo estáveis. Substâncias químicas poluentes orgânicas persistentes (POPs, como pesticidas clorados, PCBs, dioxinas e bisfenóis) possuem solubilidade aquosa baixíssima e migram termodinamicamente para dentro da matriz plástica para diminuir sua energia livre de solvatação. Quando um crustáceo ou zooplâncton engole a micropartícula, essas substâncias concentradas são liberadas pelos fluidos gástricos ricos em lipídios e absorvidas pelo tecido adiposo do animal, sofrendo biomagnificação exponencial a cada elo trófico até atingir os seres humanos."
        ),
        (
            r"A síntese industrial do 'Polietileno de Baixa Densidade' (PEBD) é conduzida em reatores tubulares de altíssima pressão operando sob condições extremas de $1.500\text{ a } 3.000\text{ bar}$ ($1.500\text{ a } 3.000\text{ atmosferas}$) e temperaturas de $200^\circ\text{C a } 300^\circ\text{C}$, via mecanismo de polimerização radicalar livre com iniciadores peróxidos orgânicos. Em contrapartida, o 'Polietileno de Alta Densidade' (PEAD) é sintetizado em baixíssimas pressões ($1\text{ a } 50\text{ bar}$) utilizando catalisadores de coordenação de Ziegler-Natta ($\text{TiCl}_4 / \text{Al(C}_2\text{H}_5)_3$) ou catalisadores de Phillips. Qual é o mecanismo intramolecular de 'transferência de cadeia' (*backbiting*) que ocorre na polimerização radicalar de alta pressão para gerar ramificações curtas de butila e etila, e por que a presença dessas ramificações no PEBD reduz sua densidade ($\rho \approx 0{,}915-0{,}925\text{ g/cm}^3$) e ponto de fusão em comparação com a arquitetura linear do PEAD ($\rho \approx 0{,}945-0{,}965\text{ g/cm}^3$)?",
            [
                r"Em alta pressão radicalar, o centro ativo do radical livre terminal ataca a própria cadeia carbônica através de um anel pseudo-hexagonal de 6 membros (backbiting), transferindo o elétron desemparelhado para um carbono interno e gerando ramificações curtas; essas ramificações espaçam estericamente as cadeias impedindo o empacotamento compacto e a cristalização densa, tornando o PEBD mais leve, flexível e de menor ponto de fusão que o PEAD linear.",
                "O PEBD é mais leve porque contém milhões de bolhas de ar aprisionadas no interior dos átomos de carbono.",
                "Os catalisadores de Ziegler-Natta quebram o etileno transformando o PEAD em metal titânio puro.",
                "A polimerização radicalar consome os prótons do polímero reduzindo o peso atômico do plástico a zero.",
                "A densidade do polímero independe de sua estrutura espacial sendo ditada unicamente pela cor do grânulo."
            ],
            "A",
            r"Mecanismo de transferência intramolecular de cadeia (*Backbiting*): Na síntese em alta pressão do PEBD, a extremidade da cadeia polimérica em crescimento é um radical livre secundário extremamente reativo: $-\text{CH}_2-\text{CH}_2^\bullet$. Por conformação termodinâmica preferencial de enrolamento da cadeia em solução supercrítica, a ponta radicalar dobra-se sobre si mesma formando um anel cíclico transitório de 6 membros termodinamicamente favorável. O radical terminal abstrai um átomo de hidrogênio do quinto carbono da própria cadeia ($1,5\text{-shift}$ de hidrogênio). O elétron desemparelhado transfere-se para o interior da cadeia, e o crescimento subsequente de etileno a partir daquele ponto gera uma ramificação lateral curta de quatro carbonos (ramificação n-butila).",
            r"Efeito da topologia molecular no empacotamento cristalino e densidade: O polietileno de alta densidade (PEAD) sintetizado por Ziegler-Natta possui cadeias rigorosamente lineares, desprovidas de ramificações laterais desordenadas. Essas cadeias retas empacotam-se com facilidade geométrica paralela em lamelas cristalinas ortorrômbicas compactas, atingindo altos teores de cristalinidade ($70\%\text{ a } 85\%$) e densidades elevadas ($\rho \approx 0{,}96\text{ g/cm}^3$), o que lhe confere alta rigidez mecânica e ponto de fusão superior ($~135^\circ\text{C}$). Já no PEBD, as centenas de ramificações laterais curtas de butila e etila projetam-se no espaço como obstáculos estéricos que impedem o alinhamento das cadeias: a cristalinidade despenca para modestos $40\%\text{ a } 50\%$, criando grandes domínios amorfos desordenados com maior volume livre, o que reduz a densidade para $\rho \approx 0{,}92\text{ g/cm}^3$ e o ponto de fusão para $\sim 110^\circ\text{C}$, tornando-o ideal para filmes plásticos flexíveis e sacolas."
        ),
        (
            r"A resistência a antibióticos beta-lactâmicos (como penicilinas e cefalosporinas) em cepas de superbactérias patogênicas hospitalares (como *Klebsiella pneumoniae* KPC e *Pseudomonas aeruginosa*) é frequentemente mediada pela expressão plasmidial da enzima Beta-Lactamase. A molécula da penicilina baseia-se em um anel central de quatro membros altamente tensionado denominado 'anel beta-lactâmico', que atua como um análogo de substrato suicida mimetizando o dipeptídeo D-Alanil-D-Alanina e inibindo irreversivelmente a enzima transpeptidase (PBP, *Penicillin-Binding Protein*) necessária para a síntese da parede celular bacteriana de peptideoglicano. Qual é a reação química de inativação hidrolítica que a enzima beta-lactamase realiza sobre a estrutura da penicilina, e qual estratégia farmacológica de combinação molecular com Inibidores de Beta-Lactamase (como a associação de Amoxicilina com Ácido Clavulânico) foi desenvolvida para restaurar a eficácia terapêutica?",
            [
                r"A enzima beta-lactamase catalisa a hidrólise enzimática irreversível da ligação amida do anel beta-lactâmico de quatro membros, abrindo o anel e destruindo a capacidade do antibiótico de ligar-se à transpeptidase; o ácido clavulânico atua como um inibidor suicida que se liga irreversivelmente à beta-lactamase e a neutraliza, permitindo que a amoxicilina atue livremente na destruição da parede celular bacteriana.",
                "A beta-lactamase quebra os átomos de carbono da penicilina em partículas de hidrogênio gasoso inflamável.",
                "O ácido clavulânico é um antibiótico radioativo que queima a bactéria através de raios gama artificiais.",
                "A enzima beta-lactamase transforma a penicilina em açúcar nutritivo para a multiplicação dos vírus.",
                "O anel beta-lactâmico possui cinco mil átomos e resiste a qualquer tipo de hidrólise química na água."
            ],
            "A",
            r"Bioquímica da hidrólise do anel beta-lactâmico: O anel beta-lactâmico é uma amida cíclica de 4 membros com ângulos de ligação de aproximadamente $90^\circ$ (muito inferiores ao ângulo sp3 ideal de $109{,}5^\circ$), o que confere enorme energia de tensão de anel (*ring strain*) e alta reatividade química. A enzima beta-lactamase possui um resíduo catalítico de serina em seu sítio ativo que ataca nucleofilicamente a carbonila do anel beta-lactâmico, formando um intermediário acil-enzima que sofre hidrólise imediata por uma molécula de água ativada. A ligação amida cíclica $-\text{CO}-\text{NH}-$ é cindida irreversivelmente: o anel abre-se, gerando o metabólito inativo ácido peniciloico, desprovido de tensão estrutural e incapaz de se coordenar com a PBP.",
            r"O mecanismo do inibidor suicida ácido clavulânico: Para superar essa barreira evolutiva em superbactérias, a química medicinal desenvolveu o ácido clavulânico (isolado de *Streptomyces clavuligerus*): uma molécula que possui uma estrutura beta-lactâmica modificada, desprovida de atividade antibacteriana intrínseca relevante, mas dotada de afinidade extraordinária pela enzima beta-lactamase. O ácido clavulânico atua como um *substrato suicida*: ele é reconhecido pelo sítio ativo da beta-lactamase e reage com a serina catalítica, sofrendo rearranjos químicos intramoleculares secundários que formam ligações covalentes cruzadas irremovíveis com a proteína, inativando a enzima bacteriana de forma permanente e irreversível. Com as beta-lactamases bacterianas neutralizadas, as moléculas de amoxicilina coadministradas permanecem intactas no meio biológico, atacando as PBPs e promovendo a lise osmótica letal da bactéria patogênica."
        ),
        (
            r"A síntese do Polietileno Tereftalato (PET, $\text{C}_{10}\text{H}_8\text{O}_4$), o polímero termoplástico soberano na produção de garrafas de refrigerantes e fibras de poliéster têxteis, realiza-se industrialmente através da reação de transesterificação e policondensação em duas etapas entre o Dimetil Tereftalato ($\text{DMT}$, ou Ácido Tereftálico Purificado, $\text{PTA}$) e o Etilenoglicol ($\text{EG}$), catalisada por trióxido de antimônio ($\text{Sb}_2\text{O}_3$) sob vácuo de $1\text{ mbar}$ e temperaturas de $280^\circ\text{C}$: $n\,\text{PTA} + n\,\text{EG} \longrightarrow -[\text{CO}-\text{C}_6\text{H}_4-\text{CO}-\text{O}-\text{CH}_2-\text{CH}_2-\text{O}]_n- + (2n-1)\,\text{H}_2\text{O}\uparrow$. Pelo Princípio de Le Chatelier aplicado a equilíbrios químicos de condensação reversível, qual é a justificativa termodinâmica fundamental para a aplicação de alto vácuo contínuo no reator de acabamento, e por que a reciclagem química do PET por glicólise ou metanólise (despolimerização) é tecnologicamente superior à reciclagem mecânica tradicional?",
            [
                r"O alto vácuo remove continuamente a água líquida/vapor e o etilenoglicol excedente do meio, deslocando o equilíbrio químico reversível no sentido da formação de cadeias poliméricas de altíssimo peso molecular; a reciclagem química despolimeriza o PET de volta aos monômeros puros originais (PTA e EG), removendo 100% dos corantes e contaminantes e permitindo a produção de novo PET virgem sem degradação mecânica.",
                "O vácuo é aplicado para resfriar o reator a zero grau Celsius impedindo a fusão dos grânulos plásticos.",
                "A reciclagem mecânica quebra os átomos de tereftalato em oxigênio puro sendo a única via legal autorizada.",
                "A remoção de água é desnecessária porque a presença de água líquida acelera a polimerização de plásticos.",
                "O antimônio atua como combustível que queima toda a glicose gerando poliéster sólido transparente."
            ],
            "A",
            r"Termodinâmica do equilíbrio de policondensação e o vácuo de processo: A reação de policondensação do PET é um equilíbrio químico reversível com constante de equilíbrio modesta ($K_{\text{eq}} \approx 1 \text{ a } 5$): a presença de pequenas frações molares de água ou etilenoglicol no meio reacional reage com as ligações éster recém-formadas promovendo a hidrólise e despolimerização reversa das cadeias. Pelo Princípio de Le Chatelier: para deslocar o equilíbrio vigorosamente para a direita e elevar a conversão funcional para além de $p > 0{,}998$ — permitindo que o polímero atinja pesos moleculares de $20.000\text{ a } 35.000\text{ g/mol}$ exigidos para conformar garrafas resistentes à pressão de gases —, o reator deve operar sob vácuo severo ($P < 1\text{ mmHg}$) e alta turbulência: isso vaporiza e extrai instantaneamente a água e o glicol do banho polimérico viscoso.",
            r"Vantagens e ciclo fechado da reciclagem química por despolimerização: Na reciclagem mecânica tradicional (moagem, lavagem e reextrusão térmica), o polímero sofre cisão oxidativa induzida por umidade e calor (*downcycling*), degradando a viscosidade intrínseca e acumulando corantes e aditivos de garrafas coloridas que limitam o uso em contato com alimentos (*food-grade*). Na reciclagem química por metanólise ou glicólise catalisada: o plástico descartado é reagido com excesso de metanol ou etilenoglicol, desfazendo todas as ligações éster e convertendo o polímero macromolecular de volta aos seus monômeros de partida constituintes (DMT/PTA e Etilenoglicol). Esses monômeros são destilados e purificados por cristalização fracionada, isolando espécies quimicamente idênticas às virgens derivadas do petróleo fóssil, viabilizando a Economia Circular plena sem perda de desempenho mecânico."
        ),
        (
            r"O concreto armado com vergalhões de aço é o material compósito estrutural mais consumido pela civilização moderna. Contudo, em regiões litorâneas e ambientes industriais agressivos, a durabilidade das estruturas é severamente ameaçada pelo fenômeno químico da 'Carbonatação do Concreto' e pela corrosão eletroquímica por íons cloreto ($\text{Cl}^-$). O concreto recém-curado possui alta alcalinidade interna ($\text{pH} \approx 12{,}5-13{,}5$) decorrente da saturação de hidróxido de cálcio $[\text{Ca(OH)}_2]$ gerado na hidratação do cimento, o que induz a formação de uma fina película passivante de óxido gama-férrico ($\gamma\text{-Fe}_2\text{O}_3$) sobre o aço, blindando-o contra a ferrugem. Qual é a reação química de carbonatação provocada pelo dióxido de carbono atmosférico ($\text{CO}_2$) que destrói essa reserva alcalina e como a quebra da passivação induz a expansão volumétrica da ferrugem, provocando o desplacamento mecânico catastrófico da estrutura?",
            [
                r"O dióxido de carbono difunde-se pelos microporos e reage com o hidróxido de cálcio formando carbonato de cálcio: $\text{Ca(OH)}_2 + \text{CO}_2 \to \text{CaCO}_3 + \text{H}_2\text{O}$, desabando o pH interno para valores abaixo de 9; nessa faixa ácida, a camada passivante protetora do ferro dissolve-se, e o aço oxida gerando óxidos hidratados que ocupam até 6 vezes o volume original, exercendo gigantesca pressão interna que trinca e desplaca o concreto.",
                "O CO2 queima o concreto transformando as vigas de sustentação em carvão vegetal combustível.",
                "O hidróxido de cálcio atrai elétrons do ar congelando as armaduras metálicas a vinte graus negativos.",
                "A carbonatação torna o concreto cem por cento indestrutível selando os poros com diamantes minerais.",
                "A corrosão por cloretos é um fenômeno nuclear que converte o ferro do vergalhão em chumbo líquido."
            ],
            "A",
            r"Cinética de difusão de Fick e a reação de neutralização por carbonatação: O dióxido de carbono presente no ar atmosférico ($\sim 420\text{ ppm}$) difunde-se lentamente através da rede de poros e capilares do cobrimento de concreto segundo a Primeira Lei de Difusão de Fick. Em meio à umidade interna, o $\text{CO}_2$ reage com a água formando ácido carbônico fraco ($\text{H}_2\text{CO}_3$), que neutraliza o hidróxido de cálcio (portlandita) dissolvido nos poros: $\text{Ca(OH)}_2(aq) + \text{CO}_2(g) \longrightarrow \text{CaCO}_3(s) + \text{H}_2\text{O}(l)$. Essa neutralização consome a reserva tampão alcalina do cimento: o $\text{pH}$ da solução dos poros despenca de $13{,}0$ para valores inferiores a $8{,}5-9{,}0$, avançando como uma 'frente de carbonatação' da superfície externa para o interior.",
            r"Quebra da passivação eletroquímica e delaminação expansiva (*Spalling*): Pelo clássico Diagrama de Pourbaix (potencial versus $\text{pH}$) para o sistema ferro-água: em $\text{pH} > 11{,}5$, o ferro metálico é termodinamicamente passivo, recoberto por uma camada nanométrica impermeável de $\gamma\text{-Fe}_2\text{O}_3$. Contudo, quando a frente de carbonatação atinge a profundidade dos vergalhões de aço ($\text{pH} < 9$), a película passivante dissolve-se eletroquimicamente: na presença de água e oxigênio dissolvidos, o ferro oxida-se livremente formando oxi-hidróxidos de ferro hidratados ($\text{Fe(OH)}_3$ e $\text{Fe}_2\text{O}_3 \cdot n\text{H}_2\text{O}$, ferrugem). Esses produtos de corrosão possuem volume molar de $3\text{ a } 6\text{ vezes}$ superior ao do ferro metálico virgem original. Essa gigantesca expansão volumétrica de fase sólida confina-se nos poros do concreto rígido, gerando tensões de tração interna monumentais que superam a resistência mecânica do material ($\sigma_{\text{tração}} > 3-4\text{ MPa}$), provocando fissuração profunda, descolamento e colapso de vigas e pontes."
        ),
        (
            r"O desenvolvimento farmacêutico de nanopartículas poliméricas biodegradáveis de PLA-PEG (copolímero de Poliácido Lático e Polietilenoglicol) representa a vanguarda dos sistemas de liberação controlada de fármacos quimioterápicos contra o câncer (*Drug Delivery Systems*). O quimioterápico hidrofóbico Paclitaxel (utilizado no tratamento de tumores sólidos) é altamente insolúvel em água e apresenta grave toxicidade sistêmica quando administrado por via venosa convencional. Qual mecanismo físico-químico permite que as cadeias hidrofílicas de PEG projetem-se para o exterior da nanopartícula formando uma concha protetora hidratada (*stealth effect* ou efeito furtivo), impedindo a opsonização por proteínas plasmáticas e a fagocitose prematura pelo Sistema Fagocítico Mononuclear no fígado e baço, e através de qual anomalia vascular tumoral (Efeito EPR, *Enhanced Permeability and Retention*) essas nanopartículas acumulam-se preferencialmente no tecido cancerígeno?",
            [
                r"A camada de PEG forma uma barreira estérica e hidrofílica de hidratação densa que blinda a nanopartícula contra a adsorção de proteínas opsoninas, prolongando seu tempo de circulação no sangue; as nanopartículas vazam pelos poros endoteliais fenestrados anormais dos vasos sanguíneos do tumor e acumulam-se lá devido à drenagem linfática deficiente (Efeito EPR), liberando o quimioterápico no alvo com mínima toxicidade aos tecidos sadios.",
                "O PEG dissolve a corrente sanguínea transformando o plasma em vapor aquoso quente.",
                "A nanopartícula quebra as células do fígado utilizando raios elétricos de indução nuclear.",
                "O paclitaxel atua como uma vacina que impede a multiplicação de bactérias no estômago.",
                "As nanopartículas são atraídas por ímãs que o paciente engole antes da sessão de quimioterapia."
            ],
            "A",
            r"A físico-química interfacial da concha de peguilação (*Stealth Nanoparticles*): O copolímero anfifílico automonta-se espontaneamente em meio aquoso formando micelas/nanopartículas com núcleo hidrofóbico denso de PLA (onde o fármaco apolar Paclitaxel fica aprisionado) e uma coroa externa de cadeias lineares de Polietilenoglicol ($\text{PEG}$, $-\text{CH}_2-\text{CH}_2-\text{O}-$). As moléculas de PEG coordenam fortemente moléculas de água por pontes de hidrogênio, gerando uma concha de solvatação aquosa densa e flexível. Essa couraça hidratada impõe uma repulsão estérica e entrópica formidável: quando imunoglobulinas e proteínas do sistema complemento (opsoninas) tentam adsorver na partícula, o custo de energia livre para desidratar e comprimir as cadeias de PEG é extremamente desfavorável ($\Delta G > 0$). Sem opsonização, a partícula não é reconhecida pelos receptores de macrófagos hepáticos de Kupffer, ampliando sua meia-vida de circulação sanguínea de minutos para mais de 24 horas.",
            r"O Efeito EPR (*Enhanced Permeability and Retention*) e o direcionamento passivo: Tecidos tumorais em rápido crescimento secretam fatores angiogênicos (como VEGF) que induzem a formação desordenada e descontrolada de novos vasos sanguíneos. Esse endotélio microvascular tumoral é hipermeável e defectivo, exibindo grandes fenestrações intercelulares e poros microscópicos de $100\text{ a } 800\text{ nanômetros}$ (enquanto o endotélio de tecidos sadios possui junções oclusivas estreitas de $< 2\text{ nm}$). Ao circularem repetidamente pelo organismo, as nanopartículas de PLA-PEG com diâmetro nanométrico calibrado ($\sim 100-150\text{ nm}$) extravasam preferencialmente através dessas fendas vasculares diretamente para o interstício tumoral. Associado ao fato de que tumores sólidos não possuem vasos linfáticos funcionais para drenar fluidos, as nanopartículas ficam retidas na massa maligna (*Enhanced Retention*), degradando o PLA lentamente por hidrólise e liberando doses maciças de Paclitaxel no coração do tumor, poupando células saudáveis."
        ),
        (
            r"Em estudos de ecotoxicologia ambiental avançada, a determinação da persistência de aditivos químicos em plásticos descartados avalia a cinética de degradação fotolítica do Poliestireno (PS, utilizado em copos descartáveis e bandejas de isopor) sob radiação solar ultravioleta UV-B ($\lambda \sim 290-315\text{ nm}$). A energia dos fótons na faixa UV-B é de aproximadamente $380\text{ a } 415\text{ kJ/mol}$, o que é suficiente para cindir homoliticamente a ligação carbono-hidrogênio terciária benzílica ($\text{C}-\text{H}$, energia de dissociação $\sim 356\text{ kJ/mol}$) do esqueleto do poliestireno: $-\text{CH}_2-\text{CH}(\text{C}_6\text{H}_5)- \xrightarrow{h\nu} -\text{CH}_2-\text{C}^\bullet(\text{C}_6\text{H}_5)- + \text{H}^\bullet$. Na presença de oxigênio atmosférico, esse radical benzílico reage rapidamente formando radicais peroxila ($\text{ROO}^\bullet$), que desencadeiam uma reação em cadeia de auto-oxidação gerando grupos carbonila ($\text{C}=\text{O}$), quebra de cadeias macromoleculares e cisão do anel aromático. Sabendo que essa fragmentação foto-oxidativa superficial não decompõe o plástico em substâncias inofensivas, mas sim o transforma em microplásticos friáveis e nanoplásticos invisíveis que lixiviam compostos orgânicos voláteis (como estireno monomérico cancerígeno), qual é o erro conceitual em afirmar que 'a radiação do Sol elimina o lixo plástico das praias e resolve a poluição'?",
            [
                r"A radiação ultravioleta do Sol não destrói o plástico; ela apenas provoca a quebra foto-oxidativa das macromoléculas em trilhões de microplásticos e nanoplásticos microscópicos mais perigosos e bioacumulativos, liberando monômeros tóxicos como estireno e aditivos químicos na água e areia das praias.",
                "O Sol elimina o plástico completamente transformando todo o polímero em oxigênio gasoso puro.",
                "A radiação UV queima o poliestireno por reação nuclear de fusão de hidrogênio em hélio.",
                "O plástico exposto ao sol ganha peso virando barras pesadas de ferro metálico inquebrável.",
                "A auto-oxidação é um fenômeno benéfico que transforma o isopor em alimento nutritivo para peixes marinhos."
            ],
            "A",
            r"Mecanismo de foto-oxidação e fragmentação mecânica do poliestireno: A quebra foto-iniciada de ligações $\text{C}-\text{H}$ benzílicas por absorção quântica de fótons UV-B gera radicais livres na superfície externa do polímero. Pelo ciclo clássico de auto-oxidação de Bolland e Gee: os radicais reagem instantaneamente com o oxigênio atmosférico ($\text{R}^\bullet + \text{O}_2 \to \text{ROO}^\bullet$), propagando abstrações de hidrogênio e gerando hidroperóxidos instáveis ($\text{ROOH}$). A decomposição homolítica desses hidroperóxidos promove a reação de cisão beta de cadeias, quebrando a espinha dorsal macromolecular em fragmentos curtos. O poliestireno perde sua elasticidade e tenacidade mecânica, tornando-se extremamente quebradiço, amarelado e fissurado.",
            r"A armadilha ecotoxicológica da miniaturização persistente: O impacto das ondas marítimas e o atrito mecânico da areia estilhaçam facilmente essas camadas externas fragilizadas. Longe de 'eliminar' a matéria plástica da biosfera (o que violaria Lavoisier), a energia solar apenas fraciona um único copo de isopor visível de $5\text{ gramas}$ em bilhões de micropartículas e nanoplásticos invisíveis de escala submicrométrica ($< 1\text{ }\mu\text{m}$). Como a área superficial exposta multiplica-se em ordens de magnitude, esses nanoplásticos lixiviam monômeros residuais de estireno livre (reconhecido como provável carcinógeno humano pela IARC), bisfenóis e ftalatos para a água do mar. Além disso, devido ao seu diâmetro microscópico, essas partículas atravessam membranas celulares biológicas e barreiras intestinais de animais marinhos e humanos, disseminando toxicidade sistêmica no planeta."
        ),
        (
            r"Em química verde e engenharia de biopolímeros, os polihidroxialcanoatos (PHAs, com destaque para o poli-3-hidroxibutirato, P3HB) constituem uma classe fascinante de termoplásticos verdadeiramente biocompatíveis e $100\%$ biodegradáveis produzidos por fermentação bacteriana intracelular. Bactérias como *Cupriavidus necator* acumulam grânulos de P3HB no citoplasma como reserva energética de carbono sob condições de estresse nutricional (excesso de fonte de carbono e carência de nitrogênio ou fósforo): $n\,\text{Acetil-CoA} \longrightarrow \text{P3HB}$. Em solos agrícolas úmidos ou no ambiente marinho, o P3HB é totalmente degradado por bactérias e fungos naturais que secretam a enzima exo-enzimática PHA-despolimerase. Qual é o mecanismo cinético e bioquímico dessa biodegradação ambiental e por que os PHAs decompõem-se com sucesso mesmo em águas marinhas frias, ao contrário do PLA que exige usinas de compostagem industrial operando a $60^\circ\text{C}$?",
            [
                r"Bactérias ambientais onipresentes secretam enzimas PHA-despolimerases que realizam a hidrólise enzimática das ligações éster na superfície do P3HB mesmo em temperaturas ambientes marinhas (15°C a 25°C), convertendo o polímero em monômeros de ácido 3-hidroxibutírico que são absorvidos e metabolizados em CO2 e água; o PLA possui alta temperatura de transição vítrea (Tg ~60°C) e não sofre hidrólise espontânea no mar, demandando o calor e umidade controlados da compostagem industrial para iniciar sua degradação.",
                "O P3HB desaparece por combustão atômica espontânea ao tocar na água salgada do mar.",
                "As bactérias transformam o P3HB em petróleo fóssil recuperando o combustível gasto no trator.",
                "O PLA degrada-se em um segundo na água fria enquanto o P3HB é recalcitrante por séculos.",
                "A degradação de bioplásticos viola o ciclo de carbono da biosfera de acordo com a biologia geral."
            ],
            "A",
            r"Enzimologia da despolimerização marinha de PHAs: Os polihidroxialcanoatos são polímeros biológicos naturais sintetizados por procariotos ao longo de bilhões de anos de evolução na Terra. Por conseguinte, a biosfera desenvolveu uma ampla diversidade de bactérias e fungos saprófitos (como espécies de *Pseudomonas*, *Streptomyces* e *Alcaligenes*) que habitam solos, rios e oceanos profundos e secretam a enzima extracelular PHA-despolimerase. Essa enzima possui um domínio de ligação a substrato sólido que se ancora na superfície do P3HB e um domínio catalítico com a clássica tríade catalítica Serina-Histidina-Ácido Aspártico (similar às lipases), que hidrolisa eficientemente as ligações éster alifáticas em temperatura ambiente marinha ($15^\circ\text{C a } 25^\circ\text{C}$). O produto da clivagem é o ácido R-3-hidroxibutírico, um metabólito fisiológico natural que é absorvido pelas células bacterianas e oxidado no Ciclo de Krebs em $\text{CO}_2$ e $\text{H}_2\text{O}$ sem nenhum resíduo tóxico em poucas semanas.",
            r"O gargalo termodinâmico do PLA e a necessidade de compostagem industrial: Em contrapartida, o Poliácido Lático (PLA) é um poliéster alifático que, embora derivado de açúcares vegetais, não é sintetizado naturalmente por células procarióticas na biosfera. As enzimas bacterianas comuns não reconhecem nem conseguem ancorar em sua superfície cristalina. A degradação do PLA requer inicialmente um processo puramente abi полнойtico de *hidrólise térmica espontânea* da cadeia de poliéster. Contudo, a Temperatura de Transição Vítrea do PLA é de $\text{Tg} \approx 58^\circ\text{C a } 60^\circ\text{C}$. Em temperaturas ambientes marítimas ($< 25^\circ\text{C}$), as cadeias moleculares do PLA encontram-se em estado 'vítreo', rígido e impermeável: as moléculas de água não conseguem penetrar na matriz polimérica e a taxa de hidrólise é praticamente nula (uma garrafa de PLA no mar comporta-se quase como uma garrafa de PET comum, durando dezenas de anos). Somente em reatores de compostagem industrial — onde a decomposição termofílica de resíduos orgânicos eleva a temperatura controlada para $60^\circ\text{C}$ sob umidade de $90\%$ —, o PLA transita para o estado 'borrachoso', permitindo a difusão da água, quebra das cadeias em oligômeros solúveis e subsequente mineralização biológica."
        ),
        (
            r"O grafeno e os nanotubos de carbono representam o ápice do desenvolvimento de nanomateriais sintéticos de carbono no século XXI, exibindo condutividade elétrica superior à do cobre, condutividade térmica superior à do diamante e resistência mecânica cem vezes maior que a do aço mais resistente. O grafeno consiste em uma monocamada bidimensional plana de átomos de carbono com espessura atômica de apenas um átomo ($0{,}34\text{ nm}$), organizados em uma rede cristalina hexagonal perfeita de colmeia com hibridização $\text{sp}^2$. Pela estrutura de bandas quântica do grafeno formulada por Philip Wallace, os elétrons de valência deslocalizados movem-se na rede com velocidade efetiva de aproximadamente $v_F \approx 1{,}0 \times 10^6\text{ m/s}$ (cerca de 300 vezes mais lento que a velocidade da luz no vácuo, mas milhares de vezes superior à velocidade de elétrons em condutores metálicos comuns), comportando-se relativisticamente como 'Férmions de Dirac sem massa' governados pela Equação de Dirac bidimensional em vez da clássica Equação de Schrödinger. Qual inovação tecnológica de impacto na transição energética global e armazenamento de eletricidade é possibilitada pela altíssima condutividade e gigantesca área superficial teórica do grafeno ($\approx 2.630\text{ m}^2/\text{g}$)?",
            [
                r"O desenvolvimento de supercapacitores e eletrodos de baterias de íons de lítio ultrarrápidas capazes de recarregar veículos elétricos e eletrônicos em poucos minutos com dezenas de milhares de ciclos de vida útil e estabilidade térmica extrema.",
                "A fabricação de fios de náilon para pesca de peixes que pegam fogo embaixo da água doce.",
                "A transformação de carvão mineral em petróleo cru espontâneo sem uso de refinaria.",
                "A quebra da gravidade terrestre permitindo que carros elétricos flutuem como naves espaciais.",
                "A substituição da água potável por tubos de carbono puro nos bebedouros das escolas públicas."
            ],
            "A",
            r"Física do transporte balístico e mobilidade de portadores no grafeno: Cada átomo de carbono na rede bidimensional do grafeno realiza três fortes ligações covalentes sigma ($\sigma$) coplanares a $120^\circ$ via orbitais híbridos $\text{sp}^2$, responsáveis por sua imensa tenacidade e módulo de Young ($E \approx 1{,}0\text{ TPa}$). O orbital $2p_z$ perpendicular remanescente em cada átomo funde-se em uma rede contínua de orbitais deslocalizados $\pi$, formando bandas de valência e condução que se tocam exatamente em seis vértices da Zona de Brillouin (os *Pontos de Dirac*). Como a dispersão de energia é rigorosamente linear ($E(k) = \hbar v_F |k|$), os elétrons comportam-se como partículas com massa de repouso efetiva nula, exibindo transporte eletrônico quase balístico à temperatura ambiente com mobilidade de portadores de carga assombrosa ($\mu > 200.000\text{ cm}^2/(\text{V}\cdot\text{s})$ contra modestos $1.400\text{ cm}^2/(\text{V}\cdot\text{s})$ no silício).",
            r"Revolução nos Supercapacitores de Dupla Camada Eletroquímica (EDLC): Em dispositivos eletroquímicos de armazenamento de energia, a capacitância é governada pela clássica relação: $C = \frac{\varepsilon \cdot A}{d}$, onde $A$ é a área de superfície interfacial eletrodo-eletrólito acessível e $d$ é a espessura da dupla camada de Helmholtz na escala nanométrica. Por apresentar a maior área superficial específica de qualquer material condensado conhecido no universo ($\sim 2.630\text{ m}^2\text{ por grama}$ de carbono puro), um único grama de grafeno possui área de contato equivalente a quase três campos de futebol inteiros. Incorporado como eletrodo em supercapacitores, o grafeno adsorve densidades astronômicas de íons de eletrólitos iônicos sem sofrer transformações de fase redox destrutivas, operando com densidades de potência gigantescas que permitem recargas fulminantes de ônibus e carros elétricos em menos de 3 minutos com vida útil de centenas de milhares de ciclos sem degradação química."
        ),
        (
            r"Em patologia ambiental e medicina preventiva, o Bisfenol A (BPA) e certos plastificantes da classe dos Ftalatos (como o DEHP, Di-2-etilhexilftalato, adicionado ao PVC para torná-lo flexível) são classificados formalmente como 'Desreguladores Endócrinos' (EDCs, *Endocrine Disrupting Chemicals*). Ao contrário da toxicologia tradicional regida pela clássica máxima de Paracelso ('a dose faz o veneno', onde a gravidade da lesão é proporcional à dose linear crescente), os desreguladores endócrinos exibem frequentemente curvas dose-resposta não monotônicas (curvas em formato de 'U' ou 'U invertido'), nas quais doses ultrabaixas na escala de nanogramas por quilo ($\text{ng/kg}$) desencadeiam efeitos biológicos deletérios mais graves do que doses intermediárias. Qual é a justificativa molecular baseada na cinética de receptores hormonais nucleares e na saturação de retroalimentação (*feedback*) fisiológica que explica por que doses minúsculas de aditivos plásticos sintéticos lixiviados desestabilizam o sistema reprodutivo e metabólico humano?",
            [
                r"Em doses ultrabaixas, as moléculas sintéticas mimetizam hormônios naturais e ligam-se a receptores nucleares que possuem altíssima afinidade fisiológica, desencadeando transcrição gênica fora de época; em doses altas, o excesso de ligantes satura os receptores e ativa mecanismos de retroalimentação celular negativa (internalização e degradação de receptores), atenuando a resposta biológica aparente.",
                "Em doses ultrabaixas o plástico atua como um veneno radioativo que explode as células da tireoide.",
                "As doses baixas congelam os hormônios enquanto as doses altas aquecem o fígado a cinquenta graus.",
                "Os desreguladores endócrinos não existem sendo apenas uma hipótese sem comprovação médica no SUS.",
                "Doses minúsculas quebram o código genético humano transformando os cromossomos em anéis plásticos de PVC."
            ],
            "A",
            r"Biologia molecular de receptores nucleares hormonais: O sistema endócrino humano opera sob controle homeostático ultrafino, no qual hormônios endógenos (como o $17\beta\text{-estradiol}$ e a testosterona) circulam no plasma em concentrações infinitesimais, na faixa picomolar a nanomolar ($10^{-12}\text{ a } 10^{-9}\text{ mol/L}$). Os Receptores de Estrogênio nucleares ($\text{ER}\alpha$ e $\text{ER}\beta$) evoluíram para responder com altíssima sensibilidade a essas concentrações basais. O Bisfenol A ($\text{BPA}$) possui homologia estrutural com o anel fenólico do estradiol, conseguindo acoplar-se na fenda de ligação do receptor com constante de dissociação nanomolar. Em concentrações ultrabaixas (como as liberadas por garrafas plásticas gastas ou mamadeiras antigas aquecidas), o BPA induz a dimerização do receptor e o recrutamento de coativadores da transcrição, ativando precocemente genes que controlam a puberdade, o desenvolvimento da próstata e glândulas mamárias.",
            r"A mecânica das Curvas Não Monotônicas e a falência dos testes toxicológicos clássicos: Em doses farmacológicas ou toxicológicas elevadas, a enxurrada de ligantes sintéticos nos tecidos provoca a hiperestimulação celular crônica. Para proteger o organismo contra a sobrecarga de sinalização, a célula ativa sistemas de defesa de retroalimentação negativa (*down-regulation*): os receptores hormonais são fosforilados, ubiquitinados e internalizados para destruição nos lisossomos, ou os sítios de transcrição são epigeneticamente silenciados por metilação. Paradoxalmente, a resposta tecidual colapsa ou se estabiliza em doses altas, mas manifesta máxima perturbação funcional nas doses ultrabaixas. Essa cinética não linear desafiou a regulação sanitária mundial, forçando a proibição preventiva do BPA e de ftalatos em produtos infantis e embalagens alimentícias para proteger o neurodesenvolvimento de fetos e crianças."
        ),
        (
            r"A busca por sustentabilidade e economia circular de polímeros impulsionou o avanço da 'Upcycling Química' de resíduos plásticos pós-consumo, com destaque para a Hidrogenólise Catalítica seletiva de Polietileno (PE) e Polipropileno (PP) para a produção de óleos lubrificantes de alta viscosidade e combustíveis líquidos sintéticos sustentáveis. A reação utiliza catalisadores heterogêneos nanoestruturados de rutênio ou platina ancorados em suportes ácidos de zeólitas ou alumina ($\text{Ru/TiO}_2$ ou $\text{Pt/Al}_2\text{O}_3$) operando sob atmosfera de gás hidrogênio ($\text{H}_2$) a temperaturas moderadas ($200^\circ\text{C a } 250^\circ\text{C}$): $-(\text{CH}_2-\text{CH}_2)_n- + m\,\text{H}_2 \xrightarrow{\text{Cat.}} \text{Hidrocarbonetos Líquidos } (C_{16}\text{ a } C_{35})$. Qual é o mecanismo de cisão catalítica de ligações $\text{C}-\text{C}$ saturadas e hidrogenação acoplada que diferencia essa rota limpa da tradicional 'Pirólise Térmica' desordenada que exige fornos a mais de $500^\circ\text{C}$ e gera resíduos pesados e alcatrão inútil?",
            [
                r"A hidrogenólise catalítica opera por clivagem seletiva de ligações carbono-carbono mediada pelos sítios metálicos e ácidos do catalisador em temperatura moderada, com saturação imediata dos fragmentos pelo hidrogênio dissolvido, impedindo reações secundárias de aromatização e coqueamento e produzindo hidrocarbonetos lineares puros de alto valor comercial.",
                "A pirólise tradicional queima o plástico sem oxigênio transformando todo o polímero em ouro mineral líquido.",
                "A hidrogenólise destrói os átomos de hidrogênio gerando vácuo permanente nos reatores químicos de refino.",
                "Os catalisadores de platina quebram o plástico transformando as moléculas em água destilada pura potável.",
                "A rota de upcycling é um processo biológico no qual fungos aquecem o óleo de motor a duzentos graus Celsius."
            ],
            "A",
            r"Limitações termodinâmicas da Pirólise Térmica convencional: A pirólise não catalítica comum é um processo puramente térmico e radicalar que exige temperaturas altíssimas ($500^\circ\text{C a } 800^\circ\text{C}$) para forçar a quebra homolítica não seletiva das fortes ligações $\text{C}-\text{C}$ ($\sim 347\text{ kJ/mol}$). A enorme densidade de radicais livres formados em alta temperatura sofre recombinações desordenadas, desidrogenação e reações de Diels-Alder, gerando uma mistura heterogênea caótica de gases não condensáveis leves, hidrocarbonetos aromáticos tóxicos (benzeno, tolueno), alcatrão pesado e grande quantidade de resíduo sólido carbonáceo inerte (*char* ou coque) que incrusta os reatores.",
            r"Mecanismo coordenado bifuncional da Hidrogenólise Catalítica Seletiva: Na rota de upcycling catalítico moderado, o processo opera sob conceito bifuncional metal-ácido: 1) As longas macromoléculas de polietileno fundido adsorvem-se sobre nanopartículas metálicas ativas (como platina ou rutênio), que catalisam a cisão homolítica suave de ligações $\text{C}-\text{C}$ internas por ativação interfacial em temperaturas brandas ($~200-250^\circ\text{C}$); 2) As nanopartículas metálicas dissociam simultaneamente as moléculas de gás hidrogênio ($\text{H}_2 \to 2\,\text{H}^\bullet_{\text{ads}}$) por quimissorção dissociativa. Os átomos de hidrogênio ativos migram por difusão superficial (*spillover*) e hidrogenam instantaneamente as extremidades dos fragmentos moleculares recém-clivados. Ao saturar imediatamente as duplas ligações terminais, a formação de olefinas intermediárias reativas é bloqueada: elimina-se a aromatização e o coqueamento. O comprimento médio das cadeias pode ser controlado milimetricamente pelo tempo de residência e pressão de $\text{H}_2$, convertendo sacolas e frascos plásticos descartados em lubrificantes sintéticos de alto valor e querosene de aviação sustentável (*SAF*), concretizando a mais pura Engenharia de Upcycling Molecular da Economia Circular."
        ),
        (
            r"A síntese de polímeros bioabsorvíveis para suturas cirúrgicas internas e pinos de fixação óssea utiliza a Polimerização por Abertura de Anel (ROP, *Ring-Opening Polymerization*) do dímero cíclico L-Lactídeo para produzir o Poli-L-ácido lático (PLLA) de alta massa molar, catalisada por 2-etilhexanoato de estanho(II) [octanoato de estanho, $\text{Sn(Oct)}_2$]: $n\,\text{L-Lactídeo} \xrightarrow{\text{Sn(Oct)}_2} -[\text{O}-\text{CH(CH}_3)-\text{CO}]_n-$. Durante o período de cicatrização do paciente (que varia de 6 a 12 meses), o fio cirúrgico de PLLA degrada-se in vivo sem necessidade de remoção cirúrgica dolorosa. Qual é o mecanismo químico de degradação do PLLA nos tecidos humanos e como o produto final resultante é metabolizado e eliminado naturalmente pelo corpo com total biocompatibilidade?",
            [
                r"O PLLA sofre hidrólise química espontânea e não enzimática de suas ligações éster na presença da água dos fluidos intersticiais corporais, degradando-se em moléculas de ácido L-lático livre; o ácido lático é incorporado ao Ciclo de Krebs pelas células humanas e oxidado normalmente em dióxido de carbono e água, sendo eliminado pela respiração e urina sem toxicidade residual.",
                "O fio cirúrgico de PLLA é destruído por bactérias patogênicas que causam infecção proposital no local da sutura.",
                "O polímero de PLLA quebra os ossos vizinhos gerando calor térmico de duzentos graus Celsius de cauterização.",
                "A degradação do PLLA gera ácido sulfúrico concentrado que dissolve os tecidos musculares da cirurgia.",
                "O fio de sutura sintético nunca se decompõe sendo encapsulado como uma pedra de plástico permanente no corpo."
            ],
            "A",
            r"Cinética de hidrólise em massa (*Bulk Erosion*) do PLLA: O Poli-L-ácido lático é um poliéster semicristalino hidrofóbico. Ao ser implantado em tecidos vivos a $37^\circ\text{C}$ e $\text{pH} \approx 7{,}4$, as moléculas de água do fluido intersticial permeiam lentamente os domínios amorfos do polímero. A água promove a clivagem hidrolítica espontânea das ligações éster da cadeia principal: $-\text{CO}-\text{O}- + \text{H}_2\text{O} \to -\text{COOH} + -\text{OH}$. Esse processo gera grupos terminais carboxila ácidos livres que catalisam autocataliticamente a quebra das cadeias vizinhas, reduzindo gradualmente a massa molar e a resistência mecânica do fio no ritmo exato em que o novo tecido conjuntivo cicatricial sintetiza colágeno para suportar as tensões da ferida.",
            r"Integração metabólica no Ciclo de Krebs e segurança clínica: A clivagem completa dos oligômeros resulta exclusivamente no monômero natural ácido L-lático ($\text{C}_3\text{H}_6\text{O}_3$), a mesmíssima substância sintetizada pelo músculo esquelético humano durante exercícios físicos extenuantes. As células teciduais vizinhas expressam a enzima endógena Lactato Desidrogenase ($\text{LDH}$), que oxida o L-lactato a piruvato na presença de $\text{NAD}^+$ ($\text{Lactato} + \text{NAD}^+ \to \text{Piruvato} + \text{NADH} + \text{H}^+$). O piruvato ingressa na matriz mitocondrial e é convertido em Acetil-CoA pelo complexo piruvato desidrogenase, alimentando o Ciclo do Ácido Cítrico e a fosforilação oxidativa: o polímero cirúrgico converte-se em energia celular (ATP), água pura ($\text{H}_2\text{O}$) e gás carbônico ($\text{CO}_2$) exalado pelos pulmões, constituindo o triunfo máximo dos biomateriais reabsorvíveis."
        ),
        (
            r"A disseminação vertiginosa da Resistência Antimicrobiana em ambientes hospitalares e estações de esgoto sanitário é potencializada pela 'Transferência Horizontal de Genes' (HGT, *Horizontal Gene Transfer*) entre bactérias de diferentes espécies e gêneros. O mecanismo soberano e mais alarmante de propagação do gene *blaKPC* (que codifica a temida enzima carbapenemase KPC, conferindo resistência aos antibióticos de último recurso carbapenêmicos como o meropenem) opera por meio de 'Conjugação Bacteriana' mediada por plasmídeos promíscuos de alto peso molecular associados a Transpósons móveis (como o transposon Tn4401). Como a conjugação bacteriana processa-se mecanicamente através do 'pílus sexual' (pilus conjugativo) e por que esse mecanismo transforma bactérias ambientais inofensivas do esgoto em superbactérias patogênicas mortais?",
            [
                r"A bactéria doadora portadora do plasmídeo projeta um pílus conjugativo que se ancora na bactéria receptora aproximando as membranas; um complexo relaxossomo cliva uma fita do DNA plasmidial e a transfere em fita simples pelo canal de secreção, onde ambas as bactérias sintetizam a fita complementar, transformando a receptora em uma nova superbactéria resistente capaz de disseminar o gene KPC em cascata exponencial.",
                "A conjugação ocorre quando bactérias morrem e liberam radiação gama que altera o código genético do esgoto.",
                "O pílus sexual é uma agulha que injeta antibióticos venenosos nas células humanas para matá-las.",
                "A transferência horizontal de genes só acontece em bactérias cultivadas no gelo da Antártica.",
                "O gene blaKPC é um vírus sintético criado por computadores que infecta a água de rios poluídos."
            ],
            "A",
            r"Mecanismo molecular e biofísico da Conjugação mediada pelo Sistema de Secreção Tipo IV: A bactéria doadora portadora de um plasmídeo conjugativo autônomo (como os plasmídeos da família IncF ou IncP) expressa o maquinário proteico do Sistema de Secreção Tipo IV (T4SS). Esse sistema sintetiza um apêndice filamentoso oco de pilina denominado *pílus sexual*, que se projeta no meio extracelular e faz contato físico estéreo-específico com a superfície da parede de uma bactéria receptora (mesmo de outra família taxonômica). O pílus despolimeriza e retrai-se, tracionando as duas bactérias para um contato de membranas íntimo e estável. Na origem de transferência do plasmídeo (*oriT*), a enzima relaxase (traI) realiza uma quebra sítio-específica em uma das fitas de DNA (*nick*), ligando-se covalentemente à extremidade $5'$. O complexo relaxossomo pilota a translocação ativa da fita simples de DNA através do poro do T4SS diretamente para o citoplasma da célula receptora.",
            r"Replicação em círculo rolante e amplificação no microbioma do esgoto: Conforme a fita simples de DNA é bombeada para a célula receptora, tanto a doadora quanto a receptora utilizam suas DNA polimerases III celulares para sintetizar a fita complementar coordenada (replicação por círculo rolante). Ao final do ciclo conjugativo (que dura menos de 5 minutos), a bactéria receptora adquire uma cópia idêntica do plasmídeo circular fechado, tornando-se uma nova doadora competente (*célula transconjugante*) portadora do gene funcional de resistência *blaKPC*. Nas redes de esgoto hospitalar — onde altas densidades celulares de biofilmes misturam-se com resíduos diluídos de antibióticos descartados na pia —, essa taxa de transferência atinge frequências assustadoras, convertendo bactérias aquáticas inofensivas (*Aeromonas*, *Citrobacter*) em reservatórios de multirresistência que contaminam represas e aquíferos."
        ),
        (
            r"O Prêmio Nobel de Química do ano 2000 foi concedido a Alan Heeger, Alan MacDiarmid e Hideki Shirakawa pela descoberta e desenvolvimento revolucionário dos 'Polímeros Condutores Intrínsecos' (Metais Sintéticos). Até a década de 1970, todos os polímeros plásticos eram considerados isolantes elétricos perfeitos. Os pesquisadores descobriram que o Poliacetileno trans-$-(\text{CH}=\text{CH})_n-$, um polímero linear com ligações simples e duplas rigorosamente alternadas (sistema $\pi$-conjugado), tem sua condutividade elétrica multiplicada por mais de dez milhões de vezes ($10^7\text{ vezes}$), atingindo níveis comparáveis ao cobre metálico ($\sigma > 10^5\text{ S/cm}$), quando submetido a uma 'Dopagem Química' oxidativa reversível com vapores de iodo ($\text{I}_2$): $-(\text{CH}=\text{CH})_n- + 3x/2\,\text{I}_2 \longrightarrow [(\text{CH}=\text{CH})_n^{x+}] + x\,\text{I}_3^-$. Qual é a física quântica dos portadores de carga (pólarons, bipólarons ou sólitons) que permite a mobilidade deslocalizada de elétrons em polímeros conjugados dopados, e qual tecnologia de telas ultrafinas dobráveis de smartphones (OLED) fundamenta-se nessa descoberta?",
            [
                r"A oxidação pelo iodo remove elétrons da banda de valência pi criando defeitos de rede carregados (pólarons e sólitons) que se deslocalizam livremente ao longo do esqueleto conjugado de duplas ligações alternadas, permitindo condução metálica de corrente elétrica; essa física permitiu criar Diodos Orgânicos Emissores de Luz (OLEDs), onde polímeros conjugados emitem luz brilhante ao receberem corrente elétrica em telas flexíveis de última geração.",
                "A dopagem com iodo funde o poliacetileno em fios de cobre maciço que conduzem calor a mil graus.",
                "Os elétrons do polímero são destruídos pela dopagem transformando o plástico em vácuo elétrico.",
                "O poliacetileno dopado emite radiação nuclear alfa tornando os celulares perigosos para a saúde humana.",
                "A condutividade elétrica em plásticos decorre exclusivamente da umidade da água da chuva no aparelho."
            ],
            "A",
            r"Física Quântica do Sistema $\pi$-conjugado e a distorção de Peierls: No poliacetileno trans neutro, cada carbono possui hibridização $\text{sp}^2$ e um elétron desemparelhado no orbital $2p_z$. Contudo, por causa da instabilidade termodinâmica de Peierls em redes unidimensionais, a cadeia sofre uma quebra espontânea de simetria com alternância de comprimentos de ligação ($\text{C}=\text{C}$ curta de $1{,}36\text{ \AA}$ e $\text{C}-\text{C}$ longa de $1{,}44\text{ \AA}$). Essa distorção abre um gap de energia Proibida semicondutor entre a banda $\pi$ preenchida (HOMO) e a banda $\pi^*$ vazia (LUMO) de cerca de $E_g \approx 1{,}5\text{ a } 1{,}8\text{ eV}$, tornando o polímero puro um semicondutor de baixíssima condutividade em temperatura ambiente.",
            r"Mecanismo de transporte de portadores não lineares e revolução dos OLEDs: A dopagem oxidativa (dopagem tipo p com vapores de halogênios ou ácidos próticos) remove elétrons da banda de valência $\pi$. Como a rede macromolecular de carbono é altamente deformável mecanicamente, o buraco positivo resultante estabiliza-se mediante uma distorção geométrica local da rede de ligações, criando uma quase-partícula quântica carregada denominada *Pólaron* (um cátion-radical com spin $1/2$) ou *Bipólaron* (um dicátion com spin zero). Em cadeias com degenerescência de estado fundamental (como o trans-poliacetileno), os portadores de carga primários são os *Sólitons* neutros e carregados: ondas de choque topológicas que transitam em velocidade quântica ao longo da cadeia sem espalhamento. Nos displays comerciais OLED (*Organic Light-Emitting Diode*), polímeros e pequenas moléculas conjugadas semelhantes (como Alq3 e PPV) são empilhados entre eletrodos transparentes: a injeção combinada de elétrons e buracos reconstitui éxcitons que decaem emitindo fótons luminosos com pureza cromática espetacular e contraste infinito, viabilizando telas de TV milimétricas que se enrolam como papel."
        ),
        (
            r"Em nanotoxicologia e medicina translacional, a fragmentação crônica de plásticos descartados gera partículas de 'Nanoplásticos' (com diâmetros inferiores a $100\text{ nanômetros}$, correspondentes a dimensões comparáveis a vírus biológicos e proteínas). Estudos recentes com modelos celulares e animais revelaram que nanoplásticos de poliestireno e polietileno inalados ou ingeridos possuem a capacidade singular de atravessar a Barreira Hematoencefálica (BHE) no cérebro e a Barreira Placentária humana, atingindo o feto. Ao entrarem na circulação sanguínea, essas nanopartículas sintéticas apolares são instantaneamente recobertas por uma camada organizada de proteínas plasmáticas endógenas (com destaque para albumina, apolipoproteínas e fibrinogênio), formando uma coroa molecular denominada 'Corona de Proteínas' (*Protein Corona*). Como essa coroa de proteínas engana os receptores celulares humanos induzindo a internalização por endocitose mediada e quais danos celulares (estresse oxidativo e disfunção mitocondrial) os nanoplásticos desencadeiam no tecido cerebral?",
            [
                r"A coroa de proteínas mascara a superfície sintética do nanoplástico conferindo-lhe uma 'identidade biológica falsa' que se liga a receptores celulares específicos de apolipoproteínas no endotélio cerebral, facilitando a transcitose através da Barreira Hematoencefálica; no interior dos neurônios e micróglias, a superfície apolar do polímero colapsa o potencial de membrana mitocondrial gerando excesso de Espécies Reativas de Oxigênio (EROs) e desencadeando neuroinflamação crônica.",
                "Os nanoplásticos atravessam o cérebro quebrando os ossos do crânio através de impacto mecânico direto.",
                "A coroa de proteínas transforma o nanoplástico em glicose pura que alimenta a inteligência humana.",
                "As nanopartículas são atraídas por ímãs que impedem qualquer entrada no tecido fetal humano.",
                "O poliestireno dissolve os neurônios cerebrais transformando o líquor em borracha vulcanizada dura."
            ],
            "A",
            r"Físico-química da Corona de Proteínas e a Transcitose através da BHE: Devido à sua colossal razão área/volume e hidrofobicidade superficial, os nanoplásticos possuem alta energia livre interfacial. Ao entrarem no plasma, proteínas com afinidade anfipática (como a Apolipoproteína E, ApoE) adsorvem-se espontaneamente e de forma praticamente irreversível sobre a casca do polímero, formando a 'Hard Corona'. Essa vestimenta macromolecular confere à partícula uma identidade biológica mimicada: as células endoteliais dos microvasos da Barreira Hematoencefálica possuem Receptores de Lipoproteínas de Baixa Densidade (LRP-1) que reconhecem a ApoE. O endotélio confunde o nanoplástico camuflado com uma partícula de lipoproteína endógena e o transporta ativamente através do citoplasma por *transcitose mediada por receptor*, despejando a partícula sintética diretamente no parênquima cerebral intacto.",
            r"Mecanismos de toxicidade intracelular e ativação microglial: Uma vez no ambiente neural, os nanoplásticos são internalizados por astrócitos e micróglias (os macrófagos residentes do encéfalo) por fagocitose. Os lisossomos não possuem enzimas capazes de degradar as ligações $\text{C}-\text{C}$ do polímero, provocando a ruptura da membrana lisossomal e o extravasamento de catepsinas no citosol. A interação física do nanoplástico com a membrana interna das mitocôndrias despolariza o potencial transmembrana ($\Delta \Psi_m$), interrompendo a cadeia de transporte de elétrons e disparando a síntese descontrolada de Espécies Reativas de Oxigênio ($\text{EROs}$, como ânions superóxido e radicais hidroxila). Esse estresse oxidativo maciço ativa o inflamassoma NLRP3 nas micróglias, liberando citocinas pró-inflamatórias neurotóxicas ($\text{IL}-1\beta$ e $\text{TNF}-\alpha$) que induzem apoptose neuronal e aceleram processos patológicos semelhantes às doenças de Parkinson e Alzheimer."
        ),
        (
            r"A história da regulação farmacológica e a moderna Química de Fármacos Quirais foram profundamente transformadas pela tragédia mundial da Talidomida no final da década de 1950. Prescrita para mulheres grávidas como um sedativo e antiemético seguro contra enjoos matinais, a talidomida provocou o nascimento de mais de 10.000 crianças com focomelia grave (má-formação ou ausência congênita de braços e pernas). A molécula da talidomida possui um centro estereogênico de quiralidade (um carbono assimétrico ligado a quatro substituintes diferentes), existindo sob a forma de dois enantiômeros que são imagens especulares não sobreponíveis: o $(R)\text{-talidomida}$ e o $(S)\text{-talidomida}$. Qual é a diferença na atividade farmacológica e toxicológica entre esses dois enantiômeros, e por que a administração exclusiva do enantiômero $(R)$ puro purificado em laboratório NÃO foi suficiente para evitar as anomalias congênitas teratogênicas?",
            [
                r"O enantiômero (R) possui a ação sedativa e hipnótica terapêutica desejada, enquanto o enantiômero (S) é o agente teratogênico potente que se liga à proteína cereblon e inibe o desenvolvimento dos membros do feto; contudo, a talidomida sofre racemização química espontânea rápida in vivo no pH fisiológico do sangue (7,4), interconvertendo o isômero (R) puro no isômero (S) em poucas horas dentro do corpo da gestante.",
                "O enantiômero (R) é um veneno radioativo e o enantiômero (S) é uma vitamina que protege os fetos.",
                "A talidomida não possui quiralidade sendo uma substância inorgânica mineral puramente esférica.",
                "O enantiômero (S) quebra os cromossomos por queima térmica a duzentos graus no útero materno.",
                "A tragédia da talidomida ocorreu porque as gestantes esqueceram de tomar água após o comprimido."
            ],
            "A",
            r"Estereoquímica enantiomérica e o mecanismo teratogênico do enantiômero (S): O enantiômero $(R)\text{-talidomida}$ atua como agonista de receptores cerebrais, conferindo o efeito sedativo, calmante e anti-náusea seguro. Em contrapartida, o enantiômero $(S)\text{-talidomida}$ possui conformação tridimensional complementar à fenda de ligação da proteína *Cereblon* (CRBN), o componente receptor de substrato do complexo enzimático de ubiquitina ligase E3 CRL4^CRBN. A ligação do isômero $(S)$ à cereblon promove a degradação anormal e prematura dos fatores de transcrição proteicos SALL4 e p63 no embrião em desenvolvimento, bloqueando a angiogênese e a proliferação celular nos botões de crescimento dos membros do embrião entre a terceira e a oitava semana de gestação, resultando na focomelia.",
            r"A racemização espontânea in vivo e o marco regulatório da ANVISA e FDA: Inicialmente, acreditou-se que isolar e administrar unicamente o enantiômero $(R)$ puro por cromatografia quiral resolveria o problema. Contudo, a físico-química da molécula revelou uma barreira intransponível: o átomo de hidrogênio ligado ao carbono quiral assimétrico da talidomida é fracamente ácido devido à ressonância de atração de elétrons das carbonilas da imida vizinha ($\text{pKa} \approx 10$). Em meio aquoso no $\text{pH}$ fisiológico do plasma sanguíneo ($\text{pH} = 7{,}40$), ocorre a abstração contínua desse próton pela água e bases endógenas: a molécula passa por um intermediário planar aquiral enol/enolato e sofre *racemização espontânea in vivo* com meia-vida de apenas $4\text{ a } 5\text{ horas}$. Mesmo ingerindo $100\%$ de $(R)\text{-talidomida}$ opticamente pura, o sangue da gestante atinge uma mistura racêmica equimolar ($50\% \, R$ e $50\% \, S$) antes da primeira eliminação renal. Essa descoberta trágica revolucionou a vigilância sanitária mundial: a FDA e a ANVISA estabeleceram a obrigatoriedade estrita de estudos de teratogênese e farmacocinética estereoquímica independente para cada enantiômero de qualquer novo fármaco quiral antes de autorizar ensaios clínicos em seres humanos."
        ),
        (
            r"Em engenharia de materiais poliméricos hospitalares, o PVC flexibilizado com ésteres de ftalatos (especialmente o Di-2-etilhexilftalato, DEHP, adicionado em concentrações de até $40\%$ em massa como plastificante externo para transformar o PVC rígido em mangueiras flexíveis e bolsas de sangue) é o material padrão em circuitos extracorpóreos de hemodiálise e transfusão de sangue. Como o DEHP é um aditivo 'externo' não ligado covalentemente à cadeia polimérica do PVC, ele lixivia continuamente da parede plástica para o fluido biológico: $m_{\text{lixiviado}} \propto D \cdot K \cdot \sqrt{t}$. Um paciente portador de insuficiência renal crônica submetido a sessões de hemodiálise de 4 horas, três vezes por semana, recebe uma dose intravenosa cumulativa significativa de DEHP carreado pelo plasma sanguíneo (onde o plastificante lipofílico dissolve-se nas lipoproteínas plasmáticas). No organismo humano, o DEHP sofre hidrólise enzimática rápida por lipases e esterases teciduais formando o Mono-2-etilhexilftalato ($\text{MEHP}$) e o 2-etilhexanol ($\text{2-EH}$). Qual é o mecanismo de citotoxicidade pelo qual o metabólito $\text{MEHP}$ induz toxicidade testicular e disfunção hepática através da ativação aberrante dos Receptores Ativados por Proliferadores de Peroxissomos alfa ($\text{PPAR}\alpha$), e quais polímeros alternativos livres de ftalatos (como poliuretanos termoplásticos ou poliolefinas com plastificantes de citrato) foram introduzidos em unidades de neonatologia pediátrica?",
            [
                r"O MEHP ativa de forma aberrante os receptores nucleares PPAR-alfa nos hepatócitos e células de Sertoli testiculares, provocando proliferação peroxissomal descontrolada, estresse oxidativo e apoptose de células germinativas; em neonatologia, foram introduzidos tubos e bolsas de poliolefinas ou poliuretano flexibilizados com ésteres de citrato atóxicos derivados do ácido cítrico para proteger recém-nascidos prematuros contra a toxicidade reprodutiva.",
                "O DEHP transforma o sangue dos pacientes em leite azedo por reação de fermentação alcoólica.",
                "O MEHP quebra os rins dos pacientes por indução de calor térmico de quinhentos graus Celsius.",
                "Os ftalatos são substâncias puramente benéficas que aumentam a expectativa de vida em cem anos.",
                "O PVC flexível é indestrutível e não libera nenhuma molécula química na presença de sangue."
            ],
            "A",
            r"Mecanismo de partição lipofílica e lixiviação do plastificante externo: O PVC puro possui estrutura rígida e amorfa com dipolos fortes de carbono-cloro ($\text{C}-\text{Cl}$). Para torná-lo maleável, adicionam-se moléculas volumosas de $\text{DEHP}$, que se intercalam entre as cadeias poliméricas diminuindo as interações dipolo-dipolo intermoleculares e agindo como um lubrificante molecular. Como o plastificante não é incorporado por ligações covalentes, trata-se de um sistema de equilíbrio físico de partição: o sangue total possui componentes altamente lipofílicos (lipoproteínas $\text{VLDL}$, $\text{LDL}$ e albumina com sítios hidrofóbicos). O $\text{DEHP}$ possui elevado coeficiente de partição ($\log K_{\text{ow}} \approx 7{,}5$): ao fluir pelos tubos plásticos da máquina de hemodiálise, o plastificante é termodinamicamente 'extraído' do plástico para o sangue, alcançando concentrações séricas expressivas no paciente.",
            r"Toxicidade molecular mediada por $\text{PPAR}\alpha$ e a transição para plastificantes de citrato: No fígado e gônadas, esterases clivam uma das cadeias laterais do $\text{DEHP}$, gerando o metabólito reativo Mono-2-etilhexilftalato ($\text{MEHP}$). O $\text{MEHP}$ atua como um ligante ativador potente do receptor nuclear $\text{PPAR}\alpha$ (*Peroxisome Proliferator-Activated Receptor Alpha*): a superativação crônica desse receptor induz a hiperproliferação desordenada de peroxissomos e mitocôndrias anormais, gerando vazamento massivo de peróxido de hidrogênio ($\text{H}_2\text{O}_2$) e peroxidação lipídica. Nas células de Sertoli dos testículos, isso bloqueia a síntese de testosterona e induz a morte celular programada de espermatogônias (atrofia testicular). Para proteger populações hipervulneráveis — como bebês prematuros internados em UTIs neonatais recebendo nutrição parenteral e ventilação mecânica contínua —, hospitais de ponta substituíram o PVC com DEHP por elastômeros de silicone médico, poliuretano termoplástico ou PVC plastificado com Acetiltributilcitrato ($\text{ATBC}$, um derivado biocompatível do ácido cítrico de rápida metabolização atóxica)."
        ),
        (
            r"A ferramenta metodológica de 'Avaliação do Ciclo de Vida' (ACV, padronizada pelas normas internacionais ISO 14040 e ISO 14044) avalia de forma quantitativa e holística todos os impactos ambientais de um produto do 'berço ao túmulo' (*cradle-to-grave*): desde a extração das matérias-primas virgens, processamento fabril, transporte e distribuição logística, até o uso pelo consumidor e destinação final (reciclagem, incineração com recuperação energética ou aterro). Estudos rigorosos de ACV comparando sacolas descartáveis convencionais de Polietileno de Alta Densidade (PEAD fóssil virgem, massa $m \approx 6\text{ g}$), sacolas de Papel Kraft (massa $m \approx 40\text{ g}$) e sacolas retornáveis reutilizáveis de Algodão Têxtil Orgânico (massa $m \approx 200\text{ g}$) revelaram resultados contraintuitivos que desafiam o senso comum leigo. Por que, na categoria de 'Pegada de Carbono' (Emissões de Gases de Efeito Estufa, $\text{kg CO}_2\text{eq}$) e 'Consumo Hídrico' ($\text{L de água}$), a produção de uma única sacola de algodão orgânico causa um impacto ecológico dezenas de vezes maior do que a produção de uma sacola plástica fina de PEAD, exigindo mais de $100\text{ a } 130\text{ reutilizações}$ da sacola de algodão para empatar ecologicamente com a sacola plástica simples?",
            [
                r"A produção agrícola e têxtil do algodão demanda milhares de litros de água doce para irrigação, fertilizantes, combustível de tratores, fiação e alvejamento, gerando alta pegada de carbono e eutrofização por grama de tecido; a sacola fina de PEAD utiliza apenas 6 gramas de matéria-prima fóssil processada com altíssima eficiência energética e sem gasto de água agrícola, demandando que a sacola de algodão seja reutilizada mais de 100 vezes para diluir seu impacto inicial.",
                "A sacola de algodão é radioativa e emite calor atômico que destrói a camada de ozônio da atmosfera.",
                "O polietileno fino captura o gás carbônico do ar purificando o planeta sem gastar energia.",
                "A metodologia de ACV foi revogada pela ONU por proibir o uso de qualquer tecido vegetal natural.",
                "A sacola de papel kraft possui impacto zero porque árvores crescem no solo sem consumir nutrientes."
            ],
            "A",
            r"Balanço de massa, energia incorporada e intensidade hídrica comparativa na ACV: A metodologia de Avaliação do Ciclo de Vida quantifica fluxos de entrada e saída por 'unidade funcional' (a capacidade de transportar $15\text{ kg}$ de compras do mercado para casa). 1) *Sacola de PEAD fóssil:* Pesa apenas $6\text{ gramas}$. O polietileno é derivado da nafta petroquímica com processos catalíticos de conversão com rendimento de $> 98\%$ em refinarias energeticamente integradas, sem consumo direto de água de irrigação ou área de cultivo agrícola: a pegada de carbono de uma sacola de PEAD é de aproximadamente $0{,}015\text{ a } 0{,}020\text{ kg de CO}_2\text{eq}$; 2) *Sacola de Algodão:* Para suportar a mesma carga em tecido resistente, ela exige cerca de $150\text{ a } 200\text{ gramas}$ de matéria-prima (trinta vezes mais massa que o plástico!). A cultura do algodoeiro é uma das mais intensivas em água e energia do planeta: cultivar, colher, descaroçar, tecer, tingir e lavar $200\text{ g}$ de algodão consome mais de $1.500\text{ a } 2.500\text{ litros de água doce}$ e emite cerca de $2{,}0\text{ a } 2{,}5\text{ kg de CO}_2\text{eq}$ em maquinário agrícola e transporte de fiação.",
            r"O limiar de compensação (*Break-even point*) e a gestão holística de resíduos: Dividindo o impacto de fabricação do algodão pelo impacto da sacola plástica fina: $\text{Razão} = \frac{2{,}2\text{ kg CO}_2\text{eq}}{0{,}018\text{ kg CO}_2\text{eq}} \approx 122$. Isso impõe um imperativo termodinâmico incontornável: para que uma ecobag de algodão seja verdadeiramente 'mais ecológica' do que sacolas de PEAD sob a ótica climática e hídrica, o consumidor deve utilizá-la pelo menos $130\text{ vezes}$ consecutivas. Se a ecobag for esquecida em casa e o consumidor comprar uma nova ecobag a cada mês, seu passivo ecológico para o planeta é centenas de vezes pior do que o uso de plásticos descartáveis. Contudo, a ACV também aponta que o ponto fraco devastador do plástico PEAD reside na etapa de 'Fim de Vida' (*End-of-Life*): enquanto o algodão é biodegradável e inócuo no solo, o descarte inadequado da sacola de PEAD nos oceanos perpetua o morticínio da fauna marinha por asfixia e fragmentação em microplásticos. A conclusão científica da ACV é que a sustentabilidade não reside em 'trocar magicamente um material por outro', mas sim na erradicação do descarte descartável inconsequente, na reutilização máxima de sacolas duráveis e na reciclagem mecânica plena em economia circular."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI04 | dificuldade: basico | objeto: materiais-sinteticos-medicamentos -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI04 | dificuldade: intermediario | objeto: materiais-sinteticos-medicamentos -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI04 | dificuldade: dificil | objeto: materiais-sinteticos-medicamentos -->")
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
    lines.append("- MANO, Eloisa Biasotto; MENDES, Luis Cláudio. Introdução a Polímeros. 2. ed. São Paulo: Edgard Blücher, 2004.")
    lines.append("- ODIAN, George. Principles of Polymerization. 4. ed. Hoboken: John Wiley & Sons, 2004.")
    lines.append("- PHILIPPI JR., Arlindo; ROMÉRO, Marcelo de Andrade; BRUNA, Gilda Collet. Curso de Gestão Ambiental. 2. ed. Barueri: Manole, 2014.")
    lines.append("- RANG, Humphrey P.; DALE, Maureen M.; RITTER, James M.; FLOWER, Rod J.; HENDERSON, Graeme. Farmacologia. 8. ed. Rio de Janeiro: Elsevier, 2016.")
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
