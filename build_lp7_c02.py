# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 02 de Língua Portuguesa - 7º Ano:
Objeto: Termos Integrantes da Oração: Objeto Direto e Objeto Indireto — Reconhecimento, Regência e Pronomes Oblíquos
Habilidades: EF07LP07
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/7-ano/lingua-portuguesa/cap-02-termos-integrantes-objeto-direto-indireto/ebooks/ef07lp07-objetos-direto-indireto-exercicios.md"
TEMP_DRAFT = "temp_draft.md"

GABARITO = [
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A"
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Sintaxe"
objeto_de_conhecimento: "Termos Integrantes da Oração: Objeto Direto e Objeto Indireto — Reconhecimento, Regência e Pronomes Oblíquos"
habilidades: "EF07LP07"
ebook_fonte: "ef07lp07-objetos-direto-indireto.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Objeto Direto, Objeto Indireto e Pronomes Oblíquos

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Na análise sintática, por que determinados termos da oração são chamados de integrantes?",
            [
                "Porque integram e completam o sentido de verbos e nomes que têm significado incompleto.",
                "Porque são termos opcionais que podem ser apagados da oração sem nenhuma alteração.",
                "Porque servem apenas para indicar se a frase foi dita por pessoas jovens ou idosas.",
                "Porque são formados exclusivamente por pronomes possessivos de primeira pessoa.",
                "Porque rimam obrigatoriamente com o sujeito da oração em textos poéticos."
            ],
            "Termos integrantes (como os objetos) são essenciais para completar o sentido de verbos transitivos."
        ),
        # Q02 (B)
        (
            "Como se define a função sintática do Objeto Direto (OD) na oração?",
            [
                "O termo que indica a circunstância de tempo em que o fato aconteceu.",
                "O complemento que se liga diretamente ao verbo transitivo direto sem preposição obrigatória.",
                "A palavra que expressa o estado permanente do sujeito em predicados nominais.",
                "O termo que chama a atenção do interlocutor em saudações de cartas pessoais.",
                "O elemento que substitui o ponto final em orações interrogativas indiretas."
            ],
            "O Objeto Direto completa o sentido do VTD sem a exigência de preposição gramatical intermediária."
        ),
        # Q03 (C)
        (
            "Na frase 'A escola comprou três belos microscópios digitais', qual palavra é o núcleo do Objeto Direto?",
            [
                "O numeral 'três'.",
                "O adjetivo 'belos'.",
                "O substantivo 'microscópios'.",
                "O adjetivo 'digitais'.",
                "O verbo 'comprou'."
            ],
            "O núcleo do sintagma nominal do objeto é o substantivo principal ('microscópios')."
        ),
        # Q04 (D)
        (
            "O que caracteriza o Objeto Indireto (OI) em uma oração?",
            [
                "Completar o sentido de verbos intransitivos que não aceitam advérbios de modo.",
                "Ser um termo acessório que expressa apenas o lugar onde a ação se desenvolveu.",
                "Ligar-se ao sujeito da oração para indicar uma qualidade física passageira.",
                "Completar o sentido de verbos transitivos indiretos por meio de preposição obrigatória.",
                "Substituir o verbo principal da oração em momentos de dúvida do leitor."
            ],
            "O Objeto Indireto é o complemento verbal regido obrigatoriamente por preposição imposta pelo verbo."
        ),
        # Q05 (E)
        (
            "Em 'A comunidade necessita de apoio médico urgente', qual é o núcleo do Objeto Indireto?",
            [
                "O substantivo 'comunidade'.",
                "A preposição 'de'.",
                "O adjetivo 'médico'.",
                "O advérbio 'urgente'.",
                "O substantivo 'apoio'."
            ],
            "No sintagma preposicionado 'de apoio médico urgente', o substantivo núcleo é 'apoio'."
        ),
        # Q06 (B)
        (
            "Ao interrogar o verbo na oração, quais perguntas práticas revelam o Objeto Direto?",
            [
                "Onde? e Quando?",
                "O quê? e Quem?",
                "Por quê? e Como?",
                "De quê? e A quem?",
                "Para onde? e Com quem?"
            ],
            "As perguntas diretas 'o quê?' ou 'quem?' apontam o termo paciente que completa o VTD."
        ),
        # Q07 (C)
        (
            "Para localizar o Objeto Indireto, quais indagações preposicionadas o estudante deve formular ao verbo?",
            [
                "Aonde? e Donde?",
                "Quanto custa? e Quantos são?",
                "De quê?, A quem? e Em quê?",
                "Qual é o tempo? e Qual é o modo?",
                "Quem fez? e Por que fez?"
            ],
            "Perguntas introduzidas por preposições ('de quê?', 'a quem?') identificam o Objeto Indireto."
        ),
        # Q08 (D)
        (
            "Na substituição de termos complementares, quais pronomes oblíquos átonos atuam unicamente como Objeto Direto?",
            [
                "Lhe e lhes.",
                "Mim e ti.",
                "Ele e ela.",
                "O, a, os e as.",
                "Nós e vós."
            ],
            "Os pronomes 'o, a, os, as' (e suas variantes sonoras) desempenham a função de Objeto Direto."
        ),
        # Q09 (E)
        (
            "Considerando a terceira pessoa do discurso, quais formas pronominais oblíquas exercem com exclusividade o papel de Objeto Indireto?",
            [
                "O e a.",
                "Os e as.",
                "Lo e la.",
                "No e na.",
                "Lhe e lhes."
            ],
            "Os pronomes 'lhe' e 'lhes' equivalem a 'a ele' ou 'a eles', atuando estritamente como Objeto Indireto."
        ),
        # Q10 (A)
        (
            "Quais pronomes pessoais oblíquos podem funcionar tanto como Objeto Direto quanto como Objeto Indireto?",
            [
                "Me, te, se, nos e vos.",
                "Lhe e lhes apenas.",
                "O, a, os e as apenas.",
                "Ele, ela, eles e elas.",
                "Mim, ti, si e nós."
            ],
            "Os pronomes de 1ª e 2ª pessoas (me, te, nos, vos) e o reflexivo se assumem função de OD ou OI conforme o verbo."
        ),
        # Q11 (C)
        (
            "Ao unir o verbo 'fazer' ao pronome 'o', qual forma pronominal atende à norma culta?",
            [
                "Fazer-o.",
                "Fazê-no.",
                "Fazê-lo.",
                "Faze-lhe.",
                "Faze-o."
            ],
            "Verbos terminados em -r, -s ou -z perdem essas consoantes e os pronomes assumem as formas lo, la, los, las."
        ),
        # Q12 (D)
        (
            "Ao associar o verbo 'entregaram' ao pronome 'os', qual é a adaptação sonora exigida pela terminação nasal?",
            [
                "Entregaram-los.",
                "Entregaram-lhes.",
                "Entregaram-os.",
                "Entregaram-nos.",
                "Entregaram-se."
            ],
            "Após terminação nasal (-m, -ão, -õe), os pronomes o, a, os, as convertem-se em no, na, nos, nas."
        ),
        # Q13 (E)
        (
            "O que caracteriza o fenômeno sintático denominado Objeto Direto Preposicionado?",
            [
                "Um objeto indireto que perdeu sua preposição original por erro de digitação.",
                "Um sujeito paciente que passa a exigir preposição em orações interrogativas.",
                "Um adjunto adverbial de tempo que foi transformado em substantivo pelo autor.",
                "Um verbo de ligação que foi empregado no pretérito imperfeito do indicativo.",
                "Um objeto direto que recebe preposição por razões estilísticas, de clareza ou ênfase."
            ],
            "Ocorre quando um VTD vem acompanhado de complemento preposicionado por motivo estilístico ou desambiguação."
        ),
        # Q14 (A)
        (
            "Em 'Devemos amar a Deus sobre todas as coisas', por que a preposição 'a' foi utilizada no objeto direto?",
            [
                "Por tradição estilística e reverência religiosa com o verbo amar diante de divindade.",
                "Porque o verbo amar é transitivo indireto em todas as orações da língua portuguesa.",
                "Porque a frase foi redigida na voz passiva com sujeito indeterminado pelo contexto.",
                "Porque a palavra Deus exige compulsoriamente a presença de adjetivos explicativos.",
                "Porque orações religiosas proíbem o uso de complementos verbais diretos."
            ],
            "Com nomes sagrados e de devoção, a tradição literária consagra o uso do objeto direto preposicionado."
        ),
        # Q15 (B)
        (
            "O que é o Objeto Pleonástico na estrutura expressiva da oração?",
            [
                "Um objeto que foi esquecido e não aparece em nenhuma parte do parágrafo.",
                "A repetição proposital e enfática do mesmo objeto, geralmente por meio de pronome oblíquo.",
                "Um erro grave de sintaxe que anula a validade da frase em redações formais.",
                "A presença de três verbos transitivos diretos na mesma oração sem conectivos.",
                "O uso de termos estrangeiros para substituir palavras conhecidas do idioma."
            ],
            "O pleonasmo sintático repete o objeto (geralmente antecipado e depois retomado por pronome) para dar ênfase."
        ),
        # Q16 (D)
        (
            "Em 'Aquele prêmio especial, eu o recebi com muita emoção', qual termo funciona como Objeto Pleonástico?",
            [
                "O pronome reto 'eu'.",
                "O adjetivo 'especial'.",
                "O substantivo 'emoção'.",
                "O pronome oblíquo 'o'.",
                "O verbo 'recebi'."
            ],
            "O pronome 'o' retoma enfaticamente o objeto direto antecipado 'Aquele prêmio especial', sendo pleonástico."
        ),
        # Q17 (E)
        (
            "Em 'Aos meus antigos professores, a eles nada lhes devo', qual termo atua como Objeto Indireto Pleonástico?",
            [
                "O pronome indefinido 'nada'.",
                "O sujeito 'antigos professores'.",
                "O verbo no presente 'devo'.",
                "O adjetivo qualificativo 'antigos'.",
                "O pronome oblíquo 'lhes'."
            ],
            "O pronome 'lhes' retoma de forma enfática o objeto indireto antecipado 'Aos meus antigos professores'."
        ),
        # Q18 (A)
        (
            "Na oração 'O médico entregou o relatório ao paciente', substituindo o termo 'ao paciente' por pronome, temos:",
            [
                "O médico entregou-lhe o relatório.",
                "O médico entregou-o o relatório.",
                "O médico entregou-lo o relatório.",
                "O médico entregou ele o relatório.",
                "O médico entregou-no o relatório."
            ],
            "O termo 'ao paciente' é Objeto Indireto masculino singular, devendo ser substituído pelo pronome 'lhe'."
        ),
        # Q19 (B)
        (
            "Por que a frase 'Eu lhe vi no shopping ontem' é considerada incorreta na norma-padrão?",
            [
                "Porque o verbo ver não aceita nenhuma pessoa gramatical na primeira pessoa.",
                "Porque o verbo ver é transitivo direto e exige o pronome 'o' (Eu o vi), não 'lhe'.",
                "Porque a palavra shopping não pertence ao vocabulário oficial da língua portuguesa.",
                "Porque pronomes oblíquos nunca podem ser colocados antes de verbos transitivos.",
                "Porque o adjunto adverbial de tempo ontem deveria ter sido escrito no início."
            ],
            "O verbo 'ver' é VTD; seus complementos pronominais diretos são o, a, os, as (o pronome lhe é privativo de OI)."
        ),
        # Q20 (C)
        (
            "Qual é a diferença entre o Sujeito Paciente e o Objeto Direto em orações da língua?",
            [
                "O sujeito paciente não concorda com o verbo e o objeto direto sempre comanda a oração.",
                "O objeto direto só aparece na voz passiva e o sujeito paciente atua apenas na voz ativa.",
                "O sujeito paciente é o termo sobre o qual o verbo concorda na voz passiva; o OD é complemento na ativa.",
                "Nenhum dos dois termos pode ser formado por substantivos concretos ou abstratos.",
                "O sujeito paciente é sempre introduzido pela preposição de e o objeto direto pela preposição com."
            ],
            "Na voz ativa, o paciente é o Objeto Direto; ao passar para a passiva, ele é promovido a Sujeito Paciente."
        )
    ]

    q_data_inter = [
        # Q21 (D)
        (
            "Na oração 'O bibliotecário organizou os livros, as revistas e os mapas antigos', como se classifica o Objeto Direto?",
            [
                "Objeto direto simples formado por uma única palavra com função de substantivo.",
                "Objeto direto preposicionado pelo uso implícito de artigos definidos masculinos.",
                "Objeto direto pleonástico retomado por pronomes demonstrativos no final da linha.",
                "Objeto direto composto, pois apresenta três núcleos substantivos coordenados entre si.",
                "Objeto indireto oracional que expressa uma finalidade pedagógica da escola."
            ],
            "O objeto direto apresenta três núcleos substantivos ('livros', 'revistas', 'mapas'), sendo composto."
        ),
        # Q22 (E)
        (
            "Identifique a oração em que a preposição regida do Objeto Indireto uniu-se ao artigo em crase ou contração:",
            [
                "O menino gostava de passear no bosque durante as manhãs ensolaradas.",
                "A professora confiava em dias melhores para a educação pública da cidade.",
                "Os estudantes conversavam com entusiasmo sobre os projetos da gincana.",
                "O guia florestal caminhava por caminhos estreitos no meio da vegetação nativa.",
                "Os jovens cidadãos obedeceram às instruções dos fiscais de trânsito na avenida."
            ],
            "Em 'às instruções', ocorreu a contração da preposição obrigatória 'a' com o artigo feminino plural 'as' (crase)."
        ),
        # Q23 (A)
        (
            "Ao reescrever 'O pesquisador precisa analisar as amostras de água', substituindo o objeto por pronome enclítico, temos:",
            [
                "O pesquisador precisa analisá-las.",
                "O pesquisador precisa analisar-lhes.",
                "O pesquisador precisa analisar-nas.",
                "O pesquisador precisa analisar elas.",
                "O pesquisador precisa analisá-nas."
            ],
            "O verbo 'analisar' termina em -r; ao ligar-se a 'as', perde o -r e recebe acento agudo: 'analisá-las'."
        ),
        # Q24 (B)
        (
            "Na frase 'Os agricultores colheram o milho e guardaram os grãos no celeiro', substituindo os objetos por pronomes, temos:",
            [
                "Os agricultores colheram-lo e guardaram-lo no celeiro.",
                "Os agricultores colheram-no e guardaram-nos no celeiro.",
                "Os agricultores colheram-lhe e guardaram-lhes no celeiro.",
                "Os agricultores colheram ele e guardaram eles no celeiro.",
                "Os agricultores colheram-os e guardaram-os no celeiro."
            ],
            "Verbos com terminação nasal (-m) exigem os pronomes no, na, nos, nas: 'colheram-no' e 'guardaram-nos'."
        ),
        # Q25 (C)
        (
            "Observe as duas orações:\n1. O diretor chamou-me para a reunião.\n2. O diretor deu-me uma advertência carinhosa.\nQual é a função sintática do pronome 'me' em 1 e 2?",
            [
                "Em 1 e 2 funciona como Objeto Indireto com preposição implícita de cortesia.",
                "Em 1 e 2 funciona como Objeto Direto paciente da ação praticada pela diretoria.",
                "Em 1 funciona como Objeto Direto (VTD 'chamar') e em 2 como Objeto Indireto (VTDI 'dar').",
                "Em 1 funciona como sujeito da oração e em 2 como predicativo de estado passageiro.",
                "Em 1 é adjunto adverbial de companhia e em 2 é adjunto adnominal de posse."
            ],
            "Em 1, 'chamar' é VTD (chamou quem? $\rightarrow$ me = OD); em 2, 'dar' é VTDI (deu algo a quem? $\rightarrow$ me = OI)."
        ),
        # Q26 (D)
        (
            "Na frase poética 'Venceu o guerreiro ao dragão', qual foi a razão sintática do emprego da preposição 'ao'?",
            [
                "Uma exigência obrigatória da regência do verbo vencer em todos os seus usos.",
                "Um erro de concordância entre o sujeito paciente e o predicado da oração.",
                "A necessidade de transformar o substantivo dragão em um adjunto adverbial de modo.",
                "Evitar ambiguidade de sentido, deixando claro que o guerreiro é o sujeito e o dragão é o objeto.",
                "Garantir que a frase tenha exatamente dez sílabas poéticas na escansão métrica."
            ],
            "Em ordem invertida, o OD preposicionado evita dúvida sobre quem é o agente e quem é o paciente da vitória."
        ),
        # Q27 (E)
        (
            "Em qual das alternativas encontramos um Objeto Direto Preposicionado acompanhando um nome próprio de pessoa?",
            [
                "A comissão julgadora elogiou os melhores trabalhos escolares da gincana.",
                "Muitos estudantes ajudaram os colegas de classe durante as lições de casa.",
                "O médico atendeu os pacientes da fila com muita paciência e dedicação.",
                "A professora orientou as alunas novas nas dependências do laboratório de ciências.",
                "O povo daquela cidade histórica homenageou a Tiradentes em praça pública."
            ],
            "'Homenagear' é VTD; a presença da preposição 'a' diante do nome histórico configura OD preposicionado."
        ),
        # Q28 (A)
        (
            "Considere os enunciados:\n1. O jovem foi ao teatro municipal ontem.\n2. O jovem obedeceu ao regulamento escolar ontem.\nQual é a diferença sintática entre os termos com a preposição 'ao'?",
            [
                "Em 1 'ao teatro' é Adjunto Adverbial de Lugar; em 2 'ao regulamento' é Objeto Indireto regido por obedecer.",
                "Em 1 'ao teatro' é Objeto Indireto; em 2 'ao regulamento' é Adjunto Adverbial de Modo.",
                "Ambos os termos são objetos indiretos exigidos por verbos transitivos indiretos de ação.",
                "Ambos os termos são adjuntos adverbiais de companhia que indicam onde os jovens estavam.",
                "Em 1 temos um objeto direto preposicionado e em 2 temos um predicativo do sujeito."
            ],
            "Ir é verbo de movimento acompanhado de adjunto adverbial de lugar; obedecer é VTI e rege Objeto Indireto."
        ),
        # Q29 (B)
        (
            "Na frase 'Não o vi na biblioteca durante o recreio', por que o pronome 'o' posiciona-se antes do verbo (próclise)?",
            [
                "Porque os pronomes oblíquos nunca podem ser colocados depois de verbos no pretérito.",
                "Porque a palavra de sentido negativo 'Não' atua como termo atrativo obrigatório do pronome.",
                "Porque o sujeito da oração é indeterminado e exige o pronome no início do período.",
                "Porque o verbo ver proíbe o uso de ênclise em todas as orações da língua portuguesa.",
                "Porque a frase foi redigida em linguagem coloquial que não segue as regras formais."
            ],
            "Palavras de sentido negativo (não, nunca, jamais) atraem compulsoriamente o pronome oblíquo para a próclise."
        ),
        # Q30 (C)
        (
            "Identifique a opção em que o pronome oblíquo 'nos' atua como Objeto Direto:",
            [
                "O professor entregou-nos os cadernos corrigidos da prova de redação.",
                "A diretora deu-nos uma explicação detalhada sobre as novas normas da escola.",
                "O guia florestal conduziu-nos com segurança pelas trilhas estreitas da montanha.",
                "Eles enviaram-nos uma carta cheia de notícias carinhosas da família distante.",
                "A coordenação informou-nos o resultado da seleção dos novos bolsistas do projeto."
            ],
            "O verbo 'conduzir' é VTD (conduziu quem? $\rightarrow$ conduziu-nos = Objeto Direto)."
        ),
        # Q31 (D)
        (
            "Em 'A árvore centenária perdeu todas as folhas durante a forte ventania', qual é o núcleo do Objeto Direto?",
            [
                "A palavra 'árvore'.",
                "A palavra 'centenária'.",
                "A palavra 'todas'.",
                "A palavra 'folhas'.",
                "A palavra 'ventania'."
            ],
            "O objeto direto completo é 'todas as folhas'; o substantivo que atua como núcleo sintático é 'folhas'."
        ),
        # Q32 (E)
        (
            "Aponte o período no qual o Objeto Indireto é obrigatoriamente introduzido pela preposição 'com':",
            [
                "O lenhador cortou a madeira seca com o machado afiado na beira da estrada.",
                "O pintor coloriu a tela de tecido com tintas a óleo brilhantes durante a tarde.",
                "O estudante escreveu a redação escolar com caneta azul de ponta fina e macia.",
                "O cozinheiro preparou a sopa nutritiva com legumes frescos colhidos na horta.",
                "O representante da turma concordou com as sugestões apresentadas pelos colegas."
            ],
            "Concordar é VTI regido pela preposição 'com' ('concordou com algo' $\rightarrow$ Objeto Indireto)."
        ),
        # Q33 (A)
        (
            "Considere a oração: 'O cientista acreditava em um futuro sustentável para o planeta'. Que termo 'em um futuro sustentável' representa?",
            [
                "Objeto Indireto regido pelo verbo transitivo indireto acreditar por meio da preposição 'em'.",
                "Adjunto Adverbial de Lugar que indica onde o cientista realizava suas pesquisas diárias.",
                "Predicativo do Sujeito que qualifica a personalidade generosa e otimista do cientista.",
                "Objeto Direto Preposicionado que expressa uma ação física de transformação material.",
                "Sujeito Simples que comanda a concordância de todos os verbos e adjetivos da oração."
            ],
            "Acreditar é VTI regendo a preposição 'em'; 'em um futuro sustentável' é o Objeto Indireto."
        ),
        # Q34 (B)
        (
            "Na oração 'Aquele casarão antigo, o tempo o destruiu lentamente', qual é a função dos termos em destaque?",
            [
                "'Aquele casarão antigo' é sujeito e 'o' é objeto indireto com preposição implícita.",
                "'Aquele casarão antigo' é objeto direto antecipado e 'o' é objeto direto pleonástico enfático.",
                "'Aquele casarão antigo' é adjunto adverbial de lugar e 'o' é o sujeito simples da frase.",
                "'Aquele casarão antigo' é predicativo do sujeito e 'o' é um pronome demonstrativo neutro.",
                "Ambos os termos funcionam como adjuntos adnominais que modificam o verbo destruir."
            ],
            "O objeto foi topicalizado no início da frase e depois retomado por 'o', configurando pleonasmo enfático."
        ),
        # Q35 (C)
        (
            "Em relação ao uso culto dos pronomes, qual das frases abaixo atende rigorosamente à norma-padrão?",
            [
                "Ontem eu encontrei ele na biblioteca da escola e entreguei o livro.",
                "O professor repreendeu nós dois porque estávamos conversando alto na sala.",
                "O médico examinou-o com atenção e prescreveu-lhe repouso absoluto em casa.",
                "Ela viu eu no pátio do colégio e mandou um recado carinhoso para a turma.",
                "Ninguém ajudou nós durante a preparação dos cartazes da feira de ciências."
            ],
            "Examinar é VTD (examinou-o); prescrever é VTDI (prescreveu-lhe repouso). O uso dos pronomes é perfeito."
        ),
        # Q36 (D)
        (
            "Em 'O atleta machucou-se durante a prova de corrida', como o pronome 'se' é classificado sintaticamente?",
            [
                "Partícula de indeterminação do sujeito que impede a identificação de quem correu.",
                "Pronome de ligação que une o atleta a uma qualidade emocional passageira.",
                "Conjunção subordinativa condicional que indica dúvida sobre o resultado da disputa.",
                "Objeto Direto reflexivo, pois o sujeito praticou e recebeu a ação de machucar sobre si mesmo.",
                "Adjunto adverbial de modo que expressa a velocidade com que o atleta corria na pista."
            ],
            "Na voz reflexiva com VTD, o pronome oblíquo 'se' atua como Objeto Direto reflexivo (machucou a si mesmo)."
        ),
        # Q37 (E)
        (
            "Qual das orações abaixo apresenta um verbo Bitransitivo (VTDI) acompanhado de seus dois objetos?",
            [
                "Os pássaros migratórios viajaram para terras quentes durante os meses de outono.",
                "O mar continuava agitado e os marinheiros decidiram aguardar no porto seguro.",
                "Muitas pessoas discordaram veementemente das novas regras impostas pela diretoria.",
                "A professora sorriu para a turma com muita simpatia e iniciou as explicações do dia.",
                "O voluntário distribuiu agasalhos quentes aos moradores desabrigados do bairro."
            ],
            "Distribuir é VTDI: 'agasalhos quentes' (Objeto Direto) + 'aos moradores desabrigados' (Objeto Indireto)."
        ),
        # Q38 (A)
        (
            "Considere a oração: 'Os alunos dedicaram a vitória no torneio aos seus familiares'. O termo 'aos seus familiares' é:",
            [
                "Objeto Indireto regido pela preposição 'a' exigida pela bitransitividade de dedicar.",
                "Objeto Direto preposicionado por motivo de devoção religiosa com familiares da casa.",
                "Adjunto Adverbial de Companhia com quem os alunos comemoraram a vitória esportiva.",
                "Sujeito Composto que realiza a ação de entregar as medalhas de ouro aos campeões.",
                "Predicativo do Objeto que expressa a alegria das famílias presentes no ginásio."
            ],
            "Dedica-se algo (a vitória - OD) a alguém ('aos seus familiares' - OI regido por preposição)."
        ),
        # Q39 (B)
        (
            "Em qual das opções encontramos um erro de regência verbal decorrente da troca de Objeto Direto por Indireto?",
            [
                "O aluno respeitou as normas disciplinares da escola em todas as ocasiões.",
                "O motorista desobedeceu o sinal vermelho e causou um acidente na esquina movimentada.",
                "A comunidade escolar confia plenamente no trabalho dedicado de seus educadores.",
                "A diretora agradeceu o apoio aos pais dos estudantes no encerramento do ano letivo.",
                "O guia acompanhou os turistas estrangeiros durante a visita ao centro histórico."
            ],
            "Desobedecer é VTI e rege a preposição 'a' ('desobedeceu ao sinal vermelho', não 'o sinal')."
        ),
        # Q40 (C)
        (
            "Por que os pronomes retos 'ele, ela, eles, elas' não devem ser usados como objetos diretos na norma culta escrita?",
            [
                "Porque esses pronomes são palavras arcaicas que caíram em desuso na língua portuguesa.",
                "Porque a gramática proíbe o uso de pronomes em orações que contêm verbos de ação física.",
                "Porque pronomes retos exercem função de sujeito; para objeto direto, usam-se os oblíquos 'o, a, os, as'.",
                "Porque os pronomes retos só podem ser empregados em poesias líricas rimadas do século passado.",
                "Porque a utilização de pronomes retos como objetos é permitida apenas em documentos oficiais."
            ],
            "Pronomes retos são marcadores de sujeito; funções complementares objetivas pertencem aos pronomes oblíquos."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise a oração clássica:\n'Aos velhos amigos da infância, nada lhes posso negar nesta data festiva.'\nQuais funções sintáticas os termos 'Aos velhos amigos' e 'lhes' exercem em relação ao verbo 'negar'?",
            [
                "'Aos velhos amigos' é sujeito composto e 'lhes' é o objeto direto da oração festiva.",
                "'Aos velhos amigos' é adjunto adverbial de modo e 'lhes' é adjunto adnominal de posse.",
                "Ambos os termos são objetos diretos preposicionados que evitam ambiguidades na narrativa.",
                "'Aos velhos amigos' é Objeto Indireto antecipado e 'lhes' é Objeto Indireto Pleonástico de reforço.",
                "'Aos velhos amigos' é vocativo de chamamento e 'lhes' é predicativo do sujeito ausente."
            ],
            "Alternativa (D).",
            "Identificar que o termo preposicionado 'Aos velhos amigos' completa o sentido de 'negar' (VTDI: negar algo a alguém).",
            "Constatar que o pronome oblíquo 'lhes' reitera o mesmo destinatário da ação, funcionando como Objeto Indireto Pleonástico."
        ),
        # Q42 (E)
        (
            "Em provérbios poéticos com hipérbato (ordem invertida), lê-se: 'À pedra quebrou o diamante duro'. Como a análise sintática resolve a relação entre os termos?",
            [
                "'À pedra' é adjunto adverbial de instrumento com que o diamante foi lascado na mina.",
                "'O diamante duro' é o objeto direto e 'À pedra' é o sujeito simples paciente da ação.",
                "A frase apresenta um erro grave que impede qualquer tipo de interpretação lógica do texto.",
                "Ambos os termos funcionam como objetos diretos coordenados sem presença de sujeito real.",
                "'O diamante duro' é o Sujeito agente da quebra e 'À pedra' é o Objeto Direto Preposicionado por clareza."
            ],
            "Alternativa (E).",
            "Analisar as propriedades físicas dos elementos: o diamante (mineral mais duro) quebra a pedra comum.",
            "Reconhecer que a inversão dos termos exigiu a preposição 'a' no objeto paciente ('À pedra') para evitar ambiguidade sintática."
        ),
        # Q43 (A)
        (
            "Considere a oração com verbo bitransitivo:\n'A coordenadora entregou os boletins escolares aos responsáveis pelos estudantes.'\nSubstituindo ambos os complementos por pronomes oblíquos na norma culta, qual construção é legítima?",
            [
                "A coordenadora entregou-lhes os boletins (ou entregou-os aos responsáveis).",
                "A coordenadora entregou eles a eles todos na secretaria da escola municipal.",
                "A coordenadora entregou-los aos responsáveis pelos estudantes no final da tarde.",
                "A coordenadora entregou-nos os boletins a eles na presença de todos os professores.",
                "A coordenadora entregou-lhes eles sem a presença de testemunhas na sala de aula."
            ],
            "Alternativa (A).",
            "Verificar a correta pronominalização: o termo paciente direto 'os boletins' $\rightarrow$ 'os' ('entregou-os aos responsáveis').",
            "Verificar o termo destinatário indireto 'aos responsáveis' $\rightarrow$ 'lhes' ('entregou-lhes os boletins'), atendendo à norma culta."
        ),
        # Q44 (B)
        (
            "Observe as frases com o pronome 'te':\n1. O professor chamou-te para ler o poema em voz alta.\n2. O professor fez-te uma pergunta muito inteligente.\nQual justificativa sintática fundamenta a classificação do pronome?",
            [
                "Em 1 e 2 é Objeto Indireto, pois refere-se à segunda pessoa gramatical do discurso.",
                "Em 1 é Objeto Direto (chamar é VTD); em 2 é Objeto Indireto (fazer é VTDI no sentido de dirigir algo a alguém).",
                "Em 1 é Objeto Direto Preposicionado e em 2 é Adjunto Adverbial de Companhia na sala.",
                "Em 1 é sujeito de oração no infinitivo e em 2 é predicativo de estado psicológico temporário.",
                "Em ambas as orações o pronome atua como adjunto adnominal de posse equivalente a teu."
            ],
            "Alternativa (B).",
            "Identificar a transitividade de 'chamar' na frase 1: rege complemento sem preposição $\rightarrow$ 'te' é Objeto Direto.",
            "Identificar a bitransitividade de 'fazer' na frase 2: fez uma pergunta (OD) a ti $\rightarrow$ 'te' atua como Objeto Indireto."
        ),
        # Q45 (C)
        (
            "O verbo 'avisar' admite dupla construção de regência bitransitiva. Analise os modelos:\nModelo 1: O diretor avisou os alunos sobre o simulado.\nModelo 2: O diretor avisou aos alunos o horário do simulado.\nQual análise explica essas possibilidades?",
            [
                "Ambos os modelos cometem desvios de sintaxe que devem ser evitados em redações escolares.",
                "No Modelo 1 o verbo é intransitivo e no Modelo 2 é transitivo direto simples sem preposição.",
                "O verbo 'avisar' admite pessoa como OD e coisa como OI (Modelo 1) ou pessoa como OI e coisa como OD (Modelo 2).",
                "No Modelo 1 o termo 'os alunos' é sujeito e no Modelo 2 é vocativo de chamamento solene.",
                "No Modelo 2 o uso da preposição 'aos' transforma o verbo em um verbo de ligação copulativo."
            ],
            "Alternativa (C).",
            "Reconhecer a alternância clássica de verbos de comunicação (avisar, certificar, informar, advertir).",
            "Constatar a legitimidade de ambas as distribuições: avisar alguém (OD) de algo (OI) ou avisar algo (OD) a alguém (OI)."
        ),
        # Q46 (D)
        (
            "Considere a oração com o verbo pagar:\n'O comerciante pagou o salário devido aos operários da fábrica.'\nSe substituirmos apenas o termo 'aos operários' por pronome oblíquo, como a frase culta deve ser redigida?",
            [
                "O comerciante pagou-os o salário devido no final da tarde de trabalho.",
                "O comerciante pagou eles o salário devido na presença de todos os fiscais.",
                "O comerciante pagou a eles o salário devido sem consultar o livro contábil.",
                "O comerciante pagou-lhes o salário devido na data estipulada pelo contrato.",
                "O comerciante pagou-nos o salário devido antes do fechamento dos bancos locais."
            ],
            "Alternativa (D).",
            "Identificar a bitransitividade de 'pagar': a quantia ou benefício pago atua como OD ('o salário').",
            "Constatar que os trabalhadores recebedores atuam como OI, devendo ser substituídos pelo pronome 'lhes' ('pagou-lhes')."
        ),
        # Q47 (E)
        (
            "Na oração 'Jamais o esquecerei durante todos os dias da minha vida', qual regra de colocação pronominal e função do pronome se verifica?",
            [
                "Ênclise obrigatória de objeto indireto atraído pelo verbo esquecer no tempo futuro.",
                "Colocação do pronome no meio do verbo em razão de o tempo estar no futuro do presente.",
                "Próclise facultativa de adjunto adnominal motivada pela extensão do predicado verbal.",
                "Ênclise poética de sujeito paciente em oração passiva sem agente declarado na frase.",
                "Próclise obrigatória do pronome de objeto direto 'o', atraído pela palavra negativa 'Jamais'."
            ],
            "Alternativa (E).",
            "Identificar a função sintática de 'o' completando o verbo VTD 'esquecer' (quem esquece, esquece alguém/algo $\rightarrow$ OD).",
            "Aplicar a regra de colocação pronominal: o advérbio com valor negativo 'Jamais' atrai obrigatoriamente a próclise."
        ),
        # Q48 (A)
        (
            "Em 'O professor paciente elogiou a todos após a apresentação do seminário', por que o termo 'a todos' funciona como Objeto Direto Preposicionado?",
            [
                "Porque o verbo 'elogiar' é transitivo direto e o pronome indefinido 'todos' recebeu a preposição 'a' por estilo e eufonia.",
                "Porque o verbo 'elogiar' é intransitivo e o termo seguinte é um adjunto adverbial de modo alegre.",
                "Porque a palavra 'todos' funciona como sujeito indeterminado que não gosta de receber elogios.",
                "Porque a preposição 'a' é obrigatória em todas as frases que tratam de apresentações de trabalhos.",
                "Porque o pronome indefinido 'todos' só aceita conexões por meio de verbos de ligação no pretérito."
            ],
            "Alternativa (A).",
            "Identificar a transitividade do verbo: elogiar é VTD (quem elogia, elogia alguém sem preposição obrigatória).",
            "Reconhecer que diante do pronome substantivo indefinido 'todos', a preposição 'a' atua como recurso de OD Preposicionado."
        ),
        # Q49 (B)
        (
            "Analise os dois empregos do pronome 'lhe':\n1. O assaltante roubou-lhe a carteira no meio da multidão.\n2. O carteiro entregou-lhe a encomenda matutina.\nQual distinção sintática criteriosa separa o pronome nas frases?",
            [
                "Em 1 e 2 o pronome exerce a mesma função sintática de objeto direto da ação praticada.",
                "Em 1 'lhe' tem valor possessivo de 'sua carteira' (Adjunto Adnominal); em 2 'lhe' é Objeto Indireto com preposição a.",
                "Em 1 'lhe' é sujeito simples da oração e em 2 'lhe' é predicativo do sujeito de estado.",
                "Em 1 temos um vocativo de chamamento e em 2 temos um adjunto adverbial de lugar público.",
                "Ambos os pronomes são objetos pleonásticos que poderiam ser retirados sem perda de sentido."
            ],
            "Alternativa (B).",
            "Analisar o primeiro contexto: 'roubou sua carteira' $\rightarrow$ o pronome oblíquo indica posse afetiva, atuando como Adjunto Adnominal.",
            "Analisar o segundo contexto: 'entregou a encomenda a ele' $\rightarrow$ o pronome recebe a ação como destinatário regido por preposição (Objeto Indireto)."
        ),
        # Q50 (C)
        (
            "Considere os enunciados:\nI. A diretora necessitava **de ajuda urgente**.\nII. A diretora tinha necessidade **de ajuda urgente**.\nQual análise sintática diferencia com exatidão os termos em destaque?",
            [
                "Ambos os termos são objetos indiretos exigidos por palavras com significado incompleto.",
                "O termo I é um adjunto adverbial de modo e o termo II é um objeto direto com preposição.",
                "Em I 'de ajuda' completa o verbo VTI 'necessitava' (Objeto Indireto); em II completa o substantivo 'necessidade' (Complemento Nominal).",
                "Em I temos um predicativo do sujeito e em II temos um sujeito paciente da voz passiva.",
                "Ambos os termos funcionam como apostos explicativos que definem o que é um apoio institucional."
            ],
            "Alternativa (C).",
            "Identificar o termo regente em I: trata-se de um verbo ('necessitava'), logo o termo preposicionado é Objeto Indireto.",
            "Identificar o termo regente em II: trata-se de um substantivo abstrato ('necessidade'), logo o termo preposicionado é Complemento Nominal."
        ),
        # Q51 (D)
        (
            "Observe a estrutura poética: 'Ao jovem mestre admiravam todos os alunos daquela comunidade'. Qual é a análise sintática de 'todos os alunos' e de 'Ao jovem mestre'?",
            [
                "'Ao jovem mestre' é o sujeito agente e 'todos os alunos' é o objeto direto da admiração.",
                "'Ao jovem mestre' é adjunto adverbial de lugar e 'todos os alunos' é aposto explicativo composto.",
                "Ambos os termos são objetos indiretos coordenados que completam o verbo admirar no pretérito.",
                "'Todos os alunos' é o Sujeito da oração (concorda com admiravam) e 'Ao jovem mestre' é Objeto Direto Preposicionado antecipado.",
                "A frase apresenta sujeito inexistente e dois predicativos do objeto colocados em ordem inversa."
            ],
            "Alternativa (D).",
            "Localizar a concordância do verbo no plural ('admiravam') com o sujeito posposto 'todos os alunos'.",
            "Constatar que o verbo 'admirar' é VTD e recebeu a preposição 'a' no seu complemento antecipado ('Ao jovem mestre') por deferência e estilo."
        ),
        # Q52 (E)
        (
            "Ao reescrever a frase 'O cientista desejava propor uma nova teoria', substituindo 'uma nova teoria' pelo pronome correspondente, qual é a forma correta?",
            [
                "O cientista desejava propor-lhe durante o congresso internacional de biologia.",
                "O cientista desejava propor ela perante todos os membros da academia de ciências.",
                "O cientista desejava propor-na aos professores e estudantes da universidade.",
                "O cientista desejava propor ela mesma para solucionar o mistério da pesquisa.",
                "O cientista desejava propô-la (ou a desejava propor) aos membros do congresso."
            ],
            "Alternativa (E).",
            "Identificar que 'uma nova teoria' é Objeto Direto feminino singular do verbo 'propor' (VTD).",
            "Aplicar a regra fonética de elisão do -r final: 'propor + a' $\rightarrow$ 'propô-la' (recebe acento circunflexo na oxítona terminada em -o)."
        ),
        # Q53 (A)
        (
            "Em uma redação escolar, lê-se: 'O menino encontrou o amigo e ajudou ele a carregar as sacolas pesadas'. Qual correção torna o período conforme à norma culta?",
            [
                "'O menino encontrou o amigo e ajudou-o a carregar as sacolas pesadas.'",
                "'O menino encontrou o amigo e ajudou-lhe a carregar as sacolas pesadas.'",
                "'O menino encontrou ele o amigo e ajudou a ele com as sacolas de compras.'",
                "'O menino encontrou o amigo e ajudou a carregar elas todas até em casa.'",
                "'O menino encontrou-lhe o amigo e ajudou-no a carregar as coisas do mercado.'"
            ],
            "Alternativa (A).",
            "Identificar a inadequação gramatical do uso do pronome pessoal reto ('ele') em função de objeto direto.",
            "Efetuar a substituição culta: o verbo 'ajudar' é VTD, exigindo o pronome oblíquo átono 'o' ('ajudou-o')."
        ),
        # Q54 (B)
        (
            "Considere a oração complexa: 'O coordenador do projeto insistiu em que todos entregassem as pesquisas no prazo'. Que função a oração 'em que todos entregassem as pesquisas no prazo' desempenha?",
            [
                "Função de adjunto adverbial de tempo que indica quando os alunos devem estudar.",
                "Função de Objeto Indireto oracional, completando o sentido do verbo transitivo indireto insistir.",
                "Função de sujeito oracional simples que comanda o comportamento dos coordenadores.",
                "Função de predicativo do sujeito que descreve o estado de humor da diretoria escolar.",
                "Função de aposto explicativo que define as matérias que caem nas provas finais."
            ],
            "Alternativa (B).",
            "Analisar a predicação do verbo: quem insiste, insiste em algo (VTI regendo a preposição 'em').",
            "Reconhecer que o complemento verbal assume a forma de uma oração subordinada substantiva objetiva indireta."
        ),
        # Q55 (C)
        (
            "Em construções enfáticas como 'O poeta viveu uma vida serena' e 'O menino dormiu um sono profundo', como o termo paciente é classificado?",
            [
                "Objeto indireto preposicionado que contraria as leis da fonética portuguesa.",
                "Adjunto adnominal de intensidade que amplia a força dramática do sujeito da ação.",
                "Objeto Direto Cognato (ou Interno), no qual o substantivo repete a raiz semântica do próprio verbo intransitivo.",
                "Predicativo do sujeito que indica a classe social das personagens da narrativa.",
                "Aposto enumerativo que lista as ações realizadas pelos poetas durante as férias."
            ],
            "Alternativa (C).",
            "Identificar a particularidade sintática: verbos tipicamente intransitivos (viver, dormir) transitando excepcionalmente.",
            "Reconhecer o Objeto Direto Cognato/Interno, constituído por termo da mesma família semântica e morfológica do verbo ('viver vida', 'dormir sono')."
        ),
        # Q56 (D)
        (
            "Em relação à regência do verbo 'obedecer', se quisermos substituir o termo destacado em 'O cidadão obedeceu aos sinais de trânsito', qual frase atende à norma culta?",
            [
                "O cidadão obedeceu-os com muita calma ao dirigir seu veículo na avenida.",
                "O cidadão obedeceu eles durante todas as viagens que realizou no interior.",
                "O cidadão obedeceu-nos de forma exemplar perante os policiais rodoviários.",
                "O cidadão obedeceu-lhes rigorosamente para preservar a segurança de todos.",
                "O cidadão obedeceu a eles sem consultar o manual de regras de circulação."
            ],
            "Alternativa (D).",
            "Mobilizar a regência culta do verbo: obedecer é verbo transitivo indireto que rege a preposição 'a'.",
            "Identificar que seu complemento de 3ª pessoa do plural com preposição deve ser substituído pelo pronome 'lhes' ('obedeceu-lhes')."
        ),
        # Q57 (E)
        (
            "Analise a oração: 'Ontem, o professor de ciências considerou a resposta do estudante brilhante'. Quais são as funções de 'a resposta do estudante' e de 'brilhante'?",
            [
                "'A resposta do estudante' é sujeito e 'brilhante' é adjunto adverbial de intensidade.",
                "Ambos os termos são objetos indiretos coordenados que completam o verbo considerar.",
                "'A resposta do estudante' é adjunto adnominal e 'brilhante' é objeto direto da ação.",
                "'A resposta do estudante' é predicativo do sujeito e 'brilhante' é aposto explicativo.",
                "'A resposta do estudante' é Objeto Direto e 'brilhante' é Predicativo do Objeto."
            ],
            "Alternativa (E).",
            "Identificar que 'considerou' é verbo transitivo que projeta sua ação sobre 'a resposta do estudante' (Objeto Direto).",
            "Constatar que 'brilhante' não é um mero adjetivo da resposta, mas um atributo atribuído pelo sujeito no momento do julgamento (Predicativo do Objeto)."
        ),
        # Q58 (A)
        (
            "Em redações escolares, observa-se o erro: 'Ele comprou e gostou do novo celular'. Por que essa construção fere o paralelismo sintático de regência?",
            [
                "Porque reuniu dois verbos com transitividades diferentes (comprar é VTD e gostar é VTI) partilhando um único complemento preposicionado.",
                "Porque o celular é um aparelho eletrônico moderno que não pode ser objeto de verbos no pretérito.",
                "Porque a palavra 'celular' deveria ter sido escrita com inicial maiúscula por ser marca comercial.",
                "Porque verbos de consumo proíbem o uso da preposição 'de' em qualquer oração da língua portuguesa.",
                "Porque a frase foi redigida na voz passiva sem a presença de um agente da passiva com por."
            ],
            "Alternativa (A).",
            "Analisar as regências inconciliáveis: quem compra, compra algo (VTD sem preposição); quem gosta, gosta de algo (VTI com preposição 'de').",
            "Identificar a quebra do paralelismo de regência e propor a redação culta: 'Ele comprou o novo celular e gostou dele'."
        ),
        # Q59 (B)
        (
            "No poema 'O Caso do Vestido' de Carlos Drummond de Andrade, o eu lírico diz: 'O vestido, eu o guardei na gaveta escura'. Que efeito expressivo o objeto pleonástico produz?",
            [
                "Provoca uma dúvida insuperável sobre qual era a cor do tecido do vestido da mãe.",
                "Enfatiza a centralidade afetiva e a carga de memória e dor contida na peça de roupa guardada.",
                "Demostra que o poeta cometeu um vício de linguagem por distração no momento da escrita.",
                "Obriga o leitor a procurar o significado da palavra gaveta em dicionários arcaicos.",
                "Faz com que o poema perca a sua cadência rítmica e se transforme em um manual de costura."
            ],
            "Alternativa (B).",
            "Analisar a função estilística do pleonasmo de objeto direto na poesia confessional.",
            "Reconhecer que antecipar 'O vestido' e reiterá-lo pelo pronome 'o' coloca o objeto no centro gravitacional da dor e do luto lírico."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa o valor pedagógico do domínio dos objetos direto e indireto para a escrita autoral do aluno de 7º ano?",
            [
                "Garante apenas a memorização mecânica de regras gramaticais para aprovação em testes de múltipla escolha.",
                "Prepara o estudante exclusivamente para identificar erros de pontuação em placas de trânsito da cidade.",
                "Capacita o jovem a estruturar orações coesas, usar pronomes com elegância, evitar repetições enfadonhas e redigir com rigor e clareza.",
                "Substitui a necessidade de ler obras literárias, estudar ortografia e praticar a produção de textos argumentativos.",
                "Obriga os estudantes a utilizarem apenas frases curtas com sujeitos compostos em todas as disciplinas escolares."
            ],
            "Alternativa (C).",
            "Articular as competências da BNCC (EF07LP07) com o letramento sintático e a maturidade discursiva.",
            "Constatar que dominar os complementos verbais e a pronominalização emancipa a escrita do aluno, tornando-a fluida, coesa e precisa."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_inter, 1):
        idx = idx_offset + 20
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "intermediario"))
    # 41-60
    for idx_offset, (enunc, alts, res, et1, et2) in enumerate(q_data_dif, 1):
        idx = idx_offset + 40
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, (res, et1, et2), "dificil"))

    body = frontmatter
    current_sec = "basico"
    for q in all_q:
        idx, enunc, alts, gab, res_data, dif = q
        if dif == "intermediario" and current_sec == "basico":
            body += "\n## Nível Intermediário (Questões 21 a 40)\n\n"
            current_sec = "intermediario"
        elif dif == "dificil" and current_sec == "intermediario":
            body += "\n## Nível Difícil (Questões 41 a 60)\n\n"
            current_sec = "dificil"

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF07LP07 | dificuldade: {dif} | objeto: termos-integrantes-objeto-direto-indireto -->\n"
        body += tag
        body += f"### Questão {idx:02d}\n\n"
        body += f"{enunc}\n\n"
        body += f"a) {alts[0]}\n"
        body += f"b) {alts[1]}\n"
        body += f"c) {alts[2]}\n"
        body += f"d) {alts[3]}\n"
        body += f"e) {alts[4]}\n\n"
        body += f"> **Gabarito:** {gab}\n>\n"

        if dif in ("basico", "intermediario"):
            body += f"> **Resolução:** Alternativa ({gab}). {res_data}\n\n"
        else:
            res_txt, et1, et2 = res_data
            body += f"> **Resolução:** {res_txt}\n>\n"
            body += f"> - **Etapa 1:** {et1}\n>\n"
            body += f"> - **Etapa 2:** {et2}\n\n"

    body += """---

## Referências

- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
- KURY, Adriano da Gama. **Lições de Análise Sintática**. 9. ed. Rio de Janeiro: Lexikon, 2013.
- ROCHA LIMA, Carlos Henrique da. **Gramática Normativa da Língua Portuguesa**. 55. ed. Rio de Janeiro: José Olympio, 2018.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()
