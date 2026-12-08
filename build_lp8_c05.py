# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 05
Tema: Colocação Pronominal: Próclise, Ênclise e Mesóclise
Habilidades: EF08LP06, EF08LP08, EF08LP13
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-05-colocacao-pronominal-proclise-enclise-mesoclise/ebooks/ef08lp06-ef08lp08-colocacao-pronominal-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Colocação Pronominal: Próclise, Ênclise e Mesóclise — Fatores Atrativos, Verbos no Futuro e Locuções Verbais"
habilidades: "EF08LP06, EF08LP08, EF08LP13"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp06-ef08lp08-colocacao-pronominal.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: Colocação Pronominal

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "Como se denomina a posição em que o pronome oblíquo átono surge posicionado ANTES do verbo?",
        "Próclise.",
        "Ênclise.",
        "Mesóclise.",
        "Apócope.",
        "Elipse.",
        "A próclise é a colocação do pronome oblíquo átono antes da forma verbal."
    ),
    (
        2, "basico",
        "Qual é o nome dado à colocação do pronome oblíquo átono DEPOIS do verbo?",
        "Próclise.",
        "Ênclise.",
        "Mesóclise.",
        "Síncope.",
        "Zeugma.",
        "A ênclise ocorre quando o pronome oblíquo átono se posiciona após o verbo, ligado por hífen."
    ),
    (
        3, "basico",
        "Como se classifica a colocação do pronome oblíquo inserido NO MEIO da forma verbal?",
        "Mesóclise.",
        "Próclise.",
        "Ênclise.",
        "Pleonasmo.",
        "Crase.",
        "A mesóclise é a colocação pronominal no meio do verbo, exclusiva dos tempos futuros do indicativo."
    ),
    (
        4, "basico",
        "Qual regra da norma-padrão prescreve a posição inicial do período na língua escrita?",
        "É proibido iniciar períodos com pronome oblíquo átono na variedade culta formal.",
        "Deve-se sempre iniciar períodos com o pronome me ou te em próclise direta.",
        "A ênclise é terminantemente proibida após verbos no modo imperativo afirmativo.",
        "A mesóclise deve ser empregada em todas as orações coordenadas sindéticas.",
        "O pronome oblíquo só pode surgir no meio de substantivos compostos por hífen.",
        "Na norma culta formal, não se inicia frase com pronome oblíquo átono ('Entregaram-me' e não 'Me entregaram')."
    ),
    (
        5, "basico",
        "Assinale a palavra que atua tipicamente como fator atrativo de próclise:",
        "Ontem à tarde.",
        "Com certeza.",
        "Não.",
        "Talvez amanhã.",
        "Por conseguinte.",
        "Palavras de sentido negativo como 'não', 'nunca', 'jamais' e 'nada' atraem obrigatoriamente a próclise."
    ),
    (
        6, "basico",
        "Em 'Nada ___ tirará a nossa esperança no futuro', a colocação correta do pronome nos é:",
        "nos tirará (próclise pela palavra negativa nada).",
        "tirará-nos (ênclise pelo verbo no futuro simples).",
        "tirar-nos-á (mesóclise obrigatória em orações).",
        "tirará nos (separado sem hífen e sem pontuação).",
        "a nós tirará (objeto direto redundante de estilo).",
        "A palavra negativa 'nada' atrai o pronome oblíquo para antes do verbo em próclise: 'Nada nos tirará'."
    ),
    (
        7, "basico",
        "Qual alternativa exemplifica o uso correto da ênclise em início de período culto?",
        "Disseram-me toda a verdade sobre o resultado da gincana.",
        "Me disseram toda a verdade sobre o resultado da gincana.",
        "Disseram me toda a verdade sobre o resultado da gincana.",
        "Dir-me-iam toda a verdade no início da próxima semana.",
        "A mim disseram toda a verdade sem usar o pronome me.",
        "Em início de frase na norma culta, deve-se usar ênclise: 'Disseram-me toda a verdade'."
    ),
    (
        8, "basico",
        "Em quais tempos verbais simples a mesóclise pode ser empregada na norma culta?",
        "Futuro do presente e futuro do pretérito do modo indicativo.",
        "Pretérito perfeito e pretérito imperfeito do modo subjuntivo.",
        "Presente do indicativo e presente do modo subjuntivo.",
        "Pretérito mais-que-perfeito e particípio passado regular.",
        "Imperativo afirmativo e imperativo negativo solene.",
        "A mesóclise só pode ocorrer com verbos no futuro do presente e no futuro do pretérito do indicativo."
    ),
    (
        9, "basico",
        "Na frase 'Convidar-te-ei para o meu aniversário', a colocação pronominal classifica-se como:",
        "Mesóclise.",
        "Próclise.",
        "Ênclise.",
        "Apócope.",
        "Sinalefa.",
        "O pronome 'te' está inserido no meio da forma verbal do futuro do presente, caracterizando mesóclise."
    ),
    (
        10, "basico",
        "Qual frase apresenta próclise obrigatória provocada por pronome relativo?",
        "Esta é a professora que nos ensinou as regras de redação.",
        "A professora ensinou-nos as regras de redação na aula de ontem.",
        "Ensinar-nos-á a professora as regras na próxima semana.",
        "A professora nos ensinou as regras com muita dedicação.",
        "Ensinando-nos as regras, a professora tirou todas as dúvidas.",
        "O pronome relativo 'que' é palavra atrativa, exigindo próclise: 'que nos ensinou'."
    ),
    (
        11, "basico",
        "Em 'Jamais ___ esquecerei das lições que aprendi', a forma pronominal culta correta é:",
        "me",
        "mim",
        "se",
        "lhe",
        "te",
        "O advérbio de negação 'jamais' atrai o pronome de primeira pessoa 'me' em próclise: 'Jamais me esquecerei'."
    ),
    (
        12, "basico",
        "Quando há vírgula imediatamente antes do verbo, qual colocação pronominal deve ser usada?",
        "Ênclise, pois a pausa impede a atração proclítica.",
        "Próclise, mesmo com pontuação separando os termos.",
        "Mesóclise, em qualquer tempo verbal do pretérito.",
        "Apócope, eliminando a vogal final do pronome átono.",
        "Elipse, com supressão total do pronome da oração.",
        "A pausa marcada por vírgula impede a próclise, exigindo a ênclise ('Aqui, vive-se bem')."
    ),
    (
        13, "basico",
        "Identifique a oração em que a mesóclise foi empregada corretamente no padrão culto:",
        "Realizar-se-á o congresso estudantil na próxima sexta-feira.",
        "Se realizará o congresso estudantil na próxima sexta-feira.",
        "Realizará-se o congresso estudantil na próxima sexta-feira.",
        "Não realizar-se-á o congresso estudantil na sexta-feira.",
        "Talvez realizar-se-á o congresso no auditório do colégio.",
        "Com verbo no futuro do presente em início de frase sem palavra atrativa, emprega-se a mesóclise."
    ),
    (
        14, "basico",
        "Na frase 'Deus te guarde em sua caminhada!', a próclise do pronome 'te' justifica-se por tratar-se de:",
        "Uma frase optativa, que expressa um desejo sincero.",
        "Uma frase interrogativa indireta de valor negativo.",
        "Uma oração subordinada adjetiva restritiva curta.",
        "Um período composto por coordenação assindética.",
        "Uma oração reduzida de gerúndio no modo imperativo.",
        "Frases optativas (que exprimem desejo) atraem obrigatoriamente a próclise: 'Deus te guarde!'."
    ),
    (
        15, "basico",
        "Assinale a frase em que o pronome oblíquo foi colocado em ênclise com verbo no imperativo:",
        "Faça-me a gentileza de fechar a porta da sala.",
        "Não me diga mentiras sobre o ocorrido na escola.",
        "Ele me pediu ajuda para carregar as caixas pesadas.",
        "Quem me chamou durante a apresentação musical?",
        "Tudo se resolve com paciência e diálogo constante.",
        "No imperativo afirmativo, a norma culta prescreve a ênclise: 'Faça-me a gentileza'."
    ),
    (
        16, "basico",
        "Em 'Quando ___ viu na esquina, acenou com a mão', o pronome o deve vir em próclise porque:",
        "A conjunção subordinativa quando é palavra atrativa.",
        "O verbo viu está flexionado no pretérito perfeito simples.",
        "A oração principal possui sujeito oculto na frase.",
        "O pronome o concorda com a mão do personagem que acenou.",
        "A frase expressa uma condição temporal impossível de ocorrer.",
        "Conjunções subordinativas como 'quando', 'porque', 'se' e 'embora' atraem a próclise: 'Quando o viu'."
    ),
    (
        17, "basico",
        "Qual opção apresenta colocação INCORRETA segundo o padrão culto formal da língua?",
        "Me empreste o lápis de cor para terminar o desenho da aula.",
        "Empreste-me o lápis de cor para terminar o desenho da aula.",
        "Ele não me emprestou o lápis de cor durante a atividade.",
        "Sempre me falaram sobre a importância dos estudos sérios.",
        "Entregou-nos os boletins escolares logo após o recreio.",
        "'Me empreste' inicia frase com pronome oblíquo átono, contrariando a norma culta formal."
    ),
    (
        18, "basico",
        "Em 'Alguém ___ telefonou durante o almoço?', a palavra indefinida 'alguém' exige:",
        "Próclise (Alguém lhe telefonou?).",
        "Ênclise (Alguém telefonou-lhe?).",
        "Mesóclise (Alguém telefonar-lhe-ia?).",
        "Elipse pronominal completa da frase.",
        "Concordância com verbo no plural.",
        "Pronomes indefinidos como 'alguém', 'todos', 'tudo' e 'ninguém' exigem a próclise: 'Alguém lhe telefonou?'."
    ),
    (
        19, "basico",
        "Na estrutura 'Em se tratando de regras escolares, devemos ser atentos', a próclise é motivada por:",
        "Estrutura fixa formada pela preposição em seguida de gerúndio.",
        "Presença de verbo transitivo direto no particípio passado.",
        "Omissão intencional do sujeito da oração principal curta.",
        "Pontuação de vírgula que obriga o pronome a recuar no texto.",
        "Exigência de concordância verbal com o termo subsequente.",
        "A construção 'em + gerúndio' exige obrigatoriamente a próclise: 'Em se tratando de...'."
    ),
    (
        20, "basico",
        "Assinale a alternativa que apresenta a flexão correta do pronome após verbo terminado em R:",
        "Vamos encontrar os amigos na praça -> Vamos encontrá-los na praça.",
        "Vamos encontrar os amigos na praça -> Vamos encontrar-os na praça.",
        "Vamos encontrar os amigos na praça -> Vamos encontrá-nos na praça.",
        "Vamos encontrar os amigos na praça -> Vamos encontrar-lhes na praça.",
        "Vamos encontrar os amigos na praça -> Vamos os encontrar-se na praça.",
        "Verbos terminados em R, S ou Z perdem essa consoante e os pronomes o, a, os, as tornam-se -lo, -la, -los, -las."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "O que ocorre com a mesóclise se houver uma palavra atrativa antes do verbo no futuro?",
        "A próclise prevalece obrigatoriamente sobre a mesóclise (exemplo: 'Não o convidarei').",
        "A mesóclise permanece obrigatória e a palavra atrativa é deslocada para o fim da frase.",
        "A ênclise passa a ser a única posição gramaticalmente aceita pela norma-padrão.",
        "O verbo deve ser transposto para o modo subjuntivo sem qualquer pronome oblíquo.",
        "O pronome é duplicado, surgindo antes e depois da forma verbal conjugada.",
        "A palavra atrativa sempre atrai o pronome para a próclise, anulando a mesóclise: 'Não te direi' (e nunca 'Não dir-te-ei')."
    ),
    (
        22, "intermediario",
        "Analise a frase 'Aqui ___ vive com tranquilidade e respeito mútuo'. A forma correta da lacuna é:",
        "se (próclise pelo advérbio de lugar aqui sem pausa).",
        "vive-se (ênclise obrigatória por regra geral de verbo).",
        "viver-se-á (mesóclise em tempo presente simples).",
        "se vive-se (duplicação enfática de pronome átono).",
        "a si vive (conversão em pronome reflexivo tônico).",
        "Advérbios sem pausa marcada por vírgula funcionam como palavras atrativas: 'Aqui se vive'."
    ),
    (
        23, "intermediario",
        "Assinale a frase em que a vírgula após o advérbio torna a ÊNCLISE obrigatória:",
        "Ontem, entregaram-me o pacote de livros didáticos no portão.",
        "Ontem me entregaram o pacote de livros didáticos no portão.",
        "Ontem, me entregaram o pacote de livros didáticos no portão.",
        "Ontem, entregar-me-ão o pacote de livros didáticos no colégio.",
        "Ontem entregar-me-iam o pacote com os livros da biblioteca.",
        "A vírgula após o advérbio quebra a atração proclítica; iniciando a oração seguinte, usa-se ênclise: 'Ontem, entregaram-me'."
    ),
    (
        24, "intermediario",
        "Na locução verbal com verbo principal no PARTICÍPIO, a colocação pronominal segue a regra:",
        "O pronome oblíquo nunca pode ser colocado em ênclise após o particípio.",
        "O pronome deve vir obrigatoriamente ligado por hífen ao particípio final.",
        "A mesóclise é obrigatória entre o verbo auxiliar e o particípio passado.",
        "O pronome oblíquo é eliminado, usando-se apenas formas tônicas preposicionadas.",
        "O particípio aceita próclise ou ênclise livremente sem qualquer restrição gramatical.",
        "Na norma culta, nunca se coloca pronome oblíquo após particípio ('Havia-me lembrado' ou 'Tinha me lembrado', jamais 'havia lembrado-me')."
    ),
    (
        25, "intermediario",
        "Em 'Eles amam os filhos com dedicação', a substituição do objeto pelo pronome átono resulta em:",
        "Eles amam-nos com dedicação.",
        "Eles amam-los com dedicação.",
        "Eles amam-lhes com dedicação.",
        "Eles os amam-nos com dedicação.",
        "Eles amam-os com amor sincero.",
        "Após formas verbais terminadas em som nasal (-m, -ão, -õe), os pronomes o, a, os, as transformam-se em -no, -na, -nos, -nas."
    ),
    (
        26, "intermediario",
        "Qual opção apresenta colocação pronominal em desacordo com as normas do padrão culto?",
        "Tudo acalmou-se quando as luzes da sala se apagaram.",
        "Tudo se acalmou quando as luzes da sala se apagaram.",
        "Não se esqueça de revisar os exercícios antes de sair.",
        "Entregou-lhe a medalha de honra ao mérito no palco.",
        "Dir-se-ia que aquele dia jamais teria um final triste.",
        "O pronome indefinido 'tudo' atrai compulsoriamente a próclise; o correto é 'Tudo se acalmou'."
    ),
    (
        27, "intermediario",
        "Em 'Quem ___ avisou sobre a mudança da data do simulado?', a próclise do pronome te justifica-se por:",
        "Tratar-se de uma oração interrogativa introduzida por pronome interrogativo.",
        "Haver um verbo intransitivo que dispensa termos acessórios no predicado.",
        "A frase apresentar sentido exclamativo com pontuação expressiva no fim.",
        "O sujeito estar posposto à forma verbal na estrutura morfossintática.",
        "O pronome te concordar com a terceira pessoa do discurso na oração.",
        "Pronomes interrogativos ('quem', 'qual', 'que') atraem a próclise em frases interrogativas: 'Quem te avisou?'."
    ),
    (
        28, "intermediario",
        "Analise a frase: 'Se os amigos ajudarem, tudo ___ resolverá com facilidade'. A lacuna correta é:",
        "se (próclise atraída pelo pronome indefinido tudo).",
        "resolverá-se (ênclise em verbo no tempo futuro).",
        "resolver-se-á (mesóclise sem atração da palavra tudo).",
        "a si (pronome tônico reflexivo de valor enfático).",
        "lhe (objeto indireto de terceira pessoa singular).",
        "A palavra indefinida 'tudo' atua como fator de atração, tornando a próclise obrigatória: 'tudo se resolverá'."
    ),
    (
        29, "intermediario",
        "Na locução verbal 'Quero dizer a verdade a você', a colocação com o pronome 'lhe' pode ser:",
        "Quero-lhe dizer a verdade ou Quero dizer-lhe a verdade.",
        "Quero dizer-lhe a verdade ou Lhe quero dizer a verdade apenas.",
        "Quero lhe-dizer a verdade ou Quero-lhe dizer a verdade apenas.",
        "Dizer-lhe-ei a verdade com o pronome no meio do infinitivo.",
        "Quero dizer-lhe-ia a verdade em qualquer situação formal.",
        "Sem palavra atrativa antes do auxiliar, o pronome pode ligar-se ao auxiliar em ênclise ou ao infinitivo em ênclise."
    ),
    (
        30, "intermediario",
        "Qual é a forma correta ao unir o verbo 'ler' no infinitivo com o pronome 'o' na variedade culta?",
        "Lê-lo com atenção.",
        "Ler-o com atenção.",
        "Ler-no com atenção.",
        "Lê-no com atenção.",
        "Ler-lhe com atenção.",
        "Verbos terminados em R perdem essa consoante diante do pronome 'o' e recebem acento gráfico circunflexo: 'lê-lo'."
    ),
    (
        31, "intermediario",
        "Em 'Embora ___ elogiassem em público, o atleta manteve a humildade', a forma correta da lacuna é:",
        "o (próclise motivada pela conjunção subordinativa embora).",
        "elogiassem-no (ênclise em verbo de sentido concessivo).",
        "elogiar-lhe-iam (mesóclise com forma verbal no pretérito).",
        "a ele elogiassem (redundância de objeto na oração).",
        "lhe (objeto indireto em lugar de objeto verbal direto).",
        "A conjunção concessiva 'embora' atua como palavra atrativa, exigindo próclise: 'Embora o elogiassem'."
    ),
    (
        32, "intermediario",
        "Assinale a alternativa que apresenta erro de colocação pronominal em relação a palavras atrativas:",
        "Nunca disseram-me que a prova seria realizada no laboratório.",
        "Nunca me disseram que a prova seria realizada no laboratório.",
        "Quem me dera poder viajar por todo o Brasil nas férias.",
        "Deus o abençoe em todas as etapas da sua jornada escolar.",
        "Sempre nos reunimos na biblioteca para estudar os capítulos.",
        "A palavra negativa 'nunca' atrai o pronome para a próclise; 'Nunca disseram-me' constitui erro na norma culta."
    ),
    (
        33, "intermediario",
        "Na frase 'Os pais tinham ___ preocupado com o atraso dos jovens', a colocação adequada é:",
        "se (antes do particípio ou ligando-se em ênclise ao auxiliar tinham-se).",
        "preocupado-se (em ênclise ligada diretamente ao particípio).",
        "se preocupado-se (com pronome duplicado antes e depois).",
        "a si preocupado (com pronome tônico preposicionado curto).",
        "preocupar-se-iam (com verbo no futuro em tempo composto).",
        "O particípio rejeita ênclise; o pronome deve vir antes do particípio ('tinham se preocupado') ou enclítico ao auxiliar."
    ),
    (
        34, "intermediario",
        "Em 'Põe os cadernos sobre a mesa', a substituição do objeto direto pelo pronome átono resulta em:",
        "Põe-nos sobre a mesa.",
        "Põe-los sobre a mesa.",
        "Põe-os sobre a mesa.",
        "Põe-lhes sobre a mesa.",
        "Põe-nas sobre a mesa.",
        "A forma verbal 'põe' termina em ditongo nasal (-õe); o pronome 'os' transforma-se na forma 'nos': 'Põe-nos'."
    ),
    (
        35, "intermediario",
        "Qual frase apresenta mesóclise obrigatória em relação à ausência de palavras atrativas?",
        "Dir-lhe-ei toda a verdade sobre o ocorrido assim que puder.",
        "Não dir-lhe-ei toda a verdade sobre o ocorrido na reunião.",
        "Jamais dir-lhe-ei palavras que magoem os seus sentimentos.",
        "Tudo dir-se-á com muita clareza durante a próxima assembleia.",
        "Alguém dir-lhe-á o que deve ser feito para resolver o enigma.",
        "Iniciando a oração com verbo no futuro do presente sem palavra atrativa, a mesóclise é a forma culta: 'Dir-lhe-ei'."
    ),
    (
        36, "intermediario",
        "Em 'Isso ___ comoveu profundamente na cerimônia de premiação', o pronome demonstrativo 'isso' exige:",
        "Próclise (Isso me comoveu).",
        "Ênclise (Isso comoveu-me).",
        "Mesóclise (Isso comover-me-ia).",
        "Supressão total de pronomes átonos.",
        "Uso de pronome possessivo neutro.",
        "Pronomes demonstrativos neutros como 'isso', 'isto' e 'aquilo' atuam como fatores de próclise: 'Isso me comoveu'."
    ),
    (
        37, "intermediario",
        "Assinale a frase em que a próclise foi provocada por uma oração exclamativa com pronome:",
        "Quanto nos custou aprender essas lições sobre a convivência humana!",
        "Custou-nos muito aprender essas lições sobre a vida em comunidade.",
        "Aprenderemos essas lições sobre convivência na próxima semana.",
        "Temos aprendido lições valiosas com os livros da biblioteca.",
        "As lições foram ensinadas pelos professores com zelo profissional.",
        "Em frases exclamativas iniciadas por pronomes exclamativos ('quanto', 'como'), a próclise é obrigatória: 'Quanto nos custou!'."
    ),
    (
        38, "intermediario",
        "Na oração 'Fez o trabalho com dedicação, sentindo-se muito realizado', a ênclise ao gerúndio justifica-se por:",
        "O verbo no gerúndio não vir precedido da preposição em.",
        "O sujeito da oração principal ser um substantivo masculino.",
        "O pronome se estar no plural concordando com os trabalhos.",
        "A frase expressar uma causa física ligada à meteorologia.",
        "Haver uma palavra de sentido negativo oculta na narrativa.",
        "O gerúndio sem a preposição 'em' aceita perfeitamente a ênclise na norma padrão: 'sentindo-se'."
    ),
    (
        39, "intermediario",
        "Em 'Refiz a redação com calma', substituindo 'a redação' por pronome, a forma correta é:",
        "Refi-la com calma.",
        "Refiz-la com calma.",
        "Refiz-na com calma.",
        "Refi-na com calma.",
        "Refiz-a com calma.",
        "A forma verbal 'refiz' termina em Z; perde essa consoante e recebe o pronome -la: 'Refi-la'."
    ),
    (
        40, "intermediario",
        "Assinale a alternativa que apresenta colocação pronominal facultativa na norma culta:",
        "O professor nos orientou com zelo / O professor orientou-nos com zelo.",
        "Não nos orientou o professor / Não orientou-nos o professor com zelo.",
        "Tudo se acalmou na sala / Tudo acalmou-se na sala de aula da turma.",
        "Quem me chamou no recreio / Quem chamou-me no recreio da escola.",
        "Nunca nos disseram a verdade / Nunca disseram-nos a verdade dos fatos.",
        "Com sujeito explícito não atrativo ('O professor'), a colocação é facultativa: próclise ou ênclise ('nos orientou' ou 'orientou-nos')."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a colocação pronominal em: 'Não se realizarão os jogos escolares caso chova torrencialmente'.",
        "A próclise de 'se' é obrigatória devido à presença da palavra de sentido negativo 'não' antes do verbo no futuro.",
        "Há erro gramatical crasso, pois verbos no futuro exigem mesóclise obrigatória em qualquer circunstância sintática.",
        "A forma correta segundo o padrão culto deveria ser 'Não realizar-se-ão', preservando a mesóclise solene.",
        "O pronome oblíquo deveria vir em ênclise após a forma verbal do futuro simples por força da harmonia fonética.",
        "A presença da conjunção condicional caso atrai o pronome da oração anterior em próclise retrospectiva.",
        "A palavra negativa anula a mesóclise e exige a próclise.\n- **Etapa 1:** O verbo 'realizarão' está no futuro do presente, tempo que admitiria mesóclise em início de frase.\n- **Etapa 2:** O advérbio 'não' é palavra atrativa absoluta; logo, a próclise torna-se estritamente obrigatória: 'Não se realizarão'."
    ),
    (
        42, "dificil",
        "No período 'Terminada a apresentação, aproximou-se o jurado para tecer comentários', o uso da ênclise fundamenta-se em:",
        "A oração reduzida anterior terminar em vírgula, impedindo a próclise no início da oração seguinte.",
        "O verbo aproximar-se ser intransitivo e repelir qualquer tipo de pronome antes de seu radical.",
        "O substantivo jurado ser um nome próprio que exige o pronome oblíquo átono na posição enclítica.",
        "Tratar-se de uma oração subordinada adjetiva restritiva reduzida de gerúndio no padrão culto.",
        "Haver uma regra que proíbe o uso de pronomes reflexivos em orações com sujeito posposto.",
        "A pontuação impede o avanço proclítico do pronome.\n- **Etapa 1:** A oração inicial 'Terminada a apresentação' encerra-se com vírgula, marcando uma pausa sintática.\n- **Etapa 2:** Ao iniciar a oração principal após a pausa, é proibido o uso de próclise; a ênclise ('aproximou-se') torna-se obrigatória."
    ),
    (
        43, "dificil",
        "Avalie a correção culta de 'Haviam me informado sobre o cancelamento da reunião pedagógica':",
        "A frase é aceita na norma culta padrão, pois em locuções com particípio o pronome pode vir após o auxiliar.",
        "A construção é errada porque o pronome oblíquo deveria estar obrigatoriamente ligado por hífen ao particípio informado.",
        "O verbo haver deveria estar no singular por ser impessoal em tempos verbais compostos da voz ativa.",
        "A mesóclise era obrigatória entre o auxiliar e o particípio passado: 'Haviam-me-informado'.",
        "O pronome me deveria ser substituído pelo pronome reto eu para exercer a função sintática de sujeito.",
        "A colocação pronominal em tempos compostos com particípio é legítima.\n- **Etapa 1:** O particípio ('informado') nunca admite ênclise na norma culta ('informado-me' seria erro).\n- **Etapa 2:** O pronome pode posicionar-se livremente proclítico ao particípio ('me informado') ou enclítico ao auxiliar ('haviam-me informado')."
    ),
    (
        44, "dificil",
        "Em 'Muitos estudantes nos procuraram para esclarecer dúvidas', a colocação pronominal justifica-se por:",
        "O pronome indefinido 'muitos' atuar como termo atrativo que prescreve a próclise do pronome átono.",
        "O verbo procurar ser transitivo direto e rejeitar a ênclise antes de orações reduzidas no infinitivo.",
        "Tratar-se de uma frase optativa em que a intenção do narrador é expressar um anseio pedagógico.",
        "O substantivo estudantes concordar com a primeira pessoa do plural do pronome oblíquo nos.",
        "Haver elipse de uma conjunção integrante subordinativa substantiva no início do período simples.",
        "Pronomes indefinidos atuam como atratores de próclise.\n- **Etapa 1:** O termo 'muitos' é um pronome indefinido que funciona como sujeito da oração.\n- **Etapa 2:** Palavras indefinidas atraem compulsoriamente os pronomes oblíquos átonos, determinando a próclise: 'Muitos nos procuraram'."
    ),
    (
        45, "dificil",
        "Assinale a frase em que a colocação pronominal apresenta ERRO segundo a norma culta:",
        "Em se tratando de projetos coletivos, todos devem colaborar ativamente.",
        "Se não me engano, a palestra com o autor começará às quatorze horas.",
        "Dir-se-ia que a comunidade escolar alcançou plena harmonia nas ações.",
        "Os jovens não apresentaram-se no horário estipulado pela coordenação.",
        "Entregaram-me os relatórios com os resultados finais das pesquisas.",
        "A presença de palavra negativa proíbe a ênclise.\n- **Etapa 1:** A oração contém o advérbio de negação 'não' antes da forma verbal.\n- **Etapa 2:** Palavras negativas exigem próclise absoluta; a construção correta é 'Os jovens não se apresentaram'."
    ),
    (
        46, "dificil",
        "No fragmento 'Aquele foi o colégio onde me formei no Ensino Fundamental', a próclise deve-se a:",
        "O pronome relativo locativo 'onde' funcionar como palavra atrativa de próclise na oração adjetiva.",
        "O verbo formar-se ser pronominal obrigatório em orações que expressam conclusão escolar.",
        "A palavra colégio exigir a presença de pronome de primeira pessoa por razões estilísticas.",
        "Tratar-se de uma frase declarativa que rejeita qualquer tipo de ênclise em texto dissertativo.",
        "O pronome demonstrativo aquele atrair formas verbais flexionadas no pretérito imperfeito.",
        "Pronomes relativos atraem próclise no período composto.\n- **Etapa 1:** O termo 'onde' atua como pronome relativo que introduz oração subordinada adjetiva.\n- **Etapa 2:** Pronomes relativos são fatores gramaticais atrativos que exigem a próclise: 'onde me formei'."
    ),
    (
        47, "dificil",
        "Identifique a reescrita no padrão culto formal para a frase oral: 'Me disseram que você iria viajar amanhã':",
        "Disseram-me que você viajaria no dia seguinte.",
        "Me contaram que você viajaria no dia seguinte.",
        "Disseram-me que você vai viajar no dia seguinte.",
        "Dir-me-ão que você iria viajar amanhã cedo.",
        "A mim me disseram que você iria viajar amanhã.",
        "A norma culta exige ênclise inicial e correlação dos tempos verbais.\n- **Etapa 1:** Corrige-se a colocação pronominal no início de período empregando ênclise: 'Disseram-me'.\n- **Etapa 2:** Ajusta-se a correlação verbal ('viajaria') e a marca temporal para o padrão formal escrito ('no dia seguinte')."
    ),
    (
        48, "dificil",
        "Em 'A verdade é que nada ___ revelará durante a sessão solene', a forma adequada de preenchimento é:",
        "se (próclise pelo pronome indefinido de valor negativo nada).",
        "revelar-se-á (mesóclise por ser verbo flexionado no futuro).",
        "revelará-se (ênclise em verbo no tempo futuro do presente).",
        "se revelará-se (duplicação pronominal para conferir ênfase).",
        "a si (forma tônica reflexiva exigida por verbos declarativos).",
        "A palavra negativa anula a mesóclise do futuro.\n- **Etapa 1:** A oração contém o pronome indefinido negativo 'nada' antes do verbo no futuro do presente.\n- **Etapa 2:** O fator negativo atrai compulsoriamente o pronome oblíquo para a próclise: 'nada se revelará'."
    ),
    (
        49, "dificil",
        "Avalie o emprego do pronome em: 'Caso nos convoquem para a conferência, compareceremos pontualmente'.",
        "A próclise está correta por ser a conjunção condicional 'caso' uma palavra subordinativa atrativa.",
        "A frase é incorreta, pois a conjunção caso exige ênclise imediata na oração subordinada adverbial.",
        "A forma correta seria 'Caso convoquem-nos', mantendo a ênclise tradicional da norma gramatical.",
        "A mesóclise deveria ser empregada na oração principal: 'comparecer-nos-emos pontualmente'.",
        "O pronome nos deveria ser suprimido por exercer papel desnecessário no predicado verbal.",
        "Conjunções subordinativas atraem próclise.\n- **Etapa 1:** O conectivo 'caso' é conjunção subordinativa condicional que introduz oração adverbial.\n- **Etapa 2:** Toda conjunção subordinativa exerce força atrativa sobre os pronomes oblíquos átonos: 'Caso nos convoquem'."
    ),
    (
        50, "dificil",
        "No período 'Tudo quanto se disse na reunião permaneceu em sigilo ético', a colocação pronominal em 'se disse' justifica-se por:",
        "O pronome relativo indefinido 'quanto' atuar como fator de próclise na oração adjetiva.",
        "O verbo dizer ser transitivo indireto que rejeita ênclise em textos de caráter formal.",
        "Haver uma elipse de conjunção coordenativa conclusiva entre as duas orações do período.",
        "O pronome se atuar como sujeito simples da forma verbal no pretérito perfeito do indicativo.",
        "A palavra reunião atrair o pronome oblíquo por concordância fonética na oração.",
        "Pronomes relativos indefinidos atraem próclise.\n- **Etapa 1:** A palavra 'quanto' retoma o pronome indefinido 'tudo', atuando como pronome relativo indefinido.\n- **Etapa 2:** O pronome relativo exerce força atrativa que impõe a colocação proclítica: 'quanto se disse'."
    ),
    (
        51, "dificil",
        "Assinale a alternativa que apresenta a transformação correta de 'Ele fará a tarefa' com mesóclise e pronome átono:",
        "Ele far-la-á amanhã cedo no laboratório escolar.",
        "Ele fará-la amanhã cedo no laboratório escolar.",
        "Ele far-se-á amanhã cedo no laboratório escolar.",
        "Ele a far-la-á amanhã cedo no laboratório escolar.",
        "Ele a fará-la amanhã cedo no laboratório escolar.",
        "A mesóclise com pronomes o, a, os, as altera a consoante final do radical.\n- **Etapa 1:** O verbo 'fará' no futuro do presente divide-se para receber o pronome no meio: radical 'far-' + terminação '-á'.\n- **Etapa 2:** O radical terminado em R perde a consoante e recebe o pronome na forma '-la': 'far-la-á'."
    ),
    (
        52, "dificil",
        "Em 'A comissão não pretendia pronunciar-se sobre o ocorrido', a ênclise do pronome ao infinitivo é:",
        "Legítima, pois com verbo no infinitivo a ênclise é sempre permitida, mesmo com palavra negativa antes da locução.",
        "Incorreta, visto que a palavra de sentido negativo não exige a próclise antes do verbo auxiliar pretendia.",
        "Inaceitável na norma culta, devendo o pronome estar obrigatoriamente ligado por hífen ao auxiliar pretendia.",
        "Uma falha estilística grave que transforma a locução verbal em uma oração coordenada assindética.",
        "Permitida apenas se a frase estiver pontuada com ponto e vírgula antes do verbo no infinitivo.",
        "O infinitivo preserva a ênclise mesmo com fator negativo anterior.\n- **Etapa 1:** Embora haja a palavra negativa 'não', ela antecede a locução verbal como um todo.\n- **Etapa 2:** O verbo no infinitivo tem a particularidade de aceitar ênclise pronominal irrestrita na língua culta: 'pronunciar-se'."
    ),
    (
        53, "dificil",
        "Analise a sintaxe de: 'Oxalá a sorte nos sorria neste novo projeto educacional!'. A colocação em 'nos sorria' é:",
        "Próclise obrigatória provocada pela presença da palavra optativa oxalá, que expressa desejo.",
        "Ênclise facultativa que poderia ser convertida em 'sorria-nos' sem qualquer impacto gramatical.",
        "Mesóclise incompleta decorrente da forma verbal flexionada no presente do modo indicativo.",
        "Próclise errônea, pois a palavra sorte atua como sujeito simples e exige ênclise no padrão culto.",
        "Um caso de apócope pronominal em que a forma oblíqua perdeu a vogal tônica original.",
        "Palavras que exprimem desejo (frases optativas) atraem próclise.\n- **Etapa 1:** O termo 'oxalá' introduz uma oração optativa, externando o desejo de que algo positivo aconteça.\n- **Etapa 2:** Orações optativas comandam a próclise do pronome oblíquo átono na variedade padrão: 'nos sorria'."
    ),
    (
        54, "dificil",
        "Na oração 'Aqui se trabalha com afinco; ali, descansa-se com serenidade', a colocação dos pronomes explica-se por:",
        "Próclise em 'se trabalha' pelo advérbio sem pausa e ênclise em 'descansa-se' pela pausa marcada por vírgula.",
        "Mesóclise em ambas as orações coordenadas por expressarem ações cotidianas em contraste fático.",
        "Erro gramatical em ambas as construções por violarem a regra geral de início de período na língua culta.",
        "Ênclise obrigatória em ambos os verbos pelo fato de os advérbios serem termos acessórios dispensáveis.",
        "Próclise facultativa justificada pelo ritmo poético característico da prosa literária moderna.",
        "A pontuação rege o comportamento dos termos atrativos.\n- **Etapa 1:** Na primeira oração, o advérbio 'aqui' sem pausa atrai a próclise: 'Aqui se trabalha'.\n- **Etapa 2:** Na segunda oração, o advérbio 'ali' vem seguido de vírgula; a oração inicia após a pausa com ênclise: 'descansa-se'."
    ),
    (
        55, "dificil",
        "Qual reescrita apresenta colocação pronominal perfeita ao unir 'dar' no futuro do pretérito com 'te' e 'o' (contração 'to')?",
        "Dar-to-ia com satisfação se estivesse disponível na biblioteca.",
        "Daria-to com satisfação se estivesse disponível na biblioteca.",
        "Dar-te-ia-o com satisfação se estivesse disponível na biblioteca.",
        "Te daria com satisfação se estivesse disponível na biblioteca.",
        "Daria-te-o com satisfação se estivesse disponível na biblioteca.",
        "A contração dos pronomes 'te + o = to' insere-se em mesóclise no futuro do pretérito.\n- **Etapa 1:** Os pronomes 'te' (OI) e 'o' (OD) contraem-se na forma átona composta 'to'.\n- **Etapa 2:** Em início de frase com verbo no futuro do pretérito ('daria'), a mesóclise recebe a contração: 'Dar-to-ia'."
    ),
    (
        56, "dificil",
        "Em 'Jamais nos calaremos diante de arbitrariedades e injustiças', a posição de 'nos' justifica-se por:",
        "O advérbio de negação jamais exercer atração absoluta de próclise sobre o verbo no futuro.",
        "O verbo calar-se estar no futuro e exigir mesóclise obrigatória segundo a tradição gramatical.",
        "A palavra jamais admitir ênclise pronominal facultativa em textos de natureza jurídica solene.",
        "O pronome nos atuar como sujeito simples e direto da oração no modo imperativo afirmativo.",
        "Tratar-se de uma oração subordinada adjetiva explicativa pontuada por travessões duplos.",
        "A atração da palavra negativa sobrepuja o tempo futuro.\n- **Etapa 1:** O verbo 'calaremos' encontra-se no futuro do presente do modo indicativo.\n- **Etapa 2:** O advérbio 'jamais' impõe atração rigorosa e incondicional, convertendo a mesóclise em próclise: 'Jamais nos calaremos'."
    ),
    (
        57, "dificil",
        "Assinale a alternativa em que a presença da preposição 'em' antes de gerúndio define a próclise OBRIGATÓRIA:",
        "Em se aproximando o dia da prova, os alunos revisavam os resumos.",
        "Aproximando-se o dia da prova, os alunos revisavam os resumos.",
        "O dia da prova aproximava-se com rapidez durante a semana letiva.",
        "Os alunos iam se preparando com afinco para os exames finais.",
        "Eles tinham se preparado com muita antecedência para a avaliação.",
        "A locução 'em + gerúndio' prescreve próclise indiscutível.\n- **Etapa 1:** A construção 'em + gerúndio' expressa circunstância temporal com valor oracional subordinado.\n- **Etapa 2:** Nessa fórmula sintática fixa, o pronome oblíquo átono posiciona-se obrigatoriamente entre a preposição e o verbo: 'Em se aproximando'."
    ),
    (
        58, "dificil",
        "Avalie a frase: 'Poucos se interessaram pelo projeto de reciclagem'. A próclise de 'se' ocorre porque:",
        "O pronome indefinido 'poucos' exerce atração sobre o pronome oblíquo átono.",
        "O substantivo projeto é um termo regente que exige preposição associativa com.",
        "O verbo interessar-se é defectivo e não aceita ênclise no modo indicativo.",
        "A oração expressa uma lamentação que configura frase optativa na língua escrita.",
        "O pronome se atua como partícula apassivadora em voz passiva sintética formal.",
        "Pronomes indefinidos funcionam como ímãs sintáticos de próclise.\n- **Etapa 1:** A palavra 'poucos' pertence à classe dos pronomes indefinidos com sentido quantitativo restritivo.\n- **Etapa 2:** Pronomes indefinidos impõem a anteposição do pronome oblíquo ao verbo (próclise): 'Poucos se interessaram'."
    ),
    (
        59, "dificil",
        "Em 'Os documentos que nos enviaram foram protocolados no cartório', a colocação de 'nos' justifica-se por:",
        "O pronome relativo 'que' atuar como conectivo atrativo de próclise na oração adjetiva.",
        "A locução passiva foram protocolados atrair o pronome da oração antecedente no período.",
        "O substantivo documentos exigir a presença de pronome oblíquo plural no predicado.",
        "Haver uma regra de estilo clássico que proíbe o uso de ênclise em textos oficiais.",
        "O pronome relativo estar precedido de preposição acidental na estrutura do período.",
        "O pronome relativo atrai compulsoriamente o pronome oblíquo.\n- **Etapa 1:** Na oração adjetiva 'que nos enviaram', o termo 'que' é pronome relativo que retoma 'documentos'.\n- **Etapa 2:** Como todo pronome relativo na língua portuguesa, atua como fator obrigatório de próclise: 'que nos enviaram'."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a colocação pronominal e seus princípios sintáticos na língua padrão:",
        "A colocação pronominal orienta-se pela eufonia e regras gramaticais: próclise com palavras atrativas, ênclise após pausas e mesóclise com verbos no futuro sem atração.",
        "A próclise é proibida em qualquer oração subordinada, devendo o pronome vir sempre ligado por hífen ao verbo flexionado no tempo passado.",
        "O particípio aceita livremente a ênclise pronominal sempre que a frase expressar uma ação concluída no pretérito perfeito do modo indicativo.",
        "A mesóclise pode ser empregada em qualquer tempo verbal do modo subjuntivo, desde que a oração principal venha introduzida por conjunção concessiva.",
        "Em início de frase na norma culta escrita, a próclise com o pronome 'me' é recomendada por conferir humanização e fluidez à comunicação formal.",
        "A síntese abrange com fidelidade todas as diretrizes da colocação pronominal.\n- **Etapa 1:** A próclise prevalece diante de fatores atrativos (negação, advérbios sem vírgula, pronomes relativos/indefinidos/demonstrativos, conjunções subordinativas).\n- **Etapa 2:** A ênclise opera no início de frase ou após pausa, e a mesóclise reserva-se exclusivamente aos futuros do indicativo sem atração."
    ),
]

target_keys = ["a", "b", "c", "d", "e"] * 12

formatted_questions = []
for i, data in enumerate(questions_data):
    num, dif, stem, opt_correct, opt_w1, opt_w2, opt_w3, opt_w4, res = data
    target_key = target_keys[i]
    
    if num == 1:
        formatted_questions.append("## Nível Básico\n")
    elif num == 21:
        formatted_questions.append("## Nível Intermediário\n")
    elif num == 41:
        formatted_questions.append("## Nível Difícil\n")
        
    options = {}
    wrongs = [opt_w1, opt_w2, opt_w3, opt_w4]
    
    keys = ["a", "b", "c", "d", "e"]
    w_idx = 0
    for k in keys:
        if k == target_key:
            options[k] = opt_correct
        else:
            options[k] = wrongs[w_idx]
            w_idx += 1
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP06, EF08LP08, EF08LP13 | dificuldade: {dif} | objeto: Colocação Pronominal: Próclise, Ênclise e Mesóclise -->\n"
    q_str += f"**Questão {num:02d}** ({dif.capitalize()}): {stem}\n\n"
    for k in ["a", "b", "c", "d", "e"]:
        q_str += f"{k}) {options[k]}\n"
    q_str += f"\n> **Gabarito:** {target_key.upper()}\n"
    q_str += f">\n> **Resolução:** {res}\n\n---\n"
    formatted_questions.append(q_str)

full_content = header + "\n".join(formatted_questions) + """
## Referências Bibliográficas

1. BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
3. CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. São Paulo: Contexto, 2010.
4. CEGALLA, Domingos Paschoal. *Novíssima Gramática da Língua Portuguesa*. 48. ed. São Paulo: Companhia Editora Nacional, 2008.
5. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 05!")
