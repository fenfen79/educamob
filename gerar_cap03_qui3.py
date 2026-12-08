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
objeto_de_conhecimento: "Funções Oxigenadas: Álcoois, Enóis, Fenóis, Éteres, Aldeídos e Cetonas"
ebook_fonte: "qui3-c03-obj1-alcoois-fenois-eteres.md, qui3-c03-obj2-aldeidos-e-cetonas.md"
habilidades: ["EM13CNT104", "EM13CNT207", "EM13CNT302", "EM13CNT307", "EM13CNT309"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Funções Oxigenadas (Álcoois, Enóis, Fenóis, Éteres, Aldeídos e Cetonas)

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "Em Química Orgânica, a função álcool caracteriza-se estruturalmente pela presença de pelo menos um grupo funcional hidroxila ($-\\text{OH}$) ligado diretamente a um átomo de:",
            [
                "Carbono saturado (hibridização $sp^3$).",
                "Carbono participante de dupla ligação acíclica.",
                "Carbono integrante de um anel aromático benzenoide.",
                "Oxigênio formando ponte de peróxido.",
                "Nitrogênio básico de cadeia heterocíclica."
            ],
            "A",
            "Para ser formalmente classificado como álcool, o grupo hidroxila ($-\\text{OH}$) deve estar conectado a um átomo de carbono saturado (com quatro ligações simples e hibridização $sp^3$)."
        ),
        # q02
        (
            "O biocombustível líquido mais produzido e consumido no Brasil é o etanol (álcool etílico, $\\text{CH}_3-\\text{CH}_2-\\text{OH}$), obtido industrialmente em larga escala por meio da:",
            [
                "Fermentação alcoólica anaeróbica da sacarose do caldo de cana-de-açúcar promovida por leveduras (*Saccharomyces cerevisiae*).",
                "Destilação destrutiva a seco da celulose de eucalipto sem ar.",
                "Oxidação catalítica do metano em reatores de alta pressão.",
                "Hidrólise ácida de plásticos sintéticos descartados.",
                "Eletrólise ígnea de sais inorgânicos em meio aquoso."
            ],
            "A",
            "O etanol combustível brasileiro é produzido pela fermentação dos açúcares da cana-de-açúcar por leveduras, gerando etanol e dióxido de carbono: $\\text{C}_6\\text{H}_{12}\\text{O}_6 \\to 2\\,\\text{C}_2\\text{H}_5\\text{OH} + 2\\,\\text{CO}_2$."
        ),
        # q03
        (
            "O metanol (álcool metílico, $\\text{CH}_3\\text{OH}$) é um solvente e reagente industrial que jamais deve ser ingerido ou inalado, pois seu metabolismo no fígado humano gera formaldeído e ácido fórmico, substâncias altamente tóxicas que provocam:",
            [
                "Cegueira irreversível por destruição do nervo óptico e grave acidose metabólica potencialmente fatal.",
                "Calcificação imediata das coronárias por precipitação de fosfatos.",
                "Hipertrofia muscular acelerada sem alterações neurológicas.",
                "Anulação temporária dos reflexos motores com recuperação espontânea.",
                "Elevação benigna da taxa de filtração glomerular renal."
            ],
            "A",
            "A enzima álcool desidrogenase converte o metanol em metanal (formol) e ácido metanoico, que inibem a citocromo oxidase celular, atacam seletivamente as células da retina causando cegueira permanente e geram acidose sistêmica letal."
        ),
        # q04
        (
            "Um álcool é classificado como 'álcool secundário' quando o grupo hidroxila ($-\\text{OH}$) encontra-se ligado a um átomo de carbono:",
            [
                "Secundário, isto é, ligado a exatamente outros dois átomos de carbono.",
                "Primário localizado na terminação da cadeia.",
                "Terciário cercado por três ramificações metil.",
                "Quaternário no centro da molécula.",
                "Assimétrico desprovido de hidrogênio."
            ],
            "A",
            "A classificação de um monoálcool em primário, secundário ou terciário decorre estritamente da classificação do carbono que suporta o grupo funcional $-\\text{OH}$."
        ),
        # q05
        (
            "Compostos que possuem o grupo hidroxila ($-\\text{OH}$) ligado diretamente a um átomo de carbono insaturado por uma dupla ligação não aromática ($\text{C}=\text{C}-\text{OH}$) pertencem à função orgânica instável denominada:",
            [
                "Enol.",
                "Fenol.",
                "Éter.",
                "Éster.",
                "Álcool terciário."
            ],
            "A",
            "O enol caracteriza-se pelo grupo $-\\text{OH}$ unido a carbono com hibridização $sp^2$ em ligação dupla alifática ($\text{C}=\text{C}-\text{OH}$), sendo termodinamicamente instável e tautomerizando rapidamente para aldeído ou cetona."
        ),
        # q06
        (
            "Diferenciando-se nitidamente dos álcoois e enóis, a classe dos fenóis é definida pela fixação covalente direta do grupamento hidroxila ($-\\text{OH}$) a um carbono integrante de:",
            [
                "Um núcleo aromático benzenoide estável ($\text{Ar}-\text{OH}$).",
                "Um anel monocíclico cicloalcano saturado de seis membros.",
                "Uma extremidade alcinila com ligação tripla sp.",
                "Um átomo de oxigênio de um hidroperóxido instável.",
                "Um grupo acila de um haleto de ácido orgânico."
            ],
            "A",
            "Na função fenol, a hidroxila está diretamente conectada ao núcleo aromático ($\text{C}_6\text{H}_5-\text{OH}$), conferindo propriedades distintas dos álcoois, como acidez significativamente superior."
        ),
        # q07
        (
            "Historicamente utilizado pelo médico cirurgião escocês Joseph Lister em 1865 para revolucionar a antissepsia hospitalar e reduzir infecções pós-operatórias, o fenol mais simples ($\text{C}_6\text{H}_5\text{OH}$) era conhecido como:",
            [
                "Ácido fênico.",
                "Ácido fórmico.",
                "Formol cirúrgico.",
                "Éter sulfúrico.",
                "Álcool desnaturado."
            ],
            "A",
            "O hidroxibenzeno era denominado ácido fênico devido ao seu caráter ácido pronunciado e foi o primeiro antisséptico cirúrgico eficaz utilizado para esterilizar instrumentos e ferimentos."
        ),
        # q08
        (
            "A função éter caracteriza-se estruturalmente pela presença de um átomo de oxigênio:",
            [
                "Atuando como heteroátomo posicionado diretamente entre dois átomos de carbono ($\text{R}-\text{O}-\text{R}'$).",
                "Unido por ligação dupla a um carbono terminal de cadeia aberta.",
                "Ligado a um átomo de hidrogênio e a um anel aromático.",
                "Compartilhado em uma ligação tripla polarizada com nitrogênio.",
                "Ligado simultaneamente a dois átomos de hidrogênio."
            ],
            "A",
            "Nos éteres, o oxigênio bivalente funciona como ponte de ligação interposta entre dois radicais orgânicos carbônicos ($\text{R}-\text{O}-\text{R}'$), conferindo cadeia heterogênea."
        ),
        # q09
        (
            "O éter dietílico ($\text{CH}_3-\text{CH}_2-\text{O}-\text{CH}_2-\text{CH}_3$, conhecido popularmente apenas como éter comum) destacou-se na história da medicina por ter sido pioneiramente empregado no século XIX como:",
            [
                "Anestésico geral inalatório em intervenções cirúrgicas.",
                "Vacina profilática contra febre tifoide.",
                "Solução parenteral para hidratação isotônica de choque.",
                "Antibiótico sistêmico de amplo espectro.",
                "Anti-inflamatório hormonal sintético de uso contínuo."
            ],
            "A",
            "O éter dietílico foi o primeiro anestésico geral inalatório amplamente adotado em cirurgias a partir de 1846 (por William Morton), permitindo cirurgias indolores, embora seja altamente inflamável."
        ),
        # q10
        (
            "O grupo funcional carbonila consiste na ligação dupla covalente entre um átomo de carbono e um átomo de oxigênio ($\text{C}=\text{O}$). Quando a carbonila localiza-se obrigatoriamente na extremidade da cadeia carbônica (carbono primário), a função orgânica é classificada como:",
            [
                "Aldeído.",
                "Cetona.",
                "Éster.",
                "Fenol.",
                "Álcool secundário."
            ],
            "A",
            "Os aldeídos contêm o grupo carbonila terminal ligado a pelo menos um átomo de hidrogênio (grupo formil ou aldoxila, $-\\text{CHO}$)."
        ),
        # q11
        (
            "O aldeído mais simples existente é o metanal (aldeído fórmico ou formaldeído, $\text{H}-\text{CHO}$). A sua solução aquosa a aproximadamente $37\\%-40\\%$ em massa é comercialmente conhecida como:",
            [
                "Formol (ou formalina).",
                "Vinagre comercial.",
                "Água oxigenada.",
                "Acetona anidra.",
                "Solução de Fehling."
            ],
            "A",
            "O formol é uma solução aquosa concentrada de metanal utilizada na conservação de peças anatômicas e tecidos biológicos por sua capacidade de reticular e desnaturar proteínas de bactérias e fungos."
        ),
        # q12
        (
            "Quando o grupo funcional carbonila ($\text{C}=\text{O}$) encontra-se posicionado entre dois átomos de carbono (carbono secundário no interior da cadeia), a função orgânica é classificada como:",
            [
                "Cetona.",
                "Aldeído.",
                "Álcool primário.",
                "Éter simétrico.",
                "Ácido carboxílico."
            ],
            "A",
            "As cetonas caracterizam-se pelo grupo carbonila inserido entre dois radicais carbônicos ($\text{R}-\text{CO}-\text{R}'$), sem hidrogênio ligado diretamente ao carbono carbonílico."
        ),
        # q13
        (
            "A cetona mais simples e amplamente utilizada como solvente de esmaltes, resinas e tintas em laboratórios e indústrias químicas é a propanona ($\text{CH}_3-\text{CO}-\text{CH}_3$), vulgarmente denominada:",
            [
                "Acetona.",
                "Acetaldeído.",
                "Éter acético.",
                "Glicerina.",
                "Benzeno líquido."
            ],
            "A",
            "A propanona ou dimetilcetona é conhecida usualmente como acetona, sendo um líquido incolor volátil de odor adocicado e miscível em água e na maioria dos solventes orgânicos."
        ),
        # q14
        (
            "De acordo com a nomenclatura sistemática oficial da IUPAC, o composto oxigenado de fórmula $\\text{CH}_3-\\text{CH}_2-\\text{CH}_2-\\text{OH}$ recebe a denominação de:",
            [
                "Propan-1-ol (ou 1-propanol).",
                "Propan-2-ol (ou isopropanol).",
                "Propanal.",
                "Propanona.",
                "Metóxietano."
            ],
            "A",
            "Cadeia de três carbonos saturada ('propan'), com hidroxila no carbono 1 da extremidade e sufixo 'ol': propan-1-ol."
        ),
        # q15
        (
            "Na nomenclatura sistemática da IUPAC, o sufixo oficial utilizado para designar a função aldeído e a função cetona são, respectivamente:",
            [
                "-al e -ona.",
                "-ol e -oico.",
                "-ona e -al.",
                "-oato e -éter.",
                "-amida e -amina."
            ],
            "A",
            "A terminação oficial padrão da IUPAC para aldeídos é '-al' (ex: metanal, etanal) e para cetonas é '-ona' (ex: propanona, butanona)."
        ),
        # q16
        (
            "O etanal ($\text{CH}_3-\text{CHO}$, acetaldeído) é um intermediário metabólico gerado no organismo humano pela oxidação do etanol pelo fígado. A presença excessiva dessa molécula na corrente sanguínea é o fator químico causador primário da:",
            [
                "Ressaca alcoólica, manifestada por náuseas, dor de cabeça, desidratação e taquicardia.",
                "Produção acelerada de anticorpos contra viroses hepáticas.",
                "Elevação da força muscular e diminuição da frequência cardíaca.",
                "Regeneração acelerada das células da mucosa gástrica.",
                "Absorção instantânea de cálcio pelos ossos longos."
            ],
            "A",
            "O acetaldeído é muito mais tóxico que o próprio etanol. Quando a ingestão alcoólica supera a capacidade da enzima aldeído desidrogenase de convertê-lo em acetato, o acúmulo de etanal desencadeia os sintomas clássicos da ressaca."
        ),
        # q17
        (
            "Em relação à solubilidade em água e aos pontos de ebulição dos monoálcoois acíclicos lineares, à medida que a massa molar aumenta pela ampliação da cadeia carbônica (como do metanol ao octan-1-ol):",
            [
                "A solubilidade em água diminui drasticamente e a temperatura de ebulição aumenta de forma contínua.",
                "A solubilidade em água e a temperatura de ebulição diminuem simultaneamente.",
                "A substância torna-se gasosa e insolúvel em solventes orgânicos apolares.",
                "A densidade cai para valores próximos de zero em solventes polares.",
                "O ponto de ebulição cai devido à anulação das atrações dipolares."
            ],
            "A",
            "O aumento da cadeia carbônica amplia a porção apolar hidrofóbica da molécula, diminuindo sua solubilidade aquosa. Paralelamente, o aumento da área superficial eleva as forças de dispersão de London intermoleculares, elevando o ponto de ebulição."
        ),
        # q18
        (
            "O teste analítico do Reagente de Tollens (solução amoniacal de nitrato de prata, $\text{Ag(NH}_3)_2^+$) permite diferenciar facilmente em laboratório um aldeído de uma cetona, pois:",
            [
                "Os aldeídos são facilmente oxidados formando um espelho de prata metálica nas paredes do tubo, enquanto as cetonas não reagem em condições brandas.",
                "As cetonas produzem um espelho dourado brilhante e os aldeídos explodem.",
                "Ambos reagem exatamente com a mesma velocidade liberando gás hélio.",
                "Os aldeídos precipitam cloreto de prata branco e as cetonas se desidratam a alcenos.",
                "As cetonas são reduzidas a fenóis mononucleares de cor azul intensa."
            ],
            "A",
            "Os aldeídos possuem hidrogênio ligado à carbonila e são redutores fortes, reduzindo o cátion $\text{Ag}^+$ a prata metálica ($\text{Ag}^0$, espelho de prata). As cetonas resistem à oxidação branda por não possuírem hidrogênio na carbonila."
        ),
        # q19
        (
            "O propano-1,2,3-triol (conhecido universalmente como glicerol ou glicerina) é um poliálcool viscoso, atóxico e muito solúvel em água, amplamente utilizado em cosméticos e medicamentos por sua notável capacidade:",
            [
                "Umectante e hidratante, retendo umidade por meio de intensas ligações de hidrogênio com a água.",
                "Comburente criogênico em turbinas aeronáuticas de alta altitude.",
                "Corrosiva contra vidrarias e metais nobres de laboratório.",
                "Precipitante de proteínas virais em vacinas injetáveis.",
                "Volátil semelhante à do éter dietílico à pressão ambiente."
            ],
            "A",
            "Com três grupos hidroxila em sua cadeia curta ($\text{CH}_2\text{OH}-\text{CHOH}-\text{CH}_2\text{OH}$), a glicerina atrai e retém moléculas de água por ligações de hidrogênio, atuando como excelente agente umectante em cremes e sabonetes."
        ),
        # q20
        (
            "A substância benzaldeído ($\text{C}_6\text{H}_5-\text{CHO}$), constituída por um grupo formil ligado diretamente a um anel aromático benzenoide, é naturalmente responsável pelo odor e sabor característicos de:",
            [
                "Amêndoas amargas.",
                "Manteiga rançosa.",
                "Vinagre de maçã.",
                "Peixe podre.",
                "Canela em pau."
            ],
            "A",
            "O benzaldeído é o principal componente do óleo volátil de amêndoas amargas e de caroços de pêssego e damasco, amplamente utilizado como flavorizante na indústria alimentícia e cosmética."
        )
    ]

    questoes_intermediarias = [
        # q21
        (
            "Considere a molécula de 2-metilbutan-2-ol. Ao classificar esse composto quanto à posição do grupo hidroxila e determinar sua fórmula molecular, obtêm-se, respectivamente:",
            [
                "Álcool terciário e fórmula molecular $\\text{C}_5\\text{H}_{12}\\text{O}$.",
                "Álcool secundário e fórmula molecular $\\text{C}_5\\text{H}_{10}\\text{O}$.",
                "Álcool primário e fórmula molecular $\\text{C}_4\\text{H}_{10}\\text{O}$.",
                "Fenol ramificado e fórmula molecular $\\text{C}_5\\text{H}_{12}\\text{O}_2$.",
                "Éter terciário e fórmula molecular $\\text{C}_5\\text{H}_{12}\\text{O}$."
            ],
            "A",
            "Estrutura: $\text{CH}_3-\text{C}(\text{CH}_3)(\text{OH})-\text{CH}_2-\text{CH}_3$. O carbono 2 está ligado a três outros átomos de carbono (duas metilas e um etil), sendo um carbono terciário que sustenta a hidroxila ($\implies$ álcool terciário). Sendo um monoálcool acíclico saturado de 5 carbonos, sua fórmula geral é $\\text{C}_n\\text{H}_{2n+2}\\text{O} = \\text{C}_5\\text{H}_{12}\\text{O}$."
        ),
        # q22
        (
            "Na fiscalização de trânsito, o bafômetro clássico baseia-se na reação de oxirredução entre o etanol exalado no ar alveolar dos pulmões e uma solução ácida alaranjada de dicromato de potássio ($\text{K}_2\text{Cr}_2\text{O}_7$). A confirmação imediata da embriaguez é evidenciada pela mudança de cor para:",
            [
                "Verde, em razão da redução dos íons cromo(VI) a cátions cromo(III) ($\text{Cr}^{3+}$).",
                "Azul-marinho, provocada pela precipitação de prata coloidal metálica.",
                "Amarelo-claro, gerada pela formação de iodeto de potássio gasoso.",
                "Incolor absoluto, causada pela total combustão térmica do etanol.",
                "Rosa fluorescente, indicativa de neutralização por soda cáustica."
            ],
            "A",
            "O dicromato de potássio ($\text{Cr}_2\text{O}_7^{2-}$, alaranjado, Nox do cromo $+6$) oxida o etanol a ácido acético em meio sulfúrico, sendo reduzido a sulfato de cromo(III) ($\text{Cr}^{3+}$, verde). A intensidade da coloração verde é proporcional ao teor de álcool no sangue."
        ),
        # q23
        (
            "Em relação às temperaturas de ebulição dos compostos butan-1-ol ($117^\\circ\\text{C}$), butanal ($75^\\circ\\text{C}$) e éter dietílico ($34,5^\\circ\\text{C}$), todos com massas molares muito próximas ($72-74\\,\\text{g/mol}$): a ordem decrescente de seus pontos de ebulição é explicada primariamente pelo tipo de força intermolecular existente entre suas moléculas, sendo:",
            [
                "Ligações de hidrogênio no butan-1-ol > Interações dipolo permanente no butanal > Forças dipolares mais fracas e menor polaridade superficial no éter dietílico.",
                "Forças de London exclusivas no butan-1-ol e dipolo induzido permanente no éter.",
                "Atrações iônicas reticulares no butanal e dispersão pura no álcool.",
                "Pontes de hidrogênio presentes com igual intensidade nas três substâncias.",
                "Repulsões eletrônicas intramoleculares que diminuem a massa molecular do éter."
            ],
            "A",
            "O butan-1-ol possui hidrogênio ligado ao oxigênio ($-\\text{OH}$), realizando fortes ligações de hidrogênio intermoleculares (maior PE: $117^\circ\text{C}$). O butanal possui carbonila polar com dipolo-dipolo expressivo ($75^\circ\text{C}$). O éter dietílico possui polaridade menor com dipolos menos expostos ($34,5^\circ\text{C}$)."
        ),
        # q24
        (
            "O eugenol ($\text{C}_{10}\text{H}_{12}\text{O}_2$), princípio ativo do óleo de cravo-da-índia com notável ação analgésica odontológica, apresenta um anel aromático contendo um grupo hidroxila ($-\\text{OH}$), um grupo metóxi ($-\\text{O}-\\text{CH}_3$) e uma cadeia lateral alil ($-\\text{CH}_2-\\text{CH}=\\text{CH}_2$). As funções orgânicas oxigenadas presentes na molécula do eugenol são:",
            [
                "Fenol e éter.",
                "Álcool secundário e aldeído.",
                "Cetona aromática e éster.",
                "Enol alifático e ácido carboxílico.",
                "Monoálcool primário e anidrido."
            ],
            "A",
            "A hidroxila ligada diretamente ao anel benzênico caracteriza a função fenol. O oxigênio interposto entre o carbono do anel e o grupo metila ($\text{Ar}-\text{O}-\text{CH}_3$) caracteriza a função éter aromático."
        ),
        # q25
        (
            "Considere a reação de desidratação intermolecular de duas moléculas de etanol na presença de ácido sulfúrico concentrado ($\text{H}_2\text{SO}_4$) sob aquecimento a aproximadamente $140^\\circ\\text{C}$. O produto orgânico majoritário obtido nessa síntese clássica é o:",
            [
                "Éter dietílico (etóxietano).",
                "Eteno (etileno).",
                "Etanal (acetaldeído).",
                "Acetato de etila.",
                "Butan-1-ol."
            ],
            "A",
            "A desidratação intermolecular de álcoois em meio ácido a $140^\circ\text{C}$ envolve duas moléculas de álcool com eliminação de uma molécula de água, formando um éter simétrico: $2\\,\\text{CH}_3\text{CH}_2\text{OH} \\xrightarrow{\\text{H}_2\\text{SO}_4, 140^\\circ\\text{C}} \\text{CH}_3\text{CH}_2-\\text{O}-\\text{CH}_2\text{CH}_3 + \\text{H}_2\\text{O}$."
        ),
        # q26
        (
            "Se o etanol for submetido à desidratação na presença de ácido sulfúrico a uma temperatura mais elevada, em torno de $170^\\circ\\text{C}-180^\\circ\\text{C}$, o processo torna-se predominantemente intramolecular, produzindo como composto orgânico principal o:",
            [
                "Eteno ($\text{C}_2\text{H}_4$).",
                "Éter dietílico.",
                "Etino ($\text{C}_2\text{H}_2$).",
                "Metano.",
                "Ácido acético."
            ],
            "A",
            "A $170^\circ\text{C}$, ocorre a eliminação intramolecular de uma molécula de água a partir de uma única molécula de etanol: $\\text{CH}_3-\\text{CH}_2\\text{OH} \\xrightarrow{\\text{H}_2\\text{SO}_4, 170^\\circ\\text{C}} \\text{CH}_2=\\text{CH}_2 + \\text{H}_2\\text{O}$, gerando o alceno eteno."
        ),
        # q27
        (
            "Considerando a formulação estrutural do éter assimétrico $\\text{CH}_3-\\text{O}-\\text{CH}_2-\\text{CH}_2-\\text{CH}_3$, a designação recomendada pelas normas internacionais que prioriza o menor radical como grupo substituinte alcóxi é:",
            [
                "Metoxipropano.",
                "Etoxietano.",
                "Propoximetano.",
                "Metilpropiléter.",
                "Butan-2-ona."
            ],
            "A",
            "Pela IUPAC, nomeia-se o menor radical alquila com o prefixo 'alcóxi' seguido do nome do hidrocarboneto correspondente à cadeia mais longa. O radical de 1 carbono é 'metóxi' e a cadeia principal tem 3 carbonos ('propano'): metoxipropano."
        ),
        # q28
        (
            "Em relação ao equilíbrio químico dinâmico conhecido como tautomeria (ceto-enólica e aldo-enólica), o composto instável etenol ($\text{CH}_2=\text{CH}-\text{OH}$) converte-se espontaneamente e quase na totalidade em:",
            [
                "Etanal (acetaldeído, $\text{CH}_3-\\text{CHO}$).",
                "Etanol ($\text{CH}_3-\\text{CH}_2\\text{OH}$).",
                "Propanona ($\text{CH}_3-\\text{CO}-\\text{CH}_3$).",
                "Ácido acético ($\text{CH}_3-\\text{COOH}$).",
                "Eteno gasoso."
            ],
            "A",
            "O etenol é um enol acíclico no qual a ligação $\pi$ e o hidrogênio da hidroxila migram em equilíbrio ceto-enólico (ou aldo-enólico). Como a ligação carbonila $\text{C}=\text{O}$ possui energia de ligação muito superior à de $\text{C}=\text{C}$, o equilíbrio desloca-se fortemente para o etanal."
        ),
        # q29
        (
            "Na oxidação controlada de um monoálcool primário utilizando dicromato de potássio ou permanganato de potássio em solução aquosa ácida, a etapa intermediária de oxidação e o produto final obtido são, respectivamente:",
            [
                "Aldeído e ácido carboxílico.",
                "Cetona e éster.",
                "Éter e gás carbônico.",
                "Alcadieno e enol.",
                "Fenol e sal orgânico."
            ],
            "A",
            "A oxidação branda de um álcool primário remove dois hidrogênios gerando um aldeído intermediário: $\\text{R}-\\text{CH}_2\\text{OH} \\xrightarrow{[O]} \\text{R}-\\text{CHO} + \\text{H}_2\\text{O}$. Em meio oxidante vigoroso contínuo, o aldeído oxida-se facilmente a ácido carboxílico: $\\text{R}-\\text{CHO} \\xrightarrow{[O]} \\text{R}-\\text{COOH}$."
        ),
        # q30
        (
            "Diferentemente dos álcoois primários, a oxidação branda de um álcool secundário (como o propan-2-ol) por um agente oxidante tradicional em laboratório produz exclusivamente uma:",
            [
                "Cetona (como a propanona), que resiste a oxidações adicionais sem quebra da cadeia carbônica.",
                "Aldeído terminal de cadeia curta.",
                "Ácido carboxílico dicarboxilado.",
                "Éster aromático volátil.",
                "Mistura de hidrocarbonetos parafínicos."
            ],
            "A",
            "No álcool secundário ($\text{R}-\text{CH(OH)}-\text{R}'$), a oxidação converte o grupo $-\\text{CH(OH)}-$ em carbonila cetônica ($\text{R}-\text{CO}-\text{R}'$). Como o carbono da cetona não possui mais hidrogênio oxidável, a reação cessa nessa etapa."
        ),
        # q31
        (
            "Em relação aos álcoois terciários, como o 2-metilpropan-2-ol (álcool terc-butílico), quando tratados com soluções oxidantes usuais de $\text{KMnO}_4$ em meio neutro ou fracamente ácido à temperatura ambiente:",
            [
                "Resistem à oxidação, pois o átomo de carbono que sustenta a hidroxila não possui nenhum átomo de hidrogênio ligado a si.",
                "Oxidam-se instantaneamente produzindo éteres cíclicos.",
                "Transformam-se rapidamente em ácidos tricarboxílicos explosivos.",
                "Liberam monóxido de carbono e vapor de mercúrio.",
                "Convertem-se espontaneamente em fenóis dissubstituídos."
            ],
            "A",
            "A etapa fundamental de oxidação de álcoois requer a eliminação de um hidrogênio do carbono carbinol. Como o carbono de um álcool terciário está ligado a 3 outros carbonos, ele não tem hidrogênio para ser removido, sendo inerte a oxidantes brandos."
        ),
        # q32
        (
            "O reagente de Fehling (composto por uma solução aquosa alcalina contendo íons tartarato de sódio e potássio e sulfato de cobre(II), de cor azul intensa) é empregado para dosagem clínica de glicose na urina porque aldeídos e açúcares redutores:",
            [
                "Reduzem os cátions $\text{Cu}^{2+}$ solúveis a óxido de cobre(I) ($\text{Cu}_2\text{O}$), formando um precipitado vermelho-tijolo característico.",
                "Oxidam o cobre metálico a cátions cobre(III) verde-esmeralda.",
                "Desidratam o açúcar produzindo carvão e cinzas coloidais.",
                "Reagem com tartarato precipitando prata pura amoniacal.",
                "Formam um complexo incolor e solúvel em éter de petróleo."
            ],
            "A",
            "O grupo aldeído livre da glicose de cadeia aberta reduz o cobre(II) da solução azul a óxido cuproso ($\text{Cu}_2\text{O}$), um precipitado insolúvel de coloração vermelho-tijolo."
        ),
        # q33
        (
            "Analise as seguintes substâncias orgânicas: pentan-1-ol, pentanal e pentan-2-ona. A relação isomérica existente entre o pentanal e a pentan-2-ona é classificada formalmente como:",
            [
                "Isomeria de função (ou funcional).",
                "Isomeria de posição da hidroxila.",
                "Isomeria de cadeia normal e ramificada.",
                "Compensação ou metameria.",
                "Tautomeria ceto-enólica reversível."
            ],
            "A",
            "Tanto o pentanal (aldeído) quanto a pentan-2-ona (cetona) possuem a mesmíssima fórmula molecular $\\text{C}_5\\text{H}_{10}\\text{O}$, mas pertencem a funções orgânicas diferentes, configurando isomeria de função."
        ),
        # q34
        (
            "O mentol, principal aromatizante refrescante da hortelã, possui uma estrutura monocíclica de seis membros saturada contendo uma hidroxila ligada a um carbono secundário do ciclo. O mentol pertence formalmente à classe dos:",
            [
                "Álcoois secundários cíclicos (cicloalcanóis).",
                "Fenóis mononucleares aromáticos.",
                "Enóis insaturados conjugados.",
                "Aldeídos terpênicos voláteis.",
                "Éteres cíclicos heterogêneos."
            ],
            "A",
            "O mentol possui hidroxila ligada a um anel saturado (sem aromaticidade), tratando-se de um álcool secundário alicíclico."
        ),
        # q35
        (
            "O timol ($\text{C}_{10}\text{H}_{14}\text{O}$), potente antisséptico bucal extraído do tomilho, apresenta o grupo hidroxila ($-\\text{OH}$) ligado diretamente a um anel aromático benzenoide que também sustenta um radical metil e um radical isopropil. A função orgânica do timol é:",
            [
                "Fenol.",
                "Álcool secundário.",
                "Enol.",
                "Éter aromático.",
                "Cetona alifática."
            ],
            "A",
            "Por conter o grupo $-\\text{OH}$ diretamente enxertado no anel benzênico, o timol é quimicamente um fenol alquilado (2-isopropil-5-metilfenol)."
        ),
        # q36
        (
            "A vanilina, substância responsável pelo aroma de baunilha, contém as funções fenol, aldeído e éter em sua estrutura molecular. Quantos heteroátomos existem na molécula de vanilina considerando as três funções?",
            [
                "Exatamente 1 heteroátomo (o átomo de oxigênio da função éter metóxi).",
                "Nenhum heteroátomo, pois o oxigênio não forma heteroátomos.",
                "3 heteroátomos, pois todos os três oxigênios atuam como heteroátomos.",
                "2 heteroátomos presentes no grupo aldeído e na hidroxila.",
                "4 heteroátomos coordenados por ressonância."
            ],
            "A",
            "Apenas o oxigênio da função éter ($\text{Ar}-\text{O}-\text{CH}_3$) está localizado entre dois átomos de carbono, atuando como heteroátomo. Os oxigênios do fenol ($-\\text{OH}$) e do aldeído ($-\\text{CHO}$) estão ligados a apenas um carbono cada, não sendo heteroátomos."
        ),
        # q37
        (
            "Em relação ao comportamento ácido de compostos oxigenados em solução aquosa, compare o etanol ($\text{CH}_3\text{CH}_2\text{OH}$) e o fenol ($\text{C}_6\text{H}_5\text{OH}$). O fenol é aproximadamente um milhão de vezes mais ácido que o etanol porque:",
            [
                "O ânion fenolato ($\text{C}_6\text{H}_5\text{O}^-$) gerado pela desprotonação do fenol estabiliza sua carga negativa por ressonância com a nuvem eletrônica pi do anel aromático.",
                "O fenol não possui ligações covalentes com hidrogênio.",
                "O etanol forma cátions oxônio instáveis que impedem a liberação de prótons.",
                "O anel aromático repele os elétrons forçando a hidroxila a agir como base forte.",
                "O oxigênio do etanol é mais eletronegativo do que o oxigênio do fenol."
            ],
            "A",
            "A base conjugada do fenol (íon fenolato) deslocaliza a carga negativa do oxigênio nas posições orto e para do anel benzênico por ressonância, estabilizando termodinamicamente o ânion e deslocando o equilíbrio de ionização ($pKa \\approx 10$ para fenol vs $pKa \\approx 16$ para etanol)."
        ),
        # q38
        (
            "O composto 4-metilpentan-2-ona é uma cetona ramificada muito utilizada industrialmente como solvente de revestimentos e extrações. Qual a sua fórmula molecular correta?",
            [
                "$\\text{C}_6\\text{H}_{12}\\text{O}$",
                "$\\text{C}_6\\text{H}_{14}\\text{O}$",
                "$\\text{C}_5\\text{H}_{10}\\text{O}$",
                "$\\text{C}_6\\text{H}_{10}\\text{O}$",
                "$\\text{C}_7\\text{H}_{14}\\text{O}$"
            ],
            "A",
            "A cadeia principal tem 5 carbonos ('pentan') e a ramificação metil tem 1 carbono, totalizando 6 carbonos ($n=6$). Para uma cetona acíclica saturada de fórmula geral $\\text{C}_n\\text{H}_{2n}\\text{O}$, para $n=6$ temos: $\\text{C}_6\\text{H}_{12}\\text{O}$."
        ),
        # q39
        (
            "A substância canfora ($\text{C}_{10}\text{H}_{16}\text{O}$), terpeno aromático tradicional utilizado em pomadas descongestionantes e repelentes, possui uma carbonila integrada a um sistema bicíclico rígido de hidrocarboneto saturado. A função orgânica da cânfora é:",
            [
                "Cetona bicíclica.",
                "Aldeído cíclico.",
                "Éter policíclico.",
                "Fenol condensado.",
                "Éster lactônico."
            ],
            "A",
            "Na cânfora, o grupo carbonila ($\text{C}=\text{O}$) está interposto entre dois átomos de carbono do esqueleto bornano saturado, caracterizando inequivocamente a função cetona."
        ),
        # q40
        (
            "Na condensação aldólica clássica, dois mols de acetaldeído ($\text{CH}_3-\text{CHO}$) reagem em meio básico diluído sofrendo adição nucleofílica para formar o 3-hidroxibutanal (aldol). As funções orgânicas simultaneamente presentes na molécula do aldol são:",
            [
                "Álcool e aldeído.",
                "Álcool e cetona.",
                "Éter e ácido carboxílico.",
                "Fenol e enol.",
                "Éster e aldeído."
            ],
            "A",
            "O termo 'aldol' é uma aglutinação de ALDeído e álcOL, refletindo a coexistência do grupo formil ($-\\text{CHO}$, no carbono 1) e da hidroxila alcoólica ($-\\text{OH}$, no carbono 3) na mesma cadeia molecular."
        )
    ]

    questoes_dificeis = [
        # q41
        (
            "Uma amostra de $1,48\\,\\text{g}$ de um monoálcool saturado de cadeia aberta desconhecido $X$ foi tratada com excesso de sódio metálico ($\text{Na}^0$), produzindo desprendimento de gás hidrogênio ($\text{H}_2$) e formando um alcóxido de sódio. O volume de $\text{H}_2$ recolhido e medido nas CNTP (volume molar de $22,4\\,\\text{L/mol}$) foi de exatamente $224\\,\\text{mL}$. Sabendo que a oxidação branda de $X$ com dicromato ácido produz uma cetona isomérica, identifique o nome sistemático IUPAC do álcool $X$:",
            [
                "Butan-2-ol.",
                "Butan-1-ol.",
                "2-metilpropan-2-ol.",
                "Propan-2-ol.",
                "Pentan-2-ol."
            ],
            "A",
            "- **Etapa 1:** Estequiometria da reação com sódio: $\\text{R}-\\text{OH} + \\text{Na} \\to \\text{R}-\\text{ONa} + \\frac{1}{2}\\,\\text{H}_2(g)$. O volume de $\\text{H}_2$ é $224\\,\\text{mL} = 0,224\\,\\text{L}$. Mols de $\\text{H}_2 = 0,224 / 22,4 = 0,010\\,\\text{mol}$. Como $1\\,\\text{mol}$ de álcool produz $0,5\\,\\text{mol}$ de $\\text{H}_2$, o número de mols de álcool reagido é: $n_{\\text{álcool}} = 2 \\times 0,010 = 0,020\\,\\text{mol}$. A massa molar é: $M = 1,48\\,\\text{g} / 0,020\\,\\text{mol} = 74,0\\,\\text{g/mol}$. Para monoálcoois acíclicos $\\text{C}_n\\text{H}_{2n+2}\\text{O}$: $14n + 18 = 74 \\implies 14n = 56 \\implies n = 4$. O composto é um butanol ($\text{C}_4\text{H}_{10}\text{O}$).\\n- **Etapa 2:** Determinação da conectividade isomérica: O enunciado especifica que a oxidação branda produz uma cetona (butanona). Álcoois primários (butan-1-ol e 2-metilpropan-1-ol) oxidam-se a aldeídos/ácidos; álcoois terciários (2-metilpropan-2-ol) não oxidam; logo, o único álcool secundário de 4 carbonos que gera cetona é o butan-2-ol."
        ),
        # q42
        (
            "Em pacientes diabéticos descompensados com cetoacidose diabética, o organismo passa a metabolizar lipídios aceleradamente na ausência de captação de glicose, gerando corpos cetônicos no sangue e na urina: acetoacetato ($\text{CH}_3-\\text{CO}-\\text{CH}_2-\\text{COOH}$), $\beta$-hidroxibutirato ($\text{CH}_3-\\text{CH(OH)}-\\text{CH}_2-\\text{COOH}$) e acetona ($\text{CH}_3-\\text{CO}-\\text{CH}_3$). A descarboxilação espontânea não enzimática do acetoacetato gera acetona volátil eliminada pelo hálito cetônico. Qual o volume de gás carbônico ($\text{CO}_2$) medido a $27^\\circ\\text{C}$ e $1,0\\,\\text{atm}$ liberado na descarboxilação total de $10,2\\,\\text{g}$ de acetoacetato (massa molar $= 102\\,\\text{g/mol}$, $R = 0,082\\,\\text{atm}\\cdot\\text{L}/(\\text{mol}\\cdot\\text{K})$)?",
            [
                "2,46 litros de $\\text{CO}_2$",
                "1,23 litros de $\\text{CO}_2$",
                "4,92 litros de $\\text{CO}_2$",
                "22,4 litros de $\\text{CO}_2$",
                "0,82 litros de $\\text{CO}_2$"
            ],
            "A",
            "- **Etapa 1:** Reação estequiométrica de descarboxilação: $\\text{CH}_3-\\text{CO}-\\text{CH}_2-\\text{COOH} \\to \\text{CH}_3-\\text{CO}-\\text{CH}_3 + \\text{CO}_2(g)$. A relação é de 1 mol de acetoacetato para 1 mol de $\\text{CO}_2$. Número de mols de acetoacetato: $n = 10,2\\,\\text{g} / 102\\,\\text{g/mol} = 0,10\\,\\text{mol}$. Consequentemente, formam-se $n_{\\text{CO}_2} = 0,10\\,\\text{mol}$ de dióxido de carbono.\\n- **Etapa 2:** Cálculo do volume gasoso pela equação de Clapeyron ($T = 27 + 273 = 300\\,\\text{K}$): $V = \\frac{nRT}{P} = \\frac{0,10 \\times 0,082 \\times 300}{1,0} = \\frac{2,46}{1,0} = 2,46\\,\\text{litros}$ de $\\text{CO}_2$."
        ),
        # q43
        (
            "O ácido pícrico ($2,4,6$-trinitrofenol, $\text{C}_6\\text{H}_3\\text{N}_3\\text{O}_7$) é um fenol polissubstituído que possui constante de acidez ($Ka \\approx 0,42$, $pKa = 0,38$) comparável à de ácidos minerais fortes como o ácido fosfórico, sendo milhões de vezes mais ácido que o fenol comum ($pKa = 10$). A explicação físico-química definitiva para essa acidez extrema reside no fato de que:",
            [
                "Os três grupos nitro ($-\\text{NO}_2$) nas posições orto e para exercem intensos efeitos indutivo e ressonante fortemente retiradores de elétrons, dispersando colossalmente a carga negativa do ânion picrato sobre múltiplos átomos de oxigênio altamente eletronegativos.",
                "O ácido pícrico forma ligações iônicas ternárias que dissociam espontaneamente em água líquida.",
                "Os grupos nitro doam pares de elétrons para o anel aumentando a basicidade de Lewis da hidroxila.",
                "A molécula fragmenta-se em íons nitrato livres que reduzem a densidade de prótons em solução.",
                "O anel benzênico perde sua aromaticidade tornando-se um carbocátion instável."
            ],
            "A",
            "- **Etapa 1:** Análise dos substituintes: Os grupos nitro ($-\\text{NO}_2$) são potentes grupos desativantes do anel, atuando por efeito indutivo retirador ($-I$) devido à carga positiva formal no nitrogênio e por efeito mesomérico retirador de elétrons ($-M$) por conjugação $\pi$.\\n- **Etapa 2:** Estabilização por ressonância: Estando posicionados exatamente nas posições orto e para (posições 2, 4 e 6) em relação à hidroxila desprotonada, a carga negativa do oxigênio fenolato é compartilhada não apenas pelos carbonos do anel aromático, mas estende-se diretamente aos seis átomos de oxigênio eletronegativos dos três grupos nitro, gerando uma estabilização colossal da base conjugada."
        ),
        # q44
        (
            "Um éter cíclico de extrema importância sintética e toxicológica é o óxido de etileno (oxirano, $\\text{C}_2\\text{H}_4\\text{O}$), formado por um anel triangular de três membros contendo dois átomos de carbono e um átomo de oxigênio. Em contraste com os éteres de cadeia aberta (como o éter dietílico, que são notavelmente inertes a bases e nucleófilos), o oxirano reage rapidamente sofrendo abertura de anel com facilidade extrema. Essa reatividade excepcional decorre de:",
            [
                "Colossal tensão angular de anel ($60^\\circ$ em vez dos ângulos tetraédricos normais de $109,5^\\circ$ e $104,5^\\circ$), que enfraquece as ligações $\text{C}-\text{O}$ e facilita o ataque nucleofílico com liberação imediata de tensão estérica.",
                "Presença de elétrons pi livres desemparelhados em ressonância antiaromática.",
                "Ausência total de ligações covalentes sigma no anel heterocíclico.",
                "Existência de uma ligação tripla interna que impede o fechamento do ciclo.",
                "Incapacidade de dissolver-se em solventes orgânicos polares."
            ],
            "A",
            "- **Etapa 1:** Avaliação da geometria triangular: Em um anel de três membros (oxirano), os ângulos de ligação são forçados geometricamente a aproximadamente $60^\circ$. Os ângulos ideais para carbonos $sp^3$ e para o oxigênio bivalente seriam de $109,5^\circ$ e $104,5^\circ$, respectivamente.\\n- **Etapa 2:** Consequência energética: O desvio angular superior a $44^\circ$ introduz uma tremenda tensão de anel (tensão de Baeyer de cerca de $114\\,\\text{kJ/mol}$). Quando um reagente nucleófilo ataca um dos carbonos deficientes em elétrons, a quebra da ligação $\text{C}-\text{O}$ alivia essa colossal energia de tensão, tornando a abertura do anel altamente exotérmica e termodinamicamente favorável."
        ),
        # q45
        (
            "O composto orgânico furano ($\text{C}_4\\text{H}_4\text{O}$) é um éter cíclico insaturado heterocíclico planar de cinco membros contendo quatro carbonos $sp^2$ e um átomo de oxigênio. Por que o furano comporta-se quimicamente como um composto aromático estável (obedecendo à regra de Hückel) e não como um éter insaturado comum?",
            [
                "Porque o átomo de oxigênio hibridiza-se em $sp^2$ e aloca um de seus pares de elétrons livres em um orbital $p$ perpendicular que se deslocaliza com as duas ligações duplas, totalizando exatamente 6 elétrons pi ($\pi$), satisfazendo a Regra de Hückel ($4n+2$ com $n=1$).",
                "Porque o oxigênio doa seus dois pares de elétrons formando 8 elétrons pi antiaromáticos.",
                "Porque o furano sofre hidrogenação imediata convertendo-se em benzeno.",
                "Porque o anel contém pontes de hidrogênio intramoleculares hiperconjugadas.",
                "Porque os elétrons pi são localizados rigidamente nos átomos de carbono terminais."
            ],
            "A",
            "- **Etapa 1:** Contagem dos elétrons do sistema conjugado: O anel possui duas duplas ligações $\text{C}=\text{C}$, fornecendo $2 \\times 2 = 4$ elétrons $\pi$. O oxigênio bivalente possui dois pares de elétrons não ligantes.\\n- **Etapa 2:** Hibridização e deslocalização: O oxigênio assume geometria planar com hibridização $sp^2$: um dos pares não ligantes ocupa um orbital híbrido $sp^2$ no plano do anel, enquanto o outro par ocupa um orbital $p$ puro perpendicular. Esse par do orbital $p$ sobrepõe-se aos quatro orbitais $p$ dos carbonos, formando um sexteto aromático contínuo ($4 + 2 = 6$ elétrons $\pi$, $4n+2$ com $n=1$), o que confere ao furano verdadeira aromaticidade."
        ),
        # q46
        (
            "Uma solução contendo uma mistura equimolar de metanal ($\text{HCHO}$, massa molar $30,0\\,\\text{g/mol}$) e etanal ($\text{CH}_3\text{CHO}$, massa molar $44,0\\,\\text{g/mol}$) foi tratada com excesso do Reagente de Tollens em meio amoniacal. Sabendo que cada grupo aldeído oxida-se estequiometricamente reduzindo dois cátions $\text{Ag}^+$ a prata metálica ($\text{Ag}^0$, massa molar $108\\,\\text{g/mol}$) segundo a semirreação $\\text{R}-\\text{CHO} + 2\\,\\text{Ag}^+ + 3\\,\\text{OH}^- \\to \\text{R}-\\text{COO}^- + 2\\,\\text{Ag}^0 + 2\\,\\text{H}_2\\text{O}$, qual a massa total de prata precipitada como espelho quando reagem $3,70\\,\\text{g}$ da mistura equimolar dos dois aldeídos?",
            [
                "21,6 gramas de prata metálica.",
                "10,8 gramas de prata metálica.",
                "43,2 gramas de prata metálica.",
                "5,40 gramas de prata metálica.",
                "15,0 gramas de prata metálica."
            ],
            "A",
            "- **Etapa 1:** Determinação dos mols da mistura equimolar: Sejam $x$ os mols de metanal e $x$ os mols de etanal. A massa total é: $30x + 44x = 74x = 3,70\\,\\text{g} \\implies x = 3,70 / 74 = 0,050\\,\\text{mol}$ de cada aldeído. Total de mols de aldeído na mistura: $0,050 + 0,050 = 0,10\\,\\text{mol}$.\\n- **Etapa 2:** Cálculo da prata precipitada: Como cada mol de aldeído reduz 2 mols de cátions $\text{Ag}^+$, o número de mols de prata metálica formada é: $n_{\\text{Ag}} = 2 \\times 0,10 = 0,20\\,\\text{mol}$. Massa de prata metálica: $m_{\\text{Ag}} = 0,20\\,\\text{mol} \\times 108\\,\\text{g/mol} = 21,6\\,\\text{g}$."
        ),
        # q47
        (
            "A redução seletiva de compostos carbonilados pode ser efetuada com agentes redutores hidretos, como o boro-hidreto de sódio ($\text{NaBH}_4$) ou o hidreto de alumínio e lítio ($\text{LiAlH}_4$). Ao se submeter uma mistura contendo 1 mol de pentan-2-ona e 1 mol de pentanal à redução completa com $\text{NaBH}_4$, os produtos orgânicos isolados ao final do processo são, respectivamente:",
            [
                "Pentan-2-ol (álcool secundário) e pentan-1-ol (álcool primário).",
                "Pentan-1-ol em ambos os casos.",
                "Pentan-2-ol em ambos os casos.",
                "Ácido pentanoico e pentano saturado.",
                "Éter dipentílico e propanona."
            ],
            "A",
            "- **Etapa 1:** Redução de cetonas: O ânion hidreto ($\text{H}^-$) ataca o carbono eletrofílico da carbonila da pentan-2-ona ($\text{CH}_3-\text{CO}-\text{CH}_2\text{CH}_2\text{CH}_3$), convertendo o grupo cetônico em um grupo carbinol secundário com posterior protonação: forma-se o pentan-2-ol.\\n- **Etapa 2:** Redução de aldeídos: O ataque do hidreto ao carbono da carbonila terminal do pentanal ($\text{CH}_3\text{CH}_2\text{CH}_2\text{CH}_2-\text{CHO}$) gera um alcóxido que, ao ser hidrolisado, produz o correspondente álcool primário pentan-1-ol."
        ),
        # q48
        (
            "Em relação à reatividade química frente a reagentes nucleofílicos (como água, álcoois ou cianeto), os aldeídos são em geral consideravelmente mais reativos que as cetonas isoméricas equivalentes. Os dois fatores físico-químicos fundamentais que determinam a maior reatividade dos aldeídos são:",
            [
                "Menor impedimento estérico ao redor do carbono carbonílico (que possui apenas um hidrogênio pequeno ligado a si) e maior caráter eletrofílico da carbonila devido à presença de apenas um grupo alquila doador de elétrons por efeito indutivo ($+I$).",
                "Maior acidez de Arrhenius e menor polaridade na ligação carbono-oxigênio.",
                "Presença de elétrons livres no átomo de hidrogênio que repelem o nucleófilo.",
                "Capacidade dos aldeídos de formarem ligações iônicas espontâneas com água.",
                "Estrutura octaédrica rígida que aprisiona os elétrons no interior do núcleo."
            ],
            "A",
            "- **Etapa 1:** Fator estérico: O carbono carbonílico do aldeído está ligado a um radical e a um átomo de hidrogênio muito pequeno, deixando o ângulo de ataque do nucleófilo livre de bloqueio. Nas cetonas, dois grupos alquila volumosos causam impedimento estérico que dificulta a aproximação do nucleófilo.\\n- **Etapa 2:** Fator eletrônico: Grupos alquila são doadores de elétrons por efeito indutivo ($+I$). As cetonas possuem dois grupos alquila diminuindo a carga positiva parcial ($\delta+$) do carbono carbonílico. Os aldeídos possuem apenas um grupo alquila, tornando o carbono da carbonila mais positivo e ávido por nucleófilos."
        ),
        # q49
        (
            "O éter coroa 18-coroa-6 ($\text{C}_{12}\text{H}_{24}\text{O}_6$) é um macrociclo orgânico constituído por seis unidades repetidas $-\text{CH}_2-\text{CH}_2-\text{O}-$. Esse composto ganhou o Prêmio Nobel de Química para Charles Pedersen por sua capacidade singular de:",
            [
                "Complexar seletivamente cátions de potássio ($\text{K}^+$) em sua cavidade central por interações íon-dipolo com os seis oxigênios, solubilizando sais inorgânicos de potássio em solventes apolares (como benzeno e hexano) e gerando o ânion 'nu' altamente reativo.",
                "Capturar prótons ácidos gerando soluções superácidas concentradas.",
                "Polimerizar etileno em fase gasosa sem catalisadores metálicos.",
                "Transformar água destilada em combustível líquido renovável.",
                "Oxidar alcanos saturados diretamente a dióxido de carbono a $0^\\circ\\text{C}$."
            ],
            "A",
            "- **Etapa 1:** Cavidade de tamanho específico: A cavidade tridimensional interna do 18-coroa-6 possui um diâmetro de cerca de $2,6-3,2\\,\\text{Å}$, correspondendo perfeitamente ao raio iônico do cátion potássio ($\text{K}^+$, diâmetro $2,66\\,\\text{Å}$). Os seis átomos de oxigênio voltam seus pares eletrônicos livres para o interior da cavidade.\\n- **Etapa 2:** Efeito de transferência de fase: Ao encapsular o $\text{K}^+$, a superfície externa do éter coroa apresenta grupos etilênicos apolares hidrofóbicos. Isso permite solubilizar sais iônicos (como $\text{KMnO}_4$) em benzeno apolar (o famoso 'benzeno roxo'). O ânion permanganato fica desprovido de solvatação ('ânion nu'), adquirindo reatividade química avassaladora."
        ),
        # q50
        (
            "A reação de Reimer-Tiemann é uma clássica síntese orgânica de fenóis que converte o fenol comum em salicilaldeído ($2$-hidroxibenzaldeído) mediante aquecimento com clorofórmio ($\text{CHCl}_3$) em presença de hidróxido de potássio aquoso. O intermediário reativo eletrofílico gerado *in situ* pela desprotonação e eliminação alfa do clorofórmio é o:",
            [
                "Diclorocarbeno ($:\\text{CCl}_2$), uma espécie neutra bivalente com sexteto eletrônico.",
                "Carbocátion triclorometila ($\text{CCl}_3^+$).",
                "Radical livre cloro ($\text{Cl}^\\bullet$).",
                "Ânion cloreto hidratado ($\text{Cl}^-$).",
                "Gás fosgênio ($\text{COCl}_2$)."
            ],
            "A",
            "- **Etapa 1:** Formação do intermediário: A base forte $\text{OH}^-$ remove o próton ácido do clorofórmio: $\text{CHCl}_3 + \text{OH}^- \to ^-:\text{CCl}_3 + \text{H}_2\text{O}$. O ânion triclorometaneto sofre eliminação alfa de um íon cloreto: $^-:\text{CCl}_3 \to :\text{CCl}_2 + \text{Cl}^-$, gerando o diclorocarbeno.\\n- **Etapa 2:** Natureza do diclorocarbeno: O $:\text{CCl}_2$ é uma espécie quimicamente neutra que possui apenas 6 elétrons de valência em seu carbono central (orbital $p$ vazio), atuando como um potente eletrófilo que ataca a posição orto ativada do anel fenolato."
        ),
        # q51
        (
            "Considere a reação de formação de um acetal: quando 1 mol de acetaldeído ($\text{CH}_3-\text{CHO}$) reage com 2 mols de etanol ($\text{CH}_3\text{CH}_2\text{OH}$) em meio catalisado por ácido anidro, elimina-se 1 mol de água e obtém-se o 1,1-dietóxietano. Esse processo passa por um intermediário funcional denominado:",
            [
                "Hemiプラスacetal (ou hemiacetal), que possui uma hidroxila e um grupo alcóxi ligados ao mesmo carbono.",
                "Enol conjugado estável.",
                "Éter cíclico insaturado.",
                "Anidrido acético protonado.",
                "Éster carboxílico de cadeia ramificada."
            ],
            "A",
            "- **Etapa 1:** Ataque nucleofílico inicial: A protonação da carbonila pelo ácido aumenta sua eletrofilia. Uma primeira molécula de etanol ataca o carbono carbonílico, gerando, após perda de próton, um hemiacetal: $\text{CH}_3-\text{CH(OH)(OCH}_2\text{CH}_3)$.\\n- **Etapa 2:** Conversão em acetal: Em meio ácido, a hidroxila do hemiacetal é protonada e eliminada como água ($\text{H}_2\text{O}$), gerando um carbocátion estabilizado por ressonância com o oxigênio que recebe o ataque de uma segunda molécula de etanol, formando o acetal estável $\text{CH}_3-\text{CH(OCH}_2\text{CH}_3)_2$."
        ),
        # q52
        (
            "A reação de Canizzaro ocorre exclusivamente com aldeídos que não possuem hidrogênios alfa (como o formaldeído e o benzaldeído) quando submetidos a soluções de bases concentradas aquosas (como $\text{NaOH}$ a $50\\%$). Ao reagir duas moléculas de benzaldeído ($\text{C}_6\text{H}_5\text{CHO}$) segundo a reação de Canizzaro, os produtos orgânicos gerados por dismutação (auto-oxirredução) são:",
            [
                "Álcool benzílico ($\text{C}_6\text{H}_5\text{CH}_2\text{OH}$, produto reduzido) e benzoato de sódio ($\text{C}_6\text{H}_5\text{COONa}$, produto oxidado).",
                "Benzeno e ácido benzoico puro.",
                "Tolueno e metanol.",
                "Fenol e acetato de sódio.",
                "Difenilcetona e gás hidrogênio."
            ],
            "A",
            "- **Etapa 1:** Mecanismo da dismutação: Como o benzaldeído não possui hidrogênios no carbono alfa (o carbono aromático ligado ao formil já realiza quatro ligações), ele não pode formar enolatos nem sofrer condensação aldólica.\\n- **Etapa 2:** Transferência de hidreto: O ataque do íon hidróxido a uma molécula de benzaldeído gera um intermediário dianiônico que transfere um íon hidreto ($\text{H}^-$) para o carbono carbonílico de uma segunda molécula de benzaldeído. A primeira oxida-se a ácido benzoico (benzoato de sódio em meio alcalino) e a segunda reduz-se a álcool benzílico."
        ),
        # q53
        (
            "O resveratrol ($3,5,4'$-tri-hidroxiestilbeno, $\text{C}_{14}\text{H}_{12}\text{O}_3$), polifenol natural encontrado na casca das uvas tintas e no vinho tinto, exibe notáveis efeitos cardioprotetores e antioxidantes. Quantos grupos hidroxila fenólicos existem na molécula e qual o número total de átomos de carbono com hibridização $sp^2$ presentes no resveratrol?",
            [
                "3 hidroxilas fenólicas e 14 átomos de carbono com hibridização $sp^2$.",
                "2 hidroxilas alcoólicas e 12 carbonos $sp^2$.",
                "3 hidroxilas alcoólicas primárias e 10 carbonos $sp^2$.",
                "1 hidroxila fenólica e 14 carbonos $sp^3$.",
                "4 hidroxilas fenólicas e 12 carbonos $sp^2$."
            ],
            "A",
            "- **Etapa 1:** Contagem das hidroxilas: A nomenclatura '3,5,4'-tri-hidroxi' explicita que há 3 grupos $-\\text{OH}$ enxertados diretamente em anéis aromáticos benzênicos (duas no primeiro anel e uma no segundo anel fenil), sendo todos os 3 grupos formalmente fenólicos.\\n- **Etapa 2:** Contagem dos carbonos $sp^2$: O resveratrol é um derivado do estilbeno. Possui dois anéis benzênicos com 6 carbonos $sp^2$ cada ($2 \\times 6 = 12$) unidos por uma ponte central trans-vinilênica ($-\\text{CH}=\\text{CH}-$) formada por 2 carbonos participantes de uma dupla ligação ($2$ carbonos $sp^2$). Total: $12 + 2 = 14$ carbonos com hibridização $sp^2$."
        ),
        # q54
        (
            "Em relação à basicidade dos éteres: embora sejam compostos neutros e não alterem o pH da água pura, o éter dietílico dissolve-se completamente em ácido sulfúrico concentrado a frio, sem se decompor. A justificativa físico-química para essa solubilização em meio superácido é:",
            [
                "O átomo de oxigênio do éter atua como uma base de Lewis fraca, compartilhando um de seus pares de elétrons livres para capturar um próton ($\text{H}^+$), formando o cátion oxônio solúvel polarizado ($[(\text{C}_2\text{H}_5)_2\text{OH}]^+$).",
                "O éter sofre reação de combustão sem chama na presença de ácido.",
                "O ácido sulfúrico converte os carbonos do éter em radicais livres apolares.",
                "O oxigênio perde elétrons transformando-se em gás ozônio.",
                "Ocorre a quebra imediata de todas as ligações covalentes gerando sulfeto de etila."
            ],
            "A",
            "- **Etapa 1:** Teoria ácido-base de Lewis: O oxigênio do éter dietílico possui dois pares de elétrons não ligantes disponíveis em sua eletrosfera.\\n- **Etapa 2:** Protonação do oxigênio: Em contato com um doador de prótons de altíssima força como o ácido sulfúrico concentrado, o oxigênio recebe o próton: $(\text{CH}_3\text{CH}_2)_2\text{O} + \text{H}_2\text{SO}_4 \rightleftharpoons [(\text{CH}_3\text{CH}_2)_2\text{OH}]^+ + \text{HSO}_4^-$. A formação desse sal de oxônio solúvel polar em ácido sulfúrico líquido permite separar facilmente éteres de hidrocarbonetos insolúveis."
        ),
        # q55
        (
            "A acroleína (propenal, $\text{CH}_2=\text{CH}-\text{CHO}$), substância lacrimogênea volátil de odor asfixiante pungente liberada na queima excessiva de óleos vegetais de fritura (queima de glicerol), é um aldeído alfa,beta-insaturado conjugado. Quantas ligações sigma ($\sigma$) e pi ($\pi$) existem em uma molécula de acroleína?",
            [
                "7 ligações sigma ($\sigma$) e 2 ligações pi ($\pi$).",
                "6 ligações sigma ($\sigma$) e 3 ligações pi ($\pi$).",
                "8 ligações sigma ($\sigma$) e 1 ligação pi ($\pi$).",
                "5 ligações sigma ($\sigma$) e 2 ligações pi ($\pi$).",
                "7 ligações sigma ($\sigma$) e 1 ligação pi ($\pi$)."
            ],
            "A",
            "- **Etapa 1:** Contagem de ligações $\\sigma$: A fórmula é $\text{C}_3\text{H}_4\text{O}$ (total de 8 átomos). Como a cadeia é aberta acíclica, o número de ligações $\\sigma$ é $N_{\\text{átomos}} - 1 = 8 - 1 = 7$ ligações $\\sigma$ (duas ligações $\text{C}-\text{H}$ no $\text{CH}_2$, uma $\text{C}-\text{H}$ no $\text{CH}$, uma $\text{C}-\text{H}$ no $\text{CHO}$, duas simples $\text{C}-\text{C}$ e o componente $\sigma$ de $\text{C}=\text{O}$).\\n- **Etapa 2:** Contagem de ligações $\\pi$: Há uma ligação dupla carbono-carbono ($\text{C}=\text{C}$, $1\\pi$) e uma ligação dupla carbono-oxigênio na carbonila ($\text{C}=\text{O}$, $1\\pi$). Totalizam-se 2 ligações $\\pi$ conjugadas em ressonância."
        ),
        # q56
        (
            "O hidrocarboneto de partida $A$ sofre hidratação em meio ácido aquoso ($\text{H}_2\text{O} / \text{H}_2\text{SO}_4$) segundo a Regra de Markovnikov, produzindo o álcool $B$. A oxidação branda de $B$ com permanganato de potássio ácido fornece a pentan-2-ona. Sabendo que o composto $A$ possui cadeia aberta normal, o nome sistemático IUPAC de $A$ e a classificação de $B$ são:",
            [
                "Pent-1-eno (ou pent-2-eno) e álcool secundário.",
                "Pentan-1-ol e álcool primário.",
                "Pent-1-ino e álcool terciário.",
                "2-metilbut-1-eno e enol alifático.",
                "Ciclopenteno e fenol mononuclear."
            ],
            "A",
            "- **Etapa 1:** Identificação do álcool $B$: A oxidação branda de $B$ produz a pentan-2-ona ($\text{CH}_3-\text{CO}-\text{CH}_2\text{CH}_2\text{CH}_3$, cetona). Portanto, $B$ é obrigatoriamente o pentan-2-ol ($\text{CH}_3-\text{CH(OH)}-\text{CH}_2\text{CH}_2\text{CH}_3$), um álcool secundário.\\n- **Etapa 2:** Identificação do alceno de partida $A$: A hidratação de pent-1-eno ($\text{CH}_2=\text{CH}-\text{CH}_2\text{CH}_2\text{CH}_3$) adiciona o hidrogênio ao carbono mais hidrogenado (carbono 1) e o grupo $-\\text{OH}$ ao carbono 2 pela Regra de Markovnikov, gerando o pentan-2-ol com altíssimo rendimento."
        ),
        # q57
        (
            "Em relação ao teste do iodofórmio ($\text{I}_2$ em $\text{NaOH}$ aquoso), obtém-se a formação de um precipitado amarelo brilhante cristalino característico de iodofórmio ($\text{CHI}_3$, ponto de fusão $119^\\circ\\text{C}$) quando a substância analisada possui em sua estrutura um grupo metilcarbonila ($\text{CH}_3-\text{CO}-$) ou um grupo secundário oxidável ($\text{CH}_3-\text{CH(OH)}-$). Dentre os seguintes compostos, o único que produz teste do iodofórmio positivo é:",
            [
                "Etanol ($\text{CH}_3-\\text{CH}_2\\text{OH}$).",
                "Metanol ($\text{CH}_3\\text{OH}$).",
                "Pentan-3-ona ($\text{CH}_3\\text{CH}_2-\\text{CO}-\\text{CH}_2\\text{CH}_3$).",
                "Benzaldeído ($\text{C}_6\\text{H}_5\\text{CHO}$).",
                "Éter dietílico ($\text{CH}_3\\text{CH}_2-\\text{O}-\\text{CH}_2\\text{CH}_3$)."
            ],
            "A",
            "- **Etapa 1:** Requisitos estruturais da reação do iodofórmio: O substrato deve possuir o grupo $\text{CH}_3-\text{CO}-$ (metilcetona) ou $\text{CH}_3-\text{CH(OH)}-$ (que é oxidado *in situ* a $\text{CH}_3-\text{CO}-$ pelo iodo em meio básico).\\n- **Etapa 2:** Análise das alternativas: O etanol ($\text{CH}_3-\text{CH}_2\text{OH}$) possui o grupo $\text{CH}_3-\text{CH(OH)}-\text{H}$, sendo o único álcool primário capaz de sofrer oxidação a acetaldeído e fornecer teste positivo com precipitação de $\text{CHI}_3$. Metanol, pentan-3-ona, benzaldeído e éter não contêm o fragmento metilcarbonila."
        ),
        # q58
        (
            "O hidroxi-hidroquinona ($1,2,4$-tri-hidroxibenzeno, $\text{C}_6\\text{H}_6\\text{O}_3$) é um metabólito intermediário da biodegradação aeróbica de poluentes clorofenólicos. Sabendo que todos os átomos de oxigênio estão sob a forma de grupos fenólicos, qual a massa de hidróxido de sódio ($\text{NaOH}$, massa molar $40,0\\,\\text{g/mol}$) estequiometricamente necessária para neutralizar completamente $25,2\\,\\text{g}$ desse polifenol (massa molar $= 126\\,\\text{g/mol}$)?",
            [
                "24,0 gramas de $\\text{NaOH}$",
                "12,0 gramas de $\\text{NaOH}$",
                "8,00 gramas de $\\text{NaOH}$",
                "36,0 gramas de $\\text{NaOH}$",
                "40,0 gramas de $\\text{NaOH}$"
            ],
            "A",
            "- **Etapa 1:** Relação estequiométrica de neutralização: Cada grupo fenol possui hidrogênio ionizável que reage com 1 mol de base forte: $\\text{Ar(OH)}_3 + 3\\,\\text{NaOH} \\to \\text{Ar(ONa)}_3 + 3\\,\\text{H}_2\\text{O}$. A proporção molar é de 1 mol de trifenol para 3 mols de $\\text{NaOH}$.\\n- **Etapa 2:** Cálculo estequiométrico: Número de mols do polifenol: $n = 25,2\\,\\text{g} / 126\\,\\text{g/mol} = 0,20\\,\\text{mol}$. Mols de $\\text{NaOH}$ necessários: $n_{\\text{NaOH}} = 3 \\times 0,20 = 0,60\\,\\text{mol}$. Massa de $\\text{NaOH}$: $m = 0,60\\,\\text{mol} \\times 40,0\\,\\text{g/mol} = 24,0\\,\\text{g}$."
        ),
        # q59
        (
            "Em relação ao hidrocarboneto aromático oxigenado cresol (metilfenol), existem três isômeros de posição: orto-cresol, meta-cresol e para-cresol. Se uma mistura contendo 1 mol de cada um dos três cresóis for submetida à reação com excesso de sódio metálico ($\text{Na}^0$), qual o volume de gás hidrogênio ($\text{H}_2$) liberado nas CNTP?",
            [
                "33,6 litros de $\\text{H}_2$",
                "22,4 litros de $\\text{H}_2$",
                "11,2 litros de $\\text{H}_2$",
                "67,2 litros de $\\text{H}_2$",
                "44,8 litros de $\\text{H}_2$"
            ],
            "A",
            "- **Etapa 1:** Estequiometria da reação com sódio: Cada molécula de cresol possui uma hidroxila fenólica ácida que reage com sódio liberando meio mol de $\\text{H}_2$: $\\text{Ar}-\\text{OH} + \\text{Na} \\to \\text{Ar}-\\text{ONa} + \\frac{1}{2}\\,\\text{H}_2(g)$.\\n- **Etapa 2:** Total de mols e volume nas CNTP: Como há 1 mol de orto, 1 mol de meta e 1 mol de para-cresol, temos um total de 3 mols de grupos hidroxila. Mols de $\\text{H}_2$ formados: $n_{\\text{H}_2} = 3 \\times 0,5 = 1,5\\,\\text{mols}$. Nas CNTP ($22,4\\,\\text{L/mol}$): $V = 1,5 \\times 22,4 = 33,6\\,\\text{litros}$ de $\\text{H}_2$."
        ),
        # q60
        (
            "O composto quinidrona é um complexo molecular verde-escuro formado pela associação equimolar em transferência de carga entre a hidroquinona ($1,4$-di-hidroxibenzeno, $\text{C}_6\\text{H}_6\\text{O}_2$) e a para-benzoquinona ($\text{C}_6\\text{H}_4\\text{O}_2$). Em relação ao estado de oxidação médio dos átomos de carbono dos anéis e às forças que sustentam o complexo:",
            [
                "O número de oxidação médio do carbono passa de $0$ na hidroquinona para $+0,67$ na para-benzoquinona; o complexo é estabilizado por ligações de hidrogênio e sobreposição de orbitais pi com transferência de carga doador-aceitador.",
                "A quinidrona é uma molécula iônica de retículo cúbico idêntico ao cloreto de sódio.",
                "A benzoquinona é um hidrocarboneto parafínico totalmente saturado.",
                "Ocorre a quebra irreversível dos anéis com liberação de monóxido de carbono e ozônio.",
                "Os carbonos da hidroquinona possuem carga estática $+4$ idêntica à do dióxido de carbono."
            ],
            "A",
            "- **Etapa 1:** Cálculo do Nox médio do carbono: Na hidroquinona ($\text{C}_6\text{H}_6\\text{O}_2$): $6(x) + 6(+1) + 2(-2) = 0 \\implies 6x + 2 = 0 \\implies x = -1/3 \\approx -0,33$. Na para-benzoquinona ($\text{C}_6\text{H}_4\\text{O}_2$): $6(x) + 4(+1) + 2(-2) = 0 \\implies 6x = 0 \\implies x = 0$. Há uma perda formal de 2 elétrons no anel na oxidação de hidroquinona a benzoquinona.\\n- **Etapa 2:** Interações intermoleculares: O complexo quinidrona une uma molécula rica em elétrons $\pi$ (hidroquinona, doadora de elétrons) a uma molécula deficiente em elétrons $\pi$ (benzoquinona, receptora com carbonilas fortemente retiradoras). O empilhamento paralelo $\pi-\\pi$ e as pontes de hidrogênio $\text{O}-\text{H}\\cdots\\text{O}=\text{C}$ formam um complexo de transferência de carga profundamente corado (utilizado no eletrodo de quinidrona para medição de pH)."
        )
    ]

    corpo = cabecalho
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_basicas, 1):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT104 | dificuldade: basico | objeto: Funcoes Oxigenadas Alcoois Enols Fenois Eteres Aldeidos e Cetonas -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Intermediário\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_intermediarias, 21):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: intermediario | objeto: Funcoes Oxigenadas Alcoois Enols Fenois Eteres Aldeidos e Cetonas -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Difícil\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_dificeis, 41):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT307 | dificuldade: dificil | objeto: Funcoes Oxigenadas Alcoois Enols Fenois Eteres Aldeidos e Cetonas -->\n"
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
    
    target = "content/medio/3-serie/quimica/cap-03-funcoes-oxigenadas-alcoois-carbonilados/ebooks/funcoes-oxigenadas-alcoois-carbonilados-exercicios.md"
    cmd = f'python validador_educamob.py temp_draft.md "{target}"'
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
    
    if res.returncode == 0:
        print(f"Capítulo 03 (3ª Série) homologado com sucesso em: {target}")
    else:
        print(f"ERRO ao validar e homologar Capítulo 03! Código de retorno: {res.returncode}")
        exit(res.returncode)

if __name__ == "__main__":
    main()
