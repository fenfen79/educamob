# -*- coding: utf-8 -*-
import os
import subprocess
import sys
from collections import Counter
import difflib
import re

DESTINO = os.path.join(
    "content", "fundamental-1", "5-ano", "lingua-portuguesa",
    "cap-13-textos-reivindicatorios-vida-publica", "ebooks",
    "ef05lp16-textos-reivindicatorios-exercicios.md"
)
TEMP_DRAFT = "temp_draft.md"

HABILIDADE = "EF05LP16"
OBJETO_SLUG = "textos-reivindicatorios-carta-abaixo-assinado-eca"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Leitura/escuta (compartilhada e autônoma)"
objeto_de_conhecimento: "Campo da Vida Pública: Textos Reivindicatórios e Propositivos (Carta de Reclamação, Carta de Solicitação, Abaixo-assinado), Direitos da Criança (ECA) e Cidadania"
habilidades: "EF05LP16, EF05LP17, EF05LP18, EF05LP19, EF05LP20"
ebook_fonte: "ef05lp16-textos-reivindicatorios.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Cartas Reivindicatórias, Abaixo-Assinado e Direitos da Criança (ECA)
"""

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Qual é o objetivo principal de uma 'Carta de Solicitação' enviada à prefeitura?",
        "a": "Pedir uma melhoria nova para a comunidade ou para a escola (como plantar árvores ou pintar uma faixa de pedestres).",
        "b": "Contar uma história inventada sobre príncipes e fadas.",
        "c": "Mandar um abraço de aniversário para um primo distante.",
        "d": "Ensinar uma receita de biscoito caseiro.",
        "e": "Vender ingressos de cinema para os vizinhos.",
        "res": "Alternativa (A). A carta de solicitação propõe e pede de modo respeitoso uma nova ação ou melhoria para o bem de todos."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando um serviço público quebra ou falha (como um cano vazando na rua há semanas), qual carta os moradores enviam para cobrar o conserto?",
        "a": "Carta de amor.",
        "b": "Carta de reclamação.",
        "c": "Convite de casamento.",
        "d": "Bilhete de recreio.",
        "e": "Cartão de Natal.",
        "res": "Alternativa (B). A carta de reclamação aponta uma falha ou problema existente e cobra o reparo por parte dos responsáveis."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Como se chama o documento em que dezenas ou centenas de moradores assinam juntos para apoiar um mesmo pedido à prefeitura?",
        "a": "Diário secreto.",
        "b": "Bula de remédio.",
        "c": "Abaixo-assinado.",
        "d": "Verbete de dicionário.",
        "e": "Poema rimado.",
        "res": "Alternativa (C). O abaixo-assinado reúne a assinatura de muitas pessoas abaixo do texto da reivindicação para mostrar força coletiva."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Por que o gênero 'abaixo-assinado' recebeu exatamente esse nome?",
        "a": "Porque deve ser lido debaixo da mesa.",
        "b": "Porque é escrito com letras muito baixinhas.",
        "c": "Porque ninguém precisa assinar o papel.",
        "d": "Porque os cidadãos colocam suas assinaturas nas linhas que ficam abaixo do texto do pedido.",
        "e": "Porque só vale para moradores do andar de baixo.",
        "res": "Alternativa (D). O texto explicando o pedido vai no alto da folha, e a lista de apoiadores é assinada logo abaixo dele."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "O que significa a sigla ECA, uma lei brasileira muito importante criada em 1990?",
        "a": "Escola de Ciências e Artes.",
        "b": "Estudo de Contos Antigos.",
        "c": "Espaço de Crianças Alegres.",
        "d": "Encontros de Cultura Africana.",
        "e": "Estatuto da Criança e do Adolescente.",
        "res": "Alternativa (E). O ECA (Lei Federal nº 8.069/1990) é a lei que garante os direitos e a proteção integral de todas as crianças e adolescentes."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "O que deve aparecer logo na primeira linha (no topo) de uma carta de solicitação ou de reclamação?",
        "a": "O nome da cidade e a data completa (ex.: 'Campinas, 14 de setembro de 2026').",
        "b": "A palavra 'Fim'.",
        "c": "Apenas um desenho colorido sem letras.",
        "d": "A despedida 'Atenciosamente'.",
        "e": "Uma lista de compras de mercado.",
        "res": "Alternativa (A). O cabeçalho com local e data registra onde e quando o pedido oficial foi feito."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Qual tipo de linguagem deve ser usado quando escrevemos uma carta para o prefeito ou para o diretor da escola?",
        "a": "Linguagem cheia de gírias, xingamentos e gritos.",
        "b": "Linguagem formal, clara, educada e respeitosa.",
        "c": "Linguagem secreta em código de números.",
        "d": "Linguagem infantil de bebê.",
        "e": "Linguagem de piadas de salão.",
        "res": "Alternativa (B). Documentos da vida pública exigem respeito, educação e clareza para que o pedido seja levado a sério."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Como se dividem e são numeradas as regras principais dentro de uma lei como o ECA?",
        "a": "Em estrofes e rimas.",
        "b": "Em receitas e ingredientes.",
        "c": "Em artigos (Art. 1º, Art. 2º, Art. 10...).",
        "d": "Em capítulos de novela.",
        "e": "Em tirinhas de humor.",
        "res": "Alternativa (C). Toda lei brasileira é organizada em unidades chamadas Artigos (abreviados como 'Art.')."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Na leitura de uma lei, o que significa o símbolo '§'?",
        "a": "Significa dinheiro ou moedas.",
        "b": "Significa pergunta secreta.",
        "c": "Significa nota musical.",
        "d": "Significa Parágrafo (uma parte que detalha ou explica o artigo da lei).",
        "e": "Significa ponto de exclamação.",
        "res": "Alternativa (D). O símbolo jurídico '§' lê-se 'parágrafo' e serve para acrescentar detalhes ou exceções à regra do artigo."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Quais palavras são adequadas para encerrar com educação (fecho de cortesia) uma carta formal enviada a uma autoridade?",
        "a": "Um beijão estalado e tchauzinho!",
        "b": "Fui, galera!",
        "c": "Responda logo senão vou chorar!",
        "d": "Era uma vez.",
        "e": "Atenciosamente, / Respeitosamente,",
        "res": "Alternativa (E). 'Atenciosamente' e 'Respeitosamente' são as despedidas formais corretas para cartas públicas e comerciais."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Para convencer a prefeitura a instalar uma faixa de pedestres em frente à escola, o que os alunos precisam colocar na carta além do pedido?",
        "a": "Bons motivos e argumentos reais (ex.: explicar que passam muitos carros rápido e que as crianças precisam atravessar com segurança).",
        "b": "Apenas um desenho de carro de corrida.",
        "c": "O cardápio do lanche da semana inteira.",
        "d": "Uma música de ninar.",
        "e": "Nenhuma explicação; basta escrever uma única palavra.",
        "res": "Alternativa (A). Toda reivindicação precisa de argumentos claros que mostrem por que aquela melhoria é necessária e justa."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Qual pronome de tratamento formal usamos para nos dirigir a altas autoridades como o Prefeito, o Governador ou a Presidente da República?",
        "a": "Você aí.",
        "b": "Vossa Excelência.",
        "c": "Meu querido amigão.",
        "d": "Vossa Majestade Real.",
        "e": "Cara colega.",
        "res": "Alternativa (B). 'Vossa Excelência' é o tratamento cerimonioso reservado às altas autoridades dos poderes públicos."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Qual pronome de tratamento respeitoso usamos em cartas enviadas a diretores de escola, secretários ou chefes de empresas?",
        "a": "Tu.",
        "b": "Vossa Alteza.",
        "c": "Vossa Senhoria.",
        "d": "Aquele lá.",
        "e": "Seu moço.",
        "res": "Alternativa (C). 'Vossa Senhoria' é o tratamento formal padrão para diretores, gestores e chefias administrativas."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "No final de uma carta de reclamação ou solicitação, por que é obrigatório colocar a assinatura e o nome de quem escreveu?",
        "a": "Para ganhar um prêmio na loteria.",
        "b": "Apenas para gastar tinta da caneta.",
        "c": "Porque cartas sem nome são poemas.",
        "d": "Para identificar quem está fazendo o pedido e para onde a autoridade deve enviar a resposta.",
        "e": "Para esconder a identidade dos moradores.",
        "res": "Alternativa (D). A assinatura identifica o cidadão ou a turma responsável pelo documento e dá validade ao pedido."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "De acordo com o Artigo 53 do ECA, toda criança e adolescente tem direito à:",
        "a": "Trabalhar em fábricas perigosas à noite.",
        "b": "Ficar sem estudar durante o ano inteiro.",
        "c": "Dirigir caminhões nas rodovias.",
        "d": "Morar sozinho em outro país.",
        "e": "Educação, com igualdade de condições para entrar e permanecer na escola e ser respeitado pelos educadores.",
        "res": "Alternativa (E). O direito à educação gratuita, de qualidade e com respeito é um dos pilares fundamentais do ECA."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Crianças e turmas do 5º ano podem escrever cartas de solicitação e abaixo-assinados para pedir melhorias para sua escola ou bairro?",
        "a": "Sim! Crianças são cidadãs e têm o direito de participar e pedir melhorias para a coletividade.",
        "b": "Não, é proibido por lei que crianças escrevam cartas.",
        "c": "Apenas pessoas com mais de oitenta anos podem assinar.",
        "d": "Não, porque estudantes não usam ruas nem parques.",
        "e": "Somente se a carta for escrita em outra língua.",
        "res": "Alternativa (A). O exercício da cidadania começa na infância: organizar pedidos para o bem da escola e do bairro é um direito democrático."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Em um abaixo-assinado, o que cada pessoa deve preencher na tabela de apoio além de assinar seu nome?",
        "a": "Sua cor preferida e seu prato favorito.",
        "b": "Seu nome completo legível e o número de um documento de identificação (ou a turma escolar, se for na escola).",
        "c": "O nome do seu animal de estimação.",
        "d": "Um desenho da sua casa.",
        "e": "Apenas um apelido inventado.",
        "res": "Alternativa (B). Nome completo e identificação comprovam que aquelas assinaturas pertencem a pessoas reais da comunidade."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Nas leis, como são chamados os itens marcados com algarismos romanos (I, II, III, IV...) que listam direitos ou deveres dentro de um artigo?",
        "a": "Versos.",
        "b": "Manchetes.",
        "c": "Incisos.",
        "d": "Refrões.",
        "e": "Adjetivos.",
        "res": "Alternativa (C). Os incisos usam números romanos (I, II, III...) para organizar listas de regras dentro de um artigo ou parágrafo."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Qual é a diferença principal entre uma 'Carta Pessoal' (para um amigo) e uma 'Carta de Reclamação' (para um órgão público)?",
        "a": "A carta pessoal usa linguagem formal e a de reclamação usa gírias.",
        "b": "A carta pessoal é impressa no jornal e a de reclamação é secreta.",
        "c": "Não há nenhuma diferença entre as duas cartas.",
        "d": "A carta pessoal conversa sobre assuntos íntimos com linguagem livre; a de reclamação cobra uma solução pública usando linguagem formal e argumentos.",
        "e": "A carta de reclamação não tem data nem assinatura.",
        "res": "Alternativa (D). O destinatário e o objetivo mudam tudo: para um amigo escrevemos com intimidade; para uma autoridade escrevemos com formalidade cidadã."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "O que o Artigo 4º do ECA garante ao dizer que crianças e adolescentes têm 'prioridade absoluta'?",
        "a": "Que as crianças podem furar a fila do brinquedo no recreio.",
        "b": "Que os adolescentes não precisam respeitar as regras da escola.",
        "c": "Que apenas crianças podem andar de ônibus na cidade.",
        "d": "Que os adultos não têm nenhum direito na lei.",
        "e": "Que crianças e jovens devem vir em primeiro lugar para receber proteção, socorro em emergências e cuidados de saúde e educação.",
        "res": "Alternativa (E). Prioridade absoluta significa que a família, a comunidade e o governo devem proteger a infância em primeiro lugar."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Compare duas situações: 1. Pedir que a prefeitura crie uma ciclovia nova no bairro. / 2. Cobrar o conserto das lâmpadas queimadas da praça. Quais gêneros usar?",
        "a": "Em 1 usa-se uma Carta de Solicitação (proposta nova); em 2 usa-se uma Carta de Reclamação (serviço quebrado).",
        "b": "Em 1 usa-se uma Carta de Reclamação; em 2 usa-se um Poema.",
        "c": "Nos dois casos deve-se escrever uma fábula com animais.",
        "d": "Em 1 usa-se uma receita culinária; em 2 usa-se uma notícia falsa.",
        "e": "Em nenhum dos dois casos é permitido escrever para a prefeitura.",
        "res": "Alternativa (A). Quando pedimos algo inédito, fazemos uma solicitação; quando cobramos o reparo de uma falha em serviço existente, fazemos uma reclamação."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Por que em um abaixo-assinado NUNCA devemos pedir para as pessoas assinarem em uma folha toda em branco sem o título ou o texto do pedido no topo?",
        "a": "Porque o papel em branco rasga mais fácil com a caneta.",
        "b": "Porque ninguém deve assinar sem ler o que está apoiando, e folhas soltas sem cabeçalho não têm validade pois poderiam ser trocadas de assunto.",
        "c": "Porque é proibido usar mais de uma folha em abaixo-assinados.",
        "d": "Porque as assinaturas devem ser feitas na mesa da rua.",
        "e": "Porque o título só pode ser escrito depois que o prefeito ler.",
        "res": "Alternativa (B). Repetir o título e o objetivo no alto de todas as folhas garante honestidade e comprova que todos assinaram pela mesma causa."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Na carta enviada pelos alunos de Ribeirão Preto ao Secretário de Cultura, eles citam o Artigo 58 do ECA (direito à cultura e à arte) para pedir teatro na escola. Por que citar a lei ajudou?",
        "a": "Porque deixou a carta mais comprida para cansar o secretário.",
        "b": "Porque o secretário não sabia ler textos sem números.",
        "c": "Porque mostrou que o pedido não era um simples capricho, mas sim um direito das crianças garantido por uma lei federal.",
        "d": "Porque o Artigo 58 proíbe peças de teatro nas escolas.",
        "e": "Porque citar leis substitui a necessidade de assinar a carta.",
        "res": "Alternativa (C). Fundamentar o pedido em uma lei (como o ECA ou a Constituição) dá muito mais força e autoridade ao argumento cidadão."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Leia dois modos de reclamar do fechamento da biblioteca: Modo A: 'Seus preguiçosos, abram logo senão vamos quebrar a porta!'. Modo B: 'Reclamamos do fechamento aos sábados, pois prejudica as pesquisas escolares, e pedimos a reabertura'. Qual funciona e por quê?",
        "a": "O Modo A, porque xingar e ameaçar faz a prefeitura obedecer na hora.",
        "b": "Nenhum dos dois, pois estudantes não usam bibliotecas aos sábados.",
        "c": "Ambos têm a mesma educação e o mesmo valor legal.",
        "d": "O Modo B, porque aponta o problema real e o prejuízo aos alunos com firmeza, respeito e argumentos válidos, sem ofensas.",
        "e": "O Modo A, porque usa ponto de exclamação no final.",
        "res": "Alternativa (D). Na vida pública, ofensas e ameaças tiram a razão de quem reclama; a firmeza educada com bons motivos é o que resolve problemas."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Observe a regra de numeração dos artigos nas leis brasileiras: do 1º ao 9º usamos números ordinais (Art. 1º, Art. 4º, Art. 9º). E a partir do artigo 10, como lemos?",
        "a": "Lemos em números romanos (Artigo X, Artigo XI).",
        "b": "Continuamos lendo como ordinais até o milésimo.",
        "c": "Usamos apenas letras do alfabeto (Artigo A, Artigo B).",
        "d": "Não existem leis com mais de nove artigos no Brasil.",
        "e": "Usamos números cardinais normais: Artigo 10 (dez), Artigo 18 (dezoito), Artigo 53 (cinquenta e três).",
        "res": "Alternativa (E). Na escrita das leis brasileiras, do 1º ao 9º usa-se ordinal (primeiro a nono) e do 10 em diante usa-se cardinal (dez, onze, cinquenta e três)."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Para que serve o 'Vocativo' (ex.: 'Senhor Diretor,' ou 'Excelentíssimo Senhor Prefeito,') colocado logo no início da carta pública?",
        "a": "Para chamar e identificar com respeito a autoridade a quem a carta é dirigida.",
        "b": "Para dizer o nome da rua onde o carteiro mora.",
        "c": "Para encerrar a carta na última linha.",
        "d": "Para contar quantos alunos estudam na escola.",
        "e": "Para substituir a data do documento.",
        "res": "Alternativa (A). O vocativo abre o diálogo institucional nomeando o cargo do destinatário com a cortesia adequada."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Se um único aluno escrever um abaixo-assinado pedindo: 'Exijo que o ônibus da prefeitura pare só na porta da minha casa para levar minha mochila', por que esse texto foge do sentido da vida pública?",
        "a": "Porque a palavra mochila está escrita com CH.",
        "b": "Porque esses textos existem para defender o bem comum e o interesse coletivo, e não privilégios egoístas para uma só pessoa.",
        "c": "Porque ônibus não podem andar nas ruas da cidade.",
        "d": "Porque o aluno esqueceu de pedir um lanche junto.",
        "e": "Porque abaixo-assinados só servem para pedir árvores.",
        "res": "Alternativa (B). A participação na vida pública busca melhorias que beneficiem toda a turma, a escola, o bairro ou a cidade."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Na frase de uma carta: 'Solicitamos a instalação de uma lombada EM VIRTUDE DO trânsito perigoso de caminhões no portão da escola', a expressão destacada introduz:",
        "a": "Uma brincadeira para distrair o secretário de trânsito.",
        "b": "O endereço do motorista do caminhão.",
        "c": "A causa (a justificativa real) que explica por que a lombada é urgente.",
        "d": "Uma dúvida se existem caminhões na rua.",
        "e": "A despedida final dos alunos.",
        "res": "Alternativa (C). Expressões como 'em virtude de', 'por causa de' e 'visto que' apresentam o motivo que sustenta o pedido."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Na frase 'Pedimos o conserto das quadras COM O OBJETIVO DE garantir a segurança nas aulas de Educação Física', a expressão destacada indica:",
        "a": "O tempo passado em que a quadra foi construída.",
        "b": "Uma oposição contra as aulas de esporte.",
        "c": "O nome do engenheiro da prefeitura.",
        "d": "A finalidade (para que serve o conserto pedido pelos alunos).",
        "e": "Uma comparação entre duas bolas de futebol.",
        "res": "Alternativa (D). Mostrar a finalidade ('com o objetivo de', 'para que') deixa claro qual benefício positivo aquela ação trará para a comunidade."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Dentro de um artigo de lei, como chamamos o primeiro enunciado principal (a 'cabeça' do artigo), que traz a regra geral antes dos parágrafos e incisos?",
        "a": "Rodapé.",
        "b": "Manchete.",
        "c": "Refrão.",
        "d": "Moral.",
        "e": "Caput (que significa 'cabeça' do artigo).",
        "res": "Alternativa (E). O texto principal que abre o artigo da lei é chamado de caput; abaixo dele vêm os parágrafos (§) e os incisos (I, II, III)."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Quando um artigo de lei possui apenas UM parágrafo complementar abaixo dele, como a lei escreve o nome desse parágrafo?",
        "a": "Escreve 'Parágrafo único.' por extenso.",
        "b": "Escreve 'Primeiro e último parágrafo'.",
        "c": "Desenha três estrelas no lugar do texto.",
        "d": "Não escreve nada e deixa a linha vazia.",
        "e": "Escreve 'Artigo zero'.",
        "res": "Alternativa (A). Nas leis brasileiras, quando há só um parágrafo no artigo, usa-se a expressão 'Parágrafo único'; quando há dois ou mais, usa-se § 1º, § 2º."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia o Artigo 18 do ECA: 'É dever de todos velar pela dignidade da criança e do adolescente, pondo-os a salvo de qualquer tratamento desumano, violento, aterrorizante, vexatório ou constrangedor'. O que significa 'vexatório ou constrangedor'?",
        "a": "Um tratamento cheio de carinho, respeito e elogios.",
        "b": "Um tratamento que humilha, envergonha ou expõe a criança ao ridículo diante dos outros.",
        "c": "Uma aula divertida de música e pintura.",
        "d": "Um passeio escolar ao museu de ciências.",
        "e": "O direito de tomar vacina no posto de saúde.",
        "res": "Alternativa (B). O ECA protege a criança não apenas contra agressões físicas, mas também contra humilhações e maus-tratos morais."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Uma turma do 5º ano quer pedir à diretora da escola a criação de um clube de xadrez no recreio. Qual é a ordem lógica para organizar os parágrafos do corpo dessa carta?",
        "a": "1º Assinar; 2º Colocar a data; 3º Fazer um desenho sem texto.",
        "b": "1º Reclamar da merenda; 2ºFalar do trânsito; 3º Esquecer de citar o xadrez.",
        "c": "1º Apresentar a turma e pedir o clube; 2º Explicar os benefícios do xadrez para a concentração; 3º Agradecer e aguardar resposta.",
        "d": "Escrever apenas a palavra 'Xadrez' cinquenta vezes na folha.",
        "e": "Começar pelo fecho 'Atenciosamente' e terminar com o vocativo.",
        "res": "Alternativa (C). Uma carta de solicitação bem escrita apresenta quem pede e o que pede, argumenta mostrando os benefícios coletivos e fecha com cortesia."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Por que uma carta de reclamação sobre um buraco perigoso na calçada precisa informar o endereço exato (nome da rua e número) e desde quando o buraco está lá?",
        "a": "Para mostrar que o morador decorou os nomes das ruas da cidade.",
        "b": "Porque a prefeitura gosta de ler textos com muitos números.",
        "c": "Para impedir os caminhões de consertarem a calçada.",
        "d": "Para que a equipe da prefeitura saiba exatamente onde ir fazer o conserto e perceba a urgência do problema.",
        "e": "Porque sem o número da rua a carta vira um poema.",
        "res": "Alternativa (D). Dados concretos (local exato, tempo de espera e riscos) são indispensáveis para que o órgão público possa agir e resolver a falha."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual é a vantagem de anexar um abaixo-assinado com trezentas assinaturas de moradores junto a uma carta de solicitação de iluminação para a praça?",
        "a": "Deixar o envelope mais pesado para o carteiro carregar.",
        "b": "Provar que apenas uma pessoa se importa com a praça.",
        "c": "Substituir o endereço da praça por nomes de pessoas.",
        "d": "Mostrar que os moradores não querem lâmpadas novas.",
        "e": "Comprovar para a autoridade que aquele pedido não é isolado, mas representa a vontade e a necessidade de toda a comunidade.",
        "res": "Alternativa (E). A união de muitas assinaturas demonstra mobilização coletiva e dá grande peso democrático à reivindicação."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Na frase 'Vimos, por meio desta carta, SOLICITAR a Vossa Senhoria o envio de novos livros para a biblioteca escolar', o verbo destacado pode ser trocado sem mudar o sentido por:",
        "a": "Pedir (ou requerer com respeito).",
        "b": "Proibir.",
        "c": "Esconder.",
        "d": "Desprezar.",
        "e": "Esquecer.",
        "res": "Alternativa (A). 'Solicitar' é o verbo formal equivalente a pedir algo de maneira educada e institucional."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Nas leis, quando um inciso (ex.: Inciso III) precisa ser dividido em partes ainda menores, usam-se letras minúsculas com parênteses: a), b), c). Como se chamam essas subdivisões?",
        "a": "Manchetes.",
        "b": "Alíneas.",
        "c": "Estrofes.",
        "d": "Fábulas.",
        "e": "Legendas.",
        "res": "Alternativa (B). Na organização das leis, as subdivisões marcadas por letras minúsculas (a, b, c) chamam-se alíneas."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Se um produto comprado na loja vier estragado e a loja se recusar a trocar, a família também pode usar uma carta ou registro formal de reclamação? A quem recorrer?",
        "a": "Não, pois reclamações só existem para praças e ruas.",
        "b": "Sim, enviando uma carta para o técnico do time de futebol.",
        "c": "Sim, enviando a reclamação ao Serviço de Atendimento ao Consumidor (SAC) da empresa ou aos órgãos de defesa do consumidor (como o Procon).",
        "d": "Não, o consumidor é obrigado a ficar com o produto quebrado.",
        "e": "Sim, mas apenas escrevendo um conto de mistério.",
        "res": "Alternativa (C). A carta de reclamação também protege os direitos do consumidor diante de empresas que vendem produtos com defeito ou prestam mau serviço."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "O que mudou na visão sobre a infância com a criação do ECA (Estatuto da Criança e do Adolescente) no Brasil?",
        "a": "As crianças deixaram de ter direito a brincar e estudar.",
        "b": "O governo passou a cuidar apenas dos adultos.",
        "c": "As escolas passaram a funcionar somente aos domingos.",
        "d": "Crianças e adolescentes passaram a ser reconhecidos pela lei como cidadãos plenos e sujeitos de direitos no presente, com proteção integral.",
        "e": "Nada mudou, pois o ECA é apenas um livro de histórias infantis.",
        "res": "Alternativa (D). O ECA consolidou a proteção integral, garantindo que toda criança tem direitos fundamentais que devem ser respeitados hoje."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Por que aprender a escrever cartas de solicitação, reclamação e abaixo-assinados na escola é um exercício de paz e democracia?",
        "a": "Porque ensina os alunos a brigarem no grito quando têm um problema.",
        "b": "Porque mostra que ninguém deve se importar com os problemas do bairro.",
        "c": "Porque serve apenas para tirar nota na prova de português.",
        "d": "Porque proíbe os moradores de conversarem com a prefeitura.",
        "e": "Porque ensina a resolver problemas coletivos pelo diálogo respeitoso, pela lei e pela força dos argumentos, sem violência.",
        "res": "Alternativa (E). Na democracia, a palavra bem escrita e fundamentada em direitos é a ferramenta pacífica mais poderosa para transformar a realidade."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Leia o trecho de um abaixo-assinado: 'Solicitamos uma faixa de pedestres elevada na Avenida das Nações, nº 400 (1), visto que o tráfego intenso de caminhões põe em risco 500 crianças (2), conforme o Art. 4º do ECA (3)'. Identifique cada parte:",
        "a": "(1) é a reivindicação clara com local exato; (2) é o argumento baseado no fato real do perigo; (3) é a fundamentação na lei.",
        "b": "(1) é a assinatura dos moradores; (2) é o cabeçalho com data; (3) é a despedida.",
        "c": "Todas as três partes são apenas opiniões sem nenhum dado real da rua.",
        "d": "(1) é uma reclamação contra o ECA; (2) é um elogio aos caminhões; (3) é o nome da escola.",
        "e": "O trecho não apresenta nenhum motivo para pedir a faixa de pedestres.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Em (1) define-se o pedido concreto e o endereço; em (2) apresenta-se a justificativa prática (o risco às 500 crianças).\n\n- **Etapa 2:** Em (3) amarra-se o argumento citando a lei federal (Art. 4º do ECA sobre prioridade à vida e à segurança)."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Compare duas cartas enviadas ao Diretor da Companhia de Água: Carta 1 pede a instalação de bebedouros novos no parque inaugurado ontem. Carta 2 exige o conserto de um vazamento de água limpa que jorra há dez dias na Rua das Flores. Classifique-as:",
        "a": "A Carta 1 é uma reclamação e a Carta 2 é um convite de festa.",
        "b": "A Carta 1 é uma Carta de Solicitação (pede algo novo para o parque); a Carta 2 é uma Carta de Reclamação (cobra o conserto da falha).",
        "c": "Ambas são abaixo-assinados sem destinatário definido.",
        "d": "A Carta 2 está errada porque vazamentos de água não devem ser consertados.",
        "e": "Ambas devem usar o tratamento 'Você' e gírias informais.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A Carta 1 propõe a criação de um benefício novo para a comunidade (solicitação).\n\n- **Etapa 2:** A Carta 2 denuncia um defeito na rede pública que está gerando prejuízo e exige providência imediata (reclamação)."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Observe a estrutura do Artigo 4º do ECA: 'Art. 4º É dever da família, da comunidade e do poder público assegurar os direitos da criança. Parágrafo único. A garantia de prioridade compreende: I - primazia de receber socorro; II - precedência de atendimento nos serviços públicos'. Qual é a hierarquia correta?",
        "a": "Os incisos I e II vêm antes do Artigo 4º e mandam mais que a lei.",
        "b": "O Parágrafo único é o título do livro e o Art. 4º é a assinatura do juiz.",
        "c": "O caput do Art. 4º fixa o dever geral; o Parágrafo único explica o que é a prioridade; e os Incisos I e II listam exemplos práticos dessa prioridade.",
        "d": "Não existe nenhuma relação entre o Artigo 4º e os incisos I e II.",
        "e": "Os algarismos romanos I e II indicam que a lei foi escrita no Império Romano.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Na leitura de leis, vamos do geral para o específico: o caput do artigo traz a regra-mãe.\n\n- **Etapa 2:** O Parágrafo único desdobra essa regra e os incisos (I e II) detalham ponto a ponto como ela funciona na prática."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Um grupo de moradores preparou uma carta de reclamação sobre a falta de coleta de lixo, mas esqueceu de colocar o nome do bairro, a data e as assinaturas no final. O que acontecerá quando a carta chegar à ouvidoria da prefeitura?",
        "a": "A prefeitura adivinhará em qual rua da cidade mora quem escreveu.",
        "b": "Os caminhões limparão todas as cidades do país no mesmo minuto.",
        "c": "A carta ganhará um prêmio de literatura pelo mistério.",
        "d": "A reclamação não poderá ser atendida nem respondida, pois sem local, data e identificação não há como saber onde agir nem a quem dar retorno.",
        "e": "A falta de assinatura torna o documento muito mais forte e oficial.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Local, data, descrição precisa do endereço do problema e assinatura são elementos obrigatórios da carta pública.\n\n- **Etapa 2:** Sem esses dados básicos, o órgão público fica impossibilitado de enviar a equipe ao local ou protocolar a resposta oficial."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Leia a frase de uma carta enviada ao Prefeito: 'Mano prefeito, passa lá na nossa escola pra arrumar o telhado que tá pingando tudo na sala, valeu!'. Como reescrever esse pedido no registro formal adequado à esfera pública?",
        "a": "Ei, você aí da prefeitura, conserte já o nosso telhado senão ninguém estuda!",
        "b": "Querido titio prefeito, manda um beijo e uma telha nova pra gente, tchau!",
        "c": "O telhado pingava antigamente como uma cachoeira poética no verão.",
        "d": "Não queremos que consertem o telhado da escola municipal.",
        "e": "Excelentíssimo Senhor Prefeito, solicitamos com urgência o reparo do telhado de nossa escola, pois as goteiras estão prejudicando as aulas.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Substituímos o vocativo gírio ('Mano prefeito') pelo tratamento protocolar correto ('Excelentíssimo Senhor Prefeito').\n\n- **Etapa 2:** Trocamos a linguagem informal ('arrumar', 'tá pingando tudo', 'valeu') por termos claros e formais ('solicitamos o reparo', 'prejudicando as aulas')."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Na Carta de Solicitação da Escola Monteiro Lobato ao Secretário de Cultura, os alunos usam três argumentos para pedir a peça de teatro na quadra da escola: (1) a escola tem 400 alunos; (2) o bairro fica longe dos teatros do centro; (3) o Art. 58 do ECA garante acesso à cultura. Por que a união desses três pontos é tão persuasiva?",
        "a": "Porque soma a quantidade de crianças beneficiadas (400), a dificuldade geográfica real (distância do centro) e o dever legal do município (ECA).",
        "b": "Porque mostra que os alunos não gostam de assistir a peças de teatro.",
        "c": "Porque pede para fechar todos os teatros do centro da cidade.",
        "d": "Porque usa apenas sentimentos tristes sem citar nenhum dado real.",
        "e": "Porque ameaça o secretário caso a peça não vá até a escola.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Uma argumentação sólida combina dados da realidade (400 alunos e bairro distante) com o direito garantido na lei (Art. 58 do ECA).\n\n- **Etapa 2:** Assim, o gestor público vê que atender ao pedido é justo, necessário e cumpre a legislação."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Qual alternativa associa corretamente o destinatário da carta ao pronome de tratamento que deve ser empregado no corpo do texto?",
        "a": "Para um Amigo de infância: Vossa Excelência / Para o Prefeito: Você.",
        "b": "Para a Prefeita ou Juiz: Vossa Excelência / Para o Diretor da escola ou Secretário: Vossa Senhoria.",
        "c": "Para o Diretor da escola: Vossa Majestade / Para a Prefeita: Tu.",
        "d": "Para qualquer autoridade pública deve-se usar apenas apelidos.",
        "e": "Para os pais em casa: Vossa Excelência / Para o Governador: Mano.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Chefes do Executivo (Prefeito, Governador, Presidente), parlamentares e juízes recebem o tratamento de 'Vossa Excelência'.\n\n- **Etapa 2:** Diretores escolares, secretários municipais e gestores de órgãos ou empresas recebem 'Vossa Senhoria'."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Um estudante disse: 'Se a quadra da nossa escola está com a tabela de basquete quebrada, não adianta escrever carta para a diretora; o único jeito é chutar o portão e gritar no pátio'. Com base nos estudos da Vida Pública, avalie essa fala:",
        "a": "Ele está certo, pois destruir o patrimônio público resolve tudo mais rápido.",
        "b": "Ele está certo, porque diretores não sabem ler cartas escritas por alunos.",
        "c": "Está equivocado: quebrar a escola tira a razão dos alunos, enquanto uma carta ou abaixo-assinado apresenta o pedido de forma construtiva.",
        "d": "Não se deve nem quebrar o portão nem pedir o conserto da tabela.",
        "e": "Apenas jogadores profissionais podem pedir o conserto da quadra.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A violência e o dano ao patrimônio escolar prejudicam os próprios estudantes e violam as normas de convivência.\n\n- **Etapa 2:** Já a petição escrita (carta de solicitação/reclamação ou abaixo-assinado) canaliza a necessidade da turma pelo diálogo democrático e eficaz."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Analise os conectivos desta carta: 'Solicitamos a poda dos galhos altos da árvore em frente ao portão (1), VISTO QUE eles estão encostando nos fios elétricos (2), PARA QUE não ocorram curtos-circuitos em dias de chuva (3)'. Qual é o papel dos dois conectivos?",
        "a": "Ambos indicam tempo passado de cem anos atrás.",
        "b": "O primeiro indica dúvida e o segundo indica tristeza.",
        "c": "Eles servem apenas para separar sílabas na linha.",
        "d": "'Visto que' introduz a causa do perigo atual (galhos nos fios), e 'para que' apresenta a finalidade preventiva do pedido (evitar curtos-circuitos).",
        "e": "Eles mostram que os moradores querem derrubar todas as árvores da floresta.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O articulador 'visto que' (como 'já que' ou 'porque') explica o motivo real que gerou a preocupação.\n\n- **Etapa 2:** O articulador 'para que' (como 'a fim de que') projeta o objetivo de segurança que será alcançado com a poda."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Imagine que após um temporal no bairro, tanto o muro de um campo de futebol vazio quanto o telhado da creche municipal caíram, e a prefeitura só tem uma equipe de obras disponível hoje. Pelo Artigo 4º do ECA, qual obra deve ser feita PRIMEIRO?",
        "a": "O muro do campo vazio, porque futebol passa na televisão.",
        "b": "Nenhuma das duas obras deve ser feita pela prefeitura.",
        "c": "Deve-se decidir tirando par ou ímpar entre os engenheiros.",
        "d": "Primeiro pinta-se a praça e deixa-se a creche para o ano que vem.",
        "e": "O telhado da creche municipal, pois o ECA determina prioridade absoluta na proteção, socorro e atendimento às crianças nos serviços públicos.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O Artigo 4º do ECA (e seus incisos I e II) estabelece primazia de proteção e precedência de atendimento para a infância.\n\n- **Etapa 2:** Aplicando a lei ao caso concreto, a creche que abriga crianças tem prioridade imediata sobre o muro do campo vazio."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Compare um 'Abaixo-Assinado' com uma 'Carta de Reclamação Individual'. O que os dois gêneros têm em comum e o que os diferencia na assinatura?",
        "a": "Ambos usam linguagem formal e argumentos na vida pública; porém, a carta tem um remetente e o abaixo-assinado reúne assinaturas coletivas.",
        "b": "A carta individual é escrita em versos e o abaixo-assinado é uma notícia de jornal.",
        "c": "O abaixo-assinado não tem texto de pedido, apenas nomes soltos.",
        "d": "A carta individual não precisa de data nem de destinatário.",
        "e": "Ambos são textos literários de ficção criados para divertir o leitor.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na função social e na linguagem, ambos são gêneros reivindicatórios formais voltados a autoridades ou instituições.\n\n- **Etapa 2:** Na autoria e formato final, a carta traz a assinatura do remetente, enquanto o abaixo-assinado anexa a tabela numerada com dezenas ou centenas de apoiadores."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Leia o Artigo 53, inciso III, do ECA: 'A criança e o adolescente têm direito a: III - contestar critérios avaliativos, podendo recorrer às instâncias escolares superiores'. O que essa regra garante ao estudante na prática?",
        "a": "O direito de escolher sozinho a nota que quer ganhar sem fazer a prova.",
        "b": "O direito de pedir revisão de uma nota ou avaliação com respeito e, se necessário, conversar com a coordenação ou direção da escola.",
        "c": "A proibição de os professores aplicarem exercícios nas aulas.",
        "d": "O direito de faltar às aulas todos os dias sem justificativa.",
        "e": "A obrigação de todas as provas terem apenas uma questão.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'Contestar critérios avaliativos' significa poder questionar educadamente uma correção ou nota que pareça injusta.\n\n- **Etapa 2:** 'Recorrer às instâncias escolares superiores' garante que o aluno e sua família possam dialogar com a coordenação e a direção."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Por que em uma carta de reclamação é importante estabelecer um pedido claro no final (ex.: 'Solicitamos a substituição das lâmpadas queimadas no prazo de quinze dias') em vez de apenas contar que a rua está escura?",
        "a": "Porque o órgão público não sabe para que servem as lâmpadas.",
        "b": "Para transformar a carta em uma adivinhação para o prefeito.",
        "c": "Porque além de relatar o problema, a carta precisa indicar exatamente qual solução concreta a comunidade espera que seja realizada.",
        "d": "Porque é proibido explicar o problema da rua escura no começo da carta.",
        "e": "Apenas para usar a palavra 'quinze' no texto.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Relatar o fato (a rua está escura) faz o diagnóstico do problema.\n\n- **Etapa 2:** Formular a proposição clara no fechamento ('solicitamos a substituição das lâmpadas...') direciona a ação prática do órgão público."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Analise a frase: 'Nós, moradores do Bairro Jardim das Acácias, vimos mui respeitosamente solicitar a Vossa Senhoria a limpeza do terreno baldio'. Por que o verbo está no plural ('vimos') e usa-se 'Vossa Senhoria'?",
        "a": "Porque 'vimos' significa que os moradores enxergaram um passarinho ontem.",
        "b": "Porque o verbo está errado e deveria ser 'eu vai pedir'.",
        "c": "Porque 'Vossa Senhoria' refere-se aos próprios moradores do bairro.",
        "d": "Porque 'vimos' concorda com o sujeito coletivo 'Nós, moradores', e 'Vossa Senhoria' é o tratamento formal dirigido à autoridade destinatária.",
        "e": "Porque é uma carta pessoal escrita para um colega de classe.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O remetente é um grupo ('Nós, moradores'), exigindo o verbo na 1ª pessoa do plural ('vimos solicitar').\n\n- **Etapa 2:** O destinatário é o secretário ou diretor responsável pelo serviço urbano, tratado respeitosamente por 'Vossa Senhoria'."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Se uma turma de 5º ano quiser criar uma campanha na escola contra o bullying e as ofensas no recreio, qual artigo do ECA estudado no capítulo serve como base legal perfeita para os cartazes e cartas da turma?",
        "a": "Um artigo sobre o trânsito de caminhões nas estradas.",
        "b": "Uma regra sobre o funcionamento de bancos e moedas.",
        "c": "Nenhum artigo, pois o ECA não fala sobre respeito nem dignidade.",
        "d": "Apenas o cabeçalho com o nome da cidade e a data.",
        "e": "O Artigo 18 do ECA, que manda zelar pela dignidade da criança, protegendo-a de qualquer tratamento violento ou constrangedor.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O bullying envolve intimidação, apelidos humilhantes e constrangimento entre colegas.\n\n- **Etapa 2:** O Artigo 18 do ECA proíbe expressamente qualquer tratamento vexatório ou constrangedor, fundamentando legalmente a campanha de respeito na escola."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Identifique a ordem exata das 5 partes que formam o esqueleto completo de uma Carta de Solicitação ou de Reclamação:",
        "a": "1. Local e data -> 2. Destinatário e Vocativo -> 3. Corpo do texto (problema, argumentos e pedido) -> 4. Fecho de cortesia -> 5. Assinatura.",
        "b": "1. Assinatura -> 2. Fecho de cortesia -> 3. Local e data -> 4. Manchete -> 5. Moral da história.",
        "c": "1. Título com rima -> 2. Perguntas e respostas -> 3. Gráficos coloridos -> 4. Lista de preços -> 5. Receita.",
        "d": "1. Era uma vez -> 2. Conflito -> 3. Clímax -> 4. Desfecho -> 5. Felizes para sempre.",
        "e": "1. Corpo do texto -> 2. Vocativo no rodapé -> 3. Data no meio -> 4. Sem assinatura -> 5. Sem pedido.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A carta abre no topo com o cabeçalho (Local e data) seguido da identificação do destinatário e do vocativo formal.\n\n- **Etapa 2:** Desenvolve o corpo argumentativo e encerra com a despedida respeitosa (fecho) e a assinatura legível do remetente."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Leia dois pedidos: Pedido 1: 'Queremos livros novos porque sim e pronto!'. Pedido 2: 'Solicitamos a compra de trinta livros de aventuras para renovar o cantinho de leitura do 5º ano e incentivar o empréstimo semanal'. Por que o Pedido 2 tem muito mais chance de ser atendido?",
        "a": "Porque o Pedido 2 não diz quantos livros a turma quer.",
        "b": "Porque o Pedido 2 especifica a quantidade e o tipo de livro e apresenta uma finalidade pedagógica clara (renovar o acervo e incentivar a leitura).",
        "c": "Porque o Pedido 1 é mais educado e respeitoso que o Pedido 2.",
        "d": "Porque 'porque sim e pronto' é um ótimo argumento jurídico.",
        "e": "Porque a direção da escola não gosta que os alunos leiam livros.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'Porque sim' (Pedido 1) é uma imposição infantil sem justificativa lógica.\n\n- **Etapa 2:** O Pedido 2 detalha a demanda ('trinta livros de aventuras') e demonstra o impacto positivo para a aprendizagem da turma."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Como o estudo de Geografia (problemas do bairro, falta de saneamento ou iluminação) e o estudo de Língua Portuguesa (cartas reivindicatórias e abaixo-assinados) trabalham juntos na formação do aluno?",
        "a": "A Geografia ensina a desenhar mapas antigos e o Português ensina a decorar poemas sem relação com o bairro.",
        "b": "Eles não têm nenhuma ligação, pois são matérias de cadernos diferentes.",
        "c": "A Geografia ajuda o aluno a enxergar as necessidades do seu bairro, e a Língua Portuguesa dá a ferramenta escrita para cobrar soluções.",
        "d": "Ambos ensinam que os problemas das cidades nunca podem ser resolvidos.",
        "e": "A Geografia proíbe os moradores de escreverem cartas para a prefeitura.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Pelos conhecimentos de Geografia e Ciências, o estudante compreende os problemas urbanos (lixo, água, trânsito, áreas verdes).\n\n- **Etapa 2:** Pelos gêneros da Vida Pública em Língua Portuguesa, ele transforma esse diagnóstico em ação cidadã concreta por meio de cartas e abaixo-assinados."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Qual trecho abaixo está escrito com a estrutura típica de um ARTIGO DE LEI (como o ECA), e não de uma notícia ou conto?",
        "a": "Ontem à tarde, os alunos plantaram mudas de ipê na praça central.",
        "b": "Era uma vez um menino que sonhava em conhecer todas as escolas do mundo.",
        "c": "Eu acho que o recreio deveria durar duas horas todos os dias!",
        "d": "Art. 16. O direito à liberdade compreende: I - ir, vir e estar nos logradouros públicos; II - brincar, praticar esportes e divertir-se.",
        "e": "Solicitamos a Vossa Senhoria o conserto do portão lateral. Atenciosamente.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Identificamos a marcação oficial 'Art. 16.' seguida do enunciado normativo (caput) que define um direito.\n\n- **Etapa 2:** Observamos o desdobramento em incisos com algarismos romanos ('I - ...; II - ...'), estrutura exclusiva dos textos legais."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Qual alternativa sintetiza corretamente os conhecimentos do Campo da Vida Pública estudados neste capítulo?",
        "a": "Carta de solicitação: xinga autoridades; Abaixo-assinado: folha em branco; ECA: livro de contos de fadas.",
        "b": "Todos os textos da vida pública são escritos em 1ª pessoa com gírias e sem assinatura.",
        "c": "Apenas adultos ricos podem escrever cartas de reclamação ou ler leis no Brasil.",
        "d": "Carta de reclamação pede coisas novas que nunca existiram, e o ECA proíbe crianças de irem à escola.",
        "e": "Cartas de solicitação e reclamação e o abaixo-assinado usam linguagem formal e argumentos para defender o bem comum, apoiados em leis como o ECA.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Os gêneros reivindicatórios organizam a participação democrática com respeito, estrutura formal e argumentação sólida.\n\n- **Etapa 2:** O conhecimento das leis (como os artigos, parágrafos e incisos do ECA) fortalece a voz cidadã das crianças e da comunidade."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 13)...")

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
lines.append("- BRASIL. Lei nº 8.069, de 13 de julho de 1990. Dispõe sobre o Estatuto da Criança e do Adolescente (ECA). Brasília, 1990.")
lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
lines.append("- MARCUSCHI, Luiz Antônio. Produção Textual, Análise de Gêneros e Compreensão. São Paulo: Parábola Editorial, 2008.")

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
    print("[SUCESSO ABSOLUTO] Capítulo 13 homologado com Exit Code 0!")
