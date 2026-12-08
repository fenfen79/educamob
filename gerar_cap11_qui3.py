# -*- coding: utf-8 -*-
"""
Script de geração e validação automática da Lista de Exercícios - Capítulo 11 (Química 3ª Série)
Tema: Reações de Adição (Alcenos, Alcinos, Dienos, Ciclanos e Carbonilas)
"""

import sys
import subprocess
from difflib import SequenceMatcher
from collections import Counter

# Metadados
FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Reações de Adição Eletrofílica, Adição em Dienos, Ciclanos e Carbonilas"
ebook_fonte: "qui3-c11-obj1-adicao-alcenos-alcinos-markovnikov.md, qui3-c11-obj2-adicao-dienos-ciclanos-carbonila.md"
habilidades:
  - "EM13CNT101"
  - "EM13CNT302"
  - "EM13CNT307"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---
"""

DESTINO_FINAL = "content/medio/3-serie/quimica/cap-11-reacoes-de-adicao/ebooks/reacoes-de-adicao-exercicios.md"

QUESTOES_BASICAS = [
    {
        "id": "q01",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Conceito de Adição Eletrofílica",
        "enunciado": "As reações de adição eletrofílica são processos fundamentais na química dos alcenos e alcinos. Em termos mecânicos, a reatividade dessas moléculas insaturadas frente a reagentes eletrófilos decorre primariamente da:",
        "alternativas": [
            "A) elevada polaridade permanente e momento dipolar nulo das ligações carbono-hidrogênio.",
            "B) presença da nuvem de elétrons pi ($\pi$), exposta e suscetível à atração por espécies deficientes em elétrons.",
            "C) rigidez dos orbitais híbridos $sp^3$ que forçam a aproximação espontânea de espécies aniônicas.",
            "D) baixa entalpia de formação das ligações sigma ($\sigma$) entre carbonos em comparação às ligações pi.",
            "E) blindagem eletrostática exercida pelos hidrogênios vicinais sobre o esqueleto carbônico."
        ],
        "gabarito": "B",
        "explicacao": "A ligação pi ($\pi$) possui densidade eletrônica situada acima e abaixo do plano nodal, apresentando menor sobreposição orbital e estando altamente exposta no espaço. Por isso, comporta-se como uma base de Lewis nucleofílica, atraindo espécies eletrofílicas ávidas por densidade de carga negativa."
    },
    {
        "id": "q02",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Hidrogenação Catalítica",
        "enunciado": "O processo de adição de gás hidrogênio ($\text{H}_2$) a uma ligação dupla de alcenos, conhecido como reação de Sabatier-Senderens, requer o emprego de catalisadores heterogêneos de transição (como $\text{Ni}$, $\text{Pt}$ ou $\text{Pd}$) porque:",
        "alternativas": [
            "A) a molécula de $\text{H}_2$ possui energia de dissociação homolítica de ligação muito elevada, exigindo quimiossorção metálica para enfraquecer a ligação $\text{H}-\text{H}$.",
            "B) o alceno se decompõe termicamente em alcanos voláteis na ausência de superfícies sólidas condutoras.",
            "C) a platina atua como reagente estequiométrico que cede elétrons irreversivelmente para formar carbetos metálicos.",
            "D) a reação sem metal catalisador seria endotérmica com variação de entalpia positiva desfavorável.",
            "E) o hidrogênio molecular no estado gasoso atua exclusivamente como base de Bronsted rígida."
        ],
        "gabarito": "A",
        "explicacao": "A ligação covalente simples $\text{H}-\text{H}$ é extraordinariamente forte ($436\\text{ kJ/mol}$). A adsorção química (quimiossorção) na superfície metálica quebra ou enfraquece a molécula de hidrogênio, permitindo a transferência suave e estéreo-específica dos átomos de hidrogênio para a ligação dupla do alceno."
    },
    {
        "id": "q03",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Halogenação e Teste de Bromo",
        "enunciado": "Em um ensaio laboratorial rotineiro para verificar a presença de insaturações em compostos orgânicos, adiciona-se uma solução de bromo dissolvido em tetracloreto de carbono ($\text{Br}_2 / \text{CCl}_4$). A evidência visual macroscópica inequívoca da ocorrência de uma reação de adição ao alceno consiste na:",
        "alternativas": [
            "A) formação imediata de um precipitado branco leitoso de carbonato de bromo.",
            "B) descoloração rápida da solução castanho-avermelhada de bromo com formação de um composto incolor.",
            "C) liberação vigorosa e efervescente de gás hidrogênio com aquecimento espontâneo.",
            "D) mudança da coloração para azul intenso devido à formação de complexos de transferência de carga.",
            "E) solidificação instantânea do solvente orgânico por polimerização do tetracloreto de carbono."
        ],
        "gabarito": "B",
        "explicacao": "O bromo molecular possui intensa coloração castanho-avermelhada. Ao reagir com a ligação pi do alceno, consome-se o bromo elementar e gera-se um 1,2-di-bromoalcano vicinal incolor, tornando o teste da 'água de bromo' uma das reações analíticas clássicas de identificação de insaturação."
    },
    {
        "id": "q04",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Regra de Markovnikov",
        "enunciado": "Ao se realizar a adição de brometo de hidrogênio ($\text{HBr}$) anidro ao propeno ($\text{CH}_3-\text{CH}=\text{CH}_2$), o produto principal formado segundo a clássica regra de Markovnikov é o:",
        "alternativas": [
            "A) 1-bromopropano.",
            "B) 2-bromopropano.",
            "C) 1,2-dibromopropano.",
            "D) propano.",
            "E) ciclopropano."
        ],
        "gabarito": "B",
        "explicacao": "Pela regra de Markovnikov, o hidrogênio do haleto adiciona-se preferencialmente ao carbono da dupla ligação que já possui o maior número de hidrogênios (o carbono terminal 1), gerando um carbocátion secundário mais estável no carbono 2, que em seguida recebe o íon brometo, originando o 2-bromopropano."
    },
    {
        "id": "q05",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Efeito Anti-Markovnikov (Kharasch)",
        "enunciado": "A inversão da regiosseletividade convencional na adição de brometo de hidrogênio a alcenos, gerando preferencialmente o produto anti-Markovnikov (como o 1-bromopropano a partir do propeno), ocorre quando a reação é conduzida na presença explícita de:",
        "alternativas": [
            "A) ácidos de Lewis fortes, tais como $\\text{AlCl}_3$ ou $\\text{FeCl}_3$.",
            "B) peróxidos orgânicos (como o peróxido de benzoíla) sob aquecimento ou irradiação luminosa.",
            "C) bases fortes desidratantes, como hidróxido de potássio em etanol.",
            "D) catalisadores metálicos de platina pura dispersa em meio tamponado.",
            "E) gás nitrogênio sob alta pressão estática e ausência absoluta de radicais."
        ],
        "gabarito": "B",
        "explicacao": "Na presença de peróxidos orgânicos ($\text{R}-\text{O}-\text{O}-\text{R}$), o mecanismo de adição do $\text{HBr}$ deixa de ser iônico e passa a ser radicalar em cadeia (Efeito Kharasch). O radical bromo ataca primeiro o carbono menos substituído para gerar o radical livre de carbono mais estável."
    },
    {
        "id": "q06",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Hidratação de Alcenos",
        "enunciado": "A hidratação eletrofílica de alcenos em meio aquoso ácido ($\text{H}_2\text{O} / \text{H}_2\text{SO}_4$) é uma rota sintética para a preparação de álcoois. Ao se hidratar o 2-metilpropeno sob catálise ácida, obtém-se predominantemente o:",
        "alternativas": [
            "A) 2-metilpropan-1-ol (álcool isobutílico).",
            "B) 2-metilpropan-2-ol (álcool terc-butílico).",
            "C) butan-1-ol.",
            "D) butan-2-ol.",
            "E) éter dietílico."
        ],
        "gabarito": "B",
        "explicacao": "O próton $\text{H}^+$ liga-se ao carbono metilênico terminal ($\text{CH}_2$), formando o carbocátion terciário terc-butila $[\text{CH}_3)_3\text{C}^+]$, que é altamente estável. O ataque subsequente da molécula de água seguido de desprotonação gera o 2-metilpropan-2-ol."
    },
    {
        "id": "q07",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição em Alcinos",
        "enunciado": "Considere a adição de halogênio ao etino (acetileno, $\text{HC}\equiv\text{CH}$). Ao se tratar 1 mol de etino com 2 mols de gás cloro ($\text{Cl}_2$) sob condições reacionais adequadas, o produto final completamente saturado obtido é o:",
        "alternativas": [
            "A) 1,2-dicloroeteno.",
            "B) 1,1,2,2-tetracloroetano.",
            "C) 1,1-dicloroetano.",
            "D) cloroetano.",
            "E) hexacloroetano."
        ],
        "gabarito": "B",
        "explicacao": "Cada ligação pi da tripla ligação consome 1 mol de $\text{Cl}_2$. A primeira adição consome 1 mol de $\text{Cl}_2$ gerando 1,2-dicloroeteno; a segunda adição consome o segundo mol de $\text{Cl}_2$, saturando a molécula e formando o 1,1,2,2-tetracloroetano."
    },
    {
        "id": "q08",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Tautomeria na Hidratação de Alcinos",
        "enunciado": "A hidratação catalisada por íons mercúrio ($\text{Hg}^{2+}$) e ácido sulfúrico do etino ($\text{HC}\equiv\text{CH}$) não isola um álcool vinílico estável, mas sim um composto carbonilado. Isso decorre do fenômeno de:",
        "alternativas": [
            "A) condensação aldólica cruzada irreversível.",
            "B) tautomeria ceto-enólica rápida, na qual o enol instável converte-se em etanal (acetaldeído).",
            "C) eliminação bimolecular forçada com formação de gás metano.",
            "D) isomerização cis-trans impedida pela linearidade do alcinol.",
            "E) polimerização em rede tridimensional com quebra de ligações C-H."
        ],
        "gabarito": "B",
        "explicacao": "A adição de água ao etino forma inicialmente o etenol ($\text{CH}_2=\text{CH}-\text{OH}$), que é um enol instável. Por tautomeria ceto-enólica, a dupla ligação migra para o oxigênio e o hidrogênio transfere-se para o carbono, estabelecendo o equilíbrio fortemente deslocado para o etanal (aldeído acético)."
    },
    {
        "id": "q09",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Teoria das Tensões de Baeyer em Ciclanos",
        "enunciado": "De acordo com a clássica Teoria das Tensões de Anel proposta por Adolf von Baeyer, o ciclopropano apresenta acentuada reatividade química e propensão a reações de adição com abertura de anel devido ao fato de:",
        "alternativas": [
            "A) seus ângulos internos de ligação de $60^\circ$ desviarem-se severamente do ângulo tetraédrico ideal de $109^\circ 28'$.",
            "B) possuir orbitais híbridos puramente $sp$ com geometria planar que repelem os núcleos de hidrogênio.",
            "C) não conter átomos de hidrogênio vicinais suficientes para estabilizar hiperconjugação.",
            "D) apresentar ressonância aromática destrutiva entre as três ligações sigma tensionadas.",
            "E) existir exclusivamente em conformação de barco torcido de alta energia rotacional."
        ],
        "gabarito": "A",
        "explicacao": "No ciclopropano, os três átomos de carbono formam um triângulo equilátero com ângulos de ligação de $60^\circ$. Esse valor impõe enorme tensão angular em relação ao arranjo tetraédrico ótimo ($109^\circ 28'$), enfraquecendo as ligações 'em banana' e tornando o anel suscetível à abertura por adição."
    },
    {
        "id": "q10",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Estabilidade do Ciclo-hexano",
        "enunciado": "Diferentemente do ciclopropano e do ciclobutano, o ciclo-hexano não sofre reações de adição com abertura de anel sob condições brandas, comportando-se como um alcano comum que reage por substituição. Essa estabilidade singular é explicada pelo fato de:",
        "alternativas": [
            "A) seu anel adotar conformações não planares (como a conformação em cadeira) isentas de tensão angular e com conformações escalonadas.",
            "B) sua estrutura ser rigorosamente coplanar com ângulos internos fixos de $120^\circ$.",
            "C) possuir elétrons pi delocalizados que conferem aromaticidade intrínseca de Hückel.",
            "D) repelir eletrófilos pela ausência total de elétrons sigma de valência.",
            "E) formar pontes de hidrogênio intramoleculares entre os átomos de carbono opostos."
        ],
        "gabarito": "A",
        "explicacao": "O anel de seis membros do ciclo-hexano não é plano; ele dobra-se na conformação de 'cadeira', na qual todos os ângulos de ligação $\text{C}-\text{C}-\text{C}$ atingem perfeitamente $109{,}5^\circ$ e todas as ligações $\text{C}-\text{H}$ adjacentes ficam escalonadas, eliminando quase totalmente tensões angulares e torsionais."
    },
    {
        "id": "q11",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição de Halogênio ao Benzeno",
        "enunciado": "Embora o anel benzênico reaja tipicamente por substituição eletrofílica aromática para manter sua estabilidade de ressonância, ele pode ser forçado a sofrer reação de adição de gás cloro ($\text{Cl}_2$) quando submetido a:",
        "alternativas": [
            "A) catálise por cloreto de ferro(III) a frio no escuro.",
            "B) irradiação com radiação ultravioleta intensa ou aquecimento enérgico sob condições radicalares.",
            "C) meio aquoso fortemente básico contendo bicarbonato de sódio.",
            "D) presença de catalisadores ácidos de Lewis solúveis em tetracloreto.",
            "E) compressão hidrostática em solvente aprótico polar na ausência de luz."
        ],
        "gabarito": "B",
        "explicacao": "Sob radiação ultravioleta ($\text{UV}$) e condições drásticas, a molécula de cloro sofre clivagem homolítica gerando radicais cloro que atacam o anel benzênico por mecanismo radicalar de adição, rompendo o sexteto aromático e formando o 1,2,3,4,5,6-hexaclorociclo-hexano (BHC/lindano)."
    },
    {
        "id": "q12",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição Nucleofílica à Carbonila",
        "enunciado": "A carbonila ($\text{C}=\text{O}$) de aldeídos e cetonas sofre preferencialmente reações de adição nucleofílica em vez de adição eletrofílica porque:",
        "alternativas": [
            "A) o oxigênio é menos eletronegativo que o carbono, acumulando densidade de carga positiva.",
            "B) a acentuada polarização da ligação dupla ($\text{C}^{\delta+}=\text{O}^{\delta-}$) confere ao átomo de carbono forte caráter eletrofílico.",
            "C) a ligação dupla $\text{C}=\text{O}$ possui elétrons pi exclusivamente não ligantes que repelem ânions.",
            "D) o carbono carbonílico possui orbitais $d$ vazios acessíveis em temperatura ambiente.",
            "E) os hidrogênios ligados à carbonila atuam como excelentes grupos abandonadores imediatos."
        ],
        "gabarito": "B",
        "explicacao": "Devido à elevada eletronegatividade do oxigênio, a ligação $\text{C}=\text{O}$ é fortemente polarizada, deixando o átomo de carbono com densidade de carga positiva ($\delta+$). Assim, o ataque inicial é promovido por reagentes ricos em elétrons (nucleófilos), caracterizando uma adição nucleofílica."
    },
    {
        "id": "q13",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Formação de Cianidrinas",
        "enunciado": "A reação entre o propanal ($\text{CH}_3-\text{CH}_2-\text{CHO}$) e o cianeto de hidrogênio ($\text{HCN}$) na presença de uma quantidade catalítica de base produz um composto pertencente à classe das:",
        "alternativas": [
            "A) amidas secundárias substituídas.",
            "B) cianidrinas ($\alpha$-hidroxinitrilas).",
            "C) oximas aromáticas.",
            "D) iminas cíclicas tensionadas.",
            "E) anidridos carboxílicos mistos."
        ],
        "gabarito": "B",
        "explicacao": "O íon cianeto ($\text{CN}^-$) ataca nucleofilicamente o carbono carbonílico do aldeído e, em seguida, o oxigênio protona-se, gerando um composto contendo um grupo hidroxila ($-\text{OH}$) e um grupo nitrila ($-\text{CN}$) no mesmo átomo de carbono, classificado como cianidrina."
    },
    {
        "id": "q14",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Reagente de Grignard com Metanal",
        "enunciado": "Quando o reagente organometálico brometo de metilmagnésio ($\text{CH}_3\text{MgBr}$) é adicionado ao metanal (formaldeído, $\text{HCHO}$), seguido de hidrólise em meio aquoso ácido, obtém-se como produto orgânico principal um:",
        "alternativas": [
            "A) álcool terciário ramificado.",
            "B) álcool primário contendo dois carbonos (etanol).",
            "C) álcool secundário aromático.",
            "D) éter assimétrico saturado.",
            "E) ácido carboxílico linear."
        ],
        "gabarito": "B",
        "explicacao": "A adição de reagentes de Grignard ao formaldeído ($\text{HCHO}$) sempre fornece álcoois primários com um átomo de carbono a mais do que o radical do reagente de Grignard. A reação de $\text{CH}_3\text{MgBr}$ com $\text{HCHO}$ resulta na formação do etanol ($\text{CH}_3-\text{CH}_2\text{OH}$)."
    },
    {
        "id": "q15",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Reagente de Grignard com Cetonas",
        "enunciado": "A reação entre o cloreto de etilmagnésio ($\text{CH}_3-\text{CH}_2\text{MgCl}$) e a propanona (acetona, $\text{CH}_3-\text{CO}-\text{CH}_3$), após tratamento com água acidulada, conduz à formação preferencial de um:",
        "alternativas": [
            "A) álcool primário de cadeia ramificada.",
            "B) álcool terciário, especificamente o 2-metilbutan-2-ol.",
            "C) aldeído pentílico de cadeia normal.",
            "D) éster metílico saturado.",
            "E) hidrocarboneto alceno cíclico."
        ],
        "gabarito": "B",
        "explicacao": "A adição nucleofílica de reagentes de Grignard a cetonas fornece invariavelmente álcoois terciários. O grupo etila liga-se ao carbono central da acetona, formando após hidrólise o 2-metilbutan-2-ol."
    },
    {
        "id": "q16",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição de Água a Alcenos Cíclicos",
        "enunciado": "Ao se submeter o 1-metilciclopenteno à reação de hidratação catalisada por ácido sulfúrico aquoso diluído, o produto orgânico majoritário isolado é o:",
        "alternativas": [
            "A) 2-metilciclopentanol.",
            "B) 1-metilciclopentanol.",
            "C) ciclo-hexanol por expansão de anel exposta.",
            "D) ciclopentilmetanol.",
            "E) 1-metilciclopentano."
        ],
        "gabarito": "B",
        "explicacao": "Segundo a regra de Markovnikov, o próton $\text{H}^+$ liga-se ao carbono da dupla que contém hidrogênio (o carbono 2 do anel), gerando o carbocátion terciário mais estável no carbono 1 (que porta a metila). A água ataca essa posição terciária formando o 1-metilciclopentanol."
    },
    {
        "id": "q17",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Hidrogenação Industrial e Gordura Trans",
        "enunciado": "Na indústria de alimentos, óleos vegetais líquidos ricos em ácidos graxos poli-insaturados cis são submetidos à hidrogenação catalítica parcial. Um efeito colateral comum dessa tecnologia que tem motivado alertas sanitários é a:",
        "alternativas": [
            "A) polimerização explosiva dos triacilgliceróis gerando fibras celulósicas indigeríveis.",
            "B) isomerização posicional e geométrica das ligações duplas residuais, gerando ácidos graxos trans nocivos à saúde cardiovascular.",
            "C) conversão quantitativa de todas as cadeias carbônicas em benzeno volátil.",
            "D) precipitação de cristais metálicos tóxicos de níquel dissolvidos na fase aquosa celular.",
            "E) redução total das carbonilas de éster a alcanos voláteis de odor pungente."
        ],
        "gabarito": "B",
        "explicacao": "Durante a hidrogenação parcial em superfície metálica, a dessorção incompleta de intermediários insaturados pode promover a rotação da ligação carbono-carbono e a re-eliminação de hidrogênio, convertendo ligações duplas naturais de configuração cis na forma geométrica trans, de conformação linear aterogênica."
    },
    {
        "id": "q18",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição de Halogênio em Ciclopropano",
        "enunciado": "Embora os alcanos de cadeia aberta não reajam com bromo no escuro, o ciclopropano reage com solução de $\text{Br}_2$ mesmo sem incidência de radiação UV, sofrendo abertura de anel. O produto formado nessa reação é o:",
        "alternativas": [
            "A) bromociclopropano com liberação de gás hidrogênio.",
            "B) 1,3-dibromopropano com descoloração da solução de bromo.",
            "C) 1,2-dibromopropano por migração de hidreto.",
            "D) 2-bromopropano por redução com solvente.",
            "E) bromoetano e brometo de metila por clivagem múltipla."
        ],
        "gabarito": "B",
        "explicacao": "A grande tensão angular no anel de três membros enfraquece a ligação carbono-carbono. A reação com bromo rompe uma ligação $\text{C}-\text{C}$ do anel, adicionando um átomo de bromo em cada extremidade da cadeia carbônica aberta de três carbonos, resultando no 1,3-dibromopropano."
    },
    {
        "id": "q19",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição de Álcóois a Aldeídos (Hemiacetais)",
        "enunciado": "A reação reversível entre 1 mol de um aldeído e 1 mol de um monoálcool anidro sob catálise ácida produz um composto funcional misto denominado:",
        "alternativas": [
            "A) hemiacetal, que possui um grupo hidroxila ($-\\text{OH}$) e um grupo alcoxila ($-\\text{OR}$) ligados ao mesmo átomo de carbono.",
            "B) acetal estável, contendo dois grupos carboxilato simétricos.",
            "C) anidrido acético desidratado.",
            "D) éster carboxílico aromático ramificado.",
            "E) cetoxima secundária fosforilada."
        ],
        "gabarito": "A",
        "explicacao": "A adição nucleofílica da hidroxila de um álcool à carbonila protonada de um aldeído leva inicialmente à formação de um hemiacetal, espécie que contém no mesmo átomo de carbono uma hidroxila ($-\text{OH}$) e um grupo éter/alcoxila ($-\text{OR}$)."
    },
    {
        "id": "q20",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição em Dienos Conjugados",
        "enunciado": "Ao se tratar o buta-1,3-dieno com apenas 1 mol de gás cloro ($\text{Cl}_2$), formam-se dois produtos de adição isoméricos monoinsaturados. Esse comportamento particular decorre do fato de que:",
        "alternativas": [
            "A) as duas duplas ligações encontram-se isoladas por três carbonos saturados intervenientes.",
            "B) o ataque eletrofílico no dieno conjugado forma um intermediário carbocátion alílico estabilizado por ressonância entre dois carbonos distintos.",
            "C) o cloro molecular ataca preferencialmente as ligações simples $\text{C}-\text{C}$ por efeito estéreo.",
            "D) o buta-1,3-dieno se converte espontaneamente em ciclobuteno antes de reagir com halogênio.",
            "E) um dos átomos de cloro sofre fissão nuclear espontânea durante a transferência eletrônica."
        ],
        "gabarito": "B",
        "explicacao": "O ataque do eletrófilo a uma das extremidades do sistema conjugado gera um carbocátion alílico, cuja carga positiva é delocalizada por ressonância entre o carbono 2 e o carbono 4, permitindo o ataque nucleofílico em ambas as posições (adição 1,2 e adição 1,4)."
    }
]

QUESTOES_INTERMEDIARIAS = [
    {
        "id": "q21",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Mecanismo da Halogenação e Íon Bromônio",
        "enunciado": "A halogenação de alcenos por bromo molecular em tetracloreto de carbono procede com rigorosa estereosseletividade trans (anti-adição). Ao reagir ciclopenteno com bromo líquido ($\text{Br}_2 / \text{CCl}_4$), obtém-se quase que exclusivamente o trans-1,2-dibromociclopentano. Essa anti-estereosseletividade é explicada mecanicamente pela:",
        "alternativas": [
            "A) formação inicial de um carbocátion aberto livre que rotaciona rapidamente antes do ataque do brometo.",
            "B) formação de um intermediário íon bromônio cíclico de três membros, que bloqueia estericamente uma das faces e força o segundo íon brometo a atacar pela face oposta.",
            "C) inserção simultânea e frontal dos dois átomos de bromo em uma única etapa concertada cis.",
            "D) adsorção eletrostática do solvente apolar na face inferior impedindo o ataque trans.",
            "E) ocorrência de uma reação de substituição de radicais livres ativada pelo anel de cinco membros."
        ],
        "gabarito": "B",
        "explicacao": "O ataque inicial da ligação pi ao bromo expulsa um brometo e forma o íon bromônio cíclico rígido sobre uma das faces da molécula. O íon brometo remanescente ($\text{Br}^-$) sofre forte repulsão estérica e eletrônica por essa face, sendo compelido a atacar o carbono pela face oposta (ataque pela retaguarda, tipo $S_N2$), resultando estritamente na conformação trans."
    },
    {
        "id": "q22",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Formação de Haloidrina",
        "enunciado": "Quando o propeno é tratado com água de bromo ($\text{Br}_2$ dissolvido em excesso de água), o produto orgânico majoritário obtido não é o 1,2-dibromopropano, mas sim a 1-bromopropan-2-ol (uma haloidrina). Esse desfecho cinético e regiosseletivo é justificado porque:",
        "alternativas": [
            "A) a molécula de água atua como eletrófilo atacando a ligação pi antes de qualquer interação com o bromo.",
            "B) a água, presente em enorme excesso como solvente, ataca nucleofilicamente o átomo de carbono secundário mais substituído do íon bromônio intermediário.",
            "C) o íon brometo é insolúvel no meio aquoso e precipita como brometo elementar.",
            "D) o próton hidroxila oxida o alceno diretamente a ácido carboxílico linear.",
            "E) a constante dielétrica da água inverte a eletronegatividade do oxigênio e do bromo."
        ],
        "gabarito": "B",
        "explicacao": "Na formação de haloidrina, o bromo forma o íon bromônio cíclico. Como a água está em concentração molar muitíssimo superior à do íon $\text{Br}^-$ liberado, ela atua como o nucleófilo preponderante. No íon bromônio assimétrico, o carbono mais substituído (secundário) suporta maior densidade de carga positiva parcial, sofrendo o ataque preferencial da água, gerando a 1-bromopropan-2-ol após desprotonação."
    },
    {
        "id": "q23",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Rearranjo de Carbocátions em Adições",
        "enunciado": "Ao se efetuar a adição eletrofílica de cloreto de hidrogênio ($\text{HCl}$) ao 3,3-dimetilbut-1-eno, observa-se a formação surpreendente de uma quantidade expressiva de 2-cloro-2,3-dimetilbutano além do produto esperado de adição direta. A ocorrência desse composto rearranjado comprova que:",
        "alternativas": [
            "A) o cloro sofreu adição anti-Markovnikov catalisada por traços de oxigênio gasoso.",
            "B) o carbocátion secundário formado inicialmente sofreu rearranjo intramolecular por transposição 1,2 de grupo metila para se converter em um carbocátion terciário mais estável.",
            "C) a reação operou estritamente via mecanismo concertado de quatro centros sem qualquer espécie iônica livre.",
            "D) o alceno sofreu clivagem oxidativa com quebra de ligação sigma carbono-carbono seguida de esterificação.",
            "E) as duas metilas vicinais se dissociaram como radicais metila gasosos em equilíbrio."
        ],
        "gabarito": "B",
        "explicacao": "O próton $\text{H}^+$ liga-se ao carbono 1, gerando o carbocátion secundário no carbono 2 $[(\text{CH}_3)_3\text{C}-\text{CH}^+-\text{CH}_3]$. Esse intermediário secundário sofre rápida transposição 1,2 de metila (rearranjo de Wagner-Meerwein), transferindo um grupo $\text{CH}_3^-$ adjacente para gerar o carbocátion terciário $[(\text{CH}_3)_2\text{C}^+-\text{CH}(\text{CH}_3)_2]$, muito mais estável, que ao capturar o $\text{Cl}^-$ resulta no 2-cloro-2,3-dimetilbutano."
    },
    {
        "id": "q24",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Regra de Kharasch e Mecanismo Radicalar",
        "enunciado": "O efeito peróxido (adição anti-Markovnikov) é amplamente documentado e eficiente quando se utiliza o brometo de hidrogênio ($\text{HBr}$), mas falha e não opera para o cloreto de hidrogênio ($\text{HCl}$) nem para o iodeto de hidrogênio ($\text{HI}$). A explicação termodinâmica para essa especificidade exclusiva do $\text{HBr}$ reside no fato de que:",
        "alternativas": [
            "A) no caso do $\text{HCl}$ a etapa de abstração de hidrogênio é termoneutra e no caso do $\text{HI}$ não há orbitais disponíveis.",
            "B) ambas as etapas de propagação radicalar da cadeia são exotérmicas apenas para o $\text{HBr}$; para o $\text{HCl}$ a quebra homolítica da ligação $\text{H}-\text{Cl}$ é excessivamente endotérmica e para o $\text{HI}$ a adição do radical iodo é endotérmica.",
            "C) o iodo atua como oxidante forte que destrói o solvente impedindo a propagação.",
            "D) o cloro elementar é incapaz de formar radicais livres mesmo na presença de peróxidos.",
            "E) o cloreto de hidrogênio se solidifica imediatamente na presença de peróxidos orgânicos."
        ],
        "gabarito": "B",
        "explicacao": "No mecanismo em cadeia com peróxidos, ocorrem duas etapas de propagação: a adição do radical halogênio à dupla ligação e a abstração de hidrogênio de outra molécula de $\text{HX}$. Para o $\text{HCl}$, a ligação $\text{H}-\text{Cl}$ é muito forte ($431\\text{ kJ/mol}$), tornando a abstração endotérmica. Para o $\text{HI}$, a ligação $\text{C}-\text{I}$ formada é fraca, tornando a adição do radical iodo endotérmica. Somente com o $\text{HBr}$ ambas as etapas são exotérmicas e termodinamicamente favoráveis."
    },
    {
        "id": "q25",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Controle Cinético vs Termodinâmico em Dienos",
        "enunciado": "Ao se investigar a adição de 1 mol de $\text{HBr}$ ao buta-1,3-dieno a $-80^\circ\text{C}$, constata-se a formação de cerca de $80\%$ de 3-bromobut-1-eno (aduto 1,2). Entretanto, quando a mesma mistura é aquecida a $+40^\circ\text{C}$, o produto majoritário passa a ser o 1-bromobut-2-eno (aduto 1,4 com cerca de $80\%$). Esse fenômeno ilustra perfeitamente que:",
        "alternativas": [
            "A) o produto 1,2 é o produto termodinâmico de menor energia e o produto 1,4 é o cinético formado mais rápido.",
            "B) a $-80^\circ\text{C}$ a reação está sob controle cinético (menor barreira de ativação por proximidade de carga), enquanto a $+40^\circ\text{C}$ opera sob controle termodinâmico (aduto 1,4 possui dupla interna dissubstituída mais estável).",
            "C) a alta temperatura o bromo se vaporiza e força a migração homolítica da insaturação.",
            "D) em temperaturas criogênicas o bromo se liga exclusivamente por pontes de hidrogênio à molécula.",
            "E) o aquecimento a $+40^\circ\text{C}$ inverte a hibridização de todos os carbonos para orbitais $sp$ lineares."
        ],
        "gabarito": "B",
        "explicacao": "A $-80^\circ\text{C}$, o produto 1,2 forma-se mais rápido devido à menor barreira de energia de ativação decorrente do efeito de proximidade do ânion brometo ao carbono 2 recém-protonado (controle cinético). A $+40^\circ\text{C}$, as moléculas possuem energia suficiente para estabelecer equilíbrio reversível; prevalece o produto 1,4, cuja ligação dupla remanescente é interna e dissubstituída, sendo termodinamicamente mais estável."
    },
    {
        "id": "q26",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Reatividade Relativa de Ciclanos frente a HX",
        "enunciado": "Ao se borbulhar iodeto de hidrogênio gasoso ($\text{HI}$) em frascos contendo ciclopropano, ciclopentano e ciclo-hexano, observa-se que apenas o frasco contendo ciclopropano sofre reação rápida de abertura de anel, formando 1-iodopropano. O ciclopentano e o ciclo-hexano permanecem inalterados. Esse comportamento diferencial baseia-se no fato de que:",
        "alternativas": [
            "A) os anéis de 5 e 6 membros possuem barreira estérica que impede o contato físico com a molécula de haleto.",
            "B) a colossal tensão angular no anel de três membros enfraquece as sobreposições orbitais, conferindo reatividade semelhante à de ligações pi, ausente nos anéis de 5 e 6 membros livres de tensão.",
            "C) o ciclopropano possui densidade de carga negativa líquida em seus carbonos terciários.",
            "D) os ciclos maiores contêm menor número de hidrogênios secundários por unidade de massa.",
            "E) o anel de seis membros reage exclusivamente por hidrólise ácida com cisão bimolecular."
        ],
        "gabarito": "B",
        "explicacao": "Com ângulos de $60^\circ$, o ciclopropano possui ligações $\text{C}-\text{C}$ 'encurvadas' (ligações em banana) com grande caráter p externo e enorme tensão de Baeyer, comportando-se quimicamente como alceno frente a eletrófilos fortes como o $\text{HI}$. Já o ciclopentano ($108^\circ$) e o ciclo-hexano ($109{,}5^\circ$ na cadeira) têm tensão angular nula ou residual, sendo inertes à adição de $\text{HI}$."
    },
    {
        "id": "q27",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Adição de Álcoois a Cetonas e Acetais Cíclicos",
        "enunciado": "Na síntese orgânica de fármacos e produtos naturais, a reação entre uma cetona e etan-1,2-diol (etilenoglicol, $\text{HO}-\text{CH}_2-\text{CH}_2-\text{OH}$) na presença de ácido p-toluenossulfônico com remoção contínua de água é amplamente empregada para:",
        "alternativas": [
            "A) oxidar a cetona a ácido dicarboxílico correspondente.",
            "B) formar um 1,3-dioxolano (acetal cíclico), atuando como grupo protetor inerte contra agentes redutores e bases fortes.",
            "C) polimerizar o diol gerando poliésteres termoplásticos condutores.",
            "D) clivar a ligação carbonila liberando formaldeído gasoso tóxico.",
            "E) converter a cetona em um haleto de acila ativado."
        ],
        "gabarito": "B",
        "explicacao": "A condensação de cetonas com dióis vicinais como o etilenoglicol forma acetais cíclicos de 5 membros (1,3-dioxolanos). Esses compostos são altamente estáveis em meios fortemente básicos, nucleofílicos ou redutores (como com $\text{LiAlH}_4$ ou reagentes de Grignard), servindo classicamente como grupos protetores para a função carbonila."
    },
    {
        "id": "q28",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Reagentes de Grignard com Ésteres",
        "enunciado": "A reação entre o etanoato de etila ($\text{CH}_3-\text{COO}-\text{CH}_2\text{CH}_3$) e 2 mols de brometo de fenilmagnésio ($\text{C}_6\text{H}_5\text{MgBr}$), seguida de acidificação final em água, produz como composto orgânico principal:",
        "alternativas": [
            "A) 1,1-difeniletanol (um álcool terciário).",
            "B) acetofenona isolada como produto final estável.",
            "C) fenol e acetato de metila.",
            "D) ácido benzoico e álcool etílico.",
            "E) 1,2-difeniletano."
        ],
        "gabarito": "A",
        "explicacao": "Os ésteres reagem com dois equivalentes molares de reagente de Grignard. O primeiro equivalente ataca a carbonila do éster promovendo uma adição nucleofílica seguida da eliminação do grupo etóxido, gerando acetofenona ($\text{CH}_3-\text{CO}-\text{C}_6\text{H}_5$). Como a acetofenona é mais eletrofílica que o éster original, ela consome imediatamente o segundo mol de $\text{C}_6\text{H}_5\text{MgBr}$, fornecendo, após hidrólise, o 1,1-difeniletanol."
    },
    {
        "id": "q29",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Hidratação de Alcinos Não Terminais",
        "enunciado": "A hidratação catalítica de alcinos não terminais assimétricos, como o pent-2-ino ($\text{CH}_3-\text{C}\equiv\text{C}-\text{CH}_2-\text{CH}_3$), em meio sulfúrico com sulfato de mercúrio(II), fornece como resultado:",
        "alternativas": [
            "A) exclusivamente a pentan-2-ona com $100\%$ de rendimento.",
            "B) uma mistura equimolar dos isômeros pentan-2-ona e pentan-3-ona.",
            "C) pentanal puro por adição estritamente anti-Markovnikov.",
            "D) ácido pentanoico e metanol por quebra oxidativa da tripla ligação.",
            "E) ciclopentanona por ciclização intramolecular espontânea."
        ],
        "gabarito": "B",
        "explicacao": "No pent-2-ino, os dois átomos de carbono da ligação tripla são internos e dissubstituídos, apresentando ambientes eletrônicos e impedimentos estéricos muito semelhantes (nenhum carbono porta hidrogênio). Portanto, o ataque eletrofílico ocorre sem discriminação marcante entre os carbonos 2 e 3, gerando após tautomeria ceto-enólica uma mistura de pentan-2-ona e pentan-3-ona."
    },
    {
        "id": "q30",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Oximercuriação-Desmercuriação",
        "enunciado": "A sequência reacional de oximercuriação-desmercuriação (tratamento de alceno com acetato de mercúrio(II) em $\text{THF}/\text{H}_2\text{O}$ seguido de redução com $\text{NaBH}_4$) é uma alternativa superior à hidratação convencional com ácido sulfúrico porque:",
        "alternativas": [
            "A) inverte a regiosseletividade para anti-Markovnikov sem necessitar de peróxidos.",
            "B) fornece o álcool de Markovnikov com excelentes rendimentos sem que ocorra nenhum rearranjo esquelético de carbocátion.",
            "C) polimeriza o alceno em borrachas sintéticas termofixas de alto peso molecular.",
            "D) converte alcenos diretamente em cetonas conjugadas sem formação de intermediários oxigenados.",
            "E) dispensa o uso de qualquer agente redutor subsequente na fase final."
        ],
        "gabarito": "B",
        "explicacao": "Na oximercuriação, o ataque do alceno ao íon mercúrico forma um intermediário cíclico estável (íon mercurínio), análogo ao íon bromônio. Isso impede a existência de um carbocátion aberto livre, eliminando rearranjos de hidreto ou metila e garantindo regiosseletividade estrita de Markovnikov para a hidratação."
    },
    {
        "id": "q31",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Hidroboração-Oxidação de Alcenos",
        "enunciado": "O procedimento de hidroboração-oxidação (tratamento de um alceno com diborano $\text{BH}_3\cdot\text{THF}$ seguido de oxidação com peróxido de hidrogênio em meio básico, $\text{H}_2\text{O}_2 / \text{NaOH}$) destaca-se na síntese orgânica moderna por conferir:",
        "alternativas": [
            "A) adição estéreo-específica anti com regiosseletividade de Markovnikov para o grupo hidroxila.",
            "B) adição estéreo-específica sin (cis) com regiosseletividade global anti-Markovnikov, convertendo alcenos terminais em álcoois primários.",
            "C) substituição radicalar nos carbonos alílicos saturados com preservação integral da dupla ligação.",
            "D) clivagem oxidativa total gerando dois fragmentos de ácidos carboxílicos de cadeias menores.",
            "E) redução direta da ligação dupla para alcano sem incorporação de nenhum átomo de oxigênio."
        ],
        "gabarito": "B",
        "explicacao": "Na hidroboração, o átomo de boro ($\text{B}$) liga-se ao carbono menos impedido estericamente (menos substituído) e o hidrogênio liga-se ao mesmo tempo pela mesma face (adição sin concertada de quatro centros). A oxidação subsequente substitui o boro por uma hidroxila ($-\text{OH}$) com retenção de configuração, resultando no álcool anti-Markovnikov."
    },
    {
        "id": "q32",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Reatividade de Aldeídos vs Cetonas",
        "enunciado": "Ao comparar a velocidade relativa de adição nucleofílica entre o propanal e a propanona frente ao mesmo nucleófilo (como o íon cianeto, $\text{CN}^-$), constata-se que o propanal reage consideravelmente mais rápido. Os dois fatores físico-químicos determinantes para essa maior reatividade do aldeído são:",
        "alternativas": [
            "A) maior impedimento estérico do aldeído e menor densidade de carga no oxigênio.",
            "B) menor impedimento estérico ao redor do carbono carbonílico e maior caráter eletrofílico decorrente da presença de apenas um grupo alquila doador de elétrons por efeito indutivo.",
            "C) incapacidade das cetonas de realizarem tautomeria em meio ácido aquoso diluído.",
            "D) presença de orbitais moleculares antiligantes preenchidos no carbono de aldeídos.",
            "E) menor solubilidade do aldeído que favorece colisões efetivas na interface líquida."
        ],
        "gabarito": "B",
        "explicacao": "Primeiro, o fator estérico: o aldeído tem apenas um grupo alquila e um hidrogênio pequeno ligado à carbonila, facilitando a aproximação do nucleófilo. Segundo, o fator eletrônico: a cetona possui dois grupos alquila doadores de elétrons por efeito indutivo ($+I$), que neutralizam parcialmente a carga positiva parcial do carbono carbonílico, tornando-o menos eletrofílico que o aldeído."
    },
    {
        "id": "q33",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Reação de Diels-Alder (Cicloadição)",
        "enunciado": "A cicloadição $[4+2]$ concertada de Diels-Alder ocorre entre um dieno conjugado e um alceno ativado denominado dienófilo. Para que a reação ocorra com êxito e altas velocidades, o dieno conjugado deve obrigatoriamente ser capaz de adotar a conformação:",
        "alternativas": [
            "A) s-trans estendida planar com ângulo de torção de $180^\circ$.",
            "B) s-cis coplanar, na qual as duas duplas ligações apontam para o mesmo lado da ligação simples central.",
            "C) conformação anti-periplonar helicoidal com eixos ortogonais.",
            "D) conformação em barco torcido desprovida de elétrons pi sobrepostos.",
            "E) arranjo perpendicular alênico tridimensional rígido."
        ],
        "gabarito": "B",
        "explicacao": "Na reação de Diels-Alder, os carbonos 1 e 4 do dieno devem aproximar-se simultaneamente dos dois carbonos do dienófilo em um estado de transição cíclico de seis membros. Essa sobreposição concertada de orbitais $\text{p}$ só é geometricamente possível se o dieno estiver na conformação s-cis (cisoid)."
    },
    {
        "id": "q34",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Adição de Bissulfito de Sódio",
        "enunciado": "O tratamento de aldeídos ou metilcetonas com uma solução aquosa concentrada saturada de bissulfito de sódio ($\text{NaHSO}_3$) resulta na precipitação de sólidos cristalinos brancos. Esse processo é amplamente empregado em laboratório para:",
        "alternativas": [
            "A) desidratação intermolecular violenta para formar éteres inflamáveis.",
            "B) separação, purificação e isolamento de compostos carbonilados de misturas orgânicas complexas via aduto bissulfítico cristalino reversível.",
            "C) redução total da carbonila a hidrocarbonetos alcanos desoxigenados.",
            "D) cloração quantitativa dos carbonos alifáticos saturados terminais.",
            "E) detecção de aminoácidos sulfurados em matrizes biológicas."
        ],
        "gabarito": "B",
        "explicacao": "O íon bissulfito adiciona-se nucleofilicamente ao carbono da carbonila formando um sal cristalino pouco solúvel (o aduto bissulfítico). Esse sólido pode ser filtrado e lavado para purificação e, posteriormente, a adição de ácido ou base regenera o aldeído ou a cetona pura original com excelente recuperação."
    },
    {
        "id": "q35",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Adição em Alcinos com Haletos de Hidrogênio",
        "enunciado": "Ao se fazer reagir o propino ($\text{CH}_3-\text{C}\equiv\text{CH}$) com excesso de cloreto de hidrogênio ($\text{HCl}$ anidro), o produto diclorado final majoritário obtido é o 2,2-dicloropropano e não o 1,2-dicloropropano. Esse resultado justifica-se porque:",
        "alternativas": [
            "A) a primeira adição de $\text{HCl}$ gera o 2-cloropropeno; a segunda protonação ocorre no carbono 1 gerando um carbocátion no carbono 2 estabilizado pela doação de elétrons por ressonância do átomo de cloro adjacente.",
            "B) os dois átomos de cloro repelem-se fortemente e buscam se concentrar no menor volume possível.",
            "C) o átomo de hidrogênio terminal se desprende como hidreto gasoso livre.",
            "D) o cloreto atua como radical livre anti-Markovnikov na segunda etapa.",
            "E) o carbono central sofre hibridização $sp$ permanente inviabilizando outros arranjos."
        ],
        "gabarito": "A",
        "explicacao": "Na segunda etapa de adição ao 2-cloropropeno ($\text{CH}_3-\text{CCl}=\text{CH}_2$), o $\text{H}^+$ liga-se novamente ao $\text{CH}_2$ terminal. O carbocátion resultante $[\text{CH}_3-\text{C}^+(\text{Cl})-\text{CH}_3]$ é extraordinariamente estável devido à ressonância com o par de elétrons livres do cloro ($-\text{C}^+-\ddot{\text{Cl}}\leftrightarrow -\text{C}=\text{Cl}^+$), conduzindo exclusivamente ao di-haleto geninal 2,2-dicloropropano."
    },
    {
        "id": "q36",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Reagente de Grignard com Dióxido de Carbono",
        "enunciado": "Uma rota sintética clássica para a obtenção de ácidos carboxílicos com extensão de cadeia carbônica consiste no borbulhamento de dióxido de carbono ($\text{CO}_2$, ou adição sobre gelo-seco moído) em uma solução etérea de reagente de Grignard, seguido de acidificação. Ao reagir brometo de fenilmagnésio ($\text{C}_6\text{H}_5\text{MgBr}$) com $\text{CO}_2$, o produto final obtido é o:",
        "alternativas": [
            "A) benzaldeído.",
            "B) ácido benzoico.",
            "C) álcool benzílico.",
            "D) fenol.",
            "E) benzoato de fenila."
        ],
        "gabarito": "B",
        "explicacao": "O carbono nucleofílico do anel fenila do reagente de Grignard ataca o carbono eletrofílico linear do $\text{CO}_2$, formando o sal de bromomagnésio do benzoato $[\text{C}_6\text{H}_5-\text{COO}^-\text{MgBr}^+]$. A hidrólise ácida subsequente protona o carboxilato, isolando o ácido benzoico puro."
    },
    {
        "id": "q37",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Adição de Hidrogênio a Cicloalcenos",
        "enunciado": "A hidrogenação catalítica heterogênea do 1,2-dimetilciclo-hexeno sobre paládio metálico a temperatura ambiente e baixa pressão conduz com alta estereoespecificidade à formação predominante do:",
        "alternativas": [
            "A) trans-1,2-dimetilciclo-hexano.",
            "B) cis-1,2-dimetilciclo-hexano.",
            "C) 1,1-dimetilciclo-hexano por migração de hidreto.",
            "D) octano de cadeia linear aberta.",
            "E) p-xileno aromático por desidrogenação forçada."
        ],
        "gabarito": "B",
        "explicacao": "A catálise heterogênea sobre superfícies metálicas transfere os dois átomos de hidrogênio adsorvidos simultaneamente pela mesma face do anel carbônico (adição sin). Assim, os dois grupos metila originais são empurrados para a face oposta, permanecendo em relação cis no cis-1,2-dimetilciclo-hexano."
    },
    {
        "id": "q38",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Formação de Acetais e Equilíbrio de Fischer",
        "enunciado": "A formação completa de um acetal a partir de um aldeído e dois equivalentes molares de etanol requer necessariamente catálise ácida e meio anidro. Em meio aquoso fortemente básico, a formação de acetais não ocorre porque:",
        "alternativas": [
            "A) as bases destroem a ligação sigma dos reagentes nucleofílicos.",
            "B) o íon alcóxido ($\text{RO}^-$) é incapaz de protonar o grupo hemiacetálico para convertê-lo em um bom grupo abandonador (água), paralisando a reação na etapa de hemiacetato ou no reagente.",
            "C) o etanol se oxida instantaneamente a acetato na presença de hidróxido.",
            "D) o oxigênio carbonílico adquire carga positiva líquida que impede qualquer ataque.",
            "E) o equilíbrio é deslocado irreversivelmente para a síntese de éteres simétricos voláteis."
        ],
        "gabarito": "B",
        "explicacao": "A conversão do hemiacetal a acetal requer a saída do grupo hidroxila como molécula de água. Em meio básico, o grupo $-\text{OH}$ teria que sair como ânion hidróxido ($\text{OH}^-$), que é um péssimo grupo abandonador. Apenas em meio ácido a hidroxila é protonada em $-\text{OH}_2^+$, permitindo a saída de $\text{H}_2\text{O}$ e a formação do cátion oxocarbênio que recebe o segundo equivalente de álcool."
    },
    {
        "id": "q39",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Eletrofilicidade em Alcenos Fluorados",
        "enunciado": "Ao se submeter o tetrafluoroeteno ($\text{CF}_2=\text{CF}_2$) à adição de eletrófilos como o $\text{HCl}$, verifica-se que a velocidade de reação é ordens de grandeza inferior à do eteno ordinário ($\text{CH}_2=\text{CH}_2$). Essa drástica desativação decorre do fato de que:",
        "alternativas": [
            "A) os átomos de flúor possuem menor raio atômico que o hidrogênio facilitando o colapso do núcleo.",
            "B) o colossal efeito indutivo atrator de elétrons ($-I$) dos quatro átomos de flúor drena intensamente a densidade eletrônica da ligação pi, reduzindo a nucleofilicidade do alceno frente ao eletrófilo.",
            "C) o alceno fluorado atua exclusivamente como base de Lewis impedida estericamente.",
            "D) os elétrons pi sofrem repulsão gravitacional quântica com a nuvem de flúor.",
            "E) a molécula se decompõe instantaneamente em tetrafluoreto de carbono gasoso."
        ],
        "gabarito": "B",
        "explicacao": "O flúor é o elemento mais eletronegativo da tabela periódica. A presença de quatro átomos de flúor retira elétrons por efeito indutivo de forma massiva, empobrecendo a densidade de elétrons da ligação pi ($\pi$). Com a nuvem pi deficiente em elétrons, a molécula perde sua capacidade de atuar como nucleófilo frente a espécies eletrofílicas como o próton $\text{H}^+$."
    },
    {
        "id": "q40",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Adição de Halogênio em Solventes Nucleofílicos",
        "enunciado": "Quando o ciclo-hexeno é tratado com bromo líquido dissolvido em metanol anidro ($\text{Br}_2 / \text{CH}_3\text{OH}$), o produto orgânico preponderante formado não contém dois átomos de bromo, sendo identificado como o trans-1-bromo-2-metoxiciclo-hexano. Esse fato evidencia que:",
        "alternativas": [
            "A) o metanol reduziu o bromo elementar a gás hidrogênio atômico.",
            "B) após a formação do intermediário íon bromônio cíclico, a molécula de solvente metanol ataca como nucleófilo competitivo mais abundante pela face oposta.",
            "C) a reação ocorreu via radicais livres ativados por combustão do metanol.",
            "D) o éter cíclico se formou por substituição nucleofílica de primeira ordem $S_N1$.",
            "E) o anel aromático sofreu transposição de valência fotoquímica concertada."
        ],
        "gabarito": "B",
        "explicacao": "O bromo eletrofílico reage com o ciclo-hexeno gerando o íon bromônio cíclico. Embora o íon brometo ($\text{Br}^-$) esteja presente, as moléculas de metanol atuam como solvente e encontram-se em excesso avassalador em solução, colidindo e atacando nucleofilicamente o anel de bromônio pela face oposta, originando o composto bromometoxilado trans."
    }
]

QUESTOES_DIFICEIS = [
    {
        "id": "q41",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Regiosseletividade e Estereoquímica em Alcenos Quirais",
        "enunciado": "Considere a adição de brometo de hidrogênio ($\text{HBr}$) ao (3R)-3-metil-hex-1-eno conduzida na ausência absoluta de peróxidos e de luz. A análise estereoquímica dos produtos quirais isolados revela a formação de dois diastereômeros de 2-bromo-3-metil-hexano em proporções desiguais. A justificativa rigorosa para a obtenção de diastereômeros não equimolares fundamenta-se:",
        "alternativas": [
            "A) na formação de um intermediário carbocátion totalmente blindado que impede o ataque do brometo por ambas as faces.",
            "B) na presença prévia do centro estereogênico quiral intacto no carbono 3, que torna as duas faces do carbocátion planar planar diastereotópicas, gerando estados de transição diastereoisoméricos com energias de ativação distintas.",
            "C) na inversão estrita de Walden em carbono terciário que converte enantiômeros puros em misturas racêmicas termodinamicamente neutras.",
            "D) na racemização instantânea de todos os carbonos quirais por troca isotópica com o solvente.",
            "E) na quebra homolítica de ligações C-C assistida por tensão de anel invisível."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise do intermediário reacional: A protonação regiosseletiva do carbono 1 segundo a regra de Markovnikov gera um carbocátion no carbono 2. Esse carbono é planar ($sp^2$) e possui um centro estereogênico quiral adjacente no carbono 3 que possui configuração definida (3R).\n- **Etapa 2:** Diastereosseletividade induzida: Como a molécula já possui um centro quiral preexistente, as duas faces (re e si) do carbocátion no carbono 2 não são enantiotópicas, mas sim diastereotópicas. O ataque do íon brometo por cada uma das faces atravessa estados de transição que são diastereômeros entre si, possuindo energias livres de ativação desiguais ($\Delta G^\ddagger_1 \neq \Delta G^\ddagger_2$). Consequentemente, formam-se os diastereômeros (2R,3R) e (2S,3R) em proporções diferentes (controle estereosseletivo por indução assimétrica)."
    },
    {
        "id": "q42",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Expansão de Anel em Adições Eletrofílicas",
        "enunciado": "Ao se tratar o metilenociclobutano com cloreto de hidrogênio gasoso anidro ($\text{HCl}$) a $0^\circ\text{C}$, o produto orgânico majoritário isolado não é o 1-cloro-1-metilciclobutano, mas sim o 1-clorociclopentano. A rota mecanística que dita a formação desse produto termodinamicamente predominante envolve:",
        "alternativas": [
            "A) a quebra radicalar homolítica do anel de quatro membros com eliminação de gás metano.",
            "B) a protonação da ligação dupla formando um carbocátion terciário no anel de quatro membros, o qual sofre transposição de ligação sigma C-C com expansão do anel para aliviar a tensão de Baeyer.",
            "C) a formação de um complexo de transferência de carga aromático com cinco elétrons pi livres.",
            "D) a oxidação enérgica do anel com incorporação de hidrônio do meio anidro.",
            "E) a polimerização reversível do anel com subsequente craqueamento térmico seletivo."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Formação inicial do carbocátion e tensão angular: A adição do próton $\text{H}^+$ ao grupo $\text{CH}_2$ exocíclico gera um carbocátion terciário no carbono 1 do anel ciclobutânico. Apesar de terciário, esse intermediário sofre severa tensão angular inerente ao anel de quatro membros ($90^\circ$).\n- **Etapa 2:** Expansão de anel intramolecular: Para aliviar o estresse torsional e angular de Baeyer, uma das ligações sigma $\text{C}-\text{C}$ do anel de ciclobutano migra (rearranjo de Wagner-Meerwein com expansão de anel), convertendo o anel de 4 membros em um anel de ciclopentano de 5 membros com ângulos de $108^\circ$ (muito mais próximo do arranjo tetraédrico de $109{,}5^\circ$). O ataque final do cloreto ao cátion ciclopentila fornece o 1-clorociclopentano."
    },
    {
        "id": "q43",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Anti-Markovnikov com Trifluorometilpropeno",
        "enunciado": "Quando o 3,3,3-trifluoroprop-1-eno ($\text{CF}_3-\text{CH}=\text{CH}_2$) é submetido à adição eletrofílica de $\text{HCl}$ na ausência total de peróxidos, constata-se a formação exclusiva do 1-cloro-3,3,3-trifluoropropano (adição com regiosseletividade formalmente oposta à esperada pela regra ingênua de Markovnikov). Essa regiosseletividade aparentemente anômala sob condições estritamente iônicas decorre:",
        "alternativas": [
            "A) da desestabilização extrema do carbocátion secundário no carbono 2 pela fortíssima repulsão eletrostática e efeito indutivo atrator de elétrons ($-I$) do grupo $-\text{CF}_3$ adjacente.",
            "B) da geração espontânea de radicais trifluorometila que sequestram o cloro em fase gasosa.",
            "C) da perda de aromaticidade intrínseca do grupo trifluorometil terminal.",
            "D) do efeito estérico que impede fisicamente a entrada de qualquer átomo de hidrogênio no carbono 1.",
            "E) da inversão do spin nuclear dos carbonos sp2 provocada pela polaridade do flúor."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Comparação dos dois carbocátions intermediários possíveis: Se o $\text{H}^+$ se ligar ao carbono 1, geraria um carbocátion no carbono 2 $[\text{CF}_3-\text{CH}^+-\text{CH}_3]$, no qual a carga positiva estaria imediatamente contígua ao carbono portador de três flúores extremamente eletronegativos com forte efeito $-I$ e carga parcial positiva intensa ($\text{C}^{\delta+}-\text{C}^+$ desestabilização coulômbica intolerável).\n- **Etapa 2:** Canalização mecanística: A ligação do próton ao carbono 2 gera o carbocátion primário $[\text{CF}_3-\text{CH}_2-\text{CH}_2^+]$. Embora primário, a carga positiva encontra-se a dois carbonos de distância do grupo desativador $-\text{CF}_3$. O estado de transição correspondente é substancialmente mais baixo em energia livre, fazendo com que a reação ocorra exclusivamente via o cátion primário, fornecendo após ataque do $\text{Cl}^-$ o aduto no carbono 1."
    },
    {
        "id": "q44",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Halogenação e Estereoquímica em Alcenos Cis e Trans",
        "enunciado": "A reação de halogenação de alcenos estereoespecífica é governada pelo mecanismo do íon bromônio cíclico. Ao se submeter o (Z)-but-2-eno (cis-but-2-eno) e o (E)-but-2-eno (trans-but-2-eno) separadamente à adição de bromo molecular ($\text{Br}_2 / \text{CCl}_4$), os produtos estereoisoméricos isolados são, respectivamente:",
        "alternativas": [
            "A) composto meso opticamente inativo a partir do isômero cis, e par racêmico $(\pm)$ a partir do isômero trans.",
            "B) par racêmico $(\pm)$-2,3-dibromobutano a partir do isômero cis, e o meso-2,3-dibromobutano opticamente inativo a partir do isômero trans.",
            "C) exclusivamente o isômero (2R,3R)-2,3-dibromobutano em ambos os casos.",
            "D) misturas idênticas contendo 50% de meso e 50% de racêmico independentemente do alceno de partida.",
            "E) produtos mono-halogenados com eliminação instantânea de brometo de hidrogênio."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise do (E)-but-2-eno (trans): A formação do íon bromônio cíclico no trans-but-2-eno gera um intermediário com plano ou centro de inversão. O ataque anti do segundo brometo nos dois carbonos equivalentes fornece as conformações que possuem plano de simetria interno, gerando rigorosamente o diastereômero meso-2,3-dibromobutano (aquiral e opticamente inativo).\n- **Etapa 2:** Análise do (Z)-but-2-eno (cis): No alceno cis, a adição anti do brometo ao íon bromônio produz uma mistura equimolar de enantiômeros quirais não sobreponíveis (2R,3R) e (2S,3S), configurando um par racêmico $(\pm)$-2,3-dibromobutano opticamente inativo por compensação intermolecular."
    },
    {
        "id": "q45",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Regra Endo em Cicloadições de Diels-Alder",
        "enunciado": "Na cicloadição de Diels-Alder entre o ciclopentadieno e o anidrido maleico conduzida sob controle cinético (temperaturas moderadas), constata-se a formação predominante do aduto bicíclico endo em detrimento do diastereômero exo. A causa física para a prevalência do produto endo é explicada pela:",
        "alternativas": [
            "A) repulsão estérica máxima entre as pontes de hidrogênio periféricas e o solvente apolar.",
            "B) estabilização do estado de transição endo por interações orbitais secundárias atrativas entre os orbitais pi dos grupos carbonila do dienófilo e os orbitais pi nos carbonos 2 e 3 do dieno conjugado.",
            "C) menor estabilidade termodinâmica global das pontes de metileno orientadas para o centro.",
            "D) polarização magnética induzida pelas ligações sigma do anel de cinco membros.",
            "E) isomerização fotoquímica em estado excitado triplete após a formação do anel."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Definição conformacional do estado de transição endo: Na abordagem endo, os grupos substituintes insaturados retiradores de elétrons do dienófilo (as carbonilas do anidrido maleico) posicionam-se diretamente abaixo da porção em desenvolvimento do sistema pi do dieno.\n- **Etapa 2:** Interações orbitais secundárias: Embora os grupos carbonila não formem ligações sigma diretas no produto, a sobreposição paralela favorável entre os orbitais moleculares p da carbonila e os lobos dos carbonos internos 2 e 3 do dieno no estado de transição reduz significativamente a energia de ativação ($\Delta G^\ddagger_{\text{endo}} < \Delta G^\ddagger_{\text{exo}}$), acelerando a formação do produto cinético endo (Regra Endo de Alder)."
    },
    {
        "id": "q46",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Adição 1,4 vs 1,2 em Cetonas Alfa,Beta-Insaturadas",
        "enunciado": "Cetonas $\alpha,\beta$-insaturadas (como a ciclo-hex-2-en-1-ona) possuem dois centros eletrofílicos: o carbono carbonílico e o carbono $\beta$. A regiosseletividade do ataque de reagentes organometálicos é dependente do caráter 'duro' ou 'mole' do nucleófilo (Teoria HSAB de Pearson). Ao tratar essa enona com metil-lítio ($\text{CH}_3\text{Li}$) versus cuprato de dimetillítio (reagente de Gilman, $(\text{CH}_3)_2\text{CuLi}$), obtém-se, respectivamente:",
        "alternativas": [
            "A) adição 1,4 conjugada com metil-lítio e adição 1,2 direta na carbonila com o reagente de Gilman.",
            "B) adição 1,2 direta na carbonila com o metil-lítio (nucleófilo duro) e adição 1,4 conjugada no carbono $\beta$ com o reagente de Gilman (nucleófilo mole).",
            "C) oxidação da carbonila a éster com ambas as espécies organometálicas.",
            "D) abstração seletiva do hidrogênio alílico com geração de carbenos bicíclicos.",
            "E) substituição radicalar homolítica nos carbonos saturados do ciclo."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise do carbono carbonílico vs carbono $\beta$: O carbono da carbonila possui alta densidade de carga positiva concentrada e baixo orbital LUMO localizado, sendo um centro eletrofílico 'duro'. O carbono $\beta$ possui carga mais difusa e orbital delocalizado, sendo um centro eletrofílico 'mole'.\n- **Etapa 2:** Seletividade HSAB dos nucleófilos: O metil-lítio ($\text{CH}_3\text{Li}$) possui ligação $\text{C}-\text{Li}$ fortemente iônica com densidade de carga concentrada, comportando-se como nucleófilo duro que ataca preferencialmente a carbonila (adição 1,2). Os reagentes de Gilman (organocupratos), por terem ligações covalentes cobre-carbono mais macias e orbitais d expansivos, atuam como nucleófilos moles atacando o carbono $\beta$ (adição conjugada 1,4)."
    },
    {
        "id": "q47",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Estereoquímica da Adição ao Norborneno",
        "enunciado": "O norborneno (biciclo[2.2.1]hept-2-eno) apresenta acentuada reatividade em reações de adição eletrofílica e hidrogenação catalítica, ocorrendo o ataque com expressiva preferência pela face exo em vez da face endo. Essa marcante estereosseletividade facial decorre:",
        "alternativas": [
            "A) do impedimento estérico colossal imposto pelos hidrogênios endo na face côncava inferior combinado com a distorção piramidalizadora dos orbitais pi que expõe os lobos majoritários para a face exo convexa.",
            "B) da atração dipolar entre a ponte metilênica sp3 e os nucleófilos aniônicos.",
            "C) da existência de um canal aromático de deslocalização sigma de 10 elétrons.",
            "D) da retenção quântica do solvente aprótico polar na face convexa superior.",
            "E) da inversão espontânea de todas as ligações axiais durante a aproximação de reagentes."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Geometria bicíclica rígida: O norborneno possui esqueleto rígido em forma de barco encurvado. A face inferior (endo) é côncava e sofre severo apinhamento estéreo com os hidrogênios das posições 5 e 6 do sistema bicíclico.\n- **Etapa 2:** Efeitos orbitais e estérico na face convexa: A face exo é convexa e mais desimpedida. Além disso, a deformação torsional da ponte metilênica (C-7) induz leve piramidalização nos carbonos $sp^2$ da dupla, projetando os lobos do orbital pi preferencialmente em direção à face exo, reduzindo a barreira de ativação para a aproximação de eletrófilos e catalisadores por esse lado."
    },
    {
        "id": "q48",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Epoxidação e Abertura Estéreo de Anel",
        "enunciado": "A epoxidação do trans-estilbeno ((E)-1,2-difenileteno) com ácido meta-cloroperbenzoico ($\text{mCPBA}$) gera o trans-estilbeno-óxido. Quando esse epóxido é submetido à hidrólise aquosa catalisada por ácido sulfúrico diluído, o produto orgânico obtido é:",
        "alternativas": [
            "A) exclusivamente o meso-1,2-difeniletano-1,2-diol opticamente inativo.",
            "B) uma mistura equimolar racêmica $(\pm)$-1,2-difeniletano-1,2-diol (par de enantiômeros quirais).",
            "C) a benzofenona por clivagem oxidativa com quebra da ligação C-C.",
            "D) o 2-feniletanol por perda espontânea de dióxido de carbono.",
            "E) o anidrido ftálico por contração de anel aromático."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estereoquímica da epoxidação: A reação com $\text{mCPBA}$ é uma adição sin concertada que preserva a geometria trans dos grupos fenila no anel oxirano de três membros (trans-estilbeno-óxido quiral).\n- **Etapa 2:** Abertura do anel oxirânico protonado: A catálise ácida protona o oxigênio do epóxido. O ataque nucleofílico da molécula de água ocorre com inversão estrita de configuração ($S_N2$-like) pela face oposta ao oxigênio em um dos carbonos benzílicos. A combinação de uma configuração trans original com uma abertura anti inverte a quiralidade de um único carbono, resultando na formação de um plano de simetria interno que define estritamente o diastereômero meso-1,2-difeniletano-1,2-diol (aquiral)."
    },
    {
        "id": "q49",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Adição de Carbenos a Alcenos",
        "enunciado": "A clássica síntese de Simmons-Smith converte alcenos em ciclopropanos por meio do tratamento com di-iodometano ($\text{CH}_2\text{I}_2$) e par zinco-cobre ($\text{Zn(Cu)}$) em éter dietílico. A reação ocorre com retenção rigorosa e absoluta da estereoquímica do alceno de partida (cis gera cis; trans gera trans). Essa estereoespecificidade estrita decorre do fato de:",
        "alternativas": [
            "A) a reação prosseguir via carbeno livre em estado triplete que requer inversão de spin lenta.",
            "B) o intermediário ativo carbenoide iodeto de iodometilzinco ($\text{I}-\text{CH}_2-\text{ZnI}$) transferir o grupo metileno em um estado de transição concertado de três centros sem formação de intermediários iônicos ou birradicais com rotação de ligação livre.",
            "C) o solvente etéreo agir como ponte quiral que trava as conformações rotacionais.",
            "D) ocorrer a formação de um complexo de Diels-Alder bimolecular intermediário.",
            "E) o zinco metálico ligar-se covalentemente aos dois carbonos do produto final saturado."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Natureza do intermediário de Simmons-Smith: O reagente gerado in situ é um carbenoide organozinco ($\text{ICH}_2\text{ZnI}$), que atua como um equivalente sintético de carbeno singlete mantendo coordenação com o metal.\n- **Etapa 2:** Mecanismo concertado sincrônico: A transferência do grupo metileno ($-\text{CH}_2-$) para os dois carbonos da ligação dupla processa-se em uma etapa única e concertada através de um estado de transição cíclico. Como não há formação de carbocátions ou radicais livres com tempo de vida suficiente para permitir rotação em torno da ligação carbono-carbono, as posições relativas dos substituintes cis ou trans são perfeitamente conservadas no anel de ciclopropano resultante."
    },
    {
        "id": "q50",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Regiosseletividade na Hidratação de Alcenos Terminais por Oximercuriação",
        "enunciado": "Ao se submeter o 3,3-dimetilbut-1-eno à sequência de oximercuriação com $\text{Hg(OAc)}_2$ em $\text{H}_2\text{O}$ seguida de redução por $\text{NaBH}_4$, isola-se com rendimento superior a $95\%$ o 3,3-dimetilbutan-2-ol. Em contraste, a hidratação com ácido aquoso convencional gera predominantemente o 2,3-dimetilbutan-2-ol. A ausência total de transposição de esqueleto na rota de oximercuriação é explicada pela:",
        "alternativas": [
            "A) rápida oxidação do grupo terc-butila a ácido carboxílico de cadeia curta.",
            "B) formação de um intermediário íon mercurínio cíclico deslocalizado que impede a formação de um carbocátion aberto de alta energia suscetível a rearranjos de Wagner-Meerwein.",
            "C) ação do boroidreto de sódio como catalisador de isomerização cis-trans.",
            "D) incapacidade dos grupos metila de migrarem na presença de íons acetato.",
            "E) insolubilidade do alceno de partida que força a reação em fase de vapor criogênica."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Diferença de intermediários: Na hidratação em meio ácido livre, o próton forma o carbocátion secundário clássico aberto que sofre transposição 1,2 de metila instantânea para o carbocátion terciário mais estável antes do ataque da água.\n- **Etapa 2:** O papel do íon mercurínio cíclico: Na oximercuriação, o átomo de mercúrio compartilha seus elétrons de valência com ambos os carbonos da dupla ligação, fechando uma ponte de três membros (íon mercurínio cíclico). A carga positiva fica parcialmente deslocalizada no mercúrio e nos carbonos sem gerar um carbocátion plano livre, suprimindo qualquer migração de metila. O ataque nucleofílico da água ocorre no carbono mais polarizado (carbono 2) e a posterior desmercuriação retira o $\text{Hg}$, fornecendo o álcool sem rearranjo."
    },
    {
        "id": "q51",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Reatividade de Alcinos vs Alcenos frente a Halogênios",
        "enunciado": "Apesar de possuírem duas ligações pi e maior densidade de elétrons totais entre os carbonos, os alcinos sofrem adições eletrofílicas de halogênios ($\text{Br}_2$) com velocidade consideravelmente MENOR do que os alcenos correspondentes. O fundamento químico que justifica a reatividade eletrofílica inferior dos alcinos reside:",
        "alternativas": [
            "A) no maior comprimento da ligação tripla que afasta os elétrons do eletrófilo aproximante.",
            "B) na menor energia de ionização dos orbitais moleculares pi em alcinos.",
            "C) na hibridização $sp$ dos carbonos do alcino, que retém os elétrons pi mais fortemente próximos aos núcleos (maior caráter $s$) e na instabilidade relativa do intermediário carbocátion vinílico / íon bromônio insaturado tensionado gerado.",
            "D) na blindagem magnética perpétua induzida pelo fluxo de corrente circular de elétrons sigma.",
            "E) na formação de anéis aromáticos de Hückel de dois membros que repelem nucleófilos."
        ],
        "gabarito": "C",
        "explicacao": "- **Etapa 1:** Eletronegatividade dos orbitais híbridos: Os carbonos da ligação tripla possuem hibridização $sp$ ($50\%$ de caráter $s$), sendo substancialmente mais eletronegativos que os carbonos $sp^2$ ($33\%$ de caráter $s$) dos alcenos. Por estarem mais fortemente atraídos pelos núcleos atômicos, os elétrons pi dos alcinos são menos nucleofílicos e menos disponíveis para atacar eletrófilos.\n- **Etapa 2:** Instabilidade do intermediário: O ataque eletrofílico a um alcino requer a formação de um carbocátion vinílico ($sp$) ou de um íon bromônio cíclico insaturado contendo uma ligação dupla interna no anel de três membros. Essa estrutura possui imensa tensão angular e carga positiva em um orbital de alta energia, apresentando barreira de ativação muito mais alta que o íon bromônio saturado derivado de alcenos."
    },
    {
        "id": "q52",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Formação de Acetais e Efeito Entrópico em Dióis",
        "enunciado": "Em síntese orgânica, a proteção de aldeídos utilizando dióis vicinais como o etan-1,2-diol (gerando 1,3-dioxolanos) apresenta constante de equilíbrio termodinâmico ordens de magnitude superior à acetalização conduzida com dois mols de etanol monoálcool. Esse favoritismo termodinâmico para o diol é governado fundamentalmente:",
        "alternativas": [
            "A) pelo aumento colossal da entalpia de formação das ligações C-O aromáticas.",
            "B) pelo fator entrópico altamente favorável ($\Delta S^\circ > 0$), pois a reação com o diol intramolecular preserva a estequiometria molecular de reagentes e produtos ($2 \to 2$), enquanto a reação com monoálcool consome 3 moléculas para gerar 2 ($3 \to 2$ com $\Delta S^\circ < 0$).",
            "C) pela formação de ligações de coordenação quântica com o solvente etéreo aprótico.",
            "D) pela acidez do etanol que impede a protonação do hemiacetal.",
            "E) pela repulsão eletrostática exclusiva observada em moléculas acíclicas de etil."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Balanço de entalpia e ligações formadas: Em ambos os processos, clivam-se e formam-se exatamente os mesmos tipos e números de ligações químicas ($\text{C}=\text{O} + 2\,\text{C}-\text{O}-\text{H} \to \text{C}(\text{O}-\text{C})_2 + \text{H}_2\text{O}$), fazendo com que a variação de entalpia ($\Delta H^\circ$) de ambas as reações seja praticamente idêntica.\n- **Etapa 2:** Balanço entrópico (Efeito Quelação): Na reação com monoálcool: $1\text{ aldeído} + 2\text{ etanois} \to 1\text{ acetal} + 1\text{ água}$ (três moléculas de reagentes convertem-se em duas moléculas de produtos, gerando grande penalidade entrópica, $\Delta S^\circ < 0$). Com o etan-1,2-diol: $1\text{ aldeído} + 1\text{ diol} \to 1\text{ acetal cíclico} + 1\text{ água}$ (duas moléculas geram duas moléculas, com variação de entropia translacional praticamente nula, favorecendo imensamente a energia livre de Gibbs $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$)."
    },
    {
        "id": "q53",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Adição de Cianeto e Modelo de Felkin-Anh",
        "enunciado": "A adição nucleofílica de íon cianeto ($\text{CN}^-$) ao (2R)-2-fenilpropanal gera dois diastereômeros de cianidrina em proporção desbalanceada de cerca de $4:1$. A previsão teórica do diastereômero predominante de acordo com o modelo estereoquímico moderno de Felkin-Anh baseia-se:",
        "alternativas": [
            "A) no alinhamento perpendicular do maior substituinte (grupo fenila) em relação ao plano da carbonila e no ataque do nucleófilo com ângulo de Bürgi-Dunitz de aproximadamente $107^\circ$ pela face do grupo de menor tamanho.",
            "B) na coordenação estrita do cianeto com a nuvem de elétrons pi do anel benzênico por efeito sanduíche.",
            "C) na rotação livre contínua de todos os grupos alquílicos durante o estado de transição planar.",
            "D) na atração coulombona exclusiva entre o átomo de hidrogênio e o par de elétrons do carbono central.",
            "E) na isomerização dos carbonos quirais por quebra eletrolítica espontânea em meio polar."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conformação preferencial de Felkin-Anh: No modelo de Felkin-Anh, o átomo de carbono estereogênico $\alpha$ adjacente à carbonila orienta-se de modo que o substituinte mais volumoso (ou com orbital $\sigma^*$ de menor energia, aqui o anel fenila, L) fique perpendicular ($\approx 90^\circ$) ao plano do grupo carbonila $\text{C}=\text{O}$.\n- **Etapa 2:** Trajetória de ataque de Bürgi-Dunitz: O nucleófilo ($\text{CN}^-$) aproxima-se do carbono carbonílico no ângulo ótimo de sobreposição orbital com o $\pi^*$ ($107^\circ$, ângulo de Bürgi-Dunitz). Ele ataca preferencialmente pela face que expõe o menor substituinte ($\text{H}$, S) em vez do substituinte médio ($\text{CH}_3$, M), minimizando o impedimento estéreo e canalizando o produto para o diastereômero majoritário previsto."
    },
    {
        "id": "q54",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Adição Eletrofílica e Efeito de Grupo Vizinho",
        "enunciado": "A reação de halogenação de alcenos portadores de heteroátomos adjacentes pode sofrer assistência anquimérica (participação de grupo vizinho). Quando o 2-(aliltio)etanol é tratado com iodo molecular, constata-se uma taxa de reação milhares de vezes mais rápida que a do alceno não funcionalizado, conduzindo a um sal de sulfônio bicíclico estável. Essa aceleração cinética colossal comprova que:",
        "alternativas": [
            "A) o iodo converte o enxofre em um gás volátil desidratante.",
            "B) o par de elétrons livres do átomo de enxofre atua como nucleófilo intramolecular atacando a ligação pi ativada pelo eletrófilo, gerando um intermediário cíclico com barreira entrópica muito inferior à de ataques intermoleculares.",
            "C) o grupo hidroxila atua como ácido forte desprotonando as ligações sigma C-H vicinais.",
            "D) o solvente aprótico forma pontes iônicas covalentes que travam o complexo na interface do vidro.",
            "E) a molécula se converte em um sistema aromático de dezessete elétrons por troca de orbitais d."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Ativação da insaturação e nucleófilo interno: Quando a molécula de iodo polariza e interage com a ligação dupla, gera-se uma deficiência eletrônica incipiente nos carbonos $sp^2$.\n- **Etapa 2:** Assistência anquimérica: O heteroátomo de enxofre presente na mesma cadeia possui pares de elétrons livres de alta energia. O ataque intramolecular do enxofre é cineticamente muito veloz porque não depende da difusão e colisão de duas moléculas separadas em solução (efeito entrópico favorável por proximidade espacial). O fechamento do anel heterocíclico sulfônio intermediário estabiliza a carga e acelera a velocidade global em várias ordens de grandeza."
    },
    {
        "id": "q55",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Adição de Grignard a Nitrilas",
        "enunciado": "A reação entre o benzonitrila ($\text{C}_6\text{H}_5\text{C}\equiv\text{N}$) e o iodeto de metilmagnésio ($\text{CH}_3\text{MgI}$) em éter etílico, seguida de aquecimento em ácido clorídrico aquoso concentrado, não produz aminas nem álcoois, isolando como produto final a acetofenona ($\text{C}_6\text{H}_5-\text{CO}-\text{CH}_3$). A sequência mecanística que explica esse resultado consiste na:",
        "alternativas": [
            "A) adição nucleofílica do grupo metila ao carbono da nitrila formando o sal de magnésio da imina correspondente, o qual é resistente ao ataque de um segundo equivalente de Grignard e sofre hidrólise ácida final gerando a cetona.",
            "B) oxidação direta do iodeto de metila liberando iodo molecular que decompõe a nitrila em ácido carboxílico linear.",
            "C) quebra homolítica da ligação carbono-nitrogênio com eliminação de gás cianeto tóxico.",
            "D) dimerização radicalar da nitrila antes da adição organometálica.",
            "E) conversão quantitativa da nitrila em amida primária por ação exclusiva do solvente etéreo."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Adição do reagente de Grignard à nitrila: O nucleófilo carbaniónico $\text{CH}_3^-$ ataca o carbono deficiente da ligação tripla $\text{C}\equiv\text{N}$, gerando o ânion iminato de magnésio $[\text{C}_6\text{H}_5-\text{C}(\text{CH}_3)=\text{N}^-\text{MgI}^+]$. A presença da carga negativa no nitrogênio desativa totalmente o carbono da imina contra um segundo ataque nucleofílico de Grignard.\n- **Etapa 2:** Hidrólise ácida da imina: Ao término da reação, a adição de água e ácido protona o sal para formar a imina neutra, que sofre hidrólise sucessiva em meio aquoso (ataque da água e expulsão do grupo amino como íon amônio, $\text{NH}_4^+$), liberando a cetona correspondente (acetofenona)."
    },
    {
        "id": "q56",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Halolactonização de Ácidos Insaturados",
        "enunciado": "O consagrado método de iodolactonização (tratamento de ácidos carboxílicos $\\beta,\\gamma$ ou $\\gamma,\\delta$-insaturados com iodo molecular e bicarbonato de sódio em meio aquoso) é uma estratégia refinada para a síntese estereoespecífica de lactonas cíclicas. Ao submeter o ácido pent-4-enoico a essas condições, forma-se predominantemente a 5-(iodometil)di-hidrofuran-2(3H)-ona ($\\gamma$-lactona). A causa mecanicista para essa ciclização reside na:",
        "alternativas": [
            "A) polimerização espontânea do carboxilato sob radiação ultravioleta.",
            "B) formação de um íon iodônio cíclico na dupla ligação terminal, seguido pelo ataque nucleofílico intramolecular do ânion carboxilato oxigenado, fechando preferencialmente um anel de cinco membros termodinâmica e cineticamente favorável (regra de Baldwin 5-exo-tet).",
            "C) oxidação da cadeia a ácido dicarboxílico com eliminação de gás iodídrico.",
            "D) decomposição do bicarbonato de sódio em monóxido de carbono que atua como catalisador redutor.",
            "E) substituição bimolecular direta dos hidrogênios metilênicos por radicais iodo aquosos."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Desprotonação e ativação eletrofílica: O bicarbonato desprotona o ácido carboxílico gerando o ânion carboxilato ($-\text{COO}^-$). O iodo molecular interage com a ligação dupla terminal ($\text{CH}=\text{CH}_2$), formando um íon iodônio cíclico de três membros.\n- **Etapa 2:** Ciclização intramolecular regiosseletiva: O oxigênio do carboxilato ataca intramolecularmente o carbono mais substituído (ou o carbono 4 da cadeia) abrindo o anel de iodônio. Essa ciclização forma um anel heterocíclico de 5 membros ($\gamma$-lactona), que de acordo com as regras de fechamento de anel de Baldwin (5-exo-tet) é cinética e geometricamente muito mais favorecido que anéis de 6 ou 4 membros."
    },
    {
        "id": "q57",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Regiosseletividade na Hidratação de Alcenos Conjugados com Arila",
        "enunciado": "A adição de cloreto de hidrogênio ao estireno (fenileteno, $\text{C}_6\text{H}_5-\text{CH}=\text{CH}_2$) ocorre exclusivamente com a ligação do cloro ao carbono 1 (carbono benzílico), fornecendo o (1-cloroetil)benzeno com seletividade superior a $99{,}9\%$, sem detecção de (2-cloroetil)benzeno. Essa regiosseletividade extrema é justificada:",
        "alternativas": [
            "A) pela formação de um carbocátion benzílico no carbono 1, cuja carga positiva é intensamente estabilizada por deslocalização de ressonância com os elétrons pi do anel aromático através de três estruturas canônicas adicionais.",
            "B) pela blindagem eletrostática exclusiva que o anel aromático exerce sobre os elétrons do carbono 2.",
            "C) pelo ataque radicalar anti-Markovnikov catalisado pelo solvente aromático.",
            "D) pela precipitação do produto no carbono 2 impedindo sua quantificação analítica.",
            "E) pelo impedimento estérico imposto pelos hidrogênios orto sobre o carbono primário."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Comparação dos dois caminhos de protonação: A ligação do próton $\text{H}^+$ ao carbono terminal ($\text{CH}_2$) gera o carbocátion secundário benzílico $[\text{C}_6\text{H}_5-\text{CH}^+-\text{CH}_3]$. Já a protonação do carbono benzílico geraria um carbocátion primário isolado $[\text{C}_6\text{H}_5-\text{CH}_2-\text{CH}_2^+]$.\n- **Etapa 2:** Estabilização por ressonância aromática: O carbocátion benzílico possui o orbital p vazio adjacente ao sistema de orbitais pi do anel de benzeno. A sobreposição orbital permite a deslocalização da carga positiva para as posições orto e para do anel benzênico, conferindo excepcional estabilidade termodinâmica e baixíssima energia de ativação no estado de transição, canalizando a reação exclusivamente para o (1-cloroetil)benzeno."
    },
    {
        "id": "q58",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Estereoquímica da Hidrogenação com Catalisador de Lindlar",
        "enunciado": "A hidrogenação catalítica parcial de alcinos internos, como o hex-3-ino ($\text{CH}_3-\text{CH}_2-\text{C}\equiv\text{C}-\text{CH}_2-\text{CH}_3$), empregando gás hidrogênio e o catalisador envenenado de Lindlar ($\text{Pd}/\text{CaCO}_3$ desativado com acetato de chumbo e quinolina), fornece seletivamente:",
        "alternativas": [
            "A) o hexano completamente saturado por ausência de barreira de ativação.",
            "B) o (Z)-hex-3-eno (cis-hex-3-eno) com altíssima estereoespecificidade por adição sin sobre a superfície metálica envenenada.",
            "C) o (E)-hex-3-eno (trans-hex-3-eno) por transferência eletrônica bimolecular homogênea.",
            "D) uma mistura racêmica de hexanóis quirais por hidratação concomitante.",
            "E) ciclopentano por contração esquelética de anel sob catálise heterogênea."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Papel do envenenamento catalítico de Lindlar: O catalisador de paládio precipitado sobre carbonato de cálcio é 'envenenado' com sais de chumbo e quinolina para moderar sua atividade química. Essa desativação reduz a velocidade de adsorção de alcenos, impedindo a sobre-hidrogenação a alcano e permitindo interromper a reação exatamente na fase do alceno monoinsaturado.\n- **Etapa 2:** Estereoquímica sin na superfície metálica: A ligação tripla adsorve-se paralelamente à superfície sólida do metal, e ambos os átomos de hidrogênio são transferidos concertadamente pela mesma face (adição sin), fixando as duas cadeias etila na mesma direção, produzindo com alta estereoespecificidade o (Z)-hex-3-eno (isômero cis)."
    },
    {
        "id": "q59",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Redução de Alcinos com Sódio em Amônia Líquida (Trans-Alcenos)",
        "enunciado": "Para converter um alcino interno (como o hex-3-ino) seletivamente no respectivo alceno trans ((E)-hex-3-eno), o protocolo sintético clássico difere radicalmente da hidrogenação catalítica de Lindlar, empregando sódio metálico dissolvido em amônia líquida ($\text{Na} / \text{NH}_{3(l)}$ a $-33^\circ\text{C}$). O mecanismo responsável pela obtenção do produto trans anti-estereoespecífico decorre:",
        "alternativas": [
            "A) da oxidação térmica com clivagem de radicais alquila voláteis.",
            "B) da transferência de elétron único solvatado gerando um intermediário radical-ânion vinílico, no qual a repulsão estérica e eletrônica força os pares de elétrons e os grupos alquila a adotarem a geometria trans anti mais estável antes da protonação.",
            "C) da rotação contínua da ligação sigma do alcano resultante após quebra concertada de três ligações.",
            "D) da formação de um complexo de coordenação de sódio octaédrico com aminas primárias.",
            "E) da inversão óptica assistida pela pressão do solvente condensado."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Transferência de elétron único: O sódio dissolve-se em amônia líquida gerando elétrons solvatados azuis. Um elétron é transferido para a tripla ligação, gerando um radical-ânion vinílico intermediário rígido.\n- **Etapa 2:** Minimização estérica e anti-estereosseletividade: O radical-ânion vinílico pode existir em duas geometrias interconversíveis (cis ou trans). A geometria trans minimiza tanto a repulsão estérica entre as volumosas cadeias alquila quanto a repulsão coulômbica entre o orbital com elétron ímpar e o orbital contendo o par isolado aniônico. A protonação subsequente pela amônia fixa essa configuração trans, e a segunda transferência de elétron seguida de protonação fornece o (E)-alceno com excepcional estereoespecificidade."
    },
    {
        "id": "q60",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Adição Eletrofílica com Fechamento de Éter Cíclico (Haloeterificação)",
        "enunciado": "A reação do pent-4-en-1-ol com N-bromossuccinimida ($\text{NBS}$) em diclorometano anidro resulta no rápido isolamento do 2-(bromometil)tetra-hidrofurano como produto único. Em relação a essa transformação, afirma-se que o fechamento intramolecular de éteres cíclicos (bromoeterificação) decorre da:",
        "alternativas": [
            "A) oxidação do grupo hidroxila a aldeído seguida de condensação bimolecular.",
            "B) geração de íon bromônio na dupla ligação terminal, seguido pelo ataque nucleofílico intramolecular do átomo de oxigênio da hidroxila com desprotonação simultânea, em conformidade com o favorecimento cinético e conformacional para anéis de cinco membros (regra 5-exo-tet de Baldwin).",
            "C) clivagem de radicais bromo que substituem os hidrogênios da ligação C-O.",
            "D) polimerização em rede que precipita succinimida insolúvel no meio reacional.",
            "E) redução catalítica do anel furânico pela succinimida ativada."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Formação do íon bromônio: A $\text{NBS}$ atua como uma fonte eletrofílica branda e constante de $\text{Br}^+$, que se coordena com a ligação dupla terminal do pent-4-en-1-ol gerando o íon bromônio cíclico.\n- **Etapa 2:** Ciclização intramolecular regiocontrolada: O par de elétrons livres do oxigênio da hidroxila terminal ($\text{C}_1-\text{OH}$) ataca o carbono interno da ligação de bromônio (carbono 4), promovendo a abertura do anel de três membros e o fechamento de um anel heterocíclico de 5 membros saturado (tetra-hidrofurano). O ataque é classificado como 5-exo-tet pelas regras de Baldwin, apresentando barreira de ativação muito mais baixa que o fechamento 6-endo-tet (anel de seis membros), resultando exclusivamente no 2-(bromometil)tetra-hidrofurano após perda de próton."
    }
]

REFERENCIAS_ABNT = """## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 5. ed. Porto Alegre: Bookman, 2012.
- BRUICE, Paula Yurkanis. *Química Orgânica*. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1 e 2.
- CAREY, Francis A.; SUNDBERG, Richard J. *Advanced Organic Chemistry: Part A: Structure and Mechanisms*. 5. ed. New York: Springer, 2007.
- FELTRE, Ricardo. *Química: Química Orgânica*. 6. ed. São Paulo: Moderna, 2004. v. 3.
- MARCH, Jerry; SMITH, Michael B. *March's Advanced Organic Chemistry: Reactions, Mechanisms, and Structure*. 6. ed. Hoboken: John Wiley & Sons, 2007.
- SOLOMONS, T. W. Graham; FRYHLE, Craig B. *Química Orgânica*. 10. ed. Rio de Janeiro: LTC, 2012. v. 1 e 2.
- VOLLHARDT, K. Peter C.; SCHORE, Neil E. *Química Orgânica: Estrutura e Função*. 6. ed. Porto Alegre: Bookman, 2013.
"""

def checar_reais(texto):
    import re
    padrao = re.compile(r'R\$\s*\d+|\bR\$\b|\$(?!\s*\\text|\s*\w+\s*\^|\s*\\alpha|\s*\\beta|\s*\\Delta|\s*\\pi|\s*\\sigma)')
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
    
    # Validacoes pedagógicas e estruturais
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
    doc.append("# Lista de Exercícios: Reações de Adição")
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
        
    print(f"\nCapítulo 11 (3ª Série) homologado com sucesso em: {DESTINO_FINAL}\n")

if __name__ == "__main__":
    main()
