# -*- coding: utf-8 -*-
"""
Script de geração e validação automática da Lista de Exercícios - Capítulo 14 (Química 3ª Série)
Tema: Oxirredução na Química Orgânica (Oxidação de Alcenos, Ozonólise, Álcoois, Carbonilados e Combustão)
"""

import sys
import subprocess
from difflib import SequenceMatcher
from collections import Counter

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Oxirredução na Química Orgânica: Oxidação de Alcenos, Ozonólise, Álcoois, Carbonilados e Combustão"
ebook_fonte: "qui3-c14-obj1-oxidacao-alcenos-alcinos-ozonolise.md, qui3-c14-obj2-oxirreducao-alcoois-carbonilados-combustao.md"
habilidades:
  - "EM13CNT101"
  - "EM13CNT104"
  - "EM13CNT301"
  - "EM13CNT302"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---
"""

DESTINO_FINAL = "content/medio/3-serie/quimica/cap-14-oxirreducao-quimica-organica/ebooks/oxirreducao-quimica-organica-exercicios.md"

QUESTOES_BASICAS = [
    {
        "id": "q01",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Conceito de NOX do Carbono Orgânico",
        "enunciado": "Na química orgânica, o número de oxidação (NOX) de um átomo de carbono é calculado individualmente considerando as diferenças de eletronegatividade dos átomos diretamente a ele ligados. No composto metanol ($\text{CH}_3\text{OH}$), o NOX do carbono vale exatamente:",
        "alternativas": [
            "A) $-4$.",
            "B) $-2$.",
            "C) $0$.",
            "D) $+2$.",
            "E) $+4$."
        ],
        "gabarito": "B",
        "explicacao": "Cada uma das três ligações com hidrogênio ($\text{C}-\text{H}$) atribui $-1$ ao carbono (pois o carbono é mais eletronegativo que o hidrogênio: $3 \times (-1) = -3$). A ligação com oxigênio ($\text{C}-\text{O}$) atribui $+1$ (pois o oxigênio é mais eletronegativo: $+1$). A soma algébrica resulta em $\text{NOX} = -3 + 1 = -2$."
    },
    {
        "id": "q02",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Definição Operacional de Oxirredução Orgânica",
        "enunciado": "Em termos conceituais e operacionais práticos, uma transformação química sofrida por um substrato carbônico é classificada inequivocamente como uma reação de oxidação quando se constata:",
        "alternativas": [
            "A) o aumento do número de ligações com hidrogênio e perda simultânea de oxigênio.",
            "B) o ganho de átomos de oxigênio ou a perda de átomos de hidrogênio na molécula, correspondendo a uma elevação algébrica no NOX médio do carbono.",
            "C) a formação de ligações iônicas puras entre os átomos de carbono vicinais.",
            "D) a manutenção rigorosa do mesmo número de oxidação em todos os núcleos atômicos.",
            "E) a diminuição da massa molecular decorrente exclusivamente de evaporação de solvente."
        ],
        "gabarito": "B",
        "explicacao": "Na química orgânica, a oxidação manifesta-se formalmente pelo aumento do número de ligações carbono-oxigênio (ou com outros heteroátomos mais eletronegativos) e/ou pela diminuição do número de ligações carbono-hidrogênio, o que eleva algebricamente o estado de oxidação do carbono."
    },
    {
        "id": "q03",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Oxidação Branda de Baeyer",
        "enunciado": "O reagente clássico de Adolf von Baeyer, empregado no ensaio analítico de identificação de ligações duplas em alcenos, é constituído operacionalmente por:",
        "alternativas": [
            "A) dicromato de potássio em ácido sulfúrico concentrado aquecido a refluxo.",
            "B) permanganato de potássio diluído em meio neutro ou levemente alcalino a frio.",
            "C) ozônio gasoso em fluxo contínuo sob catálise de platina metálica.",
            "D) hidróxido de sódio concentrado fundido a $300^\circ\text{C}$.",
            "E) ácido nítrico fumegante na presença de catalisadores de ferro."
        ],
        "gabarito": "B",
        "explicacao": "O Reativo de Baeyer consiste em uma solução aquosa diluída ($\approx 1\%$) de permanganato de potássio ($\text{KMnO}_4$) mantida em meio estritamente neutro ou fracamente básico (com bicarbonato ou carbonato de sódio) a temperatura ambiente ou sob banho de gelo (a frio)."
    },
    {
        "id": "q04",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Produtos da Oxidação Branda em Alcenos",
        "enunciado": "Ao se submeter o propeno ($\text{CH}_3-\text{CH}=\text{CH}_2$) à oxidação branda com o Reativo de Baeyer, o produto orgânico formado e a evidência visual macroscópica imediata são, respectivamente:",
        "alternativas": [
            "A) ácido propanoico e desprendimento de gás hidrogênio.",
            "B) propan-1,2-diol (glicol vicinal) e precipitação de um sólido castanho de dióxido de manganês ($\text{MnO}_2$).",
            "C) dióxido de carbono e chama amarela luminosa.",
            "D) acetona e descoloração por evaporação do solvente.",
            "E) ciclopropano e turvação leitosa de cloreto de prata."
        ],
        "gabarito": "B",
        "explicacao": "A oxidação branda quebra exclusivamente a ligação pi ($\pi$), adicionando um grupo $-\text{OH}$ a cada carbono da dupla ligação, convertendo o propeno em propan-1,2-diol. Simultaneamente, o íon permanganato violeta ($\text{MnO}_4^-$) é reduzido a dióxido de manganês sólido castanho ($\text{MnO}_2$)."
    },
    {
        "id": "q05",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Regras da Oxidação Enérgica de Alcenos",
        "enunciado": "Na oxidação enérgica de alcenos conduzida com permanganato de potássio concentrado em meio ácido a quente ($\text{KMnO}_4 / \text{H}_2\text{SO}_4 + \Delta$), a ligação dupla carbono-carbono é completamente clivada. De acordo com o padrão estrutural do alceno, um carbono da dupla que seja TERCIÁRIO (ligado a dois radicais alquila) é oxidado a:",
        "alternativas": [
            "A) dióxido de carbono e água.",
            "B) ácido carboxílico de mesma cadeia.",
            "C) cetona correspondente.",
            "D) aldeído livre volátil.",
            "E) éter simétrico insolúvel."
        ],
        "gabarito": "C",
        "explicacao": "Na clivagem oxidativa enérgica: carbonos terminais sem radicais ($=\text{CH}_2$) oxidam-se a ácido carbônico instável que decompõe em $\text{CO}_2 + \text{H}_2\text{O}$; carbonos secundários ($=\text{CH}-\text{R}$) oxidam-se a ácido carboxílico ($\text{R}-\text{COOH}$); e carbonos terciários ($=\text{C}(\text{R}_1)\text{R}_2$) oxidam-se a cetona ($\text{R}_1-\text{CO}-\text{R}_2$)."
    },
    {
        "id": "q06",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Ozonólise em Meio Redutor e Função do Zinco",
        "enunciado": "A ozonólise de alcenos é seguida da hidrólise do ozozoneto intermediário na presença de zinco metálico em pó ($\text{Zn}^0$) ou dimetilsulfeto. A função primordial do pó de zinco nesse processo sintético consiste em:",
        "alternativas": [
            "A) oxidar os compostos carbonilados até ácidos carboxílicos de cadeias longas.",
            "B) atuar como agente redutor brando que consome o peróxido de hidrogênio ($\text{H}_2\text{O}_2$) formado, impedindo que aldeídos sejam oxidados a ácidos carboxílicos.",
            "C) absorver o dióxido de carbono residual emitido no frasco reacional.",
            "D) polimerizar os fragmentos orgânicos em resinas termoplásticas estáveis.",
            "E) doar prótons para catalisar a eliminação intramolecular de água."
        ],
        "gabarito": "B",
        "explicacao": "A hidrólise do ozoneto gera os compostos carbonilados e peróxido de hidrogênio ($\text{H}_2\text{O}_2$). Se o $\text{H}_2\text{O}_2$ permanecer livre, ele oxida os aldeídos a ácidos carboxílicos. O zinco consome o peróxido formando $\text{ZnO}$ e $\text{H}_2\text{O}$, garantindo que a ozonólise preserve os aldeídos intactos."
    },
    {
        "id": "q07",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Oxidação de Álcoois Primários",
        "enunciado": "A oxidação completa e exaustiva de um álcool primário, como o etanol ($\text{CH}_3-\text{CH}_2-\text{OH}$), empregando excesso de agente oxidante em meio ácido sob aquecimento prolongado, fornece como produto orgânico final o:",
        "alternativas": [
            "A) etanal (acetaldeído).",
            "B) ácido etanoico (ácido acético).",
            "C) eteno.",
            "D) éter dietílico.",
            "E) monóxido de carbono."
        ],
        "gabarito": "B",
        "explicacao": "A oxidação de álcoois primários ocorre em duas etapas consecutivas: primeiro remove-se hidrogênio formando o aldeído correspondente (etanal); em seguida, o aldeído oxida-se com inserção de oxigênio na ligação $\text{C}-\text{H}$ carbonílica, gerando o ácido carboxílico correspondente (ácido etanoico)."
    },
    {
        "id": "q08",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Oxidação de Álcoois Secundários",
        "enunciado": "Quando o propan-2-ol (álcool isopropílico, $\text{CH}_3-\text{CH(OH)}-\text{CH}_3$) é submetido ao tratamento com dicromato de potássio em ácido sulfúrico aquoso diluído, o produto orgânico isolado com alto rendimento é a:",
        "alternativas": [
            "A) propanona (acetona).",
            "B) propanal.",
            "C) ácido propanoico.",
            "D) ácido etanoico e gás carbônico.",
            "E) propeno."
        ],
        "gabarito": "A",
        "explicacao": "Álcoois secundários possuem apenas um átomo de hidrogênio ligado ao carbono portador da hidroxila. A oxidação remove os dois átomos de hidrogênio disponíveis (um do oxigênio e um do carbono), consolidando a ligação dupla carbono-oxigênio da cetona correspondente (propanona)."
    },
    {
        "id": "q09",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Comportamento de Álcoois Terciários frente a Oxidantes",
        "enunciado": "Ao se adicionar uma solução ácida de permanganato de potássio a um frasco contendo 2-metilpropan-2-ol (álcool terc-butílico, $[(\text{CH}_3)_3\text{C}-\text{OH}]$) a temperatura ambiente, observa-se que a coloração violeta do permanganato permanece inalterada. Esse comportamento fundamenta-se no fato de que:",
        "alternativas": [
            "A) o álcool terc-butílico é um ácido inorgânico forte que neutraliza o reagente.",
            "B) o carbono terciário portador do grupo hidroxila não possui nenhum átomo de hidrogênio ligado diretamente a ele, sendo resistente à oxidação branda sem quebra de ligações carbono-carbono.",
            "C) os álcoois terciários polimerizam-se espontaneamente na presença de íons manganês.",
            "D) a densidade do álcool terciário impede a solubilização de sais inorgânicos.",
            "E) a molécula se converte em metano e gás oxigênio em equilíbrio neutro."
        ],
        "gabarito": "B",
        "explicacao": "A oxidação de álcoois requer a eliminação de um hidrogênio da hidroxila e de um hidrogênio ligado ao carbono carbinol. Em álcoois terciários, o carbono carbinol está ligado a três radicais alquila, não possuindo nenhum hidrogênio disponível para ser removido, sendo quimicamente inerte a oxidantes brandos."
    },
    {
        "id": "q10",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Química do Bafômetro Clássico",
        "enunciado": "Nos primeiros modelos de bafômetros químicos utilizados em fiscalizações de trânsito, o ar exalado pelo motorista era borbulhado em uma ampola contendo dicromato de potássio acidificado. A evidência positiva da presença de etanol no hálito era constatada pela mudança da coloração:",
        "alternativas": [
            "A) de incolor para azul royal.",
            "B) de alaranjada (íons $\text{Cr}_2\text{O}_7^{2-}$ de cromo VI) para verde (íons $\text{Cr}^{3+}$ de cromo III).",
            "C) de verde esmeralda para vermelha intensa.",
            "D) de amarela para transparente sem turbidez.",
            "E) de violeta escura para branco leitoso."
        ],
        "gabarito": "B",
        "explicacao": "O etanol é oxidado a ácido acético pelo dicromato de potássio em meio ácido. Na reação, o cromo é reduzido do estado de oxidação $+6$ (alaranjado intenso no íon $\text{Cr}_2\text{O}_7^{2-}$) para o estado de oxidação $+3$ (verde característico no cátion $\text{Cr}^{3+}$)."
    },
    {
        "id": "q11",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Reativo de Tollens e Espelho de Prata",
        "enunciado": "O ensaio do espelho de prata com o Reativo de Tollens (solução amoniacal de nitrato de prata contendo o cátion complexo $[\text{Ag}(\text{NH}_3)_2]^+$ em meio básico) é um teste analítico clássico empregado para distinguir entre:",
        "alternativas": [
            "A) aldeídos (que sofrem oxidação formando prata metálica espelhada) e cetonas (que não reagem sob as mesmas condições).",
            "B) alcanos e alcenos de mesma massa molar.",
            "C) álcoois primários e ácidos carboxílicos lineares.",
            "D) aminas primárias e amidas secundárias aromáticas.",
            "E) haletos de alquila e éteres simétricos voláteis."
        ],
        "gabarito": "A",
        "explicacao": "Os aldeídos são redutores suaves facilmente oxidados a carboxilatos, reduzindo o cátion prata ($\text{Ag}^+$) a prata metálica elementar ($\text{Ag}^0$), que se deposita nas paredes do tubo de ensaio formando um espelho refletor. As cetonas, por não possuírem hidrogênio ligado à carbonila, não reagem com o Reativo de Tollens."
    },
    {
        "id": "q12",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Reativo de Fehling e Diferenciação de Açúcares",
        "enunciado": "Ao se aquecer uma amostra contendo glicose (um monossacarídeo aldose) com a solução azul do Reativo de Fehling (íons cúpricos $\text{Cu}^{2+}$ complexados com tartarato em meio fortemente alcalino), observa-se a formação de um precipitado vermelho-tijolo característico de:",
        "alternativas": [
            "A) cobre metálico puríssimo reflexivo ($\text{Cu}^0$).",
            "B) óxido de cobre(I) insolúvel ($\text{Cu}_2\text{O}$).",
            "C) hidróxido de cobre(II) coloidal ($\text{Cu(OH)}_2$).",
            "D) carbonato de cobre básico verde.",
            "E) cloreto cuproso anidro branco."
        ],
        "gabarito": "B",
        "explicacao": "A função aldeído da glicose atua como agente redutor, reduzindo os íons cobre(II) azuis ($\text{Cu}^{2+}$) a íons cobre(I), que precipitam rapidamente sob aquecimento na forma do óxido cuproso ($\text{Cu}_2\text{O}$), sólido de coloração vermelho-tijolo marcante."
    },
    {
        "id": "q13",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Combustão Completa de Hidrocarbonetos",
        "enunciado": "A reação de combustão completa de um hidrocarboneto na presença de excesso estequiométrico de gás oxigênio ($\text{O}_2$) representa o estágio extremo de oxidação da matéria orgânica, fornecendo como únicos produtos finais:",
        "alternativas": [
            "A) monóxido de carbono e gás hidrogênio.",
            "B) dióxido de carbono ($\text{CO}_2$) gasoso e água ($\text{H}_2\text{O}$).",
            "C) carbono na forma de fuligem sólida e metano.",
            "D) ácido acético e cinzas minerais alcalinas.",
            "E) ozônio e peróxido de hidrogênio gasoso."
        ],
        "gabarito": "B",
        "explicacao": "Na combustão completa com suprimento abundante de oxigênio, todos os átomos de carbono são oxidados ao seu estado de oxidação máximo ($+4$), convertendo-se em dióxido de carbono ($\text{CO}_2$), e todos os átomos de hidrogênio são convertidos em água ($\text{H}_2\text{O}$)."
    },
    {
        "id": "q14",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Perigos da Combustão Incompleta",
        "enunciado": "Quando a queima de combustíveis fósseis ou derivados orgânicos ocorre em ambientes fechados com suprimento deficiente de oxigênio gasoso (combustão incompleta), forma-se um gás asfixiante tóxico, incolor e inodoro denominado:",
        "alternativas": [
            "A) dióxido de carbono ($\text{CO}_2$).",
            "B) monóxido de carbono ($\text{CO}$).",
            "C) gás metano ($\text{CH}_4$).",
            "D) dióxido de enxofre ($\text{SO}_2$).",
            "E) amônia anidra ($\text{NH}_3$)."
        ],
        "gabarito": "B",
        "explicacao": "A escassez de $\text{O}_2$ impede que o carbono atinja seu estado máximo de oxidação, gerando monóxido de carbono ($\text{CO}$), gás altamente tóxico que se liga irreversivelmente à hemoglobina sanguínea formando carboxiemoglobina, bloqueando o transporte de oxigênio celular."
    },
    {
        "id": "q15",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Oxidação de Fenóis a Quinonas",
        "enunciado": "A oxidação controlada do benzeno-1,4-diol (hidroquinona) com agentes oxidantes brandos como cloreto de ferro(III) ou dicromato conduz reversivelmente à formação de um composto conjugado diketônico amarelo denominado:",
        "alternativas": [
            "A) resorcinol.",
            "B) 1,4-benzoquinona (p-benzoquinona).",
            "C) ácido benzoico.",
            "D) ciclo-hexano-1,4-diol.",
            "E) anidrido maleico."
        ],
        "gabarito": "B",
        "explicacao": "A hidroquinona (1,4-di-hidroxibenzeno) oxida-se com perda de dois elétrons e dois prótons, gerando a 1,4-benzoquinona (p-benzoquinona), um sistema dienodiona cíclico conjugado essencial nos processos de transporte de elétrons mitocondriais (ubiquinona/coenzima Q)."
    },
    {
        "id": "q16",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Oxidação Seletiva de Álcool Primário a Aldeído com PCC",
        "enunciado": "Para converter o hexan-1-ol (álcool primário) seletivamente em hexanal (aldeído) sem que ocorra a super-oxidação indesejada para ácido hexanoico, o protocolo moderno consagrado em laboratório emprega:",
        "alternativas": [
            "A) permanganato de potássio em solução ácida a refluxo a $100^\circ\text{C}$.",
            "B) clorocromato de piridínio (PCC) dissolvido em solvente orgânico anidro (diclorometano).",
            "C) ácido nítrico concentrado fumegante aquecido.",
            "D) peróxido de hidrogênio aquoso em meio fortemente alcalino.",
            "E) soda cáustica a frio sob atmosfera de oxigênio puro."
        ],
        "gabarito": "B",
        "explicacao": "O clorocromato de piridínio (PCC) é solúvel em diclorometano ($\text{CH}_2\text{Cl}_2$) e opera em condições rigorosamente anidras (isentas de água). Como a oxidação posterior do aldeído a ácido requer a formação de um hidrato de aldeído intermediário que necessita de água, o meio anidro do PCC paralisa a reação estritamente na fase de aldeído."
    },
    {
        "id": "q17",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Redução de Nitrocompostos a Aminas Primárias",
        "enunciado": "A rota industrial clássica para a preparação de anilina (fenilamina) a partir do nitrobenzeno ($\text{C}_6\text{H}_5\text{NO}_2$) envolve uma reação de redução na qual o reagente e catalisador empregados são:",
        "alternativas": [
            "A) oxigênio gasoso sobre leito de alumina desidratada.",
            "B) ferro metálico em pó ($\text{Fe}^0$) ou estanho ($\text{Sn}^0$) em meio de ácido clorídrico concentrado aquecido, seguido de basificação.",
            "C) permanganato de potássio concentrado em meio alcalino.",
            "D) dióxido de carbono sob alta pressão em autoclave.",
            "E) cloro gasoso seco irradiado com lâmpada ultravioleta."
        ],
        "gabarito": "B",
        "explicacao": "A redução do grupo nitro ($-\text{NO}_2$) a grupo amino ($-\text{NH}_2$) é promovida pelo hidrogênio nascente gerado pela oxidação de metais redutores ($\text{Fe}$ ou $\text{Sn}$) em meio aquoso ácido ($\text{HCl}$), formando inicialmente o cloreto de anilínio, que ao ser tratado com base forte libera a anilina pura."
    },
    {
        "id": "q18",
        "habilidade": "EM13CNT301",
        "dificuldade": "basico",
        "objeto": "Redução com Boroidreto de Sódio (NaBH4)",
        "enunciado": "O reagente redutor boroidreto de sódio ($\text{NaBH}_4$) dissolvido em etanol ou metanol destaca-se por sua quimiosseletividade branda, sendo capaz de reduzir com eficiência:",
        "alternativas": [
            "A) aldeídos e cetonas a álcoois primários e secundários, sendo inerte frente a ésteres e ácidos carboxílicos.",
            "B) hidrocarbonetos alcanos a alcenos ramificados.",
            "C) ácidos carboxílicos a alcanos voláteis em etapa única.",
            "D) anéis aromáticos a ciclo-hexano em temperatura ambiente.",
            "E) amidas primárias a nitrilas por desidratação bimolecular."
        ],
        "gabarito": "A",
        "explicacao": "O $\text{NaBH}_4$ é uma fonte suave de íon hidreto ($\text{H}^-$). Ele reduz com facilidade aldeídos (gerando álcoois primários) e cetonas (gerando álcoois secundários), mas não possui nucleofilicidade suficiente para atacar carbonilas menos eletrofílicas como as de ésteres, amidas ou ácidos carboxílicos."
    },
    {
        "id": "q19",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Oxidação de Alcinos com Permanganato",
        "enunciado": "A oxidação enérgica de alcinos internos simétricos, como o but-2-ino ($\text{CH}_3-\text{C}\equiv\text{C}-\text{CH}_3$), por solução ácida quente de $\text{KMnO}_4$, promove a clivagem total da tripla ligação carbono-carbono, fornecendo como produto único:",
        "alternativas": [
            "A) duas moléculas de ácido etanoico (ácido acético).",
            "B) butan-2-ona.",
            "C) dióxido de carbono e gás metano.",
            "D) butano-2,3-diol.",
            "E) eteno e formaldeído."
        ],
        "gabarito": "A",
        "explicacao": "A clivagem oxidativa enérgica de alcinos internos rompe a tripla ligação $\text{C}\equiv\text{C}$. Cada carbono sp da ligação tripla que esteja ligado a um radical alquila oxida-se ao estado máximo de carboxila, gerando dois equivalentes de ácido carboxílico: $\text{CH}_3\text{C}\equiv\text{CCH}_3 \to 2\,\text{CH}_3\text{COOH}$."
    },
    {
        "id": "q20",
        "habilidade": "EM13CNT301",
        "dificuldade": "basico",
        "objeto": "Redução com Hidreto de Alumínio e Lítio (LiAlH4)",
        "enunciado": "Diferentemente do boroidreto de sódio, o hidreto de alumínio e lítio ($\text{LiAlH}_4$, LAH) é um agente redutor de altíssima força que requer manuseio estritamente anidro em éter ou THF. O $\text{LiAlH}_4$ é capaz de reduzir ácidos carboxílicos e ésteres diretamente a:",
        "alternativas": [
            "A) alcenos terminais voláteis.",
            "B) álcoois primários correspondentes.",
            "C) cetonas trissubstituídas estáveis.",
            "D) sais insolúveis de diazônio aromático.",
            "E) anidridos cíclicos tensionados."
        ],
        "gabarito": "B",
        "explicacao": "O $\text{LiAlH}_4$ possui extraordinária nucleofilicidade e reatividade com o hidreto. Ele reduz até mesmo grupos carboxila ($-\text{COOH}$) e grupos éster ($-\text{COOR}$) em duas transferências sucessivas de hidreto, convertendo-os quantitativamente nos álcoois primários correspondentes ($\text{R}-\text{CH}_2\text{OH}$)."
    }
]

QUESTOES_INTERMEDIARIAS = [
    {
        "id": "q21",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Elucidação Estrutural por Ozonólise",
        "enunciado": "Um hidrocarboneto insaturado de fórmula molecular $\text{C}_6\text{H}_{12}$ foi submetido à ozonólise seguida de hidrólise em presença de pó de zinco metálico. A análise cromatográfica dos produtos revelou a formação exclusiva de propanona (acetona) e propanal em proporção equimolar ($1:1$). Com base nesses dados analíticos, a estrutura e nomenclatura oficial IUPAC do hidrocarboneto original correspondem ao:",
        "alternativas": [
            "A) hex-2-eno.",
            "B) 2-metilpent-2-eno.",
            "C) 3-metilpent-2-eno.",
            "D) 2,3-dimetilbut-2-eno.",
            "E) ciclo-hexano."
        ],
        "gabarito": "B",
        "explicacao": "Para reconstituir a molécula original a partir dos produtos de ozonólise, basta juntar os dois carbonos carbonílicos removendo os átomos de oxigênio e restabelecendo a ligação dupla: propanona $[(\text{CH}_3)_2\text{C}=\text{O}]$ + propanal $[\text{O}=\text{CH}-\text{CH}_2-\text{CH}_3] \implies (\text{CH}_3)_2\text{C}=\text{CH}-\text{CH}_2-\text{CH}_3$ (2-metilpent-2-eno)."
    },
    {
        "id": "q22",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Elucidação Estrutural por Oxidação Enérgica",
        "enunciado": "Ao se submeter 1 mol de um alceno desconhecido à oxidação enérgica com $\text{KMnO}_4$ em meio sulfúrico a quente, observou-se a liberação de 1 mol de dióxido de carbono gasoso ($\text{CO}_2$) e a formação de 1 mol de ácido 2-metilpropanoico. O alceno submetido ao teste de clivagem é o:",
        "alternativas": [
            "A) 2-metilbut-1-eno.",
            "B) 3-metilbut-1-eno.",
            "C) 2-metilbut-2-eno.",
            "D) pent-1-eno.",
            "E) ciclopenteno."
        ],
        "gabarito": "B",
        "explicacao": "A formação de $\text{CO}_2$ comprova a existência de uma terminação metilênica terminal $(=\text{CH}_2)$. A formação de ácido 2-metilpropanoico $[\text{HOOC}-\text{CH}(\text{CH}_3)_2]$ comprova que o outro carbono da dupla possuía um átomo de hidrogênio e o grupo isopropila. Unindo os fragmentos com a dupla ligação: $\text{CH}_2=\text{CH}-\text{CH}(\text{CH}_3)_2$, que corresponde ao 3-metilbut-1-eno."
    },
    {
        "id": "q23",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Cadeias Laterais Alquílicas em Anéis Aromáticos",
        "enunciado": "Ao se tratar o p-cimeno (1-isopropil-4-metilbenzeno) com excesso de permanganato de potássio concentrado em meio ácido a refluxo vigoroso, observa-se a oxidação completa das cadeias alquílicas laterais. O produto orgânico aromático purificado obtido como resultado é o:",
        "alternativas": [
            "A) ácido 4-metilbenzoico.",
            "B) ácido tereftálico (ácido benzeno-1,4-dicarboxílico).",
            "C) 4-isopropilbenzaldeído.",
            "D) hidroquinona.",
            "E) anidrido ftálico."
        ],
        "gabarito": "B",
        "explicacao": "Qualquer cadeia lateral alquila ligada a anel aromático que possua pelo menos um hidrogênio benzílico (no carbono diretamente ligado ao anel) sofre degradação oxidativa exaustiva com $\text{KMnO}_4/\text{H}^+$, convertendo o carbono benzílico em carboxila ($-\text{COOH}$) e eliminando os demais carbonos como $\text{CO}_2$. Como tanto o grupo metila quanto o isopropila possuem hidrogênios benzílicos, ambos são oxidados a $-\text{COOH}$, formando o ácido tereftálico."
    },
    {
        "id": "q24",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Resistência de Grupos Terc-Butila Benzílicos à Oxidação",
        "enunciado": "Quando o terc-butilbenzeno é submetido ao mesmo tratamento oxidativo enérgico com $\text{KMnO}_4$ em meio ácido a quente, verifica-se que não ocorre nenhuma reação, permanecendo a matéria-prima inalterada. Essa inércia oxidativa deve-se ao fato de:",
        "alternativas": [
            "A) o anel benzênico ser destruído mais rápido que a cadeia lateral.",
            "B) o átomo de carbono benzílico do grupo terc-butila ser quaternário, não contendo nenhum átomo de hidrogênio ligado diretamente a ele, impedindo a etapa inicial de abstração de hidrogênio pelo oxidante.",
            "C) o grupo terc-butila ser mais denso que a água impedindo colisões moleculares.",
            "D) haver formação de ligações iônicas entre o solvente e as metilas.",
            "E) ocorrer a dimerização fotoquímica espontânea do composto aromático."
        ],
        "gabarito": "B",
        "explicacao": "A oxidação da cadeia lateral aromática requer obrigatoriamente a presença de pelo menos um átomo de hidrogênio na posição benzílica ($\alpha$ ao anel) para sofrer abstração de hidrogênio radicalar pelo permanganato. No terc-butilbenzeno $[\text{C}_6\text{H}_5-\text{C}(\text{CH}_3)_3]$, o carbono benzílico é quaternário e não possui nenhum hidrogênio benzílico, tornando o composto imune à oxidação."
    },
    {
        "id": "q25",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Álcoois com Reagente de Jones",
        "enunciado": "O reagente de Jones, preparado pela dissolução de trióxido de cromo ($\text{CrO}_3$) em ácido sulfúrico aquoso e acetona, é amplamente utilizado em síntese orgânica. Ao tratar o ciclo-hexanol com o reagente de Jones a $0^\circ\text{C}-20^\circ\text{C}$, o produto obtido de forma rápida e com rendimento quase quantitativo é:",
        "alternativas": [
            "A) ácido adípico (ácido hexanodioico).",
            "B) ciclo-hexanona.",
            "C) ciclo-hexeno.",
            "D) 1,2-di-hidroxiciclo-hexano.",
            "E) benzeno puro."
        ],
        "gabarito": "B",
        "explicacao": "O ciclo-hexanol é um álcool secundário cíclico. O reagente de Jones é um oxidante cromogênico vigoroso que oxida álcoois secundários diretamente às cetonas correspondentes. O ciclo-hexanol oxida-se limpamente a ciclo-hexanona sem que ocorra a quebra oxidativa do anel de seis membros sob condições moderadas."
    },
    {
        "id": "q26",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação com Tetróxido de Ósmio (OsO4)",
        "enunciado": "O tetróxido de ósmio ($\text{OsO}_4$), tipicamente empregado em quantidades catalíticas na presença de N-óxido de N-metilmorfolina ($\text{NMO}$, processo de Upjohn), converte alcenos em 1,2-dióis (glicóis) com excelente rendimento. Essa transformação destaca-se mecanicamente por apresentar:",
        "alternativas": [
            "A) estereoespecificidade rigorosamente anti (trans).",
            "B) estereoespecificidade rigorosamente syn (cis), decorrente da cicloadição concertada $[3+2]$ do $\text{OsO}_4$ através da mesmíssima face da ligação dupla com formação de um éster osmiato cíclico rígido intermediário.",
            "C) clivagem quantitativa da cadeia carbônica liberando ácidos carboxílicos.",
            "D) inversão completa da quiralidade por mecanismo do tipo $S_N2$.",
            "E) dependência exclusiva de luz ultravioleta e vácuo."
        ],
        "gabarito": "B",
        "explicacao": "O tetróxido de ósmio reage com a ligação pi do alceno através de uma cicloadição estereoespecífica concertada pela mesma face da ligação dupla (adição syn/cis), gerando um éster de osmiato cíclico de cinco membros. A hidrólise redutiva subsequente libera o cis-diol vicinal correspondente sem que ocorra nenhuma inversão de configuração."
    },
    {
        "id": "q27",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Clivagem de Dióis Vicinais com Periodato de Sódio",
        "enunciado": "A reação de Malaprade consiste no tratamento de dióis vicinais ($\alpha$-glicóis) com periodato de sódio ($\text{NaIO}_4$) ou ácido periódico ($\text{HIO}_4$) em solução aquosa. Ao se submeter o hexano-2,3-diol à clivagem oxidativa com periodato de sódio, os produtos isolados são:",
        "alternativas": [
            "A) etanal e butanal.",
            "B) ácido etanoico e ácido butanoico.",
            "C) dióxido de carbono e pentano.",
            "D) hexano-2,3-diona.",
            "E) hexan-2-ona pura."
        ],
        "gabarito": "A",
        "explicacao": "O periodato cliva seletivamente a ligação carbono-carbono ($\text{C}-\text{C}$) entre os dois carbonos portadores de hidroxila de um glicol vicinal através de um éster periodato cíclico intermediário. Cada função álcool secundário $-\text{CH(OH)}-$ oxida-se a aldeído $-\text{CHO}$. Como o hexano-2,3-diol possui os fragmentos $\text{CH}_3-\text{CH(OH)}-$ e $-\text{CH(OH)}-\text{CH}_2\text{CH}_3$, obtém-se etanal e butanal."
    },
    {
        "id": "q28",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Epoxidação de Alcenos com Perácidos",
        "enunciado": "O tratamento de alcenos com perácidos carboxílicos, como o ácido meta-cloroperbenzoico ($\text{mCPBA}$) em diclorometano, converte a ligação dupla diretamente em um éter cíclico de três membros (oxirano ou epóxido). Essa reação de oxidação ocorre através de:",
        "alternativas": [
            "A) um mecanismo em etapas com geração de carbocátions terciários abertos.",
            "B) um mecanismo concertado estereoespecífico syn de 'borboleta', no qual o oxigênio eletrofílico do perácido é transferido para ambos os carbonos simultaneamente, mantendo rigorosamente a geometria cis ou trans do alceno de partida.",
            "C) radicais livres em cadeia catalisados por oxigênio gasoso ambiente.",
            "D) um ataque nucleofílico direto do alceno ao anel aromático clorado.",
            "E) uma desidratação intramolecular com perda de água molecular."
        ],
        "gabarito": "B",
        "explicacao": "A epoxidação de Prilezhaev com $\text{mCPBA}$ envolve um estado de transição concertado de vários centros (mecanismo da borboleta). O oxigênio da ligação fraca peroxo ($-\text{O}-\text{O}-$) é transferido para a ligação dupla pela mesma face, preservando rigorosamente no epóxido a relação cis ou trans original dos substituintes."
    },
    {
        "id": "q29",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Baeyer-Villiger em Cetonas",
        "enunciado": "A oxidação de Baeyer-Villiger converte cetonas em ésteres (ou cetonas cíclicas em lactonas) mediante reação com perácidos orgânicos (como $\text{mCPBA}$ ou ácido trifluoroperacético). Ao se submeter a acetofenona ($\text{C}_6\text{H}_5-\text{CO}-\text{CH}_3$) a essas condições, o produto majoritário obtido é o:",
        "alternativas": [
            "A) benzoato de metila por migração da metila.",
            "B) acetato de fenila ($\text{CH}_3-\text{COO}-\text{C}_6\text{H}_5$) por migração preferencial do grupo fenila.",
            "C) anidrido benzoico e metanol.",
            "D) ácido benzoico e formaldeído.",
            "E) fenol e acetona."
        ],
        "gabarito": "B",
        "explicacao": "Na oxidação de Baeyer-Villiger, o perácido adiciona-se à carbonila formando o intermediário de Criegee. A etapa seguinte é a migração de um dos grupos ligados à carbonila para o oxigênio peroxo. A aptidão migratória relativa obedece à ordem: $\text{terciário} > \text{ciclo-hexila} > \text{secundário} \approx \text{fenila} > \text{primário} > \text{metila}$. Como o fenila migra com muito mais facilidade do que a metila, insere-se o oxigênio entre a carbonila e o fenil, fornecendo acetato de fenila."
    },
    {
        "id": "q30",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Aldeídos vs Cetonas em Meio Básico (Canizzaro)",
        "enunciado": "Aldeídos que não possuem átomos de hidrogênio no carbono alfa (como o formaldeído e o benzaldeído, $\text{C}_6\text{H}_5\text{CHO}$), quando tratados com solução aquosa concentrada de $\text{NaOH}$ a quente, sofrem a clássica Reação de Cannizzaro. Esse processo constitui um caso notável de:",
        "alternativas": [
            "A) polimerização pericíclica reversível com eliminação de gás cloro.",
            "B) auto-oxirredução (desproporcionamento ou dismutação), na qual metade das moléculas do aldeído é oxidada a carboxilato e a outra metade é reduzida ao álcool primário correspondente.",
            "C) desidratação bimolecular gerando éteres assimétricos estáveis.",
            "D) isomerização geométrica com formação de carbenos aromáticos.",
            "E) combustão endotérmica espontânea em meio básico aquoso."
        ],
        "gabarito": "B",
        "explicacao": "Como não possuem hidrogênios em posição alfa para sofrer condensação aldólica, aldeídos como o benzaldeído sofrem a reação de Cannizzaro: o ataque de $\text{OH}^-$ gera um intermediário tetraédrico que transfere um íon hidreto ($\text{H}^-$) para outra molécula de aldeído. Assim, um mol de $\text{C}_6\text{H}_5\text{CHO}$ oxida-se a benzoato de sódio e outro mol reduz-se a álcool benzílico ($\text{C}_6\text{H}_5\text{CH}_2\text{OH}$)."
    },
    {
        "id": "q31",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Redução de Clemmensen vs Wolff-Kishner",
        "enunciado": "A conversão de um grupo carbonila ($\text{C}=\text{O}$) de aldeídos ou cetonas diretamente em um grupo metileno saturado ($-\text{CH}_2-$) pode ser realizada pela Redução de Clemmensen ou pela Redução de Wolff-Kishner. A distinção química crucial na escolha entre esses dois métodos para substratos que possuam outros grupos funcionais sensíveis consiste no fato de que:",
        "alternativas": [
            "A) a redução de Clemmensen opera em meio fortemente ácido ($\text{Zn(Hg)} / \text{HCl}$ conc.), sendo ideal para substratos sensíveis a bases; enquanto a de Wolff-Kishner opera em meio fortemente básico ($\text{NH}_2\text{NH}_2 / \text{KOH}$ a quente), sendo ideal para substratos sensíveis a ácidos.",
            "B) a redução de Clemmensen utiliza gás nitrogênio e a de Wolff-Kishner oxigênio líquido.",
            "C) a redução de Wolff-Kishner converte carbonilas exclusivamente em álcoois terciários.",
            "D) ambas as reações explodem em contato com solventes orgânicos polares.",
            "E) a redução de Clemmensen requer platina metálica e vácuo absoluto de bancada."
        ],
        "gabarito": "A",
        "explicacao": "A redução de Clemmensen utiliza amálgama de zinco em ácido clorídrico concentrado (meio fortemente ácido), inadequada para moléculas contendo grupos lábeis a ácidos (como acetais). A redução de Wolff-Kishner utiliza hidrazina e hidróxido de potássio sob aquecimento a $\approx 200^\circ\text{C}$ (meio fortemente básico), inadequada para substratos contendo haletos ou ésteres."
    },
    {
        "id": "q32",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Alcenos Cíclicos por KMnO4 Enérgico",
        "enunciado": "Ao se submeter o ciclo-hexeno à oxidação enérgica prolongada com permanganato de potássio em ácido sulfúrico concentrado sob aquecimento a refluxo, observa-se a abertura completa do anel com formação predominante de um único produto orgânico dicarboxílico alifático linear. Esse composto é o:",
        "alternativas": [
            "A) ácido oxálico.",
            "B) ácido adípico (ácido hexanodioico).",
            "C) ácido benzoico.",
            "D) ciclo-hexanona.",
            "E) ácido succínico puro."
        ],
        "gabarito": "B",
        "explicacao": "No ciclo-hexeno, os dois carbonos da dupla ligação encontram-se inseridos em um anel de 6 membros, e ambos são carbonos secundários insaturados (portam um hidrogênio cada: $-\text{CH}=\text{CH}-$). A clivagem oxidativa enérgica rompe a ligação $\text{C}=\text{C}$ e oxida ambas as pontas a grupos carboxila ($-\text{COOH}$), gerando a cadeia aberta de seis carbonos do ácido hexanodioico (ácido adípico)."
    },
    {
        "id": "q33",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Quimiosseletividade na Redução com DIBAL-H",
        "enunciado": "O hidreto de di-isobutilalumínio (DIBAL-H), quando utilizado a temperaturas criogênicas rigorosamente controladas ($-78^\circ\text{C}$) em solvente apolar (tolueno ou hexano), destaca-se na química farmacêutica por sua quimiosseletividade única em converter ésteres carboxílicos seletivamente em:",
        "alternativas": [
            "A) álcoois primários saturados por redução exaustiva.",
            "B) aldeídos, paralisando a reação no estágio de intermediário hemiacetálico estável a baixa temperatura antes da segunda transferência de hidreto.",
            "C) ácidos carboxílicos por hidrólise ácida imediata.",
            "D) alcenos terminais por descarboxilação catalítica.",
            "E) aminas secundárias ramificadas."
        ],
        "gabarito": "B",
        "explicacao": "A $-78^\circ\text{C}$, o DIBAL-H transfere exatamente um equivalente de hidreto para o carbono carbonílico do éster, gerando um intermediário tetraédrico de alumínio estável em baixa temperatura. Esse intermediário só sofre colapso com liberação do aldeído durante a etapa posterior de hidrólise aquosa, evitando a super-redução a álcool."
    },
    {
        "id": "q34",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Swern (Método sem Metais Pesados)",
        "enunciado": "A Oxidação de Swern é um método de laboratório moderno e suave que converte álcoois primários em aldeídos e secundários em cetonas utilizando cloreto de oxalila ($(\text{COCl})_2$), dimetilsulfóxido ($\text{DMSO}$) e trietilamina a $-78^\circ\text{C}$. Uma grande vantagem desse protocolo em relação aos métodos baseados em cromo é:",
        "alternativas": [
            "A) dispensar o uso de metais pesados tóxicos e poluentes como o cromo(VI) carcinogênico e operar sob condições extremamente brandas que impedem a super-oxidação de aldeídos a ácidos.",
            "B) não emitir nenhum subproduto gasoso durante a transformação.",
            "C) permitir a redução concomitante de ligações triplas em alcanos.",
            "D) ocorrer exclusivamente sob irradiação de laser verde em banho de óleo a $200^\circ\text{C}$.",
            "E) transformar o álcool diretamente em hidrocarboneto saturado sem perda de massa."
        ],
        "gabarito": "A",
        "explicacao": "A oxidação de Swern opera via intermediário de íon alcoxissulfônio ativo gerado a frio pelo DMSO e cloreto de oxalila, não contendo metais pesados perigosos (como sais de $\text{Cr}^{6+}$). Ela oxida álcoois primários seletivamente a aldeídos com rendimentos altíssimos sem risco de gerar ácidos carboxílicos."
    },
    {
        "id": "q35",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Combustão e Poder Calorífico em Combustíveis Automotivos",
        "enunciado": "Ao comparar a termoquímica da combustão completa entre 1 mol de etanol ($\text{C}_2\text{H}_5\text{OH}$, massa molar $46\text{ g/mol}$, $\Delta H^\circ_c \approx -1368\text{ kJ/mol}$) e 1 mol de octano ($\text{C}_8\text{H}_{18}$, principal componente da gasolina, massa molar $114\text{ g/mol}$, $\Delta H^\circ_c \approx -5470\text{ kJ/mol}$), conclui-se em termos de rendimento energético por grama de combustível queimado que:",
        "alternativas": [
            "A) o etanol libera maior quantidade de energia por grama queimado porque já possui oxigênio em sua molécula.",
            "B) o octano (gasolina) possui densidade energética por grama superior ($\approx 48\text{ kJ/g}$) à do etanol ($\approx 30\text{ kJ/g}$), pois o octano é um hidrocarboneto completamente apolar e mais reduzido, enquanto o etanol já possui um átomo de oxigênio incorporado em sua estrutura.",
            "C) ambos os combustíveis fornecem rigorosamente a mesma energia por unidade de massa.",
            "D) o etanol não libera calor durante sua queima em motores de combustão interna.",
            "E) a gasolina necessita de menor consumo estequiométrico de oxigênio por mol queimado."
        ],
        "gabarito": "B",
        "explicacao": "Dividindo a entalpia de combustão molar pela massa molar: para o octano, $5470 / 114 \approx 48\text{ kJ/g}$; para o etanol, $1368 / 46 \approx 29{,}7\text{ kJ/g}$. O octano possui maior teor de hidrogênio e carbono em menor estado de oxidação, liberando substancialmente mais energia por unidade de massa, o que explica a maior autonomia de veículos movidos a gasolina."
    },
    {
        "id": "q36",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Alcadienos Conjugados com O3",
        "enunciado": "A ozonólise do buta-1,3-dieno seguida de hidrólise na presença de pó de zinco em meio aquoso promove a clivagem simultânea das duas ligações duplas da molécula. Os produtos orgânicos finais isolados e suas respectivas proporções molares estequiométricas são:",
        "alternativas": [
            "A) 2 mols de metanal e 1 mol de etanodial (glioxal, $\text{OHC}-\text{CHO}$).",
            "B) 1 mol de ácido butanodioico puro.",
            "C) 2 mols de ácido acético e dióxido de carbono.",
            "D) 4 mols de formaldeído gasoso.",
            "E) 1 mol de acetona e 2 mols de ácido fórmico."
        ],
        "gabarito": "A",
        "explicacao": "A molécula $\text{CH}_2=\text{CH}-\text{CH}=\text{CH}_2$ possui duas duplas ligações terminais. A quebra com $\text{O}_3/\text{Zn}$ cliva as ligações entre $\text{C}_1=\text{C}_2$ e $\text{C}_3=\text{C}_4$. Os dois carbonos terminais ($\text{C}_1$ e $\text{C}_4$) originam 2 mols de metanal ($\text{HCHO}$). O fragmento central ligado aos carbonos $\text{C}_2$ e $\text{C}_3$ mantém sua ligação simples $\text{C}-\text{C}$ e converte ambos os carbonos em aldeídos, gerando 1 mol de glioxal ($\text{OHC}-\text{CHO}$)."
    },
    {
        "id": "q37",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação com Peroxidisulfato e Reações Radicalares",
        "enunciado": "A oxidação de álcoois secundários a cetonas pode ser catalisada por espécies radicalares de persulfato de amônio ou potássio ($(\text{NH}_4)_2\text{S}_2\text{O}_8$) promovidas por sais de cobre ou ferro. Essa transformação envolve mecanicamente:",
        "alternativas": [
            "A) a quebra homolítica da ligação peroxo do íon persulfato gerando radicais sulfato ($\text{SO}_4^{\bullet-}$), que abstraem seletivamente o hidrogênio alfa do álcool, gerando um radical hidroxialquila que rapidamente perde um elétron para consolidar a ligação carbonila.",
            "B) a formação de precipitados cristalinos de sulfato de bário anidro.",
            "C) a emissão quântica de luz ultravioleta no interior do frasco borossilicato.",
            "D) a conversão de todos os carbonos da molécula em anéis furânicos.",
            "E) a desidratação intermolecular violenta com formação de éteres cíclicos voláteis."
        ],
        "gabarito": "A",
        "explicacao": "O íon peroxidisulfato sofrendo cisão homolítica induzida por traços metálicos gera o radical sulfato ($\text{SO}_4^{\bullet-}$), agente oxidante de altíssimo potencial redutor. O radical abstrai homoliticamente o hidrogênio carbinol ($\alpha$), originando um radical livre centrado no carbono $[\text{R}_2\text{C}^\bullet-\text{OH}]$ que perde um elétron para o sistema formando a cetona protonada $[\text{R}_2\text{C}=\text{O}^+-\text{H}]$."
    },
    {
        "id": "q38",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Redução com Borano (BH3) de Ácidos Carboxílicos",
        "enunciado": "Na síntese de fármacos polifuncionais contendo simultaneamente um grupo ácido carboxílico e um grupo éster na mesma molécula, o borano em tetraidrofurano ($\text{BH}_3\cdot\text{THF}$) é o reagente de escolha para a redução seletiva. Esse favoritismo decorre do fato de que:",
        "alternativas": [
            "A) o borano reduz o éster com altíssima velocidade e preserva a carboxila intacta.",
            "B) o borano atua como ácido de Lewis coordenando-se preferencialmente ao oxigênio da carboxila rica em elétrons e transferindo hidreto intramolecularmente com grande rapidez para reduzir o ácido carboxílico a álcool primário, deixando o grupo éster completamente intacto.",
            "C) o solvente THF cliva o éster transformando-o em alceno terminal.",
            "D) os ácidos carboxílicos precipitam imediatamente na presença de boro.",
            "E) o borano oxida a molécula a anidrido carboxílico de cadeia curta."
        ],
        "gabarito": "B",
        "explicacao": "Ao contrário dos hidretos metálicos aniônicos tradicionais (como $\text{LiAlH}_4$), o borano neutro é um reagente eletrofílico. Ele reage muito mais rapidamente com o grupo ácido carboxílico (através de coordenação e desprendimento de $\text{H}_2$) do que com ésteres ou amidas, reduzindo o $-\text{COOH}$ a $-\text{CH}_2\text{OH}$ com quimiosseletividade excepcional."
    },
    {
        "id": "q39",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação de Aldeídos com Reativo de Benedict",
        "enunciado": "O reagente de Benedict difere do reagente de Fehling por utilizar citrato de sódio em meio de carbonato de sódio brando em vez de tartarato em $\text{NaOH}$ cáustico concentrado. O Reativo de Benedict é rotineiramente preferido em análises clínicas laboratoriais de urina para detecção de glicosúria em pacientes diabéticos porque:",
        "alternativas": [
            "A) o citrato atua como agente redutor independente de glicose.",
            "B) sua formulação possui menor causticidade e maior estabilidade química em prateleira, não se decompondo espontaneamente ao longo de meses de armazenamento, fornecendo precipitado vermelho-tijolo de $\text{Cu}_2\text{O}$ na presença de açúcares redutores.",
            "C) o teste detecta exclusivamente proteínas e aminoácidos sulfurados.",
            "D) a presença de cetonas em urina produz coloração roxa fluorescente.",
            "E) dispensa o aquecimento térmico em banho-maria."
        ],
        "gabarito": "B",
        "explicacao": "O reagente de Fehling exige armazenamento em duas soluções separadas (Fehling A e B) devido à forte basicidade do $\text{NaOH}$ que promove degradação. O reagente de Benedict utiliza carbonato de sódio e citrato, resultando em uma solução única de grande estabilidade temporal em temperatura ambiente, ideal para detecção qualitativa rápida de glicose em urina."
    },
    {
        "id": "q40",
        "habilidade": "EM13CNT301",
        "dificuldade": "intermediario",
        "objeto": "Oxidação Seletiva de Álcoois Alílicos com Dióxido de Manganês (MnO2)",
        "enunciado": "O dióxido de manganês ativado ($\text{MnO}_2$) em solventes orgânicos apolares como hexano ou diclorometano à temperatura ambiente é um oxidante altamente quimiosseletivo. Ele é amplamente utilizado em síntese orgânica para:",
        "alternativas": [
            "A) oxidar quantitativamente álcoois alifáticos saturados primários a ácidos carboxílicos.",
            "B) oxidar seletivamente álcoois alílicos e benzílicos a seus respectivos aldeídos e cetonas $\alpha,\beta$-insaturados conjugados, deixando álcoois alifáticos saturados comuns totalmente inalterados.",
            "C) clivar a ligação dupla carbono-carbono com expulsão de ozônio gasoso.",
            "D) polimerizar compostos insaturados em elastômeros condutores.",
            "E) converter ácidos dicarboxílicos em hidrocarbonetos alcanos ramificados."
        ],
        "gabarito": "B",
        "explicacao": "O $\text{MnO}_2$ ativado oxida exclusivamente álcoois que possuam hidrogênios ativados por ressonância com sistemas pi adjacentes (álcoois alílicos $\text{C}=\text{C}-\text{CH(OH)}-$ e álcoois benzílicos $\text{Ar}-\text{CH(OH)}-$). Álcoois saturados isolados são cineticamente inertes frente ao $\text{MnO}_2$ sob essas condições brandas."
    }
]

QUESTOES_DIFICEIS = [
    {
        "id": "q41",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Epoxidação Assimétrica de Sharpless",
        "enunciado": "A epoxidação assimétrica de Sharpless (laureada com o Prêmio Nobel de Química em 2001) converte álcoois alílicos primários em epóxi-álcoois quirais com enantiosseletividade superior a $90\%$ de excesso enantiomérico ($\text{ee}$). O sistema catalítico emprega hidroperóxido de terc-butila ($t-\text{BuOOH}$), isopropóxido de titânio(IV) $[\text{Ti}(\text{O}-i-\text{Pr})_4]$ e um ligante quiral puro: o dietil-tartarato ($\text{DET}$). O fundamento estereoquímico que dita a absoluta indução assimétrica dessa transformação baseia-se:",
        "alternativas": [
            "A) na sublimação seletiva do enantiômero indesejado durante a destilação fracionada.",
            "B) na automontagem de um complexo catalítico dimérico de titânio contendo o ligante quiral tartarato que ancora rigidamente tanto o hidroperóxido quanto o álcool alílico, criando um ambiente quiral que expõe com exclusividade uma das faces da ligação dupla (face re ou si) ao oxigênio transferido.",
            "C) na inversão estérica de Walden promovida pela coordenação covalente com átomos de carbono saturados.",
            "D) na quebra homolítica de ligações C-C que elimina espontaneamente a quiralidade.",
            "E) na decomposição fotoquímica ativada pelo solvente clorado sob campo magnético."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Estrutura e ancoragem do catalisador quiral de titânio: Em solução, o complexo $[\text{Ti}(\text{DET})(\text{O}-i-\text{Pr})_2]_2$ adota uma estrutura dimérica com ponte de oxigênio de simetria $C_2$. A hidroxila do álcool alílico e o hidroperóxido de terc-butila coordenam-se simultaneamente ao centro metálico de titânio de maneira estrita e pré-organizada.\n- **Etapa 2:** Transferência facial estereoespecífica de oxigênio: O ambiente tridimensional assimétrico imposto pelos ésteres do tartarato quiral $(+)$ ou $(-)$ bloqueia fisicamente o acesso de uma das faces da dupla ligação do álcool alílico. O oxigênio eletrofílico do peróxido é obrigado a transferir-se exclusivamente pela face desimpedida da ligação pi, fornecendo o epóxi-álcool com pureza óptica quase perfeita."
    },
    {
        "id": "q42",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Di-hidroxilação Assimétrica de Sharpless (AD-mix)",
        "enunciado": "A di-hidroxilação assimétrica de alcenos desenvolvida por Sharpless emprega quantidades catalíticas de tetróxido de ósmio associado a ligantes quirais derivados de alcaloides de Cinchona (como bis-di-hidroquinidina $\text{DHQD}_2\text{PHAL}$ ou bis-di-hidroquinina $\text{DHQ}_2\text{PHAL}$, formulados comercialmente como AD-mix-$\beta$ e AD-mix-$\alpha$). A razão pela qual essa mistura atinge níveis excepcionais de indução assimétrica sem requerer quantidades estequiométricas do tóxico e dispendioso ósmio reside:",
        "alternativas": [
            "A) no emprego de ferrocianeto de potássio $[\text{K}_3\text{Fe(CN)}_6]$ em meio bifásico como co-oxidante estequiométrico que regenera o ósmio reduzido de volta a $\text{Os(VIII)}$ na fase aquosa, permitindo que a oxidação assimétrica estereofacial ocorra exclusivamente via o complexo quiral monomérico na fase orgânica.",
            "B) na oxidação direta do alceno pelo ferrocianeto sem participação efetiva de orbitais do ósmio.",
            "C) na destruição da aromaticidade do alcaloide que atua como fonte de prótons livres.",
            "D) na capacidade do solvente aquoso de precipitar os subprodutos halogenados insolúveis.",
            "E) na geração de carbenos bicíclicos que catalisam a transferência de elétrons em fase gasosa."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O papel do ligante quiral de Cinchona: O ligante ($\text{DHQD}_2\text{PHAL}$ ou $\text{DHQ}_2\text{PHAL}$) coordena-se ao tetróxido de ósmio ($\text{OsO}_4$), criando uma fenda catalítica quiral altamente estereoespecífica que força a adição syn dos dois oxigênios preferencialmente pela face superior ou inferior da ligação dupla do alceno.\n- **Etapa 2:** O ciclo catalítico com co-oxidante terminal: Após transferir os dois oxigênios e formar o glicol quiral, o ósmio reduz-se a $\text{Os(VI)}$. O co-oxidante estequiométrico insolúvel em fase orgânica ($\text{K}_3\text{Fe(CN)}_6$) oxida o $\text{Os(VI)}$ de volta ao estado ativo $\text{Os(VIII)}$ na fase aquosa. Esse processo bifásico impede o segundo ciclo catalítico não enantiosseletivo na fase orgânica, mantendo o excesso enantiomérico ($\text{ee} > 95\%$) com apenas $0{,}1-0{,}2\%$ molar de ósmio."
    },
    {
        "id": "q43",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Alcenos com Manganato vs Permanganato e Mecanismo de Criegee",
        "enunciado": "Durante a ozonólise de alcenos em meio não redutor, o mecanismo proposto por Rudolf Criegee estabelece a formação sucessiva de três intermediários distintos: molozoneto primário, intermediário dipolar de Criegee (óxido de carbonila) e ozoneto final. Em solventes nucleofílicos próticos como o metanol ($\text{CH}_3\text{OH}$), a reação não forma o ozoneto cíclico secundário usual, isolando-se quantitativamente um $\alpha$-metoxialquil-hidroperóxido. Esse desvio mecanístico comprova que:",
        "alternativas": [
            "A) o molozoneto sofre decomposição homolítica radicalar direta induzida pelo oxigênio.",
            "B) o molozoneto inicial quebra-se em um composto carbonilado neutro e um óxido de carbonila zwitteriônico ($^+\text{O}-\text{O}-\text{C}^-\text{R}_2 \leftrightarrow \text{O}=\text{O}^+-\text{C}^-\text{R}_2$), cuja extrema eletrofilicidade é capturada nucleofilicamente pela molécula de metanol antes da recombinação cicloaditiva.",
            "C) o metanol oxida o ozônio a oxigênio atômico livre em temperatura criogênica.",
            "D) o solvente alcoólico inibe a quebra da ligação dupla através de pontes de hidrogênio rígidas.",
            "E) as duas extremidades da ligação dupla fundem-se em anéis aromáticos estáveis."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Quebra do molozoneto (1,2,3-trioxolano): A cicloadição $[3+2]$ inicial do ozônio gera o molozoneto primário instável. Ele sofre fragmentação retro-cicloaditiva espontânea, gerando um fragmento carbonilado neutro ($\text{R}_2\text{C}=\text{O}$) e um intermediário dipolo 1,3 altamente reativo: o óxido de carbonila de Criegee ($[\text{R}_2\text{C}=\text{O}^+-\text{O}^-]$).\n- **Etapa 2:** Captura do intermediário pelo solvente: Em solventes inertes apolares ($\text{CH}_2\text{Cl}_2$), o óxido de carbonila recombina-se com o aldeído/cetona por nova cicloadição $[3+2]$, gerando o ozoneto comum (1,2,4-trioxolano). Porém, em metanol, o solvente atua como nucleófilo competitivo capturando o óxido de carbonila, formando o $\alpha$-metoxialquil-hidroperóxido $[\text{R}_2\text{C}(\text{OCH}_3)-\text{OOH}]$, comprovando a existência do intermediário de Criegee."
    },
    {
        "id": "q44",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Dess-Martin com Periodinano (DMP)",
        "enunciado": "O reagente periodinano de Dess-Martin (DMP), que contém um átomo de iodo hipervalente no estado de oxidação $+5$ suportado por anel benzoato triacetilado, é considerado um dos agentes oxidantes mais suaves e seletivos da síntese total de produtos naturais. A reação do DMP com álcoois secundários não requer solventes tóxicos nem ácidos fortes e procede com extrema rapidez a $25^\circ\text{C}$ através de:",
        "alternativas": [
            "A) uma transferência de elétron único radicalar assistida por luz ultravioleta constante.",
            "B) substituição de um dos grupos acetato do iodo pela hidroxila do álcool, gerando um éster de periodinano intermediário que sofre subsequente desprotonação intramolecular concertada mediada pelo oxigênio de um grupo acetato vizinho, eliminando a cetona e reduzindo o iodo hipervalente a iodobenzeno(III) com liberação de ácido acético.",
            "C) quebra catalítica do anel aromático benzenoide com formação de ozônio livre.",
            "D) precipitação instantânea de sais de iodo insolúveis na interface líquida.",
            "E) conversão quantitativa de todas as ligações simples carbono-oxigênio em éteres epóxidos."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Troca de ligante no iodo hipervalente: O par de elétrons do álcool ataca o centro eletrofílico de iodo(V) hipervalente do DMP, expulsando um ânion acetato como ácido acético e formando o complexo éster periodinano intermediário.\n- **Etapa 2:** Eliminação intramolecular redutiva concertada: O oxigênio básico de um dos acetatos remanescentes (ou o próprio acetato livre) abstrai o hidrogênio alfa do carbono carbinol em um estado de transição cíclico concertado. O par de elétrons da ligação $\text{C}-\text{H}$ colapsa para formar a ligação dupla da carbonila ($\text{C}=\text{O}$), enquanto o par de elétrons da ligação $\text{C}-\text{O}-\text{I}$ é descarregado no átomo de iodo, reduzindo o iodo de $+5$ para $+3$ (iodinano reduzido), fornecendo o composto carbonilado sob condições estritamente neutras."
    },
    {
        "id": "q45",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Redução Estereosseletiva com Enzimas vs Hidretos Volumosos (L-Selectride)",
        "enunciado": "A redução da 4-terc-butilciclo-hexanona por agentes redutores de hidreto pode conduzir a dois diastereômeros: o cis-4-terc-butilciclo-hexanol (hidroxila axial) ou o trans-4-terc-butilciclo-hexanol (hidroxila equatorial). Enquanto o boroidreto de sódio ($\text{NaBH}_4$, redutor pequeno) fornece predominantemente o isômero trans equatorial ($>80\%$), o reagente estericamente impedido tri-sec-butilboroidreto de lítio (L-Selectride) fornece com mais de $95\%$ de regiosseletividade o isômero cis axial. Essa reversão estereoquímica fundamenta-se:",
        "alternativas": [
            "A) no ataque do L-Selectride exclusivamente pela face equatorial mais desimpedida, forçando o oxigênio carbonílico a ocupar a posição axial na cadeira rígida.",
            "B) na capacidade do reagente volumoso L-Selectride de realizar o ataque exclusivamente pela face axial impedida.",
            "C) na inversão conformacional do anel de ciclo-hexano provocada pela terc-butila.",
            "D) na quebra homolítica reversível da ligação carbono-carbono central.",
            "E) na formação de intermediários radicalares aromáticos em equilíbrio planar."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ataque estérico versus controle estereoeletrônico com redutores pequenos: No anel com o grupo terc-butila ancorado na posição equatorial, a face axial da carbonila é estericamente impedida por interações 1,3-diaxiais com os hidrogênios das posições 3 e 5. Contudo, o pequeno íon $\text{BH}_4^-$ prefere atacar pela face axial (menor estresse torsional no estado de transição), projetando o oxigênio para a posição equatorial (produto trans termodinâmico majoritário).\n- **Etapa 2:** Domínio estérico do reagente super-volumoso (L-Selectride): O L-Selectride possui três volumosos grupos sec-butila ramificados ligados ao boro. O severo impedimento estérico torna impossível a aproximação pela face axial com interações 1,3-diaxiais. O reagente é compelido a atacar pela face equatorial desimpedida; ao atacar equatorialmente, o hidreto empurra o oxigênio carbonílico para cima, gerando rigorosamente o diastereômero cinético com a hidroxila axial (isômero cis com $>95\%$ de seletividade)."
    },
    {
        "id": "q46",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação com Reagente de Wacker",
        "enunciado": "O Processo Wacker converte industrialmente eteno diretamente em etanal (acetaldeído) em fase aquosa empregando como sistema catalítico cloreto de paládio(II) ($\text{PdCl}_2$), cloreto de cobre(II) ($\text{CuCl}_2$) e ar atmosférico ($\text{O}_2$). A etapa fundamental em que o paládio participa ativamente da oxidação do alceno consiste na:",
        "alternativas": [
            "A) polimerização térmica do eteno em polietileno de alta densidade.",
            "B) coordenação pi do alceno ao cátion $\text{Pd}^{2+}$, seguida de ataque nucleofílico da molécula de água (oxipaladação) gerando um complexo $\beta$-hidroxietil-paládio que sofre subsequente eliminação de hidreto de paládio com tautomeria ceto-enólica, liberando etanal e reduzindo o paládio a paládio metálico ($\text{Pd}^0$).",
            "C) oxidação do paládio ao estado de valência proibitivo $+8$.",
            "D) liberação de gás hidrogênio atômico que ataca os cloretos da solução.",
            "E) formação de radicais livres de cloro que clivam o esqueleto carbônico."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Oxipaladação da ligação dupla: O eteno coordena-se ao íon $\text{Pd}^{2+}$, ativando a ligação pi. A água do solvente ataca nucleofilicamente o carbono insaturado coordenado, gerando o intermediário organometálico de $\sigma$-alquilpaládio $[(\text{H}_2\text{O})\text{Cl}_2\text{Pd}-\text{CH}_2\text{CH}_2\text{OH}]^-$.\n- **Etapa 2:** $\beta$-eliminação de hidreto e ciclo redox com cobre: O complexo sofre rápida $\beta$-eliminação de hidreto transferindo o hidrogênio carbinol para o paládio, liberando o enol instável que tautomeriza instantaneamente para etanal. O paládio precipitaria como $\text{Pd}^0$ inativo, mas a presença do co-catalisador $\text{Cu}^{2+}$ oxida o $\text{Pd}^0$ de volta a $\text{Pd}^{2+}$, e o oxigênio do ar oxida o $\text{Cu}^+$ de volta a $\text{Cu}^{2+}$, fechando o ciclo industrial sustentável."
    },
    {
        "id": "q47",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Alcenos com Diacetoxiiadobenzeno e TEMPO",
        "enunciado": "O radical livre estável 2,2,6,6-tetrametilpiperidina-1-oxil (TEMPO), quando combinado com um co-oxidante terminal como o hipoclorito de sódio ($\text{NaOCl}$, alvejante comum) em meio tamponado, oxida álcoois primários com altíssima velocidade seletivamente a aldeídos. A espécie química ativa verdadeiramente responsável pela oxidação do álcool no ciclo catalítico do TEMPO é o:",
        "alternativas": [
            "A) radical hidroxila livre em fase gasosa.",
            "B) cátion oxoamônio intermediário ($>\text{N}^+=\text{O}$), gerado pela oxidação mono-eletrônica do radical TEMPO pelo hipoclorito, que recebe o ataque nucleofílico do álcool e promove a abstração do hidreto alfa com liberação de hidroxilamina neutra e do produto carbonilado.",
            "C) cloro gasoso dissolvido que quebra as ligações carbono-carbono.",
            "D) anel aromático benzenoide gerado por ciclização concertada.",
            "E) óxido de manganês coloidal disperso em micelas aquosas."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Geração da espécie ativa oxoamônio: O radical livre TEMPO é oxidado pelo hipoclorito ($\text{OCl}^-$), perdendo um elétron para gerar o cátion oxoamônio quaternário estável contendo uma ligação dupla nitrogênio-oxigênio altamente polarizada ($>\text{N}^+=\text{O}$).\n- **Etapa 2:** Oxidação concertada do álcool: A hidroxila do álcool ataca o nitrogênio oxoamônio, formando um aduto que sofre transferência intramolecular de hidreto do carbono carbinol para o oxigênio. Esse colapso libera a hidroxilamina neutra ($>\text{N}-\text{OH}$) e a molécula de aldeído limpa, regenerando-se o TEMPO pelo co-oxidante terminal sem necessidade de metais pesados."
    },
    {
        "id": "q48",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Clivagem Oxidativa de Alcenos por O3 vs RuO4",
        "enunciado": "O tetróxido de rutênio ($\text{RuO}_4$), preparado in situ pela oxidação de $\text{RuCl}_3$ com periodato de sódio ($\text{NaIO}_4$) em sistema solvente bifásico água/acetonitrila/tetracloreto de carbono (condições de Sharpless), promove a clivagem oxidativa de alcenos com extraordinária eficiência. Comparado à oxidação enérgica tradicional com $\text{KMnO}_4/\text{H}^+$, o método de $\text{RuO}_4$ destaca-se por:",
        "alternativas": [
            "A) requerer a queima térmica de todos os reagentes a $500^\circ\text{C}$.",
            "B) clivar ligações duplas impedidas e até mesmo anéis aromáticos ricos em elétrons sob condições estritamente brandas a temperatura ambiente ($25^\circ\text{C}$), convertendo quantitativamente carbonos com hidrogênio ($=\text{CH}-\text{R}$) em ácidos carboxílicos sem a formação de lamas insolúveis de dióxido de manganês que adsorvem e reduzem o rendimento de produtos.",
            "C) preservar ligações duplas intactas enquanto quebra ligações simples carbono-hidrogênio.",
            "D) converter qualquer hidrocarboneto em gás metano puro.",
            "E) operar exclusivamente na presença de gases nobres pressurizados."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Eficiência do tetróxido de rutênio in situ: O tetróxido de rutênio ($\text{RuO}_4$) é um dos oxidantes mais vigorosos da química. O sistema bifásico com periodato permite usar quantidades mínimas e catalíticas de $\text{Ru}$ ($1-2\text{ mol}\%$) operando a temperatura ambiente branda ($25^\circ\text{C}$).\n- **Etapa 2:** Vantagens operacionais sobre o $\text{KMnO}_4$: O permanganato em condições enérgicas exige aquecimento drástico e meio fortemente ácido, e frequentemente precipita uma massa espessa e insolúvel de $\text{MnO}_2$ que arrasta e retém os produtos orgânicos por adsorção. O método de Sharpless com $\text{RuO}_4/\text{NaIO}_4$ não forma precipitados interferentes e cliva eficientemente ligações duplas com rendimentos quantitativos."
    },
    {
        "id": "q49",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Redução com Enzimas Quirais e Biorredução de Cetonas",
        "enunciado": "Na indústria farmacêutica de fármacos enantiomericamente puros, a redução de cetonas pró-quirais assimétricas (como a acetofenona, $\text{C}_6\text{H}_5-\text{CO}-\text{CH}_3$) é amplamente realizada por biorredução empregando levedura de cerveja (*Saccharomyces cerevisiae*) ou álcool desidrogenases purificadas com cofator $\text{NADH}/\text{NADPH}$. A razão pela qual a catálise enzimática atinge rotineiramente excesso enantiomérico superior a $99\%$ (como na formação exclusiva do (S)-1-feniletanol) fundamenta-se:",
        "alternativas": [
            "A) no empacotamento cristalográfico da cetona no solvente celular.",
            "B) no sítio ativo tridimensional assimétrico da enzima, que orienta rigidamente a cetona por meio de interações hidrofóbicas e pontes de hidrogênio direcionadas, forçando a transferência do íon hidreto do cofator NADH estritamente para uma das faces diastereotópicas (face Re ou face Si) do carbono carbonílico planar (Regra de Prelog).",
            "C) na destruição da membrana celular da levedura que libera íons hidreto metálicos livres.",
            "D) na capacidade das células vivas de realizarem reações de fissão nuclear branda.",
            "E) na racemização térmica instantânea dos subprodutos em meio aquoso."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Geometria do sítio ativo enzimático: As desidrogenases possuem cavidades de ligação tridimensionais formadas por aminoácidos L-quirais. A cavidade possui dois bolsões de tamanhos e polaridades distintas: um bolsão grande (L) que acomoda o grupo fenila volumoso e um bolsão pequeno (S) que acomoda o grupo metila.\n- **Etapa 2:** Transferência facial estereoespecífica de hidreto (Regra de Prelog): Essa orientação molecular trava a carbonila em uma conformação fixa em frente ao anel nicotinamida do cofator $\text{NADH}$. O hidreto do $\text{NADH}$ só consegue colidir fisicamente com a face exposta da ligação $\text{C}=\text{O}$ (geralmente a face Re), resultando com mais de $99\%$ de pureza óptica na formação do enantiômero previsto pela clássica Regra de Prelog."
    },
    {
        "id": "q50",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Álcoois Alílicos e Rearranjo de Babler",
        "enunciado": "A reação de oxidação de álcoois alílicos terciários cíclicos com clorocromato de piridínio (PCC) em diclorometano conduz diretamente à formação de enonas transpostas conjugadas com migração da ligação dupla e da função oxigenada (Oxidação-Rearranjo de Babler-Dauben). Ao se submeter o 1-metilciclo-hex-2-en-1-ol a essas condições, o produto final isolado é a:",
        "alternativas": [
            "A) 3-metilciclo-hex-2-en-1-ona.",
            "B) 1-metilciclo-hexanona.",
            "C) ácido 2-metil-hexanoico.",
            "D) tolueno.",
            "E) ciclo-hex-2-enona pura."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Formação do éster cromato e transposição sigmatrópica: Como o 1-metilciclo-hex-2-en-1-ol é um álcool terciário, ele não pode sofrer eliminação simples de hidreto no carbono carbinol. Ao reagir com o PCC, forma-se o éster de cromato terciário, o qual sofre rápido rearranjo sigmatrópico $[3,3]$ estereoespecífico com a ligação pi adjacente.\n- **Etapa 2:** Eliminação com formação de enona conjugada: O rearranjo transfere o átomo de oxigênio funcionalizado com cromo para o carbono 3 (que possui um átomo de hidrogênio e a dupla ligação deslocada para os carbonos 1 e 2). O colapso oxidativo subsequente do novo éster cromato elimina o cromo(IV) e consolida a carbonila no carbono 3, gerando a enona termodinamicamente conjugada mais estável: a 3-metilciclo-hex-2-en-1-ona."
    },
    {
        "id": "q51",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Alcenos com Tetra-acetato de Chumbo (LTA)",
        "enunciado": "O tetra-acetato de chumbo ($\text{Pb(OAc)}_4$, LTA) é um oxidante estequiométrico que promove a clivagem seletiva de glicóis vicinais (análoga ao periodato de sódio) e a descarboxilação oxidativa de ácidos carboxílicos. Quando o cis-ciclo-hexano-1,2-diol e o trans-ciclo-hexano-1,2-diol são tratados separadamente com $\text{Pb(OAc)}_4$ em benzeno a $25^\circ\text{C}$, constata-se que o isômero cis é clivado centenas de vezes mais rapidamente que o isômero trans. A razão conformacional para essa diferença monumental de velocidade reside no fato de:",
        "alternativas": [
            "A) o isômero cis permitir a formação imediata de um intermediário éster de chumbo(IV) cíclico de cinco membros concertado, geometricamente impossível de ser fechado pelo isômero trans sem distorção proibitiva dos ângulos do anel.",
            "B) o isômero trans precipitar chumbo elementar insolúvel antes de qualquer contato com o solvente.",
            "C) o anel do isômero cis quebrar-se em fragmentos aromáticos voláteis sob ação do benzeno.",
            "D) haver inversão contínua da massa do átomo de chumbo assistida pela temperatura ambiente.",
            "E) as duas hidroxilas do isômero trans realizarem fusão nuclear intramolecular reversível."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Formação do intermediário cíclico de chumbo: A clivagem de Criegee por tetra-acetato de chumbo requer a coordenação simultânea de ambos os grupos hidroxila ao átomo central de $\text{Pb(IV)}$, fechando um anel heterocíclico bidentado de 5 membros rígido.\n- **Etapa 2:** Restrição conformacional cis vs trans: No isômero cis-1,2-diol, as duas hidroxilas estão orientadas para a mesma face do anel (diequatorial ou axial-equatorial), aproximando-se com facilidade geométrica para fechar o anel de 5 membros com o chumbo. No isômero trans-1,2-diol em conformação de cadeira diequatorial mais estável, as hidroxilas apontam em direções divergentes com ângulo diedro de aproximadamente $60^\circ$ a $180^\circ$, tornando a formação do ciclo com o chumbo extremamente dificultada, reduzindo drasticamente a taxa de reação."
    },
    {
        "id": "q52",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Epoxidação com Dioxiranos Gerados In Situ (DMDO)",
        "enunciado": "O dimetildioxirano (DMDO) é um peróxido cíclico eletrofílico neutro de três membros extremamente ativo, sintetizado a partir de acetona e oxona ($\text{KHSO}_5$). O DMDO destaca-se na química avançada por ser capaz de oxidar hidrocarbonetos saturados e alcenos deficientes em elétrons sob condições estritamente neutras. Ao reagir com o cis-estilbeno ((Z)-1,2-difenileteno), o DMDO fornece exclusivamente o cis-estilbeno-óxido sem traço do isômero trans. Essa estereoespecificidade absoluta decorre da:",
        "alternativas": [
            "A) transferência de oxigênio ocorrer através de um mecanismo concertado sincrônico sem formação de intermediários iônicos ou birradicais com tempo de vida suficiente para permitir a rotação em torno da ligação carbono-carbono.",
            "B) quebra homolítica de ligações com emissão quântica de luz fluorescente verde.",
            "C) formação de ligações de hidrogênio intramoleculares rígidas entre os carbonos aromáticos.",
            "D) presença de impurezas metálicas de ferro que travam as conformações em fase vapor.",
            "E) decomposição do anel oxirano em dióxido de carbono durante o isolamento."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** A estrutura do dimetildioxirano (DMDO): O DMDO possui imensa tensão angular e fraca ligação oxigênio-oxigênio ($\text{O}-\text{O}$) no anel de 3 membros, conferindo tremenda eletrofilicidade ao oxigênio peroxo.\n- **Etapa 2:** Transferência concertada sincrônica: A interação do DMDO com a ligação pi do alceno processa-se em etapa única através de um estado de transição planar concertado, transferindo o átomo de oxigênio simultaneamente para os dois carbonos enquanto expulsa uma molécula neutra de acetona. Como não existem intermediários acíclicos com ligação simples livre para girar, a geometria cis original é preservada integralmente no epóxido."
    },
    {
        "id": "q53",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Aldeídos a Ácidos Carboxílicos pelo Método de Pinnick",
        "enunciado": "A oxidação de Pinnick-Lindgren é um protocolo analítico e preparativo consagrado na síntese orgânica moderna para converter aldeídos sensíveis em ácidos carboxílicos sem tocar em ligações duplas ou centros estereogênicos epoxidados. O protocolo utiliza clorito de sódio ($\text{NaClO}_2$) em meio tamponado com di-hidrogenofosfato de sódio ($\text{NaH}_2\text{PO}_4$) na presença mandatória de 2-metilbut-2-eno. O papel crítico do 2-metilbut-2-eno nessa mistura oxidante consiste em:",
        "alternativas": [
            "A) atuar como agente de transferência de fase entre água e solvente orgânico.",
            "B) atuar como 'sequestrador' (scavenger) irreversível do subproduto tóxico e fortemente oxidante dióxido de cloro ($\text{ClO}_2$) ou ácido hipocloroso ($\text{HOCl}$) gerados no ciclo, impedindo que essas espécies destruam o substrato ou promovam clorações e epoxidações colaterais indesejadas.",
            "C) catalisar a hidrólise do aldeído por meio de ligações de coordenação metálica.",
            "D) aumentar o pH do meio reacional para patamares fortemente alcalinos.",
            "E) oxidar a água do meio em gás oxigênio puro com aumento de pressão."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** O mecanismo da oxidação de Pinnick: O íon clorito ($\text{ClO}_2^-$) ataca a carbonila do aldeído protonado em meio fracamente ácido ($\text{pH} \approx 4-5$), sofrendo fragmentação concertada que libera o ácido carboxílico e gera ácido hipocloroso ($\text{HOCl}$) como subproduto estequiométrico.\n- **Etapa 2:** O papel do alceno scavenger: O $\text{HOCl}$ liberado é um oxidante agressivo e agente clorante que destruiria aldeídos remanescentes ou reagiria com ligações duplas sensíveis da molécula substrato. A adição de um alceno rico em elétrons (como o 2-metilbut-2-eno) sequestra instantaneamente o $\text{HOCl}$, convertendo-o em cloroidrina inofensiva e garantindo a quimiosseletividade absoluta da oxidação do aldeído."
    },
    {
        "id": "q54",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Redução de Luche em Cetonas Alfa,Beta-Insaturadas",
        "enunciado": "A redução seletiva de enonas conjugadas (como a ciclo-hex-2-enona) diretamente no álcool alílico correspondente (adição 1,2 na carbonila) com supressão completa da sobre-redução da ligação dupla carbono-carbono (adição 1,4) é realizada pelo protocolo de Luche ($\text{NaBH}_4 / \text{CeCl}_3\cdot 7\text{H}_2\text{O}$ em metanol a $0^\circ\text{C}$). O mecanismo responsável por essa notável regiosseletividade 1,2 decorre da:",
        "alternativas": [
            "A) precipitação de cério metálico que reveste as paredes do frasco reacional.",
            "B) coordenação do cátion cério ($\text{Ce}^{3+}$, ácido de Lewis duro de alta carga) com o oxigênio carbonílico duro, aumentando colossalmente a eletrofilicidade do carbono carbonílico (centro 1,2 duro) e promovendo a metanólise do boroidreto para gerar metoxiboroidretos mais reativos e seletivos para ataque 1,2.",
            "C) destruição seletiva dos orbitais pi da ligação dupla por irradiação gama.",
            "D) formação transitória de radicais livres de cério que abstraem cloro do meio.",
            "E) conversão quantitativa da enona em éter saturado estável antes do ataque."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Ativação pelo ácido de Lewis cério(III): O íon $\text{Ce}^{3+}$ é um ácido de Lewis duro de grande densidade de carga. Ele coordena-se preferencialmente ao oxigênio da carbonila (base dura), polarizando intensamente a ligação $\text{C}=\text{O}$ e maximizando a carga parcial positiva no carbono carbonílico (centro eletrofílico duro).\n- **Etapa 2:** Modificação in situ do redutor (Teoria HSAB): O $\text{CeCl}_3$ catalisa a rápida metanólise parcial do $\text{NaBH}_4$ gerando alcoxiboroidretos como $\text{NaBH}(\text{OCH}_3)_3$. Essa nova espécie comporta-se como um doador de hidreto duro, atacando direta e exclusivamente o carbono carbonílico ativado (ataque 1,2), suprimindo qualquer ataque conjugado 1,4 na ligação dupla $\text{C}=\text{C}$."
    },
    {
        "id": "q55",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Oppenauer (Processo Reversível)",
        "enunciado": "A Oxidação de Oppenauer é o inverso microscópico exato da clássica Redução de Meerwein-Ponndorf-Verley (MPV). Ela converte álcoois secundários seletivamente em cetonas utilizando isopropóxido de alumínio $[\text{Al}(\text{O}-i-\text{Pr})_3]$ e excesso de acetona como aceptor de hidreto. Essa transformação destaca-se pela sua extrema suavidade porque:",
        "alternativas": [
            "A) opera através de um estado de transição cíclico de seis membros coordenado ao átomo de alumínio, no qual ocorre a transferência direta de um íon hidreto do álcool para a acetona receptora sem envolvimento de oxidantes agressivos, preservando intactas ligações duplas, grupos protetores e heteroátomos sensíveis.",
            "B) o alumínio oxida o oxigênio atmosférico gerando ozônio molecular in situ.",
            "C) a reação requer temperaturas criogênicas extremas próximas do zero absoluto.",
            "D) ocorre a quebra homolítica reversível das ligações sigma do esqueleto aromático.",
            "E) todos os subprodutos são eliminados na forma de gás hidrogênio atômico puro."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Equilíbrio de troca de ligantes no alumínio: O álcool secundário troca de ligante com o isopropóxido de alumínio, formando um complexo alcóxido misto no qual tanto o álcool quanto a acetona coordenam-se ao mesmo centro metálico de alumínio.\n- **Etapa 2:** Transferência intramolecular de hidreto via anel de 6 membros: Em um estado de transição cíclico concertado de seis membros perfeitamente ordenado, o hidrogênio alfa do álcool é transferido diretamente como hidreto ($\text{H}^-$) para o carbono carbonílico da acetona complexada. O álcool secundário é oxidado à cetona e a acetona é reduzida a isopropanol, mantendo o sistema em condições perfeitamente neutras e tolerando grupos sensíveis a oxidantes comuns."
    },
    {
        "id": "q56",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Redução Estereosseletiva com Reagente CBS (Corey-Bakshi-Shibata)",
        "enunciado": "A redução enantiosseletiva de CBS (desenvolvida por Elias J. Corey e colaboradores) converte cetonas pró-quirais em álcoois quirais com enantiosseletividade superior a $95\%$ de excesso enantiomérico utilizando uma oxazaborolidina quiral como catalisador e complexo borano-sulfeto de dimetila ($\text{BH}_3\cdot\text{SMe}_2$) como fonte de hidreto. A base mecanicista que dita a excepcional indução assimétrica do método CBS envolve:",
        "alternativas": [
            "A) a quebra concertada do anel de oxazaborolidina liberando radicais livres quirais de boro.",
            "B) a coordenação simultânea e altamente organizada do borano redutor no nitrogênio do anel oxazaborolidina e da cetona no átomo de boro ácido de Lewis do mesmo anel, orientando a cetona em uma conformação rígida de mínima repulsão estérica que expõe com estrita seletividade uma única face da carbonila para a transferência intramolecular de hidreto.",
            "C) a destruição térmica de um dos enantiômeros por pirólise seletiva no solvente.",
            "D) a conversão de todos os reagentes em sais de amônio poliméricos insolúveis.",
            "E) a formação transitória de carbenos aromáticos que repelem a água do meio."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Pré-organização ternária no catalisador CBS: A oxazaborolidina quiral possui um átomo de boro eletrofílico (ácido de Lewis) e um átomo de nitrogênio básico. O borano ($\text{BH}_3$) coordena-se ao nitrogênio do catalisador, enquanto a cetona coordena-se ao boro do anel através do par de elétrons do oxigênio carbonílico.\n- **Etapa 2:** Transferência facial intramolecular de hidreto: Para minimizar o impedimento estéreo com os grupos volumosos do catalisador quiral (como anéis aromáticos ou ponte de prolina), o grupo menor da cetona ($\text{R}_S$) e o grupo maior ($\text{R}_L$) adotam uma conformação espacial obrigatória. Isso direciona com precisão micrométrica o hidreto do $\text{BH}_3$ para a face enantiotópica pré-determinada, assegurando a formação de um único enantiômero quiral."
    },
    {
        "id": "q57",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Alcenos com Iodo e Sal de Prata (Reação de Prévost vs Woodward)",
        "enunciado": "A reação de um alceno com iodo molecular ($\text{I}_2$) e benzoato de prata ($\text{AgOCOPh}$) conduz a 1,2-dióis com estereoquímica rigorosamente controlada pela presença ou ausência de água no solvente orgânico: em meio rigorosamente anidro (Reação de Prévost clássica), obtém-se o diol trans anti-estereoespecífico; na presença de traços de água (Modificação de Woodward), obtém-se o diol cis syn-estereoespecífico. A explicação para essa inversão estereoquímica controlada pelo solvente decorre da:",
        "alternativas": [
            "A) presença de um cátion dioxolânio cíclico intermediário formado pela assistência anquimérica do grupo benzoato inicial, o qual em meio anidro é atacado por um segundo benzoato pela face oposta ($S_N2$ com inversão gerando trans), enquanto na presença de água sofre hidrólise intramolecular sem inversão em um estado de transição ortoéster cíclico que libera o diol cis com retenção de configuração.",
            "B) quebra das moléculas de benzeno em etino induzida pela presença de prata metálica.",
            "C) precipitação do iodo sob forma de iodeto insolúvel que anula o caráter anti.",
            "D) inversão da eletronegatividade do oxigênio promovida pela radiação ambiente.",
            "E) conversão quantitativa de alcenos em álcoois primários por redução catódica."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Formação do cátion dioxolânio intermediário: Em ambas as variantes, o alceno ataca o iodo gerando o íon iodônio. O benzoato ataca pela face oposta abrindo o iodônio. Em seguida, o oxigênio da carbonila do benzoato ataca intramolecularmente expulsando o iodo (assistência anquimérica), fechando um cátion dioxolânio cíclico de cinco membros fundido estável.\n- **Etapa 2:** O papel da água na diferenciação estereoquímica: Na reação anidra de Prévost, um segundo íon benzoato ataca o carbono do cátion dioxolânio pela face posterior ($S_N2$), invertendo a estereoquímica de um dos centros, originando o dibenzoato trans (anti-diol após hidrólise). Na modificação aquosa de Woodward, a molécula de água ataca o carbono central do dioxolânio formando um ortoéster cíclico que sofre hidrólise sem romper as ligações carbono-oxigênio do esqueleto, preservando a orientação pela mesma face, isolando rigorosamente o cis-diol (syn)."
    },
    {
        "id": "q58",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Redução por Transferência de Elétron Único (Redução de Birch)",
        "enunciado": "A clássica Redução de Birch converte derivados de benzeno em ciclo-hexa-1,4-dienos não conjugados empregando sódio ou lítio metálico dissolvido em amônia líquida a $-33^\circ\text{C}$ na presença de um álcool doador de prótons (etanol ou terc-butanol). A razão mecanística pela qual a reação isola um dieno não conjugado (1,4) em vez do dieno conjugado (1,3) mais termodinamicamente estável reside no fato de:",
        "alternativas": [
            "A) os dienos conjugados sofrerem polimerização explosiva em temperatura criogênica.",
            "B) a protonação do intermediário radical-ânion ciclo-hexadienila ocorrer sob controle cinético no carbono central do sistema de elétrons pi delocalizado, onde a densidade do orbital molecular ocupado de maior energia (HOMO) e a densidade de carga negativa são maximizadas, canalizando a reação estritamente para o produto cinético 1,4.",
            "C) o anel aromático perder massa nuclear por decaimento radioativo induzido pelo sódio.",
            "D) a amônia atuar como ácido de Lewis duro que complexa as ligações simples vizinhas.",
            "E) haver sublimação seletiva do produto 1,3 durante a evaporação da amônia líquida."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Transferência de elétron único e formação do radical-ânion: O sódio dissolve-se em amônia líquida gerando elétrons solvatados. A transferência de um elétron para o anel benzênico gera um radical-ânion delocalizado que é protonado pelo álcool.\n- **Etapa 2:** Controle cinético e teoria dos orbitais moleculares (HOMO): A segunda transferência de elétron gera o ânion ciclo-hexadienila. De acordo com os cálculos de orbitais moleculares de fronteira (HOMO), a maior densidade eletrônica do ânion delocalizado de cinco centros não está nas extremidades, mas sim no átomo de carbono central (posição 6). A protonação veloz pelo álcool ocorre no ponto de máxima densidade de carga (controle cinético), isolando o ciclo-hexa-1,4-dieno isolado em detrimento do produto termodinâmico conjugado."
    },
    {
        "id": "q59",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Aldeídos a Ésteres Diretos por Catálise com Carbenos N-Heterocíclicos (NHC)",
        "enunciado": "Na moderna catálise orgânica sustentável, aldeídos podem ser convertidos diretamente em ésteres carboxílicos ou amidas em etapa única oxidativa na presença de um álcool, oxigênio molecular e um catalisador carbeno N-heterocíclico (NHC). Esse processo procede pelo fenômeno de inversão de polaridade (Umpolung de Breslow), no qual:",
        "alternativas": [
            "A) o carbeno decompõe o solvente gerando monóxido de carbono e metano.",
            "B) o ataque nucleofílico do carbeno NHC ao carbono eletrofílico da carbonila gera o intermediário de Breslow (um enolamínico nucleofílico), invertendo a polaridade do carbono carbonílico de eletrofílica para nucleofílica, permitindo sua oxidação aeróbica a um intermediário acil-azol ativado que é subsequentemente atacado pelo álcool liberando o éster e regenerando o catalisador.",
            "C) ocorre a quebra homolítica de ligações simples com formação de carbetos metálicos.",
            "D) o aldeído atua exclusivamente como base de Bronsted rígida não oxidável.",
            "E) as moléculas sofrem fusão eletrônica concertada ativada por radiação infravermelha."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Inversão de polaridade (Intermediário de Breslow): O carbeno livre ataca nucleofilicamente o carbono $\delta+$ da carbonila do aldeído. A perda do próton aldeídico gera o intermediário de Breslow, uma espécie do tipo aminoenol ricamente nucleofílica (Umpolung: o carbono que antes era eletrofílico torna-se formalmente nucleofílico).\n- **Etapa 2:** Oxidação e transferência de acila: Esse intermediário enólico rico em elétrons sofre oxidação suave (pelo ar ou oxidante brando), convertendo-se em um cátion acil-azol altamente ativado (equivalente a um haleto de acila). O ataque nucleofílico do álcool expulsa o carbeno NHC intacto e libera o éster em alto rendimento sob condições neutras."
    },
    {
        "id": "q60",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Oxidação de Álcoois com Reagente de Corey-Kim",
        "enunciado": "A Oxidação de Corey-Kim converte álcoois primários em aldeídos e secundários em cetonas utilizando um aduto gerado in situ entre a N-clorossuccinimida ($\text{NCS}$) e o dimetilsulfeto ($\text{Me}_2\text{S}$), seguido de adição de trietilamina a $-25^\circ\text{C}$. Uma distinção mecanicista vital em relação à Oxidação de Swern consiste no fato de:",
        "alternativas": [
            "A) operar através de um cátion clorodimetilsulfônio pré-formado ($[\text{Me}_2\text{S}-\text{Cl}]^+$) que atua como eletrófilo ativador mesmo na ausência absoluta de monóxido de carbono tóxico ou cloreto de oxalila, ocorrendo a eliminação concertada do intermediário alcoxissulfônio com desprendimento de sulfeto de dimetila volátil.",
            "B) envolver a explosão controlada da succinimida para gerar calor reacional.",
            "C) exigir aquecimento contínuo em forno de micro-ondas a mais de $300^\circ\text{C}$.",
            "D) transformar o oxigênio do álcool em um gás inflamável incolor.",
            "E) atuar exclusivamente em substratos contendo anéis aromáticos altamente clorados."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Formação in situ do cátion sulfônio ativado: A reação da $\text{NCS}$ com $\text{Me}_2\text{S}$ a frio gera o sal de clorodimetilsulfônio intermediário $[(\text{CH}_3)_2\text{S}^+-\text{Cl}]\text{Cl}^-$. Esse cátion eletrofílico é atacado pela hidroxila do álcool, liberando cloreto e consolidando o intermediário alcoxissulfônio $[(\text{CH}_3)_2\text{S}^+-\text{O}-\text{CH}\text{R}_2]$.\n- **Etapa 2:** Desprotonação concertada com saída de sulfeto: A adição de trietilamina promove a desprotonação de uma das metilas ligadas ao enxofre formando um ilídeo transitório. O ilídeo abstrai intramolecularmente o hidrogênio carbinol através de um anel concertado de cinco membros, liberando o produto carbonilado ($\text{C}=\text{O}$) e sulfeto de dimetila neutro com alta quimiosseletividade."
    }
]

REFERENCIAS_ABNT = """## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 5. ed. Porto Alegre: Bookman, 2012.
- BRUICE, Paula Yurkanis. *Química Orgânica*. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1 e 2.
- CAREY, Francis A.; SUNDBERG, Richard J. *Advanced Organic Chemistry: Part B: Reactions and Synthesis*. 5. ed. New York: Springer, 2007.
- FELTRE, Ricardo. *Química: Química Orgânica*. 6. ed. São Paulo: Moderna, 2004. v. 3.
- MARCH, Jerry; SMITH, Michael B. *March's Advanced Organic Chemistry: Reactions, Mechanisms, and Structure*. 6. ed. Hoboken: John Wiley & Sons, 2007.
- SOLOMONS, T. W. Graham; FRYHLE, Craig B. *Química Orgânica*. 10. ed. Rio de Janeiro: LTC, 2012. v. 1 e 2.
- VOLLHARDT, K. Peter C.; SCHORE, Neil E. *Química Orgânica: Estrutura e Função*. 6. ed. Porto Alegre: Bookman, 2013.
"""

def checar_reais(texto):
    for i, linha in enumerate(texto.split('\n'), 1):
        if 'R$' in linha:
            return False, f"Linha {i}: Encontrado 'R$': {linha}"
    return True, "OK"

def checar_similaridade(questoes):
    textos = [q["enunciado"] for q in questoes]
    max_sim = 0.0
    par_max = ()
    for i in range(len(textos)):
        for j in range(i + 1, len(textos)):
            sim = SequenceMatcher(None, textos[i], textos[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (questoes[i]["id"], questoes[j]["id"], sim)
    return max_sim, par_max

def checar_prefixos(questoes):
    prefixos = []
    for q in questoes:
        palavras = q["enunciado"].strip().split()[:3]
        prefixo = " ".join(palavras).lower()
        prefixos.append(prefixo)
    contagem = Counter(prefixos)
    mais_comum = contagem.most_common(1)[0]
    return mais_comum

def formatar_questao(q):
    linhas = []
    linhas.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
    linhas.append(f"### Questão {q['id'][1:]}")
    linhas.append("")
    linhas.append(q["enunciado"])
    linhas.append("")
    for alt in q["alternativas"]:
        linhas.append(alt)
    linhas.append("")
    linhas.append(f"**Gabarito:** {q['gabarito']}")
    linhas.append("")
    linhas.append(f"**Justificativa:** {q['explicacao']}")
    linhas.append("")
    return "\n".join(linhas)

def construir_documento():
    todas = QUESTOES_BASICAS + QUESTOES_INTERMEDIARIAS + QUESTOES_DIFICEIS
    assert len(todas) == 60, f"Esperado 60 questoes, obtido {len(todas)}"
    
    sim, par = checar_similaridade(todas)
    print(f"Similaridade máxima: {sim*100:.2f}% entre {par[0]} e {par[1]}")
    if sim >= 0.60:
        raise ValueError(f"Similaridade léxica muito alta: {sim*100:.2f}% entre {par[0]} e {par[1]}")
        
    prefixo, qtd = checar_prefixos(todas)
    print(f"Prefixo mais comum: '{prefixo}' ({qtd} ocorrências)")
    if qtd > 6:
        raise ValueError(f"Prefixo de 3 palavras excede 6: '{prefixo}' ({qtd}x)")
        
    for q in QUESTOES_DIFICEIS:
        if "- **Etapa 1:**" not in q["explicacao"] or "- **Etapa 2:**" not in q["explicacao"]:
            raise ValueError(f"Questão difícil {q['id']} sem scaffolding!")

    doc = []
    doc.append(FRONTMATTER.strip())
    doc.append("")
    doc.append("# Lista de Exercícios: Oxirredução na Química Orgânica")
    doc.append("")
    
    doc.append("## Nível Básico")
    doc.append("")
    for q in QUESTOES_BASICAS:
        doc.append(formatar_questao(q))
        
    doc.append("## Nível Intermediário")
    doc.append("")
    for q in QUESTOES_INTERMEDIARIAS:
        doc.append(formatar_questao(q))
        
    doc.append("## Nível Difícil")
    doc.append("")
    for q in QUESTOES_DIFICEIS:
        doc.append(formatar_questao(q))
        
    doc.append(REFERENCIAS_ABNT.strip())
    doc.append("")
    
    conteudo = "\n".join(doc)
    
    ok, msg = checar_reais(conteudo)
    if not ok:
        raise ValueError(msg)
        
    return conteudo

def main():
    print("Iniciando pré-validação pedagógica e sistêmica...")
    conteudo = construir_documento()
    print("Pré-validação APROVADA com sucesso!")
    
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("Rascunho gravado em temp_draft.md. Chamando validador_educamob.py...")
    
    cmd = [sys.executable, "validador_educamob.py", "temp_draft.md", DESTINO_FINAL]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
        
    if res.returncode != 0:
        print(f"[ERRO] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)
        
    print(f"\nCapítulo 14 (3ª Série) homologado com sucesso em: {DESTINO_FINAL}\n")

if __name__ == "__main__":
    main()
