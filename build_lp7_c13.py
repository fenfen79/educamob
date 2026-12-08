# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 13
Objeto: A Carta de Reclamação, a Defesa do Consumidor e os Canais de Ouvidoria Cidadã
Habilidades BNCC: EF67LP16, EF67LP17, EF69LP20
"""

import sys
import difflib
import re

gabaritos = [
    # 01-05
    'A', 'B', 'C', 'D', 'E',
    # 06-10
    'B', 'C', 'D', 'E', 'A',
    # 11-15
    'C', 'D', 'E', 'A', 'B',
    # 16-20
    'D', 'E', 'A', 'B', 'C',
    # 21-25
    'E', 'A', 'B', 'C', 'D',
    # 26-30
    'A', 'C', 'E', 'B', 'D',
    # 31-35
    'B', 'D', 'A', 'C', 'E',
    # 36-40
    'C', 'E', 'B', 'D', 'A',
    # 41-45
    'D', 'A', 'C', 'E', 'B',
    # 46-50
    'E', 'B', 'D', 'A', 'C',
    # 51-55
    'A', 'B', 'D', 'C', 'E',
    # 56-60
    'E', 'D', 'C', 'B', 'A'
]

counts = {k: gabaritos.count(k) for k in 'ABCDE'}
assert counts == {'A': 12, 'B': 12, 'C': 12, 'D': 12, 'E': 12}, f"Desbalanceado: {counts}"

raw_questions = [
    # -------------------------------------------------------------
    # BÁSICO (Q01 - Q20)
    # -------------------------------------------------------------
    # Q01 (A)
    (
        "Como se caracteriza o gênero Carta de Reclamação no campo de atuação na vida pública?",
        [
            "Texto formal em que um cidadão ou consumidor relata um problema e reivindica solução fundamentada.",
            "Poema lírico escrito em versos livres para celebrar a amizade entre vizinhos de bairro.",
            "Mensagem instantânea informal repleta de gírias e abreviações para grupos de jogos digitais.",
            "Conto de mistério ficcional em que as personagens investigam crimes em um casarão antigo.",
            "Recibo bancário assinado por caixas eletrônicos que comprova o pagamento de boletos."
        ],
        "A carta de reclamação é um texto epistolar formal que une a exposição de um dano ou falha ao pedido justificado de providências."
    ),
    # Q02 (B)
    (
        "Qual é o primeiro elemento obrigatório que deve constar no topo de uma carta formal de reclamação?",
        [
            "O número da conta bancária particular do remetente da mensagem.",
            "O cabeçalho contendo a indicação da cidade (local) e a data de emissão.",
            "Uma piada de humor para quebrar a formalidade do contato institucional.",
            "A lista dos produtos que o reclamante pretende comprar nos próximos meses.",
            "A assinatura de testemunhas vizinhas autenticada em cartório eleitoral."
        ],
        "O cabeçalho (local e data, ex: 'Curitiba, 15 de março de 2026') situa temporal e geograficamente o documento oficial."
    ),
    # Q03 (C)
    (
        "O que é o 'vocativo' na estrutura de uma correspondência oficial de reivindicação?",
        [
            "A despedida cordial colocada antes da assinatura do autor da carta.",
            "O código de barras utilizado pelos correios para o envio de encomendas.",
            "O termo de chamamento respeitoso direcionado à autoridade ou empresa destinatária.",
            "O valor total do prejuízo financeiro sofrido pelo consumidor lesado.",
            "O parágrafo intermediário que apresenta fotografias do defeito do aparelho."
        ],
        "O vocativo (ex: 'Prezado Diretor', 'À Ouvidoria Municipal') saúda e identifica o destinatário a quem a reivindicação se dirige."
    ),
    # Q04 (D)
    (
        "Qual atitude expressa o princípio da 'urbanidade firme' na redação de uma reclamação?",
        [
            "Usar xingamentos e termos ofensivos para demonstrar que o consumidor está furioso.",
            "Aceitar passivamente o prejuízo sem exigir nenhum tipo de reparação da empresa.",
            "Ameaçar os funcionários da loja física com violência corporal e agressões verbais.",
            "Manter tom respeitoso e educado, sem abrir mão da firmeza e do rigor na cobrança do direito.",
            "Fazer elogios falsos à diretoria para que a resposta chegue em menos de duas horas."
        ],
        "Urbanidade firme significa expor o erro e cobrar a lei com serenidade e respeito, rejeitando insultos que desqualificam a carta."
    ),
    # Q05 (E)
    (
        "O que representa uma 'Ouvidoria' no organograma de uma instituição pública ou privada?",
        [
            "Uma sala de repouso destinada exclusivamente ao descanso de funcionários da empresa.",
            "Um canal de vendas promocionais que oferece descontos em aparelhos seminovos.",
            "Um setor de cobrança judicial encarregado de negativar o nome de clientes inadimplentes.",
            "Uma biblioteca corporativa que guarda livros de ficção literária para empréstimo.",
            "Um canal de escuta cidadã que recebe, analisa e busca soluções para reclamações e sugestões."
        ],
        "A Ouvidoria é a ponte mediadora entre o cidadão e a gestão, garantindo que críticas e pedidos sejam examinados com seriedade."
    ),
    # Q06 (B)
    (
        "Por que o reclamante deve anotar e citar o número do 'protocolo de atendimento' em sua carta?",
        [
            "Para participar de sorteios semanais de prêmios organizados pelas redes sociais.",
            "Para comprovar formalmente que já procurou resolver o impasse em datas anteriores.",
            "Porque o protocolo serve como senha para alterar o cadastro de endereço residencial.",
            "Para demonstrar que decorou números extensos sem errar nenhum algarismo na prova.",
            "Porque os correios recusam envelopes que não tragam protocolos em etiquetas adesivas."
        ],
        "O protocolo é a certidão de que a empresa foi acionada antes e falhou no prazo, fortalecendo a fundamentação da queixa."
    ),
    # Q07 (C)
    (
        "Qual é a função do Código de Defesa do Consumidor (CDC) na vida prática dos cidadãos?",
        [
            "Obrigar todos os jovens a comprarem apenas produtos nacionais em lojas de shopping.",
            "Tabelar os preços de todos os alimentos vendidos em feiras livres municipais.",
            "Estabelecer normas de proteção que equilibram a relação entre o consumidor e as empresas.",
            "Proibir o funcionamento de sites de comércio eletrônico durante os finais de semana.",
            "Determinar que nenhum produto defeituoso possa ser trocado por outro similar."
        ],
        "O CDC (Lei 8.078/1990) reconhece a vulnerabilidade do consumidor e fixa garantias contra abusos, defeitos e enganos."
    ),
    # Q08 (D)
    (
        "Em uma carta de reclamação, o parágrafo de 'reivindicação' (ou pedido) deve conter:",
        [
            "Uma descrição das férias escolares que o reclamante pretende desfrutar no litoral.",
            "Uma lista de piadas cômicas sobre a qualidade dos produtos fabricados na capital.",
            "A biografia completa do fundador da empresa que vendeu o televisor com defeito.",
            "A solicitação clara e precisa do que se espera: conserto, substituição ou devolução da quantia paga.",
            "Uma promessa de que o consumidor nunca mais comprará roupas em lojas virtuais."
        ],
        "O pedido é o objetivo prático da carta: o autor deve especificar com clareza a solução exigida nos termos da lei."
    ),
    # Q09 (E)
    (
        "Qual destas fórmulas de despedida é considerada adequada para encerrar uma correspondência formal?",
        [
            "'Um beijinho afetuoso e até breve!'.",
            "'Valeu pela atenção, falou aí!'.",
            "'Espero que vocês percam o emprego logo!'.",
            "'Fui, até a próxima conversa no zap!'.",
            "'Atenciosamente' ou 'Respeitosamente'."
        ],
        "Fórmulas corteses e sóbrias como 'Atenciosamente' ou 'Respeitosamente' encerram comunicações formais na norma-padrão."
    ),
    # Q10 (A)
    (
        "Qual documento anexo serve para comprovar a data e o valor exato da compra de um aparelho?",
        [
            "A nota fiscal ou o cupom fiscal emitido pelo estabelecimento comercial.",
            "O folheto de propaganda que o consumidor recebeu na calçada da rua comercial.",
            "A carteira de identidade escolar carimbada pela direção do colégio municipal.",
            "Uma fotografia da fachada da loja tirada no momento do encerramento das atividades.",
            "Um comprovante de residência com a conta de água do mês anterior quitada."
        ],
        "A nota fiscal é o documento tributário e probatório legal que vincula a compra, os valores e a data do negócio realizado."
    ),
    # Q11 (C)
    (
        "Qual pronome de tratamento é habitualmente empregado para diretores de empresas e gerentes de serviços?",
        [
            "Vossa Santidade.",
            "Vossa Majestade.",
            "Vossa Senhoria.",
            "Vossa Alteza Real.",
            "Vossa Magnificência."
        ],
        "'Vossa Senhoria' (V. Sa.) é o pronome protocolar padrão para autoridades administrativas, diretores e profissionais em geral."
    ),
    # Q12 (D)
    (
        "O que diferencia uma 'carta de reclamação' de uma 'solicitação simples'?",
        [
            "A solicitação é enviada por correio e a reclamação unicamente por telefone fixo.",
            "A solicitação precisa de assinatura em cartório e a reclamação dispensa autoria.",
            "A solicitação só é aceita em tribunais de justiça e a reclamação em escolas públicas.",
            "A reclamação cobra um direito violado ou defeito; a solicitação pede uma melhoria ou favor não contratado.",
            "Não existe nenhuma distinção prática entre os dois textos no cotidiano da vida pública."
        ],
        "Reclama-se do que descumpriu uma obrigação legal ou contratual; solicita-se um serviço novo ou providência que não é obrigatória."
    ),
    # Q13 (E)
    (
        "Por que as mensagens com linguagem grosseira em ouvidorias costumam ter eficácia reduzida?",
        [
            "Porque os computadores dos órgãos públicos apagam automaticamente textos sem desenhos.",
            "Porque a lei de trânsito proíbe que motoristas leiam textos com letras maiúsculas.",
            "Porque funcionários públicos recebem gratificações financeiras quando ignoram cidadãos.",
            "Porque xingamentos tornam o documento ilegível para a equipe de limpeza predial.",
            "Porque a ofensa desvia do fato concreto, abre margem para processos por desacato e enfraquece a razão."
        ],
        "Insultar servidores ou atendentes desvia o foco do problema, destrói a legitimidade da queixa e pode caracterizar infração penal."
    ),
    # Q14 (A)
    (
        "No caso de um produto durável (como celular ou geladeira) com defeito, o CDC prevê garantia legal de:",
        [
            "Noventa dias a partir da entrega efetiva do produto ao consumidor.",
            "Vinte e quatro horas a contar do momento do pagamento em dinheiro.",
            "Dez anos ininterruptos independentemente do uso que for feito do aparelho.",
            "Apenas uma semana se o comprador não tiver guardado a caixa de papelão.",
            "Nenhum dia de garantia se o aparelho tiver sido comprado pela internet."
        ],
        "O artigo 26 do Código de Defesa do Consumidor estipula garantia legal de 90 dias para vícios aparentes em produtos duráveis."
    ),
    # Q15 (B)
    (
        "Em qual situação o cidadão deve recorrer ao PROCON ou à plataforma consumidor.gov.br?",
        [
            "Para pedir que a prefeitura realize festas de carnaval na rua de sua residência.",
            "Quando a empresa fornecedora se recusa a solucionar a queixa amigavelmente após contato prévio.",
            "Para denunciar que o preço dos combustíveis varia em postos de outros países vizinhos.",
            "Para solicitar autorização judicial para viajar com animais domésticos em aviões.",
            "Para exigir que os vizinhos do condomínio pintem seus apartamentos de cores claras."
        ],
        "Os órgãos de defesa do consumidor atuam na mediação administrativa quando as tentativas diretas com a empresa esgotam-se sem êxito."
    ),
    # Q16 (D)
    (
        "Qual é o papel da 'conclusão' na organização dos argumentos de uma carta de reclamação?",
        [
            "Inserir novas reclamações não citadas no corpo da carta para surpreender o leitor.",
            "Desculpar-se com a diretoria da empresa por ter comprado o produto na concorrência.",
            "Prometer que nunca mais fará compras em estabelecimentos comerciais da região.",
            "Reafirmar a expectativa de atendimento no prazo legal e solicitar retorno formal por escrito.",
            "Pedir ao leitor que compartilhe o conteúdo da correspondência com seus familiares."
        ],
        "A conclusão amarra o texto: estipula expectativa de prazo para a resposta e ratifica a exigência de retorno transparente."
    ),
    # Q17 (E)
    (
        "Na redação da carta, por que o remetente deve incluir seus dados de contato atualizados?",
        [
            "Para receber propagandas comerciais de lojas de calçados nos finais de semana.",
            "Para permitir que a empresa envie brindes de aniversário para a família do cliente.",
            "Para cumprir uma exigência de cadastro eleitoral das agências de turismo internacional.",
            "Para que os funcionários possam visitá-lo pessoalmente para conversar sobre esportes.",
            "Para viabilizar que o setor responsável localize o cadastro e encaminhe a solução por e-mail ou telefone."
        ],
        "Sem telefone, e-mail e endereço completos, o órgão não consegue notificar o reclamante sobre o andamento e o desfecho do processo."
    ),
    # Q18 (A)
    (
        "Assinale a frase que expressa um relato circunstanciado de problema em transporte coletivo:",
        [
            "No dia 10 de maio, às 7h15, o ônibus da linha 302 não cumpriu o itinerário na parada central.",
            "Os ônibus da cidade são todos muito feios e os motoristas não conversam com os passageiros.",
            "Eu odeio acordar cedo nas segundas-feiras para pegar condução em dias ensolarados.",
            "Transporte público é uma invenção antiga que deveria ser substituída por helicópteros.",
            "Ninguém gosta de andar de ônibus quando chove torrencialmente nos meses de inverno."
        ],
        "Relatos circunstanciados indicam data, horário, linha e ocorrência concreta, diferenciando-se de desabafos genéricos."
    ),
    # Q19 (B)
    (
        "O que significa 'propaganda enganosa', segundo o Código de Defesa do Consumidor?",
        [
            "A publicidade veiculada em jornais que utilizam papéis reciclados de cor amarela.",
            "A mensagem publicitária inteira ou parcialmente falsa capaz de induzir o consumidor a erro.",
            "O anúncio de produtos infantis veiculado em emissoras de televisão durante o período escolar.",
            "A promoção que oferece brindes aos primeiros dez clientes que chegam à loja física.",
            "O cartaz de oferta que traz o preço do produto escrito em letras legíveis de cor preta."
        ],
        "O artigo 37 do CDC proíbe anúncios falsos ou que omitam dados cruciais, ludibriando o consumidor sobre características do bem."
    ),
    # Q20 (C)
    (
        "Ao assinar a carta formal de reclamação, o que o cidadão confere ao documento?",
        [
            "Autorização para que o texto seja transformado em um roteiro de novela televisiva.",
            "A promessa de que pagará pelos serviços de impressão gráfica da ouvidoria pública.",
            "Autoria declarada, responsabilidade civil e valor probatório perante a administração.",
            "O cancelamento definitivo de todos os seus cadastros em órgãos governamentais.",
            "A isenção do pagamento de tarifas de esgoto e água encanada no próximo semestre."
        ],
        "A assinatura atesta a autenticidade do remetente, confirmando que aquela pessoa assume legalmente as declarações ali prestadas."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Observe o trecho de um e-mail de queixa: 'Essa empresa é uma porcaria e vocês são incompetentes'. A avaliação crítica indica:",
        [
            "Um texto brilhante que convencerá a diretoria a trocar o produto em menos de dez minutos.",
            "Um exemplo de cidadania exemplar que cumpre rigorosamente as normas do artigo 5º da lei.",
            "Um modelo que deve ser copiado por todos os estudantes que desejam reclamar na internet.",
            "Uma oração coordenada sindética explicativa recomendada pelos manuais de redação formal.",
            "Um desabafo agressivo que viola a urbanidade, desqualifica a queixa e prejudica a obtenção do direito."
        ],
        "Agressões vazias não trazem provas nem pedidos objetivos; a linguagem chula compromete a credibilidade e anula o diálogo."
    ),
    # Q22 (A)
    (
        "Em 'Diante do exposto, solicito a substituição do produto por outro sem vícios, conforme o artigo 18 do CDC'. O segmento cumpre papel de:",
        [
            "Pedido formal respaldado na legislação consumerista vigente que ampara o cidadão.",
            "Ameaça ilegal de invasão física ao estabelecimento comercial do fabricante.",
            "Poema em prosa que elogia a qualidade dos artigos jurídicos da constituição.",
            "Despedida carinhosa direcionada aos funcionários do setor de empacotamento da fábrica.",
            "Declaração de desistência da compra sem exigência de ressarcimento de valores."
        ],
        "O trecho sintetiza a reivindicação fundamentada: conecta os fatos expostos ao dispositivo legal do CDC que confere o direito."
    ),
    # Q23 (B)
    (
        "Considere: Um morador envia carta à prefeitura relatando um bueiro quebrado em frente à escola. Que tipo de interesse move a carta?",
        [
            "Interesse egoísta que busca valorizar o preço de venda de seu próprio imóvel no bairro.",
            "Interesse coletivo e difuso na vida pública, zelando pela segurança de toda a comunidade escolar.",
            "Interesse comercial de atrair patrocinadores para sua oficina mecânica particular.",
            "Interesse partidário de proibir o tráfego de pedestres nas calçadas do município.",
            "Interesse ficcional desprovido de qualquer aplicação prática na infraestrutura da cidade."
        ],
        "A carta atua no campo da cidadania pública, exercendo o controle social sobre os serviços urbanos em benefício do bem comum."
    ),
    # Q24 (C)
    (
        "Como deve ser a concordância em: 'Vossa Senhoria _____ atencioso aos apelos da comunidade'? Sendo o destinatário um diretor homem:",
        [
            "foste",
            "foram",
            "foi (ou é)",
            "seria-se",
            "éramos"
        ],
        "Pronomes de tratamento regem o verbo na 3ª pessoa do singular ('Vossa Senhoria foi/é atencioso')."
    ),
    # Q25 (D)
    (
        "No caso de a destinatária ser uma diretora mulher: 'Vossa Senhoria será informada de que os prazos foram _____'. A forma correta é:",
        [
            "descumprida",
            "descumpridas",
            "descumprimento",
            "descumpridos",
            "em descumprimento"
        ],
        "O sujeito de 'foram' é 'os prazos' (masculino plural); logo, o particípio passivo concorda: 'foram descumpridos'."
    ),
    # Q26 (A)
    (
        "Qual é a utilidade prática de manter a cópia com carimbo de recebimento (ou protocolo digital) de uma carta de reclamação?",
        [
            "Servir como prova documental insubstituível em caso de necessidade de acionar o PROCON ou o Judiciário.",
            "Permitir que o reclamante ganhe descontos automáticos em tributos municipais de limpeza urbana.",
            "Comprovar que o estudante sabe utilizar impressoras a laser em trabalhos de ciências humanas.",
            "Garantir a publicação imediata da matéria jornalística nas primeiras páginas dos jornais.",
            "Obrigar os vizinhos do bairro a assinarem uma petição coletiva de solidariedade."
        ],
        "O comprovante de entrega data a notificação formal da empresa, iniciando a contagem de prazos legais para resolução do defeito."
    ),
    # Q27 (C)
    (
        "Em 'Comprei o tênis em 12 de janeiro; no dia 15, a sola descolou totalmente'. O conector temporal atua como:",
        [
            "Marca de oralidade típica de conversas infantis em pátios de recreio.",
            "Catáfora de mistério que prepara o leitor para o final do romance esportivo.",
            "Elemento de coesão que encadeia cronologicamente os fatos para demonstrar o vício precoce.",
            "Erro de sintaxe decorrente do uso inadequado de ponto e vírgula na oração.",
            "Hiperônimo abstrato que substitui o substantivo tênis na oração seguinte."
        ],
        "A cronologia precisa ('em 12 de janeiro... no dia 15...') evidencia que o defeito surgiu poucos dias após a compra, configurando vício de fabricação."
    ),
    # Q28 (E)
    (
        "Por que o consumidor não deve assinar um termo de quitação sem antes verificar se o produto consertado funciona?",
        [
            "Porque os termos de quitação só podem ser assinados em presença de juízes federais.",
            "Porque assinar documentos em balcões de atendimento é proibido pelas leis de trânsito.",
            "Porque o papel utilizado nos recibos fiscais desbota em contato com o calor do meio-dia.",
            "Porque os fornecedores exigem que todas as assinaturas sejam feitas com canetas de tinta azul.",
            "Porque ao assinar atestando que recebeu o bem em perfeitas condições, ele renuncia à reclamação imediata daquele defeito."
        ],
        "Assinar a quitação sem conferência impede a cobrança rápida de vícios persistentes, transferindo o ônus de nova queixa ao comprador."
    ),
    # Q29 (B)
    (
        "Em qual situação a reclamação do consumidor NÃO é respaldada pela legislação de proteção?",
        [
            "Quando a televisão nova apresenta faixas pretas na tela logo no primeiro dia de uso.",
            "Quando o próprio consumidor derruba o aparelho no chão e quebra a carcaça por mau uso evidente.",
            "Quando a empresa cobra taxa de entrega que não foi previamente informada no contrato de compra.",
            "Quando a prestadora de internet cancela o sinal sem que haja atraso no pagamento das faturas.",
            "Quando a loja online entrega um modelo de calçado diferente daquele selecionado no site."
        ],
        "O CDC não protege o consumidor contra defeitos decorrentes de negligência, queda ou mau uso comprovado pelo laudo da assistência técnica."
    ),
    # Q30 (D)
    (
        "Observe o vocativo: 'Ilustríssimo Senhor Gerente da Agência Central'. O adjetivo 'Ilustríssimo' cumpre a função de:",
        [
            "Ironizar a autoridade para mostrar que o cliente não tem medo de cobranças financeiras.",
            "Fazer propaganda de aparelhos eletrônicos vendidos em lojas de departamentos vizinhas.",
            "Expressar carinho afetivo semelhante ao tratamento dispensado a membros da própria família.",
            "Manter o tratamento protocolar solene de respeito exigido nas correspondências administrativas.",
            "Substituir o cabeçalho de local e data que foi esquecido na primeira linha do texto."
        ],
        "'Ilustríssimo' é o qualificativo cerimonioso tradicional associado ao pronome de tratamento 'Vossa Senhoria' em comunicações formais."
    ),
    # Q31 (B)
    (
        "Considere: Um cidadão redige reclamação à companhia de água relatando vazamento na rua. Qual é o papel da ouvidoria?",
        [
            "Ignorar a solicitação por considerar que a água potável que escorre na calçada pertence à chuva.",
            "Registrar o protocolo, cobrar a equipe técnica de reparos e prestar esclarecimentos formais ao usuário.",
            "Cobrar daquele morador o custo total da água que se perdeu antes do fechamento do registro.",
            "Processar o cidadão por ter fotografado o cano rompido sem a devida autorização judicial.",
            "Transferir a responsabilidade do conserto hidráulico para as crianças que estudam no bairro."
        ],
        "A ouvidoria pública tem o dever institucional de encaminhar a demanda aos setores operacionais e dar retorno formal ao reclamante."
    ),
    # Q32 (D)
    (
        "Em 'Anexo a esta correspondência, encaminho as cópias dos comprovantes e das fotos'. O termo 'Anexo':",
        [
            "Contém erro de concordância nominal, pois deveria estar no plural masculino.",
            "Funciona como conjunção subordinativa que expressa ideia de causa acidental.",
            "É um vocativo que convoca a atenção dos advogados da empresa fornecedora.",
            "Atua como adjetivo concordando com o termo masculino singular implícito ('o arquivo/documento anexo') ou como advérbio cristalizado.",
            "Deve ser eliminado da frase por ser uma palavra proibida na redação oficial de cartas."
        ],
        "Na redação epistolar, recomenda-se a locução adverbial invariável 'em anexo' ou o adjetivo concordante ('anexas as cópias')."
    ),
    # Q33 (A)
    (
        "Por que é fundamental que a carta de reclamação traga um relato cronológico e ordenado dos acontecimentos?",
        [
            "Para permitir que o leitor compreenda a sucessão temporal dos fatos e a evolução do problema sem confusão.",
            "Porque os sistemas de inteligência artificial das empresas só leem textos escritos em ordem alfabética.",
            "Para que o documento pareça um romance policial de suspense que prende a atenção do diretor da loja.",
            "Para preencher as folhas de papel com muitas linhas e demonstrar cansaço visual aos funcionários.",
            "Porque a constituição proíbe a inversão de orações em cartas destinadas a órgãos públicos federais."
        ],
        "A clareza cronológica facilita a análise técnica da queixa pelos analistas da ouvidoria, agilizando a localização dos erros."
    ),
    # Q34 (C)
    (
        "Assinale a alternativa que apresenta um argumento baseado em fato e não em julgamento emotivo:",
        [
            "Essa empresa tem um atendimento horrível e todos os seus atendentes são antipáticos.",
            "Eu fiquei extremamente chateado com o que aconteceu no dia da festa de aniversário.",
            "O produto foi enviado à assistência técnica em três de abril e até hoje, dia vinte de maio, não retornou.",
            "Vocês deveriam ter vergonha de colocar aparelhos de plástico de baixa qualidade à venda.",
            "Tenho certeza de que ninguém nesta cidade gosta de comprar nessa loja de departamentos."
        ],
        "A contagem objetiva de dias úteis com datas precisas atesta a violação do prazo legal de 30 dias do artigo 18 do CDC sem juízos emotivos."
    ),
    # Q35 (E)
    (
        "O que o consumidor deve solicitar caso o vício de um produto não seja sanado no prazo máximo de 30 dias?",
        [
            "O fechamento imediato da fábrica e a prisão de todos os funcionários da montadora.",
            "A doação do produto danificado para um museu de aparelhos eletrônicos antigos.",
            "O pagamento de uma indenização de um milhão de reais por perdas financeiras.",
            "A publicação de um anúncio de desculpas em todas as emissoras de rádio do estado.",
            "A substituição do produto por outro novo, a restituição imediata da quantia paga ou o abatimento proporcional do preço."
        ],
        "O artigo 18, § 1º do CDC confere expressamente essa tríplice escolha ao consumidor caso o conserto não ocorra em até 30 dias."
    ),
    # Q36 (C)
    (
        "Considere: Em uma carta de reclamação, o autor utiliza a expressão 'data venia' repetidamente sem explicar o sentido. A escolha é:",
        [
            "Excelente, pois o uso de expressões em latim impressiona o atendente da loja física.",
            "Obrigatória em todas as correspondências enviadas a empresas de transporte público.",
            "Inadequada, pois a comunicação cidadã deve ser clara, direta e acessível, evitando pedantismo jurídico inútil.",
            "Um modelo que deve ser ensinado às crianças da Educação Infantil em aulas de redação.",
            "Uma exigência do Código de Defesa do Consumidor para deferimento de processos."
        ],
        "O jargão forense pedante afasta a clareza; a redação cidadã preza pela concisão e pela simplicidade na exposição dos direitos."
    ),
    # Q37 (E)
    (
        "Qual é a postura esperada de uma Ouvidoria moderna ao responder à carta de reclamação de um cidadão?",
        [
            "Enviar uma resposta padronizada e automática que ignora todos os argumentos da carta.",
            "Processar o cidadão por calúnia por ter apontado falhas na prestação do serviço municipal.",
            "Telefonar para o reclamante durante a madrugada para informar que a queixa foi cancelada.",
            "Publicar o nome e o documento do morador em redes sociais para que a comunidade o critique.",
            "Apresentar resposta motivada, técnica, clara e com prazos concretos de solução para o impasse."
        ],
        "A resposta da ouvidoria deve ser conclusiva e fundamentada, demonstrando respeito ao usuário e prestando contas das providências adotadas."
    ),
    # Q38 (B)
    (
        "Em 'Solicito a imediata religação do fornecimento de energia, tendo em vista que a fatura foi quitada em dez de maio'. O conector 'tendo em vista' exprime:",
        [
            "Condição incerta para que a energia volte à residência.",
            "Causa e justificativa legal fundamentada para a exigência de religação.",
            "Tempo futuro que só se cumprirá no encerramento do próximo ano.",
            "Concessão que autoriza a concessionária a cortar a luz dos vizinhos.",
            "Modo apressado com que os eletricistas realizam serviços em postes."
        ],
        "A locução conjuntiva causal 'tendo em vista que' introduz a prova de quitação que desautoriza o corte indevido do serviço essencial."
    ),
    # Q39 (D)
    (
        "Por que as reclamações em plataformas públicas digitais (consumidor.gov.br) têm alcançado altos índices de resolução?",
        [
            "Porque as empresas recebem dinheiro do governo sempre que devolvem produtos novos.",
            "Porque os clientes são obrigados a pagar taxas judiciais para postar suas dúvidas no site.",
            "Porque os diretores das empresas temem a prisão em regime fechado após cada comentário.",
            "Porque as empresas são monitoradas publicamente por índices de resolutividade, zelando por sua reputação no mercado.",
            "Porque o site substitui todos os funcionários humanos por juízes de direito concursados."
        ],
        "A visibilidade pública dos índices de solução cria forte incentivo reputacional para que as marcas resolvam os conflitos com agilidade."
    ),
    # Q40 (A)
    (
        "Ao finalizar a carta com 'Na certeza de contar com vossa costumeira atenção e presteza', o autor emprega:",
        [
            "Uma fórmula de polidez diplomática que reforça o respeito mútuo e a expectativa de solução pacífica.",
            "Uma ameaça velada que avisa aos atendentes que a polícia invadirá a empresa no dia seguinte.",
            "Uma oração subordinada adjetiva restritiva sem conectivo que comete falha gramatical culta.",
            "Um poema parnasiano que rima as palavras atenção e presteza para impressionar a ouvidoria.",
            "Um termo expletivo que deve ser banido de qualquer texto produzido por cidadãos maiores de idade."
        ],
        "Essa fórmula clássica de polidez encerra a carta reiterando a confiança civilizada na competência e no profissionalismo da instituição."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: 'Comprei um refrigerador por mil e quinhentos reais. O motor parou no dia seguinte. Exijo um aparelho novo ou meu dinheiro de volta com base no artigo 18 do CDC'. A argumentação é:",
        [
            "Inadequada, pois o consumidor deveria esperar seis meses antes de procurar a assistência técnica.",
            "Ilegal, porque o CDC não permite devolução de valores em dinheiro sob nenhuma hipótese.",
            "Confusa e emotiva, pois não informa o preço nem cita os artigos de proteção ao comprador.",
            "Sólida, precisa e fundamentada: relata o fato objetivo, quantifica o valor e ampara o pedido na lei.",
            "Frágil, porque faltou incluir poemas líricos sobre a conservação de alimentos perecíveis."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A estrutura do parágrafo é concisa, direta e destituída de adjetivação raivosa inútil; traz dados objetivos (compra, valor em reais por extenso e defeito imediato).\n>\n"
            "> - **Etapa 2:** O pedido apoia-se explicitamente na alternativa legal que a legislação assegura ao consumidor lesado por vício de produto, configurando argumentação formal exemplar."
        )
    ),
    # Q42 (A)
    (
        "Considere: Um morador escreve à ouvidoria sobre buracos na rua e conclui: 'Se não taparem isso hoje, vou quebrar a prefeitura'. Essa conduta:",
        [
            "Descaracteriza a carta como instrumento de cidadania e pode configurar crime de ameaça e desacato.",
            "É um exemplo sublime de coragem cívica que deve ser aplaudido por toda a sociedade do município.",
            "Garante que os caminhões de asfalto cheguem à rua em menos de trinta minutos após a leitura.",
            "Segue as orientações do Código de Trânsito Brasileiro sobre manutenção preventiva de calçadas.",
            "Substitui a necessidade de abertura de protocolos formais perante a ouvidoria municipal."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A manifestação extrapola a cobrança de serviços públicos e descamba para a ameaça expressa de dano ao patrimônio coletivo e violência física.\n>\n"
            "> - **Etapa 2:** O ato anula a legitimidade do pedido, autoriza o descarte formal da queixa pela ouvidoria e expõe o autor a sanções penais por crime contra a administração pública."
        )
    ),
    # Q43 (C)
    (
        "Observe: 'A empresa cobrou cinquenta reais a mais na fatura sem explicação. O artigo 42 do CDC garante a repetição do indébito em dobro'. O consumidor deve exigir:",
        [
            "Cinquenta reais sem juros nem correção monetária de inflação.",
            "Uma cesta básica de alimentos doada para o fundo comunitário da cidade.",
            "Cem reais devidamente corrigidos, que corresponde ao dobro do valor indevidamente cobrado.",
            "O cancelamento definitivo de todas as linhas telefônicas de seus vizinhos de prédio.",
            "A gratuidade total do serviço de internet pelos próximos dez anos ininterruptos."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O artigo 42, parágrafo único do CDC estabelece que a cobrança indevida de valores gera direito à restituição em dobro do valor pago a mais.\n>\n"
            "> - **Etapa 2:** Cobrados indevidamente 50 reais (cinquenta reais), o consumidor tem o respaldo legal para exigir o dobro (100 reais, escrito como cem reais), acrescido de correção monetária e juros."
        )
    ),
    # Q44 (E)
    (
        "Em 'Vossa Senhoria certamente reconhecereis a procedência de nosso apelo'. Qual é o desvio gramatical da frase?",
        [
            "O adjetivo procedência deveria estar no plural masculino neutro.",
            "O pronome possessivo nosso só pode ser utilizado em correspondências familiares.",
            "O vocábulo apelo é considerado gíria de baixa calibração na língua culta.",
            "O advérbio certamente deveria vir isolado por dois pontos de interrogação.",
            "O pronome de tratamento 'Vossa Senhoria' rege verbo na 3ª pessoa ('reconhecerá') e não na 2ª do plural ('reconhecereis')."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Pronomes de tratamento, embora se refiram à segunda pessoa do discurso (com quem se fala), exigem a concordância gramatical com a terceira pessoa.\n>\n"
            "> - **Etapa 2:** A flexão verbal 'reconhecereis' pertence à 2ª pessoa do plural (vós); a forma correta é 'Vossa Senhoria certamente reconhecerá'."
        )
    ),
    # Q45 (B)
    (
        "Considere: Um pacote de biscoitos de duzentos gramas informa que tem duzentos gramas, mas a balança do consumidor acusa cento e vinte gramas. O fato configura:",
        [
            "Uma ilusão de óptica provocada pela luz artificial das lâmpadas da cozinha.",
            "Vício de quantidade e publicidade enganosa sobre o peso líquido do produto alimentício.",
            "Um procedimento comum da indústria que desconta o peso do ar da embalagem plástica.",
            "Uma falha na calibração de todos os aparelhos de pesagem do território nacional.",
            "Uma infração de trânsito regulamentada pelo departamento estadual de rodovias."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O produto exibe discrepância expressiva entre a informação do rótulo e a pesagem material conferida na balança.\n>\n"
            "> - **Etapa 2:** O artigo 19 do CDC tipifica essa conduta como vício de quantidade, assegurando ao consumidor a complementação do peso, a troca imediata ou a restituição do valor pago."
        )
    ),
    # Q46 (E)
    (
        "Observe: Um passageiro envia queixa sobre atrasos e escreve: 'A impontualidade é crônica, conforme provam os cinco bilhetes com horários anexados'. O recurso probatório:",
        [
            "Demonstra que o usuário é uma pessoa desocupada que coleciona passagens velhas.",
            "Viola a lei de proteção de dados ao exibir o número de série dos bilhetes de papel.",
            "Comprova que o serviço de transporte urbano é pontual e exemplar em todos os horários.",
            "Deveria ter sido substituído por depoimentos anônimos de passageiros que desceram do ônibus.",
            "Conecta a tese de falha contínua a provas materiais incontestáveis, blindando a reclamação contra negativas vagas."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A alegação de que a falha não é acidental ('impontualidade crônica') exige demonstração de reiteração no tempo.\n>\n"
            "> - **Etapa 2:** Anexar os bilhetes marcados comprova a materialidade do descumprimento sucessivo de horários, impedindo que a concessionária alegue caso fortuito isolado."
        )
    ),
    # Q47 (B)
    (
        "Em uma carta sobre poluição sonora, o morador cita o número da Lei do Silêncio municipal e os decibéis medidos por aplicativo. O procedimento:",
        [
            "Comete abuso de poder ao assumir funções exclusivas dos delegados de polícia civil.",
            "Qualifica a denúncia com precisão técnica e base legal, facilitando a fiscalização dos fiscais urbanos.",
            "Deveria ser evitado, pois textos enviados à ouvidoria devem conter apenas desabafos poéticos.",
            "Comprova que o reclamante possui formação de engenheiro acústico de grandes estúdios.",
            "Anula a obrigação da prefeitura de vistoriar o estabelecimento comercial denunciado."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A citação da norma legal combinada com a medição empírica de ruído tira a queixa da esfera do incômodo subjetivo pessoal.\n>\n"
            "> - **Etapa 2:** O dado concreto orienta os fiscais de postura municipal para o tipo de infração e os limites violados, agilizando a vistoria in loco e a aplicação de sanções cabíveis."
        )
    ),
    # Q48 (D)
    (
        "Considere: Um cliente compra um curso online e desiste no quinto dia. A empresa recusa a devolução do dinheiro. O artigo 49 do CDC estabelece:",
        [
            "Que cursos pela internet não possuem direito de arrependimento em nenhuma hipótese legal.",
            "Que o consumidor só pode desistir se o computador utilizado na matrícula for devolvido à loja.",
            "Que o prazo de arrependimento é de apenas vinte e quatro horas a contar da emissão do boleto.",
            "O direito de arrependimento no prazo de sete dias para compras fora do estabelecimento físico, com devolução integral e imediata dos valores.",
            "Que a empresa tem o direito de cobrar uma multa rescisória de noventa por cento sobre o valor pago."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O artigo 49 do CDC protege o consumidor nas compras realizadas à distância (internet, catálogo ou telefone) pelo direito de reflexão.\n>\n"
            "> - **Etapa 2:** Tendo desistido no 5º dia (dentro do prazo legal de 7 dias), o consumidor tem direito à rescisão contratual com restituição total e corrigida de tudo o que pagou."
        )
    ),
    # Q49 (A)
    (
        "Analise: 'Pelo exposto, solicitamos que vossa senhoria intervenha junto ao setor competente'. Sendo a destinatária mulher, o adjetivo do pronome:",
        [
            "Permanece na forma feminina 'vossa senhoria', pois a forma do pronome não varia com o sexo da autoridade.",
            "Deve ser modificado compulsoriamente para 'vossa excelência senhora' na norma culta.",
            "Passa a exigir verbos flexionados no infinitivo pessoal plural em todas as orações.",
            "Exige que o adjetivo competente seja flexionado no grau superlativo absoluto.",
            "Proíbe a inclusão de preposições antes do substantivo feminino setor."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O pronome de tratamento 'Vossa Senhoria' é uma locução nominal fixa; sua estrutura morfológica não se altera conforme o gênero do destinatário.\n>\n"
            "> - **Etapa 2:** Apenas os adjetivos que a ele se referem no predicativo flexionam-se para harmonizar com o sexo da pessoa (ex: 'Vossa Senhoria foi atenciosa')."
        )
    ),
    # Q50 (C)
    (
        "Observe: Em uma carta de reclamação, o autor usa letra minúscula em 'curitiba, 10 de maio' e assina apenas 'um cidadão revoltado'. O texto comete:",
        [
            "Uso exemplar de anonimato cívico protegido pelos códigos de direito internacional.",
            "Uma inovação estilística contemporânea recomendada para postagens rápidas de internet.",
            "Desvios graves da norma culta e vício de anonimato, que impede a formalização do processo administrativo.",
            "Uma figura de sintaxe poética que demonstra a universalidade dos cidadãos da metrópole.",
            "Uma exigência das diretrizes de segurança da informação para correspondências epistolares."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Substantivos próprios que denominam municípios exigem inicial maiúscula ('Curitiba') na norma-padrão.\n>\n"
            "> - **Etapa 2:** A vedação constitucional ao anonimato (Art. 5º, IV) e as regras processuais das ouvidorias exigem identificação expressa do reclamante para que a queixa tenha trâmite legal."
        )
    ),
    # Q51 (A)
    (
        "Considere: Um consumidor compra um tênis com defeito na costura. A loja afirma que 'não troca produtos comprados em liquidação'. Essa alegação da loja é:",
        [
            "Completamente ilegal e abusiva, pois produtos em liquidação mantêm integralmente a garantia legal contra vícios ocultos ou de fabricação.",
            "Válida e amparada pelo Código Civil, que desobriga garantias em promoções comerciais.",
            "Uma norma municipal que se sobrepõe a qualquer lei federal de proteção ao consumidor.",
            "Correta apenas se o consumidor não tiver assinado o livro de presença da loja física.",
            "Permitida desde que o desconto no preço tenha sido superior a cinquenta por cento."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A redução promocional de preços não desobriga o fornecedor de entregar produtos em condições de uso adequadas e sem defeitos ocultos.\n>\n"
            "> - **Etapa 2:** O CDC estabelece que a garantia legal é norma de ordem pública inderrogável pela vontade da loja; o cartaz 'não trocamos promoção' é cláusula nula perante a lei."
        )
    ),
    # Q52 (B)
    (
        "Analise: 'O prestador de serviços cobrou oitenta reais a título de taxa de visita sem avisar o cliente antes de executar o reparo'. O CDC determina que:",
        [
            "Taxas surpresas são permitidas desde que os profissionais trabalhem aos domingos.",
            "É direito básico do consumidor receber orçamento prévio e detalhado, sendo vedada qualquer cobrança sem autorização expressa.",
            "O cliente deve pagar o dobro do valor exigido para valorizar o trabalho manual dos técnicos.",
            "O prestador pode reter os documentos pessoais do cliente até o pagamento em moeda corrente.",
            "As assistências técnicas têm autorização legal para cobrar visitas em qualquer valor arbitrário."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O artigo 40 do CDC obriga o fornecedor de serviços a entregar orçamento prévio discriminando valores de mão de obra e materiais.\n>\n"
            "> - **Etapa 2:** Cobranças sem consentimento prévio do consumidor configuram prática abusiva (Art. 39 do CDC), desonerando o cliente de taxas não contratadas expressamente."
        )
    ),
    # Q53 (D)
    (
        "Observe: Um passageiro relata que o trem quebrou e ele ficou preso por três horas em um túnel escuro e sem ar condicionado. O pedido de reparação pode incluir:",
        [
            "A doação dos trilhos de aço da ferrovia para os passageiros que estavam no vagão.",
            "O cancelamento das aulas escolares de todos os colégios da região metropolitana.",
            "A nomeação daquele passageiro para o cargo de diretor geral da concessionária pública.",
            "A devolução da tarifa da passagem e a apuração de danos morais pelos transtornos e riscos à integridade física.",
            "Uma viagem de turismo gratuita para qualquer país da América do Norte com despesas pagas."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O descumprimento do contrato de transporte somado ao confinamento em ambiente insalubre e perigoso atinge direitos da personalidade do usuário.\n>\n"
            "> - **Etapa 2:** A via administrativa ou judicial permite a cobrança combinada de ressarcimento material da passagem e indenização por danos morais diante da grave negligência operacional."
        )
    ),
    # Q54 (C)
    (
        "Considere: Em uma carta de reclamação, o cidadão escreve: 'Diante do exposto, solicito que seja consertado o buraco na rua'. A oração 'que seja consertado o buraco' atua como:",
        [
            "Oração coordenada sindética explicativa que elogia os serviços de pavimentação.",
            "Oração subordinada substantiva apositiva com verbo no tempo pretérito perfeito.",
            "Oração subordinada substantiva objetiva direta, completando o sentido transitivo do verbo 'solicito'.",
            "Oração subordinada adverbial causal que indica o motivo do rompimento do asfalto.",
            "Oração subordinada adjetiva restritiva que qualifica o substantivo masculino asfalto."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O verbo da oração principal é 'solicito', que atua como transitivo direto (solicito o quê?).\n>\n"
            "> - **Etapa 2:** A oração iniciada pela conjunção integrante 'que' funciona sintaticamente como complemento direto do verbo pedir, exercendo o papel de oração subordinada substantiva objetiva direta."
        )
    ),
    # Q55 (E)
    (
        "Observe: Um condomínio envia carta à prefeitura solicitando poda de galhos com risco de queda sobre pedestres. A carta deve anexar:",
        [
            "O comprovante de votação de todos os moradores do prédio nas últimas eleições presidenciais.",
            "A relação de livros literários lidos pelas crianças do condomínio durante as férias de verão.",
            "O recibo de compra de motosserras elétricas adquiridas pela comissão de moradores.",
            "Um poema parnasiano descrevendo a beleza das folhas verdes que caem no outono.",
            "Fotografias claras que comprovem a inclinação perigosa dos galhos e a proximidade da fiação elétrica."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Reivindicações relativas a riscos iminentes à segurança coletiva demandam elementos probatórios visuais e periciais imediatos.\n>\n"
            "> - **Etapa 2:** A inclusão de fotografias nítidas dos galhos instáveis sobre os fios elétricos atesta a urgência fática do corte preventivo perante a secretaria de meio ambiente."
        )
    ),
    # Q56 (E)
    (
        "Em 'A empresa se recusa a cumprir a garantia, o que nos obriga a acionar a via judicial'. Como se justifica a formalidade desse encerramento?",
        [
            "Trata-se de uma ofensa pessoal contra os advogados da empresa que atuam no tribunal.",
            "É uma confissão de culpa do consumidor que admite ter quebrado o aparelho por descuido.",
            "Representa uma brincadeira cômica para fazer o atendente rir no final da tarde de trabalho.",
            "Mostra que o consumidor não possui dinheiro para pagar as custas dos processos em juízo.",
            "Assinala com firmeza cívica que, frustrada a via pacífica de negociação, o cidadão exercerá seu direito constitucional de petição perante a Justiça."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A tentativa prévia de composição amigável esgotou-se diante da recusa recalcitrante da empresa fornecedora.\n>\n"
            "> - **Etapa 2:** Notificar formalmente que a demanda será levada ao Poder Judiciário constitui exercício regular de direito (Art. 5º, XXXV da CF), marcando o encerramento do diálogo administrativo com sobriedade."
        )
    ),
    # Q57 (D)
    (
        "Analise: 'Requeiro a devolução da quantia de cem reais paga indevidamente na fatura do mês anterior'. A redação atende à norma-padrão porque:",
        [
            "Utiliza versos rimados que facilitam a leitura das contas pelos diretores financeiros.",
            "Omite o nome do banco para evitar que a instituição seja processada por cobrança vexatória.",
            "Substitui todas as regras de pontuação sintática por letras garrafais maiúsculas.",
            "Emprega o verbo 'Requeiro' com precisão, indica o valor exato por extenso e aponta a causa com clareza.",
            "Proíbe a inclusão de comprovantes bancários na pasta de anexos da ouvidoria pública."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O verbo 'requerer' é o termo técnico adequado da tradição administrativa para formular pedidos formais perante o poder público ou concessionárias.\n>\n"
            "> - **Etapa 2:** A quantia em dinheiro encontra-se escrita por extenso ('cem reais') com supressão correta do símbolo cifrado, delimitando com exatidão a extensão da reparação patrimonial."
        )
    ),
    # Q58 (C)
    (
        "Considere: Um cidadão redige uma reclamação em nome de seu vizinho idoso acamado que não sabe ler nem escrever. O documento deve:",
        [
            "Inventar uma assinatura falsa para enganar os servidores da ouvidoria municipal.",
            "Exigir que o idoso compareça pessoalmente à sede da prefeitura para prestar depoimento oral.",
            "Trazer a qualificação do idoso representado, com assinatura a rogo e instrumento formal de representação ou assistência legal.",
            "Ser descartado imediatamente, pois pessoas idosas não possuem direito de reclamar na vida pública.",
            "Cobrar taxa de honorários advocatícios da família do vizinho pelo trabalho de redação da carta."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O analfabetismo ou a incapacidade física momentânea de assinar não anulam o exercício pleno da cidadania nem os direitos do consumidor idoso.\n>\n"
            "> - **Etapa 2:** A ordem jurídica prevê a assinatura a rogo (a pedido) perante duas testemunhas ou procuração com poderes específicos, assegurando a validade formal do pedido em favor do cidadão vulnerável."
        )
    ),
    # Q59 (B)
    (
        "Observe: 'A ouvidoria respondeu que o prazo de conserto é de até dez dias úteis e informou o número da ordem de serviço'. Essa resposta demonstra:",
        [
            "Desprezo e descaso com a reclamação do usuário que exigia resposta em cinco minutos.",
            "Atuação republicana e transparente da Ouvidoria, prestando contas e fixando marco temporal fiscalizável para a solução.",
            "Que a prefeitura não possui funcionários suficientes para atender os moradores da zona sul.",
            "Uma tentativa de enganar a população por meio de prazos fictícios desprovidos de respaldo legal.",
            "Que os canais de ouvidoria só atendem pedidos formulados por empresas privadas multinacionais."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A resposta institucional formaliza o recebimento da demanda e vincula a administração a um número rastreável de controle interno ('ordem de serviço').\n>\n"
            "> - **Etapa 2:** O estabelecimento de um prazo determinado em dias úteis confere previsibilidade e transparência ao cidadão, permitindo que ele audite o cumprimento do compromisso."
        )
    ),
    # Q60 (A)
    (
        "Ao aprender a redigir Cartas de Reclamação formais no 7º ano do Ensino Fundamental, o estudante desenvolve competências para:",
        [
            "Exercer ativamente a cidadania, argumentar com base em leis e dados concretos e defender direitos na vida pública democrática.",
            "Aprender a xingar pessoas e autoridades na internet sem deixar rastros nos servidores digitais.",
            "Decorar nomes de empresas que vendem produtos importados para comprar calçados em liquidação.",
            "Recusar o diálogo pacífico e promover o vandalismo contra prédios públicos em manifestações de rua.",
            "Substituir o estudo de gramática e literatura por leitura de panfletos comerciais de propaganda."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O trabalho pedagógico com gêneros epistolares do campo da vida pública mobiliza habilidades essenciais da BNCC (EF67LP16, EF67LP17, EF69LP20).\n>\n"
            "> - **Etapa 2:** Essa aprendizagem emancipa o estudante como sujeito de direitos, capacitando-o a transformar a indignação silenciosa em ação argumentativa fundamentada, respeitosa e transformadora."
        )
    )
]

print(f"Total de questões carregadas: {len(raw_questions)}")
assert len(raw_questions) == 60, f"Esperado 60, obtido {len(raw_questions)}"

# Check pairwise similarity of questions before generation
high_similarity = []
for i in range(len(raw_questions)):
    for j in range(i + 1, len(raw_questions)):
        q1_txt = raw_questions[i][0]
        q2_txt = raw_questions[j][0]
        ratio = difflib.SequenceMatcher(None, q1_txt, q2_txt).ratio()
        if ratio >= 0.55:
            high_similarity.append((ratio, i + 1, j + 1, q1_txt, q2_txt))

if high_similarity:
    print(f"AVISO: Encontrados {len(high_similarity)} pares com similaridade >= 55%:")
    for r, q1, q2, t1, t2 in high_similarity:
        print(f"  Ratio {r:.1%}: Q{q1} vs Q{q2}")
        print(f"    Q{q1}: {t1}")
        print(f"    Q{q2}: {t2}")
else:
    print("Diversidade temática excelente! Nenhum par com similaridade >= 55%.")

# Check prefix repetition
prefixos = {}
for idx, (enunc, _, _) in enumerate(raw_questions):
    words = enunc.split()
    if len(words) >= 3:
        pref = " ".join([re.sub(r'[^\w\s]', '', w).lower() for w in words[:3]])
        prefixos[pref] = prefixos.get(pref, 0) + 1

max_pref = max(prefixos.values())
print(f"Máximo de repetições de prefixo de 3 palavras: {max_pref} (limite: 6)")
for p, c in prefixos.items():
    if c > 4:
        print(f"  Prefixo frequente ({c}x): '{p}'")

# Check length of questions and alternatives
for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    if len(enunc) > 420:
        print(f"ALERTA: Q{q_num:02d} enunciado com {len(enunc)} caracteres (> 420)")
    for alt_idx, alt in enumerate(alts):
        if len(alt) > 210:
            print(f"ALERTA: Q{q_num:02d} alt {chr(97+alt_idx)}) com {len(alt)} caracteres (> 210)")

header = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo de Atuação na Vida Pública"
objeto_de_conhecimento: "A Carta de Reclamação, a Defesa do Consumidor e os Canais de Ouvidoria Cidadã: Reivindicação, Estrutura Epistolar Formal e Fundamentação Jurídica"
habilidades: "EF67LP16, EF67LP17, EF69LP20"
ebook_fonte: "ef67lp16-ef67lp17-carta-reclamacao.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: A Carta de Reclamação e os Canais de Ouvidoria Cidadã

"""

body = []

for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    gab = gabaritos[idx]
    
    if q_num == 1:
        body.append("## Nível Básico (Questões 01 a 20)\n\n")
    elif q_num == 21:
        body.append("## Nível Intermediário (Questões 21 a 40)\n\n")
    elif q_num == 41:
        body.append("## Nível Difícil (Questões 41 a 60)\n\n")
        
    dif = "basico" if q_num <= 20 else ("intermediario" if q_num <= 40 else "dificil")
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP16 | dificuldade: {dif} | objeto: campo-vida-publica-carta-reclamacao-ouvidoria -->\n"
    body.append(tag)
    body.append(f"### Questão {q_num:02d}\n\n")
    body.append(f"{enunc}\n\n")
    
    for alt_letter, alt_text in zip("abcde", alts):
        body.append(f"{alt_letter}) {alt_text}\n")
    body.append("\n")
    
    body.append(f"> **Gabarito:** {gab}\n>\n")
    if q_num <= 40:
        body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
    else:
        body.append(f"> **Resolução:** {res}\n\n")

footer = """## Referências Bibliográficas

1. BRASIL. [Código de Defesa do Consumidor (1990)]. **Lei nº 8.078, de 11 de setembro de 1990**. Brasília, DF: Presidência da República, 1990.
2. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
3. DIONISIO, Angela Paiva; MACHADO, Anna Rachel; BEZERRA, Maria Auxiliadora (Org.). **Gêneros Textuais e Ensino**. 4. ed. Rio de Janeiro: Lucerna, 2005.
4. GARCIA, Othon M. **Comunicação em Prosa Moderna**. 27. ed. Rio de Janeiro: Editora FGV, 2010.
5. KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. **Ler e Escrever: Estratégias de Produção Textual**. 2. ed. São Paulo: Contexto, 2011.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 13!")
