# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 19: Sintaxe de Concordância Verbal e Nominal
Ensino Médio - Língua Portuguesa - Volume Único
Gabarito balanceado: exatamente 12 A, 12 B, 12 C, 12 D, 12 E (Total: 60 questões)
"""

import os
import re
import sys
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Lista de 60 questões atômicas no padrão exato
questoes = [
    # -------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20)
    # -------------------------------------------------------------
    {
        "id": "q01",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Observe a oração: 'O grupo de estudantes dedicados apresentou o trabalho no prazo previsto.' A concordância do verbo 'apresentou' no singular justifica-se porque:",
        "alternativas": {
            "a": "concorda estritamente com o núcleo singular do sujeito simples, que é o substantivo 'grupo'.",
            "b": "estabelece harmonia atrativa com o adjunto adnominal 'estudantes dedicados'.",
            "c": "trata-se de uma oração sem sujeito em que o verbo permanece impessoal na terceira pessoa.",
            "d": "o predicado é nominal e exige concordância com o substantivo feminino prazo.",
            "e": "o pronome relativo implícito obriga a flexão verbal no pretérito singular."
        },
        "gabarito": "a",
        "resolucao": "Pela regra básica de concordância verbal, o verbo concorda em número e pessoa com o núcleo do sujeito. Como o núcleo de 'O grupo de estudantes dedicados' é o substantivo singular 'grupo', o verbo flexiona-se na 3ª pessoa do singular ('apresentou')."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Quanto à concordância nominal de adjetivo anteposto a múltiplos substantivos, assinale a alternativa que atende às normas da língua padrão.",
        "alternativas": {
            "a": "Encontramos fechada a porta e os portões dos fundos da escola após as aulas.",
            "b": "O professor escolheu excelentes livros e artigos para a pesquisa escolar.",
            "c": "Estavam vazia as salas de aula e os corredores durante as férias de julho.",
            "d": "Foram cancelado a reunião pedagógica e o conselho de classe bimestral.",
            "e": "Permaneceu deserto as bibliotecas e os laboratórios de informática."
        },
        "gabarito": "b",
        "resolucao": "Quando o adjetivo precede substantivos coordenados, concorda obrigatoriamente com o substantivo mais próximo. Com 'livros' (masculino plural), a forma correta é 'excelentes livros e artigos'."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "O verbo 'haver', no sentido de existir ou acontecer, comporta-se como verbo impessoal. Assinale a frase que respeita essa regra clássica da norma culta.",
        "alternativas": {
            "a": "Houve várias dúvidas durante a explicação do professor no laboratório.",
            "b": "Houveram várias dúvidas durante a explicação do professor no laboratório.",
            "c": "Haviam muitos alunos aguardando o início da palestra no auditório central.",
            "d": "Hão de haver momentos oportunos para o diálogo entre pais e coordenadores.",
            "e": "Devem haver soluções imediatas para a conservação das quadras esportivas."
        },
        "gabarito": "a",
        "resolucao": "Empregado na acepção de existir ou ocorrer, o verbo 'haver' é impessoal, não possui sujeito gramatical e deve permanecer invariavelmente na 3ª pessoa do singular ('Houve várias dúvidas')."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "No que diz respeito ao verbo 'fazer' indicando tempo decorrido, assinale a opção que apresenta a flexão correta.",
        "alternativas": {
            "a": "Fazem dois anos que a nova sede da biblioteca comunitária foi inaugurada.",
            "b": "Faz dois anos que a nova sede da biblioteca comunitária foi inaugurada.",
            "c": "Vão fazer cinco meses que os alunos iniciaram o projeto de robótica.",
            "d": "Faziam três semanas que as aulas haviam começado na instituição.",
            "e": "Devem fazer dez dias que os certificados digitais foram expedidos."
        },
        "gabarito": "b",
        "resolucao": "Na indicação de tempo decorrido, 'fazer' atua como verbo impessoal, fixando-se na 3ª pessoa do singular ('Faz dois anos'). Em locuções verbais, transfere essa impessoalidade para o verbo auxiliar ('Vai fazer cinco meses')."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Identifique a alternativa em que a palavra 'bastante' funciona como pronome adjetivo e concorda corretamente em número com o substantivo associado.",
        "alternativas": {
            "a": "Os professores apresentaram bastantes argumentos favoráveis ao projeto pedagógico.",
            "b": "Os alunos estavam bastantes empolgados com o campeonato de atletismo escolar.",
            "c": "Elas falaram bastantes verdades sobre as dificuldades enfrentadas na pesquisa.",
            "d": "Compramos bastante materiais didáticos para distribuir entre os novos alunos.",
            "e": "Tivemos bastantes paciência durante a contagem dos votos da comissão eleitoral."
        },
        "gabarito": "a",
        "resolucao": "Quando equivale a 'muitos/muitas' e acompanha um substantivo ('argumentos'), 'bastante' atua como pronome adjetivo indefinido e deve concordar em número: 'bastantes argumentos'."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "As expressões de polidez e documentação formal seguem regras estritas. Assinale a frase redigida segundo a norma padrão.",
        "alternativas": {
            "a": "A aluna respondeu 'muito obrigada' e anexou a ficha de inscrição devidamente preenchida.",
            "b": "A aluna respondeu 'muito obrigado' e anexou a ficha de inscrição devidamente preenchida.",
            "c": "Seguem anexo os documentos comprobatórios exigidos pelo edital de seleção do grêmio.",
            "d": "Elas mesmas disseram 'muito obrigado' ao receberem os diplomas de honra ao mérito.",
            "e": "A declaração de matrícula segue em anexa ao e-mail enviado pela secretaria escolar."
        },
        "gabarito": "a",
        "resolucao": "O adjetivo 'obrigado' concorda em gênero com quem fala ('obrigada', para mulheres). A locução 'em anexo' é invariável, mas o termo direto adjetivo 'anexo' flexiona-se ('ficha anexa', 'documentos anexos')."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na construção com predicativos nominais que indicam proibição ou necessidade, assinale a opção correta.",
        "alternativas": {
            "a": "É proibida a entrada de pessoas sem crachá de identificação no setor pedagógico.",
            "b": "É proibido a entrada de pessoas sem crachá de identificação no setor pedagógico.",
            "c": "É proibida entrada de visitantes não autorizados após as dezoito horas.",
            "d": "É necessário paciência redobrada durante as semanas de exames vestibulares.",
            "e": "É bom a disciplina constante para alcançar metas no ensino de ciências."
        },
        "gabarito": "a",
        "resolucao": "Com artigo determinante antes do substantivo ('a entrada'), o adjetivo predica em gênero feminino: 'É proibida a entrada'. Sem artigo determinante, permanece no masculino/neutro: 'É proibido entrada'."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "A respeito do vocábulo 'meio', quando empregado como advérbio modificador de adjetivo, assinale a oração correta.",
        "alternativas": {
            "a": "A jovem sentia-se meia apreensiva diante das perguntas difíceis da banca.",
            "b": "A jovem sentia-se meio apreensiva diante das perguntas difíceis da banca.",
            "c": "As janelas do anfiteatro ficaram meias abertas durante todo o intervalo.",
            "d": "Elas chegaram ao evento esportivo às meio-dia e meia com bastante energia.",
            "e": "As portas da diretoria encontravam-se meias fechadas para a reunião de pais."
        },
        "gabarito": "b",
        "resolucao": "Com sentido de 'um pouco', 'meio' desempenha papel de advérbio de intensidade, sendo palavra gramaticalmente invariável: 'meio apreensiva'."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "A palavra 'menos' possui caráter morfossintático invariável na língua portuguesa. Assinale a frase que respeita essa regra.",
        "alternativas": {
            "a": "Havia menos alunas inscritas na oficina de xadrez do que na oficina de dança.",
            "b": "Havia menas alunas inscritas na oficina de xadrez do que na oficina de dança.",
            "c": "Registramos menas desistências neste semestre em comparação com o ano anterior.",
            "d": "Elas pediram menas tarefas de casa para poderem preparar o festival literário.",
            "e": "Tivemos menas reclamações sobre as refeições servidas no refeitório comunitário."
        },
        "gabarito": "a",
        "resolucao": "A palavra 'menos' é pronome indefinido invariável. A flexão 'menas' não é admitida na norma culta padrão da língua portuguesa."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na indicação de horas com o verbo de ligação 'ser', a concordância realiza-se com o numeral predicativo. Assinale a frase correta.",
        "alternativas": {
            "a": "Já é três horas da tarde e as atividades complementares ainda não terminaram.",
            "b": "Já são três horas da tarde e as atividades complementares ainda não terminaram.",
            "c": "Bateu quatro horas no relógio da praça matriz durante o início do ensaio.",
            "d": "Deu duas horas o sino da capela antes do fechamento dos portões principais.",
            "e": "Soou cinco horas o despertador do alojamento dos atletas do grêmio."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'ser' na indicação de horas concorda diretamente com o número expresso: 'são três horas', 'é uma hora'. Verbos como bater e dar concordam com as horas ou com o sujeito expresso."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com sujeito constituído por expressão partitiva singular acompanhada de adjunto adnominal no singular, assinale a frase correta.",
        "alternativas": {
            "a": "A maior parte da torcida comemorou a vitória com entusiasmo nas arquibancadas.",
            "b": "A maior parte da torcida comemoraram a vitória com entusiasmo nas arquibancadas.",
            "c": "Grande parte do público aplaudiram os palestrantes após o encerramento da mesa.",
            "d": "Metade do elenco faltaram ao ensaio geral do espetáculo teatral da escola.",
            "e": "Uma parcela da diretoria votaram favoravelmente à ampliação do laboratório."
        },
        "gabarito": "a",
        "resolucao": "Com núcleo partitivo no singular ('parte') e termo especificador também no singular ('da torcida'), a concordância do verbo faz-se compulsoriamente na 3ª pessoa do singular: 'comemorou'."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Em relação aos pronomes de tratamento, a concordância verbal e pronominal realiza-se na terceira pessoa. Assinale a opção correta.",
        "alternativas": {
            "a": "Vossa Excelência comunicastes vossa decisão ao colegiado de professores da universidade.",
            "b": "Vossa Excelência comunicou sua decisão ao colegiado de professores da universidade.",
            "c": "Vossa Senhoria deveríeis comparecer à sessão inaugural do congresso estudantil.",
            "d": "Vossa Magnificência aprovaste os novos projetos de extensão comunitária da faculdade.",
            "e": "Vossa Eminência sabeis que todos os relatórios foram catalogados no setor geral."
        },
        "gabarito": "b",
        "resolucao": "Os pronomes de tratamento dirigem-se à pessoa com quem se fala (2ª pessoa), mas gramaticalmente impõem concordância na 3ª pessoa do singular com pronomes possessivos de 3ª pessoa: 'comunicou sua decisão'."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Quando um adjetivo sucede substantivos de gêneros distintos, a concordância canônica pode realizar-se no masculino plural. Assinale a frase que retrata essa regra.",
        "alternativas": {
            "a": "O artista plástico comprou tela e cavalete importados para o ateliê comunitário.",
            "b": "O artista plástico comprou tela e cavalete importadas para o ateliê comunitário.",
            "c": "A comissão vistoriou arquivo e certidão guardada no cofre da tesouraria central.",
            "d": "O pesquisador analisou planta e mineral raros com microscópios de alta definição.",
            "e": "A professora indicou romance e crônica premiada para o vestibular unificado."
        },
        "gabarito": "a",
        "resolucao": "Ao qualificar substantivos de gêneros diferentes ('tela' - feminino; 'cavalete' - masculino), o adjetivo posposto pode concordar no masculino plural abrangendo os dois elementos: 'importados'."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na voz passiva com verbo auxiliar 'ser', o particípio concorda em gênero e número com o sujeito paciente. Assinale a alternativa correta.",
        "alternativas": {
            "a": "As candidatas foram aprovadas com louvor no concurso de bolsas da escola.",
            "b": "As candidatas foi aprovada com louvor no concurso de bolsas da escola.",
            "c": "As candidatas foram aprovado com louvor no concurso de bolsas da escola.",
            "d": "Os formulários de inscrição foi recebido pela secretária de plantão matutino.",
            "e": "A nova diretriz pedagógica foram homologadas pelo conselho municipal de ensino."
        },
        "gabarito": "a",
        "resolucao": "O particípio 'aprovadas' concorda em gênero (feminino) e número (plural) com o sujeito paciente 'As candidatas', e o verbo auxiliar 'foram' flexiona-se na 3ª pessoa do plural."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com a locução quantitativa 'cerca de', o verbo concorda com o numeral que a sucede. Assinale a opção que ilustra essa correspondência.",
        "alternativas": {
            "a": "Cerca de trinta alunos participaram da maratona matemática de primavera.",
            "b": "Cerca de trinta alunos participou da maratona matemática de primavera.",
            "c": "Perto de cinquenta famílias recebeu os kits de material escolar doados.",
            "d": "Mais de cem cidadãos compareceu ao plenário da câmara dos vereadores.",
            "e": "Menos de vinte pessoas assistiu à pré-estreia do filme no cinema local."
        },
        "gabarito": "a",
        "resolucao": "Em expressões como 'cerca de' ou 'perto de', o verbo orienta sua flexão pelo número que sucede a locução. Com 'trinta alunos', o verbo deve ir para o plural: 'participaram'."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "O termo 'mesmo', quando empregado como pronome demonstrativo com valor de 'próprio', flexiona-se regularmente. Assinale a frase correta.",
        "alternativas": {
            "a": "As alunas mesmas organizaram a apresentação de dança para o encerramento do ano.",
            "b": "As alunas mesmo organizaram a apresentação de dança para o encerramento do ano.",
            "c": "Eles mesmo tomaram a iniciativa de limpar a praça em frente ao colégio modelo.",
            "d": "A própria coordenadora mesmo fez questão de parabenizar os atletas vencedores.",
            "e": "Nós mesmo providenciamos os microfones e as caixas de som para o evento musical."
        },
        "gabarito": "a",
        "resolucao": "Quando equivale a 'próprio', 'mesmo' é pronome demonstrativo adjetivo e deve concordar em gênero e número com a palavra modificada: 'as alunas mesmas'."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Em orações com porcentagem não acompanhada de substantivo especificador, o verbo concorda com o número expresso. Assinale a alternativa correta.",
        "alternativas": {
            "a": "Apenas 1% respondeu afirmativamente à enquete virtual promovida pelo grêmio.",
            "b": "Apenas 1% responderam afirmativamente à enquete virtual promovida pelo grêmio.",
            "c": "Mais de 20% absteve-se de registrar voto na consulta popular municipal.",
            "d": "Exatamente 15% faltou à primeira chamada da prova de nivelamento de inglês.",
            "e": "Cerca de 2% compareceu antes da abertura oficial dos portões do colégio."
        },
        "gabarito": "a",
        "resolucao": "Sem substantivo especificador, a concordância verbal é feita diretamente com o valor numérico expresso: '1% respondeu' (singular); '20% abstiveram-se' (plural)."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Quando o sujeito composto antecede o predicado, a norma padrão impõe a concordância no plural. Assinale a frase que respeita essa diretriz.",
        "alternativas": {
            "a": "A determinação do jovem e o apoio familiar garantiram sua entrada no curso superior.",
            "b": "A determinação do jovem e o apoio familiar garantiu sua entrada no curso superior.",
            "c": "O esforço individual e a dedicação constante conduziu o aluno à premiação estadual.",
            "d": "A clareza do texto e a precisão dos cálculos impressionou a banca avaliadora.",
            "e": "O canto dos pássaros e o murmúrio da fonte acalmava os visitantes do parque."
        },
        "gabarito": "a",
        "resolucao": "Com sujeito composto anteposto ligado pela conjunção aditiva 'e' ('A determinação... e o apoio...'), o verbo flexiona-se obrigatoriamente na terceira pessoa do plural: 'garantiram'."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Identifique a oração em que a concordância verbal é guiada com precisão pelo núcleo do sujeito simples, a despeito de termos intercalados.",
        "alternativas": {
            "a": "A coletânea de artigos científicos e teses universitárias orienta o trabalho do grupo.",
            "b": "A coletânea de artigos científicos e teses universitárias orientam o trabalho do grupo.",
            "c": "A remessa de livros didáticos e dicionários ilustrados chegaram no início da tarde.",
            "d": "O pacote de benefícios sociais e bolsas de estudo melhoraram as condições dos alunos.",
            "e": "O arquivo de documentos raros e cartas manuscritas foram restaurados pelo museu."
        },
        "gabarito": "a",
        "resolucao": "O sujeito tem como único núcleo o substantivo singular 'coletânea'. Os termos preposicionados subsequentes atuam apenas como adjuntos adnominais, exigindo o verbo no singular: 'orienta'."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Assinale a frase em que a concordância entre o pronome indefinido e o verbo segue o padrão clássico da norma culta.",
        "alternativas": {
            "a": "Nenhum dos competidores reclamou das notas atribuídas pelos juízes do torneio.",
            "b": "Nenhum dos competidores reclamaram das notas atribuídas pelos juízes do torneio.",
            "c": "Cada um dos participantes trouxeram seus próprios materiais para a oficina prática.",
            "d": "Algum dos convidados especiais trouxeram presentes para as crianças do abrigo?",
            "e": "Qualquer dos membros da equipe sabiam responder às indagações da imprensa local."
        },
        "gabarito": "a",
        "resolucao": "O pronome indefinido 'nenhum' está no singular, funcionando como núcleo pronominal do sujeito. Pelo padrão normativo formal, o verbo mantém-se na 3ª pessoa do singular: 'reclamou'."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com verbos transitivos indiretos associados à partícula 'se', o sujeito é indeterminado e o verbo permanece no singular. Assinale a frase que respeita essa regra.",
        "alternativas": {
            "a": "Precisa-se de especialistas em sustentabilidade para o comitê ambiental municipal.",
            "b": "Precisam-se de especialistas em sustentabilidade para o comitê ambiental municipal.",
            "c": "Tratam-se de propostas inovadoras para a melhoria do transporte metropolitano.",
            "d": "Confiam-se em soluções de curto prazo para resolver dilemas estruturais antigos.",
            "e": "Apelam-se para medidas disciplinares mais enérgicas no ambiente acadêmico."
        },
        "gabarito": "a",
        "resolucao": "O verbo 'precisar' rege preposição 'de', sendo transitivo indireto. A partícula 'se' atua como índice de indeterminação do sujeito, mantendo o verbo obrigatoriamente na 3ª pessoa do singular: 'Precisa-se'."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na voz passiva sintética, o verbo transitivo direto acompanhado da partícula apassivadora 'se' concorda com o sujeito paciente. Assinale a opção correta.",
        "alternativas": {
            "a": "Construíram-se novos laboratórios de pesquisa durante a modernização do campus.",
            "b": "Construiu-se novos laboratórios de pesquisa durante a modernização do campus.",
            "c": "Aluga-se salas comerciais equipadas para profissionais liberais no centro.",
            "d": "Vende-se apostilas e livros antigos a preços simbólicos no bazar beneficente.",
            "e": "Identificou-se falhas graves nos relatórios contábeis da diretoria anterior."
        },
        "gabarito": "a",
        "resolucao": "Na oração, 'novos laboratórios de pesquisa' atua como sujeito paciente plural da oração passiva sintética com 'se', exigindo a flexão do verbo transitivo direto no plural: 'Construíram-se'."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Diante de expressões partitivas seguidas de substantivo plural ('a maioria dos cidadãos'), a norma culta admite dupla concordância. Assinale a alternativa que fundamenta essa regra.",
        "alternativas": {
            "a": "É legítima a concordância gramatical com o núcleo ('aprovou') ou a concordância atrativa com o especificador ('aprovaram').",
            "b": "Apenas a forma plural é aceita pelos manuais acadêmicos contemporâneos de redação oficial.",
            "c": "O uso do verbo no plural é considerado desvio grosseiro na avaliação de redação do ENEM.",
            "d": "A concordância no singular só se aplica se a expressão partitiva vier antecedida de preposição.",
            "e": "O verbo deve figurar compulsoriamente no pretérito imperativo do modo subjuntivo."
        },
        "gabarito": "a",
        "resolucao": "Com expressões partitivas seguidas de adjunto no plural ('a maioria dos...', 'parte dos...'), é facultativa a concordância lógica com o núcleo singular ('aprovou') ou a concordância atrativa com o especificador plural ('aprovaram')."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na concordância de numeral percentual acompanhado de especificador substantivo, assinale a oração que exemplifica a atração pelo termo especificador singular.",
        "alternativas": {
            "a": "Cerca de 20% da safra agrícola foi perdida em virtude da estiagem prolongada.",
            "b": "Cerca de 20% da safra agrícola foram perdidas em virtude da estiagem prolongada.",
            "c": "Apenas 1% dos candidatos inscritos faltou ao primeiro dia da avaliação geral.",
            "d": "Mais de 30% dos eleitores confirmou seu voto na urna eletrônica biométrica.",
            "e": "Exatamente 40% dos presentes votou favoravelmente ao novo regulamento interno."
        },
        "gabarito": "a",
        "resolucao": "Embora a porcentagem '20%' seja plural, a atração pelo substantivo coletivo singular 'da safra agrícola' torna a forma no singular ('foi perdida') plenamente canônica e recomendada."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com topônimos plurais, a presença do artigo define a flexão verbal. Assinale a alternativa que aplica essa regra com exatidão.",
        "alternativas": {
            "a": "Os Estados Unidos lideraram a conferência internacional sobre mudanças climáticas.",
            "b": "Os Estados Unidos liderou a conferência internacional sobre mudanças climáticas.",
            "c": "Minas Gerais produzem cafés especiais premiados em competições internacionais.",
            "d": "Campinas registraram expansão acelerada nos parques tecnológicos industriais.",
            "e": "As Alagoas surpreende os viajantes com paisagens naturais de rara beleza."
        },
        "gabarito": "a",
        "resolucao": "Topônimos plurais antecedidos de artigo ('Os Estados Unidos') impõem verbo no plural ('lideraram'). Sem artigo ('Minas Gerais', 'Campinas'), o verbo permanece no singular ('Minas Gerais produz')."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Quando o sujeito composto reúne pessoas gramaticais diferentes (1ª, 2ª e 3ª pessoas), há uma ordem de prioridade. Assinale a frase correta.",
        "alternativas": {
            "a": "Eu, meu irmão e nossos amigos planejaremos uma viagem de estudos ao litoral.",
            "b": "Eu, meu irmão e nossos amigos planejarão uma viagem de estudos ao litoral.",
            "c": "Tu e teus colegas preparou com dedicação os cartazes da campanha solidária.",
            "d": "Ele e eu organizou a divisão das equipes para a gincana esportiva escolar.",
            "e": "Vós e vossos assistentes definiram as regras gerais do novo regulamento."
        },
        "gabarito": "a",
        "resolucao": "A primeira pessoa ('eu') tem prevalência sobre as demais. A soma de 'eu + meu irmão + amigos' corresponde a 'nós', demandando o verbo na 1ª pessoa do plural: 'planejaremos'."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com sujeito composto posposto ao verbo, assinale a opção que ilustra a concordância atrativa com o primeiro núcleo singular.",
        "alternativas": {
            "a": "Faltou coragem e recursos financeiros para concluir as obras de restauração.",
            "b": "Faltaram coragem e recursos financeiros para concluir as obras de restauração.",
            "c": "Compareceram o diretor geral e os coordenadores pedagógicos ao auditório nobre.",
            "d": "Chegaram a diretora e os novos professores para o início das jornadas pedagógicas.",
            "e": "Surgiram a dúvida e as incertezas após o anúncio da comissão de avaliação."
        },
        "gabarito": "a",
        "resolucao": "Posposto ao verbo, o sujeito composto admite tanto o plural geral ('Faltaram') quanto a concordância atrativa com o núcleo mais contíguo ('Faltou coragem'). A alternativa 'a' exemplifica a forma atrativa."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Quando os núcleos do sujeito composto são ligados pela conjunção 'ou' com sentido de exclusão mútua, a flexão verbal deve ser singular. Assinale a frase correta.",
        "alternativas": {
            "a": "Mariana ou Patrícia assumirá a liderança oficial da equipe na disputa regional.",
            "b": "Mariana ou Patrícia assumirão a liderança oficial da equipe na disputa regional.",
            "c": "O vento forte ou a tempestade destelharam os galpões de armazenamento da fazenda.",
            "d": "A música clássica ou o teatro estimulam a sensibilidade artística dos jovens.",
            "e": "O diálogo constante ou a mediação pacífica previnem conflitos na convivência diária."
        },
        "gabarito": "a",
        "resolucao": "Como apenas uma pessoa pode ocupar a liderança da equipe, a conjunção 'ou' expressa exclusão mútua, impondo a concordância do verbo no singular: 'assumirá'."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Quando o sujeito composto vem sintetizado por um pronome indefinido ('nada', 'tudo', 'ninguém'), assinale a alternativa com a concordância adequada.",
        "alternativas": {
            "a": "Críticas ácidas, vaias da plateia, desânimo geral, nada abalou sua autoconfiança.",
            "b": "Críticas ácidas, vaias da plateia, desânimo geral, nada abalaram sua autoconfiança.",
            "c": "Planilhas, relatórios impressos, anotações avulsas, tudo estavam espalhados no chão.",
            "d": "Colegas de turma, vizinhos do condomínio, parentes próximos, ninguém compareceram.",
            "e": "Promessas vãs, discursos inflamados, apelos emotivos, nada comoveram o magistrado."
        },
        "gabarito": "a",
        "resolucao": "O aposto ou pronome sintetizador 'nada' atrai e centraliza a concordância verbal na 3ª pessoa do singular ('abalou'), resumindo a pluralidade dos termos anteriores."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "O verbo de ligação 'ser' apresenta peculiaridades normativas. Assinale a opção que demonstra a concordância canônica com o predicativo do sujeito no plural.",
        "alternativas": {
            "a": "A infância do escritor foram apenas memórias afetuosas e brincadeiras no campo.",
            "b": "A infância do escritor foi apenas memórias afetuosas e brincadeiras no campo.",
            "c": "Tudo na antiga residência da família era recordações de tempos memoráveis.",
            "d": "Aquilo no céu escuro era os faróis potentes do helicóptero de resgate da polícia.",
            "e": "O principal problema da cidadezinhazinha foi as enchentes repentinas de verão."
        },
        "gabarito": "a",
        "resolucao": "Sendo o sujeito singular nome de coisa ('A infância') e o predicativo um substantivo no plural ('memórias'), a norma clássica recomenda a flexão do verbo 'ser' no plural com o predicativo: 'foram memórias'."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na locução 'um dos que', a concordância do verbo no plural é frequente e respaldada por autores consagrados. Assinale a justificativa dessa escolha sintática.",
        "alternativas": {
            "a": "O verbo no plural ressalta a integração do indivíduo a um grupo ou classe que compartilha a ação.",
            "b": "O pronome indefinido 'um' atua como numeral cardinal invariável e dispensa concordâncias.",
            "c": "A flexão plural decorre de uma anomalia linguística que deve ser eliminada dos textos cultos.",
            "d": "O conectivo comparativo 'que' obriga a conjugação no modo subjuntivo hipotético.",
            "e": "O sujeito oracional é absorvido pela oração subordinada adverbial conformativa."
        },
        "gabarito": "a",
        "resolucao": "Em estruturas do tipo 'um dos que [fizeram]', o pronome relativo reporta-se ao antecedente plural ('dos que'), situando o sujeito no coletivo e justificando a concordância verbal no plural."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com o pronome relativo 'quem', o verbo pode concordar na 3ª pessoa do singular ou com o antecedente. Assinale a frase que exemplifica a concordância na 3ª pessoa do singular.",
        "alternativas": {
            "a": "Fomos nós quem organizou a feira cultural de encerramento do primeiro semestre.",
            "b": "Fomos nós quem organizamos a feira cultural de encerramento do primeiro semestre.",
            "c": "Fui eu que preparei todas as tabelas estatísticas apresentadas aos professores.",
            "d": "Foste tu que assumiste a coordenação do time de voleibol no campeonato estadual.",
            "e": "Foram eles que participaram voluntariamente do mutirão ecológico no bosque."
        },
        "gabarito": "a",
        "resolucao": "Regido pelo pronome relativo 'quem', o verbo pode concordar na 3ª pessoa do singular ('quem organizou'), modalidade tradicional amplamente referendada pelos gramáticos prescritivos."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "A expressão 'haja vista' é preferencialmente invariável na redação formal contemporânea. Assinale a opção que adota essa recomendação padrão.",
        "alternativas": {
            "a": "Os jovens demonstraram alto rendimento, haja vista os resultados obtidos nas provas.",
            "b": "Os jovens demonstraram alto rendimento, hajam vista os resultados obtidos nas provas.",
            "c": "Os jovens demonstraram alto rendimento, haja vistas os resultados obtidos nas provas.",
            "d": "Os jovens demonstraram alto rendimento, hajam vistas aos resultados obtidos nas provas.",
            "e": "Os jovens demonstraram alto rendimento, hajas vista os resultados obtidos nas provas."
        },
        "gabarito": "a",
        "resolucao": "A locução cristalizada 'haja vista' (com sentido de 'veja-se' ou 'considere-se') é preferencialmente tratada como invariável no padrão culto formal contemporâneo."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Assinale a alternativa em que a palavra 'alerta' foi empregada na forma adverbial invariável recomendada pela gramática normativa clássica.",
        "alternativas": {
            "a": "Os seguranças do evento mantiveram-se alerta durante toda a madrugada de festa.",
            "b": "Os seguranças do evento mantiveram-se alertas durante toda a madrugada de festa.",
            "c": "As equipes médicas estavam alertas para atender aos chamados de urgência da cidade.",
            "d": "Ficamos alertas assim que o alarme do laboratório disparou no corredor central.",
            "e": "Os moradores da serra permaneceram alertas diante da intensidade da tempestade."
        },
        "gabarito": "a",
        "resolucao": "Na prescrição gramatical tradicional, 'alerta' é originariamente um advérbio de modo ('em estado de vigília'), devendo manter-se invariável: 'mantiveram-se alerta'."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Em locuções verbais cujo verbo principal é o impessoal 'haver', a impessoalidade transmite-se ao verbo auxiliar. Assinale a opção correta.",
        "alternativas": {
            "a": "Deve haver soluções criativas para reaproveitar a água da chuva no colégio.",
            "b": "Devem haver soluções criativas para reaproveitar a água da chuva no colégio.",
            "c": "Podem haver divergências de opinião entre os debatedores do seminário jovem.",
            "d": "Costumam haver homenagens aos formandos nas semanas que antecedem o baile.",
            "e": "Vão haver mudanças profundas nas diretrizes de segurança digital da escola."
        },
        "gabarito": "a",
        "resolucao": "O verbo auxiliar 'dever' assume a impessoalidade do verbo principal 'haver' (no sentido de existir), mantendo toda a locução na 3ª pessoa do singular: 'Deve haver soluções'."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Quando um predicativo qualifica sujeito composto de gêneros gramaticais distintos, assinale a opção com concordância formal irrepreensível.",
        "alternativas": {
            "a": "O coordenador e a orientadora estavam atentos aos relatos apresentados pela turma.",
            "b": "O coordenador e a orientadora estavam atentas aos relatos apresentados pela turma.",
            "c": "O jovem estudante e a nova professora pareciam cansada ao final do seminário.",
            "d": "O livro didático e a cartilha educativa foram consideradas indispensáveis.",
            "e": "O memorial de projetos e a ata da sessão permaneceram arquivada na biblioteca."
        },
        "gabarito": "a",
        "resolucao": "Composto por substantivos de gêneros diferentes ('coordenador' - masculino; 'orientadora' - feminino), o sujeito composto exige o predicativo no plural masculino: 'estavam atentos'."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na concordância de datas sem a palavra expressa 'dia', o verbo 'ser' concorda diretamente com o numeral. Assinale a oração correta.",
        "alternativas": {
            "a": "Hoje são sete de setembro, marco comemorativo da independência do Brasil.",
            "b": "Hoje é sete de setembro, marco comemorativo da independência do Brasil.",
            "c": "Hoje são dia sete de setembro, marco comemorativo da independência do Brasil.",
            "d": "Amanhã é doze de outubro e todas as instituições de ensino estarão fechadas.",
            "e": "Ontem foram dia vinte de novembro e realizamos palestras sobre igualdade racial."
        },
        "gabarito": "a",
        "resolucao": "Sem o substantivo 'dia' expresso antes da data, o verbo de ligação 'ser' flexiona-se em harmonia com o número ordinal/cardinal dos dias: 'Hoje são sete de setembro'."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com sujeitos compostos ligados pela estrutura correlativa 'tanto... quanto', assinale a frase que adota a concordância no plural recomendada.",
        "alternativas": {
            "a": "Tanto o professor quanto a aluna apoiaram a proposta de reforma do grêmio escolar.",
            "b": "Tanto o professor quanto a aluna apoiou a proposta de reforma do grêmio escolar.",
            "c": "Não apenas a física mas também a química exige muita disciplina e dedicação contínua.",
            "d": "Tanto a perseverança como o talento garantiu o troféu aos finalistas do sarau lírico.",
            "e": "Não só a leitura diária como a redação frequente aprimorou o vocabulário do jovem."
        },
        "gabarito": "a",
        "resolucao": "A locução correlativa aditiva 'tanto... quanto' soma dois termos gramaticais distintos, direcionando a concordância verbal preferencial para a 3ª pessoa do plural: 'apoiaram'."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na oração 'Mais de um colega se entreolharam surpresos com o resultado do concurso', o verbo flexiona-se no plural por qual fundamento sintático?",
        "alternativas": {
            "a": "A ideia de reciprocidade expressa pela ação mútua entre os sujeitos impõe a flexão no plural.",
            "b": "A expressão 'mais de um' sempre e invariavelmente exige verbo no plural em qualquer oração.",
            "c": "Trata-se de uma falha de revisão do redator que deveria ter sido prontamente expurgada.",
            "d": "A concordância é atrativa em razão da terminação plural do adjetivo predicativo 'surpresos'.",
            "e": "O pronome recíproco 'se' atua como conjunção subordinativa proporcional causal."
        },
        "gabarito": "a",
        "resolucao": "Com a locução 'mais de um', a regra geral dita verbo no singular. Contudo, quando há ideia de reciprocidade ('se entreolharam', 'se abraçaram'), o verbo flexiona-se obrigatoriamente no plural."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Com o pronome relativo 'que', o verbo concorda com o termo antecedente. Assinale a opção que exemplifica essa concordância canônica.",
        "alternativas": {
            "a": "Fomos nós que organizamos os roteiros da excursão científica ao museu de história natural.",
            "b": "Fomos nós que organizou os roteiros da excursão científica ao museu de história natural.",
            "c": "Fui eu que elaborou o cronograma detalhado de apresentações das bancas de projeto.",
            "d": "Foste tu que redigiu a ata da reunião com os representantes de todas as salas.",
            "e": "Foram eles que solicitou autorização à reitoria para a realização do debate."
        },
        "gabarito": "a",
        "resolucao": "O pronome relativo 'que' transfere a função do antecedente para a oração adjetiva. Como o antecedente é o pronome reto 'nós' (1ª pessoa do plural), o verbo concorda no plural: 'que organizamos'."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - RESOLUÇÃO DETALHADA COM DUAS ETAPAS
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Considere o período: 'Convém aos membros da comunidade escolar que se discutam amplamente as diretrizes orçamentárias anuais.' Do ponto de vista da sintaxe clássica, a flexão dos verbos 'convém' e 'discutam' fundamenta-se porque:",
        "alternativas": {
            "a": "'Convém' tem como sujeito a oração subordinada completiva no singular, e 'discutam' concorda com o sujeito paciente 'as diretrizes orçamentárias'.",
            "b": "'Convém' é verbo impessoal sem sujeito e 'discutam' atua como transitivo indireto com pronome de indeterminação.",
            "c": "Ambos os verbos realizam concordância por atração fonética com os termos nominais mais contíguos do período.",
            "d": "'Convém' concorda com o adjunto preposicionado 'aos membros' e 'discutam' concorda com a palavra 'comunidade'.",
            "e": "O termo 'as diretrizes orçamentárias anuais' exerce o papel sintático de objeto direto preposicionado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a oração principal com verbo 'convir': a oração subordinada 'que se discutam as diretrizes orçamentárias' desempenha a função de sujeito oracional (subjetiva) de 'convém'. Por ser uma oração inteira, o verbo principal deve permanecer na 3ª pessoa do singular.\n- **Etapa 2:** Analisar a oração subordinada em voz passiva sintética: o verbo 'discutir' é transitivo direto e está acompanhado do pronome apassivador 'se'. O termo 'as diretrizes orçamentárias anuais' funciona como sujeito paciente no plural, determinando a concordância verbal no plural: 'discutam'."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Analise a estrutura do período: 'Pretende-se implantar novos métodos pedagógicos no próximo ano letivo.' A respeito da concordância verbal nessa oração, assinale a opção correta.",
        "alternativas": {
            "a": "O verbo 'pretende-se' permanece no singular porque o seu sujeito é uma oração reduzida de infinitivo ('implantar novos métodos').",
            "b": "O período apresenta incorreção gramatical, devendo flexionar-se para 'Pretendem-se implantar' por atração com o termo plural.",
            "c": "A partícula 'se' atua como pronome recíproco reflexivo de ligação adverbial entre os verbos.",
            "d": "O vocábulo 'métodos' desempenha função de núcleo do predicado verbo-nominal composto.",
            "e": "Trata-se de oração coordenada sindética explicativa desprovida de verbo de ligação explícito."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o sujeito da oração passiva pronominal: o sujeito do verbo 'pretender' não é o substantivo 'métodos', mas sim a oração subordinada reduzida de infinitivo 'implantar novos métodos pedagógicos'.\n- **Etapa 2:** Aplicar a regra do sujeito oracional: toda oração subjetiva equivale sintaticamente a um termo neutro no singular ('Pretende-se ISSO'). Portanto, o verbo regente mantém-se fixado na 3ª pessoa do singular: 'Pretende-se implantar'."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Na frase 'Nós, a juventude trabalhadora deste país, exigimos respeito aos direitos educacionais', observa-se um caso de concordância ideológica. Assinale a definição correta dessa figura de sintaxe.",
        "alternativas": {
            "a": "Trata-se de silepse de pessoa, em que o enunciador concorda com a ideia de primeira pessoa do plural incluindo-se na categoria social.",
            "b": "Configura um erro de desatenção gramatical que deve ser estritamente banido de qualquer produção escrita.",
            "c": "Trata-se de uma silepse de gênero na qual o adjetivo concorda com a desinência nominal masculina.",
            "d": "É uma concordância atrativa rítmica provocada pela alternância de sílabas tônicas no vocativo.",
            "e": "Consiste em uma anástrofe sintática decorrente da transposição dos complementos verbais diretos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o sujeito e o aposto explicativo: o sujeito é 'Nós', reforçado pelo aposto explicativo 'a juventude trabalhadora' (substantivo de 3ª pessoa do singular).\n- **Etapa 2:** Compreender a concordância ideológica (silepse): o verbo flexiona-se na 1ª pessoa do plural ('exigimos'), harmonizando-se não com a forma gramatical do aposto, mas com a pessoa discursiva que assume a autoria e identidade do grupo."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Examine a seguinte construção: 'A coordenadora geral, acompanhada de seus assessores, assinou a ata final da conferência.' Quanto à concordância verbal em estruturas com o adjunto preposicionado intercalado, assinale a afirmativa procedente.",
        "alternativas": {
            "a": "A concordância no singular é a prescrita pela norma clássica, pois o sujeito é simples e o termo preposicionado atua como adjunto adverbial.",
            "b": "A frase é incorreta, pois a presença de 'acompanhada de' transforma o sujeito em composto, exigindo o verbo no plural.",
            "c": "O verbo deveria figurar no plural caso os assessores pertencessem à mesma categoria hierárquica da coordenadora.",
            "d": "A presença das vírgulas isolando o adjunto adverbial torna obrigatório o emprego do verbo na primeira pessoa do plural.",
            "e": "O particípio 'assinou' deveria flexionar-se no feminino plural por atração com o substantivo 'assessores'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Isolar a oração e sua pontuação: a expressão 'acompanhada de seus assessores' está entre vírgulas, configurando um adjunto adverbial de companhia intercalado.\n- **Etapa 2:** Identificar o núcleo do sujeito gramatical: o sujeito é exclusivamente o substantivo singular 'coordenadora'. Logo, de acordo com o padrão canônico da norma culta, o verbo permanece na 3ª pessoa do singular: 'assinou'."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "No que concerne à sintaxe do verbo 'parecer' associado a infinitivo, a tradição culta autoriza duas formulações distintas. Assinale a opção que contém as duas variantes corretas.",
        "alternativas": {
            "a": "'As crianças pareciam compreender a história' e 'As crianças parecia compreenderem a história'.",
            "b": "'As crianças pareciam compreenderem a história' e 'As crianças parece compreendia a história'.",
            "c": "'As crianças parecia compreender a história' e 'As crianças parecessem compreendidas a história'.",
            "d": "'As crianças parecem compreenderem a história' e 'As crianças parecendo haver compreendido'.",
            "e": "'As crianças pareceu compreender a história' e 'As crianças parece compreendem a história'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a variante como locução verbal: na construção 'pareciam compreender', o verbo auxiliar 'parecer' assume a flexão plural de 3ª pessoa e o verbo principal mantém-se no infinitivo impessoal não flexionado.\n- **Etapa 2:** Analisar a variante com infinitivo flexionado e oração subordinada: na construção 'parecia compreenderem', o verbo 'parecia' funciona como oração principal no singular e o sujeito plural 'as crianças' deslocado rege a flexão do infinitivo subordinado. Ambas as construções são plenamente corretas e consagradas."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Considere o enunciado: 'Devem-se tomar providências imediatas para conter o desperdício de água potável no município.' Sobre a flexão da locução verbal, assinale a opção correta.",
        "alternativas": {
            "a": "O verbo auxiliar 'devem' flexiona-se no plural em concordância com o sujeito paciente plural 'providências imediatas'.",
            "b": "O verbo auxiliar deveria permanecer no singular ('Deve-se tomar'), pois o infinitivo cancela o papel apassivador do pronome 'se'.",
            "c": "O termo 'providências imediatas' desempenha o papel de objeto direto preposicionado na voz ativa elíptica.",
            "d": "A partícula 'se' atua como índice de indeterminação de modo a forçar o predicado à impessoalidade absoluta.",
            "e": "A locução verbal constitui um predicado nominal puro, cujo núcleo significativo é a preposição 'para'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Efetuar a conversão para a voz passiva analítica: a frase 'Devem-se tomar providências imediatas' equivale formalmente a 'Providências imediatas devem ser tomadas'.\n- **Etapa 2:** Concluir a concordância do verbo auxiliar: o termo 'providências imediatas' é o sujeito paciente no plural. Em locuções verbais passivas com a partícula 'se', o verbo auxiliar flexiona-se no plural para harmonizar-se com esse sujeito: 'Devem-se tomar'."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Avalie o comportamento morfológico do particípio nas orações:\nI. O comitê havia entregue todos os pareceres antes do término da reunião.\nII. Todos os pareceres foram entregues antes do término da reunião.\nSobre esses períodos, é correto afirmar:",
        "alternativas": {
            "a": "Em I, com o auxiliar haver no tempo composto ativo, o particípio é invariável; em II, na voz passiva analítica, o particípio flexiona-se em gênero e número.",
            "b": "Ambas as orações apresentam desvios gramaticais graves decorrentes da flexão incorreta do particípio irregular.",
            "c": "Em I, o particípio deveria flexionar-se no plural ('entregues') para harmonizar-se com o substantivo 'pareceres'.",
            "d": "Em II, o particípio deveria permanecer na forma neutra singular por constituir predicativo intransitivo.",
            "e": "As formas verbais deveriam ser substituídas compulsoriamente por construções gerundivas correlatas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o particípio nos tempos compostos da voz ativa com auxiliares ter/haver: na oração I ('havia entregue'), o particípio atua como forma verbal pura, mantendo-se rigorosamente invariável no masculino singular.\n- **Etapa 2:** Analisar o particípio na voz passiva analítica com auxiliar ser: na oração II ('foram entregues'), o particípio tem valor adjetivo e atua como predicativo do sujeito paciente ('pareceres' - masculino plural), exigindo flexão plena de gênero e número: 'entregues'."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Em relação à concordância nominal com o pronome relativo possessivo 'cujo', assinale a frase que respeita rigorosamente a norma padrão.",
        "alternativas": {
            "a": "A escritora, cujos contos retratam a vida no interior, foi homenageada na bienal do livro.",
            "b": "A escritora, cujo os contos retratam a vida no interior, foi homenageada na bienal do livro.",
            "c": "A escritora, cuja as histórias emocionam a plateia, foi homenageada na bienal do livro.",
            "d": "A escritora, em cujos os textos há reflexões profundas, recebeu a honraria acadêmica.",
            "e": "A escritora, cujas as memórias foram publicadas recentemente, agradeceu ao público presente."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Aplicar a regra de concordância nominal de 'cujo': o pronome relativo possessivo concorda em gênero e número com o elemento possuído que o sucede ('contos' - masculino plural -> 'cujos').\n- **Etapa 2:** Verificar a vedação ao uso de artigos subsequentes: a gramática normativa proíbe de forma taxativa o emprego de artigo definido imediatamente após o pronome ('cujo o', 'cujos os' são erros crassos). Logo, a forma correta é unicamente 'cujos contos'."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Examine a frase: 'Registravam-se, nos arquivos da paróquia, os nascimentos e casamentos de toda a comunidade.' A respeito da concordância verbal, assinale a análise correta.",
        "alternativas": {
            "a": "O verbo 'registravam-se' concorda com o sujeito composto paciente posposto formado por 'os nascimentos e casamentos'.",
            "b": "O verbo deveria permanecer no singular ('Registrava-se') por se tratar de verbo regido por pronome de indeterminação.",
            "c": "O termo 'nos arquivos da paróquia' funciona como sujeito agente da oração passiva pronominal.",
            "d": "A partícula 'se' atua como pronome recíproco indicando ação compartilhada entre os habitantes.",
            "e": "A oração é destituída de sujeito gramatical, mantendo o predicado em estado de neutralidade sintática."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a predicação do verbo e a função da partícula 'se': o verbo 'registrar' é transitivo direto e a partícula 'se' opera como pronome apassivador.\n- **Etapa 2:** Localizar o sujeito paciente: o sujeito é composto e encontra-se posposto ao verbo ('os nascimentos e casamentos' - ambos plurais). Como o sujeito paciente está no plural, o verbo flexiona-se obrigatoriamente no plural: 'Registravam-se'."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "No período 'Não se trata de medidas paliativas, mas de uma ampla reestruturação do sistema escolar', a forma verbal 'trata' justifica-se porque:",
        "alternativas": {
            "a": "o verbo 'tratar' é transitivo indireto com preposição 'de', e a partícula 'se' indetermina o sujeito, fixando o verbo na 3ª pessoa do singular.",
            "b": "o verbo concorda por atração rítmica com a conjunção adversativa 'mas' situada na oração coordenada seguinte.",
            "c": "a forma no plural ('tratam-se de') é facultativa na norma culta contemporânea para dar ênfase argumentativa.",
            "d": "o substantivo 'medidas paliativas' atua como sujeito agente anteposto em relação de dependência sintática.",
            "e": "o verbo comporta-se como intransitivo pleno e não admite nenhuma forma de complementação nominal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a regência verbal: o verbo 'tratar-se' rege complemento preposicionado por 'de' ('de medidas paliativas'), sendo verbo transitivo indireto. Na sintaxe da língua portuguesa, termos preposicionados não podem exercer função de sujeito gramatical.\n- **Etapa 2:** Determinar o valor da partícula 'se': em verbos transitivos indiretos, o 'se' funciona exclusivamente como índice de indeterminação do sujeito, tornando a oração impessoal e o verbo invariável na 3ª pessoa do singular: 'Não se trata de'."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Analise a concordância do verbo em sentido figurado: 'Choveram reclamações de usuários contra o atraso na entrega das encomendas.' A flexão do verbo 'chover' no plural fundamenta-se pelo seguinte princípio:",
        "alternativas": {
            "a": "Em sentido conotativo ou figurado, o verbo perde a condição de impessoalidade meteorológica e concorda com o sujeito 'reclamações'.",
            "b": "O verbo 'chover' permanece sempre no singular na norma culta, configurando a frase um desvio de colocação pronominal.",
            "c": "A flexão plural decorre da presença de adjunto adverbial de lugar posposto com regência prepositiva.",
            "d": "O termo 'reclamações' funciona como objeto direto preposicionado do predicado verbal impessoal.",
            "e": "Trata-se de uma silepse de número em que o sujeito abstrato atrai a desinência número-pessoal do predicativo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar sentido denotativo e conotativo em verbos de fenômenos da natureza: em sentido meteorológico estrito ('Choveu ontem'), o verbo é impessoal (sem sujeito) e fica no singular.\n- **Etapa 2:** Analisar a predicação em linguagem figurada: ao ser empregado com sentido figurado de 'ocorrer em grande quantidade', o verbo passa a ter sujeito pleno ('reclamações de usuários'). Portanto, concorda normalmente em número e pessoa com esse sujeito: 'Choveram reclamações'."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Considere o trecho: 'As provas reunidas pela perícia foram julgadas bastantes para fundamentar a sentença.' A concordância da palavra sublinhada justifica-se gramaticalmente porque:",
        "alternativas": {
            "a": "'bastantes' funciona como adjetivo predicativo com sentido de 'suficientes', concordando em número com 'As provas'.",
            "b": "a palavra 'bastante' pertence a uma classe exclusivamente invariável e não deveria sofrer nenhuma alteração morfológica.",
            "c": "trata-se de um advérbio de modo que recebeu terminação plural por motivo de sonoridade poética.",
            "d": "o termo exerce papel de sujeito oracional passivo em concordância com a locução verbal analítica.",
            "e": "o adjetivo concorda no masculino plural por atração com o substantivo 'perícia' posposto."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a classe morfológica no contexto: a palavra 'bastantes' atua como predicativo do sujeito paciente 'As provas reunidas', assumindo o significado adjetivo de 'suficientes'.\n- **Etapa 2:** Aplicar a regra de concordância nominal do predicativo: funcionando como adjetivo, o vocábulo flexiona-se obrigatoriamente em número para concordar com o substantivo plural a que se refere ('provas bastantes' = 'provas suficientes')."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "No período 'A equipe demonstrou dedicação e empenho extraordinário na recuperação dos acervos históricos', a concordância do adjetivo no singular é admitida porque:",
        "alternativas": {
            "a": "quando os substantivos coordenados formam sinonímia ou afinidade semântica, o adjetivo posposto pode concordar com o núcleo mais próximo.",
            "b": "o adjetivo posposto a substantivos masculinos e femininos deve figurar compulsoriamente no singular neutro.",
            "c": "a concordância no plural ('extraordinários') é expressamente proibida pelas gramáticas prescritivas da língua.",
            "d": "o substantivo 'empenho' absorve o gênero do substantivo antecedente por processo de assimilação sonora.",
            "e": "a presença do verbo transitivo direto elimina a exigência de concordância de gênero entre substantivo e adjetivo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a relação semântica entre os substantivos: 'dedicação' e 'empenho' mantêm forte proximidade semântica e funcionam de maneira quase sinônima no contexto.\n- **Etapa 2:** Aplicar as regras normativas de concordância com substantivos afins: o adjetivo posposto a termos de valor semântico próximo pode concordar com o conjunto (no plural, 'extraordinários') ou concordar por atração com o termo contíguo ('extraordinário'). Ambas as alternativas são válidas na norma padrão."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Em uma sustentação oral formal, o advogado dirige-se à autoridade: 'Vossa Excelência estais cansado após a longa jornada de audiências.' A respeito da adequação gramatical dessa frase, assinale a opção correta.",
        "alternativas": {
            "a": "O enunciado apresenta erro de concordância verbal, pois os pronomes de tratamento exigem verbo na 3ª pessoa ('está') e não na 2ª pessoa do plural.",
            "b": "A oração está gramaticalmente perfeita, visto que 'Vossa Excelência' pertence à 2ª pessoa do plural e requer flexão correspondente.",
            "c": "O adjetivo 'cansado' deveria estar no feminino ('cansada') por concordância obrigatória com a terminação do pronome 'Excelência'.",
            "d": "A concordância verbal deveria fazer-se na 1ª pessoa do plural para denotar respeito e formalidade diplomática.",
            "e": "O pronome 'Vossa Excelência' admite indistintamente qualquer flexão verbal sem prejuízo da correção normativa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir pessoa comunicativa e sintaxe dos pronomes de tratamento: pronomes de tratamento referem-se à pessoa com quem se dialoga (2ª pessoa discursiva), mas exigem toda a sua concordância sintática na 3ª pessoa gramatical ('Vossa Excelência está').\n- **Etapa 2:** Analisar a concordância de gênero do predicativo: o adjetivo predicativo concorda em gênero com a pessoa real a quem se fala (homem -> 'cansado'; mulher -> 'cansada'), configurando silepse de gênero perfeitamente aceita na norma culta."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Considere o período: 'Mais de um pesquisador e mais de um técnico assinaram o manifesto em defesa da ciência brasileira.' A flexão verbal no plural fundamenta-se pelo seguinte motivo:",
        "alternativas": {
            "a": "A reiteração da expressão quantitativa 'mais de um' antes de núcleos coordenados distintos impõe a concordância no plural.",
            "b": "A expressão 'mais de um' exige sempre a forma verbal plural, inexistindo qualquer exceção na gramática normativa.",
            "c": "O substantivo 'ciência' atrai o predicado por proximidade sintática no final do período composto.",
            "d": "O verbo 'assinar' pertence ao grupo dos verbos inacusativos que exigem sujeito paciente composto.",
            "e": "O conectivo aditivo 'e' converte os adjuntos adverbiais em complementos relativos da oração principal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Recordar o padrão canônico da locução 'mais de um': quando empregada uma única vez ('Mais de um pesquisador assinou'), a concordância faz-se no singular acompanhando o numeral 'um'.\n- **Etapa 2:** Analisar a repetição conjuntiva da expressão: quando 'mais de um' é repetido associado a diferentes substantivos ('mais de um X e mais de um Y'), estabelece-se soma aditiva de entidades distintas, obrigando o verbo a flexionar-se no plural: 'assinaram'."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Em uma redação formal do ENEM, o autor escreveu: 'Tanto o abandono escolar precoce quanto a precariedade da infraestrutura física comprometem o futuro dos jovens brasileiros.' Quanto ao paralelismo e concordância, assinale a opção correta.",
        "alternativas": {
            "a": "A construção está plenamente correta segundo a Competência 1, pois os conectivos correlativos somam núcleos de sujeito composto, exigindo o verbo no plural.",
            "b": "Houve erro gramatical evidente, pois estruturas correlativas impõem a concordância no singular com o termo mais próximo.",
            "c": "O verbo deveria figurar no singular ('compromete') para ressaltar a primazia temática do primeiro argumento.",
            "d": "A concordância no plural só se justificaria se os núcleos do sujeito fossem introduzidos pela preposição 'com'.",
            "e": "A locução 'tanto... quanto' deve ser evitada em textos dissertativos por violar a coesão sequencial da introdução."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a função semântica dos conectivos correlativos: 'tanto... quanto' atua como conjunção aditiva correlacionada, unindo dois fatores causais distintos ('o abandono' + 'a precariedade').\n- **Etapa 2:** Aplicar as exigências da norma culta na Competência 1 do ENEM: a coordenação copulativa de dois núcleos nominais constitui sujeito composto anteposto, exigindo a flexão do predicado no plural ('comprometem'), sem qualquer desvio sintático."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Examine a frase: 'A maioria dos estudantes que participaram da pesquisa avaliou / avaliaram positivamente as novas oficinas culturais.' A respeito da concordância no período, assinale a afirmativa correta.",
        "alternativas": {
            "a": "Na oração adjetiva, 'participaram' concorda com o antecedente 'estudantes', e na principal, tanto 'avaliou' quanto 'avaliaram' são opções corretas.",
            "b": "O verbo 'participaram' está incorreto, pois o pronome relativo 'que' atrai compulsoriamente a flexão singular do sujeito 'maioria'.",
            "c": "Na oração principal, apenas a concordância no plural é admitida pelas bancas examinadoras modernas.",
            "d": "Ambos os verbos deveriam flexionar-se no pretérito mais-que-perfeito composto para evitar anacoluto sintático.",
            "e": "A concordância no singular na oração principal é vedada quando a oração adjetiva intercalada contém verbo no plural."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a oração subordinada adjetiva: em 'que participaram', o pronome relativo 'que' tem como antecedente o substantivo plural 'estudantes', impondo o verbo na 3ª pessoa do plural ('participaram').\n- **Etapa 2:** Analisar a oração principal com expressão partitiva: o sujeito 'A maioria dos estudantes' faculta duas possibilidades: concordância lógica com o núcleo singular ('avaliou') ou concordância atrativa com o especificador plural ('avaliaram'). Ambas são consagradas na norma culta."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "No célebre poema 'Pronominais', Oswald de Andrade expõe a oposição entre 'Diz a gramática [...] Dê-me um cigarro' e 'Dizem: deixa disso camarada / Me dá um cigarro'. No contexto da renovação modernista, essa tensão linguística deliberada visa a:",
        "alternativas": {
            "a": "criticar o purismo acadêmico que impunha normas lusitanas artificiais, afirmando a legitimidade do português falado no Brasil.",
            "b": "evidenciar a incapacidade dos poetas brasileiros de memorizar as regras básicas da sintaxe normativa.",
            "c": "propor a extinção definitiva da gramática e o abandono de qualquer padrão culto na correspondência oficial.",
            "d": "reafirmar a superioridade indiscutível da norma lusitana como modelo estético permanente para as artes plásticas.",
            "e": "comprovar que a linguagem poética não mantém nenhuma relação com a identidade cultural de uma nação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contextualizar o projeto estético do Modernismo de 1922: o movimento combateu a subserviência cultural e o beletrismo que reproduzia regras sintáticas artificiais distantes da realidade comunicativa do país.\n- **Etapa 2:** Interpretar a significação sociocultural do poema: ao contrastar o preceito formal da ênclise inicial com a espontaneidade da próclise cotidiana, Oswald celebra a fala do povo brasileiro e defende uma literatura sintonizada com a genuína identidade linguística nacional."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Considere o período: 'Fazia muitos anos que não se realizavam eleições tão disputadas no diretório acadêmico.' Assinale a alternativa que fundamenta a concordância dos dois verbos presentes no enunciado.",
        "alternativas": {
            "a": "'Fazia' é impessoal na oração temporal (singular fixo), e 'realizavam-se' concorda com o sujeito paciente plural 'eleições tão disputadas'.",
            "b": "Ambos os verbos deveriam figurar no singular, visto que a partícula 'se' anula o sujeito em períodos temporais compostos.",
            "c": "O verbo 'fazia' deveria concordar no plural ('Faziam muitos anos') em consonância com o substantivo temporal que o sucede.",
            "d": "A forma 'realizavam-se' decorre de atração fonética involuntária com a palavra 'disputadas'.",
            "e": "O termo 'no diretório acadêmico' atua como sujeito agente paciente da segunda oração subordinada."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o verbo fazer temporal: na oração indicativa de tempo decorrido, o verbo 'fazer' é sintaticamente impessoal, mantendo-se estritamente na 3ª pessoa do singular ('Fazia muitos anos'). A forma 'Faziam muitos anos' é considerada desvio gramatical.\n- **Etapa 2:** Analisar a oração com partícula apassivadora: na segunda oração, o verbo transitivo direto 'realizar' é acompanhado do pronome apassivador 'se'. O sujeito paciente é 'eleições tão disputadas' (plural), demandando a concordância verbal no plural: 'se realizavam'."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "concordancia-padrao-casos-especiais",
        "enunciado": "Examine a oração: 'Quaisquer que fossem os desafios enfrentados pela comissão, as conclusões seriam apresentadas com transparência.' A respeito da flexão da palavra 'quaisquer', assinale a análise correta.",
        "alternativas": {
            "a": "O pronome indefinido flexiona-se regularmente no plural interno ('quaisquer') para harmonizar-se com o verbo no plural e o sujeito posposto 'os desafios'.",
            "b": "Trata-se de um vocábulo que não admite flexão de plural na norma culta, devendo ser substituído compulsoriamente por 'qualquer'.",
            "c": "A forma correta seria 'qualquer que fossem', realizando concordância atrativa com a conjunção integrante subordinativa.",
            "d": "A concordância do pronome no plural é restrita à linguagem informal e oralidade coloquial das regiões sulinas.",
            "e": "O termo exerce a função de adjunto adverbial de tempo e deveria permanecer rigorosamente invariável."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a morfologia do pronome indefinido: a palavra 'qualquer' possui flexão de número singular/plural realizada no interior do vocábulo ('quaisquer').\n- **Etapa 2:** Avaliar a harmonia sintática no período concessivo: como o verbo 'fossem' e o predicativo/sujeito 'os desafios' encontram-se plenamente no plural, a sintaxe da norma culta impõe o pronome correlato na forma pluralizada: 'Quaisquer que fossem os desafios'."
    }
]

# Matriz determinística de gabarito para balanceamento exato (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def rebalancear_gabarito(questoes_lista):
    questoes_rebalanceadas = []
    letras = ['a', 'b', 'c', 'd', 'e']
    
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
    print(f"Distribuição de Gabarito Cap 19: {contagem}")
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
    linhas.append('objeto_de_conhecimento: "Sintaxe de Concordância Verbal e Nominal: Regras Canônicas, Casos Especiais e Efeitos Discursivos"')
    linhas.append('ebook_fonte: "em-lp-c19-obj1-concordancia-padrao-casos-especiais.md"')
    linhas.append('habilidades: "EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Sintaxe de Concordância Verbal e Nominal\n")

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
    linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2016.")
    linhas.append("- GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.")
    linhas.append("- KURY, Adriano da Gama. *Novas Lições de Análise Sintática*. 9. ed. São Paulo: Ática, 2005.")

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
        r'\bfulcral\b', r'\bestribad\w*\b', r'\bamiúde\b', r'\bcondão\b', r'\bexordial\b', r'\bcediço\b'
    ]

    for padrao in padroes_pedantes:
        ocorrencias = re.findall(padrao, conteudo, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")

    # 5. Validar Proibição de Cifrão R$
    if re.search(r'R\$\s*\d+', conteudo):
        raise ValueError("Violação de Moeda detectada: Proibido usar R$!")

    # 6. Salvar em Arquivo Temporário
    temp_file = "temp_draft_lp_em_c19.md"
    dest_file = "content/medio/volume-unico/lingua-portuguesa/cap-19-sintaxe-concordancia-verbal-nominal/ebooks/em-lp-c19-obj1-concordancia-padrao-casos-especiais-exercicios.md"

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

    print(f"🏆 SUCESSO: Capítulo 19 validado e salvo com sucesso em {dest_file}!")

if __name__ == "__main__":
    validar_e_gerar()
