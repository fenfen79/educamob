# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 05
Habilidade: EF08CI05
Objeto: Uso consciente de energia elétrica
Destino: content/fundamental-2/8-ano/ciencias/cap-05-eficiencia-energetica-sustentabilidade/ebooks/ef08ci05-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Como a ciência e a engenharia definem o conceito de 'eficiência energética' no funcionamento de aparelhos e sistemas?",
        [
            "Realizar o mesmo trabalho útil ou entregar o mesmo nível de conforto e serviço consumindo a menor quantidade possível de energia.",
            "Desligar todos os aparelhos elétricos da casa e permanecer no escuro durante todo o dia.",
            "Substituir o uso de eletricidade pela queima exclusiva de madeira e carvão vegetal em fogões caseiros.",
            "Aumentar a voltagem da rede elétrica residencial para forçar os motores a girar mais devagar.",
            "Armazenar eletricidade líquida em baldes plásticos para utilizar durante o inverno."
        ],
        "A",
        "Eficiência energética consiste em otimizar a transformação da energia, entregando o mesmo serviço útil (luz, refrigeração, força motriz) com menor consumo e mínimas perdas térmicas ou mecânicas."
    ),
    (
        "Qual é a diferença fundamental entre 'eficiência energética' e 'racionamento de energia'?",
        [
            "Eficiência energética baseia-se em tecnologia e inteligência para manter o conforto com menor consumo, enquanto o racionamento impõe a privação compulsória e o corte do serviço por escassez.",
            "Eficiência energética é uma penalidade aplicada pelo governo e racionamento é um prêmio concedido aos melhores consumidores.",
            "Ambos os termos são sinônimos perfeitos e significam exatamente a mesma medida administrativa de corte de luz.",
            "O racionamento estimula o aumento do consumo e a eficiência energética proíbe a fabricação de aparelhos eletrônicos.",
            "A eficiência energética aplica-se apenas a indústrias pesadas e o racionamento aplica-se exclusivamente a hospitais."
        ],
        "A",
        "Racionar significa privar-se do uso por falta de oferta; eficientizar significa usufruir plenamente do benefício por meio de aparelhos mais eficientes e eliminação de desperdícios."
    ),
    (
        "Qual órgão público federal brasileiro é responsável por coordenar o Programa Brasileiro de Etiquetagem (PBE) nos produtos comercializados no país?",
        [
            "O Instituto Nacional de Metrologia, Qualidade e Tecnologia (Inmetro).",
            "O Departamento Nacional de Trânsito Rodoviário (Denatran).",
            "A Fundação Nacional dos Povos Indígenas (Funai).",
            "O Banco Central do Brasil (Bacen).",
            "O Instituto Brasileiro de Geografia e Estatística (IBGE)."
        ],
        "A",
        "O Inmetro é a autarquia federal encarregada da metrologia legal, avaliação da conformidade e coordenação do PBE, assegurando a confiabilidade técnica das informações prestadas aos consumidores."
    ),
    (
        "O que representa a sigla 'ENCE' afixada obrigatoriamente na carcaça de diversos eletrodomésticos no Brasil?",
        [
            "Etiqueta Nacional de Conservação de Energia.",
            "Empresa Nacional de Combustíveis Especiais.",
            "Escola Nacional de Ciências da Eletricidade.",
            "Exame Nacional de Condução Eletrônica.",
            "Entidade Nacional de Consertos Elétricos."
        ],
        "A",
        "A ENCE (Etiqueta Nacional de Conservação de Energia) é o selo oficial metrológico do Inmetro que informa visualmente a classificação de eficiência energética e o consumo médio mensal do aparelho."
    ),
    (
        "Na escala padrão de letras e cores da Etiqueta ENCE do Inmetro, o que indica a classificação de um equipamento com a letra 'A' e cor verde escura?",
        [
            "Que o aparelho possui o nível máximo de eficiência energética dentro de sua respectiva categoria técnica no mercado.",
            "Que o aparelho funciona exclusivamente conectado a painéis solares no telhado.",
            "Que o produto foi fabricado com plástico reciclado de garrafas de refrigerante.",
            "Que o equipamento é o mais ineficiente da loja e consome o dobro da média dos concorrentes.",
            "Que o aparelho não pode ser ligado em tomadas residenciais de 127 Volts."
        ],
        "A",
        "A letra A no topo da escala da ENCE certifica que o produto atingiu o maior rendimento e o menor consumo elétrico específico exigido nos ensaios laboratoriais para a sua categoria."
    ),
    (
        "Para destacar aparelhos de altíssima tecnologia e consumo ultrabaixo (como refrigeradores com compressor Inverter), quais subclasses superiores foram criadas recentemente na ENCE?",
        [
            "As subclasses A+, A++ e A+++.",
            "As subclasses A-1, A-2 e A-3.",
            "As subclasses Ouro, Prata e Bronze.",
            "As subclasses Alfa, Beta e Gama.",
            "As subclasses Super, Mega e Hiper."
        ],
        "A",
        "O Inmetro atualizou os critérios de etiquetagem para refrigeradores incorporando as categorias A+, A++ e A+++, que representam economias adicionais de até 30%, 40% e 50% em relação ao padrão A convencional."
    ),
    (
        "Qual instituição coordena o 'Selo Procel de Economia de Energia' no cenário energético brasileiro?",
        [
            "A Eletrobras, no âmbito do Programa Nacional de Conservação de Energia Elétrica (Procel).",
            "O Conselho Tutelar da Infância e da Juventude.",
            "A Agência Nacional de Transportes Terrestres (ANTT).",
            "O Ministério das Relações Exteriores (Itamaraty).",
            "O Instituto Nacional de Pesquisas Espaciais (INPE)."
        ],
        "A",
        "O Selo Procel foi instituído por decreto presidencial e é gerido pela Eletrobras/Procel para orientar o consumidor no mercado, premiando os produtos energeticamente mais eficientes de cada segmento."
    ),
    (
        "Qual afirmativa resume com rigor a relação técnica e regulatória entre a Etiqueta ENCE do Inmetro e o Selo Procel da Eletrobras?",
        [
            "A ENCE é obrigatória e classifica o desempenho amplo de A até E; já o Selo Procel é uma premiação de excelência voluntária concedida aos melhores produtos situados na classe A.",
            "A ENCE aplica-se apenas a automóveis e o Selo Procel é exclusivo para brinquedos infantis.",
            "O Selo Procel é concedido exclusivamente aos produtos classificados nas faixas D e E para incentivar sua venda.",
            "A ENCE e o Selo Procel são marcas comerciais de fabricantes de pilhas alcalinas.",
            "Apenas produtos importados recebem a ENCE, enquanto o Selo Procel é restrito a produtos artesanais."
        ],
        "A",
        "Todo produto com Selo Procel é obrigatoriamente classe A na etiqueta ENCE do Inmetro e cumpre índices ainda mais estritos de desempenho; nem todo produto classe A possui o Selo Procel."
    ),
    (
        "Qual grandeza física quantitativa informada no centro da Etiqueta ENCE permite comparar de forma prática o impacto financeiro futuro entre dois modelos de geladeira?",
        [
            "O consumo médio mensal de energia elétrica estimado, expresso em quilowatts-hora por mês (kWh/mês).",
            "O peso bruto da carcaça do aparelho em toneladas métricas.",
            "A quantidade de parafusos de aço inoxidável utilizados na montagem da porta.",
            "A frequência da estação de rádio FM sintonizada pela placa de circuito.",
            "O volume total de isopor da caixa de papelão de embalagem externa."
        ],
        "A",
        "O dado de kWh/mês medido em laboratório sob condições padronizadas revela exatamente o consumo elétrico que o usuário terá ao usar o aparelho, facilitando o cálculo da despesa na fatura."
    ),
    (
        "Ao comparar o rendimento na produção de 800 lúmens de luz visível, qual tecnologia de lâmpada consome a MENOR potência elétrica?",
        [
            "A lâmpada LED, demandando cerca de 8 W a 9 W de potência.",
            "A lâmpada incandescente tradicional de filamento de tungstênio, demandando 60 W.",
            "A lâmpada halógena automotiva sem refletor, demandando 100 W.",
            "A lâmpada a arco voltaico de carvão mineral, demandando 500 W.",
            "A lâmpada a querosene líquido com pavio de algodão trançado."
        ],
        "A",
        "A tecnologia LED (diodo emissor de luz) possui alto rendimento luminoso (superior a 90 lm/W), entregando 800 lúmens com apenas 8 W a 9 W, contra 60 W da incandescente que perde 90% em calor."
    ),
    (
        "O que caracteriza uma 'auditoria energética' quando realizada em uma escola, residência ou prédio comunitário?",
        [
            "Um diagnóstico sistemático que inventaria equipamentos, mede perfis de uso, quantifica consumos e propõe planos de intervenção técnica e comportamental para eliminar desperdícios.",
            "Uma inspeção policial para apreender televisores e computadores sem nota fiscal.",
            "A demolição obrigatória de paredes antigas para passagem de tubulações de gás metano.",
            "O corte compulsório da ligação de eletricidade da escola durante todo o semestre letivo.",
            "A pesagem dos cadernos dos estudantes para calcular o gasto calórico corporal."
        ],
        "A",
        "A auditoria energética mapeia qualitativa e quantitativamente o fluxo de eletricidade em uma edificação, identificando pontos de ineficiência e projetando melhorias comportamentais e tecnológicas."
    ),
    (
        "Qual é a primeira etapa metodológica fundamental na realização de uma auditoria energética estruturada?",
        [
            "O levantamento e inventário completo do parque de cargas (equipamentos, potência em Watts, tempo de uso e estado de conservação).",
            "A compra imediata de geradores a diesel para substituir a rede da distribuidora.",
            "A pintura de todas as janelas com tinta preta para bloquear a entrada de luz solar.",
            "A demissão de toda a equipe de limpeza do prédio escolar.",
            "O desligamento definitivo dos disjuntores gerais no início do ano letivo."
        ],
        "A",
        "Antes de propor soluções, é indispensável levantar os dados de campo (inventário de cargas), listando todos os receptores elétricos, suas potências nominais e horários de operação."
    ),
    (
        "Em relação aos hábitos de consumo no chuveiro elétrico residencial, qual atitude prática reduz imediatamente a potência elétrica em cerca de 30% a 50% nos meses de clima ameno?",
        [
            "Posicionar a chave seletora na função 'Verão' (temperatura morna), diminuindo a resistência ativa em uso.",
            "Abrir a tampa do chuveiro com as mãos molhadas e o disjuntor ligado.",
            "Tomar banho com o registro totalmente fechado sem água.",
            "Envolver o cano do chuveiro com camadas grossas de jornal velho.",
            "Substituir o cabeçote de plástico por um balde de ferro galvanizado."
        ],
        "A",
        "Na posição Verão, o circuito utiliza menor trecho de resistência (ou menor potência associada), mantendo a água confortavelmente morna com redução substancial de kWh na fatura."
    ),
    (
        "Por que é contraindicado utilizar a grade condensadora traseira da geladeira para secar roupas, panos ou calçados?",
        [
            "Porque os tecidos bloqueiam a circulação de ar e a dissipação natural de calor do fluido refrigerante, forçando o compressor a trabalhar mais tempo e elevando expressivamente o consumo.",
            "Porque a eletricidade da tomada salta para os tecidos transformando as fibras de algodão em vidro.",
            "Porque as roupas absorvem todo o gás refrigerante congelando as paredes externas da cozinha.",
            "Porque o motor da geladeira inverte seu sentido de rotação e passa a aquecer os alimentos.",
            "Porque a concessionária de energia elétrica cobra taxa adicional por metro de pano secado."
        ],
        "A",
        "O condensador traseiro precisa dissipar o calor retirado do interior da geladeira para o ambiente; ao obstruí-lo, a troca de calor cai, a pressão interna sobe e o compressor consome muito mais energia."
    ),
    (
        "Qual teste simples e caseiro permite verificar se a borracha de vedação (gaxeta magnética) da porta do refrigerador precisa ser trocada?",
        [
            "Prender uma folha de papel na porta fechada: se a folha deslizar facilmente ao ser puxada, a vedação está ressecada ou deformada e há fuga de ar frio.",
            "Aproximar um fósforo aceso da maçaneta para checar se a chama apaga com vento magnético.",
            "Colocar um copo de água fervente em cima do congelador e medir o tempo de evaporação.",
            "Ligar o televisor na mesma tomada da geladeira para conferir se a imagem fica tremida.",
            "Bater com um martelo de metal nas prateleiras de vidro temperado para testar o som."
        ],
        "A",
        "O teste do papel avalia a estanqueidade: borrachas frouxas deixam o ar frio escapar e o ar quente úmido entrar, criando gelo indesejado e fazendo o motor rodar continuamente."
    ),
    (
        "Qual é a faixa de temperatura recomendada por órgãos de saúde e eficiência energética para regular o termostato de condicionadores de ar em ambientes de estudo e trabalho?",
        [
            "Entre 23 °C e 24 °C, proporcionando pleno conforto térmico humano com consumo energético moderado.",
            "Em 16 °C contínuos durante todo o dia com janelas e portas abertas.",
            "Abaixo de zero grau Celsius para esterilizar as superfícies da sala de aula.",
            "Em 35 °C para estimular a transpiração e a circulação sanguínea dos alunos.",
            "Desativar o termostato e controlar a temperatura borrifando água mineral nas paredes."
        ],
        "A",
        "A temperatura entre 23 °C e 24 °C atende aos parâmetros normativos de conforto térmico e saúde (evitando choque térmico e ressecamento de mucosas) sem sobrecarregar o compressor."
    ),
    (
        "Por que regular o controle remoto do ar-condicionado na temperatura mínima de 16 °C ou 17 °C NÃO faz a sala gelar mais rápido?",
        [
            "Porque os compressores convencionais operam na mesma velocidade máxima fixa desde o início; a temperatura programada define apenas o ponto em que o motor desligará, não a intensidade do resfriamento.",
            "Porque o ar frio produzido a 16 °C evapora instantaneamente antes de sair pelas aletas da condensadora.",
            "Porque o fluido refrigerante perde a capacidade de absorver calor quando o controle remoto é acionado à distância.",
            "Porque a fiação do aparelho desliga metade das pás do ventilador interno para proteger o sensor.",
            "Porque o compressor congela e para de funcionar sempre que o botão de 17 °C é pressionado."
        ],
        "A",
        "O compressor convencional On/Off opera em 100% de capacidade quer o alvo seja 23 °C ou 17 °C. Colocar em 17 °C apenas impede que ele desligue ao atingir 23 °C, mantendo-o consumindo energia máxima à toa."
    ),
    (
        "Em projetos arquitetônicos escolares sustentáveis, qual estratégia construtiva passiva reduz substancialmente a dependência de iluminação artificial durante as aulas diurnas?",
        [
            "O dimensionamento correto de janelas amplas, claraboias e uso de cores claras nas paredes internas para difusão da luz natural do Sol.",
            "O fechamento hermético de todas as aberturas com painéis de chumbo e cortinas opacas pretas.",
            "A instalação de espelhos côncavos no teto voltados diretamente para os olhos dos estudantes.",
            "A queima contínua de velas de parafina no fundo das salas de aula.",
            "O rebaixamento do teto para um metro e meio de altura a fim de concentrar a claridade das lâmpadas."
        ],
        "A",
        "Aproveitar a iluminação zenital e natural por meio de aberturas envidraçadas e tintas claras permite manter as luminárias apagadas durante a maior parte do dia letivo."
    ),
    (
        "No âmbito do Objetivo de Desenvolvimento Sustentável nº 7 da ONU (Energia Limpa e Acessível), por que a eficiência energética é considerada a 'primeira fonte de energia' a ser priorizada?",
        [
            "Porque poupar energia através de processos eficientes evita a necessidade de queimar combustíveis fósseis e é muito mais rápida, barata e limpa do que construir novas usinas geradoras.",
            "Porque a eficiência energética substitui a necessidade de alimentos na nutrição de seres humanos.",
            "Porque os equipamentos eficientes produzem eletricidade espontânea e fornecem energia gratuita para a vizinhança.",
            "Porque as leis internacionais proíbem a existência de painéis solares e turbinas eólicas no planeta.",
            "Porque a eficiência energética elimina totalmente o oxigênio da atmosfera combatendo a ferrugem dos carros."
        ],
        "A",
        "O princípio do 'Energy Efficiency First' estabelece que a energia mais limpa e econômica é aquela que não precisa ser gerada, reduzindo custos de infraestrutura e emissões de carbono."
    ),
    (
        "Qual conduta prática ao sair de salas de aula, laboratórios ou quartos vazios representa um exemplo elementar de consumo consciente de energia elétrica?",
        [
            "Apagar as luzes e desligar ventiladores ou aparelhos de ar-condicionado de cômodos desocupados.",
            "Deixar todas as torneiras e chuveiros pingando continuamente para esfriar a tubulação.",
            "Ligar todos os aparelhos de som no volume máximo para afastar insetos.",
            "Abrir a porta da geladeira para refrescar o ambiente antes de fechar a porta da sala.",
            "Cobrir as tomadas com fitas isolantes coloridas para impedir o escape de elétrons livres."
        ],
        "A",
        "Desligar luzes e climatizadores em espaços vazios evita o consumo supérfluo, gerando economia orçamentária direta e preservando recursos da matriz energética coletiva."
    )
]

questoes_intermediarias = [
    (
        "Uma residência possuía 10 lâmpadas incandescentes antigas de 60 W cada, que ficavam acesas em média 5 horas por dia. A família realizou a substituição integral dessas lâmpadas por modelos modernos de LED de 9 W, obtendo a mesma luminosidade. Sabendo que o mês possui 30 dias e a tarifa de energia com tributos é de 0,80 reais por kWh, qual é a economia de energia em kWh e a economia financeira mensal proporcionada por essa troca?",
        [
            "Economia mensal de 76,5 kWh e economia financeira de 61,20 reais na fatura.",
            "Economia mensal de 150 kWh e economia financeira de 120,00 reais.",
            "Economia mensal de 10 kWh e economia financeira de 8,00 reais.",
            "Economia mensal de 300 kWh e economia financeira de 240,00 reais.",
            "A economia é nula porque lâmpadas LED consomem a mesma eletricidade das incandescentes."
        ],
        "A",
        "Redução de potência: 10 × (60 W - 9 W) = 510 W = 0,51 kW. Energia poupada no mês: ΔE = 0,51 kW × 5 h/dia × 30 dias = 76,5 kWh/mês. Economia em reais: 76,5 kWh × 0,80 reais/kWh = 61,20 reais por mês."
    ),
    (
        "Ao examinar a Etiqueta ENCE de uma máquina de lavar roupas automática de 11 kg, o consumidor observa que o consumo de energia é informado por ciclo de lavagem. O ciclo básico padrão com água fria consome 0,35 kWh/ciclo, enquanto o ciclo especial com aquecimento elétrico da água consome 1,85 kWh/ciclo. Se uma família realiza 20 ciclos de lavagem por mês, quanta energia elétrica é economizada optando prioritariamente pelo ciclo com água fria?",
        [
            "Economia de 30 kWh por mês (decorrente de uma diferença de 1,50 kWh economizado a cada ciclo realizado).",
            "Economia de 300 kWh por mês.",
            "Economia de 3 kWh por mês.",
            "Economia de 7 kWh por mês.",
            "O consumo é idêntico em ambos os ciclos porque a rotação do cesto de roupas é igual."
        ],
        "A",
        "Diferença por ciclo: 1,85 kWh - 0,35 kWh = 1,50 kWh economizado por lavagem. Em 20 ciclos mensais: 20 × 1,50 kWh = 30 kWh economizados no mês, demonstrando o grande peso térmico do aquecimento resistivo da água."
    ),
    (
        "Um consumidor avalia comprar um refrigerador duplex eficiente com Selo Procel Classe A+++ que custa 600,00 reais a mais do que um modelo convencional concorrente da Classe C. O modelo eficiente consome 25 kWh/mês a menos do que o concorrente ineficiente. Considerando a tarifa de energia elétrica fixada em 0,80 reais por kWh, em quantos meses a economia acumulada na conta de luz pagará integralmente a diferença de preço do produto (Payback simples)?",
        [
            "O investimento se paga em 30 meses (2 anos e meio), após os quais todo o consumo poupado se converte em economia financeira líquida.",
            "O investimento se paga em apenas 2 meses de uso diário.",
            "O investimento se paga em 120 meses (10 anos de operação).",
            "O investimento nunca se paga porque refrigeradores eficientes quebram antes do primeiro ano.",
            "O investimento se paga em 60 meses exigindo o dobro do tempo de garantia."
        ],
        "A",
        "Economia financeira mensal: 25 kWh/mês × 0,80 reais/kWh = 20,00 reais/mês. Payback simples: 600,00 reais / 20,00 reais/mês = 30 meses (2,5 anos), comprovando a viabilidade de adquirir equipamentos com Selo Procel."
    ),
    (
        "Uma escola substitui 80 ventiladores de teto antigos com motores de indução desgastados (potência de 120 W cada) por novos ventiladores com motores eletrônicos DC sem escovas e Selo Procel (potência de 30 W cada para mesma vazão de ar). Sabendo que os aparelhos operam 6 horas por dia durante 20 dias letivos no mês, qual é a redução mensal no consumo elétrico total do colégio?",
        [
            "Redução de 864 kWh por mês.",
            "Redução de 86,4 kWh por mês.",
            "Redução de 8.640 kWh por mês.",
            "Redução de 120 kWh por mês.",
            "Redução de 300 kWh por mês."
        ],
        "A",
        "Redução de potência por aparelho: 120 W - 30 W = 90 W = 0,09 kW. Redução total para os 80 ventiladores: 80 × 0,09 kW = 7,2 kW. Horas no mês letivo: 6 h/dia × 20 dias = 120 horas. Redução mensal: 7,2 kW × 120 h = 864 kWh/mês."
    ),
    (
        "Qual é o impacto direto da Lei Federal de Eficiência Energética (Lei nº 10.295/2001) sobre o parque fabril e comercial de eletrodomésticos no Brasil?",
        [
            "Ela estabelece Índices Mínimos de Eficiência Energética (MEPS), proibindo a comercialização no país de aparelhos que apresentem níveis inaceitáveis de desperdício elétrico.",
            "Ela proíbe a fabricação de geladeiras e condicionadores de ar em todo o território nacional.",
            "Ela impõe que todos os cidadãos comprem novos eletrodomésticos a cada dois anos sob pena de multa.",
            "Ela obriga as concessionárias a fornecer energia elétrica sem custo para fábricas de automóveis.",
            "Ela determina que as lojas vendam apenas equipamentos importados da Europa e da Ásia."
        ],
        "A",
        "A Lei nº 10.295/2001 autorizou o governo a fixar níveis mínimos de eficiência para máquinas e equipamentos comercializados no país, retirando gradualmente do mercado as tecnologias obsoletas e ineficientes."
    ),
    (
        "Em uma sala de informática escolar com 25 computadores de 120 W cada, os monitores e CPUs permaneciam em modo de espera (standby consumindo 15 W cada) durante a noite e finais de semana (cerca de 18 horas por dia). A direção instalou réguas de tomadas com chave liga/desliga centralizada, que são desligadas ao término das aulas. Qual é a economia mensal de energia em kWh gerada exclusivamente por essa eliminação do consumo em standby em um mês de 30 dias?",
        [
            "Economia de 202,5 kWh por mês.",
            "Economia de 20,25 kWh por mês.",
            "Economia de 2.025 kWh por mês.",
            "Economia de 50 kWh por mês.",
            "Economia nula porque o modo de espera não consome energia da tomada."
        ],
        "A",
        "Potência total em standby: 25 computadores × 15 W = 375 W = 0,375 kW. Horas mensais eliminadas: 18 h/dia × 30 dias = 540 horas. Energia economizada: 0,375 kW × 540 h = 202,5 kWh por mês."
    ),
    (
        "Por que a limpeza periódica quinzenal dos filtros de poeira removíveis de condicionadores de ar contribui diretamente para a economia de eletricidade?",
        [
            "Porque filtros limpos desobstruem a passagem do fluxo de ar, permitindo que a serpentina do evaporador troque calor eficientemente e reduzindo o tempo de trabalho do compressor.",
            "Porque os grãos de poeira acumulam elétrons estáticos que queimam os fusíveis da tomada.",
            "Porque o compressor precisa de poeira para lubrificar as engrenagens internas do motor.",
            "Porque filtros sujos aceleram a velocidade de resfriamento congelando as paredes da sala.",
            "Porque a poeira bloqueia a recepção do sinal de internet Wi-Fi do aparelho."
        ],
        "A",
        "Filtros colmatados de poeira diminuem a vazão de ar sobre a serpentina evaporadora; com menor taxa de troca térmica, o ambiente demora muito mais para atingir a temperatura do termostato, mantendo o compressor ligado por horas extras."
    ),
    (
        "Em um prédio escolar situado em região tropical, a equipe de infraestrutura aplicou tinta térmica branca reflexiva na laje da cobertura superior e instalou elementos vazados (cobogós) nas fachadas. Essas duas medidas passivas atuam diretamente:",
        [
            "Refletindo a radiação solar incidente no telhado e promovendo a ventilação natural cruzada, diminuindo expressivamente a carga térmica interna e a necessidade de acionamento contínuo de climatizadores.",
            "Bloqueando a passagem do ar puro e aquecendo as salas de aula para temperaturas superiores a 40 °C.",
            "Substituindo a necessidade de fiação elétrica de cobre nas instalações internas.",
            "Atraindo descargas atmosféricas de relâmpagos para energizar as lâmpadas da escola.",
            "Impedindo a visualização da escola por satélites de mapeamento geográfico."
        ],
        "A",
        "Estratégias bioclimáticas passivas (alta refletância solar em coberturas e ventilação natural por cobogós) reduzem a absorção de calor pela estrutura predial, diminuindo a carga térmica a ser removida por aparelhos de ar-condicionado."
    ),
    (
        "Um bebedouro escolar com refrigeração possui duas opções de termostato para a água potável: posição 'Fria' (regulada a 12 °C) e posição 'Gelada Máxima' (regulada a 4 °C). Sabendo que para atingir 4 °C o compressor trabalha o triplo do tempo diário em relação a 12 °C, qual decisão de gestão comunitária equilibra saúde e eficiência energética?",
        [
            "Manter o termostato na posição 'Fria' (12 °C), que proporciona água perfeitamente refrescante para a hidratação dos estudantes consumindo apenas um terço da eletricidade demandada pela posição máxima.",
            "Desligar totalmente o bebedouro e exigir que os alunos bebam água morna da torneira do jardim.",
            "Ajustar o termostato para -10 °C para congelar a água e estourar os encanamentos da escola.",
            "Ligar o bebedouro apenas aos domingos quando não há estudantes no prédio.",
            "Conectar o bebedouro em uma tomada de 500 Volts para que a água gele em um segundo."
        ],
        "A",
        "A água a 12 °C atende perfeitamente ao conforto de hidratação humana em ambiente escolar sem exigir esforço extremo do compressor frigorífico, poupando energia substancial ao longo do ano letivo."
    ),
    (
        "Um grupo de estudantes de Ciências do 8º ano criou a brigada escolar dos 'Monitores da Energia', com a missão de circular pelo colégio nos momentos de saída para o recreio e no encerramento das aulas. Essa ação de engajamento comunitário visa:",
        [
            "Criar uma cultura participativa de responsabilidade compartilhada, verificando se lâmpadas, ventiladores e monitores de salas vazias foram devidamente desligados.",
            "Punir fisicamente os colegas que esquecerem materiais escolares sobre as carteiras.",
            "Cobrar ingressos em dinheiro dos estudantes que entram no pátio da escola.",
            "Impedir a entrada de professores e funcionários nas dependências administrativas.",
            "Substituir o trabalho dos eletricistas profissionais na manutenção do transformador de rua."
        ],
        "A",
        "Ações coletivas de monitoramento estudantil transformam o aprendizado de Ciências em prática cidadã concreta, construindo hábitos duradouros de conservação energética e respeito ao patrimônio público."
    ),
    (
        "Ao orientar a compra de eletrodomésticos para o refeitório escolar, a nutricionista e os professores recomendam que a direção exija modelos com 'Selo Procel'. Qual é a justificativa técnica dessa recomendação?",
        [
            "Garantir a aquisição de equipamentos que passaram por rigorosos ensaios metrológicos e figuram entre os líderes de conservação de energia em sua categoria, minimizando os custos operacionais da escola ao longo dos anos.",
            "Cumprir uma norma que proíbe escolas de comprar qualquer aparelho que utilize eletricidade.",
            "Garantir que os alimentos preparados no refeitório tenham sabor adocicado automático.",
            "Comprar exclusivamente os produtos mais caros disponíveis no catálogo das lojas.",
            "Permitir que o refeitório funcione sem conexão com a rede de água encanada."
        ],
        "A",
        "O Selo Procel atesta a máxima eficiência energética dentro da classe A, assegurando que o investimento público resulte em menores despesas contínuas de custeio na conta de luz da instituição."
    ),
    (
        "Um projeto de retrofit em um ginásio de esportes escolar substituiu 20 luminárias com lâmpadas a vapor metálico de 400 W (mais 40 W de reator = 440 W cada) por luminárias industriais LED de 150 W de potência direta. As luminárias são utilizadas 4 horas por noite durante 25 dias no mês. Qual é a economia mensal de energia elétrica obtida no ginásio em kWh?",
        [
            "Economia de 580 kWh por mês.",
            "Economia de 58 kWh por mês.",
            "Economia de 5.800 kWh por mês.",
            "Economia de 290 kWh por mês.",
            "Economia de 150 kWh por mês."
        ],
        "A",
        "Redução de potência por ponto: 440 W - 150 W = 290 W = 0,29 kW. Redução total para 20 pontos: 20 × 0,29 kW = 5,8 kW. Horas mensais de uso: 4 h/noite × 25 dias = 100 horas. Energia mensal economizada: 5,8 kW × 100 h = 580 kWh/mês."
    ),
    (
        "Em um laboratório escolar de Ciências, os alunos constatam que as janelas das salas da fachada leste recebem luz solar intensa pela manhã, aquecendo os ambientes e ofuscando a lousa. A solução arquitetônica recomendada para controlar a insolação sem perder a iluminação natural é:",
        [
            "A instalação de 'brises-soleil' (quebra-sóis) horizontais ou persianas ajustáveis que barram a radiação solar direta de ângulo alto e permitem a entrada de luz natural indireta difusa.",
            "A substituição de todas as janelas de vidro por tijolos de cimento maciço vedados.",
            "A colocação de refletores de alta potência do lado de fora das janelas voltados para o céu.",
            "A pintura dos vidros das janelas com esmalte sintético vermelho brilhante.",
            "O cultivo de cogumelos carnívoros no peitoril externo para absorver os fótons solares."
        ],
        "A",
        "Os brises-soleil são elementos de sombreamento arquitetônico que bloqueiam a radiação térmica direta (evitando o aquecimento excessivo por efeito estufa) enquanto direcionam a luz difusa confortável para o interior."
    ),
    (
        "Por que as lâmpadas fluorescentes tubulares antigas descartadas durante projetos de retrofit de eficiência energética exigem descarte especial em conformidade com a logística reversa?",
        [
            "Porque contêm vapor de mercúrio tóxico e fósforo em seu interior, substâncias nocivas à saúde humana e ao meio ambiente que requerem descontaminação e reciclagem controlada.",
            "Porque o vidro de seu bulbo explode espontaneamente gerando radiação gama.",
            "Porque as tampas de alumínio transmitem choques elétricos mesmo dez anos após desligadas.",
            "Porque o governo utiliza essas lâmpadas para construir novos satélites espaciais.",
            "Porque as lâmpadas fluorescentes usadas atraem pragas agrícolas se enterradas no solo."
        ],
        "A",
        "A substituição por LED traz eficiência, mas o descarte de tubulares fluorescentes deve seguir normas rígidas de logística reversa devido à presença de mercúrio metálico altamente contaminante de solos e lençóis freáticos."
    ),
    (
        "Em uma cantina escolar comunitária, uma geladeira vertical expositora de bebidas tem sua porta de vidro aberta repetidamente cerca de 100 vezes por dia. Qual conduta simples de organização interna diminui o tempo de porta aberta e o consumo do compressor?",
        [
            "Organizar os itens por categorias padronizadas e visíveis, com precificação clara pelo lado de fora, permitindo que os alunos escolham antes de abrir e retirem o produto rapidamente.",
            "Desligar o motor da geladeira durante o recreio e religá-lo ao término do intervalo.",
            "Retirar a porta de vidro para facilitar o acesso livre dos estudantes aos refrigerantes.",
            "Cobrir a frente da geladeira com cobertores de lã para não deixar o ar frio escapar.",
            "Encher o interior do refrigerador com sacos de areia para diminuir o volume de ar."
        ],
        "A",
        "A organização visual reduz o tempo que a porta permanece aberta; cada segundo de porta aberta causa perda maciça de ar frio por convecção (o ar frio mais denso escorre para o chão), forçando o compressor a trabalhar mais."
    ),
    (
        "Um aparelho de ar-condicionado de 12.000 BTU/h com tecnologia convencional On/Off possui Índice de Eficiência Energética de 3,2 W/W, enquanto um modelo moderno com compressor Inverter atinge 6,0 W/W (avaliado pelo Índice de Desempenho de Resfriamento Sazonal - IDRS). Essa diferença técnica indica que:",
        [
            "O modelo Inverter consome quase metade da eletricidade do modelo convencional para fornecer o mesmo efeito de resfriamento térmico ao longo da estação climática.",
            "O modelo Inverter gasta o dobro da energia porque possui circuitos eletrônicos inteligentes.",
            "O modelo convencional é mais seguro porque não utiliza compressores de velocidade variável.",
            "Ambos os aparelhos refrigeram o mesmo ambiente com rigorosamente o mesmo consumo de kWh.",
            "O modelo Inverter funciona sem consumir nenhum tipo de energia elétrica."
        ],
        "A",
        "O IDRS mensura a eficiência sazonal real ponderada em cargas parciais; quanto maior o índice em W/W, mais eficiente é a máquina térmica, gerando mais Watts de frio por cada Watt de eletricidade consumido da rede."
    ),
    (
        "Uma família planeja construir uma nova residência e decide contratar um projeto bioclimático. Qual das seguintes decisões de projeto expressa um princípio genuíno de arquitetura sustentável e eficiência energética passiva?",
        [
            "Orientar os quartos e salas de convivência para aproveitar os ventos predominantes da região e a trajetória solar ideal, prevendo beirais largos que sombreiem as paredes no verão e permitam insolação no inverno.",
            "Projetar a casa sem nenhuma janela externa e iluminá-la 24 horas por dia com lâmpadas halógenas.",
            "Construir paredes com espessura de papelão para facilitar a troca de calor com a rua.",
            "Instalar a caixa d'água no piso térreo e bombear água continuamente para o teto com motor a gasolina.",
            "Pintar toda a fachada externa e o telhado de preto fosco em uma cidade do semiárido nordestino."
        ],
        "A",
        "O projeto bioclimático utiliza a orientação solar, beirais de proteção sazonal e ventilação cruzada para garantir conforto higrotérmico natural, minimizando a necessidade futura de climatização mecânica artificial."
    ),
    (
        "Ao orientar a escolha de um televisor novo para a sala de leitura de uma biblioteca pública, a comissão de compras analisa duas opções de 55 polegadas: Modelo P (tecnologia antiga com retroiluminação CCFL, consumo de 160 W) e Modelo Q (tecnologia LED com retroiluminação inteligente, consumo de 65 W). Funcionando 8 horas por dia durante 25 dias no mês, qual é a economia mensal de energia em kWh proporcionada pelo Modelo Q?",
        [
            "Economia de 19 kWh por mês.",
            "Economia de 1,9 kWh por mês.",
            "Economia de 190 kWh por mês.",
            "Economia de 95 kWh por mês.",
            "Economia nula porque televisores de mesmo tamanho consomem a mesma quantidade de energia."
        ],
        "A",
        "Diferença de potência: 160 W - 65 W = 95 W = 0,095 kW. Horas mensais: 8 h/dia × 25 dias = 200 horas. Economia mensal: 0,095 kW × 200 h = 19 kWh/mês."
    ),
    (
        "Por que o conceito de 'Custo Total de Propriedade' (TCO) demonstra que comprar o eletrodoméstico mais barato da prateleira frequentemente resulta em prejuízo financeiro para o consumidor?",
        [
            "Porque o preço de compra representa apenas uma fração dos custos totais; um produto ineficiente consome muito mais eletricidade ao longo de seus 10 ou 15 anos de vida útil, custando muito mais caro no acumulado das faturas de luz.",
            "Porque os produtos mais baratos são apreendidos pela polícia após dois meses de uso na residência.",
            "Porque a concessionária de energia cobra uma taxa punitiva na conta de luz pelo simples fato de o aparelho ser barato.",
            "Porque os fabricantes de aparelhos baratos exigem que o comprador pague mensalidades bancárias obrigatórias.",
            "Porque os produtos caros vêm acompanhados de barras de ouro como brinde do fabricante."
        ],
        "A",
        "O TCO soma o custo de aquisição inicial ao custo de operação continuada (energia gasta). Equipamentos ineficientes têm preço de compra baixo, mas despesas operacionais elevadíssimas que superam em muito a economia inicial."
    ),
    (
        "Qual indicador de sustentabilidade comunitária pode ser calculado pela comunidade escolar para acompanhar a evolução do uso eficiente de energia ao longo dos anos letivos?",
        [
            "O indicador de 'Consumo de Energia por Aluno' (medido em kWh/estudante/mês ou kWh/m² de área construída).",
            "A quantidade de folhas de árvore caídas no pátio da escola durante o recreio.",
            "O peso corporal total de todos os professores somados na balança da enfermaria.",
            "O número de vezes em que o sino de troca de aulas toca durante o turno da manhã.",
            "A velocidade do ônibus escolar medida em quilômetros por hora nas avenidas da cidade."
        ],
        "A",
        "Normalizar o consumo pela quantidade de alunos atendidos (kWh/aluno) ou pela área da edificação (kWh/m²) permite comparar a eficiência real da escola independentemente de variações no número de matrículas."
    )
]

questoes_dificeis = [
    (
        "Uma escola pública de Ensino Fundamental realiza uma auditoria energética completa em seu bloco de 10 salas de aula e dependências pedagógicas. O diagnóstico do sistema de iluminação constatou a existência de 120 conjuntos de luminárias antigas, cada conjunto equipado com 2 lâmpadas fluorescentes tubulares de 40 W associadas a um reator eletromagnético de 15 W de perdas internas (potência total por conjunto = 95 W). A escola funciona 10 horas diárias durante 20 dias letivos por mês (200 dias letivos no ano). A direção decide aprovar o projeto de retrofit integral, substituindo todos os 120 conjuntos antigos por luminárias modernas com 2 tubulares LED de 18 W de alta eficiência que dispensam reatores externos (potência total por conjunto = 36 W). O custo total de aquisição e instalação do lote de luminárias LED foi de 4.248,00 reais. Sabendo que a tarifa de energia elétrica escolar com impostos é de 0,80 reais por kWh, qual é a economia anual de energia em kWh, a economia financeira anual e o tempo de retorno do investimento (Payback simples)?",
        [
            "A intervenção economiza 14.160 kWh por ano, proporcionando uma economia financeira anual de 11.328,00 reais e o investimento se paga (Payback simples) em apenas 4,5 meses de aulas.",
            "A intervenção economiza 1.416 kWh por ano, gerando economia de 1.132,80 reais e o investimento se paga em 45 meses.",
            "A intervenção economiza 50.000 kWh por ano gerando prejuízo financeiro acumulado de 10.000,00 reais.",
            "A economia anual é nula porque luminárias LED e lâmpadas fluorescentes possuem o mesmo consumo de potência.",
            "O tempo de retorno do investimento é de 20 anos inviabilizando qualquer projeto de eficiência escolar."
        ],
        "A",
        "Cálculo da redução de potência e energia anual: Redução por conjunto = 95 W - 36 W = 59 W = 0,059 kW. Redução total para os 120 conjuntos: ΔP_total = 120 × 0,059 kW = 7,08 kW. Horas anuais de funcionamento: 10 h/dia × 200 dias letivos = 2.000 horas/ano. Energia poupada no ano: ΔE_anual = 7,08 kW × 2.000 h = 14.160 kWh/ano.",
        "Cálculo da economia financeira e Payback: Economia financeira anual: 14.160 kWh/ano × 0,80 reais/kWh = 11.328,00 reais por ano (cerca de 944,00 reais por mês). Payback simples = Investimento / Economia Anual = 4.248,00 reais / 11.328,00 reais/ano ≈ 0,375 anos = 4,5 meses de período letivo, comprovando que a eficientização da iluminação é um dos investimentos comunitários de maior rentabilidade e menor risco."
    ),
    (
        "Para climatizar o auditório multiuso da escola, a coordenação analisa duas propostas comerciais de condicionadores de ar split de 36.000 BTU/h (aproximadamente 10.550 W térmicos de capacidade de refrigeração) para uma vida útil estimada de 8 anos (operando 1.200 horas anuais):\nProposta Alfa (Tecnologia On/Off convencional, Classe C do Inmetro): Preço de compra instalado de 5.000,00 reais; consumo de potência elétrica média efetiva de 3.600 W (3,6 kW);\nProposta Beta (Tecnologia Inverter com Selo Procel Classe A+++): Preço de compra instalado de 7.500,00 reais (2.500,00 reais mais caro); consumo de potência elétrica média efetiva de 2.100 W (2,1 kW).\nConsiderando a tarifa com tributos fixada em 0,85 reais por kWh ao longo de todo o período, qual é o Custo Total de Propriedade (Preço de Aquisição + Gasto Acumulado com Eletricidade em 8 anos) de cada proposta e qual é a economia financeira líquida final proporcionada pela Proposta Beta?",
        [
            "O Custo Total da Proposta Alfa é de 34.376,00 reais e o da Proposta Beta é de 24.636,00 reais; portanto, a Proposta Beta (Inverter) proporciona uma economia financeira líquida de 9.740,00 reais aos cofres públicos ao longo dos 8 anos.",
            "A Proposta Alfa resulta no menor custo total porque o preço inicial de compra é 2.500,00 reais mais baixo.",
            "Ambas as propostas apresentam rigorosamente o mesmo custo total de 50.000,00 reais após oito anos de uso.",
            "A Proposta Beta resulta em prejuízo financeiro de 15.000,00 reais devido ao custo de manutenção do compressor digital.",
            "A economia líquida da Proposta Beta é de apenas 50,00 reais sendo indiferente a escolha técnica entre os modelos."
        ],
        "A",
        "Cálculo do consumo e gasto com eletricidade em 8 anos: Horas acumuladas de operação: 1.200 h/ano × 8 anos = 9.600 horas. Proposta Alfa: Consumo = 3,6 kW × 9.600 h = 34.560 kWh. Despesa com energia = 34.560 kWh × 0,85 reais/kWh = 29.376,00 reais. Custo Total Alfa = 5.000,00 (compra) + 29.376,00 (energia) = 34.376,00 reais.",
        "Cálculo para a Proposta Beta e saldo final: Proposta Beta: Consumo = 2,1 kW × 9.600 h = 20.160 kWh. Despesa com energia = 20.160 kWh × 0,85 reais/kWh = 17.136,00 reais. Custo Total Beta = 7.500,00 (compra) + 17.136,00 (energia) = 24.636,00 reais. Saldo financeiro líquido favorável à Proposta Beta: 34.376,00 reais - 24.636,00 reais = 9.740,00 reais de economia líquida real (o sobrecusto inicial de 2.500,00 reais é recuperado em menos de 2 anos de uso)."
    ),
    (
        "A Etiqueta ENCE de um refrigerador duplex informa o volume interno útil de 400 litros e o consumo padronizado de 35 kWh/mês. Do ponto de vista termodinâmico, o interior do refrigerador recebe calor continuamente por condução térmica através das paredes de poliuretano expandido, por radiação nas superfícies e por convecção durante as aberturas de porta. Sabendo que o refrigerador opera com um Coeficiente de Performance médio COP = 2,2 (ou seja, cada 1 Joule de energia elétrica aciona o compressor para retirar 2,2 Joules de calor dos alimentos) e considerando que o mês possui 720 horas (2.592.000 segundos), qual é a quantidade total de calor retirada do interior do refrigerador no mês e qual é a quantidade total de calor dissipada para o ar da cozinha?",
        [
            "O ciclo frigorífico retira 277,2 Megajoules (MJ) de calor dos alimentos e dissipa 403,2 MJ de calor para a cozinha durante o mês.",
            "O ciclo retira 35 MJ de calor dos alimentos e dissipa zero MJ para o ambiente da cozinha.",
            "O ciclo retira 1.000 MJ e dissipa 100 MJ violando a conservação de energia.",
            "O ciclo frigorífico dissipa menos calor na cozinha do que retira dos alimentos resfriando o ar da casa.",
            "A quantidade de calor retirada é nula porque refrigeradores modernos funcionam por campos eletrostáticos."
        ],
        "A",
        "Conversão do consumo elétrico para Joules e cálculo do calor retirado (Q_frio): Energia elétrica consumida no mês = 35 kWh = 35 × 3,6 × 10⁶ J = 126.000.000 Joules = 126 MJ. Pela definição de COP = Q_frio / W_eletrico, temos: Q_frio = COP × W_eletrico = 2,2 × 126 MJ = 277,2 Megajoules retirados do compartimento interno.",
        "Aplicação da Primeira Lei da Termodinâmica para o calor rejeitado (Q_quente): Em regime de ciclo termodinâmico fechado: Q_quente = Q_frio + W_eletrico. Logo, o calor total descarregado na cozinha pela serpentina condensadora é: 277,2 MJ + 126,0 MJ = 403,2 Megajoules no mês, evidenciando o duplo papel térmico do refrigerador como bomba de calor."
    ),
    (
        "Em um projeto de intervenção comunitária bioclimática em uma escola com problemas crônicos de superaquecimento, a comissão de sustentabilidade propõe três intervenções passivas integradas:\n1. Aplicação de revestimento elastomérico refletivo 'telhado branco' com Índice de Refletância Solar SRI = 82 em 600 m² de cobertura, reduzindo a temperatura superficial da laje em 18 °C e diminuindo a transmissão de calor para o interior em 12.000 W térmicos contínuos durante as 6 horas de pico solar diário;\n2. Instalação de brises metálicos de sombreamento na fachada oeste, barrando 8.000 W térmicos de radiação direta nas janelas das salas;\n3. Plantio de mudas de árvores nativas para sombreamento de fachadas.\nConsiderando que a escola utiliza aparelhos de ar-condicionado com eficiência média de 1 W elétrico consumido para cada 2,5 W térmicos de calor removido (COP = 2,5), qual é a redução de potência elétrica demandada e a economia mensal de energia em kWh decorrente dessas intervenções em um mês de 20 dias letivos?",
        [
            "A carga térmica aliviada é de 20.000 W térmicos, proporcionando uma redução de 8.000 W (8 kW) na potência elétrica dos condicionadores e uma economia de 960 kWh no mês letivo.",
            "A carga térmica aliviada é de 50.000 W térmicos gerando economia de 5.000 kWh por mês.",
            "A redução de potência elétrica é de 20.000 W gerando economia de 2.400 kWh por mês.",
            "A intervenção passiva não reduz o consumo elétrico porque tintas brancas e brises não possuem fios elétricos.",
            "O consumo elétrico aumenta em 10% devido ao sombreamento que atrai umidade para as janelas."
        ],
        "A",
        "Cálculo do alívio de carga térmica total: Carga térmica prevenida = 12.000 W (teto) + 8.000 W (brises) = 20.000 W térmicos (20 kW térmicos de calor que deixaram de invadir as salas).",
        "Cálculo da redução de potência elétrica e economia mensal de energia: Com COP = 2,5, a potência elétrica economizada nos compressores de ar é: ΔP_eletrica = 20 kW térmicos / 2,5 = 8 kW elétricos (8.000 W). Em 6 horas diárias de sol pleno ao longo de 20 dias letivos no mês: ΔE_mensal = 8 kW × 6 h/dia × 20 dias = 960 kWh poupados no mês letivo, demonstrando quantitativamente a eficiência da arquitetura bioclimática passiva."
    ),
    (
        "A contabilidade de emissões de gases de efeito estufa (GEE) no âmbito do Programa Brasileiro GHG Protocol (Escopo 2 - Emissões indiretas por aquisição de eletricidade) utiliza o Fator Médio de Emissão do Sistema Interligado Nacional (FE_SIN), calculado mensalmente pelo Ministério da Ciência, Tecnologia e Inovação (MCTI). Uma escola que consome 4.000 kWh por mês implanta um plano de ação comunitária de conservação de energia (retrofit de lâmpadas, ajuste de termostatos em 24 °C e combate ao standby), conseguindo reduzir seu consumo em 30% (poupando 1.200 kWh/mês). Em um mês crítico de estiagem severa, em que usinas termelétricas a combustíveis fósseis foram acionadas elevando o fator do SIN para 0,15 kg CO₂ por kWh, qual foi a quantidade de dióxido de carbono cuja emissão na atmosfera foi efetivamente evitada pelas ações da comunidade escolar nesse mês?",
        [
            "Foram evitados 180 kg de dióxido de carbono (CO₂) emitidos na atmosfera exclusivamente naquele mês.",
            "Foram evitados 1.800 kg de dióxido de carbono emitidos na atmosfera.",
            "Foram evitados apenas 1,8 kg de dióxido de carbono.",
            "Nenhuma emissão é evitada porque a eletricidade consumida na escola é gerada exclusivamente por baterias.",
            "As emissões aumentam em 500 kg devido ao desligamento repentino de computadores."
        ],
        "A",
        "Cálculo da energia elétrica economizada no mês: Consumo original = 4.000 kWh/mês. Redução de 30%: ΔE = 4.000 kWh × 0,30 = 1.200 kWh poupados no período letivo mensal.",
        "Cálculo das emissões de GEE evitadas (Escopo 2): Emissões evitadas = ΔE × FE_SIN = 1.200 kWh × 0,15 kg CO₂/kWh = 180 kg de CO₂ equivalentes que deixaram de ser lançados no ambiente pela queima de gás natural ou óleo combustível nas termelétricas, atestando a conexão direta entre eficiência energética e mitigação da crise climática global."
    ),
    (
        "Para suprir a água quente utilizada na higienização de bandejas da cozinha e nos vestiários de um complexo escolar comunitário, são demandados 1.500 litros de água por dia a 50 °C. A água chega da rede pública a 20 °C (salto térmico Δθ = 30 °C). A densidade da água é de 1 kg/L e o calor específico é c = 4.180 J/(kg·°C). O consumo diário de energia térmica útil para aquecer essa massa de água (1.500 kg) é Q = m · c · Δθ = 1.500 × 4.180 × 30 = 188.100.000 Joules (52,25 kWh térmicos diários, somando 1.567,5 kWh térmicos em 30 dias). A escola avalia duas alternativas:\nSistema 1: Aquecedor elétrico puramente resistivo com rendimento de 95% (consome 1.650 kWh elétricos por mês);\nSistema 2: Aquecedor solar térmico com placas de vidro e reservatório 'boiler' bem isolado, suprindo 80% de toda a demanda anual com energia solar gratuita, deixando apenas 20% para apoio elétrico auxiliar em dias nublados.\nSabendo que a tarifa de energia é de 0,80 reais por kWh, qual é a economia de energia elétrica em kWh e qual é a economia financeira proporcionada pelo sistema solar em um ano (12 meses)?",
        [
            "O sistema solar economiza 15.840 kWh de energia elétrica e gera uma economia financeira anual de 12.672,00 reais para o colégio.",
            "O sistema solar economiza 1.584 kWh e gera uma economia de 1.267,20 reais no ano.",
            "O sistema solar economiza 100.000 kWh gerando prejuízo operacional de 5.000,00 reais.",
            "A economia é nula porque a água da chuva resfria os tubos solares durante o ano inteiro.",
            "O sistema elétrico puro é mais econômico porque dispensa manutenção em telhados."
        ],
        "A",
        "Cálculo do consumo elétrico anual do sistema resistivo puro: Consumo elétrico mensal puro = 1.650 kWh/mês. Consumo elétrico anual = 1.650 kWh/mês × 12 meses = 19.800 kWh/ano.",
        "Cálculo da economia com 80% de cobertura solar térmica: Energia elétrica poupada no ano: ΔE_anual = 19.800 kWh/ano × 0,80 = 15.840 kWh/ano de eletricidade que deixa de ser comprada da rede. Economia financeira anual: 15.840 kWh × 0,80 reais/kWh = 12.672,00 reais por ano poupados no orçamento da instituição escolar, confirmando a alta sustentabilidade do aquecimento solar térmico."
    ),
    (
        "Em uma universidade comunitária com 300 computadores distribuídos em 6 laboratórios de ensino, um levantamento apontou que os alunos e monitores costumam deixar as máquinas ligadas ao final das aulas. Cada computador (gabinete + monitor) drena 120 W em uso ativo e 20 W quando permanece ligado em ociosidade/espera. As aulas ocorrem durante 8 horas diárias, e as máquinas permaneciam ociosas nas 16 horas restantes do dia e durante os finais de semana (somando 480 horas mensais de ociosidade noturna e em repouso por máquina). A universidade implementou um software livre de gerenciamento de energia na rede que coloca automaticamente os computadores em suspensão profunda (consumo de apenas 1,5 W) após 15 minutos sem uso. Qual é a redução mensal no consumo de energia elétrica em kWh alcançada exclusivamente pela suspensão automática nas 480 horas de ociosidade das 300 máquinas?",
        [
            "Redução de 2.664 kWh por mês.",
            "Redução de 266,4 kWh por mês.",
            "Redução de 26.640 kWh por mês.",
            "Redução de 500 kWh por mês.",
            "Redução nula porque computadores em suspensão consomem a mesma energia de operação plena."
        ],
        "A",
        "Redução de potência por computador durante a ociosidade: ΔP = 20 W - 1,5 W = 18,5 W = 0,0185 kW por máquina. Redução total para o parque de 300 computadores: 300 × 0,0185 kW = 5,55 kW de alívio contínuo de carga.",
        "Cálculo da economia mensal: Tempo mensal em ociosidade noturna e finais de semana: 480 horas. Energia economizada no mês: ΔE_mensal = 5,55 kW × 480 h = 2.664 kWh por mês, evidenciando o grande potencial de conservação de energia proporcionado pela automação lógica em sistemas de tecnologia da informação."
    ),
    (
        "A eficiência de ciclo termodinâmico de condicionadores de ar e bombas de calor depende criticamente da temperatura do ambiente onde a unidade condensadora externa é instalada. Pelo Ciclo de Carnot reverso, a eficiência teórica máxima é proporcional a T_frio / (T_quente - T_frio). Na prática, para cada elevação de 1 °C na temperatura do ar que refrigera a condensadora externa, o Coeficiente de Performance (COP) do equipamento sofre uma degradação média de cerca de 2% a 3%. Em uma escola, a condensadora de um ar-condicionado de 3.000 W elétricos foi instalada em um nicho de alvenaria fechado, sem venezianas de exaustão e sob sol da tarde, onde o ar atinge 45 °C; a equipe de manutenção transfere a condensadora para uma área externa sombreada e amplamente ventilada, onde a temperatura do ar de condensação cai para 30 °C (uma redução de 15 °C no ar de troca). Se o COP do aparelho melhora em 30% reduzindo a potência elétrica média de 3.000 W para 2.300 W, qual é a economia de energia em um mês de 160 horas de uso e por que a instalação da condensadora afeta tanto a eficiência?",
        [
            "A economia é de 112 kWh no mês; a condensadora em local fresco troca calor mais rapidamente com menor pressão de descarga do fluido refrigerante, aliviando o esforço mecânico do compressor e reduzindo o consumo elétrico.",
            "A economia é de 1.120 kWh no mês porque o ar frio exterior entra pelos fios de cobre e gela a tomada.",
            "A economia é nula porque condensadoras externas são imunes à temperatura do ar ambiente.",
            "A mudança de local aumenta o consumo em 50% porque a sombra atrai poeira sobre os ventiladores.",
            "O compressor quebra imediatamente porque condicionadores de ar foram feitos para operar apenas em nichos fechados."
        ],
        "A",
        "Cálculo da economia de energia mensal: Redução na potência elétrica consumida: ΔP = 3.000 W - 2.300 W = 700 W = 0,7 kW. Em 160 horas mensais de operação: ΔE_mensal = 0,7 kW × 160 h = 112 kWh poupados no mês.",
        "Fundamentação termodinâmica da melhoria de rendimento: Em ambientes confinados ou sob sol tórrido, o calor acumulado eleva a pressão de condensação do fluido frigorífico; o compressor precisa realizar muito mais trabalho mecânico para comprimir o gás contra essa alta contra-pressão, disparando a corrente elétrica e o consumo de kWh. Locais sombreados e ventilados maximizam a rejeição térmica natural, permitindo que o compressor opere sob pressões de trabalho mais brandas e eficientes."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A substituição compulsória e gradativa de tecnologias ineficientes de iluminação (como as antigas lâmpadas incandescentes) e a fixação de metas estritas de consumo na Etiqueta ENCE constituem instrumentos fundamentais de política pública para a segurança energética nacional.\nPORQUE\nII. As escolhas individuais de consumo no mercado nem sempre refletem o custo social e ambiental da energia, de modo que a intervenção regulatória do Estado através de normas de eficiência (como a Lei nº 10.295/2001) corrige assimetrias de informação e protege a sociedade contra investimentos desnecessários e multibilionários em novas usinas e linhas de transmissão.\nA respeito dessas asserções, assinale a opção correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas que contrariam a doutrina de conservação de recursos.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "A asserção I é verdadeira: o banimento de lâmpadas incandescentes e a etiquetagem ENCE são pilares regulatórios consagrados que pouparam dezenas de terawatts-hora no Brasil.",
        "A asserção II é verdadeira e justifica a I: os consumidores frequentemente compram pelo menor preço na prateleira ignorando o gasto com energia ao longo dos anos (falha de mercado / custo de ciclo de vida). A intervenção estatal via padrões mínimos de eficiência protege o consumidor desavisado e o sistema elétrico coletivo, tornando a asserção II a justificativa cabal da I."
    ),
    (
        "Em um auditório comunitário climatizado com capacidade para 200 pessoas, a renovação de ar externo obrigatória pelas normas sanitárias (NBR 16401 / Anvisa) exige a insuflação de 5,4 m³/h de ar novo por ocupante (vazão total de ar externo = 1.080 m³/h = 0,30 m³/s, correspondendo a uma vazão mássica de ar de aproximadamente m_ar = 0,36 kg/s). Em um dia quente de verão, o ar externo entra a 34 °C e o ar interno refrigerado a ser exaurido está a 24 °C (diferença de temperatura de 10 °C). O calor específico do ar é c_ar ≈ 1.000 J/(kg·°C). Para não sobrecarregar o ar-condicionado com o calor desse ar novo, instala-se um recuperador entálpico de calor (trocador de calor ar-ar com eficiência térmica de 70%), que aproveita o ar frio da exaustão para pré-resfriar o ar externo quente que entra. Qual é a taxa de calor prevenida por esse trocador (potência térmica recuperada em Watts) e como isso beneficia a eficiência energética do prédio?",
        [
            "O recuperador pré-resfria o ar admitido recuperando 2.520 Watts térmicos (2,52 kW) de calor que não sobrecarregarão o compressor de refrigeração.",
            "O recuperador recupera 25.200 Watts térmicos de calor congelando os dutos de ventilação.",
            "O recuperador recupera zero Watts porque o ar externo e o ar interno não se misturam.",
            "O recuperador consome 5.000 Watts elétricos extras aquecendo o auditório para 40 °C.",
            "A potência recuperada é de 36 Watts térmicos sendo irrelevante para a climatização predial."
        ],
        "A",
        "Cálculo da carga térmica total de renovação sem recuperador: Q_total = m_ar × c_ar × Δθ = 0,36 kg/s × 1.000 J/(kg·°C) × 10 °C = 3.600 Watts térmicos de carga térmica introduzida pelo ar externo.",
        "Cálculo da potência térmica economizada com 70% de eficiência entálpica: Potência térmica recuperada = 3.600 W × 0,70 = 2.520 Watts térmicos (2,52 kW térmicos). Essa carga de calor é transferida diretamente para o ar que sai do prédio sem demandar nenhum trabalho mecânico adicional do compressor frigorífico, conciliando saúde pública (renovação do ar respirado) com conservação de energia elétrica."
    ),
    (
        "Um estudo de psicologia ambiental e engenharia comportamental em uma escola com 800 alunos avaliou a eficácia de dois métodos para promover a conservação de energia:\nMétodo A: Apenas palestras teóricas semestrais em sala de aula (resultou em redução temporária de 2% no consumo, que desapareceu após um mês);\nMétodo B: Instalação de um painel digital no saguão principal que exibe o consumo de energia em tempo real (Feedback contínuo), associado a um gincana ecológica interclasses com metas mensais de redução de desperdício.\nO Método B alcançou uma redução consolidada e persistente de 14% no consumo elétrico escolar ao longo de todo o ano letivo. Qual fator científico explica a superioridade esmagadora do Método B?",
        [
            "A visibilidade imediata das métricas (feedback em tempo real) conecta a ação cotidiana dos alunos com o resultado físico tangível, e o engajamento lúdico em comunidade constrói normas sociais ativas e senso de responsabilidade coletiva.",
            "Porque os painéis digitais emitem ondas ultrassônicas que desligam automaticamente as lâmpadas das salas.",
            "Porque palestras teóricas aumentam o consumo elétrico devido ao aquecimento cerebral dos estudantes.",
            "Porque os alunos receberam pagamento em dinheiro vivo da concessionária de energia elétrica a cada disjuntor desligado.",
            "Porque o Método B exigiu o cancelamento de todas as aulas de Ciências e Matemática do currículo escolar."
        ],
        "A",
        "Compreensão dos mecanismos sociocognitivos de conservação de energia: O consumo de eletricidade é habitualmente invisível para os usuários (ninguém enxerga elétrons fluindo).",
        "Eficácia do feedback informativo e do engajamento social: Tornar o fluxo de energia visível e mensurável instantaneamente (Feedback Loop) permite aos estudantes perceber o impacto de apagar uma luz ou desligar um projetor ocioso; somado a dinâmicas de cooperação e pertencimento grupal, o feedback contínuo consolida novos hábitos comportamentais duradouros."
    ),
    (
        "Durante a reforma elétrica de uma escola, o engenheiro responsável avalia a substituição dos condutores de alimentação do quadro de força principal. Os cabos existentes de 16 mm² operam com corrente elevada contínua de 80 A e possuem resistência de circuito R = 0,15 Ω. A norma NBR 5410 e os critérios econômicos de dimensionamento da IEC 60287 recomendam que condutores que operam longas horas por dia sejam dimensionados não apenas pelo limite térmico de segurança (ampacidade), mas pela 'Seção Econômica', que minimiza as perdas por efeito Joule. Ao substituir os cabos de 16 mm² por cabos de 35 mm², a resistência do circuito cai para R' = 0,07 Ω. Operando 10 horas por dia durante 25 dias no mês (250 horas mensais), qual é a redução na perda de potência dissipada nos cabos em Watts e qual é a energia elétrica desperdiçada em calor que deixa de ser consumida a cada mês?",
        [
            "A perda nos condutores é reduzida em 512 Watts, evitando o desperdício de 128 kWh por mês em aquecimento inútil das tubulações.",
            "A perda nos condutores cai em 5.000 Watts gerando economia de 1.000 kWh por mês.",
            "A perda nos cabos aumenta em 200 Watts porque fios mais grossos possuem mais átomos de cobre.",
            "A economia é de apenas 1 kWh no mês não justificando a troca dos cabos.",
            "A redução de potência é nula porque a corrente elétrica não dissipa calor em condutores de cobre."
        ],
        "A",
        "Cálculo das perdas por efeito Joule antes e depois da intervenção (P = R × I²): Perda inicial com cabos de 16 mm²: P₁ = 0,15 Ω × (80 A)² = 0,15 × 6.400 = 960 Watts. Perda com novos cabos de 35 mm²: P₂ = 0,07 Ω × (80 A)² = 0,07 × 6.400 = 448 Watts. Redução na potência dissipada em calor: ΔP = 960 W - 448 W = 512 Watts (0,512 kW).",
        "Cálculo da energia poupada no mês: Tempo de operação mensal: 250 horas. Energia desperdiçada evitada: ΔE = 0,512 kW × 250 h = 128 kWh por mês que deixam de ser transformados em calor parasita nas paredes, demonstrando que o dimensionamento econômico de fiação se paga ao longo do tempo pela conservação de energia elétrica."
    ),
    (
        "A Avaliação de Ciclo de Vida (ACV) de refrigeradores domésticos compara o impacto ambiental associado a duas categorias tecnológicas de fluidos refrigerantes e isolamentos térmicos:\n- Modelo Antigo: utiliza gás HFC (R134a, com Potencial de Aquecimento Global GWP = 1.430) e consumo de 60 kWh/mês;\n- Modelo Moderno com Selo Procel: utiliza hidrocarboneto ecológico natural (R600a isobutano, com Potencial de Aquecimento Global GWP = 3) e compressor Inverter com consumo de apenas 28 kWh/mês.\nAo longo de uma vida útil de 10 anos (120 meses), qual das seguintes alternativas expressa a análise ambiental holística correta sobre esses dois modelos?",
        [
            "O Modelo Moderno reduz drasticamente o impacto tanto na fase de uso (economizando 3.840 kWh de energia elétrica ao longo de 10 anos) quanto no eventual descarte ou vazamento de gás frigorífico, pois o fluido R600a possui impacto de efeito estufa quase 500 vezes menor do que o R134a.",
            "O Modelo Antigo é ambientalmente superior porque o gás R134a destrói as moléculas de fuligem da cozinha.",
            "O Modelo Moderno é prejudicial porque o gás isobutano impede a reciclagem das peças plásticas do congelador.",
            "Ambos os modelos apresentam o mesmo impacto climático porque o consumo de energia de refrigeradores não emite carbono.",
            "A fase de uso de uma geladeira é irrelevante, importando apenas o material da caixa de papelão da embalagem."
        ],
        "A",
        "Análise da economia de energia na fase de uso: O Modelo Moderno poupa (60 - 28) = 32 kWh/mês. Em 10 anos (120 meses), a energia poupada é: 32 kWh/mês × 120 meses = 3.840 kWh, aliviando substancialmente as emissões de usinas elétricas da matriz nacional.",
        "Análise do impacto dos fluidos frigoríficos (GWP): Além da colossal economia na conta de luz, o uso do R600a (GWP ≈ 3) elimina os potentes gases sintéticos fluorados (R134a com GWP de 1.430), assegurando que vazamentos operacionais ou o descarte final do aparelho não contribuam ativamente para o efeito estufa descontrolado na atmosfera."
    ),
    (
        "Em um refeitório comunitário que atende centenas de refeições diárias, uma máquina industrial de lavar louças consome 4.000 W (4 kW) em sua resistência elétrica interna durante 2 horas diárias para elevar a temperatura da água fria de enxágue de 20 °C para 70 °C (Δθ = 50 °C). A equipe de manutenção propõe instalar uma serpentina de recuperação de calor (trocador de calor) acoplada aos dutos de exaustão das coifas dos fogões a gás. Essa serpentina pré-aquece a água da rede de 20 °C para 55 °C aproveitando o calor dos gases residuais da cocção, exigindo que a resistência elétrica da máquina funcione apenas para elevar a água de 55 °C para os 70 °C necessários (salto elétrico de apenas 15 °C em vez dos 50 °C originais). Mantendo o mesmo volume de água higienizada e o mesmo tempo de lavagem, qual é a nova potência elétrica requerida pela resistência e qual é a economia mensal de energia em um mês de 25 dias úteis de refeitório?",
        [
            "A nova potência da resistência é de 1.200 W (redução de 70%) e a economia mensal é de 140 kWh de energia elétrica.",
            "A nova potência é de 3.500 W gerando economia mensal de 10 kWh.",
            "A nova potência é de 500 W gerando economia mensal de 500 kWh.",
            "A economia é nula porque água quente de exaustão perde calor antes de tocar nas louças.",
            "A potência necessária dobra para 8.000 W devido à presença de vapor d'água nas coifas."
        ],
        "A",
        "Cálculo da redução proporcional da potência térmica: A potência térmica varia linearmente com o salto de temperatura da água: P_nova / P_antiga = Δθ_novo / Δθ_antigo = 15 °C / 50 °C = 0,30 (30% da potência original). Nova potência requerida: P_nova = 4.000 W × 0,30 = 1.200 W = 1,2 kW (uma redução de 2.800 W = 2,8 kW).",
        "Cálculo da economia de energia mensal: Tempo de operação mensal: 2 h/dia × 25 dias = 50 horas/mês. Energia economizada no mês: ΔE = 2,8 kW × 50 h = 140 kWh/mês poupados exclusivamente pelo reaproveitamento de calor residual (cogeração térmica passiva)."
    ),
    (
        "Um projeto inovador de iluminação inteligente (Daylight Harvesting) é implantado em uma sala de aula ampla de 60 m². O sistema integra luminárias LED dimerizáveis (potência máxima total de 400 W) a sensores de luminosidade (fotocélulas) e sensores de presença. Pela manhã e início da tarde (durante 6 horas diárias letivas), a luz natural que entra pelas janelas fornece parte considerável da iluminação exigida por norma (500 lux nas carteiras); o sistema automatizado ajusta a potência das lâmpadas para uma média de apenas 35% de sua capacidade máxima (140 W). Nas 2 horas restantes do final da tarde, com menor claridade externa, as lâmpadas operam a 80% (320 W). No sistema convencional antigo, as lâmpadas ficavam acesas em 100% (400 W) durante todas as 8 horas diárias ininterruptamente. Em um mês de 20 dias letivos, qual é a economia de energia elétrica em kWh proporcionada pela integração da luz natural automatizada em relação ao sistema convencional?",
        [
            "Economia mensal de 34,4 kWh nessa sala de aula (uma redução expressiva de 53,75% no consumo elétrico de iluminação).",
            "Economia mensal de 3,44 kWh.",
            "Economia mensal de 344 kWh.",
            "O consumo aumenta em 20 kWh devido ao gasto eletrônico dos sensores de fotocélula.",
            "A economia é nula porque o olho humano não percebe variações no brilho das luminárias."
        ],
        "A",
        "Consumo mensal no sistema convencional antigo sem dimerização: Horas de uso mensal = 8 h/dia × 20 dias = 160 horas. Consumo convencional = (400 W × 160 h) / 1.000 = 64 kWh/mês.",
        "Consumo mensal no sistema com aproveitamento de luz natural e apuração do saldo: Consumo nas 6 h com 35% de potência (140 W): E₁ = (140 W × 6 h/dia × 20 dias) / 1.000 = 16,8 kWh. Consumo nas 2 h com 80% de potência (320 W): E₂ = (320 W × 2 h/dia × 20 dias) / 1.000 = 12,8 kWh. Consumo total inteligente = 16,8 + 12,8 = 29,6 kWh/mês. Energia economizada: 64,0 kWh - 29,6 kWh = 34,4 kWh/mês poupados (redução de 34,4 / 64 = 53,75%), comprovando o tremendo impacto da integração entre luz natural e eletrônica de controle."
    ),
    (
        "Os aparelhos de ar-condicionado de alta eficiência utilizam compressores herméticos de velocidade variável (Inverter) acionados por motores de corrente contínua sem escovas com ímãs permanentes de terras raras (motores BLDC). Em contraste com compressores convencionais acionados por motores de indução monofásicos de gaiola de esquilo que ligam e desligam ciclicamente (On/Off), o compressor Inverter:",
        [
            "Elimina os picos violentos de corrente de partida (Inrush current) na inicialização do motor e ajusta continuamente a rotação mecânica para balancear com precisão a carga térmica instantânea, mantendo o ciclo frigorífico em regime termodinâmico quase permanente com mínima perda de exergia.",
            "Funciona sem fluido refrigerante utilizando pastilhas químicas de absorção de calor por ácido sulfúrico.",
            "Inverte a fiação elétrica da tomada residencial gerando eletricidade que anula a conta de luz da casa.",
            "Desliga o ventilador externo para impedir que o ar quente da rua entre na serpentina.",
            "Aumenta a rotação do motor em dez vezes quando a temperatura da sala atinge o valor programado."
        ],
        "A",
        "Análise das perdas dinâmicas no sistema On/Off: Cada partida de motor de indução convencional gera picos de corrente de 5 a 7 vezes a corrente nominal, sobreaquecendo enrolamentos e provocando desperdício térmico transitório antes de estabilizar a pressão de sucção/descarga.",
        "Vantagens termodinâmicas e eletromecânicas da tecnologia Inverter: Motores BLDC possuem rendimento elétrico superior a 90% (ausência de perdas no rotor por corrente induzida); modulando a frequência eletrônica, o compressor desacelera suavemente quando o ambiente resfria, operando em cargas parciais com maior área efetiva de troca de calor nos trocadores, o que eleva substancialmente o COP real e a vida útil do equipamento."
    ),
    (
        "No campo da economia da energia, o 'Efeito Rebound' (ou Paradoxo de Jevons) descreve um fenômeno socioeconômico em que ganhos de eficiência tecnológica na utilização de um recurso nem sempre se traduzem na redução proporcional de seu consumo total. Qual exemplo prático cotidiano ilustra fielmente a manifestação desse efeito no uso doméstico da eletricidade?",
        [
            "Uma família substitui um ar-condicionado antigo e ineficiente por um modelo moderno com Selo Procel Classe A+++ que consome 40% menos energia; contudo, sentindo-se autorizada pela economia técnica do novo aparelho, passa a mantê-lo ligado durante 16 horas diárias em vez das 6 horas habituais, resultando em um consumo final de eletricidade igual ou superior ao original.",
            "Um morador desliga a geladeira durante o inverno e passa a guardar seus alimentos em uma caixa de isopor com gelo seco.",
            "A substituição de lâmpadas incandescentes por LED faz com que as novas lâmpadas queimem instantaneamente no primeiro dia.",
            "Uma prefeitura proíbe a circulação de pedestres em praças públicas para economizar a energia dos postes de luz.",
            "O aumento da eficiência das turbinas eólicas paralisa a rotação dos geradores em dias de tempestade."
        ],
        "A",
        "Compreensão do conceito do Paradoxo de Jevons / Efeito Rebound: O aumento da eficiência reduz o custo marginal do serviço energético (fica mais barato manter o quarto refrigerado).",
        "Análise comportamental do efeito: Como consequência psicológica e econômica, os usuários tendem a expandir o tempo de uso, a intensidade ou a quantidade de equipamentos utilizados (comprando um segundo aparelho de ar para outro cômodo, por exemplo). Por essa razão, a eficiência tecnológica precisa ser obrigatoriamente acompanhada de educação ambiental, conscientização cidadã e políticas tarifárias para que a economia de energia se concretize de fato no sistema macroeconômico."
    ),
    (
        "Em um campus comunitário de educação profissional, um projeto de extensão instala uma microrede (Microgrid) com sistema solar fotovoltaico de 10 kWp acoplado a um inversor híbrido inteligente. O sistema gera 1.200 kWh médios por mês. A escola funciona durante o dia, consumindo instantaneamente 800 kWh da energia gerada diretamente nos painéis (autoconsumo solar direto), e exporta o excedente diurno de 400 kWh para a rede da distribuidora pública sob o regime de compensação de créditos (Net Metering). Sob a ótica sistêmica da eficiência da matriz elétrica nacional, por que o autoconsumo direto local é energeticamente mais eficiente do que gerar em grandes usinas distantes e transportar a energia por linhas de alta tensão?",
        [
            "Porque a energia gerada no próprio telhado é consumida a poucos metros das cargas, eliminando integralmente as perdas técnicas de transmissão e distribuição por Efeito Joule nos cabos e transformadores das redes públicas (que no Brasil giram historicamente em torno de 12% a 15% de toda a energia gerada).",
            "Porque os elétrons solares que viajam por fios municipais perdem velocidade e chegam fracos nas tomadas escolares.",
            "Porque a concessionária de energia cobra taxa de pedágio rodoviário por cada elétron que passa pelos postes de rua.",
            "Porque a microrede fotovoltaica resfria os cabos de alta tensão da cidade evitando que os postes derretam.",
            "Porque a geração no telhado da escola impede a ocorrência de chuvas de granizo na região metropolitana."
        ],
        "A",
        "Compreensão das perdas técnicas no Sistema Elétrico de Potência (SEP): Quando a eletricidade é gerada a centenas de quilômetros em usinas hidrelétricas ou térmicas remotas, uma parcela expressiva (de 8% a 16%) se dissipa sob a forma de calor nos cabos de transmissão, subestações elevadoras e transformadores de distribuição da rede.",
        "Vantagem termodinâmica da Geração Distribuída (GD): Ao produzir a energia exatamente no local onde ela será utilizada (no teto da escola durante o horário de aulas), a distância de percurso é nula; isso evita as perdas ôhmicas de transporte, alivia o carregamento dos transformadores da distribuidora e posterga a necessidade de queima de combustíveis fósseis para cobrir perdas no sistema nacional."
    ),
    (
        "Um laboratório escolar de informática com 40 computadores modernos conectados à rede elétrica apresenta queima recorrente de fusíveis e aquecimento anormal no condutor neutro do quadro de distribuição, mesmo sem haver sobrecarga aparente de corrente nos disjuntores das fases. Um técnico em eletrotécnica realiza uma medição com analisador de energia e detecta uma Distorção Harmônica Total de Corrente (THDi) de 42%, provocada pelas fontes de alimentação chaveadas dos computadores (cargas não lineares). Como a presença de altas taxas de harmônicos afeta a eficiência energética da instalação e qual é a medida corretiva recomendada?",
        [
            "As correntes harmônicas de alta frequência circulam pela fiação gerando perdas adicionais por Efeito Joule e aquecimento parasita nos transformadores e condutores neutros sem realizar trabalho útil; a solução técnica envolve o uso de filtros de harmônicos (passivos ou ativos) e a especificação de fontes de computadores com Correção de Fator de Potência ativo (PFC ativo).",
            "Os harmônicos aceleram a velocidade da internet Wi-Fi aumentando a potência útil dos computadores.",
            "A distorção harmônica é um fenômeno sonoro que pode ser resolvido borrifando água nas caixas de som das máquinas.",
            "A solução técnica é desconectar o fio terra e deixar todos os gabinetes metálicos energizados na sala.",
            "Os harmônicos decorrem da poeira nos teclados e desaparecem após a limpeza das mesas com pano úmido."
        ],
        "A",
        "Conceituação de cargas não lineares e harmônicos: Fontes chaveadas de computadores e drivers de LED drenam corrente da rede em pulsos abruptos em vez de ondas senoidais puras, gerando frequências múltiplas da fundamental (3ª ordem - 180 Hz, 5ª ordem - 300 Hz, etc.).",
        "Impacto na eficiência e medidas de correção: Em sistemas trifásicos, as harmônicas de terceira ordem (e seus múltiplos) somam-se aritmeticamente no condutor neutro em vez de se anularem, gerando sobreaquecimento severo, perdas magnéticas no núcleo dos transformadores e queda na qualidade da energia. A adoção de fontes eficientes com circuito PFC ativo (Fator de Potência próximo a 0,98 e THDi < 10%) e filtros atenua esses distúrbios, restaurando o alto rendimento elétrico da instalação."
    ),
    (
        "Uma comunidade escolar engajada decide estruturar o seu 'Plano Diretor de Eficiência Energética e Sustentabilidade Escolar' (PDEESE), integrando todas as dimensões da vida institucional ao longo do ano letivo. Para que esse plano seja metodologicamente robusto, sustentável no longo prazo e pedagogicamente transformador, ele deve obrigatoriamente articular:",
        [
            "Uma governança multidisciplinar que una a gestão administrativa (aquisição de equipamentos com Selo Procel e contratos tarifários adequados), a manutenção predial (retrofit de luminárias, manutenção de vedações e circuitos), projetos curriculares investigativos nas aulas de Ciências e a mobilização cidadã participativa de toda a comunidade escolar e famílias.",
            "A proibição do uso de qualquer tecnologia digital na escola e o retorno ao uso de lamparinas a óleo de baleia.",
            "A terceirização de todas as decisões escolares para uma empresa privada internacional sem participação da comunidade.",
            "O desligamento de todos os computadores, bebedouros e refrigeradores durante os doze meses do ano letivo.",
            "A aplicação de punições financeiras e expulsão de estudantes que esquecerem lâmpadas acesas na sala."
        ],
        "A",
        "Princípios de gestão integrada da sustentabilidade em instituições de ensino: A eficiência energética não é apenas uma questão de engenharia mecânica ou troca de lâmpadas, mas uma prática educativa holística.",
        "Validação da governança participativa: O sucesso duradouro de um plano escolar requer o alinhamento entre as decisões de compra da diretoria (equipamentos classe A), o cuidado da manutenção (eliminação de desperdícios físicos), o protagonismo estudantil (projetos de auditoria e monitoramento nas aulas de Ciências alinhados à BNCC) e a extensão para os lares dos alunos, gerando impacto multiplicador concreto na sociedade."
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
        
        if etapa2:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis[:20])

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-05-eficiencia-energetica-sustentabilidade/ebooks/ef08ci05-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Uso consciente de energia elétrica"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI05"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-05-eficiencia-energetica-sustentabilidade/ebooks/ef08ci05.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "eficiência energética"')
    linhas.append('  - "Selo Procel"')
    linhas.append('  - "Etiqueta ENCE"')
    linhas.append('  - "Inmetro"')
    linhas.append('  - "consumo consciente"')
    linhas.append('  - "auditoria energética"')
    linhas.append('  - "sustentabilidade"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Lei nº 10.295/2001 (Política Nacional de Conservação e Uso Racional de Energia); Relatório de Resultados Procel (Eletrobras, 2023); Programa Brasileiro de Etiquetagem (Inmetro, 2022); Energia, Meio Ambiente e Desenvolvimento (Goldemberg & Lucon, 2012)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Eficiência Energética e Sustentabilidade (EF08CI05)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI05 | dificuldade: basico | objeto: Uso consciente de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI05 | dificuldade: intermediario | objeto: Uso consciente de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI05 | dificuldade: dificil | objeto: Uso consciente de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Lei nº 10.295, de 17 de outubro de 2001. Dispõe sobre a Política Nacional de Conservação e Uso Racional de Energia. Diário Oficial da União, Brasília, DF, 2001.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- ELETROBRAS. Programa Nacional de Conservação de Energia Elétrica: Relatório de Resultados Procel 2023. Rio de Janeiro: Eletrobras/Procel, 2023.")
    linhas.append("- GOLDEMBERG, José; LUCON, Oswaldo. Energia, Meio Ambiente e Desenvolvimento. 3. ed. São Paulo: Edusp, 2012.")
    linhas.append("- INMETRO. Instituto Nacional de Metrologia, Qualidade e Tecnologia. Programa Brasileiro de Etiquetagem (PBE). Rio de Janeiro: Inmetro, 2022.\n")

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
