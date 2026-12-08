# -*- coding: utf-8 -*-
import os
import subprocess
import sys

TEMP_DRAFT = "temp_draft_c20.md"
TARGET_PATH = "content/fundamental-1/5-ano/lingua-portuguesa/cap-20-variacao-linguistica-preconceito-linguistico/ebooks/ef35lp11-variacao-linguistica-exercicios.md"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Oralidade / Análise linguística e semiótica"
objeto_de_conhecimento: "Variação Linguística (Regional, Social, Histórica e Situacional), Registros Formal e Informal e Combate ao Preconceito Linguístico"
habilidades: "EF35LP11, EF15LP09"
ebook_fonte: "ef35lp11-variacao-linguistica.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Variação Linguística, Registros de Uso e Combate ao Preconceito Linguístico
"""

QUESTIONS = [
    # ================= NÍVEL BÁSICO (q01 - q20) =================
    {
        "num": 1, "nivel": "basico", "correta": "a",
        "enunciado": "O que significa dizer que a língua portuguesa é uma 'língua viva' e apresenta variação linguística?",
        "opcoes": {
            "a": "Que ela muda ao longo do tempo, das regiões do país, dos grupos sociais e das situações de conversa.",
            "b": "Que todas as pessoas do Brasil falam com a mesma voz e usam exatamente as mesmas palavras.",
            "c": "Que a língua portuguesa respira oxigênio como uma planta da floresta.",
            "d": "Que é proibido criar novas palavras no dicionário brasileiro.",
            "e": "Que só existe um único jeito certo de conversar em casa com a família."
        },
        "explicacao": "Uma língua viva se transforma na boca do povo, variando conforme a região geográfica, a época histórica, o grupo e a situação.",
        "tag": "conceito-de-lingua-viva-e-variacao"
    },
    {
        "num": 2, "nivel": "basico", "correta": "b",
        "enunciado": "No Brasil, o mesmo alimento é chamado de 'mandioca' em São Paulo, 'aipim' no Rio de Janeiro e 'macaxeira' na Bahia. Esse exemplo mostra a variação:",
        "opcoes": {
            "a": "De pontuação gramatical.",
            "b": "Regional ou geográfica (de lugar para lugar).",
            "c": "De erro ortográfico.",
            "d": "De linguagem matemática.",
            "e": "De tradução estrangeira."
        },
        "explicacao": "A variação regional (ou geográfica) ocorre quando diferentes regiões ou estados do país usam palavras ou sotaques próprios para a mesma coisa.",
        "tag": "variacao-regional-mandioca-aipim-macaxeira"
    },
    {
        "num": 3, "nivel": "basico", "correta": "c",
        "enunciado": "Há séculos as pessoas diziam 'Vossa Mercê', depois 'Vosmicê', até chegar em 'Você' (e no 'cê' da fala rápida). Essa mudança ao longo dos anos é a variação:",
        "opcoes": {
            "a": "Geográfica de bairros.",
            "b": "De profissão médica.",
            "c": "Histórica (pela passagem do tempo).",
            "d": "De rima poética.",
            "e": "De receita culinária."
        },
        "explicacao": "A variação histórica mostra como as palavras e expressões mudam de forma ou de sentido com o passar das décadas e dos séculos.",
        "tag": "variacao-historica-vossa-merce-voce"
    },
    {
        "num": 4, "nivel": "basico", "correta": "d",
        "enunciado": "Quando um grupo de amigos adolescentes usa gírias como 'mano', 'daora', 'massa' ou 'bugado', eles estão usando uma marca da variação:",
        "opcoes": {
            "a": "De bula de remédio.",
            "b": "De jornal oficial do governo.",
            "c": "De português de quinhentos anos atrás.",
            "d": "Social ou de grupo (ligada à idade e à convivência do grupo).",
            "e": "De tabela de multiplicação."
        },
        "explicacao": "A variação social (ou de grupos) inclui as gírias da juventude e os vocabulários próprios de determinados grupos ou profissões.",
        "tag": "variacao-social-girias-de-grupo"
    },
    {
        "num": 5, "nivel": "basico", "correta": "e",
        "enunciado": "Quando a MESMA pessoa fala de um jeito descontraído com o irmão em casa e de um jeito mais cuidadoso ao apresentar um seminário na escola, ocorre a variação:",
        "opcoes": {
            "a": "De mudança de país.",
            "b": "De século passado.",
            "c": "De dicionário ilustrado.",
            "d": "De sotaque estrangeiro.",
            "e": "Situacional ou de registro (adequação ao momento e ao ouvinte)."
        },
        "explicacao": "A variação situacional (de registro) é a capacidade de ajustar nossa própria linguagem conforme o grau de formalidade da situação.",
        "tag": "variacao-situacional-registro-formal-e-informal"
    },
    {
        "num": 6, "nivel": "basico", "correta": "a",
        "enunciado": "Qual registro de linguagem usamos naturalmente quando conversamos com nossos melhores amigos no recreio ou mandamos um recado rápido para a mãe?",
        "opcoes": {
            "a": "Registro informal (ou coloquial, espontâneo e próximo).",
            "b": "Registro de lei federal com palavras difíceis.",
            "c": "Registro de enciclopédia científica em 3ª pessoa.",
            "d": "Registro de cerimônia oficial de posse.",
            "e": "Linguagem de programação de computadores."
        },
        "explicacao": "Em situações familiares e de amizade íntima, o registro informal (coloquial) é o mais adequado, afetuoso e natural.",
        "tag": "conceito-de-registro-informal-coloquial"
    },
    {
        "num": 7, "nivel": "basico", "correta": "b",
        "enunciado": "Em qual das situações abaixo é importante usar o REGISTRO FORMAL (seguindo a norma-padrão da língua)?",
        "opcoes": {
            "a": "Ao brincar de pega-pega no quintal de casa.",
            "b": "Ao escrever uma notícia para o jornal ou uma carta de solicitação para a diretora da escola.",
            "c": "Ao contar uma piada rápida para o primo no sofá.",
            "d": "Ao chamar o cachorrinho de estimação para comer.",
            "e": "Ao conversar com o travesseiro antes de dormir."
        },
        "explicacao": "Textos públicos, jornalísticos, científicos e documentos oficiais pedem o registro formal para garantir clareza e alcance para todos.",
        "tag": "quando-usar-o-registro-formal"
    },
    {
        "num": 8, "nivel": "basico", "correta": "c",
        "enunciado": "O que é o 'sotaque' que percebemos quando ouvimos pessoas de diferentes estados brasileiros (como Bahia, Rio Grande do Sul, Minas Gerais ou Rio de Janeiro) conversando?",
        "opcoes": {
            "a": "Um defeito nas cordas vocais que precisa de remédio.",
            "b": "Um erro grave contra a gramática da língua portuguesa.",
            "c": "A melodia, o ritmo e o jeito próprio de pronunciar os sons das letras (como o 'r', o 's' ou o 't') em cada região.",
            "d": "Uma língua estrangeira que não faz parte do Brasil.",
            "e": "O hábito de falar apenas sussurrando no ouvido."
        },
        "explicacao": "Todo falante do mundo tem sotaque: ele é a marca sonora e musical da região onde a pessoa cresceu ou vive.",
        "tag": "conceito-de-sotaque-regional"
    },
    {
        "num": 9, "nivel": "basico", "correta": "d",
        "enunciado": "No sul do Brasil (como no Rio Grande do Sul e no Paraná), as palavras 'piá' e 'guri' são muito usadas no dia a dia para se referir a:",
        "opcoes": {
            "a": "Um prato de sopa quente.",
            "b": "Uma árvore alta da floresta.",
            "c": "Um ônibus de viagem.",
            "d": "Um menino ou garoto.",
            "e": "Um caderno de desenho."
        },
        "explicacao": "Termos como 'guri', 'piá', 'moleque' e 'menino' são variações regionais brasileiras para designar uma criança do sexo masculino.",
        "tag": "regionalismo-pia-guri-menino"
    },
    {
        "num": 10, "nivel": "basico", "correta": "e",
        "enunciado": "O que é o 'Preconceito Linguístico', muito estudado e combatido pelo professor e linguista brasileiro Marcos Bagno?",
        "opcoes": {
            "a": "O hábito de consultar o dicionário para aprender palavras novas.",
            "b": "A vontade de estudar outras línguas como inglês e espanhol.",
            "c": "O cuidado de revisar o texto antes de entregar para a professora.",
            "d": "A admiração pelos poemas de cordel do Nordeste.",
            "e": "A atitude injusta de rir, humilhar ou achar que alguém é menos inteligente por causa do seu sotaque ou do seu jeito popular de falar."
        },
        "explicacao": "O preconceito linguístico desrespeita a identidade das pessoas ao julgar seu valor humano pelo seu sotaque regional ou origem social.",
        "tag": "definicao-de-preconceito-linguistico"
    },
    {
        "num": 11, "nivel": "basico", "correta": "a",
        "enunciado": "Qual deve ser a nossa atitude quando um colega novo chega à escola vindo de outro estado ou da zona rural com um sotaque diferente do nosso?",
        "opcoes": {
            "a": "Acolher o colega com respeito e curiosidade positiva, valorizando as palavras e a riqueza cultural da região dele.",
            "b": "Rir toda vez que ele pronunciar uma palavra na sala de aula.",
            "c": "Proibir o colega de participar dos jogos no recreio.",
            "d": "Dizer que o jeito de falar da família dele está errado.",
            "e": "Mandar o colega ficar calado até mudar de voz."
        },
        "explicacao": "Respeitar a variedade linguística do colega é um dever de cidadania, empatia e valorização da diversidade cultural brasileira.",
        "tag": "combate-ao-preconceito-acolhimento-escolar"
    },
    {
        "num": 12, "nivel": "basico", "correta": "b",
        "enunciado": "Como se chama o vocabulário técnico usado por pessoas de uma mesma profissão (como médicos falando 'cefaleia' para dor de cabeça)?",
        "opcoes": {
            "a": "Parlenda infantil.",
            "b": "Jargão profissional.",
            "c": "Sotaque geográfico.",
            "d": "Verso livre.",
            "e": "Rubrica teatral."
        },
        "explicacao": "O jargão é a variedade técnica própria de um grupo profissional (médicos, advogados, mecânicos, pescadores).",
        "tag": "variacao-social-jargao-profissional"
    },
    {
        "num": 13, "nivel": "basico", "correta": "c",
        "enunciado": "O brinquedo de papel que voa preso a uma linha no vento é chamado de 'pipa' em São Paulo, 'arraia' na Bahia e 'pandorga' em Santa Catarina. Qual dos três nomes é o mais correto?",
        "opcoes": {
            "a": "Apenas 'pipa', porque os outros dois não existem no dicionário.",
            "b": "Apenas 'pandorga', porque tem mais letras consoantes.",
            "c": "Todos os três são legítimos e corretos dentro da língua portuguesa do Brasil, variando conforme a tradição de cada região.",
            "d": "Nenhum dos três, pois é proibido dar nomes aos brinquedos.",
            "e": "Apenas 'arraia', porque também é o nome de um peixe do mar."
        },
        "explicacao": "Na variação regional de vocabulário, não há uma região 'certa' e outra 'errada': todas as formas enriquecem o patrimônio da língua.",
        "tag": "legitimidade-das-variacoes-pipa-arraia-pandorga"
    },
    {
        "num": 14, "nivel": "basico", "correta": "d",
        "enunciado": "Por que a escola ensina a 'norma-padrão' (a variedade formal da língua) para todos os estudantes?",
        "opcoes": {
            "a": "Para fazer o aluno ter vergonha do jeito que seus avós falam em casa.",
            "b": "Para proibir o uso de conversas informais com os amigos.",
            "c": "Porque é a única forma de falar que permite sentir alegria.",
            "d": "Para garantir que todo estudante domine também o registro formal exigido nos livros, jornais, estudos e documentos públicos.",
            "e": "Para que todos os brasileiros percam o sotaque da sua cidade."
        },
        "explicacao": "Aprender a norma-padrão amplia a liberdade do aluno, dando a ele acesso aos textos científicos, literários e da vida pública sem apagar sua origem.",
        "tag": "papel-da-escola-no-ensino-da-norma-padrao"
    },
    {
        "num": 15, "nivel": "basico", "correta": "e",
        "enunciado": "Quando lemos um livro antigo do avô e encontramos palavras escritas como 'pharmacia' (com ph) ou 'elle' (com dois l), estamos vendo uma mudança:",
        "opcoes": {
            "a": "De gíria de internet atual.",
            "b": "De sotaque do interior de Goiás.",
            "c": "De linguagem teatral.",
            "d": "De erro da gráfica que imprimiu o livro ontem.",
            "e": "Histórica na ortografia da língua ao longo do tempo."
        },
        "explicacao": "As regras de escrita (ortografia) também mudam historicamente com o tempo, simplificando grafias antigas como 'pharmacia' para 'farmácia'.",
        "tag": "mudanca-historica-na-ortografia"
    },
    {
        "num": 16, "nivel": "basico", "correta": "a",
        "enunciado": "O grande poeta popular nordestino Patativa do Assaré escreveu versos lindos imitando na escrita a fala do homem do sertão ('ispia', 'prantá', 'cumé'). Por que ele fez isso?",
        "opcoes": {
            "a": "Por escolha artística, para retratar com verdade, beleza e orgulho a voz e a cultura do trabalhador sertanejo.",
            "b": "Porque ele não sabia o que era um poema nem o que era uma rima.",
            "c": "Para escrever uma notícia científica para uma enciclopédia.",
            "d": "Porque na época dele não existiam as letras 'e' e 'l' no alfabeto.",
            "e": "Para fazer uma bula de remédio vendida na farmácia."
        },
        "explicacao": "Na literatura e na música, registrar a variedade popular e sertaneja é um recurso expressivo que valoriza a identidade cultural do povo.",
        "tag": "patativa-do-assare-valorizacao-da-fala-sertaneja"
    },
    {
        "num": 17, "nivel": "basico", "correta": "b",
        "enunciado": "Nas mensagens rápidas de celular (como no WhatsApp), muitas pessoas escrevem 'vc', 'tb', 'blz' e 'pq'. Essa forma abreviada:",
        "opcoes": {
            "a": "Deve ser usada obrigatoriamente nas redações oficiais e cartas ao prefeito.",
            "b": "É uma variedade informal adaptada à rapidez da conversa digital entre amigos, mas não deve ser usada em textos formais da escola.",
            "c": "Mostra que quem usa celular desaprende a ler livros.",
            "d": "É a escrita oficial dos dicionários da língua portuguesa.",
            "e": "É proibida até mesmo em conversas com colegas de turma."
        },
        "explicacao": "O 'internetês' (vc, tb, blz) funciona bem na conversa rápida e informal da tela, bastando saber trocá-lo pela escrita completa nos textos formais.",
        "tag": "internetes-e-adequacao-ao-suporte-digital"
    },
    {
        "num": 18, "nivel": "basico", "correta": "c",
        "enunciado": "A fruta cítrica de gomos perfumados é chamada de 'mexerica' em Minas Gerais, 'tangerina' no Rio de Janeiro e 'bergamota' no Rio Grande do Sul. Isso comprova a riqueza do:",
        "opcoes": {
            "a": "Jargão dos médicos de hospital.",
            "b": "Alfabeto grego antigo.",
            "c": "Vocabulário regional das diferentes partes do Brasil.",
            "d": "Discurso indireto jornalístico.",
            "e": "Preconceito contra as frutas do campo."
        },
        "explicacao": "O par mexerica / tangerina / bergamota é um dos exemplos clássicos da variedade de palavras entre as regiões brasileiras.",
        "tag": "regionalismo-mexerica-tangerina-bergamota"
    },
    {
        "num": 19, "nivel": "basico", "correta": "d",
        "enunciado": "Comparar a escolha da linguagem com a 'escolha da roupa' (usar bermuda na praia e roupa social num casamento) ajuda a entender que:",
        "opcoes": {
            "a": "Só devemos usar roupa social até para nadar no mar.",
            "b": "As palavras têm cores e tecidos de algodão.",
            "c": "Falar de modo informal com a família é proibido por lei.",
            "d": "Devemos adequar o nosso registro (formal ou informal) ao lugar, ao momento e à pessoa com quem estamos falando.",
            "e": "Quem fala de modo formal não pode ter amigos."
        },
        "explicacao": "Na língua, o segredo é a adequação: tanto o registro informal quanto o formal têm seu momento certo de uso na vida social.",
        "tag": "analogia-da-roupa-adequacao-de-registro"
    },
    {
        "num": 20, "nivel": "basico", "correta": "e",
        "enunciado": "Qual fruta grande usada em doces e sopas é conhecida como 'abóbora' no Sudeste e como 'jerimum' em grande parte do Nordeste?",
        "opcoes": {
            "a": "Maçã.",
            "b": "Uva.",
            "c": "Melancia.",
            "d": "Banana.",
            "e": "Abóbora / jerimum."
        },
        "explicacao": "Abóbora e jerimum nomeiam exatamente o mesmo fruto em regiões diferentes do território brasileiro.",
        "tag": "regionalismo-abobora-e-jerimum"
    },

    # ================= NÍVEL INTERMEDIÁRIO (q21 - q40) =================
    {
        "num": 21, "nivel": "intermediario", "correta": "c",
        "enunciado": "Compare a pronúncia da palavra 'PORTA' em duas regiões: no interior de São Paulo e Goiás, o 'r' soa enrolado com a língua para trás; no Rio de Janeiro, soa aspirado na garganta. Qual pronúncia está certa?",
        "opcoes": {
            "a": "Apenas a do Rio de Janeiro, pois fica no litoral.",
            "b": "Apenas a de Goiás e São Paulo, pois fica no interior.",
            "c": "Ambas são variedades fonéticas (de som) legítimas do português brasileiro; na escrita, porém, as duas regiões escrevem igualmente 'porta'.",
            "d": "Nenhuma das duas, pois a letra 'r' não tem som em português.",
            "e": "Quem pronuncia diferente deve mudar a escrita para 'pórta' ou 'póhta'."
        },
        "explicacao": "Os sotaques variam na fala conforme a região, mas a ortografia unifica a escrita da palavra ('porta') para todos os falantes.",
        "tag": "variacao-fonetica-sotaque-vs-unidade-ortografica"
    },
    {
        "num": 22, "nivel": "intermediario", "correta": "d",
        "enunciado": "Leia a frase de um avô contando de sua juventude:\n'— Naquele tempo, eu vi um reclame na tevê sobre uma vitrola supimpa!'\nAs palavras 'reclame' (propaganda), 'vitrola' (toca-discos) e 'supimpa' (ótimo) revelam qual tipo de variação?",
        "opcoes": {
            "a": "Erros de concordância verbal do futuro.",
            "b": "Jargão técnico dos engenheiros espaciais de hoje.",
            "c": "Gírias inventadas ontem pelas crianças do 1º ano.",
            "d": "Variação histórica (e de geração), mostrando palavras e gírias que eram comuns em décadas passadas.",
            "e": "Linguagem de sinais sem som."
        },
        "explicacao": "Cada época histórica e cada geração tem palavras e gírias características ('reclame', 'supimpa') que marcam a memória da língua.",
        "tag": "identificacao-de-variacao-historica-geracional"
    },
    {
        "num": 23, "nivel": "intermediario", "correta": "e",
        "enunciado": "Um médico disse ao paciente: 'O senhor apresenta um quadro de rinite alérgica com prurido nasal'. Vendo que o paciente não entendeu, explicou: 'O senhor está com alergia e coceira no nariz'. O que o médico fez na segunda frase?",
        "opcoes": {
            "a": "Mudou o diagnóstico da doença para outra enfermidade.",
            "b": "Cometeu um erro médico grave ao usar a palavra 'nariz'.",
            "c": "Usou gírias de skatistas adolescentes.",
            "d": "Escreveu um poema com rimas alternadas.",
            "e": "Traduziu o seu jargão técnico ('prurido nasal') para a linguagem comum, adequando a fala ao entendimento do paciente."
        },
        "explicacao": "Saber sair do jargão profissional e usar palavras claras para quem não é da área é um exemplo fundamental de adequação situacional e empatia.",
        "tag": "adequacao-do-jargao-medico-ao-paciente"
    },
    {
        "num": 24, "nivel": "intermediario", "correta": "a",
        "enunciado": "O que o linguista Marcos Bagno quer dizer quando afirma que a escola deve formar cidadãos 'poliglotas dentro da própria língua'?",
        "opcoes": {
            "a": "Que o aluno deve conhecer e usar com segurança várias formas do português (a conversa familiar, a regional e a norma-padrão formal).",
            "b": "Que cada aluno precisa decorar vinte línguas estrangeiras antes dos dez anos.",
            "c": "Que ninguém no Brasil deve falar português.",
            "d": "Que devemos usar apenas gírias em todas as provas da escola.",
            "e": "Que só existe uma única frase possível para pedir água."
        },
        "explicacao": "Ser 'poliglota na própria língua' é dominar diferentes registros do português para saber qual escolher em cada situação da vida.",
        "tag": "conceito-poliglota-na-propria-lingua"
    },
    {
        "num": 25, "nivel": "intermediario", "correta": "b",
        "enunciado": "Em uma crônica de Fernando Sabino, dois personagens conversam no mercado usando frases curtas e informais: '— Cadê o troco? / — Tá aqui na mão!'. Por que o autor usou 'Cadê' e 'Tá' no diálogo em vez de 'Onde está'?",
        "opcoes": {
            "a": "Porque o escritor Fernando Sabino não conhecia a palavra 'onde'.",
            "b": "Para dar naturalidade e realismo ao diálogo, reproduzindo o jeito espontâneo como as pessoas realmente conversam no cotidiano.",
            "c": "Porque o texto era uma lei oficial do governo federal.",
            "d": "Para impedir que os leitores entendessem a conversa.",
            "e": "Porque na época dele era proibido escrever o verbo 'estar' inteiro."
        },
        "explicacao": "Na literatura (especialmente em crônicas e contos), os escritores usam o registro coloquial nas falas para dar vida e autenticidade às personagens.",
        "tag": "uso-expressivo-do-registro-coloquial-na-cronica"
    },
    {
        "num": 26, "nivel": "intermediario", "correta": "c",
        "enunciado": "Compare as duas frases que transmitem o mesmo aviso:\nFrase 1: 'Galera, não vai rolar treino hoje pq a quadra tá molhada!' \nFrase 2: 'Informamos aos estudantes que o treino de hoje foi suspenso porque a quadra está molhada.'\nOnde cada frase deve circular?",
        "opcoes": {
            "a": "A Frase 1 em um documento oficial do diretor e a Frase 2 no grupo de figurinhas.",
            "b": "Ambas são proibidas de serem escritas em qualquer lugar.",
            "c": "A Frase 1 em uma mensagem rápida entre colegas do time; a Frase 2 em um comunicado oficial da direção da escola aos pais e alunos.",
            "d": "A Frase 2 é uma gíria juvenil e a Frase 1 é um texto científico.",
            "e": "A Frase 1 só pode ser lida por adultos de terno."
        },
        "explicacao": "Ambas comunicam o mesmo fato (cancelamento do treino por quadra molhada), mas ajustam o vocabulário e a escrita ao veículo e ao leitor.",
        "tag": "comparacao-aviso-informal-vs-comunicado-oficial"
    },
    {
        "num": 27, "nivel": "intermediario", "correta": "d",
        "enunciado": "Em diferentes lugares do Brasil, o pãozinho de padaria é chamado de 'pão francês' (São Paulo), 'pão de sal' (Minas Gerais e Espírito Santo), 'cacetinho' (Rio Grande do Sul) e 'carioquinha' (Ceará). Se um mineiro pede 'pão de sal', ele está:",
        "opcoes": {
            "a": "Pedindo um saco de sal puro sem farinha.",
            "b": "Falando uma língua estrangeira da Europa.",
            "c": "Cometendo um erro de gramática que precisa ser corrigido.",
            "d": "Usando naturalmente a variedade regional do vocabulário do seu estado para nomear o mesmo pãozinho.",
            "e": "Tentando confundir o padeiro de propósito."
        },
        "explicacao": "A diversidade de nomes para os alimentos do cotidiano reflete a história e a cultura alimentar de cada região brasileira.",
        "tag": "regionalismo-pao-frances-pao-de-sal-cacetinho"
    },
    {
        "num": 28, "nivel": "intermediario", "correta": "e",
        "enunciado": "Por que afirmar que 'quem fala com variedade popular ou do campo não sabe português' é uma mentira do ponto de vista da ciência da linguagem?",
        "opcoes": {
            "a": "Porque no campo ninguém conversa com ninguém.",
            "b": "Porque a variedade popular não usa verbos nem substantivos.",
            "c": "Porque os moradores do campo falam apenas em inglês.",
            "d": "Porque apenas robôs sabem falar português de verdade.",
            "e": "Porque todo falante nativo organiza frases completas, se comunica com clareza e segue regras lógicas próprias da sua variedade linguística."
        },
        "explicacao": "Quando alguém diz 'nós plantemo dois pé de milho', há sujeito, verbo no passado, quantidade e objeto: a comunicação é 100% eficaz e estruturada.",
        "tag": "logica-e-eficacia-comunicativa-das-variedades-populares"
    },
    {
        "num": 29, "nivel": "intermediario", "correta": "a",
        "enunciado": "Leia a frase dita na conversa falada espontânea de quase todos os brasileiros: 'Me empresta o seu lápis de cor?'. Se o aluno precisar escrevê-la em um texto muito formal da norma-padrão ('Empreste-me o seu lápis'), o que mudou?",
        "opcoes": {
            "a": "Mudou o registro (do informal falado para o formal escrito), sem que a primeira frase deixe de ser legítima na conversa.",
            "b": "Na primeira frase a pessoa estava pedindo uma borracha e na segunda um lápis.",
            "c": "A segunda frase é uma gíria usada apenas em jogos de videogame.",
            "d": "A primeira frase é incompreensível para qualquer brasileiro.",
            "e": "Mudou a região do país do Norte para o Sul."
        },
        "explicacao": "Na fala cotidiana brasileira, começar com 'Me empresta' é o uso normal e geral; na escrita formal monitorada, emprega-se 'Empreste-me'.",
        "tag": "diferenca-fala-cotidiana-vs-escrita-monitorada"
    },
    {
        "num": 30, "nivel": "intermediario", "correta": "b",
        "enunciado": "Qual situação abaixo exemplifica um caso de PRECONCEITO LINGUÍSTICO que deve ser rejeitado?",
        "opcoes": {
            "a": "Um dicionário registrar as palavras 'mandioca', 'aipim' e 'macaxeira'.",
            "b": "Um entrevistador de tevê debochar da pronúncia de um trabalhador rural e não ouvir a denúncia importante que ele estava fazendo sobre a seca.",
            "c": "Uma professora ensinar como escrever uma carta de solicitação para a prefeitura.",
            "d": "Uma turma de 5º ano montar um mural com expressões típicas dos cinco cantos do Brasil.",
            "e": "Um poeta escrever um cordel usando rimas populares do Nordeste."
        },
        "explicacao": "Desqualificar a mensagem ou a dignidade de um cidadão por causa de sua pronúncia regional ou popular é a forma mais grave de preconceito linguístico.",
        "tag": "identificacao-de-caso-de-preconceito-linguistico"
    },
    {
        "num": 31, "nivel": "intermediario", "correta": "c",
        "enunciado": "Observe os termos usados por um narrador de futebol no rádio: 'O camisa dez deu um drible da vaca, mandou um chutaço na gaveta e guardou no fundo do barbante!'. Que tipo de variedade aparece aí?",
        "opcoes": {
            "a": "Linguagem formal de um tribunal de justiça.",
            "b": "Português arcaico do século XVI.",
            "c": "Jargão e expressões figuradas próprias do universo esportivo do futebol ('drible da vaca', 'na gaveta', 'no barbante').",
            "d": "Verbete científico de zoologia sobre vacas.",
            "e": "Bula de medicamento para dor muscular."
        },
        "explicacao": "No futebol, 'gaveta' (ângulo superior do gol) e 'barbante' (rede) fazem parte do vocabulário expressivo daquele grupo e atividade.",
        "tag": "jargao-e-expressoes-do-futebol"
    },
    {
        "num": 32, "nivel": "intermediario", "correta": "d",
        "enunciado": "Na variedade popular oral, muitas vezes a marca de plural fica apenas na primeira palavra ('as menina bonita', 'os livro novo') em vez de repetir o 's' em todas ('as meninas bonitas', 'os livros novos'). Por que quem ouve entende perfeitamente que é mais de um?",
        "opcoes": {
            "a": "Porque as pessoas adivinham por mágica sem ouvir a frase.",
            "b": "Porque na verdade a pessoa está falando de uma menina só.",
            "c": "Porque a letra 's' não indica plural em nenhuma palavra.",
            "d": "Porque a palavra inicial ('as', 'os') já carrega e informa claramente a ideia de plural para todo o conjunto.",
            "e": "Porque na escrita formal padrão também não se usa a letra 's'."
        },
        "explicacao": "Na fala popular rápida, ocorre uma economia: o artigo no plural ('os', 'as') já garante a informação de quantidade, embora a norma-padrão escrita exija o plural em todos os termos.",
        "tag": "compreensao-da-marca-de-plural-na-variedade-popular"
    },
    {
        "num": 33, "nivel": "intermediario", "correta": "e",
        "enunciado": "Se um estudante vai escrever uma peça teatral ou um conto cujo personagem principal é um surfista jovem conversando na praia com os amigos, qual variedade linguística deixará as falas desse personagem mais convincentes?",
        "opcoes": {
            "a": "Fazer o surfista falar como um rei medieval de quinhentos anos atrás.",
            "b": "Usar apenas termos médicos de cirurgia cardíaca nas falas dele.",
            "c": "Proibir o personagem de falar qualquer palavra na praia.",
            "d": "Colocar o surfista lendo uma lei tributária para as ondas.",
            "e": "Usar o registro informal com gírias do grupo de surfistas ('onda irada', 'mar mexido'), adequando a fala ao personagem.",
        },
        "explicacao": "Na criação literária e teatral, adequar o modo de falar à idade, ao ambiente e ao grupo social da personagem constrói verossimilhança.",
        "tag": "adequacao-da-variedade-ao-perfil-da-personagem"
    },
    {
        "num": 34, "nivel": "intermediario", "correta": "a",
        "enunciado": "Qual é a diferença entre os conceitos de 'CERTO / ERRADO' (da visão preconceituosa) e 'ADEQUADO / INADEQUADO' (da visão moderna do ensino de língua)?",
        "opcoes": {
            "a": "A visão de 'adequado/inadequado' ensina que nenhuma variedade é feia, mas cada situação (recreio vs jornal) pede o registro certo.",
            "b": "Não existe nenhuma diferença: falar 'tá bom' em casa é um crime proibido.",
            "c": "A visão de 'adequado' diz que podemos escrever gírias e abreviações em qualquer documento oficial.",
            "d": "Ambas as visões proíbem os sotaques do interior do Brasil.",
            "e": "A visão moderna proíbe o ensino da norma-padrão nas escolas."
        },
        "explicacao": "Substituir o rótulo absoluto de 'erro' pelo critério de 'adequação à situação comunicativa' combate o preconceito e ensina o uso consciente da norma-padrão.",
        "tag": "criterio-de-adequacao-vs-visao-preconceituosa"
    },
    {
        "num": 35, "nivel": "intermediario", "correta": "b",
        "enunciado": "No estado de Santa Catarina e no Paraná, o semáforo de trânsito é muitas vezes chamado de 'sinaleiro' ou 'sinaleira'; em São Paulo, é 'farol'; no Rio de Janeiro e em Minas Gerais, é 'sinal'. O que aconteceria se um paulista dissesse em Minas 'Parei no farol vermelho'?",
        "opcoes": {
            "a": "Seria multado pela polícia por falar uma palavra proibida.",
            "b": "Pelo contexto ('parei no... vermelho' no trânsito), o mineiro entenderia que 'farol' ali é o 'sinal' (semáforo), trocando cultura.",
            "c": "O mineiro acharia que ele navegou de navio até uma ilha do mar.",
            "d": "Os dois teriam que conversar apenas por desenhos no papel.",
            "e": "A palavra 'farol' deixaria de existir em São Paulo."
        },
        "explicacao": "Mesmo com variações regionais, o contexto da conversa e a base comum da língua portuguesa permitem que brasileiros de todos os estados se compreendam.",
        "tag": "intercompreensao-entre-regionalismos-farol-sinal-sinaleiro"
    },
    {
        "num": 36, "nivel": "intermediario", "correta": "c",
        "enunciado": "Por que palavras novas como 'deletar', 'salvar o arquivo', 'postar', 'curtir' e 'linkar' entraram no vocabulário cotidiano dos brasileiros nas últimas décadas?",
        "opcoes": {
            "a": "Porque já eram usadas por Pedro Álvares Cabral no ano de 1500.",
            "b": "Porque são nomes de árvores nativas do interior da Bahia.",
            "c": "Porque a língua acompanha as transformações históricas e tecnológicas da sociedade, criando ou adaptando palavras para as novas ações digitais.",
            "d": "Porque o dicionário proibiu o uso dos verbos 'apagar' e 'guardar'.",
            "e": "Porque são sotaques exclusivos dos moradores do Rio Grande do Sul."
        },
        "explicacao": "A chegada dos computadores e da internet gerou novas práticas sociais, e a língua viva rapidamente incorporou novos verbos para nomeá-las.",
        "tag": "variacao-historica-novas-palavras-da-tecnologia"
    },
    {
        "num": 37, "nivel": "intermediario", "correta": "d",
        "enunciado": "Leia os versos populares:\n'Lá no meu sertão querido,\nQuando a chuva cai no chão,\nTodo mato ressequido\nFica verde de emoção.'\nEmbora fale do sertão, essa quadra foi escrita próxima da norma-padrão. Já em outro poema lê-se: 'Quano a chuva cai no chão / Tudo fica bão demais'. Qual é a conclusão correta sobre os dois poemas?",
        "opcoes": {
            "a": "Apenas o primeiro é poesia, pois o segundo tem palavras populares.",
            "b": "Apenas o segundo é poesia, pois no sertão é proibido usar a norma-padrão.",
            "c": "Ambos são notícias de jornal sobre previsão do tempo.",
            "d": "Ambos têm valor poético, ritmo e emoção: o primeiro usa o registro padrão e o segundo escolhe imitar na escrita a sonoridade afetiva da fala regional.",
            "e": "Nenhum dos dois faz parte da literatura brasileira."
        },
        "explicacao": "O poeta tem liberdade estética para escolher tanto o registro padrão quanto o registro regional/popular conforme o efeito artístico que deseja criar.",
        "tag": "liberdade-poetica-registro-padrao-e-registro-regional"
    },
    {
        "num": 38, "nivel": "intermediario", "correta": "e",
        "enunciado": "Quando um aluno escreve na redação escolar informativa 'A gente fomos fazer a pesquisa', como o professor deve orientá-lo sem praticar preconceito linguístico?",
        "opcoes": {
            "a": "Humilhar o aluno na frente da sala dizendo que ele não sabe falar.",
            "b": "Dizer que a expressão 'a gente' é feia e nunca pode ser dita nem no recreio.",
            "c": "Ignorar e não ensinar como se escreve nos textos formais.",
            "d": "Mandar o aluno copiar quinhentas vezes a palavra 'nós'.",
            "e": "Explicar com respeito que na fala rápida isso ocorre, mas que na escrita formal usamos 'A gente foi' ou 'Nós fomos'."
        },
        "explicacao": "O ensino respeitoso explica a regra da norma-padrão ('a gente foi' / 'nós fomos') como ampliação de repertório para textos formais, sem ridicularizar o aluno.",
        "tag": "ensino-respeitoso-da-concordancia-a-gente-foi-nos-fomos"
    },
    {
        "num": 39, "nivel": "intermediario", "correta": "a",
        "enunciado": "Além das diferenças entre as regiões do Brasil, a língua portuguesa também é falada em outros países (como Portugal, Angola, Moçambique e Cabo Verde). Se em Portugal 'ônibus' se diz 'autocarro' e 'celular' se diz 'telemóvel', isso mostra que:",
        "opcoes": {
            "a": "A variação geográfica ocorre também entre os diferentes países que falam a mesma língua portuguesa no mundo.",
            "b": "Em Portugal não se fala a língua portuguesa.",
            "c": "Os brasileiros são obrigados a falar 'autocarro' quando pegam ônibus em São Paulo.",
            "d": "Em Angola e Portugal não existem ônibus nem telefones celulares.",
            "e": "Apenas um país do mundo pode ser dono exclusivo da língua."
        },
        "explicacao": "O português é uma língua internacional plurinacional: cada país lusófono possui seu sotaque e seu vocabulário próprio, igualmente legítimos.",
        "tag": "variacao-geografica-entre-paises-lusofonos"
    },
    {
        "num": 40, "nivel": "intermediario", "correta": "b",
        "enunciado": "Por que as gírias criadas pelos jovens costumam mudar tão rápido (uma gíria muito usada há dez anos pode parecer 'antiga' para as crianças de hoje)?",
        "opcoes": {
            "a": "Porque existe uma lei que proíbe usar a mesma gíria por mais de um mês.",
            "b": "Porque as gírias nascem para criar identidade e novidade dentro de cada geração de jovens, renovando-se rapidamente com a cultura e a internet.",
            "c": "Porque as gírias são termos científicos criados em laboratórios.",
            "d": "Porque ninguém no Brasil consegue lembrar palavras de duas sílabas.",
            "e": "Porque as gírias só existem em livros de história antiga."
        },
        "explicacao": "Diferentemente do vocabulário básico da língua (como 'água', 'casa', 'sol'), as gírias juvenis têm alta rotatividade para marcar o estilo de cada nova geração.",
        "tag": "dinamica-de-renovacao-das-girias-juvenis"
    },

    # ================= NÍVEL DIFÍCIL (q41 - q60) =================
    {
        "num": 41, "nivel": "dificil", "correta": "e",
        "enunciado": "Analise as frases:\nI. 'Oxente, traga esse jerimum!'\nII. 'As moças iam à botica após lerem o reclame.'\nIII. 'O paciente apresentou quadro febril agudo.'\nIV. 'Mano, aquela fase do jogo tava insana!'\nQual opção classifica a variação em I, II, III e IV?",
        "opcoes": {
            "a": "I: Histórica; II: Regional; III: Gíria juvenil; IV: Jargão médico.",
            "b": "Todas as quatro frases são exemplos exclusivos de variação histórica do século passado.",
            "c": "I: Jargão médico; II: Gíria juvenil; III: Regional; IV: Histórica.",
            "d": "Nenhuma das frases pertence à língua portuguesa falada no Brasil.",
            "e": "I: Regional/geográfica; II: Histórica; III: Social (jargão médico); IV: Social (gíria jovem) e informal."
        },
        "explicacao": "- **Etapa 1:** Em I, 'oxente' e 'jerimum' marcam a região Nordeste (regional); em II, 'botica' e 'reclame' marcam época passada (histórica).\n- **Etapa 2:** Em III, termos clínicos marcam a profissão médica (jargão social); em IV, 'mano' e 'insana' marcam a gíria juvenil informal.",
        "tag": "classificacao-integrada-das-quatro-dimensoes-da-variacao"
    },
    {
        "num": 42, "nivel": "dificil", "correta": "a",
        "enunciado": "Sofia recebeu no WhatsApp a seguinte mensagem da prima: 'Oiê! Vc vai na festa da Bia hj? Me avisa pq minha mãe dá carona pra nós duas!'. Como Sofia deve reescrever o conteúdo dessa pergunta caso precise enviá-la em um bilhete formal para a secretaria da escola sobre uma excursão?",
        "opcoes": {
            "a": "'Prezada Secretaria, gostaria de confirmar se haverá a excursão hoje, pois minha mãe poderá oferecer transporte para mim e minha colega.'",
            "b": "'Oiê secretaria! Vc vai na excursão hj? Pq minha mãe dá carona!'",
            "c": "'Vossa Mercê irá à botica hoje de carruagem?'",
            "d": "'Não vou escrever nada porque bilhetes formais não usam palavras.'",
            "e": "'Oxente, guri, cadê a pandorga da excursão?'"
        },
        "explicacao": "- **Etapa 1:** Identificam-se na mensagem original as marcas de intimidade e abreviação digital ('Oiê', 'Vc', 'hj', 'pq', 'dá carona').\n- **Etapa 2:** Na retextualização para a secretaria escolar, adota-se vocativo formal ('Prezada Secretaria'), escrita por extenso e vocabulário padrão.",
        "tag": "retextualizacao-de-mensagem-digital-para-bilhete-formal"
    },
    {
        "num": 43, "nivel": "dificil", "correta": "b",
        "enunciado": "Leia o trecho de um poema inspirado em Patativa do Assaré:\n'Eu sou fio do Nordeste,\nNão nego meu naturá,\nMas sei ler livro de estudo\nE também sei trabaiá.'\nO que o eu lírico defende nesses quatro versos?",
        "opcoes": {
            "a": "Que quem nasce no Nordeste não deve frequentar a escola nem ler livros.",
            "b": "O orgulho de sua identidade e variedade regional ('fio', 'naturá', 'trabaiá') aliado à capacidade plena de estudar, ler e aprender novos saberes.",
            "c": "Que os livros de estudo devem ser jogados fora porque atrapalham o trabalho.",
            "d": "Que ele tem vergonha do lugar onde nasceu e quer esquecer sua origem.",
            "e": "Que o poema é uma notícia científica sobre geografia urbana."
        },
        "explicacao": "- **Etapa 1:** Nos dois primeiros versos, o eu lírico afirma com dignidade sua raiz cultural e sua fala sertaneja.\n- **Etapa 2:** Nos dois últimos versos, desconstrói o preconceito linguístico, mostrando que falar a variedade popular convive perfeitamente com a leitura, o estudo e o trabalho.",
        "tag": "analise-poetica-identidade-regional-e-combate-ao-preconceito"
    },
    {
        "num": 44, "nivel": "dificil", "correta": "c",
        "enunciado": "Em uma pesquisa escolar, Pedro descobriu que palavras como 'abacaxi', 'pipoca', 'peteca', 'capivara' e 'mandioca' vieram da língua indígena Tupi, e palavras como 'caçula', 'cafuné', 'moleque', 'quitanda' e 'samba' vieram de línguas africanas (como o Quimbundo e o Iorubá). O que essa descoberta comprova?",
        "opcoes": {
            "a": "Que essas palavras devem ser retiradas do dicionário porque não vieram da Europa.",
            "b": "Que os povos indígenas e africanos não deixaram nenhuma marca na língua do Brasil.",
            "c": "Que o português brasileiro formou sua identidade histórica e cultural pelo encontro e pela contribuição riquíssima dos povos indígenas e africanos.",
            "d": "Que 'pipoca' e 'cafuné' são gírias criadas ontem na internet.",
            "e": "Que ninguém no Brasil entende o significado de 'abacaxi' ou 'caçula'."
        },
        "explicacao": "- **Etapa 1:** Analisa-se a origem histórica (etimológica) de palavras essenciais do cotidiano brasileiro.\n- **Etapa 2:** Conclui-se que a variedade brasileira do português guarda em seu vocabulário a memória viva das matrizes indígenas e africanas.",
        "tag": "formacao-historica-do-portugues-brasileiro-tupi-e-linguas-africanas"
    },
    {
        "num": 45, "nivel": "dificil", "correta": "d",
        "enunciado": "Durante a revisão de um conto (Cap. 18), a aluna Helena escreveu:\nNarrador: 'O cientista entrou no laboratório silencioso e analisou a lâmina no microscópio.'\nFala do filho pequeno de 4 anos que entrou correndo: '— Papai, óia o bichinho que eu achei no jardim!'\nNa revisão, ela deve corrigir 'óia' para 'olhe' na fala da criança de 4 anos?",
        "opcoes": {
            "a": "Sim, pois em contos literários crianças de 4 anos são obrigadas a falar como cientistas adultos.",
            "b": "Não, mas ela deve mudar a frase do narrador para 'O cientista zoiou o microscópio'.",
            "c": "Sim, e deve apagar a personagem da criança da história.",
            "d": "Não! O narrador mantém a norma-padrão, mas na fala da criança de 4 anos a forma 'óia' dá realismo e ternura à personagem.",
            "e": "Sim, porque a palavra 'jardim' não combina com 'bichinho'."
        },
        "explicacao": "- **Etapa 1:** Separa-se o plano do narrador (que segue o registro padrão literário) do plano do discurso direto das personagens.\n- **Etapa 2:** Na voz de uma criança de 4 anos falando com o pai, a marca oral infantil ('óia') é estilisticamente adequada e verossímil.",
        "tag": "distincao-registro-do-narrador-vs-fala-verossimil-da-personagem"
    },
    {
        "num": 46, "nivel": "dificil", "correta": "e",
        "enunciado": "Compare duas atitudes diante da fala 'Nóis fumo na feira comprá macaxeira':\nAtitude 1: 'Essa pessoa fala tudo errado e não pensa direito.'\nAtitude 2: 'Essa frase comunica bem na variedade popular; na escrita formal padrão, escrevemos: Nós fomos à feira comprar macaxeira.'\nPor que a Atitude 2 é a correta?",
        "opcoes": {
            "a": "Porque a Atitude 2 proíbe as pessoas de irem à feira livre.",
            "b": "Porque a Atitude 1 é mais científica e respeitosa com os brasileiros.",
            "c": "Porque a palavra 'macaxeira' é proibida na escrita formal.",
            "d": "Porque na Atitude 2 ninguém aprende a escrever na norma-padrão.",
            "e": "Porque a Atitude 2 rejeita o preconceito linguístico (respeitando a fala popular) e, ao mesmo tempo, ensina a escrita na norma-padrão."
        },
        "explicacao": "- **Etapa 1:** A Atitude 1 comete preconceito linguístico ao confundir variedade popular com falta de inteligência.\n- **Etapa 2:** A Atitude 2 une respeito humano e rigor pedagógico: valida a comunicação oral popular e demonstra como reescrevê-la no registro padrão.",
        "tag": "postura-cientifica-e-pedagogica-diante-da-variedade-popular"
    },
    {
        "num": 47, "nivel": "dificil", "correta": "a",
        "enunciado": "Em uma entrevista de jornal (Cap. 11) com um pescador artesanal da Bahia, ele contou: 'Quando o vento sul sopra forte e o mar fica grosso, a gente recolhe a tarrafa e encosta o saveiro na beira'. Como o repórter deve agir ao publicar essa fala?",
        "opcoes": {
            "a": "Manter a fala do pescador entre aspas (valorizando termos como 'mar grosso', 'tarrafa' e 'saveiro') e explicá-los ao leitor.",
            "b": "Apagar a entrevista porque pescadores usam palavras do mar.",
            "c": "Trocar 'saveiro' por 'helicóptero' e 'tarrafa' por 'computador'.",
            "d": "Zombar do pescador no título da reportagem.",
            "e": "Reescrever a fala fingindo que o pescador falou em linguagem de advogado."
        },
        "explicacao": "- **Etapa 1:** Expressões como 'mar grosso' (mar agitado), 'tarrafa' (rede de pesca) e 'saveiro' (barco tradicional) constituem o rico saber técnico e regional do pescador.\n- **Etapa 2:** O bom jornalismo preserva a voz real do entrevistado e contextualiza o vocabulário para o público.",
        "tag": "preservacao-da-voz-e-vocabulario-tradicional-em-entrevista"
    },
    {
        "num": 48, "nivel": "dificil", "correta": "b",
        "enunciado": "Lucas pediu a mesma informação para três pessoas:\n1. Ao irmão: '— Mano, que horas sai o busão?'\n2. A um adulto no ponto: '— Com licença, o senhor sabe a que horas passa o ônibus?'\n3. Em e-mail à empresa: 'Solicito o horário do ônibus escolar.'\nQue competência Lucas demonstrou?",
        "opcoes": {
            "a": "Falta de personalidade, pois ele deveria falar 'busão' no e-mail e 'Solicito informações' para o irmão.",
            "b": "Competência de adequação situacional: ajustou a formalidade conforme a intimidade com o ouvinte e o meio (fala vs e-mail).",
            "c": "Variação histórica de três séculos diferentes.",
            "d": "Preconceito linguístico contra o irmão gêmeo.",
            "e": "Desconhecimento da norma-padrão da língua portuguesa."
        },
        "explicacao": "- **Etapa 1:** Lucas avalia quem é o interlocutor em cada cena: irmão (intimidade máxima), adulto desconhecido (respeito cordial) e instituição (formalidade escrita).\n- **Etapa 2:** Ele seleciona no seu repertório o vocabulário ('busão' vs 'ônibus') e a estrutura ('que horas sai' vs 'Solicito informações') ideais para cada contexto.",
        "tag": "competencia-de-adequacao-em-tres-niveis-de-formalidade"
    },
    {
        "num": 49, "nivel": "dificil", "correta": "c",
        "enunciado": "Por que quando ouvimos uma música sertaneja de raiz, um samba antigo ou um repente nordestino encontramos construções como 'Pra mode a gente ser feliz' ou 'As folha secas caíram no chão', e isso NÃO estraga a beleza da canção?",
        "opcoes": {
            "a": "Porque na música ninguém presta atenção na letra, apenas nos instrumentos.",
            "b": "Porque os compositores brasileiros não sabem cantar em português.",
            "c": "Porque na música e na poesia essas formas populares trazem o ritmo, a emoção e a identidade cultural das comunidades.",
            "d": "Porque é proibido usar concordância padrão em qualquer música.",
            "e": "Porque todas as músicas são textos científicos de biologia."
        },
        "explicacao": "- **Etapa 1:** A canção popular brasileira nasce da vivência oral das diversas regiões e camadas sociais do país.\n- **Etapa 2:** Manter essas marcas linguísticas preserva a musicalidade original, a métrica dos versos e a verdade afetiva da obra artística.",
        "tag": "valor-estetico-e-cultural-da-variedade-popular-na-musica"
    },
    {
        "num": 50, "nivel": "dificil", "correta": "d",
        "enunciado": "Analise a situação: Um aluno escreveu uma Carta de Solicitação para o Prefeito (Cap. 13) dizendo: 'Fala aí, Prefeito, suave? A praça aqui tá mó esburacada, manda arrumar logo aí, blz?'. Qual é o problema desse texto?",
        "opcoes": {
            "a": "O problema é que o aluno mora em outro estado do Brasil.",
            "b": "Não há problema nenhum, pois cartas oficiais ao prefeito devem usar gírias e abreviações.",
            "c": "O problema é pedir o conserto da praça, que é proibido pelo ECA.",
            "d": "Houve inadequação de registro: para uma carta enviada a uma autoridade, o gênero pede o registro formal em vez de gírias.",
            "e": "O problema é que a palavra 'praça' não existe no dicionário."
        },
        "explicacao": "- **Etapa 1:** As gírias ('suave', 'mó') e abreviações ('tá', 'blz') não são erros em um bate-papo entre amigos.\n- **Etapa 2:** Porém, dentro do gênero Carta de Solicitação enviada ao poder público, elas são inadequadas à formalidade exigida pela situação comunicativa.",
        "tag": "diagnostico-de-inadequacao-de-registro-em-carta-oficial"
    },
    {
        "num": 51, "nivel": "dificil", "correta": "e",
        "enunciado": "Em um dicionário escolar (Cap. 08), ao procurar a palavra 'GURI', o estudante encontra: *guri (s.m.) [Bras., Sul] 1. Menino, garoto.* O que significa a marcação *[Bras., Sul]* colocada entre colchetes pelo dicionário?",
        "opcoes": {
            "a": "Que a palavra é um erro proibido em todo o território nacional.",
            "b": "Que a palavra só pode ser dita quando a bússola aponta para o sul.",
            "c": "Que se trata de uma gíria inventada ontem na internet.",
            "d": "Que a palavra pertence ao jargão dos médicos cardiologistas.",
            "e": "É uma marca de variação regional (geográfica), informando ao leitor que o termo é típico do português brasileiro falado especialmente na Região Sul."
        },
        "explicacao": "- **Etapa 1:** Os bons dicionários registram a riqueza de todas as regiões do país.\n- **Etapa 2:** As rubricas entre colchetes indicam a área geográfica de maior uso da palavra (regionalismo), legitimando-a no léxico nacional.",
        "tag": "leitura-de-marca-de-regionalismo-no-verbete-de-dicionario"
    },
    {
        "num": 52, "nivel": "dificil", "correta": "a",
        "enunciado": "Compare dois fenômenos da fala brasileira:\n1. Em quase todo o Brasil, na fala natural, pronunciamos a palavra escrita 'LEITE' com som final de 'i' ([leiti]) e 'MENINO' com som final de 'u' ([meninu]).\n2. Na escrita, porém, todos escrevemos 'leite' com 'e' e 'menino' com 'o'.\nO que isso nos ensina desde o Cap. 01 até o Cap. 20?",
        "opcoes": {
            "a": "Que fala e escrita funcionam de modos próprios: a pronúncia varia na voz de todos, mas a ortografia mantém uma escrita única.",
            "b": "Que quem pronuncia [leiti] no café da manhã está cometendo um erro grave de fala.",
            "c": "Que deveríamos mudar a escrita nos livros para 'leiti' e 'meninu'.",
            "d": "Que só fala certo quem pronuncia cada letra como um robô mecânico.",
            "e": "Que as vogais 'e' e 'o' desapareceram do alfabeto português."
        },
        "explicacao": "- **Etapa 1:** Na oralidade brasileira (inclusive de professores, jornalistas e escritores), as vogais finais 'e' e 'o' átonas soam naturalmente como [i] e [u].\n- **Etapa 2:** Compreender essa diferença entre pronúncia viva e convenção ortográfica evita erros na escrita e combate o preconceito na fala.",
        "tag": "relacao-entre-pronuncia-natural-da-fala-e-convencao-ortografica"
    },
    {
        "num": 53, "nivel": "dificil", "correta": "b",
        "enunciado": "Leia o diálogo na feira cultural:\n**ANA (da Bahia)**: — Lá em Salvador comemos cuscuz de milho com ovo no café!\n**TIAGO (do Paraná)**: — Que legal! Lá em Curitiba minha vó faz cuscuz doce, com tapioca e coco!\nO que aconteceu com a palavra 'cuscuz' nessa conversa?",
        "opcoes": {
            "a": "Os dois brigaram porque só pode existir uma receita no país.",
            "b": "A palavra 'cuscuz' apresenta variação regional de sentido culinário, e a conversa respeitosa ampliou a cultura dos dois.",
            "c": "Tiago praticou preconceito linguístico contra a comida da Bahia.",
            "d": "Ana usou um jargão profissional de engenharia civil.",
            "e": "Ficou provado que a palavra 'cuscuz' é uma gíria de internet."
        },
        "explicacao": "- **Etapa 1:** Observa-se que o mesmo vocábulo pode nomear preparos culturais distintos conforme a região do Brasil.\n- **Etapa 2:** A atitude de escuta curiosa ('Que legal, Ana!') transforma a diferença regional em troca afetiva e aprendizado mútuo.",
        "tag": "troca-intercultural-e-variacao-semantica-regional"
    },
    {
        "num": 54, "nivel": "dificil", "correta": "c",
        "enunciado": "Por que o preconceito linguístico muitas vezes atinge com mais força o modo de falar das pessoas mais pobres, dos trabalhadores braçais ou dos moradores do campo, e quase nunca atinge quando uma pessoa rica ou famosa comete o mesmo desvio da norma-padrão?",
        "opcoes": {
            "a": "Porque as pessoas ricas e famosas nunca usam a fala informal.",
            "b": "Porque no campo as palavras têm mais sílabas do que na cidade.",
            "c": "Porque o preconceito linguístico é um preconceito social disfarçado: julga-se a origem humilde da pessoa usando a língua como desculpa.",
            "d": "Porque a gramática tem regras diferentes dependendo do salário da pessoa.",
            "e": "Porque na cidade ninguém usa pronomes nem verbos."
        },
        "explicacao": "- **Etapa 1:** Como explica Marcos Bagno, todas as pessoas fazem simplificações na fala cotidiana.\n- **Etapa 2:** Quando a sociedade zomba apenas da fala do trabalhador humilde ou sertanejo, revela-se que a discriminação é social e econômica, exigindo consciência crítica cidadã.",
        "tag": "reflexao-critica-preconceito-linguistico-como-preconceito-social"
    },
    {
        "num": 55, "nivel": "dificil", "correta": "d",
        "enunciado": "Imagine que uma turma do 5º ano de Minas Gerais vai fazer uma videochamada com uma turma do 5º ano do Rio Grande do Sul e outra de Pernambuco. Qual projeto abaixo valoriza melhor a variação linguística nesse encontro?",
        "opcoes": {
            "a": "Proibir os alunos de falarem para que ninguém perceba os sotaques.",
            "b": "Fazer uma competição para decidir qual dos três estados fala o 'único português certo' e dar nota zero aos outros dois.",
            "c": "Mandar todos lerem apenas números matemáticos sem palavras.",
            "d": "Criar juntos um 'Dicionário Ilustrado da Turma', registrando com orgulho os sotaques, brincadeiras e expressões de cada região.",
            "e": "Exigir que todos imitem o sotaque de outro país estrangeiro."
        },
        "explicacao": "- **Etapa 1:** O encontro entre estudantes de diferentes regiões é uma oportunidade pedagógica viva para ouvir e celebrar a diversidade do português brasileiro.\n- **Etapa 2:** Elaborar um glossário colaborativo transforma as diferenças regionais em patrimônio compartilhado de respeito e amizade.",
        "tag": "projeto-pedagogico-valorizacao-das-variedades-regionais"
    },
    {
        "num": 56, "nivel": "dificil", "correta": "e",
        "enunciado": "Leia o trecho de uma carta escrita em 1920:\n'Meu caro amigo, espero que esta missiva o encontre em perfeita saúde. Rogo-lhe que me envie notícias da capital.'\nSe reescrevermos essa abertura em um registro formal ATUAL (de hoje), como ela fica?",
        "opcoes": {
            "a": "'E aí, parça, tá suave? Manda um zap da capital!'",
            "b": "'Vossa Mercê recebeu o pergaminho real do século XV?'",
            "c": "'Oxente, guri, cadê a notícia da macaxeira?'",
            "d": "'Missiva saúde rogo capital ponto final.'",
            "e": "'Prezado amigo, espero que esta mensagem o encontre com boa saúde. Peço que me envie notícias da capital.'"
        },
        "explicacao": "- **Etapa 1:** Na carta de 1920, termos como 'missiva' (carta) e 'rogo-lhe' (peço-lhe) representam o registro formal antigo (variação histórica).\n- **Etapa 2:** Na alternativa 'e', mantém-se o registro formal e educado ('Prezado amigo... Peço que me envie...'), mas atualizado para o português contemporâneo.",
        "tag": "atualizacao-de-registro-formal-historico-para-contemporaneo"
    },
    {
        "num": 57, "nivel": "dificil", "correta": "a",
        "enunciado": "Qual alternativa relaciona corretamente a Variação Situacional (Cap. 20) com a Produção de Textos (Cap. 18) e a Oralidade Pública (Cap. 19)?",
        "opcoes": {
            "a": "Ao planejar um texto ou um seminário, o aluno avalia quem é o leitor/ouvinte e o objetivo para escolher o registro mais adequado.",
            "b": "A variação situacional só existe na música e não tem nenhuma relação com a escrita ou com os seminários.",
            "c": "Na produção de textos e nos seminários só é permitido usar gírias informais.",
            "d": "Estudar variação linguística serve para esquecer como se faz revisão de texto.",
            "e": "Em todas as situações da vida devemos falar e escrever exatamente do mesmo jeito."
        },
        "explicacao": "- **Etapa 1:** Nos Capítulos 18 e 19, vimos que todo texto ou fala pública parte de uma situação comunicativa (quem fala/escreve, para quem, onde e para quê).\n- **Etapa 2:** O Capítulo 20 fecha essa jornada mostrando que adequar o registro (formal ou informal) a essa situação é a chave da competência comunicativa.",
        "tag": "integracao-variacao-situacional-producao-textual-e-oralidade"
    },
    {
        "num": 58, "nivel": "dificil", "correta": "b",
        "enunciado": "Analise a afirmação: 'A língua portuguesa não é um muro para separar os brasileiros entre os que sabem e os que não sabem; ela é uma ponte que une mais de duzentos milhões de pessoas em toda a sua diversidade'. O que essa metáfora ensina?",
        "opcoes": {
            "a": "Que a língua portuguesa serve para construir pontes de cimento sobre os rios.",
            "b": "Que a língua deve ser instrumento de inclusão, diálogo e respeito às variedades culturais, nunca de humilhação ou exclusão.",
            "c": "Que apenas metade dos brasileiros fala a língua portuguesa.",
            "d": "Que devemos derrubar as escolas e parar de ensinar a ler.",
            "e": "Que uma ponte é uma figura de linguagem chamada onomatopeia."
        },
        "explicacao": "- **Etapa 1:** A metáfora do 'muro' representa o preconceito linguístico que exclui e silencia as pessoas.\n- **Etapa 2:** A metáfora da 'ponte' representa a língua como espaço de encontro humano, respeito à pluralidade regional/social e fortalecimento da cidadania.",
        "tag": "interpretacao-metafora-da-lingua-como-ponte-inclusiva"
    },
    {
        "num": 59, "nivel": "dificil", "correta": "c",
        "enunciado": "Um estudante do 5º ano que concluiu todos os estudos de Língua Portuguesa deste ano sabe que, diante de diferentes variedades da língua, ele deve seguir quais três princípios?",
        "opcoes": {
            "a": "1) Rir dos sotaques; 2) Usar gírias nas provas formais; 3) Esquecer a norma-padrão.",
            "b": "1) Falar apenas em silêncio; 2) Proibir palavras regionais; 3) Copiar textos sem ler.",
            "c": "1) Respeitar todas as variedades sem preconceito; 2) Dominar a norma-padrão para textos formais; 3) Adequar o registro à situação.",
            "d": "1) Usar palavras do século XVIII; 2) Falar só jargão médico; 3) Ignorar o ouvinte.",
            "e": "1) Achar que só sua cidade fala certo; 2) Recusar-se a ler poemas populares; 3) Nunca revisar seus textos."
        },
        "explicacao": "- **Etapa 1:** O princípio ético é o respeito irrestrito à diversidade linguística e o combate ao preconceito.\n- **Etapa 2:** O princípio pedagógico e comunicativo é o domínio da norma-padrão somado à sabedoria de adequar o registro a cada situação real da vida.",
        "tag": "tres-principios-da-educacao-linguistica-cidada"
    },
    {
        "num": 60, "nivel": "dificil", "correta": "d",
        "enunciado": "Qual alternativa sintetiza com perfeição os conceitos centrais estudados neste capítulo final sobre Variação Linguística?",
        "opcoes": {
            "a": "A língua é fixa e imutável; qualquer mudança regional ou histórica é um defeito que deve ser apagado.",
            "b": "Existe apenas o registro informal, sendo desnecessário aprender a escrever textos na norma-padrão.",
            "c": "O preconceito linguístico é uma atitude correta que ajuda as pessoas a falarem sem sotaque.",
            "d": "A língua é viva e varia no espaço, no tempo, nos grupos e nas situações, devendo-se combater o preconceito e praticar a adequação.",
            "e": "As palavras 'mandioca', 'aipim' e 'macaxeira' pertencem a três línguas estrangeiras diferentes."
        },
        "explicacao": "- **Etapa 1:** Reconhecem-se os quatro eixos da variação (regional, histórica, social e situacional) como propriedades naturais de toda língua viva.\n- **Etapa 2:** Afirma-se o compromisso cidadão com o respeito à pluralidade cultural brasileira e com o uso consciente e adequado de todos os registros da língua.",
        "tag": "sintese-geral-variacao-linguistica-registros-e-respeito"
    }
]

def format_question(q):
    num_str = f"{q['num']:02d}"
    tag_line = f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: EF35LP11 | dificuldade: {q['nivel']} | objeto: variacao-linguistica-registros-preconceito-linguistico -->"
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
    content.append("- BAGNO, Marcos. Preconceito Linguístico: O que é, como se faz. 56. ed. São Paulo: Parábola Editorial, 2015.")
    content.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    content.append("- BORTONI-RICARDO, Stella Maris. Educação em Língua Materna: A Sociolinguística na Sala de Aula. São Paulo: Parábola Editorial, 2004.")
        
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
