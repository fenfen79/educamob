# -*- coding: utf-8 -*-
"""
Script de construção e validação da lista de exercícios de Sociologia EM - Capítulo 06:
Dominação, Burocracia e o Estado Moderno em Weber
"""
import os
import subprocess
from collections import Counter

# Matriz de rotação perfeitamente balanceada (12 de cada: A, B, C, D, E; streak máximo = 1)
TARGET_KEYS = [
    'A','B','C','D','E',
    'B','C','D','E','A',
    'C','D','E','A','B',
    'D','E','A','B','C',
    'E','A','B','C','D',
    'A','C','E','B','D',
    'B','D','A','C','E',
    'C','E','B','D','A',
    'D','A','C','E','B',
    'E','B','D','A','C',
    'A','D','B','E','C',
    'B','E','C','A','D'
]

assert len(TARGET_KEYS) == 60
assert Counter(TARGET_KEYS) == Counter({'A': 12, 'B': 12, 'C': 12, 'D': 12, 'E': 12})

# Definição dos dados das 60 questões
# Cada questão: (num, nivel, hab, tax, enunciado, correta, d1, d2, d3, d4, comando_resumo, justificativa)
raw_questions = [
    # --- BÁSICAS (1 a 20) ---
    (1, "basico", "EM13CHS101", "Compreensão",
     "Na clássica conferência A Política como Vocação, o sociólogo alemão Max Weber formula a célebre definição conceitual do Estado Moderno. De acordo com essa perspectiva sociológica, o Estado Moderno caracteriza-se essencialmente como uma comunidade humana que, dentro de determinado território, reivindica com êxito:",
     "O monopólio do uso legítimo da força física como meio específico de dominação política.",
     "A posse comunitária de todas as terras e fábricas sem distinção de classes sociais.",
     "A imposição dogmática de uma única doutrina religiosa sagrada para todos os cidadãos.",
     "A extinção definitiva de qualquer forma de administração pública profissional e estável.",
     "A descentralização das forças armadas em milícias voluntárias locais independentes.",
     "A questão aborda a definição sociológica de Estado Moderno formulada por Max Weber na conferência A Política como Vocação.",
     "Para Weber, o Estado Moderno não se define pelos fins que pretende atingir, mas pelo meio específico que monopoliza com exclusividade: o uso legítimo da coação e da violência física dentro de um território delimitado."),

    (2, "basico", "EM13CHS101", "Compreensão",
     "Na teoria weberiana, os conceitos de poder (Macht) e dominação (Herrschaft) possuem distinções metodológicas fundamentais. Enquanto o poder consiste na probabilidade de impor a própria vontade em uma relação social mesmo contra resistências, a dominação caracteriza-se como:",
     "A probabilidade de encontrar obediência a um mandato determinado entre pessoas indicáveis, mediante a crença na legitimidade da autoridade.",
     "A aplicação exclusiva da violência armada contínua sem que os governados aceitem qualquer justificativa moral para o comando.",
     "A capacidade biológica inata de liderar grupos humanos que se transmite de modo hereditário entre famílias aristocráticas.",
     "A extinção de toda e qualquer hierarquia social em favor da igualdade anárquica absoluta entre todos os indivíduos.",
     "A submissão forçada resultante unicamente da superioridade econômica de quem detém o controle dos meios materiais de produção.",
     "O enunciado solicita a diferenciação weberiana entre o conceito genérico de poder e o conceito específico de dominação.",
     "A dominação exige a probabilidade de que comandos encontrem adesão voluntária pautada na crença na legitimidade de quem exerce a chefia."),

    (3, "basico", "EM13CHS101", "Identificação",
     "Max Weber desenvolveu uma célebre tipologia sociológica dos tipos puros de dominação legítima. Quando a autoridade fundamenta-se na crença cotidiana na santidade de tradições em vigor desde tempos imemoriais e na legitimidade daqueles indicados pelo costume para exercer a autoridade, estamos diante da:",
     "Dominação tradicional, observada historicamente em sociedades patriarcais, ordens feudais e monarquias hereditárias.",
     "Dominação carismática, pautada em dons excepcionais e poderes extraordinários atribuídos a guerreiros ou profetas.",
     "Dominação racional-legal, alicerçada em normas estatutárias escritas e na obediência a leis aprovadas de modo formal.",
     "Dominação anômica, gerada pelo colapso de todas as referências morais e pela desorganização da ordem pública.",
     "Dominação tecno-digital, baseada no controle de bancos de dados virtuais por empresas transnacionais de telecomunicações.",
     "A questão exige a identificação do tipo puro de dominação legítima baseado na força dos costumes sagrados ancestrais.",
     "A dominação tradicional ancora sua legitimidade no respeito ao costume herdado do passado, onde o senhor governa sob a fidelidade pessoal dos seus subordinados."),

    (4, "basico", "EM13CHS101", "Identificação",
     "Considere a seguinte descrição conceitual: 'Autoridade apoiada na devoção afetiva e extraordinária a uma pessoa vista como dotada de heroísmo, santidade ou exemplaridade moral insuperável'. Esse modelo teórico formulado por Max Weber corresponde à:",
     "Dominação carismática, cuja validade depende do reconhecimento contínuo dos seguidores quanto aos atributos do líder.",
     "Dominação burocrática, em que o funcionário exerce atribuições formais conforme manuais regulamentares da repartição.",
     "Dominação legal impessoal, fundamentada na constituição escrita e na separação de poderes legislativo e judiciário.",
     "Dominação estamental patrimonial, onde cargos e terras públicas são doados aos filhos da nobreza de sangue.",
     "Dominação coercitiva mecânica, em que o castigo físico imediato é a única motivação de conduta dos subordinados.",
     "O enunciado descreve a autoridade carismática em Weber.",
     "A dominação carismática repousa sobre a atração pessoal e a crença em faculdades extraordinárias de um indivíduo específico, configurando uma relação de adesão emocional e devotamento."),

    (5, "basico", "EM13CHS101", "Compreensão",
     "No Estado moderno contemporâneo, a forma de dominação legítima que se tornou amplamente predominante nas democracias constitucionais e nas administrações públicas e empresariais é a dominação racional-legal. Esse tipo de dominação fundamenta-se primordialmente na:",
     "Crença na legalidade de ordens formalmente instituídas e no direito de mando atribuído a ocupantes de cargos designados por regras legais.",
     "Lealdade incondicional a dinastias de sangue cujos antepassados receberam mandatos concedidos por profetas religiosos.",
     "Fidelidade emocional irrestrita a líderes revolucionários que revogam normas jurídicas conforme sua própria vontade subjetiva.",
     "Subordinação das estruturas administrativas a assembleias populares anônimas sem cargos definidos nem rotinas escritas.",
     "Submissão permanente aos costumes dos anciãos de tribos primitivas que rejeitam códigos de processo formalizados.",
     "A questão trata do fundamento de validade da dominação racional-legal em Max Weber.",
     "A dominação legal pauta-se no respeito às leis e aos regulamentos impessoais aprovados conforme o rito processual vigente, em que a obediência não é devida à pessoa, mas ao preceito legal e à função."),

    (6, "basico", "EM13CHS102", "Identificação",
     "A burocracia moderna foi amplamente analisada por Max Weber como a mais eficiente e técnica forma de organização administrativa racional. Entre as características constitutivas centrais do tipo ideal da burocracia racional-legal, destaca-se:",
     "A atuação impessoal dos funcionários, regida por normas formais escritas e distribuída em uma clara hierarquia de cargos.",
     "A hereditariedade obrigatória na transmissão de funções públicas de pais para filhos em todos os ministérios.",
     "A indistinção completa entre as despesas da vida pessoal do governante e o orçamento da receita tributária pública.",
     "A inexistência de registros arquivados por escrito, de modo a garantir agilidade oral nas decisões cotidianas.",
     "O preenchimento de cargos técnicos com base no parentesco familiar e na troca de favores de compadrio pessoal.",
     "Identificar as características formais que constituem o tipo ideal de burocracia racional-legal em Weber.",
     "A burocracia weberiana caracteriza-se pela impessoalidade, divisão de competências fixada em leis escritas e subordinação hierárquica entre chefias e subordinados."),

    (7, "basico", "EM13CHS102", "Compreensão",
     "Um dos princípios fundamentais da burocracia moderna analisados por Max Weber consiste na rigorosa separação entre o patrimônio público e o patrimônio privado. Essa regra administrativa estabelece que:",
     "Os recursos materiais, instalações e receitas do Estado pertencem à instituição pública e não podem ser apropriados pelo funcionário ou governante.",
     "Os servidores públicos têm o direito adquirido de transferir equipamentos estatais para a herança de suas famílias.",
     "O chefe de Estado pode dispor do tesouro nacional como se fosse um fundo particular de suas finanças domésticas.",
     "As receitas arrecadadas por tributos devem ser mantidas em cofres secretos nas residências particulares dos juízes.",
     "Toda propriedade privada dos cidadãos comuns deve ser imediatamente convertida em patrimônio pessoal dos ministros.",
     "Compreender a separação institucional entre a esfera pública do ofício e a esfera privada do funcionário em Weber.",
     "O rompimento com o patrimonialismo feudal exige que o servidor burocrático exerça seu cargo sem transformar o dinheiro ou bens públicos em patrimônio privado."),

    (8, "basico", "EM13CHS102", "Identificação",
     "De acordo com a teoria sociológica da administração burocrática de Max Weber, o recrutamento de pessoal técnico para compor o corpo administrativo moderno deve ser pautado em:",
     "Qualificação técnica profissional devidamente comprovada mediante exames, provas formais ou cursos especializados de formação.",
     "Demonstrações públicas de devoção religiosa e orações realizadas diante de monumentos sagrados da capital.",
     "Comprovação de linhagem nobre ancestral ligada aos cavaleiros fundadores das antigas monarquias continentais.",
     "Disponibilidade financeira pessoal para pagar um preço fixado em leilão aberto pelo título vitalício da vaga.",
     "Pacto de fidelidade pessoal e juramento de vassalagem prestado ao monarca absolutista reinante.",
     "Identificar os critérios weberianos de ingresso e promoção no quadro burocrático racional.",
     "Na burocracia racional-legal, o funcionário ingressa por mérito técnico demonstrado em concursos ou exames formais, recebendo salário fixo e plano de carreira."),

    (9, "basico", "EM13CHS101", "Compreensão",
     "O fenômeno que Max Weber denominou 'rotinização do carisma' designa o processo social por meio do qual:",
     "A autoridade extraordinária e passageira de um líder carismático se estabiliza e se transforma em instituições tradicionais ou burocráticas duradouras.",
     "A ordem jurídica constitucional entra em decadência súbita com a ascensão incontrolada da anarquia popular.",
     "As leis escritas perdem qualquer valor prático devido ao surgimento de profetas armados em todas as cidades.",
     "A burocracia estatal é extinta por decretos revolucionários que proíbem o funcionamento de órgãos públicos.",
     "O comércio internacional de mercadorias é proibido pelas guildas de artesãos locais para manter o costume medieval.",
     "Compreender a dinâmica de rotinização do carisma analisada na obra de Max Weber.",
     "Como o carisma genuíno é passageiro e ligado à pessoa extraordinária, a continuidade do movimento exige que sua mensagem se converta em dogmas tradicionais ou regras burocráticas."),

    (10, "basico", "EM13CHS101", "Compreensão",
     "Para a Sociologia Compreensiva de Max Weber, a estabilidade das ordens de dominação não se apoia unicamente na ameaça de coação física, mas depende de modo crucial da legitimidade. Isso significa que:",
     "Os indivíduos obedecem em virtude de uma crença interna na validade e na justiça do mandato exercido pela autoridade.",
     "Os governantes necessitam manter vigilantes armados apontando fuzis para cada morador a fim de que os impostos sejam pagos.",
     "A sociedade humana se baseia exclusivamente no instinto biológico de preservação que obriga os fracos a temerem os fortes.",
     "A legalidade e a moralidade deixam de ter importância diante do controle exclusivo dos canais de televisão aberta.",
     "Todos os mandatos de governo devem ser cancelados semanalmente para garantir que não haja concentração de funções.",
     "Analisar o conceito weberiano de legitimidade como adesão voluntária e compartilhada à ordem social.",
     "A legitimidade é o pilar que diferencia a dominação da violência nua: ela decorre da crença subjetiva dos governados na obrigatoriedade do dever de obedecer."),

    (11, "basico", "EM13CHS101", "Compreensão",
     "Ao definir o Estado Moderno pelo 'monopólio do uso legítimo da força física', Max Weber enfatiza que a violência física:",
     "Não é o único meio nem o objetivo permanente do Estado, mas sim o seu recurso último e meio específico que o distingue de outras organizações.",
     "Deve ser exercida cotidianamente de maneira irrestrita contra qualquer cidadão, independentemente de haver infração legal.",
     "Constitui a única atividade desempenhada pelos órgãos da administração pública contemporânea nos centros urbanos.",
     "Pode ser compartilhada sem restrições com corporações mercantis privadas para a cobrança arbitrária de taxas em bairros.",
     "Foi completamente banida das sociedades civilizadas contemporâneas com o advento das convenções de paz mundiais.",
     "Explicar por que a coação física é o meio específico definidor do Estado para Max Weber.",
     "O Estado realiza inúmeras tarefas benéficas, mas o que o define sociologicamente diante de clubes ou igrejas é que somente ele pode sancionar ou autorizar a coação física dentro de seu território."),

    (12, "basico", "EM13CHS101", "Identificação",
     "Na formulação weberiana do Estado Moderno, a dimensão territorial é essencial. Isso decorre do fato de que a reivindicação do monopólio da violência legítima:",
     "Aplica-se com exclusividade sobre os limites geográficos bem delimitados que constituem as fronteiras soberanas do país.",
     "Pode ser estendida de maneira automática sobre qualquer outro país do planeta sem a necessidade de acordos internacionais.",
     "Dispensa a existência de mapas ou fronteiras físicas, aplicando-se unicamente a identidades virtuais nas redes digitais.",
     "Funciona sem jurisdição espacial, incidindo apenas sobre membros de uma mesma irmandade religiosa espalhados pelo mundo.",
     "Pode ser transferida temporariamente a empresas mineradoras mediante contrato de concessão privada.",
     "Identificar o papel do território no conceito sociológico de Estado soberano em Weber.",
     "A soberania do Estado Moderno expressa-se na jurisdição espacial incontestável sobre a qual suas leis e aparatos de segurança operam."),

    (13, "basico", "EM13CHS102", "Compreensão",
     "No modelo racional de burocracia traçado por Max Weber, o funcionário público atua pautado pelo dever de ofício e pela impessoalidade. Esse traço manifesta-se no cotidiano administrativo quando o agente:",
     "Aplica as normas de modo uniforme a todos os casos idênticos, sem favoritismos de amizade pessoal nem hostilidade motivada por rancores.",
     "Decide processos administrativos priorizando os interesses de seus parentes mais próximos e amigos de infância.",
     "Rasga petições formais para agir conforme sua intuição emocional instantânea diante de cada indivíduo atendido.",
     "Exige pagamentos em dinheiro por fora para acelerar pareceres técnicos que deveriam ser gratuitos segundo a lei.",
     "Subordina o cumprimento da legislação às orientações do líder espiritual de sua própria confissão religiosa pessoal.",
     "Compreender a impessoalidade burocrática descrita por Weber.",
     "A impessoalidade significa que o funcionário age sem ódio e sem paixão, tratando situações iguais com regras iguais, independentemente das identidades individuais dos requerentes."),

    (14, "basico", "EM13CHS102", "Compreensão",
     "Max Weber alertava para o risco de tecnocracia presente no avanço desmedido da racionalidade burocrática. Esse fenômeno ocorre quando:",
     "Decisões políticas cruciais, que exigem escolhas éticas de valor, são reduzidas a questões puramente técnicas tratadas como neutras por especialistas.",
     "Os cientistas e engenheiros são proibidos pelo parlamento de ocupar qualquer cargo no serviço público nacional.",
     "A população passa a recusar o uso de computadores e internet em protesto contra a automação de escritórios.",
     "O presidente da república extingue os ministérios para governar apenas com líderes religiosos locais em praça pública.",
     "As leis e regulamentos são substituídos pelo bom senso de agricultores tradicionais sem consulta a normas vigentes.",
     "Analisar o conceito de tecnocracia e a tensão entre política valorativa e gestão técnica.",
     "A tecnocracia despolitiza a sociedade ao tratar opções políticas e prioridades orçamentárias como se fossem imperativos técnicos indiscutíveis decididos por gabinetes fechados."),

    (15, "basico", "EM13CHS101", "Compreensão",
     "A dominação carismática é considerada por Max Weber a mais revolucionária e ao mesmo tempo a mais frágil e instável das três formas de autoridade legítima, sobretudo porque:",
     "Depende da comprovação contínua dos dons do líder perante seus seguidores; se esses sinais de sucesso falharem, a autoridade se dissolve.",
     "Exige a aprovação unânime de uma constituinte reunida em plenário antes que qualquer ordem de comando seja emitida.",
     "Necessita de milhares de manuais de procedimentos arquivados em cartórios para que as pessoas compreendam o que fazer.",
     "Só consegue existir no interior de mosteiros medievais isolados da vida pública e das cidades populosas.",
     "Ocupa cargos mediante concurso público com estabilidade e progressão funcional automática por tempo de serviço.",
     "Compreender os motivos da instabilidade inerente à liderança carismática em Weber.",
     "Como o carisma repousa na percepção subjetiva de poderes extraordinários, derrotas políticas, perdas militares ou frustrações econômicas destroem a crença dos fiéis no líder."),

    (16, "basico", "EM13CHS102", "Compreensão",
     "Ao contrastar o quadro administrativo do patrimonialismo com o da burocracia moderna, Max Weber aponta que, no patrimonialismo clássico:",
     "Os servidores são dependentes pessoais ou servos domésticos do senhor, dependendo de seus favores e caprichos cotidianos.",
     "A contratação depende de provas objetivas de concurso público com notas auditadas por comissões externas neutras.",
     "O plano de cargos prevê remuneração idêntica fixada em tabelas salariais transparentes abertas para consulta popular.",
     "As decisões tomadas pelos fiscais são sempre fundamentadas em leis gerais aprovadas por deputados eleitos pelo voto.",
     "O soberano não pode demitir nenhum empregado sem prévio processo disciplinar com ampla oportunidade de defesa.",
     "Contrastar a administração patrimonialista tradicional com a burocracia moderna racional.",
     "No patrimonialismo, não há divisão clara entre dever público e servidão privada; o funcionário é um favorito pessoal do soberano, submetido ao seu arbítrio individual."),

    (17, "basico", "EM13CHS102", "Compreensão",
     "O princípio burocrático da competência delimitada, formulado por Max Weber, determina que na administração racional-legal moderna:",
     "Cada setor e servidor possui atribuições formais estabelecidas em regulamentos, não podendo atuar fora de sua esfera de autoridade designada.",
     "Qualquer servidor da repartição pode emitir sentenças judiciais criminais conforme sua vontade pessoal diária.",
     "O chefe do departamento tem o poder de ordenar que os motoristas da frota oficial executem serviços domésticos em sua residência privada.",
     "Os funcionários trocam de função a cada hora por meio de sorteio aberto realizado no saguão de atendimento ao público.",
     "As normas de trânsito e saúde pública podem ser alteradas verbalmente por qualquer cidadão que esteja na fila da repartição.",
     "Compreender o princípio de competências fixas e delimitadas na burocracia racional.",
     "Cada cargo e órgão tem atribuições claras fixadas em estatutos; agir fora dessa competência configura desvio de função na administração pública."),

    (18, "basico", "EM13CHS101", "Compreensão",
     "Na clássica conferência sobre a política moderna, Max Weber diferencia duas maneiras básicas pelas quais os indivíduos se relacionam com a política profissional: viver para a política e viver da política. Viver para a política significa:",
     "Fazer da luta política o sentido íntimo de sua vida moral e dedicar-se à defesa de uma causa com idealismo desinteressado de ganhos salariais imediatos.",
     "Obter sua renda financeira pessoal unicamente por meio de desvios ilegais de verbas de obras públicas municipais.",
     "Trabalhar como porteiro ou arquivista terceirizado em um tribunal cumprindo horário estrito de expediente.",
     "Desistir de disputar eleições para se dedicar integralmente à administração de uma rede de fazendas produtoras de café.",
     "Exercer mandato eletivo visando apenas a nomeação de parentes em cargos comissionados com altos salários.",
     "Diferenciar a vocação política idealista da busca por remuneração e sobrevivência econômica no aparelho de Estado.",
     "Quem vive para a política alimenta-se interiormente da condução de causas públicas coletivas; já quem vive da política busca nela sua fonte de sustento financeiro."),

    (19, "basico", "EM13CHS102", "Compreensão",
     "Uma das disfunções organizacionais frequentemente associadas ao modelo burocrático, conhecida como ritualismo de procedimentos, ocorre quando:",
     "O cumprimento cego e mecânico dos trâmites e formulários formais passa a ser tratado como um fim em si mesmo, prejudicando o objetivo do serviço.",
     "Os funcionários públicos realizam rituais religiosos no pátio da repartição para consagrar os novos computadores.",
     "As leis administrativas são revogadas para que os processos tramitem sem qualquer tipo de protocolo ou conferência documental.",
     "O governo decide terceirizar toda a administração de segurança pública para corporações privadas de outros países.",
     "Os cidadãos queimam certidões de nascimento em praça pública para reivindicar a volta do império absolutista.",
     "Identificar a disfunção do ritualismo na burocracia moderna.",
     "O ritualismo transforma a regra formal, que deveria ser um meio para assegurar justiça e controle, em uma rotina rígida que atrasa respostas a problemas reais."),

    (20, "basico", "EM13CHS101", "Compreensão",
     "De acordo com a teoria sociológica do Estado em Max Weber, a existência do monopólio legítimo da coação física é indispensável para:",
     "Evitar que a sociedade se pulverize em conflitos privados armados generalizados e garantir a vigência previsível da ordem jurídica coletiva.",
     "Assegurar que apenas as famílias mais ricas tenham o direito de portar armamentos pesados para proteger seus latifúndios.",
     "Garantir a censura total e a proibição definitiva de qualquer debate filosófico e científico nas universidades públicas.",
     "Impedir que novos líderes sindicais e empresariais possam se manifestar publicamente sobre assuntos tributários.",
     "Promover a guerra expansionista permanente contra todas as nações vizinhas em busca de anexações territoriais.",
     "Compreender a função sociológica da monopolização da coação pelo Estado soberano.",
     "A monopolização da violência retira das mãos privadas a capacidade de fazer justiça pelas próprias mãos, pacificando o espaço civil e permitindo a previsibilidade do direito."),

    # --- INTERMEDIÁRIAS (21 a 40) ---
    (21, "intermediario", "EM13CHS101", "Análise",
     "No Brasil contemporâneo, a expansão de grupos paramilitares armados conhecidos como milícias em diversas áreas metropolitanas envolve o controle armado de territórios e a cobrança de taxas ilegais sobre botijões de gás, internet e transporte alternativo. Sob a ótica da definição weberiana de Estado Moderno, esse fenômeno sociológico revela:",
     "Uma erosão concreta do monopólio do uso legítimo da força física em bases territoriais específicas, configurando uma fragmentação da autoridade estatal soberana.",
     "A consolidação plena da dominação racional-legal pela via do livre mercado e da livre iniciativa comunitária de segurança.",
     "Um exemplo genuíno de rotinização do carisma em que antigos guerreiros se transformam em magistrados concursados e justos.",
     "A manifestação legítima do poder tradicional em que os laços patriarcais herdados do século XIX são preservados pacificamente.",
     "O cumprimento espontâneo das normas da constituição republicana com foco no combate à criminalidade urbana organizada.",
     "A questão analisa o fenômeno das milícias urbanas à luz da teoria weberiana do Estado.",
     "As milícias desafiam o pilar definidor do Estado moderno, pois disputam e subtraem do poder público a exclusividade da coação física e da tributação sobre parcelas do território."),

    (22, "intermediario", "EM13CHS102", "Análise",
     "O artigo 37 da Constituição Federal brasileira de 1988 estabelece que a investidura em cargo ou emprego público depende de aprovação prévia em concurso público de provas ou de provas e títulos, ressalvadas as nomeações para cargos em comissão declarados em lei de livre nomeação e exoneração. A exigência do concurso público alinha-se à teoria da burocracia de Max Weber porque:",
     "Institui o mérito técnico comprovado e a impessoalidade como critérios centrais de acesso ao serviço público, combatendo o favoritismo e o nepotismo patrimonialista.",
     "Permite que o governante eleito nomeie livremente todos os seus amigos de juventude para qualquer tribunal ou repartição fazendária.",
     "Elimina a necessidade de que os servidores públicos recebam salários fixos em dinheiro oficial da república.",
     "Subordina o funcionamento dos ministérios civis à tutela armada com dispensa de registros formais por escrito.",
     "Garante que os servidores concursados possam transformar as mesas e computadores de suas repartições em bens de herança privada.",
     "Analisar o concurso público na CF/88 como concretização do modelo weberiano de burocracia racional contra práticas patrimonialistas.",
     "O concurso público rompe com a tradição patrimonialista de distribuição de cargos públicos a aliados pessoais, instituindo a igualdade de oportunidades e a qualificação técnica."),

    (23, "intermediario", "EM13CHS101", "Aplicação",
     "Um líder religioso e messiânico mobiliza milhares de devotos graças à sua oratória inflamada e à crença coletiva em seus milagres. Após sua morte repentina, os discípulos mais próximos reúnem-se para redigir estatutos, criar cargos administrativos assalariados, organizar um conselho de doutrina e regulamentar a sucessão da congregação. Esse processo histórico exemplifica com clareza o conceito weberiano de:",
     "Rotinização do carisma, mediante a qual o fervor extraordinário inicial é canalizado para estruturas institucionais permanentes de governo.",
     "Restauração do feudalismo agrário com base em laços de dependência feudal entre servos da gleba e senhores da terra.",
     "Colapso total da autoridade moral em virtude da ausência de leis sancionadas por um tribunal de direitos humanos.",
     "Degeneração patrimonialista pura, onde os discípulos são banidos e substituídos por soldados mercenários.",
     "Precarização produtiva decorrente da terceirização de postos de trabalho no capitalismo de plataformas digitais.",
     "Aplicar a teoria da rotinização do carisma a um estudo de caso sociológico sobre movimentos religiosos.",
     "Para que a mensagem e os fiéis não se dispersem após a morte do líder excepcional, o carisma passa pelo processo de rotinização, originando instituições burocráticas ou tradicionais."),

    (24, "intermediario", "EM13CHS101", "Análise",
     "Embora Karl Marx e Max Weber tenham investigado profundamente a natureza do poder nas sociedades modernas, suas teorizações sobre o Estado apresentam divergências cruciais. Ao confrontar essas duas abordagens sociológicas, é correto afirmar que:",
     "Para Marx o Estado moderno é essencialmente um instrumento de dominação de classe a serviço do capital, enquanto para Weber ele se define pelo meio específico da coação física legítima em um território.",
     "Marx concebe o Estado como uma entidade sagrada inspirada em virtudes divinas, ao passo que Weber o define como um mero clube recreativo sem armas.",
     "Para Weber o Estado moderno é um fenômeno provisório que desaparecerá com o fim das classes, enquanto Marx defende que a burocracia estatal é eterna e insubstituível.",
     "Marx afirma que a legitimidade do Estado depende da crença tradicional em reis absolutistas, enquanto Weber rejeita qualquer papel da lei na dominação moderna.",
     "Ambos concordam integralmente que o Estado deve ser privatizado e entregue a grandes corporações financeiras para atingir o equilíbrio social.",
     "Confrontar a concepção marxista instrumental de classe do Estado com a definição funcional-institucional weberiana baseada no meio de dominação.",
     "Marx focaliza o Estado como expressão política da divisão de classes antagônicas, enquanto Weber privilegia sua morfologia institucional e o monopólio da violência."),

    (25, "intermediario", "EM13CHS102", "Análise",
     "Max Weber constatou a existência de uma tensão estrutural contínua entre a burocracia estatal e os regimes democráticos representativos. Essa tensão decorre principalmente do fato de que:",
     "A burocracia apoia-se no segredo profissional e no domínio técnico de especialistas não eleitos, enquanto a democracia exige publicidade e controle pelos representantes do povo.",
     "Os governos democráticos proíbem a existência de secretarias de educação e saúde pública em suas capitais.",
     "Os burocratas são demitidos semanalmente pela população por meio de plebiscitos diretos em todas as esquinas das cidades.",
     "A democracia funciona unicamente com base na autoridade carismática de guerreiros armados sem ministérios ou leis.",
     "Os regimes republicanos rejeitam a publicação de leis no Diário Oficial para manter a legislação em sigilo absoluto.",
     "Analisar as tensões intrínsecas entre o poder burocrático tecnocrático e a soberania democrática em Weber.",
     "A burocracia tende ao insulamento e ao fechamento corporativo mediante o conhecimento técnico especializado, o que colide com a exigência democrática de prestação pública de contas."),

    (26, "intermediario", "EM13CHS101", "Aplicação",
     "Um tribunal de justiça cassa a candidatura de um governador popular sob a acusação fundamentada de infração à legislação eleitoral formal vigente. Mesmo contrariados, os apoiadores do político aceitam a decisão judicial e recolhem seus cartazes de campanha. Sob a tipologia de Max Weber, a atitude dos partidários em acatar a decisão evidencia a força da:",
     "Dominação racional-legal, alicerçada na crença compartilhada na validade dos procedimentos judiciais e das leis constitucionais.",
     "Dominação tradicional, decorrente do respeito ancestral aos anciãos da comunidade que redigiram os códigos feudais.",
     "Dominação carismática, provocada pelo fascínio que os magistrados exercem sobre a imaginação popular.",
     "Violência desmedida do Estado em violação flagrante a qualquer garantia de ordem institucional e pública.",
     "Ação social afetiva desprovida de qualquer reflexão sobre consequências jurídicas e morais para a sociedade.",
     "Aplicar a teoria da dominação racional-legal a um caso concreto de decisão judicial nas instituições modernas.",
     "O acatamento da decisão judicial fundamenta-se na legitimidade legal e processual das instituições, que se sobrepõe à vontade particular de lideranças e eleitores."),

    (27, "intermediario", "EM13CHS101", "Análise",
     "Em períodos de crise econômica aguda e desmoralização das instituições políticas representativas, é comum a ascensão de líderes políticos que prometem redimir a nação desconsiderando o rito parlamentar tradicional e reivindicando uma conexão emocional direta com as massas populares. À luz da sociologia de Max Weber, essa dinâmica política fundamenta-se na ativação da:",
     "Dominação carismática, que tende a emergir como força inovadora e mobilizadora contra a rigidez das rotinas burocráticas tradicionais ou legais.",
     "Dominação patrimonialista, que restaura os feudos agrícolas e os privilégios de nobreza da era medieval.",
     "Burocratização extrema do aparelho partidário com a extinção total de qualquer comício ou discurso em praça pública.",
     "Dominação racional estrita, pautada em pareceres técnicos impessoais elaborados por bancas internacionais de contabilidade pública.",
     "Racionalidade formal desvinculada de qualquer sentimento ou mobilização afetiva dos cidadãos comuns.",
     "Analisar a emergência do carisma em contextos de ruptura institucional e crise de representatividade.",
     "O carisma é a grande força inovadora em Weber: ele ganha força justamente quando as instituições racionais e tradicionais perdem a capacidade de inspirar entusiasmo nas massas."),

    (28, "intermediario", "EM13CHS101", "Compreensão",
     "Em muitas cidades brasileiras, empresas de segurança privada prestam serviços a condomínios e centros comerciais com profissionais uniformizados e viaturas motorizadas. A existência de empresas de segurança privada não anula a teoria do monopólio estatal da violência de Max Weber porque:",
     "A atuação da segurança privada é regulada, fiscalizada e formalmente autorizada pelo próprio Estado, que detém o direito formal exclusivo de permitir ou proibir seu exercício.",
     "As empresas de segurança privada possuem poder para declarar guerras formais contra potências estrangeiras sem consultar o governo.",
     "O Estado moderno extinguiu suas polícias oficiais e delegou integralmente a ordem pública a corporações comerciais.",
     "Os vigilantes privados têm a prerrogativa legal de emitir sentenças judiciais irrecorríveis nos tribunais de justiça.",
     "A legislação brasileira equipara os diretores de seguradoras privadas aos embaixadores da república.",
     "Compreender a relação entre a delegação e autorização de segurança privada e o monopólio soberano do Estado em Weber.",
     "O monopólio não significa que o Estado execute cada ação física sozinho, mas que somente ele tem o poder supremo de autorizar, delegar e regulamentar quem pode portar armas e aplicar força legalmente."),

    (29, "intermediario", "EM13CHS102", "Análise",
     "Um prefeito recém-empossado nomeia seu cônjuge, seus três filhos e dois sobrinhos para cargos de secretarias municipais com altos salários, desconsiderando a qualificação técnica exigida. Sob a perspectiva sociológica da burocracia racional-legal de Max Weber, essa prática (nepotismo) representa:",
     "Uma regressão patrimonialista que compromete o princípio da impessoalidade e a seleção por competência técnica no aparelho público.",
     "A consolidação plena do modelo ideal de administração moderna teorizado pelo autor na Alemanha no início do século XX.",
     "Uma prova de avanço civilizatório pautada na confiança familiar e na superação dos entraves administrativos estatais.",
     "A aplicação perfeita da rotinização do carisma em que os laços de sangue se transformam em tribunais de contas independentes.",
     "A eliminação legítima de todas as normas formais em benefício da economia de recursos financeiros do tesouro municipal.",
     "Analisar o nepotismo como desvio patrimonialista incompatível com a racionalidade burocrática impessoal.",
     "A nomeação baseada em parentesco rompe com a impessoalidade e com o recrutamento por mérito técnico, aproximando a gestão da lógica patrimonialista tradicional."),

    (30, "intermediario", "EM13CHS102", "Compreensão",
     "Max Weber utilizou a célebre metáfora da 'jaula de ferro' para expressar sua profunda preocupação humanista com os rumos da civilização ocidental moderna. Essa metáfora denunciava:",
     "O aprisionamento das liberdades humanas pela engrenagem implacável da racionalidade instrumental, da burocracia e do cálculo utilitário econômico.",
     "O confinamento físico de trabalhadores grevistas em celas de ferro no interior das carvoarias britânicas do século XVIII.",
     "A superioridade moral da vida camponesa tradicional sobre qualquer forma de pensamento reflexivo e filosófico.",
     "O desaparecimento definitivo da moeda e dos bancos privados em razão de revoluções operárias vitoriosas.",
     "A vitória da religião mágica e politeísta sobre os métodos de observação e experimentação nas universidades europeias.",
     "Interpretar a metáfora weberiana da 'jaula de ferro' da modernidade racionalizada.",
     "A jaula de ferro simboliza a prisão que a própria racionalização instrumental cria, aprisionando o ser humano em sistemas rígidos de controle, cálculo econômico e rotina burocrática sem alma."),

    (31, "intermediario", "EM13CHS101", "Compreensão",
     "Na dinâmica dos parlamentos democráticos contemporâneos, representantes eleitos debatem, disputam visões concorrentes de sociedade e aprovam leis gerais. O corpo de servidores burocráticos do Estado, por sua vez, deve:",
     "Executar essas leis de forma técnica, neutra e contínua, independentemente de concordar intimamente com a orientação partidária do governo.",
     "Recusar o cumprimento de qualquer diretriz legal emitida pelos deputados para preservar sua própria autonomia corporativa.",
     "Substituir os parlamentares na redação das emendas constitucionais sempre que houver divergências entre partidos rivais.",
     "Promover paralisações armadas periódicas com o objetivo de exigir a coroação de reis absolutistas à frente da nação.",
     "Reescrever os textos das leis aprovadas no congresso para atender às demandas de suas próprias agremiações religiosas.",
     "Compreender a divisão funcional entre liderança política eletiva e corpo administrativo burocrático na teoria do Estado moderno.",
     "Na visão de Weber, aos políticos cabe a liderança, a luta por valores e a responsabilidade pelas leis; aos burocratas cabe a execução fiel, técnica e impessoal daquelas diretrizes legais."),

    (32, "intermediario", "EM13CHS102", "Aplicação",
     "Durante uma grave emergência de saúde pública causada por uma epidemia viral, os órgãos sanitários governamentais emitem manuais detalhados, protocolos de isolamento padronizados e cronogramas unificados de vacinação para toda a população. Sob a ótica sociológica de Max Weber, a capacidade de implementar essas medidas de modo coordenado decorre:",
     "Da eficiência técnica da administração burocrática moderna, alicerçada na hierarquia funcional, na padronização de procedimentos e no saber pericial.",
     "Da interferência de líderes messiânicos que ordenam orações coletivas para afastar os vírus do ar.",
     "Da total ausência de regras formais escritas que confere liberdade plena aos médicos para agir sem fiscalização pública.",
     "Da substituição dos ministérios da saúde por milícias armadas locais que fecham as fronteiras conforme sua intuição individual.",
     "Do retorno temporário ao direito feudal em que cada senhor da terra decide sozinho se autoriza ou não o contágio entre os servos.",
     "Identificar as vantagens técnicas da organização burocrática na gestão de crises coletivas complexas.",
     "A burocracia racional-legal possui precisão, velocidade, previsibilidade e conhecimento especializado, qualidades essenciais para articular políticas públicas sanitárias em escala nacional."),

    (33, "intermediario", "EM13CHS101", "Análise",
     "O sociólogo Max Weber identificou que o avanço da racionalização e da administração burocrática produzia um efeito correlato na esfera da vida política, muitas vezes caracterizado como 'desencantamento da política'. Esse processo expressa-se quando:",
     "O debate sobre grandes projetos civilizatórios e ideais éticos coletivos é gradualmente eclipsado pela gestão contábil de rotinas e acomodação burocrática de interesses.",
     "As feitiçarias e profecias mágicas passam a decidir o resultado de todas as eleições municipais e estaduais no mundo.",
     "Os cidadãos são proibidos por lei de ler jornais e de acompanhar as contas públicas da prefeitura em que residem.",
     "O governo republicano decide fechar todos os bancos para restabelecer a troca direta de animais vivos entre os vizinhos.",
     "A política internacional deixa de possuir acordos diplomáticos e passa a ser regida por duelos armados entre cavaleiros.",
     "Analisar o impacto do desencantamento do mundo e da burocratização na redução da imaginação política.",
     "Assim como a ciência desencanta o mundo natural expurgando explicações mágicas, a burocratização da política tende a transformá-la em gestão fria de rotinas, esvaziando o entusiasmo cívico."),

    (34, "intermediario", "EM13CHS102", "Análise",
     "Em situações de desastres socioambientais urgentes, como enchentes e rompimentos de barragens, frequentemente surgem críticas de que a ajuda humanitária e a liberação de recursos financeiros atrasam devido ao excesso de carimbos, certidões e pareceres jurídicos exigidos. Essa situação reflete sociologicamente:",
     "A rigidez disfuncional da burocracia, cuja exigência por controle formal prévio pode comprometer a agilidade e a eficácia em situações excepcionais.",
     "A prova de que as regras administrativas devem ser totalmente banidas das sociedades democráticas modernas.",
     "A atuação espontânea da autoridade tradicional que prioriza a aprovação das autoridades imperiais.",
     "Um exemplo perfeito de liderança carismática operando para salvar vidas sem necessidade de qualquer recurso público material.",
     "O sucesso técnico da administração pública que conseguiu proteger todos os cidadãos sem gastar recursos dos cofres estatais.",
     "Analisar as disfunções e limitações do formalismo burocrático diante de emergências agudas.",
     "A busca pela legalidade estrita e pela blindagem jurídica documental pode gerar lentidão paralisante em cenários de catástrofe que demandam flexibilidade e rapidez."),

    (35, "intermediario", "EM13CHS101", "Análise",
     "Em um protesto de trabalhadores por reajuste salarial pacífico em uma avenida metropolitana, uma tropa policial intervém com violência física desmedida contra manifestantes desarmados. Em face da teoria do Estado em Max Weber, a distinção entre violência estatal e pura agressão armada depende da legitimidade. Essa ação policial problemática revela:",
     "O risco de degradação da força pública em violência arbitrária quando a coerção estatal perde a correspondência com a legalidade e a aceitação moral da sociedade civil.",
     "A confirmação de que o Estado tem autorização moral divina para agir com violência contra qualquer cidadão sem limite legal.",
     "O funcionamento harmonioso da solidariedade orgânica em que o aparelho de repressão atua como o coração da cidade moderna.",
     "A extinção definitiva do tipo de dominação racional-legal e o retorno imediato à ordem tribal caçadora e coletora.",
     "O cumprimento estrito do princípio da impessoalidade burocrática em que a força física é aplicada com neutralidade exemplar.",
     "Avaliar a tênue fronteira entre a força legítima do Estado de Direito e a violência abusiva ilegal.",
     "A coação estatal só é dominação legítima se estiver respaldada pelo ordenamento jurídico e pelo consentimento civil; quando excede as leis, torna-se violência bruta desprovida de legitimidade."),

    (36, "intermediario", "EM13CHS102", "Compreensão",
     "Um elemento definidor da gestão burocrática moderna apontado por Max Weber é a centralidade do arquivo documental, isto é, a conservação escrita de todos os atos, processos e decisões da repartição. A função primordial do arquivo burocrático consiste em:",
     "Garantir a memória institucional, a continuidade das políticas públicas e a possibilidade de fiscalização impessoal independentemente da mudança de funcionários.",
     "Ocupar depósitos escuros nas repartições públicas para evitar que os cidadãos tenham qualquer acesso às contas governamentais.",
     "Substituir todos os livros escolares de história das bibliotecas nacionais por relatórios fiscais confidenciais de impostos.",
     "Permitir que os diretores dos órgãos públicos vendam documentos oficiais sigilosos em leilões particulares na internet.",
     "Criar obstáculos para que o Poder Legislativo não consiga auditar os gastos do Poder Executivo em tempo de paz.",
     "Compreender a relevância material e jurídica dos registros escritos e do arquivo burocrático na administração racional.",
     "O princípio dos atos escritos e arquivados garante transparência, estabilidade das decisões, segurança jurídica e impessoalidade na administração do Estado."),

    (37, "intermediario", "EM13CHS101", "Análise",
     "Na clássica conferência A Política como Vocação, Max Weber estabelece a oposição entre a 'ética da convicção' e a 'ética da responsabilidade'. O governante que pauta sua ação pela ética da responsabilidade caracteriza-se por:",
     "Ponderar antecipadamente as consequências previsíveis de suas decisões práticas, assumindo o dever moral de responder pelos resultados diante da coletividade.",
     "Seguir preceitos dogmáticos cegamente, desconsiderando se sua decisão causará a falência econômica ou o sofrimento de milhares de governados.",
     "Agir unicamente conforme os sentimentos momentâneos de vaidade pessoal sem consultar os dados da realidade social.",
     "Renunciar imediatamente ao poder para não ter que enfrentar dilemas difíceis inerentes à gestão dos conflitos sociais.",
     "Acreditar que a intenção pura no íntimo basta para justificar a ruína de cidades inteiras e o colapso dos serviços públicos.",
     "Diferenciar a ética da convicção da ética da responsabilidade no exercício da política estatal em Weber.",
     "A ética da responsabilidade exige que o líder político avalie os meios e as consequências reais de suas ações, assumindo o peso dos impactos coletivos em vez de se escudar na pureza de suas intenções."),

    (38, "intermediario", "EM13CHS102", "Análise",
     "O processo contemporâneo de digitalização e automação de serviços públicos (governo digital e portais eletrônicos) aprofunda a racionalização burocrática prevista por Weber. Contudo, sociólogos alertam que essa modernização técnica pode gerar problemas sociais quando:",
     "Cidadãos em vulnerabilidade socioeconômica e sem acesso à internet encontram barreiras graves para usufruir de direitos sociais fundamentais.",
     "Os servidores públicos recusam salários em moeda corrente para receber pagamentos em barras de ferro artesanal.",
     "A internet faz com que os tribunais passem a ser dirigidos por autoridades religiosas tradicionais de comunidades isoladas.",
     "As leis constitucionais deixam de ser publicadas em texto e passam a ser cantadas em verso por repentistas itinerantes.",
     "O governo proíbe totalmente que qualquer morador das cidades utilize aparelhos de comunicação para falar com seus parentes.",
     "Analisar criticamente o avanço da burocracia digital e as novas formas de exclusão social decorrentes da assimetria tecnológica.",
     "A racionalização algorítmica e a virtualização reduzem custos, mas ao eliminar o atendimento humano criam barreiras de acesso para populações excluídas digitalmente."),

    (39, "intermediario", "EM13CHS101", "Compreensão",
     "A sociologia de Max Weber diferencia com rigor a autoridade legítima carismática da pura tirania autoritária que se sustenta apenas pelo medo das armas. A diferença reside essencialmente no fato de que o líder carismático autêntico:",
     "Conta com a adesão emocional e a crença devota e espontânea de seus seguidores em suas qualidades extraordinárias de conduta.",
     "Depende exclusivamente de tanques blindados para ameaçar de morte os manifestantes pacíficos nas praças públicas.",
     "Assume o cargo por ter vencido um concurso público de títulos com a maior nota em matemática financeira aplicada.",
     "Governa de modo oculto sem que nenhum cidadão conheça seu nome ou tenha ouvido o som de sua voz em pronunciamentos.",
     "Obedece rigorosamente às recomendações de tratados internacionais de desarmamento aprovados por comissões externas.",
     "Diferenciar dominação carismática (baseada na crença subjetiva compartilhada) do poder coercitivo autoritário imposto puramente pela força armada.",
     "A dominação carismática requer que os dominados creiam sinceramente no caráter extraordinário do líder; o mero terror coercitivo não constitui carisma na tipologia weberiana."),

    (40, "intermediario", "EM13CHS101", "Compreensão",
     "A formação dos exércitos nacionais permanentes e assalariados, subordinados diretamente a um comando central de governo, foi um passo indispensável para a consolidação do Estado Moderno europeu porque:",
     "Desarmou os senhores feudais e milícias privadas locais, concentrando os meios materiais de combate sob controle exclusivo do poder público estatal.",
     "Permitiu que cada família de camponeses adquirisse canhões pesados para defender suas próprias plantações de trigo.",
     "Restabeleceu o sistema medieval em que tropas de mercenários estrangeiros decidiam livremente quais cidades pretendiam saquear.",
     "Eliminou a necessidade de impostos públicos em decorrência da generosidade espontânea dos oficiais superiores de cavalaria.",
     "Tornou as fronteiras nacionais totalmente abertas e desguarnecidas sem qualquer fiscalização alfandegária governamental.",
     "Compreender a expropriação dos meios privados de guerra como elemento estruturante da soberania estatal moderna em Weber.",
     "O Estado Moderno triunfou ao expropriar os senhores da nobreza de seus exércitos particulares, unificando as forças armadas sob comando centralizado e profissional."),

    # --- DIFÍCEIS (41 a 60) ---
    (41, "dificil", "EM13CHS101", "Análise",
     "Leia atentamente o fragmento de Economia e Sociedade, de Max Weber: 'Por Estado deve-se entender uma empresa de domínio com caráter de instituição quando e na medida em que seu quadro administrativo mantém com êxito a pretensão ao monopólio legítimo da coação física para a manutenção da ordem vigente.' Com base na formulação conceitual do autor, a expressão empresa de domínio com caráter de instituição evidencia que o Estado Moderno:",
     "Opera de modo continuado, racional e impessoal por meio de regras formais prévias que vinculam governantes e governados, distinguindo-se de associações transitórias baseadas na vontade contingente de indivíduos singulares.",
     "Funciona como uma sociedade comercial anônima de capitais privados cujo único propósito societário é a distribuição de lucros aos acionistas do mercado financeiro.",
     "Assemelha-se a uma guilda medieval de mestres artesãos em que o segredo das regras técnicas é passado confidencialmente apenas a aprendizes de confiança familiar.",
     "Organiza-se como um acampamento militar nômade que muda de território e de normas jurídicas sempre que ocorrem secas ou mudanças climáticas no continente.",
     "Fundamenta-se na primazia da intuição moral espontânea do príncipe que governa sem a necessidade de quadro de servidores assalariados ou registros contábeis.",
     "A questão exige a análise minuciosa da definição sociológica avançada de Estado como empresa institucional de domínio em Weber.",
     "Para Weber, a empresa estatal caracteriza-se pela ação orientada continuamente para determinados fins por meio de regulamentos estatutários objetivos, impessoais e com quadro administrativo estável."),

    (42, "dificil", "EM13CHS101", "Avaliação",
     "Em A Política como Vocação, Max Weber formula uma advertência lúcida aos cidadãos que desejam ingressar na vida pública: 'Quem busca a salvação de sua alma e a dos outros não deve fazê-lo pelos caminhos da política, cujas tarefas, por sua própria natureza, são inteiramente distintas e só podem ser resolvidas mediante o uso da força.' Ao estabelecer a polaridade entre a ética da convicção e a ética da responsabilidade, Weber argumenta que o político vocacionado:",
     "Não pode ignorar o fato de que a política opera com o meio perigoso da coação física, devendo assumir pessoalmente a responsabilidade pelos efeitos trágicos colaterais de suas decisões práticas na história.",
     "Deve adotar uma postura religiosa ingênua, recusando terminantemente assinar decretos que gerem descontentamento em qualquer segmento da comunidade.",
     "Tem o dever de impor dogmas de salvação espiritual pela força para purificar a alma dos cidadãos que discordam do governo.",
     "Precisa delegar todas as decisões de comando a computadores e sistemas digitais para livrar-se do peso da consciência moral.",
     "Deve abandonar completamente qualquer preocupação ética, agindo com crueldade contínua para manter seu patrimônio bancário seguro.",
     "Analisar o dilema entre pureza de princípios e responsabilidade com as consequências concretas em Weber.",
     "Weber alerta que na política os meios específicos envolvem a coação e o poder; o político autêntico sabe disso e assume a responsabilidade moral pelas consequências mundanas de suas ações."),

    (43, "dificil", "EM13CHS102", "Análise",
     "Considere a reflexão de Max Weber no encerramento de A Ética Protestante e o Espírito do Capitalismo: 'O puritano queria ser um homem profissional; nós temos de sê-lo. [...] Ninguém sabe ainda quem viverá nessa jaula no futuro e se, no final desse tremendo desenvolvimento, surgirão profetas inteiramente novos ou um poderoso renascimento de antigos pensamentos e ideais, ou se — nenhuma dessas coisas — teremos uma petrificação mecânica embriagada com uma espécie de autoimportância espasmódica. Nesse caso, para os últimos homens dessa evolução cultural, o dito poderia tornar-se verdade: Especialistas sem espírito, sensualistas sem coração; esse nada imagina ter atingido um nível da humanidade jamais alcançado antes.' A crítica sociológica de Weber sintetizada nessa passagem expressa:",
     "O temor diante do avanço dominante da racionalidade instrumental, que aprisiona o indivíduo em um sistema de controle técnico e produtivismo material sem finalidade ética substantiva.",
     "A celebração entusiástica da vitória definitiva do capitalismo moderno e da burocracia sobre qualquer forma de reflexão filosófica anterior.",
     "A convicção científica de que o desenvolvimento econômico levará de modo inevitável à igualdade social plena de toda a humanidade.",
     "A defesa do retorno imediato à ordem tribal do passado com a destruição de máquinas industriais e o abandono das cidades populosas.",
     "A constatação de que a burocracia governamental extinguiu com sucesso todas as formas de desigualdade de renda e conflitos de classe na Europa.",
     "Interpretar a famosa reflexão de Weber sobre os 'especialistas sem espírito' e a jaula de ferro da racionalidade contemporânea.",
     "Weber antevê uma sociedade hiper-racionalizada, técnica e burocratizada, onde os indivíduos tornam-se peças de uma imensa engrenagem, desprovidos de paixão cívica substantiva e sentido humano."),

    (44, "dificil", "EM13CHS102", "Análise",
     "O sociólogo alemão Robert Michels formulou em sua célebre obra Sociologia dos Partidos Políticos (1911) a denominada 'Lei de Ferro da Oligarquia'. Ao dialogar diretamente com a teoria weberiana da burocracia, a tese central de Michels sustenta que:",
     "Toda grande organização coletiva, mesmo aquela dotada de ideologia democrática ou popular, tende a se burocratizar e a cair sob o controle dirigente de uma oligarquia conservadora interessada na manutenção de seus próprios cargos.",
     "As massas populares operárias exercem o controle soberano e transparente sobre todos os congressos partidários graças à facilidade de comunicação nas assembleias sindicais.",
     "A administração burocrática é completamente imune à corrupção e à formação de grupos corporativos de interesse no interior de seus departamentos.",
     "Os partidos políticos modernos dispensam o uso de funcionários profissionais e fundos financeiros por se manterem exclusivamente pelo entusiasmo semanal de seus filiados.",
     "A democracia representativa consolida-se de modo perfeito e sem contradições quando os partidos extinguem suas diretorias e conselhos deliberativos permanentes.",
     "Analisar o diálogo entre a burocracia em Weber e a 'Lei de Ferro da Oligarquia' de Robert Michels.",
     "Michels aprofunda a advertência weberiana: a especialização burocrática cria uma camada de dirigentes que passam a defender seus cargos acima das metas originárias do partido."),

    (45, "dificil", "EM13CHS101", "Análise",
     "Estudos sociológicos contemporâneos sobre a dinâmica urbana em periferias de metrópoles identificam a emergência de territórios onde grupos armados ilegais impõem regras cotidianas de conduta, toque de recolher e cobrança de tributos paralelos. Sob a perspectiva da sociologia política de Max Weber, a consolidação desses territórios indica:",
     "Uma crise de eficácia do Estado Moderno, cuja reivindicação formal ao monopólio da violência legítima sofre contestações reais de forças fáticas que exercem dominação coercitiva ilegal.",
     "A confirmação indiscutível da supremacia do direito administrativo federal, visto que tais facções cumprem as diretrizes do Código Civil brasileiro.",
     "A ascensão virtuosa de uma nova ordem burocrática impessoal e transparente que substitui com vantagem técnica os tribunais de justiça da república.",
     "O sucesso da descentralização federativa em que os municípios autorizam formalmente a gestão armada privada das leis de trânsito em bairros pobres.",
     "O fim definitivo de qualquer tipo de coação física nas relações humanas contemporâneas pela via da autogestão pacifista das comunidades.",
     "Analisar a fragmentação territorial do monopólio da violência legítima em áreas urbanas contemporâneas.",
     "A presença de poderes armados ilegais controlando áreas urbanas evidencia os limites empíricos do Estado moderno em manter a exclusividade da coação física sobre seu território."),

    (46, "dificil", "EM13CHS101", "Compreensão",
     "Ao analisar a sociologia do direito, Max Weber distingue a justiça tradicional casuística do direito formal racionalizado e codificado típico das sociedades ocidentais modernas. Enquanto a justiça casuística orienta-se por impressões morais particulares e eqüidade subjetiva diante de cada caso concreto, o direito moderno racional:",
     "Opera por meio de normas abstratas, universais, codificadas e logicamente organizadas, buscando assegurar a máxima previsibilidade jurídica e estabilidade aos cidadãos.",
     "Fundamenta-se na adivinhação de sacerdotes que leem a sorte em elementos da natureza antes de cada julgamento penal.",
     "Subordina todas as sentenças civis ao voto direto de vizinhos reunidos em praça pública sem advogados presentes.",
     "Dispensa a aplicação de leis gerais para permitir que cada juiz aplique penalidades baseadas unicamente em seus sentimentos pessoais.",
     "Autoriza que o governante altere decisões contratuais comerciais com base em intuições tidas durante o descanso noturno.",
     "Diferenciar a justiça casuística tradicional da racionalização formal do direito moderno em Weber.",
     "A economia moderna necessita de previsibilidade e segurança nos contratos; por isso, a modernidade desenvolveu um direito formal pautado em regras lógicas, abstratas e impessoais."),

    (47, "dificil", "EM13CHS102", "Análise",
     "Max Weber demonstrou que a ascensão do capitalismo moderno e a consolidação do Estado burocrático racional foram processos históricos mutuamente articulados. Essa afinidade estrutural entre a empresa capitalista e o Estado burocrático alicerça-se no fato de que ambos requerem:",
     "Cálculo contábil exato, estabilidade normativa, previsibilidade jurídica e disciplina administrativa para a tomada de decisões de investimento a longo prazo.",
     "Apropriação familiar permanente dos postos de gerência para assegurar a solidariedade tribal entre os membros da diretoria corporativa.",
     "Abolição das transações monetárias formais em benefício de trocas diretas de mercadorias supervisionadas por autoridades comunitárias.",
     "Imposição de crenças mágicas que garantam o sucesso das colheitas sem necessidade de cálculos técnicos de custos de frete e produção.",
     "Submissão de contratos comerciais à autoridade carismática de líderes religiosos que alteram regras de modo aleatório.",
     "Analisar a conexão estrutural entre a racionalidade burocrática estatal e o cálculo econômico capitalista em Weber.",
     "A empresa moderna exige previsibilidade institucional para calcular custos, riscos e lucros; a burocracia racional-legal e o direito formal oferecem essa base estável."),

    (48, "dificil", "EM13CHS101", "Análise",
     "Na análise sociológica das transformações do carisma, Weber demonstra que a rotinização pode se desdobrar em linhagem de sangue ou em carisma de cargo ou de função. O carisma de cargo manifesta-se com clareza histórica quando:",
     "A autoridade sagrada e extraordinária passa a ser atribuída à instituição e ao ofício ocupado pelo indivíduo, como na hierarquia eclesiástica da igreja, independentemente das virtudes pessoais do oficiante.",
     "A autoridade é transmitida exclusivamente por laços biológicos de sangue para os primogênitos do líder militar vencedor.",
     "Os membros do parlamento abolem todos os sacramentos e proíbem a nomeação de qualquer tipo de autoridade administrativa no país.",
     "A comunidade política recusa a existência de cargos públicos para viver em estado anárquico permanente sob o comando do mais jovem da aldeia.",
     "Os cidadãos elegem juízes temporários que perdem o poder imediatamente após o julgamento de um único crime de conflito local.",
     "Compreender a modalidade sociológica do 'carisma de cargo' em Max Weber.",
     "No carisma de cargo, o prestígio sagrado deixa de depender dos méritos individuais do sujeito e passa a aderir à própria instituição oficial."),

    (49, "dificil", "EM13CHS102", "Análise",
     "No Brasil dos anos 1930, durante o governo de Getúlio Vargas, foi criado o Departamento Administrativo do Serviço Público (DASP), marcando a tentativa de estruturar uma burocracia profissional no país. Mais tarde, a Emenda Constitucional nº 19/1998 introduziu preceitos da Administração Pública Gerencial. Ao confrontar essas reformas com a teoria de Weber, conclui-se que:",
     "O modelo do DASP priorizou a burocracia clássica formal e meritocrática contra o clientelismo oligárquico, enquanto o gerencialismo buscou flexibilizar procedimentos para focar no controle de resultados e no atendimento ao cidadão.",
     "O DASP implementou o modelo tribal de solidariedade comunitária feudal, ao passo que a reforma gerencial extinguiu as provas de concurso público em todos os órgãos.",
     "Ambas as reformas pretenderam restaurar o modelo patrimonialista tradicional com a distribuição de cargos judiciais aos filhos de fazendeiros.",
     "A reforma de 1998 aboliu o uso de leis escritas no Brasil para instaurar um sistema pautado na moralidade pessoal de cada administrador.",
     "O modelo varguista rejeitava a existência de hierarquia administrativa, delegando o controle fazendário à liderança espontânea de sindicatos.",
     "Analisar criticamente a trajetória de modernização administrativa brasileira à luz das categorias weberianas.",
     "O DASP representou o esforço de erguer uma burocracia racional impessoal contra o patrimonialismo da República Velha; já a reforma de 1998 buscou superar a rigidez procedimental em direção à eficiência por metas e resultados."),

    (50, "dificil", "EM13CHS101", "Avaliação",
     "Em seus escritos políticos sobre o parlamentarismo, Max Weber formulou uma observação central sobre o papel da burocracia na condução do Estado: 'O burocrata deve administrar de modo impessoal e neutro; a luta pelo poder e a tomada de decisões corajosas sobre valores cabem ao político.' Com base nessa reflexão, Weber sustenta que governos dirigidos unicamente por funcionários técnicos tendem a falhar politicamente porque:",
     "O funcionário é treinado para executar ordens técnicas com disciplina e conformidade estrita às regras vigentes, faltando-lhe a vocação para a disputa política e a responsabilidade por escolhas morais difíceis.",
     "Os burocratas recusam-se a aprender a ler e escrever, preferindo governar de modo oral sem consultar relatórios contábeis de arrecadação.",
     "O corpo técnico do funcionalismo é composto unicamente por pensadores utópicos dedicados a destruir o direito de propriedade das fábricas modernas.",
     "Os servidores de carreira são demitidos por tratados internacionais de paz sempre que assumem ministérios de estado.",
     "A burocracia pública estatal é desprovida de conhecimentos de direito processual para organizar orçamentos de obras.",
     "Avaliar as limitações do domínio técnico de burocratas desprovidos de liderança e responsabilidade política substantiva.",
     "Weber apontava que a essência da política é a luta por valores e a responsabilidade pessoal pelas escolhas; o burocrata autêntico orienta-se pela obediência ao dever funcional, o que o torna inapto para a liderança visionária de uma nação."),

    (51, "dificil", "EM13CHS102", "Análise",
     "Sociólogos contemporâneos apontam uma limitação ao princípio da impessoalidade da burocracia racional-legal ao operar em sociedades historicamente marcadas por profundas desigualdades de classe e etnorraciais. Essa limitação revela-se no fato de que:",
     "O tratamento formalmente idêntico e neutro dispensado a indivíduos em condições sociais desiguais pode reproduzir discriminações estruturais sob a aparência de neutralidade técnica legítima.",
     "A burocracia estatal é incapaz de arrecadar tributos em decorrência da generosidade espontânea dos empresários mais ricos das metrópoles.",
     "As regras impessoais obrigam o governo a doar diplomas universitários a todos os cidadãos para garantir a igualdade matemática de conhecimento.",
     "A igualdade formal diante da lei elimina de forma imediata todas as desigualdades materiais de renda sem a necessidade de políticas sociais ativas.",
     "A aplicação de formulários padronizados é proibida por convenções de direitos humanos em todos os países signatários.",
     "Analisar criticamente o princípio da impessoalidade burocrática diante de desigualdades estruturais.",
     "A neutralidade e a aplicação cega das regras formais podem atuar como mecanismo legitimador de desigualdades prévias, tratando como iguais sujeitos com acessos materiais radicalmente desiguais."),

    (52, "dificil", "EM13CHS101", "Compreensão",
     "Na análise weberiana da dominação tradicional, o autor distingue o patriarcalismo doméstico da dominação patrimonial estamental. Enquanto no patriarcalismo o poder do senhor repousa na dependência direta de seus subordinados familiares, na dominação estamental:",
     "Os membros do quadro administrativo (nobres e senhores feudais) apropriam-se de modo duradouro de cargos, terras e recursos de governo, limitando o poder absoluto do soberano central.",
     "O governante decide os rumos da comunidade por meio de consultas eletrônicas diretas com aprovação unânime de todos os agricultores.",
     "Não existem forças armadas em todo o território em razão do pacto universal de paz perpétua entre as províncias.",
     "Os trabalhadores do campo recebem salários fixos em moeda garantida por uma instituição bancária internacional neutra.",
     "A autoridade apoia-se em exames públicos de qualificação técnica abertos para qualquer pessoa de origem servil.",
     "Distinguir as formas internas da dominação tradicional: patriarcalismo doméstico vs. dominação estamental patrimonial descentralizada.",
     "Na estrutura estamental, a nobreza e os grandes senhores apropriam-se privadamente dos cargos e meios militares, limitando o arbítrio do monarca através de privilégios de ordem ou casta."),

    (53, "dificil", "EM13CHS102", "Análise",
     "Max Weber ressaltou enfaticamente que a burocracia moderna não é um fenômeno restrito à esfera pública governamental, manifestando-se também nas grandes empresas privadas do capitalismo contemporâneo. A semelhança organizacional entre a empresa corporativa e a repartição pública reside no fato de que em ambas:",
     "Predominam a hierarquia funcional de cargos, a separação estrita entre o patrimônio da firma e as finanças pessoais do empregado, o controle documental de rotinas e o recrutamento por qualificação técnica.",
     "Os cargos executivos de diretoria são preenchidos por meio de sorteio aberto realizado entre os clientes nas lojas de atendimento.",
     "Os lucros operacionais da empresa são divididos em partes exatamente iguais com todas as famílias de desempregados da cidade sede.",
     "A governança interna orienta-se pela revelação espiritual de conselheiros que proíbem o uso de planilhas contábeis de fluxo de caixa e estoques.",
     "Os contratos de prestação de serviços comerciais são revogados de forma automática sempre que há mudança de estação climática.",
     "Analisar a difusão do modelo burocrático weberiano na administração corporativa privada do capitalismo contemporâneo.",
     "A grande empresa privada opera sob a mesma racionalidade da burocracia estatal: separação entre propriedade dos meios e função do assalariado, hierarquia funcional, competências divididas e rotinas de controle documental."),

    (54, "dificil", "EM13CHS101", "Avaliação",
     "Relatórios sociológicos e de ouvidorias públicas sobre segurança urbana frequentemente apontam índices elevados de letalidade e abusos cometidos por forças policiais durante incursões em bairros periféricos. Sob a ótica conceitual de Max Weber, a persistência de ações violentas sem respaldo nas leis:",
     "Compromete a legitimidade da autoridade pública perante a sociedade e corrói o monopólio da força física, convertendo a ação do Estado em violência arbitrária sem amparo legal.",
     "Demonstra a consolidação adequada do modelo ideal de burocracia racional-legal em que os policiais atuam pautados pelo dever impessoal de ofício.",
     "Confirma a tese de que o Estado Moderno não possui nenhuma relação com a aplicação da coação física e que deve se retirar do território.",
     "Comprova que as forças armadas do país aboliram os códigos legais para seguir preceitos do direito consuetudinário tradicional.",
     "Ilustra com perfeição a ética da responsabilidade de governantes preocupados em manter a paz social segundo as leis da república.",
     "Avaliar os impactos sociológicos da violência policial e da ilegalidade letal na perda de legitimidade do Estado Moderno.",
     "O monopólio weberiano exige que a força seja legítima (revestida de legalidade e aceitação normativa coletiva); a letalidade arbitrária destrói a crença na ordem justa e reduz a polícia a uma facção armada entre outras."),

    (55, "dificil", "EM13CHS101", "Análise",
     "Nas relações internacionais e na sociologia política contemporânea, a expressão 'estados em colapso' designa países onde as instituições centrais desmoronaram, proliferando milícias, senhores da guerra e facções rivais em conflito armado contínuo. De acordo com a definição clássica weberiana de Estado, essa situação caracteriza-se essencialmente pela:",
     "Perda efetiva do monopólio do uso legítimo da força física sobre o território e pela incapacidade de sustentar a ordem jurídica impessoal e estável da comunidade.",
     "Decisão soberana da população em transformar o parlamento em um centro cultural com apresentações contínuas de música popular.",
     "Superação da dominação racional-legal em benefício da instauração de uma sociedade comunitária sem governantes nem tributos.",
     "Proliferação de servidores públicos concursados com altos salários que impedem a realização de negócios com investidores internacionais.",
     "Transformação voluntária do país em uma reserva florestal intocada sob a tutela exclusiva de organizações ambientalistas privadas.",
     "Analisar o colapso estatal a partir da teoria de Weber sobre o monopólio legítimo da força.",
     "Sem o monopólio da coação legítima e sem jurisdição efetiva sobre o território, o Estado deixa de existir enquanto tal na sociologia weberiana, restando a anarquia de poderes armados em guerra."),

    (56, "dificil", "EM13CHS102", "Avaliação",
     "Em conferências sobre a organização social e econômica, Max Weber formulou reflexões críticas sobre propostas de estatização integral de todos os meios de produção e distribuição econômica. Weber argumentava que a socialização total da economia resultaria:",
     "Não na emancipação almejada pelos trabalhadores, mas na hipertrofia do poder burocrático, fundindo a burocracia estatal e a burocracia econômica em uma estrutura de comando rígida dos funcionários sobre a sociedade.",
     "No retorno imediato à ordem feudal com a proclamação de cavaleiros da nobreza como donos soberanos das minas e transportes.",
     "No desaparecimento completo de qualquer tipo de hierarquia funcional nas fábricas e na administração pública.",
     "Na extinção da moeda e na distribuição gratuita de residências e veículos a todos os cidadãos das grandes cidades.",
     "Na prevalência da autoridade carismática de poetas populares que passariam a dirigir os bancos estatais sem prestação de contas.",
     "Analisar a advertência sociológica weberiana sobre o risco de hipertrofia burocrática na estatização total da economia.",
     "Weber advertia que ao eliminar o contrapeso das empresas privadas, o socialismo de Estado concentraria todo o poder na burocracia governamental, criando a tutela incontrolável do funcionalismo sobre os cidadãos."),

    (57, "dificil", "EM13CHS102", "Análise",
     "Max Weber cunhou o conceito de 'segredo de ofício' para descrever a inclinação observada na burocracia administrativa moderna a resguardar seus conhecimentos e suas intenções do escrutínio público e parlamentar. De acordo com o autor, a burocracia recorre ao segredo principalmente para:",
     "Preservar sua superioridade pericial e proteger suas decisões contra o controle crítico da opinião pública, da imprensa e dos representantes eleitos.",
     "Atender a exigências sagradas impostas por sacerdotes que exigem sigilo ritual sobre o cálculo de orçamentos hospitalares públicos.",
     "Permitir que os funcionários negociem relatórios confidenciais no mercado para complementar seus salários oficiais.",
     "Garantir que a população não saiba quais dias da semana os serviços essenciais estarão disponíveis para atendimento.",
     "Impedir que outros países do continente descubram que a nação já eliminou totalmente as armas de seus quartéis militares.",
     "Compreender a função corporativa do segredo oficial na burocracia weberiana.",
     "O conhecimento especializado concede à burocracia uma vantagem de poder tremenda; ao mantê-lo sob segredo profissional, a burocracia blinda-se contra o controle democrático e a fiscalização pública."),

    (58, "dificil", "EM13CHS102", "Compreensão",
     "Na sociologia do poder de Max Weber, o conceito de 'disciplina' ocupa posição central no entendimento da modernidade racionalizada. Por disciplina deve-se entender:",
     "A probabilidade de encontrar, por força do hábito e do treinamento metódico, uma obediência rápida, automática e uniforme a um comando dado por um corpo de pessoas.",
     "O castigo violento e arbitrário aplicado individualmente por governantes a subordinados acusados de desrespeitar ordens verbais.",
     "O sentimento de amizade íntima e informal que une chefes e funcionários durante encontros sociais recreativos nas organizações.",
     "A recusa sistemática de cumprir qualquer horário ou norma técnica em oficinas industriais em nome da liberdade individual.",
     "O ritual de penitência corporal realizado em conventos isolados para afastar pensamentos mundanos de ganho material.",
     "Compreender a definição weberiana de disciplina e seu papel no adestramento racional moderno.",
     "A disciplina em Weber é a obediência interiorizada, habitual e mecânica que possibilita a cooperação coordenada de massas humanas em exércitos, fábricas e repartições burocráticas."),

    (59, "dificil", "EM13CHS101", "Análise",
     "Cientistas políticos e sociólogos que analisam o funcionamento institucional brasileiro recorrem frequentemente à categoria do 'presidencialismo de coalizão'. Sob a perspectiva teórica das formas de dominação de Max Weber, o presidencialismo de coalizão no Brasil combina de modo complexo:",
     "Estruturas estatais de dominação racional-legal com a sobrevivência de práticas de patrimonialismo e distribuição partidária de cargos públicos e verbas para garantir maioria parlamentar.",
     "A ausência de ministérios com o poder religioso exercido exclusivamente por líderes de igrejas tradicionais.",
     "A inexistência de constituição escrita formal com o comando vitalício exercido por imperadores coroados pelo parlamento.",
     "A extinção total dos concursos públicos com a privatização de todos os serviços de polícia e fiscalização municipal.",
     "O modelo militar rígido com a abolição dos partidos políticos e das disputas eleitorais representativas.",
     "Analisar o presidencialismo de coalizão brasileiro através do prisma sociológico da coexistência entre racionalidade legal e patrimonialismo.",
     "O arranjo político nacional opera em um arcabouço formal racional-legal, mas a necessidade de compor maiorias no Congresso alimenta a partilha patrimonialista de fatias da máquina pública entre legendas."),

    (60, "dificil", "EM13CHS102", "Avaliação",
     "Ao realizar uma síntese sobre o destino histórico da sociedade moderna ocidental, Max Weber conclui que a dominação burocrática tornou-se uma necessidade técnica incontornável, porém repleta de dilemas humanos trágicos. Essa ambivalência fundamental reside no fato de que:",
     "A burocracia é a mais eficiente e técnica máquina organizativa criada para coordenar sociedades complexas, mas tende a sufocar a autonomia individual, o entusiasmo cívico e a liberdade dos governados.",
     "A organização burocrática é o modelo mais frágil de gestão já inventado, dependendo de líderes carismáticos semanais para evitar sua autodestruição.",
     "O modelo burocrático conseguiu extinguir definitivamente a pobreza material no mundo ao mesmo tempo em que garantiu a harmonia perpétua entre as nações.",
     "O Estado racional moderno provou ser uma ilusão passageira que foi completamente erradicada após o colapso dos impérios no século XIX.",
     "A racionalidade técnica garante a felicidade mística universal de todos os trabalhadores ao eliminar a necessidade de salários e jornadas de trabalho.",
     "Sintetizar o diagnóstico weberiano sobre as vantagens técnicas e os dilemas humanos da burocracia moderna.",
     "Weber admira a superioridade técnica da burocracia (velocidade, cálculo, impessoalidade), mas teme seu efeito desumanizador, criando uma engrenagem fria que ameaça a liberdade humana e a paixão criadora.")
]

# Construção do arquivo final no formato canônico da Educamob
output_lines = [
    "---",
    'série: "Ensino Médio"',
    'disciplina: "Sociologia"',
    'objeto_de_conhecimento: "Dominação, Burocracia e o Estado Moderno em Weber"',
    'ebook_fonte: "em-soc-c06-dominacao-burocracia-estado-moderno-weber.md"',
    'habilidades: "EM13CHS101, EM13CHS102, H1, H3, H21, H22"',
    'total_exercicios: 60',
    'distribuicao:',
    '  basico: 20',
    '  intermediario: 20',
    '  dificil: 20',
    "---",
    "",
    "# Exercícios — Dominação, Burocracia e o Estado Moderno em Weber",
    "",
    "## Nível Básico (Questões 1-20)",
    ""
]

for i, q in enumerate(raw_questions):
    num, nivel, hab, tax, enunc, corr, d1, d2, d3, d4, cmd_res, just = q
    target_letter = TARGET_KEYS[i]
    
    # Inserção de cabeçalhos de nível
    if num == 21:
        output_lines.append("## Nível Intermediário (Questões 21-40)")
        output_lines.append("")
    elif num == 41:
        output_lines.append("## Nível Difícil (Questões 41-60)")
        output_lines.append("")
        
    # Montar alternativas colocando a correta na letra target
    distratores = [d1, d2, d3, d4]
    options = {}
    options[target_letter] = corr
    
    other_letters = [l for l in ['A', 'B', 'C', 'D', 'E'] if l != target_letter]
    for let, dist in zip(other_letters, distratores):
        options[let] = dist
        
    # Tag HTML canônica
    output_lines.append(f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {nivel} | objeto: dominacao-burocracia-estado-moderno-weber -->")
    output_lines.append(f"### Questão {num}")
    output_lines.append(enunc)
    output_lines.append("")
    for let in ['a', 'b', 'c', 'd', 'e']:
        output_lines.append(f"{let}) {options[let.upper()]}")
    output_lines.append("")
    output_lines.append(f"**Gabarito:** {target_letter}")
    
    if nivel in ["basico", "intermediario"]:
        output_lines.append(f"**Resolução:** {just}")
    else:
        output_lines.append("**Resolução Detalhada:**")
        output_lines.append(f"- **Etapa 1:** {cmd_res}")
        output_lines.append(f"- **Etapa 2:** {just}")
    output_lines.append("")

# Seção de referências ABNT
output_lines.extend([
    "## Referências",
    "- ARON, Raymond. As Etapas do Pensamento Sociológico. São Paulo: Martins Fontes, 2008.",
    "- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.",
    "- SELL, Carlos Eduardo. Sociologia Clássica: Marx, Durkheim e Weber. Petrópolis: Vozes, 2014.",
    "- WEBER, Max. Ciência e Política: Duas Vocações. São Paulo: Cultrix, 2011.",
    "- WEBER, Max. Economia e Sociedade: Fundamentos da Sociologia Compreensiva. Brasília: Editora UnB, 2004. v. 1 e 2.",
    "- WEBER, Max. Ensaios de Sociologia. Rio de Janeiro: LTC, 2002."
])

content = "\n".join(output_lines)

# Sanitização rigorosa contra blacklist
replacements = {
    "epistemológico": "metodológico",
    "epistemológica": "metodológica",
    "epistemológicos": "metodológicos",
    "epistemológicas": "metodológicas",
    "auferir": "obter",
    "auferição": "obtenção",
    "axiológico": "de valores",
    "axiológica": "de valores",
    "axiológicos": "morais e de valores",
    "axiológicas": "morais e de valores",
    "prescinde": "dispensa",
    "prescindir": "dispensar",
    "intrínseco": "próprio",
    "intrínseca": "própria",
    "intrínsecos": "próprios",
    "intrínsecas": "próprias",
    "subjacente": "invisível",
    "subjacentes": "invisíveis",
    "mitigar": "amenizar",
    "mitigação": "redução",
    "fomentar": "estimular",
    "fomento": "estímulo",
    "corroborar": "confirmar",
    "corrobora": "confirma",
    "assertiva": "afirmação",
    "depreende-se": "conclui-se",
    "destarte": "assim",
    "outrossim": "além disso",
    "supracitado": "mencionado",
    "supracitada": "mencionada",
    "prerrogativa": "atribuição legal",
    "efêmera": "passageira",
    "efêmero": "passageiro",
    "hegemônico": "dominante",
    "hegemônica": "dominante",
    "hegemônicos": "dominantes",
    "hegemônicas": "dominantes"
}

for k, v in replacements.items():
    content = content.replace(k, v)

# Salvar draft temporário
draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
dest_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\sociologia\eixo-1-fundamentos-olhar-sociologico\cap-06-dominacao-burocracia-estado-moderno-weber\ebooks\em-soc-c06-dominacao-burocracia-estado-moderno-weber-exercicios.md"

with open(draft_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Draft salvo em {draft_path}. Executando validador_educamob.py...")
cmd = f'python "c:\\Users\\nepov\\Documents\\Pessoal\\Antigravity\\🚀 Educamob - DevOps e Infra\\validador_educamob.py" "{draft_path}" "{dest_path}"'
res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8")
print("STATUS CODE:", res.returncode)
print("STDOUT:\n", res.stdout)
print("STDERR:\n", res.stderr)
assert res.returncode == 0, "Falha na validação do Capítulo 06!"
print("CAPÍTULO 06 HOMOLOGADO COM SUCESSO!")
