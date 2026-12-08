# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 23: Teoria da Argumentação e Lógica Discursiva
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
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A arquitetura de um texto dissertativo apoia-se em dois conceitos primordiais: tese e argumento. Assinale a alternativa que define com exatidão o que é uma tese.",
        "alternativas": {
            "a": "O ponto de vista central e a posição crítica que o autor assume e se propõe a defender ao longo do texto.",
            "b": "O dado estatístico bruto publicado por um instituto de pesquisa governamental em tabela impressa.",
            "c": "O resumo biográfico do escritor apresentado nas páginas iniciais de um manual de literatura.",
            "d": "A citação textual de um filósofo grego transcrita rigorosamente entre aspas na folha de rosto.",
            "e": "A lista de livros recomendados pela biblioteca escolar para a preparação dos vestibulares."
        },
        "gabarito": "a",
        "resolucao": "A tese é o núcleo do texto opinativo: trata-se da ideia mestra, da tomada de posição ou do julgamento que o autor submete ao leitor e que será sustentado por meio de argumentos articulados."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A distinção entre fato e opinião é um dos pilares do pensamento crítico e da leitura lúcida da realidade. Assinale a frase que expressa estritamente uma opinião (julgamento de valor subjetivo).",
        "alternativas": {
            "a": "A leitura diária de obras literárias clássicas é a experiência mais prazerosa e formidável da juventude.",
            "b": "O Brasil conquistou cinco títulos mundiais de futebol masculino no século vigésimo.",
            "c": "A água ferve a cem graus Celsius ao nível do mar sob pressão de uma atmosfera normal.",
            "d": "A Constituição Federal brasileira em vigor foi promulgada em cinco de outubro de 1988.",
            "e": "O censo demográfico de 2022 revelou que a população brasileira ultrapassou duzentos milhões de pessoas."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', adjetivos como 'mais prazerosa' e 'formidável' expressam apreciação pessoal e afetiva, constituindo juízo de valor subjetivo (opinião). As demais frases contêm dados empíricos e históricos objetivos (fatos)."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O argumento de autoridade fundamenta a tese na voz de um especialista renomado ou instituição consagrada. Assinale a frase que exemplifica essa estratégia argumentativa.",
        "alternativas": {
            "a": "Segundo a Organização Mundial da Saúde, a prática regular de exercícios físicos previne doenças crônicas e eleva o bem-estar.",
            "b": "Eu considero que correr no parque pelas manhãs de sábado é um hábito muito saudável para todas as idades.",
            "c": "O parque da cidade possui uma pista de corrida de dois quilômetros cercada por árvores centenárias.",
            "d": "Muitos jovens compram tênis esportivos caros para exibirem marcas famosas nas redes sociais.",
            "e": "A corrida de rua reuniu quinhentos competidores no último domingo ensolarado de primavera."
        },
        "gabarito": "a",
        "resolucao": "A frase 'a' apoia sua sustentação no prestígio e autoridade científica internacionalmente reconhecida da OMS (Organização Mundial da Saúde), conferindo peso técnico à afirmação."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O argumento por comprovação apoia-se em dados empíricos, números e pesquisas científicas comprovadas. Assinale o fragmento que aplica esse tipo de argumento.",
        "alternativas": {
            "a": "De acordo com dados do Censo Escolar, mais de 80% das matrículas da educação básica brasileira concentram-se na rede pública.",
            "b": "A educação pública é o coração do desenvolvimento de qualquer nação que pretenda ser soberana e livre.",
            "c": "O professor entrou na sala de aula pontualmente às sete horas da manhã para iniciar a aula de história.",
            "d": "Os livros didáticos devem ser ilustrados com desenhos coloridos para prender a atenção das crianças pequenas.",
            "e": "Acreditamos com fervor que as escolas do futuro serão ambientes de acolhimento e alegria espiritual."
        },
        "gabarito": "a",
        "resolucao": "A apresentação da porcentagem oficial de '80% das matrículas' lastreada no Censo Escolar constitui um argumento por comprovação empírica, oferecendo evidência objetiva e verificável."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O argumento por causa e consequência evidencia as relações causais entre fenômenos sociais. Assinale a alternativa em que essa correlação é estabelecida de forma nítida.",
        "alternativas": {
            "a": "O descarte irresponsável de resíduos plásticos nos rios provoca o entupimento de bueiros e intensifica as enchentes urbanas.",
            "b": "Os caminhões de coleta de lixo passam pelas ruas do bairro três vezes por semana durante o período noturno.",
            "c": "A prefeitura instalou novas lixeiras coloridas na praça central para incentivar a separação dos materiais.",
            "d": "O plástico é um derivado do petróleo amplamente utilizado na fabricação de embalagens descartáveis.",
            "e": "Muitas pessoas preferem utilizar sacolas de pano reutilizáveis quando fazem compras nos supermercados."
        },
        "gabarito": "a",
        "resolucao": "A sentença 'a' estrutura perfeitamente o encadeamento causal: a causa ('descarte irresponsável de resíduos plásticos') gera como consequência direta 'o entupimento de bueiros' e 'enchentes urbanas'."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O argumento por exemplificação ilustra uma tese abstrata por meio de um fato concreto de conhecimento público. Assinale o enunciado que emprega a exemplificação.",
        "alternativas": {
            "a": "O avanço da ciência pode transformar a agricultura, como demonstra a tecnologia de sementes desenvolvida pela Embrapa no cerrado.",
            "b": "A agricultura é uma atividade produtiva que surgiu há milhares de anos durante a revolução neolítica humana.",
            "c": "Os grãos de soja e milho são transportados por ferrovias e rodovias até os portos marítimos de exportação.",
            "d": "Todos os produtores rurais devem pagar impostos justos sobre a circulação de mercadorias no território nacional.",
            "e": "O sol e a chuva são fatores ambientais indispensáveis para que as lavouras floresçam com vigor nas fazendas."
        },
        "gabarito": "a",
        "resolucao": "O caso real da Embrapa no cerrado funciona como exemplo concreto e emblemático que materializa e valida a tese geral de que 'a ciência pode transformar a agricultura'."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O argumento por analogia estabelece um paralelo de semelhança entre duas realidades distintas para elucidar um ponto. Assinale a frase que se apoia na analogia.",
        "alternativas": {
            "a": "Assim como o corpo humano precisa de alimentos nutritivos para ter saúde, a mente do jovem necessita de boas leituras para desenvolver senso crítico.",
            "b": "O corpo humano é composto por água, proteínas, minerais e gorduras distribuídos em diferentes órgãos e tecidos.",
            "c": "Os estudantes do ensino médio devem comparecer às aulas de educação física usando roupas e calçados adequados.",
            "d": "A leitura de notícias nos jornais matutinos ajuda os cidadãos a se manterem informados sobre os rumos do país.",
            "e": "Nenhum atleta de alto rendimento pode abrir mão de uma dieta balanceada prescrita por médicos especialistas."
        },
        "gabarito": "a",
        "resolucao": "A oração 'a' cria uma ponte de correspondência analógica ('assim como o corpo precisa de alimento... a mente precisa de leitura'), tornando a tese mais atraente, didática e convincente."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O argumento baseado no consenso apela para princípios éticos universais consolidados na sociedade civilizada. Assinale a afirmação fundamentada no consenso ético.",
        "alternativas": {
            "a": "Toda criança tem direito inalienável à vida, à segurança, à dignidade e ao acesso irrestrito à escola pública.",
            "b": "O governo municipal comprou quinhentas mesas de madeira tratada para mobiliar as escolas da zona rural.",
            "c": "As aulas de reforço pedagógico acontecerão duas vezes por semana nas dependências do colégio modelo.",
            "d": "O calendário letivo anual prevê duzentos dias de efetivo trabalho escolar com os estudantes em sala.",
            "e": "Muitas famílias optam por matricular seus filhos em escolas próximas à sua residência para economizar tempo."
        },
        "gabarito": "a",
        "resolucao": "A defesa dos direitos fundamentais da criança apoia-se em um consenso moral, ético e jurídico universal (presente na Constituição e no ECA), dispensando demonstrações empíricas para ser aceito como válido."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Na teoria da argumentação de Chaïm Perelman, o conceito de auditório desempenha um papel determinante. Esse conceito designa:",
        "alternativas": {
            "a": "o conjunto daqueles que o orador quer influenciar mediante a sua argumentação verbal ou escrita.",
            "b": "a sala de conferências com isolamento acústico e poltronas estofadas onde ocorrem os simpósios.",
            "c": "o grupo exclusivo de juízes togados que preside as audiências nos tribunais de justiça estaduais.",
            "d": "a equipe técnica de sonoplastia encarregada de regular os microfones dos palestrantes convidados.",
            "e": "o comitê de diplomatas que redige os tratados internacionais em conferências de paz bilaterais."
        },
        "gabarito": "a",
        "resolucao": "Na Nova Retórica de Perelman, o auditório é a instância receptora da mensagem: a argumentação sempre se molda ao auditório que se deseja persuadir, adaptando a linguagem, premissas e estratégias ao interlocutor."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Na retórica clássica formulada por Aristóteles, o convencimento e a persuasão articulam três pilares: ethos, pathos e logos. O conceito de logos corresponde a:",
        "alternativas": {
            "a": "a argumentação lógica, racional e sustentada em provas, premissas e razões demonstráveis.",
            "b": "a credibilidade moral e a autoridade pessoal inspiradas pela conduta do orador.",
            "c": "a comoção emocional e os sentimentos de piedade despertados no coração dos ouvintes.",
            "d": "a vestimenta sóbria e a postura física adotadas pelo palestrante no púlpito da assembleia.",
            "e": "o timbre vocal grave e a afinação musical do declamador de poemas líricos clássicos."
        },
        "gabarito": "a",
        "resolucao": "Logos refere-se à esfera da lógica e da razão discursiva (as ideias, evidências e conexões válidas do texto). Ethos diz respeito à imagem moral do orador e Pathos refere-se à mobilização dos sentimentos do auditório."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Uma falácia lógica é um elemento argumentativo defeituoso que compromete a validade do raciocínio. Define-se uma falácia como:",
        "alternativas": {
            "a": "um argumento capcioso ou inconsistente que parece verdadeiro e convincente, mas encerra um erro lógico.",
            "b": "um erro de ortografia ou desvio de concordância verbal cometido em redações escolares formais.",
            "c": "uma citação filosófica legítima que não foi acompanhada do ano de nascimento do pensador grego.",
            "d": "um texto que ultrapassa o limite máximo de trinta linhas na folha oficial de resposta do exame.",
            "e": "um desenho esquemático incluído pelo candidato no espaço reservado ao título da redação."
        },
        "gabarito": "a",
        "resolucao": "Falácia é um argumento falho, enganoso ou desonesto: possui aparência externa de lógica convincente, mas abriga premissas incorretas, saltos indevidos ou artifícios enganosos na sua formulação."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia da generalização apressada consiste em extrair uma regra geral universal a partir de uma amostra mínima ou caso isolado. Assinale a frase que exemplifica essa falácia.",
        "alternativas": {
            "a": "Conheci dois jovens que não gostam de ler romances; portanto, toda a juventude moderna odeia a literatura.",
            "b": "As pesquisas do Instituto Nacional de Estudos Pedagógicos indicam variações no desempenho escolar dos alunos.",
            "c": "A leitura constante desenvolve o vocabulário e aprimora as habilidades de redação em qualquer idade.",
            "d": "O aumento dos índices de alfabetização depende de investimentos contínuos na formação de professores.",
            "e": "Nem todos os estudantes que participam de olimpíadas científicas conquistam medalhas de ouro no torneio."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', o enunciador comete generalização apressada clássica: usa a experiência anedótica com apenas duas pessoas para tirar uma conclusão universal e injusta sobre 'toda a juventude moderna'."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia da falsa polarização (ou falso dilema) reduz artificialmente uma questão complexa a apenas duas alternativas excludentes. Assinale a oração que comete essa falácia.",
        "alternativas": {
            "a": "Ou você concorda plenamente com a minha proposta de projeto, ou você é inimigo do progresso da nossa escola.",
            "b": "Podemos avaliar a viabilidade financeira do projeto antes de decidirmos sobre a sua execução na assembleia.",
            "c": "Existem múltiplas soluções possíveis para melhorar a convivência pacífica entre os estudantes no intervalo.",
            "d": "O diálogo com a coordenação pedagógica é uma excelente oportunidade para debatermos ajustes no horário escolar.",
            "e": "Algumas medidas administrativas trouxeram benefícios imediatos, enquanto outras demandam mais tempo de maturação."
        },
        "gabarito": "a",
        "resolucao": "A oração 'a' cria uma falsa polarização: elimina todas as posições intermediárias, ponderações ou alternativas legítimas, forçando uma escolha agressiva de 'ou apoia tudo, ou é inimigo'."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia da falsa causa (post hoc ergo propter hoc) supõe erradamente que um evento anterior é necessariamente a causa do evento que se seguiu. Assinale o exemplo dessa falácia.",
        "alternativas": {
            "a": "Cortei o cabelo ontem e hoje amanheceu chovendo; logo, meu corte de cabelo fez o clima mudar.",
            "b": "A formação de nuvens densas e a queda da pressão atmosférica indicam a aproximação de uma frente fria.",
            "c": "O desmatamento das margens dos rios aumenta o assoreamento das águas durante o período das chuvas de verão.",
            "d": "O estudo disciplinado e o treino constante contribuem para a conquista de boas colocações em vestibulares.",
            "e": "O aumento das taxas de juros tende a desacelerar a tomada de empréstimos financeiros pelas famílias."
        },
        "gabarito": "a",
        "resolucao": "Na frase 'a', confunde-se mera sucessão cronológica com relação causal real: cortar o cabelo e chover no dia seguinte foram eventos coincidentes no tempo, sem nenhum elo de causa e efeito."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O contra-argumento é uma ferramenta poderosa na construção de um texto dissertativo maduro. Sua principal finalidade é:",
        "alternativas": {
            "a": "antecipar um ponto de vista divergente para em seguida refutá-lo, fortalecendo a solidez da própria tese defendida.",
            "b": "demonstrar que o autor não possui opinião formada e que qualquer ponto de vista é igualmente indiferente.",
            "c": "insultar os adversários de forma mordaz para impedir que eles se manifestem nos fóruns públicos de debate.",
            "d": "ocupar as linhas finais da folha de redação quando o candidato fica sem ideias sobre a conclusão do tema.",
            "e": "copiar trechos literais da coletânea de textos motivadores da prova sem utilizar aspas ou créditos."
        },
        "gabarito": "a",
        "resolucao": "O contra-argumento mostra amplitude de visão: o autor traz para o texto a objeção previsível e a desconstrói com novas evidências, tornando sua tese muito mais forte e resistente a críticas."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A refutação consiste na operação argumentativa que visa a desqualificar a validade de uma alegação contrária. Assinale a frase que traz uma refutação explícita.",
        "alternativas": {
            "a": "Afirmam que a tecnologia isola os indivíduos; contudo, pesquisas comprovam que ela conecta pessoas distantes e democratiza saberes.",
            "b": "A tecnologia digital expandiu-se rapidamente pelas escolas brasileiras nos últimos cinco anos letivos.",
            "c": "Os computadores e telefones celulares são ferramentas utilizadas diariamente por milhões de estudantes no país.",
            "d": "Muitas salas de aula dispõem de projetores multimídia e telas inteligentes conectadas à rede mundial de computadores.",
            "e": "A informática é uma disciplina curricular ofertada em diversas instituições de ensino técnico profissionalizante."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', o autor expõe a alegação alheia ('Afirmam que...') e a refuta diretamente com contraprovas ('contudo, pesquisas comprovam que ela conecta e democratiza'), desarmando a tese adversária."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Na redação do ENEM, a Competência 2 exige a mobilização de repertório sociocultural produtivo. Define-se repertório legítimo e produtivo como:",
        "alternativas": {
            "a": "conhecimentos de áreas consolidadas (filosofia, história, literatura, sociologia) que se articulam organicamente à tese debatida.",
            "b": "lembranças íntimas da infância contadas com riquezas de detalhes sobre o bairro onde o candidato cresceu.",
            "c": "citações inventadas pelo candidato atribuídas a nomes estrangeiros fictícios para impressionar a banca.",
            "d": "repetição exaustiva das palavras do tema ao longo de todas as frases dos parágrafos de desenvolvimento.",
            "e": "enumeração pura e simples de títulos de filmes sem estabelecer nenhuma relação com o problema em foco."
        },
        "gabarito": "a",
        "resolucao": "O repertório sociocultural é produtivo quando provém de áreas legítimas do saber (ciência, arte, história, filosofia) e é efetivamente utilizado para dar autoridade e fundamentar a discussão do tema."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A coerência lógica de um argumento depende de suas premissas levarem sem contradição à sua conclusão. Assinale a alternativa que apresenta um encadeamento lógico perfeito.",
        "alternativas": {
            "a": "Todos os seres humanos necessitam de água potável para sobreviver; os ribeirinhos são seres humanos; logo, eles precisam de água limpa.",
            "b": "Muitos pássaros voam nos céus; os aviões também voam nos céus; portanto, todos os pássaros possuem motores a jato.",
            "c": "O sol brilha durante os dias de verão; hoje choveu na capital; por conseguinte, o planeta Terra parou de girar.",
            "d": "Alguns livros de história têm capa azul; comprei um caderno com capa azul; logo, comprei um livro de história antiga.",
            "e": "As árvores perdem folhas no outono; o inverno é frio no sul; portanto, as cidades não precisam de iluminação pública."
        },
        "gabarito": "a",
        "resolucao": "A opção 'a' apresenta um silogismo clássico irretocável: da premissa maior e menor extrai-se dedutivamente uma conclusão necessária e verdadeira, sem falhas lógicas."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A teoria da argumentação faz distinção entre convencer e persuadir. Assinale a alternativa que define com exatidão a operação de persuasão.",
        "alternativas": {
            "a": "Levar o interlocutor não apenas a concordar com uma ideia, mas a agir concretamente em conformidade com ela na vida prática.",
            "b": "Demonstrar uma fórmula matemática puramente abstrata sem exigir nenhuma ação por parte dos estudantes.",
            "c": "Impor uma determinação por meio da força física e da violência contra os adversários políticos na rua.",
            "d": "Enganar o leitor por meio de dados estatísticos falsificados publicados em jornais anônimos.",
            "e": "Copiar textos alheios sem dar o devido crédito aos autores originais das pesquisas universitárias."
        },
        "gabarito": "a",
        "resolucao": "Enquanto convencer atua sobre a razão (levar a mente a concordar intelectualmente: 'ele está certo'), persuadir envolve a vontade e as emoções, impelindo o sujeito à ação prática (como votar, doar, comprar ou engajar-se)."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Na redação formal e na vida democrática, a argumentação cidadã subordina-se a um imperativo inegociável. Esse imperativo consiste em:",
        "alternativas": {
            "a": "respeitar incondicionalmente os direitos humanos e a dignidade de todas as pessoas, repudiando discursos de ódio e opressão.",
            "b": "utilizar termos ofensivos para desestabilizar emocionalmente os debatedores que pensam de maneira divergente.",
            "c": "defender que apenas pessoas de determinada classe social tenham o direito de se manifestar em plenário.",
            "d": "ignorar a legislação vigente para impor pontos de vista particulares pela coação e constrangimento social.",
            "e": "eliminar da história os relatos de minorias para valorizar exclusivamente as narrativas dos grupos dominantes."
        },
        "gabarito": "a",
        "resolucao": "A ética argumentativa exige o respeito estrito aos direitos humanos. Qualquer proposta que incite violência, tortura, discriminação ou desrespeito à dignidade da pessoa é inaceitável e zera a Competência 5 no ENEM."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "No influente modelo analítico formulado pelo filósofo Stephen Toulmin, a estrutura básica de um argumento desdobra-se em três elementos primários. Assinale a tríade correspondente.",
        "alternativas": {
            "a": "Dado (fato factual), Conclusão/Tese (afirmação a defender) e Garantia (princípio que autoriza a ponte lógica entre o dado e a tese).",
            "b": "Introdução lírica, desenvolvimento dramático em versos e epílogo cômico com moral da história.",
            "c": "Sujeito oracional simples, predicado verbo-nominal composto e adjunto adverbial de tempo.",
            "d": "Acento grave de crase, vírgula vicária e ponto e vírgula separando termos de mesma função sintática.",
            "e": "Título sensacionalista, lead em formato de lista e hiperlink patrocinado direcionando para compras."
        },
        "gabarito": "a",
        "resolucao": "O modelo de Toulmin revolucionou a lógica informal estabelecendo a tríade essencial: Dado (Data - o fato de partida), Conclusão/Alegação (Claim - a tese defendida) e Garantia (Warrant - a regra/lei/princípio que legitima passar do dado à conclusão)."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "No modelo expandido de Stephen Toulmin, além de Dado, Garantia e Conclusão, figuram outros elementos refinadores. O 'Apoio' (Backing) cumpre a função de:",
        "alternativas": {
            "a": "fornecer o lastro empírico, legal ou científico que valida e dá sustentação à própria Garantia utilizada.",
            "b": "desautorizar o dado de partida e comprovar que as pesquisas estatísticas foram forjadas por criminosos.",
            "c": "inserir um vocativo poético para sensibilizar os ouvintes no momento de proferir a sentença.",
            "d": "eliminar todas as restrições da tese para transformá-la em uma verdade dogmática incontestável.",
            "e": "definir o padrão gráfico de diagramação e o número de páginas de um livro de ciências sociais."
        },
        "gabarito": "a",
        "resolucao": "O Apoio (Backing) fundamenta a Garantia: se a garantia é 'leis de trânsito protegem vidas', o apoio é o Código de Trânsito Brasileiro e estudos de tráfego que demonstram a eficácia estatística do uso do cinto de segurança."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia ad hominem caracteriza-se por um desvio ético e lógico muito comum em debates polarizados. Essa falácia consiste em:",
        "alternativas": {
            "a": "atacar a pessoa, a honra ou as características do interlocutor em vez de debater e refutar os seus argumentos reais.",
            "b": "apresentar dados numéricos auditados por institutos de pesquisa independentes de renome nacional.",
            "c": "citar artigos da Declaração Universal dos Direitos Humanos para defender a tolerância religiosa.",
            "d": "utilizar metáforas poéticas para explicar o funcionamento dos ecossistemas fluviais na aula de ciências.",
            "e": "elaborar perguntas retóricas para estimular o debate participativo em assembleias comunitárias de bairro."
        },
        "gabarito": "a",
        "resolucao": "O argumento ad hominem (contra o homem) abandona o campo das ideias e desce para o ataque pessoal: desqualifica a reputação, aparência ou moral do debatedor ('você não tem moral para falar disso') em vez de enfrentar a validade do argumento."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia do espantalho (ou homem de palha) ocorre com grande frequência em discussões públicas e na internet. Essa falácia manifesta-se quando o debatedor:",
        "alternativas": {
            "a": "distorce, exagera ou caricatura a tese original do oponente, criando uma versão falsa e frágil fácil de atacar e destruir.",
            "b": "aceita com respeito a tese do oponente e admite a necessidade de rever suas próprias convicções pessoais.",
            "c": "utiliza silogismos perfeitos fundamentados nas regras da lógica matemática dedutiva clássica.",
            "d": "apresenta laudos médicos assinados por especialistas para atestar o estado de saúde de uma testemunha.",
            "e": "solicita vistas ao processo para analisar minuciosamente os documentos antes de proferir seu voto oficial."
        },
        "gabarito": "a",
        "resolucao": "Na falácia do espantalho, em vez de combater o argumento real, constrói-se um 'espantalho' caricato e extremo ('meu oponente quer proibir todos os carros do mundo') para então derrubá-lo com facilidade e fingir que venceu o debate."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia da petição de princípio (ou argumento circular) é uma falha de fundamentação em que a conclusão repete a premissa de modo disfarçado. Assinale o enunciado que ilustra essa falácia.",
        "alternativas": {
            "a": "O café faz bem à saúde porque beber café é uma prática extremamente saudável para o organismo humano.",
            "b": "O café contém cafeína, substância estimulante que aumenta o estado de alerta e a concentração mental.",
            "c": "Estudos da Faculdade de Medicina demonstraram que o consumo moderado de café reduz riscos cardiovasculares.",
            "d": "O Brasil é um dos maiores produtores e exportadores de grãos de café de alta qualidade do mundo.",
            "e": "A colheita do café exige mão de obra especializada para selecionar os frutos maduros nos cafezais."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', temos petição de princípio evidente: afirma-se que 'faz bem' porque 'é saudável'. Não há nenhuma explicação, dado ou mecanismo causal novo; apenas repete-se a mesma ideia com outras palavras em círculo vicioso."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O apelo à autoridade inadequada (argumentum ad verecundiam) ocorre quando se evoca a opinião de uma figura famosa sobre um assunto alheio à sua área de competência. Assinale o exemplo correspondente.",
        "alternativas": {
            "a": "O famoso ator de novelas afirmou que uma determinada vacina é ineficaz; portanto, a ciência médica está errada.",
            "b": "O virologista e pesquisador da Fiocruz apresentou os resultados da fase três dos ensaios clínicos da vacina.",
            "c": "A Sociedade Brasileira de Pediatria recomendou a atualização da caderneta de vacinação infantil nacional.",
            "d": "Os dados de cobertura vacinal infantil são monitorados mensalmente pelos agentes de saúde pública nos postos.",
            "e": "O médico cardiologista prescreveu exames laboratoriais detalhados antes de liberar o atleta para maratonas."
        },
        "gabarito": "a",
        "resolucao": "Na opção 'a', o prestígio artístico de um ator de novelas é utilizado indevidamente para respaldar uma alegação médica complexa, configurando a falácia do apelo à autoridade sem competência na matéria."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia do apelo à maioria (argumentum ad populum) sustenta que uma proposição é verdadeira unicamente porque a maioria das pessoas acredita nela. Assinale a frase que retrata essa falácia.",
        "alternativas": {
            "a": "Milhões de pessoas acreditam que a Terra é plana; portanto, a geografia moderna está redondamente equivocada.",
            "b": "A redondeza do planeta Terra foi comprovada por cálculos astronômicos e por imagens registradas de satélites.",
            "c": "A rotação da Terra em torno do próprio eixo é responsável pela alternância regular entre os dias e as noites.",
            "d": "A circum-navegação realizada por Fernão de Magalhães no século dezesseis confirmou a esfericidade do globo terrestre.",
            "e": "Os fusos horários foram estabelecidos internacionalmente a partir da divisão da circunferência em vinte e quatro zonas."
        },
        "gabarito": "a",
        "resolucao": "Na frase 'a', o argumento baseia-se unicamente na quantidade de pessoas que crê em uma ideia ('milhões acreditam'). A verdade empírica ou científica independe de voto majoritário ou popularidade."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia da ladeira escorregadia (declive escorregadio) alega que permitir uma pequena concessão inicial acarretará fatalmente uma cadeia inevitável de desastres extremos. Assinale o exemplo que ilustra esse raciocínio.",
        "alternativas": {
            "a": "Se permitirmos que os alunos usem bermudas no verão, logo eles virão de pijama e a escola virará um caos absoluto.",
            "b": "O uso de uniformes confortáveis nos dias quentes melhora o bem-estar e a concentração dos estudantes em sala.",
            "c": "A comissão pedagógica avaliou a proposta de vestimenta e aprovou o uso de bermudas padronizadas no colégio.",
            "d": "O calor excessivo nas salas de aula pode prejudicar o rendimento acadêmico dos jovens nas provas vespertinas.",
            "e": "Muitas instituições de ensino adotam regras flexíveis de uniforme durante as ondas intensas de calor de janeiro."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', parte-se de uma medida moderada e simples ('usar bermuda no calor') e desenha-se sem nenhuma evidência um cenário catastrófico inevitável ('virão de pijama', 'caos absoluto'), caracterizando a ladeira escorregadia."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A técnica da redução ao absurdo (reductio ad absurdum) consiste em demonstrar a falsidade de uma tese adversária através da seguinte operação lógica:",
        "alternativas": {
            "a": "assumir a tese do oponente como temporariamente válida e deduzir dela consequências logicamente insustentáveis ou absurdas.",
            "b": "agredir o adversário com termos desrespeitosos para provocar sua expulsão imediata do comitê de debates.",
            "c": "forjar dados falsos para confundir o público presente no momento em que as câmeras de televisão gravam o evento.",
            "d": "ignorar completamente o que foi dito pelo debatedor e passar a recitar sonetos românticos de temática amorosa.",
            "e": "solicitar a anulação do concurso de oratória por desacordo com os critérios de pontuação da comissão examinadora."
        },
        "gabarito": "a",
        "resolucao": "A redução ao absurdo é uma manobra lógica de alto nível: assume-se a premissa do interlocutor e demonstra-se que, se ela fosse levada às últimas consequências lógicas, desembocaria em uma contradição flagrante ou absurdo evidente."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A organização estratégica dos argumentos no texto dissertativo pode seguir a chamada ordem nestoriana. De acordo com essa estratégia retórica, a disposição recomendada é:",
        "alternativas": {
            "a": "iniciar com argumentos fortes, posicionar os argumentos médios no centro e reservar o argumento mais contundente para o final.",
            "b": "apresentar os argumentos fracos no começo e no final, guardando os fatos comprovados apenas para a bibliografia.",
            "c": "escrever todos os argumentos no primeiro parágrafo e preencher os parágrafos seguintes com poemas e metáforas livres.",
            "d": "organizar os argumentos por ordem alfabética da primeira letra de cada frase sem considerar a hierarquia lógica.",
            "e": "eliminar os argumentos fortes para evitar que o leitor sinta-se constrangido diante da autoridade do autor."
        },
        "gabarito": "a",
        "resolucao": "A ordem nestoriana (inspirada na tática do general Nestor na Ilíada) dita: começar com força para capturar e impressionar o auditório, colocar os argumentos auxiliares/médios no meio do desenvolvimento e fechar com o argumento de maior impacto e peso probatório."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O raciocínio indutivo distingue-se essencialmente do raciocínio dedutivo no que concerne ao caminho lógico percorrido. Assinale a alternativa que caracteriza o método indutivo.",
        "alternativas": {
            "a": "Parte da observação de múltiplos casos particulares específicos para formular uma conclusão geral ou lei provável.",
            "b": "Parte de uma premissa geral universal incontestável para deduzir uma verdade necessária sobre um caso singular.",
            "c": "Nega a existência de qualquer relação lógica entre a causa de um fenômeno e suas consequências materiais.",
            "d": "Consiste exclusivamente em fórmulas matemáticas aplicadas ao cálculo de trajetórias balísticas e de foguetes.",
            "e": "Rejeita qualquer contato com fatos experimentais concretos em favor de especulações metafísicas puras."
        },
        "gabarito": "a",
        "resolucao": "A indução caminha do particular para o geral: observa-se o comportamento repetido em várias amostras concretas e infere-se uma generalização provável (método fundamental das ciências naturais)."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A modalização discursiva manifesta o grau de engajamento, certeza ou dúvida do enunciador sobre o que declara. Assinale a frase que expressa modalização de certeza e convicção plena.",
        "alternativas": {
            "a": "É indubitável que o acesso universal à água tratada reduz de forma drástica a mortalidade infantil.",
            "b": "É provável que o acesso à água tratada ajude a melhorar as condições de saúde de algumas comunidades.",
            "c": "Talvez o acesso à água tratada traga pequenos benefícios para as famílias residentes nas periferias urbanas.",
            "d": "Pode ser que o acesso à água tratada diminua as internações hospitalares nas épocas mais quentes do ano.",
            "e": "Supõe-se que o acesso à água tratada influencie de algum modo a qualidade de vida da população ribeirinha."
        },
        "gabarito": "a",
        "resolucao": "O operador modal 'É indubitável que' expressa certeza categórica e asserção convicta (modalizador epistêmico de certeza absoluta), contrapondo-se às modulações de dúvida ou probabilidade das demais opções."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em textos publicitários comerciais, os argumentos apelam frequentemente para valores emocionais de status, pertencimento e prestígio social. Esse tipo de apelo opera primordialmente na esfera do:",
        "alternativas": {
            "a": "pathos, mobilizando desejos, aspirações afetivas e identidade sociocultural do consumidor para seduzi-lo.",
            "b": "logos puro, apresentando demonstrativos contábeis e equações matemáticas do balanço patrimonial da empresa.",
            "c": "silogismo apodíctico, onde a compra do produto é uma consequência geométrica necessária e irrecusável.",
            "d": "direito tributário constitucional, justificando as alíquotas fiscais aplicadas aos produtos industrializados.",
            "e": "código penal de processo, instruindo as medidas de busca e apreensão de mercadorias adulteradas."
        },
        "gabarito": "a",
        "resolucao": "A publicidade moderna raramente argumenta com lógica formal pura (logos); ela ancora-se no pathos, associando a marca ao pertencimento a um grupo seleto, juventude, beleza ou sucesso para conquistar a adesão emocional do cliente."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Nos debates parlamentares e jurídicos, o confronto entre princípios constitucionais (como direito à privacidade versus liberdade de imprensa) exige uma técnica argumentativa específica denominada:",
        "alternativas": {
            "a": "ponderação e balanceamento de interesses, avaliando qual direito deve prevalecer proporcionalmente no caso concreto.",
            "b": "revogação automática de toda a Constituição Federal mediante decretação de estado de emergência perpétuo.",
            "c": "eliminação física dos profissionais de imprensa que publicarem reportagens sobre investigações públicas.",
            "d": "aplicação cega de sentenças de morte sem julgamento prévio ou oportunidade de contraditório de defesa.",
            "e": "sorteio aleatório por meio de dados de tabuleiro para definir a decisão judicial a ser proferida."
        },
        "gabarito": "a",
        "resolucao": "Em conflitos entre princípios de mesma hierarquia constitucional, a argumentação jurídica contemporânea opera pela ponderação e proporcionalidade: sopesa-se o peso dos bens jurídicos envolvidos no contexto fático específico para decidir qual prevalece sem destruir o outro."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Na teoria de Perelman, o 'auditório universal' atua como uma referência idealizadora para a racionalidade do discurso. Essa noção significa que:",
        "alternativas": {
            "a": "o orador busca formular teses apoiadas em premissas e argumentos que possam ser aceitos por qualquer ser humano sensato e dotado de razão.",
            "b": "o discurso deve ser transmitido em todas as línguas do planeta simultaneamente por satélites de telecomunicação.",
            "c": "todos os ouvintes de uma palestra devem pertencer obrigatoriamente à mesma agremiação partidária do orador.",
            "d": "a plateia de um congresso precisa conter exatamente o mesmo número de homens e mulheres em todas as fileiras.",
            "e": "o palestrante deve falar em linguagem codificada para que apenas iniciados na maçonaria compreendam as ideias."
        },
        "gabarito": "a",
        "resolucao": "O auditório universal é um constructo filosófico: representa a totalidade da humanidade racional. Argumentar perante o auditório universal significa abrir mão de paixões paroquiais ou preconceitos e defender razões que qualquer pessoa justa e racional reconheceria como legítimas."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O fenômeno das 'bolhas de confirmação' nas redes sociais digitais distorce a dinâmica da argumentação racional na sociedade. Essa distorção decorre do fato de que:",
        "alternativas": {
            "a": "os algoritmos entregam aos usuários conteúdos que apenas confirmam suas crenças prévias, isolando-os do contraditório e enfraquecendo o debate crítico.",
            "b": "as redes sociais digitais proíbem expressamente a postagem de comentários sobre política, economia e cidadania.",
            "c": "todos os cidadãos que utilizam a internet compartilham obrigatoriamente da mesma ideologia filosófica e partidária.",
            "d": "os provedores de acesso bloqueiam as contas dos usuários que leem livros clássicos de literatura brasileira.",
            "e": "a tecnologia digital restringe o tráfego de dados para impedir que pessoas de cidades diferentes conversem entre si."
        },
        "gabarito": "a",
        "resolucao": "Ao priorizar o engajamento rápido, os algoritmos alimentam o usuário apenas com opiniões idênticas às suas (viés de confirmação), criando câmaras de eco que eliminam a tolerância, o debate de ideias concorrentes e a argumentação democrática saudável."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia do apelo à ignorância (argumentum ad ignorantiam) consiste em afirmar que uma proposição é verdadeira simplesmente porque ainda não se provou que é falsa. Assinale a frase que exemplifica essa falácia.",
        "alternativas": {
            "a": "Ninguém conseguiu provar conclusivamente que extraterrestres não existem; logo, os discos voadores são uma realidade indiscutível.",
            "b": "Os astrônomos utilizam radiotelescópios de alta precisão para rastrear sinais eletromagnéticos de galáxias distantes.",
            "c": "A exploração espacial revelou a composição química da atmosfera de Marte por meio de sondas e robôs laboratoriais.",
            "d": "A teoria da gravitação universal formulada por Isaac Newton descreve o movimento dos corpos celestes no universo.",
            "e": "O telescópio James Webb fotografou berçários estelares e nebulosas situadas a bilhões de anos-luz da Terra."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', temos o apelo à ignorância clássico: a ausência de prova conclusiva sobre o contrário não autoriza transformar uma hipótese não comprovada em verdade consumada."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em um texto de opinião, o autor escreve: 'Certamente haverá quem diga que os recursos municipais são insuficientes; a esses, respondo que a realocação de verbas de publicidade cobrirá integralmente o déficit da saúde.' A técnica discursiva empregada denomina-se:",
        "alternativas": {
            "a": "prolepse argumentativa (antecipação de uma objeção previsível seguida de pronta resposta desarmadora).",
            "b": "anacoluto involuntário motivado pela falta de domínio das conjunções subordinativas integrantes.",
            "c": "apelo à autoridade inadequada com o propósito de manipular os dados contábeis da prefeitura.",
            "d": "figura de som denominada aliteração que imita o barulho de moedas no cofre da tesouraria.",
            "e": "pleonasmo vicioso que deveria ser suprimido para que a frase não se torne cansativa ao leitor."
        },
        "gabarito": "a",
        "resolucao": "A prolepse (ou antecipação) consiste em prever o contra-argumento mais forte que o leitor formularia ('haverá quem diga...') e oferecer de pronto a solução ou refutação concreta, blindando a tese de modo brilhante."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia do apelo à tradição (argumentum ad antiquitatem) afirma que uma prática é correta e justa simplesmente porque 'sempre foi feita dessa maneira'. Assinale a frase correspondente.",
        "alternativas": {
            "a": "Esta instituição sempre adotou punições físicas aos alunos há mais de cem anos; logo, não devemos abolir esse método agora.",
            "b": "A pedagogia moderna comprova que o diálogo acolhedor e a disciplina consciente geram melhores resultados de aprendizagem.",
            "c": "As escolas contemporâneas investem na capacitação continuada de seus professores para atender às novas demandas sociais.",
            "d": "O Conselho Tutelar atua para proteger crianças e adolescentes contra qualquer forma de violência física ou psicológica.",
            "e": "A convivência harmoniosa em sala de aula depende de normas construídas coletivamente entre alunos e professores."
        },
        "gabarito": "a",
        "resolucao": "Na opção 'a', o argumento refugia-se na longevidade de um costume ('sempre foi feito assim') para justificar uma prática cruel ou ultrapassada, confundindo antiguidade com justiça ou eficácia."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A Competência 3 da redação do ENEM avalia a capacidade de selecionar, relacionar, organizar e interpretar informações em defesa de um ponto de vista. A presença de um projeto de texto estratégico manifesta-se em:",
        "alternativas": {
            "a": "uma progressão temática planejada e sem contradições, na qual cada parágrafo desenvolve um argumento que sustenta diretamente a tese.",
            "b": "um amontoado desconexo de frases isoladas e citações filosóficas sem nenhuma ligação lógica entre si.",
            "c": "uma narrativa lírica em primeira pessoa contando causos pitorescos da infância do candidato.",
            "d": "a cópia integral de todos os textos motivadores para preencher as trinta linhas da folha oficial de prova.",
            "e": "o uso exclusivo de orações coordenadas assindéticas sem a presença de nenhum operador argumentativo."
        },
        "gabarito": "a",
        "resolucao": "O projeto de texto avaliado na Competência 3 evidencia planejamento prévio: a tese da introdução é desdobrada de forma articulada nos desenvolvimentos (D1 e D2) e desemboca naturalmente na proposta de intervenção da conclusão, sem pontas soltas."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - RESOLUÇÃO DETALHADA COM ETAPA 1 E ETAPA 2
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Durante debates públicos sobre crises sanitárias globais, certas figuras afirmaram: 'Se não podemos ter certeza absoluta de que um remédio não possui nenhum efeito colateral em dez anos, é preferível não vacinar a população agora.' Sob o escrutínio da teoria da argumentação e da lógica informal, essa alegação fundamenta-se na seguinte falácia:",
        "alternativas": {
            "a": "falácia da perfeição ou do nirvana (exigir uma solução imune a qualquer risco ou imperfeição teórica para desqualificar uma medida prática altamente eficaz e necessária no mundo real).",
            "b": "falácia ad hominem direta com o objetivo de ofender a honra pessoal dos pesquisadores e médicos pediatras.",
            "c": "argumento legítimo por analogia poética que respeita os critérios de evidência da comunidade biomédica internacional.",
            "d": "redução ao absurdo que comprova matematicamente a inviabilidade de todas as vacinas da história humana.",
            "e": "silogismo clássico de primeira figura fundado na universalidade das leis da física newtoniana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o mecanismo lógico do argumento: a alegação pressupõe que, a menos que uma intervenção ofereça 100% de garantia absoluta contra qualquer efeito adverso no longo prazo, ela deve ser descartada de imediato.\n- **Etapa 2:** Identificar a falácia da solução perfeita (falácia do nirvana): no mundo real das decisões humanas e da medicina preventiva, nenhuma política é isenta de riscos mínimos. Comparar a solução real com uma perfeição idealizada e inatingível para paralisar ações urgentes que salvam milhões de vidas é uma armadilha falaciosa perigosa."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Ao analisar a redação nota mil de uma estudante sobre 'Desafios para a valorização de povos e comunidades tradicionais', identifica-se a seguinte estrutura: 'A falta de demarcação territorial oficial (Dado) perpetua o esbulho fundiário e ameaça a sobrevivência física dos povos originários (Conclusão), já que o território é a matriz primordial de reprodução de sua cultura e identidade ancestral (Garantia), conforme reconhece o artigo 231 da Constituição Cidadã de 1988 (Apoio).' Essa articulação comprova que:",
        "alternativas": {
            "a": "o texto cumpre plenamente o modelo analítico de Stephen Toulmin, articulando dado factual, tese crítica, garantia explicativa e apoio jurídico de forma impecável.",
            "b": "a candidata cometeu erro de projeto de texto ao misturar conceitos de direito com a preservação do meio ambiente.",
            "c": "a citação constitucional constitui apelo à autoridade ilegítima por não citar o nome civil do deputado relator da Carta.",
            "d": "o período apresenta incoerência lógica decorrente do uso inadequado de conjunções explicativas de modo.",
            "e": "a redação deveria ter sido penalizada por não incluir um poema lírico rimado ao final do parágrafo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a arquitetura argumentativa de Toulmin no trecho: Dado = falta de demarcação; Conclusão = ameaça à sobrevivência física; Garantia = terra é matriz de identidade; Apoio = art. 231 da Constituição de 1988.\n- **Etapa 2:** Concluir pela maturidade analítica: a candidata construiu um argumento à prova de falhas lógicas, amarrando causa fática, tese social e legitimidade jurídica máxima, atingindo a nota 200 na Competência 3 do ENEM."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em um debate sobre inteligência artificial e o futuro do trabalho, um dos participantes afirma: 'Os defensores da regulamentação da inteligência artificial querem simplesmente proibir a tecnologia, desligar os computadores e fazer a humanidade voltar à Idade da Pedra.' A respeito dessa intervenção retórica, assinale a avaliação correta.",
        "alternativas": {
            "a": "Trata-se de uma falácia do espantalho flagrante, na qual a demanda legítima por marcos regulatórios éticos é deformada como um desejo absurdo de destruição da tecnologia.",
            "b": "O participante formulou uma crítica técnica sólida e amparada nas leis universais da computação quântica.",
            "c": "A afirmação atende aos preceitos da oratória clássica de Cícero ao valorizar a honestidade do oponente.",
            "d": "O argumento classifica-se como indutivo puro por apoiar-se na observação estatística de milhares de indústrias.",
            "e": "O debatedor aplicou o princípio da caridade interpretativa, reconstruindo a posição contrária em sua versão mais forte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a tese real em disputa: os defensores da regulamentação propõem transparência de algoritmos, proteção de dados e respeito aos direitos autorais (medidas equilibradas de governança).\n- **Etapa 2:** Desmascarar a caricatura do espantalho: o orador substitui a proposta real por uma caricatura absurda ('querem desligar os computadores e voltar à Idade da Pedra'), atacando a aberração que ele mesmo criou para iludir o auditório."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em uma audiência pública sobre a construção de uma ferrovia em área de preservação permanente, os engenheiros apresentam cálculos de viabilidade econômica e os líderes comunitários apresentam os impactos sociais na vida das famílias ribeirinhas. A diferença entre os dois discursos demonstra que:",
        "alternativas": {
            "a": "a argumentação política e socioambiental opera no terreno de valores humanos, direitos e justiça distributiva, não podendo ser reduzida a cálculos econômicos frios.",
            "b": "os líderes comunitários não possuem legitimidade discursiva por não apresentarem diplomas de pós-graduação em engenharia civil.",
            "c": "os cálculos matemáticos são imunes a qualquer contestação e devem impor-se compulsoriamente sobre a vida dos moradores.",
            "d": "a audiência pública deveria ter sido cancelada por ser incompatível com os princípios da democracia participativa.",
            "e": "a linguagem técnica é a única modalidade enunciativa autorizada a circular nos espaços de deliberação republicana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer os campos argumentativos em confronto: o discurso técnico-financeiro apoia-se no cálculo de custos e rentabilidade; o discurso comunitário ancora-se nos direitos constitucionais à moradia, ancestralidade e sustentabilidade ecológica.\n- **Etapa 2:** Compreender a natureza dialógica da decisão pública: decisões democráticas não são meras operações aritméticas; exigem debate ético e valorativo, empatia e ponderação ética de interesses, onde a vida e a dignidade humana têm primazia sobre o lucro financeiro."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Nos Diálogos de Platão, Sócrates utiliza com maestria o método da maiêutica e a ironia socrática para desconstruir os discursos dos sofistas. A essência argumentativa desse método reside em:",
        "alternativas": {
            "a": "formular perguntas sucessivas que conduzem o próprio interlocutor a reconhecer as contradições lógicas internas de suas certezas aparentes.",
            "b": "impor longos discursos monológicos ininterruptos para calar os interlocutores pelo cansaço psicológico.",
            "c": "ameaçar os adversários com penas jurídicas por discordarem dos ensinamentos da religião ateniense oficial.",
            "d": "comprar o voto dos juízes do tribunal para garantir a vitória do orador nos concursos públicos de poesia.",
            "e": "rejeitar qualquer forma de questionamento ético em favor da obediência cega às ordens dos generais de guerra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o movimento dialético socrático: Sócrates finge nada saber (ironia) e convida o interlocutor pretensioso a definir um conceito moral (como coragem, piedade ou justiça).\n- **Etapa 2:** Revelar a potência da maiêutica (parto das ideias): por meio de perguntas cirúrgicas e implacáveis, Sócrates demonstra que as premissas do interlocutor desembocam em contradições absurdas, forçando-o a abandonar o preconceito e abrir-se ao autêntico saber filosófico."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Um gráfico veiculado em canal de televisão apresentava barras verticais para comparar o crescimento do PIB de dois governos: a barra de 2% tinha cinco vezes a altura da barra de 1,8%. Sob a ótica do letramento midiático e da ética da argumentação estatística, constata-se que:",
        "alternativas": {
            "a": "houve manipulação visual deliberada por meio de corte desproporcional do eixo vertical, induzindo o telespectador à percepção errônea de uma diferença colossal entre valores próximos.",
            "b": "o gráfico atendeu aos mais elevados padrões internacionais de geometria visual aprovados pelo comitê de jornalismo ético.",
            "c": "a proporção das barras independe da escala numérica, cabendo ao ilustrador desenhar as formas que julgar mais artísticas.",
            "d": "o telespectador que percebe o erro no gráfico comete crime de desobediência civil contra a concessão de televisão.",
            "e": "a matemática proíbe a utilização de eixos numéricos iniciando do zero em representações de dados econômicos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o corte da escala no eixo de ordenadas: ao suprimir o marco zero do eixo Y e iniciar a escala em 1,7%, uma oscilação marginal de 0,2 pontos percentuais agiganta-se visualmente.\n- **Etapa 2:** Caracterizar a falácia visual: essa manipulação semiótica desonesta engana o olhar do público leigo, criando uma ilusão de ótica que falseia a realidade dos dados econômicos para fins de propaganda política disfarçada de jornalismo."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em campanhas humanitárias de acolhimento a refugiados, a estratégia retórica equilibra a apresentação de estatísticas da guerra (logos) com fotografias de crianças e relatos de mães em busca de segurança (pathos). Essa articulação retórica justifica-se porque:",
        "alternativas": {
            "a": "números e dados estatísticos informam o intelecto sobre a dimensão do problema, mas são as narrativas humanas concretas que mobilizam a empatia e motivam a ação solidária real.",
            "b": "a dor humana deve ser explorada de forma sensacionalista para enriquecer as empresas de marketing digital nas redes.",
            "c": "o público em geral rejeita qualquer intervenção que respeite os princípios da dignidade da pessoa humana.",
            "d": "as fotografias de crianças substituem integralmente a necessidade de qualquer assistência médica ou abrigo nos campos.",
            "e": "a lei internacional proíbe o emprego de razões lógicas em campanhas destinadas à arrecadação de donativos de emergência."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a limitação da frieza numérica: dizer que 'quatro milhões de pessoas foram deslocadas' comunica a escala do desastre, mas a mente humana anestesia-se diante de números gigantescos abstratos.\n- **Etapa 2:** Analisar a força do pathos ético: ao singularizar a dor no rosto de uma família concreta, o texto resgata a humanidade compartilhada, gerando comoção legítima e engajamento cidadão indispensável à solidariedade global."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "No raciocínio jurídico e na retórica formal, o argumento 'a fortiori' (por maior razão / por mais forte razão) baseia-se no seguinte princípio lógico dedutivo:",
        "alternativas": {
            "a": "se a regra normativa ou o bom senso aplica-se a uma situação de menor gravidade, com muito mais razão e vigor deve aplicar-se a uma situação mais grave.",
            "b": "as decisões judiciais devem sempre beneficiar a parte que tiver maior número de seguidores nas redes sociais digitais.",
            "c": "a lei deve ser interpretada exclusivamente pelo significado literal estrito das palavras em dicionários do século passado.",
            "d": "os juízes devem ignorar os precedentes jurídicos para aplicar sentenças baseadas em simpatias pessoais imediatas.",
            "e": "qualquer argumento fundamentado em normas constitucionais deve ser descartado por excesso de formalismo técnico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir a dinâmica do argumento a fortiori: articula-se em duas vertentes: 'a maiori ad minus' (quem pode o mais, pode o menos) e 'a minori ad maius' (se é proibido o menos grave, com mais razão é proibido o mais grave).\n- **Etapa 2:** Ilustrar com exemplo claro: 'Se a lei proíbe pisar na grama do jardim municipal para preservá-lo, por mais forte razão proíbe arrancar e atear fogo nas árvores do mesmo jardim'. Trata-se de um instrumento poderoso de coerência lógica."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em uma carta aberta assinada por pesquisadores internacionais alertando sobre riscos de armas autônomas controladas por algoritmos, os autores estruturam a argumentação não no medo irracional, mas no princípio da precaução e na responsabilidade ética da cadeia de comando militar. Essa escolha retórica fortalece o texto porque:",
        "alternativas": {
            "a": "ancora o debate em premissas jurídicas e éticas internacionalmente reconhecidas, evitando o tom sensacionalista e obrigando governos a dialogar com seriedade sobre o tema.",
            "b": "impede que os militares compreendam a mensagem por utilizar vocabulário poético inacessível aos generais de carreira.",
            "c": "comprova que os cientistas pretendem abolir todas as formas de defesa e segurança nacional nos países democráticos.",
            "d": "revela que a carta aberta é um gênero puramente ficcional sem qualquer pretensão de influenciar a vida real.",
            "e": "isenta os desenvolvedores de software de qualquer responsabilidade moral sobre as tecnologias que criam nos laboratórios."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o risco do sensacionalismo em temas de tecnologia militar: apelos catastrofistas hollywoodianos ('o extermínio do futuro') são facilmente ridicularizados e desconsiderados pelas chancelarias diplomáticas.\n- **Etapa 2:** Validar a eficácia da retórica da responsabilidade: ao tratar de direito internacional humanitário, delegação indevida do uso letal da força e princípio da precaução, o documento eleva a discussão ao nível de estadistas e tribunais, conquistando legitimidade máxima."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia naturalista (formulada pelo filósofo G. E. Moore e derivada da 'guilhotina de Hume') consiste no erro de deduzir diretamente uma norma moral ('dever ser') a partir de um fato puramente descritivo da natureza ('ser'). Assinale o enunciado que exemplifica essa falácia.",
        "alternativas": {
            "a": "Na natureza animal vigora a lei do mais forte, onde os predadores devoram os fracos; logo, na sociedade humana os mais ricos devem esmagar os pobres sem piedade.",
            "b": "Os ecossistemas florestais possuem cadeias alimentares que mantêm o equilíbrio das populações de herbívoros e carnívoros.",
            "c": "A solidariedade social e as políticas de transferência de renda são conquistas históricas do Estado Democrático de Direito.",
            "d": "A cooperação entre indivíduos foi um fator evolutivo decisivo para a sobrevivência e expansão da espécie humana no planeta.",
            "e": "O ser humano desenvolveu a linguagem articulada e a cultura simbólica para transcender os determinismos biológicos imediatos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a barreira entre o factual e o normativo: o fato de que algo acontece na natureza física ('leões comem zebras') não autoriza a transformar essa ocorrência em imperativo moral para a conduta ética humana.\n- **Etapa 2:** Desmascarar a falácia naturalista na opção 'a': justificar a crueldade, a opressão ou o egoísmo social alegando que 'é natural' é o núcleo falacioso do darwinismo social, combatido por toda a ética humanística contemporânea."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em 'Oração aos Moços', Rui Barbosa pronuncia a célebre lição de justiça: 'A regra da igualdade não consiste senão em aquinhoar desigualmente aos desiguais, na medida em que se desigualam.' Sob o prisma da lógica e da filosofia do direito, esse argumento fundamenta o conceito de:",
        "alternativas": {
            "a": "igualdade material ou substancial (equidade), que justifica ações afirmativas para compensar disparidades históricas e concretas entre os indivíduos.",
            "b": "igualdade puramente formal e cega, que exige que todas as pessoas recebam idêntico tratamento independentemente de suas vulnerabilidades.",
            "c": "tirania aristocrática, destinada a perpetuar privilégios de castas sobre os cidadãos desprovidos de patrimônio financeiro.",
            "d": "anarquia política total, na qual todas as leis devem ser revogadas em nome da liberdade absoluta dos indivíduos na praça.",
            "e": "falácia do falso dilema, que impede a formulação de qualquer política pública de inclusão no território nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a formulação rui-barbosiana: tratar de forma idêntica pessoas que estão em condições profundamente desiguais perpetua a opressão daquele que já parte de uma situação de desvantagem extrema.\n- **Etapa 2:** Concluir pela equidade e justiça distributiva: a verdadeira igualdade (igualdade substancial/material) impõe ao Estado o dever de tratar desigualmente os desiguais para reequilibrar a balança social (fundamento de cotas, benefícios sociais e proteções trabalhistas)."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Ao produzir um ensaio dissertativo sobre 'Inteligência Artificial e Mercado de Trabalho', o estudante formula: 'É fato que a automação extingue postos de trabalho operacionais repetitivos; no entanto, a história das revoluções industriais atesta que novas tecnologias geram profissões mais qualificadas, cabendo ao Estado investir massivamente na requalificação profissional dos trabalhadores.' Esse movimento argumentativo é elogiado pelas bancas examinadoras porque:",
        "alternativas": {
            "a": "incorpora a concessão com honestidade intelectual, demonstra conhecimento histórico e supera a polarização rasa entre pessimismo cego e otimismo ingênuo com uma proposta pragmática.",
            "b": "comprova que a tecnologia é nociva à humanidade e que todas as fábricas automatizadas deveriam ser interditadas pelas autoridades.",
            "c": "revela que o estudante plagiou trechos literais de um artigo publicado em periódico francês de sociologia do trabalho.",
            "d": "apresenta uma contradição insuperável que destrói a coerência do parágrafo e anula a nota da Competência 3 do ENEM.",
            "e": "transforma o texto em um relatório contábil sem nenhum valor crítico para a formação cidadã do jovem contemporâneo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a dialética do raciocínio: o autor não nega a dor real do problema (desemprego em ocupações operacionais), demonstrando maturidade e compromisso com os fatos empíricos.\n- **Etapa 2:** Analisar a superação propositiva: em vez de paralisar no lamento ou abraçar um tecnofascínio acrítico, ele mobiliza o aprendizado histórico e aponta para a responsabilidade pública da requalificação, atingindo o ápice do projeto de texto argumentativo."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em debates geopolíticos sobre violações de tratados internacionais, um representante governamental é questionado sobre abusos cometidos por seu país e responde: 'E quanto ao país vizinho, que também invadiu territórios há cinquenta anos?' Esse desvio argumentativo é conhecido na retórica como falácia de falsa equivalência ou:",
        "alternativas": {
            "a": "whataboutism (tu quoque), uma manobra evasiva que tenta justificar o próprio erro apontando o erro real ou suposto de outrem sem enfrentar a acusação em pauta.",
            "b": "silogismo hipotético dedutivo perfeito que inocenta imediatamente o réu perante o Tribunal Penal Internacional.",
            "c": "argumento de autoridade legítimo baseado na jurisprudência clássica dos direitos fundamentais da pessoa.",
            "d": "prolepse analítica recomendada pelas diretrizes oficiais de redação de memorandos diplomáticos bilaterais.",
            "e": "redução ao absurdo que comprova a total harmonia e paz perpétua entre todos os blocos econômicos mundiais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o desvio temático evasivo: o interlocutor não responde à denúncia concreta que lhe foi dirigida; ele evade o escrutínio acusando o acusador ou um terceiro ('E quanto a vocês? / E quanto ao país vizinho?').\n- **Etapa 2:** Reconhecer a falácia tu quoque / whataboutism: dois erros não produzem um acerto moral. Apontar hipocrisias alheias não elide a ilicitude do ato cometido no presente, configurando falácia retórica de desvio de foco."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O conceito sociológico de 'pós-verdade' (escolhido como palavra do ano pelo dicionário Oxford) descreve um cenário contemporâneo no qual os fatos objetivos têm menos influência na formação da opinião pública do que apelos à emoção e a crenças pessoais. Na análise da argumentação, a pós-verdade atua como:",
        "alternativas": {
            "a": "uma degradação da esfera pública racional, em que a verdade factual é substituída pela narrativa tribal que mais conforta a identidade afetiva do indivíduo.",
            "b": "um avanço extraordinário da democracia direta em que qualquer pessoa tem o direito de criar suas próprias leis da física e da biologia.",
            "c": "um método científico rigoroso utilizado pelos astrônomos para descobrir novos planetas habitáveis fora do sistema solar.",
            "d": "uma figura de estilo poética inofensiva equivalente à metáfora e à metonímia da literatura modernista brasileira.",
            "e": "uma exigência dos manuais de redação de concursos públicos para aprovar candidatos com opiniões polêmicas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Caracterizar a mecânica da pós-verdade: não se trata simplesmente de mentir; trata-se de desvalorizar o próprio conceito de verdade factual verificável. Se o fato desmente minha crença, descarto o fato como 'mentira da mídia' ou 'conspiração'.\n- **Etapa 2:** Avaliar o risco cívico: sem uma base compartilhada de fatos comprovados (como a eficácia de vacinas, a gravidade de epidemias ou a contagem de votos), a argumentação racional implode, inviabilizando o diálogo democrático civilizado."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "O argumento pragmático (analisado por Perelman) é amplamente utilizado em políticas públicas e decisões judiciais. Sua lógica fundamenta-se em:",
        "alternativas": {
            "a": "apreciar o valor de um ato, lei ou política com base estritamente em suas consequências práticas reais no mundo, favoráveis ou desfavoráveis.",
            "b": "julgar um evento histórico exclusivamente pelas boas intenções declaradas pelos governantes em seus discursos solenes de posse.",
            "c": "determinar que todas as decisões jurídicas sejam tomadas mediante votação telefônica aberta em programas populares de auditório.",
            "d": "recusar qualquer análise empírica de resultados para preservar a pureza de dogmas religiosos intocáveis.",
            "e": "classificar as pessoas de acordo com seus traços fisionômicos e hereditários conforme teorias raciais do século XIX."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a estrutura do argumento pragmático: ele liga uma causa (a medida adotada) aos seus efeitos práticos comprovados. O valor da causa é transferido do valor dos efeitos.\n- **Etapa 2:** Exemplificar em políticas públicas: ao defender o programa Farmácia Popular, o argumento pragmático demonstra que cada real investido economiza três reais em internações no SUS, comprovando sua indispensabilidade pelos resultados práticos benéficos gerados."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "A falácia do atirador de elite (ou cherry-picking) manifesta-se com frequência na divulgação enviesada de pesquisas. Essa falácia ocorre quando o enunciador:",
        "alternativas": {
            "a": "seleciona a dedo apenas os dados, pesquisas ou testemunhos que confirmam sua tese preconcebida, ocultando o imenso volume de dados que a desmentem categoricamente.",
            "b": "publica todos os resultados de um experimento científico em periódicos de livre acesso com revisão por pares anônima.",
            "c": "adota metodologias com duplo-cego e amostras randomizadas para garantir que nenhum viés contamine a conclusão do estudo.",
            "d": "convida cientistas de visões opostas para debaterem publicamente as limitações dos dados coletados na pesquisa de campo.",
            "e": "comete erros involuntários de tabulação aritmética que são prontamente retificados na edição seguinte do relatório."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a metáfora do 'atirador texano': o atirador dispara vários tiros aleatórios contra uma parede e, depois, pinta o alvo exatamente ao redor do agrupamento de buracos, fingindo ser infalível.\n- **Etapa 2:** Identificar a fraude argumentativa: selecionar apenas o único artigo que apoia uma tese absurda e ignorar centenas de estudos que provam o oposto é má-fé discursiva (cherry-picking), destruindo a integridade do debate."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "No clássico ensaio 'Elogio da Loucura', Erasmo de Roterdã utiliza uma personagem alegórica que discursa em defesa de si mesma para satirizar as hipocrisias dos reis, bispos e filósofos de sua época. Essa estratégia retórica inovadora baseia-se no recurso do:",
        "alternativas": {
            "a": "paradoxo irônico, no qual a celebração aparente da insensatez serve de instrumento afiado para desmascarar a falsa sabedoria e a corrupção moral das elites do seu tempo.",
            "b": "apelo ingênuo à superstição medieval para convencer o leitor a abandonar os estudos de humanidades e ciências.",
            "c": "anacoluto gramatical desprovido de qualquer projeto de texto ou compromisso com a crítica social renascentista.",
            "d": "discurso de ódio direto que incita a violência física contra todos os membros das universidades europeias.",
            "e": "silogismo apodíctico formal que demonstra a necessidade matemática da loucura na biologia molecular moderna."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o dispositivo retórico erasmiano: ao dar a palavra à 'Estultícia' (a Loucura personificada), Erasmo faz a própria loucura elogiar seus feitos e demonstrar como ela governa o mundo.\n- **Etapa 2:** Interpretar a função crítica do paradoxo: o leitor culto percebe que o autoelogio da loucura é uma paródia corrosiva da falsa retidão dos poderosos, operando um dos maiores monumentos da ironia crítica do Humanismo renascentista."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Com o avanço dos sistemas de inteligência artificial generativa capazes de produzir milhares de textos em segundos, identifica-se o risco da automação da desinformação em massa. Sob o prisma da argumentação e da lógica discursiva, a melhor defesa cívica dos estudantes consiste em:",
        "alternativas": {
            "a": "desenvolver o letramento informacional crítico, triangulando fontes primárias, verificando a consistência lógica dos argumentos e checando as evidências empíricas por trás das alegações.",
            "b": "acreditar piamente em qualquer texto que utilize vocabulário erudito e diagramação visual com aparência corporativa profissional.",
            "c": "renunciar ao uso de computadores e internet, retornando ao uso exclusivo de máquinas de escrever mecânicas antigas.",
            "d": "delegar a verificação de todas as notícias do país a um único órgão governamental com poderes de censura prévia irrestrita.",
            "e": "compartilhar imediatamente mensagens anônimas que confirmem suas simpatias ideológicas sem verificar se são verídicas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a nova escala da desinformação automatizada: ferramentas de IA podem forjar narrativas verossímeis, criar imagens manipuladas (deepfakes) e produzir falácias sofisticadas em escala industrial.\n- **Etapa 2:** Fortalecer a autonomia crítica do cidadão (BNCC/Linguagens): a verdadeira blindagem é a educação para o pensamento crítico: checagem lateral, confrontação com fontes fidedignas e análise rigorosa da validade lógica dos argumentos antes de repassar informações."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em tribunais constitucionais e cortes internacionais de direitos humanos, a tese de que a liberdade de expressão abriga o direito de proferir discursos racistas ou antissemitas é sistematicamente rejeitada com base no seguinte fundamento argumentativo:",
        "alternativas": {
            "a": "a liberdade de expressão é uma garantia democrática para proteger o debate de ideias e a manifestação de opiniões, não um escudo para destruir a dignidade alheia e incitar a perseguição de seres humanos.",
            "b": "os tribunais constitucionais devem priorizar os direitos das empresas de publicidade em detrimento das minorias étnicas.",
            "c": "as leis penais são incompatíveis com os tratados internacionais de direitos humanos celebrados no pós-guerra.",
            "d": "o racismo e a discriminação constituem crimes exclusivamente quando praticados durante os finais de semana e feriados nacionais.",
            "e": "a liberdade de expressão só deve ser concedida a cidadãos que possuam propriedades imobiliárias registradas em cartório."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a falácia da liberdade absoluta sem limites: na doutrina dos direitos humanos e na Constituição Brasileira (art. 5º, XLII), nenhum direito fundamental pode ser utilizado como ferramenta para destruir outros direitos de igual ou maior valor.\n- **Etapa 2:** Analisar a ponderação de bens: a dignidade da pessoa humana e a vida são as bases de todos os direitos. O discurso de ódio destrói essa base ao desumanizar o outro; por isso, a ordem democrática veda e criminaliza a apologia ao racismo."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "argumentacao-tipos-argumento-falacias",
        "enunciado": "Em tempos de polarização e desinformação, o ensino da Teoria da Argumentação e da Lógica Discursiva no Ensino Médio cumpre uma função que transcende a preparação para exames vestibulares. Essa função emancipatória reside em:",
        "alternativas": {
            "a": "capacitar os jovens a defender suas convicções com solidez, dialogar com empatia perante as diferenças e proteger-se contra manipulações retóricas e populismos antidemocráticos.",
            "b": "treinar os estudantes para vencerem qualquer discussão pública humilhando e silenciando seus oponentes na escola.",
            "c": "padronizar o pensamento de todos os cidadãos em torno de uma ideologia única imposta pelo ministério da educação.",
            "d": "garantir que todos os concluintes do ensino médio sejam aprovados automaticamente em concursos para cargos jurídicos estaduais.",
            "e": "substituir o convívio afetivo familiar por treinamentos diários exaustivos de silogismos matemáticos e lógica booleana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Sintetizar o papel da linguagem na vida cívica: argumentar não é guerrear para aniquilar o outro, mas cooperar na busca de consensos razoáveis para os dilemas da coletividade.\n- **Etapa 2:** Afirmar a cidadania emancipada (BNCC): ao dominar a detecção de falácias, a estrutura dos argumentos e a força das evidências, o jovem torna-se imune à demagogia e apto a construir uma sociedade justa, plural, tolerante e democrática."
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
    print(f"Distribuição de Gabarito Cap 23: {contagem}")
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
    linhas.append('objeto_de_conhecimento: "Teoria da Argumentação e Lógica Discursiva: Estrutura Argumentativa, Tipologia dos Argumentos e Falácias"')
    linhas.append('ebook_fonte: "em-lp-c23-obj1-argumentacao-tipos-argumento-falacias.md"')
    linhas.append('habilidades: "EM13LP05, EM13LGG303"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Teoria da Argumentação e Lógica Discursiva\n")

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
    linhas.append("- ARISTÓTELES. *Retórica*. Tradução de Edson Bini. São Paulo: Edipro, 2019.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- FIORIN, José Luiz. *Argumentação*. 2. ed. São Paulo: Contexto, 2018.")
    linhas.append("- PERELMAN, Chaïm; OLBRECHTS-TYTECA, Lucie. *Tratado da Argumentação: A Nova Retórica*. Tradução de Maria Ermantina Galvão. 3. ed. São Paulo: Martins Fontes, 2014.")
    linhas.append("- TOULMIN, Stephen E. *Os Usos do Argumento*. Tradução de Reinaldo Guarany. 2. ed. São Paulo: Martins Fontes, 2006.")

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
    temp_file = "temp_draft_lp_em_c23.md"
    dest_file = "content/medio/volume-unico/lingua-portuguesa/cap-23-teoria-argumentacao-logica-discursiva/ebooks/em-lp-c23-obj1-argumentacao-tipos-argumento-falacias-exercicios.md"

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

    print(f"🏆 SUCESSO: Capítulo 23 validado e salvo com sucesso em {dest_file}!")

if __name__ == "__main__":
    validar_e_gerar()
