# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 22: Coesão Textual e Progressão Temática
Ensino Médio - Língua Portuguesa - Volume Único (Eixo II: Produção Textual, Retórica e Redação ENEM)
Gabarito balanceado: exatamente 12 A, 12 B, 12 C, 12 D, 12 E (Total: 60 questões)
"""

import os
import re
import sys
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# 60 questões atômicas no padrão-ouro da Educamob
questoes = [
    # -------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20)
    # -------------------------------------------------------------
    {
        "id": "q01",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A linguística textual divide os mecanismos de coesão em duas vertentes complementares: referencial e sequencial. Assinale a alternativa que define com exatidão a coesão referencial.",
        "alternativas": {
            "a": "Processo linguístico pelo qual determinadas palavras remetem a outras entidades ou termos já mencionados ou a serem introduzidos no texto.",
            "b": "Mecanismo responsável exclusivamente por cronometrar o tempo de leitura dos parágrafos de um ensaio acadêmico.",
            "c": "Conjunto de regras fonológicas que disciplinam a correta entonação e pronúncia das vogais abertas.",
            "d": "Diagramação visual e estética que define o número de colunas e o espaçamento entre linhas na página impressa.",
            "e": "Classificação gramatical dos verbos regulares e irregulares de acordo com suas desinências modo-temporais."
        },
        "gabarito": "a",
        "resolucao": "A coesão referencial abrange os recursos linguísticos (pronomes, sinônimos, hiperônimos, elipses) que ligam um termo a outro no universo textual, evitando repetições desnecessárias e garantindo a continuidade das ideias."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "No estudo da referência textual, distinguem-se os movimentos anafóricos e catafóricos. Assinale a frase que exemplifica uma catáfora (antecipação de um termo subsequente).",
        "alternativas": {
            "a": "Apenas desejo isto: que todos os jovens tenham acesso irrestrito à educação de qualidade.",
            "b": "Os estudantes organizaram o sarau cultural e eles receberam elogios de toda a comunidade escolar.",
            "c": "Machado de Assis publicou Dom Casmurro em 1899; a obra consagrou definitivamente o autor.",
            "d": "A professora explicou a matéria com clareza, mas os alunos continuavam com dúvidas sobre o tema.",
            "e": "A biblioteca recebeu novos livros didáticos; os volumes foram catalogados com rapidez pelas funcionárias."
        },
        "gabarito": "a",
        "resolucao": "Na frase 'Apenas desejo isto: que todos...', o pronome demonstrativo neutro 'isto' atua como catáfora, antecipando uma informação que só será revelada na oração seguinte ('que todos os jovens tenham acesso...')."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A substituição lexical por sinônimos ou expressões equivalentes enriquece o texto e evita repetições monótonas. Assinale a frase em que esse recurso foi empregado com êxito.",
        "alternativas": {
            "a": "A floresta amazônica abriga imensa biodiversidade; o bioma tropical necessita de fiscalização rigorosa e permanente.",
            "b": "O livro é muito interessante porque o livro ensina muitas coisas novas e o livro prende a atenção do leitor.",
            "c": "Os carros poluíam o ar da cidade e outros carros continuavam chegando e mais carros congestionavam as ruas.",
            "d": "A água é vital para a sobrevivência humana e a água deve ser preservada pois a água está ficando escassa.",
            "e": "A tecnologia transformou as escolas e a tecnologia trouxe desafios e a tecnologia deve ser bem utilizada."
        },
        "gabarito": "a",
        "resolucao": "Na alternativa 'a', o termo 'o bioma tropical' retoma com elegância a 'floresta amazônica' por meio de paráfrase/sinonímia contextual, mantendo o fluxo coeso sem repetição maçante."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A relação de hiperonímia e hiponímia é um recurso coesivo valioso na construção textual. Assinale o período em que um hiperônimo (termo de sentido mais abrangente) retoma um hipônimo anterior.",
        "alternativas": {
            "a": "O pesquisador encontrou uma rara orquídea na mata fechada; a planta foi fotografada com extremo cuidado.",
            "b": "O pesquisador encontrou uma planta rara na mata; a orquídea amarela foi fotografada com extremo cuidado.",
            "c": "O cientista coletou várias flores no jardim; as rosas vermelhas chamaram a atenção de todos os visitantes.",
            "d": "O automóvel acelerou pela rodovia estadual; o caminhão pesado vinha logo atrás transportando grãos.",
            "e": "A mesa da sala estava repleta de papéis; a gaveta do armário guardava documentos confidenciais antigos."
        },
        "gabarito": "a",
        "resolucao": "'Orquídea' é um hipônimo (termo específico) e 'planta' é o seu hiperônimo (categoria mais ampla). Na frase 'a', o hiperônimo 'a planta' retoma a 'orquídea', assegurando a continuidade referencial."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A elipse consiste na omissão deliberada de um termo gramatical facilmente recuperável pelo contexto da frase. Assinale a oração que exemplifica a coesão por elipse do sujeito.",
        "alternativas": {
            "a": "Os jovens acordaram cedo no sábado e foram direto para o mutirão comunitário no bairro.",
            "b": "Os jovens acordaram cedo no sábado e os jovens foram direto para o mutirão comunitário no bairro.",
            "c": "Eles acordaram cedo e eles prepararam os materiais antes que os outros colegas chegassem.",
            "d": "A diretora convocou os professores para a reunião e a diretora apresentou as novas metas anuais.",
            "e": "Nós estudamos a lição com empenho e nós tiramos notas expressivas na prova final de matemática."
        },
        "gabarito": "a",
        "resolucao": "Na segunda oração ('e [eles] foram direto...'), o sujeito 'os jovens' foi omitido por elipse gramatical perfeitamente recuperável pelo contexto da oração anterior, conferindo leveza e agilidade ao período."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A nominalização consiste em transformar uma ação verbal anteriormente mencionada em um substantivo abstrato. Assinale a frase que utiliza esse procedimento coesivo.",
        "alternativas": {
            "a": "O conselho decidiu suspender as obras da quadra; essa decisão gerou protestos imediatos entre os estudantes.",
            "b": "O conselho decidiu suspender as obras da quadra e o conselho manteve a suspensão por tempo indeterminado.",
            "c": "O conselho deliberou sobre o orçamento escolar enquanto os representantes de sala ouviam atentamente.",
            "d": "O conselho votou contra o projeto porque os recursos financeiros eram manifestamente insuficientes.",
            "e": "O conselho finalizou a sessão extraordinária e todos os presentes assinaram o livro oficial de presenças."
        },
        "gabarito": "a",
        "resolucao": "O verbo 'decidiu' da primeira oração é retomado na segunda pelo substantivo cognato 'essa decisão', caracterizando o processo de coesão lexical por nominalização."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Os operadores argumentativos de adição somam argumentos que convergem para a mesma conclusão. Assinale a alternativa que traz um operador de adição.",
        "alternativas": {
            "a": "O projeto reduzirá custos operacionais e, além disso, aumentará a produtividade das equipes.",
            "b": "O projeto reduzirá custos operacionais, contudo exigirá treinamentos técnicos intensivos.",
            "c": "O projeto reduzirá custos operacionais, portanto será homologado pela diretoria financeira.",
            "d": "O projeto reduzirá custos operacionais caso todos os funcionários colaborem com a triagem.",
            "e": "O projeto reduzirá custos operacionais para que os recursos sejam aplicados em inovação."
        },
        "gabarito": "a",
        "resolucao": "A locução conjuntiva 'além disso' soma um novo argumento favorável ('aumentará a produtividade') à premissa inicial ('reduzirá custos'), orientando o leitor para a conclusão positiva do projeto."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Os operadores de oposição ou adversidade contrapõem argumentos e indicam quebra de expectativa. Assinale a frase que contém um operador de oposição.",
        "alternativas": {
            "a": "Os alunos estudaram com afinco durante semanas, no entanto não alcançaram o resultado almejado.",
            "b": "Os alunos estudaram com afinco durante semanas e alcançaram notas excepcionais nas avaliações.",
            "c": "Os alunos estudaram com afinco durante semanas, por isso receberam elogios da equipe docente.",
            "d": "Os alunos estudaram com afinco durante semanas à medida que as provas finais se aproximavam.",
            "e": "Os alunos estudaram com afinco durante semanas para conquistarem uma vaga no curso superior."
        },
        "gabarito": "a",
        "resolucao": "O conectivo adversativo 'no entanto' estabelece uma relação de contraposição entre o esforço empreendido e o resultado obtido, quebrando a expectativa gerada no primeiro enunciado."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Operadores de causa introduzem a justificativa ou motivação factual de uma declaração. Assinale a alternativa em que essa função é desempenhada.",
        "alternativas": {
            "a": "As aulas ao ar livre foram canceladas, visto que uma forte tempestade atingiu a região da escola.",
            "b": "As aulas ao ar livre foram canceladas, portanto os alunos voltaram imediatamente para o pátio coberto.",
            "c": "As aulas ao ar livre foram canceladas, contudo os alunos continuaram com suas atividades esportivas.",
            "d": "As aulas ao ar livre foram canceladas à proporção que o horário de almoço se aproximava no colégio.",
            "e": "As aulas ao ar livre foram canceladas conforme determinavam as normas de convivência coletiva."
        },
        "gabarito": "a",
        "resolucao": "A locução 'visto que' introduz a oração causal que explica o motivo real pelo qual as aulas foram canceladas ('forte tempestade atingiu a região')."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Conectivos de conclusão arrematam uma linha de raciocínio lógico dedutivo. Assinale a alternativa que traz um conectivo de valor conclusivo.",
        "alternativas": {
            "a": "Todos os prazos contratuais foram rigorosamente cumpridos; por conseguinte, o contrato foi renovado.",
            "b": "Todos os prazos contratuais foram rigorosamente cumpridos, embora tenham surgido imprevistos operacionais.",
            "c": "Todos os prazos contratuais foram rigorosamente cumpridos porque a equipe demonstrou dedicação profissional.",
            "d": "Todos os prazos contratuais foram rigorosamente cumpridos à medida que novos investimentos chegavam.",
            "e": "Todos os prazos contratuais foram rigorosamente cumpridos se os fornecedores entregarem as peças."
        },
        "gabarito": "a",
        "resolucao": "O operador 'por conseguinte' expressa a dedução lógica e consequente da premissa anterior, assinalando a conclusão de que o contrato deveria ser renovado."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Operadores de conformidade indicam que o pensamento enunciado apoia-se em uma autoridade, regra ou modelo. Assinale a frase que contém esse operador.",
        "alternativas": {
            "a": "Conforme destacou o sociólogo em sua palestra, a empatia é a base da cidadania participativa.",
            "b": "Embora o sociólogo tenha feito alertas em sua fala, ninguém tomou providências imediatas.",
            "c": "O sociólogo falou com clareza admirável, portanto convenceu toda a plateia presente no anfiteatro.",
            "d": "O sociólogo apresentou dados alarmantes para que as autoridades repensassem o plano de segurança.",
            "e": "O sociólogo terminou a conferência enquanto os ouvintes aplaudiam com entusiasmo no plenário."
        },
        "gabarito": "a",
        "resolucao": "A conjunção conformativa 'conforme' assinala alinhamento e concordância com a declaração do especialista citado, fundamentando a afirmação seguinte."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Operadores de proporcionalidade relacionam duas grandezas que variam de modo concomitante. Assinale o período que apresenta um operador proporcional.",
        "alternativas": {
            "a": "À medida que os jovens praticavam a escrita formal, demonstravam maior segurança argumentativa.",
            "b": "Logo que os jovens praticavam a escrita formal, comemoravam o resultado positivo com os colegas.",
            "c": "Ainda que os jovens praticassem a escrita formal, encontravam dificuldades na estruturação de teses.",
            "d": "Visto que os jovens praticavam a escrita formal, os professores elogiaram a disciplina demonstrada.",
            "e": "Os jovens praticavam a escrita formal para que obtivessem bom desempenho nos vestibulares."
        },
        "gabarito": "a",
        "resolucao": "A locução conjuntiva 'à medida que' estabelece relação de proporção direta e gradual entre o aumento da prática de escrita e o crescimento da segurança na argumentação."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A dêixis situa os elementos linguísticos em relação ao tempo, espaço ou aos participantes do ato comunicativo. Assinale a frase que traz uma dêixis estritamente temporal.",
        "alternativas": {
            "a": "Amanhã realizaremos a apuração final dos votos da eleição para a diretoria estudantil.",
            "b": "Aqui no pátio central da escola instalaremos a tenda temática da mostra de artes plásticas.",
            "c": "Aquele rapaz de casaco azul é o novo assistente contratado para o laboratório de biologia.",
            "d": "Os materiais solicitados pela coordenação encontram-se guardados dentro daquela sala ali.",
            "e": "Nós defendemos que o diálogo aberto é a melhor ferramenta para resolver impasses de convivência."
        },
        "gabarito": "a",
        "resolucao": "O advérbio 'amanhã' atua como dêitico temporal: seu sentido de tempo depende inteiramente do momento concreto em que o enunciado é proferido pelo falante."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "No padrão culto formal da língua escrita, os pronomes demonstrativos 'este/esta/isto' e 'esse/essa/isso' possuem papéis anafóricos e catafóricos diferenciados. Assinale a frase que respeita essa convenção.",
        "alternativas": {
            "a": "O aquecimento global é uma realidade incontestável; esse fenômeno exige ações urgentes de todos.",
            "b": "O aquecimento global é uma realidade incontestável; este fenômeno exige ações urgentes de todos.",
            "c": "Só desejo este conselho dos meus mestres: que eu continue estudando com dedicação diária.",
            "d": "A sustentabilidade e a economia são vitais: essa cuida do meio ambiente e aquela das finanças.",
            "e": "Tudo o que disseram foi isso aqui que está anotado nas primeiras linhas do meu caderno pessoal."
        },
        "gabarito": "a",
        "resolucao": "Na função anafórica simples (retomada de um único termo antecedente), a norma culta prescreve o uso das formas com 'ss' ('esse fenômeno' retomando 'aquecimento global')."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A coesão interparágrafos é fundamental para a fluidez de uma redação formal. Assinale o conectivo que serve tipicamente para iniciar um parágrafo de conclusão.",
        "alternativas": {
            "a": "Portanto,",
            "b": "Em primeiro lugar,",
            "c": "De início,",
            "d": "A princípio,",
            "e": "Antes de tudo,"
        },
        "gabarito": "a",
        "resolucao": "Conectivos conclusivos como 'Portanto,', 'Dessa forma,' ou 'Em suma,' são tradicionalmente empregados no início do parágrafo de conclusão para indicar o desfecho lógico das teses desenvolvidas."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "O conceito de progressão temática refere-se à dinâmica entre a informação já conhecida pelo leitor e a informação nova. Esses dois polos denominam-se tecnicamente:",
        "alternativas": {
            "a": "tema (informação dada ou tópico em foco) e rema (informação nova acrescentada ao tema).",
            "b": "sujeito gramatical simples e predicativo do objeto direto composto.",
            "c": "proparoxítona aparente e ditongo crescente na terminação verbal.",
            "d": "próclise obrigatória e ênclise facultativa segundo a norma culta.",
            "e": "verso livre moderno e estrofe rimada da tradição parnasiana."
        },
        "gabarito": "a",
        "resolucao": "Na linguística textual, a progressão temática opera pela constante alternância entre o Tema (informação já conhecida, dada ou compartilhada) e o Rema (informação nova, comentário ou atributo trazido pelo enunciador)."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A repetição de palavras em um texto pode ser um defeito estético ou um recurso de estilo consciente. Assinale a frase em que a repetição constitui recurso expressivo de ênfase retórica.",
        "alternativas": {
            "a": "É preciso lutar pela educação, lutar pela dignidade, lutar pelo futuro de cada criança brasileira.",
            "b": "Comprei um caderno na papelaria porque o caderno tinha folhas brancas e o caderno era barato.",
            "c": "O menino correu para a casa da avó e a avó deu almoço ao menino e a avó lavou as roupas do menino.",
            "d": "A cidade é grande e a cidade tem muitos carros e a cidade tem muito barulho todos os dias.",
            "e": "O médico atendeu o paciente no hospital e o paciente agradeceu o médico com um aperto de mãos."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', a reiteração do verbo 'lutar' é intencional e rítmica (figura de estilo: anáfora/repetição enfática), valorizando o clamor político da mensagem. Nas demais frases, a repetição é mero empobrecimento vocabular."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A anáfora associativa ocorre quando um termo novo é introduzido apoiando-se no conhecimento de mundo compartilhado sobre o termo anterior. Assinale a frase que exemplifica essa relação.",
        "alternativas": {
            "a": "Compramos um carro novo para a família; o motor, no entanto, começou a falhar logo na primeira semana.",
            "b": "O rapaz comprou um casaco quente e guardou o casaco dentro do armário do quarto.",
            "c": "As alunas fizeram os cartazes com carinho e depois apresentaram tudo para a diretora.",
            "d": "O cientista publicou um ensaio inovador; aquele trabalho acadêmico recebeu prêmios internacionais.",
            "e": "A professora escreveu as frases no quadro-negro e os estudantes copiaram as anotações no caderno."
        },
        "gabarito": "a",
        "resolucao": "Em 'o motor começou a falhar', o termo 'o motor' não repete a palavra 'carro', mas é compreendido e determinado pelo artigo 'o' porque todo carro possui um motor (conhecimento enciclopédico compartilhado: anáfora associativa)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "O pronome relativo 'que' atua como potente elemento de coesão ao evitar a fragmentação do período. Assinale a alternativa que une as orações 'O colégio contratou novos professores' e 'Os professores têm excelente formação' de forma coesa.",
        "alternativas": {
            "a": "O colégio contratou novos professores que têm excelente formação profissional.",
            "b": "O colégio contratou novos professores onde eles têm excelente formação profissional.",
            "c": "O colégio contratou novos professores cujo eles têm excelente formação profissional.",
            "d": "O colégio contratou novos professores e contudo eles têm formação profissional boa.",
            "e": "O colégio contratou novos professores portanto os mesmos possuem formação de destaque."
        },
        "gabarito": "a",
        "resolucao": "O pronome relativo 'que' substitui o sujeito da segunda oração ('novos professores'), integrando as duas proposições em um período composto fluido e sintaticamente perfeito."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na articulação entre dois argumentos coordenados, o operador 'não só... mas também' exerce papel decisivo. Assinale o valor semântico dessa correlação.",
        "alternativas": {
            "a": "Adição enfática com realce cumulativo entre os dois argumentos apresentados.",
            "b": "Concessão condicional que anula a validade da primeira declaração expressa.",
            "c": "Comparação temporal de simultaneidade entre eventos históricos passados.",
            "d": "Exclusão mútua em que apenas uma das opções pode ser verdadeira.",
            "e": "Finalidade retrospectiva que orienta o desfecho da narrativa ficcional."
        },
        "gabarito": "a",
        "resolucao": "A estrutura correlativa 'não só... mas também' soma dois fatores conferindo ênfase especial ao segundo ('não só a educação formal, mas também o acolhimento afetivo transforma a escola')."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A anáfora encapsuladora (ou rotuladora) sintetiza uma ideia complexa ou um trecho inteiro do texto sob um único substantivo valorativo. Assinale o exemplo que melhor ilustra esse recurso.",
        "alternativas": {
            "a": "A poluição dos rios cresceu, a coleta seletiva estagnou e os lixões aumentaram. Essa tragédia socioambiental exige providências imediatas.",
            "b": "A poluição dos rios cresceu e depois ela continuou crescendo por muitos meses nas cidades da baixada litorânea.",
            "c": "A diretoria do colégio cancelou as festividades juninas para evitar aglomerações e reformas na quadra esportiva.",
            "d": "Os atletas treinaram bastante no ginásio municipal e eles conseguiram superar as marcas anteriores no campeonato.",
            "e": "Os cientistas isolaram a nova bactéria no laboratório e aquela amostra foi conservada em nitrogênio líquido a frio."
        },
        "gabarito": "a",
        "resolucao": "A expressão nominal 'Essa tragédia socioambiental' atua como anáfora encapsuladora: ela 'empacota' e rotula valorativamente todos os problemas relatados na frase anterior (rios poluídos, coleta estagnada, lixões), conferindo alta densidade argumentativa ao texto."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A Competência IV da matriz de correção do ENEM avalia a demonstração de conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. Para atingir a pontuação máxima (200 pontos), o texto deve apresentar:",
        "alternativas": {
            "a": "amplo repertório de recursos coesivos inter e intraparágrafos, com raras ou nenhuma repetição e sem inadequações de conectivos.",
            "b": "emprego obrigatório de pelo menos três palavras da língua latina clássica em cada um dos parágrafos de desenvolvimento.",
            "c": "ausência completa de qualquer pronome relativo, substituindo todas as orações subordinadas por períodos simples curtos.",
            "d": "utilização exclusiva da conjunção aditiva 'e' para unir todas as frases do texto com o propósito de criar ritmo musical.",
            "e": "início de todos os parágrafos sem nenhuma palavra de transição para garantir a originalidade poética do ensaio."
        },
        "gabarito": "a",
        "resolucao": "Na Competência IV do ENEM, a nota máxima exige articulação expressiva e variada tanto entre os parágrafos (interparágrafos) quanto no interior deles (intraparágrafos), com operadores argumentativos bem empregados e sem redundâncias."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Para cumprir as diretrizes da Competência IV do ENEM quanto à coesão interparágrafos, a recomendação clássica das bancas examinadoras orienta que:",
        "alternativas": {
            "a": "pelo menos dois parágrafos do texto (geralmente D2 e Conclusão) sejam iniciados por operadores argumentativos legítimos de transição.",
            "b": "apenas o primeiro parágrafo de introdução apresente conectivo no início de sua primeira linha de redação.",
            "c": "todos os parágrafos terminem com pontos de exclamação para transmitir o engajamento emocional do autor.",
            "d": "o estudante evite qualquer conexão entre os tópicos para preservar a autonomia semântica de cada folha.",
            "e": "o candidato utilize conjunções alternativas duplas no começo de todas as frases do desenvolvimento."
        },
        "gabarito": "a",
        "resolucao": "Os critérios oficiais do ENEM exigem operadores interparágrafos expressos ligando as grandes partes do texto (por exemplo, iniciando o Desenvolvimento 2 com conectivo de adição ou oposição, e a Conclusão com conectivo conclusivo)."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "O pronome relativo 'onde' é frequentemente utilizado de forma inadequada em redações. Segundo a norma culta, o pronome 'onde' só pode ser empregado para retomar:",
        "alternativas": {
            "a": "lugares físicos e espaciais concretos e delimitados geograficamente.",
            "b": "momentos temporais históricos como anos, décadas e séculos passados.",
            "c": "conceitos abstratos, ideias teóricas e hipóteses formuladas por autores.",
            "d": "sentimentos humanos de alegria, melancolia e desespero existencial.",
            "e": "pessoas e coletividades sociais reunidas em assembleias comunitárias."
        },
        "gabarito": "a",
        "resolucao": "Na norma culta formal, 'onde' é pronome relativo com valor estritamente locativo físico ('a cidade onde nasci', 'a escola onde estudei'). Usá-lo para retomar tempo ('na época onde...'), situações ('num cenário onde...') ou ideias é considerado erro grave."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Assinale a alternativa em que o pronome relativo 'onde' foi empregado em total conformidade com a norma padrão da língua portuguesa.",
        "alternativas": {
            "a": "Visitamos o laboratório de biotecnologia onde os cientistas desenvolvem as novas vacinas.",
            "b": "Vivemos em uma época contemporânea onde a desinformação digital circula com rapidez alarmante.",
            "c": "O autor elaborou uma tese filosófica profunda onde questiona os fundamentos da justiça social.",
            "d": "Assistimos a um debate caloroso na televisão onde os candidatos trocaram ofensas pessoais duras.",
            "e": "Aprovamos um novo regulamento interno escolar onde são proibidas as saídas antecipadas sem autorização."
        },
        "gabarito": "a",
        "resolucao": "'Laboratório de biotecnologia' é um espaço físico real; logo, o emprego de 'onde' é plenamente legítimo. Nas outras alternativas, deveria ter sido usado 'em que', 'no qual' ou 'na qual'."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na progressão temática com tema constante, o mesmo tópico discursivo é mantido ao longo de vários períodos, recebendo sucessivas informações novas (remas). Assinale a alternativa que exemplifica essa modalidade.",
        "alternativas": {
            "a": "Machado de Assis fundou a Academia Brasileira de Letras. Machado de Assis escreveu contos geniais. Machado de Assis renovou a prosa nacional.",
            "b": "O rapaz comprou um violão. O violão tinha cordas de aço. O aço veio de uma siderúrgica tradicional da serra mineira.",
            "c": "A biblioteca municipal oferece muitas atrações: livros raros, palestras semanais e oficinas de literatura juvenil.",
            "d": "O sol despontou no horizonte e os pássaros cantaram e as flores abriram suas pétalas com o orvalho da manhã.",
            "e": "Ontem choveu forte na serra; hoje o clima amanheceu ensolarado; amanhã a temperatura voltará a cair bastante."
        },
        "gabarito": "a",
        "resolucao": "No modelo de tema constante, o sujeito/tópico permanece o mesmo ('Machado de Assis'), enquanto cada nova oração traz um novo rema que expande o conhecimento sobre essa mesma entidade."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na progressão temática linear, o rema (informação nova) de uma oração transforma-se no tema (tópico dado) da oração seguinte. Assinale a opção que demonstra esse encadeamento em cadeia.",
        "alternativas": {
            "a": "A universidade inaugurou um centro de pesquisas. Esse centro desenvolve remédios inovadores. Esses remédios combaterão doenças raras.",
            "b": "O cerrado possui vegetação retorcida. O cerrado enfrenta queimadas frequentes. O cerrado abriga nascentes cruciais para o país.",
            "c": "Comprei livros, discos e quadros decorativos para presentear amigos queridos no final do ano acadêmico.",
            "d": "Os professores chegaram cedo e os alunos entraram na sala e o coordenador explicou as diretrizes do simulado.",
            "e": "Nenhum cidadão deve calar diante de injustiças; a omissão coletiva enfraquece as instituições democráticas."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', 'centro de pesquisas' (rema da 1ª frase) vira o tema da 2ª ('Esse centro'); 'remédios inovadores' (rema da 2ª frase) vira o tema da 3ª ('Esses remédios'), ilustrando a progressão linear clássica."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Determinados operadores argumentativos situam o argumento no topo de uma escala orientada para determinada conclusão. Assinale a frase que traz o operador de maior força escalar.",
        "alternativas": {
            "a": "O candidato superou todas as expectativas na sabatina: respondeu aos temas difíceis e convenceu até os críticos mais ferozes.",
            "b": "O candidato respondeu às perguntas dos jornalistas com serenidade e anotou os pontos levantados pelo mediador.",
            "c": "O candidato apresentou propostas para a saúde pública conforme constava no plano de governo protocolado.",
            "d": "O candidato chegou ao anfiteatro no horário combinado porque desejava saudar os eleitores antes do evento.",
            "e": "O candidato concederá entrevistas coletivas à medida que as pesquisas de intenção de voto forem divulgadas."
        },
        "gabarito": "a",
        "resolucao": "A palavra 'até' (operador de inclusão escalar) introduz o argumento mais forte e inesperado da gradação ('até os críticos mais ferozes'), elevando a força persuasiva do enunciado ao grau máximo."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Operadores de retificação ou esclarecimento servem para reformular, corrigir ou precisar o que foi dito anteriormente. Assinale a frase que contém esse operador.",
        "alternativas": {
            "a": "A pesquisa apresentou dados inconsistentes, isto é, as amostras coletadas não atendiam aos critérios científicos mínimos.",
            "b": "A pesquisa apresentou dados inconsistentes e a equipe comemorou os resultados em um jantar de confraternização.",
            "c": "A pesquisa apresentou dados inconsistentes caso os técnicos não recebam treinamento adequado para o trabalho de campo.",
            "d": "A pesquisa apresentou dados inconsistentes visto que todos os formulários foram preenchidos com máximo rigor.",
            "e": "A pesquisa apresentou dados inconsistentes para que a direção liberasse verbas emergenciais para a reforma do setor."
        },
        "gabarito": "a",
        "resolucao": "A locução explicativo-retificadora 'isto é' reabre o enunciado anterior para esclarecê-lo e delimitá-lo com maior precisão e rigor conceitual."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A ambiguidade referencial é um defeito grave de coesão que prejudica a inteligibilidade do texto. Assinale a frase em que o uso do pronome possessivo gera duplo sentido indecidível.",
        "alternativas": {
            "a": "O diretor conversou com o professor sobre a sua proposta de trabalho no encerramento da jornada pedagógica.",
            "b": "O diretor reuniu-se com os professores na sala da coordenação geral durante o período da manhã.",
            "c": "O jovem encontrou a carteira perdida no pátio e entregou o objeto imediatamente na secretaria da escola.",
            "d": "A mãe elogiou o esforço da filha após a aprovação com notas brilhantes no vestibular da universidade.",
            "e": "Os cientistas comemoraram a descoberta da vacina em conferência de imprensa transmitida ao vivo."
        },
        "gabarito": "a",
        "resolucao": "Na frase 'a', a expressão 'sua proposta' é ambígua: não se sabe se a proposta pertencia ao diretor ou ao professor. Para desfazer a ambiguidade, a norma culta recomenda 'a proposta deste' ou 'a proposta dele'."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "O emprego da expressão 'o mesmo' ou 'a mesma' para retomar pessoas ou termos antecedentes é condenado pela tradição normativa e pelo padrão culto formal. Assinale a frase que comete esse desvio.",
        "alternativas": {
            "a": "O policial abordou o motorista na blitz e solicitou a documentação pessoal do mesmo para verificação.",
            "b": "O policial abordou o motorista na blitz e solicitou a documentação pessoal dele para verificação imediata.",
            "c": "O policial abordou o motorista na blitz e pediu-lhe os documentos do veículo com polidez e firmeza.",
            "d": "Ao abordar o motorista na fiscalização matutina, o policial examinou atentamente a carteira de habilitação.",
            "e": "O condutor foi abordado na rodovia e apresentou seus documentos aos agentes de trânsito em serviço."
        },
        "gabarito": "a",
        "resolucao": "A expressão 'do mesmo' é condenada como pronome anafórico pessoal nos manuais formais da língua ('do mesmo' não é pronome pessoal). As formas corretas utilizam 'dele', 'deste' ou a simples elipse."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Conectivos correlativos alternativos expressam opções excludentes ou alternância de situações. Assinale a oração que emprega conectivos correlativos alternativos corretamente.",
        "alternativas": {
            "a": "Ou o poder público investe em saneamento básico preventivo, ou a população continuará sofrendo com epidemias sazonais.",
            "b": "Ou o poder público investe em saneamento básico preventivo, e a população continuará sofrendo com epidemias sazonais.",
            "c": "Ora o poder público investe em saneamento preventivo, mas a população continuará sofrendo com epidemias sazonais.",
            "d": "Seja no saneamento básico preventivo, conforme a população continuará sofrendo com epidemias recorrentes.",
            "e": "Quer na saúde preventiva da família, por conseguinte a sociedade enfrentará sérios agravos nos hospitais."
        },
        "gabarito": "a",
        "resolucao": "O par correlativo 'ou... ou' estabelece perfeita simetria e alternância entre as duas proposições excludentes, cumprindo o paralelismo e a coesão correlativa canônica."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A coesão por reiteração vocabular em discursos orais formais e textos argumentativos é frequentemente utilizada para criar ritmo e persuasão. Assinale o fragmento que exemplifica esse recurso.",
        "alternativas": {
            "a": "Sonhamos com um país sem miséria, sonhamos com uma sociedade sem preconceitos, sonhamos com uma juventude sem medo.",
            "b": "A caneta caiu no chão e a caneta quebrou a ponta e a caneta manchou o chão da sala de aula do colégio.",
            "c": "O atleta correu rapidamente pelo corredor lateral da pista e depois ele foi beber água gelada no vestiário.",
            "d": "A diretora chamou os pais dos estudantes para falar sobre os horários e depois ela fechou a porta de vidro.",
            "e": "Comprei maçãs maduras na feira livre matutina e guardei as frutas na geladeira da cozinha do apartamento."
        },
        "gabarito": "a",
        "resolucao": "A anáfora retórica ('sonhamos com...') organiza as proposições em paralelismo sintático com crescente carga emotiva, demonstrando domínio maduro da coesão por repetição enfática consciente."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Um texto pode apresentar coesão gramatical impecável (conectivos corretos, pronomes ajustados), mas falhar no plano da coerência profunda. Assinale a frase que ilustra essa incongruência.",
        "alternativas": {
            "a": "O dia estava ensolarado e sem nuvens, portanto os banhistas abriram seus guarda-chuvas para se protegerem da tempestade torrencial.",
            "b": "O dia estava ensolarado e sem nuvens, portanto os banhistas aproveitaram para mergulhar nas águas mornas do mar calmo.",
            "c": "A biblioteca permaneceu em silêncio absoluto durante a tarde porque todos os estudantes estavam concentrados na leitura.",
            "d": "Os preços dos combustíveis subiram expressivamente, por conseguinte o custo do transporte público sofreu reajustes na capital.",
            "e": "Embora os treinos fossem exaustivos, a equipe manteve o ânimo elevado e conquistou o troféu no final da competição."
        },
        "gabarito": "a",
        "resolucao": "Na frase 'a', o conectivo 'portanto' está gramaticalmente correto, mas o conteúdo é incoerente e absurdo: se o dia estava ensolarado e sem nuvens, é ilógico abrir guarda-chuvas para proteger-se de uma tempestade torrencial."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "O sinal de dois-pontos pode atuar como um recurso coesivo sequencial de alto rendimento sintático. Assinale o período em que os dois-pontos substituem um conectivo causal ou explicativo.",
        "alternativas": {
            "a": "O atleta desistiu da maratona olímpica: sentia fortes dores musculares na panturrilha esquerda.",
            "b": "O diretor chamou três pessoas para a audiência: a secretária, o tesoureiro e o advogado do colégio.",
            "c": "No discurso de encerramento da formatura, o orador proclamou: 'O futuro pertence àqueles que ousam sonhar'.",
            "d": "A feira cultural abordará múltiplos temas da atualidade: inteligência artificial, robótica e ética digital.",
            "e": "A lista de compras continha poucos itens essenciais: cadernos, lápis de cor e pastas plásticas transparentes."
        },
        "gabarito": "a",
        "resolucao": "Na oração 'a', os dois-pontos articulam a causa da desistência, equivalendo perfeitamente ao conectivo explicativo 'pois' ou 'porque' ('desistiu [...] porque sentia fortes dores')."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na distinção entre anáfora e dêixis, assinale a opção em que o pronome opera como anáfora textual e não como dêixis situacional.",
        "alternativas": {
            "a": "A preservação dos biomas brasileiros é fundamental; ela garante o equilíbrio climático de todo o planeta.",
            "b": "Você aí na última fileira, poderia por gentileza fechar a janela lateral da sala de aula?",
            "c": "Olhe aquele monumento dourado erguido no alto da colina verdejante em frente à nossa escola.",
            "d": "Passe-me esse livro grosso que está sobre a sua mesa de trabalho agora mesmo, por favor.",
            "e": "Nós estamos reunidos hoje nesta data memorável para celebrar as conquistas da nossa comunidade."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', o pronome pessoal 'ela' retoma o termo antecedente interno ao próprio texto ('A preservação dos biomas brasileiros'), configurando anáfora textual pura, enquanto as demais são dêixis situacionais/espaciais."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "No parágrafo de desenvolvimento de um ensaio dissertativo, o operador 'com efeito' cumpre uma função coesiva específica. Assinale a alternativa que indica esse papel.",
        "alternativas": {
            "a": "Confirmar e ratificar com autoridade uma tese ou premissa afirmada no período imediatamente anterior.",
            "b": "Introduzir uma oração concessiva que desqualifica a teoria defendida pelos especialistas citados.",
            "c": "Apresentar uma dúvida cética que desmente os dados estatísticos fornecidos pelos institutos de pesquisa.",
            "d": "Finalizar o texto por meio da elaboração obrigatória de propostas de intervenção governamental.",
            "e": "Descrever de forma lúdica o cenário físico no qual as personagens vivenciaram o conflito inicial."
        },
        "gabarito": "a",
        "resolucao": "A locução conjuntiva 'com efeito' atua como operador de confirmação enfática, equivalente a 'de fato', 'realmente' ou 'efetivamente', reforçando o argumento recém-exposto."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A progressão temática por temas derivados ocorre quando os tópicos das frases seguintes desdobram um hipertema introduzido no início. Assinale a frase que retrata essa estrutura.",
        "alternativas": {
            "a": "A escola modelo conta com infraestrutura moderna: as salas possuem climatização, os laboratórios têm computadores velozes e a biblioteca dispõe de amplo acervo.",
            "b": "O professor entrou na sala e os alunos sentaram-se em silêncio e a aula transcorreu com extrema tranquilidade.",
            "c": "A cidade acordou cedo com o barulho dos operários e o trânsito ficou congestionado nas primeiras horas do dia.",
            "d": "Ela leu o romance clássico de ficção e depois escreveu uma resenha detalhada para a aula de português.",
            "e": "Ontem visitamos o museu de história; hoje ficaremos em casa descansando; amanhã retornaremos às aulas normais."
        },
        "gabarito": "a",
        "resolucao": "O hipertema 'infraestrutura moderna' desdobra-se nos temas derivados 'as salas', 'os laboratórios' e 'a biblioteca', demonstrando planejamento textual coeso e hierarquizado."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A ruptura de progressão temática (ou salto temático) ocorre quando o autor muda bruscamente de assunto sem fornecer elos de ligação ao leitor. Assinale o período que comete essa falha.",
        "alternativas": {
            "a": "O desmatamento na Amazônia bateu novos recordes negativos neste trimestre. O preço do pão francês aumentou na padaria da esquina.",
            "b": "O desmatamento na Amazônia bateu novos recordes negativos neste trimestre. Esse avanço da destruição florestal ameaça o equilíbrio do clima global.",
            "c": "O desmatamento na Amazônia bateu novos recordes negativos neste trimestre. Diante desse cenário alarmante, órgãos ambientais intensificaram as operações.",
            "d": "O desmatamento na Amazônia bateu novos recordes negativos neste trimestre, visto que a fiscalização federal sofreu cortes orçamentários substanciais.",
            "e": "O desmatamento na Amazônia bateu novos recordes negativos neste trimestre; contudo, projetos de reflorestamento comunitário trazem esperança local."
        },
        "gabarito": "a",
        "resolucao": "Na alternativa 'a', o segundo período salta abruptamente do desmatamento na Amazônia para o preço do pão na padaria, quebrando a progressão temática sem nenhum conectivo ou justificativa lógica."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na transição entre o segundo parágrafo de desenvolvimento (D2) e o parágrafo de intervenção (Conclusão) na redação do ENEM, a articulação coesiva deve sinalizar:",
        "alternativas": {
            "a": "o fechamento dedutivo dos problemas debatidos ao longo do texto e a consequente necessidade de proposição de soluções viáveis.",
            "b": "a reabertura de uma nova discussão temática completamente dissociada do que foi escrito na introdução.",
            "c": "a confissão pessoal do candidato sobre as dificuldades de memorização de dados da prova.",
            "d": "o elogio irrestrito aos avaliadores da banca examinadora com votos de consideração pessoal.",
            "e": "a inclusão de novas perguntas retóricas que deixem o tema em aberto sem nenhuma proposta de ação prática."
        },
        "gabarito": "a",
        "resolucao": "O operador de conclusão ('Portanto,', 'Torna-se imperioso, pois,') demarca que a argumentação foi concluída e que o texto passa à etapa pragmática de responder às problemáticas levantadas com ações de intervenção detalhadas."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - RESOLUÇÃO DETALHADA COM ETAPA 1 E ETAPA 2
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Examine a seguinte passagem de um artigo opinativo sobre políticas educacionais: 'O governo anunciou o congelamento de verbas para a pesquisa básica e a redução drástica das bolsas de iniciação científica. Esse desmonte institucional compromete a soberania do país pelas próximas décadas.' Sob o ângulo da linguística textual e da retórica, a expressão 'Esse desmonte institucional' caracteriza-se como:",
        "alternativas": {
            "a": "uma anáfora encapsuladora que, ao sintetizar os fatos anteriores sob um rótulo altamente crítico e valorativo, confere densidade argumentativa e orienta a condenação do leitor.",
            "b": "um erro de coesão referencial por utilizar um substantivo abstrato que não coincide morfologicamente com a palavra governo.",
            "c": "uma catáfora fonética destinada unicamente a embelezar a sonoridade da oração subordinada adverbial causal.",
            "d": "uma figura de sintaxe denominada anacoluto que deixa o sujeito da oração principal sem complementação direta.",
            "e": "um pleonasmo vicioso que deveria ser suprimido para que o texto atinja a neutralidade prescrita pelo padrão formal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o mecanismo coesivo de sumarização: a locução nominal 'Esse desmonte institucional' retoma e condensa em bloco os dois eventos citados no período anterior (congelamento de verbas e corte de bolsas).\n- **Etapa 2:** Analisar a carga argumentativa da rotulação: ao escolher o vocábulo 'desmonte' em vez de termos neutros como 'medidas' ou 'anúncio', o autor imprime um juízo de valor ético e político demolidor, direcionando a adesão crítica do leitor à sua tese."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na avaliação pericial da Competência IV em redações nota mil do ENEM, corretores experientes observam que o excesso maquinal de conectivos pode prejudicar o texto tanto quanto a escassez. Assinale a alternativa que analisa corretamente o equilíbrio coesivo exigido no padrão-ouro da prova.",
        "alternativas": {
            "a": "A excelência coesiva decorre do uso pertinente, variado e fluido de operadores, evitando tanto o truncamento por falta de elos quanto a artificialidade hiperconectada que polui a leitura com conectivos a cada frase.",
            "b": "O candidato deve obrigatoriamente inserir pelo menos cinco conjunções adversativas no interior de cada parágrafo para comprovar domínio lexical.",
            "c": "A nota máxima na Competência IV é concedida automaticamente a todo texto que apresente o conectivo 'portanto' no início de todos os parágrafos.",
            "d": "A coesão textual no ENEM dispensa totalmente o uso de pronomes ou sinônimos, avaliando exclusivamente as preposições essenciais.",
            "e": "O uso de elipses é terminantemente proibido nas dissertações do ENEM por ser interpretado como esquecimento involuntário do candidato."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a dosagem coesiva adequada: o acúmulo desordenado e robótico de operadores ('Além disso', 'Além disso', 'Nesse sentido', 'Dessa forma') em sequência imediata gera saturação e pedantismo formal.\n- **Etapa 2:** Reconhecer o padrão de fluidez autoral: os textos nota mil combinam operadores explícitos em posições estratégicas (especialmente interparágrafos e interproposições chaves) com coesão lexical refinada (sinonímia, nominalização, elipse), resultando em leitura natural, clara e sem rupturas."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Considere o seguinte trecho extraído de uma petição técnica: 'A empresa notificou a fornecedora após o atraso nos envios das peças, e ela declarou estar ciente de suas responsabilidades contratuais.' Identifique o problema de coesão referencial presente na sentença e a forma adequada de saná-lo.",
        "alternativas": {
            "a": "O pronome 'ela' gera ambiguidade, pois pode referir-se à empresa ou à fornecedora; para desfazê-la, deve-se substituir 'ela' por 'a fornecedora' (ou 'esta').",
            "b": "A conjunção 'e' está incorreta e deveria ser substituída compulsoriamente por 'conquanto' para indicar simultaneidade temporal.",
            "c": "A locução 'após o atraso' atua como sujeito composto e anula a concordância de gênero do pronome 'suas'.",
            "d": "O verbo 'notificou' exige preposição 'em' e a ausência dessa preposição contamina a coesão de todo o período.",
            "e": "O texto não apresenta nenhuma falha de coesão, sendo o emprego do pronome 'ela' unívoco em qualquer contexto jurídico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diagnosticar a ambiguidade referencial: na oração anterior há dois substantivos femininos singulares que designam pessoas jurídicas ('A empresa' e 'a fornecedora'). O pronome pessoal 'ela' não permite identificar com segurança quem prestou a declaração.\n- **Etapa 2:** Aplicar a solução coesiva precisa: para garantir segurança técnica e clareza no registro formal, deve-se repetir o termo substantivo ('e a fornecedora declarou') ou utilizar o pronome demonstrativo anafórico seletivo ('e esta declarou...')."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na escrita de artigos acadêmicos e ensaios científicos, a nominalização desempenha um papel central na construção do tom impessoal e na condensação das ideias. Assinale a opção que demonstra essa transformação de forma eficaz.",
        "alternativas": {
            "a": "Em vez de 'Os pesquisadores analisaram as amostras de água e descobriram poluentes graves', escreve-se 'A análise das amostras de água revelou a presença de graves poluentes'.",
            "b": "Em vez de 'Os pesquisadores analisaram as amostras', escreve-se 'Os pesquisadores ficaram analisando e analisando as amostras sem parar'.",
            "c": "Em vez de 'A análise revelou a presença', escreve-se 'Nós achamos que a água do rio está muito suja e perigosa para as crianças'.",
            "d": "Em vez de transformar verbos em substantivos, a ciência recomenda o uso exclusivo de diálogos diretos entre os técnicos de laboratório.",
            "e": "A nominalização consiste em eliminar todos os substantivos da frase para valorizar os advérbios terminados em '-mente'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o processo morfológico da nominalização: o verbo 'analisaram' converte-se no substantivo 'análise', deslocando o foco da ação dos agentes particulares para o processo científico em si.\n- **Etapa 2:** Avaliar o ganho textual-discursivo: essa substituição compacta a informação, elimina a pessoalidade ('Os pesquisadores analisaram'), confere densidade conceitual e acelera a progressão temática do parágrafo acadêmico."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "No romance 'Memórias Póstumas de Brás Cubas', Machado de Assis inicia o capítulo IX com: 'Mas, ou muito me engano, ou acabo de escrever uma despropósito.' A respeito do uso do conectivo adversativo 'Mas' no início absoluto de capítulo ou parágrafo, assinale a interpretação correta.",
        "alternativas": {
            "a": "O conectivo atua como operador discursivo de transição que dialoga diretamente com as reflexões do capítulo anterior e com a consciência do leitor, conferindo tom conversacional e quebrando a solenidade linear.",
            "b": "Trata-se de um erro grosseiro de pontuação e sintaxe cometido pelo autor, decorrente da falta de revisão tipográfica da época.",
            "c": "O conectivo 'Mas' atua como conjunção subordinativa final com o propósito de apresentar a justificativa de sua morte.",
            "d": "O emprego inicial de conjunção coordenativa era obrigatório nas regras do romantismo ultrarromântico de primeira geração.",
            "e": "A palavra 'Mas' funciona como pronome indefinido neutro em função anafórica com a palavra 'despropósito'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o emprego do conectivo na macroestrutura narrativa: o 'Mas' no início de capítulo estabelece uma ponte coesiva metanarrativa que transcende a fronteira dos parágrafos, conectando o fluxo de pensamento do narrador defunto ao que foi enunciado no capítulo anterior.\n- **Etapa 2:** Compreender a genialidade do estilo machadiano: o recurso institui cumplicidade e ironia com o leitor (leitor incluso), simulando a informalidade de uma conversa viva e desconstruindo o formalismo rígido do romance tradicional do século XIX."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Na poesia concreta e na vanguarda poética dos anos 1950 (Haroldo de Campos, Décio Pignatari), observa-se com frequência a supressão radical de conectivos gramaticais tradicionais (conjunções, preposições). Sob a perspectiva da linguística textual, essa ausência é compensada por:",
        "alternativas": {
            "a": "mecanismos de coesão espacial, visual e sonora, nos quais a disposição tipográfica na página em branco e as ressonâncias fonéticas articulam as relações de sentido.",
            "b": "notas de rodapé exaustivas anexadas no final do livro explicando o significado gramatical de cada vocábulo isolado.",
            "c": "uma desordem absoluta que inviabiliza qualquer construção de coerência ou leitura estética por parte do público leitor.",
            "d": "áudios gravados pelos poetas para substituir integralmente a necessidade do texto impresso nas bienais de arte.",
            "e": "leis federais de incentivo à cultura que dispensam as obras experimentais de possuírem qualquer forma de coesão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a ruptura proposta pelo Concretismo: o movimento recusou a sintaxe discursiva linear tradicional (o verso linear com conectivos lógicos) em favor da estrutura verbo-voco-visual.\n- **Etapa 2:** Analisar a nova materialidade da coesão: na poesia concreta, os elos de sentido não dependem de conjunções escritas, mas da tensão espacial entre os vocábulos na página, das semelhanças gráficas, das aliterações e do jogo geométrico dos signos (coesão semiótica/multimodal)."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A distinção entre operadores de contraposição adversativa ('mas', 'porém') e de contraposição concessiva ('embora', 'conquanto') reside na orientação argumentativa final do enunciado. Assinale a frase em que o argumento mais forte prevalece na oração principal introduzida após a concessão.",
        "alternativas": {
            "a": "Embora o custo de implantação da usina solar seja elevado, os benefícios ecológicos e a economia de longo prazo justificam plenamente o investimento.",
            "b": "Os benefícios ecológicos da usina solar são excelentes, mas o custo de implantação é muito elevado para o município.",
            "c": "O custo de implantação da usina solar é muito elevado, portanto a prefeitura desistiu definitivamente do projeto.",
            "d": "A usina solar produzirá energia limpa à medida que os novos painéis fotovoltaicos forem instalados no parque.",
            "e": "Caso a usina solar receba subsídios estaduais, os cidadãos pagarão tarifas mais acessíveis nas contas de luz."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar a hierarquia do argumento na adversidade e na concessão: na oração com 'mas', o argumento mais forte e que vence a disputa é o introduzido pelo 'mas' (na opção 'b', prevalece o custo alto, inviabilizando o projeto).\n- **Etapa 2:** Analisar a concessão ('embora'): na estrutura concessiva ('a'), o argumento introduzido por 'embora' é enfraquecido (custo alto), prevalecendo a oração principal ('os benefícios justificam plenamente o investimento'), que orienta a conclusão positiva final."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Considere o período: 'A modernidade tardia caracteriza-se por transformações aceleradas onde os laços humanos tornam-se voláteis.' Para alinhar essa oração ao registro culto padrão eliminando a impropriedade coesiva de 'onde', a reescrita ideal é:",
        "alternativas": {
            "a": "'A modernidade tardia caracteriza-se por transformações aceleradas em que os laços humanos tornam-se voláteis.'",
            "b": "'A modernidade tardia caracteriza-se por transformações aceleradas aonde os laços humanos tornam-se voláteis.'",
            "c": "'A modernidade tardia caracteriza-se por transformações aceleradas cujo os laços humanos tornam-se voláteis.'",
            "d": "'A modernidade tardia caracteriza-se por transformações aceleradas de onde os laços humanos tornam-se voláteis.'",
            "e": "'A modernidade tardia caracteriza-se por transformações aceleradas para onde os laços humanos tornam-se voláteis.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o termo antecedente: o pronome relativo refere-se a 'transformações aceleradas', que é uma expressão abstrata e temporal/situacional, não um lugar geográfico ou físico palpável.\n- **Etapa 2:** Selecionar o conector anafórico apropriado: para situações abstratas ou temporais, a norma culta exige 'em que' ou 'nas quais' ('transformações aceleradas em que os laços tornam-se voláteis'). Formas como 'aonde' ou 'cujo os' constituem desvios graves."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "No ecossistema da cultura digital e dos ambientes virtuais imersivos (como metaversos e games de mundo aberto), a dêixis espacial adquire uma dimensão inédita. Assinale a afirmativa que analisa esse fenômeno linguístico.",
        "alternativas": {
            "a": "Os dêiticos espaciais ('aqui', 'ali', 'neste lugar') passam a referenciar coordenadas de um espaço digital simulado compartilhado pelos avatares, operando simultaneamente em dois planos de realidade.",
            "b": "A linguagem nos jogos eletrônicos aboliu completamente os pronomes e advérbios em favor de códigos binários ininteligíveis.",
            "c": "O usuário em ambiente virtual não consegue decodificar referências espaciais sem o uso obrigatório de bússolas físicas de metal.",
            "d": "A dêixis no mundo digital limita-se à menção das cidades reais onde estão instalados os servidores de dados das empresas.",
            "e": "Os jogos online utilizam exclusivamente a língua latina medieval para disciplinar as trocas verbais entre os jogadores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a ancoragem enunciativa da dêixis tradicional: a dêixis clássica ('eu', 'aqui', 'agora') ancora-se na corporeidade física real do falante em um espaço concreto.\n- **Etapa 2:** Analisar a dêixis virtualizada: no ambiente digital imersivo, quando o jogador diz 'venha até aqui', o 'aqui' não é o quarto onde ele está sentado, mas a localização do seu avatar dentro do mapa virtual, inaugurando uma fascinante dêixis simulada copresente."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "A anáfora resumitiva com operador metaenunciativo (expressões como 'esse quadro desolador', 'tal estado de coisas', 'esse panorama crítico') cumpre uma função nobre no ensaio argumentativo porque:",
        "alternativas": {
            "a": "permite ao enunciador comentar criticamente o próprio conjunto de dados que acabou de apresentar, transformando informação crua em premissa pronta para a argumentação.",
            "b": "oculta a incompetência do autor para fornecer detalhes empíricos sobre a extensão exata dos problemas abordados.",
            "c": "obriga o corretor da redação a conferir nota máxima na Competência 2 sem ler o restante dos parágrafos.",
            "d": "consiste em uma repetição tautológica que deveria ser substituída por adjetivos no grau superlativo absoluto sintético.",
            "e": "desvincula a redação do tema proposto na folha oficial de instrução de prova dos vestibulares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a operação metaenunciativa: expressões resumitivas rotuladoras não apenas apontam para trás no texto, mas realizam uma apreciação crítica de segundo nível sobre o discurso produzido.\n- **Etapa 2:** Avaliar a eficiência argumentativa: ao transformar um parágrafo descritivo em 'esse panorama crítico', o autor faz o texto avançar com agilidade e clareza, preparando o terreno analítico para a proposta interventiva subsequente."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Em 'Vidas Secas', de Graciliano Ramos, a prosa caracteriza-se pela secura de adjetivos e pela ausência de conexões oracionais exuberantes. No plano da coesão e progressão temática, o estilo elíptico de Graciliano:",
        "alternativas": {
            "a": "mimetiza sintaticamente a aridez da caatinga e a mudez das personagens desvalidas, em que os silêncios e elipses dizem tanto quanto as palavras pronunciadas.",
            "b": "revela o descuido do escritor com as regras de subordinação do período composto prescritas no século XIX.",
            "c": "impede que o romance seja compreendido por leitores que não conheçam profundamente a geografia do sertão alagoano.",
            "d": "consiste em uma transposição acrítica das regras de manuais de redação comercial da imprensa britânica.",
            "e": "elimina qualquer manifestação de coerência narrativa, tornando a obra uma sequência de verbetes soltos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a estética da linguagem em Graciliano Ramos: o escritor corta o excesso de advérbios, ornamentos e conectivos retóricos grandiloquentes, construindo frases curtas e substantivas.\n- **Etapa 2:** Estabelecer a correspondência entre forma sintática e conteúdo humano: a sintaxe despojada, econômica e elíptica espelha a própria aridez da paisagem sertaneja e a indigência comunicativa imposta pela exclusão social à família de Fabiano, aliando coesão substantiva e pungência poética."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Analise o seguinte parágrafo produzido por um vestibulando: 'Além disso, portanto, no entanto a evasão escolar cresce nas periferias urbanas.' Do ponto de vista da sintaxe de coesão, esse enunciado apresenta uma falha gravíssima classificada como:",
        "alternativas": {
            "a": "acumulação caótica de conectivos incompatíveis em sequência imediata, que gera colisão semântica e destrói a coerência lógica do raciocínio.",
            "b": "uso exemplar de recursos coesivos interparágrafos que atende integralmente à pontuação máxima da Competência IV.",
            "c": "figura de estilo lírica denominada zeugma polissindético com foco na emotividade do leitor.",
            "d": "adequação estrita às normas das dissertações acadêmicas chanceladas pelas melhores universidades públicas.",
            "e": "catáfora perfeita em que os três conectivos antecipam o sujeito composto na ordem direta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar os valores semânticos dos três conectivos acumulados: 'Além disso' (adição), 'portanto' (conclusão) e 'no entanto' (adversidade/oposição).\n- **Etapa 2:** Identificar a incoerência resultante: enfileirar conectivos com valores diametralmente opostos em uma mesma oração é um dos desvios mais graves em redações (tentativa artificial de 'mostrar conectivos'), gerando contradição lógica insuperável e perda severa de pontos."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Em relatórios de pesquisa sociológica, as orações adjetivas explicativas atuam frequentemente como poderosos recursos de ancoragem referencial. Assinale a alternativa que exemplifica essa propriedade sintática.",
        "alternativas": {
            "a": "As lideranças comunitárias, que desempenham papel fundamental na mediação de conflitos locais, foram ouvidas em profundidade.",
            "b": "As lideranças comunitárias que desempenham papel fundamental na mediação de conflitos locais compareceram à reunião matutina.",
            "c": "Lideranças comunitárias compareceram à reunião matutina e os policiais conversaram com todos os presentes no anfiteatro.",
            "d": "Houve muitas reuniões comunitárias nas últimas semanas mas nenhum acordo pacífico foi formalizado entre os vizinhos.",
            "e": "Caso as lideranças comunitárias apresentem novas reivindicações, o prefeito avaliará os pedidos com cautela."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a oração entre vírgulas ('que desempenham papel fundamental...'): trata-se de uma oração subordinada adjetiva explicativa.\n- **Etapa 2:** Compreender a ancoragem referencial: a oração explicativa funciona como um aposto oracional que agrega atributos elucidativos a todo o conjunto de 'lideranças comunitárias', enriquecendo a referência sem truncar a progressão temática da oração principal ('foram ouvidas em profundidade')."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "No gênero debate regrado, um debatedor deseja contra-argumentar com polidez e firmeza sem interromper a coesão discursiva. Assinale a intervenção que melhor materializa os operadores de polidez e contraposição no debate formal.",
        "alternativas": {
            "a": "'Reconheço a relevância dos dados trazidos pelo meu nobre colega; todavia, os desdobramentos práticos da sua proposta geram riscos orçamentários evidentes.'",
            "b": "'O que o senhor acabou de falar é um absurdo desprovido de lógica que comprova o seu despreparo completo para estar nesta mesa.'",
            "c": "'Eu quero falar agora e ninguém tem o direito de me interromper porque a minha opinião é superior à de todos os presentes.'",
            "d": "'De acordo com as regras deste debate, eu me recuso a responder a qualquer pergunta que trate de temas controversos da atualidade.'",
            "e": "'Portanto, concluo que não há mais nada a discutir e que a minha proposta deve ser aprovada por aclamação imediata.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o princípio da civilidade retórica em debates formais: o confronto de teses exige respeito ao oponente (ethos do orador ético).\n- **Etapa 2:** Validar a estrutura dos operadores: a oração inicia reconhecendo a legitimidade do interlocutor ('Reconheço a relevância...'), para em seguida introduzir a divergência técnica com o operador adversativo culto 'todavia', preservando a coesão dialógica e o alto nível do debate."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "O conceito de 'intertextualidade coesiva' verifica-se quando a ligação e o sentido de um enunciado dependem de uma alusão implícita a outro texto da memória cultural da sociedade. Assinale a frase que exemplifica esse tipo de elo referencial.",
        "alternativas": {
            "a": "O plano do candidato parecia perfeito no papel, mas encontrou uma pedra no meio do caminho que inviabilizou sua continuidade.",
            "b": "O candidato elaborou um plano detalhado de governo que contemplava investimentos prioritários na rede de transporte público.",
            "c": "A comissão eleitoral publicou o calendário oficial de votação no diário eletrônico do município no início do mês.",
            "d": "Os eleitores compareceram às seções eleitorais nas primeiras horas do domingo para registrar seus votos nas urnas.",
            "e": "Nenhum dos candidatos apresentou propostas concretas para resolver os problemas de saneamento básico da comunidade."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Localizar a expressão culturalmente marcada: a frase 'encontrou uma pedra no meio do caminho' recupera o célebre poema 'No Meio do Caminho' de Carlos Drummond de Andrade.\n- **Etapa 2:** Analisar o elo coesivo: a expressão não descreve um mineral geológico real, mas utiliza a alusão literária cristalizada na memória cultural coletiva como metáfora de obstáculo ou impasse insuperável, operando coesão intertextual sofisticada."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Considere o aviso frequentemente encontrado em edifícios públicos: 'Antes de entrar no elevador, verifique se o mesmo se encontra neste andar.' A reescrita que atende à norma culta padrão eliminando a impropriedade de 'o mesmo' sem gerar ambiguidade é:",
        "alternativas": {
            "a": "'Antes de entrar no elevador, verifique se ele se encontra neste andar.'",
            "b": "'Antes de entrar no elevador, verifique se o mesmo está parado no andar indicado.'",
            "c": "'Antes de entrar no elevador, verifique se a mesma cabine já desceu até o subsolo.'",
            "d": "'Antes de entrar no elevador, verifique se o tal aparelho mecânico já abriu as portas.'",
            "e": "'Antes de entrar no elevador, verifique onde ele se encontra estacionado no fosso.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o vício linguístico: o uso de 'o mesmo' como pronome pessoal anafórico é inadequado e condenado por todos os manuais de redação formal e bancas examinadoras.\n- **Etapa 2:** Aplicar a substituição canônica: o pronome pessoal reto 'ele' desempenha perfeitamente a função anafórica de sujeito da oração subordinada ('se ele se encontra neste andar'), conferindo naturalidade, elegância e total correção gramatical."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Em ensaios de teoria crítica, a progressão textual opera frequentemente por meio de macroproposições articuladas a microproposições subordinadas. Esse modelo de arquitetura frasal assegura que:",
        "alternativas": {
            "a": "cada argumento específico (microproposição) contribua diretamente para a consolidação da tese central ampla (macroproposição), mantendo a unidade temática do ensaio.",
            "b": "o ensaísta possa alternar opiniões contraditórias a cada parágrafo sem precisar fundamentar nenhuma de suas escolhas.",
            "c": "o leitor não precise ler os parágrafos intermediários, bastando consultar as palavras isoladas no início de cada linha.",
            "d": "o texto seja classificado compulsoriamente como soneto lírico pelas normas internacionais de catalogação.",
            "e": "todas as orações contenham exatamente o mesmo número de letras e sílabas para garantir simetria matemática."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender os níveis de estruturação textual (van Dijk): a macroproposição constitui a espinha dorsal de sentido global (a tese e suas premissas mestras), enquanto as microproposições são as sentenças locais de suporte.\n- **Etapa 2:** Avaliar a coesão global: a consistência da progressão temática depende de que todas as microproposições sirvam de lastro conceitual para as macroproposições, evitando dispersões digressivas e garantindo coerência sólida."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Em discursos diplomáticos e solenes proferidos perante chefes de Estado, a dêixis social e o sistema pronominal cumprem papéis protocolares de alta sensibilidade política. Essa complexidade manifesta-se em:",
        "alternativas": {
            "a": "selecionar pronomes de tratamento e fórmulas de deferência rigorosamente compatíveis com a hierarquia das autoridades presentes, modulando a distância social e o respeito mútuo.",
            "b": "utilizar gírias e apelidos afetivos íntimos para criar um ambiente informal de descontração na tribuna da ONU.",
            "c": "recusar qualquer forma de cumprimento cerimonioso para demonstrar soberania e arrogância diplomática.",
            "d": "eliminar os pronomes de terceira pessoa para evitar que os tradutores simultâneos precisem interpretar a mensagem.",
            "e": "redigir os discursos em dialetos regionais isolados para impedir a compreensão dos embaixadores estrangeiros."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir a dêixis social: mecanismos linguísticos que sinalizam e codificam a identidade social, o status, o respeito, a hierarquia e o distanciamento formal entre os interlocutores no ato comunicativo.\n- **Etapa 2:** Analisar a esfera diplomática: o uso meticuloso de pronomes como 'Vossa Excelência', 'Vossa Majestade' e fórmulas protocolares de polidez não é mero capricho beletrista, mas a linguagem que consagra a civilidade, a paz e o equilíbrio político entre as nações soberanas."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "Em textos irônicos e paródias jornalísticas, o autor constrói propositalmente uma tensão entre a coesão gramatical superficial e a coerência pragmática profunda. O leitor compreende a ironia quando:",
        "alternativas": {
            "a": "percebe a incompatibilidade entre o sentido literal expresso pelos conectivos e a realidade dos fatos extratextuais compartilhados, captando a intenção crítica subentendida.",
            "b": "interpreta a frase como um erro gramatical que deveria ter sido denunciado aos órgãos de proteção ao consumidor.",
            "c": "acredita piamente que o autor está declarando a mais pura verdade literal sem nenhum segundo sentido.",
            "d": "procura o significado de cada palavra no dicionário e descarta todas as referências ao contexto histórico.",
            "e": "abandona a leitura por julgar que textos cômicos são desprovidos de qualquer relevância intelectual."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o mecanismo pragmático da ironia (Grice): a ironia opera pela quebra calculada da máxima de qualidade (o enunciador diz literalmente o oposto daquilo que pretende dar a entender).\n- **Etapa 2:** Avaliar a decodificação da coerência pragmática: o leitor culto, amparado pela coesão de superfície e pelo seu conhecimento de mundo compartilhado, percebe o choque entre a afirmativa absurda e a realidade, decifrando a sátira e a crítica política do enunciado."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coesao-referencial-sequencial-operadores",
        "enunciado": "No contexto da inteligência artificial generativa aplicada à escrita, os grandes modelos de linguagem (LLMs) produzem textos com alto índice de coesão sequencial e gramatical imediata. Contudo, pesquisadores apontam que esses sistemas ainda podem incorrer no chamado 'alucinação' ou perda de coerência global em textos longos. Essa vulnerabilidade decorre fundamentalmente de:",
        "alternativas": {
            "a": "os modelos operarem por cálculos probabilísticos locais de predição de palavras sem possuírem uma representação mental consciente e ancorada no mundo empírico real.",
            "b": "as máquinas serem programadas expressamente para violar as regras de concordância verbal da língua portuguesa.",
            "c": "a memória dos computadores ser incapaz de armazenar mais de vinte caracteres alfanuméricos simultaneamente.",
            "d": "os usuários humanos inserirem intencionalmente comandos poéticos para sabotar os servidores das empresas de tecnologia.",
            "e": "a gramática normativa da língua portuguesa ser incompatível com qualquer forma de algoritmo computacional moderno."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica interna das IAs generativas: os modelos LLM prevêem sequências de tokens com base em pesos probabilísticos estatísticos calculados sobre gigantescas bases de dados textuais pregressas, dominando perfeitamente a coesão de superfície imediata.\n- **Etapa 2:** Analisar a diferença em relação à cognição humana: como a IA não possui consciência de si, experiência de vida ou compreensão conceitual do mundo fático, ela pode encadear frases perfeitamente coesas no plano gramatical, mas vazias de verdade empírica ou contraditórias no plano macrotextual, reafirmando o papel indispensável da curadoria crítica humana."
    }
]

# Matriz determinística de gabarito para balanceamento exato (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def rebalancear_gabarito(questoes_lista):
    questoes_rebalanceadas = []
    
    for i, q in enumerate(questoes_lista):
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"].lower()
        if orig == alvo:
            questoes_rebalanceadas.append(q)
            continue
        
        # Troca os textos das alternativas
        novas_alts = q["alternativas"].copy()
        novas_alts[orig], novas_alts[alvo] = novas_alts[alvo], novas_alts[orig]
        
        novo_q = q.copy()
        novo_q["gabarito"] = alvo
        novo_q["alternativas"] = novas_alts
        questoes_rebalanceadas.append(novo_q)
        
    return questoes_rebalanceadas

def validar_e_gerar():
    # 1. Rebalancear
    questoes_finais = rebalancear_gabarito(questoes)

    # 2. Conferir Gabarito
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for q in questoes_finais:
        contagem[q["gabarito"]] += 1
    print(f"Distribuição de Gabarito Cap 22: {contagem}")
    for k, v in contagem.items():
        if v != 12:
            raise ValueError(f"Letra {k} tem {v} questões, esperado exatamente 12!")

    letras = [q["gabarito"] for q in questoes_finais]
    for i in range(len(letras) - 3):
        if letras[i] == letras[i+1] == letras[i+2] == letras[i+3]:
            raise ValueError(f"Gabarito repetido 4 vezes seguidas na posição {i+1} ({letras[i]})")

    # 3. Construir Markdown
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "Coesão Textual e Progressão Temática: Mecanismos Referenciais, Sequenciais e a Competência IV do ENEM"')
    linhas.append('ebook_fonte: "em-lp-c22-obj1-coesao-referencial-sequencial-operadores.md"')
    linhas.append('habilidades: "EM13LP02, EM13LP05"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Coesão Textual e Progressão Temática\n")

    for i, q in enumerate(questoes_finais, 1):
        if i == 1:
            linhas.append("## Nível Básico (Questões 1-20)\n")
        elif i == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)\n")
        elif i == 41:
            linhas.append("## Nível Difícil (Questões 41-60)\n")

        num_str = f"{i:02d}"
        linhas.append(f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        linhas.append(f"**Questão {i}**")
        linhas.append(q["enunciado"] + "\n")

        for alt in ["a", "b", "c", "d", "e"]:
            linhas.append(f"{alt}) {q['alternativas'][alt]}")
        linhas.append("")

        linhas.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            linhas.append(f"**Resolução Detalhada:**\n{q['resolucao']}\n")
        else:
            linhas.append(f"**Resolução:** {q['resolucao']}\n")

    linhas.append("## Referências\n")
    linhas.append("- ANTUNES, Irandé. *Lutar com Palavras: Coesão e Coerência*. São Paulo: Parábola Editorial, 2005.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- HALLIDAY, M. A. K.; HASAN, Ruqaiya. *Cohesion in English*. London: Longman, 1976.")
    linhas.append("- KOCH, Ingedore Grunfeld Villaça. *A Coesão Textual*. 22. ed. São Paulo: Contexto, 2014.")
    linhas.append("- MARCUSCHI, Luiz Antônio. *Produção Textual, Análise de Gêneros e Compreensão*. São Paulo: Parábola Editorial, 2008.")

    conteudo = "\n".join(linhas)

    # 4. Validar Blacklist
    padroes_pedantes = [
        r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bhegemônic\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bintrínsec\w*\b',
        r'\bdicotomi\w*\b', r'\bprescind\w*\b', r'\binexor[aá]vel\w*\b', r'\bsubjacente\w*\b',
        r'\befêmer\w*\b', r'\bcorrobor\w*\b', r'\bhermen[eê]utic\w*\b', r'\bperpassa\w*\b',
        r'\bfulcral\b', r'\bestribad\w*\b', r'\bamiúde\b', r'\bcondão\b', r'\bexordial\b',
        r'\bcediço\b', r'\baxiol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b'
    ]

    for padrao in padroes_pedantes:
        ocorrencias = re.findall(padrao, conteudo, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")

    # 5. Validar Proibição de Cifrão R$
    if re.search(r'R\$\s*\d+', conteudo):
        raise ValueError("Violação de Moeda detectada: Proibido usar R$!")

    # 6. Salvar em Arquivo Temporário
    temp_file = "temp_draft_lp_em_c22.md"
    dest_file = "content/medio/volume-unico/lingua-portuguesa/cap-22-coesao-progressao-tematica/ebooks/em-lp-c22-obj1-coesao-referencial-sequencial-operadores-exercicios.md"

    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(conteudo)

    print(f"[OK] Rascunho salvo temporariamente em: {temp_file}")

    # 7. Executar Validador Mandatório
    cmd = ["python", "validador_educamob.py", temp_file, dest_file]
    print(f"Executando validador: {' '.join(cmd)}")
    resultado = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")

    print(resultado.stdout)
    if resultado.stderr:
        print("STDERR:", resultado.stderr)

    if resultado.returncode != 0:
        raise RuntimeError(f"O validador falhou com código {resultado.returncode}")

    print(f"🏆 SUCESSO: Capítulo 22 validado e salvo com sucesso em {dest_file}!")

if __name__ == "__main__":
    validar_e_gerar()
