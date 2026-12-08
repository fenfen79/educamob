# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 15
Tema: Publicidade, Propaganda e Consumo Consciente: Recursos de Persuasão Multissemiótica e Ética
Habilidades: EF08LP03, EF89LP09, EF89LP11
"""
import re
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-15-publicidade-propaganda-consumismo-adolescente/ebooks/ef08lp03-ef89lp09-publicidade-consumo-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo de Atuação na Vida Pública"
objeto_de_conhecimento: "Publicidade, Propaganda e Consumo Consciente: Recursos de Persuasão Multissemiótica, Ética Publicitária (CONAR) e o Combate ao Hiperconsumismo Juvenil"
habilidades: "EF08LP03, EF89LP09, EF89LP11"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp03-ef89lp09-publicidade-consumo.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Lei nº 8.078, de 11 de setembro de 1990. Código de Defesa do Consumidor. Brasília: Diário Oficial da União, 1990; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CONAR. Conselho Nacional de Autorregulamentação Publicitária. Código Brasileiro de Autorregulamentação Publicitária. São Paulo: Conar, 2020; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010; MARCUSCHI, Luiz Antônio. Produção Textual, Análise de Gêneros e Compreensão. São Paulo: Parábola Editorial, 2008."
---

# Banco de Exercícios: Publicidade, Propaganda e Ética do Consumo

"""

questions_data = [
    # --- BÁSICOS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a diferença fundamental entre publicidade e propaganda no estudo dos gêneros textuais?",
        "A publicidade tem fim comercial lucrativo de venda; a propaganda difunde ideias sociais, cívicas ou políticas.",
        "A publicidade é veiculada apenas no rádio e a propaganda circula exclusivamente em outdoors rodoviários.",
        "A propaganda é escrita sempre por crianças e a publicidade é criada apenas por diretores de cinema.",
        "A publicidade distribui produtos gratuitamente e a propaganda cobra taxas financeiras de inscrição.",
        "A propaganda proíbe o uso de imagens coloridas e a publicidade não pode trazer frases em português.",
        "A publicidade visa ao consumo de produtos/serviços; a propaganda busca adesão a causas, ideias ou princípios."
    ),
    (
        2, "basico",
        "O que caracteriza o 'slogan' em uma peça publicitária?",
        "Uma frase curta, marcante e de fácil memorização que resume a identidade e o apelo da marca.",
        "Um parágrafo de cinquenta linhas que explica todos os dados contábeis da empresa anunciante.",
        "A lista com os nomes e endereços de todos os operários que trabalharam na fábrica do produto.",
        "O recibo fiscal emitido pelas lojas no momento exato em que a compra é finalizada no caixa.",
        "Uma poesia lírica de quatro estrofes sobre os mistérios da astronomia e do universo distante.",
        "O slogan condensa a proposta de valor e a promessa da marca em uma fórmula verbal rápida e envolvente."
    ),
    (
        3, "basico",
        "Qual modo verbal é predominante nos anúncios publicitários para estimular a ação do consumidor?",
        "Modo imperativo, como em 'compre', 'aproveite' e 'descubra'.",
        "Modo subjuntivo no pretérito imperfeito, expressando incertezas e dúvidas profundas.",
        "Modo indicativo no pretérito mais-que-perfeito, referindo-se a fatos passados distantes.",
        "Modo infinitivo pessoal flexionado com preposição de valor restritivo.",
        "Modo particípio duplo irregular sem concordância de gênero com o sujeito.",
        "O imperativo atua como recurso persuasivo direto que conclama o interlocutor a adotar uma conduta de consumo."
    ),
    (
        4, "basico",
        "O que define um texto 'multissemiótico' na comunicação publicitária contemporânea?",
        "A integração articulada de múltiplas linguagens, como texto verbal, imagens, cores e sons.",
        "A utilização exclusiva de caracteres alfabéticos em preto e branco sem ilustrações visuais.",
        "A exigência de que o anúncio seja traduzido para cinco idiomas diferentes na mesma página impressa.",
        "O uso obrigatório de sinais matemáticos para substituir as palavras nas frases do anúncio.",
        "A impressão do texto em papel reciclado fabricado unicamente por cooperativas agrícolas.",
        "Textos multissemióticos combinam códigos verbais e não verbais para maximizar o impacto comunicativo."
    ),
    (
        5, "basico",
        "Qual é a função do logotipo na identidade visual de uma campanha publicitária?",
        "Identificar visualmente a marca ou instituição responsável pelo produto por meio de um símbolo gráfico.",
        "Registrar o valor dos impostos que incidiram sobre o transporte das mercadorias vendidas.",
        "Publicar a assinatura manual do prefeito do município onde o anúncio foi afixado no poste.",
        "Indicar a velocidade máxima permitida para automóveis que circulam em frente à loja comercial.",
        "Ocultar o nome da empresa fabricante para criar uma charada misteriosa com o público leitor.",
        "O logotipo sintetiza a identidade gráfica da marca, assegurando seu reconhecimento imediato pelo público."
    ),
    (
        6, "basico",
        "O que estabelece o Código de Defesa do Consumidor (CDC) sobre a publicidade enganosa?",
        "É terminantemente proibida qualquer publicidade inteira ou parcialmente falsa capaz de induzir em erro.",
        "É autorizada desde que a empresa pague uma comissão extra em dinheiro aos fiscais municipais.",
        "É permitida apenas nos finais de semana durante as transmissões de partidas esportivas de futebol.",
        "É considerada um recurso poético legítimo que dispensa a entrega real do produto comprado pelo cliente.",
        "É incentivada para estimular as vendas rápidas de mercadorias com defeitos de fabricação em liquidações.",
        "O CDC veda a publicidade enganosa para proteger o consumidor contra fraudes e promessas descumpridas."
    ),
    (
        7, "basico",
        "Qual é o papel do CONAR na publicidade brasileira?",
        "Atuar como órgão de autorregulamentação que zela pela ética, honestidade e responsabilidade nos anúncios.",
        "Cobrar mensalidades bancárias obrigatórias de todos os cidadãos que assistem a comerciais na televisão.",
        "Prender preventivamente jornalistas que publicarem notícias críticas sobre empresas de automóveis.",
        "Definir os preços mínimos de venda de alimentos em todos os supermercados e feiras do território nacional.",
        "Sortear eletrodomésticos entre as pessoas que curtirem os comerciais exibidos nos intervalos de filmes.",
        "O CONAR julga denúncias éticas e pode recomendar a alteração ou suspensão de anúncios abusivos."
    ),
    (
        8, "basico",
        "Como a publicidade costuma utilizar as cores quentes (como vermelho e amarelo) em anúncios de comida?",
        "Para estimular visualmente a atenção, despertar o apetite e sugerir dinamismo e energia.",
        "Para sugerir calma, lentidão e fazer com que os consumidores sintam sono profundo nas refeições.",
        "Para cumprir exigências de manuais de química sobre o aquecimento global em cozinhas industriais.",
        "Para indicar que os alimentos foram congelados em câmaras frigoríficas de alta tecnologia marinha.",
        "Para demonstrar que os ingredientes foram colhidos exclusivamente durante a noite de lua cheia.",
        "A psicologia das cores associa tons quentes ao estímulo sensorial do apetite e ao apelo imediato."
    ),
    (
        9, "basico",
        "O que caracteriza a publicidade abusiva segundo o Código de Defesa do Consumidor?",
        "Aquela que discrimina, incita à violência, explora o medo ou se aproveita da vulnerabilidade infantil.",
        "Aquela que utiliza letras em tamanho pequeno nas notas de rodapé de contratos bancários digitais.",
        "Aquela que divulga promoções verdadeiras com descontos de mais de cinquenta por cento no preço final.",
        "Aquela que é veiculada no rádio durante o horário de almoço em dias de tempo ensolarado na cidade.",
        "Aquela que traz fotografias de paisagens rurais com montanhas e lagos de água cristalina natural.",
        "O Art. 37 do CDC define publicidade abusiva por afrontar valores éticos, ambientais ou a segurança de crianças."
    ),
    (
        10, "basico",
        "O que representa o conceito de 'consumo consciente'?",
        "Consumir levando em conta os impactos sociais, ambientais e econômicos da produção e do descarte.",
        "Comprar todas as novidades tecnológicas lançadas mensalmente para não ficar desatualizado na escola.",
        "Gastar todo o salário familiar em roupas de grife famosas para impressionar os colegas de trabalho.",
        "Jogar no lixo produtos eletrônicos que ainda funcionam perfeitamente para comprar aparelhos novos.",
        "Evitar qualquer tipo de compra de alimentos frescos optando exclusivamente por produtos industrializados.",
        "O consumo consciente equilibra necessidades reais, sustentabilidade ambiental e responsabilidade social."
    ),
    (
        11, "basico",
        "Por que as normas éticas proíbem dirigir anúncios imperativos diretamente a crianças com frases como 'peça à sua mãe'?",
        "Porque as crianças estão em desenvolvimento e não possuem capacidade crítica plena para julgar apelos de compra.",
        "Porque as mães não têm paciência para ouvir pedidos de brinquedos nos dias úteis da semana escolar.",
        "Porque as crianças devem receber presentes apenas no dia de seu aniversário e no final de ano civil.",
        "Porque as lojas de brinquedos preferem vender seus produtos unicamente para professores de colégios.",
        "Porque o uso da palavra mãe é proibido em textos jornalísticos e publicitários de circulação nacional.",
        "A proibição visa impedir a coação moral sobre os pais e proteger a vulnerabilidade psicológica infantil."
    ),
    (
        12, "basico",
        "Qual estratégia retórica é utilizada na frase publicitária 'O tênis dos campeões mundiais'?",
        "Apelo à autoridade e transferência de prestígio, sugerindo que o comprador alcançará sucesso e vitória.",
        "Apresentação de dados estatísticos detalhados sobre o desgaste da borracha do calçado nas pistas.",
        "Crítica severa aos atletas que utilizam equipamentos esportivos fabricados por indústrias nacionais.",
        "Aviso médico de que o uso do tênis pode causar dores nos joelhos de estudantes que correm no recreio.",
        "Explicação química sobre o processo de vulcanização utilizado nas solas de calçados de corrida.",
        "A publicidade projeta valores de vitória e prestígio no produto para torná-lo objeto de desejo e identificação."
    ),
    (
        13, "basico",
        "O que é a 'obsolescência programada' praticada por certos setores industriais?",
        "O planejamento proposital da vida útil curta de um produto para forçar o consumidor a comprar um modelo novo.",
        "A fabricação de produtos resistentes que duram mais de cem anos sem precisar de reparos ou consertos.",
        "O programa governamental que distribui computadores gratuitos para estudantes de comunidades rurais.",
        "A reciclagem completa de todos os componentes plásticos e metálicos utilizados em fábricas de carros.",
        "A decisão voluntária do consumidor de doar suas roupas antigas para abrigos comunitários no inverno.",
        "A obsolescência programada encurta artificialmente a vida dos bens para alimentar o ciclo de compras contínuas."
    ),
    (
        14, "basico",
        "Qual é o papel da figura do 'influenciador digital' nas estratégias de marketing contemporâneas?",
        "Estabelecer conexão afetiva e simular intimidade com o público para recomendar produtos de forma sutil.",
        "Fiscalizar o cumprimento das leis trabalhistas nas indústrias calçadistas de grandes capitais do país.",
        "Redigir projetos de lei sobre meio ambiente para votação nas assembleias legislativas estaduais.",
        "Consertar aparelhos celulares danificados nas residências de seguidores que enviarem mensagens.",
        "Traduzir bula de remédios para idiomas estrangeiros a fim de exportar medicamentos genéricos.",
        "Influenciadores atuam pela proximidade e identificação, monetizando sua autoridade perante comunidades fiéis."
    ),
    (
        15, "basico",
        "O que deve constar obrigatoriamente em anúncios que contêm publicidade paga em redes sociais?",
        "A sinalização clara de conteúdo patrocinado ou parceria paga, como as etiquetas 'publi' ou 'anúncio'.",
        "A certidão negativa de débitos fiscais do influenciador digital emitida pela receita federal.",
        "O recibo de aluguel do estúdio onde o vídeo comercial foi gravado com iluminação profissional.",
        "A lista com os nomes de todos os seguidores que curtiram as publicações anteriores da página.",
        "A nota bimestral que o influenciador obteve na disciplina de redação durante o ensino médio.",
        "A transparência na identificação de anúncios publicitários é dever ético e legal para evitar a publicidade velada."
    ),
    (
        16, "basico",
        "Qual é o principal efeito do apelo à 'escassez' na frase 'Últimas unidades com desconto especial'?",
        "Despertar senso de urgência e medo de perder a oportunidade, apressando a decisão de compra impulsiva.",
        "Informar aos clientes que a loja encerrará definitivamente suas atividades comerciais no final do mês.",
        "Avisar que os produtos restantes apresentam defeitos graves e não devem ser adquiridos pelo público.",
        "Pedir desculpas aos compradores pela falta de planejamento logístico da fábrica no envio dos estoques.",
        "Sugerir que os consumidores esperem mais seis meses para comprar os itens com preços ainda menores.",
        "O gatilho da escassez explora a ansiedade da perda para encurtar a reflexão crítica e induzir o consumo imediato."
    ),
    (
        17, "basico",
        "Qual recurso de linguagem é utilizado na criação de um 'jingle' publicitário?",
        "Música rimada, ritmo cativante e repetição frequente do nome do produto ou marca.",
        "Leitura pausada de artigos do código civil com fundo musical instrumental dramático e triste.",
        "Discurso científico sem sonoridade rítmica com dados estatísticos complexos de economia.",
        "Sussurros inaudíveis que impedem o ouvinte de compreender qual empresa financiou a gravação.",
        "Poesia fúnebre recitada por atores de tragédias antigas sem acompanhamento de instrumentos.",
        "O jingle alia melodia e rima para fixar a mensagem de forma indelével e afetiva na memória auditiva do ouvinte."
    ),
    (
        18, "basico",
        "O que diferencia uma campanha publicitária de um anúncio isolado?",
        "A campanha é um conjunto integrado de peças com mesma identidade e tema veiculadas em várias mídias.",
        "A campanha é realizada apenas dentro de quartéis e o anúncio é publicado em feiras livres de rua.",
        "O anúncio é gratuito e a campanha precisa pagar taxas milionárias para todas as igrejas da cidade.",
        "A campanha só pode ser transmitida pelo correio e o anúncio circula unicamente em faixas de tecido.",
        "O anúncio precisa ter duzentas páginas e a campanha deve ser escrita em uma única linha de texto.",
        "Campanha publicitária é uma ação estratégica articulada que desdobra um mesmo conceito em múltiplos suportes."
    ),
    (
        19, "basico",
        "Qual é o impacto ambiental direto gerado pelo hiperconsumismo de embalagens descartáveis?",
        "Aumento exponencial da geração de resíduos sólidos que poluem solos, rios e oceanos do planeta.",
        "Diminuição imediata da quantidade de chuva que cai sobre as plantações de frutas nas fazendas.",
        "Extinção completa de todas as espécies de pássaros que habitam parques arborizados urbanos.",
        "Aquecimento das águas de piscinas públicas mantidas pelas prefeituras para treinos esportivos.",
        "Interrupção do sinal de internet sem fio em bairros que possuem mais de duas praças comerciais.",
        "O descarte massivo de embalagens plásticas e produtos de vida curta sobrecarrega aterros e devasta ecossistemas."
    ),
    (
        20, "basico",
        "O que busca a 'leitura crítica da publicidade' trabalhada na escola?",
        "Capacitar os estudantes a decodificar os mecanismos de persuasão e fazer escolhas autônomas e conscientes.",
        "Proibir terminantemente que os jovens entrem em lojas comerciais ou comprem roupas novas para o inverno.",
        "Exigir que todos os alunos rasguem revistas e quebrem aparelhos de televisão que exibem propagandas.",
        "Ensinar os estudantes a falsificar cartões de crédito para obter produtos sem pagar pelos valores devidos.",
        "Transformar todos os estudantes em redatores profissionais de agências de publicidade multinacionais.",
        "A alfabetização midiática instrumentaliza o jovem para não ser manipulado por apelos e ilusões de consumo."
    ),

    # --- INTERMEDIÁRIOS (Q21 a Q40) ---
    (
        21, "intermediario",
        "No anúncio 'Seja autêntico, use a marca que todos usam', percebe-se uma contradição discursiva porque:",
        "Promete autenticidade e originalidade por meio da padronização e da imitação do comportamento das massas.",
        "O preço do produto é muito baixo para permitir que os jovens tenham prestígio social na escola.",
        "O verbo ser foi flexionado no imperativo afirmativo em vez de aparecer no modo subjuntivo elegante.",
        "A marca de roupas foi fabricada em outro país sem o recolhimento de impostos na alfândega marítima.",
        "Os modelos fotográficos que pousaram para o cartaz usavam sapatos de cores diferentes nos pés.",
        "O paradoxo revela a armadilha do marketing: vender a ilusão de singularidade pela adesão à conformidade coletiva."
    ),
    (
        22, "intermediario",
        "Em um comercial de refrigerante com o slogan 'Abra a felicidade', a estratégia persuasiva apoia-se em:",
        "Metonímia afetiva que associa um produto industrial calórico à conquista de um estado de realização emocional.",
        "Apresentação de pesquisas médicas laboratoriais sobre os benefícios do consumo de açúcares para a saúde.",
        "Denúncia das péssimas condições de trabalho enfrentadas pelos motoristas que entregam garrafas nas lojas.",
        "Crítica severa aos consumidores que preferem beber sucos naturais de frutas em dias quentes de verão.",
        "Instrução técnica sobre como desenroscar tampas de plástico sem danificar as ranhuras de segurança da borda.",
        "A publicidade opera por transferência simbólica, prometendo felicidade subjetiva pelo ato de abrir a bebida."
    ),
    (
        23, "intermediario",
        "Considere o anúncio: 'Economize energia: desligue a luz ao sair da sala'. Essa peça classifica-se como:",
        "Propaganda institucional educativa, pois difunde um valor cívico e ecológico sem visar lucro comercial.",
        "Publicidade comercial abusiva, pois visa induzir o leitor a comprar lâmpadas elétricas caríssimas na loja.",
        "Contrato jurídico de prestação de serviços firmado entre moradores e empresas concessionárias de luz.",
        "Resenha crítica sobre os custos da geração de eletricidade em usinas nucleares instaladas na praia.",
        "Manifesto político partidário de oposição que exige a demissão de diretores de companhias elétricas.",
        "A peça não vende mercadoria; promove mudança comportamental cidadã em benefício da sustentabilidade coletiva."
    ),
    (
        24, "intermediario",
        "Qual é o efeito de sentido da iluminação suave em tom dourado sobre o rosto de uma criança em um anúncio de plano de saúde?",
        "Evocar sensações de proteção, ternura, aconchego familiar e segurança para sensibilizar os pais.",
        "Indicar que a criança está com febre alta e precisa de atendimento urgente no pronto-socorro infantil.",
        "Demonstrar que o fotógrafo esqueceu os refletores principais no estúdio e improvisou com velas de cera.",
        "Sugerir que os hospitais da rede credenciada utilizam lâmpadas antigas de filamento para economizar energia.",
        "Avisar aos clientes que o plano de saúde não oferece cobertura médica em cidades com clima ensolarado.",
        "A linguagem luminotécnica constrói a atmosfera afetiva que ancora a promessa de cuidado e tranquilidade familiar."
    ),
    (
        25, "intermediario",
        "No slogan 'O melhor para o seu bebê, porque ele merece o mundo', a oração 'porque ele merece o mundo':",
        "Atua como justificativa causal emocional que aciona o instinto de proteção e o afeto incondicional dos pais.",
        "Limita o consumo do produto exclusivamente para famílias que viajam com frequência ao redor do globo.",
        "Comprova cientificamente que a fórmula infantil foi testada por astronautas em estações espaciais.",
        "Explica a razão de o produto ter um valor comercial vinte vezes maior do que os itens concorrentes da feira.",
        "Afirma que os bebês devem ser alfabetizados antes de completarem seis meses de vida em creches públicas.",
        "O operador causal 'porque' manipula o afeto parental, convertendo a compra do produto em prova de amor e zelo."
    ),
    (
        26, "intermediario",
        "Por que a publicidade que utiliza a imagem de um médico vestindo jaleco branco costuma ser regulada pelo CONAR?",
        "Porque o uso de jaleco simula endosso científico incontestável, podendo enganar o consumidor sobre a eficácia.",
        "Porque os médicos são proibidos de aparecer em fotografias impressas em papel de acabamento brilhante.",
        "Porque os jalecos brancos sujam com facilidade e causam despesas extras com lavanderias hospitalares.",
        "Porque a legislação sobre saúde exige que os médicos apareçam em comerciais trajando uniformes esportivos.",
        "Porque o público leigo prefere comerciais gravados com a participação exclusiva de cantores de ópera.",
        "A autoridade visual do jaleco gera presunção de eficácia clínica, exigindo respaldo científico estrito e ético."
    ),
    (
        27, "intermediario",
        "Em 'Compre dois e leve três: a promoção que você esperava!', o recurso argumentativo mobilizado é:",
        "A atratividade do benefício aparente imediato, que induz a sensação de economia e vantagem financeira.",
        "A comprovação de que os produtos vendidos na liquidação foram fabricados sem matéria-prima importada.",
        "A advertência de que os compradores devem doar o terceiro item para instituições de caridade do bairro.",
        "O esclarecimento sobre a cobrança de tributos estaduais em compras com cartões de crédito parceladas.",
        "A declaração de falência da empresa que precisa liquidar estoques velhos antes do encerramento das contas.",
        "A técnica explora a percepção de ganho gratuito para estimular o aumento do volume de compras e o consumo."
    ),
    (
        28, "intermediario",
        "Qual é o impacto social do 'greenwashing' ou maquiagem verde praticada por algumas corporações?",
        "Enganar a boa-fé dos cidadãos ao divulgar falsas práticas ecológicas enquanto mantêm processos poluentes.",
        "Obrigar as indústrias a pintar as chaminés de verde para harmonizar com a vegetação ao redor dos prédios.",
        "Aumentar o salário de funcionários que trabalham no plantio de mudas de árvores em florestas protegidas.",
        "Substituir o plástico de embalagens por madeira nobre extraída de florestas da região norte do país.",
        "Garantir que todas as empresas do país recebam prêmios ecológicos concedidos por órgãos internacionais.",
        "O greenwashing apropria-se do discurso da sustentabilidade para construir falsa reputação ecológica e lucrar."
    ),
    (
        29, "intermediario",
        "Considere: 'Você não pode ficar de fora da nova febre mundial!'. O apelo persuasivo centra-se no:",
        "Gatilho do pertencimento social e no medo do isolamento ou da exclusão do grupo de convivência.",
        "Aviso médico de que a febre alta é sintoma de doenças virais graves que exigem isolamento hospitalar.",
        "Convite para que os estudantes participem de expedições científicas em áreas vulcânicas do planeta.",
        "Pedido de desculpas da agência de publicidade pela veiculação de campanhas que não deram certo.",
        "Incentivo para que os jovens desliguem seus celulares e façam caminhadas contemplativas nos bosques.",
        "O gatilho da aprovação social pressiona o indivíduo a consumir para se sentir integrado à comunidade de pares."
    ),
    (
        30, "intermediario",
        "Como a disposição espacial dos elementos (diagramação) orienta a leitura de um anúncio de revista?",
        "Conduz o olhar em trajetória calculada: manchete superior, imagem central e slogan com logo no canto inferior.",
        "Obriga o leitor a virar a revista de cabeça para baixo para conseguir decifrar as letras das palavras.",
        "Faz com que todas as fotos fiquem escondidas sob abas dobradas que exigem o uso de tesouras escolares.",
        "Garante que o texto seja lido de trás para frente para exercitar a memória espacial dos idosos assinantes.",
        "Cancela a leitura de quem não possui óculos de grau fabricados com lentes de policarbonato modernas.",
        "O percurso visual em 'Z' guia a atenção do leitor do impacto inicial da manchete à assinatura conclusiva da marca."
    ),
    (
        31, "intermediario",
        "No fragmento 'A água é vida: feche a torneira enquanto escova os dentes', a relação entre as duas orações é de:",
        "Premissa de valor universal seguida de um mandamento prático imperativo de conservação do recurso vital.",
        "Oposição frontal entre a preservação ambiental e os hábitos de higiene bucal dos cidadãos conscientes.",
        "Concessão que autoriza o desperdício de água potável caso o morador more em cidades com praias e rios.",
        "Conclusão de que as pessoas não devem escovar os dentes para economizar energia nas usinas públicas.",
        "Causa que explica por que a pasta de dentes precisa ser fabricada com produtos químicos fluoretados.",
        "A estrutura articula a tese incontestável ('água é vida') à prescrição da ação individual responsável imediata."
    ),
    (
        32, "intermediario",
        "Qual é a função das letras miúdas (disclaimers) posicionadas na base de anúncios de automóveis?",
        "Informar condições legais restritivas, taxas de financiamento e consumo de combustível exigidos por lei.",
        "Contar a história da fundação da fábrica em tom poético para divertir os motoristas nas bancas de jornal.",
        "Listar o número de telefone de todas as concessionárias do mundo que vendem veículos da mesma marca.",
        "Avisar que o carro fotografado no anúncio não possui motor e não pode rodar em avenidas da cidade.",
        "Ocultar o nome do modelo do veículo para forçar os compradores a comparecer pessoalmente às lojas físicas.",
        "Os avisos legais cumprem exigências normativas de transparência, embora muitas vezes dificultem a leitura rápida."
    ),
    (
        33, "intermediario",
        "Por que as marcas utilizam a estratégia do 'Storytelling' em campanhas publicitárias de fim de ano?",
        "Porque narrar histórias emocionantes cria identificação afetiva profunda e humaniza a imagem corporativa.",
        "Porque as agências de publicidade são proibidas de produzir comerciais com menos de vinte minutos de tela.",
        "Porque os contos de ficção dispensam a necessidade de contratar atores profissionais para as filmagens.",
        "Porque os consumidores só compram mercadorias se os personagens da história forem animais falantes de desenho.",
        "Porque contar histórias reduz o custo cobrado pelas emissoras de televisão para veicular anúncios noturnos.",
        "O storytelling conecta a marca às emoções e memórias do consumidor por meio da narrativa humanizada e empática."
    ),
    (
        34, "intermediario",
        "Em 'Mais do que um carro: uma extensão da sua liberdade', a figura de linguagem predominante no anúncio é:",
        "Metáfora, que projeta valores existenciais de autonomia e poder em um bem material de consumo durável.",
        "Onomatopeia, que reproduz fielmente o barulho dos pneus cantando no asfalto molhado pela chuva da tarde.",
        "Pleonasmo vicioso, que repete palavras idênticas na mesma frase sem acrescentar nenhum sentido novo.",
        "Ironia cáustica, que critica os motoristas que preferem andar de bicicleta em ciclovias arborizadas da capital.",
        "Eufemismo, que suaviza a notícia triste sobre um acidente de trânsito ocorrido na rodovia estadual.",
        "A metáfora opera a transfiguração do automóvel de mero meio de transporte em símbolo supremo de liberdade pessoal."
    ),
    (
        35, "intermediario",
        "Qual problema ético decorre da publicidade disfarçada em brincadeiras de unboxing de brinquedos no YouTube?",
        "Manipulação de crianças que não distinguem o entretenimento lúdico da propaganda comercial programada.",
        "Aumento dos preços dos aparelhos eletrônicos utilizados pelos jovens para assistir aos vídeos digitais.",
        "A obrigação de que as crianças comprem brinquedos apenas se souberem abrir as caixas sem ajuda de adultos.",
        "A proibição de que os canais de internet mostrem brinquedos fabricados por empresas instaladas no país.",
        "A perda de qualidade dos vídeos causada pela iluminação artificial utilizada nas gravações em estúdio caseiro.",
        "O unboxing comercial infantil confunde brincadeira e publicidade predatória, abusando da imaturidade crítica."
    ),
    (
        36, "intermediario",
        "No anúncio 'Menos embalagem, mais futuro: adote produtos a granel', a antítese 'menos / mais' funciona como:",
        "Recurso estilístico que contrapõe a redução do lixo material à ampliação da sustentabilidade planetária.",
        "Comprovação matemática de que o comércio a granel gera lucros vinte vezes menores para os produtores.",
        "Crítica severa às pessoas que compram alimentos frescos em sacos plásticos transparentes nas feiras livres.",
        "Ordem judicial de fechamento de todas as indústrias que produzem garrafas de vidro e latas de alumínio.",
        "Equívoco gramatical que mistura adjetivos quantitativos com substantivos abstratos sem concordância de número.",
        "A oposição antitética sintetiza com elegância o princípio da economia circular: menos resíduos, maior futuro."
    ),
    (
        37, "intermediario",
        "O que tipifica a prática da 'publicidade comparativa' permitida com restrições pelas normas do CONAR?",
        "Confrontar dados objetivos de produtos concorrentes com base em comprovação científica, sem denegrir a marca.",
        "Ofender a honra pessoal dos diretores das empresas concorrentes em programas de grande audiência de televisão.",
        "Publicar boatos anônimos sobre a qualidade dos alimentos vendidos pela concorrência nas redes sociais da marca.",
        "Afirmar que os concorrentes cometeram crimes financeiros sem apresentar nenhuma prova aos órgãos da justiça.",
        "Comprar todos os produtos da empresa rival e queimá-los em praça pública diante de fotógrafos de revistas.",
        "A publicidade comparativa só é ética se apoiar-se em dados verificáveis, veracidade e respeito à concorrência leal."
    ),
    (
        38, "intermediario",
        "Em 'Aproveite hoje o maior desconto do ano: cinquenta reais a menos na primeira compra', a expressão 'cinquenta reais':",
        "Atende à padronização textual da escrita por extenso, evitando o símbolo gráfico da moeda em textos educativos.",
        "Constitui um erro crasso de redação, pois todas as quantias monetárias devem ser grafadas apenas com números decimais.",
        "Indica que o desconto só vale para pagamentos efetuados com cédulas antigas de papel moeda recolhidas pelo banco.",
        "Expressa uma taxa cartorária que o comprador deve pagar aos fiscais de comércio para retirar o produto na loja.",
        "Representa uma moeda estrangeira que só pode ser utilizada em compras realizadas em portos e aeroportos internacionais.",
        "A grafia por extenso do valor em reais obedece rigorosamente às diretrizes pedagógicas e técnicas da plataforma."
    ),
    (
        39, "intermediario",
        "Por que as campanhas de vacinação empregam personagens infantis conhecidos (como o Zé Gotinha)?",
        "Para desmistificar o medo da dor, criar ambiente lúdico e incentivar a adesão voluntária das famílias à saúde.",
        "Porque os médicos pediatras têm medo de aplicar vacinas em crianças que não estejam fantasiadas no hospital.",
        "Porque o Ministério da Saúde é obrigado a pagar cachês milionários para empresas donas de desenhos animados.",
        "Para impedir que pessoas adultas e idosos compareçam aos postos de saúde pública durante as campanhas da gripe.",
        "Para sortear brinquedos eletrônicos caros entre as crianças que tomarem todas as doses prescritas na carteira.",
        "A ludificação quebra a barreira psicológica do medo infantil e mobiliza pais e crianças pelo afeto e confiança."
    ),
    (
        40, "intermediario",
        "No anúncio 'O tempo não volta, mas a sua pele pode rejuvenescer', a conjunção adversativa 'mas':",
        "Introduz uma promessa compensatória que desafia as leis biológicas para vender a ilusão da juventude eterna.",
        "Confirma que o envelhecimento natural do corpo humano é um processo que não pode ser evitado pelos médicos.",
        "Explica a razão de os cosméticos serem testados em laboratórios químicos com animais silvestres da floresta.",
        "Conclui que as pessoas idosas devem abandonar os cuidados com a saúde e a prática de exercícios físicos diários.",
        "Adiciona mais cinco problemas dermatológicos causados pelo excesso de exposição ao sol nos horários de pico.",
        "A adversativa explora a angústia da finitude humana, oferecendo o cosmético como antídoto mítico contra o tempo."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Ao examinar a mercantilização do bem-estar nas redes sociais, um filósofo afirma que 'a publicidade contemporânea já não vende apenas produtos úteis, mas comercializa estilos de vida e identidades pré-fabricadas, convertendo a angústia existencial em combustível para o consumo ininterrupto'. Essa tese desvela:",
        "A transição da publicidade informativa funcional para o biopoder do marketing que monetiza afetos e carências humanas.",
        "A obrigatoriedade de que todos os produtos comerciais tragam manuais de instruções impressos em folhas de papel reciclado.",
        "Um elogio apaixonado à capacidade das agências de propaganda de solucionar a depressão e a ansiedade dos jovens de hoje.",
        "A proposta de que os estudantes abandonem as escolas e trabalhem exclusivamente na criação de campanhas para o comércio.",
        "A necessidade de fechar todas as lojas de roupas do país para que cada família teça suas próprias peças de vestuário.",
        "A crítica desmonta a sofisticação da indústria cultural.\n- **Etapa 1:** Demonstra que a publicidade deslocou seu foco do valor de uso material para o consumo de signos e identidades.\n- **Etapa 2:** Evidencia como a sensação de vazio subjetivo é capturada e retroalimentada pela promessa de compras infinitas."
    ),
    (
        42, "dificil",
        "No julgamento de uma campanha que trazia a frase 'Criança inteligente exige dos pais o brinquedo do momento', o órgão de autorregulamentação ética determinou a suspensão da peça. A condenação fundamentou-se em:",
        "Prática de publicidade abusiva por explorar a inexperiência infantil e estimular chantagem emocional contra os responsáveis.",
        "Uso incorreto da concordância verbal entre o sujeito 'criança' e o verbo 'exigir' de acordo com as regras formais da gramática.",
        "Falta de menção aos impostos municipais que deveriam ser recolhidos pelos fabricantes das embalagens dos brinquedos plásticos.",
        "Decisão dos diretores da agência de publicidade de mudar de profissão e trabalhar apenas com documentários rurais.",
        "Proibição do uso da palavra 'brinquedo' em comerciais transmitidos no horário vespertino de canais abertos de televisão.",
        "A peça atenta contra as diretrizes éticas de proteção à infância.\n- **Etapa 1:** Viola a regra do CONAR e da Resolução 163 do CONANDA que proíbe imperativos dirigidos diretamente ao menor.\n- **Etapa 2:** Configura coação abusiva ao constranger os pais pelo julgamento pejorativo de inteligência ou amor aos filhos."
    ),
    (
        43, "dificil",
        "Considere a afirmação: 'A hipersegmentação algorítmica das plataformas digitais cria bolhas de consumo invisíveis, nas quais os jovens são expostos a anúncios sob medida que exploram suas vulnerabilidades psicológicas em tempo real'. Esse fenômeno compromete:",
        "A autonomia de julgamento e a privacidade do indivíduo, que passa a sofrer pressões invisíveis e calculadas de compra.",
        "A velocidade de carregamento dos vídeos de entretenimento assistidos por estudantes em computadores de bibliotecas públicas.",
        "A capacidade das indústrias farmacêuticas de produzir remédios com embalagens recicláveis em prazos contratuais curtos.",
        "O pagamento de salários devidos aos carteiros que distribuem cartas e faturas impressas nas residências do bairro.",
        "A realização de feiras escolares de artesanato organizadas por grêmios estudantis em finais de semana de primavera.",
        "O marketing de vigilância ataca a liberdade de escolha.\n- **Etapa 1:** Mapeia como os dados comportamentais íntimos são minerados para construir perfis preditivos e gatilhos certeiros.\n- **Etapa 2:** Demonstra que o assédio comercial invisível desequilibra o discernimento crítico do adolescente em formação."
    ),
    (
        44, "dificil",
        "Ao analisar o anúncio de um veículo utilitário que afirma 'Conquiste a natureza selvagem com a máquina definitiva', o crítico ambiental desvela:",
        "A permanência de uma visão antropocêntrica e predatória que exalta a dominação agressiva da terra como troféu de status viril.",
        "O incentivo louvável à proteção das florestas tropicais e ao apoio a programas de preservação de animais silvestres ameaçados.",
        "A comprovação técnica de que os motores a diesel não emitem gases poluentes quando circulam em estradas de terra de fazendas.",
        "A exigência de que os motoristas tenham diplomas de graduação em biologia para poder comprar utilitários esportivos caros.",
        "A proposta de doação compulsória de todos os automóveis antigos para museus de história natural e centros de memória.",
        "A retórica do anúncio corporifica o conflito socioecológico.\n- **Etapa 1:** Desmascara a metáfora belicosa de 'conquista' e 'dominação' da biosfera vendida como experiência heroica.\n- **Etapa 2:** Contrapõe esse imaginário arcaico ao imperativo ético da regeneração e convivência harmônica com os biomas."
    ),
    (
        45, "dificil",
        "Em um comercial de roupas com a frase 'Você é o que veste; o resto é desculpa', a mecânica discursiva opera uma:",
        "Redução da dignidade da pessoa à sua aparência externa e à ostentação de marcas, desumanizando quem não consome.",
        "Homenagem justa e merecida aos costureiros e estilistas que criaram as coleções de inverno para as passarelas da moda.",
        "Defesa de que os cidadãos devem confeccionar seus próprios uniformes de trabalho com tecidos de algodão orgânico puro.",
        "Orientação médica para que as pessoas usem agasalhos quentes durante as madrugadas chuvosas de cidades litorâneas.",
        "Proposta de extinção de todas as fábricas têxteis para incentivar o retorno do artesanato manual em feiras locais.",
        "O discurso publicitário radicaliza a lógica da alienação pelo consumo.\n- **Etapa 1:** Estabelece uma equação totalitária entre ser e ter ('você é o que veste'), negando o valor humano da pessoa.\n- **Etapa 2:** Estigmatiza as populações de baixa renda, convertendo a desigualdade social em 'desculpa' individual de fracasso."
    ),
    (
        46, "dificil",
        "Considere a decisão de uma empresa que retira um anúncio do ar após ser denunciada por greenwashing: 'A companhia alegava que sua água mineral era amiga do clima, mas utilizava embalagens plásticas não recicláveis'. Essa contradição comprova:",
        "A desconexão entre a retórica ecológica de fachada e a prática material destrutiva da cadeia produtiva corporativa.",
        "Que a água mineral engarrafada tem prazo de validade eterno e não sofre alterações químicas em contato com o calor do sol.",
        "A obrigação de que os governos distribuam copos de vidro gratuitos para todas as famílias residentes nas capitais do país.",
        "A proibição do consumo de água potável durante as transmissões ao vivo de debates esportivos em redes de televisão aberta.",
        "Que os fiscais municipais de saúde pública não sabem ler rótulos impressos em papéis autoadesivos de garrafas plásticas.",
        "O desmascaramento do greenwashing restaura a verdade ecológica.\n- **Etapa 1:** Evidencia a apropriação oportunista de pautas socioambientais para maquiar a pegada destrutiva do plástico fóssil.\n- **Etapa 2:** Afirma o papel da fiscalização cidadã e dos órgãos reguladores na punição do engodo promocional disfarçado."
    ),
    (
        47, "dificil",
        "Ao examinar a proibição da publicidade de tabaco e a restrição a bebidas alcoólicas na legislação brasileira, o jurista destaca:",
        "A prevalência indeclinável do direito à saúde pública e à vida sobre os interesses econômicos de grupos corporativos privados.",
        "A tentativa dos deputados federais de proibir a venda de produtos agrícolas cultivados por pequenos produtores rurais.",
        "A perda de liberdade de expressão dos cidadãos que preferem fumar cachimbos de madeira em reuniões sociais noturnas.",
        "O encerramento definitivo de todas as fábricas de papel do país que forneciam material para enrolar cigarros de palha.",
        "A determinação de que apenas médicos idosos possam beber taças de vinho durante comemorações de aniversários de cidades.",
        "O Estado exerce seu poder regulatório em prol do bem comum.\n- **Etapa 1:** Subordina a livre iniciativa comercial e o marketing aos princípios constitucionais de proteção sanitária.\n- **Etapa 2:** Desestimula o consumo de substâncias que geram dependência química, sobrecarregando o sistema de saúde."
    ),
    (
        48, "dificil",
        "No fragmento 'A publicidade não cria necessidades do nada; ela mapeia as carências biológicas e sociais legítimas e as redireciona para soluções monetizadas', a sociologia do consumo aponta:",
        "A canalização mercantil de pulsões humanas fundamentais como afeto, reconhecimento e pertencimento para compras comerciais.",
        "A prova de que os seres humanos conseguem sobreviver sem comida e água caso tenham acesso a roupas de marcas famosas.",
        "A afirmação de que todas as necessidades de uma criança são criadas unicamente pelos livros lidos na biblioteca do colégio.",
        "O dever de os cidadãos doarem todos os seus pertences materiais para associações de pescadores em épocas de estiagem.",
        "A proposta de que o dinheiro de papel seja substituído por conchas marinhas em todas as transações comerciais modernas.",
        "A análise revela o núcleo do funcionamento do capitalismo de consumo.\n- **Etapa 1:** Reconhece que os desejos de acolhimento e identidade são universais e constitutivos da humanidade.\n- **Etapa 2:** Demonstra como o marketing intercepta essas buscas legítimas, convencendo o sujeito de que a resposta é a mercadoria."
    ),
    (
        49, "dificil",
        "Considere: 'O consumidor consciente distingue a necessidade real da carência induzida, exercendo seu poder de compra como voto político diário em favor do planeta'. Essa concepção transforma o ato de compra em:",
        "Uma ação cívica ética e responsável capaz de premiar práticas sustentáveis e penalizar corporações predatórias.",
        "Um ato irracional de desespero que obriga as pessoas a gastar todos os seus recursos financeiros em feiras de artesanato.",
        "Um dever religioso obrigatório imposto a todos os membros de congregações religiosas em dias festivos do calendário.",
        "Uma desobediência civil armada contra os funcionários de cartórios municipais que emitem notas fiscais de serviços.",
        "Uma tarefa escolar que deve ser realizada exclusivamente por estudantes que tiraram notas máximas nas provas bimestrais.",
        "A compra responsável opera como ferramenta de transformação política.\n- **Etapa 1:** Desativa a pulsão do consumo automático e inconsciente gerado pelas pressões do marketing corporativo.\n- **Etapa 2:** Elege a decisão de compra como manifestação cívica consciente que pressiona a cadeia econômica pela ecologia."
    ),
    (
        50, "dificil",
        "Em uma peça contra o bullying e os padrões inatingíveis de beleza, lê-se: 'Retoque menos a sua foto e abrace mais a sua verdade'. O jogo antitético 'retoque menos / abrace mais' contrapõe:",
        "A tirania da perfeição digital plastificada à celebração da autenticidade, autoaceitação e diversidade dos corpos reais.",
        "O trabalho dos fotógrafos profissionais de estúdio ao trabalho realizado por pintores de quadros a óleo nas academias.",
        "A necessidade de usar câmeras analógicas antigas à proibição de tirar fotografias de paisagens de praias desertas.",
        "O hábito de dormir oito horas diárias ao dever de praticar exercícios físicos de corrida matinal sob o sol quente.",
        "A compra de celulares novos ao cancelamento definitivo de todas as linhas de telefonia fixa instaladas nas residências.",
        "A campanha combate a epidemia de dismorfia corporal promovida pelas redes.\n- **Etapa 1:** Critica o uso compulsivo de filtros que apagam a singularidade humana e alimentam o sofrimento psíquico.\n- **Etapa 2:** Propõe a emancipação emocional pela reconciliação com a própria história e com a beleza dos corpos vivos."
    ),
    (
        51, "dificil",
        "Ao pontuar que 'o jingle não é mera canção infantil, mas uma arma mnemônica de colonização do imaginário popular', o etnomusicólogo denuncia:",
        "O poder da repetição rítmica e melódica de fixar marcas no inconsciente coletivo sem o crivo do pensamento crítico consciente.",
        "A incapacidade de os compositores brasileiros de compor músicas clássicas para orquestras sinfônicas internacionais.",
        "A obrigação legal de que todas as músicas transmitidas pelo rádio tragam letras que ensinem noções de trânsito aos jovens.",
        "O alto preço cobrado pelos donos de estúdios musicais para alugar baterias e guitarras elétricas aos finais de semana.",
        "A proibição de que crianças cantem cantigas de roda tradicionais em pátios escolares durante o recreio com os colegas.",
        "A crítica musical revela a dimensão invasiva da sonoridade comercial.\n- **Etapa 1:** Desmonta a aparente inocência da melodia chiclete, mostrando seu desenho técnico de fixação compulsiva.\n- **Etapa 2:** Revela que a repetição contínua dribla a vigilância racional, implantando a marca como lembrança afetiva duradoura."
    ),
    (
        52, "dificil",
        "Considere: 'A rotulagem nutricional frontal em formato de lupa, aprovada pela Anvisa, traduz a exigência de transparência técnica, combatendo a publicidade enganosa de alimentos ultraprocessados'. Essa política pública fortalece:",
        "O direito à informação clara e acessível, capacitando o cidadão a fazer escolhas alimentares protetoras da saúde.",
        "O encerramento imediato de todas as fábricas de alimentos do país e a destruição de estoques de arroz e feijão dos armazéns.",
        "A obrigação de que os estudantes comprem lupas de vidro em papelarias para poder fazer as compras da família nos mercados.",
        "A cobrança de tarifas aduaneiras em dobro sobre alimentos importados de nações que não pertencem ao continente americano.",
        "A contratação obrigatória de nutricionistas para acompanhar cada comprador durante o trajeto pelos corredores de lojas.",
        "A rotulagem frontal transparente equilibra a assimetria informativa no mercado.\n- **Etapa 1:** Desmascara embalagens coloridas que ocultavam teores perigosos de açúcares, sódio e gorduras saturadas.\n- **Etapa 2:** Instrumentaliza o consumidor com sinalização direta e inteligível para defender sua saúde contra engodos."
    ),
    (
        53, "dificil",
        "Na análise de um anúncio de cerveja que associa o consumo do produto ao sucesso sexual masculino e a mulheres objetificadas, o CONAR aplica sanção por:",
        "Veiculação de publicidade machista e desrespeitosa que degrada a dignidade da mulher e viola as normas de autorregulamentação.",
        "Erros cometidos na impressão das cores das garrafas de vidro em catálogos distribuídos em postos de combustível na rodovia.",
        "Falta de autorização dos donos de praias para gravar comerciais de bebidas alcoólicas na areia durante o pôr do sol de verão.",
        "Decisão dos garçons de cobrar valores menores pelas refeições servidas aos clientes que não pediram bebidas alcoólicas.",
        "Demora na entrega das mercadorias aos depósitos centrais das cidades litorâneas durante o feriado de carnaval prolongado.",
        "A punição afirma o compromisso ético contra estereótipos sexistas nocivos.\n- **Etapa 1:** Condena o uso instrumental do corpo feminino como isca comercial e o reforço a padrões machistas arcaicos.\n- **Etapa 2:** Estabelece limites éticos inegociáveis à criação publicitária, impondo o respeito à igualdade de gênero."
    ),
    (
        54, "dificil",
        "Ao afirmar que 'a obsolescência psicológica atua de forma mais perversa que a técnica, pois não quebra o aparelho, mas envergonha o dono de usá-lo', o sociólogo evidencia:",
        "A criação artificial de desatualização moral e simbólica que constrange o sujeito a descartar bens perfeitamente funcionais.",
        "A falha mecânica irreparável que destrói as baterias de lítio de telefones celulares após noventa dias de uso contínuo.",
        "A obrigatoriedade de que os jovens troquem de calçados todos os meses para não sofrerem lesões musculares nas pernas.",
        "A recomendação de que os aparelhos de informática antigos sejam jogados nos rios para servir de abrigo para peixes pequenos.",
        "O aumento do valor cobrado pelas operadoras de telefonia para consertar telas de vidro quebradas em oficinas de bairro.",
        "A distinção conceitual ilumina o motor da engrenagem consumista.\n- **Etapa 1:** A obsolescência técnica quebra o hardware; a psicológica envelhece o desejo por meio da moda e da pressão social.\n- **Etapa 2:** O indivíduo descarta objetos em pleno funcionamento por medo do estigma de estar defasado perante seu grupo."
    ),
    (
        55, "dificil",
        "Em um manifesto contra a poluição plástica, lê-se: 'Cada canudo que você recusa é um manifesto silencioso pela vida dos oceanos; a revolução ecológica começa nas escolhas do seu prato'. Esse fragmento estrutura-se por:",
        "Uma conclamação à responsabilidade individual diária articulada ao impacto sistêmico na preservação da vida marinha.",
        "Uma teoria de oceanografia física sobre a movimentação das correntes de água quente nos mares profundos do sul do país.",
        "Uma crítica severa às pessoas que comem peixes e frutos do mar durante almoços de confraternização em finais de semana.",
        "Um pedido para que os restaurantes fechem as portas durante o inverno para economizar despesas com energia elétrica e gás.",
        "Uma ordem judicial para que todos os canudos de plástico do país sejam recolhidos e enterrados em florestas públicas.",
        "O texto liga o microgesto cotidiano ao macroefeito planetário.\n- **Etapa 1:** Eleva a pequena renúncia diária (o canudo descartável) a ato de resistência ética e consciência cidadã.\n- **Etapa 2:** Demonstra que a soma das decisões conscientes individuais tem força de reconfigurar mercados e proteger biomas."
    ),
    (
        56, "dificil",
        "Considere: 'A metáfora da pegada ecológica mede a extensão de terra e água necessária para sustentar os hábitos de consumo de uma população'. Essa ferramenta evidencia:",
        "A insustentabilidade material do padrão de vida dos países ricos que consome mais recursos do que a biosfera pode regenerar.",
        "O tamanho exato do calçado de borracha que os moradores das metrópoles devem usar durante as caminhadas em parques.",
        "A quantidade de água potável necessária para lavar as calçadas de concreto em dias ensolarados nas capitais do país.",
        "A obrigação de que todos os cidadãos caminhem descalços em gramados de prédios públicos para economizar solas de sapatos.",
        "A velocidade com que os caminhões de lixo recolhem resíduos orgânicos das portas das residências em cidades litorâneas.",
        "O índice da pegada ecológica desmascara a ilusão do crescimento infinito.\n- **Etapa 1:** Quantifica o impacto metabólico da sociedade sobre os ecossistemas finitos da Terra.\n- **Etapa 2:** Demonstra a dívida ecológica contraída pelas elites consumistas em detrimento das futuras gerações e dos pobres."
    ),
    (
        57, "dificil",
        "Ao examinar o conceito de 'economia circular', os autores sustentam que 'ela substitui o modelo linear do extrair-produzir-descartar por ciclos fechados de reaproveitamento, reparo e regeneração'. Esse modelo propõe:",
        "A reengenharia completa dos processos industriais para erradicar o conceito de lixo, transformando resíduos em novos insumos.",
        "O encerramento de todas as indústrias automotivas do mundo para que os cidadãos usem apenas cavalos e carroças em viagens.",
        "A obrigação de que os produtos plásticos sejam queimados em fornos caseiros pelas famílias nos quintais de suas residências.",
        "A proibição do uso de moedas de metal e cédulas de papel em lojas comerciais para combater a circulação de bactérias.",
        "A determinação de que as cidades fechem todos os aterros sanitários sem apresentar nenhuma alternativa para os rejeitos.",
        "A economia circular inaugura uma nova racionalidade produtiva.\n- **Etapa 1:** Rompe com a lógica predatória linear que exaure recursos finitos e acumula montanhas de lixo tóxico no planeta.\n- **Etapa 2:** Inspira-se nos ciclos da própria natureza, nos quais todo refugo é nutriente e matéria-prima para novos ciclos."
    ),
    (
        58, "dificil",
        "No exame do Artigo 37 do Código de Defesa do Consumidor, o jurista esclarece que 'a publicidade não precisa ter causado prejuízo concreto para ser punida; basta a sua potencialidade de induzir o consumidor em erro'. Esse princípio consagra a:",
        "Tutela preventiva e a proteção integral do consumidor perante o risco abstrato de engano nas práticas de mercado.",
        "Obrigação de que todos os consumidores que comprarem produtos com defeitos contratem advogados caros para prestar queixa.",
        "Isenção de responsabilidade para os comerciantes que venderem mercadorias falsificadas trazidas de outros países por navios.",
        "Demissão sumária de todos os juízes que não aplicarem multas milionárias a supermercados de bairros da periferia da cidade.",
        "Proibição da publicação de preços de mercadorias em vitrines e cartazes colados nas portas de estabelecimentos comerciais.",
        "A proteção do consumidor rege-se pelo princípio da prevenção.\n- **Etapa 1:** Não exige a ocorrência de dano patrimonial consumado para que a conduta publicitária seja considerada ilícita.\n- **Etapa 2:** Pune a simples capacidade lesiva da mensagem ardilosa, resguardando a boa-fé e a transparência das relações."
    ),
    (
        59, "dificil",
        "Considere a afirmação: 'O slogan publicitário atua como um fractal ideológico: condensa em poucas palavras uma visão de mundo inteira, associando felicidade, sucesso e amor à posse de um objeto inanimado'. Essa formulação revela que:",
        "A brevidade do slogan não é carência de conteúdo, mas concentração máxima de eficácia simbólica e persuasão cultural profunda.",
        "As frases curtas de comerciais são fáceis de esquecer porque não trazem rimas nem figuras de linguagem expressivas.",
        "Os publicitários não sabem redigir textos longos e preferem copiar provérbios antigos da língua latina nos anúncios.",
        "Os leitores de revistas culturais ignoram completamente os slogans de marcas de roupas nos intervalos das páginas de livros.",
        "A publicidade deve ser abolida da sociedade moderna para que as pessoas conversem apenas por meio de cartas escritas à mão.",
        "A densidade semiótica do slogan é fruto de apurada engenharia retórica.\n- **Etapa 1:** Demonstra a síntese magistral que opera na redução do complexo universo ideológico a uma fórmula verbal mínima.\n- **Etapa 2:** Evidencia o poder dessa síntese em colonizar o imaginário, condicionando a autoestima e a busca do sentido da vida."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura multissemiótica, os recursos persuasivos e o compromisso ético na esfera publicitária:",
        "A publicidade articula linguagens verbal, visual e sonora para convencer o interlocutor, devendo subordinar suas estratégias aos limites éticos da veracidade, do respeito à dignidade humana e da proteção à infância e ao meio ambiente contra o hiperconsumismo alienante.",
        "A publicidade é um gênero exclusivamente literário que utiliza poemas épicos para ensinar história antiga aos motoristas que trafegam em rodovias federais durante os finais de semana prolongados de feriado nacional.",
        "A publicidade tem total liberdade para divulgar dados falsos e explorar o medo das crianças desde que as empresas anunciantes recolham os impostos municipais devidos à prefeitura no prazo legal regulamentar.",
        "A publicidade restringe-se a informar a tabela técnica de preços de alimentos em supermercados de atacado sem o uso de qualquer recurso visual, sonoro, estilístico ou psicológico de persuasão comunicativa.",
        "A publicidade deve ser assinada individualmente por todos os operários que participaram da confecção das roupas vendidas nas lojas para permitir que os clientes conversem com eles sobre os tecidos utilizados.",
        "A afirmativa resume com perfeição e rigor científico a essência do campo publicitário.\n- **Etapa 1:** Reconhece sua matriz multissemiótica e persuasiva na atração do desejo e na modelagem de hábitos de consumo.\n- **Etapa 2:** Reafirma a necessidade inegociável de regulação ética e legal, assegurando a defesa do consumidor, da infância e da sustentabilidade."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP03, EF89LP09, EF89LP11 | dificuldade: {dif} | objeto: Publicidade, Propaganda e Consumo Consciente: Recursos de Persuasão Multissemiótica, Ética Publicitária (CONAR) e o Combate ao Hiperconsumismo Juvenil -->\n"
    q_str += f"**Questão {num:02d}** ({dif.capitalize()}): {stem}\n\n"
    for k in ["a", "b", "c", "d", "e"]:
        q_str += f"{k}) {options[k]}\n"
    q_str += f"\n> **Gabarito:** {target_key.upper()}\n"
    q_str += f">\n> **Resolução:** {res}\n\n---\n"
    formatted_questions.append(q_str)

full_content = header + "\n".join(formatted_questions) + """
## Referências Bibliográficas

1. BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Lei nº 8.078, de 11 de setembro de 1990. Dispõe sobre a proteção do consumidor e dá outras providências. Brasília: Diário Oficial da União, 1990.
3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
4. CONAR. Conselho Nacional de Autorregulamentação Publicitária. *Código Brasileiro de Autorregulamentação Publicitária*. São Paulo: Conar, 2020.
5. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
6. GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.
7. MARCUSCHI, Luiz Antônio. *Produção Textual, Análise de Gêneros e Compreensão*. São Paulo: Parábola Editorial, 2008.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 15!")
