# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 6º Ano - Capítulo 07
Objeto de Conhecimento: Sistema nervoso: coordenação motora/sensorial e impactos de substâncias psicoativas
Habilidades BNCC: EF06CI07, EF06CI10
Quantidade: Exatas 60 questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Regras rígidas: Sem R$, tags HTML obrigatórias, Etapas 1 e 2 no nível difícil.
"""

import sys
import os
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-07-sistema-nervoso-psicoativos/ebooks/ef06ci07-ef06ci10-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Vida e evolução"')
    lines.append('objeto_de_conhecimento: "Sistema nervoso: coordenação motora/sensorial e impactos de substâncias psicoativas"')
    lines.append('habilidades: "EF06CI07, EF06CI10"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-07-sistema-nervoso-psicoativos/ebooks/ef06ci07-ef06ci10.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_revisao: "Homologado"')
    lines.append('palavras_chave: ["Sistema Nervoso Central", "Sistema Nervoso Periférico", "Neurônio", "Sinapse Química", "Neurotransmissores", "Substâncias Psicoativas", "Drogas", "Arco Reflexo"]')
    lines.append('fonte_bibliografica: "Bear et al. (2017), Lent (2010), Kandel et al. (2014), Rang et al. (2016), BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: O Sistema Nervoso e os Impactos de Substâncias Psicoativas")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "Anatomicamente, o sistema nervoso humano divide-se em duas grandes porções interligadas. Quais são elas e quais órgãos as compõem?",
            [
                "Sistema Nervoso Central (formado pelo encéfalo e medula espinhal) e Sistema Nervoso Periférico (formado pelos nervos e gânglios nervosos).",
                "Sistema Nervoso Ósseo (formado pelo crânio) e Sistema Nervoso Muscular (formado pelos tendões dos membros).",
                "Sistema Nervoso Respiratório (formado pelos pulmões) e Sistema Nervoso Cardíaco (formado pelo miocárdio).",
                "Sistema Nervoso Superior (formado pelos olhos) e Sistema Nervoso Inferior (formado pelos pés e pernas).",
                "Sistema Nervoso Sanguíneo (formado pelas artérias) e Sistema Nervoso Linfático (formado pelos linfonodos)."
            ],
            "A",
            "O SNC é composto pelo encéfalo (abrigado no crânio) e medula espinhal (no canal vertebral); o SNP congrega nervos (cranianos e espinhais) e gânglios que irradiam pelo corpo."
        ),
        (
            "O encéfalo humano é subdividido em regiões funcionais primordiais. Qual região é responsável pelas funções cognitivas superiores, pensamento consciente, linguagem e memória?",
            [
                "Cérebro (córtex cerebral).",
                "Cerebelo posterior.",
                "Bulbo raquidiano.",
                "Medula espinhal.",
                "Nervo óptico periférico."
            ],
            "A",
            "O cérebro — em especial o córtex cerebral ricamente pregueado — processa as informações sensoriais conscientes, elabora pensamentos abstratos, raciocínio, memória e comandos voluntários."
        ),
        (
            "Qual estrutura do encéfalo, localizada na base posterior do crânio, é especializada na coordenação motora fina dos movimentos, equilíbrio dinâmico e manutenção do tônus muscular?",
            [
                "Cerebelo.",
                "Bulbo respiratório.",
                "Lobo frontal cerebral.",
                "Corpo caloso.",
                "Pia-máter medular."
            ],
            "A",
            "O cerebelo atua como o modulador e calibrador motor do corpo: ajusta a força, o ritmo e o equilíbrio dos movimentos musculares voluntários iniciados pelo córtex motor."
        ),
        (
            "No tronco encefálico, o bulbo abriga centros vitais autônomos que comandam funções fisiológicas involuntárias essenciais à vida, tais como:",
            [
                "O ritmo respiratório automático dos pulmões, a frequência dos batimentos cardíacos e reflexos de tosse e vômito.",
                "A imaginação criativa e o cálculo matemático de frações decimais.",
                "A digitação voluntária em teclados de computadores durante o trabalho.",
                "O crescimento em comprimento dos ossos longos durante a puberdade.",
                "A produção de lágrimas coloridas durante momentos de intensa alegria."
            ],
            "A",
            "O bulbo contém centros vitais autônomos de regulação cardiorrespiratória e reflexos viscerais incondicionados protetores vitais à sobrevivência autônoma."
        ),
        (
            "A medula espinhal humana localiza-se protegida no interior do canal vertebral. Quais são suas duas funções biológicas centrais?",
            [
                "Conduzir impulsos nervosos entre o encéfalo e o corpo (vias ascendentes e descendentes) e atuar como centro integrador dos atos reflexos medulares involuntários.",
                "Produzir saliva gástrica para digerir carboidratos no esôfago durante a alimentação.",
                "Armazenar urina concentrada filtrada pelos rins antes da micção consciente.",
                "Bombear sangue arterial com alta pressão para as artérias dos membros inferiores.",
                "Realizar trocas gasosas absorvendo oxigênio diretamente através da coluna vertebral."
            ],
            "A",
            "A medula atua como tronco condutor bidirecional de impulsos e como centro reflexo primário que processa e dispara respostas motoras protetoras automáticas rápidas."
        ),
        (
            "O Sistema Nervoso Periférico Autônomo divide-se em Simpático e Parassimpático. Qual dessas divisões prepara o organismo para situações de estresse, alerta e emergência ('luta ou fuga')?",
            [
                "Sistema Nervoso Simpático (libera noradrenalina, acelerando o coração e dilatando as pupilas e brônquios).",
                "Sistema Nervoso Parassimpático (reduzindo os batimentos cardíacos para zero permanentemente).",
                "Sistema Nervoso Somático de comando consciente dos músculos faciais.",
                "Sistema Nervoso Central abrigado exclusivamente no interior dos ossos do quadril.",
                "Sistema Nervoso Ependimário que transforma neurônios em células musculares."
            ],
            "A",
            "O sistema simpático é mobilizado em emergências ('fight-or-flight'): dilata brônquios, eleva a glicemia e frequência cardíaca e redireciona o sangue para a musculatura esquelética."
        ),
        (
            "Em contrapartida ao simpático, o Sistema Nervoso Parassimpático predomina durante momentos de tranquilidade, digestão e repouso corporal. Quais são suas ações características?",
            [
                "Desacelerar o ritmo cardíaco (bradicardia), contrair as pupilas e estimular as secreções digestivas e o peristaltismo intestinal.",
                "Acelerar o coração a duzentos batimentos por minuto impedindo o sono noturno.",
                "Paralisar completamente a digestão estomacal congelando os alimentos no estômago.",
                "Dilatar os pulmões ao máximo expulsando todo o sangue para fora dos membros.",
                "Destruir a mielina dos nervos cranianos para economizar gorduras no cérebro."
            ],
            "A",
            "O parassimpático atua na conservação e restauração energética ('rest and digest'): reduz o trabalho cardíaco, estimula glândulas digestórias e contrai a musculatura brônquica."
        ),
        (
            "O neurônio é a unidade morfofuncional condutora do sistema nervoso. Quais são as suas três partes morfológicas básicas fundamentais?",
            [
                "Dendritos (receptores de estímulos), Corpo Celular ou Soma (centro metabólico) e Axônio (prolongamento condutor do impulso).",
                "Núcleo atômico, Prótons carregados e Elétrons de condutância iônica pura.",
                "Membrana celular, Parede de celulose rígida e Vacúolo central de suco celular.",
                "Cristalino óptico, Retina vascularizada e Humor vítreo gelatinoso transparente.",
                "Miócito alongado, Sarcômero muscular e Fita contrátil de miosina filamentosa."
            ],
            "A",
            "O neurônio típico é polarizado: dendritos ramificados recebem impulsos aferentes, o corpo celular integra os sinais e o longo axônio conduz o potencial de ação até as sinapses."
        ),
        (
            "A bainha de mielina é uma camada lipoproteica que envolve segmentos do axônio. Qual é o seu papel fisiológico na condução do impulso nervoso?",
            [
                "Atuar como isolante elétrico que impede a dissipação de cargas, permitindo a condução saltatória do impulso elétrico nos Nódulos de Ranvier a altíssima velocidade.",
                "Aquecer o axônio até cem graus Celsius para esterilizar toxinas bacterianas circulantes.",
                "Diminuir a velocidade de condução do pensamento humano para evitar fadiga mental precoce.",
                "Transformar a corrente elétrica do neurônio em feixes de luz visível fosforescente.",
                "Prender os neurônios aos ossos do crânio para impedir que o cérebro se movimente."
            ],
            "A",
            "A bainha de mielina isola os internodos eletricamente, forçando a despolarização a ocorrer exclusivamente nos Nódulos de Ranvier (condução saltatória rápida de até 120 m/s)."
        ),
        (
            "Como se denomina o espaço microscópico e a região funcional de comunicação onde a terminação axônica de um neurônio transmite sinais para a célula receptora sem tocá-la diretamente?",
            [
                "Sinapse (com sua fenda sináptica).",
                "Canal de Havers.",
                "Sarcômero contrátil.",
                "Placa epifisária.",
                "Complexo de Golgi."
            ],
            "A",
            "A sinapse é a junção funcional entre neurônios; nas sinapses químicas, os dois lados são separados pela fenda sináptica de cerca de 20 nanômetros preenchida por fluido intersticial."
        ),
        (
            "Nas sinapses químicas, a comunicação entre os neurônios ocorre por meio da liberação de substâncias mensageiras químicas que atravessam a fenda sináptica. Essas substâncias são chamadas de:",
            [
                "Neurotransmissores (como a dopamina, serotonina e acetilcolina).",
                "Enzimas gástricas digestivas (como a pepsina e tripsina ácidas).",
                "Ácidos graxos saturados de cadeia longa (como o colesterol sérico).",
                "Cristais inorgânicos de fosfato de cálcio mineralizado de hidroxiapatita.",
                "Gases estufa atmosféricos (como o metano e o ozônio purificado)."
            ],
            "A",
            "Neurotransmissores são mensageiros químicos sintetizados pelos neurônios, empacotados em vesículas pré-sinápticas e exocitados na fenda sináptica para atuar em receptores específicos."
        ),
        (
            "Em um ato reflexo simples — como afastar instantaneamente o dedo ao encostar em uma superfície incandescente —, a resposta motora ocorre antes de sentirmos conscientemente a dor porque:",
            [
                "O circuito do arco reflexo fecha-se diretamente na medula espinhal através de um interneurônio que aciona o neurônio motor antes que o sinal atinja o córtex cerebral consciente.",
                "O cérebro humano encontra-se desligado durante o contato com objetos quentes.",
                "Os nervos dos braços realizam fotossíntese rápida dispensando o sistema nervoso central.",
                "O sangue queima no dedo impedindo que os neurônios funcionem até o resfriamento.",
                "O calor queima a eletricidade do corpo eliminando a sensação de dor para sempre."
            ],
            "A",
            "O arco reflexo medular é um circuito de autodefesa ultrarrápido: o estímulo é integrado na substância cinzenta da medula, disparando o movimento muscular antes da percepção cortical consciente."
        ),
        (
            "Do ponto de vista farmacológico e médico, o que define uma 'Substância Psicoativa' (ou droga psicotrópica)?",
            [
                "Qualquer substância química que, ao penetrar no organismo, ultrapassa a barreira hematoencefálica e altera o funcionamento das sinapses no SNC, modificando a consciência, humor e comportamento.",
                "Qualquer alimento que contenha cloreto de sódio em concentração superior a dez por cento.",
                "Uma vitamina hidrossolúvel essencial que não interage com nenhuma célula nervosa do corpo.",
                "Um tipo de remédio que atua exclusivamente nos ossos dos membros sem tocar no sangue.",
                "Uma vacina bacteriana inativada que confere imunidade permanente contra sarampo."
            ],
            "A",
            "Substâncias psicoativas possuem a propriedade biológica de cruzar a barreira hematoencefálica e modular a neurotransmissão no sistema nervoso central, alterando estados mentais e comportamentais."
        ),
        (
            "Drogas psicoativas classificadas como 'Depressoras da Atividade do Sistema Nervoso Central' (como o álcool etílico e medicamentos ansiolíticos/calmantes) provocam como efeitos característicos imediatos:",
            [
                "Redução da velocidade de resposta nervosa, lentidão do raciocínio, relaxamento, diminuição dos reflexos e descoordenação motora.",
                "Aceleração extrema do pensamento com alucinações visuais de chamas coloridas na pele.",
                "Aumento imediato da força muscular em dez vezes permitindo correr sem respirar.",
                "Hipertensão arterial maligna com rompimento imediato de vasos cerebrais em minutos.",
                "Aumento da acuidade visual no escuro total com brilho fosforescente nos olhos."
            ],
            "A",
            "Depressores diminuem a excitabilidade neural no encéfalo (frequentemente potencializando a inibição GABAérgica), provocando lentidão psicomotora, sonolência e redução de reflexos vitais."
        ),
        (
            "O consumo de bebidas alcoólicas antes de dirigir veículos automotores é proibido por lei (Lei Seca) porque o álcool atua no cérebro e no cerebelo provocando:",
            [
                "Aumento do tempo de reação a imprevistos, visão turva, perda de julgamento crítico de perigo e diminuição da coordenação motora dos membros.",
                "Aceleração dos reflexos fazendo o motorista frear o carro antes de qualquer perigo real.",
                "Imunidade completa contra qualquer batida física ou lesão mecânica traumática no trânsito.",
                "Melhora da concentração permitindo que o motorista dirija por dias sem piscar os olhos.",
                "Conversão do oxigênio cerebral em gás hélio puro que infla os pulmões do indivíduo."
            ],
            "A",
            "Mesmo doses moderadas de álcool deprimem o córtex pré-frontal e o cerebelo: prolongam o tempo de reação a frenagens de emergência, estreitam o campo visual e reduzem a prudência no trânsito."
        ),
        (
            "Drogas psicoativas classificadas como 'Estimulantes do SNC' (como a cafeína, a nicotina do tabaco e a cocaína) atuam no cérebro provocando primariamente:",
            [
                "Aumento da vigília e do estado de alerta, sensação passageira de energia, taquicardia e supressão temporária do sono e da fome.",
                "Sonolência irresistível com relaxamento muscular profundo imediato e queda da pressão.",
                "Paralisação total dos batimentos cardíacos com congelamento das artérias cerebrais.",
                "Alucinações auditivas profundas onde o indivíduo perde a capacidade de enxergar cores.",
                "Redução da temperatura corporal para valores inferiores a trinta graus Celsius."
            ],
            "A",
            "Estimulantes amplificam a atividade simpática e dopaminérgica/noradrenérgica no SNC, gerando hiperalerta, insônia transitória, vasoconstrição e taquicardia compensatória."
        ),
        (
            "Substâncias psicoativas classificadas como 'Perturbadoras ou Alucinógenas' (como o LSD, a psilocibina e o THC da maconha em doses elevadas) caracterizam-se por:",
            [
                "Distorcer a percepção sensorial da realidade, provocando ilusões visuais/auditivas, alterações do tempo e espaço e confusão mental.",
                "Desacelerar o coração para exatamente um batimento por hora durante vários dias seguidos.",
                "Curar todas as doenças bacterianas do sangue humano através de calor térmico.",
                "Substituir o DNA humano pelo código genético de plantas medicinais da floresta.",
                "Aumentar o número de ossos do crânio para proteger o cérebro contra impactos físicos."
            ],
            "A",
            "Perturbadores alteram a qualidade do processamento informacional nos circuitos corticais (especialmente via receptores serotoninérgicos e canabinoides), distorcendo percepções sensoriais."
        ),
        (
            "Em neurobiologia da dependência química, o fenômeno da 'Tolerância Farmacológica' ocorre quando:",
            [
                "O cérebro adapta-se à droga com diminuição da resposta biológica, exigindo doses cada vez maiores da substância para produzir o mesmo efeito inicial.",
                "O usuário passa a tolerar qualquer tipo de alimento gorduroso sem engordar.",
                "O corpo humano rejeita imediatamente a droga expelindo toda a substância pela pele.",
                "A substância psicoativa perde todas as suas moléculas transformando-se em água pura.",
                "Os neurônios duplicam seu tamanho a cada semana tornando o cérebro imune ao envelhecimento."
            ],
            "A",
            "A tolerância resulta de adaptações homeostáticas neuronais (como dessensibilização e diminuição no número de receptores pós-sinápticos), requerendo doses crescentes para obter o efeito primário."
        ),
        (
            "O que caracteriza a 'Síndrome de Abstinência' quando um usuário dependente interrompe bruscamente o consumo de uma droga psicoativa como o álcool, tabaco ou opioides?",
            [
                "Um conjunto de sintomas físicos e psíquicos extremamente desagradáveis e dolorosos (ansiedade, tremores, taquicardia, insônia, cólicas) decorrentes do desequilíbrio neuroquímico pela falta da droga.",
                "Uma sensação de felicidade contínua e relaxamento absoluto sem nenhum desconforto corporal.",
                "A cura espontânea e instantânea de qualquer lesão prévia do fígado e dos pulmões em minutos.",
                "O crescimento acelerado de dentes novos na boca com fortalecimento das gengivas.",
                "Uma parada respiratória voluntária comandada pela mente sem nenhuma consequência fisiológica."
            ],
            "A",
            "A abstinência é a expressão clínica da neuroadaptação: com os circuitos dependentes da droga, sua remoção súbita gera descompensação simpática aguda, sofrimento psíquico e disfunção somática."
        ),
        (
            "A maioria das drogas com alto potencial de vício e dependência química atua sequestrando uma via cerebral ancestral fundamental para a sobrevivência da espécie. Como se denomina esse circuito neural?",
            [
                "Sistema de Recompensa Cerebral (via dopaminérgica mesolímbica).",
                "Arco reflexo medular somático inferior.",
                "Centro respiratório bulbar involuntário.",
                "Plexo solar entérico estomacal.",
                "Nódulo sinoatrial cardíaco direito."
            ],
            "A",
            "O Sistema de Recompensa (Área Tegmentar Ventral -> Núcleo Accumbens -> Córtex Pré-Frontal) utiliza dopamina para reforçar comportamentos de sobrevivência; drogas causam picos artificiais sequestrando esse circuito."
        )
    ]

    intermediarias = [
        (
            "O neurotransmissor Ácido Gama-Aminobutírico (GABA) é o principal mediador inibitório do sistema nervoso central humano. Ao acoplar-se aos receptores ionotrópicos GABA-A na membrana pós-sináptica, qual íon entra na célula e qual efeito elétrico isso acarreta?",
            [
                "Provoca o influxo de íons cloreto (Cl-), hiperpolarizando a membrana neuronal e tornando-a menos excitável e mais resistente ao disparo de potenciais de ação.",
                "Provoca o influxo maciço de íons sódio (Na+), disparando despolarizações elétricas ininterruptas no axônio.",
                "Causa a saída imediata de todas as proteínas nucleares para fora da fenda sináptica.",
                "Solidifica a água do citosol transformando a fenda sináptica em gel de celulose inerte.",
                "Neutraliza todas as cargas elétricas do neurônio transformando a célula em condutor de cobre."
            ],
            "A",
            "O receptor GABA-A é um canal de cloreto dependente de ligante: o influxo de Cl- negativo hiperpolariza a membrana (torna o interior mais negativo que -70 mV), inibindo o disparo neuronal."
        ),
        (
            "O Glutamato é o principal neurotransmissor excitatório do encéfalo. Qual é o papel biológico dos receptores glutamatérgicos do tipo NMDA e AMPA na plasticidade sináptica e formação de memórias no hipocampo?",
            [
                "Mediam a despolarização inicial (AMPA) e o influxo de íons cálcio (NMDA), disparando cascatas intracelulares que fortalecem a transmissão sináptica na Potenciação de Longa Duração (LTP).",
                "Impedem a passagem de qualquer impulso elétrico bloqueando a memória durante as aulas escolares.",
                "Dissolvem os dendritos neuronais transformando o hipocampo em uma cavidade de vácuo puro.",
                "Atuam produzindo suco pancreático que é transportado pelo sangue até os lobos temporais.",
                "São canais de ar que inflam o cérebro fazendo o crânio flutuar acima dos ombros."
            ],
            "A",
            "A ativação sequencial dos receptores AMPA (sódio) e NMDA (cálcio) no hipocampo é a base molecular da Potenciação de Longa Duração (LTP), mecanismo central do aprendizado e da consolidação de memórias."
        ),
        (
            "O álcool etílico (etanol) apresenta um mecanismo farmacológico complexo no encéfalo. Como ele altera simultaneamente a atividade dos receptores de GABA e de Glutamato para gerar seus efeitos depressores?",
            [
                "Atua como modulador alostérico positivo em receptores GABA-A (potencializando a inibição) e inibe simultaneamente os receptores excitatórios NMDA do glutamato, deprimindo a atividade cortical geral.",
                "Destrói todos os receptores GABA e transforma o glutamato em glicose alimentar no sangue.",
                "Bloqueia a absorção de oxigênio pelo cerebelo forçando os neurônios a realizarem fermentação alcoólica.",
                "Estimula exclusivamente os receptores de glutamato provocando contrações musculares hipercinéticas contínuas.",
                "O etanol não interage com receptores biológicos atuando apenas aquecendo fisicamente as membranas celulares."
            ],
            "A",
            "O etanol exerce efeito depressor duplo: facilita a ação inibitória do GABA nos receptores GABA-A e antagoniza a ação excitatória do glutamato nos receptores NMDA, deprimindo amplamente o SNC."
        ),
        (
            "A cocaína e o crack exercem seus efeitos estimulantes e altamente viciantes primordialmente através de qual ação bioquímica na fenda sináptica de neurônios monoaminérgicos?",
            [
                "Bloqueiam competitivamente os transportadores de recaptação de Dopamina (DAT), Noradrenalina (NET) e Serotonina (SERT), aprisionando esses neurotransmissores na fenda e hiperestimulando os circuitos cerebrais.",
                "Destroem as vesículas pré-sinápticas impedindo que o cérebro produza dopamina para sempre.",
                "Convertem o colesterol sérico em cristais de sal que perfuram a membrana pós-sináptica.",
                "Inibem os batimentos cardíacos forçando o fluxo de sangue a cessar nos vasos coronários.",
                "Estimulam a síntese acelerada de novas meninges que comprimem o encéfalo contra o crânio."
            ],
            "A",
            "Ao inibir o transportador DAT (e NET/SERT), a cocaína impede a remoção de dopamina da fenda sináptica: o neurotransmissor permanece ativado, hiperestimulando receptores de recompensa e do sistema simpático."
        ),
        (
            "As anfetaminas e metanfetaminas são estimulantes sintéticos poderosos. Diferentemente da cocaína, como as anfetaminas forçam o aumento de neurotransmissores monoaminérgicos na fenda sináptica?",
            [
                "Penetram no neurônio pré-sináptico, inibem o transportador vesicular VMAT2 e invertem a direção de transporte do DAT, forçando o efluxo ativo e maciço de dopamina do citosol para a fenda sináptica.",
                "Queimam as mitocôndrias pré-sinápticas eliminando o ATP do tecido cerebral em segundos.",
                "Bloqueiam a passagem de sangue na carótida provocando isquemia voluntária em repouso.",
                "Estimulam a fagocitose de todos os axônios mielinizados pelas células de Schwann do cérebro.",
                "Transformam o neurotransmissor GABA em noradrenalina através de fusão atômica de hidrogênio."
            ],
            "A",
            "Anfetaminas esvaziam vesículas via VMAT2 elevando a dopamina livre citosólica e fosforilam o transportador DAT, revertendo seu fluxo mecânico para 'cuspir' dopamina para fora do neurônio continuamente."
        ),
        (
            "A cafeína é a substância estimulante mais amplamente consumida pela humanidade. Qual é o seu mecanismo farmacológico molecular no cérebro que dissipa a sensação de sonolência e fadiga?",
            [
                "Atua como antagonista competitivo dos receptores de Adenosina (especialmente A1 e A2A), impedindo que a adenosina acumulada durante o estado de vigília se ligue e induza sonolência e inibição neural.",
                "Destrói o hormônio melatonina no sangue através de oxidação térmica acelerada pela água quente.",
                "Estimula diretamente os canais de cálcio cardíacos dispensando o uso de glicose pelo cérebro.",
                "Produz grandes quantidades de oxigênio gasoso dentro dos ventrículos cerebrais por eletrólise.",
                "Liga-se aos receptores de insulina forçando o cérebro a consumir apenas lipídios na vigília."
            ],
            "A",
            "A adenosina acumula-se no encéfalo durante a vigília como sinalizador de gasto energético celular promovendo sono; a cafeína bloqueia competitivamente os receptores A1/A2A sem ativá-los, afastando a sonolência."
        ),
        (
            "A nicotina presente no tabaco e nos dispositivos eletrônicos de fumar (vapes) é uma droga com altíssimo potencial de dependência física e psíquica. Em quais receptores do sistema nervoso ela atua diretamente?",
            [
                "Receptores Nicotínicos de Acetilcolina (nAChR, especialmente o subtipo alfa4-beta2) na Área Tegmentar Ventral, disparando a liberação maciça de dopamina no Núcleo Accumbens.",
                "Receptores de insulina no fígado estimulando a síntese de glicogênio na cavidade torácica.",
                "Receptores de hormônio tireoidiano acelerando o envelhecimento precoce dos ossos da face.",
                "Receptores de luz da retina humana provocando cegueira imediata após a primeira inalação.",
                "Receptores olfatórios do septo nasal convertendo o ar atmosférico em gás carbônico inerte."
            ],
            "A",
            "A nicotina mimetiza a acetilcolina nos receptores nAChR alfa4beta2 centrais: a despolarização resultante na Área Tegmentar Ventral aciona descargas de dopamina no circuito mesolímbico, consolidando a adicção."
        ),
        (
            "O Tetraidrocanabinol (THC), principal princípio ativo da maconha (*Cannabis sativa*), atua nos circuitos cerebrais mimetizando neurotransmissores lipídicos endógenos. Quais são esses receptores e ligantes fisiológicos?",
            [
                "Receptores Canabinoides CB1 (no encéfalo) e CB2 (no sistema imune), que fisiologicamente respondem aos endocanabinoides Anandamida e 2-Araquidonoilglicerol (2-AG).",
                "Receptores de glicose hepáticos e canabinoides de colágeno presentes nas articulações dos membros.",
                "Receptores de cálcio mineralizado que respondem a íons de ferro no interior das hemácias.",
                "Receptores de serotonina que respondem exclusivamente ao ácido fólico de vegetais verdes folhosos.",
                "Receptores de adrenalina pulmonares que impedem a entrada de ar durante a ventilação alveolar."
            ],
            "A",
            "O sistema endocanabinoide opera por sinalização retrógrada: anandamida e 2-AG regulam a liberação sináptica via receptores CB1; o THC liga-se aos receptores CB1 desregulando circuitos de memória, apetite e humor."
        ),
        (
            "Os opioides (como morfina, heroína, oxicodona e o potente fentanil sintético) são fármacos analgésicos potentes com elevadíssimo risco de dependência e overdose fatal. Qual é a causa cardeal da morte por overdose de opioides?",
            [
                "Depressão respiratória grave e fatal decorrente da inibição dos neurônios do centro respiratório bulbar no tronco encefálico (receptores opioides mu), levando à parada respiratória por asfixia.",
                "Rompimento mecânico instantâneo de todos os ossos do tórax por contração esquelética súbita.",
                "Hipertermia fulminante onde o cérebro atinge cem graus Celsius derretendo as meninges.",
                "Destruição imediata de todo o sangue circulante por coagulação arterial descontrolada.",
                "Crescimento acelerado do fêmur que perfura a artéria femoral em minutos após a dose."
            ],
            "A",
            "Opioides atuam em receptores mu-opioides nos núcleos do tronco encefálico (complexo pré-Bötzinger): dessensibilizam os neurônios ao estímulo de CO2, abolindo o drive ventilatório e causando morte por apneia fatal."
        ),
        (
            "Em situações de emergência médica por overdose aguda de opioides, qual fármaco antagonista competitivo de receptores de opioides é administrado para reverter a depressão respiratória e salvar a vida do paciente?",
            [
                "Naloxona (Narcan).",
                "Ácido acetilsalicílico (Aspirina).",
                "Insulina recombinante humana.",
                "Sulfato de glicose hipertônica.",
                "Dipirona sódica injetável."
            ],
            "A",
            "A naloxona é um antagonista opioide puro de altíssima afinidade: desaloja os opioides dos receptores mu em segundos, restabelecendo a ventilação pulmonar espontânea e revertendo o coma."
        ),
        (
            "A condução do impulso nervoso na fita axonal é de natureza puramente elétrica, enquanto a transmissão na fenda sináptica típica é de natureza química. Qual é a vantagem adaptativa da sinapse química sobre a sinapse elétrica direta?",
            [
                "Permite modulação complexa, amplificação ou inibição do sinal e transmissão estritamente unidirecional de informações entre circuitos neuronais.",
                "Garante que o impulso viaje com velocidade infinita sem nenhuma resistência no vácuo.",
                "Elimina a necessidade de oxigênio ou glicose para que o encéfalo funcione no repouso.",
                "Permite que os neurônios troquem de lugar no interior do crânio a cada novo aprendizado.",
                "Impede que substâncias químicas cruzem as artérias cerebrais durante o banho frio."
            ],
            "A",
            "Enquanto sinapses elétricas propagam correntes passivas bidirecionais invariáveis, sinapses químicas permitem plasticidade, integração de múltiplos sinais aferentes (somação espacial/temporal) e fluxo polarizado unidirecional."
        ),
        (
            "O Arco Reflexo Patelar (o clássico teste clínico do 'martelinho no joelho') é um exemplo de reflexo de estiramento miotático monossináptico. O que significa afirmar que ele é monossináptico?",
            [
                "Possui apenas uma única sinapse química no SNC, conectando diretamente o neurônio sensorial aferente do fuso neuromuscular ao motoneurônio eferente na medula espinhal, sem interneurônios no circuito primário.",
                "Ocorre apenas uma vez na vida do indivíduo sendo impossível repeti-lo após a infância.",
                "Requer que dez neurônios cerebrais morram para que o joelho consiga estender a perna.",
                "O comando motor é planejado voluntariamente pelo córtex pré-frontal durante o repouso.",
                "O reflexo só funciona quando o indivíduo fecha os olhos e prende a respiração pulmonar."
            ],
            "A",
            "Reflexos monossinápticos apresentam apenas uma sinapse no arco central: o axônio sensorial Ia vindo do fuso faz sinapse direta com o neurônio motor alfa no corno anterior da medula, gerando resposta em ~20 ms."
        ),
        (
            "O Sistema Nervoso Entérico (SNE), frequentemente apelidado de 'segundo cérebro', é composto por mais de 500 milhões de neurônios alojados nas paredes do trato gastrintestinal. Como se organizam esses plexos neuronais autônomos?",
            [
                "Organizam-se em dois plexos principais: o Plexo Mioentérico (de Auerbach, entre as camadas musculares, controlando a motilidade/peristaltismo) e o Plexo Submucoso (de Meissner, controlando secreções e fluxo sanguíneo local).",
                "São formados por fios de cabelo que se ligam ao estômago trazendo impulsos elétricos da cabeça.",
                "São compostos exclusivamente por células de gordura adiposa que não conduzem potenciais de ação.",
                "Localizam-se no interior do fígado e não possuem nenhuma conexão com os intestinos.",
                "Atuam apenas durante o congelamento dos alimentos no estômago impedindo a digestão química."
            ],
            "A",
            "O SNE possui autonomia para orquestrar o peristaltismo e secreção mesmo se desconectado do SNC: o plexo de Auerbach comanda a contração muscular e o de Meissner regula a secreção epitelial e absorção."
        ),
        (
            "No alcoolismo crônico grave, a interrupção súbita do consumo de bebidas alcoólicas pode deflagrar a emergência psiquiátrica potencialmente fatal denominada *Delirium Tremens*. Quais mecanismos neuroquímicos explicam esse quadro de hiperatividade extrema do SNC?",
            [
                "A retirada do etanol (que deprimia o SNC) desmascara a hipertrofia compensatória crônica dos receptores excitatórios NMDA e a dessensibilização dos receptores inibitórios GABA-A, gerando uma tempestade excitatória glutamatérgica e autonômica simpática desgovernada.",
                "O cérebro enche-se de água destilada que afoga os neurônios nos ventrículos encefálicos.",
                "As bactérias do intestino entram no crânio devorando a substância cinzenta do córtex frontal.",
                "Ocorre a destruição instantânea de todas as artérias coronárias pelo oxigênio do ar.",
                "A ausência de álcool congela o sangue no interior da medula espinhal em temperatura ambiente."
            ],
            "A",
            "No dependente crônico, o encéfalo adaptou-se produzindo mais receptores NMDA e menos GABA-A; sem o álcool depressor, o sistema descompensa em hiper-excitabilidade: tremores, convulsões, alucinações e colapso simpático."
        ),
        (
            "O uso inalatório crônico de solventes industriais e voláteis (como cola de sapateiro, tíner e 'loló'/cloreto de etila) provoca danos neurológicos graves e irreversíveis devidos prioritariamente a:",
            [
                "Sua intensa lipossolubilidade que dissolve e destrói as bainhas de mielina dos axônios no SNC e SNP (leucoencefalopatia e neuropatia periférica), além de asfixia química por substituição do oxigênio alveolar.",
                "Seu conteúdo de cálcio mineralizado que transforma todos os músculos em ossos rígidos.",
                "A transformação do encéfalo em madeira celulósica impenetrável a qualquer medicamento.",
                "Aumento extraordinário da capacidade auditiva permitindo escutar pensamentos alheios.",
                "Produção contínua de água pura que hidrata os rins curando a insuficiência renal crônica."
            ],
            "A",
            "Hidrocarbonetos voláteis são lipofílicos: dissolvem lipídios da bainha de mielina provocando desmielinização crônica grave, ataxia motora, perda cognitiva irreversível e arritmias cardíacas súbitas letais."
        ),
        (
            "A exposição precoce de adolescentes a substâncias psicoativas (como álcool, nicotina e maconha) é especialmente deletéria em relação ao cérebro adulto porque:",
            [
                "O Córtex Pré-Frontal — região encarregada do controle inibitório, planejamento a longo prazo e tomada de decisões — encontra-se em pleno desenvolvimento e mielinização até os 21-25 anos, sofrendo desorganização sináptica permanente.",
                "Os adolescentes possuem o crânio totalmente aberto sem nenhum osso protetor no encéfalo.",
                "O cérebro jovem é composto exclusivamente de sangue sem nenhum neurônio presente até os trinta anos.",
                "As drogas psicoativas curam o cérebro adulto mas destroem apenas indivíduos que frequentam a escola.",
                "O sistema nervoso na adolescência não possui receptores celulares sendo impermeável a substâncias químicas."
            ],
            "A",
            "O córtex pré-frontal é a última área encefálica a completar a poda sináptica e mielinização; substâncias psicoativas na juventude desregulam a neuroplasticidade, aumentando o risco vitalício de adicção e transtornos afetivos."
        ),
        (
            "O hormônio Melatonina é essencial para a regulação do ciclo circadiano (sono e vigília) no organismo humano. Qual glândula encefálica sintetiza a melatonina e qual estímulo ambiental inibe sua produção?",
            [
                "Glândula Pineal; sua secreção é inibida pela incidência de luz azul captada pelas células ganglionares intrinsecamente fotossensíveis da retina transmitida ao Núcleo Supraquiasmático.",
                "Hipófise anterior; sua secreção é inibida pelo consumo de água fria durante as refeições.",
                "Tireoide cervical; sua secreção é bloqueada pelo som alto de música nas noites escuras.",
                "Glândula adrenal; sua síntese é inibida pela ausência total de gravidade no espaço exterior.",
                "Pâncreas endócrino; sua liberação cessa quando o indivíduo come carboidratos refinados."
            ],
            "A",
            "A pineal secreta melatonina no escuro sob comando do marcapasso circadiano (NSQ hipotalâmico); fótons de luz (especialmente comprimentos de onda azuis de telas) inibem a via simpática que estimula a pineal."
        ),
        (
            "Em indivíduos que consomem Ecstasy (MDMA) em festas e festivais, um dos riscos fisiológicos agudos mais graves e frequentemente fatais associados à hipertermia maligna decorre da combinação de:",
            [
                "Liberação maciça de serotonina e dopamina associada à atividade motora extenuante contínua em ambientes quentes, desidratação e liberação excessiva de ADH com risco de hiponatremia dilucional.",
                "Congelamento súbito dos pulmões devido à quebra de moléculas de água em hidrogênio gasoso.",
                "Transformação da serotonina em ácido clorídrico concentrado que corrói os ventrículos cerebrais.",
                "Paralisação das artérias hepáticas impedindo a circulação de oxigênio nos dedos das mãos.",
                "Aumento da densidade óssea craniana que esmaga o cerebelo contra a medula cervical."
            ],
            "A",
            "O MDMA dispara hipertermia (via serotonina e estresse adrenérgico) e estimula a secreção inapropriada de ADH: ingestão compulsiva de água pura associada à perda de suor leva a hiponatremia severa, edema cerebral e óbito."
        ),
        (
            "Qual estrutura conjuntiva e fluida amortece o encéfalo e a medula espinhal contra choques mecânicos mecânicos contra as paredes ósseas do crânio e da coluna vertebral?",
            [
                "O Líquido Cefalorraquidiano (Líquor), que circula no espaço subaracnóideo entre as meninges aracnoide e pia-máter e no interior dos ventrículos cerebrais.",
                "O plasma sanguíneo espesso que circula sob altíssima pressão fora dos vasos capilares.",
                "O ar atmosférico puro que preenche todos os espaços vazios no interior da caixa craniana.",
                "Uma camada densa de cartilagem mineralizada aderida diretamente aos neurônios piramidais.",
                "A gordura subcutânea amarela que escorre dos músculos do pescoço para dentro do crânio."
            ],
            "A",
            "O líquor (LCR), produzido pelos plexos coróideos ventriculares, circula no espaço subaracnóideo provendo flutuabilidade hidrodinâmica (reduz o peso efetivo do cérebro de 1.400 g para ~50 g), drenagem e proteção mecânica."
        ),
        (
            "As abordagens contemporâneas em saúde pública e psiquiatria para o enfrentamento de transtornos decorrentes do uso de substâncias psicoativas baseiam-se em estratégias integradas que aliam prevenção, tratamento e 'Redução de Danos'. O que preconiza a Redução de Danos?",
            [
                "Um conjunto de políticas e intervenções pragmáticas de saúde pública voltadas a minimizar as consequências adversas sociais e de saúde associadas ao uso de drogas, sem exigir necessariamente a abstinência imediata como única condição de cuidado.",
                "A criminalização e encarceramento em massa de qualquer usuário independentemente de seu estado clínico.",
                "A proibição do atendimento médico em hospitais a pacientes que tenham consumido substâncias psicoativas.",
                "A distribuição de drogas adulteradas com venenos para forçar o medo na população juvenil.",
                "O cancelamento de todos os leitos psiquiátricos e a eliminação de pesquisas neurobiológicas sobre o vício."
            ],
            "A",
            "Redução de danos adota estratégias humanizadas e pragmáticas (ex: profilaxia de infecções, testagem de adulterantes, substituição farmacológica) para proteger a vida e dignidade de indivíduos vulneráveis."
        )
    ]

    dificeis = [
        (
            r"A biofísica da transmissão inibitória sináptica central apoia-se no receptor ionotrópico $\text{GABA}_A$, um canal pentamérico heterooligomérico transmembrana (canonicamente formado por subunidades $2\alpha_1 2\beta_2 1\gamma_2$). A ligação cooperativa de duas moléculas de GABA na interface $\alpha/\beta$ abre um poro seletivo a ânions monovalentes (predominantemente $\text{Cl}^-$). Pela equação de Nernst a $37^\circ\text{C}$ ($310\text{ K}$): $E_{\text{Cl}} = \frac{R \cdot T}{z \cdot F} \ln\left(\frac{[\text{Cl}^-]_o}{[\text{Cl}^-]_i}\right) = -61{,}5\text{ mV} \cdot \log_{10}\left(\frac{[\text{Cl}^-]_o}{[\text{Cl}^-]_i}\right)$. Em neurônios corticais adultos saudáveis, a concentração extracelular é $[\text{Cl}^-]_o = 130\text{ mmol/L}$ e a intracelular é mantida em baixos níveis $[\text{Cl}^-]_i = 6{,}5\text{ mmol/L}$ pela ação contínua do cotransportador ativo secundário extrusor $\text{KCC2}$ ($\text{K}^+-\text{Cl}^-$ simporte). Sabendo que o potencial de repouso da membrana neuronal é $V_m = -65\text{ mV}$: calcule o Potencial de Equilíbrio de Nernst para o cloreto ($E_{\text{Cl}}$) em milivolts ($\text{mV}$), determine a direção do fluxo de íons $\text{Cl}^-$ na abertura do receptor e explique como fármacos ansiolíticos benzodiazepínicos (que se ligam alostericamente à interface $\alpha/\gamma$) potencializam a corrente de cloreto sem atuar no sítio de ligante do GABA.",
            [
                r"O potencial de Nernst é E_Cl = -80,0 mV; como Vm (-65 mV) é mais despolarizado que E_Cl (-80 mV), o gradiente eletroquímico impulsiona o influxo passivo de íons Cl- para o citosol gerando hiperpolarização inibitória (IPSP); os benzodiazepínicos ligam-se alostericamente na interface alfa/gama aumentando a frequência de abertura do canal de Cl- na presença de GABA, intensificando a inibição sináptica.",
                "O potencial de Nernst do cloreto é zero milivolts e o GABA atua despolarizando o neurônio até +100 mV.",
                "O cloreto sai da célula provocando a queima das sinapses químicas por faíscas térmicas.",
                "Os benzodiazepínicos destroem o receptor GABA-A bloqueando completamente a passagem de cloreto.",
                "A equação de Nernst indica que o íon cloreto não sofre influência da diferença de concentração transmembrana."
            ],
            "A",
            r"Cálculo analítico do Potencial de Equilíbrio do Cloreto ($E_{\text{Cl}}$): Pela equação de Nernst aplicada a ânions monovalentes ($z = -1$): $E_{\text{Cl}} = -61{,}54\text{ mV} \cdot \log_{10}\left(\frac{130}{6{,}5}\right)$. A razão de concentrações iônicas é: $\frac{130}{6{,}5} = 20$. O logaritmo decimal é $\log_{10}(20) = \log_{10}(2 \times 10) \approx 0{,}30103 + 1{,}0 = 1{,}30103$. Multiplicando pelo termo termodinâmico: $E_{\text{Cl}} = -61{,}54\text{ mV} \times 1{,}30103 \approx -80{,}06\text{ mV} \approx -80\text{ mV}$. A Força Eletromotriz líquida atuando sobre o ânion cloreto é: $V_{\text{fem}} = V_m - E_{\text{Cl}} = -65\text{ mV} - (-80\text{ mV}) = +15\text{ mV}$. Como o ânion possui carga negativa, uma força eletromotriz positiva atrai cargas negativas para o interior celular: quando o canal abre-se, os ânions $\text{Cl}^-$ fluem espontaneamente do fluido extracelular para o citoplasma, empurrando o potencial de membrana de $-65\text{ mV}$ em direção a $-80\text{ mV}$ (*Potencial Pós-Sináptico Inibitório* - IPSP) e bloqueando o limiar de disparo de potenciais de ação.",
            r"Modulação alostérica conformacional por Benzodiazepínicos na interface $\alpha/\gamma$: Os benzodiazepínicos (como diazepam, clonazepam e midazolam) constituem o clássico arquétipo de moduladores alostéricos positivos. Eles não se ligam ao sítio catalítico do GABA (situado entre as subunidades $\alpha$ e $\beta$), mas a uma fenda estéreo-específica localizada na interface entre as subunidades $\alpha$ (com resíduo conservado de Histidina-101 nas isoformas $\alpha_1, \alpha_2, \alpha_3, \alpha_5$) e $\gamma_2$. A ligação do benzodiazepínico induz uma torção alostérica transmembrana sutil que estabiliza o estado conformacional aberto de alta afinidade pelo GABA: a constante de dissociação micro-molar do neurotransmissor cai drasticamente. Como demonstrado por registros de *patch-clamp* de canal único: os benzodiazepínicos não aumentam a condutância unitária do poro nem o tempo de abertura individual, mas aumentam significativamente a **frequência estocástica de eventos de abertura do canal** para uma dada concentração submáxima de GABA. Essa amplificação da corrente inibitória de $\text{Cl}^-$ explica sua potente ação clínica ansiolítica, sedativa, hipnótica e anticonvulsivante."
        ),
        (
            r"A base molecular da neuroplasticidade sináptica e da consolidação de memórias no hipocampo — circuito comumente desregulado pelo consumo crônico de álcool e psicoativos — é a **Potenciação de Longa Duração** (LTP) nas sinapses de fibras colaterais de Schaffer que inervam as células piramidais da área CA1. A transmissão basal é mediada por receptores ionotrópicos de glutamato do tipo **AMPA** (permeáveis primariamente a $\text{Na}^+$). Os receptores do tipo **NMDA** encontram-se simultaneamente presentes na membrana pós-sináptica, mas no potencial de repouso ($-70\text{ mV}$) seu poro encontra-se fisiologicamente bloqueado com $100\%$ de eficácia por um íon bivalente de **Magnésio** ($\text{Mg}^{2+}$). Descreva a estequeometria biofísica da estimulação tetânica de alta frequência que remove o bloqueio de $\text{Mg}^{2+}$ do receptor NMDA e analise como o influxo de cálcio subsequente ativa a quinase **CaMKII** ($\text{Ca}^{2+}/\text{Calmodulina-dependente Quinase II}$), induzindo sua autofosforilação em $\text{Thr}^{286}$ e a inserção exocítica de novos receptores AMPA na densidade pós-sináptica.",
            [
                r"A despolarização pós-sináptica intensa e prolongada mediada pelos receptores AMPA repele eletrostaticamente o íon Mg2+ para fora do poro do NMDA; íons Ca2+ invadem a espinha dendrítica ligando-se à calmodulina e ativando a CaMKII, que se autofosforila em Thr286 tornando-se constitutivamente ativa e promovendo a fosforilação e inserção de novos receptores AMPA na membrana, amplificando permanentemente a resposta sináptica.",
                "O magnésio dissolve o receptor NMDA transformando o canal iônico em osso hialino mineralizado.",
                "A CaMKII atua destruindo os dendritos neuronais para apagar memórias indesejadas durante o sono.",
                "O influxo de cálcio congela a espinha dendrítica impedindo qualquer comunicação química entre neurônios.",
                "A remoção do bloqueio de magnésio independe de voltagem elétrica operando apenas por calor térmico."
            ],
            "A",
            r"Mecanismo biofísico de remoção voltagem-dependente do bloqueio por Magnésio ($\text{Mg}^{2+}$): O receptor NMDA (heterotetrâmero formado por subunidades GluN1 e GluN2) abriga no centro de seu canal aquoso um resíduo estritamente conservado de asparagina (o sítio N do poro). No potencial de repouso ($-70\text{ mV}$), o íon hidratado $\text{Mg}^{2+}$ presente no fluido intersticial colapsa eletrostaticamente no sítio N devido à atração exercida pela negatividade interna da célula. Embora o glutamato e a coagonista glicina liguem-se aos seus sítios, a corrente iônica é nula porque o $\text{Mg}^{2+}$ atua como uma rolha física inamovível. Quando uma salva de potenciais de ação de alta frequência ($100\text{ Hz}$, estimulação tetânica) atinge o botão pré-sináptico, uma enxurrada contínua de glutamato atinge os receptores **AMPA**. O influxo massivo de $\text{Na}^+$ despolariza prolongadamente a espinha dendrítica pós-sináptica para potenciais positivos a $-30\text{ mV}$. Essa despolarização inverte a força elétrica no interior do poro: a repulsão eletrostática positiva expele mecanicamente o íon $\text{Mg}^{2+}$ para fora do canal de volta ao meio extracelular. Desobstruído, o canal NMDA torna-se magnificamente permeável a cátions, permitindo um influxo maciço de íons **Cálcio** ($\text{Ca}^{2+}$) diretamente no microdomínio da espinha dendrítica.",
            r"A cascata CaMKII-$\text{Thr}^{286}$ e o recrutamento de receptores AMPA: O aumento micromolar de cálcio no citosol da espinha dendrítica é decodificado pela proteína adaptadora *Calmodulina* ($\text{CaM}$). O complexo $\text{Ca}^{2+}/\text{CaM}$ liga-se às subunidades da colossal holoenzima dodecamérica **CaMKII** ($\text{Ca}^{2+}/\text{Calmodulina Quinase II}$), induzindo a exposição de seus domínios catalíticos. Uma subunidade ativada fosforila a subunidade adjacente no resíduo de **Treonina-286** ($\text{Thr}^{286}$): essa autofosforilação cruzada atua como um 'interruptor molecular mnemônico', impedindo a recombinação do domínio inibitório mesmo após os níveis de cálcio retornarem ao basal (*atividade autônoma constitutiva*). A CaMKII transloca-se e ancora-se diretamente à cauda citoplasmática do receptor NMDA na Densidade Pós-Sináptica ($\text{PSD}$). Ali, a CaMKII executa dois atos de plasticidade estrutural: 1) Fosforila a subunidade GluA1 dos receptores AMPA no resíduo $\text{Ser}^{831}$, aumentando a condutância elétrica unitária de canal de cada receptor AMPA já existente; 2) Fosforila proteínas transmembranares regulatórias (como a stargazina e $\text{PSD-95}$), promovendo a fusão exocítica de vesículas contendo pools de reserva de receptores AMPA e ancorando-os em massa na membrana pós-sináptica. Na próxima vez em que o neurônio pré-sináptico liberar um único pulso de glutamato, o número duplicado de receptores AMPA gerará um potencial excitatório pós-sináptico (EPSP) incomparavelmente mais vigoroso: a sinapse tornou-se potencializada e a informação foi consolidada molecularmente."
        ),
        (
            r"A neurobiologia do vício e da dependência química reside na reprogramação transcricional e estrutural do Circuito Mesolímbico Dopaminérgico de Recompensa (Área Tegmentar Ventral, ATV $\rightarrow$ Núcleo Accumbens, NAc $\rightarrow$ Córtex Pré-Frontal). Todas as substâncias com potencial de abuso (cocaína, morfina, nicotina, etanol, anfetaminas) induzem aumentos suprafisiológicos na concentração de Dopamina na fenda sináptica dos neurônios espinhosos médios ($\text{MSNs}$) do NAc que expressam receptores dopaminérgicos do tipo $\text{D}_1$ acoplados à proteína heterotrimérica $\text{G}_{\alpha s/\text{olf}}$. A curto prazo, a hiperativação da rota $\text{AMPc}-\text{PKA}-\text{CREB}$ eleva a transcrição de dinorfina e induz tolerância inicial. Contudo, sob exposição crônica repetida a longo prazo, ocorre a fosforilação estável e o acúmulo seletivo de uma isoforma proteica excepcionalmente resistente à degradação proteassomal: o fator de transcrição **$\Delta\text{FosB}$**. Explique a base molecular da estabilidade epigenética incomum do $\Delta\text{FosB}$ e descreva como a repressão e ativação gênica por ele orquestradas (como a indução da subunidade GluA2 do AMPA e a proliferação de espinhas dendríticas ramificadas nos MSNs) perpetuam a vulnerabilidade a recaídas e a 'fissura' (*craving*) por anos, mesmo após períodos prolongados de abstinência total.",
            [
                r"O Delta-FosB carece dos domínios terminais C de degradação da proteína FosB nativa e é fosforilado pela Cdk5 e CK2, conferindo uma meia-vida extraordinariamente longa de meses no Núcleo Accumbens; esse fator induz a superexpressão de receptores GluA2 e proliferação aberrante de espinhas dendríticas que hipersensibilizam o circuito de recompensa a gatilhos associados à droga, sustentando a fissura e o risco crônico de recaídas por anos.",
                "O Delta-FosB atua dissolvendo o DNA do Núcleo Accumbens transformando os neurônios em osso mineral estático.",
                "A dopamina atua quebrando as artérias cerebrais através de choques de alta voltagem térmica.",
                "A fissura por drogas é um fenômeno puramente imaginário sem nenhuma alteração molecular na cromatina.",
                "O receptor D1 atua inibindo a adenilil ciclase e eliminando a produção de dopamina em definitivo."
            ],
            "A",
            r"Bioquímica da estabilidade estrutural do fator de transcrição $\Delta\text{FosB}$: O gene *FosB* transcreve primariamente a proteína padrão FosB de comprimento total ($338\text{ aminoácidos}$), que se degrada rapidamente pelo proteassoma em poucas horas após um estímulo neural. Contudo, estímulos químicos intensos e repetidos induzidos por drogas psicoativas acionam um evento de *splicing alternativo* no éxon 4 do transcrito primário, gerando a isoforma truncada **$\Delta\text{FosB}$** (desprovida de 101 aminoácidos carboxi-terminais). A ausência dessa cauda C-terminal remove dois domínios degrons canônicos de ligação a ubiquitina-ligases. Mais notavelmente, o $\Delta\text{FosB}$ é fosforilado cataliticamente no resíduo de **Serina-27** pela quinase dependente de ciclina 5 ($\text{Cdk5}$) e pela caseína quinase 2 ($\text{CK2}$). Essa fosforilação protege a molécula contra a proteólise proteassomal: enquanto todos os outros fatores da família Fos desfazem-se em 1-2 horas, o $\Delta\text{FosB}$ exibe uma impressionante meia-vida biológica de **semanas e meses**. Com doses sucessivas de droga ao longo de semanas de abuso, o $\Delta\text{FosB}$ acumula-se estequiometricamente no núcleo dos neurônios espinhosos médios D1 do Núcleo Accumbens, atingindo concentrações que persistem ativas por meses a fio mesmo após a interrupção completa do consumo.",
            r"Remodelamento transcricional epigenético e a persistência da 'Fissura' (*Craving*): No núcleo, o $\Delta\text{FosB}$ forma heterodímeros ultra-estáveis com a proteína $\text{JunD}$. O complexo $\Delta\text{FosB/JunD}$ ancora-se a sequências de promotores contendo sítios AP-1 ($\text{Activator Protein-1}$), recrutando acetiltransferases de histonas e silenciadores epigenéticos que reprogramam a arquitetura transcricional do neurônio: 1) Induz a transcrição e inserção da subunidade *GluA2* dos receptores AMPA, tornando as sinapses glutamatérgicas temporariamente impermeáveis ao cálcio e desestabilizando os mecanismos normais de depressão sináptica; 2) Reprime a transcrição do gene da *Dinorfina*, eliminando o freio inibitório kappa-opioide sobre a liberação de dopamina; 3) Induz genes de remodelamento citoesquelético e ancoragem sináptica (como a quinase $\text{Cdk5}$, actina e caldesmona). Como demonstrado em microscopia confocal de alta resolução: o acúmulo de $\Delta\text{FosB}$ dispara uma **proliferação aberrante de novas espinhas dendríticas ramificadas** nos axônios dos MSNs do Núcleo Accumbens. Essa hipertrofia anatômica permanente hipersensibiliza os circuitos mesolímbicos aos estímulos ambientais e gatilhos emocionais previamente condicionados ao consumo da droga (locais de uso, companhias, estresse emocional). Mesmo após anos de abstinência física limpa, quando o indivíduo é exposto a um desses gatilhos visuais ou afetivos, o circuito modificado dispara um influxo glutamatérgico massivo que culmina no desejo compulsivo incontrolável de consumo (*fissura patológica*), explicando a natureza crônica e recidivante da dependência química na espécie humana."
        ),
        (
            r"O metabolismo hepático do álcool etílico ($\text{CH}_3\text{CH}_2\text{OH}$) no organismo humano ocorre primordialmente através da via oxidativa citoplasmática da **Álcool Desidrogenase** (ADH) seguida pela via mitocondrial da **Aldeído Desidrogenase-2** (ALDH2): $\text{Etanol} + \text{NAD}^+ \xrightarrow{\text{ADH}} \text{Acetaldeído} + \text{NADH} + \text{H}^+$, seguido de: $\text{Acetaldeído} + \text{NAD}^+ + \text{H}_2\text{O} \xrightarrow{\text{ALDH2}} \text{Acetato} + \text{NADH} + \text{H}^+$. A enzima citosólica ADH humana possui afinidade altíssima por etanol com constante de Michaelis-Menten extremamente baixa ($K_m \approx 0{,}5\text{ a } 2{,}0\text{ mmol/L} \approx 2{,}3\text{ a } 9{,}2\text{ mg/dL}$). Sabendo que o limite legal de alcoolemia na Lei Seca brasileira é zero e que a concentração plasmática associada a efeitos clínicos leves é de $10\text{ a } 20\text{ mmol/L}$ ($46\text{ a } 92\text{ mg/dL}$): explique por que a taxa de eliminação metabólica do álcool no sangue obedece a uma **Cinética de Eliminação de Ordem Zero** (taxa fixa e constante de $\sim 15-20\text{ mg/dL por hora}$ que não aumenta com doses maiores consumidas) e descreva as bases genéticas e clínicas do polimorfismo alélico **ALDH2*2** (comum em populações do Leste Asiático) e o mecanismo farmacológico do fármaco aversivo **Dissulfiram**.",
            [
                r"Com o Km da ADH muito abaixo das concentrações de consumo, a enzima opera permanentemente saturada em Vmax, eliminando uma quantidade fixa e constante de etanol por hora independentemente da dose (cinética de ordem zero); a mutação ALDH2*2 inativa a aldeído desidrogenase mitocondrial, provocando o acúmulo tóxico de acetaldeído plasmático (rubor facial, taquicardia, náuseas e hipotensão), mecanismo idêntico ao bloqueio farmacológico exercido pelo Dissulfiram.",
                "O metabolismo do álcool segue cinética de primeira ordem eliminando noventa por cento da dose em dois segundos.",
                "A mutação ALDH2*2 torna o fígado humano imune a qualquer efeito tóxico de bebidas fermentadas.",
                "O dissulfiram acelera a degradação do álcool transformando todo o etanol em suco de uva estomacal.",
                "A enzima ADH atua nos alvéolos pulmonares transformando o álcool líquido em oxigênio puro expirado."
            ],
            "A",
            r"Bioquímica da saturação enzimática e a Cinética de Ordem Zero: Pela clássica equação de cinética enzimática de Michaelis-Menten: $v = \frac{V_{\max} \cdot [S]}{K_m + [S]}$. O substrato álcool etílico atinge rapidamente concentrações plasmáticas da ordem de $[S] = 20\text{ mmol/L}$ após o consumo moderado de uma ou duas doses de bebida destilada ou fermentada. Como a isoforma hepática canônica da Álcool Desidrogenase ($\text{ADH1B}$) possui uma constante de saturação extraordinariamente baixa ($K_m \approx 1\text{ mmol/L}$), a concentração de álcool no sangue é cerca de vinte vezes superior ao $K_m$ ($[S] \gg K_m$). Quando $[S] \gg K_m$, a fração de sítios ativos ocupados atinge $100\%$ e a taxa metabólica atinge seu platô termodinâmico máximo: $v \approx V_{\max}$. A taxa de biotransformação torna-se rigorosamente independente da concentração de álcool no sangue: o fígado elimina uma quantidade constante e fixa de aproximadamente $7\text{ a } 10\text{ gramas de etanol puro por hora}$ (correspondente a um decréscimo linear fixo de cerca de $15\text{ a } 20\text{ mg/dL por hora}$ na alcoolemia). Beber doses maciças adicionais em curto espaço de tempo não acelera em absolutamente nada a taxa de depuração metabólica hepática; apenas satura as enzimas e prolonga o tempo em que o excesso de etanol livre circula no encéfalo, agravando o risco de coma alcoólico e depressão bulbar.",
            r"O polimorfismo inativador ALDH2*2 e a farmacologia aversiva do Dissulfiram: O produto primário da oxidação do etanol pela ADH é o **Acetaldeído** ($\text{CH}_3\text{CHO}$), um metabólito eletrofílico altamente reativo, carcinogênico e tóxico que forma adutos com proteínas e DNA. Em indivíduos saudáveis, a enzima mitocondrial **ALDH2** converte instantaneamente o acetaldeído em acetato inócuo ($K_m < 1\text{ }\mu\text{mol/L}$). Contudo, em aproximadamente $30\text{ a } 50\%$ das populações descendentes do Leste Asiático (chineses, japoneses e coreanos), ocorre uma substituição pontual de nucleotídeo no gene *ALDH2* (mutação $\text{Glu504Lys}$, o alelo dominante **ALDH2*2**). Essa mutação desestabiliza a formação do tetrâmero funcional da enzima: indivíduos heterozigotos possuem apenas $10\%$ da atividade catalítica e homozigotos apresentam atividade enzimática nula. Ao ingerirem mesmo quantidades mínimas de álcool, o acetaldeído acumula-se no sangue em concentrações dez a vinte vezes superiores ao normal em minutos, disparando a violenta *Síndrome do Rubor Asiático* (*Alcohol Flushing Response*): vasodilatação facial intensa com eritema escarlate, taquicardia paroxística, cefaleia pulsátil lancinante, sudorese e náuseas severas. Esse exato mecanismo patológico é mimetizado farmacologicamente no tratamento do alcoolismo pelo fármaco **Dissulfiram** (Antabuse): o dissulfiram reage covalentemente com o resíduo de cisteína catalítica da ALDH2, inativando a enzima de forma irreversível. Se o paciente sob uso de dissulfiram ingerir álcool, o acúmulo fulminante de acetaldeído gera sintomas aversivos violentos que condicionam o indivíduo a evitar o consumo etílico."
        ),
        (
            r"Os distúrbios da motricidade voluntária observados no sistema nervoso — tais como os tremores de repouso, rigidez em roda dentada, acinesia e instabilidade postural que caracterizam a **Doença de Parkinson**, ou a descoordenação motora provocada pelo abuso de neurotoxinas — resultam da desregulação dos circuitos dos **Gânglios da Base** (Estriado, Globo Pálido interno/externo, Núcleo Subtalâmico e Substância Negra). O modelo funcional clássico de Albin-Delong postula que o controle do movimento é mediado pelo equilíbrio dinâmico antagônico entre a **Via Direta** (que facilita e inicia o movimento voluntário através de neurônios estriatais que expressam receptores dopaminérgicos $\text{D}_1$ acoplados à proteína $\text{G}_{\alpha s}$) e a **Via Indireta** (que inibe e freia movimentos indesejados através de neurônios que expressam receptores dopaminérgicos $\text{D}_2$ acoplados à proteína $\text{G}_{\alpha i}$). Descreva a cascata sináptica pela qual a projeção nigroestriatal dopaminérgica originada na **Substância Negra *pars compacta*** ($\text{SNc}$) modula simultaneamente ambas as vias promovendo o movimento, e fundamente por que a degeneração seletiva de mais de $70\%$ desses neurônios dopaminérgicos pigmentados com neuromelanina acarreta a hiperatividade do Núcleo Subtalâmico e do Globo Pálido Interno, resultando no bloqueio talâmico e na acinesia parkinsoniana.",
            [
                r"A dopamina liberada pela substância negra ativa a Via Direta via D1 (desinibindo o tálamo e facilitando o movimento) e inibe a Via Indireta via D2 (desligando o freio motor); na Doença de Parkinson, a morte dos neurônios dopaminérgicos da SNc desativa a Via Direta e hiperativa a Via Indireta, levando à hiperatividade inibidora do Globo Pálido Interno que silencia os núcleos motores do tálamo, bloqueando a iniciação dos movimentos voluntários.",
                "A substância negra queima os ossos dos dedos provocando tremores por aquecimento térmico periférico.",
                "A via direta bloqueia todos os movimentos corporais e a via indireta comanda os batimentos cardíacos.",
                "O receptor D2 atua acelerando a síntese de mielina nas células de Schwann periféricas do pé.",
                "A doença de Parkinson é uma infecção bacteriana do cerebelo tratada exclusivamente com antibióticos orais."
            ],
            "A",
            r"O circuito clássico dos Gânglios da Base e a dualidade dopaminérgica D1/D2: Os gânglios da base operam como um filtro computational cortico-estriado-tálamo-cortical que seleciona e refina os programas motores apropriados executados pelo córtex pré-motor: 1) A **Via Direta (Pró-Cinética):** neurônios espinhosos médios do estriado projetam-se diretamente para o complexo eferente inibitório principal do circuito: o Globo Pálido Interno ($\text{GPi}$) e a Substância Negra *pars reticulata* ($\text{SNr}$). Esses neurônios expressam receptores **$\text{D}_1$** acoplados a $\text{G}_s$. Quando a dopamina ativa os receptores $\text{D}_1$, os neurônios estriatais liberam GABA no $\text{GPi}/\text{SNr}$, inibindo-o intensamente. Como o $\text{GPi}$ normalmente mantém os núcleos motores do Tálamo ($\text{VA/VL}$) sob inibição tônica contínua: a inibição do inibidor (*desinibição talâmica*) liberta os neurônios talâmicos excitatórios para dispararem impulsos glutamatérgicos de volta ao córtex motor, facilitando o início e a fluidez do movimento voluntário; 2) A **Via Indireta (Anti-Cinética):** neurônios estriatais projetam-se para o Globo Pálido Externo ($\text{GPe}$), que inibe o Núcleo Subtalâmico ($\text{STN}$). O $\text{STN}$, por sua vez, dispara projeções excitatórias glutamatérgicas vigorosas sobre o $\text{GPi}$. Esses neurônios estriatais expressam receptores **$\text{D}_2$** acoplados a $\text{G}_i$. A dopamina ligada aos receptores $\text{D}_2$ *inibe* esses neurônios: a Via Indireta é desligada, impedindo o Núcleo Subtalâmico de hiperestimular o $\text{GPi}$. A ação convergente da Dopamina nigral é, portanto, magnificamente sinérgica: ela pisa no acelerador da Via Direta e solta o freio da Via Indireta, promovendo o movimento coordenado.",
            r"Fisiopatologia da degeneração nigroestriatal na Doença de Parkinson: Na Doença de Parkinson, ocorre a morte apoptótica progressiva e seletiva dos neurônios dopaminérgicos da Substância Negra *pars compacta* ($\text{SNc}$), associada ao acúmulo intracelular patológico de agregados proteicos insolúveis de $\alpha$-sinucleína mal enovelada (*Corpos de Lewy*). Quando as perdas neuronais ultrapassam o limiar crítico de $60\text{ a } 70\%$, a concentração de dopamina no estriado despenca em mais de $80\%$. As consequências funcionais nos circuitos são duplamente desastrosas: 1) A Via Direta fica privada do estímulo ativador $\text{D}_1$, enfraquecendo a inibição fásica sobre o $\text{GPi}$; 2) A Via Indireta perde o controle inibitório $\text{D}_2$: desinibidos, os neurônios da via indireta disparam continuamente sobre o $\text{GPe}$, o qual desinibe o **Núcleo Subtalâmico** ($\text{STN}$). Hiperativo e em disparo contínuo de alta frequência, o $\text{STN}$ descarrega uma enxurrada glutamatérgica sustentada sobre o $\text{GPi}/\text{SNr}$. O complexo $\text{GPi}/\text{SNr}$ entra em estado de hiperatividade crônica e descarrega um bombardeio inibitório GABAérgico implacável sobre os núcleos motores ventrais do Tálamo. O Tálamo motor é 'amordaçado' e silenciado: os comandos de despolarização não alcançam o córtex motor primário. Essa paralisia funcional talâmica manifesta-se clinicamente como **Acinesia e Bradicinesia** (incapacidade de iniciar movimentos ou extrema lentidão motora), congelamento da marcha (*freezing*), perda da mímica facial (*fácies em máscara*) e a clássica rigidez plástica em cano de chumbo."
        ),
        (
            r"A **Síndrome Serotoninérgica** (ou toxicidade da serotonina) é uma emergência toxicológica e psiquiátrica potencialmente fatal decorrente da estimulação iatrogênica ou recreativa excessiva dos receptores serotoninérgicos no sistema nervoso central e periférico. Esse quadro clínico fulminante é frequentemente precipitado pelo uso concomitante ou pela interação farmacológica entre substâncias psicoativas que elevam os níveis de serotonina por mecanismos distintos: como a associação entre **Inibidores da Monoamina Oxidase** (IMAOs, como a tranilcipromina ou harmina que impedem a degradação mitocondrial de 5-HT) e inibidores seletivos de recaptação de serotonina (ISRSs, como a fluoxetina), ou o consumo simultâneo de **MDMA** (Ecstasy, que força a liberação massiva vesicular) com substâncias dopadas. Descreva a hiperestimulação dos subtipos de receptores serotoninérgicos centrais e periféricos implicados na gênese da tríade clássica da síndrome (hiperatividade autonômica, alterações do estado mental e distúrbios neuromusculares com clônus) e explique por que a **Hipertermia Maligna Severa** ($> 41^\circ\text{C}$) decorrente de clônus contínuo e desacoplamento mitocondrial esquelético induz rabdomiólise aguda, coagulação intravascular disseminada (CIVD) e falência de múltiplos órgãos.",
            [
                r"A tempestade serotoninérgica decorre da hiperativação maciça dos receptores 5-HT2A e 5-HT1A centrais e periféricos; a tríade clínica combina delírio/agitação mental, tempestade simpática autonômica e hiper-reatividade neuromuscular (rigidez e clônus espontâneo); as contrações musculares tetânicas violentas ininterruptas geram calor metabólico extremo elevando a temperatura corporal a mais de 41 graus, disparando destruição muscular maciça (rabdomiólise), falência renal por mioglobina e choque séptico-inflamatório fatal.",
                "A síndrome serotoninérgica congela a temperatura corporal para zero grau paralisando o coração a frio.",
                "Os receptores de serotonina são canais de ar que inflam o estômago curando a febre em segundos.",
                "O MDMA atua como um antibiótico potente que esteriliza os vírus do cérebro sem nenhum efeito colateral.",
                "A hipertermia é provocada exclusivamente pela perda de água através dos poros da sola dos pés."
            ],
            "A",
            r"Farmacodinâmica molecular da Toxicidade Serotoninérgica: Em condições fisiológicas basais, a serotonina ($5\text{-hidroxitriptamina}$, $5\text{-HT}$) é estritamente regulada pelo transportador de recaptação $\text{SERT}$ e pela enzima mitocondrial $\text{MAO-A}$. Quando fármacos que bloqueiam a recaptação ($\text{ISRSs}$, venlafaxina), bloqueiam a degradação ($\text{IMAOs}$) e revertem o transportador forçando o efluxo ativo ($\text{MDMA}$, anfetaminas) agem simultaneamente, a concentração de $5\text{-HT}$ na fenda sináptica dispara para níveis centenas de vezes superiores ao teto biológico. Ocorre uma hiperestimulação desenfreada e indiscriminada de múltiplos subtipos de receptores serotoninérgicos: 1) Receptores pós-sinápticos **$5\text{-HT}_{2\text{A}}$** no córtex, núcleos da rafe e medula espinhal: sua ativação excessiva deflagra a hiperatividade neuromuscular (hiperreflexia miotática, clônus ocular, clônus inducible e espontâneo nos membros inferiores e rigidez muscular); 2) Receptores **$5\text{-HT}_{1\text{A}}$** hipotalâmicos e límbicos: hiperestimulam a termorregulação central e disparam alterações neuropsiquiátricas agudas (ansiedade desmedida, agitação psicomotora violenta, confusão mental e delírio); 3) Receptores $5\text{-HT}$ autonômicos periféricos: geram uma tempestade simpática periférica maciça caracterizada por taquicardia paroxística, hipertensão arterial lábil, midríase pupilar extrema, sudorese profusa e diarreia osmótica hipercinética.",
            r"A catástrofe metabólica da Hipertermia Fulminante e colapso de múltiplos órgãos: O elemento letal e mais temido da Síndrome Serotoninérgica é a **Hipertermia Maligna Central e Periférica**. Diferentemente da febre comum infecciosa (onde o hipotálamo apenas ajusta o termostato sob ação de prostaglandinas e antipiréticos conseguem debelar o quadro), a hipertermia na síndrome serotoninérgica resulta de uma violenta produção primária de calor mecânico e metabólico: o clônus muscular ininterrupto e a rigidez tetânica generalizada geram um trabalho mecânico anaeróbio extenuante nas fibras musculares esqueléticas. Em minutos, a temperatura corporal ultrapassa o limite termodinâmico seguro de $40^\circ\text{C}$, atingindo com frequência níveis colapsantes de $41{,}5\text{ a } 43^\circ\text{C}$. Em temperaturas superiores a $41^\circ\text{C}$: as enzimas celulares sofrem desnaturação térmica irreversível; as membranas dos miócitos rompem-se em necrose isquêmica maciça (*Rabdomiólise*), descarregando toneladas de mioglobina intracelular e potássio na corrente sanguínea. A mioglobina precipita-se nos túbulos renais sob pH ácido, precipitando Insuficiência Renal Aguda anúrica fulminante; o potássio livre extracelular causa arritmias ventriculares mortais; o endotélio capilar desintegra-se desencadeando coagulação intravascular disseminada ($\text{CIVD}$) com tromboses microvasculares e hemorragias internas generalizadas, levando à Síndrome da Disfunção de Múltiplos Órgãos e óbito em poucas horas caso não haja bloqueio imediato com antagonistas específicos de receptores $5\text{-HT}_{2\text{A}}$ (como a *Cipro-heptadina*) associado a sedação profunda e paralisia muscular farmacológica na UTI."
        ),
        (
            r"O centro gerador do ritmo respiratório automático inconsciente localiza-se no tronco encefálico e é orquestrado por um agrupamento milimétrico de neurônios marcapasso no bulbo ventrolateral denominado **Complexo Pré-Bötzinger** (pré-BötC), descoberto por Jeffrey Smith e Jack Feldman em 1991. Esses neurônios marcapasso exibem oscilações rítmicas intrínsecas de despolarização espontânea impulsionadas pela **Corrente de Sódio Persistente** ($I_{\text{NaP}}$) e por canais de cátions não específicos ativados por cálcio ($I_{\text{CAN}}$), gerando as rajadas de disparo que ativam os motoneurônios do nervo frênico e contraem o músculo diafragma na inspiração pulmonar. Explique o mecanismo eletrofisiológico e molecular exato pelo qual substâncias da classe dos **Opioides** (como heroína, fentanil e morfina) provocam a cessação imediata da ventilação pulmonar (apneia central e overdose fatal), detalhando como o acoplamento do receptor **$\mu$-Opioide** (MOR) à proteína heterotrimérica **$\text{G}_{\alpha i/o}$** inibe a corrente $I_{\text{NaP}}$, fecha canais de cálcio do tipo P/Q/N e abre canais retificadores de potássio ativados por proteína G (**GIRK**), hiperpolarizando e silenciando os neurônios inspiratórios do complexo pré-Bötzinger.",
            [
                r"Os opioides ligam-se aos receptores mu acoplados a Gi/o expressos densamente nos neurônios do complexo pré-Bötzinger; a subunidade Gi inibe a adenilil ciclase e a subunidade G-beta-gama abre canais de potássio GIRK hiperpolarizando a célula e inibindo a corrente marcapasso INaP, silenciando completamente o circuito gerador de ritmo inspiratório com colapso respiratório fatal em apneia.",
                "Os opioides dissolvem o diafragma transformando os músculos torácicos em gordura líquida.",
                "O complexo pré-Bötzinger localiza-se no joelho e comanda a respiração através de tendões mecânicos.",
                "A proteína Gi acelera a respiração para mais de quinhentas incursões por minuto dessecando os pulmões.",
                "O receptor mu-opioide atua abrindo canais de ferro que magnetizam o bulbo craniano."
            ],
            "A",
            r"A biofísica marcapasso do Complexo Pré-Bötzinger e a Corrente Persistente de Sódio ($I_{\text{NaP}}$): A respiração rítmica é a única função motora vegetativa sem a qual a vida cessa em escassos minutos. No interior da coluna respiratória ventral do bulbo, o **Complexo pré-Bötzinger** abriga uma população especializada de interneurônios excitatórios glutamatérgicos derivados do fator de transcrição $\text{Dbx1}$. Esses neurônios possuem uma propriedade biofísica única: exibem disparos em rajadas rítmicas automáticas (*bursting pacemaker activity*). Durante a fase expiratória silenciosa de repouso ($-60\text{ mV}$), uma fração diminuta de canais de sódio voltagem-dependentes não sofre inativação rápida por comporta $h$, gerando uma condutância lenta e sustentada denominada **Corrente de Sódio Persistente** ($I_{\text{NaP}}$). Essa corrente $I_{\text{NaP}}$ empurra o potencial de membrana lentamente para valores mais despolarizados, ativando canais de cálcio de baixa voltagem e ativando a corrente catiônica $I_{\text{CAN}}$. Ao cruzar o limiar, o complexo pré-BötC dispara uma rajada síncrona de potenciais de ação excitatórios que viaja pela medula cervical até os motoneurônios dos segmentos $\text{C}_3-\text{C}_5$ do nervo frênico: o diafragma abaixa-se, o tórax expande-se e a inspiração ocorre.",
            r"O silenciamento celular por Opioides via Receptores MOR e Canais GIRK: A imensa maioria dos neurônios do complexo pré-Bötzinger expressa em suas membranas a maior densidade de **Receptores $\mu$-Opioides** ($\text{MOR}$) de todo o sistema nervoso central. Os receptores $\text{MOR}$ são receptores metabotrópicos acoplados estritamente à proteína heterotrimérica inibidora sensível à toxina pertussis **$\text{G}_{\alpha i/o}$**. Quando uma molécula altamente potente e lipofílica como o *Fentanil* atravessa a barreira hematoencefálica e liga-se ao sítio ortostérico do receptor $\text{MOR}$, desencadeia-se uma tempestade eletrofisiológica inibitória trifásica devastadora: 1) A subunidade $\text{G}\alpha_i$ dissocia-se e inibe a enzima *Adenilil Ciclase*, despencando os níveis basais de $\text{AMPc}$ e inativando a Proteína Quinase A ($\text{PKA}$): sem fosforilação pela PKA, a condutância da corrente marcapasso $I_{\text{NaP}}$ é severamente deprimida; 2) Simultaneamente, o dímero livre de subunidades **$\text{G}\beta\gamma$** migra lateralmente pelo folheto interno da bicamada lipídica e ancora-se diretamente nos canais de Potássio Retificadores de Entrada Ativados por Proteína G (**GIRK1/GIRK2** / Kir3). Os canais GIRK abrem-se com altíssima probabilidade, forçando um efluxo massivo de íons $\text{K}^+$ que **hiperpolariza a membrana marcapasso para valores abaixo de $-75\text{ mV}$**; 3) O dímero $\text{G}\beta\gamma$ bloqueia os canais de cálcio voltagem-dependentes do tipo N e P/Q no terminal pré-sináptico, impedindo a exocitose de vesículas de glutamato. Sob essa profunda hiperpolarização e desacoplamento sináptico, o complexo pré-Bötzinger é silenciado: as oscilações marcapasso cessam completamente. O comando neural para o nervo frênico desaparece: o diafragma paralisa em expiração passiva e o paciente entra em **Apneia Central Obstrutiva Fatal**, sucumbindo por hipóxia anóxica e parada cardíaca em menos de cinco minutos se a ventilação artificial e o resgate com Naloxona não forem instituídos imediatamente."
        ),
        (
            r"O fuso neuromuscular é o mecanorreceptor proprioceptivo intrafusal encarregado de monitorar o comprimento muscular e a velocidade de estiramento do músculo esquelético. No reflexo miotático patelar, a percussão mecânica rápida do ligamento patelar deforma as terminações anuloespirais das fibras sensoriais primárias do tipo **Ia** que envolvem as fibras intrafusais em bolsa nuclear. Essa deformação abre canais mecano-sensíveis ativados por estiramento da família **Piezo2**, gerando um potencial gerador que atinge o limiar e dispara potenciais de ação até o corno posterior da medula espinhal. Analise a arquitetura de fiação sináptica central desse arco reflexo, detalhando a sinapse **monossináptica direta** com os motoneurônios alfa homônimos do músculo quadríceps femoral e o circuito de **Inibição Recíproca Dissináptica** (mediado pelo interneurônio inibitório Ia glicinérgico) que relaxa o músculo antagonista semitendíneo/bíceps femoral.",
            [
                r"A fibra aferente Ia faz sinapse monossináptica excitatória glutamatérgica direta com o motoneurônio alfa do quadríceps (contraindo o músculo) e emite simultaneamente um ramo colateral que excita um interneurônio inibitório Ia medular, o qual secreta o neurotransmissor Glicina sobre o motoneurônio do músculo antagonista, hiperpolarizando-o e forçando seu relaxamento imediato para viabilizar a extensão da perna.",
                "O fuso neuromuscular queima os tendões articulares liberando vapor de alta pressão dentro da cápsula sinovial.",
                "A fibra Ia conecta-se ao cerebelo antes de retornar à perna em um trajeto que consome mais de duas horas.",
                "O reflexo patelar depende da inibição dos batimentos cardíacos que desviam todo o sangue para o joelho.",
                "A inibição recíproca decorre da contração violenta de ambos os músculos simultaneamente travando o membro."
            ],
            "A",
            r"Mecanotransdução e a sinapse monossináptica excitatória do quadríceps: O estiramento mecânico brusco do tendão patelar estica as fibras intrafusais em bolsa nuclear do fuso. Os canais Piezo2 abrem-se por tensão mecânica da bicamada: o influxo catiônico despolariza a terminação anuloespiral da fibra aferente grossa mielinizada do tipo $\text{Ia}$ ($12-20\text{ }\mu\text{m}$ de diâmetro, velocidade de condução de $70-120\text{ m/s}$). O potencial de ação penetra na medula espinhal pela raiz dorsal e atinge o corno anterior da substância cinzenta. Ali, a terminação axônica da fibra $\text{Ia}$ faz uma **sinapse monossináptica direta** com o corpo celular dos motoneurônios alfa ($\alpha$) que inervam as fibras extrafusais do mesmo músculo estirado (o quadríceps femoral). A liberação de glutamato gera um potencial excitatório pós-sináptico ($\text{EPSP}$) supra-limiar: o motoneurônio dispara e o quadríceps contrai-se bruscamente em menos de $20\text{ ms}$, estendendo a perna.",
            r"O circuito de Inibição Recíproca dissináptica mediado por Glicina: Para que a perna possa se projetar para a frente com eficiência biomecânica sem sofrer resistência antagônica elástica, a musculatura flexora posterior da coxa (os músculos isquiotibiais: bíceps femoral, semitendíneo e semimembranoso) deve relaxar obrigatoriamente e simultaneamente. No interior da substância cinzenta medular, o axônio aferente $\text{Ia}$ emite um ramo colateral que sinapta com um **Interneurônio Inibitório $\text{Ia}$**. O interneurônio inibitório despolariza-se e seu axônio faz sinapse com os corpos celulares dos motoneurônios alfa que inervam a musculatura isquiotibial antagonista. Esse interneurônio secreta o neurotransmissor inibitório **Glicina**: a glicina liga-se aos receptores ionotrópicos glicinérgicos pós-sinápticos ($\text{GlyR}$), abrindo canais de cloreto ($\text{Cl}^-$) que hiperpolarizam o motoneurônio flexor para $-80\text{ mV}$. Silenciados e impedidos de disparar, os músculos isquiotibiais relaxam passivamente (*Inibição Recíproca Dissináptica*), permitindo a extensão fluida e instantânea da articulação do joelho."
        ),
        (
            r"A biofísica da propagação de correntes iônicas ao longo de processos neuronais é modelada quantitativamente pela **Teoria dos Cabos de William Thomson (Lord Kelvin)** adaptada a axônios biológicos. A atenuação espacial de uma voltagem submáxima ao longo do comprimento axônico $x$ obedece à equação diferencial: $V(x) = V_0 \cdot e^{-x/\lambda}$, onde $\lambda$ é a **Constante de Espaço** (comprimento de atenuação eletrotônica), definida formalmente como: $\lambda = \sqrt{\frac{r_m}{r_i}}$, sendo $r_m$ a resistência elétrica específica transmembrana por unidade de comprimento ($\Omega \cdot \text{cm}$) e $r_i$ a resistência longitudinal interna específica do axoplasma ($\Omega / \text{cm}$). Em um axônio mielinizado saudável, a espessa bainha de mielina confere altíssima resistência de membrana $r_m$, garantindo uma ampla constante de espaço ($\lambda \approx 2{,}0\text{ mm}$). Considere um indivíduo cronicamente exposto à inalação de solventes orgânicos industriais contendo **n-Hexano**, cujo metabólito tóxico **2,5-hexanodiona** promove a reticulação covalente de neurofilamentos, desencadeando edema axonal severo e desmielinização química que colapsa a resistência de membrana $r_m$ para apenas $4\%$ do seu valor basal original ($r_m' = 0{,}04 r_m$). Calcule a nova constante de espaço $\lambda'$ em milímetros e deduza a causa biofísica pela qual a corrente despolarizante dissipa-se antes de atingir o nodo de Ranvier subsequente (situado a $1{,}0\text{ mm}$ de distância), gerando falha de condução e polineuropatia periférica motora grave.",
            [
                r"A nova constante de espaço cai para lambda' = 0,4 mm (um quinto do valor original); como o próximo nodo situa-se a 1,0 mm (uma distância correspondente a 2,5 constantes de espaço lambda), a voltagem dissipa-se exponencialmente para menos de 8% da amplitude inicial, caindo muito abaixo do limiar de abertura dos canais NaV, resultando em bloqueio de condução eletrotônica e paralisia neuromuscular.",
                "A constante de espaço sobe para dez milímetros fazendo os nervos conduzirem choques que queimam a pele.",
                "A resistência de membrana não afeta a condução elétrica de acordo com a conservação da massa de Lavoisier.",
                "O n-hexano transforma os axônios em tubos de vácuo onde a corrente elétrica viaja na velocidade da luz.",
                "A nova constante de espaço calculada é rigorosamente zero milímetros extinguindo o encéfalo humano."
            ],
            "A",
            r"Cálculo quantitativo da Constante de Espaço ($\lambda$): Pela fórmula da teoria dos cabos: $\lambda = \sqrt{\frac{r_m}{r_i}}$. Se $r_m$ é reduzido para $4\%$ ($0{,}04$) do seu valor original mantendo $r_i$ inalterado: $\lambda' = \sqrt{\frac{0{,}04 \cdot r_m}{r_i}} = \sqrt{0{,}04} \cdot \sqrt{\frac{r_m}{r_i}} = 0{,}20 \cdot \lambda_0$. Como a constante de espaço original era $\lambda_0 = 2{,}0\text{ mm}$: $\lambda' = 0{,}20 \times 2{,}0\text{ mm} = 0{,}40\text{ mm}$ (apenas $400\text{ }\mu\text{m}$). Isso demonstra que a distância na qual uma despolarização passiva decai para $1/e$ ($\approx 36{,}8\%$) de seu valor inicial foi encolhida de dois milímetros para meros quatrocentos micrômetros.",
            r"Biofísica do Bloqueio de Condução e a dissipação submáxima: No axônio mielinizado normal, a distância internodal geométrica entre dois Nodos de Ranvier sucessivos é de aproximadamente $L = 1{,}0\text{ mm}$. Com a desmielinização química provocada pelo metabólito 2,5-hexanodiona do solvente n-hexano, a razão de decaimento espacial até o nodo seguinte passa a ser: $\frac{L}{\lambda'} = \frac{1{,}0\text{ mm}}{0{,}4\text{ mm}} = 2{,}5$ constantes de espaço. Pela lei do decaimento exponencial: $V(1{,}0\text{ mm}) = V_0 \cdot e^{-2{,}5} \approx V_0 \times 0{,}082$ (menos de $8{,}2\%$ da voltagem de disparo original). Um potencial de ação que desponta com $+30\text{ mV}$ no nodo inicial atenua-se para menos de $+2{,}5\text{ mV}$ ao alcançar o nodo subsequente. Como o limiar de ativação dos canais de sódio voltagem-dependentes $\text{Na}_V1.6$ exige uma despolarização de pelo menos $+15\text{ mV}$ acima do potencial de repouso, a corrente residual que atinge o nodo desnudado é esterilmente insuficiente para abrir as comportas $m$: o fator de segurança desaba abaixo de $1$. O impulso elétrico dissipa-se e morre no segmento internodal (*Bloqueio de Condução Axonal*), manifestando-se clinicamente na clássica *Polineuropatia Tóxica por Solventes*, caracterizada por paresia flácida progressiva 'em luva e bota', atrofia muscular e perda crônica de reflexos tendinosos profundos."
        ),
        (
            r"A farmacodinâmica da **Nicotina** no sistema nervoso central apoia-se em sua afinidade nanomolar pelos receptores nicotínicos de acetilcolina neuronais (**$\text{nAChR}$**), com especial proeminência para o subtipo heteropentamérico **$\alpha_4\beta_2$** expresso nos corpos celulares e terminais pré-sinápticos dos neurônios dopaminérgicos da Área Tegmentar Ventral (ATV). O ciclo de ativação do receptor exibe uma cinética alostérica complexa: a ligação de duas moléculas de nicotina induz uma rápida abertura de poro (estado ativado condutor de cátions $\text{Na}^+$ e $\text{Ca}^{2+}$ por poucos milissegundos) que é inexoravelmente sucedida por uma transição conformacional para um estado **Dessensibilizado de Alta Afinidade** inativo, no qual a nicotina permanece firmemente ligada mas o poro permanece hermeticamente fechado. Explique como a exposição crônica à nicotina induz a resposta paradoxal de **Up-Regulation** (aumento compensatório da densidade de receptores $\alpha_4\beta_2$ no encéfalo) e detalhe a fisiopatologia da violenta 'fissura matinal' (*morning craving*) vivenciada por tabagistas ao acordarem após a noite de sono.",
            [
                r"A permanência da nicotina no estado dessensibilizado atua como uma chaperona farmacológica que estabiliza os receptores na membrana impedindo sua degradação proteassomal, provocando o aumento paradoxal (up-regulation) do número de receptores alfa4-beta2; durante a noite de sono, a depuração metabólica da nicotina permite que esses receptores recuperem a conformação ativa sensível ao mesmo tempo em que a ausência de ligante gera um déficit colinérgico, disparando a intensa fissura matinal.",
                "A nicotina destrói todos os receptores do cérebro forçando o indivíduo a parar de fumar espontaneamente.",
                "A up-regulation ocorre porque a nicotina transforma-se em DNA dentro do núcleo neuronal.",
                "A fissura matinal é causada pela falta de água potável no interior do esôfago durante o sono.",
                "O receptor alfa4-beta2 é permeável exclusivamente a elétrons de ferro sem conduzir sódio ou cálcio."
            ],
            "A",
            r"O ciclo alostérico de dessensibilização e a chaperonação farmacológica da Up-Regulation: Enquanto o neurotransmissor fisiológico Acetilcolina é degradado em frações de milissegundo pela acetilcolinesterase na fenda sináptica, a Nicotina não é substrato para essa enzima: ela permanece na biofase cerebral em concentrações ativas por horas. Ao ligar-se aos receptores $\alpha_4\beta_2$, a nicotina despolariza o neurônio brevemente, mas em seguida induz uma mudança conformacional metaestável que prende o receptor no estado **Dessensibilizado Inativo de Altíssima Afinidade** ($K_d \approx 1-10\text{ nmol/L}$). Na grande maioria dos sistemas de receptores biológicos, o agonismo crônico induz *down-regulation* (internalização e degradação). Contudo, nos receptores nicotínicos $\alpha_4\beta_2$, ocorre o fenômeno inverso: **Up-Regulation Paradoxal** (aumento de até $300\%$ na densidade de receptores corticais e estriatais). A ligação intracelular da nicotina atua como uma *Chaperona Farmacológica*: ela estabiliza a montagem estequiométrica $(\alpha_4)_2(\beta_2)_3$ no retículo endoplasmático rugoso, facilita sua maturação e translocação para a membrana plasmática e reduz drasticamente a taxa basal de endocitose e degradação lisossômica. O cérebro do fumante crônico passa a exibir milhões de receptores nicotínicos adicionais, porém a maioria deles é mantida silenciada em estado dessensibilizado durante o dia devido às tragadas repetidas.",
            r"A fisiopatologia da Fissura Matinal (*Morning Craving*): A meia-vida de eliminação plasmática da nicotina no sangue humano é de aproximadamente $2\text{ horas}$. Quando o indivíduo dependente dorme por um período de $7\text{ a } 8\text{ horas}$ seguidas, a concentração de nicotina no tecido encefálico cai progressivamente para níveis quase indetectáveis. Conforme a nicotina dissocia-se lentamente do sítio de ligação, ocorre a **ressensibilização coletiva** dos milhões de receptores $\alpha_4\beta_2$ superexpressos: eles desenfaixam-se e retornam sincronicamente ao estado conformacional fechado-ativável de prontidão máxima. Ao acordar pela manhã: o cérebro depara-se com uma densidade monumental de receptores funcionais ávidos por ligante, mas desprovidos tanto de nicotina quanto de acetilcolina suficiente para sustentá-los. Essa vacuidade farmacológica colapsa o tônus dopaminérgico basal no Núcleo Accumbens e dispara um estado de hiper-reatividade de alarme noradrenérgico no *Locus Coeruleus*. O tabagista desperta invadido por irritabilidade extrema, ansiedade lancinante, tremores e um desejo compulsivo irresistível de fumar (*morning craving*): o primeiro cigarro do dia aciona uma liberação explosiva e massiva de dopamina através dos receptores recém-ressensibilizados, gerando a sensação máxima de alívio e reforçando a cadeia biológica da dependência."
        ),
        (
            r"A permeabilidade da **Barreira Hematoencefálica** (BHE) ao transporte de substâncias psicoativas exógenas é regida por parâmetros físico-químicos estruturais condensados na célebre **Regra de Cinco de Lipinski** (*Lipinski's Rule of Five*), destacando-se o Coeficiente de Partição octanol/água ($\log P$), o Peso Molecular ($\text{PM} < 400-500\text{ Da}$) e a Área de Superfície Polar Topológica ($\text{tPSA} < 90\text{ \AA}^2$). Compostos como a Heroína (diacetilmorfina) atravessam a BHE com velocidade cem vezes superior à da Morfina original devido à esterificação de seus dois grupos hidroxila polares por anéis acetila apolares, conferindo altíssimo $\log P$. Contudo, o abuso crônico de substâncias psicoativas — como o consumo de **Metanfetamina** ou a intoxicação aguda por **Etanol** — é capaz de induzir a quebra mecânica transitória das próprias junções interendoteliais da barreira. Descreva o mecanismo de sinalização celular endotelial pelo qual a metanfetamina estimula a produção de Espécies Reativas de Oxigênio ($\text{ROS}$) e a fosforilação da Cadeia Leve de Miosina ($\text{MLC}$) via cinase MLCK, promovendo a retração do citoesqueleto de actina e a fragmentação das proteínas **Claudina-5** e **ZO-1**, e analise as consequências neurológicas da invasão do parênquima cerebral por albumina e citocinas plasmáticas pró-inflamatórias.",
            [
                r"A metanfetamina gera estresse oxidativo ativando a MLCK que fosforila a cadeia leve de miosina induzindo a contração do citoesqueleto endotelial; essa tração mecânica rompe as pontes de Claudina-5 e desfaz as zônulas de oclusão, permitindo que a albumina plasmática invada o interstício cerebral ativando astrócitos via receptores TGF-beta, disparando neuroinflamação crônica, edema vasogênico e epileptogênese.",
                "A heroína não cruza a barreira hematoencefálica sendo degradada na saliva sem atingir os neurônios.",
                "A metanfetamina endurece os vasos cerebrais transformando o endotélio em esmalte de dente inquebrável.",
                "A albumina plasmática cura os neurônios danificados restaurando todas as funções cognitivas em segundos.",
                "A regra de Lipinski afirma que moléculas hidrofílicas puras atravessam bicamadas lipídicas mais rápido que lipídios."
            ],
            "A",
            r"Biofísica da permeação passiva pela BHE e a farmacocinética da diacetilação: A passagem passiva transcelular através do endotélio não fenestrado da BHE é governada estritamente pelo coeficiente de lipofilia: $\log P = \log_{10}\left(\frac{[\text{soluto}]_{\text{octanol}}}{[\text{soluto}]_{\text{água}}}\right)$. A molécula de morfina possui duas hidroxilas livres polares nos carbonos C3 e C6, conferindo um baixo $\log P \approx +0{,}7$ e alta energia de hidratação: cruza a barreira de forma lenta e parcial. A síntese da *Heroína* (diacetilmorfina) substitui esses grupos hidroxila por grupos éster acetila apolares, elevando o coeficiente para $\log P \approx +2{,}3$. Essa drástica redução da área polar topológica ($\text{tPSA}$) permite à heroína cruzar as membranas endoteliais cerebrais em escassos segundos por difusão livre. Ao atingir o parênquima encefálico, esterases teciduais clivam os grupos acetila regenerando 6-monoacetilmorfina e morfina pura, aprisionando o metabólito ativo no interior do tecido cerebral (*mecanismo de cavalo de Troia químico*).",
            r"Desestabilização molecular das junções de oclusão e neuroinflamação por quebra da barreira: A superexposição à metanfetamina atua destrutivamente sobre as próprias células endoteliais cerebrais: 1) Ela hiperestimula a NADPH oxidase endotelial ($\text{NOX-2}$), descarregando uma tempestade intracelular de ânions superóxido ($\text{O}_2^{\bullet-}$) e peróxido de hidrogênio ($\text{H}_2\text{O}_2$). O estresse oxidativo eleva o cálcio livre citoplasmático e ativa a enzima **Cinase de Cadeia Leve de Miosina** ($\text{MLCK}$); 2) A MLCK ativada fosforila os resíduos de treonina/serina da **Cadeia Leve de Miosina** ($\text{MLC}$), acionando a contração mecânica dos anéis perijuncionais de actina e miosina das células endoteliais; 3) A tensão contrátil traciona fisicamente a membrana e promove a fosforilação e internalização endocítica das proteínas de selamento intercelular **Claudina-5** e a dissociação da proteína adaptadora intracelular **ZO-1**. As zônulas de oclusão rompem-se e abrem-se fendas paracelulares abertas entre os capilares cerebrais. A principal proteína coloidal do sangue — a **Albumina Sérica** — extravasa livremente para o fluido intersticial do córtex cerebral. A albumina no parênquima atua como um potente sinal patológico: liga-se aos receptores $\text{TGF}-\beta$ na membrana dos astrócitos circunvizinhos, disparando uma cascata pró-inflamatória devastadora com liberação maciça de citocinas ($\text{TNF}-\alpha$, $\text{IL}-1\beta$) e desligamento de transportadores de potássio e glutamato. Ocorre edema cerebral vasogênico, aumento da pressão intracraniana, perda neuronal por excitotoxicidade e hiperexcitabilidade de redes com convulsões epilépticas refratárias."
        ),
        (
            r"O controle neurobiológico do medo, ansiedade e comportamento impulsivo é articulado pela alça de regulação bidirecional entre o complexo amigdaliano (especialmente a **Amígdala Basolateral**, BLA) e o **Córtex Pré-Frontal Ventromedial** (vmPFC). Em indivíduos normais, o vmPFC exerce um controle inibitório regulatório de cima para baixo (*Top-Down Regulation*) sobre a BLA através de projeções excitatórias que acionam neurônios intercalados inibitórios GABAérgicos ($\text{ITC}$), os quais silenciam as eferências da amígdala central ($\text{CeA}$) para o hipotálamo e tronco encefálico. Sob o abuso crônico de psicoativos estimulantes neurotóxicos como **Cocaína**, **Crack** e **Metanfetamina**, esse circuito sofre disrupção citoarquitetônica profunda. Explique como a superexposição a essas substâncias induz atrofia dendrítica regressiva e perda de densidade sináptica no córtex pré-frontal ao mesmo tempo em que hipertrofia a arborização dendrítica e a reatividade excitatória da amígdala basolateral, fundamentando por que pacientes dependentes apresentam hiper-reatividade emocional ao estresse, paranoia intensa e incapacidade crônica de controle de impulsos.",
            [
                r"Psicoativos estimulantes causam retração e poda de espinhas dendríticas no Córtex Pré-Frontal (colapsando o freio inibitório top-down) e simultaneamente aumentam as ramificações dendríticas na Amígdala Basolateral tornando-a hiperexcitável; sem o freio cortical, a amígdala dispara impulsos contínuos para o hipotálamo e tronco cefálico deflagrando crises de ansiedade extrema, pânico, hostilidade, paranoia e impulsividade incontrolável.",
                "A cocaína dissolve a amígdala transformando o cérebro em um órgão exclusivamente sensorial sem emoções.",
                "O córtex pré-frontal duplica de tamanho sob uso de crack permitindo autocontrole perfeito em qualquer situação.",
                "A amígdala atua exclusivamente produzindo saliva ácida para digestão de gorduras na boca.",
                "O controle top-down é um circuito pulmonar que comanda a contração do diafragma durante o riso."
            ],
            "A",
            r"Plasticidade dendrítica assimétrica e o desacoplamento do eixo vmPFC-Amígdala: Estudos neuroanatômicos quantitativos de reconstrução tridimensional de neurônios corados pelo método de Golgi-Cox revelam uma notável divergência morfológica induzida pelo consumo crônico de psicoativos estimulantes: 1) Nas células piramidais das camadas II/III e V do **Córtex Pré-Frontal Ventromedial** ($\text{vmPFC}$), a toxicidade e os picos de dopamina/glutamato induzem a retração do comprimento dendrítico total e a perda massiva de espinhas dendríticas maduras em formato de cogumelo (*spine pruning patológico*). Esse colapso estrutural desativa as conexões córtico-corticais e enfraquece a força das projeções axonais glutamatérgicas descendentes que inervam as massas celulares intercaladas ($\text{ITC}$) da amígdala; 2) Paradoxalmente, nos neurônios piramidais da **Amígdala Basolateral** ($\text{BLA}$), a estimulação crônica promove o fenômeno oposto: hipertrofia do comprimento dendrítico e aumento da densidade de espinhas sinápticas. A amígdala torna-se uma estrutura hipersensível, hiper-reativa e amplificada a qualquer sinal ambiental ou somático interpretado como ameaça ou recompensa imediata.",
            r"Fisiopatologia da Paranoia, Impulsividade e Falência do Controle Top-Down: Em um cérebro saudável, quando a amígdala dispara impulsos de alarme ou desejo instintivo, o $\text{vmPFC}$ analisa criticamente o contexto social e projeta impulsos excitatórios para as células $\text{ITC}$ amigdalianas, as quais liberam GABA e 'desligam' a amígdala central ($\text{CeA}$), mantendo o comportamento sob prudência e autocontrole inibitório (*extinção e regulação emocional top-down*). No cérebro do indivíduo com dependência crônica de cocaína ou crack: com o freio do $\text{vmPFC}$ esgotado e atrofiado e a amígdala hiperexcitada, a regulação top-down entra em colapso catastrófico. A amígdala central dispara ininterruptamente sobre o hipotálamo paraventricular (disparando o eixo neuroendócrino de estresse com hipercortisolemia), sobre o *Locus Coeruleus* (disparando hiperalerta autonômico com taquicardia e hipertensão) e sobre a Substância Cinzenta Periaquedutal (gerando reações defensivas violentas). Esse desbalanço neurocircuitário explica as alterações cognitivo-comportamentais mais severas observadas nesses pacientes: **Hiper-reatividade Emocional ao Estresse** (pequenas frustrações disparam fúria ou desespero), **Paranoia Tóxica** (ideação persecutória delirante mediada por amígdala hiperativa) e **Impulsividade Compulsiva com Falha Executiva** (incapacidade de adiar recompensas ou prever as consequências destrutivas do uso da droga)."
        ),
        (
            r"No alcoolismo crônico associado a desnutrição severa, a carência nutricional da vitamina hidrossolúvel **Tiamina** (Vitamina $\text{B}_1$) desencadeia a emergência neuropsiquiátrica aguda denominada **Encefalopatia de Wernicke** (caracterizada pela tríade clínica de oftalmoplegia/nistagmo, ataxia cerebelar e confusão mental global), a qual, se não tratada precocemente com reposição intravenosa de tiamina, evolui para a **Síndrome Amnésica de Korsakoff** irreversível (amnésia anterógrada profunda, amnésia retrógrada e confabulações espontâneas). Na forma de seu cofator metabolicamente ativo — o **Pirofosfato de Tiamina** (TPP) —, a tiamina é obrigatória para o funcionamento de complexos enzimáticos mitocondriais centrais: a *Piruvato Desidrogenase* (PDH), a *$\alpha$-Cetoglutarato Desidrogenase* ($\alpha$-KGDH) do Ciclo de Krebs e a *Transcetolase* citoplasmática da via das pentoses-fosfato. Explique por que a deficiência de TPP provoca falência bioenergética e apoptose celular seletiva nos neurônios dos **Corpos Mamilares Hipotalâmicos** e dos **Núcleos Talâmicos Anteriores e Dorsomedias**, fundamentando a razão pela qual é contraindicada a administração de soro glicosado antes da tiamina em pacientes alcoólicos desnutridos.",
            [
                r"Sem TPP, a PDH e alfa-KGDH são inativadas, colapsando a respiração mitocondrial e acumulando ácido lático tóxico; os corpos mamilares e o tálamo medial sofrem apoptose seletiva por sua altíssima taxa metabólica basal, destruindo o circuito de Papez da memória; infundir glicose antes da tiamina agrava o quadro porque a glicose consome os últimos estoques de TPP na glicólise, precipitando morte neuronal fulminante.",
                "A tiamina é uma toxina do álcool que deve ser eliminada com hemodiálise para curar a amnésia.",
                "A encefalopatia de Wernicke decorre da perda de dentes que impede a mastigação de carboidratos complexos.",
                "O soro glicosado cura a síndrome de Korsakoff instantaneamente sem necessidade de nenhuma vitamina.",
                "Os corpos mamilares são glândulas sudoríparas que resfriam o encéfalo humano durante a corrida."
            ],
            "A",
            r"O colapso bioenergético mitocondrial pela deficiência de Pirofosfato de Tiamina (TPP): O pirofosfato de tiamina ($\text{TPP}$) atua como carreador prostético essencial de grupos aldeído ativados. No metabolismo cerebral: 1) A enzima mitocondrial *Piruvato Desidrogenase* ($\text{PDH}$) requer TPP para realizar a descarboxilação oxidativa do piruvato em $\text{Acetil-CoA}$, a ponte obrigatória que alimenta o Ciclo de Krebs com carbono derivado da glicólise; 2) O complexo mitocondrial *$\alpha$-Cetoglutarato Desidrogenase* ($\alpha\text{-KGDH}$) depende de TPP para manter o fluxo do Ciclo de Krebs e regenerar $\text{NADH}$ para a cadeia respiratória; 3) A enzima citosólica *Transcetolase* requer TPP para a via das pentoses-fosfato, que gera $\text{NADPH}$ para a síntese de lipídios da mielina e glutationa reduzida ($\text{GSH}$) protetora contra radicais livres. No etilismo crônico, o álcool inibe o transportador intestinal de tiamina ($\text{THTR-1}$) e a fosforilação hepática de tiamina em TPP. Sem TPP funcional: o piruvato não consegue entrar no Ciclo de Krebs e é desviado massivamente pela lactato desidrogenase para **Ácido Lático**, precipitando acidose metabólica intracelular severa. A produção de ATP mitocondrial despenca em mais de $80\%$, e a bomba $\text{Na}^+/\text{K}^+\text{ ATPase}$ desliga-se, deflagrando despolarização contínua e apoptose excitotóxica mediada por glutamato.",
            r"Vulnerabilidade do Circuito de Papez e o risco fatal da infusão de Glicose pura: Certas estruturas encefálicas possuem a mais elevada taxa metabólica basal de consumo de glicose de todo o organismo: destacam-se os **Corpos Mamilares Hipotalâmicos**, os **Núcleos Talâmicos Mediodorsais** e os núcleos dos nervos oculomotores ($\text{III}$, $\text{IV}$ e $\text{VI}$) e vestibulares no tronco encefálico. Essas áreas colapsam em necrose isquêmica simétrica com micro-hemorragias petequiais, gliose reativa e perda celular maciça. A destruição bilateral dos corpos mamilares e dos núcleos anteriores do tálamo interrompe criticamente o **Circuito Límbico de Papez** (Hipocampo $\rightarrow$ Fórnix $\rightarrow$ Corpos Mamilares $\rightarrow$ Trato Mamilotalâmico $\rightarrow$ Tálamo Anterior $\rightarrow$ Giro do Cíngulo): o encéfalo perde de forma definitiva a capacidade anatômica de transferir memórias imediatas operacionais para o córtex cerebral de longo prazo, consolidando a devastadora *Síndrome de Korsakoff* (amnésia anterógrada com fabulações compensatórias). Essa bioquímica dita uma das regras clínicas de ouro da medicina de emergência: **NUNCA infundir soro glicosado intravenoso a um paciente alcoólico desnutrido antes de repor Tiamina parenteral**. A carga súbita de glicose dispara a via da glicólise citosólica, consumindo sofregamente as poucas moléculas residuais de TPP ainda presentes no citoplasma: o metabolismo mitocondrial entra em pane definitiva, acelerando o acúmulo de lactato e convertendo uma Encefalopatia de Wernicke reversível em lesão encefálica necrótica fatal ou demência irreversível em questão de poucas horas."
        ),
        (
            r"O mecanismo estimulante e pró-vigília da **Cafeína** no corpo estriado e córtex cerebral opera primordialmente através do antagonismo competitivo de receptores purinérgicos metabotrópicos de adenosina acoplados à proteína $\text{G}_s$ do subtipo **$\text{A}_{2\text{A}}$**. No corpo estriado, os receptores $\text{A}_{2\text{A}}$ colocalizam-se e formam complexos macromoleculares transmembranares físicos denominados **Heterodímeros $\text{A}_{2\text{A}}-\text{D}_2$** com os receptores dopaminérgicos do tipo $\text{D}_2$ (acoplados à proteína $\text{G}_i$). Em repouso, a adenosina endógena acumulada liga-se ao receptor $\text{A}_{2\text{A}}$, induzindo uma modulação alostérica negativa recíproca através da interface heteromérica que reduz a afinidade do receptor $\text{D}_2$ pela Dopamina. Como a ligação da Cafeína ao receptor $\text{A}_{2\text{A}}$ desfaz essa inibição alostérica cruzada, restabelecendo a alta afinidade do receptor $\text{D}_2$ pela dopamina basal e facilitando a transmissão locomotora e motivacional na Via Indireta dos gânglios da base?",
            [
                r"Ao ocupar o sítio ortostérico do receptor A2A como antagonista neutro, a cafeína impede a transdução mediada por Gs e induz uma torção conformacional no heterodímero A2A-D2 que desfaz o freio inibitório alostérico, permitindo que a dopamina endógena ative o receptor D2 com alta afinidade, inibindo a Via Indireta e potencializando o alerta e a motricidade.",
                "A cafeína transforma os receptores D2 em canais de água que desidratam o corpo estriado em minutos.",
                "A adenosina atua destruindo o cérebro humano através de combustão química espontânea no sono.",
                "O heterodímero A2A-D2 quebra moléculas de glicose em metal de chumbo acumulado no sangue.",
                "A cafeína atua exclusivamente no estômago sem nunca alcançar o tecido encefálico dos mamíferos."
            ],
            "A",
            r"A biologia estrutural dos Heterodímeros de Receptores GPCR ($\text{A}_{2\text{A}}-\text{D}_2$): Receptores acoplados à proteína G não operam exclusivamente como monômeros isolados na membrana plasmática. No estriado, os receptores purinérgicos $\text{A}_{2\text{A}}$ (acoplados a $\text{G}_{\alpha s/\text{olf}}$) e os receptores dopaminérgicos $\text{D}_2$ (acoplados a $\text{G}_{\alpha i/o}$) sintetizados pelas mesmas células espinhosas médias da via indireta encontram-se fisicamente heterodimerizados através de interações eletrostáticas entre hélices transmembranares específicas e caudas intracelulares (formando o heterômero $\text{A}_{2\text{A}}-\text{D}_2$). Quando a Adenosina liga-se ao protômero $\text{A}_{2\text{A}}$, ocorre um fenômeno clássico de **modulação alostérica negativa inter-protomérica cruzada**: a ativação conformacional do $\text{A}_{2\text{A}}$ é transmitida através da interface dimérica para o receptor $\text{D}_2$, provocando uma distorção espacial no sítio de ligação da Dopamina que despenca a afinidade do $\text{D}_2$ por seu ligante em mais de dez vezes. Simultaneamente, a via $\text{G}_s$ ativa a adenilil ciclase, contrariando o efeito inibitório do $\text{D}_2$ mediado por $\text{G}_i$. O resultado fisiológico da adenosina é a ativação da Via Indireta: inibição dos movimentos, cansaço e desaceleração psicomotora de sonolência.",
            r"O antagonismo conformacional pela Cafeína e a facilitação dopaminérgica: A molécula de **Cafeína** (1,3,7-trimetilxantina) é estruturalmente análoga à base purínica adenina. Ela encaixa-se profundamente no bolsão ortostérico do receptor $\text{A}_{2\text{A}}$, comportando-se como um antagonista competitivo neutro: bloqueia estericamente o acesso da adenosina endógena sem disparar o acoplamento da proteína $\text{G}_s$. Mais espetacularmente, na interface do heterodímero: a presença da cafeína no sítio $\text{A}_{2\text{A}}$ estabiliza uma conformação inativa que **abole completamente o freio alostérico negativo sobre o protômero $\text{D}_2$**. O receptor de dopamina $\text{D}_2$ adjacente relaxa para seu estado nativo de altíssima afinidade pela Dopamina ($K_d$ subnanomolar). Concentrações normais basais de dopamina já presentes na fenda estriatal agora conseguem acoplar-se e hiperativar os receptores $\text{D}_2$: a proteína $\text{G}_i$ inibe a adenilil ciclase e silencia os neurônios espinhosos médios da Via Indireta dos gânglios da base. O 'freio locomotor e atencional' é liberado: o indivíduo experimenta uma melhora acentuada na velocidade psicomotora, aumento do foco cognitivo sustentado, aumento da motivação de tarefa e supressão temporária da fadiga física e mental."
        ),
        (
            r"Os alucinógenos psicodélicos clássicos — como o **LSD** (dietilamida do ácido lisérgico), a **Psilocibina** (desfosforilada in vivo no metabólito ativo psilocina) e a **Dimetiltriptamina** (DMT) — compartilham como mecanismo farmacológico primário o agonismo de alta afinidade nos receptores serotoninérgicos metabotrópicos **$5-\text{HT}_{2\text{A}}$** acoplados à proteína $\text{G}_q$, densamente expressos nos dendritos apicais dos grandes neurônios piramidais da **Camada V do Córtex Cerebral**. Estudos de neuroimagem funcional (fMRI e MEG) demonstraram que a estimulação desses receptores provoca a desativação e a perda de conectividade funcional da **Rede de Modo Padrão** (DMN, *Default Mode Network*, que congrega o Córtex Cingulado Posterior e o Córtex Pré-Frontal Medial), circuito implicado na auto-referência e no senso contínuo de identidade do 'Eu' (Ego). Descreva como a hiperativação da camada V cortical promove o fenômeno da **Dissolução do Ego** e a emergência do estado de 'Cérebro Entrópico' formalizado por Robin Carhart-Harris, no qual redes neurais previamente segregadas passam a comunicar-se livremente gerando sinestesias perceptivas cruzadas.",
            [
                r"O agonismo 5-HT2A nos neurônios da camada V dessincroniza os disparos rítmicos corticais colapsando a integridade da Rede de Modo Padrão (DMN); a perda de coesão da DMN desfaz as fronteiras cognitivas do 'Eu' (Dissolução do Ego) e eleva a entropia informacional cerebral, permitindo que regiões corticais sensoriais normalmente isoladas estabeleçam hiperconectividade global gerando sinestesias como 'ver sons e ouvir cores'.",
                "O LSD atua queimando os olhos do indivíduo que perde a capacidade de enxergar qualquer feixe de luz.",
                "A psilocibina dissolve a substância cinzenta do cérebro transformando o encéfalo em massa óssea maciça.",
                "A dissolução do ego decorre da morte celular de todos os neurônios do sistema nervoso periférico.",
                "Os receptores 5-HT2A realizam fotossíntese capturando fótons solares emitidos pela pele humana."
            ],
            "A",
            r"O circuito dos receptores $5-\text{HT}_{2\text{A}}$ na Camada V cortical: Os neurônios piramidais da Camada V do córtex cerebral são as principais unidades computacionais integrativas do neocórtex, projetando axônios de saída descendentes para o tálamo, estriado e outras áreas corticais. Em seus longos dendritos apicais concentra-se a maior densidade cerebral de receptores metabotrópicos **$5-\text{HT}_{2\text{A}}$**, acoplados à proteína $\text{G}_{\alpha q/\text{11}}$. Ao ligarem-se com afinidade subnanomolar nesses sítios, o LSD e a psilocina disparam a via $\text{PLC}\beta-\text{IP}_3/\text{DAG}$, liberando cálcio intracelular e ativando correntes despolarizantes que desestabilizam o ritmo de disparo basal. Em condições normais, esses neurônios piramidais disparam de forma altamente coerente e sincronizada, gerando oscilações de ritmo alfa ($8-12\text{ Hz}$) que atuam como um marcapasso que constringe e filtra o fluxo informacional sensorial que atinge a consciência consciente.",
            r"O colapso da Rede de Modo Padrão (DMN) e o modelo do Cérebro Entrópico: O Córtex Cingulado Posterior ($\text{PCC}$) e o Córtex Pré-Frontal Medial ($\text{mPFC}$) formam os nós centrais da **Rede de Modo Padrão** ($\text{DMN}$), a qual gerencia a cognição autorreferencial, a narrativa temporal biográfica e a separação psicológica estrita entre o 'Eu' e o 'Mundo Externo' (*o Ego*). A estimulação excitatória caótica e desordenada dos receptores $5-\text{HT}_{2\text{A}}$ induzida pelos psicodélicos destrói o sincronismo oscilatório alfa: o ritmo coerente da DMN colapsa e sua integridade funcional desaba. O paciente experimenta a **Dissolução do Ego** (*Ego Dissolution*): as fronteiras entre o observador e o ambiente diluem-se em uma sensação oceânica de unidade cósmica. Pelo modelo do **Cérebro Entrópico** de Carhart-Harris: no cérebro adulto sobrio, a entropia é mantida estritamente baixa através de barreiras modulares que segregam as redes funcionais (o córtex visual conversa quase exclusivamente consigo mesmo, o auditivo idem). Sob efeito do psicodélico, essas barreiras de segregação anatômica desaparecem: a entropia cerebral salta para valores máximos. Redes corticais sensoriais distantes e anatomicamente não interligadas passam a comunicar-se diretamente em uma matriz de hiperconectividade global transversal: a estimulação da área auditiva primária transborda diretamente para o córtex visual secundário V2/V4, gerando ricas manifestações de **Sinestesia Perceptiva** (o indivíduo fisicamente 'enxerga a textura geométrica de um acorde musical' ou 'ouve as cores de uma pintura')."
        ),
        (
            r"A biotransformação oxidativa de fármacos e substâncias psicoativas no fígado é operada primordialmente pela superfamília enzimática microssomal do **Citocromo P450** (CYP450). Polimorfismos genéticos nos genes que codificam essas enzimas explicam as enormes variações na resposta clínica individual, eficácia e toxicidade fatal entre diferentes pessoas. Em relação à isoenzima **CYP2D6** (responsável pelo metabolismo de anfetaminas e pela bioativação de pró-fármacos opioides como a Codeína e Tramadol em seus metabólitos ativos morfina e O-desmetiltramadol): indivíduos com duplicações alélicas funcionais do gene (*Metabolizadores Ultrarrápidos*, $\text{UM}$) convertem a codeína em morfina livre em velocidades astronômicas, enquanto indivíduos com alelos nulos (*Metabolizadores Lentos*, $\text{PM}$) não obtêm analgesia. Paralelamente, no alcoolismo crônico, o consumo contínuo de etanol induz fortemente a síntese da isoenzima **CYP2E1**. Explique por que a indução crônica da CYP2E1 pelo etanol, associada à depleção da glutationa hepática, torna indivíduos alcoolistas cronicamente suscetíveis à **Hepatotoxicidade Fulminante e Necrose Hepática** mesmo com doses terapêuticas baixas de Paracetamol (acetaminofeno), mediada pelo metabólito reativo **NAPQI**.",
            [
                r"A indução da CYP2E1 pelo álcool desvia o metabolismo do paracetamol para a via tóxica secundária gerando quantidades maciças do metabólito eletrofílico NAPQI; como o alcoolismo esgota os estoques de glutationa antioxidante (GSH), o NAPQI liga-se covalentemente a proteínas mitocondriais dos hepatócitos, desencadeando necrose hepática centrolobular fulminante com risco de transplante ou morte.",
                "A enzima CYP2D6 metaboliza o paracetamol em oxigênio atmosférico que queima o estômago.",
                "Os metabolizadores lentos da CYP2D6 morrem imediatamente após tomarem qualquer comprimido de vitamina C.",
                "A CYP2E1 atua como um antibiótico potente que esteriliza todo o fígado humano.",
                "A codeína atua como anestésico local nos dentes sem precisar ser metabolizada no sangue."
            ],
            "A",
            r"Farmacogenética da bioativação opioide pela isoenzima CYP2D6: A Codeína (metilmorfina) é um analgésico fraco que possui afinidade praticamente nula pelos receptores $\mu$-opioides. Para produzir alívio da dor, ela deve sofrer $O$-desmetilação hepática catalisada pela enzima **CYP2D6**, que remove o radical metil e a converte em **Morfina livre**, que possui afinidade duzentas vezes maior pelo receptor. O gene *CYP2D6* no cromossomo 22 exibe mais de 100 variantes alélicas: 1) Em indivíduos *Metabolizadores Lentos* ($\text{PM}$, homozigotos para alelos inativos como $*4$ ou $*5$), a conversão em morfina não ocorre: o paciente não obtém analgesia nenhuma mesmo com doses altas; 2) Em indivíduos *Metabolizadores Ultrarrápidos* ($\text{UM}$, portadores de cópias duplicadas ou amplificadas do gene, como o genótipo $*1/*1 \times N$), a codeína é bioativada em morfina em velocidade supersônica. Doses corriqueiras e seguras de xaropes ou comprimidos de codeína geram picos plasmáticos gigantescos de morfina no sangue em minutos: bebês amamentados por mães fenotipicamente metabolizadoras ultrarrápidas de codeína sofreram depressão respiratória fatal por intoxicação com morfina através do leite materno.",
            r"A catástrofe tóxica da CYP2E1 induzida por Etanol e o metabólito reativo NAPQI: Em condições terapêuticas normais em um fígado saudável, mais de $90\%$ do fármaco analgésico e antipirético *Paracetamol* (acetaminofeno) é conjugado de forma segura e inofensiva no citoplasma com ácido glicurônico (glicuronidação) ou sulfato (sulfatação), sendo eliminado na urina. Apenas uma fração diminuta ($< 5-10\%$) é oxidada pelas enzimas do citocromo P450, especificamente pela isoforma microssomal **CYP2E1**, gerando o intermediário altamente reativo, oxidante e citotóxico **$N$-acetil-$p$-benzoquinona imina** (**NAPQI**). Em indivíduos saudáveis, o NAPQI é prontamente neutralizado e conjugado pelos grupos sulfidrila do tripeptídeo antioxidante celular **Glutationa Reduzida** ($\text{GSH}$), formando mercapturato inócuo. Contudo, em etilistas crônicos, instala-se uma armadilha metabólica mortal: 1) O etanol liga-se à CYP2E1 e estabiliza a enzima contra degradação proteassomal, provocando uma **indução maciça de até cinco vezes na concentração de CYP2E1** nos hepatócitos centrolobulares; 2) A desnutrição crônica e o estresse oxidativo do álcool **esgotam os estoques intracelulares de Glutationa ($\text{GSH}$)** para menos de $20-30\%$ do normal. Quando esse indivíduo ingere doses corriqueiras de paracetamol para aliviar uma ressaca ou dor de cabeça (doses perfeitamente terapêuticas de $2\text{ a } 4\text{ gramas}$): a via de sulfatação satura-se e a hipertrofiada CYP2E1 desvia o fármaco em massa para a síntese acelerada de quantidades colossais de **NAPQI**. Sem glutationa disponível para neutralizá-lo: o NAPQI eletrofílico liga-se covalentemente aos grupos tiol das proteínas da membrana mitocondrial dos hepatócitos. Ocorre colapso dos poros de transição de permeabilidade mitocondrial ($\text{mPTP}$), cessação do ATP e extravasamento de radicais livres: desenvolve-se necrose hepatocelular centrolobular maciça (zona III), manifestando-se como **Hepatite Tóxica Fulminante**, encefalopatia hepática e coagulopatia mortal em menos de 72 horas."
        ),
        (
            r"A emergência de **Canabinoides Sintéticos** (compostos ilícitos de design comercializados sob denominações como *K2*, *Spice*, *Black Mamba* e *Drogas K*) introduziu no cenário toxicológico quadros clínicos catastróficos que contrastam radicalmente com a intoxicação comum por maconha natural (*Cannabis sativa*). Farmacologicamente, o principal princípio ativo fitocanabinoide da maconha — o **$\Delta^9\text{-THC}$** — atua como um **Agonista Parcial de Baixa Eficácia Intrínseca** nos receptores canabinoides transmembranares metabotrópicos **$\text{CB}_1$** acoplados à proteína $\text{G}_{\alpha i/o}$ (exibindo constante de dissociação nanomolar $K_i \approx 40\text{ nmol/L}$ e atividade intrínseca fraca). Em oposição dramática, canabinoides sintéticos como o **JWH-018**, o **AB-PINACA** e o **MDMB-4en-PINACA** foram desenhados como **Agonistas Totais Puros de Altíssima Afinidade Subnanomolar** ($K_i < 0{,}5\text{ nmol/L}$) e eficácia intrínseca de quase $100\%$. Explique por que essa diferença na eficácia intrínseca sobre os receptores $\text{CB}_1$ abole a janela terapêutica de segurança, detalhando como o desligamento contínuo dos neurônios gabaérgicos e glutamatérgicos mediado por esses agonistas totais dispara psicose tóxica violenta, crises convulsivas refratárias, vasoespasmo coronário agudo e taquiarritmias ventriculares fulminantes.",
            [
                r"O THC é um agonista parcial fraco com efeito-teto que satura sem atingir ativação biológica máxima; os canabinoides sintéticos são agonistas totais de altíssima afinidade que ativam 100% dos receptores CB1 sem teto de segurança, silenciando interneurônios inibitórios GABAérgicos corticais com desinibição excitatória descontrolada e disparando tempestades simpáticas com convulsões e infartos agudos do miocárdio.",
                "Os canabinoides sintéticos não contêm átomos de carbono sendo compostos puramente por água mineral fria.",
                "O THC atua curando imediatamente qualquer tipo de infarto cardíaco sem intervenção médica.",
                "As drogas K provocam apenas sonolência leve sendo totalmente desprovidas de risco psiquiátrico.",
                "Os receptores CB1 localizam-se exclusivamente nos pelos dos braços não existindo no tecido encefálico."
            ],
            "A",
            r"Biofísica do Agonismo Parcial versus Agonismo Total nos receptores $\text{CB}_1$: Na farmacologia quantitativa, a eficácia intrínseca ($\alpha$) define a magnitude da mudança conformacional e da transdução de sinal desencadeada pela ocupação do receptor. O $\Delta^9\text{-THC}$ natural comporta-se como um clássico **Agonista Parcial Fraco**: mesmo quando ocupa $100\%$ de todos os receptores $\text{CB}_1$ cerebrais disponíveis, ele induz apenas uma fração modesta da resposta biológica máxima teórica ($\alpha \approx 0{,}2-0{,}3$). Além disso, a planta natural contém outros canabinoides moduladores (como o *Canabidiol*, CBD, que atua como modulador alostérico negativo de $\text{CB}_1$, amortecendo e limitando os efeitos psicotogênicos do THC). Consequentemente, o THC natural possui um 'efeito-teto de segurança': a saturação do sinal inibe o disparo de certas rotas intracelulares extremas. Em contraste estarrecedor, os canabinoides sintéticos das classes aminoalquilindóis e indazol-carboxamidas (como *JWH-018* e *MDMB-PINACA*) possuem afinidade nanomolar até 100 vezes superior à do THC e operam como **Agonistas Totais Plenos de Eficácia Máxima** ($\alpha = 1{,}0$): ativam a via $\text{G}_i$ até o esgotamento termodinâmico máximo, sem a presença de CBD ou qualquer modulador atenuador protetor.",
            r"O colapso da homeostase retrógrada e a tempestade pró-convulsivante e cardiovascular: Fisiologicamente, os receptores $\text{CB}_1$ localizam-se pré-sinapticamente e operam um sistema de *feedback inibitório retrógrado*: endocanabinoides liberados sob demanda pelo neurônio pós-sináptico difundem-se retrogradamente e ativam $\text{CB}_1$ no terminal pré-sináptico, fechando canais de cálcio voltagem-dependentes e amortecendo a liberação excessiva de neurotransmissores. Quando um agonista total sintético inunda o cérebro: ele ativa indiscriminada e persistentemente todos os receptores $\text{CB}_1$ pré-sinápticos em todo o encéfalo. Nos interneurônios inibitórios GABAérgicos corticais e hipocampais: a liberação de GABA é completamente estrangulada e abolida. Essa desinibição maciça de redes excitatórias desmascara o disparo descontrolado de circuitos glutamatérgicos: disparam-se crises epilépticas tônico-clônicas refratárias (*Status Epilepticus*), agitação psicomotora violenta e surtos de **Psicose Tóxica Aguda Severa** (alucinações aterrorizantes, delírios persecutórios e catatonia 'zumbi'). Paralelamente, no sistema cardiovascular: a hiperestimulação de receptores $\text{CB}_1$ nos vasos coronários e no sistema autonômico dispara vasoconstrição coronária espástica paradoxal associada a uma violenta descarga de catecolaminas: jovens saudáveis de menos de vinte anos que fumam canabinoides sintéticos sofrem Enfarte Agudo do Miocárdio fulminante e arritmias ventriculares mortais (fibrilação ventricular), tornando essas substâncias algumas das mais perigosas e letais drogas de rua sintetizadas na história da farmacologia moderna."
        ),
        (
            r"A anóxia cerebral e o colapso hemodinâmico associados a overdoses graves de substâncias psicoativas culminam no mecanismo fisiopatológico final comum de morte neuronal denominado **Excitotoxicidade por Glutamato**. Em condições normais, astrócitos perisinápticos removem com extrema rapidez o glutamato da fenda sináptica através dos transportadores de aminoácidos excitatórios dependentes de sódio **GLT-1 / EAAT2** ($3\text{ Na}^+ / 1\text{ H}^+ / 1\text{ Glutamato}$ simporte contra $1\text{ K}^+$ antiporte), mantendo o glutamato extracelular abaixo de $1\text{ }\mu\text{mol/L}$. Na isquemia/anóxia decorrente de parada cardiorrespiratória por overdose: o esgotamento do ATP mitocondrial paralisa a bomba $\text{Na}^+/\text{K}^+\text{ ATPase}$, levando ao colapso dos gradientes eletroquímicos transmembranares. Descreva o fenômeno biofísico de **Inversão Reversa de Transporte do EAAT2** e explique como a inundação de glutamato acarreta a sobrecarga letal de cálcio mitocondrial nos neurônios pós-sinápticos, detalhando a ativação da enzima **Calpaína** e da **Óxido Nítrico Sintase Neuronal** ($\text{nNOS}$) com a síntese do radical citotóxico **Peroxinitrito** ($\text{ONOO}^-$).",
            [
                r"Com a falência da bomba de sódio-potássio pelo colapso de ATP, o gradiente eletroquímico inverte-se forçando o transportador EAAT2 a operar no sentido reverso expelindo glutamato para a fenda; o excesso de glutamato hiperativa receptores NMDA gerando sobrecarga tóxica de Ca2+ citosólico que satura as mitocôndrias e ativa calpaínas que destroem o citoesqueleto e a nNOS que produz óxido nítrico, o qual reage com superóxido formando o mortal oxidante peroxinitrito.",
                "A inversão do transportador EAAT2 consome todo o oxigênio do cérebro transformando o glutamato em glicose.",
                "O peroxinitrito é um gás protetor que cura a isquemia cerebral restaurando as mitocôndrias em segundos.",
                "A excitotoxicidade é um mito biológico e o cérebro suporta anóxia total por dias sem nenhuma lesão.",
                "As calpaínas são enzimas digestivas da boca que mastigam o ar atmosférico no interior do esôfago."
            ],
            "A",
            r"A termodinâmica do transporte secundário e a Inversão Reversa do EAAT2 astrocitário: A captação de glutamato pelos astrócitos através do transportador $\text{GLT-1/EAAT2}$ opera acoplada termodinamicamente ao vigoroso gradiente eletroquímico de sódio gerado pela $\text{Na}^+/\text{K}^+\text{ ATPase}$: o influxo a favor do gradiente de $3\text{ íons Na}^+$ e $1\text{ próton H}^+$ fornece a energia livre para transportar $1\text{ molécula de glutamato}$ para o interior da célula contra um gradiente de concentração de mais de mil vezes, acompanhado da saída de $1\text{ íon K}^+$. Quando a anóxia induzida pela overdose deprime a fosforilação oxidativa mitocondrial, a síntese de ATP zera em escassos minutos: a bomba $\text{Na}^+/\text{K}^+\text{ ATPase}$ desliga-se. Os íons $\text{K}^+$ vazam para o meio extracelular e os íons $\text{Na}^+$ acumulam-se no citosol, despolarizando a membrana astrocitária para zero milivolts. Com a perda absoluta do potencial elétrico transmembrana e o colapso dos gradientes iônicos, o transportador EAAT2 atinge seu ponto de reversão termodinâmico: **o transportador passa a operar no sentido inverso**. Em vez de retirar glutamato, o EAAT2 expele sofregamente todo o seu gigantesco estoque citoplasmático de glutamato diretamente para a fenda sináptica por fluxo passivo reverso, elevando a concentração extracelular para níveis neurotóxicos colossais ($> 100\text{ }\mu\text{mol/L}$).",
            r"A cascata da catástrofe de Cálcio, ativação de Calpaínas e síntese de Peroxinitrito: A inundação contínua de glutamato remove o bloqueio de $\text{Mg}^{2+}$ e hiperativa de forma sustentada todos os receptores ionotrópicos **NMDA** nos neurônios pós-sinápticos. Ocorre uma avalanche catastrófica de influxo descontrolado de íons **Cálcio** ($\text{Ca}^{2+}$) para o citoplasma neuronal. As mitocôndrias tentam tamponar esse excesso absorvendo cálcio via uniportador mitocondrial de cálcio ($\text{MCU}$): a sobrecarga de cálcio na matriz mitocondrial dissipa o potencial transmembrana ($\Delta \Psi_m$), abre os poros de transição de permeabilidade mitocondrial ($\text{mPTP}$) e extravasa citocromo c, colapsando qualquer chance de ressuscitação celular. Concomitantemente, a concentração citosólica micromolar de cálcio ativa enzimas hidrolíticas destrutivas: 1) As **Calpaínas**: cisteíno-proteases intracelulares que degradam indiscriminadamente proteínas do citoesqueleto (espectrina, microtúbulos e proteínas de ancoragem sináptica), fragmentando a arquitetura neuronal de dentro para fora; 2) A **Óxido Nítrico Sintase Neuronal** ($\text{nNOS}$): ativada pelo complexo $\text{Ca}^{2+}/\text{Calmodulina}$, sintetiza fluxos massivos de gás óxido nítrico ($\text{NO}^{\bullet}$). O $\text{NO}^{\bullet}$ difunde-se livremente e colide na taxa de difusão pura com ânions superóxido ($\text{O}_2^{\bullet-}$) gerados pelas mitocôndrias danificadas. A reação forja o temível radical oxidante **Peroxinitrito** ($\text{ONOO}^-$): $\text{NO}^{\bullet} + \text{O}_2^{\bullet-} \longrightarrow \text{ONOO}^-$. O peroxinitrito quebra as fitas duplas do DNA genômico, nitra resíduos de tirosina em centenas de enzimas essenciais e induz a peroxidação lipídica em cadeia das membranas, consumindo o neurônio em necrose celular irreversível (*Morte Neuronal Excitotóxica*)."
        ),
        (
            r"O controle motor fino e a precisão do tônus postural no sistema locomotor dependem do **Circuito Gama** e da **Coativação Alfa-Gama**. O fuso neuromuscular abriga fibras musculares intrafusais especializadas (fibras em bolsa nuclear estáticas/dinâmicas e fibras em cadeia nuclear) cujas extremidades contráteis polares são inervadas exclusivamente pelos axônios dos **Motoneurônios Gama** ($\gamma$), enquanto as fibras musculares esqueléticas extrafusais que geram força mecânica externa são inervadas pelos grandes **Motoneurônios Alfa** ($\alpha$). Se durante um comando motor voluntário iniciado pelo córtex cerebral apenas os motoneurônios alfa fossem ativados, a contração e o encurtamento do músculo esquelético extrafusal afrouxariam passivamente o fuso neuromuscular intrafusal no meio do músculo, cessando os disparos das fibras aferentes sensoriais Ia e deixando o sistema nervoso temporariamente 'cego' quanto à posição e resistência da carga em movimento. Explique o papel biomecânico e neurológico da **Coativação Alfa-Gama** na manutenção contínua da sensibilidade do fuso durante o encurtamento muscular e analise como substâncias que desregulam a modulação reticuloespinal gama (como o álcool etílico ou relaxantes musculares de ação central) provocam dismetria e ataxia motora nos membros.",
            [
                r"A coativação alfa-gama faz com que o córtex ative simultaneamente os motoneurônios alfa e gama; enquanto os neurônios alfa encurtam o músculo esquelético gerando força, os neurônios gama contraem os polos das fibras intrafusais mantendo a porção central do fuso esticada e sensível para detectar imprevistos de carga; sob efeito do álcool, a inibição da via reticuloespinal deprime os neurônios gama afrouxando os fusos, gerando perda proprioceptiva e ataxia motora.",
                "Os motoneurônios gama transformam as fibras musculares em tendões calcificados que impedem a flexão.",
                "A coativação alfa-gama ocorre exclusivamente na retina para focalizar a luz de cores primárias.",
                "O afrouxamento do fuso neuromuscular aumenta a velocidade de corrida para duzentos quilômetros por hora.",
                "Os neurônios gama são destruídos toda vez que um músculo realiza contração voluntária de estiramento."
            ],
            "A",
            r"A biomecânica do sensor proprioceptivo e o problema do afrouxamento do Fuso: O fuso neuromuscular é disposto mecanicamente em arranjo estritamente paralelo às fibras musculares extrafusais. A porção central equatorial das fibras intrafusais (onde se enrolam as terminações aferentes sensoriais primárias $\text{Ia}$ e secundárias $\text{II}$) é desprovida de miofilamentos de actina e miosina, sendo não contrátil: ela atua como o 'sensor elástico de estiramento'. As duas extremidades polares das fibras intrafusais, por sua vez, contêm sarcômeros contráteis inervados por pequenos motoneurônios eferentes do corno anterior da medula denominados **Motoneurônios Gama** ($\gamma$). Considere uma situação hipotética onde o córtex motor ativasse apenas os motoneurônios alfa ($\alpha$): o músculo extrafusal encurta-se para levantar um peso; como o fuso está disposto em paralelo, ele seria comprimido e afrouxaria mecanicamente como uma corda frouxa. Com a região equatorial afrouxada: a membrana das fibras $\text{Ia}$ deixa de sofrer tensão, os canais mecanossensíveis fecham-se e a frequência de potenciais de ação cessa (*silêncio do fuso*). Durante todo o tempo da contração motora, o sistema nervoso perderia o feedback proprioceptivo do membro, tornando-se incapaz de detectar se a carga aumentou ou se o membro sofreu um desvio mecânico.",
            r"Coativação Alfa-Gama e o colapso cerebelo-vestibular induzido por Álcool: Para preservar o feedback sensorial ininterrupto, as vias motoras descendentes corticais e do tronco encefálico (feixe corticoespinhal e trato rubroespinal) executam a **Coativação Alfa-Gama**: a cada ordem motora voluntária, o comando excitatório é emitido simultaneamente para os motoneurônios $\alpha$ e para os motoneurônios $\gamma$. Conforme o motoneurônio $\alpha$ contrai o músculo esquelético encurtando o órgão, o motoneurônio $\gamma$ dispara e contrai as duas extremidades polares das fibras intrafusais. Essa contração polar traciona a região central equatorial em direções opostas: a região sensora do fuso permanece sob tensão mecânica ideal durante todo o curso do movimento (*bias intrafusal ajustado*). Se durante o movimento o braço encontrar uma carga inesperadamente pesada, o fuso detecta a resistência instantaneamente e dispara o reflexo miotático via aferentes $\text{Ia}$, compensando e recrutando motoneurônios $\alpha$ adicionais para sustentar o peso sem oscilações. O álcool etílico e fármacos depressores exercem profunda ação inibitória (via GABA-A) sobre as vias motoras reticuloespinais e vestíbulo-espinais do tronco encefálico que regulam o tônus dos motoneurônios gama. Com a via gama deprimida: a sensibilidade dinâmica e estática dos fusos neuromusculares desaba. As informações de propriocepção inconsciente que sobem pelos tratos espinocerebelares para o cerebelo chegam corrompidas e com atraso temporal de milissegundos. O cerebelo torna-se incapaz de prever a inércia dos membros em movimento: o indivíduo manifesta a clássica **Ataxia Alcoólica** e **Dismetria** (erro de cálculo do alcance motor, errando o alvo no teste dedo-nariz e vacilando em marcha cambaleante de base alargada)."
        ),
        (
            r"A vulnerabilidade persistente e o risco de recaídas crônicas na dependência de drogas decorrem de alterações epigenéticas duradouras na cromatina dos circuitos estriatais e pré-frontais. O consumo de cocaína induz a acetilação de histonas mediada por acetiltransferases (como CBP/p300), enriquecendo marcas ativadoras de **Acetilação da Histona H3 nas Lisinas 9 e 14** ($\text{H3K9/14ac}$) e da **Histona H4 na Lisina 8** ($\text{H4K8ac}$) nos promotores dos genes *FosB*, *Bdnf* e da cinase *Cdk5*, desenfaixando a cromatina para transcrição facilitada. Concomitantemente, a privação materna ou estresse tóxico na infância — fatores epidemiológicos de altíssimo risco para adicção na vida adulta — correlaciona-se com a **Hipermetilação aberrante de Ilhas CpG de DNA** no promotor do gene do **Receptor de Glicocorticoide** (*NR3C1*) no hipocampo mediada pela DNA metiltransferase $\text{DNMT3a}$. Explique como a hipermetilação do promotor do gene *NR3C1* impede a ancoragem do fator de transcrição **NGFI-A** provocando a redução permanente da densidade de receptores de glicocorticoide no hipocampo, e fundamente por que essa falha no mecanismo de **Feedback Negativo do Eixo Hipotálamo-Hipófise-Adrenal (HHA)** resulta em hipercortisolemia sustentada que potencializa a vulnerabilidade sináptica à dependência química.",
            [
                r"A hipermetilação do promotor do gene NR3C1 bloqueia a ligação do fator NGFI-A reduzindo os receptores de glicocorticoide no hipocampo; sem receptores suficientes, o hipocampo perde a capacidade de exercer feedback negativo sobre o eixo HHA, levando a níveis cronicamente elevados de cortisol que sensibilizam os neurônios dopaminérgicos da ATV, hipertrofiando a resposta de recompensa às drogas e elevando a suscetibilidade à dependência.",
                "A metilação do gene NR3C1 transforma o hipocampo em uma glândula de saliva que hidrata a garganta.",
                "O receptor de glicocorticoide atua acelerando a eliminação de cálcio pelos ossos da face.",
                "O cortisol plasmático impede que qualquer substância psicoativa entre no sistema circulatório.",
                "A acetilação de histonas compacta permanentemente o DNA impedindo qualquer transcrição gênica celular."
            ],
            "A",
            r"A epigenética da metilação de DNA no promotor do gene NR3C1 e a perda de ancoragem de NGFI-A: O promotor 17 do gene do receptor de glicocorticoide (*NR3C1*) no hipocampo abriga um sítio de ligação consenso específico para o fator de transcrição dependente de atividade neural **NGFI-A** (também denominado Egr-1). Em condições de desenvolvimento neonatal seguro com afeto parental adequado: o promotor permanece em estado de hipometilação de citosinas em ilhas CpG. Quando o indivíduo enfrenta estresse tóxico precoce infantil, negligência ou exposição crônica a psicoativos na puberdade: a enzima $\text{DNMT3a}$ catalisa a adição covalente de grupos metila nos carbonos 5 dos anéis de citosina ($\text{5mC}$) exatamente no sítio de reconhecimento do $\text{NGFI-A}$. Essa metilação impõe impedimento estérico e atrai proteínas de ligação a metil-CpG ($\text{MeCP2}$), que recrutam desacetilases de histonas ($\text{HDACs}$). A cromatina compacta-se e o fator de transcrição $\text{NGFI-A}$ torna-se incapaz de se ancorar ao promotor: a taxa de transcrição desaba, resultando em uma **redução crônica permanente na densidade de receptores de glicocorticoide** ($\text{GR}$) nas células piramidais do hipocampo.",
            r"O colapso do Feedback Negativo do Eixo HHA e a sensibilização dopaminérgica: O hipocampo é a principal torre de controle inibitório central do sistema endócrino de estresse: quando os níveis de cortisol sanguíneo sobem, o cortisol difunde-se no encéfalo e ativa os receptores $\text{GR}$ hipocampais, os quais enviam projeções inibitórias GABAérgicas vigorosas para o Núcleo Paraventricular do Hipotálamo ($\text{PVN}$), cessando a liberação do Hormônio Liberador de Corticotrofina ($\text{CRH}$) e do $\text{ACTH}$ hipofisário (*Mecanismo Homeostático de Feedback Negativo*). Com a perda permanente de receptores $\text{GR}$ induzida pela hipermetilação epigenética: o hipocampo torna-se 'cego' aos níveis circulantes de glicocorticoides. O freio inibitório é rompido: o eixo HHA descarrega continuamente $\text{CRH}$ e $\text{ACTH}$, instalando um quadro crônico de **Hipercortisolemia Sustentada e Hiper-reatividade ao Estresse**. Os níveis cronicamente elevados de cortisol atravessam a barreira hematoencefálica e atuam na Área Tegmentar Ventral ($\text{ATV}$): potencializam a expressão da enzima tirosina hidroxilase e aumentam a responsividade excitatória dos receptores NMDA nos neurônios dopaminérgicos. Quando esse indivíduo na adolescência ou fase adulta tem seu primeiro contato experimental com uma droga de abuso (como cocaína, nicotina ou álcool): o circuito mesolímbico previamente hipersensibilizado pelo estresse dispara uma onda de dopamina no Núcleo Accumbens desproporcionalmente gigantesca em relação a um indivíduo controle. Esse pico suprafisiológico forja uma consolidação mnemônica hedônica instantânea (*reforço positivo e negativo potencializados*), explicando a base molecular pela qual o estresse precoce e as cicatrizes epigenéticas da cromatina aumentam geometricamente a vulnerabilidade humana ao vício químico e à perda de controle comportamental."
        )
    ]

    # Processa Básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI07 | dificuldade: basico | objeto: sistema-nervoso-coord-sensorial-motora-substancias-psicoativas -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")

    # Processa Intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI10 | dificuldade: intermediario | objeto: sistema-nervoso-coord-sensorial-motora-substancias-psicoativas -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")

    # Note: difíceis tem 7 questões escritas até agora. Vamos checar o len.
    # Precisamos de 20 questões difíceis completas!
    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI07, EF06CI10 | dificuldade: dificil | objeto: sistema-nervoso-coord-sensorial-motora-substancias-psicoativas -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append("- **Etapa 1:** " + et1)
        lines.append("- **Etapa 2:** " + et2)
        lines.append("")

    lines.append("## Referências")
    lines.append("- BEAR, Mark F.; CONNORS, Barry W.; PARADISO, Michael A. Neurociências: Desvendando o Sistema Nervoso. 4. ed. Porto Alegre: Artmed, 2017.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- KANDEL, Eric R. et al. Princípios de Neurociências. 5. ed. Porto Alegre: AMGH, 2014.")
    lines.append("- LENT, Roberto. Cem Bilhões de Neurônios: Conceitos Fundamentais de Neurociência. 2. ed. São Paulo: Atheneu, 2010.")
    lines.append("- RANG, Humphrey P. et al. Farmacologia de Rang & Dale. 8. ed. Rio de Janeiro: Elsevier, 2016.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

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
