# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 19: Polímeros Sintéticos e Sustentabilidade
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
        "habilidade": "EM13CNT104",
        "enunciado": "Os polímeros são macromoléculas formadas pelo encadeamento repetitivo de unidades menores. A molécula precursora de baixo peso molecular que reage para formar a cadeia polimérica denomina-se:",
        "alternativas": [
            "A) monômero.",
            "B) micela.",
            "C) enzima.",
            "D) zwitterion.",
            "E) clatrato."
        ],
        "gabarito": "A",
        "explicacao": "A molécula inicial de baixo peso molecular que se une a outras idênticas ou diferentes para formar a macromolécula é denominada monômero. A unidade química que se repete ao longo da cadeia polimérica é o mero."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "A reação de polimerização por adição caracteriza-se essencialmente pelo fato de que:",
        "alternativas": [
            "A) monômeros portadores de ligações duplas unem-se pela quebra das ligações pi sem eliminação de qualquer subproduto molecular.",
            "B) ocorre a liberação estequiométrica contínua de moléculas de água ou cloreto de hidrogênio.",
            "C) a cadeia polimérica decompõe-se espontaneamente em gás carbônico à temperatura ambiente.",
            "D) todos os átomos de carbono são convertidos em núcleos aromáticos benzênicos conjugados.",
            "E) necessita exclusivamente de catalisadores ácidos minerais para clivar ligações simples."
        ],
        "gabarito": "A",
        "explicacao": "Na polimerização por adição, monômeros contendo insaturações (ligações pi $\\text{C}=\\text{C}$) abrem suas ligações duplas e se ligam covalentemente em cadeia contínua, conservando rigorosamente $100\\%$ da massa de todos os átomos reagentes (sem perda de subprodutos)."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O polietileno (PE) é o plástico sintético mais produzido e consumido no planeta. O monômero vinílico utilizado em sua síntese industrial é o:",
        "alternativas": [
            "A) etileno (eteno, H2C=CH2).",
            "B) propileno (propeno).",
            "C) acetileno (etino).",
            "D) cloreto de vinila.",
            "E) estireno (vinilbenzeno)."
        ],
        "gabarito": "A",
        "explicacao": "O polietileno é sintetizado pela polimerização por adição do eteno (gás etileno, $\\text{H}_2\\text{C}=\\text{CH}_2$): $n\\,\\text{H}_2\\text{C}=\\text{CH}_2 \\to -[\\text{CH}_2-\\text{CH}_2]_n-$."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O policloreto de vinila (PVC) é amplamente empregado na construção civil em tubulações hidráulicas e conduítes. A fórmula estrutural do monômero que dá origem ao PVC é expressa por:",
        "alternativas": [
            "A) H2C=CH-Cl (cloroeteno ou cloreto de vinila).",
            "B) Cl-CH2-CH2-Cl (1,2-dicloroetano).",
            "C) F2C=CF2 (tetrafluoroeteno).",
            "D) H2C=CH-CH3 (propeno).",
            "E) C6H5-CH=CH2 (estireno)."
        ],
        "gabarito": "A",
        "explicacao": "O PVC é obtido pela polimerização por adição do cloroeteno (comumente denominado cloreto de vinila, $\\text{H}_2\\text{C}=\\text{CH}-\\text{Cl}$)."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O teflon (PTFE, politetrafluoretileno) é um material polimérico consagrado por sua extraordinária inércia química, resistência térmica e propriedades antiaderentes. Seu monômero precursor é o:",
        "alternativas": [
            "A) tetrafluoroeteno (F2C=CF2).",
            "B) clorofórmio gasoso anidro.",
            "C) difluorometano volátil.",
            "D) fluoreto de vinilideno líquido.",
            "E) fluoroeteno purificado."
        ],
        "gabarito": "A",
        "explicacao": "O teflon é o politetrafluoretileno, produzido pela polimerização do tetrafluoroeteno ($\text{F}_2\text{C}=\text{CF}_2$). As fortes ligações $\text{C}-\text{F}$ e a blindagem estérica completa dos elétrons do flúor em torno da cadeia carbônica garantem sua lendária inércia química."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O poliestireno (PS) é utilizado na fabricação de copos descartáveis transparentes rígidos e, quando expandido por injeção de gases, produz o isopor (EPS). Seu monômero de partida é o:",
        "alternativas": [
            "A) estireno (vinilbenzeno ou fenileteno).",
            "B) benzeno puro líquido desidratado.",
            "C) tolueno (metilbenzeno).",
            "D) fenol (hidroxibenzeno).",
            "E) anilina aromática primária."
        ],
        "gabarito": "A",
        "explicacao": "O poliestireno é obtido pela polimerização por adição do estireno (fenileteno ou vinilbenzeno, $\\text{C}_6\\text{H}_5-\\text{CH}=\\text{CH}_2$)."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O polipropileno (PP) é um termoplástico de grande resistência à fadiga por flexão empregado em tampas de garrafas articuladas e embalagens esterilizáveis. Seu mero é derivado do monômero:",
        "alternativas": [
            "A) propeno (propileno, H2C=CH-CH3).",
            "B) propano saturado gasoso.",
            "C) ciclopropano com alta tensão de anel.",
            "D) propadieno acumulado volátil.",
            "E) propino com ligação tripla sp."
        ],
        "gabarito": "A",
        "explicacao": "O polipropileno é sintetizado pela polimerização do propeno (propileno, $\\text{H}_2\\text{C}=\\text{CH}-\\text{CH}_3$)."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "A borracha natural extraída do látex da seringueira (Hevea brasiliensis) é um polímero de adição constituído pela repetição monomérica de:",
        "alternativas": [
            "A) isopreno (2-metilbuta-1,3-dieno) com configuração estritamente cis-1,4.",
            "B) buta-1,3-dieno não ramificado com geometria trans-1,4.",
            "C) cloropreno contendo um átomo de cloro polar.",
            "D) eteno e propano misturados em proporção equimolar.",
            "E) ciclo-hexeno desprovido de ligações duplas conjugadas."
        ],
        "gabarito": "A",
        "explicacao": "A borracha natural é o poli-isopreno com conformação geométrica *cis-1,4*, o que confere às suas cadeias enrolamentos irregulares que garantem elasticidade. A forma isomérica *trans-1,4* do poli-isopreno constitui a guta-percha, material rígido e não elástico."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O processo de vulcanização da borracha, patenteado por Charles Goodyear em 1844, confere grande elasticidade, estabilidade térmica e resistência mecânica ao látex cru através do aquecimento com:",
        "alternativas": [
            "A) enxofre elementar, que estabelece pontes covalentes cruzadas de dissulfeto e polissulfeto entre as cadeias adjacentes.",
            "B) água oxigenada concentrada que cliva as ligações duplas alifáticas.",
            "C) gás cloro purificado que branqueia as fibras orgânicas.",
            "D) carvão vegetal moído que remove todos os átomos de carbono.",
            "E) cloreto de sódio que precipita cristais iônicos duros."
        ],
        "gabarito": "A",
        "explicacao": "A vulcanização consiste no aquecimento da borracha com enxofre ($\text{S}_8$), que reage com as insaturações residuais formando pontes cruzadas covalentes de enxofre ($-\text{S}_x-$) que 'amarram' as macromoléculas vizinhas, impedindo o escorregamento irreversível e conferindo memória elástica."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "No âmbito da síntese macromolecular por etapas, as reações de policondensação envolvem monômeros polifuncionais que interagem quimicamente. O aspecto estequiométrico que distingue fundamentalmente esse processo dos encadeamentos vinílicos por adição consiste em:",
        "alternativas": [
            "A) os monômeros bifuncionais unem-se com a eliminação simultânea de pequenas moléculas estáveis, mais frequentemente água (H2O).",
            "B) a massa molar total dos produtos é sempre o dobro da massa de todos os reagentes somados.",
            "C) a reação necessita obrigatoriamente de luz solar direta e vácuo absoluto para ocorrer.",
            "D) o crescimento da cadeia é instantâneo no primeiro milissegundo de mistura.",
            "E) todas as ligações formadas pertencem à classe dos hidrocarbonetos apolares puros."
        ],
        "gabarito": "A",
        "explicacao": "A polimerização por condensação (ou em etapas) ocorre quando monômeros com grupos funcionais complementares reagem eliminando uma molécula simples (como $\\text{H}_2\\text{O}, \\text{HCl}$ ou $\\text{CH}_3\\text{OH}$), resultando em cadeias com grupos éster, amida ou uretano."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O poli(tereftalato de etileno), universalmente conhecido pela sigla PET, é um poliéster de condensação utilizado na fabricação de garrafas plásticas e fibras têxteis. Sua síntese parte da reação entre:",
        "alternativas": [
            "A) ácido tereftálico (ácido benzeno-1,4-dicarboxílico) e etilenoglicol (etano-1,2-diol).",
            "B) ácido acético anidro e etanol absoluto sob catálise básica forte.",
            "C) fenol e formaldeído sob aquecimento contínuo com ácido mineral.",
            "D) glicerol e três moléculas de ácido oleico insaturado.",
            "E) anilina e ácido clorídrico concentrado com eliminação de amônia."
        ],
        "gabarito": "A",
        "explicacao": "O PET é um poliéster obtido pela condensação de um diácido carboxílico aromático (ácido tereftálico) com um diálcool (etilenoglicol), com eliminação contínua de água a cada nova ligação éster formada."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O Nylon-6,6 é uma poliamida sintética de grande tenacidade mecânica utilizada em fios têxteis, carpetes e cordas para escalada. Os monômeros bifuncionais que originam o Nylon-6,6 são:",
        "alternativas": [
            "A) ácido adípico (ácido hexanodioico, 6 carbonos) e hexametilenodiamina (hexano-1,6-diamina, 6 carbonos).",
            "B) ácido fórmico de um carbono e ureia neutra desidratada.",
            "C) glicina de dois carbonos e alanina aromática purificada.",
            "D) caprolactama cíclica aquecida na presença de gás metano.",
            "E) ácido tereftálico aromático e amônia gasosa anidra."
        ],
        "gabarito": "A",
        "explicacao": "A designação '6,6' indica que os dois monômeros contêm exatamente 6 átomos de carbono cada: o diácido (ácido hexanodioico ou adípico) e a diamina (hexano-1,6-diamina ou hexametilenodiamina), que reagem formando ligações amídicas peptídicas sintéticas."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "A baquelite, considerada historicamente o primeiro polímero sintético comercial (desenvolvido por Leo Baekeland em 1907), é uma resina termofixa de grande isolamento elétrico produzida a partir de:",
        "alternativas": [
            "A) fenol e formaldeído (metanal) sob aquecimento na presença de catalisador ácido ou básico.",
            "B) eteno e oxigênio sob alta pressão hidrostática em autoclave.",
            "C) acetona e ácido sulfúrico concentrado em atmosfera de nitrogênio.",
            "D) glicerol puro e cera de abelha fundida sob vácuo.",
            "E) sacarose de cana e amônia gasosa dessecada com cal virgem."
        ],
        "gabarito": "A",
        "explicacao": "A baquelite é uma resina fenol-formaldeído tridimensional reticulada. A reação de condensação entre fenol e metanal cria pontes de metileno ($-\\text{CH}_2-$) orto e para no anel benzênico, fechando uma rede tridimensional insolúvel e infusível."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT301",
        "enunciado": "Do ponto de vista de suas propriedades térmicas e mecânicas, os polímeros dividem-se em termoplásticos e termofixos (terrorígidos). A característica definidora exclusiva dos termoplásticos reside no fato de:",
        "alternativas": [
            "A) amolecerem e fundirem reversivelmente sob aquecimento moderado, permitindo serem remodelados mecanicamente e reciclados por fusão repetidas vezes.",
            "B) decomporem-se sem nunca fundir devido a uma rede tridimensional contínua de ligações cruzadas.",
            "C) serem totalmente insolúveis em qualquer líquido existente no planeta.",
            "D) perderem todos os seus átomos de carbono quando resfriados abaixo de zero grau.",
            "E) apresentarem rigidez infinita que impede qualquer deformação elástica."
        ],
        "gabarito": "A",
        "explicacao": "Termoplásticos (como PE, PP, PVC, PS e PET) são constituídos por cadeias moleculares lineares ou ramificadas mantidas unidas apenas por forças intermoleculares secundárias; o aquecimento supera essas forças sem quebrar ligações covalentes, permitindo fusão reversível e reciclagem mecânica."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT301",
        "enunciado": "Diferentemente dos termoplásticos, os materiais poliméricos termofixos (como a baquelite, resinas epóxi e poliuretanos rígidos reticulados) não podem ser reciclados por simples fusão térmica porque:",
        "alternativas": [
            "A) possuem ligações cruzadas covalentes tridimensionais permanentes interligando todas as cadeias, sofrendo degradação térmica irreversível (pirólise) antes de fundir.",
            "B) apresentam massa molar muito baixa semelhante à dos gases nobres.",
            "C) são completamente solúveis em água pura desmineralizada a frio.",
            "D) evaporam instantaneamente sem deixar resíduos sólidos no aquecimento.",
            "E) não possuem elétrons em suas camadas de valência atômica."
        ],
        "gabarito": "A",
        "explicacao": "Polímeros termofixos possuem reticulação espacial tridimensional com ligações covalentes cruzadas. Como essas ligações não se desfazem pelo calor, o material não se funde; sob aquecimento excessivo, as ligações covalentes sofrem degradação térmica destrutiva (queima/carbonização)."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "enunciado": "A codificação internacional padronizada para a triagem e reciclagem mecânica de embalagens plásticas utiliza números de 1 a 7 gravados no interior de um triângulo de setas. O número 1 corresponde especificamente ao plástico denominado:",
        "alternativas": [
            "A) PET (Poli(tereftalato de etileno)).",
            "B) PEAD (Polietileno de Alta Densidade).",
            "C) PVC (Policloreto de Vinila).",
            "D) PEBD (Polietileno de Baixa Densidade).",
            "E) PP (Polipropileno)."
        ],
        "gabarito": "A",
        "explicacao": "O código de identificação de resinas estabelece: 1 = PET, 2 = PEAD, 3 = PVC, 4 = PEBD, 5 = PP, 6 = PS e 7 = Outros (policarbonato, ABS, blends, etc.)."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "enunciado": "O poli(ácido lático), conhecido pela sigla PLA, é um bioplástico biodegradável amplamente utilizado em embalagens compostáveis e em filamentos para impressão 3D. Sua produção industrial sustentável baseia-se na:",
        "alternativas": [
            "A) fermentação biológica de amido de milho ou cana-de-açúcar gerando ácido lático, seguida de polimerização por condensação e abertura de anel de lactídeo.",
            "B) extração direta de poços profundos de petróleo fóssil recalcitrante.",
            "C) cloração fotoquímica de gás metano emanado de pântanos inorgânicos.",
            "D) hidrogenação violenta de grafite condutor em presença de amônia.",
            "E) síntese de ureia a partir de cianeto de prata por método de Wöhler."
        ],
        "gabarito": "A",
        "explicacao": "O PLA é um poliéster alifático biodegradável sintetizado a partir do ácido lático obtido pela fermentação bacteriana de fontes renováveis ricas em sacarose ou amido (milho, mandioca, cana), degradando-se por hidrólise e compostagem em $\text{H}_2\text{O}$ e $\text{CO}_2$."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "enunciado": "A poluição marinha e terrestre por microplásticos (partículas poliméricas com dimensões inferiores a 5 milímetros) gera graves riscos ecológicos globais primariamente porque:",
        "alternativas": [
            "A) fragmentam-se fisicamente sem sofrer mineralização biológica rápida, sendo ingeridos pela fauna aquática e adsorvendo poluentes orgânicos persistentes tóxicos ao longo da cadeia trófica.",
            "B) dissolvem instantaneamente as rochas da crosta oceânica por ação corrosiva ácida.",
            "C) transformam toda a água doce em água salobra no leito dos rios continentais.",
            "D) liberam radiação ultravioleta de alta frequência nos oceanos polares.",
            "E) diminuem a força da gravidade no fundo das fossas abissais marinhas."
        ],
        "gabarito": "A",
        "explicacao": "Microplásticos persistem séculos no meio ambiente, atuando como esponjas hidrofóbicas que concentram poluentes orgânicos persistentes (POPs como pesticidas e dioxinas). Ingeridos por zooplâncton, peixes e aves marinhas, sofrem bioacumulação e biomagnificação trófica até o ser humano."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT301",
        "enunciado": "O policarbonato é um termoplástico transparente de alta tenacidade e excepcional resistência ao impacto utilizado em viseiras de capacetes, faróis de automóveis e escudos balísticos. A sua síntese tradicional baseia-se na condensação entre o fosgênio e o:",
        "alternativas": [
            "A) Bisfenol A (BPA, 4,4'-(propano-2,2-diil)difenol).",
            "B) ácido adípico alifático não aromático.",
            "C) etanol hidratado desprovido de anel benzênico.",
            "D) glicerol tri-hidroxilado de origem graxa.",
            "E) monóxido de carbono gasoso puro."
        ],
        "gabarito": "A",
        "explicacao": "O policarbonato aromático comercial é sintetizado pela policondensação do Bisfenol A ($\text{BPA}$) com o fosgênio ($\text{COCl}_2$), formando um polímero com ligações éster de carbonato ($-\text{O}-\text{CO}-\text{O}-$)."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "enunciado": "A reciclagem química de polímeros pós-consumo diferencia-se da reciclagem mecânica convencional pelo fato de:",
        "alternativas": [
            "A) despolimerizar a macromolécula por processos térmicos ou solvolíticos em seus monômeros originais ou produtos químicos de base, que podem ser repolimerizados com pureza virgem.",
            "B) triturar e lavar o plástico fundindo-o diretamente sem alterar a estrutura das cadeias.",
            "C) queimar os resíduos para geração pura de calor em usinas termoelétricas a carvão.",
            "D) enterrar os materiais em aterros sanitários anaeróbicos por tempo indeterminado.",
            "E) separar os plásticos por diferença de cor utilizando sensores ópticos de infravermelho."
        ],
        "gabarito": "A",
        "explicacao": "A reciclagem química quebra as ligações covalentes da cadeia (despolimerização via pirólise, hidrólise, metanólise ou glicólise), retornando os polímeros aos seus monômeros constituintes puros, superando as perdas de propriedades mecânicas da reciclagem mecânica."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # ==========================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "A síntese industrial do Polietileno de Baixa Densidade (PEBD) e do Polietileno de Alta Densidade (PEAD) produz materiais com propriedades mecânicas e temperaturas de fusão marcadamente distintas. A causa molecular dessa discrepância consiste no fato de:",
        "alternativas": [
            "A) o PEBD ser sintetizado sob pressões extremas por mecanismo radicalar gerando cadeias altamente ramificadas que impedem o empacotamento compacto, enquanto o PEAD é obtido por catálise de coordenação Ziegler-Natta gerando cadeias lineares de alta cristalinidade.",
            "B) o PEBD possuir átomos de flúor substituindo o hidrogênio na cadeia principal.",
            "C) o PEAD conter três anéis aromáticos condensados a cada dois átomos de carbono.",
            "D) o PEBD ser um termofixo insolúvel e o PEAD ser um polímero solúvel em água fria.",
            "E) ambas as macromoléculas apresentarem estruturas tridimensionais rigorosamente idênticas."
        ],
        "gabarito": "A",
        "explicacao": "No processo radicalar de alta pressão ($> 1.000\\text{ atm}$), reações de transferência intramolecular de cadeia geram inúmeras ramificações curtas e longas no PEBD, reduzindo a cristalinidade ($55-65\%$) e densidade ($0,91-0,93\\text{ g/cm}^3$). Já o PEAD, obtido por catalisadores de coordenação Ziegler-Natta ($\text{TiCl}_4 / \text{AlEt}_3$), é altamente linear, empacotando em cristais compactos ($80-90\%$ cristalinidade, densidade $0,95-0,97\\text{ g/cm}^3$)."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "Os copolímeros são macromoléculas sintetizadas a partir de dois ou mais monômeros quimicamente distintos. A borracha sintética SBR (Buna-S), amplamente utilizada na fabricação de pneus automotivos de alta resistência à abrasão, é um copolímero obtido a partir de:",
        "alternativas": [
            "A) estireno (vinilbenzeno) e buta-1,3-dieno em proporção aproximada de um para três.",
            "B) acetato de vinila e eteno polimerizados em meio ácido concentrado.",
            "C) cloreto de vinila e tetrafluoroeteno catalisados por pó de ferro metálico.",
            "D) ácido tereftálico e glicerol sob aquecimento em vácuo contínuo.",
            "E) acrilonitrila e acrilato de metila sem necessidade de solvente orgânico."
        ],
        "gabarito": "A",
        "explicacao": "A borracha SBR (*Styrene-Butadiene Rubber*) é um copolímero de adição formado por buta-1,3-dieno ($\approx 75\%$, responsável pela flexibilidade e elasticidade pelas ligações duplas remanescentes) e estireno ($\approx 25\%$, responsável pela resistência à tração e abrasão conferida pelos anéis benzênicos rígidos)."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "O polímero de engenharia ABS é um terpolímero sintético consagrado por sua altíssima resistência ao impacto e estabilidade dimensional, sendo utilizado em peças automotivas, capacetes e blocos de Lego. Sua estrutura é constituída pela copolimerização de três monômeros:",
        "alternativas": [
            "A) acrilonitrila (rigidez e resistência química), buta-1,3-dieno (tenacidade ao impacto) e estireno (brilho e facilidade de moldagem).",
            "B) ácido acético, benzeno aromático e sulfato de cobre anidro.",
            "C) anilina, bromobenzeno e sacarose purificada a vapor.",
            "D) amilose, baquelite reticulada e sulfeto de hidrogênio.",
            "E) adenina, bases nitrogenadas e sulfonato de cálcio insolúvel."
        ],
        "gabarito": "A",
        "explicacao": "O ABS é um polímero bifásico multifuncional formado por três monômeros: Acrilonitrila (confere estabilidade térmica e resistência química pelos grupos nitrila $-\text{C}\equiv\text{N}$), Butadieno (microgotículas elastoméricas que dissipam energia de impacto) e Estireno (confere brilho superficial, rigidez estrutural e excelente processabilidade termoplástica)."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "A taticidade em polímeros refere-se à orientação espacial estereoquímica dos grupos substituintes ligados aos centros assimétricos da cadeia carbônica principal. No polipropileno, as conformações atática, isotática e sindiotática caracterizam-se pelo fato de:",
        "alternativas": [
            "A) o polipropileno isotático apresentar todos os grupos metila (-CH3) voltados para o mesmo lado da cadeia, o sindiotático alternar os grupos regularmente em lados opostos e o atático distribuí-los de forma completamente aleatória.",
            "B) a forma isotática possuir anéis aromáticos e a atática possuir átomos de flúor.",
            "C) todas as formas possuírem as mesmas propriedades mecânicas e mesma temperatura de fusão.",
            "D) a forma atática ser o único polímero semicristalino de altíssima dureza.",
            "E) a taticidade aplicar-se exclusivamente ao polietileno que carece de substituintes laterais."
        ],
        "gabarito": "A",
        "explicacao": "A estereorregularidade afeta drasticamente as propriedades: o PP isotático (sintetizado com catalisadores Ziegler-Natta ou metalocenos) empacota em cristais helicoidais rígidos de alta fusão ($T_m \approx 165^\circ\text{C}$). O PP sindiotático também é cristalino ($T_m \approx 130^\circ\text{C}$). O PP atático, amorfo e sem ordem estereoquímica, é um material borrachoso de baixo valor comercial."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "O Kevlar é uma aramida (poliamida aromática) famosa por sua resistência mecânica excepcional à tração (cinco vezes superior à do aço em base de mesma massa), sendo empregada em coletes à prova de balas e blindagens aeroespaciais. Essa extraordinária resistência decorre de:",
        "alternativas": [
            "A) cadeias poliméricas lineares rígidas com anéis benzênicos orientados em para, unidas lateralmente por uma densa rede de ligações de hidrogênio intercatenárias perfeitas e empilhamento aromático pi-pi.",
            "B) pontes covalentes cruzadas de diamante puro sintetizadas a mil atmosferas de pressão.",
            "C) inclusão de lâminas metálicas de titânio fundidas no interior do mero orgânico.",
            "D) desintegração instantânea dos projéteis por campo magnético gerado pelas amidas.",
            "E) presença de grupos hidroxila que dissolvem as balas por catálise ácida imediata."
        ],
        "gabarito": "A",
        "explicacao": "O Kevlar (poli(p-fenilenotereftalamida)) é sintetizado a partir de cloreto de tereftaloíla e p-fenilenodiamina. A substituição estritamente *para* confere conformação de bastão rígido linear estendido. As cadeias empacotam-se paralelamente em folhas unidas por pontes de hidrogênio colineares entre os grupos $\text{C}=\text{O}$ e $\text{N}-\text{H}$ e interações de empilhamento $\pi-\pi$, conferindo módulo elástico colossal."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "A síntese industrial de poliuretanos (espumas de colchão, isolantes térmicos e elastômeros) fundamenta-se na reação de adição nucleofílica de condensação entre:",
        "alternativas": [
            "A) um di-isocianato orgânico (contendo grupos -N=C=O) e um poliol (com múltiplos grupos -OH), formando a ligação uretano (-NH-COO-) sem eliminação de subprodutos voláteis.",
            "B) ácido sulfúrico concentrado e etanol absoluto sob catálise ácida anidra.",
            "C) fenol e cloroacetato de sódio em meio alcalino com precipitação de sal de cozinha.",
            "D) eteno e gás hélio sob choque térmico na ausência de oxigênio.",
            "E) acetato de chumbo e glicose desidratada a quatrocentos graus Celsius."
        ],
        "gabarito": "A",
        "explicacao": "Os poliuretanos são obtidos pela reação de um di-isocianato (como o TDI ou MDI) com um diol ou poliol: o oxigênio da hidroxila ataca o carbono eletrofílico do grupo isocianato ($-\text{N}=\text{C}=\text{O}$), transferindo o próton para o nitrogênio e gerando a ligação carbamato/uretano ($-\text{NH}-\text{CO}-\text{O}-$) sem liberação de subproduto."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT301",
        "enunciado": "A expansão das espumas flexíveis de poliuretano utilizadas na fabricação de assentos e colchões baseia-se na adição controlada de água à mistura reagente de di-isocianato e poliol. A formação das células de gás que expandem a massa polimérica decorre da reação da água com o isocianato, que gera:",
        "alternativas": [
            "A) ácido carbâmico instável que se decompõe liberando dióxido de carbono gasoso (CO2) in situ como agente de expansão físico-químico.",
            "B) oxigênio molecular puro que inflama a mistura sob pressão atmosférica.",
            "C) metano explosivo que se condensa na forma de hidrocarbonetos líquidos.",
            "D) vapor de ácido clorídrico altamente tóxico e corrosivo.",
            "E) nitrogênio líquido que resfria a espuma congelando as células abertas."
        ],
        "gabarito": "A",
        "explicacao": "A água reage com grupos isocianato livres: $\\text{R-NCO} + \\text{H}_2\\text{O} \\to [\\text{R-NH-COOH}] \\to \\text{R-NH}_2 + \\text{CO}_{2(g)} \\uparrow$. O gás carbônico liberado atua como agente de expansão criando a estrutura celular porosa e leve da espuma, enquanto a amina primária formada reage com outro isocianato formando ligações ureia ($-\\text{NH-CO-NH}-$) que aumentam a rigidez mecânica."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "O poli(cloreto de vinila) rígido (PVC rígido) possui temperatura de transição vítrea em torno de 80 graus Celsius, sendo quebradiço em temperatura ambiente. Para produzir cortinas de chuveiro flexíveis, mangueiras e couro sintético, incorporam-se aditivos plastificantes que atuam por meio de:",
        "alternativas": [
            "A) interpor-se entre as cadeias poliméricas de PVC, enfraquecendo as forças dipolo-dipolo intercatenárias e aumentando o volume livre e a mobilidade conformacional das macromoléculas.",
            "B) oxidar quimicamente o cloro convertendo o PVC em polietileno purificado.",
            "C) quebrar as ligações simples de carbono-carbono reduzindo a massa molecular a zero.",
            "D) formar ligações iônicas insolúveis que reagem violentamente com a água.",
            "E) ligar-se covalentemente aos terminais de cadeia acelerando a combustão do plástico."
        ],
        "gabarito": "A",
        "explicacao": "Plastificantes (como ésteres de ftalato de cadeia longa ou adipatos) são solventes pouco voláteis que se intercalam entre as macromoléculas de PVC. As moléculas de plastificante neutralizam as atrações dipolo-dipolo intensas entre os dipolos $\text{C}-\text{Cl}$, abaixando a temperatura de transição vítrea ($T_g$) para valores abaixo de $0^\circ\text{C}$ e tornando o material maleável."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "enunciado": "A incineração de resíduos sólidos urbanos contendo frações expressivas de PVC em usinas de valorização energética exige rigoroso controle de lavagem de gases e temperatura para prevenir a emissão de dois poluentes extremamente perigosos:",
        "alternativas": [
            "A) gás clorídrico corrosivo (HCl) e dioxinas/furanos clorados altamente tóxicos e carcinogênicos.",
            "B) gás metano inflamável e ozônio estratosférico puro.",
            "C) vapor de água radioativo e gás hélio não inflamável.",
            "D) dióxido de enxofre em ausência total de qualquer átomo de cloro.",
            "E) pó de carvão inerte que bloqueia a absorção de luz solar no solo."
        ],
        "gabarito": "A",
        "explicacao": "A combustão do PVC libera cloreto de hidrogênio gasoso ($\text{HCl}$), que forma ácido clorídrico e causa chuva ácida e corrosão extrema de reatores. Além disso, a queima de compostos aromáticos na presença de cloro orgânico e cinzas metálicas em temperaturas inadequadas gera bifenilas policloradas, dibenzodioxinas (PCDD) e dibenzofuranos (PCDF), carcinógenos potentes."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "enunciado": "Os polihidroxialcanoatos (PHAs), como o poli-3-hidroxibutirato (PHB), representam uma classe inovadora de bioplásticos sintetizados naturalmente por microrganismos bacterianos. A função fisiológica celular do PHB nas bactérias e sua principal vantagem ambiental residem no fato de:",
        "alternativas": [
            "A) atuar como reserva intracelular de carbono e energia acumulada sob excesso de glicose e escassez de nutrientes, sendo 100% biodegradável em ambientes terrestres e marinhos por bactérias nativas.",
            "B) atuar como veneno metabólico letal secretado para exterminar outras espécies competidoras.",
            "C) ser um polímero sintético fóssil indestrutível por qualquer enzima biológica.",
            "D) queimar espontaneamente a trinta graus gerando calor térmico sem fumaça.",
            "E) dissolver-se exclusivamente em querosene de aviação fóssil anidro."
        ],
        "gabarito": "A",
        "explicacao": "Bactérias como *Cupriavidus necator* acumulam grânulos intracelulares de PHB como reserva de energia quando há abundância de carbono (açúcares) e escassez de nitrogênio ou fósforo. O PHB é um termoplástico com propriedades semelhantes ao polipropileno, mas totalmente biodegradável por despolimerases bacterianas em solo e água doce ou salgada."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "O Neopreno (policloropreno) foi o primeiro elastômero sintético de sucesso comercial e destaca-se por sua resistência química a solventes orgânicos, óleos combustíveis e ozônio atmosférico superior à da borracha natural. Seu monômero precursor é o:",
        "alternativas": [
            "A) cloropreno (2-clorobuta-1,3-dieno).",
            "B) cloroetano saturado volátil.",
            "C) diclorometano clorado puro.",
            "D) 1-cloropropano alifático linear.",
            "E) clorobenzeno aromático desprovido de duplas alifáticas."
        ],
        "gabarito": "A",
        "explicacao": "O neopreno é obtido pela polimerização em emulsão do 2-clorobuta-1,3-dieno (cloropreno). A presença do átomo de cloro eletronegativo adjacente à dupla ligação remanescente desativa a reatividade da ligação pi frente ao ataque eletrofílico de ozônio e oxigênio, conferindo resistência à oxidação."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "enunciado": "A pirólise de pneus inservíveis e plásticos descartáveis em atmosfera inerte anidra (ausência total de oxigênio) a temperaturas entre 450 e 600 graus Celsius constitui uma modalidade de reciclagem terciária (química). Os produtos estequiométricos típicos recuperados dessa tecnologia consistem em:",
        "alternativas": [
            "A) uma fração líquida rica em hidrocarbonetos aromáticos e alifáticos (óleo pirolítico combustível), uma fração gasosa combustível (gás de síntese) e uma fração sólida carbonosa (negro de fumo/charco).",
            "B) água destilada pura e sal de cozinha mineral comestível.",
            "C) oxigênio molecular enriquecido e dióxido de carbono concentrado.",
            "D) monômeros de sacarose e polímeros cristalinos de amido.",
            "E) ácido sulfúrico concentrado e pó de diamante inerte."
        ],
        "gabarito": "A",
        "explicacao": "A pirólise quebra termicamente as macromoléculas de polímeros sem combustão, recuperando três frações com alto valor energético e material: gás não condensável ($\text{CH}_4, \text{C}_2\text{H}_6, \text{H}_2$), óleo condensável leve e médio para refino ou combustíveis, e resíduo sólido de carbono (*char*) que pode ser reprocessado como negro de fumo ou carvão ativado."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "O poli(metacrilato de metila), amplamente conhecido pelas marcas comerciais Acrílico, Plexiglas e Lucite, destaca-se por sua transparência óptica excepcional (superior à do vidro convencional) e resistência a intempéries. A classificação funcional de seu monômero precursor é a de um:",
        "alternativas": [
            "A) éster alfa,beta-insaturado (metacrilato de metila, CH2=C(CH3)COOCH3).",
            "B) anidrido cíclico saturado de seis átomos de carbono.",
            "C) hidrocarboneto aromático polinuclear condensado.",
            "D) álcool secundário insaturado ramificado.",
            "E) haleto de arila substituído em orto e para."
        ],
        "gabarito": "A",
        "explicacao": "O metacrilato de metila ($\text{H}_2\text{C}=\text{C}(\text{CH}_3)-\text{COOCH}_3$) é o éster metílico do ácido metacrílico (ácido 2-metilpropenoico). Sua polimerização por adição via radicais livres gera o PMMA, um termoplástico amorfo perfeitamente límpido com índice de refração de $1,49$ e transmitância luminosa de $92\%$."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT301",
        "enunciado": "A temperatura de transição vítrea (Tg) é uma grandeza físico-química crítica de caracterização de materiais poliméricos. Em termos estruturais e mecânicos, a Tg representa a temperatura na qual:",
        "alternativas": [
            "A) os segmentos amorfos da cadeia polimérica adquirem mobilidade conformacional suficiente para transitar de um estado vítreo duro e quebradiço para um estado borrachoso flexível.",
            "B) todos os cristais do polímero sofrem fusão de primeira ordem tornando-se líquido límpido.",
            "C) ocorre a quebra homolítica de todas as ligações de carbono liberando gás metano.",
            "D) o material sofre vulcanização espontânea sem necessidade de enxofre.",
            "E) as moléculas perdem sua massa molar por evaporação em vácuo contínuo."
        ],
        "gabarito": "A",
        "explicacao": "A $T_g$ é uma transição pseudo-termodinâmica de segunda ordem associada à região amorfa do polímero. Abaixo de $T_g$, as cadeias estão congeladas em conformação estática (comportamento rígido e quebradiço como vidro); acima de $T_g$, a energia térmica viabiliza rotações em torno de ligações simples no esqueleto, conferindo elasticidade e maleabilidade."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "enunciado": "A reciclagem mecânica de misturas de diferentes plásticos pós-consumo (como garrafas de PET misturadas com tampas de polipropileno e sacolas de polietileno) apresenta graves limitações técnicas porque:",
        "alternativas": [
            "A) os polímeros de diferentes naturezas químicas são termodinamicamente imiscíveis em nível molecular, gerando ligas heterogêneas com fraca adesão interfacial e propriedades mecânicas extremamente degradadas.",
            "B) o ponto de fusão de todos os plásticos é rigorosamente idêntico a cem graus Celsius.",
            "C) a mistura sofre combustão espontânea instantânea no interior da extrusora mecânica.",
            "D) os átomos de cloro do PVC transformam todos os outros plásticos em água destilada.",
            "E) não é possível moer fragmentos de plásticos sólidos com lâminas de aço endurecido."
        ],
        "gabarito": "A",
        "explicacao": "Devido à baixíssima entropia de mistura de macromoléculas de alto peso molecular ($\Delta S_{\text{mix}} \approx 0$), o termo entálpico positivo ($\Delta H_{\text{mix}} > 0$) domina a energia livre de Gibbs ($\Delta G_{\text{mix}} > 0$), tornando misturas de polímeros diferentes imiscíveis. A fusão conjunta gera fases separadas com contornos frágeis, exigindo rigorosa triagem prévia ou compatibilizantes químicos dispendiosos."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "As resinas epóxi constituem uma das classes mais nobres de adesivos estruturais e compósitos para engenharia aeroespacial e pás eólicas. A cura (reticulação) da resina ocorre quando uma pré-resina contendo anéis oxirano (epóxidos) reage com um agente de cura (endurecedor) constituído por:",
        "alternativas": [
            "A) uma poliamina alifática ou aromática, cujos átomos de nitrogênio nucleofílicos atacam os anéis epóxidos promovendo sua abertura e formando uma rede tridimensional insolúvel.",
            "B) ácido nítrico concentrado que oxida os átomos de carbono a grafite condutor.",
            "C) pó de diamante metálico sob pressão de dez mil atmosferas sem aquecimento.",
            "D) água destilada fria que atua como catalisador inorgânico de hidrólise total.",
            "E) gás cloro livre que substitui todas as ligações covalentes da pré-resina."
        ],
        "gabarito": "A",
        "explicacao": "A cura da resina epóxi é uma reação de polimerização por abertura de anel: as aminas primárias e secundárias do endurecedor ($\text{R}-\text{NH}_2$) realizam ataques nucleofílicos bimoleculares no carbono menos impedido dos grupos epóxido terminais ($\text{CH}_2-\text{CH}-\text{O}$), abrindo o anel tenso e gerando ligações $\text{C}-\text{N}$ e grupos hidroxila secundários em uma malha termofixa tridimensional insolúvel de altíssima adesão mecânica."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "enunciado": "A hidrólise alcalina ou alcoólise do PET (Poli(tereftalato de etileno)) pós-consumo com etilenoglicol (glicólise) representa um exemplo virtuoso de reciclagem química e economia circular. Essa reação converte as garrafas usadas em:",
        "alternativas": [
            "A) bis(2-hidroxietil) tereftalato (BHET), monômero purificado que pode ser repolimerizado em resina virgem grau alimentício para novas garrafas.",
            "B) eteno gasoso volátil expirado diretamente no ar atmosférico urbano.",
            "C) celulose pura idêntica ao papel de imprensa de baixa qualidade.",
            "D) cloreto de cálcio inorgânico utilizado para abrandar águas duras.",
            "E) gordura vegetal hidrogenada empregada como base na fabricação de manteiga."
        ],
        "gabarito": "A",
        "explicacao": "A despolimerização do PET por glicólise opera por transesterificação: o etilenoglicol aquecido cliva as ligações éster da macromolécula, quebrando a cadeia de PET em seu monômero precursor, o bis(2-hidroxietil) tereftalato (BHET). O BHET é purificado por recristalização ou destilação a vácuo e repolimerizado em resina de PET transparente com pureza 'bottle-to-bottle'."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "O poliacrilonitrila (PAN) é um polímero de adição acrílico utilizado na confecção de tecidos térmicos (lãs sintéticas) e que atua como principal matéria-prima precursora para a fabricação industrial de:",
        "alternativas": [
            "A) fibras de carbono de altíssima resistência mecânica através de pirólise controlada e grafitização térmica.",
            "B) vidros transparentes utilizados em lâmpadas fluorescentes urbanas.",
            "C) combustíveis de aviação líquidos derivados de hidrocarbonetos naftênicos.",
            "D) fertilizantes nitrogenados de amônia pura para adubação agrícola de precisão.",
            "E) sabões artesanais produzidos por saponificação com soda cáustica concentrada."
        ],
        "gabarito": "A",
        "explicacao": "A fibra de poliacrilonitrila ($\text{PAN}$) é submetida a oxidação a $250^\circ\text{C}$ (ciclização intramolecular dos grupos nitrila em anéis de piridina fundidos) e subsequente carbonização em fornos de $1.000$ a $2.500^\circ\text{C}$ sob atmosfera inerte de nitrogênio. Os elementos heteroatômicos ($\text{H}, \text{N}, \text{O}$) são eliminados como gases, restando fitas orientadas de planos de grafite com mais de $90\%$ de carbono puro: a fibra de carbono."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "enunciado": "A compostagem industrial de bioplásticos certificados (como sacolas de PLA e amido termoplástico) exige parâmetros operacionais específicos estabelecidos em normas técnicas internacionais (como a norma ASTM D6400). Esses materiais são concebidos para sofrerem degradação biológica sob condições controladas de:",
        "alternativas": [
            "A) temperatura entre 50 e 60 graus Celsius, umidade adequada e presença de microbiota aeróbia ativa, mineralizando-se em dióxido de carbono, água e biomassa húmica em menos de 180 dias.",
            "B) congelamento contínuo abaixo de zero grau em ausência total de água líquida.",
            "C) irradiação com feixes intensos de raios gama hospitalares em meio dessecado.",
            "D) dissolução forçada em ácidos minerais concentrados como ácido nítrico fumegante.",
            "E) pirólise a mil graus Celsius no vácuo de laboratórios de física nuclear."
        ],
        "gabarito": "A",
        "explicacao": "Plásticos compostáveis (como o PLA) necessitam das condições termofílicas de usinas de compostagem industrial ($55-60^\circ\text{C}$ e alta umidade), onde a hidrólise abiótica inicial cliva o polímero em oligômeros curtos e ácido lático solúvel, os quais são prontamente metabolizados por bactérias e fungos em $\text{CO}_2$ e matéria orgânica húmica em cerca de 12 semanas. No mar ou em aterros frios, sua degradação é muito mais lenta."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "A descoberta dos catalisadores de coordenação à base de titânio e alumínio por Karl Ziegler e Giulio Natta na década de 1950 rendeu-lhes o Prêmio Nobel de Química em 1963. A revolução conceitual introduzida por esses catalisadores fundamentou-se em:",
        "alternativas": [
            "A) polimerizar alcenos sob pressões e temperaturas baixas e amenas com controle estereoespecífico rigoroso da taticidade das cadeias poliméricas.",
            "B) transformar qualquer hidrocarboneto gasoso em diamante cristalino puro.",
            "C) clivar a água em oxigênio molecular acelerando a queima de combustíveis fósseis.",
            "D) impedir a ligação de monômeros através de mecanismos de desativação por calor.",
            "E) eliminar a necessidade de átomos de carbono na síntese de macromoléculas orgânicas."
        ],
        "gabarito": "A",
        "explicacao": "Antes de Ziegler e Natta, a polimerização do etileno e propileno operava por mecanismos radicalares sob pressões brutais ($> 1.000\text{ atm}$), gerando materiais ramificados ou atáticos desordenados. Os catalisadores Ziegler-Natta ($\text{TiCl}_4 / \text{AlEt}_3$) operam a apenas $1-10\text{ atm}$ e temperatura ambiente via mecanismo de coordenação/inserção migratória no centro metálico, produzindo polímeros estritamente lineares (PEAD) ou estereoespecíficos isotáticos (i-PP) cristalinos."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING
    # ==========================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A equação clássica de Carothers ($\\bar{X}_n = \\frac{1}{1 - p}$) governa a cinética e o grau de polimerização médio em número ($\\bar{X}_n$) para uma policondensação linear estequiométrica ideal de monômeros bifuncionais A-A e B-B (como ácido adípico e hexametilenodiamina). Para produzir um lote de Nylon-6,6 que atinja um grau de polimerização médio de exatamente $\\bar{X}_n = 100$ resíduos monoméricos, a extensão ou fração mínima de conversão fracionária dos grupos funcionais reativos ($p$) deve atingir rigorosamente o valor de:",
        "alternativas": [
            "A) 0,990 (99,0% de conversão).",
            "B) 0,500 (50,0% de conversão).",
            "C) 0,900 (90,0% de conversão).",
            "D) 0,950 (95,0% de conversão).",
            "E) 0,999 (99,9% de conversão)."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise da Equação de Carothers: Para polimerizações por etapas partindo de quantidades estequiométricas perfeitamente balanceadas ($r = 1$), a relação entre o grau de polimerização médio em número e a fração de conversão de grupos funcionais é dada por $\\bar{X}_n = \\frac{1}{1 - p}$.\n- **Etapa 2:** Resolução matemática da conversão $p$: Substituindo $\\bar{X}_n = 100$: $100 = \\frac{1}{1 - p} \\implies 1 - p = \\frac{1}{100} = 0,01 \\implies p = 1 - 0,01 = 0,990$. Esse resultado formal demonstra a tremenda exigência de alta conversão nas policondensações: mesmo com $98\\%$ de conversão ($p=0,98$), o polímero atinge apenas $\\bar{X}_n = 50$, carecendo de resistência mecânica útil."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "Considere o mecanismo radicalar em três etapas da polimerização do etileno iniciada por peróxido de benzoíla. Na etapa de terminação de cadeia bimolecular, dois macrorradicais poliméricos crescentes $\\text{R}-\\text{CH}_2-\\dot{\\text{C}}\\text{H}_2$ podem reagir entre si por duas vias competitivas fundamentais. A via que dá origem a duas cadeias macromoleculares mortas, sendo uma saturada e a outra portadora de uma insaturação terminal do tipo alceno, denomina-se:",
        "alternativas": [
            "A) terminação por desproporcionamento, envolvendo a transferência de um átomo de hidrogênio beta de um macrorradical para o outro.",
            "B) terminação por acoplamento bimolecular gerando uma única cadeia de comprimento dobrado.",
            "C) transferência de cadeia ao solvente com regeneração do iniciador perolítico.",
            "D) ramificação intramolecular por transferência de hidrogênio via anel de seis membros (mecanismo backbiting).",
            "E) cisão beta de homólise com liberação contínua de radicais hidroxila livres."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo da terminação por desproporcionamento: Dois radicais poliméricos aproximam-se. Em vez de combinarem seus elétrons desemparelhados em uma nova ligação sigma (acoplamento), o centro radicalar de uma cadeia abstrai um átomo de hidrogênio do carbono $\\beta$ da cadeia vizinha.\n- **Etapa 2:** Estrutura dos produtos finais: A cadeia que recebe o átomo de hidrogênio estabiliza-se como uma molécula de polímero completamente saturada ($-\\text{CH}_2-\\text{CH}_3$). A cadeia doadora perde o hidrogênio e seus dois elétrons formam uma dupla ligação terminal ($-\\text{CH}=\\text{CH}_2$, macromonômero vinílico), extinguindo ambos os radicais simultaneamente."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "Na síntese de Polietileno de Baixa Densidade (PEBD), a formação de ramificações curtas de quatro átomos de carbono (ramificações butila) na cadeia principal ocorre predominantemente através de um mecanismo de transferência intramolecular de cadeia conhecido como 'backbiting'. Esse mecanismo é termodinâmica e conformacionalmente favorecido pelo fato de:",
        "alternativas": [
            "A) o macrorradical terminal dobrar-se sobre si mesmo em um estado de transição quase livre de tensão anelar através de um anel pseudo-cíclico de seis membros, transferindo o radical do carbono 1 para o carbono 5 da cadeia.",
            "B) ocorrer a fusão nuclear instantânea de dois átomos de hidrogênio na ponta da cadeia.",
            "C) os elétrons pi sofrerem atração gravitacional pelas paredes metálicas da autoclave.",
            "D) o solvente de reação conter traços de cobre metálico que catalisam rearranjos de Wagner-Meerwein.",
            "E) as ramificações aumentarem a densidade do polímero acima de dois gramas por centímetro cúbico."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conformação do anel de seis membros no estado de transição: A cadeia em crescimento flexiona-se sobre si mesma. O átomo radicalar da extremidade terminal ($\text{C}-1$) abstrai um átomo de hidrogênio do carbono $5$ ($\text{C}-5$) da mesma cadeia através de um estado de transição cíclico de seis membros, conformacionalmente análogo à conformação em cadeira estável do ciclo-hexano e isento de tensão de Baeyer ou Pitzer.\n- **Etapa 2:** Propagação a partir do carbono secundário interno: O radical livre passa do carbono primário terminal para o carbono secundário interno $\text{C}-5$. A subsequente adição de eteno ocorre a partir desse centro secundário, fazendo com que os carbonos $1, 2, 3$ e $4$ da cauda original se transformem em uma ramificação lateral pendente de quatro átomos de carbono (ramificação butila)."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "O ponto de gel (gel point) em uma reação de policondensação marca a transição física abrupta na qual o sistema reacional passa subitamente de um líquido viscoso solúvel para um gel viscoelástico insolúvel infusível. De acordo com a teoria estatística clássica de Carothers para a gelificação de misturas contendo monômeros polifuncionais com funcionalidade média média $f_{\\text{méd}} > 2$, a extensão crítica de conversão ($p_c$) na qual ocorre a gelificação é expressa algebricamente por:",
        "alternativas": [
            "A) $p_c = \\frac{2}{f_{\\text{méd}}}$",
            "B) $p_c = \\frac{f_{\\text{méd}}}{2}$",
            "C) $p_c = \\sqrt{f_{\\text{méd}} - 1}$",
            "D) $p_c = 1 - \\frac{1}{f_{\\text{méd}}}$",
            "E) $p_c = \\frac{1}{f_{\\text{méd}}^2}$"
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Dedução pelo critério de Carothers para peso molecular infinito: A gelificação ocorre quando o grau de polimerização médio em número tende ao infinito ($\\bar{X}_n \\to \\infty$). A relação de Carothers com funcionalidade média $f_{\\text{méd}}$ é dada por $\\bar{X}_n = \\frac{2}{2 - p \\cdot f_{\\text{méd}}}$.\n- **Etapa 2:** Resolução da conversão crítica $p_c$: Para que $\\bar{X}_n \\to \\infty$, o denominador deve anular-se: $2 - p_c \\cdot f_{\\text{méd}} = 0 \\implies p_c = \\frac{2}{f_{\\text{méd}}}$. Por exemplo, na síntese de uma resina com monômero trifuncional puro ($f_{\\text{méd}} = 3$, como na reação de glicerol com diácido em proporção estequiométrica), a gelificação ocorre precocemente em $p_c = 2/3 \\approx 66,7\\%$ de conversão."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "O poliacetileno, $-[\\text{CH}=\\text{CH}]_n-$, sintetizado por Hideki Shirakawa, Alan Heeger e Alan MacDiarmid (laureados com o Prêmio Nobel de Química em 2000), foi o primeiro polímero intrinsecamente condutor de eletricidade descoberto. A base quântica e eletrônica que viabiliza a condutividade elétrica metálica no poliacetileno dopado com iodo ou bromo fundamenta-se na:",
        "alternativas": [
            "A) presença de um sistema conjugado contínuo de orbitais pi deslocalizados ao longo de todo o esqueleto carbônico, que ao ser dopado com oxidantes perde elétrons gerando portadores móveis de carga desemparelhada (polarons e solitóns) que se movem livremente pela banda de valência desocupada.",
            "B) quebra das ligações atômicas de carbono liberando fios microscópicos de cobre metálico puro.",
            "C) presença de núcleos pesados de chumbo intercalados ionicamente na matriz.",
            "D) absorção maciça de calor latente provocada pela fusão contínua das amidas.",
            "E) formação de redes tridimensionais de diamante artificial condutor de alta pressão."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** A estrutura conjugada do poliacetileno: No poliacetileno puro, a alternância contínua de ligações simples e duplas ($\text{C}-\text{C}$ e $\text{C}=\text{C}$) possui hibridização $sp^2$ em todos os átomos de carbono, criando uma banda contínua de elétrons $\pi$ deslocalizados separada por um hiato energético (*band gap*) moderado.\n- **Etapa 2:** O papel da dopagem química redox: A exposição ao vapor de iodo ($\text{I}_2$) atua como dopagem oxidativa tipo p: o iodo remove elétrons da banda $\pi$, gerando cátions radicais deslocalizados (pólarons) e defeitos de fase conjugacional (solitons). Esses portadores de carga movem-se com altíssima mobilidade pela cadeia polimérica orientada, elevando a condutividade elétrica em mais de $10$ ordens de magnitude e atingindo níveis comparáveis aos dos metais convencionais."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "enunciado": "Na análise do ciclo de vida (ACV) e gestão sustentável de resíduos de embalagens, a biodegradação de garrafas de PET comum por microrganismos naturais é inviável em escalas temporais humanas ecológicas. Em 2016, cientistas japoneses isolaram a bactéria Ideonella sakaiensis 201-F6, capaz de utilizar o PET como única fonte de carbono e energia graças a um sistema enzimático em duas etapas constituído pelas enzimas:",
        "alternativas": [
            "A) PETase (que hidrolisa o PET insolúvel em mono(2-hidroxietil) tereftalato - MHET) e MHETase (que cliva o MHET solúvel nos monômeros finais não tóxicos ácido tereftálico e etilenoglicol).",
            "B) catalase e lipase pancreática de vertebrados marinhos.",
            "C) urease e celulase produzidas por fungos termófilos de solo arenoso.",
            "D) amilase salivar e quimotripsina sob aquecimento em autoclave industrial.",
            "E) DNA polimerase bacteriana e transcriptase reversa viral acopladas."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ação interfacial da PETase: A enzima extracelular PETase adere à superfície hidrofóbica e semicristalina do PET, hidrolisando as ligações éster estericamente impedidas e liberando fragmentos solúveis, principalmente o mono(2-hidroxietil) tereftalato ($\text{MHET}$).\n- **Etapa 2:** Clivagem citoplasmática pela MHETase: O $\text{MHET}$ é captado pela bactéria e processado no periplasma pela enzima MHETase, que quebra a ligação éster remanescente, produzindo ácido tereftálico ($\text{TPA}$) e etilenoglicol ($\text{EG}$), os quais entram nas vias metabólicas basais de fosforilação oxidativa e ciclo do ácido cítrico do organismo."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A copolimerização radicalar de dois monômeros vinílicos 1 e 2 é modelada pela equação clássica de composição de copolímeros de Mayo-Lewis: $\\frac{d[M_1]}{d[M_2]} = \\frac{[M_1]}{[M_2]} \\cdot \\frac{r_1 [M_1] + [M_2]}{[M_1] + r_2 [M_2]}$, onde $r_1$ e $r_2$ são as razões de reatividade monomérica. Em um sistema no qual $r_1 \\approx 0$ e $r_2 \\approx 0$ (como na copolimerização entre estireno e anidrido maleico), o tipo exclusivo de copolímero formado ao longo de toda a reação é um:",
        "alternativas": [
            "A) copolímero perfeitamente alternado, no qual a cadeia polimérica consiste em uma sequência regular alternada estrita -[M1-M2-M1-M2]-.",
            "B) copolímero em bloco com longos segmentos homogêneos puros de cada monômero.",
            "C) homopolímero isolado de M1 precipitado no fundo do vaso reacional.",
            "D) polímero hiper-ramificado dendrítico de altíssima densidade de carga negativa.",
            "E) copolímero aleatório caótico com distribuição de Poisson não previsível."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Significado físico das razões de reatividade: $r_1 = k_{11} / k_{12}$ é a razão entre a taxa com que o radical $\\sim M_1^\\bullet$ adiciona seu próprio monômero $M_1$ e a taxa com que adiciona o comonômero $M_2$. Da mesma forma, $r_2 = k_{22} / k_{21}$.\n- **Etapa 2:** O limite da copolimerização alternada: Quando $r_1 \\approx 0$ e $r_2 \\approx 0$, significa que $k_{11} \\ll k_{12}$ e $k_{22} \\ll k_{21}$. Portanto, o radical $\\sim M_1^\\bullet$ recusa-se a adicionar outro monômero $M_1$ e adiciona quase que exclusivamente $M_2$; por sua vez, o radical $\\sim M_2^\\bullet$ adiciona estritamente $M_1$, forçando a formação de um copolímero rigorosamente alternado $-[M_1-M_2-M_1-M_2]-_n$."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT301",
        "enunciado": "Polímeros com memória de forma (SMPs) são materiais inteligentes capazes de reter uma forma temporária deformada e recuperar espontaneamente sua forma permanente original quando submetidos a um estímulo térmico externo. O arranjo estrutural molecular responsável por esse comportamento viscoelástico inteligente consiste em:",
        "alternativas": [
            "A) uma rede polimérica bifásica composta por segmentos duros permanentes covalentemente reticulados (pontos de ancoragem que memorizam a forma original) combinados com segmentos moles móveis com transição térmica reversível definida (temperatura de transição vítrea ou fusão de controle que atuam como chave molecular).",
            "B) inclusão de circuitos elétricos microscópicos de silício puro fundidos no plástico.",
            "C) absorção contínua de fótons cósmicos por núcleos instáveis de carbono quatorze.",
            "D) decomposição destrutiva de todas as ligações peptídicas durante o aquecimento.",
            "E) transformações de fase puramente inorgânicas idênticas às de ligas metálicas de nitinol."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Arquitetura bifásica do SMP: O material possui nós de rede permanentes (reticulações químicas covalentes ou domínios cristalinos de alta fusão) que definem a forma permanente de equilíbrio e armazenam a energia elástica deformada.\n- **Etapa 2:** Ação do estímulo térmico: Ao aquecer o material acima da temperatura de transição ($T_{\\text{trans}} = T_g$ ou $T_m$ dos segmentos de controle), os segmentos flexíveis adquirem mobilidade e a amostra pode ser mecanicamente deformada em forma temporária; o resfriamento abaixo de $T_{\\text{trans}}$ 'congela' as cadeias na forma temporária por perda de mobilidade. Ao reaquecer acima de $T_{\\text{trans}}$ sem tensão externa, o ganho de entropia elástica impulsiona as cadeias de volta à conformação de máxima entropia fixada pelos nós permanentes, recuperando a forma original."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "enunciado": "A substituição de plastificantes tradicionais à base de ésteres de ortoftalato (como DEHP e DBP) em brinquedos infantis, dispositivos médicos e embalagens de alimentos foi imposta por legislações internacionais rigorosas (como a diretiva REACH da União Europeia e a ANVISA no Brasil). A fundamentação toxicológica primordial que motivou essa proibição legal fundamenta-se no fato de os ftalatos:",
        "alternativas": [
            "A) atuarem como desreguladores endócrinos (disruptores hormonais) com atividade antiandrogênica comprovada, além de sofrerem lixiviação e migração contínua para os alimentos e fluidos corporais por não estarem covalentemente ligados à matriz polimérica.",
            "B) reagirem violentamente com o oxigênio atmosférico liberando gás mostarda tóxico.",
            "C) dissolverem o trato esofágico por catálise ácida mineral concentrada imediata.",
            "D) emitirem radiação gama de alta energia que degrada o DNA dos tecidos humanos.",
            "E) transformarem os alimentos em soluções supersaturadas de cianeto de potássio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ausência de ligação covalente com a matriz polimérica: Os plastificantes convencionais encontram-se apenas dispersos e solvatados fisicamente entre as cadeias de PVC por forças intermoleculares fracas. Consequentemente, sofrem contínua difusão superficial, lixiviando e migrando facilmente para alimentos gordurosos, brinquedos mastigados por bebês ou sangue em bolsas hospitalares de PVC.\n- **Etapa 2:** Toxicidade por desregulação endócrina: Uma vez absorvidos pelo organismo humano, os metabólitos dos ftalatos atuam mimetizando ou antagonizando hormônios esteroides nos receptores nucleares, induzindo síndrome disgenética testicular, puberdade precoce, redução na contagem de espermatozoides e hepatotoxicidade crônica."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A polimerização viva por transferência de cadeia por adição-fragmentação reversível (RAFT) é um dos métodos mais poderosos da química macromolecular de precisão para sintetizar polímeros com massas molares estritamente controladas e dispersidade molecular ultrabaixa (PDI próximo de 1,0). O agente regulador RAFT característico indispensável para o sucesso desse controle mecanístico consiste em um:",
        "alternativas": [
            "A) composto tiocarboniltio (como ditioésteres, tritiocarbonatos ou xantatos), que estabelece um equilíbrio dinâmico rápido de transferência de cadeia reversível entre radicais dormentes e radicais ativos crescentes.",
            "B) catalisador inorgânico de chumbo metálico moído a frio em suspensão ácida.",
            "C) ácido mineral fumegante que desidrata os monômeros em hidrocarbonetos aromáticos.",
            "D) sal inerte de cálcio que atua puramente como barreira estérica de separação de fases.",
            "E) radical livre persistente que consome irreversivelmente todos os reagentes da mistura."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O grupo funcional chave do agente RAFT: O composto tiocarboniltio ($\text{S}=\text{C}(\text{Z})-\text{S}-\text{R}$) possui uma ligação dupla reativa carbono-enxofre ($\text{C}=\text{S}$) e um grupo de saída eficiente ($\text{R}$).\n- **Etapa 2:** O equilíbrio dinâmico de troca degenerativa: Um macrorradical ativo em crescimento adiciona-se ao enxofre da tiocarbonila, gerando um radical intermediário estabilizado que fragmenta expelindo o radical $\text{R}^\bullet$, que inicia uma nova cadeia. A transferência contínua e rápida do grupo tiocarboniltio entre todas as cadeias em crescimento faz com que todas cresçam à mesma taxa média e minimiza reações de terminação irreversível por acoplamento ou desproporcionamento."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT301",
        "enunciado": "O conceito de polímero autopolimerizável ou autocicatrizante (self-healing polymers) mimetiza a regeneração biológica de tecidos vivos após danos mecânicos ou fissuras microestruturais. Em sistemas intrínsecos baseados em química covalente dinâmica, o mecanismo reversível mais consolidado para reparar trincas poliméricas através de aquecimento térmico brando envolve:",
        "alternativas": [
            "A) cicloadições reversíveis de Diels-Alder e retro-Diels-Alder [4+2] entre grupos furano (dieno) e maleimida (dienófilo), que se dissociam sob aquecimento localizado e se reconectam espontaneamente durante o resfriamento.",
            "B) combustão oxidativa que gera carvão ativado consolidando a trinca estrutural.",
            "C) ligações iônicas forçadas pela adição de sais de mercúrio concentrados a quente.",
            "D) explosão microscópica de bolhas de gás que fundem o polímero por choque mecânico.",
            "E) evaporação seletiva de resíduos aromáticos voláteis que fecham o espaço da fenda."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Clivagem térmica reversível na trinca: A rede polimérica contém nós reticulados covalentemente formados pelo aduto $[4+2]$ de Diels-Alder entre anéis de furano e maleimida. Quando o material sofre uma trinca ou corte mecânico, o aquecimento térmico controlado ($100-120^\circ\text{C}$) induz a reação reversa de Retro-Diels-Alder, quebrando temporariamente as pontes cruzadas e gerando mobilidade macromolecular local na interface da fratura.\n- **Etapa 2:** Cicatrização espontânea no resfriamento: As cadeias poliméricas interdifundem-se através da fissura física reestabelecendo contato molecular. Ao resfriar o polímero abaixo de $80^\circ\text{C}$, a reação direta de Diels-Alder é termodinamicamente restabelecida ($\Delta G^\circ < 0$), reformando as ligações covalentes cruzadas e restaurando até $100\%$ da resistência mecânica original."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "enunciado": "A biodegradação ambiental de polímeros alifáticos oxo-biodegradáveis (plásticos convencionais aditivados com sais de metais de transição como estearatos de ferro, cobalto ou manganês) tem sido alvo de severas restrições técnicas e proibições regulatórias globais porque:",
        "alternativas": [
            "A) sofrem apenas oxidação abiótica acelerada (fragmentação mecânica) pela luz e oxigênio gerando fragmentos microscópicos de plástico (microplásticos persistentes e recalcitrantes) que não sofrem verdadeira mineralização biológica em tempo ecológico.",
            "B) emitem grandes volumes de vapor de água que provocam inundações artificiais no solo.",
            "C) absorvem oxigênio atmosférico a ponto de asfixiar as cidades urbanas circundantes.",
            "D) convertem-se espontaneamente em ouro metálico que polui os sedimentos marinhos.",
            "E) impedem a reciclagem do aço automotivo por fusão eletroquímica espontânea."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Fragmentação catalisada por pró-oxidantes: Os aditivos pró-oxidantes metálicos catalisam a clivagem oxidativa por radicais livres do polietileno ou polipropileno na presença de radiação solar e calor, reduzindo a massa molecular e tornando o plástico quebradiço.\n- **Etapa 2:** A ilusão da biodegradação e proliferação de microplásticos: A fragmentação física transforma o objeto macroscópico visível em bilhões de partículas micrométricas microscópicas invisíveis a olho nu. Contudo, como a cadeia carbônica subjacente permanece hidrofóbica e não funcionalizada com grupos que enzimas bacterianas nativas reconheçam, esses fragmentos persistem como microplásticos poluentes tóxicos em solos e cursos d'água."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A polimerização por abertura de anel (ROP) de ésteres cíclicos (lactonas e lactídeos) mediada por catalisadores de alcóxido de estanho (como o 2-etil-hexanoato de estanho(II), octoato de estanho) opera como o processo industrial padrão para a síntese de PLA de alto peso molecular. O mecanismo químico de propagação predominante nessa catálise é o mecanismo de:",
        "alternativas": [
            "A) coordenação-inserção, no qual o oxigênio da carbonila do lactídeo coordena-se ao átomo de estanho, sofrendo subsequente ataque nucleofílico pelo grupo alcóxido do catalisador com clivagem da ligação acila-oxigênio do anel.",
            "B) substituição eletrofílica aromática em anéis benzênicos ativados por hidroxila.",
            "C) eliminação bimolecular E2 forçada por bases estericamente impedidas a frio.",
            "D) condensação com eliminação de gás sulfídrico tóxico em meio aquoso.",
            "E) fissão homolítica de núcleos atômicos de carbono por catálise ácida pura."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Coordenação interfacial ao centro metálico: O oxigênio da carbonila da molécula cíclica de lactídeo coordena-se ao orbital desocupado do cátion de estanho ($\text{Sn}^{2+}$), aumentando a eletrofilicidade do carbono carbonílico.\n- **Etapa 2:** Inserção migratória e propagação viva: O ligante alcóxido ($\text{Sn}-\text{OR}$) realiza um ataque nucleofílico sobre a carbonila coordenada, clivando a ligação acil-oxigênio do anel e gerando uma nova espécie de alcóxido de estanho na ponta da cadeia polimérica aberta. Esse ciclo de coordenação e inserção repete-se dezenas de milhares de vezes sem terminação espontânea, gerando poli(ácido lático) com massas molares superiores a $100.000\text{ g/mol}$ e estrita estereoespecificidade."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT301",
        "enunciado": "Aerogéis poliméricos superisolantes à base de resorcinol-formaldeído ou poli-imidas destacam-se por apresentar condutividade térmica extraordinariamente baixa (frequentemente inferior à do próprio ar parado, $\lambda < 0,020\ \text{W/(m}\cdot\text{K)}$). O fenômeno biofísico-químico que anula o transporte convectivo e minimiza a condução de calor no gás confinado nos poros desse material é denominado:",
        "alternativas": [
            "A) Efeito Knudsen, que ocorre quando o diâmetro médio dos nanoporos do aerogel (menor que 100 nm) é inferior ao livre caminho médio das moléculas de gás aprisionadas, impedindo colisões gás-gás e suprimindo a condução térmica gasosa.",
            "B) Efeito fotoelétrico induzido pela presença de átomos pesados de ferro coordenado.",
            "C) Efeito Joule-Thomson decorrente da expansão supersônica de nitrogênio gasoso.",
            "D) Efeito Tyndall resultante da dispersão de feixes colimados de luz laser visível.",
            "E) Efeito Doppler provocado pelo movimento browniano contínuo dos núcleos atômicos."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O livre caminho médio molecular: No ar atmosférico à temperatura ambiente e pressão de $1\text{ atm}$, a distância média percorrida por uma molécula gasosa ($\text{N}_2$ ou $\text{O}_2$) entre duas colisões sucessivas com outras moléculas de gás (o livre caminho médio, $\Lambda$) é de aproximadamente $70\text{ nm}$.\n- **Etapa 2:** O confinamento nos nanoporos (Efeito Knudsen): Em aerogéis poliméricos nanoporosos com diâmetros médios de poro inferiores a $50\text{ nm}$, as moléculas de gás colidem predominantemente contra as paredes sólidas do aerogel e praticamente nunca colidem umas com as outras ($Kn = \Lambda / D_{\text{poro}} > 1$). Esse confinamento nanométrico suprime a transferência de energia cinética translacional entre moléculas de gás, fazendo com que a condutividade térmica gasosa despenque a valores próximos de zero."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "enunciado": "Na síntese de polímeros sustentáveis de acordo com os princípios da Química Verde, a rota catalítica que utiliza dióxido de carbono residual capturado (CCU) e epóxidos alifáticos (como óxido de etileno ou óxido de propileno) para sintetizar policarbonatos alifáticos (como poli(carbonato de propileno) - PPC) opera com elevado fator de economia atômica porque:",
        "alternativas": [
            "A) incorpora o gás de efeito estufa CO2 diretamente na espinha dorsal da macromolécula através de uma copolimerização por abertura de anel com 100% de economia atômica, eliminando o uso de reagentes tóxicos como o fosgênio.",
            "B) utiliza carvão mineral ativado que queima espontaneamente durante o processo reacional.",
            "C) quebra todos os átomos de carbono do dióxido de carbono liberando gás hélio inerte.",
            "D) converte o gás carbônico em sacarose cristalina solúvel em água mineral a frio.",
            "E) precipita todo o polímero na forma de sais de chumbo insolúveis em solventes aquosos."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Copolimerização de acoplamento com $\text{CO}_2$: Catalisadores heterogêneos de glutarato de zinco ou complexos homogêneos de cobalto/salen promovem a copolimerização alternada estrita entre o dióxido de carbono e o epóxido cíclico: $n\,\text{CO}_2 + n\,\text{C}_3\text{H}_6\text{O} \to -[\text{O}-\text{CH}(\text{CH}_3)-\text{CH}_2-\text{O}-\text{CO}]_n-$.\n- **Etapa 2:** Economia atômica e sustentabilidade: A reação possui $100\%$ de economia atômica teórica, já que todos os átomos dos reagentes são integralmente incorporados ao polímero final sem geração de nenhum subproduto estequiométrico ou efluente residual. Além de fixar até $40\%$ em massa de $\text{CO}_2$ residual no plástico, substitui com vantagem toxicológica radical o uso histórico de fosgênio e bisfenol A."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "O Polietileno de Ultra Alto Peso Molecular (UHMWPE) possui cadeias poliméricas lineares gigantescas com massa molar média compreendida entre 3 e 6 milhões de gramas por mol. Essa massa molecular extrema impede o processamento do UHMWPE por moldagem por injeção convencional e confere resistência à abrasão extraordinária (superior à do aço) porque:",
        "alternativas": [
            "A) a densidade colossal de entrelaçamentos mecânicos físicos entre as macromoléculas ultra-longas confere viscosidade de fusão quase infinita (melt flow index nulo), impedindo o fluxo viscoso e dissipando energia mecânica por deformação molecular concertada.",
            "B) o polímero possui reticulações covalentes tridimensionais permanentes de silício.",
            "C) o UHMWPE é composto por anéis aromáticos fundidos altamente condutores de eletricidade.",
            "D) ocorrem reações espontâneas de fusão de núcleos de hidrogênio nas extremidades de cadeia.",
            "E) o material decompõe-se instantaneamente em gás eteno quando aquecido a cem graus."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O fenômeno do entrelaçamento macromolecular (*entanglement*): Cadeias lineares com centenas de milhares de unidades repetitivas $-\text{CH}_2-\text{CH}_2-$ encontram-se intensamente enoveladas e emaranhadas no estado sólido e fundido. A densidade de entrelaçamento é tão massiva que as macromoléculas não conseguem escorregar umas sobre as outras por reptação livre.\n- **Etapa 2:** Consequência reológica e mecânica: No ponto de fusão cristalino ($T_m \approx 135-140^\circ\text{C}$), o material funde seus cristais mas transforma-se em um gel viscoelástico de viscosidade colossal que não escoa por gravidade nem pode ser injetado. Em contrapartida, sob solicitação mecânica ou impacto abrasivo severo (como em próteses de quadril, coletes balísticos Dyneema ou revestimentos de caçambas de minério), a imensa rede de entrelaçamentos dissipa a energia por deformação de milhares de ligações $\text{C}-\text{C}$ sem fratura frágil."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "enunciado": "A vulcanização sustentável e a desvulcanização da borracha de pneus inservíveis constituem um dos maiores desafios tecnológicos da reciclagem automotiva global. O processo de desvulcanização termomecânica assistida por agentes químicos desvulcanizantes opera através de:",
        "alternativas": [
            "A) clivagem seletiva das pontes cruzadas covalentes de enxofre (ligações S-S e C-S) preservando intactas as ligações carbono-carbono do esqueleto polimérico principal, viabilizando a revulcanização da borracha com propriedades mecânicas similares às do polímero virgem.",
            "B) queima completa das cadeias gerando cinzas inorgânicas de sílica purificada a vácuo.",
            "C) dissolução de todas as moléculas de borracha em ácido clorídrico concentrado a frio.",
            "D) conversão instantânea de toda a borracha sólida em sacarose cristalina alimentar.",
            "E) aplicação de radiação magnética que remove todos os átomos de carbono da carcaça do pneu."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** A termodinâmica e energia de ligação química: As ligações cruzadas polissulfeto ($\text{S}-\text{S}$) e monossulfeto ($\text{C}-\text{S}$) possuem energias de dissociação de ligação significativamente inferiores ($\text{S}-\text{S} \approx 260\text{ kJ/mol}$, $\text{C}-\text{S} \approx 285\text{ kJ/mol}$) à das ligações carbono-carbono do esqueleto macromolecular ($\text{C}-\text{C} \approx 350-370\text{ kJ/mol}$).\n- **Etapa 2:** Clivagem mecânico-química seletiva: Sob cisalhamento mecânico controlado em extrusoras acopladas a compostos tiólicos (como dissulfetos de diarila ou difenildissulfeto) que capturam os radicais sulfurados formados, consegue-se quebrar seletivamente as pontes de enxofre sem degradar a cadeia carbônica principal. A borracha desvulcanizada recupera sua plasticidade e pode ser reincorporada à fabricação de novos pneus."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "Dendrímeros são macromoléculas sintéticas hiper-ramificadas tridimensionais globulares e monodispersas (PDI rigorosamente igual a 1,0), sintetizadas por rotas de crescimento convergente ou divergente geração por geração. A propriedade estrutural de confinamento nanométrico que torna os dendrímeros carreadores revolucionários de fármacos e agentes de contraste para ressonância magnética compreende:",
        "alternativas": [
            "A) a presença de cavidades internas hidrofóbicas bem definidas capazes de aprisionar moléculas hospedeiras de fármacos e uma superfície externa multivalente altamente funcionalizada com dezenas de grupos polares solúveis ou ligantes específicos de biorreconhecimento celular.",
            "B) a emissão contínua de raios X por núcleos instáveis de carbono aromático.",
            "C) a formação de cristais de quartzo metálico insolúveis em água fisiológica.",
            "D) a combustão espontânea a trinta e sete graus que esteriliza os tecidos tumorais.",
            "E) a quebra imediata de todas as ligações covalentes em presença de glicose."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Arquitetura monodispersa geração a geração: Os dendrímeros (como o PAMAM, poliamidoamina) crescem simetricamente a partir de um núcleo central por acoplamentos quantitativos sucessivos. A cada nova geração ($G_1, G_2, G_3, \dots$), o número de grupos funcionais periféricos dobra, adotando conformação esférica densa com densidade atômica calibrada.\n- **Etapa 2:** Efeito cavidade-hospedeiro e multivalência: A arquitetura globular fechada gera cavidades microambientais internas protegidas do solvente aquoso onde fármacos hidrofóbicos (como cisplatina ou metotrexato) são complexados fisicamente por inclusão. Simultaneamente, a vasta periferia pode ser conjugada com ácido fólico para direcionamento a receptores de células tumorais e quelatos de gadolínio ($\text{Gd}^{3+}$) para contraste magnético de alta resolução."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT301",
        "enunciado": "Hidrogéis poliméricos superabsorventes (como o poli(acrilato de sódio) reticulado utilizado no interior de fraldas descartáveis) são capazes de absorver e reter massas de água destilada que excedem em mais de 300 a 500 vezes o seu próprio peso seco. O motor físico-químico fundamental responsável por esse formidável poder de intumescimento osmótico compreende:",
        "alternativas": [
            "A) a ionização maciça dos grupos carboxilato (-COO-) na presença de água, gerando forte repulsão eletrostática intramolecular que expande a rede polimérica tridimensional associada a uma tremenda pressão osmótica interna criada pelos contra-íons Na+ confinados no interior do gel.",
            "B) a combustão endotérmica contínua de radicais livres de acrilato a temperatura ambiente.",
            "C) a formação de ligações metálicas cruzadas com cátions divalentes de chumbo e mercúrio.",
            "D) a transformação da água absorvida em placas cristalinas sólidas de gelo inorgânico.",
            "E) a condensação forçada de gás hidrogênio em reservatórios fechados de alta pressão."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Repulsão eletrostática na rede polieletrólita: O poli(acrilato de sódio) possui densa sucessão de grupos $-\text{COO}^-\text{Na}^+$. Em contato com a água, os grupos carboxilato dissociam-se: as cargas negativas vizinhas ($-\text{COO}^-$) repelem-se fortemente por repulsão coulombiana, esticando as cadeias poliméricas e 'abrindo' a malha tridimensional reticulada.\n- **Etapa 2:** Pressão osmótica imposta pelo equilíbrio de Donnan: Os cátions $\text{Na}^+$ dissociados não podem abandonar livremente o interior do hidrogel para a solução externa por restrição de eletroneutralidade local com a rede fixa de polímero. Essa alta concentração interna de contra-íons gera um gigantesco gradiente osmótico que 'suga' água externa para o interior do gel até o equilíbrio elástico das ligações cruzadas."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "enunciado": "Na transição global para uma economia de baixo carbono e matérias-primas biobaseadas, o polietileno verde (I'm green™) produzido em escala megaindustrial no Brasil pela Braskem destaca-se como um polímero renovável de pegada de carbono negativa. A rota tecnológica e química completa utilizada para produzir o PE verde a partir da cana-de-açúcar consiste em:",
        "alternativas": [
            "A) fermentação biológica do caldo de cana gerando bioetanol, seguida de desidratação catalítica heterogênea do etanol a gás eteno sobre catalisadores de alumina a quente e subsequente polimerização por processos petroquímicos convencionais, capturando cerca de 3 toneladas de CO2 fóssil equivalente por tonelada de polietileno produzido.",
            "B) queima controlada da sacarose em fornos de carvão com condensação de vapores de benzeno.",
            "C) clivagem oxidativa direta da celulose por cloro gasoso sob radiação ultravioleta.",
            "D) hidrogenação violenta de cinzas de bagaço de cana na presença de ácido nítrico concentrado.",
            "E) fusão de ácido lático e amido em reatores de alta pressão sem qualquer etapa fermentativa."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Rota do bioetanol ao bioeteno: A sacarose da cana-de-açúcar é fermentada por leveduras a etanol ($\text{C}_2\text{H}_5\text{OH}$). Em seguida, o bioetanol passa por um reator catalítico com alumina ou zeólitas a cerca de $350-400^\circ\text{C}$, sofrendo desidratação intramolecular quantitativa: $\text{CH}_3\text{CH}_2\text{OH} \to \text{H}_2\text{C}=\text{CH}_2 + \text{H}_2\text{O}$, gerando eteno idêntico ao de origem fóssil em pureza e reatividade química.\n- **Etapa 2:** Polimerização e sequestro de carbono: O bioeteno é polimerizado pelas rotas petroquímicas padrão (gerando PEBD, PEAD e PELBD). Como a cana-de-açúcar fixa dióxido de carbono da atmosfera pela fotossíntese ao longo do seu crescimento, o balanço de ciclo de vida completo (*cradle-to-gate*) resulta na fixação líquida de aproximadamente $3,09\text{ kg de }\text{CO}_2$ da atmosfera por cada quilograma de polietileno verde sintetizado, sendo $100\%$ reciclável nas cadeias industriais de reciclagem mecânica já existentes."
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
    md.append('unidade_temática: "Química dos Materiais e Sustentabilidade"')
    md.append('objeto_de_conhecimento: "Polímeros Sintéticos: Polímeros de Adição, Condensação, Biopolímeros e Gestão de Resíduos"')
    md.append('ebook_fonte: "qui3-c19-obj1-polimeros-adicao-copolimeros.md, qui3-c19-obj2-polimeros-condensacao-reciclagem-materiais.md"')
    md.append("habilidades:")
    md.append('  - "EM13CNT104"')
    md.append('  - "EM13CNT301"')
    md.append('  - "EM13CNT307"')
    md.append("total_exercicios: 60")
    md.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    md.append('status_revisao: "pendente"')
    md.append("---")
    md.append("")
    md.append("# Exercícios: Polímeros Sintéticos e Sustentabilidade")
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
            md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: polimeros-sinteticos -->")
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
    md.append("- CANEVAROLO JÚNIOR, Sebastião V. *Ciência dos Polímeros: Um Texto Básico para Tecnólogos e Engenheiros*. 3. ed. São Paulo: Artliber, 2010.")
    md.append("- FELTRE, Ricardo. *Química: Química Orgânica*. 6. ed. São Paulo: Moderna, 2004. v. 3.")
    md.append("- MANO, Eloisa Biasotto; MENDES, Luis Cláudio. *Introdução a Polímeros*. 2. ed. São Paulo: Blucher, 1999.")
    md.append("- PAIVA, João Roberto de. *Química: Ensino Médio*. São Paulo: Moderna, 2016. v. 3.")
    md.append("")

    return "\n".join(md)


def main():
    validar_questoes(questoes)
    conteudo_md = formatar_markdown(questoes)

    caminho_draft = "temp_draft.md"
    caminho_final = "content/medio/3-serie/quimica/cap-19-polimeros-sinteticos/ebooks/polimeros-sinteticos-exercicios.md"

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
        print(f"\nCapitulo 19 (3a Serie) homologado com sucesso em: {caminho_final}\n")
    else:
        print(f"\nFalha na validacao do Capitulo 19! Codigo de saida: {res.returncode}\n")
        sys.exit(res.returncode)


if __name__ == "__main__":
    main()
