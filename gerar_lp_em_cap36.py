# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 36: O Trabalho Científico na Educação Básica: Técnicas de Estudo, Fichamento, Artigo Escolar e Normas ABNT
"""

import os
import sys
import re
import subprocess

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20) - Reconhecimento e Identificação Direta
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No percurso metodológico de pesquisa científica escolar, as etapas sucessivas da leitura analítica de textos teóricos são identificadas como:",
        "alternativas": {
            "a": "Leitura exploratória (reconhecimento geral), leitura seletiva (triagem do material pertinente), leitura analítica (compreensão da estrutura lógica) e leitura interpretativa (associação crítica com o problema de pesquisa).",
            "b": "Leitura dinâmica acelerada, memorização de palavras isoladas, cópia mecânica de períodos e descarte do livro consultado.",
            "c": "Leitura lírica de poemas, declamação pública em praça, desenho de gravuras e encadernação de luxo.",
            "d": "Consulta rápida de sumários de livros didáticos com descarte de todas as páginas teóricas sem figuras.",
            "e": "Tradução de textos estrangeiros com uso exclusivo de dicionários analógicos de papel jornal antigo."
        },
        "gabarito": "a",
        "resolucao": "A metodologia científica preconiza uma gradação analítica rigorosa: explora-se o todo, selecionam-se os dados relevantes, analisa-se a argumentação do autor e interpreta-se o conteúdo à luz dos objetivos do estudo."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A técnica de 'fichamento de estudo' constitui um instrumento fundamental para o estudante do Ensino Médio porque visa:",
        "alternativas": {
            "a": "Registrar, armazenar e organizar sistematicamente dados, argumentos e reflexões extraídos de leituras, viabilizando consultas rápidas e fundamentadas durante a redação do trabalho acadêmico.",
            "b": "Obrigar o aluno a transcrever à mão todas as páginas de uma obra literária para treinar caligrafia.",
            "c": "Substituir a avaliação de redação do vestibular por fichas preenchidas com formulários cadastrais bancários.",
            "d": "Servir como documento contábil para fiscalização tributária de despesas escolares em papelarias.",
            "e": "Impedir os estudantes de consultarem livros em bibliotecas públicas sem autorização prévia por escrito."
        },
        "gabarito": "a",
        "resolucao": "O fichamento é a memória organizada do pesquisador: registra de forma estruturada as ideias-chave e as citações dos textos lidos, permitindo recuperar informações sem ter de reler a obra inteira."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A metodologia do trabalho científico distingue três tipos clássicos de fichamento: bibliográfico, de conteúdo (resumo) e de citação. O 'fichamento de citação' caracteriza-se especificamente por:",
        "alternativas": {
            "a": "Transcrever trechos textuais exatos do autor entre aspas, acompanhados da indicação precisa da obra e do número da página consultada.",
            "b": "Elaborar um resumo livre e pessoal das ideias do livro sem mencionar o nome de quem escreveu.",
            "c": "Descrever apenas a ficha catalográfica e os dados editoriais da gráfica responsável pela impressão.",
            "d": "Publicar críticas agressivas contra as teorias do livro em fóruns anônimos de redes sociais.",
            "e": "Desenhar ilustrações e histórias em quadrinhos a partir dos capítulos lidos no livro didático."
        },
        "gabarito": "a",
        "resolucao": "O fichamento de citação reproduz com exatidão as palavras do autor com a devida página de localização, resguardando a fidedignidade da fonte para futuras transcrições diretas no trabalho."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP31",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "De acordo com a norma ABNT NBR 6028, o 'Resumo Informativo' é definido conceitualmente como aquele que:",
        "alternativas": {
            "a": "Informa ao leitor os pontos principais do documento original, destacando com clareza os objetivos, a metodologia empregada, os resultados e as conclusões alcançadas.",
            "b": "Limita-se a listar o índice de títulos e capítulos do livro sem explicar o conteúdo de cada um.",
            "c": "Apresenta opiniões passionais e julgamentos morais pessoais do resenhista sobre o autor do texto.",
            "d": "Traduz o texto integral para três idiomas estrangeiros modernos com vocabulário estritamente comercial.",
            "e": "Contém apenas notas de rodapé explicativas sem apresentar qualquer texto contínuo no corpo principal."
        },
        "gabarito": "a",
        "resolucao": "O resumo informativo fornece uma visão autônoma e completa do trabalho acadêmico, expondo os objetivos, a metodologia, os resultados e a conclusão sem emitir juízos de valor pessoais."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP31",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No plano formal e estilístico, o Resumo Informativo conforme os padrões da ABNT deve ser redigido em:",
        "alternativas": {
            "a": "Parágrafo único contínuo, com frases afirmativas concisas, verbos na voz ativa e em terceira pessoa do singular, sem uso de citações diretas ou tabelas.",
            "b": "Versos rimados de métrica decassílaba distribuídos em estrofes de quatro versos poéticos.",
            "c": "Diálogo teatral estruturado com nomes de personagens e rubricas de movimentação de palco.",
            "d": "Lista de itens pontuados por marcadores coloridos com expressões de gírias juvenis.",
            "e": "Tabelas numéricas de contabilidade sem qualquer frase gramatical de ligação textual."
        },
        "gabarito": "a",
        "resolucao": "A ABNT NBR 6028 prescreve que o resumo acadêmico deve ser composto em um único bloco de parágrafo, mantendo a impessoalidade em terceira pessoa e descartando elementos ilustrativos ou transcrições diretas."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP32",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A estrutura canônica internacional de um artigo científico escolar segue a macroestrutura conhecida pela sigla 'IMRDC', cujos elementos estruturais fundamentais são:",
        "alternativas": {
            "a": "Introdução, Metodologia (Materiais e Métodos), Resultados, Discussão e Conclusão (ou Considerações Finais).",
            "b": "Imagens, Memes, Relatos Informais, Divulgação Publicitária e Cartazes Escolares.",
            "c": "Índice de Páginas, Monografia Histórica, Roteiro Teatral, Discurso Político e Crônicas de Viagem.",
            "d": "Ilustrações Gráficas, Mapas Topográficos, Resoluções Judiciais, Dicionários e Certidões Cartorárias.",
            "e": "Instalação de Softwares, Manuais Técnicos, Rádio Comunitária, Debate Regrado e Entrevistas de Rua."
        },
        "gabarito": "a",
        "resolucao": "O modelo IMRDC é o padrão global da comunicação científica: introduz-se o problema, descreve-se o método, relatam-se os dados obtidos, discutem-se os achados com a teoria e conclui-se respondendo aos objetivos."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP32",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Na escrita de um artigo científico escolar, a seção de 'Introdução' tem como função comunicativa primordial:",
        "alternativas": {
            "a": "Apresentar o tema da pesquisa, delimitar o problema investigado, expor a justificativa de relevância, explicitar as hipóteses e formular os objetivos gerais e específicos.",
            "b": "Exibir detalhadamente todos os cálculos estatísticos e gráficos com dados finais coletados na pesquisa.",
            "c": "Listar em ordem alfabética todos os livros já lidos pelo estudante ao longo de sua vida escolar.",
            "d": "Agradecer aos familiares e amigos por meio de dedicatórias poéticas em página separada do trabalho.",
            "e": "Publicar notícias de jornais diários que não possuam qualquer relação com o assunto acadêmico."
        },
        "gabarito": "a",
        "resolucao": "A introdução situa o leitor no universo do estudo: demarca o tema, define com precisão a questão de pesquisa, justifica a importância do trabalho e estipula os objetivos a serem atingidos."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP32",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A seção de 'Metodologia' de um artigo escolar responde primordialmente à pergunta 'como a pesquisa foi realizada?', devendo detalhar:",
        "alternativas": {
            "a": "Os tipos de abordagem (qualitativa/quantitativa), procedimentos técnicos de coleta de dados, instrumentos utilizados (questionários, entrevistas, experimentos) e critérios de análise.",
            "b": "O valor gasto em dinheiro com a compra de material de papelaria e lanches durante as reuniões de grupo.",
            "c": "O histórico escolar completo dos estudantes que integram a equipe de pesquisa desde a infância.",
            "d": "As marcas de computadores e impressoras utilizadas para digitar e imprimir o relatório final.",
            "e": "Os horários em que os pesquisadores acordavam aos finais de semana para realizar as reuniões de estudo."
        },
        "gabarito": "a",
        "resolucao": "A metodologia descreve o percurso técnico e os instrumentos aplicados, assegurando a transparência empírica e a replicabilidade do estudo por outros pesquisadores da comunidade científica."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP32",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No corpo do artigo científico, a etapa de 'Resultados e Discussão' caracteriza-se pela tarefa de:",
        "alternativas": {
            "a": "Apresentar os dados empíricos apurados de modo objetivo e confrontá-los reflexivamente com a literatura teórica consultada, explicando o significado dos achados.",
            "b": "Copiar o texto integral do resumo do trabalho sem alterar nenhuma palavra para aumentar o tamanho da folha.",
            "c": "Inserir adivinhações astrológicas e previsões futuristas desprovidas de respaldo factual comprovável.",
            "d": "Acusar os autores de livros clássicos de incompetência sem demonstrar qualquer prova documental.",
            "e": "Descrever passeios turísticos realizados pelos estudantes nos dias de folga escolar."
        },
        "gabarito": "a",
        "resolucao": "Resultados e Discussão unem empiria e teoria: apresentam-se os dados apurados (tabelas, gráficos, relatos) e interpreta-se seu significado à luz do quadro teórico de referência da pesquisa."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP32",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A seção final de um artigo científico escolar ('Considerações Finais' ou 'Conclusão') deve cumprir o papel de:",
        "alternativas": {
            "a": "Sintetizar as principais descobertas do estudo, responder diretamente ao problema de pesquisa formulado na introdução e apontar eventuais limitações e sugestões para investigações futuras.",
            "b": "Introduzir um tema totalmente inédito e complexo que não tenha sido abordado em nenhuma seção anterior.",
            "c": "Inserir novas tabelas de dados empíricos que não foram explicadas na seção de metodologia.",
            "d": "Pedir desculpas aos leitores por eventuais erros de digitação cometidos durante a impressão do texto.",
            "e": "Proibir que outros pesquisadores realizem pesquisas sobre o mesmo assunto no futuro."
        },
        "gabarito": "a",
        "resolucao": "A conclusão fecha o ciclo lógico da pesquisa: retoma os objetivos, apresenta a resposta consolidada ao problema investigado, reconhece os limites do trabalho e sugere novos desdobramentos de estudo."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Segundo a norma ABNT NBR 10520, uma 'Citação Direta Curta' (transcrição exata com até três linhas) deve ser formatada obrigatoriamente:",
        "alternativas": {
            "a": "Inserida diretamente no fluxo contínuo do parágrafo, delimitada por aspas duplas, seguida da indicação do autor, ano de publicação e número exato da página de onde foi extraída.",
            "b": "Em parágrafo separado com recuo de dez centímetros da margem esquerda e texto em letras maiúsculas.",
            "c": "Sem qualquer menção ao nome do autor da frase para garantir o sigilo dos pensamentos expressos.",
            "d": "Impressa em tinta vermelha brilhante no centro da folha de papel com molduras desenhadas à mão.",
            "e": "Colocada exclusivamente na folha de rosto do trabalho antes do sumário de capítulos."
        },
        "gabarito": "a",
        "resolucao": "Citações diretas curtas (até 3 linhas) integram-se ao parágrafo corrente protegidas por aspas duplas iniciais e finais, exigindo a chamada no sistema autor-data com página: (SOBRENOME, ano, p. XX)."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Conforme a NBR 10520, quando uma citação direta possui mais de três linhas no corpo do trabalho (Citação Direta Longa), sua formatação gráfica deve seguir a seguinte regra:",
        "alternativas": {
            "a": "Apresentada em bloco independente, com recuo de 4 cm da margem esquerda, fonte com tamanho menor do que a do texto principal, espaçamento entrelinhas simples e SEM o uso de aspas.",
            "b": "Inserida no meio do parágrafo comum entre aspas triplas e destacada com marcadores amarelos fosforescentes.",
            "c": "Formatada em fonte com tamanho gigante (tamanho 24) ocupando duas páginas inteiras da monografia.",
            "d": "Digitada em itálico com letras sublinhadas e recuo de quinze centímetros da borda direita da folha.",
            "e": "Colocada em anexo no final do livro didático com autorização expressa de tabeliães públicos."
        },
        "gabarito": "a",
        "resolucao": "A citação longa (mais de 3 linhas) destaca-se do texto com recuo de 4 cm da margem esquerda, fonte reduzida (geralmente tamanho 10 ou 11) e entrelinhas simples, sendo proibido o uso de aspas."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A 'Citação Indireta' (comumente denominada paráfrase) ocorre no texto científico quando o pesquisador:",
        "alternativas": {
            "a": "Expressa com suas próprias palavras a ideia, teoria ou raciocínio formulado por outro autor, sendo dispensado o uso de aspas, mas obrigatória a citação da autoria e do ano da publicação.",
            "b": "Copia integralmente parágrafos de enciclopédias virtuais e finge que o texto foi criado por ele mesmo.",
            "c": "Recorta frases impressas em jornais antigos e cola sobre as folhas do relatório com cola branca.",
            "d": "Substitui todas as palavras do texto original por antônimos exatos para produzir ironia cômica.",
            "e": "Inventa nomes fictícios de cientistas estrangeiros para sustentar hipóteses sem comprovação empírica."
        },
        "gabarito": "a",
        "resolucao": "Na citação indireta, o estudante reescreve o pensamento do autor com seu próprio vocabulário, mantendo o sentido original intacto e atribuindo formalmente a autoria: Segundo Silva (2020)..."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Em trabalhos científicos, a expressão latina 'apud' (que significa 'junto a' ou 'citado por') é empregada tecnicamente para assinalar:",
        "alternativas": {
            "a": "Uma citação de citação, utilizada quando o pesquisador não teve acesso direto à obra original e cita as palavras do autor através de um texto intermediário secundário.",
            "b": "O fim imediato da leitura do livro escolar por determinação de órgãos de fiscalização sanitária.",
            "c": "O falecimento de um dos cientistas que integrava o grupo de pesquisa acadêmica universitária.",
            "d": "A obrigatoriedade de pagar taxas alfandegárias sobre a importação de materiais didáticos.",
            "e": "O encerramento do prazo de validade das tintas de canetas esferográficas azuis."
        },
        "gabarito": "a",
        "resolucao": "O `apud` indica que se está citando um autor que foi lido na obra de outro: por exemplo, Vigotski (1934 apud REGO, 2014) indica que as ideias de Vigotski foram acessadas por meio do livro de Rego."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No sistema de chamada 'Autor-Data' padronizado pela ABNT NBR 10520, a indicação de autoria integrada à oração deve ser grafada com a seguinte convenção tipográfica:",
        "alternativas": {
            "a": "O sobrenome do autor é grafado em letras maiúsculas e minúsculas quando inserido na frase ('Conforme assinala Freire (1996, p. 22)...'), e em MAIÚSCULAS quando entre parênteses no final ('(FREIRE, 1996, p. 22)').",
            "b": "Todos os nomes e sobrenomes de autores devem ser escritos obrigatoriamente com letras maiúsculas em todas as posições.",
            "c": "Os nomes dos autores devem ser substituídos pelo número de registro de seus títulos de eleitor.",
            "d": "O ano da publicação deve ser expresso exclusivamente em algarismos romanos da antiguidade.",
            "e": "A indicação da página deve ser omitida em todas as citações diretas por economia de espaço."
        },
        "gabarito": "a",
        "resolucao": "A norma diferencia a posição do autor: fora dos parênteses grafam-se apenas iniciais maiúsculas (Freire, 1996); dentro dos parênteses, o sobrenome é todo em caixa alta (FREIRE, 1996)."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A elaboração da referência bibliográfica final de um livro impresso elaborado por um único autor, de acordo com a ABNT NBR 6023, deve ordenar os elementos essenciais na seguinte sequência padrão:",
        "alternativas": {
            "a": "SOBRENOME DO AUTOR, Nome. Título do livro em destaque: subtítulo sem destaque. Número da edição. Local de publicação: Editora, ano de publicação.",
            "b": "Nome da editora, preço do exemplar em moeda corrente, peso em gramas do papel e nome do motorista de entrega.",
            "c": "Título do livro entre aspas, data de nascimento do autor, número de telefone da gráfica e endereço do comprador.",
            "d": "Ano de publicação, cor da capa do livro, nome dos revisores de texto e quantidade de páginas em branco.",
            "e": "Cidade onde o livro foi comprado, nota fiscal de pagamento, código de barras e assinatura do bibliotecário."
        },
        "gabarito": "a",
        "resolucao": "A NBR 6023 estabelece: AUTOR (Sobrenome em caixa alta, Nome). Título (itálico ou negrito): subtítulo (normal). Edição. Local: Editora, data. Ex: SEVERINO, Antônio Joaquim. Metodologia do Trabalho Científico. 24. ed. São Paulo: Cortez, 2016."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP30",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Quanto à diagramação visual na folha de papel, a seção de 'Referências' ao final do trabalho acadêmico (NBR 6023) deve ser formatada com:",
        "alternativas": {
            "a": "Alinhamento estritamente à margem esquerda, espaçamento interlinear simples no interior de cada referência e separação entre as diferentes referências por um espaço simples em branco.",
            "b": "Alinhamento centralizado na folha com espaçamento duplo e linhas coloridas separando os parágrafos.",
            "c": "Alinhamento justificado com recuo de parágrafo de três centímetros na primeira linha de cada título.",
            "d": "Fontes tipográficas de três famílias distintas alternadas a cada linha para embelezar o visual.",
            "e": "Margens laterais de dez centímetros em cada lado para que caibam notas manuscritas do professor."
        },
        "gabarito": "a",
        "resolucao": "As referências da ABNT alinham-se à esquerda (e não justificadas), com entrelinhas simples interno e separadas umas das outras por um espaço simples em branco para facilitar a identificação visual rápida de cada entrada."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A apropriação indevida de ideias, textos, imagens ou gráficos de terceiros em um trabalho escolar, apresentando-os como se fossem de própria autoria e sem a devida citação da fonte, constitui:",
        "alternativas": {
            "a": "Plágio acadêmico, configurando grave infração ética contra a integridade científica e violação da Lei de Direitos Autorais (Lei nº 9.610/1998).",
            "b": "Prática pedagógica incentivada por diretrizes curriculares para economizar tempo de estudo dos alunos.",
            "c": "Procedimento regular de pesquisa que dispensa qualquer tipo de menção aos autores originais das teses.",
            "d": "Exemplo de homenagem literária protegida pela imunidade diplomática conferida aos estudantes.",
            "e": "Ato heroico de democratização do conhecimento contra o monopólio de grandes empresas editoriais."
        },
        "gabarito": "a",
        "resolucao": "O plágio é uma grave transgressão ética e jurídica: consiste em fraudar a autoria intelectual, apropriando-se do esforço de outrem sem dar o devido crédito por meio de citação formal."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP31",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A distinção conceitual essencial entre 'Resumo Informativo' e 'Resenha Crítica' repousa no fato de que a Resenha Crítica obrigatoriamente:",
        "alternativas": {
            "a": "Agrega uma apreciação valorativa fundamentada e um julgamento analítico do resenhista sobre a qualidade, originalidade e alcance da obra examinada.",
            "b": "Exclui qualquer tipo de informação sobre o enredo ou as teses sustentadas pelo autor original.",
            "c": "É redigida exclusivamente em língua latina sem qualquer utilização de termos do português atual.",
            "d": "Contém apenas a lista de preços e os endereços das lojas onde o livro pode ser adquirido a prazo.",
            "e": "Deve ser publicada unicamente em jornais impressos de cidades do interior de outros estados."
        },
        "gabarito": "a",
        "resolucao": "Enquanto o resumo informativo limita-se a sintetizar com fidelidade neutra os dados da obra sem opinar, a resenha crítica une a síntese do texto a uma avaliação crítica e justificada de seu mérito."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No projeto pedagógico da BNCC para o Ensino Médio, a prática da iniciação científica e do letramento acadêmico é valorizada porque:",
        "alternativas": {
            "a": "Fomenta a postura investigativa, a curiosidade intelectual, o rigor metodológico e a autonomia do estudante na busca de soluções fundamentadas para desafios reais da sociedade.",
            "b": "Obriga todos os jovens a escolherem carreiras exclusivamente nas áreas de exatas e engenharias aeroespaciais.",
            "c": "Substitui as aulas regulares de história e literatura por treinamentos de redação de contratos comerciais.",
            "d": "Exige que os estudantes do ensino médio trabalhem como peritos forenses da polícia científica aos domingos.",
            "e": "Proíbe os alunos de realizarem debates verbais em sala de aula sem prévia autorização judicial."
        },
        "gabarito": "a",
        "resolucao": "A iniciação científica escolar desenvolve competências cruciais de investigação, análise de evidências e resolução colaborativa de problemas, formando cidadãos críticos, conscientes e emancipados."
    },
    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Aplicação Prática e Análise Contextual
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Considere o seguinte trecho redigido em um artigo escolar:\n'A educação emancipatória pressupõe o diálogo horizontal entre educador e educando. Como adverte Paulo Freire (1996, p. 47), \"ensinar não é transferir conhecimento, mas criar as possibilidades para a sua própria produção ou a sua construção\". Essa premissa rompe com a pedagogia bancária.'\nA análise desse período quanto às normas da ABNT NBR 10520 demonstra que:",
        "alternativas": {
            "a": "A citação direta curta está perfeitamente formatada: integrada ao parágrafo, entre aspas duplas, com indicação correta do autor fora dos parênteses, ano e número de página.",
            "b": "O trecho contém erro formal grave porque toda citação direta deve ser destacada com recuo de quatro centímetros obrigatoriamente.",
            "c": "O sobrenome do autor deveria ter sido grafado inteiramente em letras maiúsculas no meio da frase fluida.",
            "d": "A indicação da página é estritamente proibida em citações diretas de acordo com a legislação brasileira.",
            "e": "O uso de aspas duplas invalida a citação por constituir recurso exclusivo de obras de ficção poética."
        },
        "gabarito": "a",
        "resolucao": "A citação possui menos de 3 linhas, está entre aspas duplas e o autor integra a oração ('Paulo Freire (1996, p. 47)'), cumprindo exatamente as regras da NBR 10520 para citação direta curta."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Um estudante formatou uma citação de cinco linhas em seu trabalho com recuo de 4 cm da margem esquerda, fonte de tamanho reduzido, entrelinhas simples e colocou aspas duplas no início e no final do bloco. O professor apontou uma incorreção técnica fundamentada na NBR 10520 porque:",
        "alternativas": {
            "a": "O recuo em bloco e a fonte reduzida já individualizam a citação longa, sendo o emprego concomitante de aspas uma redundância de destaque proibida pela norma.",
            "b": "Citações com mais de três linhas devem ser excluídas do trabalho científico escolar por determinação legal.",
            "c": "O recuo de margem para citações longas deve ser exatamente de vinte centímetros em todas as folhas.",
            "d": "O texto da citação longa deveria ter sido traduzido obrigatoriamente para a língua inglesa contemporânea.",
            "e": "O espaçamento entrelinhas em citações longas deve ser triplo para facilitar anotações manuais."
        },
        "gabarito": "a",
        "resolucao": "A NBR 10520 proíbe aspas em citações diretas longas: o recuo de 4 cm somado à fonte menor e ao entrelinhas simples já constituem o destaque gráfico suficiente."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Um pesquisador deseja citar indiretamente (paráfrase) a ideia central de um sociólogo que afirmou em seu livro que 'as instituições de ensino do século vinte foram concebidas sob a égide do modelo fabril fordista de disciplinamento dos corpos'. Uma paráfrase acadêmica autoral e correta desse trecho seria:",
        "alternativas": {
            "a": "De acordo com o sociólogo (AUTOR, ano), a organização escolar tradicional espelhou a lógica das linhas de montagem industriais, visando à padronização e ao controle das condutas discentes.",
            "b": "\"As instituições de ensino do século vinte foram concebidas sob a égide do modelo fabril fordista de disciplinamento dos corpos\" (AUTOR, ano).",
            "c": "O autor provou que todas as escolas brasileiras foram construídas dentro de galpões de fábricas abandonadas de tecidos de algodão.",
            "d": "As escolas não servem para ensinar nada porque os professores só pensam em produzir automóveis de corrida em série.",
            "e": "Não houve qualquer influência da Revolução Industrial sobre os modelos pedagógicos adotados na história ocidental moderna."
        },
        "gabarito": "a",
        "resolucao": "A paráfrase autêntica reconstrói o sentido com vocabulário e sintaxe próprios do pesquisador, preservando o núcleo teórico do autor sem cópia literal e indicando a fonte devidamente."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Ao referenciar um artigo científico publicado em revista acadêmica eletrônica, a ABNT NBR 6023 estabelece que o elemento tipográfico a receber destaque (itálico ou negrito) é obrigatoriamente:",
        "alternativas": {
            "a": "O título do periódico (nome da revista científica), e não o título específico do artigo pesquisado.",
            "b": "O nome e o sobrenome completo do autor do artigo científico consultado.",
            "c": "O número do volume e do fascículo da publicação periódica semestral.",
            "d": "A data de acesso e o link da página da internet onde o texto está hospedado.",
            "e": "O nome da cidade sede da universidade mantenedora do portal de periódicos."
        },
        "gabarito": "a",
        "resolucao": "Na referência de artigo de periódico, o título do artigo fica em texto normal (redondo) e o título da revista científica recebe o destaque gráfico (negrito ou itálico). Ex: Revista Brasileira de Educação."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP32",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A delimitação de um bom 'problema de pesquisa' é a etapa mais decisiva na iniciação científica escolar. Dentre as seguintes formulações, aquela que expressa um problema de pesquisa genuíno, claro, investigável e empiricamente delimitado é:",
        "alternativas": {
            "a": "De que maneira a implementação de hortas escolares comunitárias impacta a percepção alimentar e o engajamento socioambiental dos alunos do 1º ano do Ensino Médio da Escola X?",
            "b": "Por que a natureza é tão bela e todas as pessoas deveriam amar incondicionalmente as flores e as árvores do planeta Terra?",
            "c": "Será que os computadores são invenções diabólicas que vieram para destruir a moralidade das famílias de bem?",
            "d": "Como resolver definitivamente toda a pobreza, a corrupção e os problemas de saúde de todas as nações do mundo em seis meses?",
            "e": "Qual é a opinião particular do diretor da escola sobre a cor da tinta escolhida para pintar os muros do pátio escolar?"
        },
        "gabarito": "a",
        "resolucao": "Um problema de pesquisa científico deve ser preciso, contextualizado, passível de investigação empírica e metodologicamente viável, afastando juízos de valor metafísicos ou ambições irrealizáveis."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP32",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A metodologia científica diferencia a 'pesquisa bibliográfica' da 'pesquisa de campo'. A pesquisa de campo caracteriza-se estruturalmente por:",
        "alternativas": {
            "a": "Coletar dados diretamente no ambiente natural onde os fenômenos ocorrem, utilizando questionários, entrevistas, grupos focais ou observação participante junto aos sujeitos da pesquisa.",
            "b": "Consultar exclusivamente enciclopédias e livros didáticos antigos arquivados em estantes de bibliotecas públicas.",
            "c": "Redigir resumos de artigos de revistas sem jamais conversar com os moradores da comunidade investigada.",
            "d": "Realizar cálculos puramente matemáticos em computadores sem qualquer contato com a realidade empírica concreta.",
            "e": "Copiar trabalhos escolares prontos da internet mediante o pagamento de mensalidades em plataformas digitais."
        },
        "gabarito": "a",
        "resolucao": "Enquanto a pesquisa bibliográfica baseia-se em documentos e literatura já publicada, a pesquisa de campo vai a campo para levantar dados primários e inéditos diretamente com os informantes ou ambiente sob estudo."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Ao transcrever uma citação direta, o pesquisador optou por suprimir uma frase intermediária que não interessava ao foco de sua argumentação. De acordo com a NBR 10520, essa supressão deve ser assinalada formalmente no texto por:",
        "alternativas": {
            "a": "Reticências entre colchetes: '[...]'.",
            "b": "Três pontos de exclamação consecutivos: '!!!'.",
            "c": "Letras maiúsculas grafadas em negrito: 'CORTE'.",
            "d": "Desenho de uma tesoura pequena ao lado da frase suprimida.",
            "e": "Palavras sublinhadas duas vezes com caneta esferográfica vermelha."
        },
        "gabarito": "a",
        "resolucao": "A norma ABNT NBR 10520 determina que qualquer corte ou omissão no interior de uma citação direta deve ser indicado expressamente por reticências entre colchetes: `[...]`."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP31",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Considere o seguinte trecho extraído de um rascunho de resumo escolar:\n'Neste trabalho incrível e emocionante, nós decidimos bater um papo super legal com a galera da nossa escola para descobrir se eles acham um absurdo total a comida horrível da cantina. Os resultados foram chocantes e revoltantes!'\nSob o ponto de vista da norma ABNT NBR 6028, esse resumo apresenta inadequações graves porque:",
        "alternativas": {
            "a": "Emprega juízos de valor passionais ('incrível', 'chocantes', 'horrível'), gírias coloquiais ('super legal', 'galera') e primeira pessoa do plural ('nós decidimos'), ferindo a impessoalidade e o rigor da linguagem científica.",
            "b": "Deveria ter sido redigido em versos com rimas perfeitas e métrica de soneto camoniano.",
            "c": "Contém informações claras sobre o cálculo do desvio-padrão e da média ponderada da pesquisa.",
            "d": "Foi impresso com tinta azul quando a norma internacional exige o uso exclusivo de tinta dourada.",
            "e": "Apresenta vocabulário técnico excessivamente difícil e inacessível para estudantes do ensino médio."
        },
        "gabarito": "a",
        "resolucao": "O resumo acadêmico exige linguagem impessoal em terceira pessoa, tom neutro e objetivo, precisão léxica e ausência total de adjetivação sentimental ou informalidade incompatível com a ciência."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A prática denominada 'plágio por mosaico' (ou patchwriting) ocorre em trabalhos escolares quando o estudante:",
        "alternativas": {
            "a": "Recorta fragmentos de textos de diversos autores e sites da internet, unindo-os por pequenos conectivos e sinônimos superficiais para mascarar a cópia sem citar formalmente as fontes originais.",
            "b": "Monta um mosaico artístico de ladrilhos coloridos para ilustrar a capa do relatório encadernado.",
            "c": "Cita todas as fontes consultadas com autor, ano e página de forma rigorosamente padronizada.",
            "d": "Elabora um resumo autoral próprio expressando as ideias principais com total autonomia linguística.",
            "e": "Participa de uma feira de ciências apresentando um experimento inédito de química orgânica."
        },
        "gabarito": "a",
        "resolucao": "O plágio mosaico é uma fraude disfarçada: em vez de sintetizar com a própria voz, o autor faz uma colagem de trechos de múltiplos sites, trocando apenas algumas palavras sem atribuir as autorias reais."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Ao citar no corpo do texto uma obra que possui quatro ou mais autores, a ABNT NBR 10520 e a NBR 6023 permitem o uso da locução latina 'et al.' (abreviação de 'et alii', que significa 'e outros'). A chamada correta dessa obra no sistema autor-data é:",
        "alternativas": {
            "a": "Conforme apontam Silva et al. (2021) ou, entre parênteses no final da frase, (SILVA et al., 2021).",
            "b": "De acordo com Silva e seus amigos de faculdade (ano 2021 da era moderna).",
            "c": "Segundo o primeiro autor da lista e mais três pessoas cujos nomes foram esquecidos.",
            "d": "(SILVA, ET, AL, TODOS, 2021, COM MAIS DE QUATRO PESSOAS PRESENTES).",
            "e": "Conforme o grupo de pesquisadores anônimos registrados na junta comercial da capital."
        },
        "gabarito": "a",
        "resolucao": "Para simplificar citações com quatro ou mais autores, indica-se o sobrenome do primeiro autor seguido da locução latina 'et al.': Silva et al. (2021) ou (SILVA et al., 2021)."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP32",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Na redação de um projeto de pesquisa escolar, os 'Objetivos' (geral e específicos) devem ser formulados obrigatoriamente utilizando:",
        "alternativas": {
            "a": "Verbos no modo infinitivo que indiquem ações cognitivas e procedimentos operacionais claros (como 'analisar', 'comparar', 'identificar', 'mapear', 'avaliar').",
            "b": "Verbos no modo imperativo com ordens diretas para a comunidade escolar cumprir tarefas obrigatórias.",
            "c": "Substantivos abstratos desacompanhados de qualquer verbo de ação intelectual ou prática investigativa.",
            "d": "Interjeições de espanto e exclamações enfáticas que demonstrem entusiasmo juvenil com a matéria.",
            "e": "Orações coordenadas sindéticas alternativas que deixem em dúvida o que a pesquisa pretende realizar."
        },
        "gabarito": "a",
        "resolucao": "Os objetivos de pesquisa delimitam as metas intelectuais do trabalho e devem iniciar sempre com verbos no infinitivo precisos e mensuráveis, indicando a operação cognitiva a ser desenvolvida."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A ABNT NBR 10520 distingue o sistema de chamada autor-data do sistema numérico. Ao optar pelo sistema autor-data no corpo do trabalho, as notas de rodapé devem ser reservadas exclusivamente para:",
        "alternativas": {
            "a": "Notas explicativas (comentários adicionais, esclarecimentos conceituais pontuais ou traduções que não cabem no parágrafo principal sem truncar o fluxo da leitura).",
            "b": "Indicação de referências bibliográficas completas que repetem a lista bibliográfica final da monografia.",
            "c": "Publicação de fotos de satélite e mapas de relevo geográfico em alta resolução de imagem.",
            "d": "Listas de notas fiscais e comprovantes de pagamento de taxas de inscrição em congressos acadêmicos.",
            "e": "Desenhos decorativos e assinaturas manuscritas dos estudantes participantes do projeto escolar."
        },
        "gabarito": "a",
        "resolucao": "No sistema autor-data, a indicação de fonte é feita no próprio parágrafo (SOBRENOME, ano); as notas de rodapé ficam restritas a observações explicativas complementares."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Ao inserir uma tabela ou gráfico estatístico em seu artigo escolar (segundo a NBR 14724 e normas do IBGE), o estudante deve atentar para a seguinte regra mandatória de apresentação:",
        "alternativas": {
            "a": "O título identificador deve constar no topo superior da ilustração, e a indicação da fonte consultada é obrigatória na parte inferior, mesmo quando os dados forem elaborados pelos próprios autores ('Fonte: Dados da pesquisa, 2024').",
            "b": "A fonte só precisa ser citada se os dados tiverem sido copiados de publicações impressas em papel de luxo.",
            "c": "O título deve ser colocado na folha seguinte para manter o suspense estatístico perante o leitor.",
            "d": "As tabelas devem ser desenhadas com molduras florais em todas as bordas verticais e horizontais.",
            "e": "A indicação do ano de elaboração dos gráficos é desnecessária por se tratar de dado dispensável à pesquisa."
        },
        "gabarito": "a",
        "resolucao": "Toda tabela ou figura acadêmica exige título numerado no topo (ex: Tabela 1 - Taxa de reciclagem) e indicação expressa da fonte no rodapé da imagem (mesmo que seja 'Fonte: Elaborada pelos autores')."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP32",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Em um projeto de investigação escolar, a 'Hipótese' consiste em:",
        "alternativas": {
            "a": "Uma resposta provisória e antecipada ao problema de pesquisa, baseada em conhecimentos prévios e fundamentação teórica, cuja veracidade será testada e avaliada durante a coleta de dados.",
            "b": "Uma verdade absoluta e inquestionável que deve ser aceita pelos leitores sem qualquer tipo de prova empírica.",
            "c": "A data limite para entrega do trabalho acadêmico estipulada pela coordenação pedagógica da escola.",
            "d": "Uma acusação caluniosa sem fundamento dirigida contra os funcionários do refeitório comunitário.",
            "e": "O índice numérico de páginas que compõe a monografia impressa encadernada em espiral plástico."
        },
        "gabarito": "a",
        "resolucao": "A hipótese é uma resposta plausível e provisória à questão-problema: não é uma certeza dogmática, mas uma suposição fundamentada que os experimentos e dados empíricos confirmarão ou refutarão."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Ao elaborar a referência bibliográfica de uma lei federal brasileira na lista final de documentos consultados (NBR 6023), o elemento de entrada que encabeça a referência deve ser:",
        "alternativas": {
            "a": "A jurisdição política em letras maiúsculas: 'BRASIL.', seguida da identificação do órgão legislador, número da lei, ementa e dados de publicação no Diário Oficial da União.",
            "b": "O nome e sobrenome do presidente da República que assinou o decreto de promulgação da lei.",
            "c": "A palavra 'LEGISLAÇÃO' em letras minúsculas acompanhada do preço cobrado pelo advogado consultor.",
            "d": "O endereço completo do fórum da comarca municipal onde residem os estudantes da equipe escolar.",
            "e": "O número do processo judicial em que a lei foi utilizada por defensores públicos estaduais."
        },
        "gabarito": "a",
        "resolucao": "Para leis e documentos governamentais, a entrada é pela jurisdição em caixa alta (BRASIL. para leis federais, SÃO PAULO. para leis estaduais), seguida dos dados de identificação da norma e publicação."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP32",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "O mecanismo de 'Revisão por Pares Cega' (blind peer review) utilizado na editoração científica consiste na avaliação em que:",
        "alternativas": {
            "a": "Especialistas independentes da mesma área avaliam anonimamente o mérito, o método e o rigor do artigo sem conhecer a identidade dos autores, e os autores também desconhecem quem são os avaliadores.",
            "b": "O editor da revista aprova automaticamente artigos enviados por amigos pessoais sem realizar leitura do texto.",
            "c": "Os avaliadores utilizam vendas de tecido sobre os olhos para demonstrar que não têm preconceito visual.",
            "d": "Os leitores comuns votam em enquetes de redes sociais para escolher os artigos mais divertidos do mês.",
            "e": "Os textos acadêmicos são sorteados por loteria eletrônica para determinar quais serão impressos."
        },
        "gabarito": "a",
        "resolucao": "A revisão cega por pares garante a idoneidade científica: sem saber quem escreveu, os pareceristas avaliam apenas o mérito teórico e metodológico do texto, resguardando a ciência contra favorecimentos pessoais."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP32",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Um critério essencial de qualidade da seção de 'Metodologia' de um artigo científico é a 'replicabilidade'. Isso significa que a descrição dos métodos deve ser suficientemente detalhada para que:",
        "alternativas": {
            "a": "Qualquer outro pesquisador da comunidade científica consiga reproduzir exatamente os passos experimentais ou procedimentos adotados e verificar a consistência dos resultados.",
            "b": "O texto sirva como roteiro de filme de aventura para exibição em canais comerciais de televisão a cabo.",
            "c": "Os alunos possam vender os formulários de pesquisa em praças públicas para arrecadar fundos de formatura.",
            "d": "A escola pública seja obrigada a comprar novos equipamentos de laboratório de tecnologia espacial.",
            "e": "O trabalho seja copiado integralmente por alunos de outras turmas sem necessidade de nova pesquisa."
        },
        "gabarito": "a",
        "resolucao": "A replicabilidade é a pedra angular da ciência: se os métodos não forem explicados com minúcia transparente, outro cientista não poderá repetir o estudo para confirmar ou questionar os achados."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Na escrita de um texto científico escolar, a escolha lexical deve pautar-se pela precisão conceitual e impessoalidade. Indique a opção em que a frase expressa adequação perfeita ao registro acadêmico formal:",
        "alternativas": {
            "a": "Os dados coletados apontam correlação positiva significativa entre o hábito de leitura regular e o rendimento escolar nas avaliações diagnósticas de Linguagens.",
            "b": "A gente achou muito legal que a turma que lê bastante livro mandou super bem nas provas difíceis de português.",
            "c": "Ficou na cara que quem estuda direitinho ganha nota boa e quem tem preguiça se dá mal no final das contas.",
            "d": "Nós estamos convictos de que ler romances é a coisa mais gostosa e maravilhosa que existe na vida humana.",
            "e": "Os números provam categoricamente que o mundo seria perfeito se todos os estudantes lessem três livros por dia."
        },
        "gabarito": "a",
        "resolucao": "O registro acadêmico requer impessoalidade, sobriedade vocabular ('correlação positiva significativa', 'rendimento escolar') e ausência de oralismos, clichês ou certezas absolutistas ingênuas."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP30",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Muitos estudantes cometem o erro grave de listar apenas o link da internet na seção de referências (exemplo: 'https://site.com/noticia'). A ABNT NBR 6023 condena essa prática e exige a identificação documental completa da página porque:",
        "alternativas": {
            "a": "Links podem sofrer alterações de endereço ou ser desativados ao longo do tempo, sendo indispensável registrar autor, título da matéria, veículo mantenedor e data em que a página foi consultada.",
            "b": "A internet é considerada uma fonte ilegal pelo ordenamento jurídico e não pode ser citada em pesquisas.",
            "c": "O Ministério da Educação proíbe o acesso a portais que utilizem protocolos de segurança criptografada.",
            "d": "As letras dos endereços eletrônicos causam erros de formatação nos softwares de leitura de texto.",
            "e": "As páginas da web pertencem exclusivamente a embaixadas internacionais de países desenvolvidos."
        },
        "gabarito": "a",
        "resolucao": "A volatilidade da web exige referência completa: sem autor, título da página, mantenedor e 'Acesso em: dia mês ano', a referência torna-se inútil caso o link seja alterado ou a página saia do ar."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Ao realizar uma pesquisa escolar que envolva entrevistas ou aplicação de questionários a membros da comunidade escolar, os estudantes devem zelar por princípios bioéticos fundamentais, tais como:",
        "alternativas": {
            "a": "O consentimento livre e esclarecido dos participantes, a garantia de anonimato das respostas e o compromisso ético de não causar qualquer constrangimento físico, moral ou psicológico aos entrevistados.",
            "b": "A publicação dos nomes completos e endereços residenciais de todas as pessoas que responderam às pesquisas.",
            "c": "A cobrança de taxas em dinheiro dos entrevistados para remunerar os estudantes pesquisadores da equipe.",
            "d": "A ameaça de reprovação escolar para os alunos que se recusarem a responder às perguntas formuladas.",
            "e": "A obrigatoriedade de filmar o rosto dos participantes mesmo quando eles solicitarem sigilo de imagem."
        },
        "gabarito": "a",
        "resolucao": "A ética em pesquisa com seres humanos exige respeito incondicional à dignidade: participação estritamente voluntária e consentida, preservação do anonimato dos dados e integridade psicológica dos sujeitos."
    },
    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Análise Crítica e Situações-Problema
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No debate sobre a integridade ética na ciência, discute-se com frequência o 'autoplágio' (prática na qual um autor reaproveita textos ou dados de trabalhos próprios anteriores sem fazer a devida citação e apresentando-os como inéditos). Essa conduta é repudiada pela comunidade científica porque:",
        "alternativas": {
            "a": "Viola o compromisso ético de originalidade, induz avaliadores e leitores ao erro sobre a novidade dos dados e infla artificialmente a produção acadêmica do pesquisador.",
            "b": "Obriga as editoras de revistas científicas a destruírem todos os seus computadores por ordens policiais.",
            "c": "Constitui um crime militar inafiançável punido com a perda imediata da cidadania do autor.",
            "d": "Impede que o autor continue a ler livros didáticos durante o restante de sua carreira profissional.",
            "e": "Exige que os leitores paguem valores em moeda estrangeira para ler o artigo publicado anteriormente."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a natureza do autoplágio: embora não haja apropriação de ideias de terceiros, há quebra da boa-fé acadêmica ao reciclar texto próprio como se fosse produção nova e inédita.\n- **Etapa 2:** Avaliar as consequências para a ciência: a conduta distorce a literatura científica, faz parecer que novos testes empíricos foram realizados e frauda os critérios de avaliação e mérito científico."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "O linguista John Swales conceituou a noção de 'comunidade discursiva acadêmica' para explicar por que pesquisadores do mundo inteiro adotam normas padronizadas de escrita (como a ABNT no Brasil ou as normas APA e Vancouver no exterior). Sob a perspectiva discursiva, a adesão rigorosa a essas normas justifica-se porque:",
        "alternativas": {
            "a": "Estabelece um código comum de formatação e indexação que assegura a clareza, a auditabilidade dos dados e a interlocução universal entre cientistas de diferentes épocas e territórios.",
            "b": "Serve como mecanismo burocrático para impedir que estudantes de escolas públicas ingressem em universidades.",
            "c": "Obriga todos os cientistas a pensarem exatamente da mesma forma e terem as mesmas opiniões políticas.",
            "d": "Garante que apenas artigos escritos em língua latina sejam aceitos para publicação em congressos.",
            "e": "Substitui a necessidade de realizar pesquisas de campo por exercícios puramente formais de diagramação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a função social da padronização técnica: as normas não são meros caprichos tipográficos, mas convenções pactuadas para facilitar a circulação e a localização de fontes probatórias.\n- **Etapa 2:** Confirmar a cooperação científica: ao seguir a ABNT, o artigo científico torna-se imediatamente compreensível e verificável por qualquer outro membro da comunidade letrada, viabilizando o avanço coletivo do saber."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Em uma feira escolar de ciências, uma equipe aplicou um questionário sobre hábitos alimentares a trinta alunos do 1º ano e, na seção de Conclusão de seu artigo, escreveu: 'Portanto, a totalidade da juventude brasileira recusa alimentos ultraprocessados e adota dieta balanceada'. Esse relatório apresenta uma falha metodológica grave de:",
        "alternativas": {
            "a": "Generalização apressada e extrapolação indevida dos dados empíricos, tirando conclusões universais a partir de uma amostra restrita e local sem significância estatística representativa nacional.",
            "b": "Falta de citações diretas longas com recuo de quatro centímetros da margem esquerda da folha.",
            "c": "Uso de vocabulário formal de língua portuguesa em detrimento de termos de gírias populares.",
            "d": "Ausência de autorização expressa do Conselho de Segurança da Organização das Nações Unidas.",
            "e": "Impressão do texto em papel sulfite com gramatura de setenta e cinco gramas por metro quadrado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a relação entre amostra e conclusão: os dados foram obtidos de apenas trinta alunos de uma única escola (universo micro e pontual).\n- **Etapa 2:** Identificar a quebra de rigor metodológico: generalizar o comportamento de milhões de jovens do país a partir de uma amostra reduzida sem controle demográfico viola o princípio basilar da honestidade intelectual e da consistência estatística."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Com a popularização de ferramentas de Inteligência Artificial generativa, surgiram alertas na comunidade acadêmica sobre o risco da 'alucinação de fontes' (quando a máquina inventa títulos de artigos, autores e números de páginas que soam verossímeis, mas que não existem na realidade). Para o estudante pesquisador, o antídoto metodológico obrigatório contra essa fraude é:",
        "alternativas": {
            "a": "Checar pessoalmente cada referência bibliográfica em bases de dados científicas indexadas reais (como SciELO, Portal CAPES ou Google Acadêmico) antes de incluir a citação no trabalho.",
            "b": "Desligar a conexão de internet da escola e queimar os computadores utilizados pelos estudantes.",
            "c": "Confiar cegamente em qualquer informação fornecida pela máquina sem realizar qualquer tipo de leitura crítica.",
            "d": "Substituir todas as referências bibliográficas do trabalho pelo link da página inicial do buscador de inteligência artificial.",
            "e": "Exigir que a inteligência artificial assine uma declaração pública de veracidade em cartório civil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o funcionamento probabilístico da IA: a máquina gera textos por previsão de palavras adjacentes, sem checar a existência física concreta dos livros que cita.\n- **Etapa 2:** Afirmar a responsabilidade autoral humana: a conferência empírica direta nas bases indexadas é o único meio de assegurar a autenticidade das fontes, impedindo a inserção de citações fictícias em trabalhos acadêmicos."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No planejamento metodológico das ciências humanas e sociais, discute-se a articulação entre as abordagens 'quantitativa' e 'qualitativa'. A opção por uma pesquisa de 'métodos mistos' (quanti-quali) mostra-se particularmente enriquecedora quando o pesquisador pretende:",
        "alternativas": {
            "a": "Mapear a magnitude estatística e a frequência do fenômeno por dados numéricos (quantitativo) e, simultaneamente, aprofundar os significados, motivações e percepções subjetivas dos sujeitos (qualitativo).",
            "b": "Eliminar o uso de palavras textuais e expressar a totalidade do trabalho escolar por meio de números binários.",
            "c": "Substituir a consulta a autores consagrados por relatos fictícios criados em jogos eletrônicos de estratégia.",
            "d": "Proibir a aplicação de questionários com perguntas de múltipla escolha em pesquisas de sociologia.",
            "e": "Garantir que a pesquisa não apresente qualquer tipo de conclusão para evitar polêmicas com a comunidade."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar as limitações de cada método isolado: o quantitativo mostra 'quanto' e 'onde' mas não explica os motivos profundos; o qualitativo aprofunda os sentidos, mas carece de amplitude estatística.\n- **Etapa 2:** Confirmar a complementaridade: os métodos mistos combinam a precisão métrica com a densidade analítica, conferindo robustez interpretativa e visão holística ao trabalho escolar."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A arquitetura discursiva da 'Introdução' de um artigo acadêmico de excelência é descrita com frequência pela metáfora do 'funil' (do geral para o particular). Essa dinâmica textual organiza-se por meio da seguinte progressão temática:",
        "alternativas": {
            "a": "Abre com a contextualização ampla do tema na sociedade, afunila para a literatura científica e o estado da arte, identifica a lacuna ou tensão do problema e culmina na declaração exata do objetivo do estudo.",
            "b": "Inicia pelo anúncio do resultado final alcançado, descreve as notas dos alunos e conclui listando os agradecimentos à família.",
            "c": "Começa com definições de termos isolados do dicionário, narra piadas de humor e termina com receitas culinárias.",
            "d": "Apresenta primeiro as considerações finais e os anexos e termina com a folha de rosto e o título em caixa alta.",
            "e": "Ocupa dez páginas com o resumo da biografia pessoal de um único filósofo do período pré-socrático grego."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a metáfora do funil de Swales: inicia-se no território temático amplo (contexto) para que o leitor compreenda a relevância global do assunto.\n- **Etapa 2:** Identificar a convergência lógica: o texto vai estreitando progressivamente o foco, apontando o que a literatura já sabe, o que ainda falta pesquisar (nicho de pesquisa) e como o presente artigo preenche essa lacuna com seu objetivo específico."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A epistemologia contemporânea distingue com clareza 'dado bruto', 'informação estruturada' e 'conhecimento científico validado'. Em um projeto escolar de monitoramento ambiental, a temperatura de 32 graus Celsius medida às 14h em uma estação meteorológica configura um 'conhecimento científico' apenas quando:",
        "alternativas": {
            "a": "É contextualizada, correlacionada a uma série histórica de medições, analisada à luz das teorias climáticas e submetida à validação metodológica de causas e consequências pelo pesquisador.",
            "b": "É anotada apressadamente em um pedaço de papel de rascunho sem data ou indicação do local exato da coleta.",
            "c": "É publicada como fofoca em uma mensagem instantânea de grupo familiar de bate-papo de fim de semana.",
            "d": "É esquecida dentro de uma gaveta trancada sem que ninguém tenha acesso ao valor numérico registrado.",
            "e": "É somada com a idade dos estudantes que estavam presentes no momento da leitura do termômetro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar as etapas de processamento cognitivo: o número isolado ('32°C') é mero dado bruto; organizado em tabela com data e hora torna-se informação estruturada.\n- **Etapa 2:** Elevar ao patamar de conhecimento: torna-se saber científico quando é articulado a hipóteses teóricas, comparado a padrões climáticos históricos e interpretado criticamente com rigor metodológico."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A 'consistência interna' de um artigo científico escolar é o alicerce de sua avaliação acadêmica positiva. Um trabalho científico apresenta consistência interna exemplar quando há:",
        "alternativas": {
            "a": "Alinhamento e coerência estrita entre o Problema de pesquisa, as Hipóteses preliminares, os Objetivos propostos, os caminhos da Metodologia e as conclusões apresentadas.",
            "b": "O mesmo número exato de vogais e consoantes digitadas em cada página de texto corrido da monografia.",
            "c": "Uso da mesma cor de caneta esferográfica em todas as assinaturas colhidas durante a pesquisa empírica.",
            "d": "Divisão matemática do relatório em capítulos que possuam rigorosamente quatrocentos e cinquenta palavras cada.",
            "e": "Repetição da mesma citação bibliográfica no início e no fim de todos os parágrafos do documento escolar."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o fio condutor da pesquisa: um trabalho científico é um argumento lógico integrado; nenhuma seção existe de forma isolada ou desvinculada das demais.\n- **Etapa 2:** Verificar a coerência orgânica: o método precisa ser adequado para atingir os objetivos; os dados precisam responder ao problema formulado e a conclusão deve ater-se aos achados, sem desvios temáticos."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A desconstrução da visão positivista ingênua de que 'a ciência é puramente neutra, asséptica e livre de valores humanos' constitui um marco do pensamento crítico escolar. A crítica moderna demonstra que todo ato de pesquisa carrega dimensões éticas e sociais porque:",
        "alternativas": {
            "a": "A escolha de qual problema investigar, quais fontes financiar, quais sujeitos escutar e como aplicar os resultados decorre de decisões políticas, culturais e históricas dos seres humanos envolvidos.",
            "b": "As leis da gravidade e as fórmulas matemáticas foram alteradas por decretos legislativos aprovados no parlamento.",
            "c": "Os cientistas inventam dados falsos deliberadamente para enganar a população de seus países de origem.",
            "d": "Os microscópios e telescópios ópticos funcionam de maneira idêntica a seres vivos biológicos com emoções.",
            "e": "Nenhum resultado experimental pode ser comprovado empiricamente em laboratórios universitários."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar o mito da neutralidade pura: a ciência busca a objetividade metodológica (honestidade com as evidências), mas a prática científica não ocorre no vácuo social.\n- **Etapa 2:** Reconhecer o compromisso ético: pesquisar a fome, a poluição ou a desigualdade reflete prioridades humanas de transformação social; a produção do saber está inevitavelmente comprometida com o destino da humanidade."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP30",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Embora a ABNT autorize o uso de citações de segunda mão (`apud`), os manuais clássicos de metodologia científica (como Severino e Marconi & Lakatos) recomendam parcimônia e advertem contra o abuso dessa ferramenta porque:",
        "alternativas": {
            "a": "O pesquisador corre o risco de reproduzir equívocos interpretativos do autor intermediário, demonstrando desleixo acadêmico ao não buscar a fonte primária original do pensamento citado.",
            "b": "A expressão em latim é proibida em todos os documentos oficiais emitidos por instituições escolares brasileiras.",
            "c": "O uso de mais de um `apud` acarreta o cancelamento imediato da matrícula do estudante no ensino médio.",
            "d": "As fontes primárias de livros sempre contêm vírus de computador que danificam arquivos digitais em PDF.",
            "e": "Os autores citados por terceiros recebem penalidades pecuniárias cobradas pelos conselhos estaduais de educação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a fragilidade da citação indireta de segunda mão: quem cita por `apud` não leu o texto original, confiando cegamente no recorte e na interpretação de outro pesquisador.\n- **Etapa 2:** Preservar o rigor metodológico: o `apud` só deve ser usado em casos excepcionais (obras raras esgotadas ou línguas inacessíveis); o padrão-ouro da ciência exige a leitura direta e o confronto com a fonte primária."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A linguagem científica madura caracteriza-se pelo emprego de 'modalizadores epistêmicos de cautela' (como 'os dados sugerem', 'as evidências apontam a probabilidade de', 'ao que tudo indica'). Esse recurso retórico-discursivo é adotado na redação acadêmica para:",
        "alternativas": {
            "a": "Expressar a modéstia e a sobriedade científica, reconhecendo o caráter provisório e aberto do conhecimento contra conclusões dogmáticas arrogantes ou afirmações pretensamente infalíveis.",
            "b": "Demonstrar que o pesquisador tem dúvidas profundas sobre a veracidade de tudo o que escreveu no relatório final.",
            "c": "Ocultar intencionalmente erros grosseiros cometidos durante as pesagens de substâncias químicas em tubos de ensaio.",
            "d": "Atender a exigências gramaticais da língua portuguesa que proíbem o uso de afirmações afirmativas no indicativo.",
            "e": "Permitir que o autor fuja de qualquer responsabilidade legal caso cometa fraudes intencionais em seu artigo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a natureza não dogmática da ciência: a verdade científica é provisória e sempre aberta a novas evidências, refutações e aperfeiçoamentos empíricos.\n- **Etapa 2:** Analisar a função da modéstia acadêmica: afirmações categóricas e arrogantes ('este estudo provou de forma definitiva e absoluta') denotam imaturidade científica; o modalizador de cautela expressa rigor reflexivo."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "O movimento internacional da 'Ciência Aberta' (Open Science) e a adoção de licenças livres do tipo Creative Commons na publicação de artigos de pesquisa escolar têm como propósito fundamental:",
        "alternativas": {
            "a": "Democratizar o acesso público ao conhecimento, permitindo o compartilhamento, a leitura livre e a reutilização responsável de dados científicos sem barreiras financeiras ou monopólios editoriais pagos.",
            "b": "Proibir que autores recebam notas ou menções honrosas em feiras científicas escolares promovidas pelo Estado.",
            "c": "Permitir que grandes corporações comerciais vendam os artigos escolares como se fossem softwares de videogame.",
            "d": "Substituir a publicação de pesquisas científicas por campanhas publicitárias veiculadas em redes sociais privadas.",
            "e": "Obrigar todas as bibliotecas universitárias a queimarem seus acervos físicos de teses e dissertações antigas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Criticar os muros de pagamento (paywalls): historicamente, grandes editoras lucraram cobrando caro para liberar o acesso a artigos financiados com verbas públicas.\n- **Etapa 2:** Defender o bem comum científico: o modelo aberto garante que os resultados da pesquisa circulem livremente na sociedade, beneficiando escolas, comunidades e outros cientistas."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A distinção entre 'Pesquisa Científica Básica' (ou Pura) e 'Pesquisa Científica Aplicada' reside na finalidade principal dos estudos. A pesquisa aplicada diferencia-se por:",
        "alternativas": {
            "a": "Voltar-se diretamente para a aplicação prática dos conhecimentos teóricos na resolução de problemas concretos da sociedade, do meio ambiente, da saúde ou da indústria.",
            "b": "Preocupar-se exclusivamente com a formulação abstrata de teorias matemáticas sem qualquer uso prático na realidade.",
            "c": "Ser realizada unicamente por crianças do ciclo de alfabetização do ensino fundamental anos iniciais.",
            "d": "Dispensar a aplicação do método científico e apoiar-se em adivinhações empíricas espontâneas de feirantes.",
            "e": "Recusar o registro de patentes industriais e a produção de novos medicamentos e tratamentos médicos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar as motivações de pesquisa: a pesquisa básica foca em expandir as fronteiras do conhecimento e entender os princípios fundamentais da natureza.\n- **Etapa 2:** Definir o escopo aplicado: a pesquisa aplicada mobiliza esses fundamentos teóricos para criar tecnologias, solucionar demandas reais (como purificar água ou tratar resíduos) e transformar a vida concreta dos cidadãos."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "O 'viés de confirmação' constitui uma das armadilhas cognitivas e metodológicas mais perigosas para o estudante pesquisador. Esse vício de investigação ocorre quando o pesquisador:",
        "alternativas": {
            "a": "Coleta, destaca e aceita unicamente as evidências e dados que confirmam sua hipótese inicial, ignorando, distorcendo ou descartando deliberadamente os dados que a contrariam.",
            "b": "Confirma a presença de todos os integrantes do grupo de trabalho antes do início de cada aula de laboratório.",
            "c": "Confere a ortografia de todas as palavras do texto em três dicionários impressos contemporâneos.",
            "d": "Agradece formalmente ao professor orientador na primeira nota de rodapé explicativa do artigo.",
            "e": "Imprime o trabalho escolar em conformidade estrita com as regras da ABNT NBR 14724."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o mecanismo psicológico do viés: o cérebro humano tem a tendência natural de buscar aquilo que já acredita ser verdade, rejeitando o que o desmente.\n- **Etapa 2:** Cobrar a disciplina científica: o pesquisador ético deve procurar ativamente dados contrários à sua hipótese; descartar dados divergentes para 'salvar a hipótese' corrompe a integridade científica."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP30",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Em projetos escolares que envolvam gravações de voz ou aplicação de formulários com estudantes menores de idade, a obtenção do 'Termo de Consentimento Livre e Esclarecido' (TCLE) assinado pelos responsáveis legais é indispensável porque:",
        "alternativas": {
            "a": "Garante a proteção aos direitos fundamentais de vulneráveis, formaliza a ciência dos riscos e benefícios do estudo e cumpre as normas bioéticas e a Lei Geral de Proteção de Dados (LGPD).",
            "b": "Obriga os pais a pagarem mensalidades adicionais para cobrir os custos com a impressão das provas escolares.",
            "c": "Serve para transferir a custódia das crianças para a diretoria da instituição pública de ensino secundário.",
            "d": "Substitui a certidão de nascimento oficial exigida pelos órgãos federais de registro de pessoas físicas.",
            "e": "Garante que todos os participantes sejam aprovados de ano com nota dez em todas as matérias regulares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar o estatuto legal de crianças e adolescentes: a legislação brasileira (ECA e LGPD) protege a imagem e os dados sensíveis de menores de idade de modo rigoroso.\n- **Etapa 2:** Confirmar a ética da pesquisa: o TCLE informa com clareza o objetivo da pesquisa e assegura que os participantes ou seus responsáveis autorizaram expressamente o levantamento de dados sem coação."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A proliferação de 'periódicos e conferências predatórias' no cenário acadêmico contemporâneo representa uma ameaça grave à credibilidade científica mundial. Esse modelo fraudulento caracteriza-se por:",
        "alternativas": {
            "a": "Cobrar taxas financeiras elevadas dos autores para publicar artigos rapidamente, abrindo mão de qualquer revisão por pares séria e publicando estudos sem rigor ou com erros graves.",
            "b": "Distribuir bolsas de estudo integrais para alunos de baixa renda de zonas rurais e periferias urbanas.",
            "c": "Publicar pesquisas em revistas de papel reciclado para reduzir o corte de árvores em florestas nativas.",
            "d": "Exigir que todos os avaliadores de artigos comprovem diplomas de doutorado obtidos em universidades públicas.",
            "e": "Proibir que empresas comerciais anunciem seus produtos em páginas de periódicos indexados na base SciELO."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Descrever o esquema das revistas predatórias: exploram a necessidade de publicação acadêmica para lucrar cobrando taxas de processamento de artigos (APCs), prometendo aprovação expressa em dias.\n- **Etapa 2:** Reconhecer os prejuízos causados: sem a filtragem rigorosa de pareceristas independentes, textos falsos ou pseudocientíficos ganham carimbo acadêmico espúrio, contaminando o debate público."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "A 'triangulação de dados e métodos' constitui uma estratégia avançada de validação empírica em pesquisas científicas. Em um trabalho escolar sobre mobilidade urbana sustentável, a triangulação ocorre de modo exemplar quando a equipe:",
        "alternativas": {
            "a": "Cruza e confronta os resultados obtidos por meio de três fontes complementares: medição quantitativa do fluxo de bicicletas, análise documental do plano diretor da cidade e entrevistas qualitativas com usuários de ciclovias.",
            "b": "Desenha três triângulos equiláteros perfeitos na capa do trabalho utilizando compasso de metal e régua milimetrada.",
            "c": "Entrevista apenas três pessoas da mesma família sentadas ao redor de uma mesa de refeições em formato triangular.",
            "d": "Imprime o relatório final em folhas de papel cortadas em formato geométrico de três pontas.",
            "e": "Calcula a área de três terrenos baldios utilizando fórmulas clássicas de trigonometria espacial."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a triangulação metodológica: baseia-se na ideia de observar o mesmo fenômeno sob ângulos e técnicas distintas para evitar os pontos cegos de uma abordagem isolada.\n- **Etapa 2:** Confirmar a consistência dos achados: ao cruzar a contagem de fluxo (quanti), a legislação (documental) e os relatos dos ciclistas (quali), os estudantes obtêm conclusões muito mais seguras e convincentes."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "O célebre manual de redação científica do biólogo Gilson Volpato combate com ênfase a ilusão ingênua de que 'escrever cientificamente significa usar palavras difíceis, períodos labirínticos e jargões pedantes'. Para Volpato, o padrão de ouro da escrita científica fundamenta-se na:",
        "alternativas": {
            "a": "Clareza expositiva, concisão vocabular, precisão conceitual e simplicidade elegante, comunicando ideias complexas com o máximo de transparência e o mínimo de ruído discursivo.",
            "b": "Obrigatoriedade de usar sinônimos arcaicos em desuso extraídos de tratados jurídicos do período colonial brasileiro.",
            "c": "Construção de frases que ocupem pelo menos vinte linhas ininterruptas sem qualquer ponto final ou vírgula.",
            "d": "Inclusão forçada de expressões em francês e alemão no meio de cada parágrafo do artigo escolar.",
            "e": "Substituição de termos comuns da língua portuguesa por códigos matemáticos de difícil compreensão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Criticar o vício do rebuscamento: textos prolixos e pedantes muitas vezes tentam esconder a vacuidade ou a fraqueza conceitual da pesquisa sob a cortina de fumaça da erudição artificial.\n- **Etapa 2:** Exaltar a elegância da clareza: a boa ciência comunica-se de maneira límpida; o objetivo do texto acadêmico é transferir conhecimento com fidelidade e sem floreios vazios que cansam o leitor."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP32",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "Ao redigir a seção de 'Discussão' de um artigo escolar, os estudantes devem evitar tanto a mera repetição mecânica dos números da seção de Resultados quanto a transformação do texto em uma colcha de retalhos de citações teóricas descontextualizadas. O equilíbrio discursivo ideal nessa seção exige:",
        "alternativas": {
            "a": "Explicar os significados dos dados obtidos, confrontando semelhanças e discrepâncias em relação à literatura científica prévia e preservando a voz analítica e argumentativa dos próprios autores do estudo.",
            "b": "Copiar capítulos inteiros de livros clássicos sem emitir nenhum comentário sobre o que foi observado na pesquisa prática.",
            "c": "Apagar todos os dados apurados no laboratório e inventar conclusões fictícias que agradem ao professor orientador.",
            "d": "Declarar que nenhuma teoria científica anterior possui qualquer validade diante dos novos dados coletados pelos alunos.",
            "e": "Exibir unicamente fotos dos estudantes trabalhando no pátio da escola sem nenhuma frase textual de análise."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o propósito da Discussão: é o coração reflexivo do artigo científico, onde os pesquisadores interpretam o 'porquê' dos dados empíricos apurados.\n- **Etapa 2:** Articular teoria e voz autoral: os dados devem dialogar com a literatura (Silva achou X, nós achamos Y por causa de Z), mantendo o pesquisador como protagonista da análise interpretativa."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "fichamento-resumo-artigo-cientifico-abnt",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio, o domínio da metodologia científica, do fichamento, da escrita acadêmica e das normas ABNT é compreendido como uma conquista cidadã decisiva porque:",
        "alternativas": {
            "a": "Supera a condição de consumidor passivo de informações alheias e capacita o jovem a atuar como produtor rigoroso, ético e crítico de saberes, preparado para a vida universitária, para o mundo do trabalho e para a intervenção democrática na sociedade.",
            "b": "Obriga todos os jovens concluintes a abrirem empresas privadas de consultoria financeira em suas cidades.",
            "c": "Substitui o diploma de ensino médio por títulos de registro em cartórios civis de notas públicas.",
            "d": "Garante que nenhum estudante precise realizar exames vestibulares nacionais como o ENEM para ingressar no ensino superior.",
            "e": "Elimina a necessidade de aprender gramática e literatura nas escolas regulares da rede pública brasileira."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Integrar as metas emancipatórias da BNCC: a metodologia científica escolar não é treinamento burocrático de regras formais; é ferramenta de autonomia e emancipação intelectual.\n- **Etapa 2:** Confirmar o protagonismo cidadão: ao saber pesquisar com rigor ético, citar fontes e produzir relatórios consistentes, o estudante constrói autoridade intelectual e torna-se apto a debater e transformar a realidade social com base em evidências sólidas."
    }
]


def rebalancear_gabarito(questoes):
    """
    Rebalanceia deterministicamente o gabarito para exatamente:
    12 A, 12 B, 12 C, 12 D, 12 E (4 de cada por bloco de 20).
    """
    PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
    GABARITO_ALVO = PADRAO_20 * 3
    
    assert len(GABARITO_ALVO) == 60
    
    from collections import Counter
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 36: {dict(contagem)}")
    
    questoes_balanceadas = []
    
    for i, q in enumerate(questoes):
        nova_q = dict(q)
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"]
        
        if alvo != orig:
            novas_alt = dict(q["alternativas"])
            texto_correto = q["alternativas"][orig]
            texto_alvo = q["alternativas"][alvo]
            
            novas_alt[alvo] = texto_correto
            novas_alt[orig] = texto_alvo
            
            nova_q["alternativas"] = novas_alt
            nova_q["gabarito"] = alvo
        else:
            nova_q["alternativas"] = dict(q["alternativas"])
            nova_q["gabarito"] = orig
            
        questoes_balanceadas.append(nova_q)
        
    return questoes_balanceadas


def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "O Trabalho Científico na Educação Básica: Técnicas de Estudo, Fichamento, Artigo Escolar e Normas ABNT"')
    md.append('ebook_fonte: "em-lp-c36-obj1-fichamento-resumo-artigo-cientifico-abnt.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP05, EM13LP30, EM13LP31, EM13LP32"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Trabalho Científico na Educação Básica: Técnicas de Estudo, Fichamento, Artigo Escolar e Normas ABNT")
    md.append("")
    
    for i, q in enumerate(questoes, 1):
        if i == 1:
            md.append("## Nível Básico (Questões 1-20)")
            md.append("")
        elif i == 21:
            md.append("## Nível Intermediário (Questões 21-40)")
            md.append("")
        elif i == 41:
            md.append("## Nível Difícil (Questões 41-60)")
            md.append("")
            
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"### Questão {i}")
        md.append("")
        md.append(q["enunciado"])
        md.append("")
        for opt in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt}) {q['alternativas'][opt]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            md.append(f"**Resolução Detalhada:**")
            md.append(q["resolucao"])
        else:
            md.append(f"**Resolução:** {q['resolucao']}")
        md.append("")
        
    md.append("## Referências")
    md.append("")
    md.append("- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS (ABNT). *NBR 6023: Informação e documentação: referências: elaboração*. Rio de Janeiro: ABNT, 2018.")
    md.append("- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS (ABNT). *NBR 10520: Informação e documentação: citações em documentos*. Rio de Janeiro: ABNT, 2023.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- SEVERINO, Antônio Joaquim. *Metodologia do Trabalho Científico*. 24. ed. São Paulo: Cortez, 2016.")
    md.append("- VOLPATO, Gilson Luiz. *Guia Prático para Redação Científica*. Botucatu: Best Writing, 2015.")
    md.append("")
    
    return "\n".join(md)


def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist no corpo das questões (antes das Referências)
    corpo_questoes = conteudo_md.split("## Referências")[0]
    
    blacklist = [
        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oó]nic\w*\b',
        r'\bprerrogativ\w*\b', r'\bsupracitad\w*\b', r'\boutrossim\b',
        r'\bdestarte\b', r'\bmormente\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bontol[oó]gic\w*\b',
        r'\baxiol[oó]gic\w*\b', r'\bvern[aá]cul\w*\b', r'\bintr[ií]nsec\w*\b',
        r'\bprescind\w*\b', r'\binexor[aá]vel\w*\b', r'\bsubjacente\w*\b',
        r'\bef[eê]mer\w*\b', r'\benseja\w*\b', r'\bcorrobor\w*\b',
        r'\bhermen[eê]utic\w*\b', r'\bperpass\w*\b', r'\bfulcral\b',
        r'\bestribad\w*\b', r'\bami[uú]de\b', r'\bcond[aã]o\b',
        r'\bexordial\b', r'\bcedi[cç]o\b', r'\bademais\b',
        r'\bidiossincrasi\w*\b', r'\bauferir\b', r'\bassertiva\b',
        r'\bmitig\w*\b', r'\bteleol[oó]gic\w*\b'
    ]
    
    for padrao in blacklist:
        ocorrencias = re.findall(padrao, corpo_questoes, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada no corpo das questões: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c36.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-36-metodologia-estudo-producao-academica/ebooks/em-lp-c36-obj1-fichamento-resumo-artigo-cientifico-abnt-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 36 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()
