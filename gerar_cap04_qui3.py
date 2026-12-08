# -*- coding: utf-8 -*-
import subprocess
import re
import difflib
from collections import Counter

def pre_validar(content):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    if "R$" in content:
        print("ERRO: Presença de 'R$' proibida encontrada!")
        return False
    
    tags = re.findall(r'<!--\s*id:\s*(q\d+)\s*\|\s*tipo:\s*multipla-escolha\s*\|\s*habilidade:\s*([^|]+)\|\s*dificuldade:\s*(basico|intermediario|dificil)\s*\|\s*objeto:\s*([^>]+)-->', content)
    if len(tags) != 60:
        print(f"ERRO: Quantidade de tags de telemetria inválida: {len(tags)}/60")
        return False
    
    blocos_dificeis = content.split("## Nível Difícil")[1].split("## Referências")[0]
    scaff_etapa1 = len(re.findall(r'-\s*\*\*Etapa 1:\*\*', blocos_dificeis))
    scaff_etapa2 = len(re.findall(r'-\s*\*\*Etapa 2:\*\*', blocos_dificeis))
    if scaff_etapa1 != 20 or scaff_etapa2 != 20:
        print(f"ERRO: Scaffolding incompleto nas difíceis: Etapa 1 ({scaff_etapa1}/20), Etapa 2 ({scaff_etapa2}/20)")
        return False

    blocos = re.split(r'### Questão \d+', content)
    q_texts = []
    for b in blocos[1:]:
        m = re.search(r'^(.*?)(?=\n\s*[A-E]\))', b, re.DOTALL)
        txt = m.group(1).strip() if m else b.split('\n\n')[0].strip()
        q_texts.append(txt)
    
    if len(q_texts) != 60:
        print(f"ERRO: Enunciados extraídos: {len(q_texts)}/60")
        return False

    max_sim = 0.0
    par_max = ("", "")
    for i in range(len(q_texts)):
        for j in range(i + 1, len(q_texts)):
            sim = difflib.SequenceMatcher(None, q_texts[i], q_texts[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (f"q{i+1:02d}", f"q{j+1:02d}")
    print(f"Similaridade máxima encontrada: {max_sim*100:.1f}% entre {par_max[0]} e {par_max[1]}")
    if max_sim > 0.60:
        print(f"ERRO: Similaridade entre questões excede 60% ({max_sim*100:.1f}%)!")
        return False

    prefixes = []
    for t in q_texts:
        words = re.findall(r'\b[a-zA-ZáéíóúâêîôûãõçÁÉÍÓÚÂÊÎÔÛÃÕÇ]+\b', t.lower())
        if len(words) >= 3:
            prefixes.append(" ".join(words[:3]))
    counts = Counter(prefixes)
    most_common = counts.most_common(1)[0]
    print(f"Prefixo mais comum: '{most_common[0]}' ({most_common[1]} ocorrências)")
    if most_common[1] > 6:
        print(f"ERRO: Prefixo repetido em excesso ({most_common[1]} vezes)!")
        return False

    print("Pré-validação APROVADA com sucesso!")
    return True

def montar_documento():
    cabecalho = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Ácidos Carboxílicos e seus Derivados: Ésteres, Sais, Anidridos e Cloretos de Acila"
ebook_fonte: "qui3-c04-obj1-acidos-carboxilicos.md, qui3-c04-obj2-esteres-sais-anidridos-cloretos.md"
habilidades: ["EM13CNT104", "EM13CNT302", "EM13CNT307"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Ácidos Carboxílicos e Derivados

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "Em Química Orgânica, a função ácido carboxílico define-se estruturalmente pela presença do grupo funcional carboxila, que é constituído formalmente pela união de:",
            [
                "Um grupo carbonila ($\text{C}=\text{O}$) diretamente ligado a um grupo hidroxila ($-\\text{OH}$).",
                "Um grupo éter e um grupo alcóxi no mesmo átomo de carbono.",
                "Duas hidroxilas alcoólicas ligadas a carbonos adjacentes.",
                "Uma carbonila terminal ligada a um átomo de hidrogênio e a um halogênio.",
                "Um átomo de oxigênio intercalado entre dois anéis aromáticos."
            ],
            "A",
            "O nome 'carboxila' resulta da fusão dos termos CARBonila ($\text{C}=\text{O}$) e hidrOXILA ($-\\text{OH}$) no mesmo átomo de carbono, originando o grupo $-\\text{COOH}$."
        ),
        # q02
        (
            "O vinagre comum utilizado na alimentação humana para temperar saladas é uma solução aquosa diluída (cerca de $4\\%$ a $6\\%$ em massa) cujo principal soluto orgânico responsável pelo aroma e sabor azedo característicos é o:",
            [
                "Ácido acético (ou ácido etanoico, $\\text{CH}_3-\\text{COOH}$).",
                "Ácido fórmico (ou ácido metanoico, $\\text{H}-\\text{COOH}$).",
                "Ácido butírico (ou ácido butanoico).",
                "Ácido oxálico (ou ácido etanodioico).",
                "Ácido benzoico concentrado."
            ],
            "A",
            "O vinagre resulta da fermentação acética do etanol do vinho ou da maçã por bactérias do gênero *Acetobacter*, produzindo ácido etanoico (ácido acético) dissolvido em água."
        ),
        # q03
        (
            "O ácido carboxílico de cadeia mais curta que existe é o ácido metanoico ($\text{H}-\text{COOH}$). Na natureza, essa substância líquida volátil e cáustica é injetada por formigas e abelhas como mecanismo de defesa, sendo historicamente denominada:",
            [
                "Ácido fórmico.",
                "Ácido propiônico.",
                "Ácido málico.",
                "Ácido lático.",
                "Ácido valérico."
            ],
            "A",
            "O ácido metanoico foi isolado originalmente no século XVII pela destilação de formigas vermelhas (*Formica rufa*), razão pela qual recebeu o nome usual de ácido fórmico."
        ),
        # q04
        (
            "De acordo com as regras sistemáticas oficiais da IUPAC, o ácido carboxílico alifático linear saturado formado por quatro átomos de carbono recebe o nome de:",
            [
                "Ácido butanoico.",
                "Ácido propanoico.",
                "Ácido pentanoico.",
                "Ácido butano.",
                "Ácido butenodioico."
            ],
            "A",
            "Para 4 carbonos saturados: prefixo 'but', infixo 'an' e sufixo 'oico', precedido do termo 'ácido': ácido butanoico (também conhecido usualmente como ácido butírico, presente na manteiga rançosa)."
        ),
        # q05
        (
            "A reação química fundamental entre um ácido carboxílico e um álcool em presença de catalisador ácido inorgânico (como o $\text{H}_2\text{SO}_4$) sob aquecimento é a clássica reação de Esterificação de Fischer, cujos produtos formados são:",
            [
                "Éster e água.",
                "Éter e gás hidrogênio.",
                "Cetona e gás carbônico.",
                "Sal orgânico e monóxido de carbono.",
                "Aldeído e hidróxido de sódio."
            ],
            "A",
            "Na esterificação de Fischer: $\\text{R}-\\text{COOH} + \\text{R}'-\\text{OH} \\xrightleftharpoons{\\text{H}^+} \\text{R}-\\text{COO}-\\text{R}' + \\text{H}_2\\text{O}$, gerando um éster e uma molécula de água em equilíbrio químico."
        ),
        # q06
        (
            "Os ésteres orgânicos de baixa e média massa molar são amplamente reconhecidos na indústria de alimentos, refrigerantes, doces e perfumaria por apresentarem aromas agradáveis e atuarem como:",
            [
                "Flavorizantes e essências artificiais de frutas.",
                "Antidetonantes de alta octanagem para combustíveis de aviação.",
                "Corantes vermelhos minerais em suspensão aquosa.",
                "Desinfetantes hospitalares para controle de esporos.",
                "Metais condutores para baterias de íon-lítio."
            ],
            "A",
            "Muitos ésteres são voláteis e exibem fragrâncias frutadas intensas (ex: butanoato de etila com aroma de abacaxi; acetato de isoamila com aroma de banana), servindo como flavorizantes alimentícios."
        ),
        # q07
        (
            "A hidrólise alcalina de um éster derivado de ácido graxo promovida pelo aquecimento com hidróxido de sódio ($\text{NaOH}$) ou de potássio ($\text{KOH}$) é um processo milenarmente conhecido como:",
            [
                "Saponificação (fabricação de sabão).",
                "Craqueamento catalítico térmico.",
                "Fermentação láctica homofermentativa.",
                "Destilação destrutiva a seco.",
                "Desidratação intramolecular com formação de alceno."
            ],
            "A",
            "A saponificação converte ésteres de triglicerídeos em sais de ácidos graxos (sabões) e glicerol por meio da reação irreversível com base forte."
        ),
        # q08
        (
            "Os sais de ácidos carboxílicos, como o benzoato de sódio ($\text{C}_6\text{H}_5\text{COONa}$) e o propanoato de cálcio ($(\text{CH}_3\text{CH}_2\text{COO})_2\text{Ca}$), são muito utilizados na indústria de alimentos industrializados como:",
            [
                "Conservantes e inibidores do crescimento de fungos e bactérias.",
                "Adoçantes hipercalóricos substitutos do açúcar mascavo.",
                "Agentes efervescentes para elevação rápida do pH gástrico.",
                "Solventes apolares para extração de ceras vegetais.",
                "Espessantes sintéticos insolúveis em água gelada."
            ],
            "A",
            "Sais de ácidos carboxílicos mantêm-se em equilíbrio com pequenas frações de ácido livre que atravessam as paredes celulares de bolores e leveduras, inibindo o metabolismo de microrganismos em pães, sucos e refrigerantes."
        ),
        # q09
        (
            "A reação de neutralização de um ácido carboxílico por uma base inorgânica forte, como a reação entre o ácido acético e o hidróxido de sódio ($\text{CH}_3\text{COOH} + \text{NaOH}$), produz:",
            [
                "Acetato de sódio (sal orgânico) e água.",
                "Éter dietílico e gás hidrogênio.",
                "Etanol e carbonato de sódio.",
                "Metano e bicarbonato de potássio.",
                "Acetaldeído e cloreto de sódio."
            ],
            "A",
            "Sendo uma reação clássica de neutralização ácido-base: $\\text{CH}_3\\text{COOH} + \\text{NaOH} \\to \\text{CH}_3\\text{COONa} + \\text{H}_2\\text{O}$, forma-se o sal etanoato de sódio (acetato de sódio) e água."
        ),
        # q10
        (
            "A classe dos anidridos orgânicos decorre formalmente da condensação de duas carboxilas com eliminação de uma molécula de água. Sua configuração de conectividade fundamental exibe dois grupamentos acila unidos diretamente por:",
            [
                "Um único átomo de oxigênio bivalente em ponte ($\text{R}-\text{CO}-\text{O}-\text{CO}-\text{R}'$).",
                "Uma ligação dupla carbono-carbono conjugada.",
                "Um átomo de enxofre em ponte de dissulfeto.",
                "Uma ligação iônica com um metal alcalino.",
                "Um grupo hidroxila em ponte de hidrogênio simétrica."
            ],
            "A",
            "Os anidridos carboxílicos resultam formalmente da desidratação (perda de água) entre duas carboxilas, unindo dois grupos carbonila por meio de um único oxigênio bivalente central ($\text{R}-\text{CO}-\text{O}-\text{CO}-\text{R}'$)."
        ),
        # q11
        (
            "O anidrido acético ($(\\text{CH}_3\\text{CO})_2\\text{O}$) é um reagente orgânico de enorme volume industrial empregado fundamentalmente para a:",
            [
                "Acetilação do ácido salicílico para a síntese do ácido acetilsalicílico (AAS, aspirina).",
                "Hidratação do benzeno na produção de fenol anidro.",
                "Oxidação do etanol a gás carbônico em meio básico.",
                "Produção de plástico polietileno por polimerização radicalar.",
                "Neutralização de resíduos de baterias chumbo-ácido."
            ],
            "A",
            "Na síntese da aspirina, o ácido salicílico reage com o anidrido acético: o grupo $-\\text{OH}$ fenólico é acetilado pelo anidrido, formando o ácido acetilsalicílico e ácido acético como subproduto."
        ),
        # q12
        (
            "Os haletos de acila (como os cloretos de ácido, de fórmula geral $\text{R}-\text{CO}-\text{Cl}$) são compostos altamente reativos que reagem violentamente com a água líquida em temperatura ambiente liberando:",
            [
                "O respectivo ácido carboxílico e vapores brancos corrosivos de cloreto de hidrogênio ($\text{HCl}$).",
                "Gás cloro elementar ($\text{Cl}_2$) e gás metano inflamável.",
                "Álcool secundário e hidróxido de cálcio aquoso.",
                "Clorofórmio e gás oxigênio em atmosfera úmida.",
                "Sal de cozinha sólido e gás nitrogênio inerte."
            ],
            "A",
            "A ligação $\text{C}-\text{Cl}$ no carbono carbonílico é extremamente polarizada e deficiente em elétrons. O ataque da água hidrolisa instantaneamente o cloreto de acila: $\\text{R}-\\text{COCl} + \\text{H}_2\\text{O} \\to \\text{R}-\\text{COOH} + \\text{HCl}(g)$."
        ),
        # q13
        (
            "Em relação à nomenclatura sistemática oficial da IUPAC para os ésteres, a estrutura $\\text{CH}_3-\\text{COO}-\\text{CH}_2-\\text{CH}_3$ recebe o nome de:",
            [
                "Etanoato de etila (ou acetato de etila).",
                "Metanoato de propila.",
                "Propanoato de metila.",
                "Butanoato de hidrogênio.",
                "Etóxietano esterificado."
            ],
            "A",
            "A porção derivada do ácido etanoico de dois carbonos recebe a terminação 'oato' (etanoato) e a porção derivada do álcool etílico de dois carbonos recebe a designação do radical alquila com 'ila' (de etila): etanoato de etila."
        ),
        # q14
        (
            "A causa físico-química de os ácidos carboxílicos de massas molares comparáveis apresentarem temperaturas de ebulição substancialmente superiores às dos álcoois e aldeídos reside no fato de suas moléculas:",
            [
                "Formarem dímeros estáveis unidos por duas pontes de hidrogênio intermoleculares fortes simultâneas em anel de oito membros.",
                "Apresentarem ligações iônicas puras entre os átomos de carbono e hidrogênio.",
                "Possuírem densidade infinita que impede a evaporação térmica.",
                "Serem compostos exclusivamente apolares com alta dispersão de London.",
                "Repelirem as moléculas de oxigênio do ar atmosférico."
            ],
            "A",
            "Duas moléculas de ácido carboxílico acoplam-se perfeitamente por meio de duas ligações de hidrogênio recíprocas (a carbonila de uma molécula atrai a hidroxila da outra), formando um dímero que exige grande quantidade de energia térmica para se separar."
        ),
        # q15
        (
            "O ácido benzoico ($\text{C}_6\text{H}_5-\text{COOH}$) é o ácido carboxílico aromático mais simples. Apresenta-se nas condições ambientes como:",
            [
                "Um sólido cristalino branco em forma de agulhas brilhantes, pouco solúvel em água fria e muito solúvel em água quente e solventes orgânicos.",
                "Um gás incolor altamente inflamável de odor adocicado.",
                "Um líquido oleoso amarelo-ouro insolúvel em qualquer solvente polar.",
                "Uma pasta viscosa explosiva sensível à luz solar direta.",
                "Um pó metálico cinzento condutor de eletricidade."
            ],
            "A",
            "O ácido benzoico é um sólido cristalino branco com ponto de fusão em torno de $122^\circ\text{C}$, cuja solubilidade aquosa cresce exponencialmente com o aquecimento."
        ),
        # q16
        (
            "Dentre as seguintes substâncias oxigenadas, assinale a que manifesta a maior acidez em solução aquosa (menor valor de pKa):",
            [
                "Ácido cloroacético ($\text{CH}_2\text{Cl}-\text{COOH}$).",
                "Ácido acético ($\text{CH}_3-\\text{COOH}$).",
                "Etanol ($\text{CH}_3-\\text{CH}_2\\text{OH}$).",
                "Fenol ($\text{C}_6\\text{H}_5\\text{OH}$).",
                "Éter dietílico ($(\\text{C}_2\\text{H}_5)_2\\text{O}$)."
            ],
            "A",
            "Os ácidos carboxílicos são ordens de magnitude mais ácidos que álcoois e fenóis. O átomo de cloro eletronegativo no ácido cloroacético exerce efeito indutivo retirador de elétrons ($-I$), estabilizando ainda mais o ânion carboxilato e elevando sua acidez ($pKa \\approx 2,86$ vs $pKa \\approx 4,76$ do ácido acético)."
        ),
        # q17
        (
            "Os ácidos graxos são ácidos carboxílicos de cadeias hidrocarbônicas longas (geralmente com 12 a 24 carbonos). Quando um ácido graxo apresenta uma ou mais ligações duplas entre carbonos ao longo de sua cauda carbônica, ele é classificado como:",
            [
                "Ácido graxo insaturado.",
                "Ácido graxo saturado.",
                "Ácido dicarboxílico aromático.",
                "Ácido carboxílico inorgânico.",
                "Gordura hidrogenada trans pura."
            ],
            "A",
            "A presença de insaturações (ligações duplas cis) na cadeia carbônica caracteriza os ácidos graxos insaturados (como ácido oleico e linoleico), conferindo conformação dobrada e ponto de fusão mais baixo (líquidos em temperatura ambiente, óleos vegetais)."
        ),
        # q18
        (
            "O composto ácido etanodioico (fórmula estrutural $\text{HOOC}-\text{COOH}$), o mais simples dos ácidos dicarboxílicos, é naturalmente encontrado no espinafre, no ruibarbo e na carambola, sendo usualmente conhecido como:",
            [
                "Ácido oxálico.",
                "Ácido málico.",
                "Ácido succínico.",
                "Ácido cítrico.",
                "Ácido tartárico."
            ],
            "A",
            "O ácido oxálico é o ácido etanodioico, capaz de quelar íons cálcio formando oxalato de cálcio insolúvel, principal constituinte da maioria dos cálculos renais em humanos."
        ),
        # q19
        (
            "O composto orgânico acíclico obtido pela substituição formal da hidroxila do ácido etanoico por um átomo de cloro ($\text{CH}_3-\text{CO}-\text{Cl}$) pertence aos haletos de acila, recebendo oficialmente a designação IUPAC de:",
            [
                "Cloreto de etanoíla (ou cloreto de acetila).",
                "Cloreto de metila.",
                "Clorofórmio anidro.",
                "Cloreto de etanoato.",
                "Ácido cloroetanoico."
            ],
            "A",
            "Para cloretos de acila, utiliza-se 'cloreto de' seguido do nome do radical acila com a terminação 'oíla': cloreto de etanoíla (ou usualmente cloreto de acetila)."
        ),
        # q20
        (
            "A reação de um ácido carboxílico com amônia ou com aminas primárias sob aquecimento com eliminação de uma molécula de água dá origem à importante função orgânica nitrogenada denominada:",
            [
                "Amida.",
                "Amina terciária.",
                "Nitrila alifática.",
                "Nitrocomposto aromático.",
                "Sal de diazônio."
            ],
            "A",
            "A condensação entre uma carboxila ($-\\text{COOH}$) e uma amina ($-\\text{NH}_2$) forma o grupo funcional amida ($-\\text{CO}-\\text{NH}-$), gerando a ligação peptídica essencial das proteínas."
        )
    ]

    questoes_intermediarias = [
        # q21
        (
            "Em relação ao equilíbrio de ionização aquosa dos ácidos carboxílicos, a extraordinária estabilidade do ânion carboxilato ($\text{R}-\text{COO}^-$) em comparação com o ânion alcóxido ($\text{R}-\text{O}^-$) de um álcool decorre fundamentalmente de:",
            [
                "A deslocalização por ressonância da carga negativa entre dois átomos de oxigênio equivalentes e altamente eletronegativos.",
                "A formação de uma ligação iônica com o próton hidratado.",
                "O efeito indutivo doador de elétrons do grupo alquila vizinho.",
                "A precipitação instantânea do ânion na forma de retículo insolúvel.",
                "A neutralização da carga negativa pela perda de um nêutron nuclear."
            ],
            "A",
            "No ânion carboxilato, as duas ligações carbono-oxigênio são rigorosamente idênticas em comprimento e energia, e a carga negativa de $-1$ é compartilhada equitativamente ($-0,5$ em cada oxigênio) por ressonância contínua, conferindo enorme estabilidade à base conjugada."
        ),
        # q22
        (
            "Ordene os seguintes ácidos carboxílicos em ordem crescente de força ácida (do menor Ka para o maior Ka): ácido acético ($\text{CH}_3\text{COOH}$), ácido cloroacético ($\text{CH}_2\text{ClCOOH}$), ácido dicloroacético ($\text{CHCl}_2\text{COOH}$) e ácido tricloroacético ($\text{CCl}_3\text{COOH}$):",
            [
                "Ácido acético < Ácido cloroacético < Ácido dicloroacético < Ácido tricloroacético.",
                "Ácido tricloroacético < Ácido dicloroacético < Ácido cloroacético < Ácido acético.",
                "Ácido acético < Ácido tricloroacético < Ácido cloroacético < Ácido dicloroacético.",
                "Ácido cloroacético < Ácido acético < Ácido dicloroacético < Ácido tricloroacético.",
                "Todos os quatro ácidos possuem exatamente o mesmo valor de Ka."
            ],
            "A",
            "O átomo de cloro eletronegativo exerce efeito indutivo retirador de elétrons ($-I$). Quanto maior a quantidade de cloros ligados ao carbono alfa, maior é a dispersão da carga negativa no ânion carboxilato correspondente e mais forte é o ácido (Ka varia de $1,8 \times 10^{-5}$ no acético até $0,2$ no tricloroacético)."
        ),
        # q23
        (
            "Considere os ácidos butanoicos clorados: ácido 2-clorobutanoico, ácido 3-clorobutanoico e ácido 4-clorobutanoico. A intensidade do efeito indutivo retirador de elétrons do halogênio sobre a acidez varia com a distância da seguinte maneira:",
            [
                "O ácido 2-clorobutanoico é o mais ácido, pois o cloro está no carbono vizinho mais próximo à carboxila, enfraquecendo o efeito com o afastamento.",
                "O ácido 4-clorobutanoico é o mais ácido, pois o cloro na extremidade potencializa a ressonância.",
                "O ácido 3-clorobutanoico é o mais ácido devido à simetria geométrica da cadeia.",
                "A distância do cloro não altera em nada o valor da constante de acidez.",
                "O ácido butanoico não clorado é mais ácido que qualquer derivado clorado."
            ],
            "A",
            "O efeito indutivo transmite-se pelas ligações $\sigma$ e decai drasticamente com a distância. No carbono alfa (posição 2), o cloro exerce sua atração máxima sobre o centro carboxilato, tornando o ácido 2-clorobutanoico o mais forte entre os isômeros de posição."
        ),
        # q24
        (
            "O butanoato de etila ($\text{CH}_3-\text{CH}_2-\text{CH}_2-\\text{COO}-\\text{CH}_2-\\text{CH}_3$) é o éster responsável pelo aroma característico do abacaxi. Para sintetizá-lo em laboratório via esterificação de Fischer, devem-se utilizar como reagentes de partida:",
            [
                "Ácido butanoico e etanol.",
                "Ácido etanoico e butan-1-ol.",
                "Ácido propanoico e propan-1-ol.",
                "Ácido metanoico e pentan-1-ol.",
                "Butanona e etoxietano."
            ],
            "A",
            "O éster butanoato de etila é formado pela porção acila proveniente do ácido butanoico (4 carbonos) e pela porção alquila proveniente do álcool etílico (etanol, 2 carbonos)."
        ),
        # q25
        (
            "Em uma reação de esterificação de Fischer entre ácido acético e metanol, utilizou-se oxigênio isotopicamente marcado ($^{18}\text{O}$) no álcool: $\\text{CH}_3\\text{COOH} + \\text{CH}_3^{18}\\text{OH} \\xrightleftharpoons{\\text{H}^+} \\text{Éster} + \\text{Água}$. Estudos isotópicos pioneiros comprovaram inequivocamente que o isótopo $^{18}\text{O}$:",
            [
                "Permanece integralmente na molécula do éster formado ($\text{CH}_3\text{CO}-^{18}\text{OCH}_3$), e a molécula de água eliminada contém o oxigênio comum da carboxila.",
                "Passa integralmente para a molécula de água formada como $\text{H}_2^{18}\text{O}$.",
                "Divide-se equitativamente entre o éster e a água em $50\\%$ para cada.",
                "É convertido em radiação beta sem se fixar em nenhuma substância.",
                "Desprende-se como oxigênio gasoso $^{18}\text{O}_2$ borbulhante."
            ],
            "A",
            "O mecanismo de esterificação nucleofílica acílica demonstra que o ataque do oxigênio do álcool ao carbono da carbonila preserva a ligação alquil-oxigênio ($\text{C}-\text{O}_{\text{álcool}}$). A água eliminada é formada pela hidroxila do ácido carboxílico e pelo próton do álcool."
        ),
        # q26
        (
            "Qual o nome oficial da IUPAC para o éster de fórmula estrutural condensada $\\text{HCOOCH}(\\text{CH}_3)_2$?",
            [
                "Metanoato de isopropila.",
                "Etanoato de etila.",
                "Propanoato de metila.",
                "Metanoato de propila normal.",
                "Formiato de terc-butila."
            ],
            "A",
            "A porção ácida possui 1 carbono ($\text{H}-\text{COO}-$, metanoato) e o radical alquila ligado ao oxigênio é o isopropil ($-\\text{CH}(\\text{CH}_3)_2$, isopropila): metanoato de isopropila."
        ),
        # q27
        (
            "O ácido acetilsalicílico (AAS, aspirina) possui fórmula estrutural formada por um anel benzênico ligado a um grupo carboxila ($-\\text{COOH}$) e a um grupo éster de acetato ($-\\text{O}-\\text{CO}-\\text{CH}_3$). As funções orgânicas oxigenadas presentes na molécula da aspirina são:",
            [
                "Ácido carboxílico e éster.",
                "Fenol e cetona.",
                "Álcool secundário e aldeído.",
                "Éter e anidrido acético.",
                "Sal orgânico e amida."
            ],
            "A",
            "A aspirina apresenta o grupo $-\\text{COOH}$ (ácido carboxílico) e o grupo $-\\text{O}-\\text{CO}-\\text{CH}_3$ (éster de ácido acético com o anel aromático)."
        ),
        # q28
        (
            "Ao se realizar a saponificação completa do palmitato de glicerila (tripalmitina, triglicerídeo de fórmula $(\\text{C}_{15}\\text{H}_{31}\\text{COO})_3\\text{C}_3\\text{H}_5$) com soda cáustica aquosa, os produtos formados são:",
            [
                "Três mols de palmitato de sódio (sabão) e um mol de glicerol (propano-1,2,3-triol).",
                "Três mols de ácido palmítico e três mols de etanol.",
                "Um mol de éter palmítico e gás metano.",
                "Três mols de metanol e acetato de sódio.",
                "Sabão de cálcio insolúvel e ácido sulfúrico."
            ],
            "A",
            "A hidrólise básica de 1 mol de triéster consome 3 mols de $\text{NaOH}$ quebrando as três ligações éster e produzindo 3 mols do sal sódico palmitato de sódio e 1 mol do poliálcool glicerina."
        ),
        # q29
        (
            "Considere a reação entre o ácido etanoico e o etanol que atinge o equilíbrio de esterificação a $25^\\circ\\text{C}$ com constante de equilíbrio $Kc = 4,0$: $\\text{CH}_3\\text{COOH} + \\text{C}_2\\text{H}_5\\text{OH} \\rightleftharpoons \\text{CH}_3\\text{COOC}_2\\text{H}_5 + \\text{H}_2\\text{O}$. Se partirmos inicialmente de 1 mol de ácido acético e 1 mol de etanol em um balão de $1,0\\,\\text{L}$, o número de mols de acetato de etila no equilíbrio será:",
            [
                "Aproximadamente $0,67\\,\\text{mol}$ de éster.",
                "Aproximadamente $0,50\\,\\text{mol}$ de éster.",
                "Aproximadamente $0,80\\,\\text{mol}$ de éster.",
                "Aproximadamente $0,33\\,\\text{mol}$ de éster.",
                "Exatamente $1,00\\,\\text{mol}$ de éster."
            ],
            "A",
            "No equilíbrio: $[\\text{ácido}] = 1-x$, $[\\text{álcool}] = 1-x$, $[\\text{éster}] = x$, $[\\text{água}] = x$. Expressão: $Kc = \\frac{x^2}{(1-x)^2} = 4,0$. Extraindo a raiz quadrada em ambos os lados: $\\frac{x}{1-x} = 2,0 \\implies x = 2 - 2x \\implies 3x = 2 \\implies x = 2/3 \\approx 0,67\\,\\text{mol}$ de éster."
        ),
        # q30
        (
            "A reatividade relativa dos derivados de ácidos carboxílicos frente a ataques de reagentes nucleofílicos segue rigorosamente uma escala decrescente governada pela capacidade do grupo abandonador. A ordem correta de reatividade decrescente é:",
            [
                "Cloreto de acila > Anidrido de ácido > Éster > Amida.",
                "Amida > Éster > Anidrido de ácido > Cloreto de acila.",
                "Éster > Cloreto de acila > Amida > Anidrido de ácido.",
                "Anidrido de ácido > Amida > Cloreto de acila > Éster.",
                "Todos os quatro derivados apresentam a mesma velocidade de hidrólise."
            ],
            "A",
            "O cloreto ($\text{Cl}^-$) é uma base fraca e excelente grupo abandonador (mais reativo), seguido pelo ânion carboxilato nos anidridos, pelo alcóxido nos ésteres e pelo ânion amideto nos derivados de amida (menos reativo devido à forte ressonância com o nitrogênio)."
        ),
        # q31
        (
            "O sabão comum atua como agente tensoativo e emulsionante de gorduras devido à sua estrutura molecular anfifílica (ou anfifática), que é constituída por:",
            [
                "Uma longa cauda carbônica apolar hidrofóbica e uma cabeça iônica polar hidrofílica ($-\\text{COO}^- \\text{Na}^+$).",
                "Dois anéis aromáticos apolares com um cátion central.",
                "Uma cadeia totalmente hidrofílica que dissolve em óleos pesados.",
                "Átomos de cloro terminais que destroem a água por eletrólise.",
                "Uma estrutura rígida sem nenhuma interação eletrostática."
            ],
            "A",
            "A cauda longa de hidrocarboneto apolar interage com as micelas de gordura por forças de London, enquanto a cabeça carboxilato com carga interage com a água por interações íon-dipolo, permitindo a formação de micelas e a remoção da sujeira na lavagem."
        ),
        # q32
        (
            "Quando sabões tradicionais de sódio são utilizados em regiões de 'água dura' (água com elevada concentração de cátions $\text{Ca}^{2+}$ e $\text{Mg}^{2+}$), observa-se que o sabão perde seu poder de espumar e forma uma crosta insolúvel cinzenta. Isso ocorre porque:",
            [
                "Os íons cálcio e magnésio reagem com os ânions de ácidos graxos precipitando sais insolúveis de cálcio e magnésio de ácidos graxos.",
                "A água dura decompõe a cadeia carbônica liberando gás metano.",
                "Os cátions cálcio oxidam o sabão a gás carbônico e fuligem.",
                "O sabão sofre condensação instantânea transformando-se em pedra-sabão.",
                "A soda cáustica é neutralizada transformando-se em salitre do Chile."
            ],
            "A",
            "A reação de precipitação: $2\\,\\text{R}-\\text{COO}^- + \\text{Ca}^{2+} \\to (\\text{R}-\\text{COO})_2\\text{Ca}\\downarrow$. Os carboxilatos de metais alcalinoterrosos são insolúveis em água, inativando o sabão até que todo o cálcio seja removido."
        ),
        # q33
        (
            "Detergentes sintéticos modernos à base de sulfonatos lineares de alquilbenzeno (LAS) superaram essa deficiência dos sabões tradicionais porque:",
            [
                "Seus sais de cálcio e magnésio continuam altamente solúveis em água, mantendo excelente poder espumante e detergente mesmo em água dura.",
                "Não possuem grupos iônicos polares em suas estruturas.",
                "São produzidos por via vegetal sem petróleo.",
                "Destroem os íons cálcio por fissão nuclear controlada.",
                "São totalmente insolúveis em água gelada."
            ],
            "A",
            "Diferentemente dos carboxilatos de cálcio que precipitam, os alquilbenzenossulfonatos de cálcio e magnésio são solúveis em água, permitindo que os detergentes lavem eficientemente em qualquer dureza de água."
        ),
        # q34
        (
            "O ácido lático (ácido 2-hidroxipropanoico, $\text{CH}_3-\text{CH(OH)}-\text{COOH}$), produzido pelo metabolismo anaeróbico nos músculos durante exercícios intensos e na fermentação do leite, possui as seguintes funções orgânicas:",
            [
                "Álcool secundário e ácido carboxílico.",
                "Álcool primário e cetona.",
                "Éter e ácido carboxílico.",
                "Fenol e aldeído.",
                "Éster e enol alifático."
            ],
            "A",
            "A molécula contém uma carboxila ($-\\text{COOH}$, ácido carboxílico) e uma hidroxila ligada ao carbono secundário 2 ($-\\text{OH}$, álcool secundário)."
        ),
        # q35
        (
            "Qual o produto formado na desidratação intramolecular com aquecimento do ácido butanodioico (ácido succínico, $\text{HOOC}-\text{CH}_2-\text{CH}_2-\text{COOH}$)?",
            [
                "Anidrido succínico (anidrido cíclico de cinco membros) e água.",
                "Butan-1-ol e gás carbônico.",
                "Éter dietílico cíclico.",
                "Acetona e ácido fórmico.",
                "Benzeno e oxigênio gasoso."
            ],
            "A",
            "Ácidos dicarboxílicos com 4 ou 5 átomos de carbono sofrem desidratação intramolecular ao serem aquecidos, eliminando água e formando anidridos cíclicos estáveis de 5 ou 6 membros (como o anidrido succínico)."
        ),
        # q36
        (
            "A reação de transesterificação é o processo industrial central na produção de biodiesel a partir de óleos vegetais (triglicerídeos). Nesse processo, o óleo vegetal reage com um monoálcool de cadeia curta (metanol ou etanol) em meio catalisado por base produzindo:",
            [
                "Ésteres metílicos (ou etílicos) de ácidos graxos (biodiesel) e glicerol.",
                "Hidrocarbonetos parafínicos e gás carbônico.",
                "Sabão insolúvel e ácido sulfúrico aquoso.",
                "Ácidos carboxílicos livres e água pura.",
                "Polietileno de alta densidade e metano."
            ],
            "A",
            "Na transesterificação: $1\\,\\text{triglicerídeo} + 3\\,\\text{ROH} \\xrightarrow{\\text{KOH}} 3\\,\\text{ésteres de biodiesel} + 1\\,\\text{glicerol}$. As longas cadeias éster são trocadas pelo álcool leve, reduzindo a viscosidade e viabilizando o uso direto em motores a diesel."
        ),
        # q37
        (
            "O anidrido ftálico ($\text{C}_8\text{H}_4\text{O}_3$) é obtido pela desidratação do ácido orto-ftálico (ácido benzeno-1,2-dicarboxílico). O anidrido ftálico reage com excesso de fenol em meio ácido aquecido produzindo o tradicional indicador ácido-base denominado:",
            [
                "Fenolftaleína.",
                "Azul de bromotimol.",
                "Alaranjado de metila.",
                "Tornassol azul.",
                "Vermelho de metila."
            ],
            "A",
            "A condensação de 1 mol de anidrido ftálico com 2 mols de fenol catalisada por ácido concentrado gera a fenolftaleína, indicador incolor em meio ácido/neutro e fúcsia/rosa em meio alcalino."
        ),
        # q38
        (
            "O ácido cítrico (ácido 2-hidroxipropano-1,2,3-tricarboxílico, $\text{C}_6\text{H}_8\text{O}_7$), presente em limões e laranjas, possui quantos grupos carboxila ionizáveis em sua molécula?",
            [
                "Três grupos carboxila (ácido tricarboxílico).",
                "Dois grupos carboxila.",
                "Quatro grupos carboxila.",
                "Um grupo carboxila terminal.",
                "Nenhum, tratando-se de um éster terpênico."
            ],
            "A",
            "O ácido cítrico contém três grupos carboxila ($-\\text{COOH}$) ligados a uma cadeia de três carbonos que também sustenta uma hidroxila terciária no carbono central, sendo um ácido tricarboxílico triprótico."
        ),
        # q39
        (
            "Considere o éster acetato de benzila ($\text{CH}_3-\\text{COO}-\\text{CH}_2-\\text{C}_6\\text{H}_5$), responsável pelo marcante aroma de jasmim em perfumaria. Qual é o álcool e qual é o ácido carboxílico que formam esse composto por esterificação?",
            [
                "Álcool benzílico e ácido acético.",
                "Fenol e ácido acético.",
                "Tolueno e ácido fórmico.",
                "Álcool etílico e ácido benzoico.",
                "Benzaldeído e metanol."
            ],
            "A",
            "O radical ligado ao oxigênio é o benzil ($\text{C}_6\text{H}_5-\text{CH}_2-$), proveniente do álcool benzílico. O radical acila é o acetil ($\text{CH}_3-\text{CO}-$), derivado do ácido acético."
        ),
        # q40
        (
            "Diferencie os compostos benzoato de metila ($\text{C}_6\text{H}_5-\\text{COO}-\\text{CH}_3$) e acetato de fenila ($\text{CH}_3-\\text{COO}-\\text{C}_6\\text{H}_5$). Em relação às suas estruturas:",
            [
                "No benzoato de metila, o anel benzênico pertence à porção do ácido carboxílico; no acetato de fenila, o anel benzênico pertence à porção fenólica do éster.",
                "Ambos são idênticos sendo apenas sinônimos comerciais.",
                "O benzoato de metila é um anidrido e o acetato de fenila é um cloreto de ácido.",
                "O acetato de fenila é um sal de sódio e o benzoato é um álcool.",
                "O benzoato de metila possui cadeia alicíclica e o acetato possui cadeia acíclica."
            ],
            "A",
            "São isômeros funcionais de éster: no benzoato de metila o grupo acila aromático ($\text{Ar}-\text{CO}-$) vem do ácido benzoico e o metil do metanol; no acetato de fenila o acila vem do ácido acético e o fenil provém do fenol."
        )
    ]

    questoes_dificeis = [
        # q41
        (
            "Em uma análise volumétrica de controle de qualidade, $10,0\\,\\text{mL}$ de um vinagre comercial foram diluídos para $100,0\\,\\text{mL}$ com água destilada em balão volumétrico. Uma alíquota de $20,0\\,\\text{mL}$ dessa solução diluída consumiu exatamente $16,0\\,\\text{mL}$ de uma solução padronizada de hidróxido de sódio ($\text{NaOH}$) $0,100\\,\\text{mol/L}$ até a viragem da fenolftaleína. Sabendo que a densidade do vinagre original é de $1,00\\,\\text{g/mL}$ e a massa molar do ácido acético é $60,0\\,\\text{g/mol}$, a porcentagem em massa $(\\%\\,\\text{m/m})$ de ácido acético no vinagre é:",
            [
                "$4,80\\%$ de ácido acético.",
                "$2,40\\%$ de ácido acético.",
                "$9,60\\%$ de ácido acético.",
                "$6,00\\%$ de ácido acético.",
                "$3,60\\%$ de ácido acético."
            ],
            "A",
            "- **Etapa 1:** Cálculo dos mols de $\\text{NaOH}$ na titulação da alíquota: $n_{\\text{NaOH}} = C \\times V = 0,100\\,\\text{mol/L} \\times 0,0160\\,\\text{L} = 1,60 \\times 10^{-3}\\,\\text{mol}$. Como a reação é $1:1$ ($\\text{CH}_3\\text{COOH} + \\text{NaOH} \\to \\text{CH}_3\\text{COONa} + \\text{H}_2\\text{O}$), há $1,60 \\times 10^{-3}\\,\\text{mol}$ de ácido acético em $20,0\\,\\text{mL}$ da solução diluída.\\n- **Etapa 2:** Proporção para a amostra original: Nos $100,0\\,\\text{mL}$ diluídos (fator de diluição $100 / 20 = 5$): $n_{\\text{total}} = 5 \\times 1,60 \\times 10^{-3} = 8,00 \\times 10^{-3}\\,\\text{mol}$ de ácido acético, provenientes dos $10,0\\,\\text{mL}$ originais de vinagre. Massa de ácido acético: $m = 8,00 \\times 10^{-3}\\,\\text{mol} \\times 60,0\\,\\text{g/mol} = 0,480\\,\\text{g}$. A massa de $10,0\\,\\text{mL}$ de vinagre é $10,0\\,\\text{g}$ ($d = 1,00\\,\\text{g/mL}$). Porcentagem em massa: $(0,480 / 10,0) \\times 100 = 4,80\\%$."
        ),
        # q42
        (
            "Um químico deseja sintetizar $88,0\\,\\text{g}$ de acetato de etila ($\text{CH}_3\text{COOC}_2\text{H}_5$, massa molar $88,0\\,\\text{g/mol}$) através da reação de esterificação equimolar de Fischer entre ácido acético ($\text{CH}_3\text{COOH}$, massa molar $60,0\\,\\text{g/mol}$) e etanol ($\text{C}_2\text{H}_5\text{OH}$, massa molar $46,0\\,\\text{g/mol}$). Sabendo que nessa temperatura a constante de equilíbrio é $Kc = 4,0$ e que a mistura reacional atinge o equilíbrio estequiométrico onde o rendimento máximo é de $66,7\\%$, qual a massa mínima de ácido acético puro que deve ser introduzida no reator para obter a massa desejada de éster?",
            [
                "90,0 gramas de ácido acético.",
                "60,0 gramas de ácido acético.",
                "120,0 gramas de ácido acético.",
                "75,0 gramas de ácido acético.",
                "88,0 gramas de ácido acético."
            ],
            "A",
            "- **Etapa 1:** Determinação dos mols necessários de éster: $88,0\\,\\text{g}$ de acetato de etila equivalem a $n_{\\text{éster}} = 88,0 / 88,0 = 1,00\\,\\text{mol}$.\\n- **Etapa 2:** Cálculo da quantidade inicial de ácido considerando o rendimento de equilíbrio: Como o rendimento de conversão em condições equimolares com $Kc = 4,0$ é de $2/3 \\approx 66,7\\%$, para produzir $1,00\\,\\text{mol}$ de éster são necessários inicialmente: $n_{\\text{inicial}} = 1,00 / (2/3) = 1,50\\,\\text{mol}$ de ácido acético. Massa requerida de ácido acético: $m = 1,50\\,\\text{mol} \\times 60,0\\,\\text{g/mol} = 90,0\\,\\text{g}$."
        ),
        # q43
        (
            "Em relação ao índice de saponificação de um óleo ou gordura (definido como a massa em miligramas de hidróxido de potássio, $\text{KOH}$, necessária para saponificar completamente $1,00\\,\\text{g}$ da amostra lipídica): se uma trioleína pura (triéster de ácido oleico e glicerol, fórmula molecular $\\text{C}_{57}\\text{H}_{104}\\text{O}_6$, massa molar $884\\,\\text{g/mol}$) for submetida à saponificação, qual o seu índice de saponificação teórico em $\\text{mg de KOH/g}$ (Dado: $\\text{KOH} = 56,1\\,\\text{g/mol}$)?",
            [
                "Aproximadamente $190\\,\\text{mg de KOH/g}$.",
                "Aproximadamente $63,5\\,\\text{mg de KOH/g}$.",
                "Aproximadamente $254\\,\\text{mg de KOH/g}$.",
                "Aproximadamente $120\\,\\text{mg de KOH/g}$.",
                "Aproximadamente $380\\,\\text{mg de KOH/g}$."
            ],
            "A",
            "- **Etapa 1:** Estequiometria da saponificação: Cada mol de triglicerídeo contém três ligações éster e consome exatamente 3 mols de $\\text{KOH}$. Logo, $1\\,\\text{mol}$ de trioleína ($884\\,\\text{g}$) consome $3 \\times 56,1\\,\\text{g} = 168,3\\,\\text{g}$ de $\\text{KOH}$ ($168.300\\,\\text{mg de KOH}$).\\n- **Etapa 2:** Cálculo do índice por grama de lipídio: Índice de Saponificação $= 168.300\\,\\text{mg} / 884\\,\\text{g} \\approx 190,4\\,\\text{mg de KOH/g}$."
        ),
        # q44
        (
            "O ácido maleico (ácido cis-butenodioico) e o ácido fumárico (ácido trans-butenodioico) são isômeros geométricos com comportamentos térmicos drasticamente discrepantes. Ao serem aquecidos a cerca de $140^\\circ\\text{C}-160^\\circ\\text{C}$, o ácido maleico desidrata-se com facilidade extrema formando o anidrido maleico cíclico, ao passo que o ácido fumárico não forma anidrido nessa faixa térmica. A explicação físico-química estérica para esse fenômeno é:",
            [
                "No isômero cis (ácido maleico), os dois grupos carboxila encontram-se no mesmo lado do plano da dupla ligação em proximidade espacial perfeita para eliminar água e fechar um anel cíclico estável de cinco membros; no isômero trans (ácido fumárico), as carboxilas estão em lados opostos a uma distância geométrica intransponível que impede a desidratação intramolecular.",
                "O ácido maleico possui hibridização $sp$ linear que favorece o ataque térmico.",
                "O ácido fumárico decompõe-se espontaneamente liberando gás nitrogênio.",
                "O isômero trans é insolúvel e não contém átomos de oxigênio ionizáveis.",
                "O ácido maleico não possui ligações covalentes pi em sua estrutura."
            ],
            "A",
            "- **Etapa 1:** Geometria molecular: No ácido maleico (conformação *cis*), a restrição de rotação da dupla ligação $\text{C}=\text{C}$ mantém os dois grupos $-\\text{COOH}$ vizinhos no mesmo semiespaço, permitindo que a hidroxila de uma carboxila ataque a carbonila da outra.\\n- **Etapa 2:** Fechamento de anel: A desidratação intramolecular do ácido maleico fecha o anel planar pentagonal estável do anidrido maleico a apenas $140^\circ\text{C}$. No ácido fumárico (*trans*), as carboxilas apontam para direções opostas ($180^\circ$ de defasagem), impossibilitando o fechamento intramolecular a menos que temperaturas altíssimas ($>250^\circ\text{C}$) forcem a isomerização geométrica *trans* $\\to$ *cis*."
        ),
        # q45
        (
            "Em uma reação de síntese da aspirina, $13,8\\,\\text{g}$ de ácido salicílico ($\text{C}_7\text{H}_6\text{O}_3$, massa molar $138\\,\\text{g/mol}$) foram tratados com $15,3\\,\\text{g}$ de anidrido acético ($\text{C}_4\text{H}_6\text{O}_3$, massa molar $102\\,\\text{g/mol}$) na presença de algumas gotas de $\text{H}_2\text{SO}_4$. Sabendo que o rendimento do isolamento do ácido acetilsalicílico cristalino puro ($\text{C}_9\text{H}_8\text{O}_4$, massa molar $180\\,\\text{g/mol}$) foi de $85,0\\%$, a massa de aspirina obtida foi de:",
            [
                "15,3 gramas de aspirina.",
                "18,0 gramas de aspirina.",
                "13,8 gramas de aspirina.",
                "20,0 gramas de aspirina.",
                "10,5 gramas de aspirina."
            ],
            "A",
            "- **Etapa 1:** Identificação do reagente limitante: Mols de ácido salicílico: $n = 13,8 / 138 = 0,100\\,\\text{mol}$. Mols de anidrido acético: $n = 15,3 / 102 = 0,150\\,\\text{mol}$. A reação é $1:1$, logo o ácido salicílico é o reagente limitante ($0,100\\,\\text{mol}$). Teoricamente, $0,100\\,\\text{mol}$ produziria $0,100\\,\\text{mol}$ de aspirina ($0,100 \\times 180 = 18,0\\,\\text{g}$).\\n- **Etapa 2:** Aplicação do rendimento: Massa real obtida com $85,0\\%$ de rendimento: $m = 18,0\\,\\text{g} \\times 0,850 = 15,3\\,\\text{g}$ de ácido acetilsalicílico."
        ),
        # q46
        (
            "O ácido dicloroacético ($\text{CHCl}_2\text{COOH}$, massa molar $129\\,\\text{g/mol}$) possui constante de acidez $Ka = 5,0 \times 10^{-2}$ em solução aquosa a $25^\\circ\\text{C}$. Em uma solução $0,050\\,\\text{mol/L}$ desse ácido, o grau de ionização ($\alpha$) e o pH aproximado da solução são (Dado: $\\log 2,5 \\approx 0,40$; $\\log 5 \\approx 0,70$):",
            [
                "Grau de ionização $\\alpha = 61,8\\%$ e pH $\\approx 1,51$.",
                "Grau de ionização $\\alpha = 10,0\\%$ e pH $\\approx 2,30$.",
                "Grau de ionização $\\alpha = 1,0\\%$ e pH $\\approx 3,00$.",
                "Grau de ionização $\\alpha = 95,0\\%$ e pH $\\approx 1,00$.",
                "Grau de ionização $\\alpha = 30,0\\%$ e pH $\\approx 1,82$."
            ],
            "A",
            "- **Etapa 1:** Como o ácido é moderadamente forte ($Ka$ alto), não se pode usar a aproximação simplificada de Ostwald ($1 - \\alpha \\approx 1$). Equilíbrio: $Ka = \\frac{C\\alpha^2}{1 - \\alpha} \\implies 0,050 = \\frac{0,050\\alpha^2}{1 - \\alpha} \\implies \\alpha^2 + \\alpha - 1 = 0$. Resolvendo por Bhaskara: $\\alpha = \\frac{-1 + \\sqrt{1 + 4}}{2} = \\frac{\\sqrt{5} - 1}{2} = \\frac{2,236 - 1}{2} = \\frac{1,236}{2} = 0,618$ (ou $61,8\\%$ de ionização).\\n- **Etapa 2:** Concentração hidrogeniônica e pH: $[\\text{H}^+] = C \\times \\alpha = 0,050 \\times 0,618 = 0,0309\\,\\text{mol/L} \\approx 3,1 \\times 10^{-2}\\,\\text{mol/L}$. Cálculo do pH: $\\text{pH} = -\\log(3,1 \\times 10^{-2}) = 2 - \\log 3,1 \\approx 2 - 0,49 = 1,51$."
        ),
        # q47
        (
            "Um poliéster biodegradável amplamente utilizado em suturas cirúrgicas absorvíveis, próteses e embalagens sustentáveis é o poli(ácido lático) (PLA). Ele é sintetizado a partir da policondensação do ácido lático ($\text{CH}_3-\\text{CH(OH)}-\\text{COOH}$) ou pela polimerização por abertura de anel do lactídeo. A formação da ligação éster na cadeia polimérica do PLA ocorre pela reação entre:",
            [
                "O grupo hidroxila alcoólica de uma molécula de ácido lático e o grupo carboxila da molécula vizinha, com eliminação de água.",
                "Dois grupos carboxila com eliminação de gás hidrogênio.",
                "Duas hidroxilas por desidratação formando ligações éter insolúveis.",
                "Carbonos insaturados com ligações duplas por adição radicalar.",
                "Um anel aromático e um haleto de acila em catálise enzimática."
            ],
            "A",
            "- **Etapa 1:** Natureza bifuncional do monômero: O ácido lático é um hidroxiácido que apresenta na mesma molécula tanto uma função hidroxila alcoólica ($-\\text{OH}$) quanto uma função carboxila ($-\\text{COOH}$).\\n- **Etapa 2:** Policondensação: A reação sucessiva da carboxila de uma unidade com a hidroxila da unidade seguinte forma repetidas ligações éster ($-\\text{COO}-$), gerando macromoléculas lineares de poliéster alifático que podem ser hidrolisadas no corpo humano em ácido lático natural atóxico."
        ),
        # q48
        (
            "O cloreto de benzoíla ($\text{C}_6\text{H}_5\\text{COCl}$) reage quantitativamente com excesso de amônia aquosa concentrada ($\text{NH}_3$). Os produtos obtidos nessa transformação e o tipo de mecanismo orgânico envolvido são:",
            [
                "Benzamida ($\text{C}_6\text{H}_5\\text{CONH}_2$) e cloreto de amônio ($\text{NH}_4\text{Cl}$), via mecanismo de adição nucleofílica seguida de eliminação (substituição nucleofílica acílica).",
                "Benzoato de amônio e gás hidrogênio por oxidação.",
                "Ácido benzoico e gás cloro por redução.",
                "Benzonitrila e gás clorídrico livre.",
                "Tolueno e cloramina volátil."
            ],
            "A",
            "- **Etapa 1:** Adição-eliminação acílica: O nucleófilo amônia ($\text{NH}_3$) ataca o carbono da carbonila fortemente deficiente em elétrons do cloreto de benzoíla, gerando um intermediário tetraédrico. O colapso do par de elétrons do oxigênio expulsa o íon cloreto ($\text{Cl}^-$) como grupo abandonador, formando a benzamida protonada.\\n- **Etapa 2:** Desprotonação: Uma segunda molécula de amônia atua como base capturando o próton excedente: $\\text{C}_6\\text{H}_5\\text{COCl} + 2\\,\\text{NH}_3 \\to \\text{C}_6\\text{H}_5\\text{CONH}_2 + \\text{NH}_4^+\\text{Cl}^-$, gerando a amida primária estável e cloreto de amônio."
        ),
        # q49
        (
            "O benzoato de etila ($\text{C}_6\text{H}_5\\text{COOCH}_2\\text{CH}_3$, massa molar $150\\,\\text{g/mol}$) foi submetido à hidrólise alcalina completa com excesso de hidróxido de sódio ($\text{NaOH}$). Após a reação, a mistura foi totalmente acidificada com ácido clorídrico concentrado ($\text{HCl}$), provocando a precipitação de um sólido cristalino branco de ácido benzoico ($\text{C}_7\\text{H}_6\\text{O}_2$, massa molar $122\\,\\text{g/mol}$). Partindo de $30,0\\,\\text{g}$ de benzoato de etila com $90,0\\%$ de pureza e rendimento global de $80,0\\%$, a massa de ácido benzoico precipitada é:",
            [
                "17,6 gramas de ácido benzoico.",
                "22,0 gramas de ácido benzoico.",
                "12,2 gramas de ácido benzoico.",
                "24,4 gramas de ácido benzoico.",
                "19,5 gramas de ácido benzoico."
            ],
            "A",
            "- **Etapa 1:** Cálculo da quantidade pura de éster e mols: Massa pura de benzoato de etila $= 30,0\\,\\text{g} \\times 0,90 = 27,0\\,\\text{g}$. Mols de éster $= 27,0 / 150 = 0,180\\,\\text{mol}$. Pela estequiometria $1:1$, $0,180\\,\\text{mol}$ de éster produz teoricamente $0,180\\,\\text{mol}$ de ácido benzoico.\\n- **Etapa 2:** Aplicação do rendimento: Mols reais de ácido benzoico obtidos $= 0,180 \\times 0,80 = 0,144\\,\\text{mol}$. Massa de ácido benzoico: $m = 0,144\\,\\text{mol} \\times 122\\,\\text{g/mol} \\approx 17,57\\,\\text{g} \\approx 17,6\\,\\text{g}$."
        ),
        # q50
        (
            "Em relação à acidez comparativa do ácido benzoico ($\text{C}_6\text{H}_5\text{COOH}$, $pKa = 4,19$) e do ácido para-nitrobenzoico ($p-\\text{NO}_2-\\text{C}_6\\text{H}_4-\\text{COOH}$, $pKa = 3,44$), a presença do grupo nitro na posição para eleva substancialmente a acidez porque:",
            [
                "O grupo nitro exerce forte efeito indutivo retirador de elétrons ($-I$) e efeito mesomérico retirador ($-M$) por conjugação direta com a carboxila, estabilizando a carga negativa do ânion benzoato gerado na desprotonação.",
                "O grupo nitro doa elétrons ao anel aumentando a repulsão com a água.",
                "O anel aromático perde todos os seus elétrons pi estabilizando os prótons livres.",
                "O grupo nitro atrai cátions hidrogênio neutralizando a constante de basicidade.",
                "Ocorre a destruição imediata da carboxila com formação de nitrato de fenila."
            ],
            "A",
            "- **Etapa 1:** Atuação eletrônica do substituinte: O grupo nitro ($-\\text{NO}_2$) possui um nitrogênio quaternário formalmente positivo unido a dois oxigênios eletronegativos, atuando como um potentíssimo retirador de densidade eletrônica.\\n- **Etapa 2:** Deslocalização da carga conjugada: Na posição para, os orbitais $\pi$ do grupo nitro encontram-se em conjugação direta com a carboxila, dispersando a densidade de carga negativa do ânion carboxilato por toda a extensão do anel e sobre os oxigênios do grupo nitro, facilitando a ionização e diminuindo o pKa."
        ),
        # q51
        (
            "A reação de hidrólise ácida de um mol de anidrido acético ($(\\text{CH}_3\\text{CO})_2\\text{O}$, massa molar $102\\,\\text{g/mol}$) consome exatamente um mol de água e produz como substância final:",
            [
                "Dois mols de ácido acético ($\text{CH}_3\text{COOH}$, massa molar $60\\,\\text{g/mol}$).",
                "Um mol de ácido acético e um mol de etanol.",
                "Um mol de acetona e um mol de dióxido de carbono.",
                "Um mol de acetato de etila e água.",
                "Dois mols de metano gasoso e monóxido de carbono."
            ],
            "A",
            "- **Etapa 1:** Mecanismo da hidrólise de anidrido simétrico: A adição nucleofílica de uma molécula de água ao anidrido acético cliva a ponte de oxigênio central: $(\\text{CH}_3\\text{CO})_2\\text{O} + \\text{H}_2\\text{O} \\to 2\\,\\text{CH}_3\\text{COOH}$.\\n- **Etapa 2:** Balanço de massa estequiométrico: $102\\,\\text{g}$ de anidrido acético reagem com $18\\,\\text{g}$ de água produzindo exatamente $2 \\times 60 = 120\\,\\text{g}$ de ácido acético puro."
        ),
        # q52
        (
            "O ácido salicílico (ácido 2-hidroxibenzoico) é um composto bifuncional. Quando tratado com metanol ($\text{CH}_3\text{OH}$) em meio ácido catalítico, forma-se o salicilato de metila (óleo de gualtéria, anti-inflamatório tópico de odor canforado característico). Nessa reação, o grupo que sofre esterificação e a fórmula estrutural do produto são:",
            [
                "O grupo carboxila do ácido salicílico é esterificado pelo metanol, formando o éster $2-\\text{OH}-\\text{C}_6\\text{H}_4-\\text{COOCH}_3$.",
                "O grupo hidroxila fenólica é esterificado formando um éter aromático.",
                "Ambos os grupos sofrem esterificação simultânea gerando um diéster dimetílico.",
                "O anel aromático perde sua insaturação sofrendo hidrogenação metílica.",
                "A molécula fragmenta-se em dióxido de carbono e tolueno."
            ],
            "A",
            "- **Etapa 1:** Reatividade comparada: O metanol atua como nucleófilo atacando a carboxila do ácido salicílico via esterificação de Fischer: $\\text{Ar}-\\text{COOH} + \\text{CH}_3\\text{OH} \\xrightleftharpoons{\\text{H}^+} \\text{Ar}-\\text{COOCH}_3 + \\text{H}_2\\text{O}$.\\n- **Etapa 2:** Preservação da hidroxila fenólica: A hidroxila fenólica não sofre reação com álcoois sob catálise ácida branda, permanecendo intacta. Forma-se o salicilato de metila, famoso pelo odor de *Gelol*."
        ),
        # q53
        (
            "Uma solução aquosa de ácido benzoico ($pKa = 4,20$) foi preparada em laboratório com concentração analítica de $0,010\\,\\text{mol/L}$. A porcentagem de ionização ($\alpha$) do ácido benzoico nessa solução aquosa diluída é (Dado: $10^{-4,20} \approx 6,3 \times 10^{-5}$):",
            [
                "Aproximadamente $7,9\\%$ de ionização.",
                "Aproximadamente $1,5\\%$ de ionização.",
                "Aproximadamente $25,0\\%$ de ionização.",
                "Aproximadamente $0,63\\%$ de ionização.",
                "Aproximadamente $50,0\\%$ de ionização."
            ],
            "A",
            "- **Etapa 1:** Expressão de Ostwald para eletrólitos fracos ($\alpha < 10\\%$): $Ka \\approx C \\cdot \\alpha^2 \\implies \\alpha = \\sqrt{\\frac{Ka}{C}}$.\\n- **Etapa 2:** Cálculo numérico: $\\alpha = \\sqrt{\\frac{6,3 \\times 10^{-5}}{1,0 \\times 10^{-2}}} = \\sqrt{6,3 \\times 10^{-3}} = \\sqrt{63 \\times 10^{-4}} \\approx 7,94 \\times 10^{-2} = 7,94\\%$ (ou seja, cerca de $7,9\\%$ de ionização)."
        ),
        # q54
        (
            "Em relação aos ácidos graxos ômega-3 (como o ácido eicosapentaenoico, EPA, $\text{C}_{20}\text{H}_{30}\text{O}_2$, que contém 5 duplas ligações cis), a denominação 'ômega-3' ($\omega-3$) deve-se estritamente ao fato de:",
            [
                "A primeira ligação dupla carbono-carbono estar situada no terceiro átomo de carbono a contar da extremidade metila terminal oposta à carboxila.",
                "A molécula possuir três grupos carboxila em sua cadeia principal.",
                "Haver exatamente três carbonos saturados entre as ligações duplas.",
                "A solubilidade em água ser três vezes maior que a dos alcanos.",
                "O composto absorver luz na frequência de 300 nanômetros."
            ],
            "A",
            "- **Etapa 1:** Nomenclatura ômega ($\omega$): O carbono da carboxila é designado como carbono 1 ($\alpha$), enquanto o carbono da extremidade metil oposta da cadeia hidrocarbônica é denominado carbono ômega ($\omega$), a última letra do alfabeto grego.\\n- **Etapa 2:** Posição da primeira insaturação: Contando a partir do carbono $\omega$, a primeira insaturação ($\text{C}=\text{C}$) surge exatamente no carbono 3, caracterizando universalmente os ácidos graxos essenciais da família ômega-3."
        ),
        # q55
        (
            "Ao se aquecer o ácido oxálico puro ($\text{HOOC}-\text{COOH}$) em presença de ácido sulfúrico concentrado como agente desidratante vigoroso, ocorre uma reação de decomposição endotérmica com liberação de água e de dois gases fundamentais na proporção molar de $1:1$. Esses gases são:",
            [
                "Dióxido de carbono ($\text{CO}_2$) e monóxido de carbono ($\text{CO}$).",
                "Gás hidrogênio ($\text{H}_2$) e gás oxigênio ($\text{O}_2$).",
                "Metano ($\text{CH}_4$) e monóxido de carbono.",
                "Gás cloro ($\text{Cl}_2$) e fosgênio.",
                "Ozônio ($\text{O}_3$) e eteno."
            ],
            "A",
            "- **Etapa 1:** Desidratação ácida do ácido dicarboxílico: O ácido sulfúrico concentrado atua como avassalador agente higroscópico, extraindo uma molécula de água do ácido etanodioico.\\n- **Etapa 2:** Decomposição gasosa estequiométrica: $\\text{H}_2\\text{C}_2\\text{O}_4 \\xrightarrow{\\text{H}_2\\text{SO}_4, \\Delta} \\text{H}_2\\text{O} + \\text{CO}_2(g) + \\text{CO}(g)$. Forma-se uma mistura equimolar de dióxido de carbono e monóxido de carbono tóxico inflamável."
        ),
        # q56
        (
            "A reação de Hell-Volhard-Zelinsky (HVZ) promove a halogenação seletiva na posição alfa de ácidos carboxílicos através do tratamento com bromo ($\text{Br}_2$) na presença de fósforo vermelho ($\text{P}_{\text{verm}}$) como catalisador. Ao submeter o ácido propanoico ($\text{CH}_3\text{CH}_2\text{COOH}$) à reação de HVZ, o produto orgânico isolado após hidrólise é o:",
            [
                "Ácido 2-bromopropanoico ($\text{CH}_3-\\text{CHBr}-\\text{COOH}$).",
                "Ácido 3-bromopropanoico.",
                "Brometo de propanoíla puro.",
                "Bromoetano e dióxido de carbono.",
                "Ácido 2,2-dibromopropanoico exclusivamente."
            ],
            "A",
            "- **Etapa 1:** Formação do intermediário: O fósforo vermelho reage com bromo gerando $\text{PBr}_3$, que converte o ácido no brometo de acila correspondente ($\text{CH}_3\text{CH}_2\text{COBr}$). Este enoliza com facilidade formando o enol do brometo de acila.\\n- **Etapa 2:** Bromação e hidrólise: O enol ataca o $\text{Br}_2$, inserindo seletivamente o átomo de bromo no carbono alfa adjacente à carbonila. A hidrólise subsequente regenera a função carboxila, fornecendo o ácido $\alpha$-bromocarboxílico (ácido 2-bromopropanoico)."
        ),
        # q57
        (
            "Em relação ao composto orgânico acetilcolina, neurotransmissor fundamental das junções neuromusculares humanas, sua estrutura molecular contém uma cabeça de amônio quaternário ligada a uma função éster de acetato: $[(\\text{CH}_3)_3\\text{N}^+-\\text{CH}_2-\\text{CH}_2-\\text{O}-\\text{CO}-\\text{CH}_3]\\text{Cl}^-$. A enzima acetilcolinesterase hidrolisa a acetilcolina na fenda sináptica em frações de milissegundos, gerando como produtos:",
            [
                "Colina (aminoálcool quaternário) e íons acetato (ácido acético).",
                "Gás mostarda e ácido fórmico.",
                "Metanol e propilamina.",
                "Ureia e acetona líquida.",
                "Ácido cítrico e etanol."
            ],
            "A",
            "- **Etapa 1:** Hidrólise da ligação éster: A enzima quebra especificamente a ligação éster carboxílica da acetilcolina mediante catálise pela tríade serina-histidina-glutamato.\\n- **Etapa 2:** Produtos da clivagem: A quebra libera o álcool precursor protonado colina ($[(\text{CH}_3)_3\text{N}^+-\text{CH}_2\text{CH}_2\text{OH}]$) e o ácido acético desprotonado ($\text{CH}_3\text{COO}^-$), cessando a transmissão do impulso nervoso e permitindo o relaxamento muscular."
        ),
        # q58
        (
            "Um éster $E$ de massa molar $116,0\\,\\text{g/mol}$ foi submetido à hidrólise ácida completa gerando um ácido carboxílico $A$ e um álcool $B$. A oxidação branda de todo o álcool $B$ obtido regenerou exatamente o mesmo ácido carboxílico $A$. O nome sistemático do éster $E$ é:",
            [
                "Propanoato de propila.",
                "Etanoato de butila.",
                "Butanoato de etila.",
                "Metanoato de pentila.",
                "Acetato de isopropila."
            ],
            "A",
            "- **Etapa 1:** Dedução estrutural: Como a oxidação branda do álcool primário $B$ regenera o próprio ácido $A$, ambos devem possuir rigorosamente a mesma quantidade de carbonos ($n_A = n_B$). Para um éster saturado de fórmula geral $\\text{C}_n\\text{H}_{2n}\\text{O}_2$: $14n + 32 = 116 \\implies 14n = 84 \\implies n = 6$ átomos de carbono no éster.\\n- **Etapa 2:** Distribuição equitativa de carbonos: Com 6 carbonos distribuídos igualmente ($6 / 2 = 3$), o ácido carboxílico $A$ é o ácido propanoico ($\text{C}_3\text{H}_6\text{O}_2$) e o álcool $B$ é o propan-1-ol ($\text{C}_3\text{H}_8\text{O}$). O éster original simétrico é o propanoato de propila ($\text{CH}_3\text{CH}_2\text{COOCH}_2\text{CH}_2\text{CH}_3$)."
        ),
        # q59
        (
            "O ácido ascórbico (Vitamina C) é formalmente uma lactona (éster cíclico intramolecular) insaturada derivada de um ácido aldônico. Ao sofrer hidrólise em meio alcalino, a abertura do anel lactônico ocorre pela clivagem da ligação:",
            [
                "Carbono carbonílico-oxigênio ($\text{C}-\text{O}$) do grupo éster cíclico, regenerando a carboxila e a hidroxila.",
                "Dupla ligação carbono-carbono ($\text{C}=\text{C}$).",
                "Ligação simples carbono-hidrogênio periférica.",
                "Ligação iônica com o íon ascorbato.",
                "Ponte de hidrogênio interatômica."
            ],
            "A",
            "- **Etapa 1:** Definição de lactona: Uma lactona é um éster cíclico gerado pela desidratação intramolecular entre uma hidroxila e uma carboxila da mesma molécula.\\n- **Etapa 2:** Mecanismo de abertura de anel: O ataque nucleofílico do íon hidróxido ($\text{OH}^-$) ao carbono da carbonila lactônica provoca o rompimento da ligação éster $\text{C}-\text{O}$, abrindo o anel e formando o ânion carboxilato com hidroxila livre em cadeia aberta."
        ),
        # q60
        (
            "Considere o poliéster aromático tereftalato de polietileno (PET), amplamente utilizado na fabricação de garrafas de bebidas e fibras sintéticas de poliéster. O PET é produzido industrialmente pela policondensação do ácido tereftálico (ácido benzeno-1,4-dicarboxílico) com o etilenoglicol (etano-1,2-diol). A unidade de repetição fundamental do polímero PET possui fórmula mínima e massa molar unitária aproximada de:",
            [
                "$-[-\\text{CO}-\\text{C}_6\\text{H}_4-\\text{COO}-\\text{CH}_2-\\text{CH}_2-\\text{O}-]-_n$ e massa molar de $192\\,\\text{g/mol}$ por mero.",
                "$-[-\\text{CH}_2-\\text{CH}_2-]-_n$ e massa molar de $28\\,\\text{g/mol}$.",
                "$-[-\\text{C}_6\\text{H}_4-\\text{O}-]-_n$ e massa molar de $92\\,\\text{g/mol}$.",
                "$-[-\\text{CO}-\\text{CH}_2-\\text{O}-]-_n$ e massa molar de $72\\,\\text{g/mol}$.",
                "$-[-\\text{C}_8\\text{H}_8-]-_n$ e massa molar de $104\\,\\text{g/mol}$."
            ],
            "A",
            "- **Etapa 1:** Reação de policondensação: $n\\,\\text{HOOC}-\\text{C}_6\\text{H}_4-\\text{COOH} + n\\,\\text{HO}-\\text{CH}_2\\text{CH}_2-\\text{OH} \\to -[-\\text{CO}-\\text{C}_6\\text{H}_4-\\text{COO}-\\text{CH}_2\\text{CH}_2-\\text{O}-]-_n + (2n-1)\\,\\text{H}_2\\text{O}$. A cada ligação éster formada, elimina-se uma molécula de água.\\n- **Etapa 2:** Fórmula do mero e massa molar: A unidade monomérica repetitiva (mero) é $\\text{C}_{10}\\text{H}_8\\text{O}_4$. Massa molar do mero: $10 \\times 12 + 8 \\times 1 + 4 \\times 16 = 120 + 8 + 64 = 192\\,\\text{g/mol}$."
        )
    ]

    corpo = cabecalho
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_basicas, 1):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT104 | dificuldade: basico | objeto: Acidos Carboxilicos e Derivados Esteres Sais Anidridos e Cloretos de Acila -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Intermediário\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_intermediarias, 21):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: intermediario | objeto: Acidos Carboxilicos e Derivados Esteres Sais Anidridos e Cloretos de Acila -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Difícil\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_dificeis, 41):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT307 | dificuldade: dificil | objeto: Acidos Carboxilicos e Derivados Esteres Sais Anidridos e Cloretos de Acila -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += """## Referências

1. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC/SEB, 2018.
2. FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
3. SOLOMONS, T. W. Graham; FRYHLE, Craig B. **Química Orgânica**. 10. ed. Rio de Janeiro: LTC, 2012. v. 1.
4. BRUICE, Paula Yurkanis. **Química Orgânica**. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1.
5. ATKINS, Peter; JONES, Loretta. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 5. ed. Porto Alegre: Bookman, 2012.
"""
    return corpo

def main():
    content = montar_documento()
    if not pre_validar(content):
        print("Pré-validação falhou! Corrija os erros antes de prosseguir.")
        exit(1)
    
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(content)
    
    target = "content/medio/3-serie/quimica/cap-04-acidos-carboxilicos-derivados/ebooks/acidos-carboxilicos-derivados-exercicios.md"
    cmd = f'python validador_educamob.py temp_draft.md "{target}"'
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
    
    if res.returncode == 0:
        print(f"Capítulo 04 (3ª Série) homologado com sucesso em: {target}")
    else:
        print(f"ERRO ao validar e homologar Capítulo 04! Código de retorno: {res.returncode}")
        exit(res.returncode)

if __name__ == "__main__":
    main()
