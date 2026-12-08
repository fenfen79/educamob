import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "O pensador francês Charles Fourier, expoente do socialismo utópico no século XIX, propôs a reorganização da sociedade em comunidades cooperativas autossuficientes conhecidas como:",
        [
            "Falanstérios.",
            "Guildas imperiais.",
            "Feitorias corporativas.",
            "Sindicatos cartistas.",
            "Comunas de eito."
        ],
        "A",
        "Charles Fourier idealizou os Falanstérios, núcleos comunitários cooperativos onde o trabalho deveria ser adaptado às inclinações, temperamentos e paixões livres dos indivíduos."
    ),
    # Q02 (B)
    (
        "Qual industrial galês destacou-se por aplicar reformas sociais avançadas em sua tecelagem escocesa de New Lanark, como creches infantis e redução da jornada de trabalho?",
        [
            "Claude-Henri de Saint-Simon.",
            "Robert Owen.",
            "Pierre-Joseph Proudhon.",
            "Mikhail Bakunin.",
            "Adolphe Thiers."
        ],
        "B",
        "Robert Owen transformou a fábrica de algodão de New Lanark em um centro de reformas sociais e educativas, tornando-se uma das referências do socialismo utópico e do cooperativismo."
    ),
    # Q03 (C)
    (
        "A crítica central formulada por Karl Marx e Friedrich Engels ao socialismo utópico residia no fato de que pensadores como Owen e Fourier:",
        [
            "Defendiam a invasão armada das universidades alemãs por pelotões da nobreza.",
            "Exigiam a manutenção perpétua da monarquia absolutista em toda a Europa ocidental.",
            "Acreditavam ingenuamente na persuasão moral da burguesia e ignoravam o papel central da luta de classes.",
            "Preconizavam o uso exclusivo de robôs a vapor na mineração do carvão vegetal.",
            "Proibiam que os operários industriais criassem cooperativas de auxílio alimentar."
        ],
        "C",
        "Marx e Engels criticavam o socialismo utópico por conceber modelos ideais de sociedade confiando na boa vontade filantrópica dos ricos, sem analisar cientificamente as leis econômicas nem a força política revolucionária do proletariado."
    ),
    # Q04 (D)
    (
        "No materialismo histórico formulado por Marx e Engels, a infraestrutura material de uma sociedade é constituída fundamentalmente pelas:",
        [
            "Ideologias religiosas e liturgias eclesiásticas dominantes.",
            "Leis constitucionais e assembleias parlamentares dos partidos burgueses.",
            "Artes plásticas, pinturas sacras e teatros renascentistas.",
            "Forças produtivas e relações sociais materiais de produção.",
            "Forças armadas permanentes e ordens de cavalaria medieval."
        ],
        "D",
        "A infraestrutura econômica compreende a base material concreta: as forças produtivas (tecnologia, ferramentas, matérias-primas) e as relações de produção estabelecidas entre as classes."
    ),
    # Q05 (E)
    (
        "Na teoria marxista, o valor novo excedente gerado pelo trabalhador durante a jornada laboral e que é apropriado gratuitamente pelo proprietário dos meios de produção chama-se:",
        [
            "Dízimo eclesiástico.",
            "Juro de mora.",
            "Capitação colonial.",
            "Quinto real.",
            "Mais-valia."
        ],
        "E",
        "A mais-valia é a diferença entre o valor total gerado pelo esforço do trabalhador na produção e o valor que ele recebe sob a forma de salário de subsistência, constituindo a fonte do lucro capitalista."
    ),
    # Q06 (A)
    (
        "Quando o empresário amplia a duração física da jornada diária de trabalho de 12 para 14 ou 16 horas sem aumentar o salário correspondente, ele obtém o que Marx definiu como:",
        [
            "Mais-valia absoluta.",
            "Mais-valia relativa.",
            "Mais-valia simbólica.",
            "Mais-valia concorrencial.",
            "Mais-valia monetária neutra."
        ],
        "A",
        "A mais-valia absoluta é alcançada através do prolongamento material das horas da jornada de trabalho, aumentando diretamente o tempo de trabalho excedente apropriado pelo capitalista."
    ),
    # Q07 (B)
    (
        "A obtenção de lucros extraordinários mediante a introdução de máquinas modernas e avanços técnicos que barateiam as mercadorias consumidas pelos trabalhadores caracteriza a:",
        [
            "Mais-valia absoluta.",
            "Mais-valia relativa.",
            "Mais-valia agrária feudal.",
            "Mais-valia fictícia.",
            "Mais-valia de aluguel."
        ],
        "B",
        "A mais-valia relativa decorre do aumento da produtividade do trabalho por inovação técnica, reduzindo o tempo de trabalho socialmente necessário para cobrir o custo de reprodução do salário."
    ),
    # Q08 (C)
    (
        "Qual teórico anarquista russo notabilizou-se pela oposição ferrenha a Karl Marx na Primeira Internacional, sustentando que o Estado deveria ser destruído no primeiro dia da revolução?",
        [
            "Claude-Henri de Saint-Simon.",
            "Vladimir Lenin.",
            "Mikhail Bakunin.",
            "Edouard Bernstein.",
            "Prosper-Olivier Lissagaray."
        ],
        "C",
        "Mikhail Bakunin foi a principal liderança do anarco-coletivismo, defendendo a destruição simultânea do Estado e do capitalismo e advertindo que a 'ditadura do proletariado' se converteria em uma nova tirania burocrática."
    ),
    # Q09 (D)
    (
        "Em sua obra científica 'Ajuda Mútua: Um Fator de Evolução' (1902), Peter Kropotkin reuniu estudos biológicos e antropológicos para contestar o darwinismo social, afirmando que:",
        [
            "A guerra predatória de todos contra todos é a única lei natural que governa as espécies vivas.",
            "Apenas as nações dotadas de exércitos profissionais mecanizados conseguem evoluir no planeta.",
            "O ser humano é biologicamente programado para aceitar a autoridade absoluta dos monarcas.",
            "A cooperação comunitária e a solidariedade são elementos fundamentais para o sucesso evolutivo das espécies.",
            "Os indivíduos ricos possuem superioridade genética inata comprovada pela seleção natural dos mercados."
        ],
        "D",
        "Kropotkin demonstrou empiricamente que a solidariedade e a colaboração mútua no reino animal e nas sociedades primitivas foram muito mais decisivas para a sobrevivência do que a competição sanguinária."
    ),
    # Q10 (E)
    (
        "O primeiro governo operário e popular da história contemporânea, instalado em Paris na primavera de 1871 após o cerco na Guerra Franco-Prussiana, foi a:",
        [
            "Convenção Jacobina.",
            "Revolução Gloriosa.",
            "Primavera dos Povos.",
            "Assembleia de Frankfurt.",
            "Comuna de Paris."
        ],
        "E",
        "A Comuna de Paris de 1871 durou 72 dias e instituiu a primeira experiência histórica de autogestão operária, laicidade radical, armamento do povo e democracia direta dos trabalhadores."
    ),
    # Q11 (A)
    (
        "Entre as medidas democráticas e revolucionárias adotadas pela Comuna de Paris de 1871 durante seus dois meses de existência, destaca-se:",
        [
            "A entrega de fábricas abandonadas pelos patrões à autogestão direta de cooperativas de operários.",
            "A obrigatoriedade de que todos os cidadãos prestassem juramento de submissão ao imperador da Prússia.",
            "A triplicação dos salários dos generais e juízes de carreira do antigo regime monárquico.",
            "A proibição do ingresso de mulheres em assembleias de deliberação política nos bairros.",
            "O restabelecimento do dízimo obrigatório pago pelas famílias operárias às paróquias católicas."
        ],
        "A",
        "A Comuna de Paris decretou a desapropriação de fábricas abandonadas por proprietários em fuga, entregando sua administração a comitês de trabalhadores, além de abolir o exército permanente e laicizar o ensino."
    ),
    # Q12 (B)
    (
        "A sangrenta repressão comandada pelas tropas governistas de Versalhes contra a população de Paris em maio de 1871, que resultou no fuzilamento de mais de vinte mil comuneiros, ficou conhecida como:",
        [
            "Noite de São Bartolomeu.",
            "Semana Sangrenta.",
            "Terror Branco de Lyon.",
            "Batalha de Waterloo.",
            "Marcha sobre Roma."
        ],
        "B",
        "A Semana Sangrenta (21 a 28 de maio de 1871) foi o massacre desfechado pelo exército de Adolphe Thiers que esmagou a Comuna de Paris, culminando na execução sumária de milhares de revolucionários."
    ),
    # Q13 (C)
    (
        "No cemitério do Père-Lachaise em Paris, o local simbólico onde os últimos 147 combatentes da Comuna foram fuzilados pelas tropas de Versalhes e atirados em valas comuns chama-se:",
        [
            "Arco do Triunfo Operário.",
            "Bastilha Popular.",
            "Muro dos Federados.",
            "Colina da Concórdia.",
            "Monumento a Danton."
        ],
        "C",
        "O Muro dos Federados (Mur des Fédérés) é o memorial histórico onde os últimos combatentes da Comuna foram executados sumariamente pelas forças burguesas em 28 de maio de 1871."
    ),
    # Q14 (D)
    (
        "Qual entidade operária internacional, fundada em Londres em 1864, teve como principal objetivo coordenar greves e apoiar solidariamente trabalhadores de diferentes países europeus?",
        [
            "Organização do Tratado do Atlântico Norte.",
            "Liga das Nações de Genebra.",
            "Santa Aliança dos Reis.",
            "Associação Internacional dos Trabalhadores (Primeira Internacional).",
            "Banco Central dos Estados Unidos."
        ],
        "D",
        "A AIT (Primeira Internacional) reuniu sindicalistas, marxistas, anarquistas e cooperativistas com o intuito de articular a solidariedade proletária transfronteiriça contra o patronato internacional."
    ),
    # Q15 (E)
    (
        "Em qual congresso internacional da Associação Internacional dos Trabalhadores (AIT) ocorreu a expulsão de Mikhail Bakunin e a cisão formal definitiva entre marxistas e anarquistas em 1872?",
        [
            "Congresso de Viena.",
            "Congresso de Berlim.",
            "Congresso de Versalhes.",
            "Congresso de Frankfurt.",
            "Congresso de Haia."
        ],
        "E",
        "No Congresso de Haia de 1872, as divergências irreconciliáveis entre o modelo centralista marxista e o libertário bakuninista culminaram na expulsão de Bakunin e no racha definitivo da Primeira Internacional."
    ),
    # Q16 (A)
    (
        "Em seu congresso de fundação em Paris no ano de 1889, a Segunda Internacional instituiu qual data como o Dia Internacional de Luta da Classe Trabalhadora?",
        [
            "1º de Maio, em memória aos líderes operários enforcados após a greve geral de Chicago em 1886.",
            "14 de Julho, em homenagem à queda da prisão real da Bastilha em Paris.",
            "7 de Setembro, em comemoração ao rompimento colonial da América do Sul.",
            "25 de Dezembro, em reverência às festas tradicionais do calendário católico medieval.",
            "15 de Novembro, em celebração à proclamação da República dos fazendeiros no Brasil."
        ],
        "A",
        "O 1º de Maio foi instituído pela Segunda Internacional em 1889 para honrar os operários e anarquistas executados em Chicago após a greve geral pelas oito horas de trabalho (Massacre de Haymarket de 1886)."
    ),
    # Q17 (B)
    (
        "O fenômeno social analisado por Marx em que os produtos do trabalho humano parecem ter um poder mágico independente e os vínculos sociais manifestam-se como relações entre preços é o:",
        [
            "Materialismo mecanicista.",
            "Fetichismo da mercadoria.",
            "Positivismo comtiano.",
            "Cartismo parlamentar.",
            "Taylorismo fabril."
        ],
        "B",
        "O fetichismo da mercadoria descreve a ilusão social em que o valor criado pelo trabalho vivo aparece como um atributo natural e autônomo das coisas e do dinheiro no mercado."
    ),
    # Q18 (C)
    (
        "O operário e poeta que escreveu os versos do célebre hino de luta operária mundial 'A Internacional' durante os dias clandestinos logo após o massacre da Comuna de Paris em 1871 foi:",
        [
            "Victor Hugo.",
            "Charles Baudelaire.",
            "Eugène Pottier.",
            "Émile Zola.",
            "Arthur Rimbaud."
        ],
        "C",
        "Eugène Pottier, membro da Comuna de Paris, escreveu o poema d'A Internacional em junho de 1871 na clandestinidade, que mais tarde foi musicado por Pierre Degeyter e tornou-se o hino dos oprimidos."
    ),
    # Q19 (D)
    (
        "Na teoria marxista da revolução, a fase intermediária de transição entre o capitalismo e a sociedade comunista sem classes, caracterizada pela estatização dos meios de produção, é denominada:",
        [
            "Anarquismo libertário.",
            "Mercantilismo estatal.",
            "Feudalismo corporativo.",
            "Socialismo ou Ditadura do Proletariado.",
            "Monarquia constitucional."
        ],
        "D",
        "O socialismo constitui a etapa transitória na qual o proletariado controla o aparelho de Estado para desapropriar a burguesia e planejar a economia coletiva até a extinção gradual das classes."
    ),
    # Q20 (E)
    (
        "A dissolução política e moral da Segunda Internacional em agosto de 1914 decorreu diretamente de qual atitude adotada pelos principais partidos social-democratas europeus?",
        [
            "A decisão unânime de destruir todas as máquinas térmicas em greves de ação direta.",
            "A recusa dos operários russos e franceses em comparecer aos congressos na Suíça.",
            "A conversão de todos os seus líderes sindicais às ordens religiosas jesuíticas.",
            "O apoio oficial dos socialistas à restauração da escravidão nas colônias asiáticas.",
            "A votação favorável aos créditos de guerra de seus governos nacionais no início da Primeira Guerra Mundial."
        ],
        "E",
        "Em 1914, os partidos social-democratas da Segunda Internacional traíram o princípio do internacionalismo proletário ao apoiar a corrida armamentista de suas burguesias locais, levando os trabalhadores ao massacre nas trincheiras."
    )
]

inter_list = [
    # Q21 (A)
    (
        "Ao diferenciar o Socialismo Utópico do Socialismo Científico, Friedrich Engels enfatizou que a grande viragem teórica empreendida pelo marxismo consistiu em:",
        [
            "Fundamentar a crítica social na análise das leis materiais de desenvolvimento econômico e na ação revolucionária do proletariado.",
            "Apelar aos sentimentos cristãos de piedade dos grandes banqueiros para que doassem suas fortunas voluntariamente.",
            "Substituir o uso de fábricas a vapor pelo trabalho agrícola manual em mosteiros isolados da Europa oriental.",
            "Negar a existência de qualquer antagonismo de interesses materiais entre operários assalariados e patrões industriais.",
            "Defender que a emancipação operária dependeria exclusivamente de doações financeiras das famílias reais europeias."
        ],
        "A",
        "Engels argumentou que Marx transformou o socialismo em ciência ao desvendar o mecanismo da acumulação capitalista (a mais-valia) e ao identificar o proletariado como o sujeito histórico da revolução através da luta de classes."
    ),
    # Q22 (B)
    (
        "O debate histórico entre Karl Marx e Mikhail Bakunin no seio da Primeira Internacional (AIT) refletia visões antagônicas sobre o papel do Estado após a revolução. A posição de Bakunin sustentava que:",
        [
            "O Estado deveria ser reforçado com poderes absolutos e centralizados para controlar cada aspecto da vida privada dos cidadãos.",
            "A manutenção do aparelho estatal na transição criaria inevitavelmente uma nova casta burocrática privilegiada de opressores.",
            "O proletariado deveria disputar eleições parlamentares burguesas e formar coalizões de governo com os partidos monarquistas.",
            "A classe trabalhadora precisava entregar suas armas à nobreza rural russa para garantir a paz no campo.",
            "O capitalismo e o Estado deveriam ser preservados para assegurar a livre concorrência entre os comerciantes marítimos."
        ],
        "B",
        "Bakunin advertia profeticamente que qualquer Estado, mesmo autodenominado socialista ou proletário, reproduziria a dominação, gerando uma tirania de funcionários estatais e burocratas sobre as massas operárias."
    ),
    # Q23 (C)
    (
        "Durante a Comuna de Paris em 1871, uma das decisões mais emblemáticas relativas à organização dos cargos públicos e à representação política determinava que:",
        [
            "Todos os juízes e delegados eram indicados diretamente pelo governo militar de Bismarck na Alemanha.",
            "Os parlamentares deveriam receber remunerações milionárias vitalícias financiadas pelo tesouro eclesiástico.",
            "Todos os representantes eleitos recebiam salários estritamente idênticos aos de um operário comum e seus mandatos eram revogáveis a qualquer momento.",
            "Apenas pessoas proprietárias de imóveis de luxo nas avenidas nobres poderiam ser votadas para o Conselho Comunal.",
            "Os membros do governo tinham imunidade jurídica perpétua e não precisavam prestar contas aos comitês de bairro."
        ],
        "C",
        "Para erradicar o carreirismo e a corrupção, a Comuna estabeleceu que todo funcionário público ou membro eleito recebesse o salário padrão de um trabalhador manual, mantendo mandatos revogáveis pela base eleitoral."
    ),
    # Q24 (D)
    (
        "A formulação marxista que define a 'luta de classes como o motor da história' contrapõe-se diretamente às concepções idealistas e liberais da sociedade porque afirma que:",
        [
            "A evolução histórica resulta unicamente da harmonia pacífica e do entendimento fraternal entre todas as camadas sociais.",
            "Os conflitos bélicos internacionais decorrem exclusivamente de desavenças psicológicas entre chefes de Estado monárquicos.",
            "O progresso civilizatório emana da genialidade de profetas iluminados desvinculados dos interesses econômicos de seu tempo.",
            "As transformações das estruturas políticas e sociais derivam dos conflitos materiais objetivos entre classes de interesses inconciliáveis.",
            "A história humana segue um destino biológico pré-determinado no qual as classes desfavorecidas nascem com inferioridade orgânica."
        ],
        "D",
        "O materialismo histórico postula que as grandes transformações sociais não nascem de ideias abstratas, mas dos embates reais entre classes antagônicas (patrícios e plebeus, senhores e servos, burguesia e proletariado)."
    ),
    # Q25 (E)
    (
        "Na análise de Karl Marx sobre a Comuna de Paris na obra 'A Guerra Civil na França', qual característica estrutural definiu a originalidade histórica daquele governo revolucionário?",
        [
            "Ter restaurado a monarquia imperial e restabelecido todos os títulos nobiliárquicos franceses.",
            "Ter entregue a administração pública para os grandes financistas da bolsa de valores de Londres.",
            "Ter se limitado a ocupar o antigo parlamento burguês sem alterar suas engrenagens burocráticas.",
            "Ter transferido a autoridade sobre os quartéis de Paris para as tropas invasoras do chanceler Bismarck.",
            "Ter quebrado a máquina do Estado burguês e unificado as funções executivas e legislativas nas mãos dos trabalhadores armados."
        ],
        "E",
        "Marx ressaltou que a classe operária não podia simplesmente apossar-se do velho aparato burocrático e militar estatal burguês; ela precisava destruí-lo, criando uma nova forma de poder popular unificado, executivo e legislativo ao mesmo tempo."
    ),
    # Q26 (A)
    (
        "O conceito marxiano de 'Alienação' no processo de trabalho da sociedade capitalista não expressa um simples cansaço físico temporário, mas uma condição estrutural na qual:",
        [
            "O trabalhador não se reconhece no produto de sua atividade, que lhe surge como um poder estranho e hostil que o domina.",
            "O operário adquire ações majoritárias da companhia fabril e passa a administrar as finanças em assembleias diárias.",
            "O cidadão decide livremente suas horas de lazer e escolhe quais mercadorias devem ser produzidas na fábrica.",
            "O ser humano vive em completa harmonia com o ambiente natural e com as ferramentas manuais de confecção de roupas.",
            "A mercadoria deixa de ter valor monetário e passa a ser distribuída gratuitamente para a vizinhança do bairro operário."
        ],
        "A",
        "A alienação para Marx significa a perda da autonomia humana e criativa: o trabalho, em vez de ser a expressão criativa do ser humano, transforma-se em um ato de coisificação e estranhamento perante o capital e a máquina."
    ),
    # Q27 (B)
    (
        "Em contraposição aos anarquistas, por que Karl Marx e Friedrich Engels defendiam que os trabalhadores deveriam criar partidos operários e participar de eleições para os parlamentos das nações burguesas?",
        [
            "Porque acreditavam que os parlamentos burgueses eram instituições sagradas imunes à corrupção e à influência dos bancos.",
            "Porque entendiam que a tribuna eleitoral e parlamentar servia como instrumento de agitação, conscientização e conquista de reformas que fortaleciam a classe.",
            "Porque desejavam abandonar a ideia de revolução armada e transformar o comunismo em uma religião de apoio à monarquia.",
            "Porque esperavam que a rainha Vitória nomeasse os líderes operários para comandar as frotas de guerra da Marinha britânica.",
            "Porque queriam que os operários abandonassem seus sindicatos fabris para se dedicarem exclusivamente ao direito comercial."
        ],
        "B",
        "Para o marxismo, a luta parlamentar e a disputa por leis trabalhistas eram táticas cruciais para organizar a classe trabalhadora, conquistar posições materiais e elevar a consciência política de massas rumo à revolução."
    ),
    # Q28 (C)
    (
        "A tese anarquista da 'Ação Direta', popularizada por Mikhail Bakunin e seus seguidores no movimento sindical europeu, definia-se fundamentalmente pela:",
        [
            "Confiança irrestrita na mediação de juízes de tribunais civis nomeados pelo Ministério da Justiça.",
            "Elaboração de abaixo-assinados entregues com reverência aos monarcas absolutistas da Europa central.",
            "Atuação imediata e autônoma dos trabalhadores através de greves gerais, boicotes e insurreições, sem a intermediação de partidos políticos ou parlamentares.",
            "Criação de fundos bancários internacionais destinados a financiar as campanhas de deputados liberais.",
            "Defesa da submissão incondicional dos sindicatos às diretrizes pastorais emanadas do clero de Roma."
        ],
        "C",
        "A ação direta anarquista prega a intervenção direta dos trabalhadores no confronto com o patrão e o Estado (greves, ocupações, sabotagens), recusando representantes eleitos e vias institucionais burguesas."
    ),
    # Q29 (D)
    (
        "Ao examinar a relação entre o Estado francês de Adolphe Thiers e o exército prussiano de Otto von Bismarck durante o cerco à Comuna de Paris, historiadores destacam que a solidariedade de classe entre as elites revelou-se quando:",
        [
            "Os generais prussianos marcharam em socorro dos operários de Paris para ajudá-los a expulsar o governo de Versalhes.",
            "O imperador da Alemanha doou todas as suas reservas de ouro para financiar os falanstérios comunitários dos comuneiros.",
            "O governo de Versalhes declarou guerra imediata contra a Prússia para resgatar a integridade do território da Alsácia.",
            "Bismarck autorizou a libertação antecipada de cem mil soldados franceses prisioneiros para que o governo de Versalhes massacrasse a Comuna operária.",
            "As duas nações concordaram em entregar a cidade de Paris para a administração conjunta da Segunda Internacional operária."
        ],
        "D",
        "Diante da ameaça operária da Comuna, a rivalidade nacional entre França e Prússia foi suspensa: Bismarck libertou tropas francesas capturadas para que Thiers pudesse fuzilar a insurreição popular parisiense na Semana Sangrenta."
    ),
    # Q30 (E)
    (
        "O impacto da experiência da Comuna de Paris de 1871 no pensamento socialista europeu foi imenso. Uma das maiores lições extraídas pelos revolucionários daquele episódio foi:",
        [
            "A certeza de que a burguesia abriria mão de suas propriedades voluntariamente assim que recebesse petições pacíficas de operários.",
            "A comprovação de que as mulheres deveriam ser proibidas de pegar em armas para evitar represálias militares.",
            "A necessidade de manter os exércitos profissionais e a polícia secreta intactos para proteger os bancos privados.",
            "A demonstração de que qualquer revolução popular deveria ser comandada exclusivamente por aristocratas clericais.",
            "A constatação empírica de que a classe trabalhadora é capaz de criar novas formas de autogoverno democrático, mas enfrenta o terror impiedoso da contrarrevolução burguesa armada."
        ],
        "E",
        "A Comuna mostrou a capacidade concreta de autogestão popular da classe trabalhadora, mas também evidenciou que a burguesia não hesita em recorrer ao extermínio em massa para preservar a propriedade privada e sua dominação."
    ),
    # Q31 (A)
    (
        "Na concepção anarquista de Peter Kropotkin em 'A Conquista do Pão', a superação do capitalismo deveria ser realizada com a imediata aplicação do princípio da:",
        [
            "Livre distribuição de todos os bens de consumo estocados de acordo com as necessidades de cada indivíduo, sem uso de salários ou dinheiro.",
            "Venda obrigatória de todas as terras comunais aos bancos estrangeiros para pagar as dívidas públicas do Estado.",
            "Cobrança de impostos progressivos sobre os alimentos administrada por comitês de deputados socialistas no Parlamento.",
            "Criação de um banco central estatal encarregado de emitir moedas de ouro com a efígie de heróis revolucionários.",
            "Manutenção das jornadas de catorze horas de trabalho até que todas as dívidas com a Inglaterra fossem saldadas."
        ],
        "A",
        "Kropotkin, formulador do anarco-comunismo, defendia a 'tomada do montão': a distribuição direta e solidária dos bens de acordo com as carências de cada família, abolindo a mediação do salário e do dinheiro."
    ),
    # Q32 (B)
    (
        "Na teoria da história marxista, a distinção entre Infraestrutura e Superestrutura estabelece uma relação dialética de determinação. Essa correlação significa que:",
        [
            "As orações e cerimônias religiosas determinam de forma absoluta quais tipos de máquinas e ferramentas podem ser inventadas pelos engenheiros.",
            "As formas de produção material da vida condicionam o processo de vida social, política e intelectual, embora a superestrutura também reaja sobre a base econômica.",
            "O direito constitucional de uma nação é totalmente independente da maneira como os homens produzem comida e roupas nas fábricas.",
            "A economia de mercado é uma ilusão teórica sem qualquer influência na organização dos tribunais e das prisões do Estado.",
            "As classes sociais surgem a partir de preferências literárias e estéticas livremente escolhidas pelos jovens nas escolas."
        ],
        "B",
        "O materialismo histórico postula que a base econômica (relações de produção e forças produtivas) condiciona o desenvolvimento das leis, religiões e ideologias (superestrutura), existindo uma interação dialética recíproca entre ambas."
    ),
    # Q33 (C)
    (
        "A célebre divisa que sintetiza a distribuição da riqueza na fase superior da sociedade comunista, conforme formulada por Karl Marx em 'Crítica do Programa de Gotha' (1875), é:",
        [
            "A cada um segundo sua nobreza de sangue, de cada um segundo sua devoção religiosa.",
            "A todos a mesma quantia de dinheiro, sem importar o esforço ou a necessidade biológica.",
            "De cada um segundo suas capacidades, a cada um segundo suas necessidades.",
            "Apenas aos proprietários de fábricas os lucros, aos operários o pão com farinha de trigo.",
            "De cada um o máximo tributo em ouro, ao imperador a soberania das decisões estatais."
        ],
        "C",
        "Na sociedade comunista desenvolvida, superada a escassez material e a divisão de classes, a produção cooperativa atende plenamente ao princípio: 'De cada um segundo suas capacidades, a cada um segundo suas necessidades'."
    ),
    # Q34 (D)
    (
        "A participação das mulheres na Comuna de Paris destacou-se pela combatividade e liderança nas assembleias e nas barricadas. A professora e anarquista que se converteu em símbolo da luta comuneira, apelidada de 'Virgem Vermelha', foi:",
        [
            "Simone de Beauvoir.",
            "Rosa Luxemburgo.",
            "Mary Wollstonecraft.",
            "Louise Michel.",
            "Clara Zetkin."
        ],
        "D",
        "Louise Michel foi uma das mais destemidas combatentes e líderes anarquistas da Comuna de Paris, organizando ambulâncias, batalhões femininos e defendendo as barricadas até a condenação ao degredo na Nova Caledônia."
    ),
    # Q35 (E)
    (
        "O conceito de 'Lumpemproletariado' (proletariado em farrapos), utilizado por Karl Marx no 'Manifesto Comunista' e em 'O 18 de Brumário de Luís Bonaparte', designava:",
        [
            "A elite de operários altamente qualificados que ocupavam cargos de direção nas indústrias alemãs.",
            "Os camponeses abastados proprietários de cavalos de raça e plantações de cevada na Escócia.",
            "Os diplomatas e embaixadores encarregados de assinar tratados de livre comércio marítimo.",
            "A corporação de médicos e advogados que apoiavam as causas republicanas no parlamento.",
            "A massa de marginalizados urbanos desprovidos de consciência de classe, frequentemente cooptados como forças mercenárias pela reação burguesa."
        ],
        "E",
        "O lumpemproletariado correspondia aos estratos mais degradados e marginalizados das cidades (mendigos, vagabundos, criminosos comuns) que, sem consciência política de classe, eram facilmente subornados pela reação monárquica e burguesa."
    ),
    # Q36 (A)
    (
        "Na análise de Claude-Henri de Saint-Simon, a sociedade do futuro deveria ser estruturada com base na distinção fundamental entre duas classes sociais. Essas classes eram:",
        [
            "Os produtores (que englobavam operários, industriais e cientistas) e os ociosos (compostos pela nobreza, clero e militares parasitários).",
            "Os escravos de galés e os capitães de navios mercantes do mar Mediterrâneo.",
            "Os monges jesuítas e os generais da artilharia do exército prussiano.",
            "Os banqueiros ingleses e os artesãos tecelões do norte da Itália.",
            "Os donos de jazidas de ouro e os pescadores artesanais de baleias no Ártico."
        ],
        "A",
        "Saint-Simon dividia a sociedade entre a classe industriosa ou produtora (que gerava riqueza útil através do trabalho e da ciência) e a classe ociosa (parasitas aristocráticos, cortesãos e clérigos que viviam de rendas feudais)."
    ),
    # Q37 (B)
    (
        "A Primeira Internacional (AIT) enfrentou intensos debates teóricos sobre a questão agrária e camponesa. Enquanto o marxismo via o campesinato tradicional com desconfiança por suas tendências individualistas à pequena propriedade, Bakunin defendia:",
        [
            "A expulsão imediata de todos os camponeses da Europa e o reflorestamento de todas as lavouras de trigo.",
            "O potencial revolucionário combativo dos camponeses pobres, propondo sua união direta com os operários industriais para destruir o Estado.",
            "O retorno da servidão da gleba sob a supervisão de juízes de fora da Coroa britânica.",
            "O confisco compulsório de todas as sementes camponesas pela Guarda Imperial da Rússia.",
            "A subordinação total das aldeias rurais aos conselhos administrativos das estradas de ferro inglesas."
        ],
        "B",
        "Bakunin apostava na força insurreicional do campesinato pobre e marginalizado das nações do sul e leste da Europa (Rússia, Espanha, Itália), considerando-os aliados essenciais da revolução operária contra o estatismo."
    ),
    # Q38 (C)
    (
        "O término da experiência da comunidade cooperativa de 'New Harmony' nos Estados Unidos, fundada por Robert Owen em 1825, evidenciou os limites práticos do socialismo utópico porque:",
        [
            "Os operários de Indiana decidiram vender todas as máquinas para comprar títulos de dívida pública na Inglaterra.",
            "A Marinha Real britânica enviou tropas de desembarque para bombardear as plantações da cooperativa.",
            "Experiências comunitárias isoladas não conseguem sobreviver por muito tempo cercadas pela hostilidade e pela lógica concorrencial predatória do mercado capitalista envolvente.",
            "O governo norte-americano obrigou todos os membros da comuna a ingressar em ordens monásticas contemplativas.",
            "Os trabalhadores rejeitaram as creches e as escolas gratuitas, exigindo o retorno do trabalho infantil de dezesseis horas."
        ],
        "C",
        "A falência de New Harmony demonstrou que 'ilhas de harmonia' isoladas sucumbem perante o ambiente econômico capitalista geral, reafirmando a tese marxista de que a superação do capital exige a transformação revolucionária de todo o sistema."
    ),
    # Q39 (D)
    (
        "Na obra 'O Manifesto do Partido Comunista' (1848), Marx e Engels reconhecem o papel histórico revolucionário desempenhado pela burguesia no passado. Essa atuação progressista manifestou-se:",
        [
            "Na distribuição igualitária de todas as terras e lucros fabris aos servos da Idade Média.",
            "Na defesa intransigente dos direitos feudais da Igreja Católica contra o avanço das ciências físicas.",
            "Na abolição da moeda e na proibição total de cobrança de juros em todas as transações comerciais.",
            "Na destruição das amarras feudais, no desenvolvimento gigantesco das forças produtivas e na unificação do mercado mundial.",
            "No apoio à criação de sindicatos operários armados em todas as capitais das Américas."
        ],
        "D",
        "Marx e Engels admiram a capacidade da burguesia de ter revolucionado os meios de produção, derrubado o feudalismo arcaico e conectado o planeta, criando, ao mesmo tempo, a classe operária que seria sua 'coveira histórica'."
    ),
    # Q40 (E)
    (
        "A proclamação do 1º de Maio como jornada mundial de luta operária pela Segunda Internacional em 1889 vinculava-se diretamente à memória dos 'Mártires de Chicago'. Esse episódio histórico foi:",
        [
            "A quebra sistemática de teares a vapor por camponeses ingleses sob o comando de Ned Ludd.",
            "A fuga do governo republicano francês de Paris para Versalhes durante a invasão alemã.",
            "A fundação de falanstérios comunitários por operários têxteis em praças do interior da Suíça.",
            "O desarmamento dos batalhões populares de Montmartre por generais do exército de Napoleão III.",
            "A condenação à forca de dirigentes sindicais e anarquistas após o atentado na praça de Haymarket durante a greve pelas oito horas de trabalho."
        ],
        "E",
        "Em maio de 1886, operários em Chicago deflagraram greve geral pela jornada de 8 horas; um atentado na praça Haymarket provocou a condenação injusta e o enforcamento de líderes anarquistas, imortalizados como mártires da classe operária."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere o texto a seguir do 'Manifesto do Partido Comunista':\n\n'A sociedade burguesa moderna, que brotou das ruínas da sociedade feudal, não aboliu os antagonismos de classe. Não fez mais do que colocar novas classes, novas condições de opressão, novas formas de luta no lugar das antigas. A nossa época, a época da burguesia, caracteriza-se por ter simplificado os antagonismos de classe. A sociedade divide-se cada vez mais em dois grandes campos inimigos, em duas grandes classes que se confrontam diretamente: a burguesia e o proletariado.'\n(MARX, Karl; ENGELS, Friedrich. Manifesto Comunista, 1848. Adaptado).\n\nA partir da concepção do materialismo histórico formulada pelos autores, a dinâmica das sociedades humanas é governada pelo princípio de que:",
        [
            "O confronto objetivo e inconciliável entre classes assentadas em posições antagônicas nas relações materiais de produção constitui o verdadeiro motor do desenvolvimento histórico e das revoluções sociais.",
            "A evolução moral e religiosa da humanidade conduz inevitavelmente à pacificação universal sem necessidade de alterações na posse da propriedade privada dos meios de produção.",
            "A história é conduzida exclusivamente por tratados diplomáticos secretos assinados pelos monarcas absolutistas sem influência das forças produtivas.",
            "As divisões de classe decorrem unicamente de diferenças genéticas e intelectuais inatas entre os indivíduos que habitam as cidades e os campos.",
            "A burguesia e o proletariado convergem naturalmente para uma aliança permanente com o objetivo de preservar os privilégios dos latifundiários feudais."
        ],
        "A",
        "- **Etapa 1:** Analisar o núcleo conceitual do materialismo histórico: a luta de classes como força motriz da história humana.\n- **Etapa 2:** Identificar a especificidade da sociedade capitalista moderna: polarização direta entre a burguesia (proprietária dos meios de produção) e o proletariado (possuidor apenas de sua força de trabalho).\n- **Etapa 3:** Concluir que as transformações sociais radicais decorrem da resolução revolucionária dessas contradições materiais de interesses inconciliáveis entre exploradores e explorados."
    ),
    # Q42 (B)
    (
        "Examine o alerta formulado por Mikhail Bakunin em sua obra 'Estatismo e Anarquia' (1873):\n\n'O que significa a expressão \"o proletariado organizado como classe dominante\"? Porventura o proletariado inteiro estará à frente do governo? (...) Quem quer que tome o Estado nas mãos, mesmo com as melhores intenções socialistas, acabará por governar o povo como um soberano governa seus servos. Todo governo estatal, mesmo o mais revolucionário, engendra fatalmente uma nova classe de privilégios e dominação burocrática.'\n(BAKUNIN, Mikhail. Estatismo e Anarquia. Adaptado).\n\nO debate exposto no texto explicita a divergência fundante entre o Anarquismo e o Marxismo quanto ao papel do Estado na revolução. Para a corrente bakuninista, a 'Ditadura do Proletariado':",
        [
            "Constituía o caminho seguro e pacífico para consolidar o capitalismo liberal com a supervisão benevolente da Igreja Ortodoxa russa.",
            "Representava uma perigosa contradição que, em vez de emancipar a classe trabalhadora, substituiria a dominação da burguesia pela tirania de uma elite de burocratas e intelectuais governamentais.",
            "Deveria ser substituída por uma monarquia parlamentar hereditária controlada pelos sindicatos patronais das tecelagens britânicas.",
            "Era a única maneira de assegurar a liberdade absoluta de comércio e a eliminação de qualquer imposto de exportação nas alfândegas.",
            "Tinha como meta prioritária a restauração do feudalismo da Idade Média e a devolução das fábricas aos nobres latifundiários."
        ],
        "B",
        "- **Etapa 1:** Compreender a crítica anarquista à concepção marxista de Estado: o Estado não é um instrumento neutro que possa ser utilizado para fins libertários.\n- **Etapa 2:** Analisar a previsão política de Bakunin: a tomada do aparelho estatal para instaurar a 'ditadura do proletariado' concentraria um poder monumental, gerando inevitavelmente uma burocracia parasitária opressora.\n- **Etapa 3:** Reconhecer que, para o anarquismo, a abolição do Estado deve ser simultânea à abolição da propriedade privada no primeiro momento da insurreição, sem etapas estatais transitórias."
    ),
    # Q43 (C)
    (
        "Considere a seguinte análise de Karl Marx em 'A Guerra Civil na França' (1871) sobre os decretos da Comuna de Paris:\n\n'A Comuna não foi um órgão parlamentar, mas um corpo de trabalho, executivo e legislativo ao mesmo tempo. A polícia foi despojada de seus atributos políticos e convertida em instrumento responsável e revogável da Comuna. O mesmo se deu com os funcionários de todos os ramos da administração. Do topo aos membros do Conselho da Comuna, o serviço público tinha de ser remunerado com salários operários.'\n(MARX, Karl. A Guerra Civil na França. Adaptado).\n\nCom base na leitura do texto e no significado histórico da Comuna de Paris, constata-se que a experiência comuneira:",
        [
            "Limitou-se a trocar os nomes dos ministros monarquistas, preservando intocadas todas as hierarquias e privilégios da máquina estatal burguesa.",
            "Representou o retorno à tirania absolutista ao proibir qualquer tipo de eleição popular para cargos de administração pública nos bairros.",
            "Inaugurou um modelo pioneiro de democracia proletária direta e desburocratizada, destruindo a separação tradicional de poderes e subordinando os governantes ao controle estrito e permanente da classe trabalhadora.",
            "Foi um movimento financiado pelas elites industriais prussianas com o propósito de impedir que as mulheres tivessem acesso ao trabalho fabril.",
            "Restringiu a autoridade das decisões públicas exclusivamente aos generais do exército de carreira que haviam combatido em Sedan."
        ],
        "C",
        "- **Etapa 1:** Identificar a ruptura promovida pela Comuna com a tradição do parlamentarismo burguês: a dissolução da burocracia profissional e o armamento do povo.\n- **Etapa 2:** Observar os mecanismos concretos de controle popular: unificação das funções executiva e legislativa, mandatos revogáveis e remuneração equivalente ao salário de um trabalhador manual comum.\n- **Etapa 3:** Concluir que a Comuna revelou na prática a forma política da emancipação proletária, substituindo o Estado coercitivo burguês por uma democracia operária autogerida."
    ),
    # Q44 (D)
    (
        "Analise a reflexão de Friedrich Engels sobre o Socialismo Utópico em 'Do Socialismo Utópico ao Socialismo Científico' (1880):\n\n'Os fundadores do socialismo viam a sociedade como um todo em que todos os homens sofrem; não reconheciam no proletariado uma classe histórica dotada de missão própria. O socialismo era para eles a expressão da verdade absoluta, da razão e da justiça eterna, bastando que fosse descoberto para conquistar o mundo por virtude própria. O que faltava era uma base científica material.'\n(ENGELS, Friedrich. Do Socialismo Utópico ao Socialismo Científico. Adaptado).\n\nA insuficiência metodológica dos socialistas utópicos apontada por Engels decorria do fato de que esses pensadores:",
        [
            "Negavam que o trabalho humano tivesse qualquer utilidade na produção de mercadorias nas oficinas industriais.",
            "Defendiam a invasão armada das cidades europeias por bandos de saqueadores sem programa social.",
            "Exigiam que todos os livros científicos fossem queimados em praças públicas para restaurar o misticismo medieval.",
            "Concebiam o socialismo a partir de princípios morais e ideais abstratos descolados das condições materiais da luta de classes e do desenvolvimento econômico.",
            "Rejeitavam a criação de creches e escolas populares por considerá-las perigosas para a estabilidade da família."
        ],
        "D",
        "- **Etapa 1:** Compreender a crítica de Engels aos pioneiros utópicos (Owen, Fourier, Saint-Simon): generosidade moral e denúncias brilhantes, mas fundamentação no idealismo abstrato.\n- **Etapa 2:** Analisar a fragilidade sociológica do utopismo: apelo à boa vontade dos capitalistas e crença de que a razão pura iluminista resolveria as injustiças sem revolução.\n- **Etapa 3:** Concluir que a passagem ao socialismo científico dependeu da superação dessas ilusões morais através da análise materialista das contradições econômicas do capitalismo e do reconhecimento do proletariado como agente histórico de sua própria libertação."
    ),
    # Q45 (E)
    (
        "Considere o texto clássico de Karl Marx n'*O Capital* acerca do 'Fetichismo da Mercadoria':\n\n'O caráter místico da mercadoria não provém do seu valor de uso. Ele provém do próprio fato de que a forma-mercadoria reflete aos homens os caracteres sociais do seu próprio trabalho como caracteres objetivos dos próprios produtos do trabalho. Uma relação social definida entre homens assume aos olhos deles a forma fantasmagórica de uma relação entre coisas.'\n(MARX, Karl. O Capital, Livro I, Capítulo I. Adaptado).\n\nO conceito de 'Fetichismo da Mercadoria' desvela a estrutura de encobrimento da exploração capitalista porque demonstra que:",
        [
            "As mercadorias possuem sentimentos conscientes e tomam decisões morais sobre quem deve consumi-las nos mercados.",
            "O valor das roupas e calçados deriva exclusivamente de decretos assinados pelos bispos das igrejas cristãs.",
            "A produção de bens na indústria mecanizada ocorre sem a necessidade de emprego de trabalho humano biológico.",
            "O dinheiro metálico deve ser abolido por ser considerado uma entidade maligna adorada por seitas medievais.",
            "O mercado capitalista oculta a exploração do trabalho vivo ao fazer parecer que os preços e o valor brotam das mercadorias em si, e não das relações sociais de exploração entre as classes."
        ],
        "E",
        "- **Etapa 1:** Compreender o conceito de fetichismo em Marx: a atribuição ilusória de poderes próprios a objetos inertes (mercadorias e dinheiro).\n- **Etapa 2:** Observar a inversão ideológica: no capitalismo, o valor parece brotar das forças mecânicas do mercado e da bolsa, apagando a realidade de que o valor é trabalho social humano cristalizado.\n- **Etapa 3:** Concluir que o fetichismo atua como uma névoa ideológica que naturaliza a acumulação de riquezas e encobre a expropriação da mais-valia no processo de produção."
    ),
    # Q46 (A)
    (
        "Analise a fundamentação biológica do anarco-comunismo de Peter Kropotkin em 'Ajuda Mútua: Um Fator de Evolução' (1902):\n\n'A competição contínua pela vida é o dogma central do darwinismo social; a cooperação mútua é a lei suprema da natureza revelada pela observação empírica das espécies mais duradouras. O homem não sobreviveu na Terra por sua força física isolada ou por seu egoísmo feroz, mas por sua incomparável capacidade de auxílio mútuo e solidariedade social.'\n(KROPOTKIN, Peter. Ajuda Mútua. Adaptado).\n\nA tese de Kropotkin adquire enorme relevância no debate político e científico do final do século XIX porque:",
        [
            "Refuta o determinismo biológico do darwinismo social burguês, comprovando que a cooperação e a solidariedade são fatores decisivos na evolução e constituem a base natural de uma sociedade sem Estado.",
            "Defende que as teorias de Charles Darwin eram fraudes inventadas pelo Parlamento britânico para justificar a expulsão de camponeses.",
            "Sustenta que as espécies carnívoras são as únicas autorizadas pela natureza a governar os ecossistemas terrestres.",
            "Demonstra que o ser humano deve ser subordinado à disciplina rígida de quartéis militares para não perecer nas florestas.",
            "Conclui que a competição violenta no livre-mercado é uma determinação genética inalterável que deve ser celebrada por todas as civilizações."
        ],
        "A",
        "- **Etapa 1:** Identificar o adversário ideológico de Kropotkin: o darwinismo social (Spencer, Huxley), que deturpava a seleção natural para justificar o colonialismo, o racismo e a miséria operária como 'lei da natureza'.\n- **Etapa 2:** Analisar as evidências empíricas colhidas por Kropotkin na Ásia e no reino animal: espécies sociáveis (lobos, formigas, aves, comunidades camponesas) prosperam através da ajuda mútua e não do canibalismo interno.\n- **Etapa 3:** Concluir que a ética solidária do anarquismo encontrou respaldo científico na biologia evolutiva, demonstrando que o egoísmo predatório não é da natureza humana, mas um fruto histórico das instituições coercitivas do Estado e do Capital."
    ),
    # Q47 (B)
    (
        "Examine o texto histórico a respeito do racha da Primeira Internacional Operária (AIT) no Congresso de Haia em 1872:\n\n'A Internacional não sucumbiu aos ataques dos governos reacionários; ruiu por sua própria cisão interna insolúvel. De um lado, a concepção de Marx: a necessidade de centralização, a disciplina revolucionária, a conquista do poder político e a formação de partidos operários nacionais. De outro, a revolta de Bakunin: a autonomia irrestrita das seções, a recusa a qualquer ação política eleitoral e a exigência de liquidação imediata de toda autoridade governamental.'\n(HOBSBAWM, Eric. A Era do Capital. Adaptado).\n\nA ruptura entre marxistas e anarquistas em Haia expressou dois projetos civilizatórios divergentes para o movimento operário, nos quais:",
        [
            "O grupo marxista exigia a manutenção da escravidão nas colônias, enquanto os bakuninistas queriam fundar corporações mercantis privadas na Suíça.",
            "O centralismo e a mediação partidária defendidos por Marx colidiram com o princípio libertário bakuninista da ação direta autônoma e da destruição imediata de qualquer aparato estatal.",
            "Os dois grupos concordavam plenamente que a rainha Vitória deveria ser coroada protetora suprema de todos os sindicatos fabris do mundo.",
            "Bakunin defendia que o movimento operário deveria ser guiado por ordens monásticas de padres católicos devotados ao jejum perpétuo.",
            "Marx postulava que a revolução operária só poderia ocorrer através de doações pacíficas de teares feitas pelos industriais de Manchester."
        ],
        "B",
        "- **Etapa 1:** Contextualizar o cenário da AIT pós-Comuna de Paris: aumento da repressão estatal na Europa e intensificação das disputas de fração dentro da Internacional.\n- **Etapa 2:** Analisar os dois eixos de divergência: método de luta (ação parlamentar/partidária vs. ação direta insurreicional) e concepção de transição pós-revolucionária (ditadura do proletariado centralizada vs. federação horizontal imediata de comunas autogeridas).\n- **Etapa 3:** Concluir que o cisma de Haia selou a divisão histórica definitiva do movimento socialista mundial em dois ramos antagônicos que marcariam as lutas dos séculos XIX e XX."
    ),
    # Q48 (C)
    (
        "Considere o seguinte depoimento de um combatente da Comuna de Paris julgado pelas cortes marciais de Versalhes em 1871:\n\n'Nós não queríamos desordem; queríamos justiça. Nós queríamos que o povo de Paris, que trabalhou e defendeu a pátria contra o estrangeiro, pudesse governar a sua própria cidade, educar seus filhos em escolas sem padres e ver as oficinas abandonadas pelos patrões produzirem para o bem comum.'\n(Atas dos Julgamentos de Guerra de Versalhes, 1871. Adaptado).\n\nA fala do comuneiro sintetiza as transformações educacionais e culturais implementadas pela Comuna de Paris, destacando-se:",
        [
            "O fechamento compulsório de todas as escolas públicas e a imposição do ensino militar obrigatório sob tutela do exército prussiano.",
            "A entrega da direção de todas as universidades francesas a bispos nobres nomeados pelo governo monarquista.",
            "A laicização integral do ensino, o acesso gratuito e universal à educação para meninos e meninas e a expulsão dos símbolos eclesiásticos dos edifícios escolares.",
            "A cobrança de altas mensalidades escolares dos filhos dos operários para indenizar os generais derrotados em Sedan.",
            "A proibição de que mulheres e operários manuais aprendessem a ler e a escrever em qualquer estabelecimento público."
        ],
        "C",
        "- **Etapa 1:** Analisar a política pedagógica da Comuna: pioneirismo histórico na separação entre Igreja e Estado no âmbito educacional.\n- **Etapa 2:** Identificar as medidas concretas: confisco dos bens eclesiásticos voltados ao ensino dogmático, substituição de congregações religiosas por professores leigos e gratuidade absoluta do ensino básico.\n- **Etapa 3:** Reconhecer que a Comuna colocou a emancipação intelectual e científica de meninos e meninas das classes populares como pilar indissociável da emancipação social e econômica."
    ),
    # Q49 (D)
    (
        "Analise a relação entre a teoria da Mais-Valia de Karl Marx e o conflito em torno da duração da jornada de trabalho no século XIX. A luta histórica dos sindicatos e do Cartismo pela redução da jornada de trabalho (como a Lei das Dez Horas) representava para os capitalistas:",
        [
            "Uma oportunidade lucrativa de contratar mais diplomatas estrangeiros para negociar acordos de paz com a Rússia.",
            "Um estímulo bem-vindo que aumentava espontaneamente a margem de mais-valia absoluta sem a necessidade de máquinas.",
            "Um pacto amigável que unificava os interesses da aristocracia operária e dos grandes proprietários de terras da nobreza.",
            "Uma ameaça direta à taxa de mais-valia absoluta, ao diminuir a quantidade de horas de trabalho excedente não pago apropriado pelo proprietário das fábricas.",
            "Uma exigência religiosa que visava obrigar os operários a passar doze horas diárias rezando em igrejas anglicanas."
        ],
        "D",
        "- **Etapa 1:** Compreender a mecânica da mais-valia absoluta: ela depende diretamente da duração total da jornada de trabalho.\n- **Etapa 2:** Observar o efeito da redução do dia de trabalho: se a jornada cai de 16 para 10 horas, mantendo-se o mesmo tempo necessário para cobrir o salário (ex.: 4 horas), o tempo de trabalho excedente apropriado pelo patrão cai de 12 para 6 horas.\n- **Etapa 3:** Concluir que a limitação legal da jornada constituiu um dos pontos de maior atrito da luta de classes, pois atingia frontalmente o volume da riqueza apropriada pela burguesia fabril."
    ),
    # Q50 (E)
    (
        "Considere o seguinte trecho da proclamação oficial do Conselho da Comuna de Paris aos camponeses da França em abril de 1871:\n\n'Irmão do campo, tu trabalhas a terra de sol a sol e o senhor feudal ou o usurário te tiram a colheita. Paris não te quer mal: Paris quer a terra para quem nela trabalha, como quer a fábrica para os operários que a movimentam. A nossa luta contra os ricos de Versalhes é também a tua libertação das hipotecas e das dívidas que te sufocam.'\n(Conselho da Comuna de Paris. Proclamação aos Camponeses, 1871. Adaptado).\n\nA mensagem enviada pelos comuneiros aos trabalhadores rurais reflete a compreensão estratégica de que a vitória da revolução operária dependia de:",
        [
            "Isolar totalmente os centros industriais e declarar guerra imediata contra todos os moradores do meio rural francês.",
            "Restaurar os impostos e dízimos medievais cobrados sobre as colheitas dos pequenos agricultores para custear a Guarda Nacional.",
            "Obrigar todos os camponeses a abandonar o cultivo de trigo e marchar a pé para combater o exército imperial na Prússia.",
            "Entregar as terras aráveis dos pequenos produtores franceses para corporações bancárias sediadas na cidade de Frankfurt.",
            "Construir uma aliança de classes sólida entre o proletariado urbano e os pequenos camponeses oprimidos pela usura financeira e pela grande propriedade fundiária."
        ],
        "E",
        "- **Etapa 1:** Identificar o isolamento geográfico de Paris: cercada pelo exército de Versalhes e vigiada pelas tropas prussianas, a Comuna corria o risco de ser asfixiada sem o apoio do campo.\n- **Etapa 2:** Analisar a propaganda de Versalhes: o governo burguês dizia aos camponeses que os operários de Paris eram ladrões que vinham roubar suas pequenas propriedades rurais.\n- **Etapa 3:** Concluir que o manifesto comuneiro buscou desmontar essa mentira burguesa, demonstrando que operários e camponeses compartilhavam o mesmo inimigo social (a usura financeira, os grandes proprietários e o fisco opressor)."
    ),
    # Q51 (A)
    (
        "Analise a seguinte reflexão crítica sobre a Comuna de Paris formulada pelo historiador Prosper-Olivier Lissagaray:\n\n'A Comuna teve uma generosidade que foi a sua perdição. Enquanto Versalhes fuzilava os prisioneiros parisienses sem misericórdia, a Comuna respeitou religiosamente as portas do Banco da França, onde repousavam três bilhões de francos da burguesia. Eles foram timorosos perante o santuário da propriedade privada capitalista.'\n(LISSAGARAY, Prosper-Olivier. História da Comuna de 1871. Adaptado).\n\nA crítica do historiador e testemunha ocular aponta uma das principais fraquezas políticas da Comuna de Paris, consistente em:",
        [
            "Não ter expropriado o Banco da França para asfixiar financeiramente o governo contrarrevolucionário de Versalhes e forçar a burguesia a capitular perante o poder operário.",
            "Ter fechado todas as padarias e mercados populares de Paris, submetendo os trabalhadores a uma fome voluntária e desnecessária.",
            "Ter se recusado a dialogar com os oficiais do exército prussiano para estabelecer um governo monárquico binacional.",
            "Ter investido todo o ouro dos cidadãos na compra de títulos da bolsa de valores de Nova York para obter rendimentos em dólares.",
            "Ter proibido que os combatentes da Guarda Nacional utilizassem armas de fogo durante os confrontos nas barricadas urbanas."
        ],
        "A",
        "- **Etapa 1:** Analisar a contradição da Comuna perante o sistema bancário: os comuneiros pediram empréstimos acanhados ao Banco da França em vez de confiscá-lo de imediato.\n- **Etapa 2:** Observar a consequência militar e política: o Banco da França, com sede na própria Paris, continuou transferindo clandestinamente milhões de francos para abastecer o exército de Thiers em Versalhes.\n- **Etapa 3:** Concluir que historiadores e analistas (como Marx e Engels) consideraram essa timidez legalista perante a alta finança como um dos erros estratégicos fatais que selaram a derrota da Comuna."
    ),
    # Q52 (B)
    (
        "Considere a tese de Karl Marx expressa em 'A Ideologia Alemã' (1846) acerca da produção da consciência nas sociedades de classes:\n\n'As ideias da classe dominante são, em todas as épocas, as ideias dominantes; ou seja, a classe que é a força material dominante da sociedade é, ao mesmo tempo, a sua força espiritual dominante. A classe que tem à sua disposição os meios de produção material dispõe igualmente dos meios de produção espiritual.'\n(MARX, Karl; ENGELS, Friedrich. A Ideologia Alemã. Adaptado).\n\nA partir da análise do trecho, constata-se que a superestrutura ideológica no capitalismo funciona como:",
        [
            "Um conjunto de teorias puramente científicas formuladas com o objetivo desinteressado de beneficiar igualmente todas as classes sociais.",
            "Um dispositivo de legitimação que universaliza a visão de mundo e os interesses da burguesia, fazendo-os parecer como os interesses gerais de toda a sociedade.",
            "Uma conspiração de monges e eremitas que atuam nas montanhas sem qualquer vinculação com o poder econômico das metrópoles.",
            "Um mecanismo transparente que expõe cruamente a todos os operários a forma exata de como a mais-valia é extraída nas fábricas.",
            "Uma doutrina neutra que assegura a independência absoluta das leis em relação à propriedade privada dos meios de produção."
        ],
        "B",
        "- **Etapa 1:** Compreender o conceito de ideologia em Marx e Engels: a classe que domina a produção de mercadorias controla também a difusão de ideias (escolas, jornais, igrejas, parlamento).\n- **Etapa 2:** Analisar o mecanismo de ocultação: as ideias particulares da burguesia (ex.: o direito sagrado da propriedade privada, o individualismo concorrencial) são apresentadas como valores humanos universais e eternos.\n- **Etapa 3:** Concluir que a ideologia dominante serve para naturalizar e legitimar a exploração de classe, desarmando criticamente a consciência dos trabalhadores."
    ),
    # Q53 (C)
    (
        "Analise a proposta sociológica de Pierre-Joseph Proudhon em 'O que é a Propriedade?' (1840) e sua influente corrente do 'Mutualismo' no movimento operário francês. Proudhon defendia que:",
        [
            "O Estado imperial deveria concentrar todas as propriedades rurais e fábricas e distribuí-las aos generais da Marinha.",
            "A propriedade burguesa fundada no trabalho alheio era um roubo, mas a posse individual dos instrumentos de trabalho e a cooperação federativa de crédito mútuo sem juros assegurariam a justiça sem necessidade de violência revolucionária.",
            "Todos os trabalhadores deveriam abandonar suas cidades e viver sob a autoridade absoluta dos príncipes católicos na Espanha.",
            "A greve geral e a quebra de máquinas eram as únicas maneiras de restaurar as corporações medievais da Idade Média.",
            "A acumulação de lucros financeiros ilimitados por banqueiros privados era uma bênção sagrada concedida pelas leis da providência divina."
        ],
        "C",
        "- **Etapa 1:** Compreender a formulação de Proudhon ('A propriedade é o roubo'): crítica à propriedade capitalista que extrai rendas parasitárias sem trabalho.\n- **Etapa 2:** Analisar a proposta mutualista proudhoniana: cooperativismo, banco do povo com crédito gratuito a juros zero e federação voluntária de produtores autônomos que trocam mercadorias pelo valor exato do tempo de trabalho.\n- **Etapa 3:** Diferenciar o proudhonismo do marxismo: Proudhon rejeitava a tomada violenta do poder político e a estatização, propondo uma transição gradual e pacífica pela cooperação econômica autônoma."
    ),
    # Q54 (D)
    (
        "Ao examinar a eclosão da 'Primavera dos Povos' em 1848, historiadores apontam que as 'Jornadas de Junho' em Paris representaram um marco histórico inédito na Europa contemporânea. Essa singularidade residiu no fato de que:",
        [
            "Foi a primeira vez em que a nobreza feudal se aliou ao proletariado fabril para combater os comerciantes marítimos da Holanda.",
            "Pela primeira vez na história ocidental, todos os países da Europa aboliram o uso de armas de fogo em conflitos de rua.",
            "Tratou-se de uma guerra civil entre ordens monásticas que disputavam a posse das catedrais góticas da França.",
            "Configurou o primeiro confronto armado aberto e explícito entre a burguesia e a classe operária, na qual o proletariado combateu sob bandeiras puramente socialistas.",
            "Os operários de Paris marcharam em apoio à restauração do absolutismo dos Bourbons e contra a criação de oficinas nacionais de trabalho."
        ],
        "D",
        "- **Etapa 1:** Contextualizar 1848: a revolução de fevereiro derrubou o rei Luís Filipe com a aliança provisória entre liberais burgueses e trabalhadores operários.\n- **Etapa 2:** Analisar o divisor de águas de junho de 1848: o fechamento das Oficinas Nacionais pelo governo burguês empurrou os operários para as barricadas, eclodindo o confronto de classe puro e sangrento contra o general Cavaignac.\n- **Etapa 3:** Concluir que as Jornadas de Junho sepultaram a ilusão de fraternidade interclassista, demarcando o proletariado como força política autônoma com seus próprios objetivos socialistas."
    ),
    # Q55 (E)
    (
        "Considere o texto a seguir sobre o impacto da Comuna de Paris na memória social e política contemporânea:\n\n'A Comuna durou apenas setenta e dois dias, mas seu espectro assombra a ordem burguesa há mais de um século. Ao transformar a Guarda Nacional em povo em armas, ao fixar o salário do magistrado no salário do caldeireiro e ao tombar os canhões da reação, ela provou que outra organização civilizatória é materialmente viável.'\n(HOBSBAWM, Eric. A Era do Capital. Adaptado).\n\nA partir da análise do autor, o significado duradouro da Comuna de Paris para a história das lutas sociais reside em ter:",
        [
            "Comprovado a absoluta impossibilidade de qualquer mudança social profunda na ordem capitalista ocidental.",
            "Demonstrado que as forças populares devem sempre entregar suas armas às autoridades policiais do governo para evitar represálias.",
            "Imposto a restauração definitiva da nobreza feudal absolutista como única garantia de ordem pública nas metrópoles.",
            "Exigido que todas as cidades do mundo fossem administradas diretamente pelo imperador da Prússia.",
            "Constituído o horizonte histórico prático e o laboratório pioneiro da democracia operária, demonstrando a capacidade da classe trabalhadora de reorganizar o poder político e a economia sem opressores."
        ],
        "E",
        "- **Etapa 1:** Interpretar o alcance histórico da Comuna de 1871 para além de sua trágica derrota militar: a confirmação prática da emancipação operária.\n- **Etapa 2:** Analisar as inovações institucionais de poder popular: democracia substantiva, controle social direto sobre os governantes, igualitarismo salarial e defesa popular comunitária.\n- **Etapa 3:** Concluir que a Comuna permanece como matriz inspiradora universal dos movimentos anticapitalistas, provando que a classe trabalhadora possui competência e dignidade para governar a sociedade em bases de justiça e liberdade."
    ),
    # Q56 (A)
    (
        "Analise o quadro sinóptico comparativo entre as três correntes fundamentais do movimento operário no século XIX:\n\n| Característica | Corrente I | Corrente II | Corrente III |\n| :--- | :--- | :--- | :--- |\n| Concepção do Estado | Rejeição moral abstrata | Instrumento de classe a ser tomado na transição | Instrumento de opressão em si, a ser destruído de imediato |\n| Método Central | Persuasão moral e cooperativas | Luta de classes e ditadura do proletariado | Ação direta, greve geral e federação comunal |\n| Sujeito Histórico | Homens de boa vontade | Proletariado industrial organizado | Frente ampla de oprimidos (operários, camponeses e desvalidos) |\n\nAs correntes I, II e III descritas no quadro correspondem, correta e respectivamente, a:",
        [
            "Socialismo Utópico, Socialismo Científico (Marxismo) e Anarquismo (Socialismo Libertário).",
            "Anarquismo, Corporativismo católico e Socialismo Utópico.",
            "Taylorismo fabril, Cartismo inglês e Socialismo Científico.",
            "Socialismo Científico, Mercantilismo e Fisiocracia agrária.",
            "Monarquismo absolutista, Iluminismo liberal e Positivismo."
        ],
        "A",
        "- **Etapa 1:** Analisar a Corrente I: persuasão moral, harmonia entre classes e falanstérios cooperativos (definição precisa do Socialismo Utópico).\n- **Etapa 2:** Analisar a Corrente II: materialismo histórico, centralidade do proletariado, conquista transitória do Estado e mais-valia (definição do Socialismo Científico / Marxismo).\n- **Etapa 3:** Analisar a Corrente III: negação total de qualquer Estado, ação direta armada, campesinato rebelde e comunas federadas (definição do Anarquismo / Socialismo Libertário)."
    ),
    # Q57 (B)
    (
        "Considere a seguinte análise de Friedrich Engels sobre o Estado em 'A Origem da Família, da Propriedade Privada e do Estado' (1884):\n\n'O Estado não é, de forma alguma, um poder imposto de fora à sociedade; (...) é, antes, um produto da sociedade numa determinada fase do seu desenvolvimento; é a confissão de que essa sociedade se embaraçou numa irreconciliável contradição consigo mesma, cindida em antagonismos inconciliáveis que não pode afastar. Mas para que esses antagonismos, essas classes com interesses econômicos em conflito, não se devorem a si mesmas e à sociedade numa luta estéril, tornou-se necessária uma força que, na aparência superior à sociedade, atenue o choque e o mantenha nos limites da \"ordem\".'\n(ENGELS, Friedrich. A Origem da Família, da Propriedade Privada e do Estado. Adaptado).\n\nA concepção materialista do Estado formulada por Engels implica que a extinção do Estado no horizonte comunista decorre de:",
        [
            "Um decreto monárquico promulgado por reis convertidos ao catolicismo popular.",
            "O desaparecimento das classes sociais e de seus antagonismos econômicos inconciliáveis, tornando desnecessária a existência de qualquer aparato repressivo de coerção de uma classe sobre a outra.",
            "A destruição de todas as ferramentas de ferro e o retorno da civilização à vida nas cavernas.",
            "O confisco compulsório de todas as terras férteis por banqueiros da bolsa de valores de Londres.",
            "A imposição de censura absoluta a todas as obras filosóficas em congressos da Segunda Internacional."
        ],
        "B",
        "- **Etapa 1:** Compreender a origem do Estado no marxismo: o Estado surge historicamente como produto da divisão da sociedade em classes proprietárias e despossuídas para garantir a supremacia da classe exploradora.\n- **Etapa 2:** Analisar a consequência lógica: à medida que a revolução socialista extingue a propriedade privada dos meios de produção, as classes sociais desaparecem.\n- **Etapa 3:** Concluir que, com o fim dos antagonismos de classe, a necessidade de um corpo armado coercitivo (o Estado) extingue-se naturalmente ('o Estado definha'), dando lugar à livre administração cooperativa das coisas."
    ),
    # Q58 (C)
    (
        "A respeito das divergências táticas no interior da social-democracia alemã no final do século XIX, o teórico Eduard Bernstein publicou 'As Premissas do Socialismo e as Tarefas da Social-Democracia' (1899), fundando o que ficou conhecido como 'Revisionismo'. A proposta de Bernstein defendia que:",
        [
            "O movimento operário deveria recorrer exclusivamente ao terrorismo individual contra os imperadores da Áustria.",
            "Os trabalhadores deveriam quebrar todas as ferrovias e teares mecânicos para restabelecer a agricultura camponesa feudal.",
            "O capitalismo não caminhava para o colapso e o socialismo deveria ser alcançado através de reformas graduais e pacíficas dentro das instituições democráticas parlamentares, abandonando a tese da revolução violenta.",
            "Todos os socialistas deveriam se alistar nas tropas coloniais britânicas para combater nas plantations da Índia.",
            "A Comuna de Paris deveria ser repetida semanalmente em todas as capitais do mundo sem necessidade de sindicatos."
        ],
        "C",
        "- **Etapa 1:** Analisar o contexto do final do século XIX: fase de relativa estabilização e prosperidade do capitalismo europeu e crescimento eleitoral maciço do SPD alemão.\n- **Etapa 2:** Identificar a tese revisionista de Bernstein: o capitalismo não estava em crise fatal; portanto, o partido deveria abandonar a retórica revolucionária da insurreição armada e focar na conquista parlamentar pacífica de reformas sociais e direitos ('o objetivo final nada é, o movimento é tudo').\n- **Etapa 3:** Observar o embate: essa postura reformista foi energicamente contestada por marxistas revolucionárias como Rosa Luxemburgo (em Reforma ou Revolução?), marcando o racha entre a social-democracia parlamentar e o comunismo revolucionário."
    ),
    # Q59 (D)
    (
        "Analise a influência das doutrinas libertárias no movimento operário internacional do final do século XIX e início do século XX. O anarcossindicalismo consagrou-se como a corrente predominante nas organizações de trabalhadores em países como Espanha, Itália e Brasil antes da Revolução Russa de 1917. Sua estratégia central baseava-se em:",
        [
            "Apoiar irrestritamente os partidos monarquistas nas eleições e exigir a expulsão de camponeses forasteiros.",
            "Entregar o comando dos sindicatos às federações das indústrias e aos bispos da Igreja Católica.",
            "Subordinar as greves gerais à prévia autorização e auditoria das polícias metropolitanas.",
            "Fazer dos sindicatos combativos autônomos e da greve geral revolucionária o instrumento de derrubada do capitalismo e a própria célula de autogestão da sociedade futura sem patrões nem Estado.",
            "Exigir a estatização compulsória de todos os lares domésticos por comissários indicados por ministérios públicos."
        ],
        "D",
        "- **Etapa 1:** Compreender o anarcossindicalismo: síntese entre os princípios do anarquismo libertário e a força das organizações sindicais de classe.\n- **Etapa 2:** Analisar os métodos de combate: aposta na greve geral revolucionária como ferramenta máxima capaz de paralisar as artérias do capital e destruir a autoridade do Estado sem intermediários partidários.\n- **Etapa 3:** Concluir que, no anarcossindicalismo, o sindicato não era visto apenas como espaço de luta salarial imediata, mas como a estrutura viva e horizontal da futura sociedade socialista autogerida."
    ),
    # Q60 (E)
    (
        "Considere a hipótese historiográfica sobre o legado das ideologias operárias do século XIX para a consolidação dos direitos sociais no mundo contemporâneo:\n\n'Nenhum direito trabalhista, nenhuma jornada limitada a oito horas, nenhuma proteção à infância ou previdência pública caiu do céu como dádiva benevolente dos parlamentos liberais. As concessões do Estado burguês foram arranjos forçados pela pressão ininterrupta, pelas greves operárias, pelas barricadas da Comuna e pelo temor das classes proprietárias diante da ameaça concreta da revolução socialista.'\n(HOBSBAWM, Eric. A Era dos Impérios. Adaptado).\n\nA partir da análise do historiador, conclui-se que a dinâmica de ampliação da cidadania social no Ocidente:",
        [
            "Decorreu exclusivamente da generosidade filantrópica dos grandes donos de indústrias que decidiram reduzir seus próprios lucros de maneira voluntária.",
            "Resultou de acordos pacíficos celebrados entre as cortes papais de Roma e a monarquia absoluta dos czares russos.",
            "Teve como causa a eliminação de todos os sindicatos e a proibição definitiva de qualquer protesto de trabalhadores nas cidades.",
            "Foi uma iniciativa dos bancos internacionais para acelerar a acumulação de lucros financeiros nas praças bolsistas de Londres.",
            "Foi o produto histórico de lutas e enfrentamentos de classe, nos quais as reivindicações e doutrinas formuladas pelo movimento operário coagiram as classes dominantes a ceder direitos para conter a radicalização revolucionária."
        ],
        "E",
        "- **Etapa 1:** Analisar a dialética da conquista de direitos: os direitos sociais e trabalhistas da contemporaneidade não foram concessões espontâneas do liberalismo econômico clássico.\n- **Etapa 2:** Observar a função do conflito social: a mobilização proletária organizada (greves, internacionalismo, cartismo, comunas e teorias socialistas/anarquistas) constituiu uma ameaça existencial à ordem burguesa.\n- **Etapa 3:** Concluir que a construção do Estado de bem-estar social e as garantias laborais universais representaram concessões estratégicas da burguesia para neutralizar o avanço das ideologias revolucionárias e assegurar a sobrevivência da ordem social."
    )
]

def generate_full_markdown():
    all_questions = basic_list + inter_list + diff_list
    assert len(all_questions) == 60, f"Total deve ser 60, temos {len(all_questions)}"
    
    gabaritos = [q[2] for q in all_questions]
    counts = collections.Counter(gabaritos)
    print("Total de questões:", len(all_questions))
    print("Contagem de gabaritos:", counts)
    
    max_streak = 1
    cur_streak = 1
    for i in range(1, len(gabaritos)):
        if gabaritos[i] == gabaritos[i-1]:
            cur_streak += 1
            if cur_streak > max_streak:
                max_streak = cur_streak
        else:
            cur_streak = 1
    print("Maior repetição consecutiva:", max_streak)
    assert max_streak <= 1, f"Streak máximo violado: {max_streak}"
    assert all(counts[k] == 12 for k in 'ABCDE'), f"Desbalanceamento de gabarito: {counts}"
    
    pedant_patterns = [
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b', r'\bprecípu[oa]s?\b', r'\bdestarte\b', r'\bsupracitad[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bassertiva\w*\b', r'\bmormente\b',
        r'\bno tocante a\b', r'\bdirimir\b', r'\bensejar\b', r'\bauferir\b'
    ]
    for q_idx, (enun, opts, gab, resol) in enumerate(all_questions, 1):
        full_text = f"{enun} {' '.join(opts)} {resol}"
        for pat in pedant_patterns:
            m = re.search(pat, full_text, re.IGNORECASE)
            if m:
                raise ValueError(f"ERRO: Palavra pedante detectada na Questão {q_idx}: '{m.group(0)}'")
                
    slug_objeto = "em-his-c19-ideologias-operarias-seculo-xix-socialismo-marxismo-anarquismo"
    
    lines = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "A Teoria e a Práxis da Luta de Classes na Europa Industrial: Os Pioneiros do Socialismo Utópico (Robert Owen, Saint-Simon, Charles Fourier); O Socialismo Científico de Karl Marx e Friedrich Engels: O Materialismo Histórico, Mais-Valia Absoluta e Relativa, Alienação, Fetichismo da Mercadoria e a Revolução Proletária (Manifesto Comunista e O Capital); O Anarquismo de Mikhail Bakunin e Peter Kropotkin: Abolição Imediata do Estado e da Propriedade Privada; A Comuna de Paris (1871); A Criação dos Primeiros Sindicatos (Trade Unions) e as Internacionais Operárias."',
        'ebook_fonte: "em-his-c19-ideologias-operarias-seculo-xix-socialismo-marxismo-anarquismo.md"',
        'habilidades: "EM13CHS101, EM13CHS401, EM13CHS402, EM13CHS501, EM13CHS603"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — As Ideologias Operárias do Século XIX: Socialismo Utópico, Marxismo e Anarquismo",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    letras = ["a", "b", "c", "d", "e"]
    
    # Nível Básico
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS101 | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
    
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(inter_list, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS401 | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(diff_list, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS501 | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução Detalhada:**")
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BAKUNIN, Mikhail. **Deus e o Estado**. São Paulo: Imaginário, 2000.")
    lines.append("- BAKUNIN, Mikhail. **Estatismo e Anarquia**. Tradução de Plínio Augusto Coêlho. São Paulo: Imaginário, 2003.")
    lines.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    lines.append("- ENGELS, Friedrich. **Do Socialismo Utópico ao Socialismo Científico**. São Paulo: Global, 1980.")
    lines.append("- HOBSBAWM, Eric. **A Era do Capital: 1848–1875**. 15. ed. Rio de Janeiro: Paz e Terra, 2010.")
    lines.append("- HOBSBAWM, Eric. **Como Mudar o Mundo: Marx e o marxismo (1840–2011)**. São Paulo: Companhia das Letras, 2011.")
    lines.append("- KROPOTKIN, Peter. **Ajuda Mútua: um fator de evolução**. Tradução de Cássio de Arantes Leite. São Paulo: Editora Ubu, 2021.")
    lines.append("- LISSAGARAY, Prosper-Olivier. **História da Comuna de 1871**. Tradução de Sônia Rangel. São Paulo: Ensaio, 1991.")
    lines.append("- MARX, Karl; ENGELS, Friedrich. **Manifesto do Partido Comunista**. Tradução de Álvaro Pina. São Paulo: Boitempo, 2005.")
    lines.append("- MARX, Karl. **A Guerra Civil na França**. Tradução de Rubens Enderle. São Paulo: Boitempo, 2011.")
    lines.append("- MARX, Karl. **O Capital: crítica da economia política (Livro I: O processo de produção do capital)**. São Paulo: Boitempo, 2013.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c19.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-19-ideologias-operarias-seculo-xix-socialismo-marxismo-anarquismo\ebooks\em-his-c19-ideologias-operarias-seculo-xix-socialismo-marxismo-anarquismo-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 19 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)
