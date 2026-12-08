# -*- coding: utf-8 -*-
import os
import subprocess
import sys

TEMP_DRAFT = "temp_draft_c19.md"
TARGET_PATH = "content/fundamental-1/5-ano/lingua-portuguesa/cap-19-oralidade-exposicao-argumentacao/ebooks/ef15lp09-ef15lp13-oralidade-exposicao-exercicios.md"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Oralidade"
objeto_de_conhecimento: "Oralidade Pública: Exposição Oral (Seminário), Debate Regrado, Escuta Atenta, Argumentação e Recursos Paralinguísticos"
habilidades: "EF15LP09, EF15LP10, EF15LP11, EF15LP12, EF15LP13, EF35LP18, EF35LP19, EF35LP20, EF05LP19"
ebook_fonte: "ef15lp09-ef15lp13-oralidade-exposicao.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Oralidade Pública: Exposição Oral, Debate Regrado, Escuta Atenta e Argumentação
"""

QUESTIONS = [
    # ================= NÍVEL BÁSICO (q01 - q20) =================
    {
        "num": 1, "nivel": "basico", "correta": "a",
        "enunciado": "Qual é a principal finalidade de uma exposição oral (ou seminário escolar) apresentada para a turma?",
        "opcoes": {
            "a": "Explicar em voz alta, de forma organizada e clara, um tema que foi estudado e pesquisado pelo aluno ou pelo grupo.",
            "b": "Contar segredos pessoais baixinho apenas para o colega da carteira ao lado.",
            "c": "Gritar palavras soltas sem ter estudado nenhum assunto antes.",
            "d": "Ficar em silêncio absoluto segurando uma folha em branco.",
            "e": "Decorar uma lista telefônica de trás para frente."
        },
        "explicacao": "No seminário ou exposição oral, os estudantes compartilham conhecimentos pesquisados (sobre Ciências, História, Mata Atlântica etc.) com a classe.",
        "tag": "finalidade-exposicao-oral-seminario"
    },
    {
        "num": 2, "nivel": "basico", "correta": "b",
        "enunciado": "Qual é a diferença principal entre uma conversa espontânea no recreio e a apresentação de um seminário na sala de aula?",
        "opcoes": {
            "a": "No recreio é proibido usar palavras em português e no seminário só se fala cantando.",
            "b": "A conversa no recreio é livre e informal; já o seminário é uma fala pública planejada, que exige pesquisa prévia e linguagem mais cuidada.",
            "c": "No seminário todo mundo fala ao mesmo tempo sem ouvir ninguém.",
            "d": "A conversa de recreio exige slides, gráficos e notas de avaliação.",
            "e": "Não existe nenhuma diferença entre bater papo e apresentar um trabalho."
        },
        "explicacao": "Gêneros orais públicos como o seminário pedem preparação, roteiro e adequação da fala à situação formal da sala de aula.",
        "tag": "conversa-espontanea-vs-exposicao-formal"
    },
    {
        "num": 3, "nivel": "basico", "correta": "c",
        "enunciado": "Em quais três partes principais devemos organizar a apresentação de um seminário do começo ao fim?",
        "opcoes": {
            "a": "Manchete, lide e horóscopo do dia.",
            "b": "Rima, estrofe e verso branco.",
            "c": "Abertura (saudação e apresentação do tema), desenvolvimento (explicação dos subtemas) e fechamento (conclusão e espaço para perguntas).",
            "d": "Apenas conclusão no começo e despedida no meio.",
            "e": "Lista de preços, recibo e assinatura."
        },
        "explicacao": "Uma boa exposição oral cumprimenta e situa o público no início, desenvolve a explicação com apoio visual no meio e sintetiza/abre para dúvidas no fim.",
        "tag": "estrutura-em-tres-partes-do-seminario"
    },
    {
        "num": 4, "nivel": "basico", "correta": "d",
        "enunciado": "Para que servem os cartazes ou slides mostrados durante uma exposição oral?",
        "opcoes": {
            "a": "Para esconder o rosto do aluno atrás da cartolina durante toda a aula.",
            "b": "Para copiar dez páginas de texto com letra minúscula e ler de costas para a sala.",
            "c": "Para substituir a fala do estudante, que pode ir embora da sala.",
            "d": "Para apoiar a explicação com palavras-chave, esquemas, mapas, fotos ou gráficos que ajudam a turma a visualizar o tema.",
            "e": "Para enfeitar a parede com desenhos que não têm relação com o assunto."
        },
        "explicacao": "O cartaz ou slide é um apoio visual: traz tópicos curtos e imagens claras que complementam o que o expositor explica com suas palavras.",
        "tag": "funcao-do-apoio-visual-cartaz-e-slides"
    },
    {
        "num": 5, "nivel": "basico", "correta": "e",
        "enunciado": "Para onde o estudante deve olhar enquanto está explicando o seu trabalho para a turma?",
        "opcoes": {
            "a": "Apenas para a ponta do próprio sapato no chão.",
            "b": "Somente para o teto da sala de aula.",
            "c": "Fixamente para a parede de trás, ficando de costas para todos.",
            "d": "Para fora da janela durante toda a apresentação.",
            "e": "Para o público (os colegas e o professor), mantendo contato visual e olhando para o cartaz apenas rapidamente quando for apontar um dado."
        },
        "explicacao": "Manter o contato visual com os ouvintes prende a atenção da turma, demonstra segurança e cria conexão com quem escuta.",
        "tag": "importancia-do-contato-visual"
    },
    {
        "num": 6, "nivel": "basico", "correta": "a",
        "enunciado": "Como deve ser o volume e o ritmo da voz durante uma apresentação oral na sala de aula?",
        "opcoes": {
            "a": "Voz clara e audível para toda a sala (sem sussurrar nem gritar), em ritmo tranquilo e pronunciando bem as palavras.",
            "b": "Falar o mais rápido possível sem respirar para acabar em dez segundos.",
            "c": "Falar tão baixinho que nem a primeira fileira consiga escutar.",
            "d": "Gritar com raiva como se estivesse brigando na rua.",
            "e": "Imitar a voz de um desenho animado o tempo inteiro."
        },
        "explicacao": "A boa projeção vocal e o ritmo pausado permitem que todos os colegas compreendam as explicações com clareza.",
        "tag": "volume-e-ritmo-da-voz-na-exposicao"
    },
    {
        "num": 7, "nivel": "basico", "correta": "b",
        "enunciado": "O que significa praticar a 'escuta atenta' enquanto outro grupo está apresentando seu seminário?",
        "opcoes": {
            "a": "Conversar alto sobre futebol com o colega do lado.",
            "b": "Ouvir em silêncio e com respeito, prestando atenção às explicações e anotando dúvidas para perguntar no momento certo.",
            "c": "Interromper o colega a cada palavra para fazer piadas.",
            "d": "Dormir em cima da carteira até o sinal tocar.",
            "e": "Ficar fazendo barulho com a régua e o estojo."
        },
        "explicacao": "A escuta ativa e respeitosa valoriza o trabalho do colega e permite aprender e formular boas perguntas ao final.",
        "tag": "conceito-de-escuta-atenta"
    },
    {
        "num": 8, "nivel": "basico", "correta": "c",
        "enunciado": "Em uma conversa coletiva ou debate em sala, o que é respeitar o 'turno de fala'?",
        "opcoes": {
            "a": "Falar apenas no turno da manhã e ficar calado à tarde.",
            "b": "Gritar mais alto que o colega para tomar a palavra dele à força.",
            "c": "Esperar o colega concluir o raciocínio dele sem atropelar sua fala e pedir a vez (levantando a mão) para falar.",
            "d": "Proibir que mais de uma pessoa fale durante o ano letivo.",
            "e": "Sair andando pela sala enquanto outra pessoa explica."
        },
        "explicacao": "Respeitar os turnos de fala garante que todos tenham direito à voz e que as ideias sejam ouvidas sem tumulto.",
        "tag": "respeito-ao-turno-de-fala"
    },
    {
        "num": 9, "nivel": "basico", "correta": "d",
        "enunciado": "O que é um 'Debate Regrado' realizado na escola?",
        "opcoes": {
            "a": "Uma briga aos gritos em que vence quem empurrar o outro.",
            "b": "Uma prova escrita de matemática feita em silêncio individual.",
            "c": "A leitura solitária de um poema lírico na biblioteca.",
            "d": "Uma discussão organizada sobre um tema que tem diferentes opiniões, seguindo regras claras de tempo, vez de falar e respeito mútuo.",
            "e": "Um sorteio de brindes organizado na festa junina."
        },
        "explicacao": "No debate regrado, os participantes defendem pontos de vista diferentes com argumentos e respeito às regras combinadas.",
        "tag": "conceito-de-debate-regrado"
    },
    {
        "num": 10, "nivel": "basico", "correta": "e",
        "enunciado": "Qual é o papel do MEDIADOR (ou moderador, muitas vezes o professor ou um aluno escolhido) durante um debate regrado?",
        "opcoes": {
            "a": "Torcer apenas para um dos lados e proibir o outro grupo de falar.",
            "b": "Falar sozinho durante toda a aula sem dar a palavra a ninguém.",
            "c": "Apagar as luzes da sala para encerrar a conversa.",
            "d": "Vender ingressos para os alunos assistirem à discussão.",
            "e": "Apresentar o tema, passar a palavra na ordem certa, controlar o tempo de cada fala e garantir que todos se tratem com respeito."
        },
        "explicacao": "O mediador conduz o debate com imparcialidade, cuidando do relógio e da organização dos turnos de fala.",
        "tag": "papel-do-mediador-no-debate"
    },
    {
        "num": 11, "nivel": "basico", "correta": "a",
        "enunciado": "O que é um ARGUMENTO quando estamos defendendo uma ideia em um debate ou roda de conversa?",
        "opcoes": {
            "a": "Uma justificativa baseada em fatos, dados reais, exemplos ou raciocínio lógico que explica por que defendemos aquela ideia.",
            "b": "Um xingamento ou apelido feio dito contra o colega que pensa diferente.",
            "c": "A frase 'porque sim e pronto!' dita batendo o pé no chão.",
            "d": "Uma mentira inventada na hora para enganar a turma.",
            "e": "O barulho do sinal da escola tocando para o recreio."
        },
        "explicacao": "Argumentar é apresentar razões válidas, provas e exemplos que sustentem o nosso ponto de vista sem agredir ninguém.",
        "tag": "conceito-de-argumento-solido"
    },
    {
        "num": 12, "nivel": "basico", "correta": "b",
        "enunciado": "Se você está assistindo à exposição oral de um grupo sobre a 'Mata Atlântica' e surge uma dúvida no meio da fala deles, qual é a atitude mais adequada?",
        "opcoes": {
            "a": "Gritar do fundo da sala interrompendo a frase do apresentador.",
            "b": "Anotar a dúvida no caderno para não esquecer e levantar a mão no momento aberto para perguntas.",
            "c": "Ir até a frente da sala e puxar o cartaz da mão do colega.",
            "d": "Desistir de entender e começar a desenhar no caderno.",
            "e": "Mandar o grupo começar tudo de novo desde o início."
        },
        "explicacao": "A tomada de notas ajuda a registrar a pergunta sem cortar o raciocínio do colega que está apresentando.",
        "tag": "tomada-de-notas-e-momento-de-perguntas"
    },
    {
        "num": 13, "nivel": "basico", "correta": "c",
        "enunciado": "Para que serve a pequena 'ficha de apoio' (ou roteiro em tópicos) que o estudante segura na mão durante o seminário?",
        "opcoes": {
            "a": "Para tapar o rosto inteiro enquanto fala.",
            "b": "Para ler um texto longo palavra por palavra sem olhar para ninguém.",
            "c": "Para consultar rapidamente a ordem dos tópicos ou um número exato caso dê um 'branco' na memória.",
            "d": "Para fazer um aviãozinho de papel e jogar na sala.",
            "e": "Para entregar como ingresso ao professor."
        },
        "explicacao": "A ficha de apoio contém apenas palavras-chave e dados numéricos para dar segurança ao expositor sem prendê-lo à leitura.",
        "tag": "uso-da-ficha-de-apoio-no-seminario"
    },
    {
        "num": 14, "nivel": "basico", "correta": "d",
        "enunciado": "Qual expressão mostra uma forma EDUCADA e RESPEITOSA de discordar da opinião de um colega durante um debate?",
        "opcoes": {
            "a": "— Você não sabe de nada e a sua ideia é horrível!",
            "b": "— Cale a boca porque só a minha opinião está certa!",
            "c": "— Ninguém quer ouvir o que você está falando!",
            "d": "— Eu respeito o seu ponto de vista, mas penso de outra forma porque os dados mostram que...",
            "e": "— Vou tapar os ouvidos enquanto você estiver falando!"
        },
        "explicacao": "No debate democrático, discordamos das ideias com cortesia e argumentos ('respeito seu ponto, mas...'), nunca atacando a pessoa.",
        "tag": "expressao-cortes-de-discordancia"
    },
    {
        "num": 15, "nivel": "basico", "correta": "e",
        "enunciado": "Na fala pública, palavras repetidas sem necessidade a todo instante — como 'né... tipo assim... ééé... aí... né...' — são chamadas de:",
        "opcoes": {
            "a": "Termos científicos de biologia.",
            "b": "Argumentos de autoridade.",
            "c": "Saudações formais de abertura.",
            "d": "Rimas consoantes perfeitas.",
            "e": "Vícios ou marcadores excessivos de linguagem oral (que devemos evitar com treino e calma)."
        },
        "explicacao": "Repetir 'tipo assim', 'né' ou 'ééé' a cada frase polui a exposição; fazer uma pequena pausa silenciosa para respirar é muito melhor.",
        "tag": "evitar-vicios-de-linguagem-na-exposicao"
    },
    {
        "num": 16, "nivel": "basico", "correta": "a",
        "enunciado": "Como os gestos das mãos e a postura do corpo ajudam o estudante que está apresentando um trabalho lá na frente?",
        "opcoes": {
            "a": "Uma postura ereta e gestos tranquilos (como apontar o gráfico no cartaz) transmitem confiança e ajudam a explicar melhor.",
            "b": "O aluno deve ficar pulando num pé só durante toda a explicação.",
            "c": "O ideal é esconder as duas mãos dentro da mochila e falar olhando para a parede.",
            "d": "Cruzar os braços com cara de zangado deixa a turma mais alegre.",
            "e": "O corpo não tem nenhuma importância na comunicação oral."
        },
        "explicacao": "A linguagem corporal acompanha a voz: postura tranquila e gestos naturais que apontam e ilustram reforçam a mensagem.",
        "tag": "linguagem-corporal-postura-e-gestos"
    },
    {
        "num": 17, "nivel": "basico", "correta": "b",
        "enunciado": "Quando um seminário é feito em grupo de quatro alunos, como deve ser a divisão das falas entre os integrantes?",
        "opcoes": {
            "a": "Apenas um aluno fala tudo sozinho e os outros três ficam mudos segurando a cartolina.",
            "b": "Todos os integrantes devem estudar o tema completo e dividir os subtemas de forma equilibrada para que todos apresentem.",
            "c": "Os quatro alunos devem falar juntos a mesma frase ao mesmo tempo.",
            "d": "Ninguém do grupo fala nada; eles apenas apontam para o quadro.",
            "e": "Eles decidem quem vai falar tirando par ou ímpar na hora da apresentação sem ter estudado."
        },
        "explicacao": "No seminário em equipe, cada membro fica responsável por explicar uma parte conectada à do colega, mostrando cooperação.",
        "tag": "divisao-equilibrada-de-falas-no-grupo"
    },
    {
        "num": 18, "nivel": "basico", "correta": "c",
        "enunciado": "Ao ouvir a apresentação de um colega, quais informações vale a pena anotar no caderno (tomada de notas)?",
        "opcoes": {
            "a": "A cor do tênis de todos os colegas da fileira.",
            "b": "Copiar cada vírgula e cada palavra exatamente na mesma velocidade da fala.",
            "c": "O título do tema, as ideias principais explicadas com palavras-chave, dados interessantes e dúvidas para perguntar depois.",
            "d": "Desenhos de carros de corrida que não têm relação com a aula.",
            "e": "Nada, pois é proibido abrir o caderno durante seminários."
        },
        "explicacao": "Tomar notas não é transcrever tudo, mas registrar tópicos essenciais e perguntas que ajudam a fixar o aprendizado.",
        "tag": "como-fazer-tomada-de-notas-eficiente"
    },
    {
        "num": 19, "nivel": "basico", "correta": "d",
        "enunciado": "Na Grécia Antiga, o pensador Aristóteles ensinou que um bom discurso público une três forças: a confiança em quem fala, a empatia com quem ouve e:",
        "opcoes": {
            "a": "O grito mais alto da praça.",
            "b": "A roupa mais cara da cidade.",
            "c": "O segredo escondido em código.",
            "d": "A razão lógica dos argumentos e das provas apresentadas.",
            "e": "A pressa de ir embora sem responder perguntas."
        },
        "explicacao": "Para Aristóteles, convencer com ética exige preparo e seriedade de quem fala, respeito ao público e argumentos racionais bem fundamentados.",
        "tag": "retorica-classica-aristoteles-argumento-logico"
    },
    {
        "num": 20, "nivel": "basico", "correta": "e",
        "enunciado": "Grandes líderes da história, como Martin Luther King, Nelson Mandela e Tiradentes, mostraram que saber falar em público e defender ideias serve para:",
        "opcoes": {
            "a": "Vender produtos estragados para os vizinhos.",
            "b": "Proibir as outras pessoas de irem à escola.",
            "c": "Fazer barulho nas bibliotecas públicas.",
            "d": "Decorar regras sem pensar no mundo real.",
            "e": "Defender a justiça, os direitos humanos e o bem comum por meio da palavra e do diálogo cidadão."
        },
        "explicacao": "A oralidade pública e a argumentação ética são ferramentas poderosas de cidadania para transformar a sociedade pelo diálogo.",
        "tag": "oralidade-publica-e-cidadania-historica"
    },

    # ================= NÍVEL INTERMEDIÁRIO (q21 - q40) =================
    {
        "num": 21, "nivel": "intermediario", "correta": "c",
        "enunciado": "Compare dois cartazes feitos para um seminário sobre 'A Mata Atlântica':\nCartaz 1: Uma folha inteira coberta por 40 linhas copiadas da internet com letra miúda.\nCartaz 2: Título grande, mapa da floresta, 4 tópicos curtos em letras legíveis e fotos de animais.\nQual é o mais adequado e por quê?",
        "opcoes": {
            "a": "O Cartaz 1, porque obriga a turma a usar binóculos para ler do fundo da sala.",
            "b": "O Cartaz 1, porque permite ao aluno ficar de costas lendo por vinte minutos.",
            "c": "O Cartaz 2, pois traz tópicos curtos e apoio visual claro, permitindo que a turma veja de longe enquanto o aluno explica.",
            "d": "Nenhum dos dois, pois cartazes são proibidos em seminários escolares.",
            "e": "O Cartaz 1, porque não tem figuras nem mapas para atrapalhar."
        },
        "explicacao": "O bom material visual de apoio usa síntese gráfica (tópicos curtos + imagens/mapas grandes) para guiar o olhar da plateia.",
        "tag": "comparacao-cartaz-poluido-vs-cartaz-sintetico"
    },
    {
        "num": 22, "nivel": "intermediario", "correta": "d",
        "enunciado": "Durante a apresentação sobre animais ameaçados, Ana disse:\n'— Bom dia, turma e professora! Hoje nosso grupo vai explicar por que a Mata Atlântica abriga tantas espécies únicas. Primeiro, Lucas falará das plantas; depois, eu falarei das aves; e Sofia mostrará como proteger a floresta.'\nQue etapa do seminário Ana realizou?",
        "opcoes": {
            "a": "O encerramento final com despedida e agradecimentos.",
            "b": "Uma interrupção mal-educada do turno de fala de outro grupo.",
            "c": "Um debate polêmico contra os colegas do próprio grupo.",
            "d": "A abertura exemplar do seminário: saudou o público, apresentou o tema central e anunciou o roteiro de falas da equipe.",
            "e": "A leitura mecânica de um verbete de dicionário em ordem alfabética."
        },
        "explicacao": "Na abertura, cumprimentar os ouvintes, declarar o tema e antecipar a divisão das partes orienta a escuta de toda a turma.",
        "tag": "analise-de-abertura-exemplar-de-seminario"
    },
    {
        "num": 23, "nivel": "intermediario", "correta": "e",
        "enunciado": "Em um debate sobre 'Como aproveitar melhor o pátio da escola', Compare as duas falas:\nFala 1 (Pedro): '— Acho que devemos pintar jogos de amarelinha e dama no chão, porque custa pouco e atende várias turmas ao mesmo tempo.'\nFala 2 (Carlos): '— Quem não quer futebol o tempo todo é bobo e chato!'\nQual a diferença entre elas?",
        "opcoes": {
            "a": "A Fala 2 traz dados científicos comprovados e a Fala 1 é uma ofensa.",
            "b": "Ambas são excelentes argumentos para convencer o diretor.",
            "c": "A Fala 1 é um ataque pessoal e a Fala 2 é uma proposta construtiva.",
            "d": "Nenhuma das duas trata do uso do pátio escolar.",
            "e": "A Fala 1 apresenta uma proposta sustentada por dois argumentos práticos (baixo custo e uso coletivo); já a Fala 2 faz um ataque pessoal sem argumento."
        },
        "explicacao": "Argumentar é justificar com razões lógicas (custo baixo, benefício para várias turmas); ofender quem discorda invalida a participação no debate.",
        "tag": "argumento-construtivo-vs-ataque-pessoal"
    },
    {
        "num": 24, "nivel": "intermediario", "correta": "a",
        "enunciado": "Quando Lucas termina sua parte da explicação no seminário e diz: '— Agora que vimos como as árvores conservam a água do solo, passo a palavra para a Ana, que vai mostrar quais aves dependem dessas árvores', qual recurso ele utilizou?",
        "opcoes": {
            "a": "Uma frase de transição articulada, que resume o que ele acabou de dizer e conecta com o subtema da próxima colega.",
            "b": "Um pedido de desculpas por não ter estudado o assunto.",
            "c": "Uma pergunta de prova para dar nota zero à colega Ana.",
            "d": "O encerramento definitivo da aula de Língua Portuguesa.",
            "e": "Um vício de linguagem oral que atrapalha o entendimento."
        },
        "explicacao": "Fazer a ponte entre um apresentador e outro ('Agora que vimos X, passo a palavra para Y explicar Z') dá unidade ao trabalho do grupo.",
        "tag": "transicao-articulada-entre-apresentadores"
    },
    {
        "num": 25, "nivel": "intermediario", "correta": "b",
        "enunciado": "Por que ler um texto decorado ou copiado da internet sem entender o significado das palavras difíceis prejudica tanto uma exposição oral?",
        "opcoes": {
            "a": "Porque a internet só funciona durante o período da noite.",
            "b": "Porque a fala fica mecânica (como um robô) e, se um colega fizer uma pergunta simples no final, o apresentador não saberá explicar com suas palavras.",
            "c": "Porque no 5º ano é proibido pesquisar em livros ou enciclopédias.",
            "d": "Porque ler de costas para a sala deixa a voz mais forte.",
            "e": "Porque os ouvintes preferem textos que ninguém entende."
        },
        "explicacao": "Expor oralmente exige compreender o assunto e parafraseá-lo com clareza; quem apenas lê palavras que não entende não consegue ensinar a turma.",
        "tag": "perigo-da-leitura-mecanica-sem-compreensao"
    },
    {
        "num": 26, "nivel": "intermediario", "correta": "c",
        "enunciado": "No debate regrado da turma, o mediador avisa: 'Cada participante terá 2 minutos para apresentar seu argumento inicial e 1 minuto para a réplica'. O que é a 'réplica' em um debate?",
        "opcoes": {
            "a": "É uma estátua de gesso colocada no canto da sala de aula.",
            "b": "É o momento de ir beber água no bebedouro do pátio.",
            "c": "É o direito de resposta com tempo determinado para rebater ou comentar os argumentos apresentados pelo outro lado.",
            "d": "É a cópia escrita de dez vezes a mesma frase na lousa.",
            "e": "É o sorteio de quem vai limpar o quadro-negro."
        },
        "explicacao": "No debate regrado, após a exposição inicial de cada posição, a réplica permite o diálogo direto entre os argumentos contrários.",
        "tag": "conceito-de-replica-no-debate-regrado"
    },
    {
        "num": 27, "nivel": "intermediario", "correta": "d",
        "enunciado": "Observe os dois modos de usar a voz na frase 'Cerca de OITENTA POR CENTO das espécies vivem nessas matas':\nModo 1: Falar tudo baixo, rápido e sem pausa.\nModo 2: Dar uma leve pausa antes do número e pronunciar 'oitenta por cento' com ênfase firme.\nQual é o efeito do Modo 2?",
        "opcoes": {
            "a": "Assustar os colegas fazendo-os pensar que é uma bronca.",
            "b": "Mostrar que o apresentador esqueceu o resto da frase.",
            "c": "Esconder o dado estatístico para ninguém anotar no caderno.",
            "d": "Usar a pausa e a entonação expressiva (recursos da voz) para destacar o dado mais importante da frase na memória dos ouvintes.",
            "e": "Transformar a exposição científica em uma cantiga de roda."
        },
        "explicacao": "Variar a entonação e usar pausas estratégicas funciona na fala como o 'negrito' funciona na escrita: destaca a informação principal.",
        "tag": "efeito-da-pausa-e-enfase-vocal"
    },
    {
        "num": 28, "nivel": "intermediario", "correta": "e",
        "enunciado": "Qual dos temas abaixo é um bom tema POLÊMICO para organizar um Debate Regrado na turma do 5º ano?",
        "opcoes": {
            "a": "Quantos dias tem uma semana no calendário?",
            "b": "A água líquida molha ou é seca?",
            "c": "Qual é a primeira letra do alfabeto da língua portuguesa?",
            "d": "O Sol ilumina a Terra durante o dia?",
            "e": "As tarefas de casa ajudam a fixar a matéria ou deveriam ser feitas apenas dentro do horário da escola?"
        },
        "explicacao": "Fatos óbvios e indiscutíveis não geram debate; um bom tema de debate precisa permitir pelo menos dois pontos de vista defensáveis com argumentos.",
        "tag": "escolha-de-tema-polemico-para-debate"
    },
    {
        "num": 29, "nivel": "intermediario", "correta": "a",
        "enunciado": "Durante uma roda de conversa, Mariana usou um 'argumento de exemplificação' para defender a criação de um clube de leitura. Qual das falas abaixo usa esse tipo de argumento?",
        "opcoes": {
            "a": "— Na escola do bairro vizinho, por exemplo, eles criaram o clube de leitura na sexta-feira e o empréstimo de livros dobrou em dois meses!",
            "b": "— Eu quero um clube de leitura porque gosto da cor azul.",
            "c": "— Se não tiver clube de leitura eu vou ficar de mal de todo mundo.",
            "d": "— Livro é uma palavra que tem cinco letras e duas sílabas.",
            "e": "— Ninguém sabe o que é uma biblioteca na nossa cidade."
        },
        "explicacao": "O argumento de exemplificação apoia a proposta mostrando um caso concreto e real que já deu certo na prática.",
        "tag": "argumento-por-exemplificacao-concreta"
    },
    {
        "num": 30, "nivel": "intermediario", "correta": "b",
        "enunciado": "Como o nervosismo natural antes de falar em público pode ser diminuído na preparação de um seminário?",
        "opcoes": {
            "a": "Deixando para ler o tema pela primeira vez cinco segundos antes de ir para a frente da sala.",
            "b": "Estudando bem o assunto, montando uma ficha de tópicos clara e ensaiando a explicação em voz alta em casa ou com o grupo antes do dia.",
            "c": "Falando de olhos fechados e virado para o quadro-negro.",
            "d": "Pedindo para o professor cancelar todas as apresentações do ano.",
            "e": "Tomando dez copos de refrigerante gelado correndo."
        },
        "explicacao": "A segurança na fala pública nasce do domínio do conteúdo e do ensaio prévio (controlando o tempo e a ordem das falas).",
        "tag": "preparacao-e-ensaio-para-reduzir-nervosismo"
    },
    {
        "num": 31, "nivel": "intermediario", "correta": "c",
        "enunciado": "Leia a anotação de Rafael enquanto ouvia o seminário sobre 'Reciclagem do Vidro':\n- Vidro: 100% reciclável.\n- Cuidado: embalar cacos para não ferir coletores.\n- Dúvida: espelho quebrado vai na coleta seletiva?\nPor que a anotação dele foi excelente?",
        "opcoes": {
            "a": "Porque ele copiou um poema rimado de quatro estrofes.",
            "b": "Porque ele não prestou atenção no grupo e inventou tudo sozinho.",
            "c": "Porque ele registrou em tópicos rápidos as duas ideias centrais da exposição e já formulou uma pergunta pertinente para o final.",
            "d": "Porque ele escreveu uma carta de reclamação para a fábrica de vidro.",
            "e": "Porque ele atrapalhou a fala de Beatriz gritando a dúvida no meio."
        },
        "explicacao": "A anotação usa frases curtas e palavras-chave para guardar o conteúdo principal e prepara uma participação inteligente para o momento de perguntas.",
        "tag": "analise-de-tomada-de-notas-exemplar"
    },
    {
        "num": 32, "nivel": "intermediario", "correta": "d",
        "enunciado": "Na conclusão do seminário, depois que todos os colegas do grupo falaram, como Sofia deve encerrar a participação da equipe?",
        "opcoes": {
            "a": "Sair correndo para a carteira no meio da última palavra sem olhar para ninguém.",
            "b": "Dizer 'Acabou, tchau!' e jogar a cartolina no chão.",
            "c": "Começar a ler todo o cartaz de novo desde o primeiro tópico.",
            "d": "Fazer uma frase curta resumindo a mensagem principal do trabalho, agradecer a atenção da turma e perguntar se alguém tem alguma dúvida.",
            "e": "Pedir desculpas por ter escolhido aquele tema de Ciências."
        },
        "explicacao": "O fechamento formal amarra a ideia central, agradece a escuta do público e abre o diálogo com a classe.",
        "tag": "fechamento-adequado-de-exposicao-oral"
    },
    {
        "num": 33, "nivel": "intermediario", "correta": "e",
        "enunciado": "Qual é a diferença entre usar um 'argumento baseado em dados de pesquisa' e dar apenas um 'palpite sem base' em um debate?",
        "opcoes": {
            "a": "O palpite sem base vale mais porque dá menos trabalho de pensar.",
            "b": "Os dados de pesquisa são proibidos nas conversas escolares.",
            "c": "Ambos têm exatamente a mesma força para convencer os ouvintes.",
            "d": "O argumento com dados usa rimas e o palpite usa gráficos.",
            "e": "O argumento com dados apoia-se em fatos comprováveis (ex: 'Segundo o IBGE...'), dando confiança; já o palpite é só um 'eu acho' sem provas."
        },
        "explicacao": "Citar fontes confiáveis, pesquisas ou fatos observáveis fortalece a argumentação e ajuda o grupo a tomar decisões melhores.",
        "tag": "argumento-com-dados-vs-palpite-sem-base"
    },
    {
        "num": 34, "nivel": "intermediario", "correta": "a",
        "enunciado": "Se durante o momento de perguntas um colega faz uma pergunta muito específica cujo número exato o seu grupo não encontrou na pesquisa, qual é a atitude mais honesta e madura?",
        "opcoes": {
            "a": "Elogiar a pergunta, explicar o que o grupo sabe e comprometer-se a pesquisar aquele dado para trazer na próxima aula.",
            "b": "Inventar um número falso qualquer na hora fingindo que tem certeza.",
            "c": "Ficar bravo com o colega por ter feito uma pergunta difícil.",
            "d": "Dizer que a pergunta é proibida e mandar o colega ficar quieto.",
            "e": "Sair da sala chorando e rasgar as fichas de apoio."
        },
        "explicacao": "Na ciência e na vida acadêmica, reconhecer com tranquilidade o que ainda precisa ser pesquisado demonstra honestidade intelectual e respeito ao público.",
        "tag": "postura-etica-diante-de-pergunta-nao-prevista"
    },
    {
        "num": 35, "nivel": "intermediario", "correta": "b",
        "enunciado": "Por que em uma exposição oral escolar é recomendável evitar gírias muito fechadas, mas também evitar palavras difíceis demais que nem o apresentador sabe o que significam?",
        "opcoes": {
            "a": "Porque o apresentador deve falar apenas por mímica sem usar a voz.",
            "b": "Porque o seminário pede equilíbrio: linguagem cuidada (adequada à escola), mas clara e compreensível para a turma de 5º ano.",
            "c": "Porque em seminários só é permitido falar em latim antigo.",
            "d": "Porque quanto menos os colegas entenderem, melhor foi o trabalho.",
            "e": "Porque gírias e palavras difíceis têm o mesmo significado no dicionário."
        },
        "explicacao": "A adequação linguística no seminário busca a clareza didática: um registro formal acessível, sem gírias excessivas e sem palavras ocas decoradas.",
        "tag": "adequacao-linguistica-no-seminario-escolar"
    },
    {
        "num": 36, "nivel": "intermediario", "correta": "c",
        "enunciado": "Em um debate regrado, Tiago percebeu que depois de ouvir os argumentos e dados apresentados pelo grupo de Helena, a ideia dela era realmente melhor para a escola do que a que ele pensava no começo. Mudar de ideia diante de bons argumentos é:",
        "opcoes": {
            "a": "Uma vergonha terrível que mostra fraqueza de caráter.",
            "b": "Proibido pelas regras da língua portuguesa.",
            "c": "Um sinal de inteligência, escuta aberta e maturidade democrática, pois o debate serve justamente para construir o melhor entendimento coletivo.",
            "d": "Um motivo para cancelar a aula e começar tudo do zero.",
            "e": "Um erro de ortografia na fala de Tiago."
        },
        "explicacao": "Debater não é uma guerra de teimosia; saber ouvir boas razões e aperfeiçoar ou mudar de opinião faz parte do crescimento intelectual e cidadão.",
        "tag": "maturidade-democratica-aprender-com-o-debate"
    },
    {
        "num": 37, "nivel": "intermediario", "correta": "d",
        "enunciado": "Quais conectivos orais ajudam o estudante a organizar uma explicação que tem DUAS razões a favor de uma ideia?",
        "opcoes": {
            "a": "'Nunca... e jamais...'",
            "b": "'Ontem... e ano passado...'",
            "c": "'Talvez não... mas quem sabe...'",
            "d": "'Em primeiro lugar... além disso (ou em segundo lugar)... por isso concluímos que...'",
            "e": "'Era uma vez... e viveram felizes para sempre.'"
        },
        "explicacao": "Organizadores como 'Em primeiro lugar', 'Além disso' e 'Por isso' guiam o ouvido do público, mostrando a soma dos argumentos até a conclusão.",
        "tag": "conectivos-organizadores-da-fala-argumentativa"
    },
    {
        "num": 38, "nivel": "intermediario", "correta": "e",
        "enunciado": "O que o ouvinte demonstra por meio de sinais silenciosos do corpo — como olhar para quem fala, balançar a cabeça positivamente quando entende e manter postura atenta na carteira?",
        "opcoes": {
            "a": "Que está com muita pressa para ir embora da escola.",
            "b": "Que discorda de tudo e quer interromper o colega.",
            "c": "Que não está ouvindo nenhuma palavra da explicação.",
            "d": "Que é o mediador oficial que controla o cronômetro.",
            "e": "Demonstra acolhimento e escuta ativa, encorajando o colega que está lá na frente a apresentar com mais calma e confiança."
        },
        "explicacao": "A atitude corporal da plateia também comunica: ouvintes atentos e acolhedores ajudam o colega expositor a vencer a timidez.",
        "tag": "papel-acolhedor-do-ouvinte-na-sala"
    },
    {
        "num": 39, "nivel": "intermediario", "correta": "a",
        "enunciado": "Qual é a diferença de objetivo entre o Seminário Expositivo e o Debate Regrado?",
        "opcoes": {
            "a": "O seminário busca ensinar um tema pesquisado; já o debate busca confrontar com respeito diferentes opiniões sobre um tema polêmico.",
            "b": "O seminário serve para brigar e o debate serve para cantar poemas.",
            "c": "O seminário é feito sem pesquisa e o debate é feito por uma pessoa sozinha.",
            "d": "No seminário ninguém pode usar cartazes e no debate é obrigatório ler textos gigantes.",
            "e": "Ambos são gêneros escritos em que ninguém usa a voz."
        },
        "explicacao": "Enquanto a exposição oral tem foco informativo e explicativo (divulgar um estudo), o debate regrado tem foco argumentativo e deliberativo.",
        "tag": "diferenca-seminario-expositivo-vs-debate-regrado"
    },
    {
        "num": 40, "nivel": "intermediario", "correta": "b",
        "enunciado": "Quando um aluno usa as mãos para mostrar o tamanho pequeno de uma semente de ipê enquanto explica a germinação, esse gesto é classificado como:",
        "opcoes": {
            "a": "Um defeito grave que deve ser proibido pelo professor.",
            "b": "Um gesto ilustrativo (recurso corporal) que trabalha junto com a palavra falada para tornar a explicação mais viva e concreta.",
            "c": "Uma rubrica escrita entre parênteses no quadro.",
            "d": "Um argumento de autoridade científica.",
            "e": "Uma interrupção do turno de fala da turma."
        },
        "explicacao": "Os gestos ilustrativos acompanham o discurso oral, ajudando os ouvintes a dimensionar formas, tamanhos e processos.",
        "tag": "funcao-do-gesto-ilustrativo-na-exposicao"
    },

    # ================= NÍVEL DIFÍCIL (q41 - q60) =================
    {
        "num": 41, "nivel": "dificil", "correta": "e",
        "enunciado": "Julia vai transformar este trecho em TÓPICOS para o cartaz:\n'O mico-leão-dourado vive na Mata Atlântica do Rio de Janeiro. Come frutas e insetos. Sua maior ameaça é o desmatamento.'\nQual opção cria o melhor cartaz?",
        "opcoes": {
            "a": "Copiar o parágrafo inteiro com as mesmas 46 palavras em letra cursiva bem pequena.",
            "b": "Escrever apenas a palavra 'Macaco' no meio da folha em branco.",
            "c": "Colocar uma receita de salada de frutas sem falar do animal.",
            "d": "Escrever informações contrárias ao texto, dizendo que ele vive na neve.",
            "e": "MICO-LEÃO-DOURADO: • Onde vive: Mata Atlântica (RJ). • Alimentação: Frutas e insetos. • Ameaça: Desmatamento."
        },
        "explicacao": "- **Etapa 1:** Identificam-se as três informações-chave do texto original: habitat, alimentação e ameaça.\n- **Etapa 2:** Converte-se o parágrafo corrido em três tópicos visuais curtos com marcadores em negrito, ideais para leitura rápida no cartaz.",
        "tag": "transformacao-de-paragrafo-em-topicos-de-cartaz"
    },
    {
        "num": 42, "nivel": "dificil", "correta": "a",
        "enunciado": "Analise a fala de Gabriel no debate:\n'— Defendo a ciclovia por dois motivos. Primeiro, 60 alunos disseram na pesquisa que viriam de bicicleta. Segundo, menos carros diminuem a fumaça. Portanto, a ciclovia traz segurança e saúde.'\nComo Gabriel estruturou seu raciocínio?",
        "opcoes": {
            "a": "Declarou sua ideia, sustentou-a com dois argumentos claros (pesquisa + saúde) e fechou com conclusão ('Portanto...').",
            "b": "Usou apenas ofensas pessoais contra os motoristas de carro sem dar nenhum dado.",
            "c": "Contou uma história de ficção sobre bicicletas voadoras sem relação com a escola.",
            "d": "Repetiu a mesma frase quatro vezes seguidas sem apresentar motivos.",
            "e": "Discordou da própria ideia no final da frase."
        },
        "explicacao": "- **Etapa 1:** Na abertura, Gabriel deixa clara a posição que defende (tese favorável à ciclovia).\n- **Etapa 2:** Em seguida, enumera dois argumentos verificáveis ('Primeiro... 60 alunos', 'Segundo... menos fumaça') e amarra a conclusão com 'Portanto'.",
        "tag": "anatomia-do-discurso-argumentativo-oral"
    },
    {
        "num": 43, "nivel": "dificil", "correta": "b",
        "enunciado": "No debate, Clara respondeu a Gabriel:\n'— Gabriel trouxe um dado importante sobre os 60 alunos. Concordo que a ciclovia é ótima, mas precisamos manter também a vaga para a van das crianças pequenas.'\nQue estratégia Clara utilizou?",
        "opcoes": {
            "a": "Ignorou tudo o que Gabriel disse e gritou com o mediador.",
            "b": "Reconheceu com respeito o argumento de Gabriel e somou uma necessidade nova (a vaga da van) para melhorar a solução.",
            "c": "Atacou Gabriel pessoalmente dizendo que ele não sabe andar de bicicleta.",
            "d": "Mudou o assunto do debate para falar sobre o cardápio do almoço.",
            "e": "Repetiu exatamente as mesmas palavras de Gabriel sem acrescentar nada."
        },
        "explicacao": "- **Etapa 1:** Clara demonstra escuta ativa ao citar e validar o argumento do colega ('Gabriel trouxe um dado importante... Eu concordo que...').\n- **Etapa 2:** A partir do conectivo 'mas', ela introduz um ponto complementar relevante (acessibilidade da van), elevando a qualidade da decisão coletiva.",
        "tag": "estrategia-de-concessao-e-contra-argumentacao-respeitosa"
    },
    {
        "num": 44, "nivel": "dificil", "correta": "c",
        "enunciado": "Observe dois apresentadores:\nAluno A: Fica de costas, com a folha na frente da boca, lendo baixinho.\nAluno B: Fica ao lado do cartaz, usa a ficha só para palavras-chave, projeta a voz e olha para a turma.\nPor que o Aluno B comunica muito melhor?",
        "opcoes": {
            "a": "Porque o Aluno B decorou o dicionário inteiro sem entender o tema.",
            "b": "Porque o Aluno A falou alto demais e assustou a primeira fila.",
            "c": "Porque o Aluno B deixa o cartaz visível, libera a passagem do som da voz (sem papel na frente da boca) e mantém o vínculo visual com o público.",
            "d": "Porque em seminários é proibido usar fichas de palavras-chave.",
            "e": "Porque o Aluno B não estudou nada antes da aula."
        },
        "explicacao": "- **Etapa 1:** O Aluno A bloqueia a própria voz com a folha e rompe o contato com os ouvintes.\n- **Etapa 2:** O Aluno B domina o espaço (ao lado do cartaz), os recursos vocais (projeção limpa) e os recursos visuais/corporais (olhar para a turma).",
        "tag": "analise-comparativa-postura-e-projecao-vocal"
    },
    {
        "num": 45, "nivel": "dificil", "correta": "d",
        "enunciado": "Durante um debate acalorado, dois estudantes começam a falar juntos em voz alta, interrompendo um ao outro. Qual intervenção o MEDIADOR deve fazer imediatamente?",
        "opcoes": {
            "a": "Gritar mais alto que os dois e expulsar toda a turma da sala.",
            "b": "Abandonar a mesa de mediação e deixar que vença quem gritar mais.",
            "c": "Cancelar o tema e mandar todos copiarem páginas de gramática.",
            "d": "Pedir silêncio com calma, relembrar a regra dos turnos de fala, garantir que o primeiro conclua seu tempo e depois passar a vez ao segundo.",
            "e": "Dar razão apenas para o seu melhor amigo sem ouvir o outro lado."
        },
        "explicacao": "- **Etapa 1:** O papel central do mediador é preservar as regras democráticas do diálogo e a escuta mútua.\n- **Etapa 2:** Com serenidade e firmeza, ele restabelece um único turno de fala por vez e assegura que ambos tenham o mesmo tempo no relógio.",
        "tag": "intervencao-do-mediador-em-sobreposicao-de-vozes"
    },
    {
        "num": 46, "nivel": "dificil", "correta": "e",
        "enunciado": "Compare a fala do mesmo aluno em dois momentos:\n1 (No pátio): '— Cara, o trabalho das aranhas ficou massa!'\n2 (No seminário): '— Descobrimos que as aranhas são fundamentais para o equilíbrio ecológico porque controlam os insetos.'\nO que essa mudança demonstra?",
        "opcoes": {
            "a": "Que o aluno mentiu no Momento 1 e disse a verdade apenas no Momento 2.",
            "b": "Que é proibido conversar com amigos no pátio da escola.",
            "c": "Que o aluno esqueceu como se fala português durante o seminário.",
            "d": "Que a palavra 'aranha' muda de significado quando estamos no pátio.",
            "e": "Que o aluno sabe adequar a fala à situação: usa conversa informal com o amigo no pátio e linguagem formal clara no seminário."
        },
        "explicacao": "- **Etapa 1:** No pátio (interação privada entre pares), a gíria afetiva ('Cara... ficou massa') é perfeitamente natural.\n- **Etapa 2:** No seminário (gênero oral público de estudo), o aluno ajusta conscientemente o vocabulário e a construção da frase para o registro acadêmico escolar.",
        "tag": "adequacao-de-registro-oral-recreio-vs-seminario"
    },
    {
        "num": 47, "nivel": "dificil", "correta": "a",
        "enunciado": "Um grupo vai apresentar um seminário de 12 minutos com 3 integrantes (Pedro, Sofia e Lucas). Como eles devem planejar o tempo antes da apresentação?",
        "opcoes": {
            "a": "Dividir 3 minutos para cada integrante apresentar sua parte e reservar os últimos 3 minutos para responder às perguntas da turma.",
            "b": "Deixar Pedro falar durante 11 minutos e 50 segundos e dar 5 segundos para Sofia e Lucas.",
            "c": "Falar tudo em 1 minuto correndo e ficar 11 minutos olhando para o teto em silêncio.",
            "d": "Não controlar o tempo e falar durante duas horas seguidas.",
            "e": "Usar os 12 minutos apenas para colar o cartaz na lousa com fita adesiva."
        },
        "explicacao": "- **Etapa 1:** A gestão do tempo faz parte do planejamento de qualquer exposição oral pública.\n- **Etapa 2:** Distribuir equitativamente os minutos entre os expositores e guardar uma margem final para perguntas garante equilíbrio e participação da classe.",
        "tag": "planejamento-e-gestao-do-tempo-no-seminario"
    },
    {
        "num": 48, "nivel": "dificil", "correta": "b",
        "enunciado": "Analise três ideias sobre 'Reduzir copos plásticos na escola':\n1. 'Acho o copo branco feio.'\n2. 'Gastamos 500 copos por dia, que levam séculos para se decompor.'\n3. 'Se cada aluno trouxer sua garrafinha, reduziremos esse lixo.'\nQuais são os argumentos mais fortes?",
        "opcoes": {
            "a": "Apenas o argumento 1, pois a beleza do copo é o dado mais científico.",
            "b": "Os itens 2 e 3, pois o 2 comprova o tamanho do problema com números, e o 3 apresenta uma solução prática.",
            "c": "Nenhum dos três, pois copos plásticos evaporam no ar em cinco minutos.",
            "d": "Apenas o argumento 1 e o 2, pois o 3 não propõe nenhuma ação.",
            "e": "Todos os três são palpites sem relação com o meio ambiente."
        },
        "explicacao": "- **Etapa 1:** O item 1 é apenas gosto subjetivo ('acho feio'), tendo baixo poder de convencimento coletivo.\n- **Etapa 2:** O item 2 traz evidência quantitativa e ambiental (500 copos/dia + séculos na natureza) e o item 3 aponta a solução concreta (garrafinha individual).",
        "tag": "avaliacao-da-forca-dos-argumentos"
    },
    {
        "num": 49, "nivel": "dificil", "correta": "c",
        "enunciado": "Leia o trecho da fala de Mariana no seminário:\n'— Muitas pessoas pensam que os morcegos são todos perigosos. PORÉM, das mais de mil espécies existentes no mundo, a imensa maioria alimenta-se apenas de frutas, néctar ou insetos, ajudando a plantar florestas!' \nQual é o efeito do conectivo 'PORÉM' pronunciado com destaque?",
        "opcoes": {
            "a": "Confirmar que todos os morcegos do mundo são perigosos.",
            "b": "Indicar que Mariana terminou o seminário e vai sentar.",
            "c": "Quebrar um preconceito comum do público, introduzindo a informação científica verdadeira que contrasta com o medo popular.",
            "d": "Mostrar que os morcegos são aves que cantam de manhã.",
            "e": "Explicar em que ano os morcegos foram descobertos."
        },
        "explicacao": "- **Etapa 1:** Mariana parte do senso comum dos ouvintes ('Muitas pessoas pensam que...').\n- **Etapa 2:** O conectivo adversativo 'Porém', dito com ênfase, introduz a virada científica que desfaz o mito e mostra o papel ecológico dos morcegos.",
        "tag": "uso-oral-de-conectivo-para-desfazer-mito-cientifico"
    },
    {
        "num": 50, "nivel": "dificil", "correta": "d",
        "enunciado": "Após assistir a três seminários da turma, o professor pediu que os alunos fizessem uma avaliação construtiva dos colegas. Qual dos comentários abaixo é um feedback (retorno) realmente construtivo e respeitoso?",
        "opcoes": {
            "a": "— O grupo do Tiago foi péssimo e ninguém gostou de nada!",
            "b": "— Eu não prestei atenção, mas acho que estava tudo errado.",
            "c": "— O cartaz tinha uma manchinha no canto, então o trabalho não valeu nada.",
            "d": "— O grupo explicou bem os dados e fez um ótimo cartaz! Na próxima vez, o Tiago pode falar um pouco mais devagar e olhar mais para a turma.",
            "e": "— Foi perfeito e ninguém no mundo precisa melhorar nunca."
        },
        "explicacao": "- **Etapa 1:** O comentário construtivo começa valorizando os pontos fortes reais do trabalho (explicação dos dados e qualidade do cartaz).\n- **Etapa 2:** Em seguida, aponta com delicadeza e precisão o que pode ser aperfeiçoado na próxima oportunidade (ritmo da fala e direção do olhar).",
        "tag": "feedback-construtivo-e-respeitoso-entre-colegas"
    },
    {
        "num": 51, "nivel": "dificil", "correta": "e",
        "enunciado": "Como podemos transformar esta anotação rápida tomada durante o seminário:\n'Mata Atlântica -> antes: 15% do território do Brasil -> hoje: resta cerca de 12% da mata original -> urgente reflorestar'\nem uma frase completa para o relatório de estudo?",
        "opcoes": {
            "a": "A Mata Atlântica aumentou de 12% para 15% ontem à tarde.",
            "b": "Não existe mais nenhuma árvore da Mata Atlântica no Brasil.",
            "c": "Antes tinha 15% e hoje tem 12%, então não precisa fazer nada.",
            "d": "Mata Atlântica 15% 12% urgente reflorestar ponto final.",
            "e": "A Mata Atlântica, que cobria 15% do Brasil, hoje conserva cerca de 12% da mata original, tornando urgente o reflorestamento."
        },
        "explicacao": "- **Etapa 1:** Na tomada de notas, usamos setas ('->') e fragmentos rápidos para acompanhar a velocidade da fala.\n- **Etapa 2:** Depois da aula, expandimos os tópicos em um período completo, coeso e bem pontuado para consolidar o estudo.",
        "tag": "expansao-de-notas-de-aula-em-frase-completa"
    },
    {
        "num": 52, "nivel": "dificil", "correta": "a",
        "enunciado": "Em uma entrevista oral feita pelos alunos com a merendeira da escola (Dona Helena), qual postura do entrevistador demonstra preparo e escuta ativa?",
        "opcoes": {
            "a": "Levar um roteiro de perguntas, olhar para a entrevistada, ouvir cada resposta até o fim sem cortá-la e fazer perguntas a partir do que ela contou.",
            "b": "Fazer uma pergunta e sair andando enquanto Dona Helena ainda está respondendo.",
            "c": "Ler a próxima pergunta do papel sem nem ouvir que ela já tinha acabado de responder aquilo.",
            "d": "Interromper a entrevistada para contar o que o próprio aluno almoçou no domingo.",
            "e": "Fazer perguntas ofensivas tentando deixar a entrevistada sem graça."
        },
        "explicacao": "- **Etapa 1:** A entrevista oral apoia-se em um roteiro prévio, mas é um diálogo vivo.\n- **Etapa 2:** Ouvir atentamente a resposta evita repetir perguntas já respondidas e permite aproveitar histórias interessantes que surgem na conversa.",
        "tag": "postura-e-escuta-ativa-na-entrevista-oral"
    },
    {
        "num": 53, "nivel": "dificil", "correta": "b",
        "enunciado": "Para explicar à turma um número muito grande durante o seminário — 'O Brasil produz cerca de 80 milhões de toneladas de lixo por ano' —, que recurso oral deixa esse dado mais fácil de a turma imaginar?",
        "opcoes": {
            "a": "Repetir o número 'oitenta milhões' dez vezes seguidas bem rápido.",
            "b": "Criar uma comparação visual próxima da realidade: 'Isso equivale a encher mais de mil estádios de futebol inteiros até a borda todo ano!'.",
            "c": "Escrever o número com trinta zeros errados na lousa sem explicar nada.",
            "d": "Pular esse dado porque números não podem ser falados em voz alta.",
            "e": "Dizer que 80 milhões é o mesmo que duas sacolas pequenas de supermercado."
        },
        "explicacao": "- **Etapa 1:** Números na casa dos milhões são abstratos para o ouvinte acompanhar apenas pelo som.\n- **Etapa 2:** Traduzir a grandeza numérica em uma comparação concreta (estádios cheios) ajuda o público a visualizar a dimensão real do fato.",
        "tag": "uso-de-comparacao-concreta-na-exposicao-oral"
    },
    {
        "num": 54, "nivel": "dificil", "correta": "c",
        "enunciado": "Compare o uso da argumentação em dois momentos estudados no 5º ano:\n1. Na Carta de Solicitação escrita (Cap. 13).\n2. No Debate Regrado oral (Cap. 19).\nO que eles têm em comum e o que têm de diferente?",
        "opcoes": {
            "a": "Ambos são poemas rimados sem argumentos e sem público real.",
            "b": "A carta usa gritos e o debate usa selos e envelopes dos correios.",
            "c": "Ambos pedem argumentos baseados em fatos e respeito; porém, na carta o texto é revisado no papel, e no debate a resposta é falada ao vivo.",
            "d": "Na carta é proibido pedir melhorias e no debate é proibido dar opinião.",
            "e": "Nenhum dos dois pertence à disciplina de Língua Portuguesa."
        },
        "explicacao": "- **Etapa 1:** A base cidadã e argumentativa (apresentar razões lógicas, dados e respeito) é comum aos dois gêneros.\n- **Etapa 2:** O meio de circulação difere: a carta permite revisão escrita antes do envio; o debate exige escuta imediata e resposta oral em tempo real.",
        "tag": "comparacao-argumentacao-escrita-vs-argumentacao-oral"
    },
    {
        "num": 55, "nivel": "dificil", "correta": "d",
        "enunciado": "Durante a exposição oral, Beatriz apontou para um gráfico de colunas no cartaz e disse:\n'— Como vocês podem ver aqui na coluna azul mais alta, o mês de janeiro teve o maior volume de chuvas, chegando a 300 milímetros, enquanto em julho, na coluna amarela baixinha, choveu apenas 20 milímetros.'\nQual habilidade Beatriz demonstrou?",
        "opcoes": {
            "a": "Escondeu o gráfico para que ninguém visse as cores.",
            "b": "Inventou números diferentes dos que estavam desenhados no cartaz.",
            "c": "Ficou de costas lendo um texto longo sem relação com a chuva.",
            "d": "Articulou perfeitamente a fala explicativa, o gesto indicativo e a leitura visual do gráfico (cores, altura das colunas e valores) para a turma.",
            "e": "Fez uma peça de teatro dramático fingindo que era uma nuvem."
        },
        "explicacao": "- **Etapa 1:** Em vez de apenas dizer 'olhem o gráfico aí', Beatriz guiou o olhar dos colegas pelas cores ('coluna azul mais alta', 'coluna amarela baixinha').\n- **Etapa 2:** Ao mesmo tempo, interpretou oralmente o contraste entre o mês mais chuvoso (300 mm) e o mais seco (20 mm).",
        "tag": "articulacao-entre-fala-gesto-e-leitura-de-grafico"
    },
    {
        "num": 56, "nivel": "dificil", "correta": "e",
        "enunciado": "Em uma assembleia de turma para decidir o tema da Feira Cultural, três grupos apresentaram propostas diferentes com ótimos argumentos. Como o mediador pode conduzir a etapa final para chegar a uma decisão justa?",
        "opcoes": {
            "a": "Escolher sozinho o tema que ele prefere e ignorar a turma.",
            "b": "Deixar a turma sem tema nenhum porque houve mais de uma ideia.",
            "c": "Dar o prêmio para quem falou mais alto sem respeitar a vez.",
            "d": "Cancelar a Feira Cultural por causa das opiniões diferentes.",
            "e": "Resumir os pontos fortes das propostas, ver se é possível unir ideias e realizar uma votação democrática com a turma.",
        },
        "explicacao": "- **Etapa 1:** O debate público na escola prepara para a deliberação coletiva.\n- **Etapa 2:** O mediador sintetiza os argumentos ouvidos, busca pontos de união entre as propostas e conduz a decisão pelo voto democrático da maioria, respeitando a todos.",
        "tag": "fechamento-deliberativo-sintese-e-votacao-democratica"
    },
    {
        "num": 57, "nivel": "dificil", "correta": "a",
        "enunciado": "Leia a frase de um estudante no seminário:\n'— Então, tipo assim, as abelhas, né, elas vão lá na flor, tipo assim, e pegam o negócio amarelo, né, que esqueci o nome, aí leva pra outra flor, né.'\nComo essa mesma explicação fica quando planejada e ensaiada com vocabulário adequado ao 5º ano?",
        "opcoes": {
            "a": "— Ao visitarem as flores em busca de néctar, as abelhas transportam os grãos de pólen de uma planta para outra, realizando a polinização.",
            "b": "— Tipo assim, o negócio amarelo da flor vai voando sozinho, né.",
            "c": "— As abelhas não gostam de flores e nunca saem da colmeia.",
            "d": "— Né, tipo assim, polinização é um negócio amarelo, né.",
            "e": "— É proibido falar sobre abelhas na aula de Ciências."
        },
        "explicacao": "- **Etapa 1:** Na fala improvisada sem preparo, o excesso de 'tipo assim' e 'né' e a falta do termo preciso ('negócio amarelo') prejudicam a clareza.\n- **Etapa 2:** Com estudo prévio e ficha de apoio, o aluno substitui os vícios de linguagem pelos conceitos corretos ('néctar', 'pólen', 'polinização').",
        "tag": "reescrita-e-replanejamento-de-fala-com-vicios-orais"
    },
    {
        "num": 58, "nivel": "dificil", "correta": "b",
        "enunciado": "Por que Aristóteles afirmava que a 'credibilidade de quem fala' (mostrar que estudou com seriedade, que fala a verdade e respeita os ouvintes) é tão importante quanto o próprio argumento?",
        "opcoes": {
            "a": "Porque se a pessoa usar um chapéu bonito ela pode mentir à vontade.",
            "b": "Porque o público confia muito mais nas explicações de quem demonstra preparo, honestidade com os dados e respeito por quem está ouvindo.",
            "c": "Porque apenas reis e imperadores têm permissão para falar em público.",
            "d": "Porque não precisamos pesquisar nada se falarmos com voz grossa.",
            "e": "Porque na Grécia Antiga ninguém apresentava argumentos lógicos."
        },
        "explicacao": "- **Etapa 1:** A comunicação oral não é feita apenas de frases soltas no ar; ela envolve a relação de confiança entre quem fala e quem ouve.\n- **Etapa 2:** Quando a turma percebe que o colega pesquisou de verdade e trata a todos com respeito, sua palavra ganha força e credibilidade.",
        "tag": "credibilidade-do-orador-preparo-e-respeito"
    },
    {
        "num": 59, "nivel": "dificil", "correta": "c",
        "enunciado": "Ao planejar um seminário em grupo, qual checklist de 4 passos garante que a equipe estará 100% pronta no dia da apresentação?",
        "opcoes": {
            "a": "1) Não ler o texto; 2) Fazer o cartaz no recreio; 3) Ler de costas; 4) Não responder perguntas.",
            "b": "1) Decorar sem entender; 2) Gritar na sala; 3) Esconder o rosto; 4) Cortar a fala do colega.",
            "c": "1) Pesquisar e dividir subtemas; 2) Montar cartaz com tópicos e imagens; 3) Criar fichas de apoio; 4) Ensaiar voz, olhar e tempo.",
            "d": "1) Comprar cartolina; 2) Deixar tudo para um único aluno fazer; 3) Faltar no dia; 4) Pedir nota dez.",
            "e": "1) Copiar dez páginas; 2) Ler baixinho; 3) Olhar para o chão; 4) Sair correndo."
        },
        "explicacao": "- **Etapa 1:** Os passos 1, 2 e 3 garantem o domínio do conteúdo e a qualidade dos materiais visuais e de consulta.\n- **Etapa 2:** O passo 4 (ensaio coletivo de voz, postura e tempo) transforma a pesquisa escrita em uma excelente exposição oral.",
        "tag": "checklist-completo-de-preparacao-de-seminario"
    },
    {
        "num": 60, "nivel": "dificil", "correta": "d",
        "enunciado": "Qual alternativa resume o valor do eixo da Oralidade Pública (seminários, entrevistas e debates) na formação dos estudantes do 5º ano?",
        "opcoes": {
            "a": "Ensinar a falar sem parar para não deixar ninguém mais dar opinião.",
            "b": "Mostrar que a língua falada não tem regras nem importância na escola.",
            "c": "Servir apenas para dar nota em quem tem menos vergonha de falar.",
            "d": "Desenvolver a capacidade de explicar temas com clareza, escutar o outro com atenção, respeitar turnos de fala e argumentar com respeito.",
            "e": "Substituir completamente a leitura de livros e a escrita de textos."
        },
        "explicacao": "- **Etapa 1:** No plano acadêmico, a exposição oral ensina a organizar, sintetizar e comunicar o saber científico com clareza.\n- **Etapa 2:** No plano humano e cidadão, a escuta atenta e o debate regrado formam cidadãos capazes de dialogar, argumentar e conviver em democracia.",
        "tag": "sintese-geral-oralidade-publica-escuta-e-argumentacao"
    }
]

def format_question(q):
    num_str = f"{q['num']:02d}"
    tag_line = f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: EF15LP09 | dificuldade: {q['nivel']} | objeto: oralidade-exposicao-debate-escuta-argumentacao -->"
    lines = [
        tag_line,
        f"### Questão {num_str}",
        "",
        f"{q['enunciado']}",
        ""
    ]
    for letter in ["a", "b", "c", "d", "e"]:
        lines.append(f"{letter}) {q['opcoes'][letter]}")
    lines.extend([
        "",
        f"> **Gabarito:** {q['correta'].upper()}",
        ">",
        f"> **Resolução:** Alternativa ({q['correta'].upper()}). {q['explicacao']}",
        "",
        "---",
        ""
    ])
    return "\n".join(lines)

def main():
    content = [FRONTMATTER]
    
    content.append("## Nível Básico (Questões 01 a 20)\n")
    for q in QUESTIONS[:20]:
        content.append(format_question(q))
        
    content.append("## Nível Intermediário (Questões 21 a 40)\n")
    for q in QUESTIONS[20:40]:
        content.append(format_question(q))
        
    content.append("## Nível Difícil (Questões 41 a 60)\n")
    for q in QUESTIONS[40:60]:
        content.append(format_question(q))
        
    content.append("## Referências\n")
    content.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    content.append("- DOLZ, Joaquim; SCHNEUWLY, Bernard. Gêneros Orais e Escritos na Escola. Campinas: Mercado de Letras, 2004.")
    content.append("- MARCUSCHI, Luiz Antônio. Da Fala para a Escrita: Atividades de Retextualização. 10. ed. São Paulo: Cortez, 2010.")
        
    full_text = "\n".join(content)
    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(full_text)
        
    print(f"--> Rascunho salvo em: {TEMP_DRAFT}")
    cmd = [sys.executable, "validador_educamob.py", TEMP_DRAFT, TARGET_PATH]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    if res.returncode != 0:
        sys.exit(res.returncode)
    else:
        if os.path.exists(TEMP_DRAFT):
            os.remove(TEMP_DRAFT)

if __name__ == "__main__":
    main()
