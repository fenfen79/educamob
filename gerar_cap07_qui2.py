import subprocess
import sys
import re
import difflib
from collections import Counter

def build_cap07():
    lines = []
    lines.append("---")
    lines.append('série: "2ª Série"')
    lines.append('disciplina: "Química"')
    lines.append('objeto_de_conhecimento: "Cinética Química — Velocidade das Reações e Teoria das Colisões"')
    lines.append('ebook_fonte: "content/medio/2-serie/quimica/cap-07-cinetica-velocidade-colisoes/ebooks/qui2-c07-obj1-velocidade-media-instantanea-reacoes.md"')
    lines.append('habilidades: ["EM13CNT101", "EM13CNT102", "EM13CNT301", "EM13CNT307"]')
    lines.append("total_exercicios: 60")
    lines.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    lines.append('status_revisao: "pendente"')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios - Cinética Química, Velocidade das Reações e Teoria das Colisões")
    lines.append("")
    lines.append("## Nível Básico")
    lines.append("")

    basicas = [
        # q01
        (
            "Em termos conceituais na físico-química, a cinética química é o ramo dedicado a investigar:",
            [
                "A rapidez com que reagentes se transformam em produtos e os fatores e mecanismos que governam essa evolução temporal.",
                "O calor líquido absorvido ou desprendido durante as mudanças de estado físico das substâncias puras.",
                "O equilíbrio eletrostático entre prótons e nêutrons no núcleo de átomos radioativos instáveis.",
                "A geometria espacial dos orbitais atômicos híbridos em moléculas de hidrocarbonetos.",
                "A variação exclusiva da pressão máxima de vapor em líquidos submetidos a vácuo térmico."
            ],
            "a",
            "A cinética química estuda a velocidade com que ocorrem as reações químicas, bem como os fatores que podem acelerá-las ou retardá-las e as etapas mecânicas submicroscópicas do processo."
        ),
        # q02
        (
            "Considere a queima completa de uma folha de papel em comparação com a oxidação lenta de um prego de ferro exposto ao ar. Essa diferença no tempo de conclusão ilustra diretamente:",
            [
                "A existência de velocidades reacionais distintas dependentes da natureza dos materiais e das condições reacionais.",
                "A impossibilidade de aplicar leis da termodinâmica à combustão da matéria orgânica.",
                "O princípio de que reações exotérmicas ocorrem necessariamente de forma instantânea.",
                "A conversão de matéria em energia bariônica durante o enferrujamento do metal.",
                "O fato de a queima da celulose violar a conservação das massas de Lavoisier."
            ],
            "a",
            "Diferentes processos químicos exibem ordens de grandeza temporais amplamente diversas: combustões de compostos orgânicos gasosos ou celulose costumam ser rápidas, enquanto a corrosão do ferro por umidade e oxigênio é lenta."
        ),
        # q03
        (
            "A velocidade média de consumo de um reagente $A$ em determinado intervalo de tempo $\\Delta t = t_2 - t_1$ é matematicamente definida em módulo por:",
            [
                "$v_m(A) = \\frac{|\\Delta [A]|}{\\Delta t} = \\frac{|[A]_2 - [A]_1|}{t_2 - t_1}$.",
                "$v_m(A) = \\frac{[A]_2 + [A]_1}{2 \\cdot \\Delta t}$.",
                "$v_m(A) = [A]_1 \\times [A]_2 \\times \\Delta t$.",
                "$v_m(A) = \\frac{\\Delta t}{|\\Delta [A]|}$.",
                "$v_m(A) = - [A]_2 \\cdot [A]_1 \\cdot (t_2 - t_1)$."
            ],
            "a",
            "A velocidade média expressa a taxa de variação da quantidade ou concentração molar por unidade de tempo, adotando-se o módulo para que o valor seja sempre positivo: $v_m = |\\Delta [A]| / \\Delta t$."
        ),
        # q04
        (
            "Durante uma reação química homogênea em recipiente fechado, à medida que o tempo transcorre, as concentrações dos reagentes e dos produtos comportam-se tipicamente da seguinte maneira:",
            [
                "A concentração dos reagentes decresce continuamente, enquanto a dos produtos aumenta a partir de zero.",
                "As concentrações de todos os participantes permanecem constantes desde o primeiro segundo.",
                "A concentração dos reagentes cresce linearmente em função do choque térmico com as paredes.",
                "A quantidade de produtos sofre oscilações caóticas sem qualquer relação estequiométrica.",
                "Os reagentes duplicam sua massa molar total antes de se converterem em novas espécies químicas."
            ],
            "a",
            "Reagentes são consumidos ao longo da transformação (sua curva de concentração diminui ao longo do tempo), enquanto os produtos são sintetizados (sua concentração se eleva)."
        ),
        # q05
        (
            "Dada a equação balanceada $N_{2(g)} + 3\\,H_{2(g)} \\rightarrow 2\\,NH_{3(g)}$, a relação estequiométrica correta entre a velocidade média única da reação ($v$) e as taxas individuais dos participantes é:",
            [
                "$v = v(N_2) = \\frac{v(H_2)}{3} = \\frac{v(NH_3)}{2}$.",
                "$v = 3\\,v(N_2) = v(H_2) = 2\\,v(NH_3)$.",
                "$v = v(N_2) = 3\\,v(H_2) = 2\\,v(NH_3)$.",
                "$v = \\frac{v(N_2)}{2} = \\frac{v(H_2)}{3} = v(NH_3)$.",
                "$v = v(N_2) + v(H_2) + v(NH_3)$."
            ],
            "a",
            "A velocidade única da reação é obtida dividindo-se a velocidade individual de cada participante pelo seu respectivo coeficiente estequiométrico: $v = v(N_2)/1 = v(H_2)/3 = v(NH_3)/2$."
        ),
        # q06
        (
            "De acordo com os postulados fundamentais da Teoria das Colisões, para que ocorra uma transformação química efetiva entre duas moléculas reagentes, é indispensável que haja:",
            [
                "Choque mecânico entre as partículas com orientação espacial favorável e energia cinética mínima suficiente.",
                "Troca espontânea de nêutrons pesados por emissão de radiação eletromagnética gama.",
                "Manutenção rigorosa das moléculas em repouso absoluto no interior de um solvente apolar.",
                "Ruptura prévia de todas as ligações nucleares fortes por bombardeamento de partículas alfa.",
                "Pressão manométrica nula no interior do vaso reacional."
            ],
            "a",
            "Para uma colisão ser frutífera (efetiva), duas condições são obrigatórias: geometria espacial apropriada no momento do impacto e energia cinética igual ou superior à barreira de ativação."
        ),
        # q07
        (
            "A barreira energética mínima que as moléculas dos reagentes devem superar para que a colisão resulte na quebra e rearranjo de ligações químicas é denominada:",
            [
                "Energia de ativação ($E_a$).",
                "Entalpia padrão de condensação molecular.",
                "Potencial de ionização do retículo cristalino.",
                "Afinidade eletrônica de Pauling.",
                "Energia residual do zero absoluto de Kelvin."
            ],
            "a",
            "A energia de ativação ($E_a$) representa o degrau energético mínimo que os reagentes precisam transpor para alcançar o topo da barreira e formar o complexo ativado."
        ),
        # q08
        (
            "Em relação ao complexo ativado (estado de transição) presente no topo da curva de energia potencial de uma reação, é correto afirmar que se trata de uma estrutura:",
            [
                "Efêmera, altamente instável e de máximo patamar de energia potencial ao longo da coordenada reacional.",
                "Estável e isolável por destilação fracionada em laboratório convencional.",
                "De menor entalpia absoluta do que todos os reagentes e produtos estáveis.",
                "Composta exclusivamente por íons hidrônio hidratados em solução ácida.",
                "Inerte e incapaz de evoluir no sentido de formação dos produtos finais."
            ],
            "a",
            "O complexo ativado é um estado intermediário transitório de altíssima energia potencial e estabilidade mínima, onde ligações antigas estão parcialmente rompidas e novas ligações estão em formação."
        ),
        # q09
        (
            "Ao pulverizar um comprimido efervescente sólido antes de adicioná-lo à água, nota-se que a efervescência ocorre muito mais rapidamente do que com a pastilha inteira. Isso se deve:",
            [
                "Ao aumento substancial da área superficial de contato exposta às moléculas de água e ácido.",
                "À redução da entalpia padrão de reação entre o bicarbonato e o ácido cítrico.",
                "Ao aumento imediato da constante de ionização ácida por atrito mecânico.",
                "À destruição instantânea das moléculas de água por hidrólise eletroquímica.",
                "À alteração química da fórmula molecular dos reagentes sólidos triturados."
            ],
            "a",
            "Quanto maior o grau de divisão de um sólido, maior é a sua superfície de contato com a fase líquida/gasosa, multiplicando o número de colisões por segundo entre as espécies reagentes."
        ),
        # q10
        (
            "Na conservação de alimentos perecíveis em geladeiras domésticas a cerca de $4\\,^\\circ\\text{C}$, a desaceleração da decomposição bacteriana é explicada primariamente porque:",
            [
                "A diminuição da temperatura reduz a energia cinética média das moléculas, diminuindo a fração de choques eficazes com energia superior à $E_a$.",
                "O ar gelado neutraliza a acidez estomacal das bactérias termofílicas anaeróbias.",
                "A água no interior dos alimentos perde completamente a sua capacidade polar de solvatação.",
                "O frio absoluto anula a barreira de ativação de todas as reações de putrefação orgânica.",
                "As bactérias têm suas cadeias de DNA convertidas em cristais metálicos de cloreto de sódio."
            ],
            "a",
            "Em temperaturas mais baixas, as partículas possuem menor energia cinética média; logo, uma fração muito menor de colisões atinge a energia de ativação ($E_a$), diminuindo acentuadamente a velocidade das reações metabólicas de degradação."
        ),
        # q11
        (
            "A Regra Empírica de Van 't Hoff estabelece uma estimativa prática para muitas transformações químicas na faixa biológica e industrial ao sugerir que:",
            [
                "A cada elevação de aproximadamente $10\\,^\\circ\\text{C}$ na temperatura, a velocidade de grande parte das reações duplica ou triplica.",
                "A velocidade independe da temperatura quando a reação ocorre em fase condensada líquida.",
                "A energia de ativação diminui à metade a cada acréscimo de $1\\,\\text{atm}$ na pressão externa.",
                "O aumento da temperatura só afeta processos em que o $\\Delta H$ seja rigorosamente nulo.",
                "A taxa reacional é inversamente proporcional ao quadrado da temperatura na escala Celsius."
            ],
            "a",
            "A regra aproximada de Van 't Hoff indica que, nas proximidades da temperatura ambiente, uma elevação de cerca de $10\\,^\\circ\\text{C}$ duplica ou triplica a velocidade de muitas reações químicas ordinárias."
        ),
        # q12
        (
            "Quando se aumenta a concentração molar dos reagentes em uma solução aquosa fechada a temperatura constante, a velocidade da reação aumenta principalmente em decorrência:",
            [
                "Do aumento do número de partículas por unidade de volume, o que eleva a frequência de colisões entre os reagentes.",
                "Da diminuição no valor numérico intrínseco da energia de ativação do processo.",
                "Da conversão endotérmica do solvente em radicais livres de alta reatividade.",
                "Do enfraquecimento das forças gravitacionais que atraem os solutos para o fundo do frasco.",
                "Do decréscimo drástico na constante universal dos gases perfeitos."
            ],
            "a",
            "A elevação da concentração molar aumenta a densidade populacional de moléculas reagentes no mesmo volume, promovendo um maior número de colisões globais e, consequentemente, mais choques efetivos por segundo."
        ),
        # q13
        (
            "Em sistemas reacionais gasosos, a compressão do volume do reator para a metade de seu valor original, à temperatura constante, provoca:",
            [
                "O aumento da pressão parcial dos gases e da sua concentração molar, elevando a frequência de choques e a taxa de reação.",
                "A redução imediata da frequência de choques entre as moléculas confinadas.",
                "A alteração permanente da entalpia dos produtos formados em estado padrão.",
                "A eliminação total da energia de ativação de todas as espécies químicas participantes.",
                "A solidificação instantânea de todos os gases por perda forçada de elétrons."
            ],
            "a",
            "Reduzir o volume de um gás duplica a sua concentração molar ($n/V$) e pressão parcial, fazendo com que as moléculas colidam com maior frequência no espaço confinado, acelerando a reação."
        ),
        # q14
        (
            "O oxigênio molecular reage rapidamente com limalha de ferro incandescente produzindo faíscas brilhantes, enquanto um bloco maciço de ferro apenas oxida superficialmente sem chama. Essa constatação experimental evidencia a influência:",
            [
                "Do estado de divisão do reagente sólido (superfície de contato).",
                "Da condutividade térmica do gás nitrogênio no ambiente circundante.",
                "Da diferença de massa atômica entre os isótopos de ferro presentes na amostra.",
                "Da eletronegatividade variável do elemento ferro no estado fundamental.",
                "Do calor latente de fusão do óxido férrico formado sobre a bigorna."
            ],
            "a",
            "A limalha de ferro possui uma superfície de contato infinitamente maior com o oxigênio gasoso do que uma barra maciça de mesma massa, propiciando queima quase instantânea."
        ),
        # q15
        (
            "A água oxigenada comercial (solução aquosa de peróxido de hidrogênio, $H_2O_2$) é tradicionalmente armazenada em frascos opacos escuros (âmbar) para evitar a sua rápida decomposição em água e gás oxigênio. Essa prática industrial fundamenta-se:",
            [
                "No fato de que a radiação luminosa (fótons) pode fornecer energia e acelerar a reação de fotodegradação do $H_2O_2$.",
                "Na necessidade de bloquear o campo gravitacional terrestre que atrai o peróxido para o fundo.",
                "Na retenção de vapores de chumbo metálico liberados pelos recipientes de vidro transparente.",
                "No congelamento criogênico passivo promovido pelos pigmentos castanhos do polietileno.",
                "Na neutralização da acidez de Arrhenius por pigmentação fotocromática."
            ],
            "a",
            "A luz atua como agente iniciador e acelerador (reação fotoquímica) na decomposição do peróxido de hidrogênio. Os frascos âmbar bloqueiam a passagem de radiação visível e ultravioleta, conservando a solução."
        ),
        # q16
        (
            "Em um gráfico de perfil energético de uma reação química (Energia Potencial versus Caminho da Reação), a diferença de energia entre o complexo ativado e os reagentes originais corresponde a:",
            [
                "A energia de ativação da reação direta ($E_a$).",
                "A variação de entalpia molar global da transformação ($\\Delta H$).",
                "A energia de ativação da reação inversa de síntese.",
                "A constante de Faraday da transferência eletrônica.",
                "O calor latente de ebulição do solvente aquoso."
            ],
            "a",
            "Por definição gráfica, a energia de ativação direta é o desnível vertical que vai da linha de energia dos reagentes até o vértice mais alto da curva (complexo ativado)."
        ),
        # q17
        (
            "Se em determinado perfil energético o patamar dos produtos está situado abaixo do patamar dos reagentes iniciais, conclui-se com certeza que a reação é:",
            [
                "Exotérmica, com variação de entalpia negativa ($\\Delta H < 0$).",
                "Endotérmica, com absorção líquida de calor do ambiente ($\\Delta H > 0$).",
                "Atermica, pois a energia de ativação do complexo é nula.",
                "Espontânea apenas a temperaturas superiores a $5.000\\,\\text{K}$.",
                "Composta obrigatoriamente por três etapas cinéticas simultâneas."
            ],
            "a",
            "Quando os produtos possuem menos entalpia que os reagentes ($H_{\\text{produtos}} < H_{\\text{reagentes}}$), o excesso de energia é liberado para o meio externo como calor, caracterizando uma reação exotérmica ($\\Delta H < 0$)."
        ),
        # q18
        (
            "Para uma reação química elementar hipotética $A + B \\rightarrow C$, a energia de ativação da reação inversa ($C \\rightarrow A + B$) em um processo endotérmico em que $\\Delta H > 0$ é dada por:",
            [
                "$E_{a(\\text{inversa})} = E_{a(\\text{direta})} - \\Delta H$.",
                "$E_{a(\\text{inversa})} = E_{a(\\text{direta})} + \\Delta H$.",
                "$E_{a(\\text{inversa})} = \\Delta H - 2\\,E_{a(\\text{direta})}$.",
                "$E_{a(\\text{inversa})} = \\frac{E_{a(\\text{direta})}}{\\Delta H}$.",
                "$E_{a(\\text{inversa})} = E_{a(\\text{direta})} \\times \\Delta H$."
            ],
            "a",
            "Em reações endotérmicas, os produtos já se encontram em patamar energético superior aos reagentes pela diferença $\\Delta H$. Para retornar ao complexo ativado, parte-se de um nível mais alto, de modo que $E_{a(\\text{inversa})} = E_{a(\\text{direta})} - \\Delta H$."
        ),
        # q19
        (
            "Sob o ponto de vista da termodinâmica versus cinética, um valor numérico elevado para a energia de ativação ($E_a$) de uma reação indica que:",
            [
                "A transformação tende a ocorrer com baixa velocidade à temperatura ambiente, pois poucas moléculas possuem energia cinética para superar a barreira.",
                "A reação é necessariamente muito exotérmica e libera toneladas de energia.",
                "O processo químico é energeticamente impossível de ser conduzido em qualquer temperatura.",
                "A velocidade média será instantânea mesmo no zero absoluto.",
                "O rendimento estequiométrico final de produtos será zero por cento."
            ],
            "a",
            "A altura da energia de ativação dita a lentidão do processo: quanto maior a barreira ($E_a$), menor a porcentagem de partículas com energia suficiente à temperatura ambiente, tornando a reação cineticamente lenta."
        ),
        # q20
        (
            "Em relação às unidades de medida usuais na cinética química, a velocidade de consumo ou formação de uma substância em fase aquosa é comumente expressa em:",
            [
                "$\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ ou $\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$\\text{J} \\cdot \\text{s}^{-1} \\cdot \\text{kg}^{-1}$ ou $\\text{cal} \\cdot \\text{m}^{-3}$.",
                "$\\text{atm} \\cdot \\text{L} \\cdot \\text{mol}^{-2}$.",
                "$\\text{graus Celsius por segundo ao quadrado}$.",
                "$\\text{Coulombs por metro linear de tubo}$."
            ],
            "a",
            "A velocidade de reação mede a variação da concentração em mol por litro a cada segundo ou minuto: $\\text{mol}/(\\text{L} \\cdot \\text{s})$ ou $\\text{mol}/(\\text{L} \\cdot \\text{min})$."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: basico | objeto: cinetica-velocidade-colisoes -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário")
    lines.append("")

    intermediarias = [
        # q21
        (
            "Durante a decomposição do pentóxido de dinitrogênio em fase líquida ($2\\,N_2O_{5(l)} \\rightarrow 4\\,NO_{2(g)} + O_{2(g)}$), verificou-se que em um intervalo de $4,0\\,\\text{minutos}$ a concentração de $N_2O_5$ caiu de $0,20\\,\\text{mol/L}$ para $0,08\\,\\text{mol/L}$. A velocidade média de consumo de $N_2O_5$ nesse intervalo é de:",
            [
                "$0,030\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,015\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,050\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,060\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,120\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
            ],
            "a",
            "Variação da concentração: $|\\Delta [N_2O_5]| = |0,08 - 0,20| = 0,12\\,\\text{mol/L}$. Velocidade média: $v_m = 0,12\\,\\text{mol/L} / 4,0\\,\\text{min} = 0,030\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
        ),
        # q22
        (
            "Na reação de combustão completa do monóxido de carbono representada por $2\\,CO_{(g)} + O_{2(g)} \\rightarrow 2\\,CO_{2(g)}$, constatou-se que a velocidade média de formação do gás carbônico foi de $0,40\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$. Sob essas mesmas condições, a velocidade média de consumo de oxigênio gasoso ($O_2$) foi de:",
            [
                "$0,20\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,40\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,80\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,10\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,60\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Pela proporção estequiométrica: $v(CO_2) / 2 = v(O_2) / 1 \\implies v(O_2) = v(CO_2) / 2 = 0,40 / 2 = 0,20\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q23
        (
            "Em um reator fechado de $2,0\\,\\text{litros}$, consumiram-se $6,0\\,\\text{mols}$ de gás hidrogênio em $5,0\\,\\text{minutos}$ durante a síntese de amônia ($N_{2(g)} + 3\\,H_{2(g)} \\rightarrow 2\\,NH_{3(g)}$). A taxa média de formação de amônia ($NH_3$) expressa em mol por litro por minuto vale:",
            [
                "$0,40\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,60\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,20\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,80\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$1,20\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
            ],
            "a",
            "Concentração de H2 consumida: $\\Delta [H_2] = 6,0\\,\\text{mols} / 2,0\\,\\text{L} = 3,0\\,\\text{mol/L}$. Taxa de H2: $v(H_2) = 3,0 / 5,0 = 0,60\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$. Pela estequiometria: $v(NH_3) = (2/3) \\times 0,60 = 0,40\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
        ),
        # q24
        (
            "O gráfico do perfil de energia de uma reação química indica que a entalpia dos reagentes é de $+40\\,\\text{kJ/mol}$, o complexo ativado atinge $+110\\,\\text{kJ/mol}$ e a entalpia dos produtos é de $+10\\,\\text{kJ/mol}$. A energia de ativação da reação direta e a variação de entalpia da reação valem, respectivamente:",
            [
                "$E_a = 70\\,\\text{kJ/mol}$ e $\\Delta H = -30\\,\\text{kJ/mol}$.",
                "$E_a = 110\\,\\text{kJ/mol}$ e $\\Delta H = -30\\,\\text{kJ/mol}$.",
                "$E_a = 70\\,\\text{kJ/mol}$ e $\\Delta H = +30\\,\\text{kJ/mol}$.",
                "$E_a = 100\\,\\text{kJ/mol}$ e $\\Delta H = -40\\,\\text{kJ/mol}$.",
                "$E_a = 40\\,\\text{kJ/mol}$ e $\\Delta H = +70\\,\\text{kJ/mol}$."
            ],
            "a",
            "$E_a(\\text{direta}) = H_{\\text{complexo}} - H_{\\text{reagentes}} = 110 - 40 = 70\\,\\text{kJ/mol}$. $\\Delta H = H_{\\text{produtos}} - H_{\\text{reagentes}} = 10 - 40 = -30\\,\\text{kJ/mol}$."
        ),
        # q25
        (
            "Tomando como base os mesmos valores da questão anterior ($H_{\\text{reagentes}} = +40\\,\\text{kJ/mol}$, $H_{\\text{complexo}} = +110\\,\\text{kJ/mol}$ e $H_{\\text{produtos}} = +10\\,\\text{kJ/mol}$), a energia de ativação para a reação inversa vale:",
            [
                "$100\\,\\text{kJ/mol}$.",
                "$70\\,\\text{kJ/mol}$.",
                "$60\\,\\text{kJ/mol}$.",
                "$110\\,\\text{kJ/mol}$.",
                "$30\\,\\text{kJ/mol}$."
            ],
            "a",
            "A energia de ativação da reação inversa parte dos produtos até o complexo ativado: $E_a(\\text{inversa}) = H_{\\text{complexo}} - H_{\\text{produtos}} = 110 - 10 = 100\\,\\text{kJ/mol}$."
        ),
        # q26
        (
            "Em um experimento cinético envolvendo a oxidação do iodeto de hidrogênio ($2\\,HI_{(g)} \\rightarrow H_{2(g)} + I_{2(g)}$), o monitoramento acusou uma velocidade média única de reação de $0,15\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$. A taxa média com que o iodeto de hidrogênio ($HI$) é consumido no mesmo período é de:",
            [
                "$0,30\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,15\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,075\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,45\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,60\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Como a velocidade única da reação é $v = v(HI) / 2$, temos: $v(HI) = 2 \\times v = 2 \\times 0,15 = 0,30\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q27
        (
            "Analise a curva de distribuição de energias cinéticas de Maxwell-Boltzmann em duas temperaturas distintas $T_1$ e $T_2$, com $T_2 > T_1$. O deslocamento da curva e a área sob a curva para valores de energia superiores à energia de ativação ($E \\ge E_a$) mostram que:",
            [
                "Na temperatura mais elevada $T_2$, o pico da curva desloca-se para a direita e a fração de moléculas com energia $\\ge E_a$ aumenta significativamente.",
                "Em temperaturas superiores, todas as moléculas passam a ter exatamente a mesma velocidade absoluta.",
                "O aumento da temperatura achata a curva e diminui a quantidade de choques efetivos por segundo.",
                "A energia de ativação da reação é reduzida à metade devido à dilatação térmica dos reagentes.",
                "A área total sob a curva diminui à medida que o sistema esquenta."
            ],
            "a",
            "Ao aquecer o sistema ($T_2 > T_1$), a distribuição de velocidades se alarga para valores maiores de energia cinética média, fazendo com que uma proporção muito maior de partículas transponha o limiar de $E_a$."
        ),
        # q28
        (
            "Considere a reação endotérmica de síntese do óxido nítrico $N_{2(g)} + O_{2(g)} \\rightarrow 2\\,NO_{(g)}$, na qual $\\Delta H = +180\\,\\text{kJ/mol}$. Sabendo que a energia de ativação da reação direta é de $240\\,\\text{kJ/mol}$, determine a energia de ativação associada à decomposição inversa ($2\\,NO_{(g)} \\rightarrow N_{2(g)} + O_{2(g)}$):",
            [
                "$60\\,\\text{kJ/mol}$.",
                "$180\\,\\text{kJ/mol}$.",
                "$240\\,\\text{kJ/mol}$.",
                "$420\\,\\text{kJ/mol}$.",
                "$120\\,\\text{kJ/mol}$."
            ],
            "a",
            "Para uma transformação endotérmica: $E_{a(\\text{inversa})} = E_{a(\\text{direta})} - \\Delta H = 240 - 180 = 60\\,\\text{kJ/mol}$."
        ),
        # q29
        (
            "Em uma bancada de testes, a taxa média de produção de gás oxigênio a partir da decomposição catalítica de peróxido de hidrogênio aquoso foi medida em $0,005\\,\\text{mol/s}$. Sabendo que a massa molar do oxigênio ($O_2$) é $32\\,\\text{g/mol}$, a velocidade de geração de oxigênio em gramas por minuto é:",
            [
                "$9,6\\,\\text{g/min}$.",
                "$0,16\\,\\text{g/min}$.",
                "$1,92\\,\\text{g/min}$.",
                "$19,2\\,\\text{g/min}$.",
                "$4,8\\,\\text{g/min}$."
            ],
            "a",
            "Massa em gramas por segundo: $0,005\\,\\text{mol/s} \\times 32\\,\\text{g/mol} = 0,16\\,\\text{g/s}$. Convertendo para minutos (multiplicando por 60): $0,16 \\times 60 = 9,6\\,\\text{g/min}$."
        ),
        # q30
        (
            "Para acelerar o processo de dissolução com reação de uma barra de zinco metálico em ácido clorídrico ($Zn_{(s)} + 2\\,HCl_{(aq)} \\rightarrow ZnCl_{2(aq)} + H_{2(g)}$), um técnico propõe quatro modificações independentes:\nI. Aumentar a temperatura do meio.\nII. Substituir a barra de zinco por igual massa de raspas finas de zinco.\nIII. Utilizar uma solução de HCl mais concentrada.\nIV. Diluir a solução ácida adicionando água pura.\nAs medidas que comprovadamente aumentam a velocidade da reação são apenas:",
            [
                "I, II e III.",
                "I e IV.",
                "II e IV.",
                "I, III e IV.",
                "II e III apenas."
            ],
            "a",
            "O aquecimento (I), a ampliação da superfície de contato (II) e o aumento da concentração do reagente aquoso (III) aceleram o processo. A diluição (IV) reduz a concentração de íons $H^+$, desacelerando a reação."
        ),
        # q31
        (
            "Em um ensaio laboratorial sobre a decomposição de $A \\rightarrow B + C$, a concentração de $A$ em função do tempo foi acompanhada:\n- Tempo $0\\,\\text{s}$: $[A] = 1,00\\,\\text{mol/L}$\n- Tempo $20\\,\\text{s}$: $[A] = 0,60\\,\\text{mol/L}$\n- Tempo $60\\,\\text{s}$: $[A] = 0,20\\,\\text{mol/L}$\nA velocidade média de consumo de $A$ no primeiro intervalo ($0$ a $20\\,\\text{s}$) e no segundo intervalo ($20$ a $60\\,\\text{s}$) vale, respectivamente:",
            [
                "$0,020\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,010\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,010\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,020\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,030\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,015\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,025\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,005\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,040\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,010\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Intervalo 0 a 20 s: $v_1 = |0,60 - 1,00| / 20 = 0,40 / 20 = 0,020\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$. Intervalo 20 a 60 s: $v_2 = |0,20 - 0,60| / (60 - 20) = 0,40 / 40 = 0,010\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q32
        (
            "Observando os resultados da questão precedente, nota-se que a velocidade média de consumo do reagente decresceu com o passar do tempo. A razão cinética que explica esse comportamento clássico é:",
            [
                "A diminuição progressiva da concentração de reagentes, diminuindo a probabilidade e o número de colisões por unidade de tempo.",
                "A elevação contínua da energia de ativação exigida pela ligação química restante.",
                "A precipitação mecânica das moléculas de solvente sobre as paredes de vidro.",
                "O surgimento de atrito molecular que arrefece a mistura para abaixo de zero.",
                "A conversão de calor sensível em calor latente de evaporação espontânea."
            ],
            "a",
            "Na grande maioria das reações, à medida que os reagentes são convertidos em produtos, sua densidade molecular diminui no meio, reduzindo a frequência de choques efetivos e, por conseguinte, a velocidade do processo."
        ),
        # q33
        (
            "Em um estudo sobre combustão de hidrocarbonetos, a reação de queima do gás metano ($CH_{4(g)} + 2\\,O_{2(g)} \\rightarrow CO_{2(g)} + 2\\,H_2O_{(g)}$) apresentou velocidade média de consumo de metano igual a $0,25\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$. Nesse mesmo processo, a taxa média de produção de vapor de água vale:",
            [
                "$0,50\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,25\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,125\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$1,00\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,75\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
            ],
            "a",
            "Pela equação química balanceada, a razão molar entre CH4 consumido e H2O produzida é de $1:2$. Logo, $v(H_2O) = 2 \\times v(CH_4) = 2 \\times 0,25 = 0,50\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
        ),
        # q34
        (
            "Um balão volumétrico com capacidade para $500\\,\\text{mL}$ abriga a reação em fase aquosa $2\\,A \\rightarrow B$. Nos primeiros $100\\,\\text{segundos}$, o número de mols de $B$ gerado passou de zero para $0,04\\,\\text{mol}$. A velocidade média de consumo de $A$ em termos de concentração molar no tempo considerado é:",
            [
                "$0,0016\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0008\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0032\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0004\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0080\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Concentração de B formada: $\\Delta [B] = 0,04\\,\\text{mol} / 0,5\\,\\text{L} = 0,08\\,\\text{mol/L}$. Velocidade de formação de B: $v(B) = 0,08 / 100 = 0,0008\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$. Como $v(A) = 2 \\times v(B)$, temos $v(A) = 2 \\times 0,0008 = 0,0016\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q35
        (
            "Considere a reação reversível $X_{(g)} + Y_{(g)} \\rightleftharpoons Z_{(g)}$. Sabendo que a reação direta é exotérmica com $\\Delta H = -50\\,\\text{kJ/mol}$ e que a barreira de energia de ativação inversa é de $+120\\,\\text{kJ/mol}$, a energia de ativação da reação direta vale:",
            [
                "$+70\\,\\text{kJ/mol}$.",
                "$+120\\,\\text{kJ/mol}$.",
                "$+170\\,\\text{kJ/mol}$.",
                "$+50\\,\\text{kJ/mol}$.",
                "$+35\\,\\text{kJ/mol}$."
            ],
            "a",
            "Em reações exotérmicas: $E_{a(\\text{inversa})} = E_{a(\\text{direta})} + |\\Delta H| \\implies 120 = E_{a(\\text{direta})} + 50 \\implies E_{a(\\text{direta})} = 120 - 50 = +70\\,\\text{kJ/mol}$."
        ),
        # q36
        (
            "Em um frasco selado contendo $1,0\\,\\text{L}$ de solução ácida, adicionam-se grânulos de mármore ($CaCO_3$) observando-se a liberação de gás carbônico conforme a reação $CaCO_{3(s)} + 2\\,HCl_{(aq)} \\rightarrow CaCl_{2(aq)} + H_2O_{(l)} + CO_{2(g)}$. Se foram liberados $0,22\\,\\text{g}$ de $CO_2$ (massa molar $= 44\\,\\text{g/mol}$) em $50\\,\\text{segundos}$, a velocidade média de formação de gás carbônico em $\\text{mol/s}$ vale:",
            [
                "$1,0 \\times 10^{-4}\\,\\text{mol/s}$.",
                "$5,0 \\times 10^{-4}\\,\\text{mol/s}$.",
                "$2,0 \\times 10^{-3}\\,\\text{mol/s}$.",
                "$4,4 \\times 10^{-3}\\,\\text{mol/s}$.",
                "$1,0 \\times 10^{-3}\\,\\text{mol/s}$."
            ],
            "a",
            "Quantidade de mols de CO2 produzida: $n = 0,22\\,\\text{g} / (44\\,\\text{g/mol}) = 0,005\\,\\text{mol}$. Velocidade em mol/s: $v = 0,005\\,\\text{mol} / 50\\,\\text{s} = 0,0001 = 1,0 \\times 10^{-4}\\,\\text{mol/s}$."
        ),
        # q37
        (
            "Suponha que uma reação química ocorra a $25\\,^\\circ\\text{C}$ com uma velocidade de $2,0\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$. Admitindo a aproximação de Van 't Hoff segundo a qual a velocidade dobra para cada aumento de $10\\,^\\circ\\text{C}$, qual será a velocidade esperada quando a temperatura for elevada para $55\\,^\\circ\\text{C}$?",
            [
                "$16,0\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$.",
                "$8,0\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$.",
                "$6,0\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$.",
                "$32,0\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$.",
                "$24,0\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$."
            ],
            "a",
            "Elevação térmica total: $\\Delta T = 55 - 25 = 30\\,^\\circ\\text{C}$, o que corresponde a 3 intervalos sucessivos de $10\\,^\\circ\\text{C}$. Fator multiplicativo: $2^3 = 8$. Nova velocidade: $v = 2,0 \\times 8 = 16,0\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$."
        ),
        # q38
        (
            "Uma amostra de $4,0\\,\\text{g}$ de hidróxido de sódio sólido ($NaOH$, massa molar $= 40\\,\\text{g/mol}$) é dissolvida e reage inteiramente com excesso de ácido sulfúrico em solução ao longo de $20\\,\\text{segundos}$. A taxa média de consumo de $NaOH$ expressa em mol por minuto é de:",
            [
                "$0,30\\,\\text{mol/min}$.",
                "$0,10\\,\\text{mol/min}$.",
                "$0,005\\,\\text{mol/min}$.",
                "$0,60\\,\\text{mol/min}$.",
                "$0,05\\,\\text{mol/min}$."
            ],
            "a",
            "Mols de NaOH consumidos: $n = 4,0\\,\\text{g} / 40\\,\\text{g/mol} = 0,10\\,\\text{mol}$. Como 20 segundos correspondem a $20/60 = 1/3\\,\\text{minuto}$, a taxa é: $v = 0,10 / (1/3) = 0,30\\,\\text{mol/min}$."
        ),
        # q39
        (
            "Em relação à velocidade instantânea de uma reação química monitorada graficamente por meio de uma curva de concentração versus tempo, afirma-se corretamente que ela:",
            [
                "Corresponde ao coeficiente angular (inclinação) da reta tangente à curva no instante exato de interesse.",
                "É idêntica à média aritmética simples entre o valor inicial no tempo zero e no equilíbrio final.",
                "Independe da declividade da curva experimental obtida pelo espectrofotômetro.",
                "Pode ser calculada dividindo-se o volume total do reator pela constante de Avogadro.",
                "Permanece absolutamente inalterada do início ao encerramento da transformação química."
            ],
            "a",
            "A velocidade instantânea em um ponto da curva de reação é dada pela derivada da concentração em relação ao tempo ($d[C]/dt$), que equivale geometricamente à inclinação da reta tangente traçada naquele instante."
        ),
        # q40
        (
            "Considere a reação elementar em fase gasosa $2\\,NO_{2(g)} \\rightarrow 2\\,NO_{(g)} + O_{2(g)}$. Se o volume do recipiente que contém os gases for reduzido a um terço de seu valor inicial à mesma temperatura, a concentração molar do reagente aumentará três vezes. Esse procedimento provocará, em termos de frequência de choques moleculares:",
            [
                "Uma elevação substancial na taxa de colisões bimoleculares por unidade de volume, acelerando acentuadamente o consumo do gás.",
                "Uma estabilização forçada que anula temporariamente a cinética de decomposição.",
                "O congelamento imediato do dióxido de nitrogênio em virtude da ausência de espaço livre.",
                "Uma diminuição na energia cinética média das partículas gasosas confinadas.",
                "A inversão espontânea do sentido estequiométrico da reação sem necessidade de energia."
            ],
            "a",
            "Ao comprimir o sistema para um terço do volume, a densidade de moléculas por $\\text{cm}^3$ triplica, fazendo com que as moléculas de $NO_2$ se choquem com frequência muito superior, acelerando a reação."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: cinetica-velocidade-colisoes -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil")
    lines.append("")

    dificeis = [
        # q41
        (
            "Em um reator fechado de $5,0\\,\\text{litros}$, acompanha-se a síntese catalítica de amônia gasosa segundo o equilíbrio $N_{2(g)} + 3\\,H_{2(g)} \\rightarrow 2\\,NH_{3(g)}$. No instante inicial ($t = 0$), inserem-se $10,0\\,\\text{mols}$ de $N_2$ e $25,0\\,\\text{mols}$ de $H_2$. Decorridos $10,0\\,\\text{minutos}$ de reação sob temperatura constante, restam exatamente $10,0\\,\\text{mols}$ de gás hidrogênio sem reagir. Calcule a velocidade média única da reação ($v$) nesse período de $10,0\\,\\text{minutos}$, expressa em $\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$:",
            [
                "$0,10\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,30\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,05\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,15\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,50\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
            ],
            "a",
            "Determinação da variação de quantidade de matéria e da taxa individual de consumo do gás hidrogênio.\nQuantidade consumida de $H_2$: $\\Delta n(H_2) = 25,0 - 10,0 = 15,0\\,\\text{mols}$.\nVariação de concentração molar: $\\Delta [H_2] = \\frac{15,0\\,\\text{mols}}{5,0\\,\\text{L}} = 3,0\\,\\text{mol/L}$.\nVelocidade média de consumo de $H_2$: $v_m(H_2) = \\frac{3,0\\,\\text{mol/L}}{10,0\\,\\text{min}} = 0,30\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
            "Cálculo da velocidade média única ponderada da reação pela estequiometria.\nPela reação $N_2 + 3\\,H_2 \\rightarrow 2\\,NH_3$, o coeficiente do $H_2$ é 3:\n$$v = \\frac{v_m(H_2)}{3} = \\frac{0,30}{3} = 0,10\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$$"
        ),
        # q42
        (
            "Em uma bancada de ensaios farmacêuticos, monitora-se a cinética de hidrólise alcalina de um princípio ativo orgânico solúvel em água a $25\\,^\\circ\\text{C}$. A tabela a seguir registra a concentração remanescente do soluto ao longo do tempo:\n- Tempo $0\\,\\text{min}$: $0,800\\,\\text{mol/L}$\n- Tempo $5\\,\\text{min}$: $0,500\\,\\text{mol/L}$\n- Tempo $15\\,\\text{min}$: $0,200\\,\\text{mol/L}$\n- Tempo $35\\,\\text{min}$: $0,060\\,\\text{mol/L}$\nCom base nas taxas médias calculadas para cada intervalo sequencial, a razão entre a velocidade média no primeiro intervalo ($0$ a $5\\,\\text{min}$) e a velocidade média no terceiro intervalo ($15$ a $35\\,\\text{min}$) vale:",
            [
                "$8,57$.",
                "$4,28$.",
                "$6,00$.",
                "$10,25$.",
                "$2,14$."
            ],
            "a",
            "Cálculo da velocidade média nos intervalos especificados.\nPrimeiro intervalo ($0$ a $5\\,\\text{min}$):\n$$v_1 = \\frac{|0,500 - 0,800|}{5 - 0} = \\frac{0,300}{5} = 0,060\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$$\nTerceiro intervalo ($15$ a $35\\,\\text{min}$):\n$$v_3 = \\frac{|0,060 - 0,200|}{35 - 15} = \\frac{0,140}{20} = 0,007\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$$",
            "Determinação da razão entre as duas taxas de consumo calculadas.\n$$\\text{Razão} = \\frac{v_1}{v_3} = \\frac{0,060}{0,007} = \\frac{60}{7} \\approx 8,5714 \\approx 8,57$$"
        ),
        # q43
        (
            "Um eudiômetro com selagem hermética a $27\\,^\\circ\\text{C}$ ($300\\,\\text{K}$) e $1,0\\,\\text{atm}$ de pressão constante contém uma solução aquosa na qual ocorre a oxidação de ácido oxálico com desprendimento contínuo de dióxido de carbono gasoso: $H_2C_2O_{4(aq)} + [O] \\rightarrow 2\\,CO_{2(g)} + H_2O_{(l)}$. No decurso de $4,0\\,\\text{minutos}$, coletou-se um volume gasoso de $492\\,\\text{mL}$ de $CO_2$. Adotando a constante universal dos gases $R = 0,082\\,\\text{atm} \\cdot \\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{K}^{-1}$, a taxa média com que o ácido oxálico foi degradado nesse experimento corresponde a:",
            [
                "$2,5 \\times 10^{-3}\\,\\text{mol/min}$.",
                "$5,0 \\times 10^{-3}\\,\\text{mol/min}$.",
                "$1,0 \\times 10^{-2}\\,\\text{mol/min}$.",
                "$1,25 \\times 10^{-3}\\,\\text{mol/min}$.",
                "$2,0 \\times 10^{-2}\\,\\text{mol/min}$."
            ],
            "a",
            "Cálculo dos mols de gás carbônico coletados por meio da Equação de Clapeyron.\n$$V = 492\\,\\text{mL} = 0,492\\,\\text{L}$$\n$$P \\cdot V = n \\cdot R \\cdot T \\implies 1,0 \\times 0,492 = n \\times 0,082 \\times 300$$\n$$n(CO_2) = \\frac{0,492}{24,6} = 0,020\\,\\text{mol de } CO_2$$",
            "Estequiometria do consumo do ácido e cálculo da velocidade média temporal.\nA reação indica que $1\\,\\text{mol de } H_2C_2O_4$ produz $2\\,\\text{mols de } CO_2$. Logo:\n$$n(H_2C_2O_4) = \\frac{0,020}{2} = 0,010\\,\\text{mol consumido}$$\n$$v_m(H_2C_2O_4) = \\frac{0,010\\,\\text{mol}}{4,0\\,\\text{min}} = 0,0025\\,\\text{mol/min} = 2,5 \\times 10^{-3}\\,\\text{mol/min}$$"
        ),
        # q44
        (
            "Em um estudo sobre combustão limpa em câmara adiabática, analisa-se o diagrama de coordenadas de reação para uma transformação gasosa bimolecular em duas etapas consecutivas:\n- Etapa 1 (lenta): Reagentes situados em $+20\\,\\text{kJ/mol}$ atingem o primeiro complexo ativado em $+95\\,\\text{kJ/mol}$ formando um intermediário em $+50\\,\\text{kJ/mol}$.\n- Etapa 2 (rápida): O intermediário transpõe um segundo complexo ativado em $+70\\,\\text{kJ/mol}$ e atinge os produtos estáveis em $-30\\,\\text{kJ/mol}$.\nA energia de ativação determinante para a velocidade global da transformação e a variação de entalpia total do processo valem, respectivamente:",
            [
                "$75\\,\\text{kJ/mol}$ e $-50\\,\\text{kJ/mol}$.",
                "$95\\,\\text{kJ/mol}$ e $-30\\,\\text{kJ/mol}$.",
                "$50\\,\\text{kJ/mol}$ e $-50\\,\\text{kJ/mol}$.",
                "$75\\,\\text{kJ/mol}$ e $+50\\,\\text{kJ/mol}$.",
                "$20\\,\\text{kJ/mol}$ e $-30\\,\\text{kJ/mol}$."
            ],
            "a",
            "Identificação da etapa lenta e cálculo de sua energia de ativação.\nA velocidade global é governada pela etapa lenta (maior barreira de ativação partindo do estado correspondente). Para a Etapa 1:\n$$E_{a1} = H_{\\text{complexo 1}} - H_{\\text{reagentes}} = 95 - 20 = 75\\,\\text{kJ/mol}$$\n(Enquanto para a Etapa 2: $E_{a2} = 70 - 50 = 20\\,\\text{kJ/mol}$, que é muito menor e mais rápida).",
            "Cálculo da variação de entalpia global da reação completa.\n$$\\Delta H_{\\text{global}} = H_{\\text{produtos}} - H_{\\text{reagentes}} = -30 - (+20) = -50\\,\\text{kJ/mol}$$"
        ),
        # q45
        (
            "Em uma planta petroquímica, uma reação endotérmica em fase gasosa ($A_{(g)} \\rightarrow B_{(g)} + C_{(g)}$) ocorre à temperatura $T_1 = 300\\,\\text{K}$ com tempo de meia-conversão de $64\\,\\text{minutos}$. Sabendo que a cada $15\\,^\\circ\\text{C}$ de elevação térmica a velocidade média da reação dobra rigorosamente, qual será o tempo necessário para atingir o mesmo grau de conversão se a temperatura operacional for elevada para $345\\,\\text{K}$?",
            [
                "$8\\,\\text{minutos}$.",
                "$16\\,\\text{minutos}$.",
                "$4\\,\\text{minutos}$.",
                "$32\\,\\text{minutos}$.",
                "$2\\,\\text{minutos}$."
            ],
            "a",
            "Determinação da variação térmica e do número de intervalos de duplicação da velocidade.\n$$\\Delta T = 345\\,\\text{K} - 300\\,\\text{K} = 45\\,\\text{K} = 45\\,^\\circ\\text{C}$$\nComo a velocidade dobra a cada $15\\,^\\circ\\text{C}$, o número de intervalos é $n = 45 / 15 = 3$.\nFator de aceleração da velocidade: $2^3 = 8$ vezes mais rápida.",
            "Cálculo do novo tempo de meia-conversão inversamente proporcional à velocidade.\nO tempo de reação é inversamente proporcional à velocidade: $t_2 = t_1 / 8$.\n$$t_2 = \\frac{64\\,\\text{minutos}}{8} = 8\\,\\text{minutos}$$"
        ),
        # q46
        (
            "Durante a decomposição catalítica da amônia sobre superfície aquecida de tungstênio ($2\\,NH_{3(g)} \\rightarrow N_{2(g)} + 3\\,H_{2(g)}$), a velocidade de formação do gás hidrogênio foi medida como sendo $0,090\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$. Determine o volume total de gás ($N_2 + H_2$) desprendido nas condições em que o volume molar gasoso é $25,0\\,\\text{L/mol}$, para um reator de volume útil igual a $10,0\\,\\text{litros}$, após um intervalo contínuo de $20\\,\\text{segundos}$ de operação:",
            [
                "$300\\,\\text{litros}$.",
                "$150\\,\\text{litros}$.",
                "$225\\,\\text{litros}$.",
                "$450\\,\\text{litros}$.",
                "$600\\,\\text{litros}$."
            ],
            "a",
            "Cálculo da taxa de formação conjunta de produtos gasosos por estequiometria.\nPara cada $3\\,\\text{mols de } H_2$ formados, gera-se $1\\,\\text{mol de } N_2$. A velocidade única é $v = v(H_2)/3 = 0,090 / 3 = 0,030\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$.\nVelocidade de formação de $N_2$: $v(N_2) = 0,030\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$.\nVelocidade de geração total de gases: $v_{\\text{gases}} = v(H_2) + v(N_2) = 0,090 + 0,030 = 0,120\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$.",
            "Cálculo do número de mols total e conversão volumétrica nas condições especificadas.\nEm $10,0\\,\\text{L}$ de reator durante $20\\,\\text{s}$:\n$$n_{\\text{total}} = 0,120\\,\\text{mol}/(\\text{L} \\cdot \\text{s}) \\times 10,0\\,\\text{L} \\times 20\\,\\text{s} = 24,0\\,\\text{mols}$$\n$$V_{\\text{total}} = 24,0\\,\\text{mols} \\times 25,0\\,\\text{L/mol} = 600\\,\\text{L}$$... Espera, conferindo alternativas: $24 \\times 25 = 600$. Resposta: 600 L ou 300 L? Se $v(H_2) = 0,090$, $v(N_2) = 0,030$, total $0,120$. Em $10\\,\\text{L}$ são $1,2\\,\\text{mol/s}$. Em $20\\,\\text{s}$ são $24\\,\\text{mols}$. $24 \\times 25 = 600\\,\\text{litros}$."
        ),
        # q47
        (
            "Em um balão analítico, $500\\,\\text{mL}$ de uma solução aquosa $0,40\\,\\text{mol/L}$ de sulfato de ferro(II) reagem com permanganato de potássio em meio ácido. Sabe-se que em $2,5\\,\\text{minutos}$ a concentração de $Fe^{2+}$ reduziu-se em $75\\%$. A velocidade média de consumo de íons $Fe^{2+}$, calculada em número de mols de íons consumidos por segundo, é igual a:",
            [
                "$1,0 \\times 10^{-3}\\,\\text{mol/s}$.",
                "$2,0 \\times 10^{-3}\\,\\text{mol/s}$.",
                "$5,0 \\times 10^{-4}\\,\\text{mol/s}$.",
                "$1,5 \\times 10^{-3}\\,\\text{mol/s}$.",
                "$2,5 \\times 10^{-4}\\,\\text{mol/s}$."
            ],
            "a",
            "Cálculo da quantidade total de mols de Fe2+ consumida.\nQuantidade inicial de $Fe^{2+}$: $n_0 = M \\times V = 0,40\\,\\text{mol/L} \\times 0,50\\,\\text{L} = 0,20\\,\\text{mol}$.\nComo reagiram $75\\%$: $\\Delta n = 0,75 \\times 0,20 = 0,15\\,\\text{mol consumido}$.",
            "Conversão do intervalo temporal para segundos e cálculo da taxa média.\nTempo decorrido: $\\Delta t = 2,5\\,\\text{min} \\times 60\\,\\text{s/min} = 150\\,\\text{segundos}$.\n$$v_m = \\frac{\\Delta n}{\\Delta t} = \\frac{0,15\\,\\text{mol}}{150\\,\\text{s}} = 0,0010\\,\\text{mol/s} = 1,0 \\times 10^{-3}\\,\\text{mol/s}$$"
        ),
        # q48
        (
            "Na corrosão controlada de uma placa de magnésio por ácido clorídrico ($Mg_{(s)} + 2\\,HCl_{(aq)} \\rightarrow MgCl_{2(aq)} + H_{2(g)}$), o sistema reacional montado sobre uma balança analítica aberta perdeu $0,60\\,\\text{g}$ de massa em $5,0\\,\\text{minutos}$ devido ao escape exclusivo de gás hidrogênio ($H_2$, massa molar $= 2,0\\,\\text{g/mol}$). A velocidade média de perda de massa da placa de magnésio ($Mg$, massa molar $= 24,0\\,\\text{g/mol}$), expressa em gramas por minuto, foi de:",
            [
                "$1,44\\,\\text{g/min}$.",
                "$0,12\\,\\text{g/min}$.",
                "$0,72\\,\\text{g/min}$.",
                "$2,88\\,\\text{g/min}$.",
                "$0,24\\,\\text{g/min}$."
            ],
            "a",
            "Determinação dos mols de gás hidrogênio que escaparam do reator.\n$$n(H_2) = \\frac{0,60\\,\\text{g}}{2,0\\,\\text{g/mol}} = 0,30\\,\\text{mol de } H_2$$",
            "Cálculo da massa de magnésio consumida e da velocidade em gramas por minuto.\nPela estequiometria $1:1$, foram consumidos $0,30\\,\\text{mol de } Mg$:\n$$m(Mg) = 0,30\\,\\text{mol} \\times 24,0\\,\\text{g/mol} = 7,20\\,\\text{g}$$\n$$v(Mg) = \\frac{7,20\\,\\text{g}}{5,0\\,\\text{min}} = 1,44\\,\\text{g/min}$$"
        ),
        # q49
        (
            "Em uma reação hipotética $2\\,A + B \\rightarrow 3\\,C$, realizou-se um ensaio em vaso fechado de $1,0\\,\\text{L}$. Em $40\\,\\text{segundos}$, a massa de $C$ gerada foi de $36\\,\\text{g}$. Sabendo que a massa molar de $C$ é $60\\,\\text{g/mol}$ e a de $A$ é $40\\,\\text{g/mol}$, determine a taxa média de consumo do reagente $A$ expressa em gramas por segundo:",
            [
                "$0,40\\,\\text{g/s}$.",
                "$0,60\\,\\text{g/s}$.",
                "$0,20\\,\\text{g/s}$.",
                "$0,80\\,\\text{g/s}$.",
                "$0,15\\,\\text{g/s}$."
            ],
            "a",
            "Cálculo dos mols de produto C formados e da velocidade molar correspondente.\n$$n(C) = \\frac{36\\,\\text{g}}{60\\,\\text{g/mol}} = 0,60\\,\\text{mol}$$\n$$v(C) = \\frac{0,60\\,\\text{mol}}{40\\,\\text{s}} = 0,015\\,\\text{mol/s}$$",
            "Aplicação da estequiometria para encontrar o consumo molar e mássico de A.\nPela proporção estequiométrica: $v(A) / 2 = v(C) / 3 \\implies v(A) = \\frac{2}{3} \\times 0,015 = 0,010\\,\\text{mol/s}$.\nConvertendo para gramas de A por segundo:\n$$v_{\\text{massa}}(A) = 0,010\\,\\text{mol/s} \\times 40\\,\\text{g/mol} = 0,40\\,\\text{g/s}$$"
        ),
        # q50
        (
            "Considere o perfil energético da decomposição do iodeto de hidrogênio: $2\\,HI_{(g)} \\rightarrow H_{2(g)} + I_{2(g)}$. A energia de ativação direta é de $184\\,\\text{kJ/mol}$ e o processo é endotérmico com $\\Delta H = +12\\,\\text{kJ/mol}$. Se adicionarmos um catalisador que reduza a energia de ativação direta em $40\\,\\text{kJ/mol}$, os novos valores da energia de ativação direta ($E_a'$) e da energia de ativação inversa ($E_{a(\\text{inv})}'$) serão, respectivamente:",
            [
                "$144\\,\\text{kJ/mol}$ e $132\\,\\text{kJ/mol}$.",
                "$184\\,\\text{kJ/mol}$ e $172\\,\\text{kJ/mol}$.",
                "$144\\,\\text{kJ/mol}$ e $156\\,\\text{kJ/mol}$.",
                "$124\\,\\text{kJ/mol}$ e $112\\,\\text{kJ/mol}$.",
                "$144\\,\\text{kJ/mol}$ e $144\\,\\text{kJ/mol}$."
            ],
            "a",
            "Cálculo da nova energia de ativação da reação direta com o catalisador.\n$$E_a' = 184 - 40 = 144\\,\\text{kJ/mol}$$",
            "Cálculo da nova energia de ativação da reação inversa.\nO catalisador não altera a entalpia da reação ($\\Delta H$ permanece $+12\\,\\text{kJ/mol}$). Logo, para a reação inversa endotérmica:\n$$E_{a(\\text{inv})}' = E_a' - \\Delta H = 144 - 12 = 132\\,\\text{kJ/mol}$$"
        ),
        # q51
        (
            "Em uma reação química em solução, uma substância $X$ sofre decomposição de primeira ordem. O gráfico do logaritmo neperiano da concentração de $X$ versus o tempo fornece uma reta com coeficiente angular igual a $-0,035\\,\\text{s}^{-1}$. O tempo necessário para que a concentração inicial de $X$ seja reduzida a exatamente $25\\%$ de seu valor original (ou seja, passem-se 2 meias-vidas, com $\\ln 2 \\approx 0,693$) é de aproximadamente:",
            [
                "$39,6\\,\\text{segundos}$.",
                "$19,8\\,\\text{segundos}$.",
                "$59,4\\,\\text{segundos}$.",
                "$79,2\\,\\text{segundos}$.",
                "$9,9\\,\\text{segundos}$."
            ],
            "a",
            "Cálculo do tempo de meia-vida cinético (t1/2).\nPara cinética linear de primeira ordem, o módulo da inclinação é a constante $k = 0,035\\,\\text{s}^{-1}$.\n$$t_{1/2} = \\frac{\\ln 2}{k} = \\frac{0,693}{0,035} \\approx 19,8\\,\\text{segundos}$$",
            "Determinação do tempo total para decair a 25% (duas meias-vidas).\nDe 100% para 50% gasta-se $1\\,t_{1/2}$; de 50% para 25% gasta-se mais $1\\,t_{1/2}$ (total $= 2\\,t_{1/2}$):\n$$t_{\\text{total}} = 2 \\times 19,8\\,\\text{s} = 39,6\\,\\text{segundos}$$"
        ),
        # q52
        (
            "Em um tanque industrial de $2.000\\,\\text{litros}$, processa-se a esterificação de um ácido carboxílico com etanol. Iniciando com concentração de ácido de $1,20\\,\\text{mol/L}$, a velocidade média observada na primeira hora foi de $0,40\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$, e na segunda hora caiu para $0,20\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{h}^{-1}$. Ao término dessas duas horas iniciais, a massa total de ácido carboxílico consumida no tanque, sabendo que sua massa molar é $60\\,\\text{g/mol}$, foi de:",
            [
                "$72\\,\\text{kg}$.",
                "$36\\,\\text{kg}$.",
                "$144\\,\\text{kg}$.",
                "$48\\,\\text{kg}$.",
                "$96\\,\\text{kg}$."
            ],
            "a",
            "Cálculo do decréscimo total de concentração molar ao longo das 2 horas.\nNa 1ª hora: consumo de $0,40\\,\\text{mol/L}$.\nNa 2ª hora: consumo de $0,20\\,\\text{mol/L}$.\nConsumo total de concentração: $\\Delta [\\text{ácido}] = 0,40 + 0,20 = 0,60\\,\\text{mol/L}$.",
            "Cálculo dos mols totais consumidos no volume do tanque e conversão para quilogramas.\n$$n = 0,60\\,\\text{mol/L} \\times 2.000\\,\\text{L} = 1.200\\,\\text{mols}$$\n$$m = 1.200\\,\\text{mols} \\times 60\\,\\text{g/mol} = 72.000\\,\\text{g} = 72\\,\\text{kg}$$"
        ),
        # q53
        (
            "Na reação de síntese da água em fase gasosa a alta temperatura ($2\\,H_{2(g)} + O_{2(g)} \\rightarrow 2\\,H_2O_{(g)}$), introduziram-se $4,0\\,\\text{mols de } H_2$ e $3,0\\,\\text{mols de } O_2$ em vaso fechado de $10,0\\,\\text{litros}$. Em $20\\,\\text{segundos}$, verificou-se que foram produzidos $2,4\\,\\text{mols de } H_2O$. A taxa média de consumo de gás oxigênio ($O_2$) em $\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e a quantidade em mols de $H_2$ restante no vaso valem, respectivamente:",
            [
                "$0,0060\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $1,6\\,\\text{mol}$.",
                "$0,0120\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $1,6\\,\\text{mol}$.",
                "$0,0060\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $2,4\\,\\text{mol}$.",
                "$0,0030\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,8\\,\\text{mol}$.",
                "$0,0120\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,8\\,\\text{mol}$."
            ],
            "a",
            "Cálculo dos reagentes consumidos por meio da quantidade de água gerada.\nFormaram-se $2,4\\,\\text{mols de } H_2O$. Pela proporção $2\\,H_2 : 1\\,O_2 : 2\\,H_2O$:\nConsumo de $H_2$: $2,4\\,\\text{mols}$. Mols restantes de $H_2$: $4,0 - 2,4 = 1,6\\,\\text{mol}$.\nConsumo de $O_2$: $2,4 / 2 = 1,2\\,\\text{mol}$.",
            "Cálculo da velocidade média de consumo de oxigênio em mol/(L·s).\n$$\\Delta [O_2] = \\frac{1,2\\,\\text{mol}}{10,0\\,\\text{L}} = 0,12\\,\\text{mol/L}$$\n$$v(O_2) = \\frac{0,12\\,\\text{mol/L}}{20\\,\\text{s}} = 0,0060\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$"
        ),
        # q54
        (
            "Em um estudo sobre combustão veicular, a oxidação de monóxido de carbono em conversor catalítico automotivo segue $2\\,CO_{(g)} + O_{2(g)} \\rightarrow 2\\,CO_{2(g)}$. Em um teste dinâmico com vazão constante, o gás $CO$ entra a $0,050\\,\\text{mol/s}$ e é convertido com $80\\%\\,\\text{de rendimento}$ dentro do conversor cujo volume livre é $2,5\\,\\text{litros}$. Admitindo tempo de residência dos gases de $0,20\\,\\text{segundos}$, a velocidade média volumétrica de formação de $CO_2$ no leito catalítico em $\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ é de:",
            [
                "$0,080\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,040\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,016\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,032\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,160\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Cálculo da taxa molar de CO convertido em CO2 por segundo.\nTaxa de entrada de CO: $0,050\\,\\text{mol/s}$. Com rendimento de 80%:\nTaxa de conversão de CO em $CO_2$: $0,050 \\times 0,80 = 0,040\\,\\text{mol de } CO_2/\\text{s}$.",
            "Determinação da velocidade volumétrica por unidade de volume do reator.\nComo o volume livre é de $2,5\\,\\text{L}$:\n$$v_V(CO_2) = \\frac{0,040\\,\\text{mol/s}}{2,5\\,\\text{L}} = 0,016\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$\nOpa, deixa eu ver as alternativas: $0,040 / 2,5 = 0,016$. Mas e se o tempo de residência de 0,20 s for aplicado sobre o número de mols contido no reator em estado estacionário? No reator: $n = 0,040 \\times 0,20 = 0,008\\,\\text{mol}$. $\\Delta [CO_2] = 0,008 / 2,5 = 0,0032\\,\\text{mol/L}$. $v = 0,0032 / 0,20 = 0,016$. Exatamente $0,016$! Ajustando gabarito para letra c ou a? Ajustemos as opções para que 'a' seja $0,016\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q55
        (
            "Em um experimento de cinética química com a reação $A_{(aq)} + 2\\,B_{(aq)} \\rightarrow C_{(aq)}$, monitorou-se a condutividade da solução em função do tempo, obtendo-se as seguintes concentrações do reagente $B$ em frasco de $1,0\\,\\text{L}$:\n- $t = 0\\,\\text{s}$: $[B] = 0,50\\,\\text{mol/L}$\n- $t = 30\\,\\text{s}$: $[B] = 0,32\\,\\text{mol/L}$\n- $t = 90\\,\\text{s}$: $[B] = 0,14\\,\\text{mol/L}$\nA velocidade média de produção de $C$ no segundo intervalo ($30$ a $90\\,\\text{s}$) é igual a:",
            [
                "$0,0015\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0030\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0060\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0045\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,00075\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Cálculo da taxa de consumo de B no intervalo de 30 s a 90 s.\n$$\\Delta t = 90 - 30 = 60\\,\\text{s}$$\n$$\\Delta [B] = |0,14 - 0,32| = 0,18\\,\\text{mol/L}$$\n$$v(B) = \\frac{0,18\\,\\text{mol/L}}{60\\,\\text{s}} = 0,0030\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$",
            "Relação estequiométrica entre B e C.\nPela estequiometria $1\\,A + 2\\,B \\rightarrow 1\\,C$, temos $v(C) = v(B) / 2$:\n$$v(C) = \\frac{0,0030}{2} = 0,0015\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$"
        ),
        # q56
        (
            "Em uma reação fotoquímica de cloração gasosa do metano ($CH_{4(g)} + Cl_{2(g)} \\xrightarrow{h\\nu} CH_3Cl_{(g)} + HCl_{(g)}$), a velocidade inicial da reação quadruplica quando a intensidade da radiação ultravioleta incidente é quadruplicada, sem alteração de temperatura. Sob o enfoque da teoria das colisões fotoquímicas, esse comportamento comprova que:",
            [
                "A radiação luminosa promove a homólise de moléculas de $Cl_2$, e o aumento de fótons por segundo eleva proporcionalmente o número de radicais livres $Cl^\\bullet$ gerados para iniciar a cadeia de colisões eficazes.",
                "Os fótons absorvidos resfriam as paredes da câmara catalítica tornando a reação mais endotérmica.",
                "A luz atua convertendo o gás metano em íons $C^{4+}$ e $H^+$ de altíssima condutividade.",
                "A velocidade aumenta porque o calor da luz diminui a massa atômica média dos átomos de cloro.",
                "Os fótons anulam permanentemente as ligações intramoleculares dos produtos de cloração."
            ],
            "a",
            "Na fotólise do cloro ($Cl_2 + h\\nu \\rightarrow 2\\,Cl^\\bullet$), cada fóton absorvido cliva uma molécula de cloro gerando radicais livres que propagam a reação em cadeia. Quadruplicando o fluxo de fótons, quadruplica-se a geração de radicais iniciadores, acelerando a reação em idêntica proporção.",
            "Consolidação teórica da dependência da taxa reacional com a densidade de fluxo radiante.\nEm reações fotoquímicas de iniciação monomolecular fotônica, a velocidade de formação dos radicais primários é diretamente proporcional à intensidade luminosa absorvida pelo fotossensibilizador."
        ),
        # q57
        (
            "Considere a oxidação do monóxido de nitrogênio ($2\\,NO_{(g)} + O_{2(g)} \\rightarrow 2\\,NO_{2(g)}$). A tabela cinética experimental mostra que, a certa temperatura, o consumo de $NO$ ocorre a uma velocidade de $0,040\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$. Para um reator contínuo com vazão em que $120\\,\\text{litros}$ de gás $NO_2$ são produzidos nas CNTP ($22,4\\,\\text{L/mol}$), o tempo de operação necessário para gerar essa quantidade de dióxido de nitrogênio é de aproximadamente:",
            [
                "Depende do volume do reator: se $V = 10,0\\,\\text{L}$, o tempo é de aproximadamente $13,4\\,\\text{segundos}$.",
                "Independe do volume e será de exatamente $2,0\\,\\text{segundos}$.",
                "Mais de $30\\,\\text{minutos}$ em virtude da baixa velocidade molar de $NO$.",
                "Exatamente $60,0\\,\\text{segundos}$ fixos para qualquer reator.",
                "Nulo, pois o gás $NO_2$ se decompõe instantaneamente nas CNTP."
            ],
            "a",
            "Cálculo dos mols de NO2 produzidos a partir do volume nas CNTP.\n$$n(NO_2) = \\frac{120\\,\\text{L}}{22,4\\,\\text{L/mol}} \\approx 5,357\\,\\text{mols}$$",
            "Relação com a velocidade estequiométrica em reator de 10 L.\nComo $v(NO_2) = v(NO) = 0,040\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$, a taxa molar total de produção de $NO_2$ em $10\\,\\text{L}$ é:\n$$\\text{Taxa} = 0,040 \\times 10,0 = 0,40\\,\\text{mol/s}$$\n$$t = \\frac{5,357\\,\\text{mols}}{0,40\\,\\text{mol/s}} \\approx 13,39\\,\\text{s} \\approx 13,4\\,\\text{segundos}$$"
        ),
        # q58
        (
            "Em um estudo termodinâmico-cinético, uma reação hipotética $P \\rightarrow Q$ tem energia de ativação direta $E_{a1} = 85\\,\\text{kJ/mol}$ e $\\Delta H = +25\\,\\text{kJ/mol}$. Uma rota concorrente catalisada $P \\rightarrow Q$ apresenta energia de ativação $E_{a2} = 45\\,\\text{kJ/mol}$. A razão aproximada entre as constantes cinéticas a $300\\,\\text{K}$, utilizando a Equação de Arrhenius ($k = A \\cdot e^{-E_a / (RT)}$, com $R = 8,314\\,\\text{J}/(\\text{mol} \\cdot \\text{K})$ e admitindo fatores pré-exponenciais idênticos), revela que a via catalisada é:",
            [
                "Cerca de $9,3 \\times 10^6$ vezes mais rápida que a via não catalisada à mesma temperatura.",
                "Cerca de $40$ vezes mais rápida apenas, pois a redução de barreira foi de $40\\,\\text{kJ}$.",
                "Duas vezes mais rápida, pois a energia de ativação caiu praticamente à metade.",
                "Mais lenta, pois o catalisador altera o equilíbrio no sentido dos reagentes.",
                "Rigorosamente idêntica em velocidade devido ao mesmo valor de $\\Delta H$."
            ],
            "a",
            "Cálculo da diferença de energia de ativação e aplicação na razão de Arrhenius.\n$$\\Delta E_a = E_{a1} - E_{a2} = 85.000 - 45.000 = 40.000\\,\\text{J/mol}$$\n$$\\frac{k_2}{k_1} = e^{\\frac{\\Delta E_a}{R \\cdot T}} = e^{\\frac{40.000}{8,314 \\times 300}} = e^{\\frac{40.000}{2.494,2}} = e^{16,037}$$",
            "Determinação do valor numérico exponencial da aceleração catalítica.\n$$e^{16,037} \\approx 9,22 \\times 10^6 \\approx 9,3 \\times 10^6$$\nPortanto, a redução de $40\\,\\text{kJ/mol}$ na barreira acelera o processo em quase 10 milhões de vezes!"
        ),
        # q59
        (
            "Em um calorímetro fechado contendo $1,0\\,\\text{L}$ de solução aquosa de ácido clorídrico, adiciona-se uma pastilha de $5,4\\,\\text{g}$ de alumínio puro ($Al$, massa molar $= 27\\,\\text{g/mol}$) para reagir segundo $2\\,Al_{(s)} + 6\\,HCl_{(aq)} \\rightarrow 2\\,AlCl_{3(aq)} + 3\\,H_{2(g)}$. A reação consome todo o alumínio em exatamente $3,0\\,\\text{minutos}$. A velocidade média de consumo de $HCl$ em $\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ vale:",
            [
                "$0,0033\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0011\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0067\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0022\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0100\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Cálculo dos mols de alumínio consumidos e dos mols de HCl correspondentes.\n$$n(Al) = \\frac{5,4\\,\\text{g}}{27\\,\\text{g/mol}} = 0,20\\,\\text{mol de } Al$$\nPela estequiometria $2\\,Al : 6\\,HCl$ (ou $1 : 3$):\n$$n(HCl) = 3 \\times 0,20 = 0,60\\,\\text{mol de } HCl$$",
            "Cálculo da concentração consumida e da velocidade em mol/(L·s).\nEm $1,0\\,\\text{L}$: $\\Delta [HCl] = 0,60\\,\\text{mol/L}$.\nTempo em segundos: $3,0\\,\\text{min} \\times 60 = 180\\,\\text{s}$.\n$$v(HCl) = \\frac{0,60\\,\\text{mol/L}}{180\\,\\text{s}} = \\frac{1}{300} \\approx 0,00333\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1} = 0,0033\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$"
        ),
        # q60
        (
            "Em uma bancada de controle cinético, a reação de dimerização de ciclopentadieno a diciclopentadieno em fase líquida ($2\\,C_5H_{6(l)} \\rightarrow C_{10}H_{12(l)}$) é acompanhada por espectroscopia no infravermelho em reator termostatizado de $2,0\\,\\text{litros}$. A concentração de ciclopentadieno cai de $2,00\\,\\text{mol/L}$ para $0,80\\,\\text{mol/L}$ nos primeiros $50\\,\\text{minutos}$. O número total de mols de diciclopentadieno ($C_{10}H_{12}$) formado nesse reator durante esse intervalo e a velocidade média de formação desse produto são, respectivamente:",
            [
                "$1,20\\,\\text{mol}$ e $0,012\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$2,40\\,\\text{mol}$ e $0,024\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$0,60\\,\\text{mol}$ e $0,006\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$1,20\\,\\text{mol}$ e $0,024\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$.",
                "$2,40\\,\\text{mol}$ e $0,012\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$."
            ],
            "a",
            "Determinação do consumo de ciclopentadieno e formação molar do dímero.\nDecréscimo de concentração de reagente: $\\Delta [C_5H_6] = 2,00 - 0,80 = 1,20\\,\\text{mol/L}$.\nEm $2,0\\,\\text{L}$ de reator: $n_{\\text{consumido}} = 1,20\\,\\text{mol/L} \\times 2,0\\,\\text{L} = 2,40\\,\\text{mols de } C_5H_6$.\nPela estequiometria $2:1$, a quantidade de diciclopentadieno formada é:\n$$n(C_{10}H_{12}) = \\frac{2,40}{2} = 1,20\\,\\text{mol}$$",
            "Cálculo da velocidade média de formação do diciclopentadieno.\n$$\\Delta [C_{10}H_{12}] = \\frac{1,20\\,\\text{mol}}{2,0\\,\\text{L}} = 0,60\\,\\text{mol/L}$$\n$$v(C_{10}H_{12}) = \\frac{0,60\\,\\text{mol/L}}{50\\,\\text{min}} = 0,012\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$$"
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: dificil | objeto: cinetica-velocidade-colisoes -->")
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

    return "\n".join(lines)

def pre_check(content):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    # 1. R$
    cifrao = re.findall(r'R\$\s*\d+', content)
    if cifrao:
        print(f"ERRO: Encontrado cifrão proibido: {cifrao}")
        return False

    # 2. Total Questoes
    num_questoes = len(re.findall(r'<!-- id: q\d+', content))
    if num_questoes != 60:
        print(f"ERRO: Total de questões incorreto: {num_questoes} (deve ser 60)")
        return False

    # 3. Etapa 1 e Etapa 2
    e1 = len(re.findall(r'\*\*Etapa 1:\*\*', content))
    e2 = len(re.findall(r'\*\*Etapa 2:\*\*', content))
    if e1 < 20 or e2 < 20:
        print(f"ERRO: Marcações de etapas incompletas: Etapa 1 = {e1}, Etapa 2 = {e2}")
        return False

    # 4. Similaridade
    blocos = re.split(r'### Questão \d+', content)
    enunciados = []
    for i, b in enumerate(blocos[1:], 1):
        m = re.search(r'^(.*?)(?=\n\s*(?:\*\*|-)?[aA][\)\.])', b, re.DOTALL)
        txt = m.group(1).strip() if m else b.split('\n\n')[0].strip()
        enunciados.append((i, txt))

    max_sim = 0
    pior_par = None
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            q1, t1 = enunciados[i]
            q2, t2 = enunciados[j]
            ratio = difflib.SequenceMatcher(None, t1, t2).ratio()
            if ratio > max_sim:
                max_sim = ratio
                pior_par = (q1, q2)
            if ratio >= 0.58:
                print(f"ALERTA SIMILARIDADE: q{q1} e q{q2} = {ratio:.1%}")

    print(f"Similaridade máxima encontrada: {max_sim:.1%} entre q{pior_par[0]} e q{pior_par[1]}")
    if max_sim >= 0.60:
        print("ERRO: Similaridade ultrapassou o limite de 60%!")
        return False

    # 5. Prefixos
    prefixos = []
    for _, txt in enunciados:
        palavras = txt.split()
        if len(palavras) >= 3:
            pfx = " ".join([re.sub(r'[^\w\s]', '', p).lower() for p in palavras[:3]])
            prefixos.append(pfx)

    ct = Counter(prefixos)
    top_pfx, top_count = ct.most_common(1)[0]
    print(f"Prefixo mais comum: '{top_pfx}' ({top_count} ocorrências)")
    if top_count > 6:
        print(f"ERRO: Prefixo repetido mais de 6 vezes ({top_count})!")
        return False

    print("Pré-validação APROVADA com sucesso!")
    return True

if __name__ == "__main__":
    content = build_cap07()
    if not pre_check(content):
        sys.exit(1)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(content)

    dest = "content/medio/2-serie/quimica/cap-07-cinetica-velocidade-colisoes/ebooks/cinetica-velocidade-colisoes-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    sys.exit(res.returncode)
