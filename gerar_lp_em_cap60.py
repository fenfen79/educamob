# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Língua Portuguesa - Ensino Médio - Capítulo 60
Objeto: As Literaturas Africanas dos PALOP (Mia Couto, Paulina Chiziane, Pepetela, Luandino Vieira e a Descolonização Linguística)
Arquivo: em-lp-c60-obj1-literatura-angola-mocambique-pepetela-mia-couto-chiziane-exercicios.md
"""

import subprocess
import os

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def gerar_exercicios():
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for g in GABARITO_ALVO:
        contagem[g] += 1
    print(f"Distribuição de Gabarito Cap 60: {contagem}")

    questoes = []

    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================

    questoes.append({
        'id': 'q01',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Assinale a alternativa que indica o significado da sigla geopolítica PALOP e os países africanos que compõem esse grupo:',
        'opcoes': {
            'a': 'Países Africanos de Língua Oficial Portuguesa: Angola, Moçambique, Guiné-Bissau, Cabo Verde e São Tomé e Príncipe.',
            'b': 'Províncias Autônomas de Liderança Ocidental Pacificada: África do Sul, Congo, Namíbia e Zimbábue.',
            'c': 'Pacto das Antilhas e Litorais Orientais Prósperos: Guiana Francesa, Haiti, Senegal e Madagascar.',
            'd': 'Parlamento Agrário Lusitano em Operação Permanente: Portugal, Brasil, Angola e Moçambique em aliança permanente.',
            'e': 'Povos Associados pela Liberação do Ouro Primário: Nigéria, Costa do Marfim, Gana e Camarões.'
        },
        'resposta': 'a',
        'explicacao': 'A sigla PALOP designa os Países Africanos de Língua Oficial Portuguesa: Angola, Moçambique, Guiné-Bissau, Cabo Verde e São Tomé e Príncipe.'
    })

    questoes.append({
        'id': 'q02',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Identifique o evento histórico ocorrido em Lisboa em 25 de abril de 1974 que derrubou o regime fascista salazarista e acelerou a independência das colônias na África:',
        'opcoes': {
            'a': 'A Guerra dos Cem Anos.',
            'b': 'A Revolução dos Cravos.',
            'c': 'A Proclamação da República de 1910.',
            'd': 'A Conferência de Berlim.',
            'e': 'A Tomada da Bastilha.'
        },
        'resposta': 'b',
        'explicacao': 'A Revolução dos Cravos (1974), conduzida pelo Movimento das Forças Armadas portuguesas exaustas de treze anos de guerra colonial, encerrou a ditadura salazarista e permitiu o reconhecimento da independência das colônias em 1975.'
    })

    questoes.append({
        'id': 'q03',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Aponte o romance do moçambicano Mia Couto que acompanha Tuahir e Muidinga refugiados em um ônibus carbonizado pela guerra civil enquanto leem os cadernos de Kindzu:',
        'opcoes': {
            'a': 'Mayombe.',
            'b': 'Luuanda.',
            'c': 'Terra Sonâmbula.',
            'd': 'Niketche: Uma História de Poligamia.',
            'e': 'Balada de Amor ao Vento.'
        },
        'resposta': 'c',
        'explicacao': 'Terra Sonâmbula (1992), clássico absoluto de Mia Couto, entrelaça a marcha desolada de Tuahir e Muidinga na estrada destruída com a leitura das narrativas manuscritas deixadas por Kindzu.'
    })

    questoes.append({
        'id': 'q04',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Indique a célebre escritora moçambicana que fez história em 2021 ao se tornar a primeira mulher africana laureada com o Prêmio Camões:',
        'opcoes': {
            'a': 'Clarice Lispector.',
            'b': 'Noémia de Sousa.',
            'c': 'Dina Salústio.',
            'd': 'Paulina Chiziane.',
            'e': 'Alda Lara.'
        },
        'resposta': 'd',
        'explicacao': 'Paulina Chiziane, autora de romances aclamados como Niketche e Balada de Amor ao Vento, foi consagrada em 2021 com o Prêmio Camões, marcando o pioneirismo feminino africano.'
    })

    questoes.append({
        'id': 'q05',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Mencione o romancista angolano que adotou o nome de guerra "Pepetela" e narrou o cotidiano da guerrilha anticolonial em Cabinda no clássico romance "Mayombe":',
        'opcoes': {
            'a': 'José Craveirinha.',
            'b': 'Luandino Vieira.',
            'c': 'Agostinho Neto.',
            'd': 'Ondjaki.',
            'e': 'Artur Carlos Maurício Pestana dos Santos.'
        },
        'resposta': 'e',
        'explicacao': 'Artur Carlos Maurício Pestana dos Santos é o nome civil do escritor Pepetela, que participou da luta armada como combatente e comissário do MPLA e escreveu Mayombe nas matas de Cabinda em 1971.'
    })

    questoes.append({
        'id': 'q06',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual obra de contos de José Luandino Vieira foi laureada pela Sociedade Portuguesa de Escritores em 1965, gerando represálias imediatas da ditadura salazarista?',
        'opcoes': {
            'a': 'Sagarana.',
            'b': 'Luuanda.',
            'c': 'Claros Pastos.',
            'd': 'A Cidade e as Serras.',
            'e': 'Vidas Secas.'
        },
        'resposta': 'b',
        'explicacao': 'Luuanda (1963), livro de contos escrito na prisão política por Luandino Vieira, retrata a fala dos musseques de Luanda. A sua premiação em Lisboa em 1965 provocou a destruição da sede da SPE pela polícia política PIDE.'
    })

    questoes.append({
        'id': 'q07',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Assinale o nome do poeta moçambicano que foi o primeiro autor africano a vencer o Prêmio Camões (em 1991), autor de "Xigubo" e "Karingana ua Karingana":',
        'opcoes': {
            'a': 'Mia Couto.',
            'b': 'Baltasar Lopes.',
            'c': 'José Craveirinha.',
            'd': 'Manuel Rui.',
            'e': 'Arlindo Barbeitos.'
        },
        'resposta': 'c',
        'explicacao': 'José Craveirinha (1922–2003) é considerado o poeta maior da moçambicanidade, pioneiro da literatura de resistência e o primeiro africano laureado com o Prêmio Camões, em 1991.'
    })

    questoes.append({
        'id': 'q08',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Terra Sonâmbula", que meio de transporte destruído por emboscadas na estrada serve de abrigo para o velho Tuahir e o menino Muidinga?',
        'opcoes': {
            'a': 'Um vagão de trem descarrilado perto da capital.',
            'b': 'A cabine de um barco a vapor encalhado no rio Zambeze.',
            'c': 'A fuselagem de um avião monomotor caído na floresta.',
            'd': 'A carcaça queimada de um machimbombo (ônibus coletivo).',
            'e': 'A carroceria de um trator agrícola abandonado no cafezal.'
        },
        'resposta': 'd',
        'explicacao': 'Tuahir e Muidinga refugiam-se na carcaça queimada de um "machimbombo" (palavra que designa ônibus em Moçambique), cercada de vestígios da violência da guerra civil.'
    })

    questoes.append({
        'id': 'q09',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como se chama a protagonista de "Niketche: Uma História de Poligamia", mulher que descobre que o marido mantém quatro famílias secretas?',
        'opcoes': {
            'a': 'Julieta.',
            'b': 'Luísa.',
            'c': 'Saly.',
            'd': 'Mauíça.',
            'e': 'Rami.'
        },
        'resposta': 'e',
        'explicacao': 'Rami é a protagonista e primeira esposa de Tony; ao descobrir a existência das quatro amantes do marido, ela toma a iniciativa de conhecê-las e construir uma aliança de emancipação mútua.'
    })

    questoes.append({
        'id': 'q10',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual organização partidária e movimento de guerrilha angolano contou com a militância ativa de Pepetela e Luandino Vieira na luta contra o colonialismo?',
        'opcoes': {
            'a': 'MPLA (Movimento Popular de Libertação de Angola).',
            'b': 'UNITA (União Nacional para a Independência Total de Angola).',
            'c': 'FNLA (Frente Nacional de Libertação de Angola).',
            'd': 'FRELIMO (Frente de Libertação de Moçambique).',
            'e': 'PAIGC (Partido Africano para a Independência da Guiné e Cabo Verde).'
        },
        'resposta': 'a',
        'explicacao': 'Tanto Pepetela quanto Luandino Vieira integraram as fileiras do MPLA, participando ativamente da luta armada e política pela descolonização de Angola.'
    })

    questoes.append({
        'id': 'q11',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'No romance "Mayombe", quem é o comissário político mestiço atormentado por sentimentos de desajuste quanto à aceitação de suas origens pelos guerrilheiros?',
        'opcoes': {
            'a': 'Sem Medo.',
            'b': 'Muidinga.',
            'c': 'Teoria.',
            'd': 'Kindzu.',
            'e': 'Tuahir.'
        },
        'resposta': 'c',
        'explicacao': 'Teoria é o comissário político do acampamento em Mayombe; filho de mãe negra e pai branco colono, ele vive o drama íntimo de provar sua lealdade revolucionária aos combatentes.'
    })

    questoes.append({
        'id': 'q12',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em qual colônia penal situada em Cabo Verde, conhecida pelo rigor desumano e isolamento, o escritor José Luandino Vieira cumpriu anos de prisão política?',
        'opcoes': {
            'a': 'Ilha de Moçambique.',
            'b': 'Forte de São João Batista de Ajudá.',
            'c': 'Fortaleza de São Miguel de Luanda.',
            'd': 'Campo de Concentração do Tarrafal.',
            'e': 'Prisão da Ilha Grande.'
        },
        'resposta': 'd',
        'explicacao': 'Luandino Vieira esteve preso no infame Campo do Tarrafal, em Cabo Verde, criado pelo regime salazarista para isolar presos políticos e combatentes das colônias africanas.'
    })

    questoes.append({
        'id': 'q13',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'O que é o "Niketche" na tradição cultural de Moçambique que dá nome ao romance de Paulina Chiziane?',
        'opcoes': {
            'a': 'Um tribunal comunitário de anciãos que condena infratores agrários.',
            'b': 'Uma vestimenta cerimonial de algodão tecida apenas por homens solteiros.',
            'c': 'Uma bebida fermentada de milho consumida durante o plantio da mandioca.',
            'd': 'Um instrumento musical de percussão reservado a guerreiros veteranos.',
            'e': 'Uma dança erótica tradicional do norte do país ligada à iniciação sexual feminina e ao domínio do próprio corpo.'
        },
        'resposta': 'e',
        'explicacao': 'Niketche é uma dança tradicional do norte de Moçambique praticada pelas mulheres maduras durante ritos de passagem, simbolizando sensualidade, força corporal e maturidade feminina.'
    })

    questoes.append({
        'id': 'q14',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'A produção literária de Mia Couto é frequentemente comparada à do brasileiro Guimarães Rosa em razão de:',
        'opcoes': {
            'a': 'Sua capacidade de recriar poeticamente o idioma por meio de neologismos, fundindo a oralidade popular com reflexões sobre o cosmos.',
            'b': 'Seu desinteresse total pelas culturas tradicionais e pela vida das populações do interior.',
            'c': 'Sua submissão rigorosa às regras gramaticais clássicas prescritas pelos dicionários de Lisboa.',
            'd': 'Sua escolha por escrever apenas crônicas jornalísticas sobre esportes náuticos de elite.',
            'e': 'Sua opção em traduzir integralmente obras de autores ingleses e germânicos do século dezoito.'
        },
        'resposta': 'a',
        'explicacao': 'Assim como Guimarães Rosa no sertão brasileiro, Mia Couto desconstrói e recria a língua portuguesa em Moçambique, forjando neologismos poéticos que acolhem o animismo e a oralidade ancestral.'
    })

    questoes.append({
        'id': 'q15',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual é o nome de combate do comandante da base guerrilheira em "Mayombe", reconhecido por sua coragem física e lucidez desiludida perante o poder?',
        'opcoes': {
            'a': 'Mundo Novo.',
            'b': 'Sem Medo.',
            'c': 'Milagre.',
            'd': 'Lutador.',
            'e': 'Esperança.'
        },
        'resposta': 'b',
        'explicacao': 'Sem Medo é o comandante da unidade guerrilheira retratada em Mayombe; homem lúcido e heróico, ele combate pela libertação nacional sem se iludir com cargos ou glórias futuras.'
    })

    questoes.append({
        'id': 'q16',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'No Brasil, qual legislação sancionada em 2003 estabeleceu a obrigatoriedade da inclusão da temática "História e Cultura Afro-Brasileira e Africana" na educação básica?',
        'opcoes': {
            'a': 'A Lei Afonso Arinos de 1951.',
            'b': 'O Código de Processo Civil de 1973.',
            'c': 'O Estatuto da Criança e do Adolescente de 1990.',
            'd': 'A Lei Federal nº 10.639/2003.',
            'e': 'A Lei Áurea de 1888.'
        },
        'resposta': 'd',
        'explicacao': 'A Lei nº 10.639/2003 alterou a Lei de Diretrizes e Bases da Educação Nacional (LDB), determinando o ensino obrigatório de História e Cultura Afro-Brasileira e Africana nas escolas de todo o Brasil.'
    })

    questoes.append({
        'id': 'q17',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Terra Sonâmbula", a qual grupo de guerreiros tradicionais o jovem narrador Kindzu desejava se juntar para combater o ódio da guerra civil?',
        'opcoes': {
            'a': 'Aos legionários estrangeiros das frotas transatlânticas.',
            'b': 'Aos guardas metropolitanos da alfândega costeira.',
            'c': 'Aos soldados regulares de infantaria motorizada.',
            'd': 'Aos arqueiros de elite da coroa britânica.',
            'e': 'Aos naparamas, os guerreiros tradicionais abençoados para enfrentar os senhores das armas.'
        },
        'resposta': 'e',
        'explicacao': 'Kindzu sai de sua aldeia com o objetivo de se tornar um "naparama", guerreiro tradicional moçambicano que utilizava remédios e rituais sagrados para lutar contra a violência das facções bélicas.'
    })

    questoes.append({
        'id': 'q18',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como são denominados em Angola os bairros periféricos e comunidades populares de Luanda retratados com vivacidade na obra de José Luandino Vieira?',
        'opcoes': {
            'a': 'Musseques.',
            'b': 'Favelas cariocas.',
            'c': 'Palafitas fluviais.',
            'd': 'Aldeias jesuíticas.',
            'e': 'Cortiços paulistanos.'
        },
        'resposta': 'a',
        'explicacao': 'Musseques é o termo que designa os bairros suburbanos e periféricos populares de Luanda, cuja vida comunitária e dialeto híbrido são o coração da ficção de Luandino Vieira.'
    })

    questoes.append({
        'id': 'q19',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em 2006, qual atitude ética singular e marcante José Luandino Vieira tomou ao ser anunciado como vencedor do Prêmio Camões?',
        'opcoes': {
            'a': 'Aceitou a premiação e utilizou a quantia financeira para adquirir emissoras de televisão.',
            'b': 'Recusou formalmente o prêmio e a compensação financeira alegando motivos íntimos e convicções pessoais.',
            'c': 'Exigiu que a cerimônia de entrega fosse realizada na sede da Organização das Nações Unidas.',
            'd': 'Decidiu doar a metade dos valores recebidos para financiar armamentos de forças coloniais.',
            'e': 'Renunciou à sua cidadania e mudou-se em definitivo para os Estados Unidos da América.'
        },
        'resposta': 'b',
        'explicacao': 'Em 2006, Luandino Vieira recusou o Prêmio Camões e os 100 mil euros da láurea, afirmando que por razões pessoais e éticas de coerência não recebia condecorações públicas.'
    })

    questoes.append({
        'id': 'q20',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual princípio filosófico humanista de raiz bantu sintetiza a ética africana comunitária expressa na máxima "Eu sou porque nós somos"?',
        'opcoes': {
            'a': 'O Individualismo utilitário.',
            'b': 'O Cogito cartesiano.',
            'c': 'O Ubuntu.',
            'd': 'O Positivismo comtiano.',
            'e': 'O Niilismo nietzschiano.'
        },
        'resposta': 'c',
        'explicacao': 'Ubuntu é o princípio filosófico tradicional bantu que fundamenta a existência humana na empatia, no pertencimento coletivo e na solidariedade mútua ("sou o que sou pelo que nós somos").'
    })

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================

    questoes.append({
        'id': 'q21',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'De que maneira os escritores dos PALOP transformaram o português, que outrora fora o idioma imposto pelo colonizador, em vetor de emancipação cultural?',
        'opcoes': {
            'a': 'Subverteram e fecundaram o vocabulário e a sintaxe padrão com as línguas bantas nativas e os ritmos da tradição oral, refundando a língua.',
            'b': 'Repetiram com rigidez subserviente as regras sintáticas ensinadas nos colégios religiosos da metrópole lusitana.',
            'c': 'Proibiram o uso de qualquer termo africano para assegurar a aceitação comercial dos livros nas capitais europeias.',
            'd': 'Decidiram redigir suas obras exclusivamente em dialetos medievais germânicos sem vocábulos locais.',
            'e': 'Recusaram qualquer diálogo com as populações dos musseques e das zonas rurais de seus próprios territórios.'
        },
        'resposta': 'a',
        'explicacao': 'Os autores dos PALOP operaram uma descolonização da língua: em vez de se submeterem ao português lisboeta, reinventaram o idioma a partir das línguas maternas locais (quimbundo, ronga, changana) e da oralidade comunitária.'
    })

    questoes.append({
        'id': 'q22',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Terra Sonâmbula", qual é o papel desempenhado pela leitura noturna dos cadernos de Kindzu no refúgio do machimbombo?',
        'opcoes': {
            'a': 'Constitui uma rotina mecânica para ensinar contabilidade fiscal aos camponeses desocupados da redondeza.',
            'b': 'Atua como alimento espiritual e preservação da dignidade humana no meio da paisagem devastada pela guerra civil.',
            'c': 'Serve como distração passageira para planejar a entrega dos fugitivos aos batalhões armados de mercenários.',
            'd': 'Funciona como código secreto militar destinado a orientar bombardeios aéreos em cidades costeiras.',
            'e': 'Tem a intenção de apagar para sempre a memória das famílias moçambicanas que pereceram nos combates.'
        },
        'resposta': 'b',
        'explicacao': 'Para o menino Muidinga e o velho Tuahir, as palavras de Kindzu mantêm viva a esperança e a humanidade; a literatura torna-se o único espaço de reconstrução da vida diante do terror bélico.'
    })

    questoes.append({
        'id': 'q23',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual é a virada decisiva operada por Rami em "Niketche" ao descobrir que seu marido mantém uniões paralelas com outras quatro mulheres?',
        'opcoes': {
            'a': 'Organiza atos violentos contra as outras mulheres com o objetivo de vingar sua honra ferida nos tribunais criminais.',
            'b': 'Abandona o país em silêncio e renuncia a todas as suas posses em benefício da família de seu cônjuge.',
            'c': 'Aproxima-se das outras mulheres, descobre o desamparo comum de todas e cria uma rede de solidariedade e negócios autônomos.',
            'd': 'Aceita a humilhação passivamente e passa a viver isolada nos cômodos dos fundos de sua residência em Maputo.',
            'e': 'Denuncia as amantes à polícia municipal para que elas sejam expulsas das comunidades onde criam seus filhos.'
        },
        'resposta': 'c',
        'explicacao': 'Rami rompe a lógica patriarcal da discórdia entre mulheres: ao enxergar nas amantes irmãs de sofrimento, ela articula uma assembleia feminina e incentiva o trabalho autônomo de todas com recursos do próprio marido.'
    })

    questoes.append({
        'id': 'q24',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'No romance "Mayombe", de Pepetela, que conflito interno ameaça a integridade dos guerrilheiros tanto quanto o fogo inimigo?',
        'opcoes': {
            'a': 'A disputa entre os combatentes sobre quais canções de ópera deveriam ser executadas nos acampamentos noturnos.',
            'b': 'A recusa sistemática dos soldados em portar fardas confeccionadas em tecidos de algodão natural.',
            'c': 'O desinteresse generalizado pela expulsão dos contingentes das forças coloniais portuguesas de Cabinda.',
            'd': 'O tribalismo e as desconfianças mútuas entre combatentes oriundos de diferentes etnias e origens sociais.',
            'e': 'A obsessão dos guerrilheiros por construir palácios de veraneio dentro da mata densa antes da vitória.'
        },
        'resposta': 'd',
        'explicacao': 'Pepetela expõe com lucidez que o tribalismo e as rivalidades étnicas regionais (quimbundo, bacongo, ovimbundo) eram feridas profundas que fragilizavam a revolução tanto quanto o exército colonial.'
    })

    questoes.append({
        'id': 'q25',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como o animismo presente na obra de Mia Couto se diferencia do chamado "Realismo Mágico" da literatura hispano-americana?',
        'opcoes': {
            'a': 'Em Mia Couto, os elementos sobrenaturais são piadas sem sentido inseridas para divertir diplomatas estrangeiros.',
            'b': 'Na literatura hispano-americana, a magia é compreendida como um fato científico demonstrável em laboratórios químicos.',
            'c': 'O animismo africano é uma técnica importada do cinema de ficção científica dos grandes estúdios norte-americanos.',
            'd': 'Em Mia Couto não existem metáforas poéticas, mas apenas transcrições frias de leis judiciais agrárias moçambicanas.',
            'e': 'O animismo em Moçambique expressa a cosmovisão real das comunidades, nas quais o diálogo com os espíritos e a terra viva é parte da experiência concreta.'
        },
        'resposta': 'e',
        'explicacao': 'Em Mia Couto, os encantamentos e a comunicação com os antepassados não são simples artifícios ficcionais estéticos, mas refletem a cosmovisão das populações locais, onde vivos, mortos e natureza formam um contínuo.'
    })

    questoes.append({
        'id': 'q26',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'No romance "Mayombe", qual é a principal fonte do tormento íntimo que acompanha o comissário Teoria?',
        'opcoes': {
            'a': 'O arrependimento por não ter aceitado um cargo diplomático oferecido pelo governo colonial na metrópole de Lisboa.',
            'b': 'A condição de mestiço e intelectual, que desperta a desconfiança dos guerrilheiros negros e o obriga a provar sua coragem.',
            'c': 'O medo obsessivo de animais silvestres e insetos venenosos comuns nos charcos da floresta tropical úmida.',
            'd': 'A decisão pessoal de sabotar as armas do acampamento para favorecer a chegada de tropas invasoras.',
            'e': 'A discordância teórica sobre as diretrizes econômicas de distribuição de lucros de empresas cafeeiras.'
        },
        'resposta': 'b',
        'explicacao': 'Teoria vive o drama de sua condição mestiça: carregando na pele a herança do colonizador branco, sente a necessidade permanente de legitimar seu compromisso revolucionário perante os camaradas negros.'
    })

    questoes.append({
        'id': 'q27',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Ao abrir "Terra Sonâmbula" afirmando que "a terra estava sonâmbula: dormia com os olhos arregalados", que efeito Mia Couto produz?',
        'opcoes': {
            'a': 'Ironiza a sonolência de guardas alfandegários que deixavam passar contrabandos nas rodovias litorâneas.',
            'b': 'Apresenta um relatório geográfico formal sobre os tipos de solo arenoso encontrados na bacia do rio Limpopo.',
            'c': 'Personifica a paisagem nacional como um ser traumatizado e em estado catatônico diante do horror e da dor da guerra civil.',
            'd': 'Comprova que o conflito armado em Moçambique foi uma ilusão passageira que não provocou vítimas ou perdas.',
            'e': 'Descreve com rigor matemático a luminosidade dos faróis de veículos durante viagens de excursão noturna.'
        },
        'resposta': 'c',
        'explicacao': 'A imagem da "terra sonâmbula" expressa poeticamente o trauma coletivo de Moçambique: um país atordoado, dilacerado pela violência fratricida, que caminha em estado de choque buscando despertar de um pesadelo real.'
    })

    questoes.append({
        'id': 'q28',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual foi a reação das autoridades da ditadura fascista portuguesa de Salazar diante da consagração do livro "Luuanda", de Luandino Vieira, pela Sociedade Portuguesa de Escritores em 1965?',
        'opcoes': {
            'a': 'Concederam indulto imediato ao escritor e patrocinaram a edição de luxo de suas narrativas de musseque.',
            'b': 'Promoveram o autor ao cargo de conselheiro cultural do ministério ultramarino na capital portuguesa.',
            'c': 'Ignoraram o prêmio por julgarem a ficção angolana desprovida de qualquer valor estético ou impacto público.',
            'd': 'A polícia política (PIDE) depredou a sede da entidade em Lisboa e o governo salazarista decretou a extinção da associação de escritores.',
            'e': 'Organizaram feiras de livros em todas as capitais das colônias para celebrar a liberdade de expressão conquistada.'
        },
        'resposta': 'd',
        'explicacao': 'Premiar um prisioneiro político angolano condenado pelo regime foi considerado afronta imperdoável pela ditadura: a sede da SPE foi destruída pela polícia política e a entidade foi fechada por ato oficial.'
    })

    questoes.append({
        'id': 'q29',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como Paulina Chiziane aborda a prática do "lobolo" (dote tradicional matrimonial) no romance "Niketche"?',
        'opcoes': {
            'a': 'Defende a eliminação total de qualquer manifestação cultural anterior à chegada das caravelas europeias no século quinze.',
            'b': 'Apresenta o costume como uma transação comercial capitalista idêntica à compra de ações em bolsas de valores internacionais.',
            'c': 'Considera que as mulheres devem trabalhar voluntariamente para enriquecer os parentes masculinos de seus pretendentes.',
            'd': 'Mostra que os homens devem ser submetidos à servidão doméstica para garantir a estabilidade das propriedades familiares.',
            'e': 'Critica como o machismo contemporâneo distorce antigas cerimônias para coisificar a mulher, usando o rito como estratégia de afirmação feminina.'
        },
        'resposta': 'e',
        'explicacao': 'Chiziane expõe as contradições do lobolo: quando manipulado pela hipocrisia moderna, transforma mulheres em propriedades do homem; porém, ao exigir o dote formal a Tony, Rami cobra a responsabilidade material e restaura a dignidade das esposas.'
    })

    questoes.append({
        'id': 'q30',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'De que modo as guerras civis ocorridas em Angola e Moçambique após a independência de 1975 foram agravadas pelo cenário internacional da Guerra Fria?',
        'opcoes': {
            'a': 'Tornaram-se palcos de disputas indiretas entre superpotências, com financiamento externo, armas pesadas e interferência do Apartheid sul-africano.',
            'b': 'Contaram com a intervenção pacífica e desarmada de diplomatas escandinavos que resolveram os atritos sem armas de fogo.',
            'c': 'Foram completamente ignoradas pelos governos dos Estados Unidos e da União Soviética, que cortaram apoio militar aos movimentos.',
            'd': 'Resultaram de disputas comerciais exclusivas sobre os direitos de exportação de chocolate e cana-de-açúcar para a Ásia.',
            'e': 'Levaram à imediata restauração da monarquia absolutista portuguesa sobre todos os territórios libertados.'
        },
        'resposta': 'a',
        'explicacao': 'Angola e Moçambique foram arrastados para a Guerra Fria: governos socialistas (apoiados por soviéticos e cubanos) enfrentaram facções rebeldes (financiadas pelos EUA e pelo regime racista sul-africano), prolongando a destruição por décadas.'
    })

    questoes.append({
        'id': 'q31',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Mayombe", quando Sem Medo expressa o desejo de ser enterrado sob a raiz do embondeiro (baobá), qual valor ético-estético ele projeta?',
        'opcoes': {
            'a': 'O desejo vaidoso de erguer monumentos de mármore dourado para ser glorificado pelos livros didáticos oficiais.',
            'b': 'A ambição burocrática de conquistar ministérios e privilégios na futura capital independente de Angola.',
            'c': 'A comunhão íntima com a terra ancestral africana e o desapego total de honrarias políticas e vaidades mundanas.',
            'd': 'A revolta contra os guerrilheiros de seu batalhão por não terem construído mausoléus em sua homenagem.',
            'e': 'A crença de que os guerreiros não possuem sentimentos e devem desprezar qualquer ligação com a natureza.'
        },
        'resposta': 'c',
        'explicacao': 'Sem Medo recusa a glória artificial dos monumentos do poder; sua ligação é com Mayombe e com o embondeiro, símbolo sagrado de permanência, sabedoria ancestral e união indissolúvel com a África profunda.'
    })

    questoes.append({
        'id': 'q32',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Na poesia de José Craveirinha, especialmente no livro "Karingana ua Karingana", qual elemento é central na construção da moçambicanidade?',
        'opcoes': {
            'a': 'A celebração nostálgica das viagens marítimas e dos banquetes promovidos pelos capitães das frotas imperiais.',
            'b': 'A recusa em abordar temas sociais como o sofrimento dos camponeses e operários nas minas de ouro e carvão.',
            'c': 'O isolamento em fórmulas poéticas parnasianas frias que desconsideravam o ritmo dos tambores da África.',
            'd': 'A exaltação das raízes negras, o canto da dor e da resistência popular e o resgate da tradição oral de contar histórias.',
            'e': 'A defesa incondicional da tutela dos administradores metropolitanos de Lisboa sobre as terras africanas.'
        },
        'resposta': 'd',
        'explicacao': 'Craveirinha funde lirismo e combate político: celebra o povo moçambicano, reivindica a negritude, denuncia a exploração colonial dos mineiros e recupera a fórmula tradicional dos contos ("karingana ua karingana" / "era uma vez").'
    })

    questoes.append({
        'id': 'q33',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'No romance "Mayombe", a personagem Ondina (noiva de Teoria) introduz um debate pioneiro sobre:',
        'opcoes': {
            'a': 'A necessidade de implantar indústrias automobilísticas estrangeiras nas áreas ocupadas pela guerrilha armada.',
            'b': 'A recusa das mulheres em apoiar qualquer movimento de emancipação nacional contra a coroa portuguesa.',
            'c': 'A obrigação de todos os combatentes aprenderem a costurar suas próprias botas de campanha na selva.',
            'd': 'A defesa irrestrita de normas patriarcais que exigiam a submissão cega da mulher às ordens dos generais.',
            'e': 'A autonomia afetiva e sexual da mulher perante o moralismo machista e o ciúme possessivo dos homens revolucionários.'
        },
        'resposta': 'e',
        'explicacao': 'Ondina desafia as convenções morais machistas do ambiente guerrilheiro, reivindicando seu direito à liberdade emocional e recusando-se a ser mera propriedade ou troféu dos homens envolvidos no combate.'
    })

    questoes.append({
        'id': 'q34',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual realidade sociolinguística distingue países dos PALOP como Moçambique e Angola de nações monolíngues?',
        'opcoes': {
            'a': 'O português convive cotidianamente com dezenas de línguas maternas locais de matriz bantu, gerando constante diálogo e enriquecimento mútuo.',
            'b': 'A totalidade dos cidadãos desses países se expressa unicamente em latim clássico em todas as interações cotidianas.',
            'c': 'Apenas uma língua única e uniforme é falada desde os tempos pré-coloniais sem nenhuma diversidade regional.',
            'd': 'Os governos africanos baniram por completo o português do ambiente escolar e das publicações literárias de ficção.',
            'e': 'A população não utiliza nenhuma língua falada e comunica-se apenas por gestos rituais e sinais visuais de fumaça.'
        },
        'resposta': 'a',
        'explicacao': 'Ao contrário do Brasil e de Portugal, onde o português é amplamente predominante, em Moçambique e Angola o português é a língua de unidade nacional e administração, mas coexiste com dezenas de línguas maternas vivas (quimbundo, umbundo, ronga, etc.).'
    })

    questoes.append({
        'id': 'q35',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como a propaganda colonial salazarista denominava os territórios colonizados na África para tentar ocultar perante o mundo sua condição de exploração submissa?',
        'opcoes': {
            'a': 'Protetorados autônomos de comércio marítimo livre.',
            'b': 'Províncias ultramarinas inalienáveis da nação portuguesa.',
            'c': 'Repúblicas soberanas federadas de além-mar.',
            'd': 'Reinos associados com parlamentos independentes.',
            'e': 'Zonas desmilitarizadas de cooperação internacional.'
        },
        'resposta': 'b',
        'explicacao': 'Para escapar às pressões da ONU após a Segunda Guerra Mundial, o regime de Salazar alterou formalmente a Constituição para classificar as colônias africanas como "províncias ultramarinas", fingindo que eram extensões naturais de Portugal.'
    })

    questoes.append({
        'id': 'q36',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Na poética de Mia Couto, qual é o sentido da reflexão que afirma que "escrever é fabricar um sono para que o mundo possa acordar"?',
        'opcoes': {
            'a': 'A literatura é um remédio químico sonífero para fazer as vítimas da violência esquecerem suas perdas de modo passivo.',
            'b': 'O romancista propõe que as pessoas passem o dia dormindo para não participarem de disputas eleitorais nas cidades.',
            'c': 'O ato de escrever deve ser abandonado, pois a ficção não possui nenhuma ligação com os sofrimentos da vida real.',
            'd': 'A arte da escrita abre um espaço de imaginação e sonho capaz de curar traumas e despertar a consciência coletiva para a paz.',
            'e': 'A poesia tem a função utilitária de acelerar a jornada de trabalho fabril e aumentar as exportações da safra agrícola.'
        },
        'resposta': 'd',
        'explicacao': 'Em Terra Sonâmbula, o "sono" poético da ficção não é fuga alienada, mas o sonho curativo que permite refazer o sentido da dignidade e da esperança, permitindo que o mundo acorde de seu pesadelo de guerra.'
    })

    questoes.append({
        'id': 'q37',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como a figura tradicional do contador de histórias ("griot") influencia a estrutura formal das narrativas de Mia Couto?',
        'opcoes': {
            'a': 'Impõe uma prosa sem personagens, focada apenas em diagramas matemáticos de engenharia sanitária e drenagem.',
            'b': 'Obriga o autor a rimar todas as frases dos romances no formato estrito do soneto clássico petrarquiano.',
            'c': 'Faz com que as histórias sejam compostas exclusivamente por documentos bancários e recibos fiscais de alfândega.',
            'd': 'Exige a eliminação de metáforas poéticas e o banimento de qualquer referência aos mitos e ensinamentos ancestrais.',
            'e': 'Confere ao texto o tom afetuoso da oralidade, a circularidade das parábolas e a sabedoria partilhada de geração em geração.'
        },
        'resposta': 'e',
        'explicacao': 'A herança dos griots e anciãos molda a voz narrativa de Mia Couto: histórias contadas à beira da fogueira, provérbios recriados, sabedoria moral sensível e fluidez entre o real e o fabuloso.'
    })

    questoes.append({
        'id': 'q38',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Por que "Mayombe", de Pepetela, rompeu pioneiramente com os padrões convencionais da literatura panfletária revolucionária?',
        'opcoes': {
            'a': 'Porque recusou o maniqueísmo que retrata revolucionários como heróis perfeitos, mostrando suas dúvidas, ambições e fraquezas.',
            'b': 'Porque defendeu a capitulação imediata das forças anticoloniais e o retorno da administração monárquica metropolitana.',
            'c': 'Porque foi escrito como uma comédia de costumes burguesa sem alusões às armas ou ao sofrimento da floresta tropical.',
            'd': 'Porque exaltou a lealdade dos oficiais do exército colonial português que combatiam no norte de Angola.',
            'e': 'Porque propôs que a literatura fosse proibida durante todo o período em que a guerra de libertação estivesse ativa.'
        },
        'resposta': 'a',
        'explicacao': 'Pepetela teve a lucidez de desarmar a propaganda oficial: retrata combatentes reais de carne e osso, com ciúmes, egoísmos, medos e rivalidades tribais, antecipando as contradições do poder no pós-independência.'
    })

    questoes.append({
        'id': 'q39',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Na conclusão de "Terra Sonâmbula", qual revelação poética funde o plano da caminhada na estrada com os cadernos de Kindzu?',
        'opcoes': {
            'a': 'Descobre-se que Tuahir era um oficial espião a soldo de companhias de exploração petrolífera do além-mar.',
            'b': 'A identidade de Muidinga e a trajetória de Kindzu entrelaçam-se mítica e simbolicamente, sugerindo que o menino renasce dos cadernos.',
            'c': 'Muidinga queima todos os manuscritos para utilizá-los como combustível para o motor do ônibus incendiado.',
            'd': 'Tuahir decide abandonar Muidinga na estrada deserta para comprar passagens em um navio de passageiros estrangeiro.',
            'e': 'Os dois viajantes encontram uma fábrica de armamentos pesados e resolvem aderir aos bandos armados da guerra civil.'
        },
        'resposta': 'b',
        'explicacao': 'No final lírico e enigmático de Terra Sonâmbula, a história dos cadernos e a jornada de Muidinga convergem: o menino que não tinha memória descobre sua ligação mágica com Kindzu, tornando-se o herdeiro e a semente do recomeço da terra.'
    })

    questoes.append({
        'id': 'q40',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual é a relevância pioneira da poeta Noémia de Sousa para as literaturas africanas de língua portuguesa?',
        'opcoes': {
            'a': 'Escreveu apenas manuais jurídicos sobre tributação aduaneira nas províncias ultramarinas portuguesas.',
            'b': 'Dedicou sua vida literária a traduzir romances policiais franceses sem menção às lutas populares africanas.',
            'c': 'Foi a precursora da poesia anticolonial feminina em Moçambique, cantando com fúria e ternura a alma da Mãe África.',
            'd': 'Apoiou abertamente os atos de censura e prisão arbitrária executados pelas autoridades fascistas da PIDE.',
            'e': 'Propôs a eliminação de todos os instrumentos musicais populares africanos das canções tradicionais.'
        },
        'resposta': 'c',
        'explicacao': 'Noémia de Sousa (1926–2002), a "mãe dos poetas moçambicanos", ergueu uma voz vigorosa e combativa na década de 1950, afirmando a dignidade da mulher negra e conclamando os irmãos à emancipação anticolonial.'
    })

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução com Etapa 1 e Etapa 2
    # =========================================================================

    questoes.append({
        'id': 'q41',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Analise a construção estilística da frase inaugural de "Terra Sonâmbula": "Naquele lugar, a guerra tinha morto a estrada. Pelos caminhos já ninguém passava nem passeava. O trânsito definhara, as árvores perderam as folhas como se tivessem vergonha de estarem vivas no meio daquele descampado de cinza". Avalie a estratégia linguística e estética de Mia Couto no excerto:',
        'opcoes': {
            'a': 'A desobediência à norma gramatical padrão ("tinha morto") aliada à humanização dolorosa da paisagem materializa a violência bélica como um colapso ecológico e espiritual.',
            'b': 'O autor utiliza expressões acadêmicas formais para redigir uma ata de trânsito burocrática sobre as más condições do asfalto municipal.',
            'c': 'A passagem busca desmentir os efeitos da guerra civil, mostrando que a natureza permaneceu intocada e luxuriante durante todo o conflito armado.',
            'd': 'O vocabulário foi escolhido para comprovar que o transporte coletivo continuou funcionando com pontualidade em todas as rodovias moçambicanas.',
            'e': 'O fragmento reproduz sem inovação os manuais de botânica aplicada utilizados nas faculdades de agronomia de Portugal no século vinte.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: A expressão "a guerra tinha morto a estrada" opera em dois níveis: formalmente, subverte a regência clássica portuguesa lusitana ("tinha matado"), adotando a plasticidade falada de Moçambique; semanticamente, personifica a estrada como ser vivente assassinado.\nEtapa 2: A alternativa "a" sintetiza perfeitamente essa simbiose estética: a paisagem que perde folhas por "vergonha de estar viva" traduz a violência bélica como catástrofe que aniquila o tecido vital e espiritual do território.',
        'etapa1': 'A expressão "a guerra tinha morto a estrada" opera em dois níveis: formalmente, subverte a regência clássica portuguesa lusitana ("tinha matado"), adotando a plasticidade falada de Moçambique; semanticamente, personifica a estrada como ser vivente assassinado.',
        'etapa2': 'A alternativa "a" sintetiza perfeitamente essa simbiose estética: a paisagem que perde folhas por "vergonha de estar viva" traduz a violência bélica como catástrofe que aniquila o tecido vital e espiritual do território.'
    })

    questoes.append({
        'id': 'q42',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Mayombe", o comandante Sem Medo desabafa: "Vejo camaradas que falam em liberdade de manhã e à noite estão desconfiando do companheiro porque ele nasceu noutra tribo (...). Vejo comissários que pregam a igualdade proletária mas já andam a sonhar com os carros de luxo e com as moradias climatizadas que vão confiscar dos colonos brancos". Qual é a dimensão ético-política dessa advertência de Pepetela?',
        'opcoes': {
            'a': 'Incentivar os combatentes a aceitarem o suborno das companhias mineradoras estrangeiras para cessar imediatamente a guerrilha de libertação.',
            'b': 'Antever criticamente que a derrota militar do colonialismo não impediria o surgimento de uma nova burguesia burocrática corrupta e tribalista no poder.',
            'c': 'Defender a instauração de um regime imperial absoluto hereditário chefiado pelos chefes das forças expedicionárias lusas.',
            'd': 'Comprovar que os militantes do MPLA não possuíam convicções ideológicas e agiam apenas por ordens de comandantes alemães.',
            'e': 'Proclamar que todos os luxos dos colonos brancos deveriam ser destruídos com explosivos nas praças públicas de Luanda.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: Pepetela escreve nas matas de Cabinda em 1971, mas sua visão ultrapassa o momento da guerra: ele diagnostica que muitos guerrilheiros não lutavam pela igualdade, mas pelo privilégio de substituir os antigos donos do poder.\nEtapa 2: A alternativa "b" expressa essa antecipação dolorosa: o autor profetiza a ascensão das novas elites burguesas e a persistência das divisões tribais na Angola pós-independência.',
        'etapa1': 'Pepetela escreve nas matas de Cabinda em 1971, mas sua visão ultrapassa o momento da guerra: ele diagnostica que muitos guerrilheiros não lutavam pela igualdade, mas pelo privilégio de substituir os antigos donos do poder.',
        'etapa2': 'A alternativa "b" expressa essa antecipação dolorosa: o autor profetiza a ascensão das novas elites burguesas e a persistência das divisões tribais na Angola pós-independência.'
    })

    questoes.append({
        'id': 'q43',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Examine a passagem de "Niketche" em que Rami conclui perante as amantes de Tony: "As amantes não me tinham roubado o marido; o marido é que tinha roubado a nossa juventude, a nossa dignidade e os nossos sonhos (...). Somos cinco dedos da mesma mão". Sob a perspectiva da teoria feminista interseccional, como se articula a desconstrução da rivalidade feminina no trecho?',
        'opcoes': {
            'a': 'Pela constatação de que as mulheres devem abandonar a criação dos filhos para se dedicarem exclusivamente a combates corporais de rua.',
            'b': 'Pela comprovação de que o patriarcado é uma invenção inofensiva e que o casamento monogâmico ocidental atende plenamente a todas as aspirações femininas.',
            'c': 'Pelo deslocamento do conflito da esfera interpessoal mesquinha para a esfera estrutural, reconhecendo o opressor comum e fundando uma aliança de sororidade.',
            'd': 'Pela defesa de que Tony agiu com justiça paternal ao sustentar financeiramente residências luxuosas para todas as amantes sem cobrar fidelidade.',
            'e': 'Pela decisão das cinco mulheres de ingressarem em conventos de clausura religiosa para fugir dos problemas materiais da sociedade.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: A genialidade do romance reside na passagem da raiva individual entre rivais para a compreensão crítica da estrutura: o patriarcado induz mulheres a competirem entre si para manter sua autoridade dominante.\nEtapa 2: Ao afirmar que "somos cinco dedos da mesma mão", Rami funda uma sororidade emancipatória que desmantela o isolamento e cria força política e econômica coletiva (alternativa "c").',
        'etapa1': 'A genialidade do romance reside na passagem da raiva individual entre rivais para a compreensão crítica da estrutura: o patriarcado induz mulheres a competirem entre si para manter sua autoridade dominante.',
        'etapa2': 'Ao afirmar que "somos cinco dedos da mesma mão", Rami funda uma sororidade emancipatória que desmantela o isolamento e cria força política e econômica coletiva (alternativa "c").'
    })

    questoes.append({
        'id': 'q44',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Avalie as circunstâncias materiais e históricas em que José Luandino Vieira produziu os contos de "Luuanda" na prisão política e seu significado para a história da literatura angolana:',
        'opcoes': {
            'a': 'O autor desfrutava de salões climatizados com acesso ilimitado a bibliotecas de embaixadas estrangeiras em Luanda.',
            'b': 'O livro foi composto com apoio financeiro do ministério da guerra colonial português para elogiar as ações pacificadoras das tropas militares.',
            'c': 'As histórias foram concebidas em retiros voluntários de férias nas ilhas Canárias sem conexão com o sofrimento popular angolano.',
            'd': 'A escrita clandestina no cárcere e no campo do Tarrafal representou um ato extremo de resistência ética que fundou a soberania literária do país a partir dos musseques.',
            'e': 'O autor escreveu o manuscrito sob encomenda de corporações mineradoras para acelerar a contratação de mão de obra barata.',
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Luandino Vieira escreveu seus contos em folhas de papel clandestinas enquanto sofria torturas e privações nas prisões de Luanda e no campo de concentração do Tarrafal.\nEtapa 2: A publicação de Luuanda foi um ato revolucionário de afirmação estética e nacional: mesmo encarcerado fisicamente, o escritor libertava a voz dos musseques e fundava a dignidade da literatura angolana (alternativa "d").',
        'etapa1': 'Luandino Vieira escreveu seus contos em folhas de papel clandestinas enquanto sofria torturas e privações nas prisões de Luanda e no campo de concentração do Tarrafal.',
        'etapa2': 'A publicação de Luuanda foi um ato revolucionário de afirmação estética e nacional: mesmo encarcerado fisicamente, o escritor libertava a voz dos musseques e fundava a dignidade da literatura angolana (alternativa "d").'
    })

    questoes.append({
        'id': 'q45',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como se estabelece o confronto entre a matriz de pensamento utilitária eurocêntrica e a sabedoria animista moçambicana nas páginas de "Terra Sonâmbula"?',
        'opcoes': {
            'a': 'Mia Couto afirma que o positivismo europeu é o único caminho capaz de explicar as verdades espirituais das comunidades tradicionais.',
            'b': 'O romance elimina qualquer referência aos mortos e defende que o progresso científico mecânico resolverá todas as dores do continente.',
            'c': 'A narrativa demonstra que os métodos de contabilidade industrial são superiores aos conhecimentos orais dos mestres dos saberes ancestrais.',
            'd': 'Os personagens do livro defendem a conversão de todos os santuários naturais em complexos petroquímicos de exportação acelerada.',
            'e': 'O romance expõe o limite da razão ocidental utilitária perante a cosmologia bantu, onde a terra, os antepassados e as águas são agentes vivos que partilham a história.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: A racionalidade eurocêntrica fragmenta a realidade e coisifica o mundo como matéria inerte a ser dominada técnica e economicamente.\nEtapa 2: Mia Couto desconstrói essa soberba racionalista, mostrando que no solo de Moçambique os mortos não estão sepultados no nada: eles continuam caminhando com os vivos e participando ativamente dos destinos éticos da comunidade (alternativa "e").',
        'etapa1': 'A racionalidade eurocêntrica fragmenta a realidade e coisifica o mundo como matéria inerte a ser dominada técnica e economicamente.',
        'etapa2': 'Mia Couto desconstrói essa soberba racionalista, mostrando que no solo de Moçambique os mortos não estão sepultados no nada: eles continuam caminhando com os vivos e participando ativamente dos destinos éticos da comunidade (alternativa "e").'
    })

    questoes.append({
        'id': 'q46',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em diálogo com os ensaios de Frantz Fanon em "Os Condenados da Terra", como o romance "Mayombe" analisa o impacto psicológico da luta armada sobre a consciência dos colonizados?',
        'opcoes': {
            'a': 'Demonstra que a guerra transforma automaticamente todos os combatentes em anjos desprovidos de conflitos morais ou impulsos agressivos.',
            'b': 'Revela que a violência libertadora desconstrói o complexo de inferioridade colonial, mas deflagra profundas feridas psíquicas e desajustes que exigem vigilância ética.',
            'c': 'Afirma que a luta armada foi um equívoco irreparável e recomenda que os povos africanos peçam desculpas aos antigos governadores de Lisboa.',
            'd': 'Defende que a consciência revolucionária deve ser guiada unicamente por interesses financeiros individuais em contas bancárias secretas.',
            'e': 'Argumenta que os soldados de origem mestiça devem ser expulsos das fileiras por não compartilharem o sofrimento da população rural.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: Fanon afirmava que a violência anticolonial atua como força desintoxicante do complexo de inferioridade imposto pela colonização, mas advertia para os riscos da reprodução de violências internas.\nEtapa 2: Mayombe ilustra magistralmente essa tese fanoniana: ao mesmo tempo em que a guerrilha forja a soberania do homem novo, abre feridas de ressentimento, tribalismo e culpa que exigem constante reflexão ética (alternativa "b").',
        'etapa1': 'Fanon afirmava que a violência anticolonial atua como força desintoxicante do complexo de inferioridade imposto pela colonização, mas advertia para os riscos da reprodução de violências internas.',
        'etapa2': 'Mayombe ilustra magistralmente essa tese fanoniana: ao mesmo tempo em que a guerrilha forja a soberania do homem novo, abre feridas de ressentimento, tribalismo e culpa que exigem constante reflexão ética (alternativa "b").'
    })

    questoes.append({
        'id': 'q47',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Considere a inventividade vocabular de Mia Couto em termos como "tristezas desassossegadas", "adormecer o medo" e neologismos que fundem sentidos. Como essa recriação poética ultrapassa o mero regionalismo e atinge uma dimensão universal?',
        'opcoes': {
            'a': 'Porque as expressões foram patenteadas como marcas industriais com direitos comerciais exclusivos em feiras europeias.',
            'b': 'Porque os neologismos visavam tornar a leitura compreensível unicamente para especialistas com doutorado em linguística românica.',
            'c': 'Porque ao moldar o português à sensibilidade moçambicana, Mia Couto expressa dores, esperanças e perplexidades existenciais comuns a toda a humanidade.',
            'd': 'Porque a inovação vocabular impede qualquer tradução de seus livros para outros idiomas como o inglês, o espanhol ou o mandarim.',
            'e': 'Porque o autor desejava provar que a norma culta de Lisboa é incapaz de expressar qualquer sentimento amoroso humano.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: A renovação linguística de Mia Couto não é folclorismo pitoresco ou ornamento localista ingênuo; ela brota de uma profunda necessidade de nomear o indizível do sofrimento e do amor em tempos de horror.\nEtapa 2: Ao criar novas palavras ("des-sonhar", "chover-se"), Mia Couto alcança o estatuto de grande literatura universal: através da singularidade de Moçambique, toca o cerne do drama existencial de qualquer ser humano (alternativa "c").',
        'etapa1': 'A renovação linguística de Mia Couto não é folclorismo pitoresco ou ornamento localista ingênuo; ela brota de uma profunda necessidade de nomear o indizível do sofrimento e do amor em tempos de horror.',
        'etapa2': 'Ao criar novas palavras ("des-sonhar", "chover-se"), Mia Couto alcança o estatuto de grande literatura universal: através da singularidade de Moçambique, toca o cerne do drama existencial de qualquer ser humano (alternativa "c").'
    })

    questoes.append({
        'id': 'q48',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Niketche: Uma História de Poligamia", qual é a função simbólica e emancipatória da dança do Niketche na trajetória das personagens femininas?',
        'opcoes': {
            'a': 'Estimular a submissão das mulheres aos mandos patriarcais dos mais velhos da linhagem patrilinear.',
            'b': 'Funcionar como uma apresentação cômica para entreter os amigos de trabalho de Tony nos fins de semana.',
            'c': 'Obrigar as jovens a renunciarem à sua sexualidade para viverem confinadas em conventos religiosos rurais.',
            'd': 'Operar como o resgate do poder, da sensualidade e do domínio soberano sobre o próprio corpo contra a culpa inculcada pelo patriarcado.',
            'e': 'Servir como uma punição humilhante aplicada às esposas que se recusavam a trabalhar no cultivo da terra.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Durante o aprendizado e a dança do Niketche, a mulher é iniciada na celebração de seus desejos, de sua dignidade corporal e de seu erotismo sem as amarras da culpa colonial-religiosa.\nEtapa 2: A dança transforma-se em rito de cura e reconquista da autoestima: a mulher deixa de ser um objeto passivo nas mãos do marido e assume o controle e o orgulho soberano de seu próprio corpo (alternativa "d").',
        'etapa1': 'Durante o aprendizado e a dança do Niketche, a mulher é iniciada na celebração de seus desejos, de sua dignidade corporal e de seu erotismo sem as amarras da culpa colonial-religiosa.',
        'etapa2': 'A dança transforma-se em rito de cura e reconquista da autoestima: a mulher deixa de ser um objeto passivo nas mãos do marido e assume o controle e o orgulho soberano de seu próprio corpo (alternativa "d").'
    })

    questoes.append({
        'id': 'q49',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Analise a estrutura de narrativa moldura e narrativa em abismo (mise en abyme) utilizada por Mia Couto em "Terra Sonâmbula":',
        'opcoes': {
            'a': 'Consiste em uma compilação de relatórios estatísticos sem conexão orgânica entre os capítulos ímpares e pares.',
            'b': 'Limita-se a descrever os combates de trincheira da Primeira Guerra Mundial na Europa Central sem abordar a África.',
            'c': 'Apresenta uma sucessão cronológica linear em que nenhum personagem pode sonhar ou ler livros durante o enredo.',
            'd': 'Estrutura-se como um diário de viagens de um turista estrangeiro que nunca teve contato com os cidadãos locais.',
            'e': 'Articula dois planos narrativos paralelos — a jornada física de Tuahir e Muidinga e a narrativa dos cadernos de Kindzu —, que dialogam e se fundem magicamente.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: A arquitetura romanesca de Terra Sonâmbula é de altíssima complexidade: de um lado, a realidade imediata da guerra (Tuahir e Muidinga no ônibus queimado); de outro, a leitura em voz alta dos onze cadernos de Kindzu.\nEtapa 2: Esses planos não correm isolados: eles se espelham, alimentam-se mutuamente e culminam na união mítica de suas identidades, desvelando o poder da fabulação na regeneração da realidade (alternativa "e").',
        'etapa1': 'A arquitetura romanesca de Terra Sonâmbula é de altíssima complexidade: de um lado, a realidade imediata da guerra (Tuahir e Muidinga no ônibus queimado); de outro, a leitura em voz alta dos onze cadernos de Kindzu.',
        'etapa2': 'Esses planos não correm isolados: eles se espelham, alimentam-se mutuamente e culminam na união mítica de suas identidades, desvelando o poder da fabulação na regeneração da realidade (alternativa "e").'
    })

    questoes.append({
        'id': 'q50',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como as formulações teóricas do intelectual e líder revolucionário Amílcar Cabral sobre a "libertação cultural" influenciaram a literatura dos PALOP?',
        'opcoes': {
            'a': 'Ao sustentar que a luta de libertação nacional é fundamentalmente um ato de cultura e que a soberania política exige a recuperação da memória originária.',
            'b': 'Ao exigir que os escritores africanos abandonassem a escrita alfabética e queimassem todos os livros impressos no continente.',
            'c': 'Ao defender a adoção imediata da língua francesa como idioma oficial e exclusivo em todos os territórios libertados.',
            'd': 'Ao proclamar que a cultura tradicional africana era a causa única do atraso econômico das aldeias rurais de Cabo Verde.',
            'e': 'Ao propor a censura estatal total sobre as artes poéticas para canalizar os recursos fiscais para frotas pesqueiras.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: Amílcar Cabral formulou uma das teses mais brilhantes do pensamento pós-colonial: o colonialismo só consegue se perpetuar se aniquilar a identidade cultural do colonizado; logo, a resistência armada é, antes de tudo, um ato de reconquista cultural.\nEtapa 2: Essa premissa ecoou diretamente na literatura de Angola, Moçambique e Guiné, orientando escritores a utilizarem o romance e a poesia como territórios supremos de afirmação da dignidade histórica de seus povos (alternativa "a").',
        'etapa1': 'Amílcar Cabral formulou uma das teses mais brilhantes do pensamento pós-colonial: o colonialismo só consegue se perpetuar se aniquilar a identidade cultural do colonizado; logo, a resistência armada é, antes de tudo, um ato de reconquista cultural.',
        'etapa2': 'Essa premissa ecoou diretamente na literatura de Angola, Moçambique e Guiné, orientando escritores a utilizarem o romance e a poesia como territórios supremos de afirmação da dignidade histórica de seus povos (alternativa "a").'
    })

    questoes.append({
        'id': 'q51',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'A ditadura fascista do Estado Novo português, liderada por Salazar e Marcelo Caetano, recusava-se a conceder a independência às colônias, qualificando-as de "províncias ultramarinas" inalienáveis. Em que medida as obras de Pepetela, José Craveirinha e Luandino Vieira desmascaram essa retórica oficial do colonialismo?',
        'opcoes': {
            'a': 'Comprovando que a presença colonial era fraterna e que todos os povos desfrutavam de plenos direitos políticos e cidadania igualitária.',
            'b': 'Demonstrando que os administradores metropolitanos construíram um império pacífico sem prisões políticas ou violência armada nas matas.',
            'c': 'Evidenciando que a fábula das províncias ultramarinas ocultava a violência do trabalho forçado, as prisões políticas e a repressão da censura da PIDE.',
            'd': 'Afirmando que os movimentos guerrilheiros de libertação nacional deveriam aceitar a tutela perpétua dos governadores enviados por Lisboa.',
            'e': 'Defendendo que as colônias africanas sempre foram tratadas com perfeita igualdade jurídica e econômica perante os cidadãos europeus.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: O regime salazarista utilizava o artifício burocrático de denominar as colônias como "províncias ultramarinas" para negar o estatuto colonial espoliativo e justificar a repressão armada aos movimentos de libertação.\nEtapa 2: A literatura de combate e resistência de Pepetela, Craveirinha e Luandino Vieira desmontou essa mentira política ao retratar a brutalidade do trabalho forçado, a tortura nas prisões da PIDE e o massacre imposto pelo domínio colonial português (alternativa "c").',
        'etapa1': 'O regime salazarista utilizava o artifício burocrático de denominar as colônias como "províncias ultramarinas" para negar o estatuto colonial espoliativo e justificar a repressão armada aos movimentos de libertação.',
        'etapa2': 'A literatura de combate e resistência de Pepetela, Craveirinha e Luandino Vieira desmontou essa mentira política ao retratar a brutalidade do trabalho forçado, a tortura nas prisões da PIDE e o massacre imposto pelo domínio colonial português (alternativa "c").'
    })

    questoes.append({
        'id': 'q52',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'No romance "Mayombe", como se configura a tensão dramática entre o individualismo ético do comandante Sem Medo e as ordens rígidas emanadas do comitê central do movimento revolucionário?',
        'opcoes': {
            'a': 'Sem Medo obedece cegamente a todas as resoluções partidárias sem nunca formular qualquer questionamento moral ou estratégico.',
            'b': 'O comandante decide desertar das fileiras da guerrilha para se alistar na marinha colonial portuguesa sediada na Europa.',
            'c': 'O protagonista exige pagamento de altos salários em moedas estrangeiras para continuar liderando as marchas pela mata.',
            'd': 'Sem Medo recusa a submissão aos dogmas burocráticos que ignoram a dignidade humana, guiando-se por uma ética existencial de sacrifício.',
            'e': 'O herói aceita que os combatentes inocentes sejam fuzilados para garantir a união ideológica dos quadros partidários.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Sem Medo é um herói trágico existencialista: embora lute com bravura inquestionável pela libertação de Angola, sua integridade moral não aceita dobrar-se ao autoritarismo cego e às intrigas dos comitês burocráticos.\nEtapa 2: Sua fidelidade é aos companheiros concretos e à justiça moral, e não às palavras de ordem dos burocratas que planejavam se apossar do aparelho de Estado em Luanda (alternativa "d").',
        'etapa1': 'Sem Medo é um herói trágico existencialista: embora lute com bravura inquestionável pela libertação de Angola, sua integridade moral não aceita dobrar-se ao autoritarismo cego e às intrigas dos comitês burocráticos.',
        'etapa2': 'Sua fidelidade é aos companheiros concretos e à justiça moral, e não às palavras de ordem dos burocratas que planejavam se apossar do aparelho de Estado em Luanda (alternativa "d").'
    })

    questoes.append({
        'id': 'q53',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Niketche", após organizarem a união das cinco esposas, as mulheres criam pequenos empreendimentos autônomos no comércio popular. Qual é o alcance social dessa conquista na narrativa?',
        'opcoes': {
            'a': 'Gera o isolamento das protagonistas, que passam a morar sozinhas em fazendas de monocultura de eucalipto.',
            'b': 'Comprova que as mulheres não conseguem administrar negócios e terminam dependendo dos empréstimos de agiotas urbanos.',
            'c': 'Obriga as personagens a abandonarem seus filhos nas aldeias do interior para trabalhar sem descanso no porto marítimo.',
            'd': 'Leva à prisão de todas as protagonistas por desobediência às regras tributárias do governo colonial salazarista.',
            'e': 'Concretiza a independência financeira como alicerce real da libertação psicológica e afetiva em relação à dominação patriarcal de Tony.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: Paulina Chiziane demonstra com agudeza sociológica que a submissão feminina à poligamia opressiva não é fruto de vocação natural, mas da dependência material que torna as mulheres reféns de um provedor masculino autoritário.\nEtapa 2: Ao gerarem sua própria renda através do comércio de capulanas e alimentos, as cinco esposas rompem o ciclo da subserviência: a independência econômica viabiliza a soberania emocional e a autonomia de suas vidas (alternativa "e").',
        'etapa1': 'Paulina Chiziane demonstra com agudeza sociológica que a submissão feminina à poligamia opressiva não é fruto de vocação natural, mas da dependência material que torna as mulheres reféns de um provedor masculino autoritário.',
        'etapa2': 'Ao gerarem sua própria renda através do comércio de capulanas e alimentos, as cinco esposas rompem o ciclo da subserviência: a independência econômica viabiliza a soberania emocional e a autonomia de suas vidas (alternativa "e").'
    })

    questoes.append({
        'id': 'q54',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Como a presença das estruturas morfossintáticas e do vocabulário do quimbundo opera uma verdadeira revolução linguística na prosa de José Luandino Vieira em "Luuanda"?',
        'opcoes': {
            'a': 'Desestabiliza o padrão eurocêntrico lisboeta, incorporando a oralidade mestiça, a entonação e a visão de mundo dos moradores dos musseques angolanos.',
            'b': 'Provoca a exclusão total do livro do sistema editorial de língua portuguesa em razão do uso exclusivo de dialetos germânicos arcaicos.',
            'c': 'Obriga o leitor a consultar tabelas de álgebra booleana para compreender a narrativa dos contos de subúrbio.',
            'd': 'Demonstra que a língua do colonizador deve permanecer intocada e imune a qualquer empréstimo das línguas nativas africanas.',
            'e': 'Limita a narrativa a expressões técnicas de marinha mercante sem vínculo com a cultura popular de Luanda.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: Luandino Vieira realiza na literatura angolana o que Guimarães Rosa realizou na brasileira: elege a fala do povo comum marginalizado como matriz de uma linguagem literária revolucionária.\nEtapa 2: A fecundação do português pelo quimbundo (na sintaxe, no léxico e na musicalidade dos musseques) confere soberania à identidade nacional angolana, quebrando o complexo de subordinação à metrópole (alternativa "a").',
        'etapa1': 'Luandino Vieira realiza na literatura angolana o que Guimarães Rosa realizou na brasileira: elege a fala do povo comum marginalizado como matriz de uma linguagem literária revolucionária.',
        'etapa2': 'A fecundação do português pelo quimbundo (na sintaxe, no léxico e na musicalidade dos musseques) confere soberania à identidade nacional angolana, quebrando o complexo de subordinação à metrópole (alternativa "a").'
    })

    questoes.append({
        'id': 'q55',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Terra Sonâmbula", o cenário de degradação ambiental — árvores desfolhadas, rios estéreis, terra em chamas — espelha a desolação das personagens. Qual é o significado dessa comunhão entre a paisagem ecológica e as almas humanas na obra?',
        'opcoes': {
            'a': 'Comprova que as mudanças climáticas foram causadas pelo excesso de chuvas torrenciais na savana austral africana.',
            'b': 'Expressa a visão animista e ecológica profunda em que o território e a humanidade formam um corpo único: ferir a terra é ferir a alma do povo.',
            'c': 'Demonstra que o autor desconsidera as questões sociais para escrever tratados descritivos sobre tipos de areia costeira.',
            'd': 'Evidencia que os habitantes locais preferiam a destruição ambiental para facilitar a locomoção de carretas comerciais.',
            'e': 'Afirma que as árvores e os rios de Moçambique não possuem sensibilidade ou ligação com o destino das famílias de camponeses.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: Na cosmovisão animista moçambicana recriada por Mia Couto, não existe cisão mecânica entre natureza e humanidade; o território é vivo, respira, chora e sofre as dores de seus habitantes.\nEtapa 2: A destruição física do país pelas armas espelha o estilhaçamento das memórias e das identidades: a terra sonâmbula e o homem sonâmbulo compartilham a mesma agonia e a mesma necessidade de cura (alternativa "b").',
        'etapa1': 'Na cosmovisão animista moçambicana recriada por Mia Couto, não existe cisão mecânica entre natureza e humanidade; o território é vivo, respira, chora e sofre as dores de seus habitantes.',
        'etapa2': 'A destruição física do país pelas armas espelha o estilhaçamento das memórias e das identidades: a terra sonâmbula e o homem sonâmbulo compartilham a mesma agonia e a mesma necessidade de cura (alternativa "b").'
    })

    questoes.append({
        'id': 'q56',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'À luz dos estudos pós-coloniais sobre hibridismo e identidade, analise a figuração do comissário Teoria em "Mayombe":',
        'opcoes': {
            'a': 'Teoria personifica a adesão voluntária e sem conflitos ao projeto colonialista de dominação econômica das capitais europeias.',
            'b': 'O personagem representa a desconsideração total pelos livros e pela reflexão ideológica nos processos de emancipação política.',
            'c': 'Teoria é retratado como um espião militar luso que traiu os companheiros da base de Cabinda para fugir com documentos secretos.',
            'd': 'O personagem encarna a dolorosa condição do sujeito fronteiriço mestiço, que não pertence plenamente a nenhum dos dois mundos e busca legitimar-se pela lealdade sacrificial à causa.',
            'e': 'O comissário simboliza a liderança tirânica que eliminou todos os opositores para acumular poder absoluto nas bases florestais.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Teoria é o intelectual mestiço: filho da violência colonial que uniu colono e camponesa, ele carrega no próprio corpo as marcas do dominador que combate.\nEtapa 2: Essa não pertença gera uma tensão angustiante permanente: Teoria não pode ser branco nem se sente plenamente acolhido pelos negros, vivendo o hibridismo como ferida que tenta purificar através de sua dedicação ética e sacrifício na guerrilha (alternativa "d").',
        'etapa1': 'Teoria é o intelectual mestiço: filho da violência colonial que uniu colono e camponesa, ele carrega no próprio corpo as marcas do dominador que combate.',
        'etapa2': 'Essa não pertença gera uma tensão angustiante permanente: Teoria não pode ser branco nem se sente plenamente acolhido pelos negros, vivendo o hibridismo como ferida que tenta purificar através de sua dedicação ética e sacrifício na guerrilha (alternativa "d").'
    })

    questoes.append({
        'id': 'q57',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Ao comparar o Modernismo brasileiro de 1922 (especialmente a Antropofagia de Oswald de Andrade) com as literaturas dos PALOP do século XX, que convergência descolonizadora fundamental se verifica?',
        'opcoes': {
            'a': 'Ambos os movimentos propuseram a proibição de qualquer manifestação poética que não seguisse as métricas decassílabas clássicas de Camões.',
            'b': 'Tanto o Brasil modernista quanto os PALOP defenderam a submissão aos ditames culturais e gramaticais das academias reais europeias.',
            'c': 'Ambas as tradições ignoraram os dilemas sociais e políticos de seus povos para produzir apenas literatura de evasão aristocrática.',
            'd': 'Os dois movimentos rejeitaram as línguas nativas populares e exigiram a adoção exclusiva do francês nas universidades nacionais.',
            'e': 'Ambos operaram a apropriação crítica e devoração da língua herdada do colonizador, refundando-a com as matrizes orais e identitárias locais.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: O Modernismo brasileiro deglutiu a tradição europeia com a Antropofagia para criar uma arte autônoma fincada no falar brasileiro ("falar gostoso de Macunaíma").\nEtapa 2: De modo análogo, os escritores africanos dos PALOP (Luandino, Couto, Pepetela, Chiziane) não rejeitaram o português, mas o "deglutiram" e reinventaram a partir do quimbundo, ronga e das vivências locais, rompendo a tutela da metrópole (alternativa "e").',
        'etapa1': 'O Modernismo brasileiro deglutiu a tradição europeia com a Antropofagia para criar uma arte autônoma fincada no falar brasileiro ("falar gostoso de Macunaíma").',
        'etapa2': 'De modo análogo, os escritores africanos dos PALOP (Luandino, Couto, Pepetela, Chiziane) não rejeitaram o português, mas o "deglutiram" e reinventaram a partir do quimbundo, ronga e das vivências locais, rompendo a tutela da metrópole (alternativa "e").'
    })

    questoes.append({
        'id': 'q58',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Em "Niketche", como Paulina Chiziane desconstrói a autoridade patriarcal e policial de Tony à medida que as cinco esposas se unem em aliança?',
        'opcoes': {
            'a': 'Tony, antes prepotente e acostumado a ditar ordens, vê seu poder ruir diante da solidariedade feminina, tornando-se uma figura patética desprovida de controle sobre elas.',
            'b': 'Tony assume o cargo de primeiro-ministro e pune as mulheres com a deportação forçada para reservas extrativistas rurais.',
            'c': 'O marido assassina as cinco esposas com apoio da polícia municipal sem que nenhuma autoridade interfira no processo.',
            'd': 'Tony decide abandonar todas as famílias e transferir suas poupanças para bancos sediados no exterior.',
            'e': 'O comandante policial convence as esposas a se ajoelharem perante sua espada cerimonial em todas as refeições familiares.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: No início do romance, Tony reina absoluto como o macho provedor que manipula as amantes com mentiras, aproveitando-se da rivalidade e da fragilidade individual de cada uma.\nEtapa 2: Quando as cinco mulheres se unem sob a liderança de Rami, o império patriarcal de Tony desmorona: o comandante truculento é reduzido a um homem inseguro e infantilizado, dependente das decisões tomadas pela assembleia feminina (alternativa "a").',
        'etapa1': 'No início do romance, Tony reina absoluto como o macho provedor que manipula as amantes com mentiras, aproveitando-se da rivalidade e da fragilidade individual de cada uma.',
        'etapa2': 'Quando as cinco mulheres se unem sob a liderança de Rami, o império patriarcal de Tony desmorona: o comandante truculento é reduzido a um homem inseguro e infantilizado, dependente das decisões tomadas pela assembleia feminina (alternativa "a").'
    })

    questoes.append({
        'id': 'q59',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Qual interpretação avalia com maior profundidade ética o gesto histórico de José Luandino Vieira ao recusar o Prêmio Camões no ano de 2006?',
        'opcoes': {
            'a': 'O autor rejeitou a láurea por considerar a quantia financeira insignificante perante suas expectativas de enriquecimento pessoal.',
            'b': 'A recusa expressou uma fidelidade inegociável à memória dos companheiros que morreram na luta armada e uma coerência contra vaidades e honrarias institucionais.',
            'c': 'Luandino rejeitou o prêmio para tentar forçar a Academia das Ciências de Lisboa a publicar seus livros sem revisão ortográfica.',
            'd': 'O gesto decorreu de ordens expressas de embaixadores estrangeiros que exigiam o silenciamento da literatura angolana no mundo.',
            'e': 'O autor recusou a condecoração porque desejava concorrer no mesmo ano a eleições legislativas partidárias em Angola.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: Em uma sociedade contemporânea movida pelo espetáculo, pelo prestígio midiático e por vultosas compensações financeiras, a recusa do maior prêmio das letras de língua portuguesa chocou o meio literário internacional.\nEtapa 2: A decisão de Luandino foi um monumento de grandeza ética: quem conheceu a dor extrema do Tarrafal e a morte de irmãos de luta não aceita transformar a tragédia histórica de seu povo em troféu de vaidade pessoal ou condecoração palaciana (alternativa "b").',
        'etapa1': 'Em uma sociedade contemporânea movida pelo espetáculo, pelo prestígio midiático e por vultosas compensações financeiras, a recusa do maior prêmio das letras de língua portuguesa chocou o meio literário internacional.',
        'etapa2': 'A decisão de Luandino foi um monumento de grandeza ética: quem conheceu a dor extrema do Tarrafal e a morte de irmãos de luta não aceita transformar a tragédia histórica de seu povo em troféu de vaidade pessoal ou condecoração palaciana (alternativa "b").'
    })

    questoes.append({
        'id': 'q60',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-angola-mocambique-pepetela-mia-couto-chiziane',
        'enunciado': 'Sintetize a importância decisiva da inclusão das Literaturas Africanas em Língua Portuguesa na formação dos estudantes do Ensino Médio brasileiro:',
        'opcoes': {
            'a': 'Limita-se a cumprir exigências burocráticas formais sem qualquer impacto na reflexão sobre os dilemas históricos e raciais do Brasil.',
            'b': 'Serve exclusivamente para ensinar vocabulários estrangeiros destinados a profissionais que pretendem atuar na navegação marítima.',
            'c': 'Permite descolonizar o olhar eurocêntrico sobre a história, combater o racismo estrutural e enriquecer a compreensão da língua compartilhada com a África.',
            'd': 'Busca convencer os estudantes a abandonarem a leitura dos autores clássicos e modernos da própria literatura brasileira.',
            'e': 'Visa impor modelos de organização agrária do século dezenove aos centros metropolitanos industrializados do país.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: O Brasil possui laços históricos, culturais e ancestrais profundos com o continente africano, mas séculos de racismo estrutural e eurocentrismo escolar silenciaram essa herança fundamental.\nEtapa 2: Ler Mia Couto, Paulina Chiziane, Pepetela, Craveirinha e Luandino Vieira descoloniza a mente dos estudantes: ensina a beleza da resistência negra, desmonta preconceitos e revela a potência universal da língua portuguesa multiplicada pelas vozes soberanas de África (alternativa "c").',
        'etapa1': 'O Brasil possui laços históricos, culturais e ancestrais profundos com o continente africano, mas séculos de racismo estrutural e eurocentrismo escolar silenciaram essa herança fundamental.',
        'etapa2': 'Ler Mia Couto, Paulina Chiziane, Pepetela, Craveirinha e Luandino Vieira descoloniza a mente dos estudantes: ensina a beleza da resistência negra, desmonta preconceitos e revela a potência universal da língua portuguesa multiplicada pelas vozes soberanas de África (alternativa "c").'
    })

    # =========================================================================
    # MONTAGEM DO ARQUIVO MARKDOWN
    # =========================================================================

    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "As Literaturas Africanas dos PALOP (Mia Couto, Paulina Chiziane, Pepetela, Luandino Vieira e a Descolonização Linguística)"')
    linhas.append('ebook_fonte: "em-lp-c60-obj1-literatura-angola-mocambique-pepetela-mia-couto-chiziane.md"')
    linhas.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Exercícios: Literaturas Africanas em Língua Portuguesa (PALOP)")
    linhas.append("")

    for i, q in enumerate(questoes, 1):
        if i == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif i == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif i == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        num = f"q{i:02d}"
        linhas.append(f"<!-- id: {num} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append("")
        linhas.append(q['enunciado'])
        linhas.append("")
        for alt in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"- ({alt}) {q['opcoes'][alt]}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {q['resposta']}")
        linhas.append("")
        if q['dificuldade'] == 'dificil':
            linhas.append(f"**Explicação:** - **Etapa 1:** {q['etapa1']}\n- **Etapa 2:** {q['etapa2']} A alternativa correta é a letra {q['resposta'].upper()}.")
        else:
            linhas.append(f"**Explicação:** {q['explicacao']}")
        linhas.append("")
        linhas.append("---")
        linhas.append("")

    linhas.append("## Referências Bibliográficas")
    linhas.append("")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    linhas.append("- CHIZIANE, Paulina. *Niketche: uma história de poligamia*. Maputo: Ndjira, 2002. Edição brasileira: São Paulo: Companhia das Letras, 2004.")
    linhas.append("- COUTO, Mia. *Terra sonâmbula*. Lisboa: Caminho, 1992. Edição comemorativa: São Paulo: Companhia das Letras, 2007.")
    linhas.append("- CRAVEIRINHA, José. *Karingana ua karingana*. Lourenço Marques: Académica, 1974. Edição revista: Lisboa: Caminho, 1982.")
    linhas.append("- FANON, Frantz. *Os condenados da terra*. Tradução de Enid Abreu Dobránszky. Juiz de Fora: Editora UFJF, 2005.")
    linhas.append("- MATA, Inocência. *A literatura africana e a crítica pós-colonial: reconversões*. Luanda: Nzila, 2007.")
    linhas.append("- PEPETELA. *Mayombe*. Lisboa: Edições 70, 1980. Edição brasileira comentada: São Paulo: Leya, 2013.")
    linhas.append("- VIEIRA, José Luandino. *Luuanda*. Luanda: ABC, 1963. Edição definitiva: Lisboa: Caminho, 2004.")
    linhas.append("")

    conteudo = "\n".join(linhas)

    draft_path = "temp_draft_lp_em_c60.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário salvo em: {draft_path} ({len(conteudo)} caracteres)")

    destino = "content/medio/volume-unico/lingua-portuguesa/cap-60-literaturas-africanas-palop-angola-mocambique/ebooks/em-lp-c60-obj1-literatura-angola-mocambique-pepetela-mia-couto-chiziane-exercicios.md"

    cmd = f"python validador_educamob.py {draft_path} {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.returncode != 0:
        print("[ERRO NO VALIDADOR]")
        print(res.stderr)
        raise RuntimeError("Falha na validação do Capítulo 60.")
    else:
        print(f"[SUCESSO] Capítulo 60 validado e homologado em {destino}!")
        if os.path.exists(draft_path):
            os.remove(draft_path)
            print("Rascunho temporário removido com sucesso!")

if __name__ == "__main__":
    gerar_exercicios()
