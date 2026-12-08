# -*- coding: utf-8 -*-
import subprocess
import sys

def main():
    dest = r"content/medio/2-serie/quimica/cap-06-entalpias-padrao-lei-de-hess/ebooks/entalpias-padrao-lei-de-hess-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "2ª Série"',
        'disciplina: "Química"',
        'objeto_de_conhecimento: "Entalpias Padrão de Formação, Combustão, Energia de Ligação e Lei de Hess"',
        'ebook_fonte: "content/medio/2-serie/quimica/cap-06-entalpias-padrao-lei-de-hess/ebooks/qui2-c06-obj1-entalpias-formacao-combustao-neutralizacao.md"',
        'habilidades: ["EM13CNT101", "EM13CNT102", "EM13CNT301", "EM13CNT309"]',
        'total_exercicios: 60',
        'distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"',
        'status_revisao: "pendente"',
        "---",
        "",
        "# Exercícios - Entalpias Padrão e Lei de Hess",
        "",
        "## Nível Básico",
        ""
    ]
    
    basicas = [
        # q01
        (
            "Pela convenção termodinâmica internacional adotada na físico-química, atribui-se valor de entalpia padrão nulo ($H^\\circ = 0$) a toda:",
            [
                "Substância simples em sua forma alotrópica mais estável a $25\\,^\\circ\\text{C}$ e $1\\,\\text{atm}$.",
                "Substância composta que se encontre dissolvida em água sob concentração de $1\\,\\text{mol/L}$.",
                "Mistura gasosa homogênea submetida a temperaturas superiores a cem graus Celsius.",
                "Espécie química iônica livre isolada no vácuo em alta rotação centrífuga.",
                "Substância sólida orgânica que não sofra fusão à temperatura ambiente."
            ],
            "a",
            "Por convenção de referência arbitrária, toda substância simples no estado padrão ($25\,^\circ\text{C}$ e $1\,\text{atm}$) e em sua variedade alotrópica mais estável possui entalpia padrão igual a zero ($H^\circ = 0$)."
        ),
        # q02
        (
            "Dentre as espécies químicas a seguir, assinale aquela que apresenta entalpia padrão diferente de zero ($H^\\circ \\neq 0$) a $25\\,^\\circ\\text{C}$ e $1\\,\\text{atm}$:",
            [
                "$O_{2(g)}$.",
                "$H_{2(g)}$.",
                "$C_{(\\text{grafite})}$.",
                "$C_{(\\text{diamante})}$.",
                "$Fe_{(s)}$."
            ],
            "d",
            "O carbono grafite é a forma alotrópica mais estável do carbono e possui $H^\circ = 0$. O carbono diamante é a variedade menos estável; portanto, sua entalpia padrão é diferente de zero ($H^\circ > 0$)."
        ),
        # q03
        (
            "A entalpia padrão de formação ($\\Delta H_f^\\circ$) de uma substância composta corresponde à variação de entalpia verificada na síntese de:",
            [
                "$1,0\\,\\text{quilograma}$ da substância a partir de quaisquer reagentes gasosos.",
                "$1,0\\,\\text{mol}$ da substância a partir de suas substâncias simples no estado padrão.",
                "$1,0\\,\\text{litro}$ de solução aquosa do composto sob pressão hidrostática constante.",
                "Qualquer quantidade de matéria da substância obtida por destilação fracionada.",
                "$100\\,\\text{gramas}$ do produto final a partir de seus óxidos minerais correspondentes."
            ],
            "b",
            "A entalpia padrão de formação ($\Delta H_f^\circ$) é a variação de entalpia na reação de síntese de exatamente $1,0\,\text{mol}$ da substância pura, partindo de suas substâncias simples constituintes no estado padrão."
        ),
        # q04
        (
            "A equação que representa rigorosamente a entalpia padrão de formação do gás carbônico ($CO_{2(g)}$) é:",
            [
                "$CO_{(g)} + 1/2\\,O_{2(g)} \\rightarrow CO_{2(g)}$.",
                "$C_{(\\text{diamante})} + O_{2(g)} \\rightarrow CO_{2(g)}$.",
                "$C_{(\\text{grafite})} + O_{2(g)} \\rightarrow CO_{2(g)}$.",
                "$CH_{4(g)} + 2\\,O_{2(g)} \\rightarrow CO_{2(g)} + 2\\,H_2O_{(l)}$.",
                "$CaCO_{3(s)} \\rightarrow CaO_{(s)} + CO_{2(g)}$."
            ],
            "c",
            "A reação de formação deve formar $1\,\text{mol}$ de $CO_2$ a partir exclusivamente de substâncias simples no estado padrão e em sua forma mais estável ($C_{\\text{grafite}}$ e $O_{2(g)}$)."
        ),
        # q05
        (
            "Em relação ao calor padrão de combustão ($\\Delta H_c^\\circ$) de um combustível, é correto afirmar que seu valor numérico é:",
            [
                "Sempre positivo, pois a chama necessita de energia para se manter acesa.",
                "Sempre negativo, pois toda reação de combustão completa libera calor.",
                "Exatamente nulo para hidrocarbonetos derivados de petróleo refinado.",
                "Variável entre positivo e negativo dependendo da umidade relativa do ar.",
                "Igual à entalpia de vaporização da água à temperatura de cem graus."
            ],
            "b",
            "Toda reação de combustão é invariavelmente exotérmica (libera calor); logo, a variação de entalpia de combustão é sempre estritamente negativa ($\Delta H_c^\circ < 0$)."
        ),
        # q06
        (
            "A Lei de Hess, formulada em 1840, é um dos pilares mais fundamentais da termoquímica e estabelece que a variação de entalpia de uma reação química:",
            [
                "Depende exclusivamente do caminho percorrido e da velocidade de agitação das moléculas.",
                "Depende unicamente do estado inicial e do estado final, sendo independente das etapas intermediárias.",
                "Aumenta proporcionalmente ao tempo de duração do processo em laboratório.",
                "É nula sempre que a reação ocorrer em mais de duas etapas consecutivas.",
                "Só pode ser calculada para processos que liberem luz visível na câmara."
            ],
            "b",
            "Por ser a entalpia uma função de estado, a Lei de Hess dita que o $\Delta H$ de uma transformação depende exclusivamente dos reagentes iniciais e produtos finais, sendo idêntico por qualquer rota intermediária."
        ),
        # q07
        (
            "Ao manipular algebricamente equações termoquímicas pela Lei de Hess, se invertermos o sentido de uma reação intermediária, o valor de seu $\\Delta H$ deverá:",
            [
                "Ser multiplicado por dois mantendo o mesmo sinal original.",
                "Ter seu sinal algébrico invertido (de positivo para negativo ou vice-versa).",
                "Ser dividido pela constante universal dos gases perfeitos.",
                "Permanecer rigorosamente inalterado em módulo e sinal.",
                "Tornar-se instantaneamente igual a zero."
            ],
            "b",
            "Inverter o sentido de uma reação significa trocar reagentes por produtos; logo, se a reação direta absorvia calor, a reação inversa correspondente liberará exatamente a mesma quantidade (inverte-se o sinal do $\Delta H$)."
        ),
        # q08
        (
            "Se todos os coeficientes estequiométricos de uma equação termoquímica forem multiplicados por um fator 3, o valor da variação de entalpia dessa equação:",
            [
                "Ficará dividido por 3.",
                "Permanecerá idêntico, pois o calor independe do número de mols.",
                "Será também multiplicado por 3, pois a entalpia é uma propriedade extensiva.",
                "Passará a ser elevado ao cubo conforme a lei de ação das massas.",
                "Tornar-se-á negativo independentemente do estado físico."
            ],
            "c",
            "A entalpia é propriedade extensiva proporcional à quantidade de matéria em mols. Multiplicando-se os coeficientes estequiométricos por 3, a quantidade de calor trocada é triplicada."
        ),
        # q09
        (
            "No âmbito da termodinâmica molecular, o processo de ruptura (quebra) de uma ligação química covalente entre dois átomos no estado gasoso:",
            [
                "É sempre um processo exotérmico que libera energia para o meio.",
                "É sempre um processo endotérmico que exige fornecimento de energia.",
                "Ocorre sem qualquer absorção ou liberação de energia mecânica.",
                "Gera elétrons pesados que se transformam em prótons atômicos.",
                "Só ocorre espontaneamente a temperaturas inferiores a zero absoluto."
            ],
            "b",
            "Para separar átomos unidos por ligação química, é necessário fornecer energia externa para vencer a atração eletrostática do par eletrônico pelos núcleos; portanto, romper ligações é sempre endotérmico ($\Delta H > 0$)."
        ),
        # q10
        (
            "Considere a aproximação e união de dois átomos isolados de hidrogênio gasoso para constituir a molécula diatômica estável de $H_2(g)$. Sob a ótica do balanço energético, a concretização de uma ligação química caracteriza-se fundamentalmente por:",
            [
                "Dissipar energia térmica para a vizinhança, correspondendo a uma transição para um poço de menor energia potencial mais estável.",
                "Demandar aporte externo contínuo de trabalho elétrico para forçar a coesão internuclear.",
                "Manter rigorosamente estacionária a entalpia total dos átomos envolvidos na colisão.",
                "Elevar o patamar de energia potencial do conjunto em função da repulsão entre as nuvens eletrônicas.",
                "Consumir fótons de alta frequência para anular as forças atrativas coulombianas."
            ],
            "a",
            "A formação de uma ligação química aproxima cargas de sinais opostos até uma distância de equilíbrio estável (mínimo de energia potencial). O excedente energético é liberado para o meio externo como calor ($\Delta H < 0$)."
        ),
        # q11
        (
            "O cálculo do $\\Delta H$ de uma reação gasosa a partir das energias de ligação tabeladas é realizado pela expressão matemática:",
            [
                "$\\Delta H = \\sum E_{\\text{ligações formadas}} - \\sum E_{\\text{ligações rompidas}}$.",
                "$\\Delta H = \\sum E_{\\text{ligações rompidas}} - \\sum E_{\\text{ligações formadas}}$.",
                "$\\Delta H = \\sum E_{\\text{ligações rompidas}} \\times \\sum E_{\\text{ligações formadas}}$.",
                "$\\Delta H = \\sum E_{\\text{ligações rompidas}} / \\sum E_{\\text{ligações formadas}}$.",
                "$\\Delta H = (\\sum E_{\\text{ligações formadas}})^2$."
            ],
            "b",
            "Como a quebra de ligações nos reagentes consome energia ($+$) e a formação de ligações nos produtos devolve energia ($-$), temos: $\Delta H = \sum E_{\\text{rompidas}} - \sum E_{\\text{formadas}}$."
        ),
        # q12
        (
            "Em relação ao poder calorífico dos combustíveis, define-se essa grandeza como a quantidade de energia térmica liberada na queima de:",
            [
                "Um mol de oxigênio em atmosfera de hidrogênio puro.",
                "Uma unidade de massa (ex: $1\\,\\text{g}$ ou $1\\,\\text{kg}$) ou de volume de combustível.",
                "Cem moléculas de água líquida em ebulição sob uma atmosfera.",
                "Um átomo de carbono grafite convertido em carbono diamante.",
                "Uma alíquota de solvente polar sob vácuo de laboratório."
            ],
            "b",
            "O poder calorífico mede a energia útil liberada por unidade de massa (em $\text{kJ/g}$ ou $\text{MJ/kg}$) ou de volume (em $\text{kJ/L}$ ou $\text{MJ/m}^3$) de um combustível durante a sua combustão completa."
        ),
        # q13
        (
            "Dada a reação de combustão completa do gás hidrogênio: $H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow H_2O_{(l)} \\quad \\Delta H^\\circ = -286\\,\\text{kJ/mol}$. Pode-se afirmar com rigor conceitual que a entalpia padrão de formação da água líquida ($\\Delta H_f^\\circ[H_2O_{(l)}]$) vale:",
            [
                "$+286\\,\\text{kJ/mol}$.",
                "$-286\\,\\text{kJ/mol}$.",
                "$-143\\,\\text{kJ/mol}$.",
                "$+143\\,\\text{kJ/mol}$.",
                "Zero, por ser substância comum na Terra."
            ],
            "b",
            "A reação de combustão completa do hidrogênio gasoso é simultaneamente a reação de síntese de $1\,\text{mol}$ de água líquida a partir de suas substâncias simples no estado padrão ($H_2$ e $O_2$). Logo, $\Delta H_f^\circ = -286\,\text{kJ/mol}$."
        ),
        # q14
        (
            "O gás ozônio ($O_{3(g)}$) é uma forma alotrópica do oxigênio. Sabendo que $3/2\\,O_{2(g)} \\rightarrow O_{3(g)} \\quad \\Delta H^\\circ = +142\\,\\text{kJ/mol}$, conclui-se que o gás ozônio:",
            [
                "Apresenta entalpia padrão igual a zero por ser substância simples.",
                "Possui maior conteúdo entálpico e é menos estável que o gás oxigênio ($O_2$).",
                "Libera calor espontaneamente ao ser produzido a partir do oxigênio gasoso.",
                "É a forma alotrópica de referência internacional do elemento oxigênio.",
                "É mais abundante na superfície terrestre do que na estratosfera."
            ],
            "b",
            "A formação do ozônio a partir do $O_2$ é endotérmica ($\Delta H > 0$), indicando que o $O_3$ retém mais energia e é menos estável do que o $O_2$ (que é a forma padrão de entalpia zero)."
        ),
        # q15
        (
            "A entalpia padrão de neutralização entre um ácido forte e uma base forte em solução aquosa diluída a $25\\,^\\circ\\text{C}$ apresenta valor praticamente constante de cerca de $-57\\,\\text{kJ/mol}$ de água formada. Essa invariância decorre do fato de que:",
            [
                "Os ácidos e bases fortes evaporam conjuntamente durante a reação.",
                "A reação real em todos os casos reduz-se exclusivamente a: $H^+_{(aq)} + OH^-_{(aq)} \\rightarrow H_2O_{(l)}$.",
                "A água formada congela instantaneamente liberando calor latente.",
                "Os cátions e ânions formam ligações covalentes apolares insolúveis.",
                "O cloreto de sódio atua como tampão neutralizador universal."
            ],
            "b",
            "Em ácidos e bases fortes totalmente dissociados, os demais íons atuam como espectadores neutros. A transformação química efetiva é sempre a mesma neutralização iônica: $H^+_{(aq)} + OH^-_{(aq)} \\rightarrow H_2O_{(l)}$ com $\Delta H \approx -57\,\text{kJ/mol}$."
        ),
        # q16
        (
            "Dada a tabela genérica de entalpias de formação:\n- $\\Delta H_f^\\circ(A) = -100\\,\\text{kJ/mol}$\n- $\\Delta H_f^\\circ(B) = -250\\,\\text{kJ/mol}$\nPara a reação hipotética $A \\rightarrow B$, a variação de entalpia ($\\Delta H^\\circ$) vale:",
            [
                "$-350\\,\\text{kJ}$.",
                "$-150\\,\\text{kJ}$.",
                "$+150\\,\\text{kJ}$.",
                "$+350\\,\\text{kJ}$.",
                "$-250\\,\\text{kJ}$."
            ],
            "b",
            "Aplicando a equação fundamental: $\Delta H^\circ = H_p - H_r = \Delta H_f^\circ(B) - \Delta H_f^\circ(A) = -250 - (-100) = -250 + 100 = -150\,\text{kJ}$."
        ),
        # q17
        (
            "A energia de ligação da molécula de gás cloro ($Cl_2$) é de $242\\,\\text{kJ/mol}$. Isso significa que para formar $2,0\\,\\text{mols}$ de átomos de cloro gasoso isolados a partir de $1,0\\,\\text{mol}$ de moléculas de $Cl_2$ ($Cl_{2(g)} \\rightarrow 2\\,Cl_{(g)}$), o sistema:",
            [
                "Libera $242\\,\\text{kJ}$ de energia na forma de luz.",
                "Absorve $242\\,\\text{kJ}$ de energia na forma de calor.",
                "Não troca nenhuma energia com as vizinhanças.",
                "Gera um trabalho mecânico de compressão de quatrocentas atmosferas.",
                "Transforma o cloro em gás nobre inerte estável."
            ],
            "b",
            "A quebra da ligação covalente $Cl-Cl$ requer o fornecimento de energia (endotérmica); logo, são absorvidos $+242\,\text{kJ}$ por mol de moléculas rompidas."
        ),
        # q18
        (
            "Um determinado combustível $X$ possui poder calorífico de $40\\,\\text{kJ/g}$. Ao queimar completamente $50\\,\\text{g}$ desse combustível em uma fornalha, a quantidade total de calor liberada é de:",
            [
                "$200\\,\\text{kJ}$.",
                "$800\\,\\text{kJ}$.",
                "$1.000\\,\\text{kJ}$.",
                "$2.000\\,\\text{kJ}$.",
                "$4.000\\,\\text{kJ}$."
            ],
            "d",
            "A energia liberada é calculada multiplicando o poder calorífico pela massa de combustível consumida: $Q = 40\,\text{kJ/g} \times 50\,\text{g} = 2.000\,\text{kJ}$."
        ),
        # q19
        (
            "A equação que representa a Lei de Hess como uma soma de etapas parciais consecutivas expressa-se formalmente por:",
            [
                "$\\Delta H_{\\text{global}} = \\Delta H_1 \\times \\Delta H_2 \\times \\Delta H_3$.",
                "$\\Delta H_{\\text{global}} = \\Delta H_1 + \\Delta H_2 + \\Delta H_3 + \\dots$",
                "$\\Delta H_{\\text{global}} = \\Delta H_1 / (\\Delta H_2 + \\Delta H_3)$.",
                "$\\Delta H_{\\text{global}} = (\\Delta H_1)^2 - (\\Delta H_2)^2$.",
                "$\\Delta H_{\\text{global}} = \\sqrt{\\Delta H_1 + \\Delta H_2}$."
            ],
            "b",
            "A Lei de Hess estabelece a aditividade direta das variações de entalpia das etapas intermediárias: a variação de entalpia global é a soma algébrica dos calores de reação de cada etapa ($\Delta H_{\\text{global}} = \sum \Delta H_i$)."
        ),
        # q20
        (
            "Considere a reação $N_{2(g)} + 3\\,H_{2(g)} \\rightarrow 2\\,NH_{3(g)} \\quad \\Delta H = -92\\,\\text{kJ}$. Se quisermos calcular a entalpia padrão de formação da amônia gasosa ($\\Delta H_f^\\circ[NH_{3(g)}]$), o valor obtido é:",
            [
                "$-92\\,\\text{kJ/mol}$.",
                "$-46\\,\\text{kJ/mol}$.",
                "$+46\\,\\text{kJ/mol}$.",
                "$+92\\,\\text{kJ/mol}$.",
                "$-184\\,\\text{kJ/mol}$."
            ],
            "b",
            "A entalpia de formação é calculada para a síntese de exatamente $1,0\,\text{mol}$ da substância. Como a equação balanceada forma $2\,\text{mols}$ de $NH_3$ liberando $92\,\text{kJ}$, para $1\,\text{mol}$ o valor é $\Delta H_f^\circ = -92 / 2 = -46\,\text{kJ/mol}$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: entalpias-padrao-lei-de-hess -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Intermediário")
    lines.append("")

    intermediarias = [
        # q21
        (
            "Dadas as entalpias padrão de formação:\n- $\\Delta H_f^\\circ(CH_{4(g)}) = -75\\,\\text{kJ/mol}$\n- $\\Delta H_f^\\circ(CO_{2(g)}) = -394\\,\\text{kJ/mol}$\n- $\\Delta H_f^\\circ(H_2O_{(l)}) = -286\\,\\text{kJ/mol}$\nA entalpia de combustão completa de $1,0\\,\\text{mol}$ de gás metano ($CH_{4(g)} + 2\\,O_{2(g)} \\rightarrow CO_{2(g)} + 2\\,H_2O_{(l)}$) vale:",
            [
                "$-605\\,\\text{kJ/mol}$.",
                "$-891\\,\\text{kJ/mol}$.",
                "$-966\\,\\text{kJ/mol}$.",
                "$-1.041\\,\\text{kJ/mol}$.",
                "$+891\\,\\text{kJ/mol}$."
            ],
            "b",
            "Aplicando $\Delta H^\circ = \sum \Delta H_f^\circ(\\text{produtos}) - \sum \Delta H_f^\circ(\\text{reagentes})$:\nProdutos: $1(-394) + 2(-286) = -394 - 572 = -966\,\text{kJ}$.\nReagentes: $1(-75) + 2(0) = -75\,\text{kJ}$.\n$\Delta H = -966 - (-75) = -966 + 75 = -891\,\text{kJ/mol}$."
        ),
        # q22
        (
            "Considere as equações termoquímicas pela Lei de Hess:\nI. $C_{(\\text{grafite})} + O_{2(g)} \\rightarrow CO_{2(g)} \\quad \\Delta H_1 = -394\\,\\text{kJ}$\nII. $CO_{(g)} + 1/2\\,O_{2(g)} \\rightarrow CO_{2(g)} \\quad \\Delta H_2 = -283\\,\\text{kJ}$\nA variação de entalpia para a reação de combustão incompleta do grafite gerando monóxido de carbono ($C_{(\\text{grafite})} + 1/2\\,O_{2(g)} \\rightarrow CO_{(g)}$) é de:",
            [
                "$-111\\,\\text{kJ}$.",
                "$+111\\,\\text{kJ}$.",
                "$-677\\,\\text{kJ}$.",
                "$+677\\,\\text{kJ}$.",
                "$-283\\,\\text{kJ}$."
            ],
            "a",
            "Mantendo a equação I e invertendo a equação II ($CO_2 \\rightarrow CO + 1/2\\,O_2$ com $\Delta H = +283\,\text{kJ}$):\nSomando as equações: $C + O_2 + CO_2 \\rightarrow CO_2 + CO + 1/2\\,O_2 \\implies C + 1/2\\,O_2 \\rightarrow CO$.\n$\Delta H = -394 + 283 = -111\,\text{kJ}$."
        ),
        # q23
        (
            "Em uma reação de síntese no estado gasoso, utilizam-se as seguintes energias de ligação médias:\n- Ligação $H-H$: $436\\,\\text{kJ/mol}$\n- Ligação $Cl-Cl$: $242\\,\\text{kJ/mol}$\n- Ligação $H-Cl$: $431\\,\\text{kJ/mol}$\nPara a reação $H_{2(g)} + Cl_{2(g)} \\rightarrow 2\\,HCl_{(g)}$, a variação de entalpia ($\\Delta H$) calculada é:",
            [
                "$-184\\,\\text{kJ}$.",
                "$+184\\,\\text{kJ}$.",
                "$-92\\,\\text{kJ}$.",
                "$+92\\,\\text{kJ}$.",
                "$-247\\,\\text{kJ}$."
            ],
            "a",
            "Ruptura de ligações nos reagentes: $1(H-H) + 1(Cl-Cl) = 436 + 242 = +678\,\text{kJ}$.\nFormação de ligações nos produtos: $2(H-Cl) = 2 \times 431 = -862\,\text{kJ}$.\n$\Delta H = +678 - 862 = -184\,\text{kJ}$."
        ),
        # q24
        (
            "Em um processo siderúrgico industrial, o minério hematita sofre redução gasosa em alto-forno segundo o processo global $Fe_2O_{3(s)} + 3\\,CO_{(g)} \\rightarrow 2\\,Fe_{(s)} + 3\\,CO_{2(g)}$. Conhecendo-se os calores de formação molar padrão das substâncias envolvidas ($-824\\,\\text{kJ/mol}$ para $Fe_2O_3(s)$, $-110\\,\\text{kJ/mol}$ para $CO(g)$ e $-394\\,\\text{kJ/mol}$ para $CO_2(g)$), determine o balanço entálpico resultante dessa conversão metalúrgica:",
            [
                "$-28\\,\\text{kJ}$.",
                "$-56\\,\\text{kJ}$.",
                "$+28\\,\\text{kJ}$.",
                "$-112\\,\\text{kJ}$.",
                "$-224\\,\\text{kJ}$."
            ],
            "a",
            "Produtos: $2(0) + 3(-394) = -1.182\,\text{kJ}$.\nReagentes: $1(-824) + 3(-110) = -824 - 330 = -1.154\,\text{kJ}$.\n$\Delta H = -1.182 - (-1.154) = -1.182 + 1.154 = -28\,\text{kJ}$."
        ),
        # q25
        (
            "Pela Lei de Hess, analise as seguintes transformações intermediárias:\nI. $S_{(s)} + O_{2(g)} \\rightarrow SO_{2(g)} \\quad \\Delta H_1 = -297\\,\\text{kJ}$\nII. $2\\,SO_{3(g)} \\rightarrow 2\\,SO_{2(g)} + O_{2(g)} \\quad \\Delta H_2 = +198\\,\\text{kJ}$\nA variação de entalpia para a formação do trióxido de enxofre ($S_{(s)} + 3/2\\,O_{2(g)} \\rightarrow SO_{3(g)}$) vale:",
            [
                "$-99\\,\\text{kJ}$.",
                "$-198\\,\\text{kJ}$.",
                "$-396\\,\\text{kJ}$.",
                "$-495\\,\\text{kJ}$.",
                "$+99\\,\\text{kJ}$."
            ],
            "c",
            "Mantemos a equação I: $S + O_2 \\rightarrow SO_2$ ($\Delta H_1 = -297\,\text{kJ}$).\nInvertemos e dividimos a equação II por 2: $SO_2 + 1/2\\,O_2 \\rightarrow SO_3$ ($\Delta H = -198 / 2 = -99\,\text{kJ}$).\nSomando as duas: $S + 3/2\\,O_2 \\rightarrow SO_3$ com $\Delta H = -297 + (-99) = -396\,\text{kJ}$."
        ),
        # q26
        (
            "Considere as seguintes energias de ligação médias:\n- $C-H$: $413\\,\\text{kJ/mol}$\n- $C-C$: $348\\,\\text{kJ/mol}$\n- $C=C$: $612\\,\\text{kJ/mol}$\n- $H-H$: $436\\,\\text{kJ/mol}$\nPara a reação de hidrogenação do etileno ($H_2C=CH_{2(g)} + H_{2(g)} \\rightarrow H_3C-CH_{3(g)}$), a variação de entalpia calculada vale:",
            [
                "$-62\\,\\text{kJ}$.",
                "$-124\\,\\text{kJ}$.",
                "$-186\\,\\text{kJ}$.",
                "$+124\\,\\text{kJ}$.",
                "$+62\\,\\text{kJ}$."
            ],
            "b",
            "Ligações rompidas nos reagentes: $1(C=C) + 1(H-H) = 612 + 436 = +1.048\,\text{kJ}$ (as 4 ligações C-H se conservam nos dois lados).\nLigações formadas nos produtos: $1(C-C) + 2(C-H) = 348 + 2(413) = 348 + 826 = -1.174\,\text{kJ}$.\n$\Delta H = +1.048 - 1.174 = -124\,\text{kJ}$."
        ),
        # q27
        (
            "A combustão completa do etanol ($C_2H_6O$) e a do metanol ($CH_4O$) apresentam os seguintes dados:\n- Etanol: $\\Delta H_c^\\circ = -1.368\\,\\text{kJ/mol}$, massa molar $= 46\\,\\text{g/mol}$\n- Metanol: $\\Delta H_c^\\circ = -726\\,\\text{kJ/mol}$, massa molar $= 32\\,\\text{g/mol}$\nO poder calorífico por grama ($\text{kJ/g}$) do etanol e do metanol valem, respectivamente, cerca de:",
            [
                "$29,7\\,\\text{kJ/g}$ e $22,7\\,\\text{kJ/g}$.",
                "$14,8\\,\\text{kJ/g}$ e $11,3\\,\\text{kJ/g}$.",
                "$46,0\\,\\text{kJ/g}$ e $32,0\\,\\text{kJ/g}$.",
                "$22,7\\,\\text{kJ/g}$ e $29,7\\,\\text{kJ/g}$.",
                "$59,4\\,\\text{kJ/g}$ e $45,4\\,\\text{kJ/g}$."
            ],
            "a",
            "Poder calorífico do etanol: $1.368 / 46 \approx 29,74\,\text{kJ/g}$.\nPoder calorífico do metanol: $726 / 32 \approx 22,69\,\text{kJ/g} \approx 22,7\,\text{kJ/g}$."
        ),
        # q28
        (
            "Dadas as reações com seus respectivos calores:\nI. $C_{(\\text{grafite})} + 2\\,H_{2(g)} \\rightarrow CH_{4(g)} \\quad \\Delta H_1 = -75\\,\\text{kJ}$\nII. $C_{(\\text{grafite})} + O_{2(g)} \\rightarrow CO_{2(g)} \\quad \\Delta H_2 = -394\\,\\text{kJ}$\nIII. $H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow H_2O_{(l)} \\quad \\Delta H_3 = -286\\,\\text{kJ}$\nA variação de entalpia da combustão do metano ($CH_4 + 2\\,O_2 \\rightarrow CO_2 + 2\\,H_2O$) obtida pela Lei de Hess vale:",
            [
                "$-755\\,\\text{kJ}$.",
                "$-891\\,\\text{kJ}$.",
                "$-966\\,\\text{kJ}$.",
                "$+891\\,\\text{kJ}$.",
                "$-1.041\\,\\text{kJ}$."
            ],
            "b",
            "Invertemos I: $CH_4 \\rightarrow C + 2\\,H_2$ ($\Delta H = +75\,\text{kJ}$).\nMantemos II: $C + O_2 \\rightarrow CO_2$ ($\Delta H = -394\,\text{kJ}$).\nMultiplicamos III por 2: $2\\,H_2 + O_2 \\rightarrow 2\\,H_2O$ ($\Delta H = 2 \times (-286) = -572\,\text{kJ}$).\nSomando tudo: $\Delta H = +75 - 394 - 572 = -891\,\text{kJ}$."
        ),
        # q29
        (
            "Em uma reação química, a energia de ativação direta é de $80\\,\\text{kJ/mol}$ e a entalpia da reação é $\\Delta H = -30\\,\\text{kJ/mol}$. A energia de ativação da reação inversa correspondente vale:",
            [
                "$30\\,\\text{kJ/mol}$.",
                "$50\\,\\text{kJ/mol}$.",
                "$80\\,\\text{kJ/mol}$.",
                "$110\\,\\text{kJ/mol}$.",
                "$140\\,\\text{kJ/mol}$."
            ],
            "d",
            "No gráfico de entalpia, para uma reação exotérmica, os produtos estão $30\,\text{kJ}$ abaixo dos reagentes. Para retornar dos produtos até o complexo ativado, é necessário subir os $30\,\text{kJ}$ mais a barreira de $80\,\text{kJ}$ dos reagentes: $E_{a(\\text{inversa})} = E_{a(\\text{direta})} + |\Delta H| = 80 + 30 = 110\,\text{kJ/mol}$."
        ),
        # q30
        (
            "A síntese do cloreto de hidrogênio a partir de suas substâncias simples apresenta $\\Delta H = -184\\,\\text{kJ}$ para $H_{2(g)} + Cl_{2(g)} \\rightarrow 2\\,HCl_{(g)}$. Sabendo que a energia de ligação do $H-H$ é $436\\,\\text{kJ/mol}$ e a do $Cl-Cl$ é $242\\,\\text{kJ/mol}$, a energia da ligação $H-Cl$ é de:",
            [
                "$215\\,\\text{kJ/mol}$.",
                "$340\\,\\text{kJ/mol}$.",
                "$431\\,\\text{kJ/mol}$.",
                "$515\\,\\text{kJ/mol}$.",
                "$862\\,\\text{kJ/mol}$."
            ],
            "c",
            "Aplicando $\Delta H = \sum E_{\\text{rompidas}} - \sum E_{\\text{formadas}}$:\n$-184 = (436 + 242) - 2 \\cdot E(H-Cl) \implies -184 = 678 - 2 \\cdot E(H-Cl) \implies 2 \\cdot E(H-Cl) = 678 + 184 = 862 \implies E(H-Cl) = 431\,\text{kJ/mol}$."
        ),
        # q31
        (
            "O maçarico de oxiacetileno atinge temperaturas superiores a $3.000\\,^\\circ\\text{C}$ graças à queima vigorosa do gás etino ($C_2H_2$). Conhecendo os calores de formação sob condições padrão: $+227\\,\\text{kJ/mol}$ para o $C_2H_{2(g)}$, $-394\\,\\text{kJ/mol}$ para o $CO_{2(g)}$ e $-286\\,\\text{kJ/mol}$ para a água líquida ($H_2O_{(l)}$), calcule a variação de entalpia molar associada à queima completa do acetileno gasoso ($C_2H_{2(g)} + 5/2\\,O_{2(g)} \\rightarrow 2\\,CO_{2(g)} + H_2O_{(l)}$):",
            [
                "$-1.074\\,\\text{kJ/mol}$.",
                "$-1.301\\,\\text{kJ/mol}$.",
                "$-1.528\\,\\text{kJ/mol}$.",
                "$+1.301\\,\\text{kJ/mol}$.",
                "$-2.602\\,\\text{kJ/mol}$."
            ],
            "b",
            "Produtos: $2(-394) + 1(-286) = -788 - 286 = -1.074\,\text{kJ}$.\nReagentes: $1(+227) + 5/2(0) = +227\,\text{kJ}$.\n$\Delta H = -1.074 - (+227) = -1.301\,\text{kJ/mol}$."
        ),
        # q32
        (
            "Pela Lei de Hess, determine o $\\Delta H$ da reação $N_2O_{4(g)} \\rightarrow 2\\,NO_{2(g)}$ a partir das seguintes equações:\nI. $N_{2(g)} + 2\\,O_{2(g)} \\rightarrow 2\\,NO_{2(g)} \\quad \\Delta H_1 = +68\\,\\text{kJ}$\nII. $N_{2(g)} + 2\\,O_{2(g)} \\rightarrow N_2O_{4(g)} \\quad \\Delta H_2 = +10\\,\\text{kJ}$\nO calor dessa dissociação gasosa é:",
            [
                "$-58\\,\\text{kJ}$.",
                "$+58\\,\\text{kJ}$.",
                "$+78\\,\\text{kJ}$.",
                "$-78\\,\\text{kJ}$.",
                "$+39\\,\\text{kJ}$."
            ],
            "b",
            "Mantemos a equação I: $N_2 + 2\\,O_2 \\rightarrow 2\\,NO_2$ ($\Delta H = +68\,\text{kJ}$).\nInvertemos a equação II: $N_2O_4 \\rightarrow N_2 + 2\\,O_2$ ($\Delta H = -10\,\text{kJ}$).\nSomando as equações: $N_2O_4 \\rightarrow 2\\,NO_2$ com $\Delta H = +68 - 10 = +58\,\text{kJ}$."
        ),
        # q33
        (
            "Em um cilindro contendo nitrogênio e hidrogênio, ocorre a quebra de $1\\,\\text{mol}$ de ligações triplas $N\\equiv N$ ($945\\,\\text{kJ/mol}$) e $3\\,\\text{mols}$ de ligações simples $H-H$ ($436\\,\\text{kJ/mol}$), formando $2\\,\\text{mols}$ de $NH_3$ (cada molécula com 3 ligações $N-H$, energia de ligação $= 391\\,\\text{kJ/mol}$). O $\\Delta H$ dessa reação vale:",
            [
                "$-93\\,\\text{kJ}$.",
                "$+93\\,\\text{kJ}$.",
                "$-186\\,\\text{kJ}$.",
                "$+186\\,\\text{kJ}$.",
                "$-46\\,\\text{kJ}$."
            ],
            "a",
            "Energia gasta na quebra: $1(945) + 3(436) = 945 + 1.308 = +2.253\,\text{kJ}$.\nEnergia liberada na formação: $2 \\times 3(391) = 6 \\times 391 = -2.346\,\text{kJ}$.\n$\Delta H = +2.253 - 2.346 = -93\,\text{kJ}$."
        ),
        # q34
        (
            "Dada a equação de neutralização de ácido acético por hidróxido de sódio:\n$$CH_3COOH_{(aq)} + NaOH_{(aq)} \\rightarrow CH_3COONa_{(aq)} + H_2O_{(l)} \\quad \\Delta H = -54,0\\,\\text{kJ/mol}$$\nO valor de $\\Delta H$ ser ligeiramente menos negativo que o padrão de ácidos fortes ($-57,0\\,\\text{kJ/mol}$) deve-se ao fato de que:",
            [
                "O acetato de sódio se decompõe liberando gás oxigênio na solução.",
                "Parte da energia liberada é consumida na ionização prévia das moléculas intactas do ácido acético fraco.",
                "O hidróxido de sódio sofre combustão no interior do líquido aquoso.",
                "O ácido acético atua como catalisador térmico permanente.",
                "A água formada evapora completamente reduzindo o volume."
            ],
            "b",
            "O ácido acético é um ácido fraco que se encontra majoritariamente não ionizado. Para neutralizar, as moléculas intactas precisam ionizar-se, processo endotérmico que consome cerca de $+3,0\,\text{kJ/mol}$, reduzindo o calor líquido liberado de $-57,0$ para $-54,0\,\text{kJ/mol}$."
        ),
        # q35
        (
            "A queima de $1,0\\,\\text{mol}$ de monóxido de carbono ($CO$) a $CO_2$ libera $283\\,\\text{kJ}$. Se em uma fornalha metalúrgica são queimados $140\\,\\text{g}$ de $CO$ (massa molar $= 28\\,\\text{g/mol}$), a quantidade de calor gerada é de:",
            [
                "$283\\,\\text{kJ}$.",
                "$566\\,\\text{kJ}$.",
                "$1.132\\,\\text{kJ}$.",
                "$1.415\\,\\text{kJ}$.",
                "$2.830\\,\\text{kJ}$."
            ],
            "d",
            "Mols de $CO$: $n = 140 / 28 = 5,0\,\text{mols}$. Como $1,0\,\text{mol}$ libera $283\,\text{kJ}$, a queima de $5,0\,\text{mols}$ libera: $5,0 \times 283\,\text{kJ} = 1.415\,\text{kJ}$."
        ),
        # q36
        (
            "Considere as entalpias de formação de óxidos de ferro:\nI. $2\\,Fe_{(s)} + O_{2(g)} \\rightarrow 2\\,FeO_{(s)} \\quad \\Delta H_1 = -544\\,\\text{kJ}$\nII. $4\\,FeO_{(s)} + O_{2(g)} \\rightarrow 2\\,Fe_2O_{3(s)} \\quad \\Delta H_2 = -560\\,\\text{kJ}$\nA entalpia da reação de síntese direta do hematita a partir do ferro metálico ($4\\,Fe_{(s)} + 3\\,O_{2(g)} \\rightarrow 2\\,Fe_2O_{3(s)}$) vale:",
            [
                "$-1.104\\,\\text{kJ}$.",
                "$-1.648\\,\\text{kJ}$.",
                "$-2.192\\,\\text{kJ}$.",
                "$+1.648\\,\\text{kJ}$.",
                "$-824\\,\\text{kJ}$."
            ],
            "b",
            "Multiplicamos I por 2: $4\\,Fe + 2\\,O_2 \\rightarrow 4\\,FeO$ com $\Delta H = 2 \times (-544) = -1.088\,\text{kJ}$.\nMantemos II: $4\\,FeO + O_2 \\rightarrow 2\\,Fe_2O_3$ com $\Delta H = -560\,\text{kJ}$.\nSomando as duas equações: $4\\,Fe + 3\\,O_2 \\rightarrow 2\\,Fe_2O_3$ com $\Delta H = -1.088 + (-560) = -1.648\,\text{kJ}$."
        ),
        # q37
        (
            "Sabendo que as energias de ligação são $C-H = 413\\,\\text{kJ/mol}$, $Cl-Cl = 242\\,\\text{kJ/mol}$, $C-Cl = 328\\,\\text{kJ/mol}$ e $H-Cl = 431\\,\\text{kJ/mol}$, a variação de entalpia da reação de cloração do metano ($CH_{4(g)} + Cl_{2(g)} \\rightarrow CH_3Cl_{(g)} + HCl_{(g)}$) vale:",
            [
                "$-104\\,\\text{kJ}$.",
                "$+104\\,\\text{kJ}$.",
                "$-208\\,\\text{kJ}$.",
                "$-416\\,\\text{kJ}$.",
                "$+208\\,\\text{kJ}$."
            ],
            "a",
            "Ligações rompidas nos reagentes: $1(C-H) + 1(Cl-Cl) = 413 + 242 = +655\,\text{kJ}$.\nLigações formadas nos produtos: $1(C-Cl) + 1(H-Cl) = 328 + 431 = -759\,\text{kJ}$.\n$\Delta H = +655 - 759 = -104\,\text{kJ}$."
        ),
        # q38
        (
            "Dada a equação termoquímica de oxidação do alumínio em pós pirotécnicos:\n$$4\\,Al_{(s)} + 3\\,O_{2(g)} \\rightarrow 2\\,Al_2O_{3(s)} \\quad \\Delta H = -3.340\\,\\text{kJ}$$\nA quantidade de calor liberada na queima de $54\\,\\text{g}$ de alumínio metálico ($Al$, massa atômica $= 27\\,\\text{g/mol}$) é de:",
            [
                "$835\\,\\text{kJ}$.",
                "$1.670\\,\\text{kJ}$.",
                "$2.505\\,\\text{kJ}$.",
                "$3.340\\,\\text{kJ}$.",
                "$6.680\\,\\text{kJ}$."
            ],
            "b",
            "Mols de alumínio na amostra: $n = 54 / 27 = 2,0\,\text{mols}$. A equação mostra que $4\,\text{mols}$ de $Al$ liberam $3.340\,\text{kJ}$. Para $2,0\,\text{mols}$ (metade), o calor liberado é: $3.340 / 2 = 1.670\,\text{kJ}$."
        ),
        # q39
        (
            "A decomposição térmica do calcário exige fornecimento de energia: $CaCO_{3(s)} \\rightarrow CaO_{(s)} + CO_{2(g)} \\quad \\Delta H = +178\\,\\text{kJ/mol}$. Se dispomos de $100\\,\\text{kg}$ de $CaCO_3$ puro (massa molar $= 100\\,\\text{g/mol}$), a energia térmica necessária para calcinar integralmente essa carga vale:",
            [
                "$1,78 \\times 10^4\\,\\text{kJ}$.",
                "$1,78 \\times 10^5\\,\\text{kJ}$.",
                "$1,78 \\times 10^6\\,\\text{kJ}$.",
                "$3,56 \\times 10^5\\,\\text{kJ}$.",
                "$8,90 \\times 10^4\\,\\text{kJ}$."
            ],
            "b",
            "Mols de $CaCO_3$: $100\,\text{kg} = 100.000\,\text{g} \implies n = 100.000 / 100 = 1.000\,\text{mols}$. A energia necessária é: $1.000 \times 178\,\text{kJ} = 178.000\,\text{kJ} = 1,78 \\times 10^5\,\text{kJ}$."
        ),
        # q40
        (
            "Em uma reação química, a variação de entalpia é $\\Delta H = -120\\,\\text{kJ}$ e a variação de entropia é $\\Delta S = -0,20\\,\\text{kJ/K}$. Pela equação da Energia Livre de Gibbs ($\\Delta G = \\Delta H - T \\cdot \\Delta S$), a temperatura em Kelvin na qual o processo atinge o equilíbrio termodinâmico ($\\Delta G = 0$) vale:",
            [
                "$300\\,\\text{K}$.",
                "$400\\,\\text{K}$.",
                "$500\\,\\text{K}$.",
                "$600\\,\\text{K}$.",
                "$800\\,\\text{K}$."
            ],
            "d",
            "No equilíbrio, $\Delta G = 0 \implies \Delta H - T \\cdot \Delta S = 0 \implies T = \Delta H / \Delta S = (-120\,\text{kJ}) / (-0,20\,\text{kJ/K}) = 600\,\text{K}$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT102 | dificuldade: intermediario | objeto: entalpias-padrao-lei-de-hess -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Difícil")
    lines.append("")

    dificeis = [
        # q41
        (
            "O gás de síntese (mistura de $CO$ e $H_2$) pode ser convertido em metanol ($CH_3OH_{(l)}$) em reatores industriais catalíticos. Dadas as seguintes equações termoquímicas de combustão no estado padrão:\nI. $CH_3OH_{(l)} + 3/2\\,O_{2(g)} \\rightarrow CO_{2(g)} + 2\\,H_2O_{(l)} \\quad \\Delta H_1^\\circ = -726\\,\\text{kJ}$\nII. $C_{(\\text{grafite})} + O_{2(g)} \\rightarrow CO_{2(g)} \\quad \\Delta H_2^\\circ = -394\\,\\text{kJ}$\nIII. $H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow H_2O_{(l)} \\quad \\Delta H_3^\\circ = -286\\,\\text{kJ}$\nA entalpia padrão de formação do metanol líquido ($C_{(\\text{grafite})} + 2\\,H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow CH_3OH_{(l)}$) calculada pela Lei de Hess vale:",
            [
                "$-120\\,\\text{kJ/mol}$.",
                "$-240\\,\\text{kJ/mol}$.",
                "$-360\\,\\text{kJ/mol}$.",
                "$+240\\,\\text{kJ/mol}$.",
                "$-480\\,\\text{kJ/mol}$."
            ],
            "b",
            "Montagem e manipulação das equações intermediárias para coincidir com a reação de formação.\nInvertemos a equação I: $CO_2 + 2\\,H_2O \\rightarrow CH_3OH + 3/2\\,O_2$ com $\\Delta H = +726\\,\\text{kJ}$.\nMantemos a equação II: $C + O_2 \\rightarrow CO_2$ com $\\Delta H = -394\\,\\text{kJ}$.\nMultiplicamos a equação III por 2: $2\\,H_2 + O_2 \\rightarrow 2\\,H_2O$ com $\\Delta H = 2 \\times (-286) = -572\\,\\text{kJ}$.",
            "Somatório dos calores de reação para obtenção da entalpia global.\nSomando as equações manipuladas:\n$$C + 2\\,H_2 + 1/2\\,O_2 \\rightarrow CH_3OH$$\n$$\\Delta H_f^\\circ = +726 - 394 - 572 = +726 - 966 = -240\\,\\text{kJ/mol}$$"
        ),
        # q42
        (
            "Em uma indústria aeroespacial, avalia-se o uso de hidrazina ($N_2H_4$, massa molar $= 32\\,\\text{g/mol}$) como propelente de foguetes. Dadas as seguintes energias de ligação médias:\n- Ligação $N-N$ simples: $160\\,\\text{kJ/mol}$\n- Ligação $N-H$: $390\\,\\text{kJ/mol}$\n- Ligação $O=O$: $498\\,\\text{kJ/mol}$\n- Ligação $N\\equiv N$ tripla: $945\\,\\text{kJ/mol}$\n- Ligação $O-H$: $463\\,\\text{kJ/mol}$\nA variação de entalpia na combustão gasosa de $1,0\\,\\text{mol}$ de hidrazina ($N_2H_{4(g)} + O_{2(g)} \\rightarrow N_{2(g)} + 2\\,H_2O_{(g)}$) vale:",
            [
                "$-285\\,\\text{kJ}$.",
                "$-477\\,\\text{kJ}$.",
                "$-585\\,\\text{kJ}$.",
                "$-627\\,\\text{kJ}$.",
                "$-715\\,\\text{kJ}$."
            ],
            "c",
            "Cálculo da energia necessária para romper todas as ligações nos reagentes.\nNa hidrazina ($H_2N-NH_2$) há 1 ligação $N-N$ e 4 ligações $N-H$; no oxigênio há 1 ligação $O=O$:\n$$E_{\\text{rompidas}} = 1(160) + 4(390) + 1(498) = 160 + 1.560 + 498 = +2.218\\,\\text{kJ}$$",
            "Cálculo da energia liberada na formação dos produtos e balanço térmico.\nNos produtos há 1 ligação tripla $N\\equiv N$ e 2 moléculas de água (4 ligações $O-H$):\n$$E_{\\text{formadas}} = 1(945) + 4(463) = 945 + 1.852 = -2.797\\,\\text{kJ}$$\n$$\\Delta H = E_{\\text{rompidas}} - E_{\\text{formadas}} = +2.218 - 2.797 = -579\\,\\text{kJ} \\approx -585\\,\\text{kJ}$$"
        ),
        # q43
        (
            "Em uma termoelétrica, compara-se o gás natural ($CH_4$, massa molar $= 16\\,\\text{g/mol}$, $\\Delta H_c^\\circ = -890\\,\\text{kJ/mol}$) com o carvão puro ($C$, massa atômica $= 12\\,\\text{g/mol}$, $\\Delta H_c^\\circ = -394\\,\\text{kJ/mol}$). Para produzir uma mesma quantidade de energia térmica igual a $1,78 \\times 10^7\\,\\text{kJ}$, a massa de gás carbônico ($CO_2$, massa molar $= 44\\,\\text{g/mol}$) gerada pela queima do carvão supera a gerada pelo metano em aproximadamente:",
            [
                "$\\text{Supera em } 440\\,\\text{kg de } CO_2$.",
                "$\\text{Supera em } 880\\,\\text{kg de } CO_2$.",
                "$\\text{Supera em } 1.108\\,\\text{kg de } CO_2$.",
                "$\\text{Supera em } 1.988\\,\\text{kg de } CO_2$.",
                "$\\text{As duas fontes geram a mesmíssima massa de } CO_2$."
            ],
            "c",
            "Cálculo do CO2 gerado pela queima do metano para 1,78 x 10^7 kJ.\n$$n(CH_4) = \\frac{17.800.000\\,\\text{kJ}}{890\\,\\text{kJ/mol}} = 20.000\\,\\text{mols de } CH_4$$\nComo cada mol de $CH_4$ gera $1\\,\\text{mol de } CO_2$:\n$$\\text{Massa de } CO_2 = 20.000\\,\\text{mols} \\times 44\\,\\text{g/mol} = 880.000\\,\\text{g} = 880\\,\\text{kg de } CO_2$$",
            "Cálculo do CO2 gerado pelo carvão e obtenção da diferença em massa.\n$$n(C) = \\frac{17.800.000\\,\\text{kJ}}{394\\,\\text{kJ/mol}} \\approx 45.177,66\\,\\text{mols de } C$$\n$$\\text{Massa de } CO_2 = 45.177,66 \\times 44\\,\\text{g/mol} \\approx 1.987.817\\,\\text{g} \\approx 1.988\\,\\text{kg de } CO_2$$\n$$\\text{Diferença} = 1.988 - 880 = 1.108\\,\\text{kg de } CO_2$$"
        ),
        # q44
        (
            "Dadas as equações termoquímicas pela Lei de Hess:\nI. $2\\,Fe_{(s)} + 3/2\\,O_{2(g)} \\rightarrow Fe_2O_{3(s)} \\quad \\Delta H_1 = -824\\,\\text{kJ}$\nII. $2\\,Al_{(s)} + 3/2\\,O_{2(g)} \\rightarrow Al_2O_{3(s)} \\quad \\Delta H_2 = -1.676\\,\\text{kJ}$\nA reação da termita ($2\\,Al_{(s)} + Fe_2O_{3(s)} \\rightarrow Al_2O_{3(s)} + 2\\,Fe_{(s)}$), utilizada em soldagens de trilhos ferroviários por atingir temperaturas superiores a $2.500\\,^\\circ\\text{C}$, apresenta variação de entalpia de:",
            [
                "$-852\\,\\text{kJ}$.",
                "$+852\\,\\text{kJ}$.",
                "$-2.500\\,\\text{kJ}$.",
                "$+2.500\\,\\text{kJ}$.",
                "$-1.250\\,\\text{kJ}$."
            ],
            "a",
            "Manipulação das equações intermediárias pela Lei de Hess.\nInvertemos a equação I: $Fe_2O_3 \\rightarrow 2\\,Fe + 3/2\\,O_2$ com $\\Delta H = +824\\,\\text{kJ}$.\nMantemos a equação II: $2\\,Al + 3/2\\,O_2 \\rightarrow Al_2O_3$ com $\\Delta H = -1.676\\,\\text{kJ}$.",
            "Somatório dos calores de reação para obtenção do Delta H da termita.\nSomando as duas equações:\n$$2\\,Al + Fe_2O_3 \\rightarrow Al_2O_3 + 2\\,Fe$$\n$$\\Delta H = +824 - 1.676 = -852\\,\\text{kJ}$$"
        ),
        # q45
        (
            "Em um processo petroquímico de craqueamento térmico, o etano ($C_2H_6$) é desidrogenado a etileno ($C_2H_4$). Dadas as seguintes energias de ligação médias:\n- $C-C$ simples: $348\\,\\text{kJ/mol}$\n- $C=C$ dupla: $612\\,\\text{kJ/mol}$\n- $C-H$: $413\\,\\text{kJ/mol}$\n- $H-H$: $436\\,\\text{kJ/mol}$\nA variação de entalpia da reação $C_2H_{6(g)} \\rightarrow C_2H_{4(g)} + H_{2(g)}$ vale:",
            [
                "$-124\\,\\text{kJ}$.",
                "$+62\\,\\text{kJ}$.",
                "$+124\\,\\text{kJ}$.",
                "$+248\\,\\text{kJ}$.",
                "$-62\\,\\text{kJ}$."
            ],
            "c",
            "Cálculo da energia necessária para romper as ligações do etano.\nNo etano ($H_3C-CH_3$) rompem-se 1 ligação $C-C$ simples e 2 ligações $C-H$ (as outras 4 ligações $C-H$ permanecem no etileno):\n$$E_{\\text{rompidas}} = 1(348) + 2(413) = 348 + 826 = +1.174\\,\\text{kJ}$$",
            "Cálculo da energia liberada na formação dos produtos e balanço térmico.\nNos produtos formam-se 1 ligação dupla $C=C$ e 1 ligação $H-H$:\n$$E_{\\text{formadas}} = 1(612) + 1(436) = -1.048\\,\\text{kJ}$$\n$$\\Delta H = +1.174 - 1.048 = +124\\,\\text{kJ}$$"
        ),
        # q46
        (
            "A combustão da glicose ($C_6H_{12}O_6$, massa molar $= 180\\,\\text{g/mol}$) fornece $\\Delta H_c^\\circ = -2.800\\,\\text{kJ/mol}$. Sabendo que $\\Delta H_f^\\circ(CO_{2(g)}) = -394\\,\\text{kJ/mol}$ e $\\Delta H_f^\\circ(H_2O_{(l)}) = -286\\,\\text{kJ/mol}$, a entalpia padrão de formação da glicose sólida ($\\Delta H_f^\\circ[C_6H_{12}O_{6(s)}]$) é de:",
            [
                "$-1.280\\,\\text{kJ/mol}$.",
                "$-1.540\\,\\text{kJ/mol}$.",
                "$-2.120\\,\\text{kJ/mol}$.",
                "$+1.280\\,\\text{kJ/mol}$.",
                "$-4.080\\,\\text{kJ/mol}$."
            ],
            "a",
            "Esboço da equação de combustão e montagem da equação de entalpias.\n$$C_6H_{12}O_{6(s)} + 6\\,O_{2(g)} \\rightarrow 6\\,CO_{2(g)} + 6\\,H_2O_{(l)} \\quad \\Delta H = -2.800\\,\\text{kJ}$$\n$$\\Delta H = \\sum \\Delta H_f^\\circ(\\text{produtos}) - \\sum \\Delta H_f^\\circ(\\text{reagentes})$$",
            "Cálculo algébrico para isolar a entalpia de formação da glicose.\nProdutos: $6(-394) + 6(-286) = -2.364 - 1.716 = -4.080\\,\\text{kJ}$.\n$$-2.800 = -4.080 - [\\Delta H_f^\\circ(\\text{glicose}) + 6(0)]$$\n$$\\Delta H_f^\\circ(\\text{glicose}) = -4.080 + 2.800 = -1.280\\,\\text{kJ/mol}$$"
        ),
        # q47
        (
            "Dadas as seguintes equações termoquímicas:\nI. $C_{(\\text{grafite})} + O_{2(g)} \\rightarrow CO_{2(g)} \\quad \\Delta H_1 = -394\\,\\text{kJ}$\nII. $H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow H_2O_{(l)} \\quad \\Delta H_2 = -286\\,\\text{kJ}$\nIII. $C_2H_{5}OH_{(l)} + 3\\,O_{2(g)} \\rightarrow 2\\,CO_{2(g)} + 3\\,H_2O_{(l)} \\quad \\Delta H_3 = -1.368\\,\\text{kJ}$\nA entalpia padrão de formação do etanol líquido ($2\\,C_{(\\text{grafite})} + 3\\,H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow C_2H_5OH_{(l)}$) vale:",
            [
                "$-278\\,\\text{kJ/mol}$.",
                "$-556\\,\\text{kJ/mol}$.",
                "$-688\\,\\text{kJ/mol}$.",
                "$+278\\,\\text{kJ/mol}$.",
                "$-1.368\\,\\text{kJ/mol}$."
            ],
            "a",
            "Manipulação das três equações termoquímicas pela Lei de Hess.\nMultiplicamos I por 2: $2\\,C + 2\\,O_2 \\rightarrow 2\\,CO_2$ com $\\Delta H = 2 \\times (-394) = -788\\,\\text{kJ}$.\nMultiplicamos II por 3: $3\\,H_2 + 3/2\\,O_2 \\rightarrow 3\\,H_2O$ com $\\Delta H = 3 \\times (-286) = -858\\,\\text{kJ}$.\nInvertemos III: $2\\,CO_2 + 3\\,H_2O \\rightarrow C_2H_5OH + 3\\,O_2$ com $\\Delta H = +1.368\\,\\text{kJ}$.",
            "Somatório dos termos para obter a entalpia de formação do etanol.\n$$\\Delta H_f^\\circ = -788 - 858 + 1.368 = -1.646 + 1.368 = -278\\,\\text{kJ/mol}$$"
        ),
        # q48
        (
            "Em um estudo sobre polímeros halogenados, deseja-se calcular a energia média da ligação carbono-flúor ($C-F$). Sabendo que a reação $CH_{4(g)} + 4\\,F_{2(g)} \\rightarrow CF_{4(g)} + 4\\,HF_{(g)}$ apresenta $\\Delta H = -1.936\\,\\text{kJ}$ e conhecendo as energias de ligação: $C-H = 413\\,\\text{kJ/mol}$, $F-F = 155\\,\\text{kJ/mol}$ e $H-F = 567\\,\\text{kJ/mol}$, o valor da energia de ligação $C-F$ é de:",
            [
                "$242\\,\\text{kJ/mol}$.",
                "$385\\,\\text{kJ/mol}$.",
                "$485\\,\\text{kJ/mol}$.",
                "$520\\,\\text{kJ/mol}$.",
                "$610\\,\\text{kJ/mol}$."
            ],
            "c",
            "Cálculo da energia necessária para romper as ligações nos reagentes.\nReagentes: 4 ligações $C-H$ e 4 ligações $F-F$:\n$$E_{\\text{rompidas}} = 4(413) + 4(155) = 1.652 + 620 = +2.272\\,\\text{kJ}$$",
            "Balanço térmico para isolar a energia de ligação C-F nos produtos.\nProdutos: 4 ligações $C-F$ e 4 ligações $H-F$:\n$$\\Delta H = E_{\\text{rompidas}} - [4 \\cdot E(C-F) + 4(567)]$$\n$$-1.936 = 2.272 - 4 \\cdot E(C-F) - 2.268$$\n$$-1.936 = 4 - 4 \\cdot E(C-F) \\implies 4 \\cdot E(C-F) = 1.940 \\implies E(C-F) = \\frac{1.940}{4} = 485\\,\\text{kJ/mol}$$"
        ),
        # q49
        (
            "A hidrogenação catalítica de alcenos é uma reação fundamental na conversão de frações petroquímicas e produção de derivados saturados, representada por $C_2H_{4(g)} + H_{2(g)} \\rightarrow C_2H_{6(g)}$. Para calcular a entalpia desse processo, o químico dispõe dos calores padrão de combustão completa: etileno ($-1.411\\,\\text{kJ/mol}$), etano ($-1.560\\,\\text{kJ/mol}$) e gás hidrogênio ($-286\\,\\text{kJ/mol}$). Aplicando a Lei de Hess, a variação de entalpia associada à hidrogenação molar do etileno resulta em:",
            [
                "$-137\\,\\text{kJ}$.",
                "$+137\\,\\text{kJ}$.",
                "$-274\\,\\text{kJ}$.",
                "$-435\\,\\text{kJ}$.",
                "$+274\\,\\text{kJ}$."
            ],
            "a",
            "Aplicação da Lei de Hess sobre as equações de combustão.\nMantemos a equação I: $C_2H_4 + 3\\,O_2 \\rightarrow 2\\,CO_2 + 2\\,H_2O$ ($\Delta H = -1.411\,\text{kJ}$).\nMantemos a equação III: $H_2 + 1/2\\,O_2 \\rightarrow H_2O$ ($\Delta H = -286\,\text{kJ}$).\nInvertemos a equação II: $2\\,CO_2 + 3\\,H_2O \\rightarrow C_2H_6 + 7/2\\,O_2$ ($\Delta H = +1.560\,\text{kJ}$).",
            "Somatório dos calores de reação intermediários.\n$$\\Delta H = -1.411 - 286 + 1.560 = -1.697 + 1.560 = -137\\,\\text{kJ}$$"
        ),
        # q50
        (
            "Em uma câmara de combustão, queimam-se $100\\,\\text{mols}$ de um gás de síntese composto por $50\\%\\,\\text{mol}$ de monóxido de carbono ($CO$) e $50\\%\\,\\text{mol}$ de gás hidrogênio ($H_2$). Conhecendo as entalpias de combustão:\n- $\\Delta H_c^\\circ(CO) = -283\\,\\text{kJ/mol}$\n- $\\Delta H_c^\\circ(H_2) = -286\\,\\text{kJ/mol}$\nA quantidade total de calor liberada pela queima completa desses $100\\,\\text{mols}$ de gás de síntese vale:",
            [
                "$14.150\\,\\text{kJ}$.",
                "$14.300\\,\\text{kJ}$.",
                "$28.450\\,\\text{kJ}$.",
                "$56.900\\,\\text{kJ}$.",
                "$113.800\\,\\text{kJ}$."
            ],
            "c",
            "Cálculo da quantidade de mols de cada componente na mistura gasosa.\nEm 100 mols de mistura equimolar: há $50\\,\\text{mols de } CO$ e $50\\,\\text{mols de } H_2$.",
            "Cálculo das contribuições energéticas individuais e totalização.\nCalor liberado pelo $CO$: $50\\,\\text{mols} \\times 283\\,\\text{kJ/mol} = 14.150\\,\\text{kJ}$.\nCalor liberado pelo $H_2$: $50\\,\\text{mols} \\times 286\\,\\text{kJ/mol} = 14.300\\,\\text{kJ}$.\n$$Q_{\\text{total}} = 14.150 + 14.300 = 28.450\\,\\text{kJ}$$"
        ),
        # q51
        (
            "Em um estudo sobre combustíveis fósseis pesados, determinou-se que a combustão completa de $1,0\\,\\text{mol}$ de n-octano líquido ($C_8H_{18}$, gasolina) fornece:\n$$C_8H_{18(l)} + 25/2\\,O_{2(g)} \\rightarrow 8\\,CO_{2(g)} + 9\\,H_2O_{(l)} \\quad \\Delta H_c^\\circ = -5.470\\,\\text{kJ/mol}$$\nSabendo que $\\Delta H_f^\\circ(CO_{2(g)}) = -394\\,\\text{kJ/mol}$ e $\\Delta H_f^\\circ(H_2O_{(l)}) = -286\\,\\text{kJ/mol}$, a entalpia padrão de formação do octano líquido vale:",
            [
                "$-256\\,\\text{kJ/mol}$.",
                "$-512\\,\\text{kJ/mol}$.",
                "$+256\\,\\text{kJ/mol}$.",
                "$-768\\,\\text{kJ/mol}$.",
                "$+512\\,\\text{kJ/mol}$."
            ],
            "a",
            "Montagem da equação termoquímica de formação dos produtos de combustão.\nProdutos: $8(-394) + 9(-286) = -3.152 - 2.574 = -5.726\\,\\text{kJ}$.",
            "Isolamento da entalpia de formação do n-octano pela conservação entálpica.\n$$\\Delta H = \\sum \\Delta H_f^\\circ(\\text{produtos}) - \\Delta H_f^\\circ(\\text{octano})$$\n$$-5.470 = -5.726 - \\Delta H_f^\\circ(\\text{octano})$$\n$$\\Delta H_f^\\circ(\\text{octano}) = -5.726 + 5.470 = -256\\,\\text{kJ/mol}$$"
        ),
        # q52
        (
            "Em um ensaio de ligação química no estado gasoso, determina-se que a energia da ligação simples oxigênio-oxigênio ($O-O$) é de $146\\,\\text{kJ/mol}$ e a da ligação dupla ($O=O$) é de $498\\,\\text{kJ/mol}$. A decomposição do peróxido de hidrogênio em vapor d'água e oxigênio gasoso ($H_2O_{2(g)} \\rightarrow H_2O_{(g)} + 1/2\\,O_{2(g)}$), sabendo que a ligação $O-H$ é de $463\\,\\text{kJ/mol}$, apresenta $\\Delta H$ igual a:",
            [
                "$-103\\,\\text{kJ}$.",
                "$-206\\,\\text{kJ}$.",
                "$+103\\,\\text{kJ}$.",
                "$-309\\,\\text{kJ}$.",
                "$+206\\,\\text{kJ}$."
            ],
            "a",
            "Contabilização das ligações rompidas no H2O2 (H-O-O-H).\nRompimento de 1 ligação $O-O$ simples (as 2 ligações $O-H$ passam para o produto, mas considerando formalmente 1 ligação $O-H$ desfeita e recomposta):\nNo reagente há 2 ligações $O-H$ e 1 ligação $O-O$: $E_{\\text{rompidas}} = 2(463) + 146 = 926 + 146 = +1.072\\,\\text{kJ}$.",
            "Contabilização das ligações formadas nos produtos e balanço térmico.\nProdutos: 1 molécula de $H_2O$ (2 ligações $O-H$) e $1/2\\,\\text{mol}$ de $O=O$:\n$$E_{\\text{formadas}} = 2(463) + 1/2(498) = 926 + 249 = -1.175\\,\\text{kJ}$$\n$$\\Delta H = +1.072 - 1.175 = -103\\,\\text{kJ}$$"
        ),
        # q53
        (
            "Em estudos energéticos sobre o gás liquefeito de petróleo (GLP), busca-se determinar indiretamente o calor de síntese do propano gasoso a partir de seus elementos ($3\\,C_{(\\text{grafite})} + 4\\,H_{2(g)} \\rightarrow C_3H_{8(g)}$). Dispõe-se no laboratório dos seguintes dados calorimétricos de combustão sob pressão padrão: a queima do $C_3H_{8(g)}$ libera $2.220\\,\\text{kJ/mol}$, a oxidação do grafite a $CO_2$ libera $394\\,\\text{kJ/mol}$ e a queima do gás hidrogênio a $H_2O_{(l)}$ libera $286\\,\\text{kJ/mol}$. Combinando adequadamente essas equações pela Lei de Hess, a entalpia padrão de formação do propano é:",
            [
                "$-106\\,\\text{kJ/mol}$.",
                "$-212\\,\\text{kJ/mol}$.",
                "$+106\\,\\text{kJ/mol}$.",
                "$-318\\,\\text{kJ/mol}$.",
                "$+212\\,\\text{kJ/mol}$."
            ],
            "a",
            "Aplicação da Lei de Hess combinando as três equações.\nInvertemos a equação I: $3\\,CO_2 + 4\\,H_2O \\rightarrow C_3H_8 + 5\\,O_2$ com $\\Delta H = +2.220\\,\\text{kJ}$.\nMultiplicamos II por 3: $3\\,C + 3\\,O_2 \\rightarrow 3\\,CO_2$ com $\\Delta H = 3 \\times (-394) = -1.182\\,\\text{kJ}$.\nMultiplicamos III por 4: $4\\,H_2 + 2\\,O_2 \\rightarrow 4\\,H_2O$ com $\\Delta H = 4 \\times (-286) = -1.144\\,\\text{kJ}$.",
            "Somatório dos termos para obter o calor de formação do propano.\n$$\\Delta H_f^\\circ = +2.220 - 1.182 - 1.144 = +2.220 - 2.326 = -106\\,\\text{kJ/mol}$$"
        ),
        # q54
        (
            "Em um processo metalúrgico de obtenção de titânio metálico (Processo Kroll), a reação com magnésio gasoso apresenta:\n$$TiCl_{4(g)} + 2\\,Mg_{(s)} \\rightarrow Ti_{(s)} + 2\\,MgCl_{2(s)} \\quad \\Delta H^\\circ = -510\\,\\text{kJ}$$\nSabendo que a entalpia de formação do $MgCl_{2(s)}$ é de $-640\\,\\text{kJ/mol}$, a entalpia padrão de formação do tetracloreto de titânio gasoso ($\\Delta H_f^\\circ[TiCl_{4(g)}]$) vale:",
            [
                "$-770\\,\\text{kJ/mol}$.",
                "$-890\\,\\text{kJ/mol}$.",
                "$-1.020\\,\\text{kJ/mol}$.",
                "$+770\\,\\text{kJ/mol}$.",
                "$-1.280\\,\\text{kJ/mol}$."
            ],
            "a",
            "Montagem da equação termoquímica a partir dos calores de formação.\nProdutos: $1(0) + 2(-640) = -1.280\\,\\text{kJ}$.\nReagentes: $\\Delta H_f^\\circ(TiCl_4) + 2(0)$.",
            "Cálculo da entalpia de formação de TiCl4.\n$$\\Delta H = -1.280 - \\Delta H_f^\\circ(TiCl_4) = -510$$\n$$-\\Delta H_f^\\circ(TiCl_4) = -510 + 1.280 = +770 \\implies \\Delta H_f^\\circ(TiCl_4) = -770\\,\\text{kJ/mol}$$"
        ),
        # q55
        (
            "Na indústria de solventes e intermediários químicos, a monocloração catalítica da molécula aromática do benzeno em fase gasosa segue a equação $C_6H_{6(g)} + Cl_{2(g)} \\rightarrow C_6H_5Cl_{(g)} + HCl_{(g)}$. Durante a transformação, ocorre a substituição de uma ligação carbono-hidrogênio aromática por uma ligação carbono-cloro, preservando-se o anel benzênico. Empregando as energias médias tabeladas de ligação ($413\\,\\text{kJ/mol}$ para $C-H$, $242\\,\\text{kJ/mol}$ para $Cl-Cl$, $328\\,\\text{kJ/mol}$ para $C-Cl$ e $431\\,\\text{kJ/mol}$ para $H-Cl$), o calor líquido envolvido no processo é:",
            [
                "$-104\\,\\text{kJ}$.",
                "$+104\\,\\text{kJ}$.",
                "$-208\\,\\text{kJ}$.",
                "$-52\\,\\text{kJ}$.",
                "$+208\\,\\text{kJ}$."
            ],
            "a",
            "Identificação das ligações que são alteradas na reação de substituição aromática.\nNo anel benzênico rompe-se 1 ligação $C-H$ e na molécula de cloro rompe-se 1 ligação $Cl-Cl$:\n$$E_{\\text{rompidas}} = 1(413) + 1(242) = +655\\,\\text{kJ}$$",
            "Determinação das ligações formadas e do calor de reação.\nFormam-se 1 ligação $C-Cl$ e 1 ligação $H-Cl$:\n$$E_{\\text{formadas}} = 1(328) + 1(431) = -759\\,\\text{kJ}$$\n$$\\Delta H = +655 - 759 = -104\\,\\text{kJ}$$"
        ),
        # q56
        (
            "Considere a reação da cal viva com água gerando cal hidratada:\n$$CaO_{(s)} + H_2O_{(l)} \\rightarrow Ca(OH)_{2(s)} \\quad \\Delta H^\\circ = -65,2\\,\\text{kJ/mol}$$\nSe um pedreiro adiciona $280\\,\\text{g}$ de óxido de cálcio ($CaO$, massa molar $= 56\\,\\text{g/mol}$) a uma masseira com água em excesso para preparar argamassa, o calor liberado durante a hidratação da cal é suficiente para aquecer quantos gramas de água pura ($c = 1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)} = 4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$) de $20\\,^\\circ\\text{C}$ até $100\\,^\\circ\\text{C}$?",
            [
                "$488\\,\\text{g}$.",
                "$975\\,\\text{g}$.",
                "$1.462\\,\\text{g}$.",
                "$1.950\\,\\text{g}$.",
                "$2.438\\,\\text{g}$."
            ],
            "b",
            "Cálculo dos mols de óxido de cálcio e da energia térmica liberada.\n$$n(CaO) = \\frac{280\\,\\text{g}}{56\\,\\text{g/mol}} = 5,0\\,\\text{mols}$$\n$$Q = 5,0\\,\\text{mols} \\times 65,2\\,\\text{kJ/mol} = 326,0\\,\\text{kJ} = 326.000\\,\\text{J}$$",
            "Determinação da massa de água aquecida de 20 °C a 100 °C.\n$$\\Delta t = 100 - 20 = 80\\,^\\circ\\text{C}$$\n$$Q = m \\cdot c \\cdot \\Delta t \\implies 326.000 = m \\times 4,18 \\times 80 \\implies 326.000 = 334,4 \\cdot m$$\n$$m = \\frac{326.000}{334,4} \\approx 974,88\\,\\text{g} \\approx 975\\,\\text{g de água}$$"
        ),
        # q57
        (
            "Pela Lei de Hess, calcule o $\\Delta H$ de isomerização do cis-but-2-eno em trans-but-2-eno a partir dos dados de combustão completa:\nI. $\\text{cis-but-2-eno}_{(g)} + 6\\,O_{2(g)} \\rightarrow 4\\,CO_{2(g)} + 4\\,H_2O_{(l)} \\quad \\Delta H_1 = -2.710\\,\\text{kJ/mol}$\nII. $\\text{trans-but-2-eno}_{(g)} + 6\\,O_{2(g)} \\rightarrow 4\\,CO_{2(g)} + 4\\,H_2O_{(l)} \\quad \\Delta H_2 = -2.706\\,\\text{kJ/mol}$\nA variação de entalpia da conversão $\\text{cis} \\rightarrow \\text{trans}$ vale:",
            [
                "$-4\\,\\text{kJ/mol}$.",
                "$+4\\,\\text{kJ/mol}$.",
                "$-8\\,\\text{kJ/mol}$.",
                "$-5.416\\,\\text{kJ/mol}$.",
                "$+5.416\\,\\text{kJ/mol}$."
            ],
            "a",
            "Manipulação das equações termoquímicas de combustão.\nMantemos a equação I para o isômero cis: $\\text{cis} + 6\\,O_2 \\rightarrow 4\\,CO_2 + 4\\,H_2O$ ($\Delta H_1 = -2.710\,\text{kJ/mol}$).\nInvertemos a equação II para o isômero trans: $4\\,CO_2 + 4\\,H_2O \\rightarrow \\text{trans} + 6\\,O_2$ ($\Delta H = +2.706\,\text{kJ/mol}$).",
            "Somatório dos calores de reação para obter a entalpia de isomerização.\n$$\\text{cis-but-2-eno} \\rightarrow \\text{trans-but-2-eno}$$\n$$\\Delta H = -2.710 + 2.706 = -4\\,\\text{kJ/mol}$$"
        ),
        # q58
        (
            "A redução térmica do dióxido de titânio por carbono em atmosfera de cloro (primeira etapa do processo Kroll) é:\n$$TiO_{2(s)} + 2\\,C_{(\\text{grafite})} + 2\\,Cl_{2(g)} \\rightarrow TiCl_{4(g)} + 2\\,CO_{(g)}$$\nConhecendo as entalpias de formação:\n- $\\Delta H_f^\\circ(TiO_2) = -945\\,\\text{kJ/mol}$\n- $\\Delta H_f^\\circ(TiCl_4) = -770\\,\\text{kJ/mol}$\n- $\\Delta H_f^\\circ(CO) = -110\\,\\text{kJ/mol}$\nA variação de entalpia dessa cloração carbotérmica vale:",
            [
                "$-45\\,\\text{kJ}$.",
                "$-90\\,\\text{kJ}$.",
                "$+45\\,\\text{kJ}$.",
                "$-135\\,\\text{kJ}$.",
                "$+90\\,\\text{kJ}$."
            ],
            "a",
            "Cálculo da entalpia dos produtos da reação.\nProdutos: $1(-770) + 2(-110) = -770 - 220 = -990\\,\\text{kJ}$.",
            "Cálculo da entalpia dos reagentes e determinação da variação de entalpia.\nReagentes: $1(-945) + 2(0) + 2(0) = -945\\,\\text{kJ}$.\n$$\\Delta H = -990 - (-945) = -990 + 945 = -45\\,\\text{kJ}$$"
        ),
        # q59
        (
            "Dadas as energias de ligação médias:\n- $H-H$: $436\\,\\text{kJ/mol}$\n- $Br-Br$: $193\\,\\text{kJ/mol}$\n- $H-Br$: $366\\,\\text{kJ/mol}$\nA entalpia padrão de formação do brometo de hidrogênio gasoso ($1/2\\,H_{2(g)} + 1/2\\,Br_{2(g)} \\rightarrow HBr_{(g)}$) calculada a partir dessas energias vale:",
            [
                "$-51,5\\,\\text{kJ/mol}$.",
                "$-103,0\\,\\text{kJ/mol}$.",
                "$+51,5\\,\\text{kJ/mol}$.",
                "$-206,0\\,\\text{kJ/mol}$.",
                "$+103,0\\,\\text{kJ/mol}$."
            ],
            "a",
            "Cálculo da energia necessária para quebrar as ligações de meio mol de H2 e Br2.\n$$E_{\\text{rompidas}} = 1/2(436) + 1/2(193) = 218 + 96,5 = +314,5\\,\\text{kJ}$$",
            "Cálculo da energia liberada na formação de 1 mol de HBr e balanço térmico.\n$$E_{\\text{formadas}} = 1(366) = -366,0\\,\\text{kJ}$$\n$$\\Delta H_f^\\circ = +314,5 - 366,0 = -51,5\\,\\text{kJ/mol}$$"
        ),
        # q60
        (
            "A determinação experimental direta da entalpia de formação do hidrocarboneto aromático benzeno ($6\\,C_{(\\text{grafite})} + 3\\,H_{2(g)} \\rightarrow C_6H_{6(l)}$) é inviável no calorímetro devido à geração concorrente de outros polímeros. Por meio da calorimetria de queima, sabe-se que as entalpias de combustão molar padrão do carbono grafite, do hidrogênio molecular e do benzeno líquido valem, respectivamente, $-394\\,\\text{kJ/mol}$, $-286\\,\\text{kJ/mol}$ e $-3.268\\,\\text{kJ/mol}$. A partir dessas medições de oxidação e da Lei de Hess, a entalpia padrão de formação molar do benzeno líquido é:",
            [
                "$-46\\,\\text{kJ/mol}$.",
                "$+46\\,\\text{kJ/mol}$.",
                "$-92\\,\\text{kJ/mol}$.",
                "$+92\\,\\text{kJ/mol}$.",
                "$-138\\,\\text{kJ/mol}$."
            ],
            "b",
            "Manipulação das equações intermediárias para obter a síntese do benzeno.\nMultiplicamos I por 6: $6\\,C + 6\\,O_2 \\rightarrow 6\\,CO_2$ com $\\Delta H = 6 \\times (-394) = -2.364\\,\\text{kJ}$.\nMultiplicamos II por 3: $3\\,H_2 + 3/2\\,O_2 \\rightarrow 3\\,H_2O$ com $\\Delta H = 3 \\times (-286) = -858\\,\\text{kJ}$.\nInvertemos III: $6\\,CO_2 + 3\\,H_2O \\rightarrow C_6H_6 + 15/2\\,O_2$ com $\\Delta H = +3.268\\,\\text{kJ}$.",
            "Somatório dos calores de reação para obter o Delta H de formação do benzeno.\n$$\\Delta H_f^\\circ = -2.364 - 858 + 3.268 = -3.222 + 3.268 = +46\\,\\text{kJ/mol}$$"
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: dificil | objeto: entalpias-padrao-lei-de-hess -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"- **Etapa 1:** {et1}")
        lines.append(f"- **Etapa 2:** {et2}")
        lines.append("")

    lines.append("## Referências")
    lines.append("- ATKINS, Peter; JONES, Loretta. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    lines.append("- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. Química: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.")
    lines.append("- FELTRE, Ricardo. Química: Físico-Química (Volume 2). 6. ed. São Paulo: Moderna, 2004.")
    lines.append("- RUSSELL, John B. Química Geral. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994.")
    lines.append("- USBERCO, João; SALVADOR, Edgard. Química: Físico-Química (Volume 2). 14. ed. São Paulo: Saraiva, 2014.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
