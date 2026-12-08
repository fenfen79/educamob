# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Língua Portuguesa - Ensino Médio - Capítulo 56
Objeto: A Ficção de Guimarães Rosa (Grande Sertão: Veredas, Sagarana, Primeiras Estórias e o Sertão Universal)
Arquivo: em-lp-c56-obj1-guimaraes-rosa-grande-sertao-veredas-primeiras-estorias-exercicios.md
"""

import subprocess
import os

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def gerar_exercicios():
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for g in GABARITO_ALVO:
        contagem[g] += 1
    print(f"Distribuição de Gabarito Cap 56: {contagem}")

    questoes = []

    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================

    questoes.append({
        'id': 'q01',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Localize a obra literária de João Guimarães Rosa no quadro de fases da modernidade literária brasileira:',
        'opcoes': {
            'a': 'Pertence à Terceira Fase do Modernismo, despontando com a Geração de 45 e consagrando a prosa dos anos cinquenta e sessenta.',
            'b': 'Integra a Primeira Fase do Modernismo marcada pelos manifestos de choque da Semana de Arte Moderna de 1922.',
            'c': 'Situa-se no Romantismo nacionalista da primeira metade do século dezenove sob liderança de José de Alencar.',
            'd': 'Insere-se no Realismo burguês carioca da virada para o século vinte com as crônicas de Machado de Assis.',
            'e': 'Corresponde ao Arcadismo mineiro do século dezoito desenvolvido durante o ciclo da mineração do ouro em Vila Rica.'
        },
        'resposta': 'a',
        'explicacao': 'Guimarães Rosa é o nome culminante da prosa de ficção da Terceira Fase do Modernismo brasileiro (Geração de 45), publicando Sagarana em 1946 e Grande Sertão: Veredas em 1956.'
    })

    questoes.append({
        'id': 'q02',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Aponte a célebre síntese cunhada pelo crítico literário Antonio Candido para definir o sertão na ficção de Guimarães Rosa:',
        'opcoes': {
            'a': 'O sertão é um museu de velhos hábitos agrícolas em decadência irreversível.',
            'b': 'O sertão é o mundo, funcionando como palco cósmico e metafísico da alma humana.',
            'c': 'O sertão é um obstáculo geográfico que deve ser superado pelas ferrovias modernas.',
            'd': 'O sertão é uma paisagem pitoresca destinada ao divertimento dos turistas urbanos.',
            'e': 'O sertão é uma cópia defeituosa dos vales bucólicos descritos pelos poetas gregos.'
        },
        'resposta': 'b',
        'explicacao': 'Antonio Candido sintetizou a revolução rosiana na fórmula "O sertão é o mundo", mostrando que a terra rústica deixa de ser curiosidade regional para se tornar o espelho das grandes dúvidas universais.'
    })

    questoes.append({
        'id': 'q03',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Identifique a composição etimológica e o sentido do título Sagarana, livro de contos publicado por Rosa em 1946:',
        'opcoes': {
            'a': 'Deriva do grego sagas (sabedoria antiga) somado ao latim rana (rã do pântano).',
            'b': 'Vem do tupi saga (pescaria) associado ao prefixo português re (repetição da ação).',
            'c': 'Reúne o radical germânico saga (narrativa de feitos heróicos) e o sufixo tupi -rana (à semelhança de).',
            'd': 'Resulta da contração da frase sertaneja saca da roça a cana para moer no engenho.',
            'e': 'Origina-se do árabe sagar (falcão do deserto) combinado com o sufixo espanhol ana (terra de).'
        },
        'resposta': 'c',
        'explicacao': 'Sagarana é um neologismo híbrido formado pela palavra germânica saga (conto de heróis) e pelo sufixo indígena tupi -rana (à maneira de), significando "narrativas à maneira de sagas sertanejas".'
    })

    questoes.append({
        'id': 'q04',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Reconheça a condição inicial da personagem Nhô Augusto na abertura do conto "A Hora e Vez de Augusto Matraga":',
        'opcoes': {
            'a': 'Um frade franciscano dedicado à catequese e aos cuidados de enfermos em hospitais paroquiais.',
            'b': 'Um modesto vaqueiro pacífico que sonhava em comprar um lote de terras no arraial do Raso da Fome.',
            'c': 'Um delegado de polícia idôneo que combatia o mandonismo dos fazendeiros na comarca do Morro Azul.',
            'd': 'Um valentão prepotente, mulherengo e cruel da fazenda do Morro Azul temido por todos na redondeza.',
            'e': 'Um jovem estudante de direito recém-chegado da capital paulista para assumir uma herança familiar.'
        },
        'resposta': 'd',
        'explicacao': 'No início da narrativa, Nhô Augusto Estêvão é um homem violento, orgulhoso e desregrado que vive de impor medo e humilhar os moradores locais da região do Morro Azul.'
    })

    questoes.append({
        'id': 'q05',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Mencione quem socorre e acolhe Nhô Augusto após ele ser espancado, marcado a ferro e atirado no barranco:',
        'opcoes': {
            'a': 'O próprio coronel rival arrependido das agressões covardes cometidas por seus jagunços.',
            'b': 'Uma tropa de soldados do exército republicano em marcha pela estrada geral de Minas Gerais.',
            'c': 'Sua esposa e sua filha que voltaram de surpresa para resgatá-lo da beira do córrego.',
            'd': 'Um grupo de médicos sanitaristas que pesquisavam a malária nos brejos da região de Goiás.',
            'e': 'O casal de velhos negros humildes e caridosos Quitéria e Quim Recartão.'
        },
        'resposta': 'e',
        'explicacao': 'São Quitéria e Quim Recartão, velhos negros caridosos e miseráveis, que encontram Nhô Augusto quase morto, lavam suas feridas e cuidam de sua recuperação física e moral.'
    })

    questoes.append({
        'id': 'q06',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Assinale como se manifesta a redenção final de Nhô Augusto Matraga no arraial do Raso da Fome:',
        'opcoes': {
            'a': 'Ele enriquece na lavoura de algodão e compra as fazendas de todos os inimigos do passado.',
            'b': 'Ele sacrifica a própria vida enfrentando o bando de Joãozinho Bem-Bem para salvar uma família indefesa.',
            'c': 'Ele ingressa em um seminário católico e viaja como missionário pacífico para terras europeias.',
            'd': 'Ele aceita liderar o bando de jagunços e assume o controle violento de todo o sertão baiano.',
            'e': 'Ele foge para a capital do país disfarçado de mascate com a ajuda de Quim Recartão.'
        },
        'resposta': 'b',
        'explicacao': 'A redenção de Matraga cumpre-se quando ele coloca sua coragem a serviço do próximo, enfrentando o terrível bando de Joãozinho Bem-Bem e morrendo como um santo guerreiro em paz com Deus.'
    })

    questoes.append({
        'id': 'q07',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Indique qual narrativa de Sagarana acompanha a travessia perigosa de uma boiada pela perspectiva de um animal sábio:',
        'opcoes': {
            'a': 'Campo Geral.',
            'b': 'A Terceira Margem do Rio.',
            'c': 'O Burrinho Pedrês.',
            'd': 'Duelo.',
            'e': 'Sarapalha.'
        },
        'resposta': 'c',
        'explicacao': 'Em O Burrinho Pedrês, Guimarães Rosa constrói a narrativa centrada no velho burro Sete-de-Ouros, cuja paciência e sintonia com a natureza salvam vidas na travessia de um rio em enchente.'
    })

    questoes.append({
        'id': 'q08',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Observe a singularidade estrutural e de composição presente no romance Grande Sertão: Veredas (1956):',
        'opcoes': {
            'a': 'É dividido em trinta cantos em versos decassílabos rimados à semelhança dos poemas épicos medievais.',
            'b': 'Apresenta-se como uma peça de teatro dividida rigidamente em três atos de cunho cômico popular.',
            'c': 'Estrutura-se na forma de um diário íntimo datado dia a dia durante os meses de uma seca prolongada.',
            'd': 'Constitui um caudaloso monólogo ininterrupto de quase seiscentas páginas, sem divisão em capítulos ou partes formais.',
            'e': 'Compõe-se de uma coletânea de cartas diplomáticas trocadas entre embaixadores brasileiros em Paris.'
        },
        'resposta': 'd',
        'explicacao': 'Grande Sertão: Veredas não possui divisões em capítulos; flui como uma conversa caudalosa e contínua do narrador com seu interlocutor ao longo de centenas de páginas.'
    })

    questoes.append({
        'id': 'q09',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Identifique o narrador e protagonista de Grande Sertão: Veredas que rememora sua trajetória de vida:',
        'opcoes': {
            'a': 'Joãozinho Bem-Bem.',
            'b': 'Quim Recartão.',
            'c': 'Major Tião Medeiro.',
            'd': 'Augusto Estêvão.',
            'e': 'Riobaldo.'
        },
        'resposta': 'e',
        'explicacao': 'O livro é narrado na primeira pessoa por Riobaldo, ex-jagunço que já idoso, fazendeiro abastado, conta suas andanças e seus dilemas existenciais.'
    })

    questoes.append({
        'id': 'q10',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Identifique o ouvinte letrado para o qual o velho Riobaldo relata a sua trajetória de jagunço:',
        'opcoes': {
            'a': 'Um homem culto da cidade, chamado respeitosamente de Doutor, que permanece calado no texto.',
            'b': 'O coronel Hermógenes que se esconde na fazenda esperando o momento de atacá-lo de surpresa.',
            'c': 'O jovem Diadorim que reaparece em sonho para perdoar os erros cometidos nas guerras do passado.',
            'd': 'O padre confessor da paróquia que anota os pecados de Riobaldo para conceder a absolvição solene.',
            'e': 'Um juiz de direito encarregado de julgar os assassinatos cometidos pelos bandos de jagunços armados.'
        },
        'resposta': 'a',
        'explicacao': 'Riobaldo fala para um visitante citadino ("Doutor"), homem letrado e silencioso que personifica a inteligência do leitor urbano diante da sabedoria do sertão.'
    })

    questoes.append({
        'id': 'q11',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Determine as alcunhas de guerra pelas quais o protagonista Riobaldo era conhecido nos combates da jagunçagem:',
        'opcoes': {
            'a': 'Boca do Inferno e Gavião Real.',
            'b': 'Cão sem Plumas e Lobo Solitário.',
            'c': 'Tatarana e Urutu-Branco.',
            'd': 'Boiadeiro Bravo e Sete-de-Ouros.',
            'e': 'Severino de Maria e Mestre Carpina.'
        },
        'resposta': 'c',
        'explicacao': 'Ao longo de sua trajetória armada nos bandos sertanejos, Riobaldo recebeu os nomes de combate de Tatarana e, mais tarde, de chefe Urutu-Branco.'
    })

    questoes.append({
        'id': 'q12',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Assinale o enigma primordial que atormenta a consciência de Riobaldo durante todo o relato de suas memórias:',
        'opcoes': {
            'a': 'A dúvida sobre qual banco privado guarda as barras de ouro herdadas de sua família biológica.',
            'b': 'A incerteza sobre a data exata da proclamação da independência política do Brasil.',
            'c': 'A suspeita de que a fazenda herdada fora construída sobre terras indígenas demarcadas.',
            'd': 'A angústia sobre ter ou não selado um pacto real com o Diabo na encruzilhada das Veredas Mortas.',
            'e': 'O receio de perder o mandato de deputado estadual nas eleições provinciais da comarca.'
        },
        'resposta': 'd',
        'explicacao': 'O tormento de Riobaldo consiste em não saber se vendeu sua alma ao diabo à meia-noite nas Veredas Mortas para se tornar corajoso, ou se o demônio simplesmente não existe.'
    })

    questoes.append({
        'id': 'q13',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Indique qual vocábulo arcaico com sentido de ninharia abre a frase inaugural do romance:',
        'opcoes': {
            'a': 'Veredas.',
            'b': 'Sertão.',
            'c': 'Travessia.',
            'd': 'Silêncio.',
            'e': 'Nonada.'
        },
        'resposta': 'e',
        'explicacao': 'O livro abre-se com a palavra "Nonada" (arcaísmo que significa nada, ninharia), tranquilizando o interlocutor assustado com tiros disparados no quintal.'
    })

    questoes.append({
        'id': 'q14',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Examine o posicionamento de Riobaldo a respeito da existência do demônio formulado na frase "O diabo não há!":',
        'opcoes': {
            'a': 'Sustenta que o Mal não é uma entidade exterior mística, mas uma força que brota do próprio homem humano em sua travessia.',
            'b': 'Afirma que todas as lendas populares foram criadas pelos jesuítas portugueses durante as missões coloniais.',
            'c': 'Comprova que o personagem abandonou a crença na moralidade e passou a defender a anarquia pura nas vilas.',
            'd': 'Demonstra que a Igreja Católica ordenou a expulsão sumária de todos os camponeses que temiam almas penadas.',
            'e': 'Indica que os jagunços eram devotos convictos dos tratados filosóficos iluministas franceses de Voltaire.'
        },
        'resposta': 'a',
        'explicacao': 'Riobaldo conclui que o diabo exterior não existe; o que existe é a fraqueza, a maldade e as escolhas morais do próprio ser humano: "Existe é homem humano. Travessia".'
    })

    questoes.append({
        'id': 'q15',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Aponte o trágico segredo revelado quando o corpo de Diadorim é desnudado e lavado após a batalha final no Paredão:',
        'opcoes': {
            'a': 'Que Diadorim era um espião enviado pelo presidente da província para assassinar Riobaldo durante a noite.',
            'b': 'Que Diadorim era mulher, Maria Deodorina da Silva, que se vestira de guerreiro para vingar o pai Joca Ramiro.',
            'c': 'Que Diadorim era irmão gêmeo de Hermógenes, fato que explicava o ódio mútuo entre os dois chefes armados.',
            'd': 'Que Diadorim usava armaduras de aço trazidas da Europa para resistir aos disparos das garruchas inimigas.',
            'e': 'Que Diadorim na verdade não havia morrido, fugindo secretamente para as cidades do litoral baiano.'
        },
        'resposta': 'b',
        'explicacao': 'A revelação final e lancinante é que Diadorim era uma mulher (Maria Deodorina), disfarçada de jagunço com o objetivo de vingar o assassinato do pai, o líder Joca Ramiro.'
    })

    questoes.append({
        'id': 'q16',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Indique o admirado chefe de jagunços cujo assassinato por traidores desencadeia a guerra sangrenta da narrativa rosiana:',
        'opcoes': {
            'a': 'Seu Quim Recartão.',
            'b': 'Major Tião Medeiro.',
            'c': 'Augusto Matraga.',
            'd': 'Joca Ramiro.',
            'e': 'Joãozinho Bem-Bem.'
        },
        'resposta': 'd',
        'explicacao': 'Joca Ramiro, o grande líder respeitado pelos bandos sertanejos, é assassinado traiçoeiramente por Hermógenes e Ricardão, fato que impulsiona a guerra de vingança de Riobaldo e Diadorim.'
    })

    questoes.append({
        'id': 'q17',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Mencione os dois líderes traidores da jagunçagem combatidos pelo bando de Riobaldo e Diadorim:',
        'opcoes': {
            'a': 'Sete-de-Ouros e Quim Recartão.',
            'b': 'Augusto Estêvão e Padre Bento.',
            'c': 'Chico Bento e Vicente Ferreira.',
            'd': 'Manuelzão e Miguilim.',
            'e': 'Hermógenes e Ricardão.'
        },
        'resposta': 'e',
        'explicacao': 'Os traidores e grandes antagonistas da guerra em Grande Sertão: Veredas são Hermógenes (o mais sanguinário, suspeito de ter pacto com o diabo) e Ricardão.'
    })

    questoes.append({
        'id': 'q18',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Identifique o temível ermo de areias causticantes e deserto mineral que opera como prova iniciática para os jagunços:',
        'opcoes': {
            'a': 'O Liso do Sussuarão.',
            'b': 'O Raso da Catarina.',
            'c': 'A Serra da Costela.',
            'd': 'O Vale do Rio Doce.',
            'e': 'O Morro do Salgueiro.'
        },
        'resposta': 'a',
        'explicacao': 'O Liso do Sussuarão é o deserto árido e intransponível dos Gerais que desafia as tropas de jagunços, funcionando no plano simbólico como prova máxima de coragem e travessia iniciática.'
    })

    questoes.append({
        'id': 'q19',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Assinale a premissa narrativa do famoso conto "A Terceira Margem do Rio", presente em Primeiras Estórias (1962):',
        'opcoes': {
            'a': 'Um fazendeiro que viaja de barco para a Europa em busca de médicos que curem a cegueira de sua mãe.',
            'b': 'Um pai pacato que manda fazer uma pequena canoa e passa a viver remando no meio do rio sem nunca atracar.',
            'c': 'Dois irmãos que disputam a posse de uma ilha fértil no Rio São Francisco construindo fortalezas de pedra.',
            'd': 'Um canoeiro contrabandista que foge da guarda fiscal transportando cargas clandestinas de aguardente.',
            'e': 'Um jovem que se afoga tentando salvar o gado durante a enchente repentina de uma represa hidrelétrica.'
        },
        'resposta': 'b',
        'explicacao': 'O conto narra a história do pai que manda construir uma canoa de vinhático e se isola no meio das águas do grande rio, recusando-se a desembarcar na margem de cá ou na de lá.'
    })

    questoes.append({
        'id': 'q20',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Aponte a reação final do filho narrador em "A Terceira Margem do Rio" ao ver a figura fantasmagórica do pai aproximar-se:',
        'opcoes': {
            'a': 'Ele pula alegremente nas águas e abraça o pai, assumindo o controle do remo com firmeza e destreza.',
            'b': 'Ele dispara um tiro de espingarda para o ar, ordenando que o pai retorne imediatamente ao meio do rio.',
            'c': 'Ele é tomado de pavor mortal perante a visão espectral do pai e foge em disparada, condenando-se ao remorso.',
            'd': 'Ele chama a polícia da cidade para interditar o pai e conduzi-lo forçadamente ao asilo municipal de idosos.',
            'e': 'Ele comemora com os vizinhos e organiza uma festa religiosa na capela para agradecer o resgate do ancião.'
        },
        'resposta': 'c',
        'explicacao': 'Quando o pai atende ao seu chamado e vem em sua direção, o filho contempla aquele vulto quase sobrenatural, entra em pânico e foge apavorado, carregando a culpa de sua fraqueza para o resto da vida.'
    })

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================

    questoes.append({
        'id': 'q21',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Diferencie a abordagem do sertão na ficção de Guimarães Rosa da abordagem promovida pelo romance regionalista de 30:',
        'opcoes': {
            'a': 'Enquanto o Romance de 30 focava na denúncia das carências materiais e agrárias, Rosa transfigurou o sertão em labirinto mítico e metafísico.',
            'b': 'O Romance de 30 valorizava lendas mitológicas da Grécia clássica, enquanto Rosa reduziu seus textos a dados censitários estatísticos.',
            'c': 'A ficção de 30 empregava exclusivamente a linguagem em versos alexandrinos, ao passo que Rosa introduziu o romance policial urbano.',
            'd': 'O Romance de 30 negava a existência da miséria rural, enquanto Rosa concentrou suas narrativas no desespero dos retirantes da seca.',
            'e': 'Ambas as vertentes rejeitavam a literatura, dedicando-se à redação de manifestos sindicais partidários para o governo varguista.'
        },
        'resposta': 'a',
        'explicacao': 'O Romance de 30 (Graciliano, Rachel) adotava o realismo documental focado nas fraturas sociais e na seca; Guimarães Rosa, sem negar o espaço real, eleva o sertão a cifra da alma e do mistério cósmico universal.'
    })

    questoes.append({
        'id': 'q22',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Examine o mecanismo linguístico pelo qual Guimarães Rosa cunhou vocábulos como circuntriste, desmedo e enxadachim:',
        'opcoes': {
            'a': 'Trata-se de erros ortográficos involuntários provocados pela falta de revisão tipográfica das editoras da época.',
            'b': 'São neologismos expressivos criados por amálgama, prefixação inusitada e cruzamento semântico para expressar nuanças precisas da alma.',
            'c': 'Constituem estrangeirismos importados do inglês britânico sem nenhuma adaptação fonética ao português do Brasil.',
            'd': 'Representam termos obrigatórios retirados dos decretos ortográficos imperiais emitidos no Segundo Reinado.',
            'e': 'Correspondem a gírias criminosas das prisões cariocas decodificadas pelo autor em suas viagens consulares.'
        },
        'resposta': 'b',
        'explicacao': 'A alquimia verbal rosiana produz neologismos ricos por hibridismo, aglutinação e afixação audaz, renovando a capacidade expressiva do idioma para nomear estados emotivos singulares.'
    })

    questoes.append({
        'id': 'q23',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise a presença de arcaísmos e construções sintáticas de matriz latina no estilo de Guimarães Rosa:',
        'opcoes': {
            'a': 'Demonstram a subserviência cega do escritor aos manuais de gramática do Santo Ofício da Inquisição espanhola.',
            'b': 'Servem para confundir os leitores menos instruídos e impedir a circulação de seus livros fora do meio universitário.',
            'c': 'Permitem criar uma atmosfera épica e intemporal, onde a flexibilidade latina e o arcaísmo conferem nobreza poética à fala sertaneja.',
            'd': 'Evidenciam o desinteresse do escritor pelo idioma moderno e sua recusa em aceitar a evolução natural da língua falada.',
            'e': 'Funcionam como meros exercícios de exibicionismo filológico sem conexão com as emoções dos personagens narrados.'
        },
        'resposta': 'c',
        'explicacao': 'A incorporação do português arcaico e da sintaxe latina confere à prosa rosiana densidade lendária e dignidade clássica, retirando o sertanejo do exotismo folclórico e elevando-o à condição de herói épico.'
    })

    questoes.append({
        'id': 'q24',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Avalie como a prosa rosiana trata a oralidade dos moradores do interior brasileiro:',
        'opcoes': {
            'a': 'Reproduz a fala interiorana com grafismos pejorativos e caricatos idênticos aos dos folhetins cômicos do século dezenove.',
            'b': 'Substitui todas as frases do povo simples por traduções literais em francês clássico do século dezessete.',
            'c': 'Elimina qualquer traço da cultura oral popular para padronizar os diálogos no registro técnico da engenharia civil.',
            'd': 'Recria poeticamente o ritmo, a sabedoria proverbial e a síntese do falar rústico, fundindo-os com alta densidade filosófica.',
            'e': 'Censura as expressões populares sob a alegação de que a literatura nacional deve ser exclusivamente normativa e culta.'
        },
        'resposta': 'd',
        'explicacao': 'Rosa reinventa a oralidade sertaneja: ele não a copia servilmente com erros de ortografia caricatos, mas extrai dela a música secreta, as metáforas intuitivas e a filosofia profunda do homem comum.'
    })

    questoes.append({
        'id': 'q25',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Identifique a dimensão ritmo-melódica da prosa em Grande Sertão: Veredas e o efeito que ela causa na leitura:',
        'opcoes': {
            'a': 'A prosa é monótona e uniforme, exigindo leituras silenciosas e rápidas para não adormecer os estudantes.',
            'b': 'O texto foi concebido para ser lido em código morse telegráfico por operadores de rádio das ferrovias mineiras.',
            'c': 'O romance possui estrutura de ópera italiana com partituras de piano anexadas no final de cada exemplar impresso.',
            'd': 'A linguagem é estruturada com versos brancos camuflados que anulam a compreensão dos acontecimentos narrados.',
            'e': 'A narrativa é construída com cadências sonoras, assonâncias e aliterações que solicitam uma leitura em voz alta quase sensorial.'
        },
        'resposta': 'e',
        'explicacao': 'A prosa de Guimarães Rosa possui respiração musical própria, povoada por aliterações, rimas internas e cadências métricas disfarçadas, demandando a audição atenta do fluxo verbal.'
    })

    questoes.append({
        'id': 'q26',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Considere a disciplina ascética imposta a Nhô Augusto em sua convalescença ("Reze e trabalhe..."). Esse preceito simboliza:',
        'opcoes': {
            'a': 'A desistência definitiva de qualquer ação corajosa em favor de uma vida de mendicância permanente nas estradas de terra.',
            'b': 'O aprendizado da paciência e a purificação das culpas passadas por meio do esforço humilde até a chegada do momento oportuno.',
            'c': 'A obrigação feudal de recolher impostos para os coronéis latifundiários da comarca do Morro Azul.',
            'd': 'A obediência servil aos capatazes que haviam desferido o atentado violento no início da história.',
            'e': 'A tentativa do protagonista de fingir-se de louco para enganar os credores de sua propriedade falida.'
        },
        'resposta': 'b',
        'explicacao': 'O "reze e trabalhe" funciona como purgação do orgulho destrutivo de Nhô Augusto. É a espera paciente e ativa que o capacita espiritualmente a reconhecer e cumprir sua "hora e vez".'
    })

    questoes.append({
        'id': 'q27',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Explique por que a intervenção de Nhô Augusto contra Joãozinho Bem-Bem no Raso da Fome é interpretada como redenção:',
        'opcoes': {
            'a': 'Porque ele utilizou armas de fogo proibidas pelo governo imperial brasileiro para obter fama na imprensa.',
            'b': 'Porque ele desviou os tesouros do bando de jagunços e os doou integralmente para a paróquia do bispo diocesano.',
            'c': 'Porque sua antiga fúria agressiva foi transmutada em coragem generosa e desinteressada para defender vidas indefesas.',
            'd': 'Porque ele provou aos familiares que o mandonismo dos coronéis é a única autoridade legítima no território sertanejo.',
            'e': 'Porque ele sobreviveu sem nenhum arranhão e assumiu o comando de todos os capangas do bando rival.'
        },
        'resposta': 'c',
        'explicacao': 'Matraga não reprime sua têmpera valente, mas canaliza essa mesma força antes perversa para a caridade suprema de proteger pessoas ameaçadas de morte, resgatando sua dignidade perante Deus.'
    })

    questoes.append({
        'id': 'q28',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Assinale a função do interlocutor urbano ("Doutor") dentro da estratégia narrativa de Grande Sertão: Veredas:',
        'opcoes': {
            'a': 'O interlocutor corrige os erros de sintaxe cometidos por Riobaldo após cada frase pronunciada.',
            'b': 'A figura representa a autoridade policial que registra a confissão do preso para fins de julgamento penal.',
            'c': 'O ouvinte atua como médico particular encarregado de receitar remédios para aliviar as dores do fazendeiro idoso.',
            'd': 'A presença silenciosa funciona como espelho do próprio leitor letrado que é provocado a decifrar os enigmas existenciais expostos.',
            'e': 'O interlocutor planeja roubar o manuscrito para vendê-lo clandestinamente a uma universidade estrangeira.'
        },
        'resposta': 'd',
        'explicacao': 'O "Doutor" silencioso convoca o leitor a ocupar o lugar da escuta atenta, confrontando seus conceitos prévios racionais com as verdades viscerais e complexas desfiadas por Riobaldo.'
    })

    questoes.append({
        'id': 'q29',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Observe a ambiguidade da cena da encruzilhada nas Veredas Mortas quando Riobaldo busca invocar o Diabo:',
        'opcoes': {
            'a': 'O demônio aparece em chamas amarelas e assina um documento formal com sangue de galinha preta.',
            'b': 'Um trovão destrói a árvore do cruzamento de estradas e enterra os tesouros mágicos da comarca.',
            'c': 'O padre da vila surge com um crucifixo dourado e espanta as forças das trevas com água benta paroquial.',
            'd': 'Os jagunços rivais atacam de surpresa e impedem que Riobaldo pronuncie as palavras mágicas de invocação.',
            'e': 'Não há aparição monstruosa nem resposta audível; o silêncio da noite transfere o pacto para a dúvida interior de Riobaldo.'
        },
        'resposta': 'e',
        'explicacao': 'A genialidade da cena reside no silêncio da encruzilhada. O demônio não aparece nem responde; o mistério permanece aberto, transformando o pacto numa questão ética de autossugestão e coragem moral.'
    })

    questoes.append({
        'id': 'q30',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise o conflito interior vivido por Riobaldo diante de sua paixão amorosa por Diadorim durante as campanhas armadas:',
        'opcoes': {
            'a': 'O protagonista sentia profundo tormento moral por acreditar que desejava outro guerreiro homem, temendo a perdição de sua alma.',
            'b': 'Riobaldo não demonstrava afeição especial, considerando Diadorim apenas um soldado inexperiente e fraco para o tiro.',
            'c': 'O guerreiro desprezava a amizade do jovem por saber desde o primeiro dia que ele descendia de fazendeiros paulistas.',
            'd': 'O narrador temia que Diadorim roubasse seu cavalo de montaria e fugisse com as munições da tropa.',
            'e': 'O combatente sentia ciúmes das homenagens que o governo federal concedia a Diadorim nas paradas cívicas.'
        },
        'resposta': 'a',
        'explicacao': 'Riobaldo crê que Diadorim é homem (Reinaldo) e vive em tortura interior, julgando seu amor como uma atração proibida e demoníaca, sem desconfiar da verdadeira identidade feminina de sua paixão.'
    })

    questoes.append({
        'id': 'q31',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Indique o sentido trágico da cena em que o cadáver de Diadorim é lavado no Paredão de Minas:',
        'opcoes': {
            'a': 'Comprova que Diadorim pretendia assassinar Riobaldo logo após a derrota de Hermógenes.',
            'b': 'Mostra que o líder Joca Ramiro não havia sido assassinado e retornava triunfante à frente de seu exército.',
            'c': 'Desvela que a possibilidade do amor pleno e terreno foi revelada tarde demais, quando a amada já era um corpo sem vida.',
            'd': 'Revela que os inimigos haviam escondido as joias da coroa imperial nos bolsos do fardamento do guerreiro.',
            'e': 'Confirma que Diadorim pertencia a uma irmandade religiosa que proibia o contato humano com as armas.'
        },
        'resposta': 'c',
        'explicacao': 'A tragédia máxima de Riobaldo reside no fato de que somente na morte descobre que Diadorim era a mulher que ele sempre amou. A verdade liberta sua culpa moral, mas o condena à saudade eterna.'
    })

    questoes.append({
        'id': 'q32',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Interprete a sentença existencial de Riobaldo "Viver é muito perigoso":',
        'opcoes': {
            'a': 'Reflete uma advertência médica sobre os perigos do contágio da gripe espanhola nas cidades portuárias.',
            'b': 'Traduz a desconfiança de que o governo republicano instalou espiões em todas as vilas do interior do país.',
            'c': 'Indica que todos os cidadãos rurais deveriam portar armas de fogo automáticas para trafegar nas estradas.',
            'd': 'Significa que a existência não oferece certezas prévias e exige coragem perante a instabilidade e as escolhas morais constantes.',
            'e': 'Mostra que o autor condenava as viagens a cavalo durante as temporadas de chuvas nos vales de Minas.'
        },
        'resposta': 'd',
        'explicacao': '"Viver é muito perigoso" é a síntese da visão existencial de Rosa: viver é um risco contínuo porque a alma humana é aberta, inacabada e confrontada a todo instante com o desconhecido.'
    })

    questoes.append({
        'id': 'q33',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Compreenda a metáfora da "terceira margem" no conto paradigmático de Primeiras Estórias:',
        'opcoes': {
            'a': 'Designa uma obra de engenharia de aterro construída pelo Ministério da Viação no Rio São Francisco.',
            'b': 'Refere-se ao porto de desembarque de cargas estrangeiras localizado na divisa entre Minas e Bahia.',
            'c': 'Representa um canal de irrigação agrícola criado por fazendeiros para combater a estiagem nos cafezais.',
            'd': 'Constitui o nome fictício de um cemitério municipal construído nas várzeas inundáveis de uma capital.',
            'e': 'Evoca um espaço metafísico de suspensão dos laços sociais ordinários, situando-se além da vida burguesa e da morte biológica.'
        },
        'resposta': 'e',
        'explicacao': 'A terceira margem não existe na geografia física; é o território simbólico da recusa ao automatismo da vida comum (margem de cá) e ao nada definitivo da morte (margem de lá), habitando a contemplação pura do rio.'
    })

    questoes.append({
        'id': 'q34',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Aponte o que a fuga apavorada do filho em "A Terceira Margem do Rio" expõe sobre a fragilidade humana:',
        'opcoes': {
            'a': 'Expõe a covardia do ser comum perante a vertigem da transcendência absoluta e a incapacidade de abandonar o conforto seguro da margem.',
            'b': 'Mostra que o rapaz desconfiava de que a canoa estava infestada de serpentes venenosas vindas do mangue.',
            'c': 'Evidencia o desprezo da juventude moderna em relação aos conhecimentos técnicos da marinha fluvial mercante.',
            'd': 'Comprova que os filhos de lavradores eram proibidos por lei de conduzir embarcações de madeira no interior.',
            'e': 'Indica que o rapaz preferiu retornar para casa para não perder o horário de seu casamento na igreja matriz.'
        },
        'resposta': 'a',
        'explicacao': 'O filho oferece-se para render o pai, mas diante da visão daquele ser que assumiu a transcendência nua, o medo da renúncia radical faz o narrador fugir, revelando o limite humano perante o mistério sagrado.'
    })

    questoes.append({
        'id': 'q35',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Examine como as noções de Bem e Mal são articuladas na filosofia do sertão de Guimarães Rosa:',
        'opcoes': {
            'a': 'São tratadas como entidades estanques e maniqueístas, onde os personagens são anjos perfeitos ou demônios incorrigíveis.',
            'b': 'Apresentam-se entrelaçadas de forma dinâmica no interior de cada indivíduo, desafiando julgamentos morais simplistas e maniqueístas.',
            'c': 'São subordinadas aos decretos do código penal militar imposto durante a Guerra de Canudos no sertão baiano.',
            'd': 'Inspiram-se nos tratados medievais inquisitoriais que condenavam todos os poetas ao fogo das fogueiras santas.',
            'e': 'Consideram-se convenções sociais inúteis que devem ser suprimidas para que os fortes escravizem os desamparados.'
        },
        'resposta': 'b',
        'explicacao': 'Em Rosa não há maniqueísmo fácil: o Bem e o Mal coexistem nas mesmas almas (como em Matraga e Riobaldo); cada homem é um campo de batalha ético em permanente metamorfose.'
    })

    questoes.append({
        'id': 'q36',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'No conto "O Burrinho Pedrês", avalie a lição de sabedoria oferecida pela conduta do animal Sete-de-Ouros:',
        'opcoes': {
            'a': 'O animal utilizou sua força física para atropelar os vaqueiros rivais e fugir para a mata fechada.',
            'b': 'O burro compreendia os diálogos dos fazendeiros e respondeu com grunhidos cadenciados aos comandos de voz.',
            'c': 'O burrinho ignorou a correnteza e afundou calmamente no leito do rio esperando que as águas baixassem.',
            'd': 'A calma paciente, a ausência de soberba e a escuta intuitiva das forças da natureza triunfam onde a arrogância humana se afoga.',
            'e': 'O animal foi adestrado por cavaleiros circenses europeus para nadar em rios caudalosos durante o inverno.'
        },
        'resposta': 'd',
        'explicacao': 'Sete-de-Ouros é o exemplo da sabedoria passiva: enquanto os vaqueiros valentes e arrogantes lutam contra as águas e morrem afogados, a paciência serena do velho burrinho salva quem confia em seu lombo.'
    })

    questoes.append({
        'id': 'q37',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Assinale a relação entre a geografia real de Minas e Goiás e a cartografia mítica desenhada em Grande Sertão: Veredas:',
        'opcoes': {
            'a': 'Guimarães Rosa alterou todos os pontos cardeais para impedir que o exército brasileiro localizasse as veredas do sertão.',
            'b': 'A cartografia rosiana restringiu-se à orla marítima de Salvador e aos bairros aristocráticos do Rio de Janeiro.',
            'c': 'O livro não cita rios nem serras existentes, descrevendo exclusivamente paisagens imaginárias lunares e marcianas.',
            'd': 'A obra copiou mapas militares franceses das guerras napoleônicas aplicando nomes em língua tupi aos vales do Urucuia.',
            'e': 'A geografia serve de base real meticulosamente pesquisada sobre a qual o autor edifica um território de provação mítica e transcendente.'
        },
        'resposta': 'e',
        'explicacao': 'Rosa conhecia profundamente o sertão de Minas (o Rio São Francisco, o Urucuia, os Gerais), mas sobre essa base empírica exata ele projeta uma geografia mítica, transformando o mapa em espaço da alma.'
    })

    questoes.append({
        'id': 'q38',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Correlacione o pensamento de Guimarães Rosa sobre as pessoas "ainda não terminadas" com a filosofia existencialista moderna:',
        'opcoes': {
            'a': 'Ambos defendem que o ser humano não possui uma essência imutável prévia, construindo seu destino em constante devir e transformação.',
            'b': 'A filosofia existencialista afirma que os seres humanos nascem com seus destinos rigidamente pré-fixados pelos astros celestes.',
            'c': 'O pensamento de Rosa prescreve que somente os médicos cirurgiões possuem o direito de opinar sobre a moral humana.',
            'd': 'Os filósofos existencialistas franceses defendiam que a vida rural impede qualquer manifestação de liberdade individual.',
            'e': 'O autor mineiro sustentava que o homem atinge a perfeição moral e ética definitiva aos dezoito anos de idade.'
        },
        'resposta': 'a',
        'explicacao': 'A ideia de que as pessoas não estão terminadas e vão sempre mudando dialoga com o existencialismo: o homem é liberdade em aberto, responsável por fazer-se a cada escolha ao longo da travessia.'
    })

    questoes.append({
        'id': 'q39',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Identifique elementos da espiritualidade oriental (como o taoismo) presentes na poética de contos como "A Terceira Margem do Rio":',
        'opcoes': {
            'a': 'O uso obrigatório de roupas de seda amarela pelos barqueiros e a prática de artes marciais nas margens do córrego.',
            'b': 'A valorização do silêncio, o princípio do não-agir harmonioso com o fluxo natural e a contemplação serena do curso d\'água.',
            'c': 'A construção de pagodes chineses de madeira nos arraiais de vaqueiros do sertão de Minas Gerais.',
            'd': 'O abandono da língua portuguesa para rezar mantras sânscritos durante as batalhas entre jagunços armados.',
            'e': 'A recusa em utilizar barcos de madeira em favor de jangadas feitas com bambus importados do oriente.'
        },
        'resposta': 'b',
        'explicacao': 'A atitude do pai na canoa — sem discursos, sem conflito com o rio, fluindo no meio das águas — espelha o conceito taoista de wu wei (não-agir, sintonia contemplativa com o ritmo sagrado do universo).'
    })

    questoes.append({
        'id': 'q40',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Determine por que a obra de Guimarães Rosa supera o etnocentrismo urbano em relação às populações rústicas do sertão:',
        'opcoes': {
            'a': 'Porque obriga todos os citadinos a abandonarem seus empregos para viver em choupanas isoladas na caatinga.',
            'b': 'Porque acusa os letrados de serem culpados por todas as epidemias tropicais que assolaram o país.',
            'c': 'Porque demonstra que o universo sertanejo abriga uma sofisticada dignidade metafísica, filosófica e ética, desmontando a pecha de ignorância ou barbárie.',
            'd': 'Porque nega o valor da ciência moderna e propõe o fechamento de todas as faculdades de medicina do território nacional.',
            'e': 'Porque estabelece que os jagunços eram superiores aos generais do exército nas estratégias de artilharia naval pesada.'
        },
        'resposta': 'c',
        'explicacao': 'Rosa desmonta o preconceito colonial/litorâneo de que o sertão é terra de atraso ou barbárie simplória: ele revela que o sertanejo pensa o cosmos, questiona o mal e formula uma alta sabedoria de vida.'
    })

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em Etapa 1 e Etapa 2
    # =========================================================================

    questoes.append({
        'id': 'q41',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Em Grande Sertão: Veredas, Riobaldo declara: "O sertão está em toda a parte. O sertão não tem janelas nem portas". Analise a desterritorialização do sertão nessa passagem:',
        'opcoes': {
            'a': 'O sertão deixa de ser uma demarcação geográfica fixa para converter-se em condição existencial universal do ser humano confrontado com o infinito e o perigo.',
            'b': 'A frase constitui um erro arquitetônico dos construtores rurais que esqueciam de colocar esquadrias nas casas de alvenaria.',
            'c': 'O autor propunha a derrubada de cercas territoriais para unificar os estados de Minas Gerais e Bahia em uma única capitania.',
            'd': 'O texto afirma que a vegetação de caatinga e cerrado cobrirá todas as cidades litorâneas nos séculos seguintes.',
            'e': 'A declaração visa assustar o interlocutor estrangeiro para que ele não compre fazendas de gado na bacia do Urucuia.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Compreender a operação filosófica de desterritorialização em Guimarães Rosa. O sertão não se limita às coordenadas da geografia física de Minas ou da Bahia; ele é o espaço sem cercas onde o homem experimenta sua solidão primordial.
- **Etapa 2:** Conectar a ausência de limites ao plano existencial. Dizer que "o sertão não tem janelas nem portas" significa que o mistério da vida não oferece anteparos protetores; qualquer indivíduo, em qualquer ponto do planeta, quando acossado pelo destino e pela dúvida, habita o sertão. A alternativa correta é a letra A.''',
        'etapa1': 'Compreender a operação filosófica de desterritorialização em Guimarães Rosa. O sertão não se limita às coordenadas da geografia física de Minas ou da Bahia; ele é o espaço sem cercas onde o homem experimenta sua solidão primordial.',
        'etapa2': 'Conectar a ausência de limites ao plano existencial. Dizer que "o sertão não tem janelas nem portas" significa que o mistério da vida não oferece anteparos protetores; qualquer indivíduo, em qualquer ponto do planeta, quando acossado pelo destino e pela dúvida, habita o sertão. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q42',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Avalie a função estética e semântica da palavra inaugural "Nonada" na abertura da epopeia de Grande Sertão: Veredas:',
        'opcoes': {
            'a': 'Indica que o manuscrito original fora extraviado pelo correio imperial e reconstituído por copistas.',
            'b': 'Desloca o foco do barulho dos tiros externos para inaugurar o mergulho interior na alma do narrador, relativizando o peso dos fatos materiais perante a memória.',
            'c': 'Expressa a recusa de Riobaldo em pronunciar qualquer informação sobre a morte de Hermógenes.',
            'd': 'Comprova que o livro foi planejado como um romance policial cômico sobre disparos acidentais em galinheiros.',
            'e': 'Constitui uma palavra mágica proferida para invocar o demônio na encruzilhada das estradas de ferro.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Analisar o significado de "Nonada". Contração de "não é nada", o termo minimiza os estrondos de tiros que o "Doutor" ouviu no quintal, declarando-os corriqueiros e sem importância bélica.
- **Etapa 2:** Extrair a virada de perspectiva narrativa. Ao qualificar o estampido como insignificante ("nonada"), o narrador anuncia que o drama real do romance não será a guerra física dos jagunços, mas a batalha oculta da consciência, das paixões e das dúvidas morais. A alternativa correta é a letra B.''',
        'etapa1': 'Analisar o significado de "Nonada". Contração de "não é nada", o termo minimiza os estrondos de tiros que o "Doutor" ouviu no quintal, declarando-os corriqueiros e sem importância bélica.',
        'etapa2': 'Extrair a virada de perspectiva narrativa. Ao qualificar o estampido como insignificante ("nonada"), o narrador anuncia que o drama real do romance não será a guerra física dos jagunços, mas a batalha oculta da consciência, das paixões e das dúvidas morais. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q43',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Examine o paradoxo do pacto faustiano de Riobaldo nas Veredas Mortas, confrontando o silêncio da noite com a ascensão do guerreiro:',
        'opcoes': {
            'a': 'O silêncio comprova que o pacto foi nulo de pleno direito segundo os códigos jurídicos do tribunal eclesiástico.',
            'b': 'A ausência do diabo revela que o protagonista enlouqueceu devido ao uso de medicamentos manipulados com raízes do mato.',
            'c': 'O silêncio do demônio devolve a Riobaldo a responsabilidade por sua coragem moral, tornando o pacto uma aposta psicológica e ética de livre-arbítrio.',
            'd': 'O pacto foi cancelado porque os jagunços traidores assinaram um acordo de paz com o governador do estado.',
            'e': 'A encruzilhada não existia fisicamente, sendo fruto de uma miragem provocada pelo calor nas veredas.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Examinar a cena da meia-noite nas Veredas Mortas. Riobaldo chama o demônio por vários de seus nomes populares, desafia o além, mas nenhuma resposta sobrenatural ocorre; a noite segue silenciosa com o vento e os sapos.
- **Etapa 2:** Analisar a consequência existencial. Sem confirmação exterior, a força e a audácia que Riobaldo passa a demonstrar como Urutu-Branco provêm de sua própria determinação interior. O pacto é a coragem assumida por quem crê ter cruzado uma fronteira definitiva. A alternativa correta é a letra C.''',
        'etapa1': 'Examinar a cena da meia-noite nas Veredas Mortas. Riobaldo chama o demônio por vários de seus nomes populares, desafia o além, mas nenhuma resposta sobrenatural ocorre; a noite segue silenciosa com o vento e os sapos.',
        'etapa2': 'Analisar a consequência existencial. Sem confirmação exterior, a força e a audácia que Riobaldo passa a demonstrar como Urutu-Branco provêm de sua própria determinação interior. O pacto é a coragem assumida por quem crê ter cruzado uma fronteira definitiva. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q44',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise a dimensão sagrada e amorosa que Diadorim assume no itinerário interior de Riobaldo ao longo da narrativa rosiana:',
        'opcoes': {
            'a': 'Diadorim representa um obstáculo político que atrasou a posse de terras produtivas pelo clã familiar de Riobaldo.',
            'b': 'A afeição entre os dois era estritamente utilitária, voltada para a divisão do soldo pago pelos coronéis da bacia do São Francisco.',
            'c': 'Diadorim personifica a fraqueza militar que quase causou a aniquilação completa das forças leais a Joca Ramiro.',
            'd': 'Diadorim transcende o plano erótico comum para se constituir em luz espiritual, ideal de beleza inalcançável e cifra do mistério da vida.',
            'e': 'O relacionamento entre ambos consistiu em uma farsa montada para enganar os soldados do governo federal nas estradas.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Investigar a construção poética da figura de Diadorim. Seus olhos verdes ("nevoeiro no mar", "luz de vereda"), sua altivez incorruptível e seu silêncio enigmático encantam Riobaldo desde o encontro menino na canoa do São Francisco.
- **Etapa 2:** Interpretar a função mística do amor rosiano. Para além do desejo corporal reprimido, Diadorim é o polo da pureza e da transcendência divina que mantém Riobaldo ancorado na humanidade em meio à barbárie sanguinária da guerra. A alternativa correta é a letra D.''',
        'etapa1': 'Investigar a construção poética da figura de Diadorim. Seus olhos verdes ("nevoeiro no mar", "luz de vereda"), sua altivez incorruptível e seu silêncio enigmático encantam Riobaldo desde o encontro menino na canoa do São Francisco.',
        'etapa2': 'Interpretar a função mística do amor rosiano. Para além do desejo corporal reprimido, Diadorim é o polo da pureza e da transcendência divina que mantém Riobaldo ancorado na humanidade em meio à barbárie sanguinária da guerra. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q45',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'No desfecho de "A Hora e Vez de Augusto Matraga", examine como a violência é transfigurada pelo protagonista no confronto final:',
        'opcoes': {
            'a': 'A violência torna-se uma vingança mesquinha com o propósito exclusivo de recuperar os gados perdidos na fazenda do Morro Azul.',
            'b': 'A luta física com Joãozinho Bem-Bem é realizada para impressionar as autoridades judiciárias e obter a anistia penal da comarca.',
            'c': 'O tiroteio foi fruto de um mal-entendido sobre o preço das passagens de balsa no arraial do Raso da Fome.',
            'd': 'O herói utilizou o massacre para consolidar seu nome como o mais impiedoso criminoso armado de todo o estado mineiro.',
            'e': 'A violência do embate é despojada de ódio particular e convertida em instrumento heroico de sacrifício ético em favor da justiça e dos fracos.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Analisar a motivação de Matraga ao enfrentar Joãozinho Bem-Bem. Nhô Augusto admirava o chefe guerreiro e com ele havia confraternizado; não há rancor pessoal nem vaidade em seu gesto.
- **Etapa 2:** Compreender a santificação pela misericórdia ativa. Ao ver a família indefesa e o choro da criança, Nhô Augusto sabe que sua "vez" chegou: usar sua temível capacidade de combate como escudo para os inocentes, selando sua redenção sacrificial com a própria morte. A alternativa correta é a letra E.''',
        'etapa1': 'Analisar a motivação de Matraga ao enfrentar Joãozinho Bem-Bem. Nhô Augusto admirava o chefe guerreiro e com ele havia confraternizado; não há rancor pessoal nem vaidade em seu gesto.',
        'etapa2': 'Compreender a santificação pela misericórdia ativa. Ao ver a família indefesa e o choro da criança, Nhô Augusto sabe que sua "vez" chegou: usar sua temível capacidade de combate como escudo para os inocentes, selando sua redenção sacrificial com a própria morte. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q46',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise a simbologia do elemento das águas e do rio caudaloso no conto "A Terceira Margem do Rio":',
        'opcoes': {
            'a': 'O rio representa o progresso industrial elétrico que impulsionou a construção de barragens no planalto central.',
            'b': 'As águas funcionam como alegoria heraclitiana do fluxo incessante do tempo, da eternidade inalcançável e da permanência do mistério cósmico.',
            'c': 'O rio simboliza as barreiras aduaneiras que encareciam os transportes marítimos entre a corte e as províncias do interior.',
            'd': 'As correntes fluviais são retratadas como pragas biológicas que destruíam os cafezais da zona da mata mineira.',
            'e': 'O curso d\'água retrata a facilidade com que as classes abastadas viajavam de navio a vapor para os portos europeus.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Examinar a presença do rio no conto. O rio não cessa de crescer e minguar; ele flui de janeiro a janeiro, indiferente às rotinas dos homens das margens.
- **Etapa 2:** Relacionar a correnteza à reflexão filosófica. Na esteira de Heráclito, o rio rosiano é o tempo infinito e insondável; ao viver dentro dele sem aportar nas margens, o pai integra-se à substância eterna do mistério profundo da existência. A alternativa correta é a letra B.''',
        'etapa1': 'Examinar a presença do rio no conto. O rio não cessa de crescer e minguar; ele flui de janeiro a janeiro, indiferente às rotinas dos homens das margens.',
        'etapa2': 'Relacionar a correnteza à reflexão filosófica. Na esteira de Heráclito, o rio rosiano é o tempo infinito e insondável; ao viver dentro dele sem aportar nas margens, o pai integra-se à substância eterna do mistério profundo da existência. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q47',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Examine o processo de enriquecimento léxico e conceitual promovido por Guimarães Rosa ao cunhar neologismos na literatura brasileira:',
        'opcoes': {
            'a': 'Ele imitava jargões burocráticos judiciais para dar aparência de solenidade processual às falas dos vaqueiros.',
            'b': 'Ele criava palavras sem critérios linguísticos apenas para alcançar o tamanho exato das páginas exigido pelas gráficas.',
            'c': 'Ele operava uma verdadeira refundação poética do idioma, onde o neologismo condensa estados interiores que as palavras desgastadas não captavam.',
            'd': 'Ele traduzia fórmulas matemáticas da física quântica adaptando-as às cantigas de roda das crianças do cerrado.',
            'e': 'Ele buscava banir o vocabulário vernacular herdado de Portugal em favor do esperanto universal nas escolas rurais.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Investigar a filologia criativa de Guimarães Rosa. Rosa afirmava que as palavras do uso cotidiano se tornam moedas gastas pelo atrito mecânico da comunicação rotineira.
- **Etapa 2:** Analisar a função dos neologismos. Ao forjar termos como "desmedo", "embotafogo" ou "circuntriste", o autor cria lentes semânticas inéditas capazes de exprimir com exatidão cirúrgica as contradições da alma humana. A alternativa correta é a letra C.''',
        'etapa1': 'Investigar a filologia criativa de Guimarães Rosa. Rosa afirmava que as palavras do uso cotidiano se tornam moedas gastas pelo atrito mecânico da comunicação rotineira.',
        'etapa2': 'Analisar a função dos neologismos. Ao forjar termos como "desmedo", "embotafogo" ou "circuntriste", o autor cria lentes semânticas inéditas capazes de exprimir com exatidão cirúrgica as contradições da alma humana. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q48',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Avalie o valor alegórico da travessia do Liso do Sussuarão em Grande Sertão: Veredas:',
        'opcoes': {
            'a': 'Representa um desfile comemorativo organizado pelas tropas republicanas após a assinatura do armistício de paz.',
            'b': 'Simboliza uma expedição científica de coleta de espécimes botânicos financiada pelo museu imperial de ciências.',
            'c': 'Constitui uma rota de fuga clandestina empregada exclusivamente por criminosos foragidos das cadeias da capital.',
            'd': 'Opera como metáfora da provação moral iniciática, onde atravessar o deserto escaldante exige a vitória sobre o pavor e a transcendência dos próprios limites.',
            'e': 'Indica que os vaqueiros foram enganados por guias desonestos que os abandonaram no meio do areal sem água potável.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Compreender a geografia do Liso do Sussuarão. É uma vasta extensão de areia sem água nem pasto, onde as tropas comuns pereciam de sede e desorientação.
- **Etapa 2:** Relacionar o espaço ao rito de passagem heroico. Sob a liderança destemida de Urutu-Branco, atravessar o Sussuarão converte-se no teste supremo de fé e disciplina militar, separando o homem covarde do líder capaz de vencer a morte. A alternativa correta é a letra D.''',
        'etapa1': 'Compreender a geografia do Liso do Sussuarão. É uma vasta extensão de areia sem água nem pasto, onde as tropas comuns pereciam de sede e desorientação.',
        'etapa2': 'Relacionar o espaço ao rito de passagem heroico. Sob a liderança destemida de Urutu-Branco, atravessar o Sussuarão converte-se no teste supremo de fé e disciplina militar, separando o homem covarde do líder capaz de vencer a morte. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q49',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise a figuração de Diadorim à luz da tradição da "donzela guerreira" e da ruptura com os padrões patriarcais tradicionais:',
        'opcoes': {
            'a': 'Mostra que as mulheres do sertão eram impedidas de aprender a ler e escrever pelos proprietários de engenho.',
            'b': 'Comprova que o autor desconhecia os costumes agrários, inventando uma personagem inverossímil que desrespeita a tradição histórica.',
            'c': 'Evidencia a incapacidade dos chefes de bando em fiscalizar o recrutamento de novos soldados em seus acampamentos.',
            'd': 'Ilustra a obediência cega das filhas de fazendeiros em relação aos casamentos arranjados pelos pais coronéis.',
            'e': 'Atualiza o mito arcaico da guerreira andrógina que, ao abraçar o código de honra masculino para cumprir o dever filial, transcende os limites de gênero de sua época.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Recuperar a matriz mitológica da donzela guerreira (como Joana d\'Arc e as personagens dos romances ibéricos de cavalaria).
- **Etapa 2:** Confrontar com o contexto rosiano. Ao disfarçar-se de Reinaldo para vingar o pai, Diadorim quebra a passividade imposta à mulher no patriarcado rural, lutando de igual para igual e superando os homens em coragem e lealdade sagrada. A alternativa correta é a letra E.''',
        'etapa1': 'Recuperar a matriz mitológica da donzela guerreira (como Joana d\'Arc e as personagens dos romances ibéricos de cavalaria).',
        'etapa2': 'Confrontar com o contexto rosiano. Ao disfarçar-se de Reinaldo para vingar o pai, Diadorim quebra a passividade imposta à mulher no patriarcado rural, lutando de igual para igual e superando os homens em coragem e lealdade sagrada. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q50',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Confronte Grande Sertão: Veredas com as antigas epopeias clássicas da Antiguidade (como a Odisseia) e os romances de cavalaria ibéricos:',
        'opcoes': {
            'a': 'O romance retoma a estrutura da jornada heroica, dos códigos de honra, das provações iniciáticas e da luta cósmica entre potências luminosas e sombrias.',
            'b': 'A obra rejeita integralmente a épica ocidental, restringindo-se à farsa de costumes cômica dos teatros ambulantes de circo.',
            'c': 'O texto copia servilmente as estrofes rimadas dos cantares de gesta franceses traduzidos por copistas portugueses.',
            'd': 'O autor afirma que as narrativas de cavalaria eram leituras infantis inúteis para a formação de cidadãos republicanos modernos.',
            'e': 'A epopeia rosiana substitui os heróis clássicos por funcionários públicos encarregados do recenseamento rural de Minas.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Reconhecer os traços épicos do romance. Os chefes jagunços possuem grandeza homérica (Joca Ramiro como rei nobre, Hermógenes como o monstro desmedido, Riobaldo como guerreiro reflexivo); os bandos seguem códigos rígidos de vassalagem e bravura.
- **Etapa 2:** Analisar a transposição brasileira. Rosa funde a matéria rústica dos Gerais à dignidade da alta epopeia universal: a travessia de Riobaldo é uma verdadeira odisseia do espírito em busca de redenção e sabedoria. A alternativa correta é a letra A.''',
        'etapa1': 'Reconhecer os traços épicos do romance. Os chefes jagunços possuem grandeza homérica (Joca Ramiro como rei nobre, Hermógenes como o monstro desmedido, Riobaldo como guerreiro reflexivo); os bandos seguem códigos rígidos de vassalagem e bravura.',
        'etapa2': 'Analisar a transposição brasileira. Rosa funde a matéria rústica dos Gerais à dignidade da alta epopeia universal: a travessia de Riobaldo é uma verdadeira odisseia do espírito em busca de redenção e sabedoria. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q51',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Considere a célebre passagem de Grande Sertão: Veredas: "O diabo não há! É o que eu digo, se for... Existe é homem humano. Travessia". Analise a potência dessa síntese ética:',
        'opcoes': {
            'a': 'Comprova o desinteresse de Riobaldo por questões morais, declarando que os crimes dos bandos armados não possuem culpados.',
            'b': 'Demonstra que a obra foi censurada pelo Ministério da Justiça por conter teses ateístas perigosas para os jovens estudantes.',
            'c': 'Transfere a responsabilidade ética do mal para o ser humano, desmistificando o demônio mítico e afirmando a vida como itinerário contínuo de autoconstrução moral.',
            'd': 'Evidencia a crença do narrador na salvação automática de todos os guerreiros independentemente das violências cometidas nas guerras.',
            'e': 'Mostra que o personagem pretendia fundar uma nova seita religiosa na comarca de Curvelo para concorrer com a paróquia local.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Desconstruir a figura mítica do demônio na frase. Riobaldo afasta a desculpa confortável de culpar forças diabólicas externas pelas atrocidades cometidas no mundo.
- **Etapa 2:** Afirmar a responsabilidade humana e a travessia. O que existe é o "homem humano": somos nós que geramos a crueldade ou a misericórdia. Viver é uma "travessia" ética na qual cada ação define o peso da nossa alma. A alternativa correta é a letra C.''',
        'etapa1': 'Desconstruir a figura mítica do demônio na frase. Riobaldo afasta a desculpa confortável de culpar forças diabólicas externas pelas atrocidades cometidas no mundo.',
        'etapa2': 'Afirmar a responsabilidade humana e a travessia. O que existe é o "homem humano": somos nós que geramos a crueldade ou a misericórdia. Viver é uma "travessia" ética na qual cada ação define o peso da nossa alma. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q52',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Avalie como a perspectiva narrativa de "O Burrinho Pedrês" inova ao colocar a consciência no velho animal Sete-de-Ouros:',
        'opcoes': {
            'a': 'Faz do burro um animal falante semelhante aos animais antropomórficos das fábulas infantis moralizantes de La Fontaine.',
            'b': 'Mostra que o animal desejava vingar-se dos vaqueiros atirando-os nas águas mais profundas do córrego durante a tempestade.',
            'c': 'Trata-se de uma sátira política disfarçada contra os ministros do gabinete presidencial do governo de Juscelino Kubitschek.',
            'd': 'Adota uma perspectiva sensorial e intuitiva em que a sabedoria biológica e a paciência instintiva do animal revelam a miopia da soberba humana.',
            'e': 'Demonstra a tese evolucionista determinista de que os animais domésticos são superiores aos homens na condução das indústrias modernas.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Analisar a focalização narrativa rosiana. O conto não cria uma caricatura que fala, mas penetra na percepção do burrinho: o cansaço dos ossos velhos, o cheiro da água cheia, o tato da lama e a escuta sutil do ambiente.
- **Etapa 2:** Extrair a lição filosófica. Em contraste com a afobação e a presunção arrogante dos vaqueiros armados, a serenidade atenta do burrinho encarna a inteligência primordial da vida que sabe como sobreviver às catástrofes naturais. A alternativa correta é a letra D.''',
        'etapa1': 'Analisar a focalização narrativa rosiana. O conto não cria uma caricatura que fala, mas penetra na percepção do burrinho: o cansaço dos ossos velhos, o cheiro da água cheia, o tato da lama e a escuta sutil do ambiente.',
        'etapa2': 'Extrair a lição filosófica. Em contraste com a afobação e a presunção arrogante dos vaqueiros armados, a serenidade atenta do burrinho encarna a inteligência primordial da vida que sabe como sobreviver às catástrofes naturais. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q53',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise a tensão estilística entre a sintaxe arcaica camoniana e a oralidade sertaneja viva na prosa de Guimarães Rosa:',
        'opcoes': {
            'a': 'Essa tensão produz um efeito caótico e ilegível que obrigou o autor a reescrever todos os seus contos em linguagem jornalística neutra.',
            'b': 'A mistura visava zombar tanto da literatura portuguesa clássica quanto dos analfabetos que habitavam o interior do estado de Goiás.',
            'c': 'Essa fusão reflete a incompetência do autor em distinguir o português colonial dos termos regionais utilizados em sua época.',
            'd': 'A combinação decorreu de uma exigência das editoras paulistas para obter financiamentos culturais da embaixada de Portugal.',
            'e': 'Essa síntese dialética gera uma linguagem polifônica monumental na qual a mais alta tradição letrada ocidental se enlaça organicamente à sabedoria popular telúrica.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Observar os polos estilísticos mobilizados por Rosa. Por um lado, inversões hiperbáticas, vocábulos arcaicos e flexões raras herdadas do quinhentismo ibérico; por outro lado, elipses, ditos proverbiais e o ritmo sincopado dos sertanejos.
- **Etapa 2:** Compreender a alquimia estética resultante. Longe de ser um pastiche desordenado, a prosa rosiana realiza o casamento perfeito entre o erudito e o popular, provando que a alma sertaneja comporta a mesma complexidade expressiva dos maiores clássicos da literatura ocidental. A alternativa correta é a letra E.''',
        'etapa1': 'Observar os polos estilísticos mobilizados por Rosa. Por um lado, inversões hiperbáticas, vocábulos arcaicos e flexões raras herdadas do quinhentismo ibérico; por outro lado, elipses, ditos proverbiais e o ritmo sincopado dos sertanejos.',
        'etapa2': 'Compreender a alquimia estética resultante. Longe de ser um pastiche desordenado, a prosa rosiana realiza o casamento perfeito entre o erudito e o popular, provando que a alma sertaneja comporta a mesma complexidade expressiva dos maiores clássicos da literatura ocidental. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q54',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'No encerramento de "A Terceira Margem do Rio", o narrador expressa o desejo póstumo de ser colocado em uma canoazinha e empurrado rio abaixo. Analise esse anseio:',
        'opcoes': {
            'a': 'Representa a busca tardia por reconciliação e comunhão com a travessia paterna, almejando alcançar na morte a terceira margem que o medo lhe negou em vida.',
            'b': 'Trata-se de uma determinação médica para evitar que seu corpo transmita doenças infecciosas aos moradores da vila ribeirinha.',
            'c': 'Evidencia o desprezo do narrador em relação aos costumes fúnebres cristãos praticados pelas famílias católicas da região.',
            'd': 'Indica que o personagem pretendia escapar do pagamento das dívidas funerárias contraídas com a paróquia do município.',
            'e': 'Constitui uma paráfrase satírica das expedições marítimas portuguesas do ciclo das navegações transatlânticas.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Analisar a dor da culpa do narrador. Tendo fugido covardemente do chamado do pai, o filho reconhece que sua existência terrena foi estéril ("Sou homem acabado").
- **Etapa 2:** Interpretar o pedido derradeiro. Ao pedir para ser colocado na canoa "na água que não pára", o narrador expressa a esperança mística de juntar-se finalmente ao pai no fluxo eterno do rio, consumando após a morte a travessia que não teve coragem de realizar enquanto vivo. A alternativa correta é a letra A.''',
        'etapa1': 'Analisar a dor da culpa do narrador. Tendo fugido covardemente do chamado do pai, o filho reconhece que sua existência terrena foi estéril ("Sou homem acabado").',
        'etapa2': 'Interpretar o pedido derradeiro. Ao pedir para ser colocado na canoa "na água que não pára", o narrador expressa a esperança mística de juntar-se finalmente ao pai no fluxo eterno do rio, consumando após a morte a travessia que não teve coragem de realizar enquanto vivo. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q55',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Examine o papel da polifonia enunciativa em Grande Sertão: Veredas, na qual as palavras de outros personagens ecoam no relato de Riobaldo:',
        'opcoes': {
            'a': 'Demonstra que o romance foi redigido por múltiplos autores anônimos e compilado posteriormente por um tipógrafo comercial.',
            'b': 'Permite que vozes dissonantes da jagunçagem, do clero e do povoado sejam incorporadas e processadas pela consciência reflexiva do narrador.',
            'c': 'Serve para comprovar que o narrador sofria de perda de memória e inventava falas fictícias para preencher as lacunas do relato.',
            'd': 'Evidencia que os diálogos foram gravados clandestinamente por informantes da polícia secreta do Estado Novo.',
            'e': 'Indica que todos os guerreiros do sertão pensavam e agiam de forma perfeitamente idêntica sem divergências morais.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Observar como Riobaldo narra. Ele não relata apenas seus próprios pensamentos; ele cita e reencena os ditos de Joca Ramiro, as sentenças enigmáticas de Diadorim, as blasfêmias de Hermógenes e os provérbios dos vaqueiros anônimos.
- **Etapa 2:** Compreender a polifonia bakhtiniana rosiana. A narrativa converte-se em um grande coral de consciências no qual diferentes visões de mundo, éticas e crenças disputam o sentido da realidade dentro do monólogo de Riobaldo. A alternativa correta é a letra B.''',
        'etapa1': 'Observar como Riobaldo narra. Ele não relata apenas seus próprios pensamentos; ele cita e reencena os ditos de Joca Ramiro, as sentenças enigmáticas de Diadorim, as blasfêmias de Hermógenes e os provérbios dos vaqueiros anônimos.',
        'etapa2': 'Compreender a polifonia bakhtiniana rosiana. A narrativa converte-se em um grande coral de consciências no qual diferentes visões de mundo, éticas e crenças disputam o sentido da realidade dentro do monólogo de Riobaldo. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q56',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise a morte de Joãozinho Bem-Bem no duelo com Nhô Augusto em Sagarana como o encerramento de um ciclo mítico de justiça sertaneja:',
        'opcoes': {
            'a': 'A morte de Joãozinho decorreu da traição de seus próprios capangas que desertaram para saquear as lojas do arraial.',
            'b': 'O duelo foi encenado com espadas cenográficas para satisfazer a curiosidade dos moradores da vila.',
            'c': 'A derrota do jagunço demonstra que a polícia estadual havia cercado o arraial com canhões de artilharia pesada.',
            'd': 'O confronto representa o choque entre duas forças de bravura desmedida no qual a lei cega da violência é derrotada pela autoridade sagrada do sacrifício libertador.',
            'e': 'O desfecho comprova a tese determinista naturalista de que o clima árido do Raso da Fome enfraquece os pulmões dos guerreiros.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Situar Joãozinho Bem-Bem na narrativa. Ele é a encarnação do jagunço puro, cruel e leal a suas próprias regras, capaz tanto de generosidade quanto de assassinatos frios.
- **Etapa 2:** Interpretar o duelo final. Matraga enfrenta Joãozinho não como um inimigo comum, mas como seu duplo especular do passado. Ao derrotá-lo e tombar junto a ele, Matraga destrói a ordem da violência prepotente para instaurar a vitória da misericórdia sacrifical. A alternativa correta é a letra D.''',
        'etapa1': 'Situar Joãozinho Bem-Bem na narrativa. Ele é a encarnação do jagunço puro, cruel e leal a suas próprias regras, capaz tanto de generosidade quanto de assassinatos frios.',
        'etapa2': 'Interpretar o duelo final. Matraga enfrenta Joãozinho não como um inimigo comum, mas como seu duplo especular do passado. Ao derrotá-lo e tombar junto a ele, Matraga destrói a ordem da violência prepotente para instaurar a vitória da misericórdia sacrifical. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q57',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Examine a interface ecológica e botânica presente em Grande Sertão: Veredas na caracterização da palmeira do buriti e das veredas:',
        'opcoes': {
            'a': 'Os buritis são apresentados como árvores exóticas plantadas por colonizadores holandeses para embelezar o litoral de Recife.',
            'b': 'A flora rosiana foi copiada integralmente de tratados agrícolas alemães que descreviam a vegetação da floresta negra.',
            'c': 'O autor relata que as palmeiras eram desprovidas de raízes e flutuavam sobre as dunas empurradas pelo vento leste.',
            'd': 'As veredas constituíam áreas pantanosas intransitáveis que impediam qualquer atividade pastoril no território mineiro.',
            'e': 'A vegetação de veredas é descrita com precisão ecológica como o oásis úmido do cerrado onde a água subterrânea sustenta a vida em meio ao platô árido.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Investigar o papel da vereda na fitogeografia do Cerrado. As veredas são vales úmidos onde a presença do buriti sinaliza afloramento de lençóis freáticos perenes.
- **Etapa 2:** Relacionar a ecologia à simbologia rosiana. No romance, a vereda é o refúgio vital e o lugar do acolhimento amoroso e pacífico em contraste com o sertão áspero e seco dos combates; a exatidão botânica ancora e potencializa o simbolismo sagrado do refúgio. A alternativa correta é a letra E.''',
        'etapa1': 'Investigar o papel da vereda na fitogeografia do Cerrado. As veredas são vales úmidos onde a presença do buriti sinaliza afloramento de lençóis freáticos perenes.',
        'etapa2': 'Relacionar a ecologia à simbologia rosiana. No romance, a vereda é o refúgio vital e o lugar do acolhimento amoroso e pacífico em contraste com o sertão áspero e seco dos combates; a exatidão botânica ancora e potencializa o simbolismo sagrado do refúgio. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q58',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Considere a reflexão de Riobaldo sobre o devir permanente: "o mais importante e bonito do mundo é isto: que as pessoas não estão sempre iguais, ainda não foram terminadas". Analise o sentido humanista desse aforismo:',
        'opcoes': {
            'a': 'Proclama a esperança inabalável na maleabilidade da alma humana, que não está condenada pelo passado e guarda sempre a potência da metamorfose e da redenção.',
            'b': 'Indica que todos os guerreiros sertanejos deveriam realizar tratamentos estéticos faciais nas clínicas de beleza da capital.',
            'c': 'Sustenta que as leis penais devem punir preventivamente os jovens antes que eles completem a idade adulta.',
            'd': 'Afirma que as transformações morais são ilusórias e que os seres humanos repetem mecanicamente os erros dos ancestrais.',
            'e': 'Demonstra a tese de que a personalidade humana é determinada exclusivamente pelo tipo de solo mineral da fazenda natal.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Analisar o sentido profundo da imperfeição produtiva em Rosa. Dizer que as pessoas "não foram terminadas" afasta o determinismo biológico ou social estéril.
- **Etapa 2:** Extrair o compromisso humanista. O ser humano é um projeto em construção contínua; a capacidade de mudar, aprender com os erros e transformar-se ao longo da travessia é a fonte suprema da beleza e da liberdade moral. A alternativa correta é a letra A.''',
        'etapa1': 'Analisar o sentido profundo da imperfeição produtiva em Rosa. Dizer que as pessoas "não foram terminadas" afasta o determinismo biológico ou social estéril.',
        'etapa2': 'Extrair o compromisso humanista. O ser humano é um projeto em construção contínua; a capacidade de mudar, aprender com os erros e transformar-se ao longo da travessia é a fonte suprema da beleza e da liberdade moral. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q59',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Analise como a dialética da covardia e da coragem é estruturada na mente de Riobaldo durante a sua ascensão a líder Urutu-Branco:',
        'opcoes': {
            'a': 'Riobaldo nunca sentiu temor algum, sendo desde a infância um guerreiro insensível a qualquer perigo físico.',
            'b': 'A coragem de Urutu-Branco não decorre da ausência de medo, mas do enfrentamento lúcido e desesperado do pavor, superando a paralisia interior.',
            'c': 'A liderança armada foi obtida mediante suborno financeiro dos capatazes descontentes do bando traidor.',
            'd': 'O herói utilizava drogas estimulantes importadas da Europa para anular o medo durante as batalhas do Paredão.',
            'e': 'A bravura do combatente derivava da certeza absoluta de que o governo estadual enviaria tropas de reforço na hora decisiva.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Avaliar a confissão de Riobaldo sobre o medo. Diferente dos jagunços brutos que agem por impulso cego, Riobaldo é um intelectual da ação que sente o frio na espinha e a vertigem do pânico.
- **Etapa 2:** Compreender a verdadeira bravura rosiana. Assumir a alcunha de Urutu-Branco e liderar os homens é o ato supremo de quem doma o próprio tremor; a coragem não é a inexistência do medo, mas o domínio moral sobre a covardia. A alternativa correta é a letra B.''',
        'etapa1': 'Avaliar a confissão de Riobaldo sobre o medo. Diferente dos jagunços brutos que agem por impulso cego, Riobaldo é um intelectual da ação que sente o frio na espinha e a vertigem do pânico.',
        'etapa2': 'Compreender a verdadeira bravura rosiana. Assumir a alcunha de Urutu-Branco e liderar os homens é o ato supremo de quem doma o próprio tremor; a coragem não é a inexistência do medo, mas o domínio moral sobre a covardia. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q60',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'guimaraes-rosa-grande-sertao-veredas-primeiras-estorias',
        'enunciado': 'Sintetize a magnitude do impacto da ficção de Guimarães Rosa para os rumos da literatura brasileira contemporânea:',
        'opcoes': {
            'a': 'Representou um modelo ultrapassado que desestimulou os novos autores a escreverem romances sobre o interior do país.',
            'b': 'Provocou a decadência do mercado editorial brasileiro devido à recusa do público leitor em aceitar narrativas sem capítulos formais.',
            'c': 'Revolucionou a linguagem literária ao demonstrar que a experimentação estética radical e o enraizamento telúrico no Brasil profundo são indissociáveis da reflexão cósmica universal.',
            'd': 'Limitou-se a repetir os procedimentos folclóricos do romantismo indianista do século dezenove sem novidades estruturais.',
            'e': 'Consistiu em uma experiência isolada e estéril que não influenciou nenhuma das gerações de poetas e prosadores subsequentes.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Medir o alcance da revolução rosiana. Rosa provou que a língua portuguesa é um organismo vivo e inesgotável em suas potências plásticas e expressivas.
- **Etapa 2:** Avaliar o legado para a posteridade. Ao fundir a matéria rústica dos Gerais à mais densa reflexão filosófica sobre a vida, o amor, o mal e o destino, Rosa fundou um novo paradigma literário em que o Brasil profundo é a chave mestra para decifrar a alma humana universal. A alternativa correta é a letra C.''',
        'etapa1': 'Medir o alcance da revolução rosiana. Rosa provou que a língua portuguesa é um organismo vivo e inesgotável em suas potências plásticas e expressivas.',
        'etapa2': 'Avaliar o legado para a posteridade. Ao fundir a matéria rústica dos Gerais à mais densa reflexão filosófica sobre a vida, o amor, o mal e o destino, Rosa fundou um novo paradigma literário em que o Brasil profundo é a chave mestra para decifrar a alma humana universal. A alternativa correta é a letra C.'
    })

    # =========================================================================
    # FORMATAÇÃO DO DOCUMENTO MARKDOWN
    # =========================================================================

    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "A Ficção de Guimarães Rosa (Grande Sertão: Veredas, Sagarana, Primeiras Estórias e o Sertão Universal)"')
    linhas.append('ebook_fonte: "em-lp-c56-obj1-guimaraes-rosa-grande-sertao-veredas-primeiras-estorias.md"')
    linhas.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Exercícios: A Ficção de Guimarães Rosa e o Sertão Metafísico")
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
        linhas.append(f"**Explicação:** {q['explicacao']}")
        linhas.append("")
        linhas.append("---")
        linhas.append("")

    linhas.append("## Referências Bibliográficas")
    linhas.append("")
    linhas.append("- CANDIDO, Antonio. *O homem dos avessos: sobre Guimarães Rosa*. In: *Tese e antítese*. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2004.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    linhas.append("- ROSA, João Guimarães. *Sagarana*. Rio de Janeiro: Universal, 1946. Edição comemorativa com posfácio de Walnice Nogueira Galvão: Rio de Janeiro: Nova Fronteira, 2019.")
    linhas.append("- ROSA, João Guimarães. *Grande sertão: veredas*. Rio de Janeiro: José Olympio, 1956. Edição crítica com ensaios e glossário: São Paulo: Companhia das Letras, 2019.")
    linhas.append("- ROSA, João Guimarães. *Primeiras estórias*. Rio de Janeiro: José Olympio, 1962. Edição comemorativa: São Paulo: Global, 2020.")
    linhas.append("- ROSENFIELD, Kathrin Holzermayr. *Grande sertão: veredas: roteiro de leitura*. São Paulo: Ática, 2006.")
    linhas.append("")

    conteudo = "\n".join(linhas)

    draft_path = "temp_draft_lp_em_c56.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho temporário gerado em {draft_path}")

    destino = "content/medio/volume-unico/lingua-portuguesa/cap-56-modernismo-3-fase-prosa-guimaraes-rosa/ebooks/em-lp-c56-obj1-guimaraes-rosa-grande-sertao-veredas-primeiras-estorias-exercicios.md"
    cmd = f"python validador_educamob.py {draft_path} {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.returncode != 0:
        print("[ERRO NO VALIDADOR]")
        print(res.stderr)
        raise RuntimeError("Falha na validação do Capítulo 56.")
    else:
        print(f"[SUCESSO] Capítulo 56 validado e homologado em {destino}!")

if __name__ == "__main__":
    gerar_exercicios()
