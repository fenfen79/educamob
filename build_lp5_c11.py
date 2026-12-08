# -*- coding: utf-8 -*-
import os
import subprocess
import sys
from collections import Counter
import difflib
import re

DESTINO = os.path.join(
    "content", "fundamental-1", "5-ano", "lingua-portuguesa",
    "cap-11-textos-jornalisticos-midiaticos", "ebooks",
    "ef05lp09-ef05lp10-generos-jornalisticos-exercicios.md"
)
TEMP_DRAFT = "temp_draft.md"

HABILIDADE = "EF05LP09"
OBJETO_SLUG = "campo-jornalistico-noticia-reportagem-entrevista"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Leitura/escuta (compartilhada e autônoma)"
objeto_de_conhecimento: "Campo Jornalístico: Notícia, Reportagem, Entrevista e Mídias Digitais"
habilidades: "EF15LP08, EF05LP09, EF05LP10, EF05LP15"
ebook_fonte: "ef05lp09-ef05lp10-generos-jornalisticos.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Campo Jornalístico: Notícia, Reportagem, Entrevista e Mídias Digitais
"""

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Qual é o principal objetivo de uma notícia publicada em um jornal ou portal da internet?",
        "a": "Informar os leitores sobre um acontecimento real, recente e de interesse da comunidade.",
        "b": "Contar uma história inventada sobre dragões e castelos mágicos.",
        "c": "Ensinar passo a passo como preparar um bolo de cenoura.",
        "d": "Escrever um poema com rimas sobre os sentimentos do autor.",
        "e": "Vender brinquedos usados para os colegas da escola.",
        "res": "Alternativa (A). A notícia tem a função social de relatar fatos reais, novos e importantes para as pessoas de forma clara e direta."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Como se chama o título principal de uma notícia, escrito em letras grandes para chamar a atenção do leitor?",
        "a": "Legenda.",
        "b": "Manchete.",
        "c": "Estrofe.",
        "d": "Rodapé.",
        "e": "Sumário.",
        "res": "Alternativa (B). A manchete é o título em destaque no alto da página que anuncia o fato principal da notícia."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Nas notícias, qual é o nome da frase curta que fica logo abaixo da manchete e completa a ideia do título?",
        "a": "Moral da história.",
        "b": "Bibliografia.",
        "c": "Linha-fina (ou subtítulo).",
        "d": "Vocativo.",
        "e": "Refrão.",
        "res": "Alternativa (C). A linha-fina (ou subtítulo) aparece logo abaixo da manchete para acrescentar uma informação importante antes do texto começar."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "O primeiro parágrafo da notícia, que resume o acontecimento principal, recebe o nome jornalístico de:",
        "a": "Desfecho.",
        "b": "Rima.",
        "c": "Prefácio.",
        "d": "Lead (ou lide).",
        "e": "Glossário.",
        "res": "Alternativa (D). O lead é o primeiro parágrafo da notícia e entrega logo de início o resumo completo do fato."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Quais são as seis perguntas básicas que o primeiro parágrafo (lead) de uma boa notícia costuma responder?",
        "a": "Quanto custa? Quem comprou? Qual a cor? Qual o peso? Onde vende? Tem troco?",
        "b": "Era uma vez? Quem casou? Quem chorou? Qual a rima? Qual o verso? Fim?",
        "c": "Qual a nota? Qual a prova? Quem faltou? Que horas toca o sinal? Tem recreio? Qual a sala?",
        "d": "Quem cantou? Qual a música? Qual o instrumento? Onde é o show? Tem ingresso? Qual o palco?",
        "e": "O quê? Quem? Onde? Quando? Como? Por quê?",
        "res": "Alternativa (E). Essas seis perguntas garantem que o leitor saiba exatamente o que aconteceu, com quem, onde, quando, como e por qual motivo."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Em qual tempo verbal os verbos das manchetes de jornal costumam ser escritos para dar ideia de que o fato é atual?",
        "a": "No presente (ex.: 'Cientistas descobrem nova espécie').",
        "b": "Sempre no futuro distante.",
        "c": "Apenas com verbos terminados em -ria.",
        "d": "Sem nenhum verbo na frase.",
        "e": "No tempo de mil anos atrás.",
        "res": "Alternativa (A). O jornalismo usa verbos no presente nas manchetes para aproximar o acontecimento do momento da leitura."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Qual gênero jornalístico é mais longo que a notícia e investiga a fundo as causas e vários lados de um tema?",
        "a": "Bilhete escolar.",
        "b": "Reportagem.",
        "c": "Lista de compras.",
        "d": "Bula de remédio.",
        "e": "Receita culinária.",
        "res": "Alternativa (B). A reportagem aprofunda um assunto com pesquisas, dados, fotos, gráficos e entrevistas com vários especialistas."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Como se chama o gênero jornalístico feito em formato de conversa, com perguntas do repórter e respostas de um convidado?",
        "a": "Fábula.",
        "b": "Notícia curta.",
        "c": "Entrevista.",
        "d": "Verbete de dicionário.",
        "e": "Cardápio.",
        "res": "Alternativa (C). A entrevista organiza-se em turnos de perguntas feitas pelo jornalista e respostas dadas pelo entrevistado."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "O que são as chamadas 'fake news' que circulam na internet e nas redes sociais?",
        "a": "Notícias verdadeiras escritas em inglês.",
        "b": "Jornais impressos vendidos nas bancas de revista.",
        "c": "Reportagens científicas feitas por universidades.",
        "d": "Notícias falsas e boatos inventados para enganar as pessoas.",
        "e": "Avisos oficiais da direção da escola.",
        "res": "Alternativa (D). 'Fake news' significa notícias falsas: são mentiras criadas de propósito para confundir, assustar ou enganar o público."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Qual sinal gráfico o jornalista usa no corpo da notícia para mostrar exatamente a fala de uma testemunha ou especialista?",
        "a": "Ponto de interrogação.",
        "b": "Reticências.",
        "c": "Ponto e vírgula.",
        "d": "Parênteses vazios.",
        "e": "Aspas (ou travessão de diálogo).",
        "res": "Alternativa (E). As aspas (e também o travessão) marcam que aquela frase foi dita exatamente com as palavras da pessoa entrevistada."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Como se chama o texto curto colocado logo abaixo de uma fotografia no jornal para explicar quem está na imagem e onde ela foi tirada?",
        "a": "Legenda da foto.",
        "b": "Manchete principal.",
        "c": "Índice do caderno.",
        "d": "Assinatura do leitor.",
        "e": "Cabeçalho da página.",
        "res": "Alternativa (A). Toda foto jornalística vem acompanhada de uma legenda explicativa e do nome do fotógrafo."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Na frase da notícia: 'Os bombeiros apagaram o incêndio ontem à noite no centro da cidade', qual parte responde à pergunta QUANDO?",
        "a": "Os bombeiros.",
        "b": "Ontem à noite.",
        "c": "No centro da cidade.",
        "d": "Apagaram o incêndio.",
        "e": "Da cidade.",
        "res": "Alternativa (B). A expressão 'ontem à noite' informa o momento em que o fato aconteceu, respondendo à pergunta 'Quando?'."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Qual expressão indica o LUGAR (ONDE) em 'A feira de livros aconteceu no ginásio municipal durante o domingo'?",
        "a": "A feira de livros.",
        "b": "Durante o domingo.",
        "c": "No ginásio municipal.",
        "d": "Aconteceu.",
        "e": "De livros.",
        "res": "Alternativa (C). A expressão 'no ginásio municipal' indica o lugar onde o acontecimento ocorreu."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Quando uma reportagem usa texto escrito, fotos, gráficos coloridos e mapas ao mesmo tempo, dizemos que ela usa:",
        "a": "Apenas letras sem figuras.",
        "b": "Uma linguagem secreta que ninguém lê.",
        "c": "Rimas poéticas de canção.",
        "d": "Várias linguagens juntas (recursos visuais e texto escrito).",
        "e": "Somente números de telefone.",
        "res": "Alternativa (D). A reportagem moderna combina diferentes formas de comunicar (palavras, fotos, gráficos e mapas), o que chamamos de multissemiose."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "O que devemos fazer antes de compartilhar no celular uma mensagem alarmante que acabamos de receber?",
        "a": "Enviar rápido para todos os grupos sem ler.",
        "b": "Acreditar nela só porque tem emojis de sirene.",
        "c": "Apagar o nome do jornal e inventar outro final.",
        "d": "Compartilhar primeiro e perguntar depois se é verdade.",
        "e": "Conferir se a informação é verdadeira em jornais e sites confiáveis.",
        "res": "Alternativa (E). A atitude responsável na internet exige checar a fonte e verificar se a notícia existe em veículos sérios antes de repassar."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Em uma entrevista escrita, para que serve o primeiro parágrafo que vem antes das perguntas e respostas?",
        "a": "Para apresentar quem é o entrevistado, sua profissão e o assunto da conversa.",
        "b": "Para contar o final de um filme de terror.",
        "c": "Para ensinar regras de acentuação gráfica.",
        "d": "Para listar o preço dos jornais da banca.",
        "e": "Para esconder o nome da pessoa entrevistada.",
        "res": "Alternativa (A). A introdução da entrevista situa o leitor sobre quem vai falar e por que o conhecimento daquela pessoa é importante."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Qual das frases abaixo mostra um FATO que pode ser comprovado em uma notícia?",
        "a": "O campeonato escolar foi o evento mais lindo do universo.",
        "b": "O campeonato escolar reuniu duzentos alunos no sábado de manhã.",
        "c": "Eu acho que o uniforme azul é muito mais bonito que o branco.",
        "d": "O jogo de ontem foi cansativo e sem graça.",
        "e": "Na minha opinião, todos deveriam jogar apenas vôlei.",
        "res": "Alternativa (B). A quantidade de alunos (duzentos) e o dia (sábado de manhã) são dados reais que qualquer pessoa pode conferir."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Assinale a alternativa em que o autor expressa apenas seu gosto pessoal (uma OPINIÃO) sobre um evento:",
        "a": "A biblioteca municipal abriu às oito horas da manhã.",
        "b": "Foram doados trezentos livros novos para a escola.",
        "c": "Eu achei a pintura nova da biblioteca maravilhosa e alegre.",
        "d": "O prédio da biblioteca fica na rua principal do bairro.",
        "e": "A reforma durou quinze dias no mês de julho.",
        "res": "Alternativa (C). A expressão 'Eu achei' e os adjetivos 'maravilhosa e alegre' mostram o gosto pessoal de quem está falando."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "O direito que todo cidadão tem de dar sua opinião e fazer críticas respeitosas em um país democrático chama-se:",
        "a": "Notícia falsa.",
        "b": "Pirâmide invertida.",
        "c": "Discurso de ódio.",
        "d": "Liberdade de expressão.",
        "e": "Linha-fina.",
        "res": "Alternativa (D). A liberdade de expressão garante que possamos manifestar ideias e críticas com respeito à dignidade das outras pessoas."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Por que o repórter escreve a notícia na 3ª pessoa ('ele', 'eles', 'a prefeitura') em vez de usar a 1ª pessoa ('eu acho')?",
        "a": "Porque o repórter não sabe escrever a palavra eu.",
        "b": "Para deixar o texto parecido com um diário secreto.",
        "c": "Para inventar personagens mágicos na notícia.",
        "d": "Porque é proibido usar verbos em jornais.",
        "e": "Para manter o relato objetivo e focado nos fatos, sem misturar seus sentimentos pessoais.",
        "res": "Alternativa (E). O uso da 3ª pessoa ajuda o jornalismo informativo a relatar o acontecimento com imparcialidade e foco nos fatos."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que dizemos que a notícia é organizada no formato de uma 'Pirâmide Invertida'?",
        "a": "Porque as informações mais importantes vêm logo no começo (no topo) e os detalhes menores ficam para o final.",
        "b": "Porque o texto é impresso de cabeça para baixo no papel do jornal.",
        "c": "Porque o leitor deve começar a ler pela última linha da página.",
        "d": "Porque a notícia fala apenas sobre as pirâmides antigas.",
        "e": "Porque o mistério principal só é revelado na última palavra do texto.",
        "res": "Alternativa (A). Na Pirâmide Invertida, a base larga fica no topo: o resumo essencial vem primeiro (manchete e lead) e os detalhes vêm depois."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia o lead: 'Alunos do 5º ano plantaram trinta árvores ontem de manhã no pátio da escola para aumentar a sombra no recreio'. Qual trecho responde ao POR QUÊ?",
        "a": "Alunos do 5º ano.",
        "b": "Para aumentar a sombra no recreio.",
        "c": "Ontem de manhã.",
        "d": "No pátio da escola.",
        "e": "Plantaram trinta árvores.",
        "res": "Alternativa (B). O trecho 'para aumentar a sombra no recreio' explica a finalidade e o motivo da ação realizada pelos estudantes."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Qual é a principal diferença entre uma NOTÍCIA do dia e uma REPORTAGEM especial?",
        "a": "A notícia é sempre mentirosa e a reportagem é sempre um poema.",
        "b": "A notícia tem vinte páginas e a reportagem tem apenas uma frase.",
        "c": "A notícia avisa sobre um fato específico que acabou de acontecer; a reportagem aprofunda um tema amplo, explicando causas e consequências.",
        "d": "A notícia só existe na televisão e a reportagem só existe no rádio.",
        "e": "Não existe nenhuma diferença entre notícia e reportagem.",
        "res": "Alternativa (C). Enquanto a notícia relata o fato imediato ('Choveu forte ontem'), a reportagem investiga o fenômeno ('Por que as enchentes aumentaram nas cidades?')."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Em uma mensagem de celular apareceu: 'URGENTE!! Cientistas secretos descobriram que chá de casca de banana cura qualquer vírus em 1 hora! Repasse já!'. Por que é suspeita?",
        "a": "Porque fala de uma fruta muito comum no Brasil.",
        "b": "Porque todas as mensagens curtas são verdadeiras.",
        "c": "Porque cita o nome completo da universidade e a data da pesquisa.",
        "d": "Porque usa tom alarmista ('URGENTE!!'), fala em 'cientistas secretos' sem citar fonte real e promete milagre fácil.",
        "e": "Porque o texto foi escrito sem nenhum ponto de exclamação.",
        "res": "Alternativa (D). Exagero de exclamações, apelo urgente ao compartilhamento e fontes vagas ('cientistas secretos') são marcas clássicas de fake news."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Quando um jornalista passa uma entrevista gravada em áudio para o texto escrito do jornal, o que ele costuma ajustar?",
        "a": "Troca todas as opiniões do entrevistado pelo contrário do que ele disse.",
        "b": "Inventa respostas novas sem perguntar nada ao convidado.",
        "c": "Apaga o nome do entrevistado e assina como se fosse tudo fala sua.",
        "d": "Transforma as respostas em versos rimados.",
        "e": "Retira marcas repetitivas da fala (como 'ééé', 'né', 'tipo assim'), mantendo fielmente as ideias do entrevistado.",
        "res": "Alternativa (E). Na transcrição jornalística, limpam-se as hesitações naturais da conversa falada para facilitar a leitura, respeitando o conteúdo dito."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que o 'discurso de ódio' (ofender ou incitar violência contra pessoas por sua cor, religião ou origem) NÃO pode ser defendido como 'liberdade de expressão'?",
        "a": "Porque a liberdade de expressão termina onde começa o respeito à dignidade humana, e atacar ou discriminar pessoas é crime previsto em lei.",
        "b": "Porque na internet ninguém tem direito de dar nenhuma opinião sobre filmes.",
        "c": "Porque a liberdade de expressão só vale para quem trabalha em jornais.",
        "d": "Porque elogiar um livro na internet também é proibido por lei.",
        "e": "Porque apenas adultos podem usar computadores em casa.",
        "res": "Alternativa (A). Opinar e criticar ideias com respeito é um direito; já humilhar, discriminar ou incitar violência contra grupos humanos é crime."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "O que significa fazer a 'triangulação de informações' quando lemos uma notícia surpreendente na internet?",
        "a": "Desenhar três triângulos no caderno de matemática.",
        "b": "Conferir se outros jornais profissionais e fontes oficiais confiáveis também estão noticiando aquele mesmo fato.",
        "c": "Enviar a mesma mensagem para três amigos diferentes no celular.",
        "d": "Ler apenas as três primeiras palavras do título.",
        "e": "Acreditar na notícia se ela tiver três fotos coloridas.",
        "res": "Alternativa (B). Se um fato importante realmente aconteceu, vários veículos sérios de imprensa também o noticiarão; se só existe num boato solto, desconfie."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Para que servem os gráficos e infográficos colocados dentro de uma reportagem sobre o meio ambiente?",
        "a": "Apenas para enfeitar a página quando falta texto para escrever.",
        "b": "Para esconder os dados reais dos leitores mais novos.",
        "c": "Para apresentar números, comparações e processos de um jeito visual, rápido e fácil de compreender.",
        "d": "Para substituir completamente o título do jornal.",
        "e": "Para transformar a reportagem em uma história em quadrinhos de ficção.",
        "res": "Alternativa (C). Gráficos e infográficos traduzem quantidades e explicações complexas em imagens organizadas que ajudam muito a compreensão."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Em qual seção de um jornal o texto é escrito justamente para defender a OPINIÃO de um autor ou de um leitor, e não apenas relatar fatos?",
        "a": "Na previsão numérica da tabela da maré.",
        "b": "No primeiro parágrafo (lead) de uma notícia policial.",
        "c": "No placar esportivo dos jogos de domingo.",
        "d": "No artigo de opinião ou na carta do leitor.",
        "e": "No endereço do expediente do jornal.",
        "res": "Alternativa (D). Jornais separam os textos informativos (notícias) dos textos opinativos (artigos de opinião, editoriais e cartas do leitor)."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "O que é um título 'caça-cliques' (clickbait) muito usado em páginas suspeitas da internet?",
        "a": "Um título claro e honesto que resume o fato real da notícia.",
        "b": "O nome oficial do jornalista que escreveu a reportagem.",
        "c": "Um botão usado para fechar a janela do computador.",
        "d": "Uma legenda científica revisada por universidades.",
        "e": "Um título exagerado ou enganoso criado apenas para fazer a pessoa clicar no link por curiosidade ou susto.",
        "res": "Alternativa (E). O caça-cliques promete algo chocante ou mentiroso no título apenas para atrair acessos e ganhar dinheiro com anúncios."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Leia a frase de uma notícia: 'Segundo o diretor do museu, Carlos Mendes, \"a exposição recebeu cinco mil crianças na primeira semana\"'. Por que o repórter citou essa fala?",
        "a": "Para dar voz a uma fonte oficial envolvida no evento e comprovar os dados com maior credibilidade.",
        "b": "Porque o repórter estava com preguiça de terminar o parágrafo.",
        "c": "Para mostrar que o diretor não sabia quantas crianças visitaram o museu.",
        "d": "Porque é proibido escrever números fora das aspas.",
        "e": "Para transformar a notícia em um poema rimado.",
        "res": "Alternativa (A). Ouvir e citar especialistas, autoridades ou testemunhas reais fortalece a verdade e a confiança da notícia."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Por que notícias falsas costumam NÃO colocar a data exata nem a cidade onde o fato teria acontecido?",
        "a": "Para economizar letras no aplicativo de mensagens.",
        "b": "Para dificultar a checagem pelo leitor e fazer a mentira circular por vários anos como se tivesse acontecido 'ontem'.",
        "c": "Porque os jornais profissionais também nunca colocam datas.",
        "d": "Porque datas e nomes de cidades são proibidos na internet.",
        "e": "Para ajudar os historiadores a guardarem o texto.",
        "res": "Alternativa (B). Sem data e sem local preciso, fica mais fácil enganar pessoas desatentas usando fotos antigas ou boatos reciclados."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Compare os títulos: 1. 'Ponte nova é inaugurada sobre o rio da cidade' / 2. 'Ponte maravilhosa e perfeita encanta moradores'. Qual deles segue a regra da notícia objetiva?",
        "a": "O título 2, porque toda notícia deve ter muitos elogios.",
        "b": "Nenhum dos dois, pois títulos não podem ter verbos.",
        "c": "O título 1, porque informa o fato de modo direto e imparcial, sem adjetivos de opinião pessoal.",
        "d": "Ambos são poemas líricos sobre a natureza.",
        "e": "O título 2, porque 'maravilhosa' é uma medida em metros.",
        "res": "Alternativa (C). Na notícia informativa, o título deve focar no acontecimento concreto (a inauguração da ponte), evitando julgamentos pessoais."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Qual é o papel das agências de checagem de fatos (como Lupa, Aos Fatos e Fato ou Fake) no jornalismo atual?",
        "a": "Inventar boatos divertidos para animar as redes sociais.",
        "b": "Vender assinaturas de canais de desenhos animados.",
        "c": "Proibir os cidadãos de lerem jornais impressos.",
        "d": "Investigar mensagens que viralizam na internet e verificar, com provas e documentos, se são verdadeiras ou falsas.",
        "e": "Corrigir apenas as provas escolares de matemática.",
        "res": "Alternativa (D). As agências de checagem apuram boatos virais consultando dados oficiais e cientistas para esclarecer a população."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Em uma reportagem digital sobre aves da Amazônia, o leitor pode clicar em um vídeo para ver o pássaro voando e em um áudio para ouvir seu canto. Esses recursos são:",
        "a": "Erros de impressão do jornal.",
        "b": "Propagandas enganosas de carros.",
        "c": "Textos escritos apenas em preto e branco.",
        "d": "Exemplos de contos de fadas antigos.",
        "e": "Recursos multimídia e interativos que enriquecem a reportagem na internet.",
        "res": "Alternativa (E). No meio digital, a reportagem pode integrar texto, foto, vídeo, som e links clicáveis para ampliar a experiência de informação."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Em uma entrevista com uma cientista espacial, por que aparecem as letras 'P:' e 'R:' (ou os nomes em negrito) ao longo do texto?",
        "a": "Para organizar visualmente os turnos da conversa, diferenciando cada Pergunta do repórter de cada Resposta da entrevistada.",
        "b": "Para indicar quais frases devem ser lidas de trás para frente.",
        "c": "Para mostrar que o texto não tem título nem introdução.",
        "d": "Porque 'P' significa poesia e 'R' significa rima.",
        "e": "Para esconder do leitor quem está fazendo as perguntas.",
        "res": "Alternativa (A). A marcação clara de Pergunta e Resposta guia o leitor pelo diálogo sem confundir a voz do jornalista com a do convidado."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Se uma pessoa usa uma foto real de uma chuva que aconteceu há dez anos em outro país e publica dizendo 'Olhem a chuva de hoje na nossa rua!', isso é:",
        "a": "Uma notícia verdadeira e bem apurada.",
        "b": "Uma forma de desinformação (foto real tirada de contexto para enganar).",
        "c": "Uma reportagem científica sobre o clima mundial.",
        "d": "Uma entrevista com os moradores da rua.",
        "e": "Um exemplo correto de pirâmide invertida.",
        "res": "Alternativa (B). Usar imagens verdadeiras mas em datas ou lugares falsos (fora de contexto) é um truque muito comum para fabricar fake news."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Leia: 'A campanha de vacinação infantil começa nesta segunda-feira em todos os postos de saúde do município'. Quem é o público interessado nessa notícia?",
        "a": "Apenas uma família secreta que mora em outro continente.",
        "b": "Ninguém, pois saúde não interessa aos moradores.",
        "c": "Toda a comunidade local, especialmente pais, responsáveis e profissionais de saúde e educação.",
        "d": "Somente colecionadores de selos antigos.",
        "e": "Apenas turistas que já foram embora da cidade.",
        "res": "Alternativa (C). Notícias tratam de assuntos de interesse público e coletivo que afetam a vida da sociedade."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Por que ler apenas a manchete na tela do celular, sem abrir a notícia para ler o texto completo, pode causar confusões?",
        "a": "Porque o texto completo sempre desmente a manchete nos jornais sérios.",
        "b": "Porque as letras do texto completo são invisíveis.",
        "c": "Porque a manchete nunca tem relação com o assunto da matéria.",
        "d": "Porque a manchete é apenas um resumo bem curto; sem ler o lead e o corpo do texto, perdemos o contexto e os detalhes essenciais.",
        "e": "Porque é proibido ler manchetes no quinto ano.",
        "res": "Alternativa (D). A manchete chama a atenção, mas a explicação completa de como, onde e por que o fato ocorreu está no texto da notícia."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Como um estudante deve preparar uma boa entrevista com um professor ou morador antigo do bairro?",
        "a": "Chegando sem saber quem é a pessoa e sem pensar em nenhuma pergunta.",
        "b": "Fazendo apenas perguntas de 'sim' ou 'não' e interrompendo o convidado o tempo todo.",
        "c": "Inventando as respostas em casa sem conversar com a pessoa.",
        "d": "Perguntando apenas coisas que não têm relação com a história do entrevistado.",
        "e": "Pesquisando antes sobre o convidado, preparando um roteiro de perguntas claras e ouvindo as respostas com atenção e respeito.",
        "res": "Alternativa (E). Uma boa entrevista exige planejamento prévio (roteiro), conhecimento sobre o entrevistado e escuta atenta."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Leia o lead: 'Pesquisadores da UFSCar descobriram ontem, em Monte Alto (SP), o fóssil de um dinossauro após três meses de escavação'. Assinale a análise correta:",
        "a": "Quem: Pesquisadores da UFSCar | O quê: descobriram um fóssil | Quando: ontem | Onde: em Monte Alto (SP) | Como: após três meses de escavação.",
        "b": "Quem: Monte Alto | O quê: ontem | Quando: UFSCar | Onde: três meses | Como: dinossauro.",
        "c": "O parágrafo não informa onde nem quando a descoberta aconteceu.",
        "d": "Trata-se de uma opinião pessoal do repórter sem nenhum fato verificável.",
        "e": "O texto é uma fábula porque fala de um animal pré-histórico.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Identificamos os agentes ('Pesquisadores da UFSCar') e o fato central ('descobriram o fóssil de um dinossauro').\n\n- **Etapa 2:** Localizamos o tempo ('ontem'), o espaço ('em Monte Alto - SP') e o modo ('após três meses de escavação'), completando a estrutura do lead."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Compare dois textos sobre o mesmo rio: Texto 1 noticia que o nível do rio subiu dois metros ontem. Texto 2 investiga a história do rio em cinco páginas com mapas, gráficos de 20 anos e entrevistas com biólogos. Classifique-os:",
        "a": "O Texto 1 é uma entrevista e o Texto 2 é um bilhete.",
        "b": "O Texto 1 é uma notícia (relato curto do fato imediato); o Texto 2 é uma reportagem (investigação aprofundada e duradoura com vários recursos).",
        "c": "O Texto 1 é uma reportagem longa e o Texto 2 é uma manchete.",
        "d": "Ambos são contos de fadas porque falam das águas de um rio.",
        "e": "O Texto 2 é uma fake news porque usa mapas e entrevistas com biólogos.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O Texto 1 foca no acontecimento pontual e recente (subida do rio ontem), característica típica da notícia.\n\n- **Etapa 2:** O Texto 2 aprofunda as causas históricas com gráficos, mapas e especialistas, caracterizando uma reportagem."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Analise as duas frases: I. 'A prefeitura instalou dez semáforos em frente às escolas.' / II. 'Essa iniciativa foi a decisão mais brilhante de toda a história da cidade.' O que há em I e II?",
        "a": "Em I há uma opinião exagerada; em II há um dado numérico comprovado.",
        "b": "Ambas as frases apresentam apenas fatos neutros e imparciais.",
        "c": "Em I há um fato objetivo e verificável (dez semáforos instalados); em II há uma opinião elogiosa marcada pelo superlativo 'mais brilhante'.",
        "d": "Ambas as frases são notícias falsas criadas para assustar os motoristas.",
        "e": "A frase I não possui verbo e a frase II é uma pergunta.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A instalação de dez semáforos (I) pode ser contada e fotografada nas ruas (fato).\n\n- **Etapa 2:** Chamar a medida de 'a decisão mais brilhante de toda a história' (II) é uma avaliação pessoal de admiração (opinião)."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Lucas recebeu no celular: 'ATENÇÃO!! O governo vai proibir comer chocolate a partir de amanhã! Um ministro secreto avisou! Repasse antes que apaguem!'. Quais passos provam que é fake news?",
        "a": "O texto está em português e fala de um alimento doce.",
        "b": "O aviso pede para compartilhar com os amigos da família.",
        "c": "A palavra chocolate tem nove letras e começa com CH.",
        "d": "Há tom de pânico ('ATENÇÃO!!'), fonte inexistente ('ministro secreto'), falta de data real ('amanhã') e nenhum registro em jornais ou órgãos oficiais.",
        "e": "Não é fake news, pois tudo o que tem ponto de exclamação é verdade.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Na análise interna do texto, detectam-se os sinais de fraude: alarmismo, fonte anônima ('ministro secreto') e ordem de repasse urgente.\n\n- **Etapa 2:** Na checagem externa (triangulação), verifica-se que nenhum jornal profissional ou ministério oficial publicou tal proibição."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Por que a técnica da Pirâmide Invertida (colocar o resumo mais importante logo no 1º parágrafo) foi criada e continua tão útil nos jornais de hoje?",
        "a": "Porque os jornalistas não gostam de escrever mais de um parágrafo.",
        "b": "Para esconder a notícia principal no rodapé da última página.",
        "c": "Para imitar os contos de mistério que só contam o segredo no fim.",
        "d": "Porque o primeiro parágrafo serve apenas para listar o alfabeto.",
        "e": "Porque permite ao leitor compreender o fato principal rapidamente já no início, mesmo que não tenha tempo de ler todos os detalhes finais.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** No jornalismo, o objetivo é informar com rapidez e eficiência.\n\n- **Etapa 2:** Colocando o lead no topo, o leitor entende a essência do acontecimento nos primeiros segundos e decide se quer aprofundar os detalhes no corpo do texto."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Em uma discussão na internet sobre futebol, Marcos escreveu: 'Eu acho que o técnico escalou mal o time hoje'. Já Roberto escreveu ofensas racistas contra um jogador. Qual é a diferença legal entre as duas postagens?",
        "a": "A fala de Marcos é uma crítica esportiva protegida pela liberdade de expressão; a de Roberto é discurso de ódio e crime de racismo.",
        "b": "As duas postagens são crimes graves porque é proibido falar de futebol.",
        "c": "As duas postagens são permitidas porque na internet não existem leis.",
        "d": "Marcos cometeu crime ao criticar a tática do jogo e Roberto exerceu um direito.",
        "e": "Quem escreve no celular usando apelido falso nunca pode ser responsabilizado.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Discordar da escalação de um jogo é uma opinião legítima e respeitosa (liberdade de expressão).\n\n- **Etapa 2:** Atacar uma pessoa pela cor da pele ou origem viola os direitos humanos e configura crime de racismo/injúria racial, mesmo na internet."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Em uma reportagem sobre vacinação infantil, além do texto escrito, há uma foto das crianças no posto e um gráfico de barras mostrando que a proteção subiu de 60% para 95%. Como foto e gráfico atuam juntos?",
        "a": "Eles atrapalham a leitura porque repetem a mesma coisa sem necessidade.",
        "b": "A foto comprova visualmente o acontecimento real no posto, enquanto o gráfico mostra de forma clara e rápida a evolução numérica da proteção.",
        "c": "A foto serve apenas para substituir o título e o gráfico é um desenho sem dados.",
        "d": "Ambos mostram apenas a opinião poética do fotógrafo.",
        "e": "O gráfico prova que a vacinação diminuiu pela metade.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Na reportagem multissemiótica, cada recurso visual cumpre uma função específica: a fotografia documenta a cena real.\n\n- **Etapa 2:** O gráfico de barras traduz os dados estatísticos (salto de 60% para 95%), facilitando a comparação imediata pelo leitor."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Um aluno foi escrever uma notícia para o jornal mural da escola e redigiu: 'Ontem eu fui à feira de ciências, achei os vulcões lindos demais e fiquei super emocionado!'. Como adequar esse trecho ao gênero notícia?",
        "a": "Colocando mais pontos de exclamação e dizendo que chorou de alegria.",
        "b": "Apagando as palavras 'feira de ciências' e mantendo apenas 'eu fiquei emocionado'.",
        "c": "Reescrevendo em 3ª pessoa e focando nos fatos: 'A Feira de Ciências reuniu ontem os alunos da escola com exposições de maquetes de vulcões'.",
        "d": "Trocando a feira de ciências por uma história de piratas no mar.",
        "e": "Não é preciso mudar nada, pois notícias são escritas em 1ª pessoa.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O rascunho do aluno ficou parecido com um diário pessoal em 1ª pessoa ('eu fui', 'achei lindos', 'fiquei emocionado').\n\n- **Etapa 2:** Para virar notícia, retira-se a opinião pessoal e passa-se para a 3ª pessoa impessoal, informando o que aconteceu e quem participou."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Observe este título de entrevista: '\"Precisamos cuidar das nascentes agora para garantir água no futuro\", alerta bióloga'. Por que esse título foi construído assim?",
        "a": "Porque o repórter esqueceu de fazer perguntas para a bióloga.",
        "b": "Porque as aspas indicam que a frase foi inventada pelo dono do jornal.",
        "c": "Porque biólogos não podem dar entrevistas para jornais.",
        "d": "Porque destaca entre aspas a frase mais importante dita pela especialista e usa o verbo 'alerta' para mostrar a seriedade do aviso.",
        "e": "Porque o título de uma entrevista nunca pode ter verbos.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Em entrevistas, é muito comum escolher a declaração de maior impacto do convidado para servir de título entre aspas.\n\n- **Etapa 2:** O verbo 'alerta' identifica quem falou ('bióloga') e já antecipa ao leitor o tom urgente da entrevista."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Por que os boatos falsos sobre saúde (como receitas milagrosas falsas ou mentiras contra vacinas) são considerados tão perigosos pelos cientistas da Fiocruz e do Instituto Butantan?",
        "a": "Porque deixam os celulares mais pesados com tantas mensagens.",
        "b": "Porque fazem as pessoas lerem muitos livros de biologia.",
        "c": "Porque impedem os médicos de usarem computadores.",
        "d": "Porque aumentam a venda de jornais impressos nas bancas.",
        "e": "Porque podem levar pessoas a abandonarem tratamentos sérios ou deixarem de se vacinar, colocando vidas e a saúde coletiva em risco.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A desinformação na área da saúde engana cidadãos sobre como prevenir ou tratar doenças reais.\n\n- **Etapa 2:** Quando alguém acredita em curas falsas ou boatos contra vacinas, doenças graves voltam a se espalhar pela comunidade."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Leia a manchete e a linha-fina: Manchete: 'Escola municipal inaugura horta comunitária'. / Linha-fina: 'Projeto cuidado pelos alunos do 5º ano fornecerá verduras frescas para a merenda escolar'. Qual é a função da linha-fina aqui?",
        "a": "Complementar a manchete, explicando quem cuida da horta e para onde irão as verduras colhidas.",
        "b": "Repetir exatamente as mesmas cinco palavras da manchete.",
        "c": "Desmentir a manchete dizendo que a horta não foi inaugurada.",
        "d": "Encerrar a notícia com a assinatura do diretor.",
        "e": "Contar uma piada sobre legumes para distrair o leitor.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A manchete anuncia o fato principal de forma curta ('Escola municipal inaugura horta comunitária').\n\n- **Etapa 2:** A linha-fina logo abaixo acrescenta dois dados valiosos (a participação do 5º ano e o destino para a merenda) que fisgam o interesse do leitor para ler o lead."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Durante uma entrevista falada, o convidado disse: 'Olha... ééé... eu acho assim, né, que a leitura, tipo, abre muitas portas'. Na revista impressa saiu: 'A leitura abre muitas portas'. Essa edição foi:",
        "a": "Uma falsificação grave que mudou o pensamento do entrevistado.",
        "b": "Uma adequação correta da fala para a escrita, retirando marcas de hesitação ('ééé', 'né', 'tipo') sem alterar a ideia original.",
        "c": "Um erro de ortografia do repórter que esqueceu as palavras.",
        "d": "Uma transformação da entrevista em um poema com rimas.",
        "e": "Uma prova de que o entrevistado não sabia falar português.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Quando falamos de improviso, usamos apoios e pausas ('ééé', 'né', 'tipo') que são normais na conversa oral.\n\n- **Etapa 2:** Ao publicar a entrevista escrita, o jornalista enxuga essas repetições para dar fluidez à leitura, mantendo 100% do sentido dito pelo convidado."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Um portal publicou um gráfico de barras para comparar dois candidatos: o Candidato A tinha 50% dos votos e o Candidato B tinha 48%, mas a barra do A foi desenhada cinco vezes mais alta que a do B. O que houve?",
        "a": "O gráfico foi desenhado com perfeição matemática.",
        "b": "Uma diferença de 2% realmente significa cinco vezes mais votos.",
        "c": "Houve uma distorção visual na escala do gráfico, que pode induzir o leitor apressado a achar que a vantagem de A é gigantesca.",
        "d": "Gráficos de barras não servem para mostrar porcentagens.",
        "e": "O Candidato B teve mais votos que o Candidato A.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Os números mostram que 50% e 48% são valores muito próximos (apenas 2 pontos percentuais de diferença).\n\n- **Etapa 2:** Desenhar uma barra cinco vezes maior que a outra deforma a proporção visual, exigindo leitura crítica e atenção matemática do cidadão."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Por que historiadores do futuro poderão usar os jornais e reportagens de hoje como 'fontes históricas' para estudar a nossa época?",
        "a": "Porque os jornais falam apenas sobre o que aconteceu na Idade Média.",
        "b": "Porque todas as notícias de jornal são ficção inventada.",
        "c": "Porque no futuro não existirão mais livros nem computadores.",
        "d": "Porque o jornalismo registra diariamente os acontecimentos, os debates, os costumes e os problemas reais vividos pela sociedade em cada tempo.",
        "e": "Porque os jornais são impressos em placas de pedra.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O jornalismo documenta o cotidiano, as descobertas científicas, a economia e a cultura no momento em que ocorrem.\n\n- **Etapa 2:** Por isso, coleções de jornais e portais funcionam como um 'primeiro rascunho da história' para as gerações seguintes."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Analise este trecho de notícia: 'O concerto no parque reuniu mil pessoas ontem à tarde (1). — Foi emocionante tocar ao ar livre para tantas famílias — declarou a maestrina Ana (2)'. Como (1) e (2) se diferenciam?",
        "a": "(1) é a opinião da maestrina e (2) é um dado numérico sem verbo.",
        "b": "Tanto (1) quanto (2) são falas diretas do público presente.",
        "c": "(1) é uma pergunta do repórter e (2) é a manchete do jornal.",
        "d": "Não há nenhuma opinião nem sentimento em nenhum dos dois trechos.",
        "e": "Em (1) o repórter relata o fato de forma objetiva; em (2) ele reproduz com travessão a impressão pessoal e emocionada da maestrina.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** No trecho (1), a voz impessoal do jornalista informa os dados concretos (o evento, o público de mil pessoas e o tempo).\n\n- **Etapa 2:** No trecho (2), entra a citação direta de uma participante ('Foi emocionante...'), trazendo o sentimento humano de quem viveu o fato sem quebrar a imparcialidade do repórter."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Se uma notícia trouxer apenas o título 'Incêndio é controlado rapidamente pelos bombeiros' e um único parágrafo dizendo 'O fogo começou às 14h por causa de um curto-circuito e ninguém se feriu', qual pergunta do lead faltou responder?",
        "a": "Faltou responder 'ONDE?' (em qual prédio, bairro ou cidade o incêndio aconteceu).",
        "b": "Faltou responder 'QUEM?' (quem apagou o fogo).",
        "c": "Faltou responder 'QUANDO?' (em que horário o fogo começou).",
        "d": "Faltou responder 'POR QUÊ?' (qual foi a causa do incêndio).",
        "e": "Faltou responder 'O QUÊ?' (qual fato aconteceu).",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Conferindo as perguntas: O quê (incêndio controlado), Quem (bombeiros), Quando (às 14h) e Por quê (curto-circuito) estão presentes.\n\n- **Etapa 2:** Porém, o texto esqueceu de informar o local exato ('Onde?'), deixando o leitor sem saber onde o fato ocorreu."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Qual das atitudes abaixo demonstra que um estudante do 5º ano desenvolveu verdadeira autonomia crítica diante das mídias digitais?",
        "a": "Acreditar em qualquer vídeo da internet apenas porque tem milhões de curtidas.",
        "b": "Diferenciar fatos de opiniões, checar a fonte e a data antes de compartilhar notícias e rejeitar boatos e discursos de ódio.",
        "c": "Parar de ler tudo o que existe na internet e nos livros escolares.",
        "d": "Compartilhar mensagens de susto nos grupos da família para ver a reação das pessoas.",
        "e": "Ler apenas os títulos em letras grandes e tirar conclusões sem abrir o texto.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Navegar com segurança exige saber como os gêneros jornalísticos funcionam e separar fatos comprovados de opiniões.\n\n- **Etapa 2:** Além disso, o cidadão consciente verifica a origem da informação e atua com ética, não espalhando mentiras nem ofensas."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Por que uma reportagem sobre o aquecimento global costuma ouvir vários especialistas (climatologistas, biólogos, engenheiros) em vez de se basear no palpite de uma única pessoa?",
        "a": "Para deixar o texto confuso e sem nenhuma conclusão científica.",
        "b": "Porque nenhum cientista sabe explicar o que é o clima da Terra.",
        "c": "Para oferecer ao leitor uma investigação completa, plural e confiável, cruzando dados científicos de diferentes áreas de estudo.",
        "d": "Apenas para encher espaço na página do jornal de domingo.",
        "e": "Porque reportagens são proibidas de usar dados numéricos.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Temas complexos da sociedade e da ciência envolvem várias dimensões (clima, natureza, cidades).\n\n- **Etapa 2:** Ouvir múltiplas vozes qualificadas garante profundidade, rigor e visão ampla ao leitor da reportagem."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Compare uma 'Carta do Leitor' (enviada por um morador ao jornal) com a 'Notícia' sobre o trânsito publicada pelo mesmo jornal. Qual é a relação entre os dois textos?",
        "a": "Os dois textos têm exatamente a mesma estrutura de Pirâmide Invertida.",
        "b": "A Carta do Leitor vem primeiro e é proibida de ter opinião pessoal.",
        "c": "A Notícia é escrita pelos leitores e a Carta do Leitor é escrita pelo prefeito.",
        "d": "A Notícia relata os fatos em 3ª pessoa; já a Carta do Leitor reage a ela em 1ª pessoa, dando a opinião do cidadão.",
        "e": "Nenhuma pessoa comum pode enviar cartas ou comentários para um jornal.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A notícia cumpre o papel de relatar o fato de maneira impessoal para a sociedade.\n\n- **Etapa 2:** A carta do leitor abre espaço democrático para que o público dialogue com o jornal, manifestando seu ponto de vista sobre o que foi noticiado."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Qual conjunto resume corretamente as características dos três gêneros jornalísticos estudados neste capítulo (Notícia, Reportagem e Entrevista)?",
        "a": "Notícia: versos rimados; Reportagem: moral com animais; Entrevista: receita de bolo.",
        "b": "Notícia: opinião em 1ª pessoa; Reportagem: texto de uma frase; Entrevista: texto sem perguntas.",
        "c": "Notícia: história inventada; Reportagem: boato sem fonte; Entrevista: conversa secreta sem nome.",
        "d": "Todos os três gêneros servem apenas para contar contos de mistério policial.",
        "e": "Notícia: relato objetivo do fato recente (lead); Reportagem: investigação ampla com gráficos e fotos; Entrevista: perguntas e respostas.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A notícia foca no fato imediato com manchete, linha-fina e lead; a reportagem aprofunda temas com recursos visuais.\n\n- **Etapa 2:** A entrevista constrói o conhecimento por meio do diálogo estruturado entre o jornalista e o entrevistado."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 11)...")

assert len(questions) == 60, f"Total incorreto: {len(questions)}"

gabs = [q["gab"] for q in questions]
cont_gabs = Counter(gabs)
print(f"Distribuição de Gabaritos: {dict(cont_gabs)}")
for letra in ["A", "B", "C", "D", "E"]:
    assert cont_gabs[letra] == 12, f"Letra {letra} não tem 12 ocorrências (tem {cont_gabs[letra]})"

streak = 1
for i in range(1, len(gabs)):
    if gabs[i] == gabs[i-1]:
        streak += 1
        assert streak <= 3, f"Streak de {gabs[i]} maior que 3 na questão {i+1}"
    else:
        streak = 1

for q in questions:
    q_id = q["id"]
    enunc = q["enunciado"]
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars): {enunc}"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars): {alt_txt}"

enuncs = [(q["id"], q["enunciado"]) for q in questions]
too_similar = []
for i in range(len(enuncs)):
    for j in range(i + 1, len(enuncs)):
        id1, t1 = enuncs[i]
        id2, t2 = enuncs[j]
        ratio = difflib.SequenceMatcher(None, t1, t2).ratio()
        if ratio >= 0.55:
            too_similar.append((id1, id2, ratio, t1, t2))

if too_similar:
    print(f"ALERTA: {len(too_similar)} pares com similaridade >= 55%:")
    for id1, id2, r, t1, t2 in too_similar:
        print(f" - [{id1} e {id2}] {r:.1%}: '{t1[:50]}' vs '{t2[:50]}'")
    for id1, id2, r, t1, t2 in too_similar:
        assert r < 0.60, f"Similaridade excessiva ({r:.1%}) entre questão {id1} e {id2}"

prefixos = []
for _, txt in enuncs:
    palavras = txt.split()
    if len(palavras) >= 3:
        prefixo = " ".join([re.sub(r'[^\w\s]', '', p).lower() for p in palavras[:3]])
        prefixos.append(prefixo)
cont_pref = Counter(prefixos)
top_pref, top_qtd = cont_pref.most_common(1)[0]
print(f"Prefixo mais comum: '{top_pref}' ({top_qtd} vezes)")
assert top_qtd <= 6, f"Prefixo '{top_pref}' repete {top_qtd} vezes (máximo permitido: 6)"

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

lines = [FRONTMATTER.strip(), ""]

for idx, q in enumerate(questions):
    q_id = q["id"]
    dif = q["dif"]
    
    if q_id == 1:
        lines.append("## Nível Básico (Questões 01 a 20)")
        lines.append("")
    elif q_id == 21:
        lines.append("## Nível Intermediário (Questões 21 a 40)")
        lines.append("")
    elif q_id == 41:
        lines.append("## Nível Difícil (Questões 41 a 60)")
        lines.append("")
        
    tag = f"<!-- id: q{q_id:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: {dif} | objeto: {OBJETO_SLUG} -->"
    lines.append(tag)
    lines.append(f"### Questão {q_id:02d}")
    lines.append("")
    lines.append(q["enunciado"])
    lines.append("")
    lines.append(f"a) {q['a']}")
    lines.append(f"b) {q['b']}")
    lines.append(f"c) {q['c']}")
    lines.append(f"d) {q['d']}")
    lines.append(f"e) {q['e']}")
    lines.append("")
    lines.append("> **Gabarito:** " + q["gab"])
    lines.append(">")
    res_lines = q["res"].split("\n")
    for rl in res_lines:
        if rl.strip() == "":
            lines.append(">")
        else:
            if rl == res_lines[0]:
                lines.append(f"> **Resolução:** {rl}")
            else:
                lines.append(f"> {rl}")
    lines.append("")
    lines.append("---")
    lines.append("")

lines.append("## Referências")
lines.append("")
lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
lines.append("- LAGE, Nilson. Estrutura da Notícia. 6. ed. São Paulo: Ática, 2006.")
lines.append("- ROJO, Roxane. Multiletramentos na Escola. São Paulo: Parábola Editorial, 2012.")

conteudo_final = "\n".join(lines)

with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
    f.write(conteudo_final)

print(f"--> Arquivo rascunho salvo em: {os.path.abspath(TEMP_DRAFT)}")
print("--> Acionando validador_educamob.py contra o destino final...")

cmd = [sys.executable, "validador_educamob.py", TEMP_DRAFT, DESTINO]
res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")

print(res.stdout)
if res.stderr:
    print("STDERR:", res.stderr)

if res.returncode != 0:
    print(f"[ERRO] Validador retornou código {res.returncode}")
    sys.exit(res.returncode)
else:
    print("[SUCESSO ABSOLUTO] Capítulo 11 homologado com Exit Code 0!")
