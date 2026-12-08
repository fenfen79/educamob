# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 18: Aminoácidos e Proteínas
Química III - 3ª Série do Ensino Médio
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis com Scaffolding)
"""

import os
import re
import subprocess
import sys
from collections import Counter
from difflib import SequenceMatcher

questoes = [
    # ==========================================
    # NÍVEL BÁSICO (q01 a q20)
    # ==========================================
    {
        "id": "q01",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "Os alfa-aminoácidos constituem as unidades monoméricas essenciais de todas as proteínas. A denominação alfa-aminoácido fundamenta-se no fato de que:",
        "alternativas": [
            "A) os grupos amino (-NH2) e carboxila (-COOH) encontram-se covalentemente ligados ao mesmo átomo de carbono central.",
            "B) o nitrogênio possui obrigatoriamente hibridização do tipo sp linear.",
            "C) a molécula não apresenta nenhum átomo de hidrogênio ligado à cadeia.",
            "D) todas as funções orgânicas contêm exclusivamente núcleos aromáticos de benzeno.",
            "E) a cadeia carbônica é constituída por um número ímpar de átomos de enxofre."
        ],
        "gabarito": "A",
        "explicacao": "Nos alfa-aminoácidos ($\alpha$-aminoácidos), tanto o grupamento funcional amino ($-\text{NH}_2$) quanto o grupo carboxila ($-\text{COOH}$) ligam-se ao carbono adjacente à carbonila, denominado carbono alfa ($\text{C}_\alpha$)."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "Entre os vinte aminoácidos proteicos padrão codificados pelo código genético universal, existe um único exemplo que é opticamente inativo (aquiral). Esse aminoácido é a:",
        "alternativas": [
            "A) glicina (ácido aminoacético), cujo grupo lateral R é simplesmente um átomo de hidrogênio.",
            "B) alanina, que apresenta um grupo metila lateral assimétrico.",
            "C) valina, que possui cadeia carbônica ramificada em forma de Y.",
            "D) fenilalanina, contendo um anel benzênico quiral volumoso.",
            "E) cisteína, dotada de um grupo sulfidrila ionizável."
        ],
        "gabarito": "A",
        "explicacao": "O carbono alfa da glicina está ligado a dois átomos de hidrogênio idênticos ($\text{H}_2\text{N}-\text{CH}_2-\text{COOH}$), não possuindo quatro ligantes diferentes, o que a torna a única molécula aquiral entre os 20 aminoácidos proteicos fundamentais."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "No estado sólido e em solução aquosa com pH próximo da neutralidade, os aminoácidos existem predominantemente na forma de íon dipolar zwitteriônico, caracterizado por:",
        "alternativas": [
            "A) grupo carboxilato desprotonado (-COO-) e grupo amino protonado (-NH3+), apresentando carga líquida global nula.",
            "B) ausência total de cargas elétricas positivas ou negativas na molécula.",
            "C) duas cargas negativas no carbono central sem contra-íon estabilizador.",
            "D) quebra instantânea da ligação peptídica em gás amônia livre.",
            "E) dissolução exclusiva em solventes apolares puros como hexano e éter."
        ],
        "gabarito": "A",
        "explicacao": "O caráter anfótero dos aminoácidos promove uma transferência interna de próton ($\text{H}^+$) da carboxila ácida para o grupo amino básico, gerando o zwitterion ($^+\text{H}_3\text{N}-\text{CHR}-\text{COO}^-$), com dipolo permanente mas carga líquida zero."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A reação de condensação entre o grupo carboxila de um aminoácido e o grupo amino de outro aminoácido, com eliminação de uma molécula de água, dá origem a uma:",
        "alternativas": [
            "A) ligação peptídica, quimicamente caracterizada como uma função amida.",
            "B) ligação glicosídica do tipo éter hemiacetálico.",
            "C) ligação fosfodiéster polimérica altamente desestabilizada.",
            "D) ligação iônica puramente eletrostática que se rompe espontaneamente a frio.",
            "E) ponte dissulfeto oxidativa intramolecular."
        ],
        "gabarito": "A",
        "explicacao": "A condensação entre o $-\text{COOH}$ de um resíduo e o $-\text{NH}_2$ do vizinho forma a ligação peptídica ($-\text{CO}-\text{NH}-$, função amida secundária), liberando uma molécula de água ($\text{H}_2\text{O}$)."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "O valor de pH no qual a molécula de um aminoácido apresenta carga elétrica líquida total exatamente igual a zero denomina-se:",
        "alternativas": [
            "A) Ponto Isoelétrico (pI).",
            "B) Constante de Faraday.",
            "C) Ponto de Ebulição Crítico.",
            "D) Limiar de Solubilidade Absoluta.",
            "E) Coeficiente de Diluição Osmótica."
        ],
        "gabarito": "A",
        "explicacao": "O Ponto Isoelétrico ($\text{pI}$) é o valor de pH no qual as concentrações das formas catiônica e aniônica de um aminoácido se igualam perfeitamente, fazendo com que a carga líquida média seja zero e o composto não migre em um campo elétrico."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A estrutura primária de uma proteína é definida formalmente como:",
        "alternativas": [
            "A) a sequência linear exata e ordenada de aminoácidos unidos pelas ligações peptídicas covalentes ao longo da cadeia.",
            "B) o arranjo tridimensional helicoidal mantido por pontes de hidrogênio.",
            "C) a agregação quaternária de quatro cadeias globulares distintas.",
            "D) a conformação aleatória resultante da desnaturação térmica irreversível.",
            "E) a quantidade total de água hidratando as superfícies hidrofílicas externas."
        ],
        "gabarito": "A",
        "explicacao": "A estrutura primária corresponde à sequência linear codificada no DNA de aminoácidos interligados por ligações peptídicas da extremidade amino-terminal ($\text{N}$-terminal) à extremidade carboxi-terminal ($\text{C}$-terminal)."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A estrutura secundária das proteínas, expressa tipicamente pelas conformações de alfa-hélice e folha beta-pregueada, é estabilizada primariamente por:",
        "alternativas": [
            "A) ligações de hidrogênio regulares formadas entre os grupos C=O e N-H do próprio esqueleto polipeptídico.",
            "B) ligações covalentes cruzadas mediadas por íons cálcio e ferro metálico.",
            "C) forças de repulsão eletrostática desfavoráveis entre cátions vizinhos.",
            "D) reações de esterificação de Fischer com ácidos graxos celulares.",
            "E) forças gravitacionais exercidas pelo núcleo celular sobre o citosol."
        ],
        "gabarito": "A",
        "explicacao": "A estrutura secundária decorre de padrões regulares de ligações de hidrogênio entre os oxigênios das carbonilas ($\text{C}=\text{O}$) e os hidrogênios das amidas ($\text{N}-\text{H}$) do esqueleto peptídico principal, sem envolver as cadeias laterais R."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "O enovelamento tridimensional global e compacto de uma cadeia polipeptídica funcional no espaço corresponde ao seu nível hierárquico denominado:",
        "alternativas": [
            "A) estrutura terciária.",
            "B) estrutura primária linear.",
            "C) estrutura secundária local.",
            "D) configuração aquiral planar.",
            "E) isomeria cis-trans acíclica."
        ],
        "gabarito": "A",
        "explicacao": "A estrutura terciária é a conformação tridimensional nativa completa assumida por uma única cadeia polipeptídica, governada pelas interações físico-químicas entre as cadeias laterais R dos aminoácidos."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A única ligação química covalente que participa diretamente da estabilização da estrutura terciária e quaternária de muitas proteínas é a:",
        "alternativas": [
            "A) ponte dissulfeto formada pela oxidação de dois resíduos de cisteína (-S-S-).",
            "B) ligação éter entre duas hidroxilas alcoólicas de serina.",
            "C) ligação fosfoanidrido dependente de consumo contínuo de ATP.",
            "D) ligação metálica mantida por elétrons livres deslocalizados.",
            "E) ponte de nitrogênio formada por redução de amidas a aminas secundárias."
        ],
        "gabarito": "A",
        "explicacao": "As pontes dissulfeto ($-\text{S}-\text{S}-$) são ligações covalentes formadas pela oxidação dos grupos tiol ($-\text{SH}$) de dois resíduos de cisteína, conferindo grande estabilidade térmica e mecânica à estrutura terciária de proteínas como insulina e queratina."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A hemoglobina humana é um exemplo clássico de proteína que atinge o nível de estrutura quaternária porque:",
        "alternativas": [
            "A) é formada pela associação funcional de quatro subunidades polipeptídicas separadas (duas cadeias alfa e duas beta).",
            "B) possui quatro átomos de carbono sp em sua extremidade terminal.",
            "C) reage exclusivamente com quatro moléculas de glicose em meio alcalino.",
            "D) é sintetizada a partir de quatro aminoácidos inorgânicos idênticos.",
            "E) perde sua conformação tridimensional em temperaturas abaixo de zero grau."
        ],
        "gabarito": "A",
        "explicacao": "A estrutura quaternária ocorre quando duas ou mais cadeias polipeptídicas individuais (subunidades ou protômeros) associam-se por forças não covalentes para constituir um complexo oligomérico funcional, como o tetrâmero da hemoglobina ($\alpha_2\beta_2$)."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "O cozimento de um ovo de galinha provoca o endurecimento e a opacificação da clara transparente. Esse fenômeno é explicado biofísico-quimicamente pelo processo de:",
        "alternativas": [
            "A) desnaturação térmica das proteínas, que rompe as interações fracas e induz a agregação insolúvel das cadeias desdobradas.",
            "B) hidrólise enzimática que quebra todas as ligações peptídicas em aminoácidos livres.",
            "C) congelamento forçado dos lipídios que passam a refletir toda a luz visível.",
            "D) saponificação alcalina das proteínas pela presença de cloreto de sódio.",
            "E) evaporação instantânea de todos os átomos de carbono presentes na clara."
        ],
        "gabarito": "A",
        "explicacao": "O calor rompe as ligações de hidrogênio e as interações hidrofóbicas que sustentavam a ovoalbumina solúvel em seu estado nativo. As cadeias polipeptídicas desenovelam-se e expõem resíduos apolares, agregando-se irreversivelmente em uma rede sólida tridimensional opaca."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "Durante o processo de desnaturação de uma proteína promovido por elevação de temperatura ou pH extremo, observa-se que:",
        "alternativas": [
            "A) as estruturas secundária, terciária e quaternária são desfeitas, mas a estrutura primária (sequência de ligações peptídicas) permanece intacta.",
            "B) todas as ligações peptídicas são clivadas espontaneamente em dióxido de carbono.",
            "C) a proteína se converte instantaneamente em um lipídio de reserva saturado.",
            "D) a quiralidade de todos os centros estereogênicos é invertida para a série D.",
            "E) ocorre a combustão biológica espontânea de todos os átomos de nitrogênio."
        ],
        "gabarito": "A",
        "explicacao": "A desnaturação afeta exclusivamente as interações conformacionais não covalentes (e pontes dissulfeto em alguns casos), preservando as fortes ligações covalentes peptídicas da cadeia principal. Logo, a estrutura primária não se altera durante a desnaturação."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "enunciado": "As enzimas atuam como biocatalisadores extraordinários das reações químicas do metabolismo celular. Sua função catalítica primária fundamenta-se em:",
        "alternativas": [
            "A) diminuir a energia livre de ativação da reação química, acelerando expressivamente a velocidade sem alterar a constante de equilíbrio.",
            "B) aumentar o delta H da reação tornando todos os processos infinitamente exotérmicos.",
            "C) fornecer energia térmica externa consumindo calor do ambiente circundante.",
            "D) deslocar a posição do equilíbrio químico no sentido exclusivo dos reagentes.",
            "E) destruir os produtos formados para impedir que a reação se torne reversível."
        ],
        "gabarito": "A",
        "explicacao": "Como todo catalisador químico, a enzima estabiliza o estado de transição, reduzindo a barreira energética livre de ativação ($\Delta G^\ddagger$) e acelerando a velocidade das reações direta e inversa, sem modificar a energia livre global ($\Delta G^\circ$) nem a constante de equilíbrio ($K_{\text{eq}}$)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "enunciado": "A região tridimensional específica de uma molécula enzimática à qual o substrato se liga e onde ocorre a catálise química é denominada:",
        "alternativas": [
            "A) sítio ativo ou centro catalítico.",
            "B) cauda telomérica terminal.",
            "C) envelope lipídico micelar.",
            "D) canal de histonas nucleares.",
            "E) poro fosfodiéster passivo."
        ],
        "gabarito": "A",
        "explicacao": "O sítio ativo é uma fenda ou cavidade tridimensional formada pelo arranjo espacial preciso de aminoácidos catalíticos e de ligação, com conformação e complementariedade química específicas para ligar o substrato."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "enunciado": "O modelo do ajuste induzido de Koshland, que aprimorou o conceito clássico de chave-fechadura de Fischer, postula que:",
        "alternativas": [
            "A) a aproximação do substrato induz uma alteração conformacional dinâmica no sítio ativo da enzima para otimizar o encaixe catalítico e a estabilização do estado de transição.",
            "B) o sítio ativo é uma estrutura totalmente rígida que não sofre qualquer deformação espacial.",
            "C) a enzima é consumida durante a reação devendo ser ressíntetizada a cada ciclo.",
            "D) qualquer substância química pode atuar como substrato de qualquer enzima celular.",
            "E) a catálise ocorre à distância sem qualquer contato físico entre enzima e substrato."
        ],
        "gabarito": "A",
        "explicacao": "Daniel Koshland demonstrou que o sítio ativo exibe plasticidade conformacional: a interação com o substrato induz rearranjos espaciais na enzima que alinham com precisão nanométrica os grupos catalíticos para estabilizar o estado de transição."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "enunciado": "A velocidade de uma reação enzimática típica varia em função da temperatura. À medida que se eleva a temperatura a partir de zero grau, a velocidade aumenta até uma temperatura ótima, após a qual cai bruscamente a zero. Essa queda súbita deve-se à:",
        "alternativas": [
            "A) desnaturação térmica irreversível da proteína enzimática com destruição do sítio ativo.",
            "B) transformação de todo o substrato em gás hidrogênio altamente volátil.",
            "C) quebra dos átomos de carbono em núcleos estáveis de hélio inorgânico.",
            "D) eliminação da água do meio de reação por congelamento espontâneo.",
            "E) conversão das enzimas em moléculas de sacarose cristalina insolúvel."
        ],
        "gabarito": "A",
        "explicacao": "Até a temperatura ótima (geralmente $37-40^\circ\text{C}$ em mamíferos), o aumento térmico incrementa a energia cinética e a frequência de colisões produtivas. Acima desse patamar, a agitação térmica rompe as ligações de hidrogênio e desnatura a enzima, inativando a catálise."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "enunciado": "Em relação à influência do pH sobre a atividade catalítica das enzimas humanas, constata-se que cada enzima exibe uma faixa de pH ótimo estrita. A pepsina estomacal e a tripsina intestinal atuam de modo ótimo, respectivamente, em meios:",
        "alternativas": [
            "A) fortemente ácido (pH em torno de 2) e moderadamente alcalino (pH em torno de 8).",
            "B) neutro (pH igual a 7) e extremamente ácido (pH menor que zero).",
            "C) altamente alcalino (pH 14) e neutro absoluto (pH 7).",
            "D) básico concentrado (pH 12) e ácido fluorídrico anidro.",
            "E) idênticos e fixados estritamente em pH 4,5 em ambos os órgãos."
        ],
        "gabarito": "A",
        "explicacao": "A pepsina gástrica é adaptada ao suco gástrico rico em $\text{HCl}$ ($\text{pH} \approx 1,5-2$), enquanto a tripsina pancreática atua no duodeno neutralizado por bicarbonato de sódio ($\text{pH} \approx 7,8-8,2$). Desvios acentuados de pH alteram o estado de protonação dos resíduos catalíticos do sítio ativo."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "Quanto à estereoquímica dos alfa-aminoácidos presentes na biosfera terrestre, verifica-se uma regra evolutiva universal notável: praticamente todas as proteínas celulares são constituídas exclusivamente por:",
        "alternativas": [
            "A) L-aminoácidos (estereoisômeros pertencentes à série estereoquímica L).",
            "B) D-aminoácidos de rotação exclusiva para a direita.",
            "C) misturas racêmicas equimolares sem qualquer preferência quiral.",
            "D) aminoácidos poliméricos que não desviam o plano da luz polarizada.",
            "E) derivados aquirais desprovidos de centros estereogênicos tetraédricos."
        ],
        "gabarito": "A",
        "explicacao": "A evolução prebiótica fixou a homociralidade biológica: as proteínas ribossômicas de todos os domínios da vida utilizam com quase absoluta exclusividade $\text{L}$-$\alpha$-aminoácidos (cuja projeção de Fischer situa o grupo amino à esquerda)."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "Uma cadeia polipeptídica curta formada pela união ordenada de exatamente dez resíduos de alfa-aminoácidos unidos em série através de ligações peptídicas contém rigorosamente:",
        "alternativas": [
            "A) nove ligações peptídicas formadas com liberação de nove moléculas de água.",
            "B) dez ligações peptídicas e dez átomos de fósforo quelados.",
            "C) dezenove ligações amídicas cruzadas com perda de vinte prótons.",
            "D) apenas uma ligação peptídica na extremidade terminal.",
            "E) cem ligações éster graxas de alta densidade calórica."
        ],
        "gabarito": "A",
        "explicacao": "Em um peptídeo linear não cíclico de $n$ aminoácidos, o número de ligações peptídicas formadas é sempre $n - 1$. Logo, um decapeptídeo ($n=10$) possui $10 - 1 = 9$ ligações peptídicas, com eliminação de $9$ moléculas de $\text{H}_2\text{O}$."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "enunciado": "Na cinética enzimática de saturação (curva hiperbólica de Michaelis-Menten), a velocidade inicial da reação atinge uma velocidade máxima (Vmáx) quando:",
        "alternativas": [
            "A) a concentração de substrato é tão elevada que todas as moléculas de enzima encontram-se saturadas na forma de complexo enzima-substrato.",
            "B) a concentração de enzima é reduzida a zero na solução tampão.",
            "C) a temperatura atinge o ponto de ebulição da água líquida.",
            "D) todo o oxigênio celular é convertido espontaneamente em nitrogênio.",
            "E) a reação passa a operar com rendimento termodinâmico nulo."
        ],
        "gabarito": "A",
        "explicacao": "Em concentrações subsaturantes de substrato, existem sítios ativos livres. À medida que $[S]$ aumenta, os sítios são progressivamente ocupados até que $[ES] = [E_{\text{total}}]$, ponto no qual a enzima atinge a sua taxa catalítica limite ($V_{\text{máx}} = k_{\text{cat}} [E_{\text{total}}]$)."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # ==========================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "A ligação peptídica (-CO-NH-) exibe propriedades eletrônicas singulares demonstradas experimentalmente por difração de raios X por Linus Pauling. A constatação de que essa ligação é planar, rígida e possui comprimento intermediário entre uma ligação simples e uma dupla decorre da:",
        "alternativas": [
            "A) ressonância eletrônica com deslocalização do par de elétrons do nitrogênio sobre o oxigênio da carbonila, conferindo cerca de 40% de caráter de dupla ligação à junção C-N.",
            "B) formação de um anel aromático heterocíclico de três membros com tensão angular.",
            "C) repulsão estérica máxima provocada por cátions de potássio coordenados.",
            "D) presença de uma ligação tripla carbono-nitrogênio instável a frio.",
            "E) combustão parcial do grupo amida liberando radicais livres no esqueleto."
        ],
        "gabarito": "A",
        "explicacao": "A estrutura de ressonância da ligação peptídica ($-\text{C}(=\text{O})-\text{NH}- \leftrightarrow -\text{C}(\text{O}^-)=\text{N}^+\text{H}-$) deslocaliza o par de elétrons não ligante do nitrogênio para a carbonila. Esse caráter parcial de dupla ligação ($\approx 40\%$) impede a rotação livre em torno do eixo $\text{C}-\text{N}$ e força os seis átomos da junção a repousarem rigorosamente no mesmo plano."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "Devido à rigidez planar imposta pela ressonância na ligação peptídica, os dois átomos de carbono alfa adjacentes podem adotar conformações cis ou trans. Nas proteínas naturais, a conformação trans é amplamente predominante (mais de 99,5%) porque:",
        "alternativas": [
            "A) a conformação cis causa severo impedimento estérico (repulsão desfavorável de van der Waals) entre as cadeias laterais R dos resíduos consecutivos.",
            "B) a conformação trans permite a quebra espontânea da cadeia peptídica em gás carbônico.",
            "C) a conformação cis não pode ser sintetizada por ribossomos celulares por violar leis atômicas.",
            "D) a conformação trans possui menor massa molar que a conformação cis isomérica.",
            "E) as duas conformações possuem propriedades físicas e energias absolutamente idênticas."
        ],
        "gabarito": "A",
        "explicacao": "Na conformação *cis*, os dois carbonos $\text{C}_\alpha$ e suas volumosas cadeias laterais $\text{R}$ ficam posicionados no mesmo lado da ligação peptídica, sofrendo intensa repulsão estérica e eletrônica. Na conformação *trans*, os grupos $\text{R}$ projetam-se em lados opostos, minimizando repulsões."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "A prolina é um caso único entre os vinte aminoácidos codificados geneticamente, pois sua cadeia lateral alifática fecha-se em anel conectando-se ao próprio grupo amino alfa. Essa característica confere à prolina a natureza de:",
        "alternativas": [
            "A) um iminoácido cíclico rígido cuja conformação restringe severamente os ângulos de torção, atuando como um disruptor ('quebrador') de alfa-hélices em proteínas.",
            "B) um aminoácido aromático fluorescente similar à tirosina.",
            "C) uma molécula com carga permanentemente negativa em qualquer pH aquoso.",
            "D) uma substância inorgânica desprovida de átomos de carbono e nitrogênio.",
            "E) um catalisador de fusão nuclear que acelera a fosforilação oxidativa."
        ],
        "gabarito": "A",
        "explicacao": "Por ser uma amina secundária cíclica (anel pirrolidínico), a prolina carece de hidrogênio na amida quando incorporada a uma ligação peptídica (não pode doar ligação de hidrogênio) e possui seu ângulo diedro $\phi$ engessado em cerca de $-60^\circ$, introduzindo dobras rígidas que desestabilizam $\alpha$-hélices regulares."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "Considere a alanina, cujos valores de pKa para os grupos ionizáveis são: pKa1 (carboxila) = 2,34 e pKa2 (grupo amino) = 9,69. O valor do Ponto Isoelétrico (pI) da alanina e seu estado predominante de carga em pH = 7,0 correspondem a:",
        "alternativas": [
            "A) pI = 6,02, existindo predominantemente na forma zwitteriônica com carga líquida nula.",
            "B) pI = 2,34, existindo predominantemente na forma catiônica com carga líquida mais um.",
            "C) pI = 9,69, existindo predominantemente na forma aniônica com carga líquida menos um.",
            "D) pI = 12,03, existindo como sal insolúvel de amônio quaternário neutro.",
            "E) pI = 7,00, existindo exclusivamente como aminoácido não ionizado sem cargas."
        ],
        "gabarito": "A",
        "explicacao": "Para aminoácidos neutros sem cadeia lateral ionizável, o ponto isoelétrico é a média aritmética simples dos dois $\text{pK}_a$: $\text{pI} = (\text{pK}_{a1} + \text{pK}_{a2}) / 2 = (2,34 + 9,69) / 2 = 6,015 \approx 6,02$. Em $\text{pH} = 7,0$ (acima de $\text{pK}_{a1}$ e abaixo de $\text{pK}_{a2}$), o $-\text{COOH}$ está desprotonado ($-\text{COO}^-$) e o $-\text{NH}_2$ está protonado ($-\text{NH}_3^+$), caracterizando o zwitterion neutro."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "Ao submeter uma mistura contendo ácido aspártico (pI = 2,77), alanina (pI = 6,02) e lisina (pI = 9,74) a uma eletroforese em gel tamponada rigorosamente em pH = 6,0, constata-se a seguinte migração eletroforética:",
        "alternativas": [
            "A) o ácido aspártico migra para o polo positivo (ânodo), a lisina migra para o polo negativo (cátodo) e a alanina praticamente não migra.",
            "B) os três aminoácidos migram juntos para o polo positivo em velocidade idêntica.",
            "C) a lisina migra para o ânodo e o ácido aspártico migra para o cátodo.",
            "D) todos os aminoácidos precipitam instantaneamente sem responder ao campo elétrico.",
            "E) a alanina migra rapidamente para ambos os polos simultaneamente."
        ],
        "gabarito": "A",
        "explicacao": "Em $\text{pH} = 6,0$: como o $\text{pH}$ está acima do $\text{pI}$ do ácido aspártico ($6,0 > 2,77$), ele perde prótons e adquire carga líquida negativa, migrando para o polo positivo (ânodo). Para a lisina, $\text{pH} < \text{pI}$ ($6,0 < 9,74$), logo ela ganha prótons e fica positiva, migrando para o polo negativo (cátodo). Para a alanina, $\text{pH} \approx \text{pI}$, logo sua carga líquida é nula e ela permanece imóvel."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "Na geometria clássica da conformação em alfa-hélice descrita por Pauling e Corey, cada volta completa da hélice abriga 3,6 resíduos de aminoácidos com avanço de 0,54 nm. Cada grupo N-H de um resíduo n forma ligação de hidrogênio com o grupo C=O do resíduo posicionado em:",
        "alternativas": [
            "A) n + 4 na sequência linear da cadeia polipeptídica.",
            "B) n + 1 no aminoácido imediatamente vizinho.",
            "C) n + 20 no extremo oposto do enovelamento.",
            "D) qualquer resíduo aleatório sem relação de distância fixa.",
            "E) resíduos de prolina exclusivamente."
        ],
        "gabarito": "A",
        "explicacao": "Na $\alpha$-hélice canônica, o oxigênio da carbonila ($\text{C}=\text{O}$) do resíduo $n$ forma uma ligação de hidrogênio quase paralela ao eixo da hélice com o hidrogênio da amida ($\text{N}-\text{H}$) do resíduo $n+4$, conferindo notável estabilidade e periodicidade à conformação."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "As folhas beta-pregueadas são classificadas em paralelas e antiparalelas com base na orientação relativa das fitas polipeptídicas adjacentes. A folha beta antiparalela destaca-se por ser termodinamicamente mais estável que a paralela porque:",
        "alternativas": [
            "A) suas ligações de hidrogênio intercatenárias são lineares e perpendiculares ao eixo das fitas, otimizando a sobreposição de orbitais e a força de atração.",
            "B) contém exclusivamente aminoácidos com grupos sulfato altamente eletronegativos.",
            "C) é mantida unida por ligações metálicas cruzadas com átomos de cobre.",
            "D) elimina completamente todas as repulsões eletrostáticas de solventes polares.",
            "E) não depende de cadeias polipeptídicas para manter sua geometria."
        ],
        "gabarito": "A",
        "explicacao": "Na folha $\beta$ antiparalela (fitas correndo em sentidos opostos $\text{N}\to\text{C}$ e $\text{C}\to\text{N}$), as ligações de hidrogênio intercatenárias são colineares e retilíneas (ângulo de $180^\circ$ entre doador e aceitador), conferindo maior energia de ligação frente à folha paralela, onde as pontes são intrinsecamente distorcidas e anguladas."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "O principal fator termodinâmico que impulsiona o enovelamento espontâneo de proteínas globulares em solução aquosa fisiológica (descrito pelo Efeito Hidrofóbico) consiste em:",
        "alternativas": [
            "A) sepultar os resíduos de aminoácidos apolares (como leucina, isoleucina e valina) no interior do núcleo da proteína, liberando moléculas de água ordenadas e aumentando a entropia do sistema.",
            "B) queimar resíduos sulfurados gerando calor endotérmico que expande a molécula.",
            "C) forçar todos os grupos amino protonados a se unirem por ligações covalentes.",
            "D) diminuir a massa molar da proteína pela expulsão de resíduos de glicina.",
            "E) reagir com íons cloreto da água mineral para formar retículos de sal."
        ],
        "gabarito": "A",
        "explicacao": "O recolhimento das cadeias laterais apolares hidrofóbicas para o interior globular desfaz as gaiolas de clatrato de água altamente ordenadas em torno dos resíduos hidrofóbicos. O desprendimento caótico da água para o solvente gera uma variação de entropia fortemente positiva ($\Delta S_{\text{solvente}} > 0$), superando a perda de entropia conformacional da cadeia polipeptídica."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "enunciado": "A constante de Michaelis (Km) de uma enzima representa uma medida fundamental de sua afinidade aparente pelo substrato. Em termos operacionais e quantitativos, o Km corresponde à:",
        "alternativas": [
            "A) concentração de substrato na qual a velocidade da reação catalisada atinge exatamente a metade da velocidade máxima (Vmáx/2).",
            "B) velocidade máxima teórica quando toda a enzima sofre desnaturação térmica.",
            "C) concentração de enzima necessária para consumir um mol de glicose por minuto.",
            "D) temperatura ótima na qual a constante de velocidade é multiplicada por dez.",
            "E) quantidade total de inibidor necessária para anular completamente a catálise."
        ],
        "gabarito": "A",
        "explicacao": "Pela equação de Michaelis-Menten: $v = (V_{\text{máx}} [S]) / (K_m + [S])$. Quando $[S] = K_m$, tem-se $v = (V_{\text{máx}} K_m) / (2 K_m) = V_{\text{máx}} / 2$. Um valor baixo de $K_m$ significa que a enzima atinge metade da velocidade máxima em baixas concentrações de substrato, refletindo alta afinidade."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "enunciado": "Um inibidor competitivo reversível atua ligando-se diretamente ao sítio ativo da enzima livre, competindo com o substrato. Na presença de um inibidor competitivo, os parâmetros cinéticos Vmáx e Km aparente sofrem as seguintes alterações:",
        "alternativas": [
            "A) a Vmáx permanece inalterada e o Km aparente aumenta.",
            "B) a Vmáx diminui e o Km permanece estritamente constante.",
            "C) tanto a Vmáx quanto o Km diminuem na mesma proporção estequiométrica.",
            "D) a Vmáx aumenta e o Km cai a zero instantaneamente.",
            "E) ambos os parâmetros tornam-se infinitos tornando a enzima inativa."
        ],
        "gabarito": "A",
        "explicacao": "Como o inibidor competitivo disputa o mesmo sítio catalítico, a inibição pode ser superada elevando-se suficientemente a concentração de substrato; logo, a $V_{\text{máx}}$ permanece inalterada. Contudo, é necessária maior quantidade de substrato para alcançar $V_{\text{máx}}/2$, resultando em um aumento do $K_m$ aparente."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "enunciado": "Diferentemente do inibidor competitivo, um inibidor não-competitivo puro liga-se a um sítio alostérico distinto tanto na enzima livre quanto no complexo enzima-substrato. Essa ligação acarreta:",
        "alternativas": [
            "A) diminuição da Vmáx, mantendo o valor de Km inalterado.",
            "B) aumento simultâneo de Vmáx e do valor de Km.",
            "C) duplicação do Km sem qualquer variação no valor de Vmáx.",
            "D) transformação da enzima em um ácido nucleico funcional.",
            "E) conversão imediata do substrato em produtos não catalisados."
        ],
        "gabarito": "A",
        "explicacao": "O inibidor não-competitivo não impede a ligação do substrato ao sítio ativo (logo a afinidade aparente e o $K_m$ permanecem inalterados), mas desativa a capacidade catalítica do complexo por deformação espacial, diminuindo a quantidade de enzima cataliticamente competente e reduzindo a $V_{\text{máx}}$."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "O teste de Biureto é uma análise química clássica utilizada para a detecção de proteínas em soluções biológicas. O aparecimento de uma coloração violeta ou púrpura característica baseia-se na:",
        "alternativas": [
            "A) coordenação de íons cúpricos (Cu2+) em meio fortemente alcalino com os pares de elétrons dos nitrogênios de pelo menos duas ligações peptídicas adjacentes.",
            "B) precipitação de prata metálica decorrente do poder redutor da glicose.",
            "C) formação de um sal insolúvel de chumbo com as pontes de enxofre.",
            "D) quebra de anéis aromáticos por ação oxidativa de ácido nítrico.",
            "E) reação do iodo molecular com a hélice interna da amilose."
        ],
        "gabarito": "A",
        "explicacao": "Em meio básico, os íons $\text{Cu}^{2+}$ formam um complexo de coordenação quelato planar tetradentado com os pares de elétrons desemparelhados de nitrogênios peptídicos ($-\text{CO}-\text{NH}-$) de cadeias proteicas, absorvendo em $540\text{ nm}$ e gerando coloração púrpura proporcional ao teor de proteína."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "A reação xantoproteica, na qual uma solução proteica adquire coloração amarela intensa após tratamento com ácido nítrico concentrado a quente (e alaranjada após basificação com amônia), é específica para resíduos de aminoácidos que contenham:",
        "alternativas": [
            "A) anéis aromáticos ativados (como tirosina, triptofano e fenilalanina), sofrendo nitração eletrofílica aromática.",
            "B) grupos sulfidrila que oxidam a sulfatos inorgânicos solúveis.",
            "C) átomos de carbono quaternário aquirais na cadeia principal.",
            "D) grupos fosfato terminais quelando íons magnésio divalentes.",
            "E) exclusivamente a cadeia lateral hidrofílica da glicina."
        ],
        "gabarito": "A",
        "explicacao": "O $\text{HNO}_3$ concentrado a quente promove uma Substituição Eletrofílica Aromática (SEAr) de nitração nos anéis aromáticos de aminoácidos como fenilalanina, tirosina e triptofano, produzindo nitrocompostos aromáticos amarelos (reação responsável pela mancha amarela na pele humana ao contato acidental com ácido nítrico)."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "A anemia falciforme é uma doença genética molecular clássica causada por uma mutação pontual na cadeia beta da hemoglobina. A alteração atômico-molecular primária que induz a polimerização da hemoglobina S desoxigenada consiste na:",
        "alternativas": [
            "A) substituição de um resíduo de ácido glutâmico polar com carga negativa na posição 6 por um resíduo de valina apolar hidrofóbico.",
            "B) perda de todos os quatro átomos de ferro dos grupos heme associados.",
            "C) mutação do aminoácido glicina aquiral por alanina aromática volumosa.",
            "D) conversão de toda a hemoglobina em filamentos insolúveis de queratina.",
            "E) quebra de todas as ligações peptídicas por catálise ácida no sangue."
        ],
        "gabarito": "A",
        "explicacao": "A substituição do glutamato-6 ($\text{Glu}$, hidrofílico e carregado negativamente) por valina-6 ($\text{Val}$, hidrofóbica e apolar) na superfície da cadeia $\beta$ cria um 'remendo hidrofóbico' aderente. Quando a hemoglobina $\text{S}$ desoxigena, a valina aloja-se no sítio hidrofóbico de outra molécula de $\text{HbS}$, polimerizando em longas fibras insolúveis que deformam a hemácia em formato de foice."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "O colágeno é a proteína estrutural mais abundante nos tecidos conjuntivos de mamíferos (ossos, tendões e pele). Sua conformação espacial básica é uma hélice tripla única formada por três cadeias polipeptídicas entrelaçadas, cuja estabilidade mecânica depende estritamente da presença rítmica de:",
        "alternativas": [
            "A) um resíduo de glicina a cada três aminoácidos (sequência Gly-X-Y), pois apenas o pequeno hidrogênio da glicina cabe no eixo central apertado da tripla hélice.",
            "B) quatro átomos de chumbo quelando as pontes peptídicas longitudinais.",
            "C) grupos sulfonato aniônicos semelhantes aos de detergentes sintéticos.",
            "D) pontes de hidrogênio formadas exclusivamente por resíduos de metionina.",
            "E) anéis aromáticos fundidos empilhados em zigue-zague condutor."
        ],
        "gabarito": "A",
        "explicacao": "A estrutura de tripla hélice do colágeno possui a sequência repetitiva $(\text{Gly}-X-Y)_n$, onde frequentemente $X$ é prolina e $Y$ é hidroxiprolina. A cada três resíduos, a cadeia passa pelo centro comprimido da hélice: qualquer grupo lateral maior que o átomo de hidrogênio da glicina causaria choque estérico impeditivo."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "O escorbuto é uma síndrome clínica histórica causada pela carência grave de vitamina C (ácido ascórbico) na dieta alimentar. A falha bioquímica direta que leva ao enfraquecimento das fibras de colágeno, sangramentos gengivais e fragilidade capilar reside no fato de a vitamina C ser indispensável para:",
        "alternativas": [
            "A) manter o ferro do sítio ativo das enzimas prolil e lisil hidroxilases no estado reduzido Fe2+, viabilizando a síntese de hidroxiprolina essencial para a estabilização térmica da hélice do colágeno.",
            "B) atuar como catalisador inorgânico da síntese de glicerol a partir de metano.",
            "C) queimar as gorduras saturadas acumuladas no tecido epitelial humano.",
            "D) coagular o sangue diretamente por meio de reações de saponificação ácida.",
            "E) inibir a transcrição de RNA mensageiro nos ribossomos da pele."
        ],
        "gabarito": "A",
        "explicacao": "As hidroxilações pós-traducionais de prolina e lisina no colágeno exigem prolil e lisil hidroxilases dependentes de $\text{Fe}^{2+}$. O ascorbato atua como agente redutor específico mantendo o ferro como $\text{Fe}^{2+}$ (evitando oxidação a $\text{Fe}^{3+}$ inativo). Sem hidroxiprolina, o colágeno não forma ligações de hidrogênio essenciais e desnatura à temperatura corporal ($37^\circ\text{C}$)."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "enunciado": "A regulação alostérica de enzimas metabólicas-chave (como a fosfofrutoquinase-1 na glicólise) é mediada por efetores alostéricos que se ligam a sítios reguladores distintos do sítio ativo. O efeito homotrópico positivo frequentemente observado em enzimas alostéricas multissubunitárias manifesta-se através de:",
        "alternativas": [
            "A) cooperatividade na ligação do substrato, gerando uma curva sigmoide típica de velocidade versus concentração de substrato em vez de uma hipérbole clássica.",
            "B) desnaturação instantânea da enzima por colapso térmico estequiométrico.",
            "C) perda irreversível de todas as pontes dissulfeto dos monômeros proteicos.",
            "D) inibição permanente mediada pela quebra de ligações peptídicas covalentes.",
            "E) conversão instantânea de toda a enzima em um anticorpo monoclonal solúvel."
        ],
        "gabarito": "A",
        "explicacao": "Em enzimas alostéricas cooperativas, a ligação de uma molécula de substrato à primeira subunidade induz transição conformacional do estado tenso ($\text{T}$, baixa afinidade) para o estado relaxado ($\text{R}$, alta afinidade) nas subunidades vizinhas. Essa cooperatividade positiva gera uma curva cinética sigmoidal em forma de 'S'."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "A reação de ninhidrina é o reagente cromogênico universal mais utilizado na detecção quantitativa de alfa-aminoácidos em cromatografia e eletroforese. O tratamento de quase todos os alfa-aminoácidos primários com ninhidrina a quente gera um complexo de coloração azul-púrpura intensa (Púrpura de Ruhemann), exceto com a prolina, que gera coloração:",
        "alternativas": [
            "A) amarela, pois a prolina possui um grupo amino secundário cíclico que impede a formação da condensação bimolecular canônica de Ruhemann.",
            "B) vermelha brilhante decorrente da oxidação do ferro heme associado.",
            "C) verde esmeralda por emissão espontânea de fluorescência ultravioleta.",
            "D) incolor absoluta pela inércia dos átomos de carbono sp3 alifáticos.",
            "E) preta opaca devido à precipitação imediata de carbono grafite puro."
        ],
        "gabarito": "A",
        "explicacao": "A reação da ninhidrina com aminas primárias ($\alpha$-aminoácidos livres) envolve descarboxilação oxidativa e acoplamento de duas moléculas de ninhidrina com o nitrogênio liberado, formando o ânion enolato colorido de Ruhemann ($\lambda_{\text{máx}} \approx 570\text{ nm}$, azul-violeta). Com a prolina (amina secundária cíclica), forma-se um aduto alternativo que absorve em $440\text{ nm}$, conferindo cor amarela característica."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "A utilização de soluções concentradas de ureia (8 mol/L) ou cloreto de guanidínio (6 mol/L) em laboratório promove a desnaturação completa e eficiente de proteínas globulares em água. O mecanismo físico-químico molecular de ação desses agentes caotrópicos consiste em:",
        "alternativas": [
            "A) competir eficientemente pelas ligações de hidrogênio da cadeia polipeptídica e desestruturar a rede ordenada de moléculas de água ao redor dos resíduos apolares, solvatando as superfícies hidrofóbicas no estado desenovelado.",
            "B) atuar como oxidantes fortes que convertem todo o esqueleto peptídico em gás cloro.",
            "C) quebrar homoliticamente as ligações carbono-carbono das cadeias laterais aromáticas.",
            "D) congelar o solvente a temperatura ambiente por efeito crioscópico extremo.",
            "E) fosforilar todas as hidroxilas alcoólicas das serinas e treoninas proteicas."
        ],
        "gabarito": "A",
        "explicacao": "Agentes caotrópicos como ureia e guanidínio rompem o enovelamento globular por dois mecanismos convergentes: formam fortes ligações de hidrogênio competitivas com os grupos $\text{C}=\text{O}$ e $\text{N}-\text{H}$ do esqueleto peptídico e aumentam a solubilidade de resíduos hidrofóbicos na água, reduzindo drasticamente o efeito hidrofóbico desestabilizador do estado aberto."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "enunciado": "A penicilina foi o primeiro antibiótico natural isolado e revolucionou o tratamento de infecções bacterianas letais. O mecanismo mecânico e químico pelo qual a penicilina inibe seletivamente as bactérias fundamenta-se no fato de:",
        "alternativas": [
            "A) atuar como um inibidor suicida irreversível da enzima transpeptidase bacteriana, reagindo covalentemente através de seu anel beta-lactâmico altamente tensionado com a serina do sítio ativo e impedindo a síntese da parede celular de peptidoglicano.",
            "B) digerir o DNA humano por catálise nucleofílica de íons fosfato citoplasmáticos.",
            "C) coagular o sangue do paciente hospedeiro reduzindo a oxigenação celular.",
            "D) saponificar as gorduras do fígado transformando-as em sabões alcalinos solúveis.",
            "E) congelar a membrana dos eritrócitos através de processos endotérmicos violentos."
        ],
        "gabarito": "A",
        "explicacao": "A penicilina é um análogo estrutural do dipeptídeo $\text{D-Ala-D-Ala}$. Seu anel $\beta$-lactâmico tensionado sofre ataque nucleofílico pela hidroxila da serina catalítica da transpeptidase (PBP). A abertura do anel $\beta$-lactâmico acila covalentemente e de forma irreversível a enzima, bloqueando o entrecruzamento de peptidoglicano e levando a bactéria à lise osmótica."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING
    # ==========================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "O ácido glutâmico é um aminoácido dicarboxílico que apresenta três grupos ionizáveis com os seguintes valores experimentais de pKa: pKa1 (alfa-carboxila) = 2,19; pKaR (carboxila da cadeia lateral) = 4,25; pKa2 (alfa-amino) = 9,67. Com base rigorosa nos equilíbrios químicos de protonação e desprotonação, o valor exato do Ponto Isoelétrico (pI) do ácido glutâmico é de:",
        "alternativas": [
            "A) 3,22.",
            "B) 5,93.",
            "C) 6,96.",
            "D) 2,19.",
            "E) 4,25."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Identificação da espécie zwitteriônica neutra: Em $\text{pH} < 2,19$, a molécula está totalmente protonada ($+1$). Ao desprotonar o primeiro grupo ($\alpha\text{-COOH}$ em $\text{pK}_{a1} = 2,19$), forma-se a espécie zwitteriônica com carboxilato negativo e amônio positivo (carga líquida zero). A perda seguinte ocorre na carboxila lateral ($\text{pK}_{aR} = 4,25$), passando a carga para $-1$.\n- **Etapa 2:** Cálculo do Ponto Isoelétrico: Como a forma com carga elétrica líquida zero encontra-se delimitada estritamente pelos equilíbrios com constantes $\text{pK}_{a1}$ e $\text{pK}_{aR}$, o $\text{pI}$ é dado pela média aritmética desses dois valores: $\text{pI} = (2,19 + 4,25) / 2 = 6,44 / 2 = 3,22$."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "A histidina é um aminoácido essencial cujo anel imidazol lateral possui pKaR próximo de 6,00, enquanto seu alfa-carboxilato possui pKa1 = 1,82 e seu alfa-amino possui pKa2 = 9,17. Em soluções biológicas sob pH fisiológico estrito (pH = 7,40), a razão molar entre a forma não-protonada do anel imidazol e a sua forma protonada catiônica ([Im]/[ImH+]), calculada pela equação de Henderson-Hasselbalch, é igual a:",
        "alternativas": [
            "A) 25,1.",
            "B) 0,04.",
            "C) 1,00.",
            "D) 2,51.",
            "E) 251,0."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Aplicação da equação de Henderson-Hasselbalch: A relação entre o $\text{pH}$, o $\text{pK}_a$ do grupo ionizável e as concentrações das espécies básica e ácida conjugadas é dada por $\text{pH} = \text{pK}_a + \log \left(\frac{[\text{base}]}{[\text{ácido}]}\right) = \text{pK}_{aR} + \log \left(\frac{[\text{Im}]}{[\text{ImH}^+]}\right)$.\n- **Etapa 2:** Resolução matemática precisa: Substituindo os valores: $7,40 = 6,00 + \log \left(\frac{[\text{Im}]}{[\text{ImH}^+]}\right) \implies \log \left(\frac{[\text{Im}]}{[\text{ImH}^+]}\right) = 7,40 - 6,00 = 1,40$. Tomando o antilogaritmo: $\frac{[\text{Im}]}{[\text{ImH}^+]} = 10^{1,40} \approx 25,12$. Portanto, em $\text{pH} = 7,4$, cerca de $96\%$ do anel imidazol encontra-se na forma desprotonada neutra e $4\%$ na forma protonada catiônica, conferindo excelente capacidade tampão e flexibilidade catalítica nos sítios ativos enzimáticos."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "O gráfico de Ramachandran representa um dos pilares teóricos fundamentais da biologia estrutural, mapeando os ângulos diedros conformacionais phi (torção da ligação N-Calpha) e psi (torção da ligação Calpha-C) do esqueleto polipeptídico. A razão biofísica crucial pela qual a grande maioria das combinações de ângulos phi e psi é completamente proibida em proteínas reside em:",
        "alternativas": [
            "A) choques estéricos intoleráveis e repulsões desfavoráveis de van der Waals entre os átomos do esqueleto peptídico e as cadeias laterais dos resíduos adjacentes.",
            "B) quebra imediata da simetria quiral de todos os átomos de nitrogênio alifáticos.",
            "C) consumo espontâneo de trifosfato de adenosina com geração de plasma estéril.",
            "D) inversão irreversível da configuração absoluta de L-aminoácidos para D-aminoácidos.",
            "E) oxidação dos resíduos de carbono alfa a monóxido de carbono gasoso."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Liberdade rotacional no esqueleto polipeptídico: Enquanto a ligação peptídica $\text{C}-\text{N}$ é rígida e planar ($\omega \approx 180^\circ$), o esqueleto possui liberdade conformacional de rotação em torno de duas ligações simples por resíduo: o ângulo $\phi$ ($\text{N}-\text{C}_\alpha$) e o ângulo $\psi$ ($\text{C}_\alpha-\text{C}$).\n- **Etapa 2:** Restrição estérica representada por Ramachandran: Gopalasamudram Ramachandran calculou os raios de van der Waals dos átomos e demonstrou que mais de $75\%$ do espaço conformacional bidimensional $(\phi, \psi)$ acarreta sobreposição atômica proibida (colisão mecânica entre oxigênios carbonílicos, hidrogênios amídicos e átomos $\text{C}_\beta$). Apenas pequenas regiões permitidas viabilizam conformações estáveis livres de repulsão, correspondentes exatamente às $\alpha$-hélices e folhas $\beta$."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "O experimento clássico de Christian Anfinsen com a enzima ribonuclease A em 1961 demonstrou que a proteína totalmente desnaturada e reduzida (com 8 mol/L de ureia e beta-mercaptoetanol) recuperava 100% de sua atividade catalítica nativa após a simples remoção dialítica dos agentes desnaturantes na presença de oxigênio. A conclusão conceitual monumental desse experimento estabeleceu que:",
        "alternativas": [
            "A) toda a informação necessária para orientar o enovelamento tridimensional nativo de uma proteína encontra-se contida de forma autônoma em sua estrutura primária (sequência de aminoácidos).",
            "B) o enovelamento de qualquer proteína requer obrigatoriamente a transcrição contínua de RNA ribossômico ativo.",
            "C) as pontes dissulfeto formam-se espontaneamente no vácuo sem necessidade de grupos funcionais sulfidrila.",
            "D) as proteínas necessitam de glicídios conjugados para atingirem qualquer conformação biológica.",
            "E) a desnaturação quebra irreversiblemente todas as ligações peptídicas covalentes de uma macromolécula."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Desdobramento e religamento correto: A ribonuclease A possui quatro pontes dissulfeto ($-\text{S}-\text{S}-$). Ao desnaturá-la com ureia e reduzir suas pontes com $\beta$-mercaptoetanol, ela tornou-se um novelo aleatório inativo. Se as pontes se refizessem ao acaso, haveria $105$ combinações isoméricas possíveis, com probabilidade teórica de acerto inferior a $1\%$.\n- **Etapa 2:** O Dogma de Anfinsen: Como a enzima regenerou $100\%$ de sua forma ativa sob remoção lenta da ureia, Anfinsen provou que a conformação nativa funcional corresponde ao estado termodinâmico de mínima energia livre de Gibbs ($\Delta G^\circ$), o qual é determinado estrita e exclusivamente pelas interações interatômicas codificadas na própria sequência de aminoácidos (estrutura primária)."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "enunciado": "A transformação linear do duplo recíproco de Lineweaver-Burk para a cinética enzimática expressa-se pela equação: $\\frac{1}{v} = \\frac{K_m}{V_{\\text{máx}}} \\cdot \\frac{1}{[S]} + \\frac{1}{V_{\\text{máx}}}$. Em um gráfico linear de $1/v$ no eixo das ordenadas em função de $1/[S]$ no eixo das abscissas, o ponto de interseção da reta com o eixo das abscissas (eixo x) fornece diretamente o valor numérico correspondente a:",
        "alternativas": [
            "A) -1 / Km.",
            "B) 1 / Vmáx.",
            "C) Km / Vmáx.",
            "D) -Vmáx / Km.",
            "E) 1 / Km."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Condição matemática para o intercepto no eixo x: No gráfico cartesiano, o cruzamento da reta linear com o eixo das abscissas ocorre quando o valor de ordenada é nulo, isto é, quando $\\frac{1}{v} = 0$.\n- **Etapa 2:** Resolução algébrica da abscissa: Igualando a zero na equação de Lineweaver-Burk: $0 = \\frac{K_m}{V_{\\text{máx}}} \\cdot \\left(\\frac{1}{[S]}\\right) + \\frac{1}{V_{\\text{máx}}} \\implies \\frac{K_m}{V_{\\text{máx}}} \\cdot \\left(\\frac{1}{[S]}\\right) = -\\frac{1}{V_{\\text{máx}}}$. Multiplicando ambos os lados por $V_{\\text{máx}}$ e dividindo por $K_m$, obtém-se: $\\frac{1}{[S]} = -\\frac{1}{K_m}$."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "enunciado": "O mecanismo catalítico da enzima quimotripsina (uma protease serínica pancreática) depende de uma tríade catalítica conservada em seu sítio ativo, constituída pelos resíduos de serina 195, histidina 57 e aspartato 102. A função catalítica coordenada exercida pela histidina 57 na primeira etapa da clivagem peptídica compreende:",
        "alternativas": [
            "A) atuar como catalisador básico geral, abstraindo o próton da hidroxila da serina 195 e convertendo-a em um alcóxido nucleofílico potente que ataca a carbonila do substrato.",
            "B) oxidar o anel benzênico do aminoácido a fenol ácido concentrado.",
            "C) transferir elétrons para cátions metálicos de cobre quelados na luz intestinal.",
            "D) quebrar a água do solvente em radicais livres de hidrogênio inflamáveis.",
            "E) ligar-se permanentemente ao oxigênio gasoso por pontes iônicas covalentes."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Polarização na tríade catalítica: O grupo carboxilato negativamente carregado do $\text{Asp}-102$ orienta o anel imidazol da $\text{His}-57$ através de ligação de hidrogênio, aumentando extraordinariamente a basicidade do nitrogênio desprotonado da histidina.\n- **Etapa 2:** Catálise básica geral e ataque nucleofílico: A $\text{His}-57$ abstrai o próton da hidroxila da $\text{Ser}-195$ vizinha no momento exato em que o substrato se aproxima, gerando um ânion alcóxido ($\text{CH}_2-\text{O}^-$) extremamente nucleofílico. Esse oxigênio ataca o carbono da carbonila da ligação peptídica a ser clivada, formando um intermediário tetraédrico estabilizado pelo buraco de oxianiônico."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "No transporte alostérico de oxigênio pela hemoglobina, a liberação de O2 nos tecidos metabolicamente ativos é fisiologicamente favorecida pelo Efeito Bohr e pela presença do 2,3-bisfosfoglicerato (2,3-BPG). Em nível biofísico-químico, o Efeito Bohr caracteriza-se por:",
        "alternativas": [
            "A) a diminuição do pH tecidual e o aumento da concentração de dióxido de carbono promoverem a protonação de resíduos de histidina e aminas terminais na hemoglobina, estabilizando pontes salinas do estado tenso (T) de baixa afinidade por O2 e forçando a entrega do gás aos tecidos.",
            "B) o congelamento forçado dos grupos heme por diminuição da pressão hidrostática.",
            "C) a quebra espontânea da hemoglobina em resíduos de mioglobina monomérica.",
            "D) a oxidação irreversível do ferro ferroso a ferro metálico insolúvel.",
            "E) a condensação de glicose nos alvéolos pulmonares gerando calor exotérmico."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Geração tecidual de prótons e $\text{CO}_2$: Tecidos musculares em alta atividade produzem $\text{CO}_2$ e ácido lático, acidificando o meio intracapilar ($\text{CO}_2 + \text{H}_2\text{O} \rightleftharpoons \text{HCO}_3^- + \text{H}^+$).\n- **Etapa 2:** Estabilização do estado tenso (T): Os prótons em excesso protonam resíduos específicos de aminoácidos (como a $\text{His}-146$ na cadeia $\beta$), viabilizando a formação de pares iônicos (pontes salinas) com o $\text{Asp}-94$. Essas pontes salinas estabilizam conformacionalmente o estado $\text{T}$ desoxigenado de baixa afinidade, deslocando a curva de saturação para a direita e expulsando as moléculas de $\text{O}_2$ para o citosol das células teciduais."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "A doença da vaca louca (Encefalopatia Espongiforme Bovina) e a doença de Creutzfeldt-Jakob em humanos são patologias neurodegenerativas fatais causadas por príons (PrP). A base estritamente conformacional e molecular da patogenicidade do príon infeccioso (PrPSc) frente à proteína celular nativa (PrPC) consiste em:",
        "alternativas": [
            "A) uma alteração pós-traducional puramente conformacional na qual regiões ricas em alfa-hélices da forma normal são convertidas em extensas folhas beta pregadas insolúveis, que se auto-propagam por agregação amiloide resistente a proteases sem alterar a sequência primária.",
            "B) mutações de clivagem de todas as ligações peptídicas que fragmentam o cérebro.",
            "C) infecção por um vírus gigante de DNA fita quádrupla circular resistente a calor.",
            "D) oxidação violenta de fosfolipídios gerando gases de cianeto nos neurônios.",
            "E) substituição de todos os L-aminoácidos por sacarose cristalina nos axônios."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Transição conformacional sem alteração de sequência: A proteína priônica celular normal ($\text{PrP}^C$) é rica em $\alpha$-hélices ($\approx 42\%$) e solúvel em detergentes brandos. Na forma patogênica ($\text{PrP}^{Sc}$), a sequência primária de aminoácidos é exatamente a mesma, mas a proteína sofre um redobramento drástico, passando a exibir mais de $43\%$ de folhas $\beta$-pregueadas.\n- **Etapa 2:** Efeito catalítico de molde e agregação: A forma $\text{PrP}^{Sc}$ atua como um molde alostérico infectivo que força moléculas nativas de $\text{PrP}^C$ a adotarem a conformação $\beta$. Essas folhas $\beta$ ricas em resíduos hidrofóbicos empilham-se em fibrilas amiloides insolúveis extremamente recalcitrantes à digestão por proteinase K e à esterilização convencional por autoclave."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "enunciado": "A constante catalítica kcat (também denominada número de renovação ou turnover number) de uma enzima representa o número máximo de moléculas de substrato convertidas em produto por molécula de enzima por segundo. A eficiência catalítica global de uma enzima sob condições fisiológicas subsaturantes de substrato é rigorosamente quantificada pela razão:",
        "alternativas": [
            "A) kcat / Km, cujo limite superior físico é imposto pela taxa de difusão controlada pelo encontro molecular no solvente aquoso (aproximadamente dez elevado a oito a dez elevado a nove por molar por segundo).",
            "B) Km / Vmáx, cujo valor tende a zero quando a temperatura atinge cem graus.",
            "C) kcat vezes a concentração de água elevada ao quadrado.",
            "D) Vmáx dividido pelo peso atômico do átomo de oxigênio do sítio ativo.",
            "E) produto da constante de Planck pelo número de Avogadro no vácuo."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Definição da constante de especificidade: Sob baixas concentrações de substrato ($[S] \ll K_m$), a velocidade da reação enzimática simplifica-se para $v = \frac{k_{\text{cat}}}{K_m} [E][S]$, assemelhando-se a uma reação de segunda ordem onde a razão $k_{\text{cat}} / K_m$ representa a constante de velocidade aparente.\n- **Etapa 2:** Limite de perfeição catalítica: Uma enzima atinge a 'perfeição catalítica' quando a razão $k_{\text{cat}} / K_m$ atinge o limiar de difusão de solutos em água ($10^8 - 10^9\\text{ M}^{-1}\\text{s}^{-1}$), o que significa que praticamente toda colisão física produtiva entre o substrato e o sítio ativo resulta em conversão instantânea em produto (como na superóxido dismutase, catalase e anidrase carbônica)."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "A síntese química de peptídeos em fase sólida (SPPS), concebida por Robert Bruce Merrifield (Prêmio Nobel de Química em 1984), permitiu a síntese laboratorial automatizada de proteínas com alto rendimento. A estratégia química indispensável utilizada na SPPS para evitar reações colaterais descontroladas consiste em:",
        "alternativas": [
            "A) ancorar covalentemente o primeiro aminoácido em uma resina polimérica insolúvel por sua carboxila C-terminal e realizar ciclos sucessivos de desproteção do grupo alfa-amino (utilizando grupos protetores ortogonais como Fmoc ou Boc) seguida por acoplamento mediado por carbodi-imidas.",
            "B) aquecer a mistura de vinte aminoácidos livres a quatrocentos graus Celsius sem solvente.",
            "C) dissolver todas as substâncias em mercúrio metálico líquido a frio.",
            "D) utilizar exclusivamente enzimas bacterianas isoladas de termófilos marinhos.",
            "E) substituir todas as ligações amídicas por ligações éter de silício sintéticas."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Imobilização em fase sólida: O aminoácido $\text{C}$-terminal é ligado covalentemente a esferas insolúveis de poliestireno reticulado. Isso permite lavar e filtrar o excesso de reagentes e subprodutos solúveis a cada passo com rendimento quantitativo sem perda de peptídeo.\n- **Etapa 2:** Proteção ortogonal e ativação: O grupo $\alpha$-amino do aminoácido a ser acoplado é bloqueado temporariamente com um grupo protetor sensível a base ($\text{Fmoc}$) ou ácido ($\text{Boc}$), enquanto as cadeias laterais reativas contêm protetores permanentes. A carboxila é ativada por reagentes como $\text{DCC}$ ou $\text{HBTU}$ formando ésteres reativos que acoplam à amina livre do peptídeo ancorado, crescendo a cadeia no sentido $\text{C} \to \text{N}$."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "A técnica analítica de dicroísmo circular (CD) no ultravioleta distante (190 a 250 nm) é amplamente empregada para quantificar o conteúdo de estruturas secundárias de proteínas em solução. A assinatura espectral clássica que diagnostica a presença de conformações de alfa-hélice bem estruturadas caracteriza-se por:",
        "alternativas": [
            "A) dois mínimos de elipticidade molar negativos intensos em 208 nm e 222 nm, acompanhados por um máximo positivo pronunciado em 192 nm.",
            "B) um único pico positivo em 350 nm e ausência de sinal no ultravioleta.",
            "C) emissão de luz fluorescente contínua em 600 nm visível a olho nu.",
            "D) absorção nula de qualquer fóton luminoso em toda a faixa espectral.",
            "E) um platô horizontal plano idêntico ao da água destilada desionizada."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Origem física do dicroísmo circular em proteínas: O CD mede a diferença na absorção de luz circularmente polarizada para a esquerda e para a direita ($\Delta \epsilon = \epsilon_L - \epsilon_R$) pelos cromóforos das ligações peptídicas imersos em ambientes quirais assimétricos periódicos.\n- **Etapa 2:** Impressão digital da $\alpha$-hélice: O acoplamento dipolar excitônico das transições eletrônicas $\pi \to \pi^*$ e $n \to \pi^*$ das amidas orientadas ordenadamente na $\alpha$-hélice gera um espectro característico inconfundível com duas bandas negativas em $208\text{ nm}$ e $222\text{ nm}$ e uma banda fortemente positiva em $192\text{ nm}$."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "enunciado": "A toxina sarin e outros agentes neurotóxicos organofosforados de guerra química provocam crise colinérgica fulminante por asfixia decorrente da contração espasmódica contínua dos músculos respiratórios. O mecanismo mecanicista molecular desse envenenamento envolve:",
        "alternativas": [
            "A) a fosforilação covalente irreversível da serina catalítica do sítio ativo da enzima acetilcolinesterase, impedindo a degradação da acetilcolina na fenda sináptica e mantendo os receptores pós-sinápticos permanentemente estimulados.",
            "B) a quebra das ligações fosfodiéster do DNA dos neurônios por radiação ionizante.",
            "C) a combustão direta dos lipídios da bainha de mielina com desprendimento de fumaça.",
            "D) a quelação irreversível de íons sódio que anula o potencial de ação cerebral.",
            "E) a precipitação de cristais de glicerol que obstruem os vasos sanguíneos pulmonares."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Inibição irreversível da acetilcolinesterase: A acetilcolinesterase possui uma tríade catalítica contendo um resíduo de serina ativado. O fósforo eletrofílico do organofosforado sofre ataque nucleofílico pela hidroxila da serina, eliminando fluoreto e formando uma ligação éster de fosfato extremamente estável e irreversível que inativa a enzima.\n- **Etapa 2:** Acúmulo maciço de acetilcolina: Sem a enzima ativa para hidrolisar a acetilcolina ($\text{ACh} \to \text{acetato} + \text{colina}$ em frações de milissegundo), o neurotransmissor acumula-se continuamente nas junções neuromusculares, provocando hiperestimulação ininterrupta dos receptores nicotínicos e muscarínicos, levando a fasciculações, convulsões e paralisia flácida asfíxica do diafragma."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "O hormônio peptídico insulina humana é constituído por duas cadeias polipeptídicas (cadeia A com 21 aminoácidos e cadeia B com 30 aminoácidos) interligadas covalentemente. O número total e a distribuição de pontes dissulfeto presentes na molécula madura de insulina compreendem rigorosamente:",
        "alternativas": [
            "A) três pontes dissulfeto no total, sendo duas pontes intercatenárias que unem as cadeias A e B e uma ponte dissulfeto intracatenária na cadeia A.",
            "B) cinco pontes dissulfeto exclusivamente intercatenárias unindo as pontas das fitas.",
            "C) uma única ponte dissulfeto localizada no centro da cadeia B.",
            "D) dez pontes dissulfeto distribuídas uniformemente a cada dois aminoácidos.",
            "E) ausência completa de pontes dissulfeto, sendo mantida apenas por pontes de hidrogênio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Arquitetura das cadeias da insulina: A insulina nativa é estabilizada por três pontes dissulfeto covalentemente fechadas entre resíduos de cisteína: duas pontes conectam a cadeia $\text{A}$ à cadeia $\text{B}$ ($\text{CysA7}-\text{CysB7}$ e $\text{CysA20}-\text{CysB19}$).\n- **Etapa 2:** Ponte intramolecular de alça: A terceira ponte dissulfeto situa-se inteiramente no interior da cadeia $\text{A}$ ($\text{CysA6}-\text{CysA11}$), fechando uma alça em anel de seis resíduos fundamental para o correto reconhecimento conformacional pelo receptor tirosina-quinase de insulina celular."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "O método clássico de degradação de Edman é utilizado para o sequenciamento automatizado de peptídeos a partir de sua extremidade N-terminal resíduo por resíduo. O reagente químico específico empregado nesse protocolo e o produto heterocíclico cíclico liberado a cada ciclo correspondem a:",
        "alternativas": [
            "A) fenilisotiocianato (PITC), que sob catálise ácida anidra cliva seletivamente o primeiro resíduo na forma de um derivado estável de feniltioidantoína (PTH-aminoácido), deixando a cadeia restante intacta com um resíduo a menos.",
            "B) ácido nítrico concentrado que oxida a proteína a sais de prata em meio alcalino.",
            "C) formaldeído puro que converte todas as aminas em hidrocarbonetos parafínicos.",
            "D) bromo molecular em tetracloreto de carbono gerando brometos de alquila aromáticos.",
            "E) cianeto de hidrogênio que libera monóxido de carbono e água desmineralizada."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Acoplamento com PITC: O fenilisotiocianato ($\text{C}_6\text{H}_5-\text{N}=\text{C}=\text{S}$) reage em meio alcalino brando com o grupo $\alpha$-amino livre da extremidade $\text{N}$-terminal do peptídeo, formando um derivado feniltiocarbamoil ($\text{PTC-peptídeo}$).\n- **Etapa 2:** Clivagem cíclica seletiva: O tratamento posterior com ácido forte anidro (como ácido trifluoroacético) promove o ataque intramolecular do enxofre à carbonila da primeira ligação peptídica, clivando-a e liberando o aminoácido terminal como anilinotiazolinona ($\text{ATZ}$), que é isomerizada ao derivado estável feniltioidantoína ($\text{PTH-aminoácido}$) identificado por $\text{HPLC}$, preservando o restante da cadeia peptídica intacta para o ciclo seguinte."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "enunciado": "A reação de catálise mediada pela enzima anidrase carbônica representa uma das mais rápidas da bioquímica celular, acelerando a hidratação reversível do dióxido de carbono: $\text{CO}_2 + \text{H}_2\text{O} \rightleftharpoons \text{HCO}_3^- + \text{H}^+$. A presença do cofator inorgânico de íon zinco (Zn2+) coordenado a três histidinas no sítio ativo é indispensável porque:",
        "alternativas": [
            "A) atua como um ácido de Lewis potente que polariza uma molécula de água coordenada, reduzindo seu pKa de 14 para cerca de 7 e gerando um íon hidróxido nucleofílico coordenado altamente reativo em pH fisiológico para atacar o CO2.",
            "B) oxida o carbono do dióxido de carbono a monóxido de carbono tóxico expirado.",
            "C) cliva as pontes de hidrogênio do citosol congelando o ambiente circundante.",
            "D) transforma os resíduos de histidina em nucleotídeos de adenina trifosfatada.",
            "E) impede qualquer alteração conformacional mantendo a enzima como um cristal estático."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Desprotonação da água ligada ao zinco: O cátion bivalente de zinco ($\text{Zn}^{2+}$) exerce forte atração eletrostática sobre o par de elétrons do oxigênio da molécula de água ligada em sua quarta posição de coordenação. Isso enfraquece as ligações $\text{O}-\text{H}$, diminuindo dramaticamente o seu $\text{pK}_a$ de $15,7$ para $7,0$.\n- **Etapa 2:** Ataque nucleofílico concertado: Em $\text{pH} = 7,4$, a molécula de água perde facilmente um próton para a solução, gerando uma espécie coordenada de hidróxido ($\text{Zn}^{2+}-\text{OH}^-$) que realiza um ataque nucleofílico instantâneo sobre o carbono eletrofílico do $\text{CO}_2$ adjacente no sítio ativo, gerando bicarbonato com taxa catalítica que excede $10^6$ eventos por segundo."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "As chaperonas moleculares (como a família Hsp70 e o complexo chaperonina GroEL/GroES) são maquinarias proteicas celulares indispensáveis que atuam na manutenção da homeostase proteica celular. A função biofísica primária exercida pelas chaperonas consiste em:",
        "alternativas": [
            "A) ligar-se temporariamente a superfícies hidrofóbicas expostas de polipeptídeos nascentes ou parcialmente desenovelados, prevenindo a sua agregação aberrante e proporcionando um microambiente isolado favorável ao enovelamento produtivo dependente de ATP.",
            "B) digerir o DNA de células infectadas por meio de clivagens nucleofílicas cegas.",
            "C) oxidar todos os resíduos de aminoácidos em dióxido de carbono na respiração celular.",
            "D) impedir a replicação mitótica de bactérias por congelamento das membranas.",
            "E) sintetizar glicogênio animal a partir de resíduos de cisteína dessecada."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Reconhecimento de manchas hidrofóbicas expostas: Polipeptídeos recém-saídos do túnel ribossômico ou desnaturados por choque térmico expõem resíduos apolares que tenderiam a colidir e agregar-se irreversivelmente no citoplasma apinhado (*macromolecular crowding*).\n- **Etapa 2:** Ciclo catalítico guiado por hidrólise de $\text{ATP}$: Chaperonas como o sistema GroEL/GroES aprisionam a proteína instável no interior de uma cavidade molecular fechada ('gaiola de Anfinsen'). No interior dessa câmara protegida e hidrofílica, a cadeia isolada ganha tempo termodinâmico para dobrar-se em sua conformação nativa correta, sendo liberada após a hidrólise de $\text{ATP}$."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "enunciado": "A inibição por feedback (retroalimentação negativa), amplamente observada em vias biossintéticas ramificadas de aminoácidos, caracteriza-se pelo fato de:",
        "alternativas": [
            "A) o produto final da via metabólica atuar como um inibidor alostérico específico da primeira enzima da via comprometida com sua síntese, interrompendo a produção desnecessária quando a concentração do produto atinge níveis elevados.",
            "B) o substrato inicial destruir irreversivelmente todas as enzimas da via celular.",
            "C) a reação ocorrer em velocidade infinita até o esgotamento do oxigênio tecidual.",
            "D) o produto final converter-se espontaneamente em sacarose cristalina inerte.",
            "E) a célula queimar todas as proteínas mitocondriais por calor latente estéril."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conservação de recursos energéticos: Na síntese bacteriana de isoleucina a partir de treonina, por exemplo, a conversão inicial é catalisada pela treonina desidratase.\n- **Etapa 2:** Desligamento alostérico da via: Quando os níveis intracelulares de isoleucina encontram-se adequados, a própria isoleucina liga-se a um sítio alostérico inibidor na treonina desidratase, inativando a enzima e cessando o fluxo metabólico sem desperdício de precursores ou $\text{ATP}$. A diminuição dos níveis de isoleucina promove a sua dissociação do sítio alostérico, reativando a via."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "A cromatografia de afinidade é considerada a técnica de purificação de proteínas de mais alta resolução e seletividade. O princípio biofísico-químico que confere essa resolução extraordinária fundamenta-se na:",
        "alternativas": [
            "A) interação biológica não covalente de altíssima especificidade entre a proteína-alvo presente no extrato bruto e um ligante químico acoplado covalentemente à matriz insolúvel da coluna (como anticorpo-antígeno, enzima-substrato ou tag de poli-histidina com Ni2+).",
            "B) queima oxidativa de todas as proteínas contaminantes por ácido nítrico concentrado.",
            "C) centrifugação mecânica diferencial que separa as moléculas por peso atômico no vácuo.",
            "D) evaporação seletiva do solvente até a secagem total da coluna em estufa a vapor.",
            "E) precipitação forçada de todas as biomoléculas na forma de cloretos insolúveis a frio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Retenção altamente seletiva: Enquanto milhares de proteínas celulares contaminantes escorrem livremente pela coluna por não reconhecerem o ligante imobilizado, a proteína de interesse liga-se com altíssima afinidade estereoquímica ao suporte funcionalizado (como proteínas recombinantes fusionadas com cauda de $6\\times\\text{His}$ que quelam fortemente íons $\text{Ni}^{2+}$ em resinas de nitrilotriacetato).\n- **Etapa 2:** Eluição competitiva pura: Após a lavagem completa das impurezas, a proteína de interesse é eluída suavemente da matriz mediante a adição de um competidor solúvel (como imidazol para a cauda de histidina) ou por ligeira variação de pH, obtendo-se o material com grau de pureza farmacêutico em etapa única."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "A glutationa reduzida (GSH) é um tripeptídeo atípico fundamental para a defesa antioxidante de hemácias e tecidos contra estresse oxidativo e peróxidos tóxicos. A fórmula da glutationa é gamma-L-glutamil-L-cisteinilglicina. A peculiaridade química essencial da ligação que une o resíduo de glutamato à cisteína consiste em:",
        "alternativas": [
            "A) ser uma ligação peptídica incomum formada entre a carboxila da cadeia lateral gama do glutamato e o grupo alfa-amino da cisteína, tornando a glutationa resistente à clivagem pela maioria das peptidases celulares comuns.",
            "B) ser uma ligação éster derivada da reação com glicerol fosfatado.",
            "C) apresentar átomos de mercúrio quelando os elétrons pi do anel heterocíclico.",
            "D) converter-se espontaneamente em timina por fotólise na luz solar visível.",
            "E) ligar-se permanentemente ao DNA nuclear através de pontes de cálcio metálico."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** A ligação isopeptídica $\gamma$: As ligações peptídicas canônicas ocorrem sempre através da $\alpha$-carboxila. Na glutationa, o grupo carboxila da cadeia lateral no carbono $\gamma$ ($\text{C}-4$) do glutamato condensa-se com o $\alpha$-amino da cisteína ($-\text{CO}-\text{NH}-$).\n- **Etapa 2:** Estabilidade e papel antioxidante: Como as aminopeptidases e proteases celulares comuns atacam estritamente ligações peptídicas $\alpha$ padrão, a junção $\gamma$-peptídica confere alta estabilidade metabólica intracelular. O grupo sulfidrila ($-\text{SH}$) da cisteína atua neutralizando peróxidos via glutationa peroxidase, convertendo-se em dímero oxidado de dissulfeto ($\text{GSSG}$)."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "enunciado": "A catálise enzimática por tensão ou distorção conformacional consiste na estratégia mecânica pela qual a enzima acelera a clivagem de uma ligação química estável. O substrato, ao ligar-se ao sítio ativo, tem sua geometria espacial forçada para uma conformação que:",
        "alternativas": [
            "A) mimetiza a geometria distorcida do estado de transição, enfraquecendo as ligações covalentes a serem quebradas por deformação angular de orbitais e facilitando o colapso nos produtos.",
            "B) impede o contato com moléculas de solvente por congelamento espontâneo do meio.",
            "C) transforma as ligações covalentes normais em ligações de fissão nuclear atômica.",
            "D) induz a polimerização instantânea do substrato em folhas pregadas de colágeno.",
            "E) elimina todos os átomos de oxigênio da molécula por redução estequiométrica a frio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Encaixe complementar ao estado de transição: Conforme postulado por Linus Pauling, o sítio ativo da enzima não é perfeitamente complementar ao substrato em seu estado fundamental (o que o 'prenderia' em um poço termodinâmico estável), mas sim à conformação distorcida do estado de transição ($\text{S}^\ddagger$).\n- **Etapa 2:** Alívio de tensão e colapso catalítico: Ao ligar-se à enzima (como na lisozima que distorce um anel de N-acetilglicosamina da conformação de cadeira para meia-cadeira planar), as ligações a serem rompidas são estiradas e seus orbitais desestabilizados geometricamente, reduzindo dramaticamente a barreira energética livre $\Delta G^\ddagger$ e viabilizando a clivagem imediata da ligação glicosídica."
    }
]

def validar_questoes(lista):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    if len(lista) != 60:
        raise ValueError(f"Total de questões incorreto: {len(lista)} (exigido: 60)")

    n_basico = sum(1 for q in lista if q["dificuldade"] == "basico")
    n_inter = sum(1 for q in lista if q["dificuldade"] == "intermediario")
    n_dificil = sum(1 for q in lista if q["dificuldade"] == "dificil")

    if n_basico != 20 or n_inter != 20 or n_dificil != 20:
        raise ValueError(f"Distribuição incorreta: Básico={n_basico}, Inter={n_inter}, Difícil={n_dificil}")

    letras_validas = {"A", "B", "C", "D", "E"}
    for q in lista:
        if len(q["alternativas"]) != 5:
            raise ValueError(f"Questão {q['id']} não possui 5 alternativas.")
        if q["gabarito"] not in letras_validas:
            raise ValueError(f"Gabarito inválido na questão {q['id']}: {q['gabarito']}")
        if q["dificuldade"] == "dificil":
            if "- **Etapa 1:**" not in q["explicacao"] or "- **Etapa 2:**" not in q["explicacao"]:
                raise ValueError(f"Questão difícil {q['id']} sem scaffolding completo de 2 etapas.")

    enunciados = [q["enunciado"] for q in lista]
    max_sim = 0.0
    par_max = ("", "")
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            sim = SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (lista[i]["id"], lista[j]["id"])
    print(f"Similaridade máxima: {max_sim * 100:.2f}% entre {par_max[0]} e {par_max[1]}")
    if max_sim >= 0.60:
        raise ValueError(f"Similaridade excessiva entre {par_max[0]} e {par_max[1]}: {max_sim * 100:.2f}%")

    prefixos = [
        " ".join(re.findall(r"\w+", q["enunciado"].lower())[:3]) for q in lista
    ]
    contagem_pref = Counter(prefixos)
    mais_comum, count = contagem_pref.most_common(1)[0]
    print(f"Prefixo mais comum: '{mais_comum}' ({count} ocorrências)")
    if count > 6:
        raise ValueError(f"Prefixo '{mais_comum}' excede o limite máximo permitido de 6 ({count} ocorrências).")

    print("Pré-validação APROVADA com sucesso!")


def formatar_markdown(lista):
    md = []
    md.append("---")
    md.append('série: "3ª Série"')
    md.append('disciplina: "Química"')
    md.append('unidade_temática: "Bioquímica"')
    md.append('objeto_de_conhecimento: "Aminoácidos e Proteínas: Estrutura, Propriedades Ácido-Base, Níveis de Organização e Cinética Enzimática"')
    md.append('ebook_fonte: "qui3-c18-obj1-aminoacidos-ligacao-peptidica.md, qui3-c18-obj2-proteinas-estrutura-enzimas.md"')
    md.append("habilidades:")
    md.append('  - "EM13CNT101"')
    md.append('  - "EM13CNT202"')
    md.append('  - "EM13CNT302"')
    md.append("total_exercicios: 60")
    md.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    md.append('status_revisao: "pendente"')
    md.append("---")
    md.append("")
    md.append("# Exercícios: Aminoácidos e Proteínas")
    md.append("")

    secoes = [
        ("Nível Básico", "basico"),
        ("Nível Intermediário", "intermediario"),
        ("Nível Difícil", "dificil"),
    ]

    idx_global = 1
    for titulo, nivel in secoes:
        md.append(f"## {titulo}")
        md.append("")
        sub_lista = [q for q in lista if q["dificuldade"] == nivel]
        for q in sub_lista:
            md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: aminoacidos-e-proteinas -->")
            md.append(f"### Questão {idx_global}")
            md.append(q["enunciado"])
            md.append("")
            for alt in q["alternativas"]:
                md.append(alt)
            md.append("")
            md.append(f"**Gabarito:** {q['gabarito']}")
            md.append("")
            md.append(f"**Explicação Detalhada:**")
            md.append(q["explicacao"])
            md.append("")
            idx_global += 1

    md.append("## Referências")
    md.append("")
    md.append("- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.")
    md.append("- NELSON, David L.; COX, Michael M. *Princípios de Bioquímica de Lehninger*. 7. ed. Porto Alegre: Artmed, 2019.")
    md.append("- PAIVA, João Roberto de. *Química: Ensino Médio*. São Paulo: Moderna, 2016. v. 3.")
    md.append("- STRYER, Lubert; BERG, Jeremy M.; TYMOCZKO, John L. *Bioquímica*. 8. ed. Rio de Janeiro: Guanabara Koogan, 2019.")
    md.append("- VOET, Donald; VOET, Judith G. *Bioquímica*. 4. ed. Porto Alegre: Artmed, 2013.")
    md.append("")

    return "\n".join(md)


def main():
    validar_questoes(questoes)
    conteudo_md = formatar_markdown(questoes)

    caminho_draft = "temp_draft.md"
    caminho_final = "content/medio/3-serie/quimica/cap-18-aminoacidos-e-proteinas/ebooks/aminoacidos-e-proteinas-exercicios.md"

    with open(caminho_draft, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"Rascunho gravado em {caminho_draft}. Chamando validador_educamob.py...")

    cmd = [sys.executable, "validador_educamob.py", caminho_draft, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True)

    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)

    if res.returncode == 0:
        print(f"\nCapitulo 18 (3a Serie) homologado com sucesso em: {caminho_final}\n")
    else:
        print(f"\nFalha na validacao do Capitulo 18! Codigo de saida: {res.returncode}\n")
        sys.exit(res.returncode)


if __name__ == "__main__":
    main()
