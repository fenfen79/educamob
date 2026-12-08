# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 14
Tema: Textos Reivindicatórios e de Mobilização: Manifesto Cívico, Abaixo-Assinado e Petição
Habilidades: EF89LP17, EF89LP19, EF89LP20
"""
import re
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-14-textos-reivindicatorios-manifesto-peticao/ebooks/ef89lp17-ef89lp20-manifesto-peticao-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo de Atuação na Vida Pública"
objeto_de_conhecimento: "Textos Reivindicatórios e de Mobilização: Manifesto Cívico, Abaixo-Assinado, Petição Pública Online e Proposta de Intervenção Social"
habilidades: "EF89LP17, EF89LP19, EF89LP20"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef89lp17-ef89lp20-manifesto-peticao.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Constituição da República Federativa do Brasil de 1988. Brasília: Senado Federal, 1988; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010; MARCUSCHI, Luiz Antônio. Produção Textual, Análise de Gêneros e Compreensão. São Paulo: Parábola Editorial, 2008."
---

# Banco de Exercícios: Textos Reivindicatórios e Cidadania Ativa

"""

questions_data = [
    # --- BÁSICOS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a finalidade principal de um abaixo-assinado elaborado por uma comunidade?",
        "Solicitar formalmente a uma autoridade competente a resolução de um problema coletivo.",
        "Comemorar o aniversário do diretor da escola com poemas e mensagens de agradecimento.",
        "Vender ingressos de teatro para arrecadar recursos destinados a viagens de turismo.",
        "Registrar a lista de compras de materiais de escritório para a secretaria do colégio.",
        "Publicar notas de rodapé sobre acontecimentos históricos do século dezenove no país.",
        "O abaixo-assinado tem caráter reivindicatório e dirige-se a autoridades públicas para demandar providências."
    ),
    (
        2, "basico",
        "A quem deve ser dirigido o vocativo de um abaixo-assinado escolar que pede reforma na quadra esportiva?",
        "À autoridade institucional competente, como o diretor da escola ou secretário de educação.",
        "Ao líder de torcida da equipe de futebol do bairro vizinho ao prédio do colégio.",
        "Aos autores de livros didáticos que residam na mesma comarca estadual de ensino.",
        "Ao motorista do ônibus escolar que transporta os alunos nos turnos da manhã e tarde.",
        "Aos comerciantes de doces que vendem guloseimas na calçada em frente ao portão.",
        "O vocativo precisa identificar e qualificar com precisão o agente com poder legal para solucionar o pedido."
    ),
    (
        3, "basico",
        "O que diferencia fundamentalmente um manifesto cívico de um abaixo-assinado formal?",
        "O manifesto conclama a sociedade ampla para uma causa; o abaixo-assinado pede ações a um gestor específico.",
        "O manifesto é escrito apenas por crianças pequenas e o abaixo-assinado por idosos aposentados.",
        "O manifesto não pode ter assinaturas e o abaixo-assinado deve ser escrito todo em versos rimados.",
        "O abaixo-assinado é publicado em cadernos de entretenimento e o manifesto fica restrito a cartórios.",
        "O manifesto cobra mensalidades financeiras e o abaixo-assinado distribui medalhas de honra ao mérito.",
        "O manifesto visa à mobilização social e à declaração pública; o abaixo-assinado tem alvo administrativo delimitado."
    ),
    (
        4, "basico",
        "Qual elemento compõe obrigatoriamente a identificação dos signatários em um abaixo-assinado físico?",
        "Nome legível, número de documento oficial de identidade e a assinatura de cada cidadão.",
        "Apenas apelidos de redes sociais e números de telefones celulares sem código de área.",
        "A cor preferida dos participantes e a indicação do time de futebol de seu coração.",
        "O endereço de correio eletrônico comercial dos parentes mais velhos da família.",
        "A nota média obtida nas disciplinas de exatas no último ano letivo concluído.",
        "A identificação fidedigna com assinatura e documento assegura a autenticidade e validade cívica da petição."
    ),
    (
        5, "basico",
        "O que garante o Artigo 5º da Constituição Federal de 1988 em relação ao direito de petição?",
        "Assegura a todos o direito de peticionar aos poderes públicos em defesa de direitos ou contra abusos.",
        "Obriga os cidadãos a pagar altas taxas cartorárias para enviar cartas a prefeitos municipais.",
        "Exige a contratação compulsória de cinco advogados para redigir pedidos simples de asfalto.",
        "Proíbe que estudantes com menos de dezoito anos conversem sobre problemas de saneamento básico.",
        "Determina que todas as reivindicações de moradores sejam aprovadas em votação internacional.",
        "O direito constitucional de petição é universal, gratuito e dispensa a intermediação de patronos judiciais."
    ),
    (
        6, "basico",
        "Qual operador argumentativo introduz a justificativa da reivindicação em uma petição pública?",
        "Visto que.",
        "Contudo.",
        "Todavia.",
        "Embora.",
        "Ainda que.",
        "A locução conjuntiva causal 'visto que' fundamenta o pedido apresentando os motivos fáticos e legais da demanda."
    ),
    (
        7, "basico",
        "O que caracteriza a linguagem exigida em um texto reivindicatório formal?",
        "Clareza, impessoalidade, respeito formal e ausência de ofensas ou termos chulos.",
        "Ironias pesadas e ofensas diretas contra a vida pessoal da autoridade pública responsável.",
        "Uso exclusivo de gírias populares para que o texto pareça uma conversa descontraída de praia.",
        "Frases rimadas em estilo musical para divertir os assessores do gabinete da prefeitura.",
        "Emprego de letras coloridas e desenhos no lugar de palavras e argumentos organizados.",
        "A linguagem deve manter sobriedade, cortesia e firmeza argumentativa para garantir seriedade e acolhida."
    ),
    (
        8, "basico",
        "Qual é o papel da exposição de motivos no corpo de um abaixo-assinado comunitário?",
        "Relatar com dados concretos o problema que afeta a comunidade e comprovar a urgência da solução.",
        "Narrar lendas folclóricas da região para que os servidores públicos aprendam histórias antigas.",
        "Calcular a distância entre o bairro e a lua para demonstrar conhecimentos astronômicos avançados.",
        "Explicar a origem dos sobrenomes de cada morador que concordou em assinar o documento final.",
        "Listar o preço dos combustíveis praticados pelos postos vizinhos à avenida principal.",
        "A exposição fática e motivada fundamenta o pedido e convence o destinatário sobre a necessidade da intervenção."
    ),
    (
        9, "basico",
        "Como a internet ampliou o alcance das petições cívicas na sociedade contemporânea?",
        "Possibilitou a coleta rápida de milhares de apoios digitais e a ampla difusão de causas sociais em rede.",
        "Impediu que moradores de bairros periféricos participem de campanhas de solidariedade cidadã.",
        "Obrigou o encerramento de todas as associações comunitárias físicas que existiam nas cidades.",
        "Tornou obrigatório o pagamento de mensalidades em dinheiro para quem compartilha notícias comunitárias.",
        "Substituiu as leis federais por votações rápidas em vídeos de redes sociais sem debates formais.",
        "Plataformas digitais potencializam a mobilização em rede, democratizando a adesão a pautas cidadãs urgentes."
    ),
    (
        10, "basico",
        "Qual é o risco do chamado 'ativismo de clique' ou ciberativismo superficial?",
        "A ilusão de dever cívico cumprido ao assinar digitalmente sem realizar ações práticas de transformação.",
        "A cobrança automática de valores financeiros na conta de luz dos internautas que visitam os sites.",
        "A perda definitiva de acesso às redes de comunicação social por quem assina mais de cinco causas.",
        "A exigência de que os ativistas façam discursos em praças públicas antes de publicar mensagens curtas.",
        "O bloqueio imediato do aparelho celular por órgãos governamentais de segurança cibernética.",
        "O ativismo de clique pode esvaziar o engajamento concreto na vida real se não for acompanhado de ação efetiva."
    ),
    (
        11, "basico",
        "Qual expressão de fecho costuma encerrar respeitosamente um abaixo-assinado tradicional?",
        "Nestes termos, pedem e esperam deferimento.",
        "Um forte abraço e até a festa do próximo sábado.",
        "Esperamos que você não demore porque estamos zangados.",
        "Com votos de muitas vitórias no campeonato estadual.",
        "Por hoje é só e não esqueça de nos responder logo.",
        "O fecho tradicional 'Nestes termos, pede deferimento' sintetiza o pedido formal de acolhimento do pleito."
    ),
    (
        12, "basico",
        "Quem é o 'agente' na metodologia dos cinco elementos de uma proposta de intervenção social?",
        "A entidade, instituição ou autoridade que tem o dever e a competência para executar a medida.",
        "O estudante mais novo da turma que fica responsável por entregar a carta na portaria do prédio.",
        "O carteiro dos correios que entrega as correspondências postais nos bairros da comarca.",
        "O autor do dicionário onde os termos da proposta foram consultados durante a aula de redação.",
        "O fiscal de trânsito que multa motoristas por excesso de velocidade na avenida municipal.",
        "O agente social é o executor da intervenção cívica, devendo possuir atribuição legal e capacidade de ação."
    ),
    (
        13, "basico",
        "O que representa o 'meio ou modo' em uma proposta de intervenção para melhorar a merenda escolar?",
        "O recurso prático, mecanismo ou processo orçamentário por meio do qual a melhoria será implementada.",
        "O sabor preferido de sobremesa que as crianças gostariam de experimentar no início do outono.",
        "A quantidade de colheres de sopa necessárias para distribuir as porções de arroz no refeitório.",
        "O nome do programa de televisão sobre culinária internacional assistido pelos cozinheiros da escola.",
        "O trajeto percorrido a pé pelos fornecedores de verduras entre a feira central e a cozinha escolar.",
        "O meio ou modo especifica o instrumento e a via operacional pela qual a proposta sairá do papel."
    ),
    (
        14, "basico",
        "Qual elemento indica o 'efeito ou finalidade' em um texto de mobilização coletiva?",
        "O objetivo transformador que se almeja alcançar com a implantação concreta da providência requerida.",
        "O custo exato em centavos de cada folha de papel utilizada para imprimir a petição física assinada.",
        "O horário de expediente em que os servidores públicos costumam fazer pausas para o cafezinho matinal.",
        "A lista de assinantes da revista que concordaram em tirar fotos segurando cartazes na calçada.",
        "O número de lâmpadas fluorescentes que iluminam a sala do protocolo geral da secretaria municipal.",
        "O efeito ou finalidade define o impacto social positivo e a solução do problema almejada pelo coletivo."
    ),
    (
        15, "basico",
        "O que significa o 'detalhamento' nos elementos de uma proposta de intervenção cívica?",
        "A especificação detalhada, desdobramento ou exemplo prático que torna o plano claro e exequível.",
        "A repetição exata das mesmas palavras do parágrafo anterior com letras maiúsculas em negrito.",
        "A inclusão de desenhos abstratos nas margens do documento para preencher o espaço vazio da folha.",
        "O carimbo de autenticação do cartório colocado em todas as páginas do relatório de despesas.",
        "A lista de todos os telefones de emergência da cidade impressos em ordem alfabética no anexo.",
        "O detalhamento enriquece a proposta com dados de operacionalização que asseguram sua viabilidade real."
    ),
    (
        16, "basico",
        "Em qual suporte é comum encontrar manifestos cívicos produzidos por estudantes e artistas?",
        "Paredes de centros culturais, jornais estudantis, sítios eletrônicos e murais de escolas públicas.",
        "Embalagens plásticas de pacotes de arroz vendidos em supermercados atacadistas da capital.",
        "Comprovantes de pagamento de pedágio entregues aos motoristas em cabines de rodovias estaduais.",
        "Tabelas de horários de voos comerciais exibidas em telas digitais de saguões de aeroportos.",
        "Manuais de instalação de antenas parabólicas residenciais em bairros de cidades do interior.",
        "Manifestos circulam em mídias de grande visibilidade cidadã visando à sensibilização e debate coletivo."
    ),
    (
        17, "basico",
        "Por que um manifesto costuma empregar verbos na primeira pessoa do plural ('exigimos', 'lutamos')?",
        "Para conferir voz unificada ao grupo e demonstrar força e representatividade de um coletivo engajado.",
        "Porque o autor do texto esqueceu seu próprio nome e preferiu usar verbos no plural para disfarçar.",
        "Porque as regras de gramática proíbem o uso da primeira pessoa do singular em redações escolares.",
        "Para fingir que milhares de pessoas assinaram o manifesto mesmo que ninguém apoie a causa defendida.",
        "Para obrigar os leitores a ler o texto em voz alta cantando em coro nas dependências da biblioteca.",
        "A primeira pessoa do plural ('nós') corporifica a identidade coletiva e o sentimento de união em torno da causa."
    ),
    (
        18, "basico",
        "Qual é a importância da data e do local em um documento de abaixo-assinado comunitário?",
        "Situar temporalmente o pedido e comprovar em qual comunidade e momento histórico o fato ocorreu.",
        "Indicar a data de nascimento do funcionário mais jovem que recebeu o documento no protocolo geral.",
        "Permitir que a autoridade organize uma festa cívica no local assim que a reforma for concluída.",
        "Marcar o dia exato em que a prefeitura deixará de cobrar impostos territoriais no bairro residencial.",
        "Comprovar que o papel utilizado na redação foi fabricado no mesmo mês da entrega do requerimento.",
        "A contextualização espaciotemporal confere precisão jurídica e estabelece o marco inicial para cobranças."
    ),
    (
        19, "basico",
        "O que deve ser evitado em um abaixo-assinado que solicita melhorias no trânsito perto da escola?",
        "Linguagem acusatória infundada, boatos e expressões de desrespeito pessoal contra os governantes.",
        "Apresentação de dados estatísticos de acidentes e mapas com os pontos mais perigosos da via.",
        "Assinaturas de pais, professores e moradores que presenciaram os riscos diários dos alunos na travessia.",
        "Citação das leis de trânsito que garantem preferência de passagem para pedestres nas faixas.",
        "Indicação do endereço exato onde os quebra-molas ou semáforos deverão ser instalados pela equipe.",
        "A firmeza da reivindicação deve sustentar-se na verdade fática e na lei, evitando ataques pessoais indevidos."
    ),
    (
        20, "basico",
        "Qual é a função do título em um abaixo-assinado ou petição comunitária?",
        "Sintetizar com objetividade o objeto da reivindicação e o público envolvido na mobilização cívica.",
        "Contar uma anedota divertida para chamar a atenção dos servidores que abrem os envelopes na triagem.",
        "Ocultar o verdadeiro objetivo do documento para surpreender a autoridade no final do processo.",
        "Publicar uma charada para testar a agilidade de raciocínio lógico dos assessores do departamento.",
        "Apresentar a assinatura cifrada de todos os participantes que não quiseram revelar seus nomes.",
        "Um título claro situa imediatamente o leitor sobre a matéria e a legitimidade dos proponentes da causa."
    ),

    # --- INTERMEDIÁRIOS (Q21 a Q40) ---
    (
        21, "intermediario",
        "No fragmento 'Exigimos a imediata instalação de lombada eletrônica na Rua das Flores, tendo em vista o atropelamento de três estudantes neste semestre', a oração 'tendo em vista' expressa:",
        "Causa fática e motivação empírica comprovada que conferem urgência indiscutível à reivindicação.",
        "Condição hipotética improvável de que acidentes ocorram apenas durante as férias escolares de inverno.",
        "Finalidade decorativa que busca embelezar a redação formal do documento enviado à prefeitura.",
        "Concessão que anula a necessidade de obras viárias caso os motoristas prometam trafegar devagar.",
        "Conclusão de que os estudantes deveriam procurar outras rotas para chegar ao prédio do colégio.",
        "A locução 'tendo em vista' funciona como conector causal que fundamenta a petição em dados da realidade."
    ),
    (
        22, "intermediario",
        "Em um manifesto jovem contra o desperdício de água, lê-se: 'A inércia dos gestores condena o futuro dos nossos mananciais'. A palavra 'inércia' produz o efeito de sentido de:",
        "Omissão, passividade e falta de atitude prática das autoridades perante uma crise ecológica grave.",
        "Dedicação incansável e trabalho ininterrupto dos servidores públicos em favor do meio ambiente.",
        "Velocidade excessiva na aprovação de novos projetos de saneamento básico nas câmaras municipais.",
        "Habilidade técnica exemplar no tratamento químico das águas distribuídas para o consumo humano.",
        "Economia financeira responsável obtida com a diminuição de gastos desnecessários na gestão local.",
        "O vocábulo denuncia a paralisia e a negligência institucional perante a urgência das demandas da sociedade."
    ),
    (
        23, "intermediario",
        "Qual formulação apresenta os cinco elementos da proposta de intervenção de acordo com a técnica formal?",
        "A Secretaria Municipal de Educação (agente) deve reformar a biblioteca escolar (ação), por meio de verbas do Fundeb (meio), visando garantir acervo atualizado aos alunos (efeito), com aquisição de 500 novos títulos infanto-juvenis (detalhamento).",
        "Todos os cidadãos devem fazer coisas boas pela cidade de maneira justa para que a vida melhore muito no futuro próximo de acordo com o bom senso popular.",
        "O diretor do colégio precisa conversar com os alunos no pátio para que todos fiquem calmos durante as aulas de reforço aos finais de semana.",
        "Os governantes deveriam pensar com carinho nas necessidades dos jovens e providenciar reformas urgentes em todos os bairros da capital.",
        "A sociedade civil precisa se unir fortemente para exigir que nada falte aos estudantes nas escolas do município nos próximos anos.",
        "A alternativa reúne com precisão: agente, ação executável, meio/recurso, finalidade clara e detalhamento específico."
    ),
    (
        24, "intermediario",
        "Em 'Diante da omissão reiterada do poder executivo, conclamamos a comunidade a ocupar as sessões da câmara', o verbo 'conclamar' assume valor de:",
        "Convocação cívica urgente, estimulando a mobilização coletiva e a participação política presencial.",
        "Ordem judicial de prisão expedida contra os moradores que comparecerem às dependências públicas.",
        "Súplica de perdão aos vereadores por eventuais críticas feitas nas redes sociais durante o ano.",
        "Proposta de encerramento definitivo das discussões comunitárias por falta de interesse dos cidadãos.",
        "Agradecimento caloroso aos assessores municipais pela perfeita conservação das praças do bairro.",
        "Conclamar expressa o chamamento apaixonado e legítimo à ação cívica coletiva própria dos manifestos públicos."
    ),
    (
        25, "intermediario",
        "Por que a petição pública digital exige o uso de ferramentas de autenticação como confirmação por e-mail?",
        "Para conferir credibilidade e evitar a inserção de assinaturas falsas ou manipulação por robôs digitais.",
        "Para cobrar mensalidades bancárias obrigatórias de cada internauta que cadastrar sua adesão na causa.",
        "Para que as empresas de publicidade possam enviar promoções de produtos eletrônicos aos participantes.",
        "Para proibir que pessoas que não tenham diploma universitário apoiem projetos comunitários de bairro.",
        "Para repassar os dados pessoais de todos os votantes a agências internacionais de espionagem cibernética.",
        "A autenticação e verificação digital protegem a lisura do pleito cívico e garantem seu peso perante as autoridades."
    ),
    (
        26, "intermediario",
        "Na oração 'Embora os custos da obra sejam elevados, a vida e a segurança dos estudantes são valores inegociáveis', o conectivo concessivo:",
        "Reconhece o obstáculo financeiro, mas afirma a primazia absoluta da vida e da dignidade humana sobre gastos.",
        "Defende que as obras viárias sejam canceladas imediatamente para que a prefeitura poupe recursos públicos.",
        "Afirma que a vida das crianças tem um valor monetário fixo determinado em tabelas oficiais de impostos.",
        "Sustenta que as escolas municipais deveriam pagar pelas reformas com dinheiro arrecadado em bingos caseiros.",
        "Conclui que os acidentes nas rodovias ocorrem porque as famílias não compram automóveis modernos.",
        "A oração concessiva relativiza a barreira orçamentária para evidenciar o dever prioritário de salvar vidas."
    ),
    (
        27, "intermediario",
        "Qual é a função sociodiscursiva dos dados estatísticos em um texto de petição comunitária?",
        "Conferir autoridade argumentativa e consistência empírica, demonstrando que a demanda apoia-se em fatos reais.",
        "Tornar o texto incompreensível para que a autoridade não consiga responder às perguntas formuladas no ofício.",
        "Substituir a necessidade de colher assinaturas dos moradores afetados pelo problema estrutural da região.",
        "Preencher as páginas em branco com gráficos matemáticos para justificar o trabalho dos assessores técnicos.",
        "Garantir que a petição seja encaminhada exclusivamente a professores de matemática de universidades federais.",
        "Dados confiáveis e verificáveis transformam impressões subjetivas em comprovação técnica inquestionável."
    ),
    (
        28, "intermediario",
        "Considere: 'Os moradores não aceitam promessas vazias; requerem, portanto, a assinatura imediata da ordem de serviço'. O conectivo 'portanto':",
        "Introduz a conclusão lógica e necessária decorrente do cansaço e da mobilização da comunidade afetada.",
        "Indica que os moradores perdoaram a prefeitura e concordam em esperar mais cinco anos pelo asfalto da rua.",
        "Explica a razão de as obras serem executadas sem projeto de engenharia aprovado pelos órgãos de trânsito.",
        "Opõe o interesse dos moradores ao interesse dos comerciantes de materiais de construção do bairro vizinho.",
        "Adiciona mais dez problemas secundários sem relação com a pavimentação solicitada no documento cívico.",
        "O operador conclusivo articula a insatisfação com promessas passadas ao desfecho imperativo da ação imediata."
    ),
    (
        29, "intermediario",
        "Como a escolha de verbos como 'requerer', 'solicitar' ou 'exigir' modula a relação com a autoridade destinatária?",
        "Gradua o nível de firmeza da reivindicação: da polidez institucional ('solicitar') à pressão combativa ('exigir').",
        "Não produz nenhum efeito comunicativo, pois todos os verbos da língua portuguesa significam a mesma coisa.",
        "Serve unicamente para demonstrar erudição gramatical sem qualquer relevância para o resultado do processo.",
        "Obriga a autoridade a responder pessoalmente por telefone em menos de vinte e quatro horas corridas.",
        "Determina que o documento seja assinado com caneta de tinta vermelha pelos membros do comitê escolar.",
        "A gradação verbal expressa a postura discursiva do grupo, ajustando o tom entre colaboração e cobrança firme."
    ),
    (
        30, "intermediario",
        "Em um manifesto ambiental, a frase 'Não herdamos a Terra dos nossos pais; nós a pegamos emprestada dos nossos filhos' opera:",
        "Uma inversão de perspectiva ética que ressalta a responsabilidade intergeracional com a preservação do planeta.",
        "A defesa de que as crianças devem pagar aluguéis mensais aos pais pelo uso das praças públicas arborizadas.",
        "Um elogio caloroso à exploração comercial predatória de florestas nativas para enriquecer as cidades vizinhas.",
        "A constatação de que os jovens não gostam de árvores e preferem viver em centros urbanos pavimentados.",
        "Uma teoria de física nuclear sobre a movimentação orbital dos planetas ao redor do sol no sistema solar.",
        "A metáfora desconstrói o senso comum da posse predatória para instaurar o dever de cuidado com as futuras gerações."
    ),
    (
        31, "intermediario",
        "Qual é a utilidade pragmática de protocolar uma cópia do abaixo-assinado na sede do órgão público?",
        "Obter o comprovante formal com data, hora e carimbo de recebimento para acompanhar e cobrar a tramitação legal.",
        "Garantir que a autoridade perca o documento original e fique dispensada de responder às queixas comunitárias.",
        "Permitir que o carteiro cobre tarifas postais adicionais para levar o comprovante até o correio do bairro.",
        "Autorizar a publicação de vídeos cômicos nas dependências internas da repartição durante o horário de almoço.",
        "Sortear prêmios em dinheiro entre as primeiras cem pessoas que assinaram as folhas do requerimento popular.",
        "O protocolo formal gera efeito jurídico comprobatório e vincula a administração pública ao dever de resposta oficial."
    ),
    (
        32, "intermediario",
        "Considere o período: 'Ainda que o projeto enfrente resistência burocrática, não recuaremos de nossa mobilização'. A postura do grupo é de:",
        "Persistência cidadã e compromisso inegociável com a causa a despeito de entraves administrativos previsíveis.",
        "Desistência imediata e renúncia definitiva de todos os direitos constitucionais assegurados pela república.",
        "Apoio incondicional à lentidão dos serviços públicos para garantir o descanso prolongado dos servidores da vara.",
        "Transferência de toda a responsabilidade de fiscalização para associações de moradores de outros municípios.",
        "Indiferença total em relação aos resultados da reforma comunitária proposta no relatório inicial do colégio.",
        "A oração concessiva reforça a determinação cívica do coletivo frente aos obstáculos operacionais existentes."
    ),
    (
        33, "intermediario",
        "Por que um manifesto não deve trazer informações falsas ou dados forjados sobre a gravidade da situação?",
        "Porque a mentira desmoraliza a causa, anula a legitimidade cívica do movimento e prejudica a confiança pública.",
        "Porque os dados verdadeiros são sempre mais caros de imprimir em folhas de papel sulfite pelas associações.",
        "Porque os cidadãos preferem apoiar textos que não apresentem nenhuma prova documental sobre o tema debatido.",
        "Porque as leis eleitorais proíbem a veiculação de qualquer verdade fática durante anos ímpares do calendário.",
        "Porque os jornais da cidade cobram taxas em dobro para publicar matérias que contenham dados exatos e claros.",
        "A verdade factual é o alicerce moral e prático de qualquer mobilização reivindicatória na vida democrática."
    ),
    (
        34, "intermediario",
        "No fragmento 'A praça abandonada tornou-se foco de mosquitos e insegurança; exigimos sua revitalização', o ponto e vírgula:",
        "Separa duas orações coordenadas correlacionadas, contrapondo o diagnóstico do problema ao pedido de ação.",
        "Indica que o autor teve dúvidas sobre qual palavra escolher para continuar a redação formal da frase.",
        "Substitui obrigatoriamente a presença de parênteses explicativos em textos enviados a órgãos executivos.",
        "Marca o cancelamento das propostas anteriores tornando facultativo o atendimento às queixas populares.",
        "Obriga o leitor a ficar em silêncio por dez segundos antes de pronunciar as palavras finais do parágrafo.",
        "O ponto e vírgula organiza com rigor sintático duas asserções complementares: o fato danoso e a medida exigida."
    ),
    (
        35, "intermediario",
        "Qual é o impacto da participação direta de estudantes na elaboração de textos de mobilização escolar?",
        "Promove o letramento cívico prático, a consciência democrática e o sentimento de corresponsabilidade social.",
        "Impede que os jovens aprendam os conteúdos teóricos exigidos pelos vestibulares de instituições federais.",
        "Cria despesas extras para a cantina da escola que precisa produzir lanches especiais durante as reuniões.",
        "Gera brigas diárias entre os estudantes que não concordam com as regras de gramática da língua padrão.",
        "Faz com que as escolas abandonem a leitura de livros clássicos em favor de manuais de direito processual civil.",
        "O engajamento direto desenvolve a cidadania ativa e instrumentaliza o estudante para intervir na vida coletiva."
    ),
    (
        36, "intermediario",
        "Assinale a opção em que a identificação do agente público destinatário está adequada à competência de trânsito:",
        "Ao Ilustríssimo Senhor Diretor do Departamento Municipal de Trânsito e Transportes Urbanos.",
        "Ao Digníssimo Presidente do Clube Recreativo e Esportivo dos Moradores do Condomínio do Bosque.",
        "Ao Excelentíssimo Professor Titular da Disciplina de Educação Artística do Colégio Integrado Central.",
        "Ao Respeitável Gerente Geral da Loja de Venda de Instrumentos Musicais da Avenida Principal da Cidade.",
        "Ao Ilustre Presidente da Sociedade Brasileira de Astronomia e Observação de Meteoros Espaciais.",
        "Reivindicações viárias devem ser protocoladas perante o órgão público municipal que detém competência executiva."
    ),
    (
        37, "intermediario",
        "Em 'A mobilização popular não se confunde com desordem; é, antes de tudo, o oxigênio da democracia', a metáfora 'oxigênio' sugere que:",
        "A participação e a cobrança cidadã são vitais, indispensáveis e permanentes para a saúde das instituições cívicas.",
        "A democracia é um gás tóxico que impede o desenvolvimento industrial de nações em crescimento econômico.",
        "Os cidadãos devem respirar fundo antes de assinar petições virtuais para não cometer erros ortográficos.",
        "A vida política deve ser tratada exclusivamente por cientistas e médicos especializados em aparelhos respiratórios.",
        "As manifestações populares só podem ocorrer em locais abertos com circulação constante de ventos marinhos.",
        "A analogia com o oxigênio consagra o debate e a mobilização direta como condição de sobrevivência democrática."
    ),
    (
        38, "intermediario",
        "Qual recurso linguístico assegura a coesão em: 'A escola solicitou reformas urgentes. A prefeitura, contudo, ignorou a demanda'?",
        "O operador adversativo 'contudo' associado ao substantivo anafórico 'demanda', que retoma 'reformas urgentes'.",
        "A repetição exata de todos os substantivos da frase anterior sem o uso de pronomes ou conectivos de transição.",
        "O cancelamento dos verbos de ação para deixar a narrativa sem dinamismo e sem conexão com o tempo real.",
        "O emprego de palavras rimadas que imitam as composições líricas do trovadorismo medieval da península ibérica.",
        "A exclusão de pontuações sintáticas para conferir velocidade desmedida à leitura das reivindicações do grêmio.",
        "A coesão ancora-se no conectivo de oposição e no termo anafórico que resgata o núcleo da solicitação anterior."
    ),
    (
        39, "intermediario",
        "O que tipifica uma proposta de intervenção social eficaz e viável perante a administração pública?",
        "Definição de metas realistas, alocação de fontes de custeio identificadas e prazos factíveis de execução.",
        "Exigência de que a prefeitura realize obras milionárias em menos de vinte e quatro horas com equipes voluntárias.",
        "Proposta de extinção de todos os tributos municipais para que cada morador compre seu próprio asfalto.",
        "Solicitação de que os estudantes façam greve de fome até que o prefeito compareça pessoalmente à sala de aula.",
        "Criação de comissões permanentes compostas unicamente por artistas famosos que não moram no município.",
        "A viabilidade orçamentária e a clareza operacional conferem solidez técnica e possibilidade de acolhimento real."
    ),
    (
        40, "intermediario",
        "Por que as petições públicas devem manter registro transparente sobre o total de assinaturas e o uso dos dados?",
        "Para assegurar respeito à Lei Geral de Proteção de Dados (LGPD) e garantir a lisura ética de toda a campanha cívica.",
        "Para que os dados dos participantes sejam vendidos a empresas de telemarketing que vendem cartões de crédito.",
        "Para que as prefeituras apliquem multas financeiras automáticas em todos os moradores que apoiarem o abaixo-assinado.",
        "Para impedir que os assinantes participem de novas campanhas comunitárias durante os dez anos seguintes.",
        "Para que os veículos de imprensa publiquem o salário e as dívidas pessoais de cada um dos estudantes votantes.",
        "A conformidade com a LGPD e a transparência cívica preservam a intimidade dos cidadãos e a credibilidade do ato."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Ao examinar a relação entre o direito constitucional de petição e a soberania popular, um cientista político afirma que 'a petição transforma a indignação difusa em ação jurídica fundamentada, convertendo o habitante da cidade em cidadão deliberativo'. Essa reflexão consagra:",
        "A passagem da queixa passiva e isolada para o engajamento coletivo formal estruturado em instrumentos de pressão legal.",
        "A proibição definitiva de que moradores conversem sobre problemas de transporte público sem a presença de juízes.",
        "A afirmação de que apenas políticos com mandatos eletivos têm o direito de sugerir leis e reformas na cidade.",
        "O encerramento de todas as formas de manifestação pública em favor de reuniões fechadas em gabinetes de prefeitos.",
        "A tese de que a cidadania plena só é exercida no momento do depósito do voto eletrônico nas eleições gerais.",
        "A petição institucionaliza a soberania cívica no cotidiano democrático.\n- **Etapa 1:** Supera o mero desabafo individual impotente, articulando a demanda em termos de legalidade e interesse público.\n- **Etapa 2:** Efetiva a democracia participativa contínua, empoderando o cidadão na fiscalização e formulação de políticas."
    ),
    (
        42, "dificil",
        "No fragmento 'Não aceitamos que o orçamento público continue a ser drenado por privilégios corporativos enquanto o saneamento básico de nossas crianças é tratado como gasto secundário', o manifesto opera:",
        "Uma denúncia contundente da inversão de prioridades orçamentárias, contrapondo direitos essenciais a privilégios setoriais.",
        "Um pedido humilde de aumento salarial para todos os funcionários graduados que trabalham nos gabinetes estaduais.",
        "Um elogio apaixonado à eficiência dos governantes que investiram recursos públicos em festividades carnavalescas.",
        "A defesa de que o saneamento básico deve ser pago integralmente por crianças matriculadas em turmas de alfabetização.",
        "Uma teoria econômica sobre a circulação de moedas estrangeiras em países que não possuem litoral marítimo próprio.",
        "O texto desmonta a retórica da escassez de recursos públicos.\n- **Etapa 1:** Evidencia a desigualdade na destinação dos recursos fiscais arrecadados da sociedade.\n- **Etapa 2:** Reivindica a primazia dos direitos fundamentais da infância (saúde e saneamento) sobre privilégios de elites."
    ),
    (
        43, "dificil",
        "Considere a redação: 'A comunidade escolar conclama a gestão municipal a honrar o compromisso firmado na ata da reunião do dia 12 de março, sob pena de representação formal ao Ministério Público Estadual'. Essa formulação revela:",
        "Uma gradação persuasiva que combina a cobrança ética de palavra dada com a sinalização de mecanismos de controle externo.",
        "A declaração de que a escola não pretende mais cumprir nenhuma das leis aprovadas pela câmara de vereadores da comarca.",
        "Uma tentativa frustrada de intimidar os servidores públicos por meio de ofensas caluniosas sem respaldo probatório real.",
        "A rescisão unilateral do contrato de ensino com a transferência de todos os alunos para escolas do estado vizinho.",
        "A concordância com o arquivamento definitivo do processo de reforma da biblioteca escolar por falta de interesse dos pais.",
        "O texto estrutura uma cobrança institucional de alta eficácia.\n- **Etapa 1:** Invoca o dever de probidade e a boa-fé administrativa ancorada em ata oficial prévia.\n- **Etapa 2:** Aponta a via jurídica da fiscalização pelo Ministério Público como garantia do cumprimento da obrigação."
    ),
    (
        44, "dificil",
        "Ao formular uma proposta de intervenção social, o coletivo propõe: 'A Secretaria de Meio Ambiente deve implantar postos de coleta seletiva nos bairros periféricos, por meio de parceria com cooperativas de catadores locais, com a finalidade de reduzir o descarte ilegal de resíduos e gerar renda digna, iniciando o projeto piloto em quatro praças com oficinas educativas quinzenais'. Esse plano atende aos cinco elementos porque apresenta:",
        "Agente competente, ação delimitada, meio de execução participativo, dupla finalidade socioambiental e detalhamento operacional factível.",
        "Apenas um agente institucional e uma lista de sonhos abstratos sem explicar como os recursos materiais serão obtidos pela gestão.",
        "Uma crítica genérica aos hábitos de consumo dos moradores sem apontar nenhuma solução técnica para os resíduos do município.",
        "Uma ordem judicial de embargo a todas as indústrias da cidade sem concessão de prazo para adaptação aos novos métodos de coleta.",
        "A contratação compulsória de estudantes do nono ano para recolher entulhos pesados das margens de rios poluídos aos sábados.",
        "A proposta atende integralmente à matriz de intervenção cidadã.\n- **Etapa 1:** Articula agente, ação prática, mecanismo inclusivo (cooperativas) e propósito claro (renda e ecologia).\n- **Etapa 2:** Enriquece a proposta com detalhamento específico (quatro praças piloto e oficinas formativas regulares)."
    ),
    (
        45, "dificil",
        "Em um manifesto lançado por artistas locais, lê-se: 'A cultura não é adorno fútil para dias de abundância; é a matriz simbólica em que um povo forja sua identidade e resiste ao esquecimento'. Esse argumento sustenta que:",
        "As manifestações artísticas constituem direitos humanos inalienáveis e instrumentos de sobrevivência histórica e emancipação.",
        "Os artistas da cidade concordam em trabalhar de graça em todas as apresentações organizadas pelos órgãos governamentais.",
        "A produção cultural deve ser restrita a museus caros para impedir que pessoas de baixa renda tenham acesso aos espetáculos.",
        "As festas populares tradicionais devem ser canceladas para que todo o orçamento seja destinado a obras viárias no centro.",
        "A identidade nacional é construída unicamente por manuais de etiqueta social importados de outras capitais do mundo.",
        "A tese afasta a concepção elitista e utilitária da cultura.\n- **Etapa 1:** Recusa a visão burguesa que rebaixa a produção estética a mero entretenimento supérfluo e dispensável.\n- **Etapa 2:** Elege a memória e a expressão artística como núcleos constitutivos da dignidade coletiva e da cidadania."
    ),
    (
        46, "dificil",
        "Considere: 'A assinatura eletrônica avançada, conferida por autenticação em plataformas governamentais, confere à petição pública digital presunção legal de veracidade equivalente ao reconhecimento de firma cartorária'. Essa previsão assegura:",
        "A desburocratização e a segurança da participação cívica popular, facilitando a apresentação de projetos de lei de iniciativa popular.",
        "A obrigatoriedade de que todos os cidadãos comprem certificados digitais pagos em agências bancárias privadas para votar.",
        "A eliminação definitiva dos cartórios de registro civil que atuam na emissão de certidões de casamento e nascimento no país.",
        "A exclusão de cidadãos idosos que não possuam computadores modernos das decisões de assembleias de condomínio.",
        "Que qualquer mensagem publicada em aplicativos de conversa privada passe a ter força imediata de emenda constitucional.",
        "A digitalização cívica democratiza a soberania popular com rigor técnico.\n- **Etapa 1:** Confere validade e integridade às adesões coletivas sem onerar o cidadão com custas cartorárias abusivas.\n- **Etapa 2:** Viabiliza o cumprimento dos requisitos constitucionais para a iniciativa popular legislativa na federação."
    ),
    (
        47, "dificil",
        "No trecho 'Exigimos que a audiência pública sobre o novo plano diretor seja realizada em horário noturno e em local descentralizado, a fim de garantir a escuta real dos trabalhadores', o argumento apoia-se no princípio da:",
        "Democracia participativa substancial, que exige condições materiais efetivas para a inclusão da classe trabalhadora nos debates.",
        "Democracia puramente formal, que se contenta com o cumprimento burocrático de ritos mesmo que a população não participe.",
        "Hierarquia administrativa, que autoriza os técnicos da prefeitura a ignorar as opiniões expressas pelos moradores do bairro.",
        "Publicidade restrita, que visa manter o sigilo das discussões urbanísticas para evitar a especulação imobiliária no litoral.",
        "Eficiência privada, que recomenda que os planos diretores sejam redigidos unicamente por empreiteiras multinacionais.",
        "A reivindicação busca assegurar a eficácia material da consulta pública.\n- **Etapa 1:** Denuncia audiências realizadas em horários comerciais que excluem propositalmente a voz dos trabalhadores.\n- **Etapa 2:** Reivindica a descentralização espacial e horária como condição sine qua non da deliberação pública legítima."
    ),
    (
        48, "dificil",
        "Ao afirmar que 'o abaixo-assinado não é um favor concedido pela boa vontade do governante, mas um ato de soberania popular que impõe o dever de resposta justificada', o texto baseia-se na:",
        "Teoria do Estado de Direito e no Princípio Republicano, em que o poder emana do povo e a autoridade tem dever de prestar contas.",
        "Tradição monárquica absolutista, na qual os cidadãos devem suplicar de joelhos aos soberanos para receber favores pessoais.",
        "Ideia de que os moradores de cidades pequenas não precisam de leis escritas para resolver conflitos de terra no campo.",
        "Crença de que a administração pública é propriedade privada da família dos candidatos que venceram as eleições municipais.",
        "Tese de que os servidores públicos são dispensados de justificar suas decisões quando houver falta de recursos no tesouro.",
        "O texto afirma o esteio republicano fundamental.\n- **Etapa 1:** Desconstrói a cultura patrimonialista e o clientelismo que encaram os direitos do povo como concessões benévolas.\n- **Etapa 2:** Vincula o exercício do direito de petição ao dever administrativo inafastável de motivação das decisões públicas."
    ),
    (
        49, "dificil",
        "Considere o período: 'A despeito das reiteradas advertências da comunidade escolar sobre as goteiras na biblioteca, nenhuma medida foi adotada; a negligência culminou na perda irreversível de quinhentas obras raras'. O operador argumentativo 'a despeito de' evidencia:",
        "A omissão deliberada da gestão pública, que ignorou avisos prévios consistentes e permitiu a destruição evitável do patrimônio.",
        "O elogio sincero aos funcionários da manutenção que trabalharam dia e noite para consertar os telhados do prédio do colégio.",
        "A conclusão de que os livros deveriam ser substituídos por computadores para que o espaço da biblioteca fosse alugado.",
        "A afirmação de que a chuva foi um desastre cósmico impossível de ser previsto pelos serviços meteorológicos do estado.",
        "A proposta de que os estudantes paguem pelo conserto do telhado com rifas de brinquedos organizadas pelo grêmio estudantil.",
        "A locução concessiva demonstra a culpa institucional por negligência continuada.\n- **Etapa 1:** Comprova que o desfecho trágico não foi acidental, mas precedido de alertas documentados reiteradamente ignorados.\n- **Etapa 2:** Qualifica a responsabilidade civil do Estado pela omissão na guarda e conservação do patrimônio cultural público."
    ),
    (
        50, "dificil",
        "Em um manifesto estudantil pela educação pública, afirma-se: 'Não lutamos apenas por prédios pintados; lutamos pelo direito de sonhar em salas de aula que nos acolham e nos desafiem a pensar livremente'. Essa distinção contrapõe:",
        "A precariedade de reformas meramente cosméticas e superficiais à exigência de um projeto pedagógico humanizador e emancipador.",
        "A necessidade de pintar as paredes de azul e verde à obrigação de comprar carteiras escolares de madeira importada da Europa.",
        "O trabalho dos professores das disciplinas de humanas ao trabalho desenvolvido pelos docentes das áreas tecnológicas.",
        "O dever de os alunos fazerem os exames vestibulares ao direito de participarem de jogos desportivos nos finais de semana.",
        "A preferência por aulas virtuais gravadas em estúdio à convivência presencial e afetuosa com os colegas de turma.",
        "O manifesto transcende a dimensão material imediata para tocar o cerne formativo da educação.\n- **Etapa 1:** Recusa o marketing político eleitoreiro que se contenta com reformas estéticas de fachada nas escolas.\n- **Etapa 2:** Reivindica a substância ética da escola pública como território de liberdade de pensamento e justiça cognitiva."
    ),
    (
        51, "dificil",
        "Ao analisar a eficácia das campanhas cívicas contemporâneas, um sociólogo observa que 'o sucesso de uma mobilização em rede depende de sua capacidade de converter o engajamento virtual em ocupação qualificada dos espaços de decisão institucional'. Essa análise indica que:",
        "A viralização digital deve servir de ponte para a pressão política real e deliberativa perante os órgãos de poder competentes.",
        "As pessoas devem abandonar as redes de comunicação digital e utilizar apenas pombos-correios para enviar suas reivindicações.",
        "As petições digitais não têm nenhum valor na sociedade moderna e devem ser proibidas pelas comissões de direitos humanos.",
        "O ativismo político só pode ser exercido por quem participa de partidos políticos tradicionais há mais de trinta anos seguidos.",
        "A administração pública está dispensada de ler pedidos assinados pela internet caso eles tenham mais de mil curtidas nas redes.",
        "O ativismo em rede alcança maturidade na convergência entre o virtual e o institucional.\n- **Etapa 1:** Reconhece o imenso potencial democratizador das plataformas na sensibilização e agregação de adesões cívicas.\n- **Etapa 2:** Alerta que o clique isolado é inócuo sem a incidência presencial nos conselhos, audiências e órgãos formuladores."
    ),
    (
        52, "dificil",
        "Considere: 'O manifesto coletivo constrói uma identidade de grupo por meio do uso reiterado do pronome nós, instituindo um sujeito político compartilhado que fala com autoridade legítima perante os governantes'. Esse procedimento linguístico:",
        "Dissolve o individualismo atomizado e confere legitimidade sociodiscursiva à voz unificada da comunidade em luta.",
        "Dificulta a apuração de responsabilidades caso o texto cometa calúnias contra empresários de transportes municipais.",
        "Comprova que o redator do manifesto não sabe utilizar a primeira pessoa do singular aprendida no ensino fundamental.",
        "Serve para confundir os assessores da prefeitura impedindo que eles descubram quem foi o autor do primeiro parágrafo.",
        "Obriga todos os signatários a comparecerem juntos ao cartório vestidos com a mesma camiseta de campanha social.",
        "A linguagem atua como instrumento de constituição do sujeito cívico.\n- **Etapa 1:** O pronome coletivo substitui a queixa isolada por uma comunhão ética e política em torno do bem comum.\n- **Etapa 2:** Fortalece o capital de representatividade do movimento, ampliando sua capacidade de constrangimento e interlocução."
    ),
    (
        53, "dificil",
        "Na redação de um abaixo-assinado, os moradores incluem o parágrafo: 'Ressaltamos que a omissão prolongada no desassoreamento do córrego configura dano ambiental culposo e expõe os cidadãos a risco iminente de inundações'. Essa qualificação técnica visa:",
        "Demonstrar a gravidade jurídica do descaso administrativo, preparando o terreno para eventual responsabilização judicial dos gestores.",
        "Pedir aos moradores que comprem pás e baldes para retirar a lama do rio por conta própria durante os finais de semana.",
        "Sugerir que os peixes do rio devem ser transferidos para aquários particulares mantidos nas residências das famílias.",
        "Afirmar que as enchentes são causadas unicamente pelo excesso de água da chuva que cai nas cabeceiras da serra distante.",
        "Convidar os secretários municipais para um passeio de barco pelas águas poluídas do córrego no início do próximo verão.",
        "A tipificação técnico-jurídica eleva o poder de pressão da petição.\n- **Etapa 1:** Enquadra a inércia do poder público nos conceitos normativos de dano e ilicitude ambiental administrativa.\n- **Etapa 2:** Evidencia aos agentes públicos as consequências penais e civis de sua inação perante perigos iminentes."
    ),
    (
        54, "dificil",
        "Ao pontuar que 'a linguagem de um abaixo-assinado deve dosar a contundência da denúncia com a sobriedade da argumentação técnica', o redator visa:",
        "Preservar a credibilidade do pleito, afastando adjetivações emocionais desmedidas que facilitem a rejeição da demanda.",
        "Garantir que a autoridade não compreenda a gravidade dos problemas expostos nas linhas centrais do documento oficial.",
        "Tornar o texto longo e sonolento para que ninguém na repartição pública perca tempo analisando as reivindicações.",
        "Impedir que os moradores mais jovens participem da leitura em voz alta do texto durante as assembleias comunitárias.",
        "Obrigar que todas as frases do documento comecem com a palavra atenção escrita com letras maiúsculas em negrito.",
        "A eficácia pragmática exige equilíbrio entre indignação e técnica.\n- **Etapa 1:** A firmeza comprova a gravidade moral do fato; a sobriedade impede que o texto seja desqualificado como panfleto vazio.\n- **Etapa 2:** A solidez dos argumentos fáticos e legais força a autoridade a responder nos termos técnicos da lei."
    ),
    (
        55, "dificil",
        "Em um manifesto de mulheres pelo fim da violência no transporte público, lê-se: 'O medo não fará parte do nosso trajeto diário; exigimos iluminação nos pontos de ônibus, patrulhamento preventivo e canais imediatos de denúncia'. Esse trecho estrutura-se por:",
        "Uma afirmação de recusa à opressão seguida de uma pauta propositiva concreta com medidas complementares de segurança pública.",
        "Um desabafo poético que aceita a violência cotidiana como fatalidade inescapável da convivência nas metrópoles modernas.",
        "Um pedido para que as mulheres deixem de trabalhar no período noturno para evitar riscos em ruas escuras da cidade.",
        "Uma acusação generalizada que culpa os motoristas de ônibus pelas deficiências da iluminação pública dos bairros.",
        "Uma proposta de aumento do valor das passagens para financiar a compra de viaturas blindadas para a guarda municipal.",
        "A estrutura expressa a dinâmica da resistência propositiva cidadã.\n- **Etapa 1:** Rejeita categoricamente a normalização do medo e a restrição ao direito de ir e vir das mulheres na cidade.\n- **Etapa 2:** Apresenta ações executáveis que articulam urbanismo tático (iluminação), segurança e suporte institucional."
    ),
    (
        56, "dificil",
        "Considere a garantia constitucional da gratuidade do direito de petição. Em termos de justiça social, essa regra impõe:",
        "A igualdade material de acesso aos poderes públicos, assegurando que a pobreza não atue como barreira para a cobrança de direitos.",
        "A isenção do pagamento de impostos territoriais e prediais para todos os donos de imóveis que assinarem petições cívicas.",
        "A gratuidade de todos os serviços de transporte de mercadorias contratados por empresas industriais do município.",
        "O fim de todas as taxas judiciais para grandes corporações financeiras que processam clientes em bancos comerciais.",
        "A distribuição gratuita de aparelhos celulares modernos para todos os moradores que participarem de manifestações.",
        "A gratuidade constitucional garante a acessibilidade republicana irrestrita.\n- **Etapa 1:** Afasta as barreiras pecuniárias e censitárias que historicamente impediam os vulneráveis de reivindicar justiça.\n- **Etapa 2:** Consagra a universalidade do acesso cívico como elemento garantidor da dignidade da pessoa humana."
    ),
    (
        57, "dificil",
        "Ao redigir a seção de assinaturas de um abaixo-assinado físico, os organizadores organizam os dados em colunas com 'Nome Legível', 'Documento de Identidade', 'Bairro' e 'Assinatura'. Essa formatação serve para:",
        "Conferir transparência, auditabilidade e validade probatória incontestável ao documento perante o órgão público receptor.",
        "Permitir que a polícia investigue as dívidas financeiras de todos os moradores que compareceram à reunião de bairro.",
        "Facilitar a venda das informações cadastrais dos participantes para empresas privadas de seguros de saúde domiciliares.",
        "Criar uma competição semanal para premiar quem tem a caligrafia mais bonita e elegante na assinatura das folhas.",
        "Garantir que apenas os moradores proprietários de imóveis caros tenham direito de assinar o documento da comunidade.",
        "A metodologia tabular de coleta assegura rigor processual e legitimidade.\n- **Etapa 1:** Viabiliza a conferência de dados pelos servidores públicos, atestando que os signatários são pessoas reais e atingidas.\n- **Etapa 2:** Blinda o abaixo-assinado contra acusações de falsidade ou simulação por parte de gestores contrariados."
    ),
    (
        58, "dificil",
        "No fragmento 'A democracia definha quando o cidadão delega o seu destino e se cala perante a injustiça; nossa petição é o grito vivo da nossa dignidade', o argumento situa o ativismo como:",
        "O antídoto cívico contra a passividade política e o imperativo moral de afirmação da cidadania ativa continuada.",
        "Um convite à revolta violenta armada com destruição de prédios públicos e cancelamento de todos os serviços de transporte.",
        "Uma declaração de apoio irrestrito a governos autoritários que fecham as câmaras de vereadores durante crises sanitárias.",
        "A comprovação de que as leis escritas não servem para regular os conflitos sociais em sociedades do século vinte e um.",
        "Uma teoria de sociologia clássica que defende que apenas pessoas ricas devem tomar decisões nos conselhos da cidade.",
        "A reflexão articula política e ética cívica em alto nível.\n- **Etapa 1:** Condena o conformismo cômodo da delegação eleitoral cega que esvazia a substância da vida democrática real.\n- **Etapa 2:** Afirma a voz reivindicatória e a indignação ética como expressão suprema da soberania do cidadão livre."
    ),
    (
        59, "dificil",
        "Considere: 'A eficácia persuasiva de um manifesto decorre da perfeita sintonia entre a gravidade do diagnóstico social, a legitimidade da voz coletiva e a clareza da proposta de intervenção'. Essa tríade compõe:",
        "A matriz retórica e pragmática ideal dos gêneros de mobilização social no Estado Democrático de Direito.",
        "Uma fórmula ultrapassada que foi abandonada pelas agências internacionais de comunicação digital na última década.",
        "Uma exigência legal prevista no código tributário nacional para conceder descontos em impostos prediais de empresas.",
        "O regulamento interno dos tribunais de justiça estaduais para julgar processos criminais de trânsito em rodovias.",
        "Uma técnica de teatro dramático utilizada por atores cênicos para decorar textos de tragédias gregas clássicas.",
        "A síntese consagra a unidade dialética da comunicação cívica transformadora.\n- **Etapa 1:** Articula o elemento fático irrefutável (diagnóstico) com o capital de representatividade popular (legitimidade).\n- **Etapa 2:** Aponta a saída construtiva realizável (intervenção), transformando o protesto em plano de ação concreto."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura discursiva, a pragmática comunicativa e o papel social dos textos reivindicatórios:",
        "Os textos reivindicatórios articulam fundamentação fática e jurídica com mobilização coletiva em prol do bem comum, instrumentalizando a cidadania ativa e a democracia participativa na fiscalização e na transformação das políticas públicas.",
        "Os textos reivindicatórios são documentos restritos a advogados especializados que visam cobrar o pagamento de multas de trânsito atrasadas dos cidadãos mais humildes dos bairros da periferia.",
        "Os textos reivindicatórios utilizam metáforas líricas e linguagem poética com o objetivo exclusivo de emocionar os governantes durante as solenidades cívicas de inauguração de praças públicas municipais.",
        "Os textos reivindicatórios pertencem ao campo puramente comercial de venda de assinaturas e não têm nenhuma validade jurídica ou política perante os órgãos da administração municipal ou estadual.",
        "Os textos reivindicatórios caracterizam-se pelo emprego de vocabulário chulo e ataques anônimos contra servidores públicos para forçar a realização rápida de obras viárias nas cidades litorâneas.",
        "A afirmativa resume com precisão a essência, a arquitetura e a relevância cívica dos textos reivindicatórios.\n- **Etapa 1:** Sintetiza a estrutura: base empírica fundamentada, diálogo de legalidade e representação comunitária unida.\n- **Etapa 2:** Elege esses gêneros como armas pacíficas e legítimas da soberania popular contínua no Estado Democrático."
    ),
]

target_keys = ["a", "b", "c", "d", "e"] * 12

formatted_questions = []
for i, data in enumerate(questions_data):
    num, dif, stem, opt_correct, opt_w1, opt_w2, opt_w3, opt_w4, res = data
    target_key = target_keys[i]
    
    if num == 1:
        formatted_questions.append("## Nível Básico\n")
    elif num == 21:
        formatted_questions.append("## Nível Intermediário\n")
    elif num == 41:
        formatted_questions.append("## Nível Difícil\n")
        
    options = {}
    wrongs = [opt_w1, opt_w2, opt_w3, opt_w4]
    
    keys = ["a", "b", "c", "d", "e"]
    w_idx = 0
    for k in keys:
        if k == target_key:
            options[k] = opt_correct
        else:
            options[k] = wrongs[w_idx]
            w_idx += 1
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF89LP17, EF89LP19, EF89LP20 | dificuldade: {dif} | objeto: Textos Reivindicatórios e de Mobilização: Manifesto Cívico, Abaixo-Assinado, Petição Pública Online e Proposta de Intervenção Social -->\n"
    q_str += f"**Questão {num:02d}** ({dif.capitalize()}): {stem}\n\n"
    for k in ["a", "b", "c", "d", "e"]:
        q_str += f"{k}) {options[k]}\n"
    q_str += f"\n> **Gabarito:** {target_key.upper()}\n"
    q_str += f">\n> **Resolução:** {res}\n\n---\n"
    formatted_questions.append(q_str)

full_content = header + "\n".join(formatted_questions) + """
## Referências Bibliográficas

1. BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. *Constituição da República Federativa do Brasil de 1988*. Brasília: Senado Federal, 1988.
3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
4. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
5. GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.
6. MARCUSCHI, Luiz Antônio. *Produção Textual, Análise de Gêneros e Compreensão*. São Paulo: Parábola Editorial, 2008.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 14!")
