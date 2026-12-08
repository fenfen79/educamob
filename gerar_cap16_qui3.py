# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 16: Glicídios e Ácidos Nucleicos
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
        "enunciado": "Os glicídios constituem uma classe fundamental de biomoléculas conhecidas historicamente como carboidratos. Do ponto de vista estritamente químico e funcional, os monossacarídeos são definidos como:",
        "alternativas": [
            "A) polióis de cadeia longa terminados obrigatoriamente por grupos sulfônicos.",
            "B) poli-hidroxialdeídos ou poli-hidroxicetonas contendo múltiplos centros hidrofílicos.",
            "C) hidrocarbonetos insaturados cíclicos covalentemente hidratados por moléculas de água.",
            "D) ésteres graxos condensados formados pela esterificação de trióis com ácidos minerais.",
            "E) poliamidas lineares hidrossolúveis resultantes da união sucessiva de monômeros carboxílicos."
        ],
        "gabarito": "B",
        "explicacao": "Quimicamente, os monossacarídeos fundamentais são definidos como poli-hidroxialdeídos (aldoses, como a glicose e galactose) ou poli-hidroxicetonas (cetoses, como a frutose), possuindo uma função carbonila associada a várias hidroxilas alcoólicas."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "A glicose ($\text{C}_6\text{H}_{12}\text{O}_6$) é classificada estruturalmente como uma aldo-hexose porque apresenta em sua forma acíclica:",
        "alternativas": [
            "A) seis átomos de carbono e uma função aldeído terminal no carbono 1.",
            "B) uma cadeia linear com seis grupos cetônicos distribuídos simetricamente.",
            "C) cinco carbonos na cadeia principal e um grupo aldeído como ramificação lateral.",
            "D) um anel heterocíclico aromático contendo nitrogênio e oxigênio conjugados.",
            "E) ausência total de grupos funcionais polares em sua estrutura molecular."
        ],
        "gabarito": "A",
        "explicacao": "O termo 'aldo-hexose' indica que a molécula possui uma cadeia aberta de 6 carbonos ('hexose') com um grupo funcional aldeído no carbono terminal $\text{C}-1$ ('aldo')."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "Sob a ótica da química estrutural, a frutose destaca-se como o açúcar de maior dulçor relativo entre os monossacarídeos naturais e recebe a designação funcional de ceto-hexose. Tal classificação deve-se ao fato de sua estrutura conter:",
        "alternativas": [
            "A) uma função cetona localizada internamente na cadeia carbônica, tipicamente no carbono 2.",
            "B) exclusivamente funções álcool terciário sem qualquer presença de carbonila.",
            "C) uma função ácido carboxílico terminal que neutraliza bases fracas.",
            "D) sete átomos de carbono organizados em conformação de anel benzênico.",
            "E) duas funções aldeído concorrentes nos dois extremos da molécula."
        ],
        "gabarito": "A",
        "explicacao": "A frutose é uma ceto-hexose: possui 6 átomos de carbono e uma função cetona (carbonila interna) posicionada no carbono 2 ($\text{C}-2$) de sua forma acíclica."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "Na convenção estereoquímica de Fischer, os monossacarídeos recebem os descritores D ou L com base na configuração do:",
        "alternativas": [
            "A) primeiro carbono da cadeia, dependendo da rotação da carbonila.",
            "B) centro quiral mais distante do grupo carbonila principal.",
            "C) grupo fosfato ligado ionicamente na extremidade terminal.",
            "D) átomo de oxigênio do anel heterocíclico furanídico.",
            "E) último carbono aquiral que contenha dois átomos de hidrogênio."
        ],
        "gabarito": "B",
        "explicacao": "A classificação em D ou L toma como referência a configuração do gliceraldeído no carbono quiral mais distante da carbonila (por exemplo, o C-5 nas hexoses): se a hidroxila estiver à direita na projeção de Fischer, a série é D; se à esquerda, é L."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "Em meio aquoso fisiológico, as hexoses passam quase integralmente da forma de cadeia linear aberta para conformações cíclicas através de uma reação de:",
        "alternativas": [
            "A) substituição nucleofílica aromática catalisada por base conjugada.",
            "B) adição nucleofílica intramolecular formando um hemiacetal ou hemicetal cíclico.",
            "C) eliminação bimolecular com perda estequiométrica de vapor de água.",
            "D) hidrogenação oxidativa com redução espontânea do anel piranosídico.",
            "E) combustão branda enzimática com clivagem radicalar da cadeia central."
        ],
        "gabarito": "B",
        "explicacao": "A ciclização de monossacarídeos ocorre por ataque nucleofílico intramolecular da hidroxila (usualmente do C-5) sobre o carbono eletrofílico da carbonila, gerando um hemiacetal cíclico estável (anel piranosídico de 6 membros)."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "Com a formação do anel hemiacetálico cíclico na glicose, o carbono da carbonila original torna-se assimétrico e passa a ser denominado:",
        "alternativas": [
            "A) carbono carbinol terciário desativado.",
            "B) carbono anomérico gerador dos anômeros alfa e beta.",
            "C) centro aromático planar conjugado.",
            "D) radical livre intermediário estabilizado por ressonância.",
            "E) carbono quaternário aquiral simétrico."
        ],
        "gabarito": "B",
        "explicacao": "O carbono 1 da aldo-hexose, que era trigonal plano ($sp^2$) na cadeia aberta, torna-se tetraédrico ($sp^3$) e quiral ao fechar o anel; ele é chamado de carbono anomérico, originando os anômeros $\alpha$ e $\beta$."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A ligação covalente característica que une duas unidades de monossacarídeos para constituir um dissacarídeo é denominada:",
        "alternativas": [
            "A) ligação peptídica amídica.",
            "B) ligação glicosídica formada com liberação de água.",
            "C) ligação fosfodiéster simétrica.",
            "D) ponte dissulfeto oxidativa.",
            "E) atração iônica eletrostática simples."
        ],
        "gabarito": "B",
        "explicacao": "A condensação entre a hidroxila anomérica de um monossacarídeo e uma hidroxila de outro açúcar forma uma ligação éter acetálica denominada ligação glicosídica, com eliminação de uma molécula de água."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A sacarose, vulgarmente conhecida como açúcar comum de cana, é um dissacarídeo formado pela condensação química de:",
        "alternativas": [
            "A) duas moléculas de D-galactose unidas por ligação beta-1,4.",
            "B) uma molécula de D-glicose e uma de D-frutose.",
            "C) duas moléculas de D-glicose unidas exclusivamente em alfa-1,6.",
            "D) uma molécula de ribose e uma de desoxirribose.",
            "E) três monômeros de manose ligados covalentemente em série."
        ],
        "gabarito": "B",
        "explicacao": "A sacarose é formada pela união de $\alpha$-D-glicopiranose e $\beta$-D-frutofuranose através de uma ligação dicarbonílica $\alpha(1\to 2)\beta$, que imobiliza ambos os carbonos anoméricos."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "O principal carboidrato de reserva energética dos vegetais, estocado na forma de grânulos em tubérculos e sementes, é denominado:",
        "alternativas": [
            "A) amido, composto por cadeias de amilose e amilopectina.",
            "B) celulose, composta por ligações glicosídicas beta indegradáveis.",
            "C) quitina, rica em grupos amino acetilados insolúveis.",
            "D) colágeno, polímero estrutural de sustentação mecânica.",
            "E) ácido hialurônico, lubrificante biológico extracelular."
        ],
        "gabarito": "A",
        "explicacao": "O amido vegetal é o polissacarídeo de reserva energética constituído por dois polímeros de glicose: a amilose (linear com ligações $\alpha-1,4$) e a amilopectina (ramificada com ramificações $\alpha-1,6$)."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A celulose é o componente macromolecular fundamental da parede celular dos tecidos vegetais. Diferentemente do amido, a celulose não é digerida pelo trato digestório humano porque:",
        "alternativas": [
            "A) é insolúvel em água e sofre combustão espontânea a trinta e sete graus.",
            "B) possui ligações glicosídicas beta-1,4 para as quais o organismo humano não produz enzimas específicas.",
            "C) apresenta ramificações com pontes de chumbo que intoxicam os enterócitos.",
            "D) é degradada instantaneamente em etanol e gás carbônico no esôfago.",
            "E) apresenta anéis aromáticos altamente recalcitrantes a qualquer ataque biológico."
        ],
        "gabarito": "B",
        "explicacao": "A celulose é constituída por unidades de D-glicose conectadas por ligações glicosídicas $\beta-1,4$. O trato digestório humano produz apenas $\alpha$-amilases (que hidrolisam ligações $\alpha-1,4$), carecendo de enzimas celulases ativas."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "Os ácidos nucleicos (DNA e RNA) são biopolímeros lineares constituídos pela repetição ordenada de unidades monoméricas denominadas:",
        "alternativas": [
            "A) aminoácidos ligados por ligações peptídicas covalentes.",
            "B) nucleotídeos formados por base nitrogenada, pentose e fosfato.",
            "C) triglicerídeos insolúveis esterificados por glicerol neutro.",
            "D) peptídeos zwitteriônicos de carga líquida permanentemente neutra.",
            "E) fosfolipídios micelares com longas caudas hidrocarbônicas saturadas."
        ],
        "gabarito": "B",
        "explicacao": "A unidade monomérica dos ácidos nucleicos é o nucleotídeo, composto quimicamente por: uma base nitrogenada heterocíclica, um açúcar de cinco carbonos (aldopentose) e pelo menos um grupo fosfato."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "No aspecto estrutural do açúcar constituinte, a diferença essencial entre as moléculas de RNA e DNA reside no fato de que:",
        "alternativas": [
            "A) o RNA contém ribose, que possui uma hidroxila no carbono 2, enquanto o DNA contém desoxirribose sem hidroxila nessa posição.",
            "B) o DNA possui uma hexose aberta e o RNA possui uma pentose aromática.",
            "C) a ribose possui seis átomos de oxigênio a mais que a 2-desoxirribose.",
            "D) o DNA não apresenta anel de furanose em sua estrutura polimérica.",
            "E) o RNA possui apenas hidrogênios ligados à cadeia principal de sacarose."
        ],
        "gabarito": "A",
        "explicacao": "A ribose (presente no RNA) contém o grupo hidroxila ($-\text{OH}$) no carbono $2'$. A 2-desoxirribose (presente no DNA) possui apenas hidrogênio no carbono $2'$ (perdeu o oxigênio), o que confere maior estabilidade química ao DNA frente à hidrólise."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "As bases nitrogenadas dos ácidos nucleicos dividem-se em púricas e pirimídicas. Pertencem exclusivamente à classe das bases pirimídicas as substâncias:",
        "alternativas": [
            "A) adenina e guanina, contendo dois anéis heterocíclicos condensados.",
            "B) citosina, timina e uracila, contendo um único anel aromático heterocíclico.",
            "C) glicina, alanina e valina, contendo grupos amina alifáticos simples.",
            "D) timina e guanina, associadas por quatro pontes de enxofre.",
            "E) uracila e adenina, com conformações idênticas de anel de cinco membros."
        ],
        "gabarito": "B",
        "explicacao": "As bases pirimídicas (derivadas da pirimidina) possuem um único anel de 6 membros e abrangem a citosina (C), a timina (T, exclusiva do DNA) e a uracila (U, exclusiva do RNA). Adenina e guanina são purinas (com dois anéis fundidos)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "Na constituição das bases nitrogenadas, uma base pirimídica ocorre exclusivamente no DNA, sendo substituída por outra no RNA. Esse par corresponde a:",
        "alternativas": [
            "A) timina no DNA e uracila no RNA.",
            "B) guanina no DNA e citosina no RNA.",
            "C) adenina no DNA e timina no RNA.",
            "D) citosina no DNA e adenina no RNA.",
            "E) uracila no DNA e timina no RNA."
        ],
        "gabarito": "A",
        "explicacao": "A timina (5-metiluracila) é a base nitrogenada característica do DNA; no RNA, ela é substituída pela uracila (desprovida do grupo metila no carbono 5)."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "O esqueleto longitudinal covalentemente contínuo de uma fita simples de ácido nucleico é mantido por ligações do tipo:",
        "alternativas": [
            "A) fosfodiéster entre o fosfato do carbono cinco e a hidroxila do carbono três do nucleotídeo vizinho.",
            "B) pontes de hidrogênio intermoleculares entre adeninas sucessivas.",
            "C) amídicas peptídicas catalisadas por ribossomos celulares.",
            "D) dissulfeto oxidativas entre radicais de cisteína adjacentes.",
            "E) ésteres graxos saturados insolúveis em meio hidrofílico."
        ],
        "gabarito": "A",
        "explicacao": "O esqueleto açúcar-fosfato dos ácidos nucleicos é sustentado por ligações fosfodiéster, nas quais o grupo fosfato forma um diéster unindo o carbono $5'$ de um nucleotídeo à hidroxila do carbono $3'$ do nucleotídeo seguinte (sentido $5' \to 3'$)."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "De acordo com o modelo de dupla hélice proposto por Watson e Crick em 1953, as duas fitas complementares do DNA mantêm-se unidas através de:",
        "alternativas": [
            "A) ligações covalentes apolares de carbono-carbono entre as pentoses.",
            "B) ligações de hidrogênio específicas entre pares de bases nitrogenadas complementares.",
            "C) ligações peptídicas que conectam os grupos fosfato aos ribossomos.",
            "D) forças de repulsão eletrostática entre os ânions fosfato carregados.",
            "E) interações metálicas mediadas por cátions de ferro coordenados."
        ],
        "gabarito": "B",
        "explicacao": "A dupla hélice é mantida estável no seu centro pelo emparelhamento de bases nitrogenadas através de ligações de hidrogênio: Adenina pareia com Timina ($A=T$), e Guanina pareia com Citosina ($G\equiv C$)."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "Em relação à orientação espacial das fitas na dupla hélice do DNA, diz-se que as duas cadeias polinucleotídicas são:",
        "alternativas": [
            "A) paralelas e orientadas ambas rigorosamente na direção cinco linha para três linha.",
            "B) antiparalelas, com uma fita orientada cinco para três e a complementar três para cinco.",
            "C) dispostas transversalmente em ângulos de noventa graus sem contato estereoquímico.",
            "D) enoveladas em folhas pregadas beta de natureza exclusivamente peptídica.",
            "E) circulares concêntricas sem qualquer terminal livre identificável."
        ],
        "gabarito": "B",
        "explicacao": "As duas fitas da dupla hélice de DNA correm em sentidos opostos, caracterizando uma conformação antiparalela: uma fita segue a direção $5' \to 3'$, enquanto a fita complementar pareada corre na direção $3' \to 5'$."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT304",
        "enunciado": "As regras quantitativas de Chargaff estabelecem que, em qualquer amostra de DNA de fita dupla de organismos celulares:",
        "alternativas": [
            "A) a quantidade molar de timina é igual à de guanina.",
            "B) a quantidade molar de adenina é igual à de timina, e a de guanina é igual à de citosina.",
            "C) a porcentagem de uracila é rigorosamente o dobro da de citosina.",
            "D) todas as purinas encontram-se em concentração cinco vezes menor que as pirimidinas.",
            "E) o teor de oxigênio fosfórico excede sempre a quantidade total de bases nitrogenadas."
        ],
        "gabarito": "B",
        "explicacao": "Devido ao pareamento estrito na dupla hélice ($A$ pareia com $T$ e $G$ pareia com $C$), Erwin Chargaff demonstrou que $[A] = [T]$ e $[G] = [C]$, implicando também que a soma das purinas ($A+G$) é igual à soma das pirimidinas ($T+C$)."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "enunciado": "A reação clássica de caracterização de amido utilizando uma solução de iodo/iodeto (Lugol) baseia-se na formação de um complexo de coloração azul-escura intensa. Essa mudança cromática é explicada por:",
        "alternativas": [
            "A) oxidação destrutiva completa da glicose a ácido oxálico com desprendimento de gás.",
            "B) aprisionamento físico de moléculas de poliodeto no interior da hélice helicoidal da amilose.",
            "C) formação de um sal de prata insolúvel no carbono anomérico do açúcar redutor.",
            "D) precipitação instantânea de óxido de cobre avermelhado em meio fortemente ácido.",
            "E) redução do iodo molecular a iodeto gasoso decorrente da acidez da amilopeptina."
        ],
        "gabarito": "B",
        "explicacao": "A cadeia de amilose assume conformação helicoidal em meio aquoso. Os íons poliodeto ($\text{I}_3^- / \text{I}_5^-$) alojam-se no interior dessa hélice, permitindo transferência de carga que absorve a luz visível de modo característico, gerando a intensa cor azul-escura."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "enunciado": "Um açúcar é classificado como açúcar redutor quando possui a capacidade de atuar como agente redutor frente a reagentes de cobre alcalino (Fehling e Benedict). Para manifestar essa propriedade, a molécula deve necessariamente:",
        "alternativas": [
            "A) apresentar sua hidroxila anomérica livre em equilíbrio com a forma acíclica portadora de carbonila.",
            "B) ser totalmente insolúvel em água e apresentar todas as hidroxilas esterificadas.",
            "C) ter todos os carbonos anoméricos imobilizados em ligações glicosídicas estáveis.",
            "D) possuir exclusivamente átomos de carbono com hibridização $sp$ linear.",
            "E) conter átomos de fósforo quelando íons magnésio no centro catalítico."
        ],
        "gabarito": "A",
        "explicacao": "Para ser redutor, o carboidrato precisa de uma hidroxila anomérica livre (hemiacetal ou hemicetal) que possa se abrir na forma acíclica, expondo a função carbonila aldeídica ou alfa-hidroxicetônica suscetível à oxidação pelos íons cúpricos ($\text{Cu}^{2+}$)."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # ==========================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "O fenômeno da mutarrotação consiste na variação espontânea do poder rotatório específico de uma solução de D-glicose recém-dissolvida em água até alcançar o equilíbrio termodinâmico ($[\alpha]_D = +52,7^\circ$). A causa molecular desse processo é:",
        "alternativas": [
            "A) a conversão de toda a D-glicose em seu enantiômero L-glicose por racemização térmica.",
            "B) a interconversão dinâmica entre os anômeros alfa e beta através da forma acíclica aberta em equilíbrio.",
            "C) a quebra das ligações carbono-carbono com liberação estequiométrica de metanal.",
            "D) a polimerização instantânea em celulose amorfa que precipita no fundo do tubo.",
            "E) a fosforilação irreversível catalisada pelos íons hidroxila da água neutra."
        ],
        "gabarito": "B",
        "explicacao": "Ao dissolver $\alpha$-D-glicose ($[\alpha]_D = +112^\circ$) ou $\beta$-D-glicose ($[\alpha]_D = +18,7^\circ$) em água, ocorre a abertura temporária do anel hemiacetálico gerando o aldeído aberto e o subsequente re-fechamento, alcançando uma mistura de equilíbrio de cerca de $64\%$ de $\beta$ e $36\%$ de $\alpha$ com rotação de $+52,7^\circ$."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "Na conformação em cadeira do anômero beta-D-glicopiranose, todos os grupos substituintes volumosos (as quatro hidroxilas e o grupo hidroximetila $-\text{CH}_2\text{OH}$) ocupam preferencialmente posições equatoriais. Essa característica estrutural confere à molécula:",
        "alternativas": [
            "A) estabilidade termodinâmica singular com mínima repulsão estérica 1,3-diaxial.",
            "B) elevadíssima reatividade explosiva frente ao oxigênio atmosférico.",
            "C) ausência completa de centros quirais devido à simetria axial gerada.",
            "D) incapacidade total de interagir com moléculas de água através de pontes de hidrogênio.",
            "E) transformação instantânea em furanose aromática coplanar instável."
        ],
        "gabarito": "A",
        "explicacao": "A $\beta$-D-glicopiranose é única entre as aldo-hexoses porque na sua conformação em cadeira estável todos os seus grupos substituintes volumosos ($-\text{OH}$ nos carbonos 1, 2, 3 e 4, e $-\text{CH}_2\text{OH}$ no carbono 5) ficam em posições equatoriais, eliminando repulsões estéricas 1,3-diaxiais."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "A D-frutose é uma cetose que, em princípio, não possui grupo aldeído em sua estrutura acíclica. No entanto, ela testa positivo no Teste de Tollens e Benedict (comportamento de açúcar redutor). Esse comportamento anômalo é justificado por:",
        "alternativas": [
            "A) isomerização rápida catalisada por base aquosa via intermediário enediol, convertendo a cetose em aldoses redutoras.",
            "B) clivagem oxidativa direta da ligação cetônica gerando monóxido de carbono e ácido fórmico gasoso.",
            "C) presença de impurezas minerais de ferro que precipitam o cobre de forma inorgânica.",
            "D) oxidação seletiva do carbono 6 sem envolvimento do grupo carbonila interno.",
            "E) perda completa da quiralidade molecular pela conversão em hidrocarboneto saturado."
        ],
        "gabarito": "A",
        "explicacao": "Em meio básico fraco (como nos reativos de Tollens, Fehling e Benedict), as $\alpha$-hidroxicetonas sofrem o rearranjo tautomerizante de Lobry de Bruyn-Alberda van Ekenstein via intermediário cis-enediol, interconvertendo a D-frutose em D-glicose e D-manose, que atuam como aldeídos redutores."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "Ao comparar a maltose e a sacarose quanto ao caráter redutor frente ao reativo de Fehling, constata-se experimentalmente que:",
        "alternativas": [
            "A) ambas são não redutoras porque possuem ligação éter entre os anéis.",
            "B) a sacarose é redutora e a maltose é não redutora devido ao tamanho do anel furanosídico.",
            "C) a maltose é um açúcar redutor por preservar uma hidroxila anomérica livre, enquanto a sacarose é não redutora por ter ambos os carbonos anoméricos ligados.",
            "D) nenhuma reage com cobre sem prévia queima térmica completa a quatrocentos graus Celsius.",
            "E) ambas oxidam o cobre reduzindo-se simultaneamente a sais insolúveis de chumbo."
        ],
        "gabarito": "C",
        "explicacao": "Na maltose ($\alpha$-D-Glc-$(1\to 4)$-D-Glc), o carbono 1 do segundo resíduo de glicose permanece como hemiacetal livre, conferindo poder redutor. Na sacarose ($\alpha$-D-Glc-$(1\to 2)$-$\beta$-D-Fru), a ligação ocorre entre os dois carbonos anoméricos (C-1 da glicose e C-2 da frutose), bloqueando a abertura do anel."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "A lactose é o carboidrato característico do leite de mamíferos, constituído pela condensação entre galactose e glicose através de uma ligação glicosídica beta-1,4. Indivíduos intolerantes à lactose apresentam desconforto gastrointestinal decorrente:",
        "alternativas": [
            "A) da deficiência da enzima lactase no enterócito, levando à fermentação bacteriana colônica da lactose não absorvida com produção de gases e ácidos orgânicos.",
            "B) da síntese excessiva de ácido clorídrico provocada pela oxidação do oxigênio anomérico no estômago.",
            "C) de uma reação alérgica mediada por anticorpos contra os grupos fosfato do açúcar.",
            "D) da precipitação de cristais de galactose no epitélio renal causando uremia tóxica.",
            "E) da transformação da lactose em monóxido de carbono tóxico pelas enzimas hepáticas."
        ],
        "gabarito": "A",
        "explicacao": "A hipolactasia (intolerância à lactose) decorre da baixa atividade da enzima lactase ($\beta$-galactosidase) no intestino delgado. A lactose não digerida atinge o cólon, aumentando a pressão osmótica (atrai água) e sendo fermentada pelas bactérias da microbiota, gerando $\text{H}_2, \text{CO}_2, \text{CH}_4$ e ácidos graxos voláteis."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "A amilose e a amilopectina constituem as duas frações poliméricas do amido vegetal. A distinção química e conformacional primária entre essas duas frações consiste em:",
        "alternativas": [
            "A) a amilose ser composta exclusivamente por frutose e a amilopectina por galactose.",
            "B) a amilose apresentar cadeia linear com ligações alfa-1,4, enquanto a amilopectina apresenta ramificações com ligações alfa-1,6 a cada 24-30 resíduos.",
            "C) a amilopectina possuir ligações beta-1,4 que a tornam indigerível por vertebrados terrestres.",
            "D) a amilose conter átomos de fósforo quelando as hidroxilas em uma rede tridimensional insolúvel.",
            "E) ambas possuírem a mesma massa molar e grau de ramificação sem qualquer divergência estrutural."
        ],
        "gabarito": "B",
        "explicacao": "A amilose é um polímero predominantemente linear formado por resíduos de D-glicose unidos por ligações glicosídicas $\alpha-1,4$. A amilopectina é uma macromolécula altamente ramificada contendo, além das ligações $\alpha-1,4$, pontos de ramificação com ligações $\alpha-1,6$ a cada 24 a 30 resíduos."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "O glicogênio desempenha o papel de reserva energética nos tecidos animais (principalmente fígado e músculo esquelético). Estruturalmente, ele assemelha-se à amilopectina, mas diferencia-se por:",
        "alternativas": [
            "A) ser constituído por unidades de L-glicose unidas exclusivamente por ligações peptídicas.",
            "B) apresentar uma densidade de ramificações alfa-1,6 muito maior (a cada 8 a 12 resíduos de glicose), facilitando rápida mobilização enzimática.",
            "C) ser completamente linear e desprovido de qualquer extremidade redutora acessível.",
            "D) apresentar átomos de enxofre formando pontes dissulfeto insolúveis no citosol.",
            "E) ser sintetizado exclusivamente a partir de ácidos graxos saturados de cadeia média."
        ],
        "gabarito": "B",
        "explicacao": "O glicogênio possui estrutura análoga à da amilopectina, porém com ramificações $\alpha-1,6$ muito mais frequentes (a cada 8 a 12 resíduos). Essa alta ramificação confere maior solubilidade e uma imensa quantidade de pontes terminais não-redutoras acessíveis à glicogênio fosforilase para rápida liberação de glicose."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "A estabilidade e rigidez mecânica extraordinária das fibras de celulose na parede celular vegetal decorrem primariamente de:",
        "alternativas": [
            "A) uma extensa rede de ligações de hidrogênio intra e intermoleculares entre cadeias lineares estendidas e empacotadas paralelamente.",
            "B) ligações covalentes cruzadas de éster de fósforo sintetizadas na fase de lignificação.",
            "C) repulsões eletrostáticas desfavoráveis entre grupos carboxilato que forçam a separação das fitas.",
            "D) inclusão de íons cálcio formando retículos cristalinos puramente inorgânicos.",
            "E) presença de duplas ligações conjugadas conferindo aromaticidade e condutividade elétrica."
        ],
        "gabarito": "A",
        "explicacao": "As ligações glicosídicas $\beta-1,4$ conferem conformação estendida e linear à fita de celulose. Isso viabiliza o alinhamento paralelo de múltiplas cadeias unidas por uma densa rede de ligações de hidrogênio intermoleculares, constituindo microfibrilas cristalinas insolúveis de altíssima resistência à tração."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "A hidrólise enzimática ou química total de um ribonucleotídeo de citosina libera como produtos estequiométricos:",
        "alternativas": [
            "A) citosina (base pirimídica), D-ribose (aldopentose) e íon ortofosfato inorgânico.",
            "B) uracila, desoxirribose e ácido fosfórico anidro.",
            "C) adenina, sacarose e três íons pirofosfato solúveis.",
            "D) timina, glicerol e glicina zwitteriônica.",
            "E) citidina, glicose e difosfato de cálcio insolúvel."
        ],
        "gabarito": "A",
        "explicacao": "Cada nucleotídeo de citosina (citidilato) do RNA é formado pela união de três blocos constituintes: a base nitrogenada heterocíclica citosina, a aldopentose D-ribose e um grupo fosfato ($\text{PO}_4^{3-}$)."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "Nos nucleosídeos e nucleotídeos, a fixação da base nitrogenada heterocíclica ao anel furanosídico ocorre invariavelmente no carbono 1'. O vínculo covalente que assegura essa ancoragem estrutural recebe o nome de:",
        "alternativas": [
            "A) ligação peptídica do tipo amida secundária.",
            "B) ligação beta-N-glicosídica entre o C-1' da pentose e o nitrogênio da base heterocíclica.",
            "C) ligação fosfodiéster simétrica polarizada.",
            "D) ligação dissulfeto intermolecular oxidada.",
            "E) ligação éster carboxílica simples hidrolisável por lipase."
        ],
        "gabarito": "B",
        "explicacao": "A união entre o carbono anomérico $1'$ da pentose e o átomo de nitrogênio da base nitrogenada (o N-9 nas purinas ou o N-1 nas pirimidinas) é uma ligação $\beta$-N-glicosídica."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "No emparelhamento de bases nitrogenadas na dupla hélice de DNA, a ligação entre Guanina e Citosina difere do par Adenina e Timina quanto ao número de ligações de hidrogênio. A relação correta estabelece que:",
        "alternativas": [
            "A) o par A-T forma três pontes de hidrogênio e o par G-C forma apenas uma ponte fraca.",
            "B) o par G-C forma três ligações de hidrogênio, enquanto o par A-T forma apenas duas ligações de hidrogênio.",
            "C) ambos os pares formam rigorosamente duas ligações de hidrogênio simétricas.",
            "D) o par G-C une-se exclusivamente por forças hidrofóbicas sem pontes de hidrogênio.",
            "E) o par A-T necessita de quatro ligações de hidrogênio coordenadas por íons zinco."
        ],
        "gabarito": "B",
        "explicacao": "O emparelhamento $G\equiv C$ envolve três ligações de hidrogênio complementares (doador-aceitador-doador / aceitador-doador-aceitador), ao passo que o emparelhamento $A=T$ conta com apenas duas ligações de hidrogênio. Por isso, sequências ricas em G-C exigem temperaturas de fusão ($T_m$) mais elevadas."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "Uma amostra de DNA genômico purificada de uma espécie bacteriana revelou conter 32% de Adenina em sua composição molar total de bases. Aplicando as relações de Chargaff, a porcentagem molar de Citosina nessa amostra é de:",
        "alternativas": [
            "A) 18%.",
            "B) 32%.",
            "C) 36%.",
            "D) 64%.",
            "E) 8%."
        ],
        "gabarito": "A",
        "explicacao": "Como $[A] = [T]$, se há $32\%$ de $A$, há também $32\%$ de $T$, totalizando $64\%$ de bases $A+T$. O restante ($100\% - 64\% = 36\%$) corresponde à soma de $G+C$. Como $[G] = [C]$, a quantidade de Citosina é de $36\% / 2 = 18\%$."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "Em condições alcalinas moderadas (como pH 11), o RNA sofre rápida degradação por hidrólise alcalina em fragmentos nucleotídicos, enquanto o DNA permanece quimicamente intacto. Esse comportamento divergente deve-se à:",
        "alternativas": [
            "A) presença do grupo hidroxila no carbono 2' da ribose do RNA, que atua como nucleófilo intramolecular atacando o fosfato adjacente.",
            "B) maior eletronegatividade da base uracila frente à base timina fluorada.",
            "C) conformação em tripla hélice adotada exclusivamente pelas moléculas de RNA maduro.",
            "D) ausência de cátions magnésio na solução tampão de dissociação do DNA.",
            "E) formação de radicais hidroxila livres que oxidam seletivamente as purinas do RNA."
        ],
        "gabarito": "A",
        "explicacao": "No RNA, a hidroxila em $2'$ da ribose é desprotonada em meio básico, convertendo-se em um alcóxido altamente reativo que realiza um ataque nucleofílico intramolecular ao grupo fosfato do carbono $3'$, gerando um intermediário $2',3'$-cíclico que cliva a fita. No DNA, a ausência da hidroxila em $2'$ impede esse mecanismo."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "A desnaturação térmica da molécula de DNA em laboratório (efeito hipercrômico a 260 nm) consiste na:",
        "alternativas": [
            "A) clivagem irreversível de todas as ligações fosfodiéster do esqueleto carbônico.",
            "B) quebra das ligações de hidrogênio intercatenárias e desempilhamento das bases, separando as duas fitas complementares.",
            "C) combustão completa dos anéis de purina e pirimidina com liberação de amônia.",
            "D) oxidação das pentoses a dióxido de carbono mediada por radicais de oxigênio.",
            "E) conversão instantânea de todo o DNA em fitas idênticas de RNA mensageiro."
        ],
        "gabarito": "B",
        "explicacao": "A desnaturação térmica do DNA quebra as ligações fracas de hidrogênio entre as bases e o empilhamento hidrofóbico das purinas/pirimidinas, promovendo a separação das fitas complementares sem romper as ligações covalentes fosfodiéster do esqueleto."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "A temperatura de fusão ($T_m$) de uma molécula de DNA dupla fita é a temperatura na qual 50% das moléculas encontram-se desnaturadas. Comparando dois fragmentos de mesmo tamanho, o fragmento com maior teor de pares G-C apresentará:",
        "alternativas": [
            "A) menor $T_m$ devido à repulsão estérica das purinas volumosas.",
            "B) maior $T_m$ devido à presença de três ligações de hidrogênio e empilhamento pi-pi mais favorável entre as bases.",
            "C) o mesmo $T_m$, visto que a temperatura depende exclusivamente do comprimento em pares de bases.",
            "D) ausência de hipercromismo pela blindagem das cargas de fosfato.",
            "E) degradação instantânea em temperatura ambiente inferior a zero graus."
        ],
        "gabarito": "B",
        "explicacao": "Pares de base $G\equiv C$ apresentam três ligações de hidrogênio (contra duas de $A=T$) e interações de empilhamento de orbitais $\pi$ mais fortes e favoráveis no interior da hélice, demandando maior energia térmica para desestabilizar a estrutura duplex (maior $T_m$)."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "O ATP (adenosina trifosfato) é universalmente consagrado como a principal moeda de energia química celular livre. A imensa quantidade de energia liberada na hidrólise do ATP em ADP e fosfato inorgânico fundamenta-se termodinamicamente:",
        "alternativas": [
            "A) na clivagem de ligações anidrido fosfórico com alívio marcante de repulsão eletrostática entre cargas negativas vizinhas e estabilização por ressonância dos produtos.",
            "B) na combustão espontânea da adenina em contato com a água líquida intracelular.",
            "C) na destruição irreversível do anel de ribose gerando gases expansivos no citosol.",
            "D) na reação do grupo fosfato com aminoácidos gerando proteínas cristalinas insolúveis.",
            "E) na absorção de elétrons de alta energia provenientes de fótons de radiação cósmica."
        ],
        "gabarito": "A",
        "explicacao": "A hidrólise da ligação fosfoanidrido ($\Delta G^{\circ\prime} \approx -30,5\text{ kJ/mol}$) do ATP alivia a repulsão eletrostática entre as quatro cargas negativas próximas dos grupos fosfato ($\text{O}^-$) e gera produtos ($\text{ADP} + \text{P}_i$) estabilizados por solvatação e ressonância."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "enunciado": "Na análise clínica de urina de pacientes diabéticos descompensados, a presença de glicosúria é frequentemente confirmada pelo Teste de Benedict, que acusa precipitado tijolo. A equação de óxido-redução iônica que sintetiza essa reação é dada por:",
        "alternativas": [
            "A) $\text{R-CHO} + 2\,\text{Cu}^{2+} + 5\,\text{OH}^- \to \text{R-COO}^- + \text{Cu}_2\text{O}_{(s)} + 3\,\text{H}_2\text{O}$",
            "B) $\text{R-OH} + \text{Cu}^{0} + \text{H}^+ \to \text{R-CHO} + \text{Cu}^{2+} + \text{H}_2$",
            "C) $\text{R-COOH} + \text{Cu}_2\text{O} \to \text{R-CH}_3 + 2\,\text{CuO} + \text{O}_2$",
            "D) $2\,\text{R-CO-R'} + \text{Cu}^{2+} \to \text{R-R'} + \text{Cu}^{0} + 2\,\text{CO}_2$",
            "E) $\text{C}_6\text{H}_{12}\text{O}_6 + 6\,\text{O}_2 \to 6\,\text{CO}_2 + 6\,\text{H}_2\text{O}$"
        ],
        "gabarito": "A",
        "explicacao": "Os íons cúpricos ($\text{Cu}^{2+}$, azuis e solúveis como complexo de citrato) são reduzidos a íons cuprosos na forma de óxido cuproso ($\text{Cu}_2\text{O}$, sólido avermelhado cor de tijolo), enquanto o aldeído da aldo-hexose aberta é oxidado ao íon carboxilato correspondente."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "A oxidação enzimática controlada do carbono 6 de uma molécula de D-glicose, preservando intacto o carbono anomérico aldeídico, produz um importante intermediário biológico de conjugação e desintoxicação denominado:",
        "alternativas": [
            "A) ácido D-glucônico por oxidação do carbono 1.",
            "B) ácido D-glucurônico por oxidação seletiva do álcool primário terminal em C-6 a ácido carboxílico.",
            "C) sorbitol resultante da hidrogenação redutiva completa.",
            "D) ácido múcico insolúvel com planos de simetria aquirais.",
            "E) ácido cítrico do ciclo oxidativo mitocondrial."
        ],
        "gabarito": "B",
        "explicacao": "A oxidação do carbono terminal $-\text{CH}_2\text{OH}$ ($\text{C}-6$) de aldoses sem atacar o aldeído anomérico ($\text{C}-1$) gera os ácidos urônicos (neste caso, o ácido D-glucurônico), essencial para conjugar fármacos e bilirrubina no fígado para excreção."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT304",
        "enunciado": "No empacotamento do material genético em células eucarióticas, a molécula de DNA interage fortemente com as histonas para formar os nucleossomos. Essa interação físico-química é viabilizada fundamentalmente por:",
        "alternativas": [
            "A) ligações covalentes irreversíveis de fósforo-carbono mediadas por ligases.",
            "B) atração eletrostática entre os grupos fosfato aniônicos do esqueleto do DNA e as cadeias laterais catiônicas de lisina e arginina das histonas.",
            "C) forças apolares de van der Waals decorrentes da insolúvel hidrofobicidade das histonas.",
            "D) pontes de enxofre bivalentes coordenadas a cátions tóxicos de chumbo.",
            "E) reações de esterificação de Fischer entre a ribose e os resíduos de tirosina."
        ],
        "gabarito": "B",
        "explicacao": "O esqueleto do DNA é um polianião devido aos grupos fosfato desprotonados ($\text{pK}_a \approx 1$). As proteínas histonas são ricas em aminoácidos básicos carregados positivamente (lisina e arginina em pH fisiológico 7,4), permitindo fortes interações iônicas estabilizadoras no empacotamento de cromatina."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "enunciado": "Ao tratar uma amostra de sacarose pura com solução aquosa ácida a quente e neutralizar o meio, observa-se que a solução passa a dar resultado positivo no teste de Fehling e sofre uma inversão no sinal de seu poder rotatório específico (de dextrógiro para levógiro). Esse fenômeno justifica a denominação industrial de:",
        "alternativas": [
            "A) açúcar invertido, resultante da hidrólise da sacarose em uma mistura equimolar de glicose e frutose.",
            "B) caramelização destrutiva de açúcares por pirólise oxidativa anidra.",
            "C) epimerização alcalina de aldoses mediada por cálcio quelado.",
            "D) saponificação de carboidratos graxos em sais de sódio tensoativos.",
            "E) transesterificação de polissacarídeos vegetais em biodiesel aquoso."
        ],
        "gabarito": "A",
        "explicacao": "A sacarose possui $[\alpha]_D = +66,5^\circ$. Sob hidrólise ácida, ela se cliva em D-glicose ($[\alpha]_D = +52,7^\circ$) e D-frutose ($[\alpha]_D = -92,4^\circ$). A média resultante da mistura equimolar é fortemente levógira ($[\alpha]_D \approx -19,8^\circ$), justificando o nome açúcar invertido."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING
    # ==========================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "A D-alose e a D-glicose são aldo-hexoses isoméricas que diferem unicamente pela configuração estereoquímica do carbono 3 na projeção de Fischer: na D-alose todas as hidroxilas quirais (C-2, C-3, C-4 e C-5) encontram-se orientadas para o mesmo lado (à direita), enquanto na D-glicose a hidroxila de C-3 está voltada para a esquerda. Em termos de classificação estereoquímica formal, esses dois compostos são:",
        "alternativas": [
            "A) enantiômeros perfeitos dotados de poderes rotatórios idênticos em módulo e de sinais invertidos.",
            "B) diastereoisômeros epímeros no carbono 3 que possuem propriedades físicas e constantes termodinâmicas distintas.",
            "C) tautômeros de equilíbrio rápido regidos por migração prototrópica na carbonila.",
            "D) isômeros de posição decorrentes da localização do grupo funcional carbonílico.",
            "E) compostos meso aquirais por compensação interna de simetria molecular."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise da relação estereoisomérica: Duas moléculas que possuem a mesma fórmula molecular e mesma conectividade atômica, mas diferem na disposição espacial de centros quirais sem serem imagens especulares uma da outra, são classificadas como diastereoisômeros.\n- **Etapa 2:** Conceito de epímero: Quando dois diastereoisômeros diferem na configuração de exatamente um único centro quiral específico entre múltiplos existentes, são formalmente denominados epímeros. Como a D-alose e a D-glicose diferem unicamente na orientação da hidroxila em $\text{C}-3$, constituem um par de epímeros em C-3 com propriedades físicas distintas."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "Considere a reação de oxidação de aldoses por água de bromo ($\text{Br}_2/\text{H}_2\text{O}$) tamponada em pH neutro comparada à oxidação com ácido nítrico ($\text{HNO}_3$) concentrado a quente. Ao submeter a D-galactose a esses dois tratamentos oxidativos distintos, obtêm-se como produtos orgânicos principais, respectivamente:",
        "alternativas": [
            "A) ácido galactônico (oxidação exclusiva em C-1) e ácido galactárico/múcico (oxidação diácida em C-1 e C-6, sendo um composto meso opticamente inativo).",
            "B) glicerol monocarboxílico e monóxido de carbono gasoso decorrente da clivagem da cadeia.",
            "C) ácido galacturônico em ambos os processos por inércia do grupo aldeído anomérico.",
            "D) ácido oxálico e piruvato por clivagem oxidativa de todas as ligações carbono-carbono.",
            "E) sorbitol e galactitol por hidrogenação catalítica redox concorrente."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ação oxidativa branda da água de bromo: O bromo em meio aquoso oxida seletivamente o grupo aldeído anomérico ($\text{C}-1$) convertendo a aldose em um ácido aldônico (ácido galactônico), preservando intactos o álcool primário em $\text{C}-6$ e as hidroxilas secundárias.\n- **Etapa 2:** Ação enérgica do ácido nítrico: O $\text{HNO}_3$ aquoso concentrado atua simultaneamente no aldeído ($\text{C}-1$) e no álcool primário ($\text{C}-6$), oxidando ambos a grupos carboxila ($-\text{COOH}$) para produzir um ácido aldárico. No caso da D-galactose, o ácido galactárico (ácido múcico) possui um plano interno de simetria que torna a molécula aquiral (composto meso opticamente inativo)."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "A formação de glicosídeos através do tratamento de D-glicose com metanol anidro na presença de traços de gás clorídrico seco ($\text{HCl}$) produz uma mistura estequiométrica de metil-alfa-D-glicopiranosídeo e metil-beta-D-glicopiranosídeo. Sobre essas moléculas obtidas, é correto afirmar que:",
        "alternativas": [
            "A) tornam-se açúcares não redutores que perderam a capacidade de sofrer mutarrotação espontânea em água neutra.",
            "B) conservam o caráter redutor imediato frente a Fehling devido à regeneração contínua de aldeído.",
            "C) passam a quebrar espontaneamente a frio liberando metano e formaldeído na atmosfera.",
            "D) transformam-se em polímeros de peso molecular infinito com pontes de cloreto de alquila.",
            "E) reagem violentamente com soluções alcalinas concentradas para formar sabão graxo."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conversão de hemiacetal em acetal completo: A reação da hidroxila anomérica de um hemiacetal com um álcool na presença de ácido mineral anidro substitui a hidroxila por um grupo alcóxido ($-\text{OCH}_3$), transformando a ligação em um acetal completo (ligação glicosídica).\n- **Etapa 2:** Bloqueio da interconversão anomérica: Como acetais são quimicamente estáveis em soluções neutras e básicas, o anel não pode mais se abrir para expor o grupo carbonila livre. Consequentemente, os metilglicosídeos não exibem mutarrotação e tornam-se açúcares não redutores."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "O efeito anomérico consiste na tendência observada em derivados piranosídicos contendo substituintes eletronegativos no carbono anomérico (como halogênios ou grupos alcoxi) de adotarem a conformação axial, contrariando as previsões termodinâmicas puramente estéricas que favorecem posições equatoriais. Em nível quântico e orbitalar, esse efeito é explicado por:",
        "alternativas": [
            "A) hiperconjugação estabilizadora entre o par de elétrons não ligante do oxigênio endocíclico e o orbital antiligante sigma estrela da ligação carbono-substituinte quando em orientação axial anti-periplanar.",
            "B) repulsão eletrostática máxima que força o átomo de oxigênio a migrar para fora do anel de seis membros.",
            "C) formação de um anel aromático de Hückel com seis elétrons deslocalizados no heterociclo.",
            "D) atração dipolar desfavorável entre a ligação C-O equatorial e a nuvem pi da água de solvatação.",
            "E) impedimento estérico imposto exclusivamente pela presença de ligações duplas conjugadas."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Geometria e alinhamento orbitalar: Quando o substituinte eletronegativo no carbono anomérico ($\text{C}-1$) está em conformação axial, o par de elétrons não ligante ($n$) do oxigênio do anel fica anti-periplanar ($180^\circ$) em relação à ligação polarizada $\text{C}-X$.\n- **Etapa 2:** Deslocalização orbitalar de fronteira: Esse alinhamento geométrico perfeito viabiliza a sobreposição orbitalar entre o orbital não ligante do oxigênio e o orbital molecular desocupado antiligante ($\sigma^*_{\text{C}-X}$), deslocalizando densidade eletrônica ($n \to \sigma^*$). Essa estabilização eletrônica supera as pequenas repulsões estéricas 1,3-diaxiais."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "Na digestão humana de amilose e amilopectina, a enzima salivar e pancreática alfa-amilase cliva especificamente as ligações glicosídicas internas alfa-1,4 ao acaso, mas é completamente incapaz de hidrolisar as ligações de ramificação alfa-1,6 e ligações alfa-1,4 adjacentes a essas ramificações. O produto final remanescente da ação da amilase sobre a amilopectina antes da atuação das enzimas de borda em escova intestinal consiste em:",
        "alternativas": [
            "A) dextrinas-limite ramificadas, juntamente com maltose e maltotriose.",
            "B) celobiose pura e polímeros insolúveis de frutofuranose.",
            "C) monômeros isolados de galactose fosforilada prontos para absorção.",
            "D) dióxido de carbono e ácido lático liberados diretamente na luz duodenal.",
            "E) sacarose cristalina associada a partículas micelares de amido neutro."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo catalítico da $\alpha$-amilase: A $\alpha$-amilase atua como uma endoglicosidase que quebra aleatoriamente ligações glicosídicas $\alpha-1,4$ no interior da cadeia polimérica, gerando dissacarídeos (maltose) e trissacarídeos (maltotriose).\n- **Etapa 2:** Formação das dextrinas-limite: A enzima não cliva as ligações de ramificação $\alpha-1,6$ nem as ligações $\alpha-1,4$ próximas a até dois resíduos desses pontos de bifurcação. Os fragmentos poliméricos ramificados residuais que contêm as junções $\alpha-1,6$ são denominados dextrinas-limite, que necessitam da enzima isomaltase (ou $\alpha$-dextrinase) para sua quebra completa."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "O AZT (3'-azido-3'-desoxitimidina) foi o primeiro antirretroviral clinicamente aprovado para o tratamento da infecção pelo vírus HIV. A base mecânica e molecular pela qual o AZT-trifosfato inibe a transcriptase reversa viral fundamenta-se no fato de que:",
        "alternativas": [
            "A) substitui a hidroxila em 3' da desoxirribose por um grupo azida (-N3), impedindo a formação da ligação fosfodiéster subsequente e provocando o término prematuro da cadeia de DNA viral.",
            "B) oxida diretamente todas as pontes de hidrogênio da cápsula viral provocando sua precipitação ácida.",
            "C) atua quelando íons ferro impedindo o transporte de oxigênio para a polimerase viral.",
            "D) reage covalentemente com o RNA ribossômico humano inibindo a síntese proteica total.",
            "E) substitui todas as adeninas por uracilas anômalas gerando uma tripla hélice letal."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Reconhecimento pelo sítio ativo da transcriptase reversa: O AZT é fosforilado a AZT-trifosfato pelas quinases celulares e incorporado pela polimerase viral na fita nascente de DNA como um análogo de substrato da timidina.\n- **Etapa 2:** Término obrigatório de cadeia: Como o AZT possui um grupo azida ($-\text{N}_3$) no carbono $3'$ no lugar do grupo hidroxila ($-\text{OH}$), não existe nucleófilo disponível para atacar o fosfato $\alpha$ do próximo desoxirribonucleotídeo trifosfato, bloqueando a síntese de DNA viral."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "A desaminação oxidativa espontânea de resíduos de citosina em fitas de DNA é uma das lesões mutagênicas mais frequentes no genoma celular. Essa reação hidrolítica converte o grupo amina exocíclico da citosina em um grupo carbonila, gerando como produto mutagênico a base:",
        "alternativas": [
            "A) uracila, que se não for removida pela enzima uracila-DNA glicosilase provocará uma mutação de transição C:G para T:A na replicação seguinte.",
            "B) guanina, que causa colapso imediato da fita por repulsão eletrostática de purinas.",
            "C) timina fluorada com formação de ligação cruzada covalente intercatenária.",
            "D) hipoxantina, que pareia preferencialmente com resíduos de citosina fosfatada.",
            "E) histidina, desestabilizando o esqueleto de desoxirribose por catálise ácida."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo químico da desaminação: A hidrólise do grupo amina ($-\text{NH}_2$) no carbono 4 da citosina gera uma função carbonila ($\text{C}=\text{O}$), transformando a citosina em uracila.\n- **Etapa 2:** Consequência genética e evolutiva: A uracila pareia preferencialmente com a adenina ($U=A$). Na rodada seguinte de replicação, o par original $C:G$ converter-se-á em $T:A$. Esse é o motivo evolutivo essencial pelo qual o DNA utiliza timina (5-metiluracila) em vez de uracila: qualquer uracila encontrada no DNA é reconhecida como erro pela uracila-DNA glicosilase e reparada."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "A radiação ultravioleta do tipo UV-B (290 a 320 nm) induz lesões químicas características no DNA de células da pele através de uma reação fotoquímica entre bases pirimídicas vizinhas na mesma fita. A lesão primária resultante consiste em:",
        "alternativas": [
            "A) uma cicloadição fotoquímica [2+2] entre ligações duplas carbono-carbono de pirimidinas adjacentes, formando dímeros de timina com anel ciclobutano que distorcem a hélice.",
            "B) clivagem fotolítica homolítica de todas as ligações fosfodiéster do esqueleto.",
            "C) metilação oxidativa de adeninas convertendo-as em bases nitrogenadas tóxicas.",
            "D) epimerização completa de todos os carbonos 1' das pentoses do genoma celular.",
            "E) quebra de anéis de purina gerando resíduos polares solúveis em benzeno."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo fotoquímico pericíclico: A absorção de um fóton UV-B promove a excitação eletrônica $\pi \to \pi^*$ das ligações $\text{C}5=\text{C}6$ de resíduos adjacentes de timina ou citosina na mesma fita de DNA.\n- **Etapa 2:** Formação do anel de ciclobutano: As duas ligações duplas sofrem uma cicloadição fotoquímica $[2+2]$ permitida por simetria orbitalar, unindo covalentemente as duas bases em um dímero de ciclobutano-pirimidina (CPD). Essa estrutura rígida deforma o eixo da dupla hélice em cerca de $30^\circ$, bloqueando polimerases replicativas."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "Em ensaios de sequenciamento de DNA pelo método clássico de terminação de cadeia de Frederick Sanger, a reação requer a presença balanceada de desoxirribonucleotídeos trifosfato normais (dNTPs) e pequenas frações de didesoxirribonucleotídeos trifosfato (ddNTPs). A propriedade molecular crucial dos ddNTPs reside no fato de:",
        "alternativas": [
            "A) possuírem a ausência simultânea de grupos hidroxila nas posições 2' e 3' da pentose, impossibilitando a continuidade do ataque nucleofílico na polimerização.",
            "B) reagirem covalentemente com a polimerase desnaturando o sítio ativo irreversivelmente.",
            "C) emitirem fluorescência radiativa espontânea sem necessidade de excitação por laser óptico.",
            "D) promoverem a clivagem do DNA em nucleotídeos individuais por hidrólise ácida imediata.",
            "E) ligarem-se exclusivamente à fita molde bloqueando a abertura das forquilhas."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estrutura molecular do didesoxinucleotídeo: Um ddNTP (2',3'-didesoxinucleosídeo trifosfato) carece de grupos $-\text{OH}$ tanto no carbono $2'$ quanto no carbono $3'$ da pentose, contendo apenas átomos de hidrogênio nessas posições.\n- **Etapa 2:** Interrupção do crescimento da fita: Quando a DNA polimerase incorpora um ddNTP à cadeia crescente, não há grupo $3'-\text{OH}$ nucleofílico para atacar o fosfato $\alpha$ do dNTP seguinte, resultando no término estrito e preciso do fragmento de DNA naquele nucleotídeo específico."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "A técnica de Reação em Cadeia da Polimerase (PCR) amplifica exponencialmente sequências específicas de DNA in vitro mediante ciclos repetitivos de temperatura. Os três passos termocíclicos sequenciais que constituem cada ciclo de PCR e suas respectivas funções biofísico-químicas são:",
        "alternativas": [
            "A) Desnaturação térmica (94-98 graus Celsius, separação das fitas), Anelamento de primers (50-65 graus Celsius, hibridização de oligonucleotídeos iniciadores) e Extensão enzimática (72 graus Celsius, polimerização pela Taq DNA polimerase termorresistente).",
            "B) Congelamento rápido a zero grau, irradiação com micro-ondas e extração com fenol alcalino.",
            "C) Neutralização salina a trinta graus, centrifugação a quente e digestão com tripsina proteica.",
            "D) Eletroforese em gel dessecado, tratamento com formaldeído e precipitação com etanol anidro.",
            "E) Hidrogenação catalítica sobre paládio, condensação térmica e pirólise com carvão ativo."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Desnaturação e Anelamento: A $94-98^\circ\text{C}$, as pontes de hidrogênio da fita dupla são quebradas termicamente, gerando DNA fita simples. O resfriamento subsequente a $50-65^\circ\text{C}$ viabiliza a hibridização seletiva dos oligonucleotídeos iniciadores (*primers*) complementares às extremidades das regiões-alvo.\n- **Etapa 2:** Extensão com polimerase termofílica: A $72^\circ\text{C}$ (temperatura de atividade ótima da *Taq* DNA polimerase originária da bactéria termófila *Thermus aquaticus*), a enzima catalisa a síntese da fita complementar no sentido $5'\to 3'$, duplicando o número de cópias do fragmento a cada ciclo ($2^n$ cópias após $n$ ciclos)."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "A reação de degradação de Wohl converte uma aldo-hexose em uma aldo-pentose com encurtamento controlado de um carbono na cadeia. A sequência de reações químicas envolvida nesse protocolo sintético clássico compreende:",
        "alternativas": [
            "A) reação com hidroxilamina para formar a aldoxima, desidratação com anidrido acético gerando uma nitrila e eliminação de cianeto de hidrogênio sob catálise básica branda.",
            "B) queima oxidativa completa da molécula em combustão por chama de gás GLP.",
            "C) hidrogenação de Fischer sobre níquel Raney com perda estequiométrica de metano gasoso.",
            "D) adição de bromo molecular em meio fortemente amoniacal com precipitação de brometo.",
            "E) esterificação catalisada por ácido graxo gerando sabões de cadeia média insolúveis."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conversão do aldeído em derivado nitrila: A aldo-hexose reage com hidroxilamina ($\text{NH}_2\text{OH}$) formando uma aldoxima no carbono 1. O tratamento com anidrido acético peracetila as hidroxilas e desidrata a aldoxima, convertendo-a em um grupo nitrila ($-\text{C}\equiv\text{N}$).\n- **Etapa 2:** Eliminação de cianeto e regeneração de aldose: O tratamento com base fraca (como metóxido de sódio) desesterifica as hidroxilas e desencadeia a eliminação reversa de $\text{HCN}$ (retro-ciano-hidrinação), liberando uma aldopentose com um carbono a menos preservando as configurações relativas dos carbonos remanescentes."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "enunciado": "A síntese de Kiliani-Fischer permite alongar a cadeia de uma aldose em um átomo de carbono, convertendo, por exemplo, uma aldopentose em duas aldo-hexoses diastereoisoméricas epiméricas no carbono 2. Essa duplicidade de produtos decorre do fato de:",
        "alternativas": [
            "A) a adição nucleofílica de cianeto (HCN) ao carbono sp2 planar da carbonila ocorrer com igual probabilidade por ambas as faces, gerando um novo centro estereogênico com duas configurações possíveis.",
            "B) ocorrer racemização simultânea de todos os centros quirais da molécula preexistente.",
            "C) o grupo fosfato desidratar o açúcar gerando misturas de anômeros no anel de furanose.",
            "D) o solvente etéreo promover a clivagem do anel aromático em proporções iguais a quente.",
            "E) a catálise metálica de cobre inverter unicamente a configuração quiral do carbono 5 terminal."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ataque nucleofílico à carbonila aquiral: O carbono da carbonila da aldopentose possui hibridização $sp^2$ e geometria trigonal plana. O ataque nucleofílico do íon cianeto ($\text{CN}^-$) pode ocorrer pela face *re* ou pela face *si*, gerando duas cianoidrinas diastereoisoméricas com configurações opostas no novo centro quiral ($\text{C}-2$).\n- **Etapa 2:** Hidrólise e redução a aldoses: A subsequente hidrólise das cianoidrinas a ácidos carboxílicos seguida de redução (ou redução catalítica direta a iminas e hidrólise) gera duas aldo-hexoses epímeras em C-2 (como D-glicose e D-manose a partir de D-arabinose)."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "Considere o polissacarídeo heparina, um glicosaminoglicano sulfatado de alta densidade de carga presente na matriz extracelular de mastócitos e utilizado na clínica médica como anticoagulante potente. A base físico-química da atividade biológica da heparina fundamenta-se:",
        "alternativas": [
            "A) na atração eletrostática dos seus grupos sulfato e carboxilato polianiônicos por resíduos básicos de lisina e arginina da antitrombina III, induzindo mudança conformacional que potencializa em milhares de vezes a inativação da trombina.",
            "B) na oxidação destrutiva dos íons cálcio com formação de sulfato de cálcio que precipita nos vasos.",
            "C) na incorporação aos ribossomos que bloqueia a síntese de proteínas no fígado humano.",
            "D) na sua insolubilidade em água que atua mecanicamente como uma barreira física obstrutiva.",
            "E) no seu poder redutor que consome todo o oxigênio celular prevenindo a coagulação."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Natureza polianiônica da heparina: A heparina é a macromolécula biológica de maior densidade de carga negativa conhecida, devido à profusão de grupos éster de sulfato ($-\text{OSO}_3^-$), sulfamida ($-\text{NHSO}_3^-$) e carboxilato ($-\text{COO}^-$) em suas unidades repetitivas de dissacarídeos urônicos.\n- **Etapa 2:** Interação eletrostática com antitrombina III: Uma sequência pentassacarídica específica da heparina interage fortemente com o sítio básico da proteína plasmática antitrombina III ($\text{AT-III}$). Essa ligação altera a conformação da $\text{AT-III}$, acelerando em mais de $1.000$ vezes sua capacidade de inativar os fatores de coagulação trombina ($\text{IIa}$) e fator $\text{Xa}$."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "No fenômeno do intercalamento molecular em DNA, fármacos antineoplásicos policíclicos planares como a doxorrubicina (adriamicina) e sondas fluorescentes como o brometo de etídio inserem-se espontaneamente entre pares de bases nitrogenadas adjacentes da dupla hélice. As forças intermoleculares predominantes que impulsionam esse intercalamento são:",
        "alternativas": [
            "A) interações hidrofóbicas de empilhamento pi-pi entre os anéis aromáticos do intercalante e as bases nitrogenadas, associadas a forças de dispersão de London favoráveis.",
            "B) ligações covalentes irreversíveis de fósforo com eliminação de gás cloro no núcleo celular.",
            "C) ligações iônicas puras mediadas exclusivamente por cátions divalentes de magnésio quelado.",
            "D) forças de repulsão eletrostática desfavoráveis que forçam o desenrolamento total da cromatina.",
            "E) ligações peptídicas que fundem a droga ao esqueleto carbônico de desoxirribose."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Adaptação conformacional da dupla hélice: Para acomodar o agente intercalante, a dupla hélice de DNA sofre um desenrolamento parcial local e um estiramento vertical do esqueleto fosfodiéster, dobrando o espaçamento entre pares vizinhos de bases adjacentes de $3,4\text{ \AA}$ para cerca de $6,8\text{ \AA}$.\n- **Etapa 2:** Termodinâmica do empilhamento $\pi-\pi$: O sistema planar heteroaromático do agente intercalante desliza entre as superfícies hidrofóbicas dos pares de bases pareados, maximizando as interações de van der Waals e de empilhamento $\pi-\pi$ dipolar induzido, com grande ganho de entropia pela liberação de moléculas de água ordenadas no interior do sulco."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "A conformação canônica da dupla hélice de DNA descrita por Watson e Crick é o B-DNA, caracterizado por ser uma hélice dextrógira com diâmetro de cerca de 2 nm. No entanto, sob condições laboratoriais de alta concentração salina ou presença de sequências purina-pirimidina alternadas (como poli(dG-dC)), a molécula pode sofrer transição conformacional para a forma Z-DNA, que se caracteriza por:",
        "alternativas": [
            "A) ser uma hélice levógira alongada e delgada cujo esqueleto açúcar-fosfato adota uma trajetória em zigue-zague decorrente da alternância de conformações anti e syn nas bases.",
            "B) uma hélice tripla estática mantida unida exclusivamente por quatro pontes de enxofre.",
            "C) uma forma planar globular desprovida de qualquer sulco maior ou menor identificável.",
            "D) um polímero cíclico que perdeu todas as suas pontes de hidrogênio intercatenárias.",
            "E) um complexo puramente inorgânico insolúvel em tampões biológicos aquosos a trinta e sete graus."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Geometria da hélice Z-DNA: Ao contrário das formas canônicas A-DNA e B-DNA (que são hélices dextrógiras), o Z-DNA é uma dupla hélice levógira (*left-handed*), com diâmetro mais delgado ($1,8\text{ nm}$) e maior número de pares de bases por volta ($12$ pb contra $10,5$ no B-DNA).\n- **Etapa 2:** Origem molecular do padrão em zigue-zague: A rotação da ligação glicosídica nos resíduos de desoxiguanosina adota a conformação *syn* incomum (com a base sobre o anel da pentose com enrugamento $3'-endo$), enquanto as desoxicitidinas mantêm a conformação canônica *anti* (com enrugamento $2'-endo$). Essa alternância rítmica *anti-syn* confere ao esqueleto fosfodiéster uma trajetória em zigue-zague."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "Extremidades de cromossomos eucarióticos (telômeros) contêm repetições ricas em guanina (como a sequência tandem humana TTAGGG) que podem dobrar-se em estruturas terciárias não-canônicas tetra-helicoidais denominadas G-Quadruplexes (G4). A unidade planar básica de estabilização do G-Quadruplex é mantida por:",
        "alternativas": [
            "A) uma tétrade de guaninas (G-quarteto) na qual quatro resíduos de guanina associam-se em arranjo coplanar quadrado através de oito ligações de hidrogênio de Hoogsteen coordenadas no centro por um cátion monovalente como K+.",
            "B) quatro moléculas de adenina unidas por ligações covalentes com eliminação de gás hélio.",
            "C) reações de alquilação radicalar induzidas por metais pesados tóxicos em meio celular.",
            "D) condensação de riboses em anéis macrocíclicos de éter de coroa insolúveis.",
            "E) ligações peptídicas estabilizadas por íons amônio em meios altamente ácidos."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Arranjo planar e ligações de Hoogsteen: No quarteto de guaninas (tétrade G), quatro moléculas de guanina dispõem-se em um plano quadrado mantidas unidas por uma rede cíclica de oito ligações de hidrogênio não canônicas do tipo Hoogsteen, em que a face de Watson-Crick de uma guanina interage com a face de Hoogsteen da guanina adjacente.\n- **Etapa 2:** Coordenação central por cátion monovalente: Os átomos de oxigênio das carbonilas ($\text{O}-6$) das quatro guaninas convergem para o centro da cavidade interna. Devido ao tamanho de raio iônico compatível ($1,38\text{ \AA}$), um cátion potássio ($\text{K}^+$) aloja-se exatamente entre os planos das tétrades, minimizando repulsões dipolares e conferindo estabilidade termodinâmica singular ao G-quadruplex."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "A reação de metilação do DNA em células eucarióticas, mediada por DNA metiltransferases (DNMTs) que utilizam S-adenosilmetionina (SAM) como doador de metila, atua como um mecanismo epigenético de silenciamento gênico. O local atômico e molecular onde essa metilação ocorre predominantemente no genoma de mamíferos é:",
        "alternativas": [
            "A) no carbono 5 do anel pirimídico de resíduos de citosina em ilhotas de dinucleotídeos CpG, gerando 5-metilcitosina sem alterar o padrão de pareamento com a guanina.",
            "B) na hidroxila 3' da desoxirribose que bloqueia permanentemente a ligação fosfodiéster celular.",
            "C) no átomo de nitrogênio 1 da adenina impedindo qualquer pareamento com a timina.",
            "D) no oxigênio terminal do grupo fosfato transformando o nucleotídeo em um hidrocarboneto apolar.",
            "E) na ligação glicosídica forçando a perda espontânea de todas as purinas do núcleo celular."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Sítio de metilação enzimática: As enzimas DNA metiltransferases transferem um grupo metila ($-\text{CH}_3$) ativado do cofator SAM para a posição $\text{C}-5$ do anel de citosina em dinucleotídeos $\text{CpG}$ ($\text{C-fosfato-G}$).\n- **Etapa 2:** Preservação do pareamento e efeito regulatório: A formação de 5-metilcitosina projeta o grupo metila para dentro do sulco maior da dupla hélice sem interferir na face de pareamento de Watson-Crick (a 5-metilcitosina continua formando três ligações de hidrogênio com a guanina). Essa saliência hidrofóbica no sulco maior recruta proteínas com domínios de ligação a metil-CpG (MBD), promovendo condensação da cromatina e silenciamento transcricional."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "A modificação pós-transcricional denominada 'Cap 5'' do RNA mensageiro eucariótico é indispensável para a estabilidade contra ribonucleases e para o reconhecimento pelos fatores de iniciação da tradução nos ribossomos. Do ponto de vista químico e conformacional, a estrutura do Cap 5' é constituída por:",
        "alternativas": [
            "A) um resíduo de 7-metilguanosina ligado ao primeiro nucleotídeo transcrito através de uma ponte incomum de trifosfato 5'-para-5'.",
            "B) uma cadeia linear de vinte alaninas unidas por ligações peptídicas covalentes.",
            "C) uma cauda de desoxirriboses puras que mimetizam a dupla hélice do DNA.",
            "D) um anel de esteroide graxo insolúvel que ancora o mRNA na membrana plasmática.",
            "E) um resíduo de timina desidratada ligada por ligação éster ao fosfato 3' terminal."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ligação atípica $5'-5'$ trifosfato: Enquanto todas as ligações nucleotídicas canônicas ocorrem na direção $5'\to 3'$, a síntese do cap adiciona uma molécula de $\text{GMP}$ ao nucleotídeo inicial do pré-mRNA através de uma junção reversa trifosfato $\text{C}5'-\text{O}-\text{P}-\text{O}-\text{P}-\text{O}-\text{P}-\text{O}-\text{C}5'$.\n- **Etapa 2:** Metilação no nitrogênio N-7: O resíduo de guanosina adicionado é posteriormente metilado no átomo de nitrogênio $7$ do anel de purina pela guanina-7-metiltransferase ($\text{m}^7\text{G}$), introduzindo uma carga positiva permanente que protege a extremidade $5'$ de ataques de $5'\to 3'$ exorribonucleases celulares."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "enunciado": "A clivagem de ligações glicosídicas mediada por ácido mineral aquoso opera através de catálise ácida específica. O mecanismo detalhado da hidrólise ácida da maltose envolve a protonação do oxigênio glicosídico, seguida pela etapa determinante da velocidade que consiste na:",
        "alternativas": [
            "A) saída da molécula neutra de glicose como grupo abandonador com geração concomitante de um cátion oxocarbênio intermediário estabilizado por ressonância no anel piranosídico, o qual sofre subsequente ataque nucleofílico pela água.",
            "B) quebra homolítica radicalar da ligação C-C gerando radicais alquila altamente tóxicos.",
            "C) eliminação bimolecular E2 forçada pelo solvente com formação transitória de alcinos.",
            "D) fosforilação espontânea da ribose impulsionada por repulsão eletrostática intramolecular.",
            "E) redução direta do carbono anomérico a hidrocarboneto saturado sem absorção de solvente."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Protonação e partida do grupo de saída: A protonação do oxigênio da ponte glicosídica enfraquece a ligação acetálica. O resíduo de glicose protonado abandona o complexo como uma molécula neutra de D-glicose, gerando um cátion intermediário no carbono anomérico ($\text{C}-1$).\n- **Etapa 2:** Estabilização do íon oxocarbênio e captura aquosa: O carbocátion gerado é fortemente estabilizado pelo par de elétrons não ligante do oxigênio endocíclico do anel, formando um íon oxocarbênio planar ($\text{C}=\text{O}^+$). Na etapa rápida, uma molécula de água do meio ataca o oxocarbênio, regenerando o catalisador ácido ($\text{H}^+$) e fornecendo a segunda molécula de glicose livre com hidroxila anomérica hemiacetálica."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT304",
        "enunciado": "A reação em cadeia de transcriptase reversa quantitativa (RT-qPCR) para detecção de vírus de RNA (como o vírus da gripe influenza e o coronavírus SARS-CoV-2) exige duas etapas enzimáticas acopladas antes da detecção do sinal fluorescente. A fundamentação química e funcional dessas duas etapas sequenciais compreende:",
        "alternativas": [
            "A) transcrição reversa do genoma viral de RNA em uma fita complementar de DNA estável (cDNA) catalisada por transcriptase reversa DNA polimerase RNA-dependente, seguida pela amplificação geométrica exponencial do cDNA alvo por PCR com Taq DNA polimerase.",
            "B) digestão destrutiva do RNA por ácido nítrico concentrado e precipitação de sais de cobre solúveis.",
            "C) combustão biológica em presença de permanganato com quantificação de gás carbônico.",
            "D) conversão instantânea de RNA em proteínas marcadas por radioatividade no interior do termociclador.",
            "E) hidrogenação catalítica do RNA transformando-o em gorduras saturadas identificadas por cromatografia."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Síntese de cDNA pela transcriptase reversa: Como a DNA polimerase da PCR utiliza estritamente moldes de DNA duplex e desoxirribonucleotídeos trifosfato, o RNA viral purificado precisa ser retrotranscrito em DNA complementar ($\text{cDNA}$) mediante uma DNA polimerase RNA-dependente (transcriptase reversa) ancorada por iniciadores específicos ou randômicos.\n- **Etapa 2:** Amplificação quantitativa por PCR em tempo real: O $\text{cDNA}$ estável resultante entra no ciclo térmico padrão da PCR (desnaturação, anelamento e extensão). A incorporação de sondas fluorescentes de hidrólise (como sondas TaqMan com fluoróforo repórter e supressor *quencher*) ou corantes intercalantes emite fluorescência proporcional ao número de amplicons gerados a cada ciclo, determinando o ciclo limiar ($C_q$ ou $C_t$) da carga viral da amostra clínica."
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

    # Checar alternativas e gabaritos
    letras_validas = {"A", "B", "C", "D", "E"}
    for q in lista:
        if len(q["alternativas"]) != 5:
            raise ValueError(f"Questão {q['id']} não possui 5 alternativas.")
        if q["gabarito"] not in letras_validas:
            raise ValueError(f"Gabarito inválido na questão {q['id']}: {q['gabarito']}")
        # Verificar scaffolding nos difíceis
        if q["dificuldade"] == "dificil":
            if "- **Etapa 1:**" not in q["explicacao"] or "- **Etapa 2:**" not in q["explicacao"]:
                raise ValueError(f"Questão difícil {q['id']} sem scaffolding completo de 2 etapas.")

    # Similaridade textual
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

    # Prefixos de 3 palavras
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
    # Frontmatter rigoroso
    md.append("---")
    md.append('série: "3ª Série"')
    md.append('disciplina: "Química"')
    md.append('unidade_temática: "Bioquímica"')
    md.append('objeto_de_conhecimento: "Glicídios e Ácidos Nucleicos: Estrutura, Propriedades, Classificação e Biofísica Molecular"')
    md.append('ebook_fonte: "qui3-c16-obj1-glicidios-estrutura-classificacao.md, qui3-c16-obj2-acidos-nucleicos-dna-rna.md"')
    md.append("habilidades:")
    md.append('  - "EM13CNT101"')
    md.append('  - "EM13CNT202"')
    md.append('  - "EM13CNT207"')
    md.append('  - "EM13CNT304"')
    md.append("total_exercicios: 60")
    md.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    md.append('status_revisao: "pendente"')
    md.append("---")
    md.append("")
    md.append("# Exercícios: Glicídios e Ácidos Nucleicos")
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
            # Tag de telemetria HTML
            md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: glicidios-acidos-nucleicos -->")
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
    md.append("- BRUICE, Paula Yurkanis. *Química Orgânica*. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 2.")
    md.append("- NELSON, David L.; COX, Michael M. *Princípios de Bioquímica de Lehninger*. 7. ed. Porto Alegre: Artmed, 2019.")
    md.append("- PAIVA, João Roberto de. *Química: Ensino Médio*. São Paulo: Moderna, 2016. v. 3.")
    md.append("- VOLLHARDT, K. Peter C.; SCHORE, Neil E. *Química Orgânica: Estrutura e Função*. 6. ed. Porto Alegre: Bookman, 2013.")
    md.append("")

    return "\n".join(md)


def main():
    validar_questoes(questoes)
    conteudo_md = formatar_markdown(questoes)

    caminho_draft = "temp_draft.md"
    caminho_final = "content/medio/3-serie/quimica/cap-16-glicidios-acidos-nucleicos/ebooks/glicidios-acidos-nucleicos-exercicios.md"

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
        print(f"\n🎉 Capítulo 16 (3ª Série) homologado com sucesso em: {caminho_final}\n")
    else:
        print(f"\n❌ Falha na validação do Capítulo 16! Código de saída: {res.returncode}\n")
        sys.exit(res.returncode)


if __name__ == "__main__":
    main()
