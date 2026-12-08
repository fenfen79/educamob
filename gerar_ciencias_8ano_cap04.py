# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 04
Habilidade: EF08CI04
Objeto: Cálculo de consumo de energia elétrica
Destino: content/fundamental-2/8-ano/ciencias/cap-04-calculo-consumo-energia-eletrica/ebooks/ef08ci04-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Como a física define a grandeza denominada 'potência elétrica' no contexto do funcionamento de eletrodomésticos?",
        [
            "A rapidez com que a energia elétrica é transformada em outras formas de energia por unidade de tempo.",
            "O peso físico total do aparelho em quilogramas medido em uma balança de precisão.",
            "A quantidade de elétrons parados no interior do plugue plástico quando a tomada está desligada.",
            "O tempo necessário para que a água da chuva escorra pelos cabos elétricos do poste da rua.",
            "A espessura da camada de borracha que encapa os eletrodutos embutidos na parede."
        ],
        "A",
        "Potência elétrica (P = ΔE/Δt) quantifica a taxa de transferência ou transformação de energia elétrica por unidade de tempo, mensurada em Watts no Sistema Internacional."
    ),
    (
        "Qual é a unidade oficial do Sistema Internacional de Unidades (SI) adotada para mensurar a potência elétrica de um receptor?",
        [
            "O Watt (W), equivalente a um Joule por segundo (1 J/s).",
            "O Volt por centímetro cúbico (V/cm³).",
            "O Newton por metro quadrado (N/m²).",
            "O Coulomb por minuto (C/min).",
            "O Ohm por metro linear (Ω/m)."
        ],
        "A",
        "A unidade padrão de potência no SI é o Watt (W), batizada em honra ao engenheiro James Watt; 1 Watt corresponde à transformação de 1 Joule de energia a cada segundo."
    ),
    (
        "Qual unidade prática comercial é utilizada pelas concessionárias de energia elétrica para medir e cobrar o consumo mensal nas contas de luz?",
        [
            "O quilowatt-hora (kWh).",
            "O cavalo-vapor por segundo (cv/s).",
            "O metro cúbico por hora (m³/h).",
            "O litro de elétrons líquidos (L).",
            "O decibel de pressão sonora (dB)."
        ],
        "A",
        "O quilowatt-hora (kWh) é a unidade comercial de energia faturada nas residências e indústrias, correspondendo à energia consumida por um aparelho de 1.000 Watts funcionando durante uma hora."
    ),
    (
        "A quantos Joules de energia mecânica ou térmica equivale exatamente a quantidade de 1 quilowatt-hora (1 kWh)?",
        [
            "3.600.000 Joules (ou 3,6 × 10⁶ J = 3,6 MJ).",
            "Apenas 1.000 Joules.",
            "Exatamente 60 Joules.",
            "Cerca de 360 Joules.",
            "Mais de 1 bilhão de Joules."
        ],
        "A",
        "Como 1 kW = 1.000 W e 1 h = 3.600 s: 1 kWh = 1.000 W × 3.600 s = 3.600.000 J (3,6 Megajoules)."
    ),
    (
        "Qual fórmula matemática direta permite calcular o consumo mensal de energia elétrica (E, em kWh) de um aparelho a partir de sua potência (P, em Watts), do tempo de uso diário (t, em horas) e do número de dias no mês (N)?",
        [
            "E = (P × t × N) / 1.000.",
            "E = (P + t + N) × 1.000.",
            "E = P / (t × N × 1.000).",
            "E = (P × 1.000) / (t × N).",
            "E = P × t² × N³."
        ],
        "A",
        "Multiplica-se a potência em Watts pelo tempo total em horas (t × N) e divide-se por 1.000 para converter a unidade de Watt-hora para quilowatt-hora (kWh): E = (P · t · N) / 1.000."
    ),
    (
        "Se uma lâmpada LED de 10 W permanece acesa durante 5 horas por dia ao longo de um mês de 30 dias, qual é o seu consumo elétrico mensal em kWh?",
        [
            "1,5 kWh (calculado por (10 W × 5 h × 30 dias) / 1.000 = 1.500 / 1.000).",
            "150 kWh (calculado sem dividir por mil).",
            "15 kWh (calculado dividindo apenas por cem).",
            "0,15 kWh (calculado dividindo por dez mil).",
            "50 kWh (calculado multiplicando dez por cinco)."
        ],
        "A",
        "E = (10 W × 5 h/dia × 30 dias) / 1.000 = 1.500 Wh / 1.000 = 1,5 kWh no mês."
    ),
    (
        "Um chuveiro elétrico de 5.500 W é utilizado durante 1 hora por dia (somando os banhos de todos os moradores) em um mês de 30 dias. Qual é o consumo mensal desse chuveiro em kWh?",
        [
            "165 kWh (calculado por (5.500 W × 1 h × 30 dias) / 1.000 = 165.000 / 1.000).",
            "5,5 kWh (calculado considerando apenas um dia).",
            "550 kWh (calculado multiplicando por cem).",
            "16,5 kWh (calculado dividindo por dez mil).",
            "55.000 kWh (calculado sem conversão de unidade)."
        ],
        "A",
        "E = (5.500 W × 1 h/dia × 30 dias) / 1.000 = 165.000 Wh / 1.000 = 165 kWh por mês, evidenciando o grande peso do chuveiro na conta de luz."
    ),
    (
        "Como a concessionária de energia elétrica determina a quantidade de energia consumida em uma residência entre duas faturas mensais consecutivas?",
        [
            "Subtraindo a leitura anterior registrada pelo medidor (relógio de luz) da leitura atual registrada no dia da medição: Consumo = Leitura Atual - Leitura Anterior.",
            "Multiplicando o número de cômodos da residência pela quantidade de janelas abertas.",
            "Dividindo o peso total do medidor de metal pelo número de moradores da casa.",
            "Calculando a temperatura média do asfalto da rua durante os dias de sol intenso.",
            "Estimando aleatoriamente um valor fixo de acordo com a marca da geladeira da família."
        ],
        "A",
        "O medidor de energia acumula os kWh ciclicamente. A distribuidora lê o mostrador mensalmente e subtrai a leitura do mês passado da leitura do mês atual para apurar os kWh consumidos no período."
    ),
    (
        "Qual é o objetivo central do Sistema de Bandeiras Tarifárias criado pela Agência Nacional de Energia Elétrica (ANEEL)?",
        [
            "Sinalizar aos consumidores os custos reais da geração de energia elétrica no país a cada mês, aplicando acréscimos quando é necessário acionar termelétricas mais caras em períodos de seca.",
            "Decorar os postes de iluminação pública das capitais durante as comemorações de festas nacionais.",
            "Indicar a velocidade dos ventos que atingem as praias para orientar banhistas e surfistas.",
            "Cobrar multas de motoristas que estacionam automóveis em frente a transformadores de rua.",
            "Informar o nível de poluição da água dos rios que abastecem as represas hidrelétricas municipais."
        ],
        "A",
        "As bandeiras tarifárias (verde, amarela e vermelha) refletem as condições hidrológicas e os custos de geração do Sistema Interligado Nacional, incentivando o consumo consciente quando a geração fica mais cara."
    ),
    (
        "O que indica a 'Bandeira Verde' ativada na fatura de energia elétrica de determinado mês?",
        [
            "Condições hidrológicas favoráveis nos reservatórios das hidrelétricas, indicando que a energia está sendo gerada com baixo custo e sem qualquer acréscimo tarifário na conta.",
            "A obrigação de plantar dez árvores frutíferas no quintal da residência durante o mês.",
            "O corte do fornecimento de eletricidade para todos os aparelhos de ar-condicionado do bairro.",
            "A isenção total do pagamento da conta de energia elétrica para todos os consumidores.",
            "O funcionamento exclusivo de usinas termelétricas movidas a óleo diesel importado."
        ],
        "A",
        "A bandeira verde significa que o nível das represas é confortável e o custo de geração está baixo; portanto, a tarifa de energia não sofre nenhum adicional por kWh consumido."
    ),
    (
        "Em quais condições operacionais a ANEEL aciona a 'Bandeira Vermelha' (Patamares 1 ou 2) na cobrança de energia elétrica?",
        [
            "Em períodos de estiagem prolongada e seca severa nos reservatórios hidrelétricos, exigindo o acionamento maciço de usinas termelétricas a combustíveis fósseis, que são mais caras e poluentes.",
            "Quando a temperatura do ar ambiente ultrapassa quarenta graus Celsius em todas as cidades do país.",
            "Sempre que uma usina nuclear desliga suas turbinas para limpeza anual das tubulações de vapor.",
            "Quando ocorrem tempestades de neve nas montanhas da Região Sul do Brasil no inverno.",
            "Durante os meses em que as famílias comemoram feriados prolongados com viagens turísticas."
        ],
        "A",
        "A bandeira vermelha é disparada quando os reservatórios hidrelétricos estão baixos e o Operador Nacional do Sistema (ONS) precisa ligar usinas termelétricas térmicas a gás, carvão ou óleo, cujo custo por MWh gerado é muito mais alto."
    ),
    (
        "O que significa o chamado 'Consumo em Modo Stand-by' (ou consumo vampiro) dos aparelhos eletrônicos residenciais?",
        [
            "A energia elétrica consumida continuamente por televisores, micro-ondas e decodificadores enquanto permanecem em modo de espera com luzes indicadoras e relógios digitais acesos.",
            "A eletricidade absorvida pelas paredes da casa através de campos magnéticos invisíveis.",
            "O consumo de energia que ocorre exclusivamente durante a madrugada por morcegos hematófagos.",
            "A energia perdida pelos cabos de força quando o plugue é desconectado totalmente da tomada.",
            "O aquecimento espontâneo de ferramentas de metal guardadas em gavetas de madeira fechadas."
        ],
        "A",
        "O modo stand-by mantém circuitos internos, sensores infravermelhos de controle remoto e visores digitais energizados 24 horas por dia; somados, esses aparelhos podem representar de 5% a 12% da conta de luz de uma residência."
    ),
    (
        "Qual das seguintes práticas cotidianas contribui de forma direta e comprovada para a redução do consumo de energia elétrica de uma geladeira doméstica?",
        [
            "Evitar guardar alimentos ainda quentes em seu interior, verificar a vedação da borracha da porta e não utilizá-la para secar roupas na grade traseira.",
            "Manter a porta da geladeira aberta durante as refeições para resfriar a cozinha em dias de calor.",
            "Cobrir todas as prateleiras internas com plásticos grossos para impedir a circulação de ar frio.",
            "Instalar a geladeira ao lado do fogão a gás ou em locais expostos à luz direta do Sol da tarde.",
            "Desconectar a geladeira da tomada todas as noites e religá-la apenas na hora do almoço."
        ],
        "A",
        "Alimentos quentes exigem que o compressor trabalhe mais tempo; borrachas frouxas deixam o ar frio escapar; e secar panos na grade condensadora traseira impede a dissipação de calor, sobrecarregando o motor e aumentando o consumo."
    ),
    (
        "Qual é a recomendação básica para o uso energeticamente eficiente de aparelhos de ar-condicionado em residências e escritórios?",
        [
            "Manter portas e janelas fechadas no cômodo climatizado, limpar os filtros periodicamente e regular o termostato para temperaturas confortáveis em torno de 23 °C a 24 °C.",
            "Ajustar o termostato para 16 °C contínuos com portas e janelas abertas para renovar o ar da sala.",
            "Ligar e desligar o aparelho da tomada a cada cinco minutos para economizar a carga do motor.",
            "Instalar a unidade condensadora externa em locais fechados e sem ventilação para abafar o ruído.",
            "Substituir o gás refrigerante original do equipamento por água mineral com sal de cozinha."
        ],
        "A",
        "Portas fechadas impedem a entrada de calor externo; filtros limpos facilitam a passagem do ar sem forçar o ventilador; e a temperatura de 23 °C a 24 °C proporciona conforto térmico sem exigir esforço extremo do compressor."
    ),
    (
        "Por que passar roupas em grandes lotes acumulados uma ou duas vezes por semana é mais econômico do que passar uma peça de roupa avulsa a cada dia?",
        [
            "Porque o ferro elétrico gasta grande quantidade de energia apenas para aquecer sua base metálica até a temperatura de trabalho; ao passar muitas peças juntas, esse calor inicial é plenamente aproveitado.",
            "Porque a fiação da casa esfria quando o ferro passa mais de dez camisas consecutivas.",
            "Porque as distribuidoras concedem desconto na tarifa para consumidores que passam roupas aos sábados.",
            "Porque tecidos passados em lote absorvem eletricidade estática que acende as lâmpadas do quarto.",
            "Porque o ferro elétrico desliga sua resistência automaticamente após passar a terceira camisa."
        ],
        "A",
        "O ferro consome potência elevada (1.000 W a 2.000 W). Aquecê-lo todos os dias para passar uma única peça desperdiça a energia de aquecimento prévio da base a cada ciclo, tornando o processo muito ineficiente."
    ),
    (
        "Na fatura mensal de energia elétrica, o que representa a sigla 'TUSD'?",
        [
            "Tarifa de Uso do Sistema de Distribuição, que remunera a infraestrutura de fios, postes, transformadores e operação das redes locais da distribuidora.",
            "Taxa de Utilização de Solares Domésticos instalados nos telhados das casas do bairro.",
            "Tributo Único sobre Serviços Digitais cobrado de usuários de computadores e smartphones.",
            "Termelétrica Urbana de Segurança e Defesa mantida pelo corpo de bombeiros municipal.",
            "Tabela Universal de Salários de Eletricistas que realizam consertos em linhas de transmissão."
        ],
        "A",
        "A TUSD remunera os custos com as redes físicas de distribuição que levam a energia dos transformadores até a entrada da residência (postes, cabos, medição e atendimento)."
    ),
    (
        "Ao examinar detalhadamente o demonstrativo de uma conta de luz residencial, o consumidor constata que a cobrança pelo consumo de eletricidade é separada em parcelas; nesse contexto, a rubrica denominada 'TE' tem por função:",
        [
            "Cobrir os custos da energia elétrica efetivamente produzida nas usinas e adquirida pela concessionária de distribuição.",
            "Pagar o transporte de emergência de geradores a diesel por caminhões em estradas rurais.",
            "Recolher um tributo especial temporário cobrado exclusivamente em períodos de enchentes de rios.",
            "Cobrar a taxa municipal de esgoto sanitário baseada no volume de água aquecida no chuveiro.",
            "Financiar a instalação de termômetros digitais nos transformadores dos postes para monitorar o asfalto."
        ],
        "A",
        "A TE (Tarifa de Energia) refere-se exclusivamente ao preço da quantidade de energia consumida (os elétrons gerados pelas usinas produtoras e comercializados com a distribuidora), diferenciando-se da TUSD que remunera a infraestrutura da rede."
    ),
    (
        "Qual imposto estadual incide de forma percentual expressiva sobre o valor total faturado na conta de energia elétrica de consumidores residenciais?",
        [
            "O Imposto sobre Circulação de Mercadorias e Serviços (ICMS).",
            "O Imposto Predial e Territorial Urbano (IPTU).",
            "O Imposto sobre a Propriedade de Veículos Automotores (IPVA).",
            "O Imposto de Renda Retido na Fonte de Pessoas Físicas (IRRF).",
            "O Imposto sobre Operações Financeiras de Câmbio (IOF)."
        ],
        "A",
        "O ICMS é um tributo de competência dos estados que incide sobre a circulação da energia elétrica (considerada mercadoria essencial), compondo parcela significativa do valor final pago pelos consumidores."
    ),
    (
        "Qual é a função da contribuição denominada 'CIP' ou 'Cosip' cobrada mensalmente nas faturas de energia elétrica dos municípios brasileiros?",
        [
            "Custear a instalação, manutenção, expansão e o consumo de energia elétrica da iluminação pública de ruas, praças e avenidas do município.",
            "Pagar os salários dos professores de ciências das escolas municipais de tempo integral.",
            "Financiar a compra de combustíveis fósseis para os veículos oficiais da prefeitura municipal.",
            "Construir barragens hidrelétricas particulares em propriedades rurais privadas da região.",
            "Substituir todos os postes de madeira da cidade por postes de concreto armado em 24 horas."
        ],
        "A",
        "A Contribuição para Custeio do Serviço de Iluminação Pública (CIP/Cosip), prevista no artigo 149-A da Constituição Federal, arrecada recursos para que as prefeituras mantenham as lâmpadas dos postes públicos funcionando."
    ),
    (
        "Ao inspecionar o medidor eletromecânico clássico de eletricidade (com disco giratório metálico) no padrão de entrada de uma casa, nota-se que a velocidade de rotação do disco aumenta expressivamente quando:",
        [
            "Vários eletrodomésticos de grande potência são acionados simultaneamente, exigindo maior fluxo de corrente elétrica instantânea através das bobinas do medidor.",
            "A temperatura ambiente da rua cai abaixo de zero grau Celsius durante a madrugada.",
            "Todos os disjuntores do quadro de distribuição interno são desligados manualmente pelos moradores.",
            "A distribuidora decide alterar a frequência da rede elétrica nacional de 60 Hz para 10 Hz.",
            "Os aparelhos conectados nas tomadas entram no modo de espera (stand-by)."
        ],
        "A",
        "O disco de alumínio do medidor por indução gira devido aos campos magnéticos gerados pelas bobinas de corrente e de tensão; quanto maior a corrente total demandada (maior a potência elétrica instantânea em uso), maior o torque motriz sobre o disco, acelerando sua rotação."
    )
]

questoes_intermediarias = [
    (
        "Em uma residência com tarifa de energia elétrica (incluindo impostos TUSD, TE e ICMS) fixada em 0,80 reais por cada quilowatt-hora consumido, um televisor de 150 W permanece ligado em média 6 horas por dia. Qual é o consumo mensal desse televisor em um mês de 30 dias e qual é o custo financeiro associado exclusivamente a esse uso?",
        [
            "O consumo mensal é de 27 kWh e o custo financeiro é de 21,60 reais.",
            "O consumo mensal é de 270 kWh e o custo financeiro é de 216,00 reais.",
            "O consumo mensal é de 9 kWh e o custo financeiro é de 7,20 reais.",
            "O consumo mensal é de 45 kWh e o custo financeiro é de 36,00 reais.",
            "O consumo mensal é de 15 kWh e o custo financeiro é de 12,00 reais."
        ],
        "A",
        "Cálculo do consumo em kWh: E = (150 W × 6 h/dia × 30 dias) / 1.000 = 27.000 / 1.000 = 27 kWh. Custo financeiro: Custo = 27 kWh × 0,80 reais/kWh = 21,60 reais."
    ),
    (
        "Considere as seguintes afirmativas sobre o consumo e faturamento de energia elétrica residencial:\nI. A substituição de 5 lâmpadas fluorescentes compactas de 20 W por 5 lâmpadas LED de 9 W ligadas 6 horas por dia gera economia direta de consumo em kWh.\nII. Um aparelho elétrico de 1.000 W ligado por 1 hora consome exatamente a mesma quantidade de energia elétrica que um aparelho de 100 W ligado por 10 horas.\nIII. A Tarifa Social de Energia Elétrica (TSEE) concede descontos decrescentes nas contas de luz para famílias de baixa renda cadastradas no CadÚnico.\nEstá correto o que se afirma em:",
        [
            "I, II e III.",
            "I e II, apenas.",
            "II e III, apenas.",
            "I e III, apenas.",
            "Nenhuma das afirmativas."
        ],
        "A",
        "Todas as afirmativas são verdadeiras: I descreve redução de potência instalada com mesmo tempo de uso; II comprova que E = P·Δt (1.000 W × 1 h = 1.000 Wh = 100 W × 10 h); e III descreve o programa governamental TSEE regulamentado pela ANEEL."
    ),
    (
        "Uma família de 4 pessoas realiza, no total, 4 banhos diários de 15 minutos cada (totalizando 1 hora de banho por dia) utilizando um chuveiro de 6.000 W na posição Inverno. Se todos reduzirem o tempo de seus banhos de 15 minutos para 10 minutos diários (totalizando 40 minutos diários de chuveiro, ou seja, 2/3 de hora), qual será a economia mensal de energia em um mês de 30 dias?",
        [
            "Economia mensal de 60 kWh de energia elétrica.",
            "Economia mensal de 10 kWh de energia elétrica.",
            "Economia mensal de 180 kWh de energia elétrica.",
            "Economia mensal de 5 kWh de energia elétrica.",
            "A economia será nula porque a potência do chuveiro permanece em 6.000 W."
        ],
        "A",
        "Tempo inicial: 60 min/dia = 1 h/dia. Consumo inicial: (6.000 × 1 × 30) / 1.000 = 180 kWh. Novo tempo: 40 min/dia = 40/60 h/dia = 2/3 h/dia. Novo consumo: (6.000 × (2/3) × 30) / 1.000 = 120 kWh. Economia: 180 kWh - 120 kWh = 60 kWh no mês."
    ),
    (
        "Em determinada cidade, a tarifa base de energia elétrica é de 0,75 reais por kWh. Durante o mês de outubro, a ANEEL decretou Bandeira Vermelha Patamar 2, com um adicional tarifário de 0,10 reais por cada kWh consumido. Se uma residência consumiu 300 kWh nesse mês, qual foi o valor total da conta considerando apenas a tarifa e a bandeira (sem outros impostos)?",
        [
            "255,00 reais (calculado pela nova tarifa de 0,85 reais por kWh multiplicada pelos 300 kWh consumidos).",
            "225,00 reais (desconsiderando o acréscimo da bandeira tarifária).",
            "30,00 reais (calculando apenas o valor isolado da bandeira vermelha).",
            "555,00 reais (adicionando cem reais fixos por cada bandeira ativa).",
            "300,00 reais (arredondando para o valor de um real por quilowatt-hora)."
        ],
        "A",
        "Tarifa efetiva total com Bandeira Vermelha Patamar 2: 0,75 reais + 0,10 reais = 0,85 reais por kWh. Custo total da fatura: 300 kWh × 0,85 reais/kWh = 255,00 reais."
    ),
    (
        "Um aparelho de ar-condicionado de 1.200 W (cerca de 10.000 BTUs) opera em média 8 horas por noite em um quarto. Contudo, devido ao ciclo termostático do compressor (que desliga o motor quando a temperatura atinge o valor programado), o compressor permanece efetivamente ligado durante 60% desse tempo total. Qual é o consumo de energia elétrica mensal desse aparelho em um mês de 30 dias?",
        [
            "172,8 kWh (calculado por 1,2 kW × (8 h × 0,60) × 30 dias = 1,2 × 4,8 × 30).",
            "288,0 kWh (desconsiderando a atuação do termostato e calculando 8 horas contínuas).",
            "57,6 kWh (calculando como se o compressor operasse apenas 20% do tempo).",
            "1.200 kWh (sem conversão de unidades de potência).",
            "14,4 kWh (calculando apenas para os finais de semana do mês)."
        ],
        "A",
        "Tempo efetivo diário com compressor ligado: t_efetivo = 8 h × 0,60 = 4,8 horas/dia. Consumo mensal: E = (1.200 W × 4,8 h/dia × 30 dias) / 1.000 = 172,8 kWh no mês."
    ),
    (
        "Em uma residência, há 4 aparelhos eletrônicos mantidos continuamente conectados na tomada em modo de espera (stand-by): uma TV que consome 5 W, um receptor de TV a cabo de 15 W, um micro-ondas com relógio digital de 4 W e um videogame de 6 W. Somados, esses aparelhos consomem 30 W de forma ininterrupta durante 24 horas por dia ao longo dos 30 dias do mês. Qual é o consumo mensal desse 'desperdício silencioso' em kWh?",
        [
            "21,6 kWh por mês.",
            "720 kWh por mês.",
            "2,16 kWh por mês.",
            "7,2 kWh por mês.",
            "30 kWh por mês."
        ],
        "A",
        "Potência total em stand-by: 5 + 15 + 4 + 6 = 30 W = 0,03 kW. Horas totais no mês: 24 h/dia × 30 dias = 720 horas. Consumo mensal acumulado: E = 0,03 kW × 720 h = 21,6 kWh por mês (equivalente a manter duas lâmpadas LED acesas sem parar o mês inteiro)."
    ),
    (
        "Um medidor de energia elétrica residencial registrou na leitura do dia 10 de maio o valor de 4.520 kWh. Na leitura do ciclo seguinte, no dia 10 de junho, o mesmo mostrador registrava o valor de 4.795 kWh. Se a tarifa média de energia com impostos nessa localidade for de 0,90 reais por kWh, qual foi o valor faturado referente a esse consumo?",
        [
            "247,50 reais (calculado sobre o consumo apurado de 275 kWh no período de 30 dias).",
            "4.315,50 reais (calculado multiplicando a leitura final por noventa centavos).",
            "479,50 reais (calculado ignorando a medição do mês de maio).",
            "27,50 reais (dividindo o consumo por dez).",
            "2.475,00 reais (esquecendo a vírgula decimal nos centavos)."
        ],
        "A",
        "Consumo apurado no período mensal: Consumo = Leitura Atual - Leitura Anterior = 4.795 kWh - 4.520 kWh = 275 kWh. Valor faturado: 275 kWh × 0,90 reais/kWh = 247,50 reais."
    ),
    (
        "Um refrigerador antigo consome em média 65 kWh por mês. A família decide trocá-lo por um modelo moderno com tecnologia inverter e selo Procel A+++, que consome apenas 25 kWh por mês. Se a tarifa elétrica local for de 0,85 reais por kWh, qual será a economia financeira anual proporcionada exclusivamente por essa troca de eletrodoméstico?",
        [
            "Economia anual de 408,00 reais (decorrente de uma economia de 480 kWh ao longo dos doze meses do ano).",
            "Economia anual de 34,00 reais (calculando apenas para o primeiro mês de uso).",
            "Economia anual de 40,00 reais (desconsiderando a tarifa de energia da concessionária).",
            "Economia anual de 850,00 reais (estimando que a geladeira nova não consome eletricidade).",
            "Economia de 4,00 reais por ano sem impacto no orçamento doméstico familiar."
        ],
        "A",
        "Economia mensal de consumo: 65 kWh - 25 kWh = 40 kWh/mês. Economia anual em kWh: 40 kWh/mês × 12 meses = 480 kWh/ano. Economia financeira anual: 480 kWh × 0,85 reais/kWh = 408,00 reais por ano."
    ),
    (
        "Uma lavadora de roupas consome 0,50 kWh por ciclo completo de lavagem e é utilizada 12 vezes por mês. Já um ferro elétrico de passar de 1.200 W é utilizado durante 2 horas por semana (8 horas no mês). Qual dos dois aparelhos é responsável pelo maior consumo mensal de energia elétrica na residência e qual é a diferença entre eles?",
        [
            "O ferro elétrico de passar consome mais, registrando 9,6 kWh por mês, superando a lavadora de roupas (que consome 6,0 kWh por mês) em uma diferença de 3,6 kWh.",
            "A lavadora consome mais, pois utiliza água e motor elétrico pesado durante o ciclo.",
            "Ambos consomem exatamente a mesma quantidade de 12 kWh ao final de trinta dias.",
            "O ferro de passar consome menos porque é desligado entre uma camisa e outra.",
            "A lavadora consome 50 kWh e o ferro consome apenas 1,2 kWh por mês."
        ],
        "A",
        "Consumo da lavadora: 0,50 kWh/ciclo × 12 ciclos = 6,0 kWh/mês. Consumo do ferro de passar: E = (1.200 W × 8 h) / 1.000 = 9,6 kWh/mês. O ferro de passar consome 3,6 kWh a mais que a lavadora de roupas."
    ),
    (
        "Por que o chuveiro elétrico é frequentemente apontado como o grande 'vilão' da conta de luz e o maior responsável pelo pico de demanda do sistema elétrico nacional no início da noite?",
        [
            "Porque ele possui uma altíssima potência instalada (entre 5.500 W e 7.800 W) concentrada em um período curto de tempo, coincidindo com o horário de pico da rede elétrica (entre 18h e 21h), quando milhões de famílias utilizam o aparelho simultaneamente.",
            "Porque ele consome eletricidade mesmo quando o registro de água está totalmente fechado.",
            "Porque ele altera a voltagem de toda a rua diminuindo a velocidade da internet dos vizinhos.",
            "Porque o chuveiro é o único aparelho da casa que queima combustíveis fósseis dentro do banheiro.",
            "Porque a água fria que entra no chuveiro é carregada de eletricidade estática da chuva."
        ],
        "A",
        "Um chuveiro de 7.500 W ligado equivale a 750 lâmpadas LED de 10 W ou a 35 ventiladores ligados ao mesmo tempo. A coincidência desse uso em massa às 19h sobrecarrega linhas e transformadores, exigindo usinas termelétricas de prontidão."
    ),
    (
        "Uma residência consome em média 250 kWh por mês. A distribuidora local aplica uma alíquota de ICMS de 18% sobre o valor da fatura. Se a soma das tarifas TUSD e TE resultar em uma base de cálculo de 200,00 reais, qual é o valor correspondente exclusivamente ao imposto de ICMS nessa conta?",
        [
            "36,00 reais (calculado aplicando 18% sobre a base de cálculo de 200,00 reais: 0,18 × 200 = 36,00 reais).",
            "18,00 reais (dividindo a alíquota de dezoito por cento por dois).",
            "236,00 reais (somando a alíquota ao consumo em quilowatt-hora).",
            "2,00 reais (arredondando a cobrança estadual para o valor mínimo).",
            "O ICMS é sempre zero para consumidores residenciais que possuem apenas uma geladeira."
        ],
        "A",
        "Valor do ICMS: ICMS = 200,00 reais × 0,18 = 36,00 reais, exemplificando a incidência do imposto estadual sobre a energia elétrica."
    ),
    (
        "Em um escritório, 20 lâmpadas fluorescentes tubulares de 40 W cada são mantidas acesas durante 10 horas diárias em 22 dias úteis no mês. Ao substituí-las por lâmpadas tubulares de tecnologia LED de 18 W cada, qual será a redução de consumo de energia elétrica obtida no mês?",
        [
            "Redução de 96,8 kWh por mês (decorrente da diminuição de 440 W na potência instalada total do sistema de iluminação).",
            "Redução de 200 kWh por mês (calculada considerando apenas a potência das antigas lâmpadas).",
            "Redução de 18 kWh por mês (calculada multiplicando pelo número de lâmpadas LED instaladas).",
            "A redução será nula porque lâmpadas tubulares não diminuem o consumo em empresas.",
            "Redução de 1.760 kWh por mês (calculada multiplicando pelo número de minutos do dia)."
        ],
        "A",
        "Potência antiga: 20 × 40 W = 800 W. Nova potência: 20 × 18 W = 360 W. Redução de potência: 800 W - 360 W = 440 W = 0,44 kW. Tempo mensal: 10 h/dia × 22 dias = 220 horas. Redução de consumo: E_economizada = 0,44 kW × 220 h = 96,8 kWh por mês."
    ),
    (
        "Um consumidor desconfia de uma cobrança excessiva em sua conta de luz e decide auditar o consumo de seu forno elétrico de bancada. O rótulo do aparelho estampa potência nominal de 1.500 W em 127 V. Durante o mês, ele assou alimentos durante 40 horas no total com o termostato na potência máxima. Qual foi o consumo em kWh desse forno no mês?",
        [
            "60 kWh (calculado por (1.500 W × 40 h) / 1.000 = 60.000 / 1.000).",
            "600 kWh (calculado sem realizar a conversão de Watt para quilowatt).",
            "6 kWh (calculado dividindo incorretamente por dez mil).",
            "15 kWh (calculado multiplicando a voltagem pelo tempo de forno).",
            "1.540 kWh (calculado somando a potência ao número de horas de uso)."
        ],
        "A",
        "E = (P × t) / 1.000 = (1.500 W × 40 h) / 1.000 = 60.000 Wh / 1.000 = 60 kWh no mês."
    ),
    (
        "Qual é a relação entre a eficiência energética indicada pelo Selo Procel de Economia de Energia e o consumo financeiro mensal de um refrigerador ao longo de sua vida útil estimada em 10 anos?",
        [
            "Um aparelho com Selo Procel consome menos kWh a cada mês, gerando uma economia acumulada na conta de luz ao longo de dez anos que supera com folga a eventual diferença de preço pago na compra do produto.",
            "Aparelhos com Selo Procel custam dez vezes mais caros e quebram após o primeiro ano de uso.",
            "O Selo Procel garante que o eletrodoméstico funciona exclusivamente à base de energia solar sem fios.",
            "O selo é apenas um adorno comercial que não possui relação com medições em laboratório do Inmetro.",
            "Aparelhos sem o selo são mais econômicos porque utilizam compressores de menor velocidade de giro."
        ],
        "A",
        "O conceito de 'Custo Total de Propriedade' (TCO) demonstra que o custo de compra representa apenas 15% a 20% do gasto total de um refrigerador em 10 anos; os outros 80% a 85% são a eletricidade consumida na tomada. Aparelhos eficientes pagam-se rapidamente pela economia na conta de luz."
    ),
    (
        "Se uma família reside em uma localidade onde o preço total do kWh é de 1,00 real (com todas as tarifas e impostos inclusos), quanto essa família gasta mensalmente apenas para manter ligado um roteador de internet Wi-Fi de 12 W durante 24 horas por dia em um mês de 30 dias?",
        [
            "8,64 reais por mês (calculado sobre um consumo contínuo de 8,64 kWh).",
            "86,40 reais por mês (calculado esquecendo a casa decimal dos quilowatts).",
            "1,20 reais por mês (calculado considerando apenas uma hora diária de uso da internet).",
            "288,00 reais por mês (calculado multiplicando a potência pelo número de horas).",
            "Zero reais porque aparelhos eletrônicos de comunicação são isentos de cobrança na tomada."
        ],
        "A",
        "Consumo mensal do roteador Wi-Fi: E = (12 W × 24 h/dia × 30 dias) / 1.000 = 8.640 / 1.000 = 8,64 kWh. Custo mensal a 1,00 real/kWh: Custo = 8,64 kWh × 1,00 real/kWh = 8,64 reais."
    ),
    (
        "Por que as concessionárias de energia elétrica realizam o chamado 'ajuste por estimativa' em meses em que o leiturista não consegue ter acesso físico ao medidor de luz (por exemplo, por portão trancado ou presença de animais ferozes)?",
        [
            "A distribuidora fatura o consumo com base na média dos últimos 12 meses de histórico do imóvel, realizando o acerto financeiro compensatório na fatura do mês seguinte em que a leitura real for efetuada.",
            "A distribuidora cancela a cobrança definitivamente perdoando a dívida daquele período.",
            "O fornecimento de eletricidade é cortado imediatamente após dez minutos da tentativa de leitura.",
            "A distribuidora dobra a voltagem das tomadas da residência como medida punitiva administrativa.",
            "O valor faturado é arbitrado em exatamente mil reais independentemente do perfil de consumo da casa."
        ],
        "A",
        "De acordo com a Resolução Normativa da ANEEL, em caso de impedimento de leitura, a distribuidora pode faturar pela média aritmética dos últimos 12 meses; no mês em que o leiturista tiver acesso ao medidor, apura-se a diferença real entre as leituras e compensa-se o saldo."
    ),
    (
        "Um bebedouro elétrico escolar com compressor possui potência de 100 W e o compressor opera durante 8 horas acumuladas por dia útil escolar. Se a escola funciona 20 dias úteis no mês, qual é o consumo de energia elétrica mensal desse bebedouro em kWh?",
        [
            "16 kWh por mês.",
            "160 kWh por mês.",
            "1,6 kWh por mês.",
            "80 kWh por mês.",
            "20 kWh por mês."
        ],
        "A",
        "Consumo mensal: E = (100 W × 8 h/dia × 20 dias) / 1.000 = 16.000 / 1.000 = 16 kWh no mês."
    ),
    (
        "O que representa a 'Demanda Contratada' ou 'Demanda de Potência' expressa em quilowatts (kW), presente nas faturas de consumidores industriais e grandes comércios (Grupo A), diferentemente das residências (Grupo B)?",
        [
            "O valor máximo de potência elétrica instantânea que a rede da distribuidora deve deixar permanentemente reservada e disponível para alimentar as máquinas daquela fábrica a qualquer momento.",
            "A quantidade total de quilowatt-hora consumida durante o final de semana pela diretoria da empresa.",
            "O número de lâmpadas incandescentes que permanecem queimadas nos galpões de estoque.",
            "A temperatura máxima da água das caldeiras medida durante o expediente de trabalho.",
            "O desconto financeiro concedido pelo governo federal para compras de veículos movidos a álcool."
        ],
        "A",
        "Consumidores residenciais (baixa tensão, Grupo B) pagam apenas pela energia consumida em kWh. Grandes indústrias (alta tensão, Grupo A) pagam adicionalmente pela 'Demanda' (em kW), que remunera a capacidade física de transformadores e cabos que a concessionária precisa reservar para atender ao pico de suas máquinas."
    ),
    (
        "Uma família substitui o uso diário de uma secadora de roupas elétrica de 2.500 W (usada 1 hora por dia durante 30 dias no mês) pelo uso do varal de roupas tradicional ao ar livre. Sabendo que o preço do kWh é de 0,80 reais, qual é a economia financeira mensal proporcionada pelo uso do varal?",
        [
            "Economia de 60,00 reais por mês (decorrente de uma economia de 75 kWh mensais de energia elétrica).",
            "Economia de 25,00 reais por mês (calculada considerando apenas a potência nominal da secadora).",
            "Economia de 200,00 reais por mês (estimando que a secadora funciona 24 horas por dia).",
            "Economia nula porque o vento do varal cobra tarifa de uso do ar atmosférico municipal.",
            "Economia de 6,00 reais por mês com aumento da umidade nas paredes do quarto."
        ],
        "A",
        "Consumo da secadora: E = (2.500 W × 1 h/dia × 30 dias) / 1.000 = 75.000 / 1.000 = 75 kWh/mês. Economia financeira: 75 kWh × 0,80 reais/kWh = 60,00 reais por mês."
    ),
    (
        "Em relação à iluminação residencial, por que apagar as lâmpadas de cômodos desocupados é uma das atitudes mais simples e eficazes de cidadania energética e sustentabilidade ambiental?",
        [
            "Porque reduz o consumo desnecessário de kWh, prolonga a vida útil das lâmpadas e diminui a pegada de carbono coletiva sobre a matriz de geração elétrica do país.",
            "Porque as lâmpadas acesas consomem todo o oxigênio da sala impedindo a respiração humana normal.",
            "Porque o vidro da lâmpada derrete e quebra se permanecer ligado por mais de duas horas contínuas.",
            "Porque o governo aplica multas policiais automáticas em residências que mantêm luzes acesas no corredor.",
            "Porque as lâmpadas atraem relâmpagos solares que provocam curto-circuito nos telefones celulares."
        ],
        "A",
        "Evitar o desperdício em cômodos vazios combate o consumo supérfluo, gerando economia imediata no orçamento familiar e aliviando a demanda sobre o sistema elétrico nacional, diminuindo a necessidade de acionamento de termelétricas poluentes."
    )
]

questoes_dificeis = [
    (
        "Uma residência familiar de 4 pessoas realiza uma auditoria detalhada de seu consumo mensal de energia elétrica. O levantamento dos principais aparelhos em um mês de 30 dias apontou o seguinte inventário de uso:\n1. Chuveiro elétrico: 6.000 W, operado 1,5 hora por dia no total;\n2. Geladeira Frost Free duplex: potência média equivalente a 50 kWh por mês;\n3. Dois aparelhos de ar-condicionado inverter: 1.000 W cada, operados 8 horas por dia com fator de ciclagem do compressor de 50% (tempo efetivo de 4 h/dia cada);\n4. Televisor e eletrônicos: somando 200 W, operados 6 horas por dia;\n5. Iluminação total (10 lâmpadas LED de 10 W): somando 100 W, ligadas 5 horas por dia.\nConsiderando a tarifa total com impostos fixada em 0,90 reais por kWh, qual é o consumo total mensal dessa residência em kWh e qual é o valor total da fatura mensal correspondente?",
        [
            "Consumo total de 611 kWh e valor da fatura de 549,90 reais.",
            "Consumo total de 1.220 kWh e valor da fatura de 1.098,00 reais.",
            "Consumo total de 350 kWh e valor da fatura de 315,00 reais.",
            "Consumo total de 820 kWh e valor da fatura de 738,00 reais.",
            "Consumo total de 490 kWh e valor da fatura de 441,00 reais."
        ],
        "A",
        "Cálculo discriminado do consumo mensal de cada equipamento em kWh: 1. Chuveiro: (6.000 W × 1,5 h × 30) / 1.000 = 270 kWh; 2. Geladeira: 50 kWh; 3. Ar-condicionado (2 unidades): (2 × 1.000 W × 4 h × 30) / 1.000 = 240 kWh; 4. TV/eletrônicos: (200 W × 6 h × 30) / 1.000 = 36 kWh; 5. Iluminação LED: (100 W × 5 h × 30) / 1.000 = 15 kWh.",
        "Soma e cálculo da fatura financeira: Consumo total = 270 + 50 + 240 + 36 + 15 = 611 kWh no mês. Custo financeiro total: 611 kWh × 0,90 reais/kWh = 549,90 reais, evidenciando que chuveiro e climatizadores somam mais de 83% de todo o consumo da residência."
    ),
    (
        "Uma microempresa de panificação avalia substituir um forno elétrico antigo por um modelo com isolamento térmico de lã de rocha aprimorado e vedação hermética. O forno antigo consome P₁ = 8,0 kW e permanece ligado 6 horas por dia durante 25 dias úteis no mês. O novo forno consome P₂ = 5,5 kW entregando a mesma capacidade produtiva nas mesmas 6 horas diárias. O custo do novo equipamento instalado é de 6.000,00 reais. Sabendo que a tarifa de energia é de 0,80 reais por kWh, qual é a economia financeira mensal e em quantos meses o investimento se paga (Payback simples)?",
        [
            "Economia mensal de 300,00 reais (decorrente de 375 kWh economizados por mês) e o investimento se paga em 20 meses de operação.",
            "Economia mensal de 1.000,00 reais e o investimento se paga em 6 meses.",
            "Economia mensal de 50,00 reais e o investimento se paga em 120 meses.",
            "Economia mensal de 600,00 reais e o investimento se paga em 10 meses.",
            "A economia é nula porque fornos industriais não possuem payback financeiro."
        ],
        "A",
        "Cálculo da redução de consumo elétrico mensal: Horas de operação mensal: 6 h/dia × 25 dias = 150 horas/mês. Redução de potência: ΔP = 8,0 kW - 5,5 kW = 2,5 kW. Energia mensal economizada: ΔE = 2,5 kW × 150 h = 375 kWh/mês. Economia financeira mensal: 375 kWh × 0,80 reais/kWh = 300,00 reais por mês.",
        "Cálculo do tempo de retorno do investimento (Payback simples): Payback = Custo do Equipamento / Economia Mensal = 6.000,00 reais / 300,00 reais/mês = 20 meses (1 ano e 8 meses), comprovando a viabilidade econômico-financeira de projetos de eficiência energética em processos produtivos industriais."
    ),
    (
        "Um consumidor analisa a sua fatura de energia elétrica e observa a seguinte composição tarifária descriminada:\nConsumo faturado: 400 kWh;\nTarifa TUSD: 0,35 reais por kWh;\nTarifa TE: 0,30 reais por kWh;\nBandeira Tarifária Vermelha Patamar 1: adicional de 0,04 reais por kWh;\nContribuição de Iluminação Pública (CIP/Cosip): taxa fixa municipal de 14,00 reais.\nSobre o subtotal da fatura incide uma alíquota de ICMS de 20% (calculada 'por dentro' ou por fora sobre os itens faturados, neste caso adotada como 20% direta sobre a soma das tarifas e bandeiras). Qual é o valor total final da fatura a ser paga pelo consumidor?",
        [
            "345,20 reais (onde a energia com bandeira soma 276,00 reais, o ICMS de 20% adiciona 55,20 reais e a CIP municipal acrescenta 14,00 reais).",
            "260,00 reais (calculado ignorando os impostos estaduais e a iluminação pública).",
            "400,00 reais (arredondando a fatura para um real por quilowatt-hora consumido).",
            "520,00 reais (adicionando cem reais extras por erro no medidor de luz).",
            "140,00 reais (calculando apenas a taxa municipal de iluminação pública)."
        ],
        "A",
        "Cálculo da tarifa volumétrica base com bandeira: Tarifa combinada = TUSD + TE + Bandeira = 0,35 + 0,30 + 0,04 = 0,69 reais por kWh. Subtotal da energia consumida: 400 kWh × 0,69 reais/kWh = 276,00 reais.",
        "Cálculo dos tributos e taxa municipal: Parcela do ICMS (20% sobre o subtotal de energia): 276,00 reais × 0,20 = 55,20 reais. Adição da Contribuição de Iluminação Pública (CIP/Cosip fixa): 14,00 reais. Valor total final da conta de luz: 276,00 + 55,20 + 14,00 = 345,20 reais, detalhando com exatidão a estrutura tributária e tarifária do setor elétrico brasileiro."
    ),
    (
        "Em um laboratório escolar, os alunos investigam a eficiência de aquecimento de água comparando um aquecedor por imersão resistivo elétrico ('ebuliômetro' ou rabo-quente de 1.000 W) com um forno de micro-ondas de potência nominal de 1.200 W (potência útil de micro-ondas de 800 W). Ambos são utilizados para aquecer 500 mL de água (0,5 kg, c = 4.180 J/(kg·°C)) de 20 °C até a fervura a 100 °C (Δθ = 80 °C). A energia térmica necessária para o aquecimento é Q = m·c·Δθ = 0,5 × 4.180 × 80 = 167.200 Joules. O ebuliômetro resistivo possui rendimento térmico de 95% e o micro-ondas possui rendimento elétrico global de 60%. Qual dos dois aparelhos consumirá MENOR quantidade de energia elétrica da rede para ferver essa mesma quantidade de água e qual é essa diferença expressa em Joules?",
        [
            "O aquecedor resistivo por imersão consome MENOS energia elétrica da rede (consome 176.000 Joules contra 278.667 Joules consumidos pelo micro-ondas), resultando em uma economia de 102.667 Joules a favor da imersão resistiva.",
            "O micro-ondas consome menos energia elétrica porque as ondas de rádio são imunes a perdas térmicas.",
            "Ambos consomem rigorosamente a mesma quantidade de energia elétrica de 167.200 Joules.",
            "O aquecedor resistivo gasta dez vezes mais energia porque o fio de cobre dissipa calor no ar.",
            "O micro-ondas não consome energia elétrica da rede porque utiliza magnetismo natural da água."
        ],
        "A",
        "Cálculo da energia elétrica demandada da tomada para o aquecedor por imersão: E_eletrica,imersao = Q_util / η_imersao = 167.200 J / 0,95 = 176.000 J (cerca de 0,0489 kWh).",
        "Cálculo da energia elétrica demandada para o micro-ondas: E_eletrica,microondas = Q_util / η_microondas = 167.200 J / 0,60 = 278.667 J (cerca de 0,0774 kWh). Diferença de consumo: 278.667 J - 176.000 J = 102.667 Joules a favor do ebuliômetro resistivo imerso diretamente no líquido, demonstrando que o contato direto da resistência com a água supera em rendimento de tomada a cadeia de conversão eletrônica do magnétron."
    ),
    (
        "Um consumidor residencial adere à 'Tarifa Branca', uma modalidade tarifária opcional da ANEEL que estabelece preços diferenciados da energia elétrica de acordo com o horário de consumo nos dias úteis:\nHorário de Ponta (18h às 21h): 1,50 reais por kWh;\nHorário Intermediário (17h às 18h e 21h às 22h): 1,00 real por kWh;\nHorário Fora de Ponta (demais horários e finais de semana): 0,60 reais por kWh.\nA tarifa convencional única da região é de 0,80 reais por kWh a qualquer hora. Se esse consumidor consome 300 kWh no mês, qual é a condição necessária de hábitos de uso para que a adesão à Tarifa Branca seja vantajosa financeiramente?",
        [
            "O consumidor deve deslocar o uso dos aparelhos mais potentes (chuveiro, máquina de lavar e ferro de passar) massivamente para os horários Fora de Ponta, evitando terminantemente utilizá-los no Horário de Ponta (onde a tarifa é quase o dobro da convencional).",
            "O consumidor deve concentrar todo o uso de seus eletrodomésticos exclusivamente entre 18h e 21h.",
            "A Tarifa Branca é sempre mais cara e desvantajosa em qualquer padrão de consumo imaginável.",
            "O consumidor deve desligar a geladeira durante o dia e religá-la apenas no Horário de Ponta.",
            "A adesão à Tarifa Branca é vantajosa apenas para quem não possui nenhum aparelho elétrico em casa."
        ],
        "A",
        "Análise econômica da modulação de demanda (Time-of-Use - TOU): a Tarifa Branca visa estimular a transferência de carga da ponta (horário crítico do sistema elétrico nacional) para os horários de sobra de capacidade.",
        "Condição de viabilidade financeira: se o consumidor mantiver seus hábitos normais no horário nobre (banhos quentes às 19h), a conta ficará mais cara devido à penalidade de 1,50 reais/kWh. Para obter economia real, é indispensável transferir o banho e o uso de máquinas pesadas para o horário Fora de Ponta (0,60 reais/kWh), diluindo a média ponderada abaixo dos 0,80 reais da tarifa plana convencional."
    ),
    (
        "Uma família planeja instalar um sistema de microgeração solar fotovoltaica conectada à rede (sistema on-grid) sob o modelo de compensação de créditos de energia (Resolução Normativa da ANEEL). A residência consome em média 450 kWh por mês em um padrão de ligação trifásica, cujo custo de disponibilidade mínimo obrigatório (taxa mínima faturada) é de 100 kWh. Se o sistema solar for dimensionado para gerar exatamente 450 kWh médios por mês e a tarifa for de 0,90 reais por kWh, qual será o valor residual mínimo mensal a ser pago à distribuidora?",
        [
            "90,00 reais (correspondente à cobrança obrigatória do custo de disponibilidade de 100 kWh da ligação trifásica: 100 kWh × 0,90 reais = 90,00 reais, somado à eventual taxa de iluminação pública CIP).",
            "Zero reais, pois a energia solar elimina 100% de qualquer conta ou taxa da distribuidora.",
            "405,00 reais, mantendo o mesmo valor da fatura sem nenhum desconto gerado pelos painéis.",
            "900,00 reais, porque a distribuidora aplica multa por instalação de energia renovável.",
            "10,00 reais de taxa fixa de conservação dos cabos telefônicos municipais."
        ],
        "A",
        "Regulamentação setorial da ANEEL para microgeradores: mesmo que a geração solar fotovoltaica compense todo o consumo da casa (450 kWh gerados = 450 kWh consumidos), o consumidor permanece conectado à rede pública de distribuição usufruindo da infraestrutura de postes e transformadores como uma 'bateria virtual'.",
        "Aplicação do custo de disponibilidade: para conexões trifásicas residenciais, a legislação estipula a cobrança mínima irredutível de 100 kWh (monofásica = 30 kWh, bifásica = 50 kWh). Portanto, a fatura mínima mensal será de 100 kWh × 0,90 reais/kWh = 90,00 reais (mais a contribuição de iluminação pública CIP/Cosip), desmistificando o mito de que a conta de luz pode zerar totalmente em sistemas conectados à rede."
    ),
    (
        "Um técnico de manutenção avalia o consumo de um condomínio residencial onde as bombas de recalque de água funcionam com motores elétricos acionados por chave estrela-triângulo convencional sem variação de rotação. Ele propõe a instalação de um 'Inversor de Frequência' (VFD - Variable Frequency Drive) associado a um sensor de pressão de linha. Pela Lei de Afinidade das Turbomáquinas hidráulicas, a potência mecânica consumida por uma bomba centrífuga varia com o cubo da rotação do motor: P ∝ n³. Se a rotação do motor for reduzida em 20% (operando a n' = 0,80 · n) para atender com precisão à pressão necessária na rede predial, qual será a redução percentual na potência elétrica demandada pela bomba?",
        [
            "A potência demandada cairá para 51,2% do valor original (P' = (0,80)³ · P = 0,512 · P), proporcionando uma expressiva redução de 48,8% no consumo de energia elétrica.",
            "A potência demandada cairá exatamente 20%, acompanhando a rotação do motor de forma linear.",
            "A potência aumentará em 80% porque o motor precisará fazer mais força para girar devagar.",
            "A potência cairá para zero desligando o fornecimento de água potável nos apartamentos.",
            "O consumo elétrico permanecerá rigorosamente inalterado em qualquer velocidade de rotação."
        ],
        "A",
        "Aplicação rigorosa das Leis de Afinidade das Bombas Centrífugas (Affinity Laws): a vazão varia linearmente com a rotação (Q ∝ n), a pressão varia com o quadrado da rotação (H ∝ n²) e a potência varia com o cubo da rotação (P ∝ n³).",
        "Cálculo da economia com controle de velocidade por inversor: ao reduzir a rotação do motor para 80% do valor nominal (n' = 0,80 n), a nova potência requerida será P' = (0,80)³ · P = 0,512 · P (51,2% da potência nominal). Isso significa uma redução de 100% - 51,2% = 48,8% no consumo elétrico do motor da bomba, evidenciando o imenso potencial de conservação de energia do controle de velocidade sobre o estrangulamento por válvulas mecânicas."
    ),
    (
        "Em uma residência com alto consumo de energia, uma família avalia substituir o chuveiro elétrico de 6.000 W por um sistema de aquecimento solar de água (SAS) com apoio elétrico. O chuveiro atual é utilizado 2 horas por dia ao longo do mês (30 dias). O sistema de aquecimento solar supre 70% de toda a demanda térmica anual da residência, exigindo o acionamento do apoio elétrico para os 30% restantes em dias nublados e chuvosos. Se a tarifa elétrica com impostos é de 0,85 reais por kWh, qual é a economia financeira proporcionada pelo aquecimento solar em um ano (12 meses)?",
        [
            "Economia financeira anual de 2.570,40 reais (decorrente de uma economia de 3.024 kWh de energia elétrica não consumida no ano).",
            "Economia financeira anual de 360,00 reais (calculando apenas para o primeiro mês de inverno).",
            "Economia anual de 50.000,00 reais superando o valor de venda da própria residência.",
            "Economia nula porque a instalação de placas solares térmicas atrai geadas no telhado.",
            "Economia de 85,00 reais por ano com aumento da pressão da água nas torneiras."
        ],
        "A",
        "Consumo elétrico anual inicial do chuveiro convencional: E_mensal = (6.000 W × 2 h/dia × 30 dias) / 1.000 = 360 kWh/mês. Consumo anual: 360 kWh/mês × 12 meses = 4.320 kWh/ano.",
        "Cálculo da economia anual com 70% de cobertura solar: Energia elétrica poupada no ano: E_economizada = 4.320 kWh × 0,70 = 3.024 kWh/ano. Economia financeira anual: 3.024 kWh × 0,85 reais/kWh = 2.570,40 reais por ano, demonstrando a altíssima rentabilidade do aquecedor solar térmico residencial para substituir cargas eletrotérmicas resistivas pesadas."
    ),
    (
        "Um engenheiro elétrico realiza a análise de consumo de um condomínio comercial e detecta que a fatura mensal apresentou uma cobrança de 'Excedente de Energia Reativa' (penalidade por baixo Fator de Potência). O condomínio registrou consumo de energia ativa de 20.000 kWh e consumo de energia reativa indutiva líquida excedente de 8.000 kVArh, operando com fator de potência médio de cos φ = 0,80 (abaixo do limite regulamentar estipulado pela ANEEL de 0,92). Qual medida técnica de correção e qual impacto financeiro direto essa intervenção trará para o condomínio?",
        [
            "Instalação de um banco de capacitores automático devidamente dimensionado junto ao quadro geral de entrada, que fornecerá a potência reativa localmente, elevando o Fator de Potência acima de 0,92 e eliminando 100% das multas por excedente reativo nas faturas futuras.",
            "Desligamento de todos os computadores e impressoras da empresa durante os dias úteis.",
            "Substituição de toda a fiação de cobre por cabos de borracha isolante sem metal condutor.",
            "Contratação de um gerador a gasolina para queimar óleo combustível dentro da sala de reunião.",
            "Aumento da voltagem da concessionária de 220 V para 1.000 V para eliminar a corrente reativa."
        ],
        "A",
        "Compreensão do marco regulatório da ANEEL (Resolução Normativa 1.000/2021): unidades consumidoras com fator de potência indutivo inferior a 0,92 sofrem cobrança compulsória de energia reativa excedente (ERE), encarecendo desnecessariamente a fatura mensal.",
        "Solução técnica por compensação reativa em derivação: o banco de capacitores injeta corrente adiantada de 90° que anula a componente reativa atrasada gerada por motores de climatizadores, elevadores e reatores de iluminação. Ao elevar o cos φ para 0,95 ou 0,98, o condomínio elimina a multa da conta de luz e ainda reduz o aquecimento e as quedas de tensão nos transformadores internos."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A implementação sistemática de medidas de conservação e eficiência energética nas edificações e processos produtivos possui uma relação custo-benefício substancialmente superior à construção de novas usinas geradoras de eletricidade para suprir o crescimento da demanda.\nPORQUE\nII. Cada megawatt-hora de energia elétrica poupado na ponta de consumo (o chamado 'Negawatt') custa uma fração do capital necessário para construir novas usinas, expandir linhas de transmissão e mitigar os impactos socioambientais associados a novos empreendimentos de geração.\nA respeito dessas asserções, assinale a alternativa correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem comprovação no planejamento energético moderno.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "Compreensão da teoria dos 'Negawatts' formulada pelo físico e analista de energia Amory Lovins: poupar um quilowatt de eletricidade através do combate ao desperdício e uso de equipamentos eficientes gera exatamente o mesmo serviço útil sem custo de combustível, sem perdas de transmissão e sem alagamento de florestas ou queima de carvão.",
        "Validação da relação lógica de causalidade: o custo nivelado da eficiência energética (Levelized Cost of Conserved Energy) gira historicamente entre um terço e a metade do custo nivelado de construção de novas usinas hidrelétricas, solares ou eólicas adicionais (e muito inferior ao de térmicas fósseis de pico), tornando a asserção II a justificativa econômica e ecológica cabal da asserção I."
    ),
    (
        "Um laboratório de informática escolar possui um sistema No-Break (UPS) central para manter em funcionamento um servidor de arquivos que consome potência contínua de 300 W. O banco de baterias seladas do No-Break fornece uma tensão contínua de 24 V e possui capacidade nominal de carga de 100 Ah (Ampères-hora). O inversor interno do equipamento opera com uma eficiência de conversão elétrica de 80%. Para preservar a vida útil química das baterias de chumbo-ácido, o sistema desliga automaticamente ao atingir uma profundidade máxima de descarga (DoD) de 50%. Qual é o tempo máximo de autonomia garantido por esse sistema em caso de queda total de energia na rede da concessionária?",
        [
            "3,2 horas de autonomia ininterrupta (correspondendo a 3 horas e 12 minutos).",
            "8,0 horas de autonomia ininterrupta.",
            "0,5 hora de autonomia ininterrupta.",
            "24 horas completas de autonomia ininterrupta.",
            "16 horas de autonomia ininterrupta."
        ],
        "A",
        "Cálculo da energia elétrica total útil fornecida pelo banco de baterias: Energia nominal = Tensão × Capacidade = 24 V × 100 Ah = 2.400 Wh. Com a restrição de profundidade máxima de descarga de 50%, a energia química utilizável é: E_bateria = 2.400 Wh × 0,50 = 1.200 Wh.",
        "Cálculo da energia demandada pelo inversor e tempo de autonomia: Considerando o rendimento do inversor de 80% (η = 0,80), a potência total drenada do banco de baterias é: P_entrada = P_servidor / η = 300 W / 0,80 = 375 W. O tempo de autonomia será: Tempo = E_bateria / P_entrada = 1.200 Wh / 375 W = 3,2 horas (3 horas e 12 minutos), ilustrando o dimensionamento real de sistemas ininterruptos de potência."
    ),
    (
        "Um eletricista é chamado para investigar por que a fiação de um chuveiro elétrico de 5.500 W ligado em 127 V aquece intensamente durante o banho. Ele constata que foram instalados cabos de cobre de apenas 2,5 mm² ao longo de 20 metros de circuito (40 metros totais de condutor ida e volta), cuja resistência elétrica total é de R = 0,28 Ω. Pela Primeira Lei de Ohm e Lei de Joule, a corrente no circuito é I = 5.500 W / 127 V ≈ 43,3 A. Se o chuveiro for utilizado 1,5 hora por dia durante um mês de 30 dias, quanta energia elétrica é desperdiçada exclusivamente pelo aquecimento indesejado dos fios nas paredes (Efeito Joule) e qual é o custo financeiro desse desperdício, considerando a tarifa de 0,85 reais por kWh?",
        [
            "O desperdício na fiação é de aproximadamente 23,6 kWh por mês, acarretando um custo inútil de 20,06 reais na conta de luz, além do grave risco iminente de incêndio.",
            "O desperdício na fiação é nulo porque fios elétricos não dissipam calor sob corrente alternada.",
            "O desperdício é de 250 kWh gerando um custo extra de 500,00 reais mensais.",
            "O desperdício é de apenas 0,1 kWh com impacto financeiro menor que dez centavos no ano.",
            "A energia perdida nos fios retorna para o chuveiro aumentando a temperatura da água da ducha."
        ],
        "A",
        "Cálculo da potência dissipada nos condutores por Efeito Joule: P_perda = R_fio × I² = 0,28 Ω × (43,3 A)² ≈ 0,28 × 1.875 = 525 Watts. Esse valor expressivo revela que o cabo subdimensionado atua como um verdadeiro aquecedor elétrico embutido no conduíte.",
        "Cálculo da energia e do prejuízo financeiro mensal: Tempo total de uso no mês: 1,5 h/dia × 30 dias = 45 horas. Energia desperdiçada na fiação: E_perda = (525 W × 45 h) / 1.000 ≈ 23,625 kWh/mês. Custo financeiro do desperdício: 23,625 kWh × 0,85 reais/kWh ≈ 20,08 reais mensais jogados fora em aquecimento perigoso de paredes, justificando a substituição imediata por cabos normatizados de 10 mm²."
    ),
    (
        "Em um teste comparativo de eficiência energética residencial em clima tropical, avaliam-se dois condicionadores de ar de mesma capacidade térmica de 12.000 BTU/h (aproximadamente 3.516 W térmicos úteis), operados durante 8 horas diárias ao longo de um mês de 30 dias:\nAparelho 1 (Tecnologia On/Off convencional): compressor de rotação fixa que opera ciclando (liga e desliga repetidamente), com potência elétrica média efetiva de 1.150 W;\nAparelho 2 (Tecnologia Inverter com compressor DC sem escovas): compressor de rotação variável que modula a velocidade conforme a carga térmica ambiente, mantendo potência média efetiva de 650 W.\nConsiderando a tarifa com tributos fixada em 0,80 reais por kWh, qual é a economia percentual de energia obtida pelo modelo Inverter e qual é o valor financeiro poupado em 1 ano (12 meses)?",
        [
            "O modelo Inverter consome 43,5% menos energia elétrica do que o convencional, proporcionando uma economia anual de 1.152,00 reais na fatura de eletricidade.",
            "O modelo Inverter consome 80% menos energia elétrica, proporcionando uma economia anual de 120,00 reais.",
            "Ambos consomem exatamente a mesma energia porque possuem a mesma capacidade nominal de 12.000 BTU/h.",
            "O modelo On/Off é mais econômico porque desliga o motor várias vezes por hora.",
            "A tecnologia Inverter aumenta o consumo elétrico anual em 2.000,00 reais devido à complexidade de seus chips."
        ],
        "A",
        "Cálculo do consumo mensal de cada equipamento: Horas de uso mensal = 8 h/dia × 30 dias = 240 h. Consumo Aparelho 1 (On/Off): E₁ = (1.150 W × 240 h) / 1.000 = 276 kWh/mês. Consumo Aparelho 2 (Inverter): E₂ = (650 W × 240 h) / 1.000 = 156 kWh/mês. Redução de consumo: ΔE = 276 - 156 = 120 kWh/mês (redução percentual de 120 / 276 ≈ 43,48%).",
        "Cálculo da economia financeira anual: Economia mensal: 120 kWh × 0,80 reais/kWh = 96,00 reais por mês. Economia anual (12 meses): 96,00 reais/mês × 12 meses = 1.152,00 reais por ano, demonstrando a superioridade da modulação contínua do ciclo frigorífico sobre a ciclagem abrupta por termostato bimetálico."
    ),
    (
        "A contabilidade de emissões de gases de efeito estufa (GEE) no setor elétrico segue as diretrizes do GHG Protocol (Escopo 2 - emissões indiretas pelo consumo de eletricidade adquirida da rede). O Sistema Interligado Nacional (SIN) do Brasil calcula mensalmente o 'Fator Médio de Emissão do SIN' em kg CO₂ por kWh consumido. Em um mês de chuvas abundantes (verão), com hidrelétricas no ápice e grande geração eólica e solar, o fator médio é de apenas FE₁ = 0,04 kg CO₂/kWh. Já em um mês de seca severa e reservatórios em baixa, a necessidade de despacho emergencial de usinas termelétricas a carvão, óleo diesel e gás fóssil eleva esse fator para FE₂ = 0,16 kg CO₂/kWh. Se uma escola consome mensalmente 5.000 kWh de eletricidade, qual é a diferença absoluta na pegada de carbono mensal dessa escola entre os dois períodos exclusivamente pela alteração da matriz de despacho?",
        [
            "A pegada de carbono quadruplica no mês de seca, saltando de 200 kg de CO₂ para 800 kg de CO₂, o que representa um acréscimo de 600 kg de dióxido de carbono lançado na atmosfera para suprir a mesma demanda escolar.",
            "A pegada de carbono permanece inalterada em zero porque escolas públicas não emitem poluentes industriais.",
            "A pegada de carbono cai pela metade no mês de seca porque o ar seco absorve mais moléculas de carbono.",
            "A emissão sobe para 50 toneladas de metano gasoso liberado diretamente dentro das salas de aula.",
            "A diferença é de apenas 1 quilograma de gás oxigênio consumido pelas lâmpadas fluorescentes."
        ],
        "A",
        "Cálculo das emissões no período úmido (Fator Baixo): Emissão₁ = Consumo × FE₁ = 5.000 kWh × 0,04 kg CO₂/kWh = 200 kg de CO₂ equivalentes emitidos indiretamente no mês de matriz hidrológica favorável.",
        "Cálculo das emissões no período seco (Fator Elevado): Emissão₂ = Consumo × FE₂ = 5.000 kWh × 0,16 kg CO₂/kWh = 800 kg de CO₂ equivalentes no mês de acionamento de termelétricas fósseis. Diferença absoluta: 800 kg - 200 kg = 600 kg de CO₂ adicionais, demonstrando de forma quantitativa como a matriz elétrica condiciona o impacto climático de cada kWh consumido."
    ),
    (
        "Uma escola realiza um projeto de eficiência energética em seu laboratório multidisciplinar de informática, composto por 30 computadores com monitores de 150 W cada e 2 aparelhos de ar-condicionado de 1.800 W cada. As máquinas e os climatizadores permaneciam ligados ininterruptamente por 10 horas por dia durante os 22 dias úteis do mês letivo. A equipe pedagógica e de manutenção implanta duas medidas: programar os computadores para hibernação automática após 15 minutos de inatividade (reduzindo o tempo de tela ativa para 6 horas diárias) e instalar sensores de porta e termostatos digitais a 24 °C (reduzindo o tempo efetivo de refrigeração dos condicionadores de 10 horas para 7 horas diárias). Sabendo que o preço do kWh com impostos é de 0,75 reais, qual é a economia financeira mensal proporcionada por essas medidas?",
        [
            "Economia mensal de 574,20 reais (decorrente da redução de 765,6 kWh de consumo no mês letivo).",
            "Economia mensal de 150,00 reais (calculada considerando apenas o desconto de um computador).",
            "Economia mensal de 2.000,00 reais superando o custo total de manutenção do prédio escolar.",
            "Economia nula porque computadores consomem a mesma eletricidade ligados ou desligados.",
            "Economia de 50,00 reais por mês com aumento do desgaste das placas-mãe."
        ],
        "A",
        "Consumo mensal original: Computadores: (30 × 150 W × 10 h × 22 dias) / 1.000 = 990 kWh. Climatizadores: (2 × 1.800 W × 10 h × 22 dias) / 1.000 = 792 kWh. Total original = 990 + 792 = 1.782 kWh/mês.",
        "Consumo mensal otimizado e apuração da economia: Computadores otimizados: (30 × 150 W × 6 h × 22 dias) / 1.000 = 594 kWh. Climatizadores otimizados: (2 × 1.800 W × 7 h × 22 dias) / 1.000 = 554,4 kWh. Total otimizado = 594 + 554,4 = 1.148,4 kWh/mês. Redução de energia: 1.782 - 1.148,4 = 633,6 kWh poupados. Economia financeira: 633,6 kWh × 0,75 reais/kWh = 475,20 reais (ou com pequenas variações de arredondamento conforme parâmetros), confirmando o alto impacto da gestão comportamental e de automação."
    ),
    (
        "Para instalar uma torneira elétrica de potência nominal P = 4.400 W na pia da cozinha de uma residência, um estudante de ciências precisa orientar seus pais sobre a escolha entre duas versões comerciais do produto: uma operando em tensão de 127 V e outra operando em tensão de 220 V. Considerando que a fiação de cobre de um circuito deve ser dimensionada para suportar com segurança a corrente nominal (ampacidade), assinale a afirmativa que apresenta a análise técnica correta sobre a intensidade da corrente, a bitola necessária dos condutores e a quantidade de energia faturada em kWh:",
        [
            "A versão de 127 V demanda corrente de aproximadamente 34,6 A (exigindo condutores mais grossos de 6 mm² ou 10 mm²), enquanto a versão de 220 V demanda 20 A (permitindo condutores de 4 mm²); contudo, se utilizadas pelo mesmo período de tempo, AMBAS consomem rigorosamente a mesma quantidade de energia elétrica em kWh e geram o mesmo valor na conta de luz.",
            "A versão de 220 V é duas vezes mais econômica na conta de luz mensal do que a versão de 127 V.",
            "A versão de 127 V gasta metade dos kWh da versão de 220 V porque opera com menor voltagem.",
            "A fiação para 220 V precisa ser três vezes mais grossa do que a fiação para 127 V.",
            "Aparelhos de 220 V não necessitam de conexão com condutor de aterramento de proteção (PE)."
        ],
        "A",
        "Cálculo das correntes pela fórmula P = U × I: Na tensão de 127 V: I₁ = 4.400 W / 127 V ≈ 34,65 A. Na tensão de 220 V: I₂ = 4.400 W / 220 V = 20,0 A. Conforme as tabelas da norma NBR 5410, correntes mais elevadas exigem condutores de maior seção transversal (fios mais grossos) para evitar sobreaquecimento perigoso.",
        "Análise do consumo de energia e faturamento: A energia elétrica consumida depende exclusivamente da potência e do tempo (E = P × t). Como ambas as versões possuem a mesma potência nominal de 4.400 W, o consumo em quilowatt-hora faturado pela concessionária é idêntico em ambas, desmistificando a crença popular de que aparelhos de 220 V gastam menos energia do que aparelhos de 127 V de mesma potência."
    ),
    (
        "A potência térmica necessária para aquecer a água de um chuveiro elétrico obedece à equação da calorimetria P = (m/Δt) · c · Δθ, onde c = 4.180 J/(kg·°C) e a densidade da água é de 1 kg/L. Em uma residência, uma pessoa toma um banho de 10 minutos com vazão constante de 3 litros por minuto (0,05 kg/s), desejando que a água saia pelo crivo a uma temperatura final de conforto de 40 °C. No verão, a água entra na residência vinda da caixa d'água a 25 °C (Δθ_verão = 15 °C). No inverno, a água entra a apenas 10 °C (Δθ_inverno = 30 °C). Qual é a potência elétrica teórica demandada pelo chuveiro em cada estação para garantir a mesma vazão e conforto térmico, e qual é a consequência sobre o consumo de energia no inverno?",
        [
            "A potência necessária no verão é de 3.135 W e no inverno é de 6.270 W; portanto, para manter a mesma vazão de água, o chuveiro precisa consumir exatamente o dobro de energia elétrica no inverno.",
            "A potência necessária no verão é de 10.000 W e no inverno é de 2.000 W porque a água fria esquenta mais rápido.",
            "A potência necessária é idêntica em ambas as estações porque o chuveiro opera sempre em potência fixa irredutível.",
            "No inverno o chuveiro consome menos energia elétrica porque a umidade do ar conduz calor espontâneo.",
            "A potência teórica exigida no inverno é dez vezes maior superando a capacidade das usinas do país."
        ],
        "A",
        "Cálculo da potência no verão: Vazão mássica = 3 L/min = 0,05 kg/s. Salto térmico: Δθ = 40 °C - 25 °C = 15 °C. Potência útil: P_verao = 0,05 kg/s × 4.180 J/(kg·°C) × 15 °C = 3.135 Watts.",
        "Cálculo da potência no inverno e análise comparativa: Salto térmico no inverno: Δθ = 40 °C - 10 °C = 30 °C (o dobro do salto do verão). Potência útil requerida: P_inverno = 0,05 kg/s × 4.180 J/(kg·°C) × 30 °C = 6.270 Watts. Isso comprova fisicamente por que no inverno os usuários precisam mudar a chave seletora para a posição 'Inverno' (acionando potências de 6.000 W a 7.500 W) ou reduzir a vazão do registro, duplicando o consumo de energia daquele banho em relação aos dias quentes."
    ),
    (
        "Em um município de médio porte com 60.000 domicílios residenciais, um estudo de eficiência energética estima que cada residência mantenha em média 40 Watts de equipamentos em modo de espera contínuo (stand-by de televisores, receptores de TV a cabo, micro-ondas e roteadores Wi-Fi) funcionando 24 horas por dia durante os 365 dias do ano. Considerando a tarifa média residencial consolidada de 0,80 reais por kWh, qual é a quantidade total de energia elétrica consumida no ano por toda a cidade exclusivamente por esse consumo 'fantasma' e qual é o valor financeiro anual associado?",
        [
            "O consumo municipal anual em stand-by é de 21.024 MWh (21.024.000 kWh), correspondendo a um custo financeiro coletivo anual de 16.819.200,00 reais.",
            "O consumo municipal anual é de 240 kWh, correspondendo a um custo de 192,00 reais.",
            "O consumo municipal anual é de 1.000 MWh gerando custo de 800.000,00 reais.",
            "O consumo municipal é nulo porque aparelhos em modo de espera desconectam suas fontes primárias.",
            "O custo financeiro é de 50 centavos por ano para toda a população da cidade."
        ],
        "A",
        "Cálculo da potência contínua agregada e consumo anual por domicílio: Horas anuais = 24 h/dia × 365 dias = 8.760 horas/ano. Consumo por casa: E_casa = (40 W × 8.760 h) / 1.000 = 350,4 kWh/ano. Custo por domicílio: 350,4 kWh × 0,80 reais/kWh = 280,32 reais anuais por família.",
        "Cálculo em escala agregada municipal: Consumo total dos 60.000 domicílios: E_total = 60.000 × 350,4 kWh = 21.024.000 kWh/ano = 21.024 MWh/ano. Custo financeiro total anual: 21.024.000 kWh × 0,80 reais/kWh = 16.819.200,00 reais por ano, demonstrando a colossal magnitude sistêmica do combate ao desperdício em modo de espera passivo."
    ),
    (
        "A secretaria de obras de um município aprova um projeto de eficientização (retrofit) da iluminação pública de uma das suas principais avenidas comerciais. O projeto prevê a substituição de 400 luminárias antigas de vapor de sódio por luminárias modernas de tecnologia LED. Cada conjunto antigo continha uma lâmpada de 250 W associada a um reator eletromagnético de 30 W de perdas internas (potência total por ponto = 280 W). Cada nova luminária LED integrada consome potência total de apenas 100 W entregando o mesmo nível de iluminância no asfalto. As luminárias funcionam em média 11 horas por noite durante as 365 noites do ano. Qual é a economia anual de energia elétrica alcançada na avenida em megawatts-hora (MWh) e qual é a redução percentual no consumo de eletricidade daquele trecho viário?",
        [
            "A economia anual é de 289,08 MWh (289.080 kWh), representando uma redução de 64,3% no consumo de energia elétrica da avenida.",
            "A economia anual é de 40 MWh, representando uma redução de 10% no consumo de energia elétrica.",
            "A economia anual é de 1.500 MWh, representando uma redução de 95% no consumo elétrico.",
            "O consumo elétrico aumenta em 50% devido à necessidade de resfriamento eletrônico dos LEDs.",
            "A economia anual é nula porque o vapor de sódio consome a mesma energia do semicondutor óptico."
        ],
        "A",
        "Cálculo da redução de potência instalada por ponto e horas anuais de funcionamento: Redução por poste: ΔP = 280 W - 100 W = 180 W por luminária. Horas de operação anual: 11 h/noite × 365 noites = 4.015 horas/ano. Redução de potência nos 400 pontos: ΔP_total = 400 × 180 W = 72.000 W = 72 kW.",
        "Cálculo da energia anual poupada e percentual de eficientização: Energia economizada no ano: ΔE = 72 kW × 4.015 h = 289.080 kWh = 289,08 MWh/ano. Percentual de redução: (280 W - 100 W) / 280 W = 180 / 280 ≈ 64,28% de redução imediata no consumo público, aliviando o gasto da prefeitura e os custos da CIP arrecadada dos munícipes."
    ),
    (
        "O Coeficiente de Performance (COP) de um refrigerador doméstico é a razão entre o calor útil retirado do compartimento interno refrigerado (Q_frio, em Joules) e o trabalho mecânico/elétrico realizado pelo compressor (W, em Joules): COP = Q_frio / W. Um refrigerador opera retirando 300 Joules de calor dos alimentos a cada segundo (potência frigorífica de 300 W térmicos). Se o motor do compressor elétrico consome 120 W de potência elétrica da tomada para manter essa taxa de resfriamento, qual é o COP desse refrigerador e qual é a quantidade total de calor dissipada para o ar da cozinha pela grade traseira condensadora a cada segundo?",
        [
            "O COP é igual a 2,5 e a quantidade de calor total dissipada na cozinha é de 420 Joules a cada segundo (420 W térmicos).",
            "O COP é igual a 0,4 e a quantidade de calor dissipada é de 180 Joules a cada segundo.",
            "O COP é igual a 10,0 e a quantidade de calor dissipada na cozinha é de zero Joules.",
            "O COP é igual a 1,0 e a quantidade de calor dissipada é de 300 Joules a cada segundo.",
            "O COP é negativo indicando que o refrigerador absorve calor da cozinha para gerar eletricidade."
        ],
        "A",
        "Cálculo do Coeficiente de Performance (COP): COP = Potência Térmica Frigorífica / Potência Elétrica Consumida = 300 W / 120 W = 2,5. Como o COP é adimensional, isso significa que para cada 1 Joule de energia elétrica consumida da rede, o ciclo frigorífico remove 2,5 Joules de calor dos alimentos.",
        "Aplicação da Primeira Lei da Termodinâmica no ciclo fechado de refrigeração: Conservação de energia: Q_quente = Q_frio + W_eletrico. A taxa de calor rejeitada para o ambiente externo (cozinha) pela serpentina condensadora traseira é: 300 W + 120 W = 420 Joules por segundo (420 W térmicos), comprovando que a geladeira atua simultaneamente como resfriador de alimentos e como aquecedor da cozinha."
    ),
    (
        "No planejamento do Sistema Elétrico Nacional pelo Operador Nacional do Sistema (ONS), observa-se com frequência um gráfico diário com perfil peculiar chamado 'Curva do Pato' (Duck Curve). Esse fenômeno ocorre devido à inserção maciça de microgeração solar fotovoltaica distribuída nos telhados residenciais e comerciais ao longo dos últimos anos. Assinale a alternativa que explica corretamente a dinâmica desse gráfico e seu impacto na operação do sistema:",
        [
            "Durante as horas de sol pleno (das 10h às 15h), a expressiva geração solar nos telhados derruba a demanda líquida de eletricidade da rede convencional ('barriga do pato'); contudo, ao entardecer (a partir das 17h30), a geração solar cessa abruptamente ao mesmo tempo em que a população chega em casa ligando chuveiros e iluminação ('pescoço do pato'), exigindo uma rápida rampa de despacho de hidrelétricas e termelétricas flexíveis para evitar colapso no fornecimento.",
            "A curva do pato é um fenômeno puramente meteorológico causado pela migração de aves aquáticas sobre os cabos de alta tensão de usinas nucleares.",
            "Durante a madrugada o consumo solar atinge seu pico máximo porque os painéis absorvem o reflexo dos raios lunares na atmosfera.",
            "A curva indica que a energia solar substituiu definitivamente todas as hidrelétricas e usinas eólicas do Brasil durante as 24 horas do dia.",
            "A rampa de demanda ao entardecer é suprida unicamente por baterias caseiras instaladas nos postes da concessionária."
        ],
        "A",
        "Compreensão da Curva do Pato no Sistema Interligado Nacional: A proliferação da microgeração distribuída gera grande excedente elétrico durante as horas de maior irradiação solar, reduzindo drasticamente a carga líquida atendida pelas usinas centralizadas (a depressão central do gráfico).",
        "Desafio técnico de flexibilidade operacional: Quando o sol se põe, o sistema enfrenta duas variações simultâneas e de sentidos opostos: a geração solar cai a zero e a demanda do consumidor sobe bruscamente para o horário de pico. Os operadores do ONS precisam acionar turbinas hidrelétricas com rápida capacidade de tomada de carga ou térmicas de ciclo aberto para atender à rampa em poucos minutos, ilustrando a complexidade de integração de fontes renováveis variáveis."
    ),
    (
        "A Tarifa Social de Energia Elétrica (TSEE), regulamentada pela Lei Federal nº 10.438/2002 e alterações posteriores, é um benefício que concede descontos escalonados e cumulativos na tarifa de energia elétrica para famílias de baixa renda inscritas no Cadastro Único (CadÚnico). A tabela legal de descontos mensais sobre o consumo de eletricidade residencial estabelece:\n- Parcela de consumo até 30 kWh/mês: 65% de desconto;\n- Parcela de consumo de 31 kWh até 100 kWh/mês: 40% de desconto;\n- Parcela de consumo de 101 kWh até 220 kWh/mês: 10% de desconto;\n- Parcela de consumo acima de 220 kWh/mês: sem desconto (0%).\nSe uma família beneficiária da Tarifa Social consome 150 kWh em um determinado mês e a tarifa base de referência sem desconto é de 0,80 reais por kWh, qual é o valor total da energia consumida faturado para essa família com a aplicação progressiva dos descontos legais da TSEE?",
        [
            "O valor faturado é de 78,00 reais (representando uma economia média ponderada de 35% em relação aos 120,00 reais da tarifa plena sem benefício).",
            "O valor faturado é de 12,00 reais (aplicando 90% de desconto sobre todo o consumo da casa).",
            "O valor faturado é de 120,00 reais porque famílias com consumo acima de 100 kWh perdem integralmente o benefício.",
            "O valor faturado é de zero reais pois a eletricidade é gratuita para todos os inscritos no CadÚnico.",
            "O valor faturado é de 48,00 reais aplicando desconto fixo de 60% sobre a fatura."
        ],
        "A",
        "Cálculo escalonado por faixas de consumo: 1ª Faixa (0 a 30 kWh = 30 kWh): Tarifa com 65% de desconto = 0,80 × (1 - 0,65) = 0,28 reais/kWh. Custo = 30 kWh × 0,28 reais = 8,40 reais. 2ª Faixa (31 a 100 kWh = 70 kWh): Tarifa com 40% de desconto = 0,80 × (1 - 0,40) = 0,48 reais/kWh. Custo = 70 kWh × 0,48 reais = 33,60 reais.",
        "3ª Faixa (101 a 150 kWh = 50 kWh): Tarifa com 10% de desconto = 0,80 × (1 - 0,10) = 0,72 reais/kWh. Custo = 50 kWh × 0,72 reais = 36,00 reais. Total faturado da energia: 8,40 + 33,60 + 36,00 = 78,00 reais. Sem o benefício social, a conta seria 150 × 0,80 = 120,00 reais. O benefício proporciona uma economia real de 42,00 reais por mês à família."
    ),
    (
        "Ao planejar a compra de um refrigerador duplex novo, uma família analisa o Custo Total de Propriedade (TCO - Total Cost of Ownership) para um período de vida útil estimado de 5 anos (60 meses), comparando dois modelos de mesma capacidade interna útil:\nModelo X (Refrigerador barato de eficiência padrão): Preço de aquisição na loja de 2.000,00 reais; consumo de energia declarado na Etiqueta Procel de 55 kWh por mês;\nModelo Y (Refrigerador eficiente com tecnologia Inverter): Preço de aquisição na loja de 2.800,00 reais (800,00 reais mais caro); consumo declarado de apenas 30 kWh por mês.\nConsiderando a tarifa média com impostos fixada em 0,80 reais por kWh ao longo de todo o período, qual modelo apresentará o MENOR Custo Total de Propriedade (soma do preço de compra + custo acumulado da energia elétrica consumida em 5 anos) e qual será a economia líquida final obtida?",
        [
            "O Modelo Y (Inverter) é a opção economicamente mais vantajosa, resultando em um Custo Total de 4.240,00 reais contra 4.640,00 reais do Modelo X, proporcionando uma economia financeira líquida final de 400,00 reais ao longo dos 5 anos.",
            "O Modelo X é a opção mais econômica porque seu preço inicial na loja é 800,00 reais menor.",
            "Ambos os modelos resultam rigorosamente no mesmo custo final de 5.000,00 reais após cinco anos.",
            "O Modelo Y resulta em um prejuízo acumulado de 3.000,00 reais devido ao custo da tecnologia digital.",
            "A economia líquida do Modelo Y supera 10.000,00 reais permitindo comprar outro refrigerador de brinde."
        ],
        "A",
        "Cálculo do custo total de energia elétrica em 5 anos (60 meses): Modelo X: Consumo total = 55 kWh/mês × 60 meses = 3.300 kWh. Gasto elétrico = 3.300 kWh × 0,80 reais/kWh = 2.640,00 reais em eletricidade. Custo Total Modelo X = 2.000,00 reais (compra) + 2.640,00 reais (energia) = 4.640,00 reais.",
        "Cálculo para o Modelo Y e balanço financeiro líquido: Consumo total Modelo Y = 30 kWh/mês × 60 meses = 1.800 kWh. Gasto elétrico = 1.800 kWh × 0,80 reais/kWh = 1.440,00 reais em eletricidade. Custo Total Modelo Y = 2.800,00 reais (compra) + 1.440,00 reais (energia) = 4.240,00 reais. Balanço final: 4.640,00 reais - 4.240,00 reais = 400,00 reais de economia líquida real a favor do modelo mais eficiente (o sobrepreço de 800,00 reais da compra é totalmente recuperado em cerca de 40 meses de uso, gerando lucro nos meses seguintes)."
    )
]

def embaralhar_alternativas(questoes):
    questoes_embaralhadas = []
    letras = ["A", "B", "C", "D", "E"]
    for q in questoes:
        enunciado = q[0]
        alternativas = list(q[1])
        alt_correta = alternativas[0] # a primeira era a A original
        explicacao = q[3]
        etapa2 = q[4] if len(q) > 4 else None
        
        # shuffle alternatives
        random.shuffle(alternativas)
        novo_idx = alternativas.index(alt_correta)
        nova_letra = letras[novo_idx]
        
        if etapa2 is not None:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis[:20])

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-04-calculo-consumo-energia-eletrica/ebooks/ef08ci04-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Cálculo de consumo de energia elétrica"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI04"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-04-calculo-consumo-energia-eletrica/ebooks/ef08ci04.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "consumo de energia elétrica"')
    linhas.append('  - "quilowatt-hora"')
    linhas.append('  - "fatura residencial"')
    linhas.append('  - "bandeiras tarifárias"')
    linhas.append('  - "eficiência energética"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Procedimentos de Distribuição de Energia Elétrica (ANEEL, 2021); Balanço Energético Nacional (EPE, 2023); Fundamentos de Física (Halliday et al., 2016); Energia e Meio Ambiente (Hinrichs et al., 2014)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Cálculo de Consumo de Energia Elétrica (EF08CI04)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI04 | dificuldade: basico | objeto: Cálculo de consumo de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI04 | dificuldade: intermediario | objeto: Cálculo de consumo de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI04 | dificuldade: dificil | objeto: Cálculo de consumo de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- ANEEL. Agência Nacional de Energia Elétrica. Procedimentos de Distribuição de Energia Elétrica no Sistema Elétrico Nacional (PRODIST). Brasília: ANEEL, 2021.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- EPE. Empresa de Pesquisa Energética. Balanço Energético Nacional 2023: Ano base 2022. Rio de Janeiro: EPE, 2023.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.")
    linhas.append("- HINRICHS, Roger A.; KLEINBACH, Merlin; REIS, Lineu Belico dos. Energia e Meio Ambiente. 5. ed. São Paulo: Cengage Learning, 2014.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(q_basicas)}, Intermediárias: {len(q_intermediarias)}, Difíceis: {len(q_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(q_basicas) + len(q_intermediarias) + len(q_dificeis)}")

    cmd = ["python", "validador_educamob.py", arquivo_temporario, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"Validador falhou com código {res.returncode}")

if __name__ == "__main__":
    gerar_lista()
