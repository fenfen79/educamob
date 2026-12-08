# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 27: A Matriz de Referência Oficial do INEP: As Cinco Competências Avaliativas da Redação ENEM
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
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A prova de redação do ENEM é avaliada por meio de uma matriz de referência composta por quantas competências e qual a pontuação máxima de cada uma?",
        "alternativas": {
            "a": "Cinco competências avaliativas, cada uma valendo até 200 pontos, totalizando 1000 pontos possíveis.",
            "b": "Três competências gerais, cada uma valendo até 333 pontos, totalizando 999 pontos possíveis.",
            "c": "Dez competências temáticas, cada uma valendo até 100 pontos, totalizando 1000 pontos possíveis.",
            "d": "Quatro competências de gramática e estilo, cada uma valendo 250 pontos, totalizando 1000 pontos.",
            "e": "Duas competências de escrita e leitura, cada uma valendo 500 pontos, totalizando 1000 pontos."
        },
        "gabarito": "a",
        "resolucao": "A matriz do INEP é estruturada em exatamente 5 competências, avaliadas em seis níveis cada (0, 40, 80, 120, 160 e 200 pontos), somando até 1000 pontos."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A Competência 1 da redação do ENEM avalia especificamente:",
        "alternativas": {
            "a": "O domínio da modalidade escrita formal da Língua Portuguesa e a convenção sintática da norma-padrão.",
            "b": "A capacidade de propor soluções detalhadas com agentes governamentais claros.",
            "c": "A seleção de repertórios históricos e cinematográficos consagrados pela crítica.",
            "d": "A defesa apaixonada de valores pessoais e experiências cotidianas familiares.",
            "e": "A velocidade de preenchimento das linhas da folha definitiva de respostas."
        },
        "gabarito": "a",
        "resolucao": "A Competência 1 mede o domínio da norma culta formal da língua escrita, julgando a presença de desvios gramaticais e a estrutura sintática dos períodos."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A Competência 2 do ENEM tem como foco central avaliar:",
        "alternativas": {
            "a": "A compreensão da proposta, o respeito aos limites estruturais do texto dissertativo e o repertório sociocultural.",
            "b": "A precisão da pontuação sintática e o uso correto da crase e das regras de acentuação.",
            "c": "O número total de parágrafos e o equilíbrio visual de margens na folha oficial.",
            "d": "A presença obrigatória de rimas e figuras de sonoridade poética no meio do texto.",
            "e": "A citação nominal das cinco regiões geográficas do território brasileiro."
        },
        "gabarito": "a",
        "resolucao": "A Competência 2 julga o entendimento do tema sem tangenciamento, o atendimento à tipologia dissertativo-argumentativa e a mobilização de repertório legítimo e produtivo."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A Competência 3 é definida nos documentos oficiais do INEP como a capacidade do participante de:",
        "alternativas": {
            "a": "Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista.",
            "b": "Escrever sem erros ortográficos respeitando integralmente o Acordo Ortográfico vigente.",
            "c": "Utilizar dez sinônimos diferentes para cada substantivo empregado ao longo do texto.",
            "d": "Finalizar o texto em menos de vinte minutos para sobrar tempo para a prova de matemática.",
            "e": "Manter caligrafia legível em formato cursivo sem uso de letras de fôrma."
        },
        "gabarito": "a",
        "resolucao": "A Competência 3 avalia o projeto de texto e a coerência argumentativa: como as ideias foram planejadas, encadeadas e defendidas estrategicamente."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP06",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A Competência 4 avalia a coesão textual, que compreende fundamentalmente:",
        "alternativas": {
            "a": "O uso de recursos coesivos inter e intraparágrafos para articular logicamente as frases sem repetições excessivas.",
            "b": "A veracidade empírica de todas as informações científicas apresentadas pelo candidato.",
            "c": "A originalidade das propostas de criação de novas secretarias e ministérios públicos.",
            "d": "A quantidade de linhas escritas entre o limite mínimo de sete e o máximo de trinta linhas.",
            "e": "A inclusão de uma dedicatória aos membros do Instituto Nacional de Estudos e Pesquisas."
        },
        "gabarito": "a",
        "resolucao": "A Competência 4 afere o repertório conectivo e a mecânica coesiva: emprego de conjunções, pronomes, advérbios e sinônimos que garantem a fluidez da leitura."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A Competência 5 da redação do ENEM é dedicada exclusivamente à avaliação de qual elemento do texto?",
        "alternativas": {
            "a": "Da proposta de intervenção social para o problema abordado, respeitando os direitos humanos.",
            "b": "Do título atribuído pelo candidato no topo da folha oficial de redação.",
            "c": "Da introdução e de sua capacidade de encantar esteticamente o corretor.",
            "d": "Dos dados estatísticos copiados da coletânea fornecida no caderno de provas.",
            "e": "Da assinatura do candidato na última linha da folha de respostas."
        },
        "gabarito": "a",
        "resolucao": "A Competência 5 avalia exclusivamente a proposta de intervenção: presença de agente, ação, meio/modo, efeito e detalhamento, em conformidade com os direitos humanos."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na Competência 1, para que o estudante receba a nota máxima (200 pontos), a cartilha oficial do INEP estabelece como tolerância estrita:",
        "alternativas": {
            "a": "No máximo dois desvios gramaticais leves e apenas uma falha de estrutura sintática.",
            "b": "Até dez erros de acentuação gráfica e cinco falhas de concordância verbal.",
            "c": "Nenhum desvio de qualquer natureza, sendo exigida perfeição matemática absoluta.",
            "d": "Quantos desvios o candidato desejar, desde que o texto continue compreensível.",
            "e": "Um erro gramatical por parágrafo, totalizando quatro desvios tolerados."
        },
        "gabarito": "a",
        "resolucao": "A regra de ouro da Competência 1 tolera no máximo 2 desvios de convenção da escrita/gramática e no máximo 1 falha estrutural (truncamento ou justaposição) para o nível 5 (200 pontos)."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na Competência 2, o que acontece com a redação quando o participante comete 'tangenciamento ao tema'?",
        "alternativas": {
            "a": "Sua nota na Competência 2 é limitada ao nível 1 (40 pontos), afetando também a avaliação da Competência 3.",
            "b": "O candidato recebe pontuação máxima na Competência 2 por ter ampliado o horizonte da questão.",
            "c": "O texto recebe nota zero sumária em todas as cinco competências imediatamente.",
            "d": "A redação é anulada somente se contiver menos de vinte linhas escritas no rascunho.",
            "e": "A penalização é convertida em advertência oral enviada ao endereço postal do candidato."
        },
        "gabarito": "a",
        "resolucao": "O tangenciamento (abordagem parcial do assunto, ignorando o recorte específico da frase-tema) derruba a nota da Competência 2 para 40 pontos e compromete severamente a Competência 3."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na Competência 3, um texto que apresenta 'projeto de texto com falhas' (nível 3 — 120 pontos) caracteriza-se por:",
        "alternativas": {
            "a": "Apresentar argumentos pertinentes, mas com contradições pontuais ou falta de desdobramento crítico.",
            "b": "Reproduzir cópia integral de três parágrafos da prova de ciências humanas.",
            "c": "Conter parágrafos inteiros redigidos no modo imperativo com instruções culinárias.",
            "d": "Apresentar caligrafia ilegível que impossibilita a leitura das primeiras cinco linhas.",
            "e": "Concluir o texto sugerindo a extinção de todas as leis do território nacional."
        },
        "gabarito": "a",
        "resolucao": "No nível 3 da Competência 3, o texto possui um direcionamento, mas ocorrem contradições, ideias soltas ou ausência de aprofundamento que revelam fragilidade no planejamento prévio."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP06",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A respeito do uso de conectivos interparágrafos na Competência 4, a exigência do INEP para a faixa máxima (200 pontos) é de:",
        "alternativas": {
            "a": "No mínimo dois conectivos interparágrafos em posição inicial e repertório diversificado dentro dos parágrafos.",
            "b": "Uso obrigatório de conectivos no início de absolutamente todas as orações subordinadas.",
            "c": "Emprego da conjunção conclusiva 'portanto' em todos os quatro parágrafos do texto.",
            "d": "Proibição expressa de usar advérbios de tempo e modo na ligação das ideias.",
            "e": "Inserção de frases em latim no início de cada linha da folha oficial de redação."
        },
        "gabarito": "a",
        "resolucao": "Para alcançar 200 pontos na Competência 4, a cartilha exige presença expressiva de coesão interparágrafos (no mínimo em dois momentos na transição entre blocos) e ampla variedade intraparágrafo."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A nota da Competência 5 é calculada a partir da presença de cinco elementos na proposta. Cada elemento identificado e válido pontua:",
        "alternativas": {
            "a": "40 pontos cada um, somando 200 pontos quando todos os cinco estão plenamente articulados.",
            "b": "20 pontos cada um, somando 100 pontos e dependendo da simpatia da comissão examinadora.",
            "c": "50 pontos para os quatro primeiros elementos, dispensando-se a necessidade do detalhamento.",
            "d": "100 pontos para o agente público e 25 pontos para cada um dos demais elementos.",
            "e": "Uma pontuação indeterminada que varia conforme a quantidade de linhas da conclusão."
        },
        "gabarito": "a",
        "resolucao": "A grade da Competência 5 é analítica e cumulativa: Agente (40 pts) + Ação (40 pts) + Meio/Modo (40 pts) + Efeito (40 pts) + Detalhamento (40 pts) = 200 pontos."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Quando uma proposta de intervenção desrespeita os direitos humanos (por exemplo, propondo tortura ou linchamento), qual penalidade é aplicada na redação do ENEM?",
        "alternativas": {
            "a": "Nota zero automática e exclusiva na Competência 5, preservando as notas obtidas nas outras quatro.",
            "b": "Nota zero automática em toda a redação, com expulsão imediata do candidato do vestibular.",
            "c": "Desconto de apenas 20 pontos na Competência 1 por infração de vocabulário ético.",
            "d": "Nenhuma penalização, pois o ENEM garante total liberdade de expressão sem limites.",
            "e": "Obrigação de prestar serviços comunitários ao tribunal de justiça mais próximo."
        },
        "gabarito": "a",
        "resolucao": "Desde a decisão do STF em 2017, a violação aos direitos humanos não zera mais o exame inteiro, mas acarreta nota zero compulsória e estrita na Competência 5."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Em relação à estrutura sintática avaliada na Competência 1, a falha denominada 'truncamento de períodos' ocorre quando:",
        "alternativas": {
            "a": "Ocorre a separação indevida de orações que deveriam estar conectadas no mesmo período por meio de ponto final.",
            "b": "O candidato utiliza frases muito longas com excesso de termos adverbiais intercalados.",
            "c": "O estudante esquece de acentuar os verbos com tonicidade oxítona terminados em 'a', 'e' ou 'o'.",
            "d": "O texto apresenta períodos compostos por subordinação substantiva subjetiva bem articulados.",
            "e": "O parágrafo é finalizado com reticências para indicar suspense literário."
        },
        "gabarito": "a",
        "resolucao": "O truncamento frasal consiste em cortar a oração antes do término sintático (ex.: 'Isso acontece. Porque o Estado falha.'), isolando termos dependentes com ponto final."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP06",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na Competência 4, a falha chamada 'justaposição de períodos' (ou orações coladas) caracteriza-se por:",
        "alternativas": {
            "a": "Emendar duas ou mais orações completas apenas com vírgula ou sem pontuação onde caberia ponto final.",
            "b": "Usar conectivos adequados como 'consequentemente' e 'além disso' no meio das orações.",
            "c": "Escrever palavras uma em cima da outra na mesma linha pautada da folha de redação.",
            "d": "Misturar termos de línguas estrangeiras com expressões em português formal.",
            "e": "Colocar aspas em todas as palavras com mais de quatro sílabas do texto."
        },
        "gabarito": "a",
        "resolucao": "A justaposição (ou comma splice) ocorre quando duas orações independentes são soldadas com mera vírgula sem conectivo, revelando desconhecimento das fronteiras do período."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Para a Competência 2, o repertório baseado exclusivamente nos textos motivadores da prova garante no máximo qual nota?",
        "alternativas": {
            "a": "Nível 2 (80 pontos) ou nível 3 (120 pontos), jamais alcançando as notas superiores (160 ou 200).",
            "b": "Nota máxima de 200 pontos se o candidato parafrasear com habilidade as ideias do texto de apoio.",
            "c": "Nota zero imediata por caracterizar tentativa deliberada de copiar dados alheios.",
            "d": "Nota 160 se o estudante citar os nomes dos jornalistas autores dos gráficos da coletânea.",
            "e": "Uma bonificação de 50 pontos adicionais por demonstrar fidelidade ao caderno de provas."
        },
        "gabarito": "a",
        "resolucao": "O texto que se apoia exclusivamente na coletânea dos textos motivadores (sem repertório legitimado externo) fica travado no nível 3 (120 pontos) da Competência 2."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Um texto que apresenta argumentos bem encadeados, mas deixa de comprovar afirmações contundentes, é penalizado na Competência 3 pela presença de:",
        "alternativas": {
            "a": "Lacunas de argumentação, que impedem a atribuição da nota máxima (200 pontos) de projeto de texto.",
            "b": "Erros crônicos de regência verbal e nominal de acordo com a norma gramatical culta.",
            "c": "Ausência de agentes públicos específicos no parágrafo final de conclusão.",
            "d": "Uso excessivo de conectivos interparágrafos em posições iniciais de blocos temáticos.",
            "e": "Excesso de clareza vocabular que facilita demasiadamente a leitura do corretor."
        },
        "gabarito": "a",
        "resolucao": "As lacunas argumentativas (saltos conceituais em que o autor afirma mas não demonstra) rebaixam a Competência 3 para os níveis 3 ou 4 (120 ou 160 pontos)."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP06",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A repetição frequente e viciosa da mesma conjunção (por exemplo, usar 'por causa disso' cinco vezes na mesma redação) é penalizada diretamente em qual competência?",
        "alternativas": {
            "a": "Competência 4, por evidenciar repertório coesivo restrito e monotonia conectiva.",
            "b": "Competência 5, por impedir a identificação precisa do efeito da proposta.",
            "c": "Competência 2, por demonstrar incapacidade de compreender o tema proposto.",
            "d": "Competência 1, por caracterizar erro ortográfico de grafia de termos conectivos.",
            "e": "Nenhuma competência, pois a repetição de conjunções é encorajada para fixar ideias."
        },
        "gabarito": "a",
        "resolucao": "A Competência 4 penaliza a repetição de vocábulos e conectivos sem recurso a sinônimos ou elipses, exigindo diversidade de recursos coesivos."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na Competência 5, qual dos elementos a seguir NÃO compõe a grade analítica oficial de cinco elementos?",
        "alternativas": {
            "a": "Estimativa orçamentária exata em valores monetários bancários detalhados.",
            "b": "Agente responsável pela execução prática da medida de intervenção.",
            "c": "Ação concreta que deve ser executada para combater a raiz do problema.",
            "d": "Meio ou modo pelo qual a ação proposta será viabilizada operacionalmente.",
            "e": "Efeito ou finalidade social visada pela implementação da intervenção."
        },
        "gabarito": "a",
        "resolucao": "Os 5 elementos oficiais do INEP são: Agente, Ação, Meio/Modo, Efeito e Detalhamento. Estimativas de valores em dinheiro não são elemento obrigatório."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A presença de formas verbais ou pronominais informais do cotidiano falado (como 'pra', 'tá', 'né', 'a gente fomos') acarreta penalização prioritária em qual competência?",
        "alternativas": {
            "a": "Competência 1, pelo descumprimento das convenções formais da modalidade escrita padrão.",
            "b": "Competência 3, por desorganizar a hierarquia lógica dos argumentos selecionados.",
            "c": "Competência 5, por desrespeitar os direitos humanos fundamentais da população.",
            "d": "Competência 2, por desviar o foco da proposta para temas de gírias populares.",
            "e": "Competência 4, por anular o valor sintático das conjunções subordinativas."
        },
        "gabarito": "a",
        "resolucao": "Marcas de oralidade e desvios de registro informal afetam diretamente a nota da Competência 1, que exige padrão formal culto da língua escrita."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Se dois corretores oficiais da redação do ENEM atribuírem notas que apresentem discrepância superior a 100 pontos no total, o que ocorre no processo de avaliação?",
        "alternativas": {
            "a": "A redação é encaminhada automaticamente para um terceiro corretor independente no sistema.",
            "b": "A menor nota é descartada e prevalece unicamente a pontuação do corretor mais experiente.",
            "c": "O candidato é intimado a refazer a prova de redação sob supervisão policial.",
            "d": "A média aritmética simples das duas notas é adotada mesmo havendo conflito severo.",
            "e": "A redação é desclassificada sumariamente por falta de consenso avaliativo."
        },
        "gabarito": "a",
        "resolucao": "Discrepâncias superiores a 100 pontos no total da prova (ou a 80 pontos em qualquer uma das cinco competências) acionam a terceira correção independente."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Análise de Aplicação e Mecanismos
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere o seguinte trecho de uma redação:\n'A precariedade do saneamento básico no Brasil afeta milhões de cidadãos. De acordo com o pensamento de John Locke sobre direitos naturais, a vida e a saúde devem ser resguardadas pelo pacto civil. Logo, quando o Estado falha na coleta de esgoto, negligencia um direito elementar.'\nSob o prisma da Competência 2, o repertório mobilizado é classificado como:",
        "alternativas": {
            "a": "Legitimado, pertinente e produtivo, alcançando o nível máximo de avaliação.",
            "b": "Ilegítimo, pois John Locke não possui livros traduzidos oficialmente para a língua portuguesa.",
            "c": "Improdutivo, visto que o conceito de direito natural nada tem a ver com saneamento básico.",
            "d": "Cópia evidente da coletânea de textos de apoio disponibilizada na prova do ENEM.",
            "e": "Genérico e desprovido de qualquer valor acadêmico reconhecido pela comunidade científica."
        },
        "gabarito": "a",
        "resolucao": "O repertório é legitimado (John Locke, filósofo consagrado), pertinente ao tema (dever do pacto civil em resguardar a vida) e produtivo (conectado diretamente à falha estatal no saneamento)."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Analise o seguinte caso em uma redação com o tema 'Caminhos para combater o desperdício de alimentos no Brasil':\nO candidato escreve um texto primoroso sobre a fome no mundo, cita Josué de Castro e Betinho, propõe ações contra a desnutrição, mas NÃO menciona em nenhum momento a palavra 'desperdício' nem debate perdas na cadeia produtiva.\nDe acordo com a matriz do INEP, esse texto sofrerá:",
        "alternativas": {
            "a": "Penalização por tangenciamento temático na Competência 2, com teto de nota de 40 pontos nessa competência.",
            "b": "Atribuição de nota 200 em todas as competências devido à riqueza dos autores citados.",
            "c": "Nota zero automática por fuga total ao tema em todas as competências do exame.",
            "d": "Desconto apenas na Competência 1 em razão do desvio das normas de sintaxe ortográfica.",
            "e": "Bonificação compensatória na Competência 5 pelo impacto humanitário das propostas."
        },
        "gabarito": "a",
        "resolucao": "O candidato abordou o assunto geral ('fome/desnutrição'), mas ignorou o núcleo temático específico ('desperdício de alimentos'). Isso configura caso clássico de tangenciamento temático."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP06",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Leia a articulação entre estes dois períodos de desenvolvimento:\n'As plataformas digitais lucram com o tempo de tela dos jovens. No entanto, esses algoritmos priorizam conteúdos alarmistas para manter a atenção.'\nDo ponto de vista da Competência 4, o conector 'No entanto' foi empregado com qual inadequação semântica?",
        "alternativas": {
            "a": "Foi usado um conectivo adversativo/opositivo quando a relação lógica entre as orações é de conformidade ou explicação/adição.",
            "b": "O conectivo foi colocado no início do período, o que é expressamente proibido pela gramática descritiva.",
            "c": "O candidato deveria ter utilizado um pronome de tratamento formal em vez de conectivo.",
            "d": "O conector anulou o sujeito da oração seguinte, gerando anacoluto estrutural incorrigível.",
            "e": "Houve uso de pontuação excessiva que impediu a respiração adequada do examinador da banca."
        },
        "gabarito": "a",
        "resolucao": "A segunda oração não contraria a primeira: ela explica como as plataformas lucram! Caberia um conectivo explicativo ou consecutivo ('Nesse sentido', 'Com esse objetivo'), e não 'No entanto'."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere a seguinte proposta de intervenção:\n'Portanto, o Ministério da Educação (1) deve criar oficinas semanais sobre educação financeira (2), por meio de parcerias com bancos comunitários e palestras escolares (3), a fim de capacitar os jovens para a gestão equilibrada de seus recursos (4).'\nPara alcançar a pontuação integral de 200 pontos na Competência 5, o que falta a essa proposta?",
        "alternativas": {
            "a": "O detalhamento explicativo ou exemplificativo de pelo menos um dos elementos constitutivos apresentados.",
            "b": "A inclusão de mais três ministérios federais atuando conjuntamente no mesmo projeto.",
            "c": "A fixação da verba orçamentária exata em moeda estrangeira convertida pela cotação do dia.",
            "d": "A assinatura formal do Ministro de Estado da pasta citada como testemunha legal.",
            "e": "O compromisso explícito de que todos os alunos receberão premiação em dinheiro vivo."
        },
        "gabarito": "a",
        "resolucao": "O texto apresenta Agente (1), Ação (2), Meio/Modo (3) e Efeito (4), somando 160 pontos. Falta o quinto elemento obrigatório: o Detalhamento (ex.: especificando o conteúdo das oficinas ou o papel prático das palestras)."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A teoria da Ação Comunicativa de Jürgen Habermas, frequentemente estudada em conexões com a Competência 3, sustenta que o discurso racional visa ao consenso sem coerção. No texto dissertativo do ENEM, esse princípio se reflete quando o candidato:",
        "alternativas": {
            "a": "Constrói argumentos fundamentados na razão e em evidências empíricas, sem apelar a chantagens emocionais ou ataques pessoais.",
            "b": "Submete o texto à aprovação prévia de um comitê de vereadores do município onde reside.",
            "c": "Utiliza letras maiúsculas em todas as palavras para impor sua autoridade moral ao examinador.",
            "d": "Faz ameaças veladas de processo judicial caso sua nota não seja suficiente para a aprovação.",
            "e": "Recusa-se a citar dados científicos por considerá-los invenções da burocracia ocidental."
        },
        "gabarito": "a",
        "resolucao": "A ética argumentativa habermasiana baseia-se na força do melhor argumento: fundamentação sólida, clareza lógica e respeito ao leitor, afastando a coerção e a manipulação falaciosa."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP06",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na obra clássica de Beaugrande e Dressler sobre os Sete Fatores de Textualidade, a 'coesão' e a 'coerência' são destacadas como pilares comunicativos. No ENEM, a distinção avaliativa entre eles distribui-se respectivamente entre:",
        "alternativas": {
            "a": "A Competência 4 (coesão superficial e recursos linguísticos) e a Competência 3 (coerência profunda e projeto de texto).",
            "b": "A Competência 1 (coesão sonora) e a Competência 5 (coerência orçamentária dos ministérios).",
            "c": "A folha de rascunho (coesão provisória) e a folha definitiva (coerência permanente).",
            "d": "A caligrafia do aluno (coesão estética) e a contagem de linhas totais (coerência numérica).",
            "e": "A leitura do fiscal de sala (coesão presencial) e a avaliação do algoritmo de correção (coerência virtual)."
        },
        "gabarito": "a",
        "resolucao": "A Coesão (mecanismos linguísticos de conexão gramatical e lexical) é objeto da C4; a Coerência (harmonia lógica e solidez do projeto argumentativo) é o núcleo da C3."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere a seguinte frase escrita por um candidato:\n'O aumento da criminalidade deve-se a fatores econômicos, além disso, a falta de policiamento piora o problema.'\nSob o prisma da Competência 1, a junção de duas orações completas separadas apenas por vírgula antes de locução aditiva constitui:",
        "alternativas": {
            "a": "Falha na estrutura sintática por justaposição, pois caberia ponto final ou ponto e vírgula antes do conector interoracional.",
            "b": "Exemplo clássico de estilo elíptico valorizado pela prosa modernista vanguardista.",
            "c": "Erro imperdoável de concordância ideológica conhecido como silepse de número.",
            "d": "Uso inovador da vírgula vicária que dispensa a presença de conectivos gramaticais.",
            "e": "Desvio grave de regência do verbo dever em construções reflexivas na voz média."
        },
        "gabarito": "a",
        "resolucao": "Em períodos formais, a transição entre pensamentos completos com conectivo aditivo oracional exige ponto final ou ponto e vírgula, e não vírgula frouxa (justaposição/comma splice)."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Em uma proposta de intervenção social, o uso de 'alguém precisa fazer algo' ou 'a sociedade em geral deve se conscientizar' resulta em qual pontuação no elemento 'Agente'?",
        "alternativas": {
            "a": "Zero ponto para o agente, por constituir agente genérico ou nulo, que não individualiza a responsabilidade pública da ação.",
            "b": "40 pontos plenos, pois a sociedade é o conjunto de todos os cidadãos da federação.",
            "c": "20 pontos de bonificação pela postura filosófica desapegada do aparato governamental.",
            "d": "Nota máxima com recomendação de publicação nos anais do Congresso Nacional.",
            "e": "Desconto de 100 pontos em toda a redação por infração às normas eleitorais."
        },
        "gabarito": "a",
        "resolucao": "Agentes abstratos ou universais ('a sociedade', 'nós', 'alguém') são considerados agentes nulos pela banca do INEP, zerando os 40 pontos daquele elemento."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Em um texto do ENEM, o autor escreve no D1: 'A tecnologia é a única culpada pelo isolamento dos jovens.' No D2, escreve: 'A tecnologia é indispensável e não tem qualquer impacto negativo na sociabilidade juvenil.'\nEssa divergência interna frontal entre parágrafos destrói a nota de qual competência?",
        "alternativas": {
            "a": "Competência 3, por quebra absoluta de coerência interna e contradição insolúvel no projeto de texto.",
            "b": "Competência 1, por incorreção léxica no emprego da palavra tecnologia em dois contextos.",
            "c": "Competência 5, por impedir a identificação do público-alvo da intervenção escolar.",
            "d": "Competência 4, pela falta de conjunção alternativa na ligação dos parágrafos divergentes.",
            "e": "Competência 2, por demonstrar excesso de conhecimento dialético hegeliano sobre o mundo."
        },
        "gabarito": "a",
        "resolucao": "A contradição lógica entre as partes de um mesmo texto atenta diretamente contra o princípio da não contradição, rebaixando a Competência 3 para o nível 1 ou 2 (40 ou 80 pontos)."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP06",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Assinale a alternativa que apresenta um elemento de coesão referencial por HIPERÔNIMO adequado para retomar a expressão 'a Floresta Amazônica':",
        "alternativas": {
            "a": "'esse bioma vital para o equilíbrio climático do planeta'.",
            "b": "'essa cidade populosa cheia de arranha-céus e fábricas poluentes'.",
            "c": "'esse rio navegável que deságua na bacia do rio da Prata'.",
            "d": "'esse elemento abstrato da metafísica existencialista moderna'.",
            "e": "'esse mineral precioso extraído de minas subterrâneas profundas'."
        },
        "gabarito": "a",
        "resolucao": "'Bioma' é hiperônimo (termo de classe mais abrangente) em relação à Amazônica (hipônimo específico), garantindo retomada coesiva elegante e sem repetições (Competência 4)."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Quando um candidato escreve uma redação com 6 linhas totais na folha definitiva de redação do ENEM, a consequência oficial do exame é:",
        "alternativas": {
            "a": "Nota zero sumária em todo o exame por não atingir o limite mínimo obrigatório de sete linhas manuscritas.",
            "b": "Correção proporcional atribuindo-se 20% da pontuação em cada competência avaliativa.",
            "c": "Avaliação normal com advertência formal anotada no espelho eletrônico do participante.",
            "d": "Bonificação especial por demonstrar extraordinária capacidade de síntese e concisão poética.",
            "e": "Obrigatoriedade de realizar prova oral complementar perante a diretoria de exames."
        },
        "gabarito": "a",
        "resolucao": "O edital do ENEM estipula que textos com até 7 linhas manuscritas recebem nota zero sumária (insuficiência de texto para avaliação)."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "O uso de repertório baseado em 'senso comum' (ex.: 'todo mundo sabe que o ser humano é egoísta por natureza') acarreta qual impacto na nota da Competência 2?",
        "alternativas": {
            "a": "Não é considerado repertório legitimado, impedindo que o texto alcance os níveis 4 e 5 (160 ou 200 pontos).",
            "b": "Garante nota máxima de 200 pontos por refletir a sabedoria popular transmitida pelas famílias.",
            "c": "Zera a redação imediatamente por violar os postulados da antropologia científica moderna.",
            "d": "Gera perda de pontos exclusiva na Competência 5 por não apresentar dados orçamentários.",
            "e": "Obriga o corretor a consultar dicionários de provérbios folclóricos regionais."
        },
        "gabarito": "a",
        "resolucao": "Afirmações de senso comum não são legitimadas por áreas do conhecimento formal, bloqueando o avanço na grade da Competência 2."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Em relação à seleção de argumentos na Competência 3, a escolha de exemplos isolados e anedóticos (como o relato da experiência do vizinho do candidato) acarreta:",
        "alternativas": {
            "a": "Fragilidade no poder de generalização e baixa consistência argumentativa, reduzindo o nível da competência.",
            "b": "Aumento da credibilidade do texto por apresentar testemunho ocular in loco dos acontecimentos.",
            "c": "Penalização gravíssima na Competência 1 por inclusão indevida de dados sigilosos particulares.",
            "d": "Anulação sumária do texto por violação da Lei Geral de Proteção de Dados Pessoais.",
            "e": "Nota máxima de 200 pontos por transformar a dissertação em crônica de costumes urbanos."
        },
        "gabarito": "a",
        "resolucao": "Argumentos anedóticos de esfera privada não possuem força probatória nem representatividade sociológica em um texto dissertativo formal, penalizando a C3."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP06",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Assinale a opção em que o conectivo grifado expressa uma relação de CONFORMIDADE adequada para introduzir repertório teórico:",
        "alternativas": {
            "a": "'Conforme assevera o geógrafo Milton Santos, a cidadania no país permanece incompleta...'",
            "b": "'Embora assevera o geógrafo Milton Santos, a cidadania no país permanece incompleta...'",
            "c": "'Portanto assevera o geógrafo Milton Santos, a cidadania no país permanece incompleta...'",
            "d": "'Caso assevera o geógrafo Milton Santos, a cidadania no país permanece incompleta...'",
            "e": "'A fim de que assevera o geógrafo Milton Santos, a cidadania no país permanece incompleta...'"
        },
        "gabarito": "a",
        "resolucao": "'Conforme' (assim como 'Segundo', 'Consoante', 'De acordo com') é conjunção subordinativa conformativa, perfeitamente adequada para alinhar o repertório do autor à reflexão."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na Competência 5, o elemento 'Detalhamento' tem como propósito pedagógico e técnico:",
        "alternativas": {
            "a": "Acrescentar uma explicação, justificativa, desdobramento ou exemplo sobre um dos outros quatro elementos.",
            "b": "Escrever o nome completo do candidato e o número do seu documento de identidade.",
            "c": "Repetir a frase-tema integralmente sem alterar nenhuma vírgula ou acento gráfico.",
            "d": "Listar os nomes de dez cidades brasileiras onde a medida nunca foi implementada.",
            "e": "Descrever a cor do uniforme dos funcionários que serão contratados pelo projeto."
        },
        "gabarito": "a",
        "resolucao": "O detalhamento é a informação adicional que especifica um elemento (ex.: detalhar a ação dizendo 'tais como oficinas e cartilhas'; detalhar o agente dizendo 'órgão responsável pela infraestrutura')."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A inserção de trechos em formato de poema, oração religiosa, mensagem ao corretor ou trechos desconectados propositais no meio do texto configura:",
        "alternativas": {
            "a": "Forma deliberada de anulação da redação (parte desconectada), resultando em nota zero sumária.",
            "b": "Demonstração de virtuosismo estilístico que eleva a pontuação da Competência 2 para 200 pontos.",
            "c": "Desconto de apenas 40 pontos na Competência 4 por quebra temporária do fluxo sintático.",
            "d": "Bonificação atribuída pelo Ministério dos Direitos Humanos pela coragem poética demonstrada.",
            "e": "Procedimento padrão aceito pelas bancas desde que o texto totalize trinta linhas completas."
        },
        "gabarito": "a",
        "resolucao": "A presença de partes deliberadamente desconectadas (receitas de bolo, hinos de futebol, recados ao corretor) anula a redação com nota zero (critério de anulação por deboche/fraude)."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP06",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "O uso recorrente da palavra 'onde' com valor de conectivo temporal ou causal (ex.: 'Vivemos em um século onde a tecnologia domina') constitui desvio avaliado em:",
        "alternativas": {
            "a": "Competência 1 (regência e precisão da norma culta) e Competência 4 (emprego impróprio de recurso coesivo espacial).",
            "b": "Competência 5, por desviar o foco da proposta para noções de geolocalização por satélite.",
            "c": "Competência 3, por gerar confusão conceitual na cabeça dos filósofos contemporâneos.",
            "d": "Competência 2, por desrespeitar os gêneros jornalísticos de imprensa investigativa.",
            "e": "Nenhuma competência, pois a gramática normativa recomenda o uso de 'onde' para tempo e espaço."
        },
        "gabarito": "a",
        "resolucao": "O pronome relativo 'onde' só deve ser empregado para retomar lugares físicos e espaciais concretos. Seu uso para retomar tempo, conceitos ou ideias abstratas acarreta perda em C1 e C4."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Ao redigir os parágrafos de desenvolvimento, o participante que se limita a elencar uma série de dados numéricos sem explicar a causa social e o efeito humano do problema produz um texto:",
        "alternativas": {
            "a": "Predominantemente expositivo, incapaz de alcançar o nível 5 na Competência 3 por carência de autoria argumentativa.",
            "b": "Perfeito e inatacável, pois a matemática é a rainha das ciências e dispensa argumentações subjetivas.",
            "c": "Nulo em razão da proibição legal de utilizar números arábicos em provas de redação escolar.",
            "d": "Poético e lírico, assemelhando-se às composições da literatura parnasiana brasileira.",
            "e": "Alinhado à tipologia narrativa de ficção com personagens quantitativos verossímeis."
        },
        "gabarito": "a",
        "resolucao": "Listar dados sem interpretá-los desfigura a tipologia dissertativo-argumentativa: o texto torna-se um relatório expositivo frio, sendo penalizado nas Competências 2 e 3."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere o seguinte repertório: citação da série ficcional 'Black Mirror' para discutir privacidade e algoritmos. Esse repertório é aceito como legítimo pela banca do ENEM?",
        "alternativas": {
            "a": "Sim, pois manifestações da cultura pop (filmes, séries, canções) pertencem à área das artes e da comunicação social reconhecida.",
            "b": "Não, pois o INEP apenas aceita citações de filósofos que tenham vivido antes do século XIX.",
            "c": "Apenas se o candidato comprovar que é assinante do serviço de streaming na folha de respostas.",
            "d": "Não, visto que obras audiovisuais estrangeiras são proibidas por portarias do MEC.",
            "e": "Sim, contanto que o candidato traduza o nome da série para a língua guarani tradicional."
        },
        "gabarito": "a",
        "resolucao": "Filmes, séries, músicas, pinturas e peças teatrais são obras de arte e comunicação legitimadas. Se conectadas de forma produtiva ao tema, cumprem plenamente a exigência da Competência 2."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Um participante apresenta duas propostas completas de intervenção social em seu parágrafo de conclusão. Como a banca do INEP procede na correção da Competência 5?",
        "alternativas": {
            "a": "Avalia as duas propostas isoladamente e atribui a nota final correspondente à proposta que obtiver a maior pontuação.",
            "b": "Soma a pontuação das duas propostas e divide o resultado por dois para obter a média aritmética.",
            "c": "Zera a Competência 5 por ter ultrapassado a quantidade limite de soluções permitida.",
            "d": "Exige que o corretor escolha por sorteio qual das duas propostas deve ser pontuada.",
            "e": "Penaliza o texto na Competência 3 por incapacidade de tomar uma decisão definitiva."
        },
        "gabarito": "a",
        "resolucao": "A regra oficial do INEP para a Competência 5 é clara: havendo mais de uma proposta, a banca avalia cada uma de forma autônoma e computa a nota daquela mais completa."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em 2 Etapas Obrigatórias
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere o seguinte desenvolvimento 1:\n'De início, vale analisar a omissão governamental no acolhimento dos refugiados. O filósofo grego Platão, no livro VII de A República, apresenta a famosa Alegoria da Caverna, onde pessoas acorrentadas veem apenas sombras na parede e acham que aquilo é a verdade. Desse modo, o Estado brasileiro precisa criar mais abrigos para os migrantes.'\nAvalie a qualidade do repertório sociocultural à luz da grade da Competência 2 do INEP.",
        "alternativas": {
            "a": "O repertório é legitimado (Platão), porém é improdutivo no texto, pois o candidato não estabeleceu nenhuma relação lógica analítica entre a Alegoria da Caverna e a carência material de abrigos estatais para refugiados.",
            "b": "O parágrafo é um modelo impecável de argumentação dialética, alcançando 200 pontos na Competência 2 sem restrições conceituais.",
            "c": "A citação é considerada ilegal pelo INEP por recorrer a autores gregos em debates sobre legislação de migração contemporânea.",
            "d": "Houve plágio evidente da mitologia nórdica antiga, resultando em nota zero na redação do candidato.",
            "e": "O candidato errou a referência, pois a Alegoria da Caverna foi formulada originalmente por Aristóteles em sua obra Poética."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Classificar o repertório mobilizado segundo os 3 critérios do INEP: 1) Legitimidade: sim, Platão é consagrado; 2) Pertinência: duvidosa, pois a caverna trata da ilusão dos sentidos e do conhecimento; 3) Produtividade: nula, pois o texto não explica como a caverna se conecta aos abrigos.\n- **Etapa 2:** Julgar a nota final da Competência 2: repertório legítimo sem uso produtivo bloqueia a nota no nível 3 (120 pontos), impedindo a progressão para os níveis de excelência (160 ou 200)."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP06",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Leia com atenção os conectivos empregados em um texto:\n- Abertura de D1: 'Em primeiro lugar,...'\n- Abertura de D2: 'Em segundo lugar,...'\n- Abertura da Conclusão: 'Portanto,...'\nNo interior dos parágrafos, o candidato empregou conectivos como 'nesse sentido', 'além disso', 'contudo', 'por conseguinte' e pronomes anafóricos sem desvios de regência.\nDe acordo com a Cartilha do Participante do INEP, esse desempenho na Competência 4 merece:",
        "alternativas": {
            "a": "Nível 5 (200 pontos), pois apresenta repertório coesivo diversificado interparágrafos (em mais de dois pontos) e excelente articulação intraparágrafo sem inadequações.",
            "b": "Nível 2 (80 pontos), em razão da proibição estrita de usar expressões ordinais como 'primeiro' e 'segundo' na abertura de blocos argumentativos.",
            "c": "Nível 3 (120 pontos), pois o INEP exige obrigatoriamente a presença de termos em latim clássico para atestar proficiência conectiva.",
            "d": "Nota zero automática, visto que a repetição de elementos de numeração anula a validade da prova dissertativa.",
            "e": "Penalização grave por ausência de conectivos temporais indicativos de eras geológicas pré-históricas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Conferir os critérios matemáticos da Competência 4: a) Coesão interparágrafos em pelo menos 2 momentos iniciais (presente em D1, D2 e Conclusão); b) Coesão intraparágrafo com ampla variedade e sem excesso de repetições.\n- **Etapa 2:** Concluir pela nota máxima: o uso de conectivos ordinais e marcadores argumentativos clássicos é formalmente chancelado pelo INEP como coesão interparágrafos plena, garantindo 200 pontos."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Um participante formula o seguinte parágrafo de desenvolvimento sobre o trabalho infantil:\n'Por que ainda existem tantas crianças trabalhando nas feiras do Brasil? Será que o governo não enxerga essa realidade triste? Até quando as famílias pobres terão que sacrificar o futuro de seus filhos para conseguir comprar comida? É preciso que a sociedade acorde.'\nSob o prisma da Competência 3 da Matriz de Referência do ENEM, esse texto deve ser avaliado no:",
        "alternativas": {
            "a": "Nível 2 (80 pontos), pois o autor limitou-se a fazer questionamentos retóricos sem apresentar argumentos consistentes, fatos ou fundamentação teórica para respondê-los.",
            "b": "Nível 5 (200 pontos), em razão do método socrático inovador que estimula o senso crítico do leitor sem impor dogmas ideológicos.",
            "c": "Nível 1 (40 pontos), porque o uso de pontos de interrogação é expressamente vedado na tipologia dissertativa acadêmica.",
            "d": "Nível 4 (160 pontos), com desconto mínimo apenas pela brevidade da frase de encerramento do parágrafo.",
            "e": "Processo de anulação sumária por desrespeito às convenções gramaticais da pontuação interrogativa direta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a função argumentativa do parágrafo: a cartilha do INEP aponta que parágrafos compostos unicamente por perguntas retóricas deixam de cumprir o papel de argumentar, transferindo a responsabilidade da resposta ao leitor.\n- **Etapa 2:** Definir o nível da Competência 3: sem selecionar argumentos sólidos nem interpretá-los criticamente, o texto apresenta argumentação inconsistente e desarticulada, caindo no nível 2 (80 pontos)."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Analise a proposta de intervenção social a seguir:\n'Infere-se, portanto, que medidas são imperiosas para valorizar o patrimônio indígena. Cabe à Fundação Nacional dos Povos Indígenas (FUNAI), autarquia responsável pela política indigenista, delimitar e proteger as terras demarcadas, mediante aumento de fiscalização com forças de segurança e uso de tecnologia de drones, a fim de assegurar a preservação cultural e a sobrevivência física dessas comunidades.'\nIdentifique os elementos válidos presentes e a respectiva pontuação na Competência 5.",
        "alternativas": {
            "a": "Apresenta os 5 elementos (Agente: FUNAI; Detalhamento do agente: autarquia responsável...; Ação: delimitar e proteger terras; Meio/Modo: mediante aumento de fiscalização...; Efeito: a fim de assegurar...), atingindo 200 pontos plenos.",
            "b": "Apresenta apenas 3 elementos, atingindo 120 pontos, pois a citação da sigla FUNAI não é aceita como agente oficial pelo edital.",
            "c": "Atinge 160 pontos pela ausência de verbo de ação no tempo pretérito imperfeito do modo subjuntivo.",
            "d": "Atinge zero pontos por tratar de comunidades indígenas, assunto regulado exclusivamente pelo direito internacional.",
            "e": "Atinge 80 pontos porque drones não possuem autorização da Agência Nacional de Aviação Civil para sobrevoar florestas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Rastrear analiticamente cada componente: 1) Agente = FUNAI; 2) Detalhamento do agente = 'autarquia responsável pela política indigenista'; 3) Ação = delimitar e proteger as terras demarcadas; 4) Meio/Modo = mediante aumento de fiscalização com forças de segurança e uso de tecnologia de drones; 5) Efeito = a fim de assegurar a preservação cultural e a sobrevivência física.\n- **Etapa 2:** Calcular a pontuação oficial: 5 elementos válidos x 40 pontos = 200 pontos (Nível 5)."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere o seguinte período escrito na folha definitiva:\n'Os problemas ambientais urbanos decorrem do consumismo exagerado. Onde a população descarta lixo nas ruas sem pensar nas enchentes.'\nSob o prisma da microestrutura sintática avaliada na Competência 1, o trecho contém:",
        "alternativas": {
            "a": "Uma falha grave de estrutura sintática denominada 'truncamento de períodos', em que a oração subordinada adjetiva foi indevidamente isolada por ponto final.",
            "b": "Um caso exemplar de polissíndeto coordenativo estilístico aprovado pelos gramáticos normativos.",
            "c": "Um erro de acentuação gráfica na palavra 'população' decorrente do emprego do til em sílaba final.",
            "d": "Uma violação direta aos direitos humanos por responsabilizar cidadãos comuns pelos alagamentos urbanos.",
            "e": "Um anacoluto poético que eleva o texto à categoria de prosa literária de alto padrão estético."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a sintaxe do fragmento: 'Onde a população descarta lixo...' é uma oração subordinada com conectivo relativo. Ela não possui verbo principal autônomo nem sentido fechado.\n- **Etapa 2:** Diagnosticar a falha sintática: ao colocar ponto final antes de 'Onde', o autor truncou o período, quebrando o fluxo da oração principal anterior. Esse truncamento quebra a estrutura e é penalizado na Competência 1."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A respeito do conceito de 'Projeto de Texto Estratégico' (Nível 5 da Competência 3), assinale a opção que define com exatidão suas características essenciais:",
        "alternativas": {
            "a": "Planejamento prévio evidente com encadeamento hierarquizado de premissas, ausência de lacunas de argumentação e desenvolvimento harmonioso e aprofundado de todos os pontos anunciados na introdução.",
            "b": "Utilização exclusiva de palavras com mais de quatro sílabas e citações diretas de dezesseis filósofos gregos clássicos.",
            "c": "Cópia inteligente de frases dos enunciados de ciências humanas para preencher exatamente trinta linhas sem rascunho.",
            "d": "Inclusão de duas propostas de intervenção na introdução e encerramento do texto com poema rimado em redondilha maior.",
            "e": "Defesa de posicionamentos contraditórios em cada um dos parágrafos para demonstrar imparcialidade jornalística absoluta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Resgatar a definição da Cartilha do INEP para o nível 5 de C3: texto que apresenta projeto com marcas claras de autoria, articulação sistemática entre tese, argumentos e desfecho, sem saltos no raciocínio.\n- **Etapa 2:** Validar a opção: o projeto estratégico cumpre as promessas da introdução, desdobra cada causa com fundamentação sólida e culmina em uma intervenção que soluciona os nós críticos debatidos."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP06",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Analise a coesão do parágrafo abaixo:\n'A saúde pública no Brasil enfrenta graves desafios. A saúde pública precisa de mais verbas. A saúde pública atende milhões de pessoas diariamente. Os hospitais da saúde pública estão superlotados.'\nA repetição contínua da expressão 'A saúde pública' ilustra uma insuficiência avaliada pela Competência 4 como:",
        "alternativas": {
            "a": "Monotonia lexical severa por ausência de mecanismos de substituição anafórica (pronomes, elipses, hiperônimos ou sinônimos), rebaixando a nota para níveis inferiores.",
            "b": "Excelente domínio retórico da figura de estilo anáfora que reforça a urgência das políticas públicas hospitalares.",
            "c": "Falha de concordância nominal obrigatória entre o substantivo feminino e os adjetivos que o acompanham.",
            "d": "Desvio temático que aproxima a dissertação escolar do gênero textual prescrição médica farmacêutica.",
            "e": "Adequação plena ao padrão culto formal que valoriza a reiteração mecânica de termos para evitar ambiguidades."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o fenômeno textual: a expressão é reiterada quatro vezes no mesmo parágrafo sem qualquer esforço de elipse ('Ela precisa', 'O sistema atende') ou sinonímia ('o SUS', 'o setor público de saúde').\n- **Etapa 2:** Julgar na matriz da C4: a ausência de recursos anafóricos diversificados configura repetição vocabular excessiva e repertório coesivo precário, limitando a pontuação aos níveis 2 ou 3 (80 ou 120 pontos)."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere as seguintes formulações para a proposta de intervenção na Competência 5:\nI. 'O Ministério da Saúde deve investir mais dinheiro nas periferias.'\nII. 'O Ministério da Saúde deve destinar recursos orçamentários para a ampliação de postos de atendimento básico nas periferias, por meio de fundos federais vinculados ao SUS, a fim de garantir atendimento médico preventivo aos moradores dessas localidades, tais como consultas e vacinação regular.'\nA comparação entre as duas formulações evidencia que:",
        "alternativas": {
            "a": "A formulação I é rudimentar e incompleta (agente e ação vaga, sem detalhamento), enquanto a II é exemplar, contemplando os cinco elementos com riqueza de detalhamento.",
            "b": "A formulação I é superior por ser direta, enquanto a formulação II peca pelo excesso de dados irrelevantes ao leitor.",
            "c": "Ambas as formulações atingem a pontuação máxima de 200 pontos, pois ambas citam o Ministério da Saúde como agente executor.",
            "d": "A formulação II deve ser zerada por apresentar linguagem técnica excessiva que dificulta o trabalho dos corretores.",
            "e": "A formulação I desrespeita os direitos humanos por exigir investimentos monetários em tempos de austeridade fiscal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmontar a proposta I: 'Ministério da Saúde' (Agente) + 'deve investir mais dinheiro' (Ação vaga). Faltam meio/modo, efeito e detalhamento -> pontua no máximo 80 pontos.\n- **Etapa 2:** Desmontar a proposta II: Agente (Ministério) + Ação (destinar recursos para ampliação de postos) + Meio/Modo (por meio de fundos federais vinculados ao SUS) + Efeito (a fim de garantir atendimento preventivo) + Detalhamento da ação ('tais como consultas e vacinação regular') -> 200 pontos plenos."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A Cartilha do INEP determina que um repertório é 'legitimado por área do conhecimento' quando provém de campos consolidados do saber formal. Assinale a opção que apresenta um exemplo de repertório sociocultural LEGITIMADO:",
        "alternativas": {
            "a": "Citação do conceito de 'Cidadania de Papel' do escritor Gilberto Dimenstein para demonstrar o abismo entre leis constitucionais e efetividade prática.",
            "b": "Relato de uma piada contada em um grupo de aplicativos de mensagens instantâneas por um parente do candidato.",
            "c": "Menção a um boato anônimo que circulou em fóruns de jogos eletrônicos sobre a economia do café no Brasil colonial.",
            "d": "Frase de efeito sem autoria conhecida encontrada gravada na parede de um ponto de ônibus da cidade.",
            "e": "Opinião pessoal de um colega de turma do ensino fundamental sobre o comportamento das aves migratórias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Revisar a definição de legitimidade do INEP: áreas do conhecimento humano formalizadas (Filosofia, Sociologia, Literatura, História, Geografia, Ciência, Arte, Direito).\n- **Etapa 2:** Contrastar as alternativas: a obra de Gilberto Dimenstein é um clássico do jornalismo e da sociologia educacional brasileira, constituindo repertório legitimado de alto impacto analítico."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Em uma redação sobre o tema 'Desafios para o enfrentamento da invisibilidade do trabalho de cuidado no Brasil', o candidato estrutura D1 afirmando que 'a divisão sexual do trabalho sobrecarrega as mulheres'. No entanto, em vez de fundamentar essa afirmação, passa a narrar a rotina matinal de sua avó que acorda cedo para preparar o café e varrer a casa.\nDo ponto de vista da Competência 3, essa escolha argumentativa resulta em:",
        "alternativas": {
            "a": "Substituição do aprofundamento analítico por relato pessoal subjetivo, comprometendo a densidade argumentativa e o projeto de texto da dissertação.",
            "b": "Elevação imediata da nota para o nível máximo pela demonstração comovente de empatia e afeto familiar.",
            "c": "Atribuição de nota zero automática por inclusão indevida de pessoas com mais de sessenta anos no texto dissertativo.",
            "d": "Compensação de pontos na Competência 1 pela beleza estética do vocabulário afetuoso utilizado na narrativa.",
            "e": "Desconto de pontos apenas se a avó do participante residir em área rural sem cobertura de saneamento básico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Lembrar o gênero exigido: texto dissertativo-argumentativo em prosa, no qual a generalização analítica sobre dinâmicas sociais macroestruturais é mandatória.\n- **Etapa 2:** Avaliar o desvio metodológico: a micro-história pessoal e anedótica da avó não comprova a estrutura socioeconômica nacional, gerando lacuna na argumentação e fragilizando o projeto de texto (C3)."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP06",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Analise a ligação entre estes períodos:\n'O etarismo nas empresas impede que profissionais maduros continuem no mercado de trabalho. Por outro lado, trabalhadores com mais de cinquenta anos frequentemente relatam preconceito velado em entrevistas de emprego.'\nO operador argumentativo 'Por outro lado' foi empregado de forma:",
        "alternativas": {
            "a": "Inadequada, pois estabelece contraposição ou alternância quando o segundo período traz um dado que soma ou ratifica o argumento do primeiro.",
            "b": "Perfeita, pois o conector adversativo deve ser empregado sempre que houver menção a profissionais de diferentes faixas etárias.",
            "c": "Incorreta exclusivamente por se tratar de um termo coloquial proscrito pelos dicionários formais de língua portuguesa.",
            "d": "Adequada apenas se a palavra 'outro' for substituída pelo pronome demonstrativo neutro 'aquilo'.",
            "e": "Nula por caracterizar redundância semântica em períodos compostos por coordenação sindética adversativa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o sentido das orações: a oração 1 diz que o etarismo bloqueia profissionais; a oração 2 confirma o fato por meio dos relatos em entrevistas. Trata-se de uma relação de adição/comprovação, e não de oposição.\n- **Etapa 2:** Diagnosticar o erro de coesão (C4): 'Por outro lado' é conector de contraste/alternativa. O uso de conector com valor semântico inadequado configura erro coesivo clássico penalizado na Competência 4."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere um texto em que o participante redige uma crônica em primeira pessoa sobre um dia em que visitou uma aldeia indígena, com descrições poéticas, metáforas sobre pássaros e diálogos diretos com os personagens locais.\nComo a banca examinadora do ENEM avalia esse texto sob o prisma da Competência 2?",
        "alternativas": {
            "a": "Atribui nota zero à redação por desrespeito absoluto ao tipo textual dissertativo-argumentativo em prosa exigido pelo exame.",
            "b": "Atribui pontuação máxima de 200 pontos pela extraordinária sensibilidade lírica demonstrada na composição literária.",
            "c": "Desconta 40 pontos na Competência 1 e encaminha o texto para publicação na coletânea do Ministério da Cultura.",
            "d": "Avalia o texto normalmente nas outras quatro competências, descontando apenas metade dos pontos na Competência 2.",
            "e": "Determina a revisão da prova por um especialista em literatura de cordel e tradições folclóricas populares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Verificar a regra editalícia sobre tipologia textual: a prova do ENEM exige imperativamente texto 'dissertativo-argumentativo em prosa'.\n- **Etapa 2:** Identificar a sanção compulsória: textos que configuram outros gêneros (poemas, crônicas narrativas puras, narrativas de ficção, receitas) recaem no critério de não atendimento ao tipo textual, zerando sumariamente todo o exame."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Em relação à proposta de intervenção social, a oração: 'mediante a destinação de 2% do Produto Interno Bruto (PIB) municipal para a revitalização de praças públicas' desempenha tecnicamente a função de:",
        "alternativas": {
            "a": "Meio ou Modo (com detalhamento orçamentário específico), explicitando a forma prática pela qual a ação será viabilizada financeiramente.",
            "b": "Agente público primário com atribuição legislativa expressa no texto da Constituição Federal.",
            "c": "Efeito social abstrato voltado à pacificação universal dos espíritos comunitários urbanos.",
            "d": "Tópico frasal da introdução do texto dissertativo-argumentativo em prosa formal.",
            "e": "Expressão poética figurada desprovida de qualquer aplicação factual em políticas urbanas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o valor da locução prepositiva 'mediante': ela introduz o meio, recurso ou instrumento utilizado para operacionalizar uma finalidade.\n- **Etapa 2:** Classificar no modelo do INEP: trata-se do elemento 'Meio/Modo' ('mediante a destinação...'), já trazendo em seu bojo um detalhamento quantitativo da verba ('2% do PIB municipal'), conferindo solidez à proposta."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere o seguinte repertório utilizado em uma redação sobre democratização do acesso à cultura:\n'O acesso à cultura no Brasil é desigual, assemelhando-se ao conceito de Capitais de Pierre Bourdieu, segundo o qual o capital cultural acumulado pelas classes dominantes perpetua a exclusão das camadas populares.'\nSob a perspectiva da Competência 2, esse trecho merece ser pontuado como:",
        "alternativas": {
            "a": "Repertório legítimo, pertinente e plenamente produtivo, visto que o conceito de capital cultural é transposto com exatidão para explicar a exclusão cultural contemporânea.",
            "b": "Repertório ilegítimo, pois conceitos sociológicos de origem francesa não podem ser aplicados ao contexto periférico da América Latina.",
            "c": "Citação puramente decorativa sem qualquer nexo argumentativo com a barreira de acesso aos aparelhos culturais.",
            "d": "Uso incorreto da teoria, visto que Pierre Bourdieu afirmava que todas as pessoas nascem com o mesmo capital cultural.",
            "e": "Infração ao padrão formal por não citar o ano e a página de edição do livro A Distinção."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a legitimidade da fonte: Pierre Bourdieu é um dos maiores sociólogos da educação e da cultura do século XX.\n- **Etapa 2:** Analisar a produtividade do conceito: o conceito de 'capital cultural' é aplicado com precisão cirúrgica para justificar por que classes populares enfrentam barreiras invisíveis no consumo e na produção cultural, garantindo nota máxima em C2."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP06",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere a gradação de níveis da Competência 4 na Cartilha do INEP:\n- Nível 3 (120 pts): 'Estruturação mediana, com inadequações e/ou repetições.'\n- Nível 4 (160 pts): 'Estruturação adequada, poucas inadequações e repertório diversificado de recursos coesivos.'\n- Nível 5 (200 pts): 'Estruturação expressiva, sem inadequações e repertório coesivo diversificado (inter e intraparágrafos).'\nUm estudante que utiliza conectivos com adequação dentro de todos os parágrafos, mas NÃO coloca nenhum conectivo interparágrafos no início de D1, D2 ou Conclusão, receberá no máximo qual pontuação?",
        "alternativas": {
            "a": "Nível 4 (160 pontos), pois a ausência de conectivos interparágrafos em posição inicial impede o alcance do nível 5 segundo a regra oficial.",
            "b": "Nível 5 (200 pontos), pois a coesão interna supre integralmente a necessidade de transições entre os parágrafos.",
            "c": "Nível 1 (40 pontos), pela desconsideração sumária da macroestrutura formal da prova dissertativa.",
            "d": "Nota zero automática na Competência 4 por quebra dos padrões estéticos do edital de inscrição.",
            "e": "Bonificação compensatória na Competência 3 pela autonomia concedida à imaginação do leitor."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Revisar a diretriz taxativa do INEP para os 200 pontos de C4: presença expressiva de recursos coesivos interparágrafos (no mínimo em dois inícios de parágrafos entre D1, D2 e Conclusão).\n- **Etapa 2:** Aplicar o limitador oficial: mesmo com coesão intraparágrafo impecável, a ausência de operadores interparágrafos de abertura rebaixa compulsoriamente a nota para 160 pontos (nível 4)."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Na avaliação da Competência 1, qual das seguintes ocorrências NÃO é classificada como 'desvio gramatical', mas sim como 'falha de estrutura sintática'?",
        "alternativas": {
            "a": "O truncamento de períodos decorrente do isolamento indevido de uma oração subordinada por ponto final.",
            "b": "A grafia incorreta de uma palavra com 's' no lugar de 'z' segundo a norma ortográfica vigente.",
            "c": "A concordância verbal inadequada entre um sujeito plural e um verbo flexionado no singular.",
            "d": "O emprego indevido do acento grave indicativo de crase antes de substantivo masculino.",
            "e": "A ausência de vírgula obrigatória para separar um adjunto adverbial de tempo deslocado de longa extensão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir as duas categorias avaliadas na Competência 1: 1) Desvios (ortografia, acentuação, crase, concordância, regência, colocação pronominal); 2) Falhas de estrutura sintática (truncamento e justaposição).\n- **Etapa 2:** Identificar a falha sintática: o truncamento (ou a justaposição) afeta a arquitetura da frase inteira, sendo classificado como falha estrutural e não como mero desvio pontual de convenção."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Um participante defende em seu D1 a urgência de preservar o meio ambiente por meio do reflorestamento. Em seu D2, afirma categoricamente que qualquer regulação ambiental atrasa o desenvolvimento econômico e que todas as florestas devem ser convertidas em pastagens agropecuárias.\nSob a ótica do Projeto de Texto da Competência 3, essa contradição frontal:",
        "alternativas": {
            "a": "Invalida a coerência global do texto, resultando em rebaixamento para os níveis mais baixos da Competência 3 por contradição interna insanável.",
            "b": "Garante pontuação máxima na Competência 3 por contemplar os dois lados da controvérsia política com neutralidade.",
            "c": "Afeta unicamente a Competência 1 por incorreção na escolha dos campos semânticos das palavras empregadas.",
            "d": "Provoca anulação automática de todas as provas do exame sob acusação formal de falsidade ideológica.",
            "e": "É permitida desde que o participante declare apoio ao agronegócio sustentável na folha de rosto."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o princípio da consistência argumentativa: um texto dissertativo disserta em defesa de UMA tese coerente ao longo de toda a sua extensão.\n- **Etapa 2:** Diagnosticar o efeito da contradição: afirmar A no D1 e não-A no D2 anula o projeto de texto, pois o autor se contradiz sobre o próprio núcleo de princípios de sua argumentação, desmoronando a C3 para níveis residuais."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Analise a proposta de intervenção social formulada em uma redação:\n'Portanto, o Ministério da Educação deve reformular a grade curricular das escolas públicas, por meio da publicação de diretrizes pedagógicas atualizadas, com o objetivo de incluir aulas obrigatórias de combate ao preconceito racial desde os anos iniciais. Assim, construindo uma sociedade mais fraterna e igualitária.'\nEm relação ao fechamento da intervenção, o período 'Assim, construindo uma sociedade mais fraterna e igualitária' apresenta qual problema técnico?",
        "alternativas": {
            "a": "Apresenta truncamento sintático em razão do uso de uma oração reduzida de gerúndio isolada por ponto final, com impacto direto na Competência 1.",
            "b": "Invalida o efeito da intervenção social, zerando sumariamente a nota da Competência 5 na grade de correção.",
            "c": "Transgide os limites do bom senso por propor o combate ao preconceito no ambiente escolar de ensino fundamental.",
            "d": "Elimina o elemento Agente público da intervenção, rebaixando a pontuação total para apenas 40 pontos.",
            "e": "Constitui desacato a autoridade pública federal por prescrever deveres ao Ministério da Educação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Observar a sintaxe do período final: 'Assim, construindo...' é uma oração subordinada reduzida de gerúndio. Ela não se sustenta como período autônomo sem uma oração principal completa.\n- **Etapa 2:** Avaliar o impacto nas competências: a proposta na C5 continua tendo seus elementos contabilizados, mas o truncamento sintático do período gera penalidade na Competência 1."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "Considere o seguinte uso de dados estatísticos na redação:\nO candidato transcreve textualmente da prova: 'Segundo o IBGE, 48% dos domicílios não têm saneamento.' E em seguida conclui: 'Isso é muito ruim e precisa mudar.'\nSob o prisma da Competência 2 e da Competência 3, essa prática:",
        "alternativas": {
            "a": "Caracteriza uso de dados motivadores sem produtividade crítica autoral, prendendo o texto nos níveis médios da grade de correção.",
            "b": "Garante nota máxima de 200 pontos em ambas as competências pela precisão matemática dos números citados.",
            "c": "Configura crime de plágio contra os servidores públicos do Instituto Brasileiro de Geografia e Estatística.",
            "d": "Elimina a necessidade de apresentar repertório sociocultural externo nos demais parágrafos do texto.",
            "e": "Resulta em expulsão imediata do candidato do processo seletivo do Sistema de Seleção Unificada."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o status do dado motivador: cópias puras da coletânea não pontuam como repertório legitimado externo (C2).\n- **Etapa 2:** Analisar a autoria (C3): lançar o dado com o comentário simplista 'Isso é muito ruim' não constitui aprofundamento argumentativo, mantendo o texto preso no nível 3."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "matriz-avaliacao-inep-cinco-competencias",
        "enunciado": "A nota 1000 na redação do ENEM é conferida quando o candidato alcança a pontuação máxima (200 pontos) nas cinco competências simultaneamente por dois avaliadores independentes. O aspecto mais determinante que diferencia uma redação 960 de uma redação 1000 costuma residir:",
        "alternativas": {
            "a": "Na absoluta consistência do projeto de texto (C3) aliada à ausência quase total de desvios e falhas sintáticas na modalidade escrita formal (C1).",
            "b": "No número de páginas do rascunho preenchidas durante os primeiros trinta minutos de aplicação da prova.",
            "c": "Na escolha do candidato em assinar o texto com caneta azul em vez de utilizar caneta de tinta preta.",
            "d": "Na inclusão de no mínimo cinco propostas de intervenção diferentes para abranger todos os ministérios.",
            "e": "No alinhamento das ideias do texto às opiniões políticas pessoais de cada um dos membros da banca."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a margem entre notas de topo no ENEM: textos 920-960 geralmente perdem pontos na C1 (2 a 3 desvios ou falha estrutural) ou na C3 (uma lacuna sutil de argumentação ou projeto com leve deslize).\n- **Etapa 2:** Concluir sobre a nota 1000: o texto nota máxima alia o rigor gramatical impecável (C1) à maturidade de um projeto estratégico sem brechas, com autoria marcante e repertório orgânico (C3)."
    }
]

# Matriz determinística para gabarito balanceado em exatamente 12 A, 12 B, 12 C, 12 D, 12 E
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3  # 60 questões: 12 de cada letra

def rebalancear_gabarito(questoes):
    questoes_rebalanceadas = []
    for i, q in enumerate(questoes):
        letra_desejada = GABARITO_ALVO[i]
        alt_atual = q["alternativas"]
        gab_atual = q["gabarito"]
        
        texto_correto = alt_atual[gab_atual]
        outras_letras = [l for l in ['a', 'b', 'c', 'd', 'e'] if l != letra_desejada]
        outros_textos = [alt_atual[l] for l in ['a', 'b', 'c', 'd', 'e'] if l != gab_atual]
        
        novas_alternativas = {}
        novas_alternativas[letra_desejada] = texto_correto
        for letra, texto in zip(outras_letras, outros_textos):
            novas_alternativas[letra] = texto
            
        novas_alternativas = {l: novas_alternativas[l] for l in ['a', 'b', 'c', 'd', 'e']}
        
        nova_q = dict(q)
        nova_q["alternativas"] = novas_alternativas
        nova_q["gabarito"] = letra_desejada
        questoes_rebalanceadas.append(nova_q)
        
    return questoes_rebalanceadas

def gerar_markdown(questoes):
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for q in questoes:
        contagem[q["gabarito"]] += 1
    print(f"Distribuição de Gabarito Cap 27: {contagem}")
    
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Matriz de Referência Oficial do INEP: As Cinco Competências Avaliativas da Redação ENEM"')
    md.append('ebook_fonte: "em-lp-c27-obj1-matriz-avaliacao-inep-cinco-competencias.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP05, EM13LP06, EM13LP15"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---\n")
    
    # Nível Básico
    md.append("## Nível Básico (Questões 1-20)\n")
    for i in range(20):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Nível Intermediário
    md.append("## Nível Intermediário (Questões 21-40)\n")
    for i in range(20, 40):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Nível Difícil
    md.append("## Nível Difícil (Questões 41-60)\n")
    for i in range(40, 60):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução Detalhada:**")
        md.append(f"{q['resolucao']}\n")
        
    # Referências
    md.append("## Referências\n")
    md.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Ensino Médio. Brasília: MEC, 2018.")
    md.append("- BRASIL. Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (INEP). A redação do ENEM 2024: cartilha do participante. Brasília: INEP, 2024.")
    md.append("- GARCIA, Othon Moacyr. Comunicação em prosa moderna: aprenda a escrever, aprendendo a pensar. 27. ed. Rio de Janeiro: FGV, 2010.")
    md.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e escrever: estratégias de produção textual. 2. ed. São Paulo: Contexto, 2011.")
    md.append("- MARCUSCHI, Luiz Antônio. Produção textual, análise de gêneros e compreensão. São Paulo: Parábola Editorial, 2008.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist e termos proibidos antes de salvar
    blacklist = [
        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oô]nic\w*\b',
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
        r'\bmitig\w*\b'
    ]
    
    for padrao in blacklist:
        ocorrencias = re.findall(padrao, conteudo_md, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c27.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-27-redacao-enem-as-cinco-competencias/ebooks/em-lp-c27-obj1-matriz-avaliacao-inep-cinco-competencias-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador oficial falhou com exit code {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 27 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()
