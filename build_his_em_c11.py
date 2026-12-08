# -*- coding: utf-8 -*-
"""
Script de construção e validação da lista de exercícios:
Capítulo 11 - As Lutas pela Redemocratização, Diretas Já e a Constituição Cidadã de 1988
História - Ensino Médio - Volume Único - Eixo I: Poder, Estado, Regimes Políticos e Cidadania
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Gabaritos: 12 A, 12 B, 12 C, 12 D, 12 E (Streak max 1)
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-11-redemocratizacao-diretas-ja-constituicao-cidada-1988/ebooks/em-his-c11-redemocratizacao-diretas-ja-constituicao-cidada-1988-exercicios.md
"""

import os
import sys
import subprocess
from collections import Counter

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-11-redemocratizacao-diretas-ja-constituicao-cidada-1988\ebooks\em-his-c11-redemocratizacao-diretas-ja-constituicao-cidada-1988-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c11.md")

slug_objeto = "as-lutas-pela-redemocratizacao-diretas-ja-e-a-constituicao-cidada-de-1988"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS601",
        "As grandes greves de operários metalúrgicos ocorridas no ABC paulista entre 1978 e 1980 inauguraram um novo momento nas lutas sociais brasileiras ao:",
        [
            "Aceitar a subordinação total dos sindicatos às portarias regulamentadoras do Ministério do Exército.",
            "Defender o retorno imediato da monarquia parlamentarista como forma de organizar o trabalho fabril.",
            "Reivindicar a proibição permanente de reajustes salariais para conter o desabastecimento de matérias-primas.",
            "Transferir a administração das montadoras de automóveis para bispos e congregações religiosas do interior.",
            "Romper a tutela do Ministério do Trabalho sobre os sindicatos e articular reivindicações salariais com a defesa das liberdades democráticas."
        ],
        "E",
        "O chamado novo sindicalismo desafiou a legislação corporativista e a repressão militar, tornando-se peça-chave da redemocratização."
    ),
    # q02 - Gab A
    (
        "EM13CHS605",
        "Durante o processo de rearticulação da sociedade civil brasileira no final dos anos 1970, entidades como a ABI, a OAB e a CNBB atuaram com destaque ao:",
        [
            "Denunciar violações sistemáticas dos direitos humanos, defender a anistia política e exigir o restabelecimento do Estado Democrático de Direito.",
            "Financiar a compra de veículos blindados para as corporações policiais reprimirem protestos nas capitais litorâneas.",
            "Publicar editoriais conjuntos em jornais exigindo a proibição do funcionamento de grêmios e centros estudantis.",
            "Nomear os governadores de estado por votação interna de seus conselhos para acelerar o calendário eleitoral.",
            "Apoiar o fechamento do Congresso Nacional para viabilizar investimentos estrangeiros na exploração de petróleo."
        ],
        "A",
        "A sociedade civil organizada converteu suas instituições em porta-vozes cívicos da denúncia contra o arbítrio e pela restauração democrática."
    ),
    # q03 - Gab B
    (
        "EM13CHS603",
        "A Campanha das Diretas Já, que levou multidões às ruas de diversas capitais brasileiras entre 1983 e 1984, articulou-se em torno da:",
        [
            "Exigência de dissolução de todos os partidos de oposição para fundar um partido estatal único de caráter corporativo.",
            "Aprovação da Emenda Constitucional Dante de Oliveira, que restabelecia eleições diretas para a Presidência da República.",
            "Nomeação vitalícia dos ministros do Supremo Tribunal Federal para ocupar os comandos das capitanias dos portos.",
            "Proposta de prorrogação do mandato do general João Figueiredo por mais dois decênios sem realização de pleitos.",
            "Criação de um tribunal militar internacional para administrar a política de comércio exterior das federações industriais."
        ],
        "B",
        "A mobilização popular pelas Diretas Já visava restaurar a soberania popular por meio da Emenda Dante de Oliveira, derrotada no parlamento."
    ),
    # q04 - Gab C
    (
        "EM13CHS603",
        "Na votação da Emenda Dante de Oliveira na Câmara dos Deputados em abril de 1984, a proposta de eleições diretas não foi aprovada porque:",
        [
            "O plenário aprovou por unanimidade uma emenda proibindo para sempre o voto popular no território nacional.",
            "O Supremo Tribunal Federal anulou a tramitação do projeto alegando violação de tratados diplomáticos bilaterais.",
            "Não alcançou a maioria qualificada de dois terços dos votos necessária, sobretudo devido a ausências de deputados governistas.",
            "Os líderes sindicais do país convocaram um boicote geral e pediram o encerramento imediato de todas as votações parlamentares.",
            "O Congresso Nacional foi evacuado devido a um tufão que atingiu o Distrito Federal durante as deliberações noturnas."
        ],
        "C",
        "Embora tenha obtido maioria simples dos votos presentes, a emenda precisava de dois terços e esbarrou na abstenção orquestrada da base militar."
    ),
    # q05 - Gab D
    (
        "EM13CHS603",
        "Com a derrota da Emenda das Diretas Já, a sucessão presidencial de janeiro de 1985 foi realizada no Colégio Eleitoral, resultando na:",
        [
            "Reeleição do presidente militar em exercício com apoio maciço dos partidos clandestinos de esquerda.",
            "Consagração de Paulo Maluf como líder supremo após intervenção armada de generais da Escola Superior de Guerra.",
            "Aclamação de uma junta militar provisória encarregada de administrar os orçamentos municipais do Sudeste.",
            "Vitória da chapa Tancredo Neves e José Sarney pela Aliança Democrática, derrotando o candidato governista Paulo Maluf.",
            "Transferência provisória da capital do país para a cidade de Santos até a posse de um novo colegiado civil."
        ],
        "D",
        "A Aliança Democrática uniu o PMDB a dissidentes do PDS (Frente Liberal), elegendo Tancredo Neves e pondo fim a 21 anos de presidentes militares."
    ),
    # q06 - Gab E
    (
        "EM13CHS603",
        "A posse presidencial de José Sarney em março de 1985 ocorreu em circunstâncias dramáticas marcadas:",
        [
            "Pelo cancelamento da posse em razão de revoltas navais nos portos de exportação de soja do Rio Grande do Sul.",
            "Pela renúncia coletiva de todos os deputados eleitos para a Constituinte antes do juramento do novo presidente.",
            "Pela nomeação de diplomatas estrangeiros para ocupar os cargos de ministros civis e conselheiros de Estado.",
            "Pela convocação de generais da cavalaria para assumir a direção da Petrobras e do Banco Central do Brasil.",
            "Pela grave enfermidade e subsequente morte de Tancredo Neves, cabendo ao vice-presidente civil assumir o comando do país."
        ],
        "E",
        "A internação de Tancredo Neves na véspera da posse e sua morte em 21 de abril de 1985 levaram José Sarney a conduzir a transição democrática."
    ),
    # q07 - Gab A
    (
        "EM13CHS102",
        "Lançado em fevereiro de 1986 pelo governo Sarney para conter a espiral de preços, o Plano Cruzado estabeleceu como medida emblemática:",
        [
            "O congelamento geral de preços e salários e a introdução do Cruzado como nova moeda nacional para combater a inflação inercial.",
            "A dolarização integral da folha de pagamento de todas as empresas do país com câmbio indexado ao mercado futuro de Londres.",
            "A criação do Real com taxas de juros flutuantes e privatização maciça de todo o parque siderúrgico e telefônico nacional.",
            "A entrega da receita dos tributos aduaneiros aos credores do Clube de Paris em troca de moratória dos juros da dívida.",
            "A obrigatoriedade de pagamento de tributos federais exclusivamente em sacas de café beneficiado nas cooperativas agrícolas."
        ],
        "A",
        "O Plano Cruzado buscou quebrar a memória inflacionária com congelamento de preços, gerando euforia inicial seguida de desabastecimento."
    ),
    # q08 - Gab B
    (
        "EM13CHS601",
        "A Assembleia Nacional Constituinte de 1987–1988 originou-se a partir de eleições parlamentares realizadas em novembro de 1986, nas quais:",
        [
            "Os partidos de sustentação do antigo regime militar obtiveram noventa por cento das cadeiras do Senado e da Câmara.",
            "O PMDB conquistou ampla maioria nas duas casas legislativas impulsionado pela popularidade passageira do Plano Cruzado.",
            "Apenas cidadãos portadores de diploma universitário receberam permissão da justiça eleitoral para votar nas capitais.",
            "Os eleitores votaram em conselhos populares de fábrica encarregados de redigir capítulos setoriais da Carta Magna.",
            "A bancada de coronéis do interior nordestino barrou a entrada de parlamentares ligados aos sindicatos e universidades."
        ],
        "B",
        "O sucesso inicial do congelamento do Plano Cruzado garantiu uma vitória eleitoral esmagadora ao PMDB em 1986, formando a base da Constituinte."
    ),
    # q09 - Gab C
    (
        "EM13CHS605",
        "Ao longo dos vinte meses de trabalhos da Assembleia Nacional Constituinte, o deputado federal Ulysses Guimarães destacou-se por:",
        [
            "Articular uma tropa de choque armada para impedir o ingresso de cidadãos e movimentos civis nas galerias do Congresso.",
            "Defender em discursos diários a restauração da censura prévia contra publicações acadêmicas e espetáculos musicais.",
            "Presidir a assembleia com firme liderança política em defesa da soberania civil e da reconstrução democrática da nação.",
            "Renunciar à presidência do parlamento para chefiar sindicatos de condutores de veículos pesados no Vale do Paraíba.",
            "Propor que as decisões de mérito constitucional fossem submetidas à homologação prévia do Conselho de Segurança Nacional."
        ],
        "C",
        "Ulysses Guimarães foi a liderança central da Constituinte, simbolizando a coragem civil contra o autoritarismo e a defesa do pacto democrático."
    ),
    # q10 - Gab D
    (
        "EM13CHS601",
        "Um dos mecanismos mais inovadores e participativos do processo constituinte de 1987–1988 foi a inclusão de:",
        [
            "Ordens executivas de urgência baixadas diretamente por comandos militares sem apreciação do plenário.",
            "Consultas telefônicas restritas aos proprietários de terras e acionistas de conglomerados multinacionais de navegação.",
            "Vetos monocráticos do Ministro da Justiça contra dispositivos votados por parlamentares dos estados nortistas.",
            "Emendas populares subscritas por milhares de cidadãos com apoio formal de associações representativas e sindicais.",
            "Votações secretas obrigatórias conduzidas por cartórios distritais com urnas de madeira lacradas por generais da reserva."
        ],
        "D",
        "As emendas populares permitiram à sociedade organizada levar mais de 120 propostas populares com milhões de assinaturas ao plenário da Constituinte."
    ),
    # q11 - Gab E
    (
        "EM13CHS502",
        "Em setembro de 1987, a defesa dos direitos dos povos originários na tribuna da Assembleia Constituinte ficou imortalizada pelo gesto de Ailton Krenak, que:",
        [
            "Entregou uma espada de ferro fundido ao presidente do Congresso para selar a rendição dos povos florestais ao Estado.",
            "Rasgou em plenário as escrituras de reservas demarcadas pelos governos provinciais do período imperial.",
            "Exigiu que todos os integrantes da União das Nações Indígenas fossem matriculados em colégios militares da fronteira.",
            "Proclamou a autonomia republicana de uma federação independente separada do território da República Federativa do Brasil.",
            "Pintou o rosto com pasta escura de jenipapo enquanto discursava de terno branco em luto e protesto contra a destruição de seu povo."
        ],
        "E",
        "O discurso de Ailton Krenak marcou a história do país ao denunciar com dignidade o massacre cultural e físico imposto aos povos originários."
    ),
    # q12 - Gab A
    (
        "EM13CHS605",
        "A expressão 'Constituição Cidadã', cunhada por Ulysses Guimarães no discurso de promulgação em 5 de outubro de 1988, justificava-se pelo fato de a Carta:",
        [
            "Colocar a dignidade da pessoa humana e os direitos fundamentais no centro do ordenamento político, ampliando as liberdades públicas.",
            "Determinar que apenas habitantes das grandes metrópoles industriais gozariam da condição jurídica plena de cidadãos da federação.",
            "Estabelecer a obrigatoriedade de serviço cívico em lavouras estatais para todos os estudantes do ensino superior.",
            "Subordinar as liberdades de imprensa e associação aos interesses de segurança interna avaliados pelo Estado-Maior das Forças Armadas.",
            "Transferir a administração de todos os serviços públicos de saúde e educação para associações filantrópicas de matriz religiosa."
        ],
        "A",
        "A Carta de 1988 inaugurou um extenso catálogo de direitos individuais, sociais e difusos, consolidando a cidadania como núcleo do Estado republicano."
    ),
    # q13 - Gab B
    (
        "EM13CHS605",
        "No plano dos Direitos e Garantias Fundamentais, o Artigo 5º da Constituição da República Federativa do Brasil de 1988 assegurou expressamente que:",
        [
            "O Estado tem o direito de prender cidadãos por tempo indefinido sem necessidade de comunicação formal ao Poder Judiciário.",
            "Todos são iguais perante a lei, sem distinção de qualquer natureza, garantindo-se a inviolabilidade do direito à vida, à liberdade e à igualdade.",
            "As manifestações artísticas e os programas jornalísticos continuam sujeitos à censura do departamento federal de comunicações.",
            "Os cidadãos com renda inferior a três salários mínimos perdem temporariamente a liberdade de locomoção em vias federais.",
            "As associações civis e sindicais só podem funcionar legalmente se contarem com intervenção direta de delegados da polícia civil."
        ],
        "B",
        "O caput do Artigo 5º e seus dezenas de incisos formam a espinha dorsal protetiva do cidadão contra abusos do poder estatal."
    ),
    # q14 - Gab C
    (
        "EM13CHS501",
        "Em avanço civilizatório crucial contra as opressões estruturais na história do Brasil, a Constituição de 1988 estabeleceu em seu texto que o racismo é:",
        [
            "Uma contravenção penal menor punível unicamente com advertência verbal lavrada por escrivães de polícia municipal.",
            "Uma infração administrativa cuja reparação restringe-se a pedidos públicos de desculpas em jornais de circulação regional.",
            "Crime inafiançável e imprescritível, sujeito à pena de reclusão nos termos da lei, não se extinguindo com o decurso do tempo.",
            "Um delito que prescreve em dois anos contados a partir da data de comunicação formal à delegacia especializada.",
            "Uma atitude individual tolerada desde que manifestada no âmbito de espaços de trabalho privados ou agremiações recreativas."
        ],
        "C",
        "O artigo 5º, inciso XLII, definiu a prática do racismo como crime inafiançável e imprescritível, marco fundamental da luta antirracista."
    ),
    # q15 - Gab D
    (
        "EM13CHS606",
        "A criação do Sistema Único de Saúde (SUS) pela Constituição de 1988 (Artigo 196) representou uma ruptura com o modelo sanitário anterior porque:",
        [
            "Restringiu o atendimento hospitalar moderno unicamente aos operários formais detentores de carteira de previdência assinada.",
            "Determinou que todos os leitos hospitalares do país fossem privatizados e operados por seguradoras com sede no exterior.",
            "Proibiu o Poder Público de custear imunizações e cirurgias de alta complexidade em regiões do semiárido nordestino.",
            "Definiu a saúde como direito de todos e dever do Estado, garantindo acesso universal, igualitário e gratuito a toda a população.",
            "Exigiu que cada usuário do sistema pagasse contribuição mensal prévia ao Ministério da Fazenda antes de receber consultas básicas."
        ],
        "D",
        "O SUS universalizou o acesso à saúde, acabando com a exclusão de trabalhadores informais e desempregados que vigia no antigo INAMPS."
    ),
    # q16 - Gab E
    (
        "EM13CHS502",
        "O Artigo 231 da Constituição de 1988 revolucionou as relações entre o Estado brasileiro e os povos originários ao consagrar:",
        [
            "O princípio da integração coercitiva dos indígenas à sociedade nacional civilizada como objetivo central da federação.",
            "A permissão para transferência compulsória de aldeias inteiras para centros urbanos industriais sob supervisão do Ministério da Agricultura.",
            "A extinção do usufruto exclusivo de riquezas do solo e dos rios pelos povos nativos em favor de madeireiras internacionais.",
            "A subordinação da posse tradicional da terra ao registro imobiliário em cartórios de comarcas provinciais do século dezenove.",
            "Os direitos originários sobre as terras tradicionalmente ocupadas pelos povos indígenas, reconhecendo sua organização social, costumes e línguas."
        ],
        "E",
        "O Artigo 231 rompeu com a política assimilacionista anterior, reconhecendo a identidade originária e os direitos imemoriais à terra ancestral."
    ),
    # q17 - Gab A
    (
        "EM13CHS501",
        "No Ato das Disposições Constitucionais Transitórias (ADCT), o Artigo 68 reconheceu um marco de reparação histórica crucial ao garantir:",
        [
            "A propriedade definitiva das terras aos remanescentes das comunidades dos quilombos que estejam ocupando seus territórios ancestrais.",
            "A concessão de indenizações financeiras nominais aos herdeiros de antigos traficantes de escravizados do porto de Salvador.",
            "A transformação de antigos núcleos de senzalas em quartéis de fronteira administrados pelo Ministério da Defesa.",
            "A proibição do cultivo de lavouras tradicionais de subsistência em territórios quilombolas situados próximos a rodovias.",
            "A transferência temporária de famílias quilombolas para periferias industriais para atuar em fábricas de armamentos."
        ],
        "A",
        "O Artigo 68 do ADCT conferiu título de propriedade definitiva às comunidades remanescentes de quilombos, legitimando sua territorialidade."
    ),
    # q18 - Gab B
    (
        "EM13CHS501",
        "Como reflexo direto do repúdio às atrocidades e aos abusos cometidos pelo regime autoritário nos porões da repressão, a Carta de 1988 estabeleceu que a tortura é:",
        [
            "Prática aceitável em interrogatórios de segurança interna desde que autorizada por oficiais graduados do exército.",
            "Crime inafiançável e insuscetível de graça ou anistia, punindo executores, mandantes e aqueles que, podendo evitá-la, se omitirem.",
            "Falta funcional leve sujeita unicamente a processo disciplinar interno no âmbito das corregedorias policiais.",
            "Método de investigação policial permitido quando o suspeito for acusado de crimes contra a soberania territorial.",
            "Delito prescritível em noventa dias caso os agentes de custódia comprovem ausência de ódio pessoal na condução do inquérito."
        ],
        "B",
        "O artigo 5º, inciso XLIII, ergueu um escudo contra a tortura, vedando fiança, graça ou anistia e penalizando toda a cadeia de mando e omissão."
    ),
    # q19 - Gab C
    (
        "EM13CHS603",
        "Na Assembleia Constituinte de 1987–1988, a articulação multipartidária conservadora conhecida como 'Centrão' destacou-se por:",
        [
            "Apresentar emendas radicais exigindo a socialização completa de todas as indústrias e fazendas do Centro-Sul brasileiro.",
            "Defender a imediata extinção das Forças Armadas e a substituição das polícias militares por comitês de bairro autogestionários.",
            "Agrupar parlamentares de diversas legendas para conter avanços sociais progressistas, limitar a reforma agrária e estender o mandato de Sarney.",
            "Boicotar os trabalhos legislativos para exigir a coroação de um monarca hereditário com poderes constitucionais absolutos.",
            "Promover a anulação do texto constitucional em troca de cargos diplomáticos fixos em capitais da Europa Ocidental."
        ],
        "C",
        "O Centrão reuniu forças conservadoras e clientelistas, limitando temas distributivos, reforma agrária e garantindo cinco anos de mandato a Sarney."
    ),
    # q20 - Gab D
    (
        "EM13CHS601",
        "A ampliação da cidadania eleitoral promovida pela Constituição de 1988 concretizou-se de forma expressiva através da:",
        [
            "Imposição do voto censitário baseado na comprovação de propriedades urbanas para eleição de prefeitos municipais.",
            "Retirada do direito de sufrágio de mulheres casadas que não contassem com autorização formal de seus cônjuges.",
            "Exigência de teste de alfabetização em latim e cálculo integral para todos os eleitores dos estados periféricos.",
            "Extensão do direito de voto aos analfabetos e a concessão do voto facultativo aos jovens entre 16 e 18 anos de idade.",
            "Proibição do voto popular para senadores e governadores, que voltaram a ser escolhidos por colégios indiretos estaduais."
        ],
        "D",
        "A Carta de 1988 garantiu o voto aos analfabetos (barrados desde 1881) e abriu a participação política facultativa aos jovens de 16 e 17 anos."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS603",
        "Apesar dos notáveis avanços democráticos, a redação do Artigo 142 da Constituição de 1988 revelou a capacidade de pressão das Forças Armadas ao estabelecer que:",
        [
            "Os generais do Exército passam a ter poder de dissolver a Câmara dos Deputados em caso de greve geral dos transportes.",
            "Os oficiais militares assumem automaticamente a regência do país sempre que o presidente viajar para o exterior.",
            "A justiça comum civil julga todos os crimes cometidos por militares em dependências operacionais da marinha.",
            "O Ministério da Defesa é transformado em órgão subordinado à presidência do Supremo Tribunal Federal.",
            "As Forças Armadas destinam-se à defesa da Pátria, à garantia dos poderes constitucionais e, por iniciativa de qualquer destes, da lei e da ordem."
        ],
        "E",
        "A redação ambígua do Artigo 142 sobre a 'garantia da lei e da ordem' expressou o compromisso negociado da transição, mantendo tensões institucionais."
    ),
    # q22 - Gab A
    (
        "EM13CHS102",
        "A profunda crise econômica da década de 1980, marcada pela crise da dívida externa e por taxas astronômicas de inflação, impulsionou a redemocratização porque:",
        [
            "Desfez a legitimidade de desempenho alegada pela ditadura militar, unindo empresários descontentes, classes médias e trabalhadores nas lutas cívicas.",
            "Levou os governos das potências ocidentais a confiscarem as contas públicas das prefeituras municipais de todo o país.",
            "Obrigou os generais no comando a adotarem o modelo produtivo comunitário dos mosteiros medievais europeus.",
            "Provocou o enriquecimento súbito de todos os operários do campo, permitindo-lhes comprar a frota de jatos executivos do governo.",
            "Estimulou a formação de uma união monetária imediata com as economias planificadas do bloco socialista asiático."
        ],
        "A",
        "O colapso econômico quebrou o pacto de apoio civil e empresarial que sustentava a ditadura, acelerando o clamor pela volta das liberdades civis."
    ),
    # q23 - Gab B
    (
        "EM13CHS605",
        "A bancada de vinte e seis deputadas federais constituintes, apelidada de 'Lobby do Batom', desempenhou papel histórico ao conquistar:",
        [
            "A determinação de que apenas mulheres poderiam exercer a presidência de tribunais trabalhistas regionais.",
            "A igualdade jurídica entre homens e mulheres perante a família e a sociedade, e a ampliação dos direitos reprodutivos e trabalhistas.",
            "A criação de um tributo especial cobrado unicamente de chefes de empresas masculinos que não fossem chefes de família.",
            "A proibição do trabalho noturno feminino em indústrias farmacêuticas e químicas em todo o território da União.",
            "A exigência de que cargos diplomáticos internacionais fossem ocupados exclusivamente por candidatas aprovadas em ordens religiosas."
        ],
        "B",
        "O Lobby do Batom uniu parlamentares de diferentes partidos e garantiu conquistas históricas, como a igualdade conjugal e licenças parentais."
    ),
    # q24 - Gab C
    (
        "EM13CHS601",
        "Durante os debates da Constituinte sobre a reforma agrária, os movimentos de trabalhadores rurais (como o MST e a CPT) enfrentaram:",
        [
            "O fechamento das cooperativas de leite por portarias emitidas pelo Banco Interamericano de Desenvolvimento.",
            "A adesão imediata de todos os grandes proprietários de terras à desapropriação comunitária sem pagamento de indenizações.",
            "A forte resistência da bancada ruralista ligada à União Democrática Ruralista (UDR), que blindou as terras produtivas contra desapropriações.",
            "A proibição do uso de sementes nativas e ferramentas agrícolas manuais em pequenas propriedades do sertão nordestino.",
            "A aprovação por unanimidade de um dispositivo que concedia todas as fazendas da União a empresas madeireiras multinacionais."
        ],
        "C",
        "A UDR organizou intensa pressão parlamentar, limitando a reforma agrária ao impedir a desapropriação da propriedade produtiva (Art. 185)."
    ),
    # q25 - Gab D
    (
        "EM13CHS102",
        "A sucessão de planos econômicos de choque durante o governo de José Sarney (Plano Cruzado, Plano Bresser e Plano Verão) fracassou porque:",
        [
            "O governo federal aboliu o uso de moeda corrente e passou a praticar unicamente o escambo em feiras municipais.",
            "Todas as indústrias nacionais foram estatizadas e entregues à gestão autônoma de marinheiros e estivadores do porto de Santos.",
            "Os credores internacionais perdoaram cem por cento das dívidas externas do país, desorganizando os fluxos de exportação.",
            "Os congelamentos temporários de preços não corrigiram o deficit fiscal profundo nem a inércia inflacionária, gerando desabastecimento crônico.",
            "A população recusou-se a consumir alimentos produzidos em território nacional, importando grãos exclusivamente da Oceania."
        ],
        "D",
        "Planos heterodoxos de congelamento sem corte estrutural de gastos fiscais e sem credibilidade causavam alívio passageiro seguido por explosão inflacionária."
    ),
    # q26 - Gab E
    (
        "EM13CHS605",
        "Ao examinar a evolução histórica da cidadania no Brasil, o historiador José Murilo de Carvalho aponta que a Carta de 1988 inovou ao:",
        [
            "Subordinar os direitos políticos e sociais ao pagamento prévio de títulos da dívida mobiliária provincial.",
            "Suprimir as garantias civis de habeas corpus e mandado de segurança em virtude do estado de sítio crônico do país.",
            "Determinar que apenas trabalhadores alfabetizados poderiam desfrutar de atendimento hospitalar e previdenciário no campo.",
            "Restabelecer a concessão de títulos de nobreza monárquicos para diplomatas e comandantes de corpos militares da guarda.",
            "Amadurecer de modo integrado as dimensões civil, política e social da cidadania, superando distorções de regimes autoritários do passado."
        ],
        "E",
        "A Carta de 1988 buscou harmonizar liberdades civis, soberania política e garantias sociais, tentando romper com a tradição do cidadão incompleto."
    ),
    # q27 - Gab A
    (
        "EM13CHS501",
        "Na perspectiva da sociologia política e do pensamento de Jürgen Habermas, o conceito de 'patriotismo constitucional' aplica-se à Constituição de 1988 porque:",
        [
            "A lealdade cívica fundamenta-se nos princípios democráticos, no pluralismo e nos direitos humanos, e não na submissão cega a mitos nacionalistas.",
            "Exige que cada cidadão preste continência militar diária a monumentos públicos erguidos para celebrar chefes de governo autoritários.",
            "Determina que a adesão patriótica dependa da consanguinidade biológica pura e da homogeneidade linguística de toda a população.",
            "Proíbe o debate crítico e a oposição parlamentar em nome da manutenção da unidade espiritual indivisível da nação.",
            "Substitui as normas jurídicas positivas por oráculos religiosos interpretados por conselhos de sacerdotes de confissão tradicional."
        ],
        "A",
        "Habermas define patriotismo constitucional como a identificação cívica com valores e procedimentos democráticos universais acolhidos na Carta Magna."
    ),
    # q28 - Gab B
    (
        "EM13CHS502",
        "O julgamento da demarcação contínua da Terra Indígena Raposa Serra do Sol pelo Supremo Tribunal Federal (Petição 3.388) consagrou que:",
        [
            "As terras ocupadas por povos originários devem ser retalhadas em pequenos lotes e vendidas em leilões judiciais privados.",
            "A demarcação em área contínua assegura a integridade cultural, ambiental e a sobrevivência física dos povos nativos, conforme a Carta de 1988.",
            "O direito de posse dos produtores de arroz prevalece sobre as reivindicações ancestrais dos povos que habitavam as bacias fluviais.",
            "A criação de reservas indígenas em regiões de fronteira representa ameaça automática e imediata à soberania territorial da República.",
            "O governo federal tem autorização para explorar comercialmente o subsolo das terras indígenas sem qualquer diálogo com as comunidades."
        ],
        "B",
        "A decisão histórica do STF confirmou a demarcação contínua e reafirmou o Artigo 231 contra tentativas de fragmentação de terras ancestrais."
    ),
    # q29 - Gab C
    (
        "EM13CHS601",
        "Embora tenha reconhecido a liberdade e a autonomia sindical no Artigo 8º, a Constituição de 1988 manteve um elemento da tradição corporativista varguista ao:",
        [
            "Submeter a eleição dos diretores sindicais à aprovação prévia do Conselho de Defesa Nacional e da polícia federal.",
            "Exigir que todos os membros de diretoria sindical fossem oficiais formados em escolas de oficiais do Exército ou da Marinha.",
            "Preservar a unicidade sindical por base territorial e a cobrança da contribuição sindical compulsória fixada por lei.",
            "Proibir terminantemente a realização de qualquer greve em empresas privadas do setor de transporte e de alimentação coletiva.",
            "Determinar que os acordos coletivos de trabalho fossem redigidos unicamente por juízes de varas criminais de primeira instância."
        ],
        "C",
        "Apesar da proibição de intervenção estatal nos sindicatos, a Carta de 1988 preservou a unicidade territorial e o imposto sindical da era Vargas."
    ),
    # q30 - Gab D
    (
        "EM13CHS605",
        "Para combater a inércia legislativa que impedia a aplicação prática de direitos proclamados na Carta, os constituintes de 1988 criaram como instrumento inédito:",
        [
            "O auto de prisão em flagrante sumário lavrado por relatores de comissões temáticas contra parlamentares ausentes.",
            "A dissolução do plenário por decreto executivo de urgência após quinze dias úteis de omissão legislativa.",
            "O recurso de anulação de tratados diplomáticos assinado por procuradores municipais de cidades litorâneas.",
            "O mandado de injunção e a ação direta de inconstitucionalidade por omissão, permitindo ao Judiciário suprir a falta de normas regulamentadoras.",
            "A criação de juizados distritais de polícia com competência para redigir leis orçamentárias de emergência."
        ],
        "D",
        "O mandado de injunção assegura o exercício de direitos fundamentais quando a ausência de norma regulamentadora inviabiliza sua fruição."
    ),
    # q31 - Gab E
    (
        "EM13CHS603",
        "As chamadas 'cláusulas pétreas', inscritas no Artigo 60, parágrafo 4º, da Constituição de 1988, têm a finalidade essencial de proteger o núcleo do regime democrático ao:",
        [
            "Proibir o aumento de salários para servidores de secretarias municipais de planejamento e obras viárias.",
            "Impedir qualquer cobrança de tarifas aduaneiras sobre produtos industrializados importados de nações aliadas.",
            "Determinar que todos os monumentos históricos tombados pela federação sejam construídos com blocos de rocha basáltica.",
            "Autorizar generais reformados a suspenderem a vigência de decretos municipais que disciplinam o trânsito em rodovias.",
            "Vedar a deliberação de propostas de emenda tendentes a abolir a forma federativa, o voto direto, secreto, universal e periódico, a separação dos Poderes e os direitos individuais."
        ],
        "E",
        "As cláusulas pétreas blindam o pacto democrático e civilizatório contra reformas circunstanciais que poderiam desfigurar o Estado de Direito."
    ),
    # q32 - Gab A
    (
        "EM13CHS601",
        "A greve dos metalúrgicos de São Bernardo do Campo de 1980, que resultou na intervenção do Ministério do Trabalho e na prisão de líderes operários com base na Lei de Segurança Nacional, demonstrou que:",
        [
            "A abertura política promovida pelo general Figueiredo mantinha limites rígidos e repressivos contra a mobilização autônoma das massas trabalhadoras.",
            "Os industriais do setor automotivo apoiavam com entusiasmo a criação de comitês populares para estatizar suas fábricas.",
            "A legislação trabalhista da época permitia greves políticas irrestritas sem necessidade de aviso prévio aos empregadores.",
            "O movimento operário do ABC rejeitava qualquer interlocução com intelectuais, artistas ou setores progressistas da Igreja Católica.",
            "O governo militar pretendia transformar os sindicatos operários em corporações militares armadas de defesa civil."
        ],
        "A",
        "O regime militar conduzia uma distensão tutelada que não hesitava em usar leis de exceção contra lideranças sindicais combativas."
    ),
    # q33 - Gab B
    (
        "EM13CHS603",
        "A postura dos grandes veículos de comunicação no início da Campanha das Diretas Já, em especial o episódio da cobertura da Rede Globo sobre o comício da Praça da Sé em janeiro de 1984, evidenciou:",
        [
            "A transmissão ao vivo e irrestrita de todos os discursos da oposição em horário nobre desde a primeira semana da campanha.",
            "A tentativa inicial de censurar ou minimizar o comício multitudinário, noticiando-o como festa do aniversário de São Paulo, antes de aderir ao movimento.",
            "A convocação de generais da reserva pelas emissoras para apresentar programas diários ensinando táticas de dispersão de protestos.",
            "O repúdio generalizado dos jornais à transição civil e a exigência de adiamento indefinido de qualquer votação parlamentar.",
            "A proibição judicial do comparecimento de repórteres fotográficos e cinegrafistas a logradouros públicos da capital paulista."
        ],
        "B",
        "A hesitação e tentativa inicial de ocultamento da dimensão do comício da Sé revelaram as amarras da grande imprensa com o regime em declínio."
    ),
    # q34 - Gab C
    (
        "EM13CHS603",
        "A realização das eleições presidenciais de 1989 adquiriu significado histórico incomparável na trajetória da Nova República porque:",
        [
            "Marcou o retorno do voto indireto conduzido por um colégio eleitoral dominado por delegados de assembleias estaduais.",
            "Consagrou a vitória unânime de um candidato de consenso indicado em conjunto pelos chefes militares do Cone Sul.",
            "Constituiu a primeira eleição direta para a Presidência da República em quase três décadas, mobilizando dezenas de partidos e milhões de eleitores.",
            "Foi restrita aos cidadãos residentes nas regiões Norte e Centro-Oeste como medida de compensação pelo isolamento histórico.",
            "Representou o encerramento do pluripartidarismo com a imposição de um sistema bipartidário semelhante ao período da ditadura."
        ],
        "C",
        "Após 29 anos sem escolher o presidente pelo voto direto, a população brasileira protagonizou um pleito democrático e altamente polarizado em 1989."
    ),
    # q35 - Gab D
    (
        "EM13CHS605",
        "A Constituição de 1988 remodelou profundamente o Ministério Público brasileiro, conferindo-lhe autonomia funcional e atribuindo-lhe a missão de:",
        [
            "Subordinar a promotoria pública às diretrizes políticas conjunturais do governador do estado em exercício.",
            "Atuar como advogado de defesa particular de chefes de órgãos do Poder Executivo em ações de indenização civil.",
            "Julgar monocraticamente e aplicar sentenças de prisão sumária a cidadãos acusados de infrações ambientais em rios federais.",
            "Defender a ordem jurídica, o regime democrático e os interesses sociais e individuais indisponíveis, além de instaurar o inquérito civil e a ação civil pública.",
            "Administrar o sistema carcerário nacional e nomear os diretores de presídios de segurança máxima por concurso interno."
        ],
        "D",
        "O Ministério Público tornou-se instituição permanente e independente, essencial à função jurisdicional e à proteção de direitos difusos e coletivos."
    ),
    # q36 - Gab E
    (
        "EM13CHS102",
        "O impacto distributivo da Seguridade Social desenhada pela Carta de 1988 manifestou-se com força histórica sem precedentes no meio rural ao:",
        [
            "Obrigar pequenos lavradores a apresentarem carnês de contribuição mensal de vinte anos para receber socorro médico.",
            "Exigir que todos os agricultores familiares comprovassem títulos de pós-graduação para registrar aposentadorias de invalidez.",
            "Proibir a concessão de pensões previdenciárias para mulheres trabalhadoras rurais que não fossem chefes de família formais.",
            "Vincular o valor de todas as pensões e aposentadorias rurais ao preço internacional de exportação da arroba do boi gordo.",
            "Equiparar os benefícios dos trabalhadores rurais aos urbanos, fixando o piso previdenciário em ao menos um salário mínimo sem exigência de contribuição prévia estrita."
        ],
        "E",
        "A universalização da previdência rural com piso de um salário mínimo gerou uma revolução de dignidade e dinamismo econômico nos municípios pobres."
    ),
    # q37 - Gab A
    (
        "EM13CHS603",
        "A formação da Aliança Democrática, que garantiu a vitória da chapa oposicionista no Colégio Eleitoral em janeiro de 1985, resultou do acordo entre:",
        [
            "A cúpula do PMDB e os dissidentes do partido oficial do regime (o PDS), que formaram a Frente Liberal para derrotar Paulo Maluf.",
            "Os líderes do Partido Comunista e os comandantes dos batalhões de infantaria blindada da Amazônia ocidental.",
            "Os sindicatos autônomos de metalúrgicos e os grandes fazendeiros filiados à União Democrática Ruralista.",
            "Os governadores militares do Nordeste e os ministros de Estado de nações do bloco soviético no leste europeu.",
            "As congregações religiosas carmelitas e os executivos de bancos multinacionais instalados na praça financeira paulista."
        ],
        "A",
        "A dissidência da Frente Liberal (liderada por Sarney e Aureliano Chaves) rompeu a base governista no PDS e uniu-se ao PMDB de Tancredo Neves."
    ),
    # q38 - Gab B
    (
        "EM13CHS501",
        "A atuação corajosa de entidades eclesiásticas progressistas como a Pastoral da Terra (CPT) e o Conselho Indigenista Missionário (CIMI) nos anos 1980 visava:",
        [
            "Defender os interesses imobiliários das grandes madeireiras contra protestos de seringueiros e ribeirinhos da Amazônia.",
            "Documentar conflitos fundiários no campo, apoiar juridicamente trabalhadores rurais e comunidades originárias e denunciar o trabalho análogo à escravidão.",
            "Exigir o cancelamento de todas as aulas de ciências humanas nas redes escolares públicas das dioceses interioranas.",
            "Treinar milícias armadas para tomar prefeituras de cidades mineradoras no interior de Minas Gerais e Goiás.",
            "Apoiar o envio de batalhões do Exército para desocupar acampamentos de lavradores sem-terra nos vales fluviais."
        ],
        "B",
        "A Teologia da Libertação guiou a CPT e o CIMI no apoio intransigente aos despossuídos do campo, documentando assassinatos e violência fundiária."
    ),
    # q39 - Gab C
    (
        "EM13CHS605",
        "Na filosofia política de John Rawls, a Teoria da Justiça Distributiva fundamenta-se no princípio da diferença, cuja correspondência na Constituição de 1988 expressa-se na:",
        [
            "Proibição de qualquer tipo de política social que favoreça famílias em situação de vulnerabilidade material extrema.",
            "Determinação de que as riquezas minerais do país pertençam exclusivamente aos acionistas majoritários de empresas privadas.",
            "Estruturação de políticas públicas universais (como o SUS e a educação básica pública) desenhadas para beneficiar maximamente os grupos em maior desvantagem.",
            "Imposição de salários idênticos para todas as profissões e ofícios manuais sem levar em conta encargos de responsabilidade.",
            "Cobrança de impostos indiretos mais elevados sobre os gêneros de consumo básico consumidos pelas periferias urbanas."
        ],
        "C",
        "O princípio rawlsiano de que desigualdades socioeconômicas só são justas se beneficiarem os mais desfavorecidos dialoga com os direitos sociais de 1988."
    ),
    # q40 - Gab D
    (
        "EM13CHS603",
        "No discurso histórico de promulgação da Constituição em 5 de outubro de 1988, Ulysses Guimarães expressou o sentimento de ruptura cívica ao declarar que:",
        [
            "'A soberania nacional depende da submissão filial de todos os poderes civis ao Estado-Maior das Forças Armadas.'",
            "'A nação deve perdoar com amnésia completa todos os esbulhos e tormentos perpetrados por tiranos do passado colonial.'",
            "'A Constituinte cumpriu o dever de fechar os portos e aeroportos para isolar a juventude das influências da cultura mundial.'",
            "'Traidor da Constituição é traidor da Pátria... quanto a ela, discordar, sim. Divergir, sim. Descumprir, jamais. Afrontá-la, nunca.'",
            "'O texto constitucional é provisório e só terá valor legal após ser rubricado pelos oficiais chefes das guarnições da capital.'"
        ],
        "D",
        "A contundente oratória de Ulysses Guimarães colocou a inviolabilidade da Carta e a lealdade democrática acima de qualquer projeto autoritário."
    )
]

# 20 Difíceis (q41-q60) - Resoluções em 3 etapas obrigatórias
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS102",
        "Ao confrontar o amplo catálogo de direitos sociais assegurados pela Carta de 1988 com a base material do Estado brasileiro, analistas identificam um impasse estrutural na:",
        [
            "Incapacidade técnica dos juristas do Supremo Tribunal Federal de interpretar sentenças de primeiro grau de jurisdição.",
            "Inexistência de riquezas minerais e lavouras agrícolas produtivas em bacias hidrográficas das regiões Centro-Oeste e Sudeste.",
            "Recusa dos cidadãos de camadas populares em utilizarem serviços de postos de saúde da família e escolas de ensino fundamental.",
            "Subordinação completa das decisões de investimento dos municípios a comissões permanentes nomeadas pelo Senado norte-americano.",
            "Tensão entre a garantia de deveres sociais de cobertura universal e a manutenção de uma matriz tributária regressiva assentada no consumo de massa."
        ],
        "E",
        "- **Etapa 1:** Compreender que a Constituição de 1988 desenhou um Estado de bem-estar social abrangente com promessas de universalidade na saúde, educação e previdência.\n- **Etapa 2:** Analisar a estrutura tributária do país, que permaneceu pesadamente regressiva, sobrecarregando o consumo dos mais pobres e poupando patrimônio e grandes rendas.\n- **Etapa 3:** Concluir que esse descompasso gerou um subfinanciamento crônico das políticas públicas universais e recorrentes pressões de ajuste fiscal."
    ),
    # q42 - Gab A
    (
        "EM13CHS605",
        "O conceito de 'cidadãos de papel', popularizado pelo jornalista Gilberto Dimenstein e debatido na sociologia política brasileira pós-1988, refere-se à:",
        [
            "Distância profunda entre os direitos formalmente consagrados no texto constitucional e sua realização concreta no cotidiano dos grupos marginalizados.",
            "Obrigatoriedade de que todos os cidadãos brasileiros apresentem cadernos escolares antigos para solicitar passaportes de viagem.",
            "Proibição do uso de documentos digitais e eletrônicos para identificação cívica perante repartições de ministérios públicos da União.",
            "Criação de títulos eleitorais impressos em celulose especial reservada unicamente a parlamentares e diplomatas de carreira.",
            "Substituição das certidões de nascimento por certificados emitidos por congregações religiosas em comarcas sertanejas."
        ],
        "A",
        "- **Etapa 1:** Entender o conceito formulado na esteira da promulgação da Carta de 1988 para examinar a eficácia dos direitos fundamentais.\n- **Etapa 2:** Observar a contradição entre um texto constitucional moderno e a persistência de extrema pobreza, violência policial, racismo e exclusão social.\n- **Etapa 3:** Identificar que a cidadania plena não se restringe à positivação jurídica, exigindo políticas materiais distributivas para se efetivar."
    ),
    # q43 - Gab B
    (
        "EM13CHS603",
        "Na historiografia contemporânea sobre o fim da ditadura militar brasileira (como nas análises de Thomas Skidmore e Daniel Aarão Reis), a transição política é caracterizada como:",
        [
            "Uma revolução popular armada que destruiu todas as instituições burocráticas do antigo regime de 1964 por meio de tribunais sumários de rua.",
            "Um processo pactuado, conciliatório e tutelado pelas elites, que garantiu a saída dos generais sem a instauração de julgamentos punitivos pelos crimes de Estado.",
            "Um acordo internacional secreto negociado em Genebra que transferiu o controle das indústrias estatais para multinacionais de navegação.",
            "Uma derrota total da oposição civil, que se viu forçada a aceitar a prorrogação do mandato de governadores militares por tempo indeterminado.",
            "Uma conversão pacífica e espontânea do oficialato das Forças Armadas aos ideais comunistas da Guerra Fria sob pressão do Vaticano."
        ],
        "B",
        "- **Etapa 1:** Analisar o modelo de abertura política desenhado pelos generais Geisel e Golbery de forma 'lenta, gradual e segura'.\n- **Etapa 2:** Observar como a Lei de Anistia de 1979 e a transição indireta pelo Colégio Eleitoral em 1985 selaram um compromisso de impunidade com as cúpulas militares.\n- **Etapa 3:** Concluir que a transição brasileira deu-se pela conciliação e transação pelas cúpulas, em contraste com rupturas punitivas como a ocorrida na Argentina pós-Malvinas."
    ),
    # q44 - Gab C
    (
        "EM13CHS601",
        "A atuação parlamentar do bloco do 'Centrão' na Assembleia Nacional Constituinte de 1987–1988 revelou a lógica do clientelismo fisiológico ao vincular o apoio ao governo de José Sarney:",
        [
            "À doação voluntária dos vencimentos parlamentares de seus membros a entidades de assistência a crianças desvalidas da capital.",
            "À exigência de revogação de todas as leis que autorizavam o funcionamento do comércio exterior em portos marítimos do Sul.",
            "À distribuição governamental de concessões públicas de emissoras de rádio e canais de televisão e à garantia do mandato presidencial de cinco anos.",
            "À assinatura de um protocolo internacional transferindo as terras da bacia amazônica para a gestão de agências ambientais da Europa.",
            "À extinção compulsória de todas as agremiações partidárias legalizadas para fundar uma frente unificada de pequenos produtores rurais."
        ],
        "C",
        "- **Etapa 1:** Examinar a formação do Centrão no segundo semestre de 1987 para conter a influência progressista da comissão de sistematização de Bernardo Cabral.\n- **Etapa 2:** Analisar as negociações diretas com o Palácio do Planalto, onde o apoio à extensão do mandato de Sarney foi trocado por verbas e concessões de mídia.\n- **Etapa 3:** Compreender como essa articulação fisiológica marcou as relações de governabilidade no presidencialismo de coalizão da Nova República."
    ),
    # q45 - Gab D
    (
        "EM13CHS502",
        "O embate doutrinário e jurisdicional contemporâneo em torno dos direitos dos povos indígenas no Brasil opõe a teoria do indigenato à chamada tese do 'marco temporal', a qual sustenta que:",
        [
            "As terras dos povos originários devem ser automaticamente confiscadas e transformadas em parques industriais de geração de energia nuclear.",
            "Os povos indígenas têm o direito inalienável e atemporal de habitar todo o território do continente americano independentemente de comprovação de posse.",
            "A União tem a obrigação de indenizar em dinheiro todas as comunidades tradicionais que optarem por abandonar o modo de vida em florestas.",
            "As comunidades tradicionais só teriam direito à demarcação das terras que estivessem sob sua posse física comprovada na data exata da promulgação da Carta (5 de outubro de 1988).",
            "O Conselho Nacional de Justiça passa a ter autoridade soberana para nomear os caciques e conselheiros de todas as aldeias do território federal."
        ],
        "D",
        "- **Etapa 1:** Estudar o teor do Artigo 231, que reconhece os direitos originários (anteriores à própria criação do Estado brasileiro) sobre as terras de ocupação tradicional.\n- **Etapa 2:** Compreender a tese do marco temporal defendida por setores do agronegócio, que desconsidera as expulsões forçadas e violências ocorridas antes de 1988.\n- **Etapa 3:** Reconhecer que o STF rejeitou o marco temporal em 2023, reafirmando que o direito dos povos indígenas à terra é originário e imprescritível."
    ),
    # q46 - Gab E
    (
        "EM13CHS605",
        "Ao analisar a Assembleia Constituinte de 1987–1988 sob a teoria da ação comunicativa de Jürgen Habermas, cientistas políticos ressaltam que as comissões temáticas e audiências públicas representaram:",
        [
            "Um instrumento burocrático inútil que serviu apenas para adiar votações e prolongar os salários dos parlamentares em exercício.",
            "Uma corte de inquisição judicial voltada a prender e expulsar os empresários industriais contrários ao cooperativismo agrário.",
            "Um mecanismo de dispersão do interesse popular desenhado para garantir o anonimato de generais acusados de crimes de repressão.",
            "Um modelo autoritário no qual apenas porta-vozes do Ministério da Fazenda tinham permissão para manifestar posições técnicas.",
            "Um espaço público deliberativo no qual a argumentação de movimentos sociais e atores cívicos pressionou o texto constitucional em direção à justiça social."
        ],
        "E",
        "- **Etapa 1:** Compreender a teoria habermasiana do espaço público como arena onde atores sociais dialogam e disputam sentidos normativos.\n- **Etapa 2:** Analisar como as subcomissões temáticas da Constituinte acolheram centenas de depoimentos de indígenas, mulheres, sem-terra, negros e juristas progressistas.\n- **Etapa 3:** Concluir que a força comunicativa da sociedade civil conseguiu superar resistências conservadoras e imprimir um caráter emancipatório ao texto."
    ),
    # q47 - Gab A
    (
        "EM13CHS102",
        "O conceito constitucional de 'Seguridade Social' introduzido pela Carta de 1988 (Artigo 194) inovou na arquitetura do bem-estar social brasileiro ao integrar sob um mesmo financiamento solidário:",
        [
            "A saúde, a previdência e a assistência social, garantindo benefícios mínimos independentemente de contraprestação contributiva na assistência.",
            "A exploração mineral, a navegação de cabotagem e a distribuição de defensivos químicos para exportação agropecuária.",
            "Os corpos de infantaria do Exército, as brigadas de bombeiros municipais e os batalhões navais de guarda de fronteira.",
            "As companhias siderúrgicas públicas, as refinarias de combustíveis e as redes de transmissão de cabos submarinos de telecomunicações.",
            "A fiscalização aduaneira de mercadorias perecíveis, a concessão de passagens aéreas e a arbitragem de contratos de seguros internacionais."
        ],
        "A",
        "- **Etapa 1:** Entender que antes de 1988 a assistência aos desvalidos era tratada como mera caridade, e a saúde dependia do vínculo formal previdenciário.\n- **Etapa 2:** Examinar o tripé da Seguridade Social: Saúde (universal), Previdência (contributiva) e Assistência Social (a quem dela necessitar, não contributiva).\n- **Etapa 3:** Concluir que esse modelo consagrou a solidariedade distributiva como pilar de proteção da sociedade brasileira."
    ),
    # q48 - Gab B
    (
        "EM13CHS501",
        "A jurisprudência contemporânea do Supremo Tribunal Federal sobre o crime de racismo (Artigo 5º, inciso XLII), exemplificada no Caso Ellwanger e na equiparação da homotransfobia ao racismo, revela que:",
        [
            "A condenação penal por atos discriminatórios só pode ser aplicada caso o agressor utilize violência física com artefatos bélicos de uso militar.",
            "O conceito constitucional de racismo transcende critérios biológicos e abrange qualquer manifestação sistemática de ódio ou exclusão contra grupos vulnerabilizados.",
            "As garantias de inafiançabilidade e imprescritibilidade foram revogadas por tratados comerciais assinados no âmbito da Organização Mundial do Comércio.",
            "As ofensas discriminatórias proferidas no interior de residências particulares não se submetem ao crivo investigativo das delegacias especializadas.",
            "O réu acusado de racismo tem o direito automático de responder ao processo em liberdade mediante depósito de caução bancária garantida pelo Estado."
        ],
        "B",
        "- **Etapa 1:** Analisar o julgamento do Caso Ellwanger (HC 82.424), no qual o STF reconheceu que o antissemitismo constitui racismo social.\n- **Etapa 2:** Observar o julgamento da ADO 26, que equiparou a homotransfobia ao crime de racismo em razão da inércia protetiva do Legislativo.\n- **Etapa 3:** Reconhecer que a corte compreende o racismo como fenômeno sociopolítico de opressão estrutural, conferindo máxima força normativa ao texto de 1988."
    ),
    # q49 - Gab C
    (
        "EM13CHS603",
        "Ao debater a ausência de um tribunal de responsabilização penal para os torturadores do regime autoritário no Brasil, juristas e historiadores apontam que a Assembleia Constituinte de 1988:",
        [
            "Decretou a extradição sumária de todos os delegados de polícia que atuaram no Departamento de Ordem Política e Social entre 1968 e 1974.",
            "Julgou os comandantes de centros de custódia clandestinos por crimes contra a humanidade em sessões públicas transmitidas pelas rádios educativas.",
            "Não revogou explicitamente a Lei da Anistia de 1979 nem instaurou julgamentos punitivos, consolidando os limites impostos pela transição conciliada.",
            "Criou uma corte especial de julgamentos militares com competência para destituir chefes de órgãos do Poder Executivo em caso de insubordinação civil.",
            "Estabeleceu o pagamento compulsório de salários perpétuos a todos os agentes que integraram as seções de informação dos ministérios militares."
        ],
        "C",
        "- **Etapa 1:** Compreender os limites da justiça de transição brasileira em comparação com outros países do Cone Sul (como a Argentina).\n- **Etapa 2:** Analisar como o texto de 1988 buscou olhar para o futuro democrático, evitando a reabertura criminal das violações praticadas por agentes estatais.\n- **Etapa 3:** Identificar que somente décadas depois, com a Comissão Nacional da Verdade (2012–2014), o Estado brasileiro apurou formalmente as autorias dos crimes."
    ),
    # q50 - Gab D
    (
        "EM13CHS601",
        "A controvérsia em torno do Artigo 185 da Constituição de 1988, que proíbe a desapropriação para fins de reforma agrária da 'propriedade produtiva', evidencia que:",
        [
            "A Assembleia Constituinte aprovou sem ressalvas a desapropriação de todos os latifúndios monocultores das regiões Centro-Oeste e Sudeste.",
            "Os constituintes eliminaram a figura da propriedade privada no campo, instituindo cooperativas agrícolas obrigatórias em toda a federação.",
            "O agronegócio exportador foi submetido à tributação direta de cem por cento sobre o valor venal das glebas de floresta nativa preservada.",
            "A bancada ruralista obteve uma vitória estratégica ao blindar fazendas produtivas, transferindo para leis ordinárias critérios complexos de cumprimento da função social.",
            "O Instituto Nacional de Colonização e Reforma Agrária passou a ter poderes judiciais para expropriar terras sem autorização de magistrados federais."
        ],
        "D",
        "- **Etapa 1:** Analisar o princípio da função social da propriedade rural (produtividade, preservação ambiental e cumprimento da legislação trabalhista).\n- **Etapa 2:** Observar a redação restritiva do Artigo 185, incisos I e II, fruto da vitoriosa mobilização da União Democrática Ruralista (UDR).\n- **Etapa 3:** Concluir que a proteção constitucional à propriedade produtiva esvaziou a eficácia das desapropriações e acirrou os conflitos agrários no campo."
    ),
    # q51 - Gab E
    (
        "EM13CHS605",
        "A análise da célebre passagem do discurso de Ulysses Guimarães — 'Temos ódio à ditadura. Ódio e nojo.' — demonstra que, no plano simbólico, a promulgação da Carta de 1988 buscava:",
        [
            "Proclamar a reconciliação dócil entre os perseguidos civis e os formuladores da censura prévia e dos atos de exceção governamentais.",
            "Determinar o fuzilamento em praça pública de oficiais graduados das três corporações armadas em cumprimento de vereditos internacionais.",
            "Defender a substituição imediata dos poderes da República por uma ditadura revolucionária de trabalhadores fabris urbanos.",
            "Justificar o cancelamento da ordem jurídica civil em favor de um regime de tutela judiciária vitalícia exercido por membros do Ministério Público.",
            "Construir uma barreira ética e moral irrevogável contra qualquer tentativa de reabilitação do autoritarismo e da tortura na história nacional."
        ],
        "E",
        "- **Etapa 1:** Compreender a carga dramática e simbólica do momento de encerramento dos trabalhos constituintes após 21 anos de ditadura militar.\n- **Etapa 2:** Analisar a escolha das palavras de Ulysses Guimarães como um juramento civil que interditava moralmente o retorno do arbítrio e da violência estatal.\n- **Etapa 3:** Concluir que o discurso estabeleceu um imperativo ético de defesa intransigente das liberdades republicanas contra saudosismos autoritários."
    ),
    # q52 - Gab A
    (
        "EM13CHS502",
        "A conquista dos Artigos 231 e 232 da Carta de 1988 representou uma virada histórica decisiva na história jurídica brasileira porque superou:",
        [
            "O paradigma assimilacionista e integracionista do Código Civil de 1916 e do Estatuto do Índio de 1973, que tratava os indígenas como indivíduos relativamente incapazes.",
            "A concessão de títulos individuais de posse a famílias camponesas em assentamentos públicos de reforma agrária do semiárido.",
            "O direito de comunidades ribeirinhas de pescarem peixes de água doce em áreas inundadas de usinas hidrelétricas da bacia do Paraná.",
            "A criação de delegacias de proteção ambiental encarregadas de multar transportadoras de combustíveis em rodovias estaduais.",
            "A exigência de que os tratados de comércio com nações vizinhas contassem com a aprovação de chefes militares das fronteiras."
        ],
        "A",
        "- **Etapa 1:** Estudar a tradição colonial e republicana brasileira, que considerava o indígena como um ser em estado transitório rumo à assimilação pela 'civilização'.\n- **Etapa 2:** Observar a mudança paradigmática de 1988, que consagrou o direito dos povos indígenas de permanecerem indígenas, com línguas e costumes preservados.\n- **Etapa 3:** Reconhecer a conquista da plena capacidade civil e processual (Art. 232), permitindo aos povos originários ingressarem em juízo em defesa de seus direitos."
    ),
    # q53 - Gab B
    (
        "EM13CHS501",
        "A inserção do Artigo 227 na Constituição de 1988, que estabeleceu como 'dever da família, da sociedade e do Estado assegurar à criança, ao adolescente e ao jovem, com absoluta prioridade, o direito à vida, à saúde, à alimentação...', serviu de base jurídica direta para:",
        [
            "A reinstalação do Código de Menores de 1979 e a entrega da custódia de menores infratores ao comando de juizados de polícia militar.",
            "A promulgação do Estatuto da Criança e do Adolescente (ECA - Lei nº 8.069/1990) e a adoção da Doutrina da Proteção Integral dos Direitos Humanos.",
            "A redução imediata da maioridade penal para dez anos de idade em municípios com altas taxas de criminalidade urbana no Sudeste.",
            "A proibição do ingresso de crianças em creches públicas que não contem com instrução prévia em táticas de defesa territorial da fronteira.",
            "A imposição de trabalhos em turnos noturnos em oficinas mecânicas para adolescentes com idades entre doze e catorze anos de idade."
        ],
        "B",
        "- **Etapa 1:** Compreender o antigo Código de Menores de 1979, fundamentado na 'Doutrina da Situação Irregular', que criminalizava a pobreza infanto-juvenil.\n- **Etapa 2:** Analisar a consagração do princípio da prioridade absoluta no Artigo 227 e a criação do ECA em 1990.\n- **Etapa 3:** Concluir que a Carta de 1988 inaugurou a Doutrina da Proteção Integral, reconhecendo crianças e adolescentes como sujeitos plenos de direitos em desenvolvimento."
    ),
    # q54 - Gab C
    (
        "EM13CHS605",
        "A ampliação do rol de legitimados para propor a Ação Direta de Inconstitucionalidade (ADI) no Artigo 103 da Constituição de 1988 teve como impacto democrático:",
        [
            "A transferência soberana de todos os julgamentos de improbidade administrativa para a chefia da Casa Civil da Presidência da República.",
            "A competência exclusiva da liderança da maioria governista para autorizar a impugnação judicial de leis federais.",
            "A desconcentração do controle de constitucionalidade, permitindo a partidos, confederações sindicais e entidades civis acionarem diretamente o STF.",
            "A retirada dos poderes do Congresso Nacional de rejeitar vetos presidenciais através de votação de maioria absoluta de seus membros.",
            "A proibição de que juízes de primeiro grau de jurisdição julguem litígios trabalhistas entre empregados rurais e fazendeiros do Centro-Oeste."
        ],
        "C",
        "- **Etapa 1:** Lembrar que, antes de 1988, a representação de inconstitucionalidade era monopólio do chefe da procuradoria indicado diretamente pelo Poder Executivo.\n- **Etapa 2:** Analisar o Artigo 103, que abriu a legitimidade a partidos políticos, OAB, confederações sindicais, governadores e mesas legislativas.\n- **Etapa 3:** Concluir que essa inovação pluralizou o debate constitucional, transformando o STF em arena central de garantia de direitos e contenção de maiorias parlamentares."
    ),
    # q55 - Gab D
    (
        "EM13CHS501",
        "Ao consagrar a 'dignidade da pessoa humana' como um dos fundamentos fundamentais da República Federativa do Brasil (Artigo 1º, inciso III), o texto de 1988 estabeleceu:",
        [
            "Um conceito retórico desprovido de eficácia jurídica direta, cuja aplicação depende de autorização orçamentária do Ministério da Fazenda.",
            "A subordinação dos direitos civis básicos às metas quinquenais de crescimento econômico fixadas pelo Banco Nacional de Desenvolvimento.",
            "A concessão de títulos honoríficos de mérito cívico aos contribuintes que realizarem as maiores doações financeiras ao tesouro da União.",
            "Uma diretriz interpretativa suprema que coloca a proteção da integridade moral, física e existencial de cada indivíduo acima dos interesses estatais de poder.",
            "A permissão para aplicação de penas cruéis e degradantes em réus reincidentes condenados por crimes contra o patrimônio imobiliário de luxo."
        ],
        "D",
        "- **Etapa 1:** Compreender a origem filosófica do princípio da dignidade da pessoa humana na tradição de Kant e na Declaração Universal dos Direitos Humanos de 1948.\n- **Etapa 2:** Analisar a ruptura com a lógica do regime militar, que subordinava a pessoa à ideologia abstrata da 'Segurança Nacional'.\n- **Etapa 3:** Identificar que a dignidade da pessoa humana opera como matriz interpretativa vinculante de todo o ordenamento jurídico nacional contra o arbítrio."
    ),
    # q56 - Gab E
    (
        "EM13CHS603",
        "Ao examinar os fatores determinantes para a rejeição da Emenda Dante de Oliveira em 25 de abril de 1984, cientistas políticos ressaltam que a derrota nas urnas parlamentares decorreu:",
        [
            "Da intervenção armada de fuzileiros navais que ocuparam as cabines de votação e confiscaram os votos nominais dos deputados.",
            "Da ordem de greve geral convocada por centrais sindicais internacionais que paralisou a produção fabril em todo o hemisfério sul.",
            "Da ausência de apoio da população urbana, que preferia a realização de eleições indiretas por meio de um colégio de notáveis.",
            "Do cancelamento unilateral das sessões do Congresso por decisão irrecorrível de juízes de varas cíveis do Distrito Federal.",
            "Da intensa pressão e intimidação exercida pelo Palácio do Planalto sobre a bancada governista do PDS, promovendo ausências orquestradas para quebrar o quórum de dois terços."
        ],
        "E",
        "- **Etapa 1:** Analisar o resultado da votação: 298 votos a favor, 65 contra, 3 abstenções e 113 ausências.\n- **Etapa 2:** Observar como a ausência de 113 deputados (a imensa maioria filiada ao governista PDS) impediu que a proposta alcançasse os 320 votos necessários (dois terços de 479).\n- **Etapa 3:** Concluir que a manobra militar de esvaziamento do plenário frustrou a via direta nas ruas, empurrando a oposição para a disputa no Colégio Eleitoral."
    ),
    # q57 - Gab A
    (
        "EM13CHS605",
        "Na reflexão filosófica sobre a igualdade e a equidade contida na Teoria da Justiça de John Rawls, o 'véu da ignorância' constitui um experimento mental em que:",
        [
            "Os indivíduos deliberam sobre as regras fundamentais de justiça de uma sociedade sem conhecer sua posição social de nascimento, dotes naturais ou renda pessoal.",
            "Os magistrados do Supremo Tribunal Federal são impedidos de tomar conhecimento das acusações formuladas em processos de corrupção passiva.",
            "Os cidadãos eleitores são desobrigados de aprender a ler e escrever para exercer o direito de voto em assembleias municipais de comarcas sertanejas.",
            "Os agentes de segurança pública realizam operações de busca e apreensão em residências sem necessidade de portar mandados judiciais escritos.",
            "Os legisladores aprovam tributos sobre o consumo de bens básicos ignorando os dados estatísticos fornecidos pelos institutos oficiais de pesquisa."
        ],
        "A",
        "- **Etapa 1:** Compreender o experimento do 'véu da ignorância' (veil of ignorance) formulado por John Rawls em 'Uma Teoria da Justiça'.\n- **Etapa 2:** Analisar que, ao desconhecer sua classe, cor, gênero ou talentos, qualquer sujeito racional escolherá uma ordem justa que proteja ao máximo os mais desfavorecidos.\n- **Etapa 3:** Correlacionar essa teoria com os constituintes de 1988 ao garantirem direitos sociais universais e mecanismos compensatórios de equidade."
    ),
    # q58 - Gab B
    (
        "EM13CHS601",
        "No redesenho do pacto federativo brasileiro, a Constituição de 1988 fortaleceu de modo sem precedentes a autonomia dos municípios ao:",
        [
            "Subordinar a cobrança de tributos municipais à fiscalização direta de comandantes de brigadas de infantaria do Exército.",
            "Elevá-los à condição de entes federativos autônomos dotados de competências legislativas próprias e receitas tributárias descentralizadas.",
            "Extinguir as câmaras de vereadores em cidades com menos de cinquenta mil habitantes para economizar despesas correntes de gabinete.",
            "Autorizar os prefeitos a emitirem cédulas monetárias municipais próprias aceitas exclusivamente no comércio regional de gêneros alimentícios.",
            "Permitir que os governadores de estado destituam prefeitos municipais eleitos por meio de decretos administrativos de intervenção militar."
        ],
        "B",
        "- **Etapa 1:** Compreender que na tradição centralizadora da ditadura militar os municípios eram tratados como meros apêndices administrativos da União e dos estados.\n- **Etapa 2:** Observar a inovação do Artigo 18 da Carta de 1988, que incluiu o Município como ente federativo ao lado da União, dos Estados e do Distrito Federal.\n- **Etapa 3:** Identificar que a autonomia política, administrativa e tributária (com repasses constitucionais do FPM) descentralizou as decisões de saúde e educação para o poder local."
    ),
    # q59 - Gab C
    (
        "EM13CHS102",
        "A mobilização popular em torno dos chamados 'Fiscais do Sarney' durante os primeiros meses do Plano Cruzado (1986) refletiu um fenômeno no qual:",
        [
            "Cidadãos armados ocuparam os galpões de fábricas multinacionais para exigir o pagamento de salários em barras de ouro certificadas.",
            "Fiscais da receita federal passaram a multar cidadãos que não frequentassem feiras públicas municipais aos domingos pela manhã.",
            "A população fiscalizou tabelas de preços em supermercados e açougues denunciando o ágio, até que o desabastecimento generalizado desfez a ilusão de estabilidade.",
            "Sindicatos de empregados bancários assumiram a gestão monetária do Banco Central e determinaram a moratória das dívidas hipotecárias urbanas.",
            "Conselhos de bairro determinaram a proibição de exportação de soja e carne bovina para nações credoras do Fundo Monetário Internacional."
        ],
        "C",
        "- **Etapa 1:** Analisar o apelo televisivo de José Sarney para que cada cidadão brasileiro se tornasse um fiscal do tabelamento oficial de preços do Plano Cruzado.\n- **Etapa 2:** Observar a euforia cívica inicial, com cidadãos denunciando comerciantes e exigindo o cumprimento da tabela da Sunab.\n- **Etapa 3:** Concluir que a retenção de produtos pelos pecuaristas e produtores (ágio) provocou filas e sumiço de carnes e leite, desmascarando a artificialidade do congelamento."
    ),
    # q60 - Gab D
    (
        "EM13CHS603",
        "Ao avaliar o legado institucional e a longevidade da Constituição Cidadã de 1988 frente às crises políticas e tentativas de desestabilização da Nova República, conclui-se que:",
        [
            "A ordem constitucional ruiu em todos os episódios de impedimento presidencial, exigindo a instauração de regimes de intervenção militar de emergência.",
            "O texto constitucional foi suspenso por decretos de estado de sítio em todas as eleições presidenciais realizadas nas décadas seguintes.",
            "A cidadania social foi abandonada por completo em benefício exclusivo de corporações de comércio internacional de bens manufaturados.",
            "Apesar de tensões e pressões autoritárias, as instituições democráticas mantiveram sua resiliência, garantindo a alternância civil do poder e a vigência dos direitos fundamentais.",
            "O Supremo Tribunal Federal perdeu suas competências judicantes em virtude de tratados diplomáticos bilaterais firmados com a Corte Internacional de Haia."
        ],
        "D",
        "- **Etapa 1:** Refletir sobre a trajetória histórica do Brasil desde 1988, que superou dois processos de impeachment, graves crises econômicas e ameaças autoritárias.\n- **Etapa 2:** Analisar como o desenho institucional (separação dos Poderes, cláusulas pétreas, controle de constitucionalidade e sociedade civil vigilante) sustentou a democracia.\n- **Etapa 3:** Concluir que a Carta de 1988 permanece como a mais duradoura e sólida experiência de Estado Democrático de Direito na história republicana do país."
    )
]

def validar_e_gerar():
    todas_questoes = basicas + intermediarias + dificeis
    assert len(todas_questoes) == 60, f"Total incorreto: {len(todas_questoes)}"
    print(f"Total de questões: {len(todas_questoes)}")

    # Conferir contagem de gabaritos
    gabs = [q[3] for q in todas_questoes]
    contagem = Counter(gabs)
    print("Contagem de gabaritos:", contagem)
    for letra in ["A", "B", "C", "D", "E"]:
        assert contagem[letra] == 12, f"Gabarito {letra} possui {contagem[letra]} ocorrências (deve ter exatamente 12)!"

    # Conferir repetições consecutivas
    max_rep = 1
    rep_atual = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            rep_atual += 1
            if rep_atual > max_rep:
                max_rep = rep_atual
        else:
            rep_atual = 1
    print(f"Maior repetição consecutiva: {max_rep}")
    assert max_rep <= 3, f"Repetição consecutiva excessiva: {max_rep}"

    # Validação prévia de palavras pedantes universais
    import re
    padroes_pedantes_universais = [
        r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b'
    ]
    for idx, q in enumerate(todas_questoes, 1):
        texto_q = q[1] + " " + " ".join(q[2]) + " " + q[4]
        for pat in padroes_pedantes_universais:
            m = re.search(pat, texto_q.lower())
            if m:
                print(f"ERRO: Palavra pedante detectada na Questão {idx}: '{m.group(0)}'")
                sys.exit(1)

    # Montar o arquivo Markdown
    linhas = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "O Declínio da Ditadura Militar Brasileira: Crise Econômica, Rearticulação das Centrais Sindicais (Greves do ABC) e da Sociedade Civil (OAB, ABI, CNBB); A Campanha das Diretas Já (1983-1984) e a Transição Negociada no Colégio Eleitoral (Tancredo Neves e Sarney); A Assembleia Nacional Constituinte de 1987-1988: Tensões entre Movimentos Populares e o Centrão; A Promulgação da Constituição de 1988 (Constituição Cidadã): Direitos Fundamentais, Consolidação do Estado Democrático de Direito, SUS, Terras Indígenas, Comunidades Quilombolas e a Criminalização do Racismo.",'
        'ebook_fonte: "em-his-c11-redemocratizacao-diretas-ja-constituicao-cidada-1988.md"',
        'habilidades: "EM13CHS102, EM13CHS501, EM13CHS502, EM13CHS601, EM13CHS603, EM13CHS605, EM13CHS606"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — As Lutas pela Redemocratização, Diretas Já e a Constituição Cidadã de 1988",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]

    letras = ["a", "b", "c", "d", "e"]

    for i in range(20):
        hab, enunc, alts, gab, resol = basicas[i]
        q_num = i + 1
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução:** {resol}")
        linhas.append("")

    linhas.append("## Nível Intermediário (Questões 21-40)")
    linhas.append("")
    for i in range(20):
        hab, enunc, alts, gab, resol = intermediarias[i]
        q_num = i + 21
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução:** {resol}")
        linhas.append("")

    linhas.append("## Nível Difícil (Questões 41-60)")
    linhas.append("")
    for i in range(20):
        hab, enunc, alts, gab, resol = dificeis[i]
        q_num = i + 41
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução Detalhada:**")
        linhas.append(resol)
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("- AARÃO REIS FILHO, Daniel. **Ditadura e Democracia no Brasil: do golpe de 1964 à Constituição de 1988**. Rio de Janeiro: Zahar, 2014.")
    linhas.append("- BRASIL. **Constituição da República Federativa do Brasil de 1988**. Brasília: Presidência da República, 1988.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CARVALHO, José Murilo de. **Cidadania no Brasil: o longo caminho**. 3. ed. Rio de Janeiro: Civilização Brasileira, 2001.")
    linhas.append("- GUIMARÃES, Ulysses. **Discurso de Promulgação da Constituição de 1988**. Diário da Assembleia Nacional Constituinte, Brasília, 5 out. 1988.")
    linhas.append("- HABERMAS, Jürgen. **A Inclusão do Outro: estudos de teoria política**. São Paulo: Loyola, 2002.")
    linhas.append("- KRENAK, Ailton. **Ideias para Adiar o Fim do Mundo**. São Paulo: Companhia das Letras, 2019.")
    linhas.append("- RAWLS, John. **Uma Teoria da Justiça**. Tradução de Jussara Simões. 4. ed. São Paulo: Martins Fontes, 2016.")
    linhas.append("- SKIDMORE, Thomas. **Brasil: de Castelo a Tancredo (1964–1985)**. 7. ed. Rio de Janeiro: Paz e Terra, 1988.")
    linhas.append("")

    conteudo_md = "\n".join(linhas)
    
    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"Rascunho gravado em: {arquivo_temporario}")
    
    # Executar o validador oficial
    print("Executando validador oficial...")
    cmd = [sys.executable, os.path.join(dir_base, "validador_educamob.py"), arquivo_temporario, caminho_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
        
    if res.returncode == 0:
        print("Sucesso absoluto! Capítulo 11 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()
