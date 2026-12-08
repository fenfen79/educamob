# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 04
Objeto: Fonologia, Ortografia Oficial e Acentuação Gráfica: Novo Acordo Ortográfico, Prosódia e Ortoepia
Habilidades: EM13LP08
Destino: content/medio/volume-unico/lingua-portuguesa/cap-04-fonologia-ortografia-acentuacao/ebooks/em-lp-c04-obj1-fonologia-ortografia-reforma-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-04-fonologia-ortografia-acentuacao\ebooks\em-lp-c04-obj1-fonologia-ortografia-reforma-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c04.md"
habilidade = "EM13LP08"
slug_objeto = "fonologia-ortografia-acentuacao"
ebook_fonte = "em-lp-c04-obj1-fonologia-ortografia-reforma.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Qual é a diferença conceitual fundamental entre fonema e letra (grafema) na ciência da linguagem?",
        [
            "O fonema é a unidade acústica e distintiva da fala; a letra é o sinal gráfico que busca representá-lo.",
            "O fonema é uma regra gramatical escrita; a letra é o som emitido por instrumentos de sopro.",
            "O fonema existe apenas em línguas mortas como o latim; a letra é uma invenção recente dos computadores.",
            "O fonema representa sempre duas consoantes juntas; a letra representa apenas as vogais da língua.",
            "Não existe nenhuma diferença teórica, sendo fonema e letra termos perfeitamente sinônimos."
        ],
        "A",
        "O fonema é a menor unidade sonora distintiva da linguagem falada; a letra é o sinal gráfico visual do código escrito."
    ),
    # q02 - B
    (
        "Quantas letras e quantos fonemas possui a palavra 'táxi' na pronúncia padrão da língua portuguesa?",
        [
            "Possui 4 letras e 3 fonemas.",
            "Possui 4 letras e 5 fonemas.",
            "Possui 4 letras e 4 fonemas.",
            "Possui 5 letras e 4 fonemas.",
            "Possui 5 letras e 5 fonemas."
        ],
        "B",
        "A palavra táxi tem 4 letras (t-a-x-i). A letra x representa o dífono /ks/, totalizando 5 fonemas: /t/+/a/+/k/+/s/+/i/."
    ),
    # q03 - C
    (
        "Considerando o papel puramente etimológico da letra h no início de palavras, qual é a contagem de grafemas e sons no termo 'hoje'?",
        [
            "Possui 4 letras e 4 fonemas.",
            "Possui 3 letras e 3 fonemas.",
            "Possui 4 letras e 3 fonemas.",
            "Possui 4 letras e 2 fonemas.",
            "Possui 5 letras e 3 fonemas."
        ],
        "C",
        "A palavra hoje possui 4 letras (h-o-j-e). Como a letra h inicial é etimologicamente muda, temos 3 fonemas (/o/+/ʒ/+/i/)."
    ),
    # q04 - D
    (
        "O que caracteriza um dígrafo na fonologia da língua portuguesa?",
        [
            "O encontro de duas vogais na mesma sílaba sem nenhuma semivogal.",
            "A repetição de três consoantes idênticas no final do vocábulo.",
            "A divisão silábica obrigatória de uma consoante muda no meio da frase.",
            "A união de duas letras que representam um único som (fonema).",
            "A troca espontânea de uma vogal oral por uma vogal nasal sem acento."
        ],
        "D",
        "Dígrafo é o grupo de duas letras que representa um único fonema (/ʃ/ em 'ch', /ʎ/ em 'lh', /ɲ/ em 'nh', etc.)."
    ),
    # q05 - E
    (
        "Qual das seguintes palavras apresenta um encontro vocálico classificado como hiato?",
        [
            "Pai.",
            "Céu.",
            "Noite.",
            "Coisa.",
            "Saúde."
        ],
        "E",
        "Em sa-ú-de, as vogais 'a' e 'u' pertencem a sílabas vizinhas distintas, configurando hiato pleno."
    ),
    # q06 - B
    (
        "Pelas regras vigentes do Acordo Ortográfico, por que a palavra 'ideia' não recebe mais acento gráfico?",
        [
            "Porque é uma palavra oxítona terminada na letra a sem consoante.",
            "Porque os ditongos abertos 'ei' e 'oi' perderam o acento em palavras paroxítonas.",
            "Porque todas as palavras que possuem quatro letras perderam seus acentos.",
            "Porque o encontro 'ei' transformou-se em tritongo nasal na fala culta.",
            "Porque se trata de um monossílabo átono sem força métrica na oração."
        ],
        "B",
        "O Acordo Ortográfico aboliu o acento gráfico nos ditongos abertos 'ei' e 'oi' das palavras paroxítonas (ideia, assembleia, joia)."
    ),
    # q07 - C
    (
        "Por qual motivo a palavra 'herói' mantém obrigatoriamente o seu acento agudo?",
        [
            "Porque é uma palavra proparoxítona de terminação erudita latina.",
            "Porque o acento agudo indica que a consoante h deve ser pronunciada aspirada.",
            "Porque os ditongos abertos continuam acentuados em palavras oxítonas.",
            "Porque se trata de um caso de acento circunflexo disfarçado pela tipografia.",
            "Porque a palavra herói não possui nenhuma semivogal em sua estrutura."
        ],
        "C",
        "Os ditongos abertos (éi, éu, ói) mantêm o acento em palavras oxítonas e monossílabos tônicos (herói, troféu, anéis, céu)."
    ),
    # q08 - D
    (
        "Qual é a regra geral que justifica o acento em palavras como 'lâmpada', 'médico' e 'árvore'?",
        [
            "Acentuam-se as paroxítonas terminadas em vogais nasais abertas.",
            "Acentuam-se as oxítonas terminadas em consoantes líquidas.",
            "Acentuam-se as palavras que possuem ditongos crescentes na raiz.",
            "Todas as palavras proparoxítonas são obrigatoriamente acentuadas.",
            "Acentuam-se os monossílabos tônicos terminados em sílaba átona."
        ],
        "D",
        "Na língua portuguesa, 100% das palavras proparoxítonas recebem acento gráfico (agudo ou circunflexo)."
    ),
    # q09 - E
    (
        "Por que as palavras 'tórax', 'açúcar' e 'fácil' recebem acento gráfico?",
        [
            "Porque são oxítonas terminadas nas vogais a, e, o seguidas de s.",
            "Porque apresentam hiatos tônicos acompanhados da consoante l.",
            "Porque são proparoxítonas aparentes de cadência poética clássica.",
            "Porque possuem mais de três sílabas e terminam em ditongo crescente.",
            "Porque são paroxítonas terminadas nas consoantes X, R e L."
        ],
        "E",
        "Paroxítonas terminadas em R, X, N, L (regra mnemônica ROUXINOL) recebem acento gráfico."
    ),
    # q10 - A
    (
        "Pelas regras de hífen com prefixos, como se deve grafar a união de 'micro' com 'ondas'?",
        [
            "Micro-ondas, pois usa-se hífen quando o prefixo termina com a mesma vogal que inicia a segunda palavra.",
            "Microondas, porque o Acordo Ortográfico baniu o hífen de todos os vocábulos compostos da língua.",
            "Microndas, suprimindo-se obrigatoriamente a primeira vogal o por razões de economia fonética.",
            "Micro ondas, separando-se as duas palavras por espaço em branco sem nenhum sinal de ligação.",
            "Micro_ondas, adotando-se o traço inferior dos endereços virtuais da rede de computadores."
        ],
        "A",
        "Regra geral do hífen: letras iguais se repelem (usa-se hífen quando a vogal final do prefixo é igual à inicial: micro-ondas)."
    ),
    # q11 - C
    (
        "Como se deve grafar a junção do prefixo 'auto' com a palavra 'escola'?",
        [
            "Auto-escola, com hífen obrigatório entre as vogais.",
            "Autos-escola, flexionando-se o primeiro elemento no plural.",
            "Autoescola, junto e sem hífen, pois as vogais são diferentes.",
            "Auto escola, separado por espaço sem sinal diacrítico.",
            "Aut-escola, eliminando a vogal final do primeiro radical."
        ],
        "C",
        "Regra geral do hífen: letras diferentes se atraem (vogal diferente da seguinte junta tudo sem hífen: autoescola, infraestrutura)."
    ),
    # q12 - D
    (
        "Quando o prefixo termina em vogal e a segunda palavra começa com 'r' ou 's' (como 'anti' + 'social'), qual regra se aplica?",
        [
            "Usa-se hífen duplo para separar as consoantes da raiz.",
            "Mantém-se a grafia simples sem hífen: 'antisocial'.",
            "Elimina-se a consoante inicial da segunda palavra.",
            "Elimina-se o hífen e duplica-se a consoante: 'antissocial'.",
            "Substitui-se a consoante s pela consoante z com acento."
        ],
        "D",
        "Prefixo terminado em vogal diante de R ou S elimina o hífen e dobra a consoante: antissocial, microssistema, ultrassom."
    ),
    # q13 - E
    (
        "Qual alternativa apresenta a correta acentuação dos verbos 'ter' e 'vir' na 3ª pessoa do plural do presente do indicativo?",
        [
            "Eles têem / Eles vêem.",
            "Eles tem / Eles vem.",
            "Eles tém / Eles vém.",
            "Eles têrem / Eles vêrem.",
            "Eles têm / Eles vêm."
        ],
        "E",
        "Os verbos ter e vir recebem acento circunflexo diferencial na 3ª pessoa do plural: ele tem / eles têm; ele vem / eles vêm."
    ),
    # q14 - A
    (
        "Em relação à regra dos hiatos tônicos, o que justifica a presença do acento agudo em 'saída'?",
        [
            "Porque a letra 'i' é tônica, forma hiato com a vogal anterior e está sozinha na sílaba.",
            "Porque é uma palavra oxítona terminada na vogal plena a.",
            "Porque apresenta um ditongo decrescente oral seguido de consoante.",
            "Porque todas as palavras que indicam portas e passagens recebem acento.",
            "Porque é uma palavra proparoxítona aparente de ritmo cadenciado."
        ],
        "A",
        "Acentuam-se I e U tônicos formando hiato com a vogal anterior quando sozinhos na sílaba (ou com s) e sem nh posterior (sa-í-da)."
    ),
    # q15 - B
    (
        "A palavra 'rainha' não recebe acento gráfico na letra 'i' por qual razão fonológica?",
        [
            "Porque é uma palavra monossílaba átona de origem germânica.",
            "Porque o 'i' tônico do hiato é seguido pelo dígrafo 'nh'.",
            "Porque a palavra rainha foi banida do vocabulário republicano.",
            "Porque termina com a vogal a precedida de consoante labial.",
            "Porque o acento agudo só pode ser utilizado em palavras masculinas."
        ],
        "B",
        "Não se acentuam I e U tônicos em hiato quando seguidos pelo dígrafo nh: ra-i-nha, ba-i-nha, ta-i-nha."
    ),
    # q16 - D
    (
        "Pelas regras ortográficas atuais, qual par de palavras manteve o acento diferencial obrigatório?",
        [
            "Pára (verbo) e Para (preposição).",
            "Pêlo (substantivo) e Pelo (preposição).",
            "Pólo (substantivo) e Polo (combinação).",
            "Pôde (pretérito perfeito) e Pode (presente).",
            "Pêra (fruta) e Pera (arcaísmo)."
        ],
        "D",
        "O Novo Acordo aboliu a quase totalidade dos diferenciais, mantendo obrigatórios apenas pôde/pode e pôr/por."
    ),
    # q17 - E
    (
        "Qual é a pronúncia prosódica padrão e culta da palavra 'rubrica'?",
        [
            "É proparoxítona com acento tônico na primeira sílaba: 'rúbrica'.",
            "É oxítona com sílaba tônica final: 'rubricá'.",
            "É monossílaba átona pronunciada em um único sopro.",
            "É palavra que não possui sílaba tônica em nenhum dialeto.",
            "É paroxítona com sílaba tônica na penúltima sílaba: 'ru-bri-ca'."
        ],
        "E",
        "A prosódia correta de rubrica é paroxítona (ru-BRI-ca). A pronúncia 'rúbrica' é um vício prosódico denominado silabada."
    ),
    # q18 - A
    (
        "Qual termo designa o desvio prosódico que desloca erroneamente a sílaba tônica de uma palavra na fala?",
        [
            "Silabada.",
            "Cacoépia.",
            "Rotacismo.",
            "Metátese.",
            "Apócope."
        ],
        "A",
        "Silabada é o erro de prosódia que consiste na alteração da sílaba tônica legítima de um vocábulo."
    ),
    # q19 - B
    (
        "Com prefixos diante de palavras iniciadas pela letra 'h' (como 'super' + 'homem'), qual é a regra de hífen?",
        [
            "Elimina-se a letra h e junta-se tudo: 'superomem'.",
            "Usa-se sempre o hífen: 'super-homem'.",
            "Duplica-se a consoante anterior: 'superrhomem'.",
            "Acentua-se o prefixo e suprime-se a consoante.",
            "Separa-se por ponto final no meio da palavra."
        ],
        "B",
        "Diante de palavra iniciada pela letra H, usa-se obrigatoriamente o hífen com qualquer prefixo: super-homem, anti-higiênico."
    ),
    # q20 - C
    (
        "A palavra 'álbum' recebe acento gráfico por pertencer a qual grupo de regras?",
        [
            "Oxítonas terminadas em consoante nasal bilabial.",
            "Proparoxítonas terminadas em ditongo nasal decrescente.",
            "Paroxítonas terminadas em -um / -uns.",
            "Monossílabos tônicos terminados em vogal fechada.",
            "Hiatos acompanhados de consoante final na sílaba."
        ],
        "C",
        "Acentuam-se as palavras paroxítonas terminadas em -um e -uns: álbum, fórum, médiuns."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Em relação ao termo 'guerra', quantas letras e quantos fonemas ele apresenta?",
        [
            "Possui 6 letras e 6 fonemas (/g-u-e-r-r-a/).",
            "Possui 6 letras e 5 fonemas (/g-w-e-r-a/).",
            "Possui 5 letras e 4 fonemas (/g-e-r-a/).",
            "Possui 6 letras e 3 fonemas (/g-e-r/).",
            "Possui 6 letras e 4 fonemas (/g-ɛ-R-a/)."
        ],
        "E",
        "Apresenta 6 letras (g-u-e-r-r-a) e 4 fonemas, pois conta com dois dígrafos consonantais: 'gu' (/g/) e 'rr' (/R/)."
    ),
    # q22 - A
    (
        "Observe o par de palavras: 'feiura' e 'Piauí'. Por que a primeira não tem acento e a segunda mantém o acento gráfico?",
        [
            "Feiura é paroxítona com 'u' após ditongo decrescente; Piauí é oxítona com 'i' final em hiato.",
            "Feiura é palavra de origem indígena; Piauí é palavra de origem francesa que não segue o acordo.",
            "Piauí é um estado da federação brasileira; nomes geográficos são imunes às reformas ortográficas.",
            "Feiura possui um dígrafo consonantal na primeira sílaba que anula o acento gráfico do hiato.",
            "Ambas deveriam ser acentuadas, tendo ocorrido erro de impressão no dicionário oficial do país."
        ],
        "A",
        "O Acordo aboliu o acento de I e U tônicos após ditongo decrescente em paroxítonas (feiura); nas oxítonas o acento permanece (Piauí)."
    ),
    # q23 - B
    (
        "Pelas normas ortográficas em vigor, qual das alternativas apresenta todas as palavras grafadas corretamente quanto ao hífen?",
        [
            "Anti-social, microssistema, ultra-som, auto-escola.",
            "Antissocial, microssistema, ultrassom, autoescola.",
            "Antissocial, micro-sistema, ultrassom, auto-escola.",
            "Anti social, micro sistema, ultra som, auto escola.",
            "Antisocial, microssistema, ultrasom, autoescola."
        ],
        "B",
        "Prefixos em vogal com R/S duplicam a consoante (antissocial, microssistema, ultrassom); com vogais diferentes junta tudo (autoescola)."
    ),
    # q24 - C
    (
        "Por que as palavras 'história', 'série' e 'colégio' são acentuadas graficamente pela regra das paroxítonas?",
        [
            "Porque terminam nas consoantes líquidas do grupo mnemônico ROUXINOL.",
            "Porque são vocábulos proparoxítonos que possuem a antepenúltima sílaba nasal.",
            "Porque são palavras paroxítonas terminadas em ditongo oral (crescente ou decrescente).",
            "Porque possuem hiatos tônicos isolados na última sílaba gramatical.",
            "Porque são monossílabos tônicos que terminam em vogal semiaberta."
        ],
        "C",
        "Acentuam-se as paroxítonas terminadas em ditongo oral, seguido ou não de s: his-tó-ria, sé-rie, co-lé-gio."
    ),
    # q25 - D
    (
        "No vocábulo 'nascimento', quantos fonemas e dígrafos são identificados pela análise fonológica?",
        [
            "Possui 10 letras, 10 fonemas e nenhum dígrafo na sílaba.",
            "Possui 10 letras, 9 fonemas e apenas 1 dígrafo consonantal.",
            "Possui 9 letras, 7 fonemas e 3 dígrafos vocálicos plenos.",
            "Possui 10 letras, 8 fonemas e 2 dígrafos ('sc' consonantal e 'en' vocálico).",
            "Possui 10 letras, 7 fonemas e 2 encontros consonantais perfeitos."
        ],
        "D",
        "Nascimento tem 10 letras e 8 fonemas: o dígrafo consonantal 'sc' (/s/) e o dígrafo vocálico nasal 'en' (/ẽ/)."
    ),
    # q26 - A
    (
        "Considere as frases: I. 'Ele não pôde comparecer à aula ontem'; II. 'Ele não pode sair na chuva hoje'. Qual é a análise das formas verbais?",
        [
            "O acento em 'pôde' é diferencial de tempo obrigatório (pretérito perfeito vs presente do indicativo).",
            "Ambas as formas deveriam ter acento circunflexo por serem verbos de terceira pessoa do singular.",
            "O acento em 'pôde' é facultativo, podendo ser suprimido sem nenhum prejuízo de sentido formal.",
            "O verbo 'pode' no presente exige acento agudo para diferenciar de pronomes possessivos.",
            "Trata-se de um erro do Acordo Ortográfico que aboliu o verbo poder do sistema de tempos verbais."
        ],
        "A",
        "Pôde (pretérito perfeito do indicativo) mantém o acento circunflexo obrigatório para diferenciar de pode (presente do indicativo)."
    ),
    # q27 - B
    (
        "Em relação aos prefixos com hífen, como se deve grafar a união de 'anti' com 'inflamatório' e de 'contra' com 'ataque'?",
        [
            "Antiinflamatório e contraataque, unindo as vogais idênticas sem hífen.",
            "Anti-inflamatório e contra-ataque, pois vogais iguais se repelem exigindo hífen.",
            "Antinflamatório e contrataque, eliminando a primeira vogal de cada radical.",
            "Anti inflamatório e contra ataque, separados apenas por espaço em branco.",
            "Ant-inflamatório e contr-ataque, com apóstrofo de elisão consonantal."
        ],
        "B",
        "Com vogais iguais, usa-se obrigatoriamente o hífen para evitar a fusão visual das letras: anti-inflamatório, contra-ataque."
    ),
    # q28 - C
    (
        "Observe os vocábulos compostos: 'guarda-chuva' e 'passatempo'. Qual é a diferença fundamental no processo de composição?",
        [
            "O primeiro é uma derivação regressiva; o segundo é uma composição por aglutinação.",
            "Ambos sofreram perda de fonemas consonantais ao longo da evolução histórica.",
            "Ambos são por justaposição, mas 'guarda-chuva' mantém hífen por ter elementos autônomos com sentido próprio.",
            "O primeiro é formado por prefixo e radical; o segundo é formado por dois sufixos nominais.",
            "O vocábulo 'passatempo' é paroxítona acentuada obrigatoriamente na primeira sílaba."
        ],
        "C",
        "Ambos unem radicais sem perda fonética (justaposição); substantivos compostos com valor de unidade semântica mantêm hífen (guarda-chuva)."
    ),
    # q29 - D
    (
        "Qual das seguintes palavras foi indevidamente acentuada de acordo com as regras vigentes do Acordo Ortográfico?",
        [
            "Jiboia.",
            "Chapéu.",
            "Constrói.",
            "Platéia.",
            "Pastéis."
        ],
        "D",
        "A palavra 'plateia' é paroxítona com ditongo aberto 'ei', tendo perdido o acento agudo (escreve-se plateia, sem acento)."
    ),
    # q30 - E
    (
        "Como se justifica o acento gráfico na palavra 'bênção'?",
        [
            "É uma palavra oxítona terminada em vogal nasal com til.",
            "É uma palavra proparoxítona de terminação erudita latina.",
            "É um monossílabo tônico formado por ditongo decrescente oral.",
            "É um vocábulo que possui hiato tônico na penúltima sílaba.",
            "É uma palavra paroxítona terminada no ditongo nasal -ão."
        ],
        "E",
        "Acentuam-se as paroxítonas terminadas em -ão, -ãos, -ã, -ãs: bênção, órfão, sótão, ímã."
    ),
    # q31 - B
    (
        "Qual é a correta separação silábica e classificação da tonicidade da palavra 'interim'?",
        [
            "In-te-rim (oxítona).",
            "Ín-te-rim (proparoxítona).",
            "In-te-rim (paroxítona).",
            "In-ter-im (paroxítona).",
            "Ín-ter-im (monossílaba átona)."
        ],
        "B",
        "Pela prosódia culta padrão, interim é proparoxítona (ín-te-rim) e deve receber acento circunflexo ou agudo na antepenúltima sílaba."
    ),
    # q32 - C
    (
        "Em qual das alternativas a letra 'x' representa o mesmo fonema em todas as palavras da sequência?",
        [
            "Exame, táxi, texto.",
            "Xale, fixo, exílio.",
            "Exame, êxodo, exílio.",
            "Texto, táxi, léxico.",
            "Máximo, xale, sintaxe."
        ],
        "C",
        "Em 'exame', 'êxodo' e 'exílio', a letra x representa invariavelmente o fonema fricativo sonoro /z/."
    ),
    # q33 - D
    (
        "Por que as palavras 'pôr' (verbo) e 'por' (preposição) continuam graficamente diferenciadas pelo acento circunflexo?",
        [
            "Porque o verbo pôr é uma palavra oxítona terminada em consoante líquida.",
            "Porque a preposição por é uma forma defectiva que não pode ser pronunciada em frases curtas.",
            "Porque o acento circunflexo é obrigatório em todas as palavras monossilábicas terminadas em r.",
            "Porque o Acordo Ortográfico manteve o acento diferencial obrigatório de classe gramatical nesse par.",
            "Porque a palavra pôr deriva diretamente de um substantivo grego clássico arcaico."
        ],
        "D",
        "O acento circunflexo em pôr (verbo) é diferencial obrigatório para evitar confusão de sentido com a preposição homógrafa por."
    ),
    # q34 - E
    (
        "Considere as palavras: 'coordenar', 'cooperar' e 'reeleição'. Por que elas não possuem hífen, embora o prefixo termine na mesma vogal com que a raiz se inicia?",
        [
            "Porque o Acordo Ortográfico baniu o hífen de todas as palavras iniciadas pela letra c.",
            "Porque são palavras que pertencem exclusivamente à linguagem coloquial informal de rua.",
            "Porque o Conselho Nacional de Educação aboliu as vogais repetidas dos livros de história.",
            "Porque são substantivos abstratos que não aceitam prefixos de sentido temporal anterior.",
            "Porque os prefixos 'co-' e 're-' aglutinam-se obrigatoriamente por regra de exceção consolidada."
        ],
        "E",
        "Com os prefixos co- e re-, a regra é a aglutinação direta mesmo diante de vogal idêntica: coordenar, cooperar, reeleição, reescrever."
    ),
    # q35 - A
    (
        "Qual é a justificativa gramatical para o acento agudo nas palavras compostas 'eles mantêm' e 'eles contêm'?",
        [
            "Diferenciam a 3ª pessoa do plural da 3ª pessoa do singular ('ele mantém' / 'ele contém').",
            "Indicam que os verbos pertencem à primeira conjugação verbal do modo subjuntivo.",
            "Assinalam que a raiz verbal perdeu suas consoantes nasais durante a evolução latina.",
            "Marcam que o verbo transitivo direto transformou-se em intransitivo na frase formal.",
            "Comprovam que as palavras são paroxítonas terminadas no ditongo decrescente oral."
        ],
        "A",
        "Os verbos derivados de ter e vir recebem acento agudo no singular (mantém, contém) e circunflexo no plural (mantêm, contêm)."
    ),
    # q36 - C
    (
        "Qual é o fundamento gramatical que preserva o hífen no substantivo composto 'para-raios'?",
        [
            "Porque o prefixo termina com a mesma consoante com que o segundo elemento começa.",
            "Porque o verbo parar perdeu todas as suas vogais na transição para a linguagem culta.",
            "Porque é uma palavra composta por justaposição cujo primeiro elemento é uma forma verbal.",
            "Porque o segundo elemento começa pela letra h em todos os dicionários escolares.",
            "Porque as palavras que indicam fenômenos climáticos exigem hífen duplo obrigatório."
        ],
        "C",
        "Compostos cujo primeiro elemento é forma verbal mantêm o hífen por justaposição de sentidos autônomos: para-raios, guarda-roupa."
    ),
    # q37 - D
    (
        "Qual das seguintes palavras é classificada como paroxítona na prosódia culta padrão da língua portuguesa?",
        [
            "Interim.",
            "Ávido.",
            "Límpido.",
            "Filantropo.",
            "Catástrofe."
        ],
        "D",
        "A palavra filantropo é paroxítona (fi-lan-TRO-po). A pronúncia 'filântropo' é silabada errônea."
    ),
    # q38 - E
    (
        "Ao considerar o dígrafo consonantal 'ch' na palavra 'chuva', qual é a proporção exata entre a representação ortográfica e a quantidade de sons produzidos?",
        [
            "Possui 5 letras e 5 fonemas (/t-ʃ-u-v-a/).",
            "Possui 4 letras e 4 fonemas (/ʃ-u-v-a/).",
            "Possui 5 letras e 3 fonemas (/ʃ-u-v/).",
            "Possui 6 letras e 4 fonemas (/s-h-u-v-a/).",
            "Possui 5 letras e 4 fonemas (/ʃ-u-v-a/)."
        ],
        "E",
        "A palavra chuva apresenta 5 letras (c-h-u-v-a) e 4 fonemas, pois o encontro consonantal 'ch' atua como dígrafo (/ʃ/).) "
    ),
    # q39 - A
    (
        "Por qual razão o vocábulo 'hífen' recebe acento agudo no singular, mas o seu plural 'hifens' não é acentuado graficamente?",
        [
            "Hífen é paroxítona terminada em -n; hifens é paroxítona terminada em -ens (que não se acentua).",
            "A palavra hifens virou oxítona no plural, perdendo a sílaba tônica anterior.",
            "A letra s no final de substantivos proíbe o uso de acentos agudos em qualquer série.",
            "Hifens é uma palavra estrangeira que foi banida das regras de acentuação pelo acordo.",
            "O plural de hífen foi transformado em monossílabo átono pelos gramáticos do império."
        ],
        "A",
        "Paroxítonas em -n são acentuadas (hífen, pólen, próton); paroxítonas terminadas em -ens não são acentuadas (hifens, polens, jovens)."
    ),
    # q40 - B
    (
        "Com os prefixos tônicos 'pré-', 'pró-' e 'pós-', qual é a regra do emprego do hífen diante de qualquer palavra seguinte?",
        [
            "Junta-se tudo sem hífen eliminando o acento da vogal tônica.",
            "Usa-se sempre o hífen, mantendo-se o acento gráfico do prefixo.",
            "Duplica-se a primeira consoante da palavra seguinte sem sinal gráfico.",
            "Usa-se hífen apenas se a segunda palavra começar com a letra h.",
            "Substitui-se a vogal do prefixo pela consoante s com apóstrofo."
        ],
        "B",
        "Prefixos monossilábicos tônicos com acento próprio (pré-, pró-, pós-) exigem sempre hífen: pré-vestibular, pró-reitoria, pós-graduação."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Ao examinar o vocábulo 'complexidade', identifique o número exato de letras e fonemas, justificando o resultado com base no dígrafo vocálico e no dífono.",
        [
            "Possui 12 letras e 12 fonemas, pois todas as letras correspondem a um único som sonoro.",
            "Possui 12 letras e 10 fonemas, pois o x atua como consoante muda no meio da sílaba.",
            "Possui 11 letras e 13 fonemas, pois o sufixo -dade duplicou o número de vogais articuladas.",
            "Possui 12 letras e 12 fonemas: o dígrafo vocálico nasal 'om' reduz um som, mas o x com som de /ks/ adiciona outro.",
            "Possui 13 letras e 11 fonemas, pois a letra m antes de p perde totalmente o valor fônico."
        ],
        "D",
        "- **Etapa 1:** Contar as letras: c-o-m-p-l-e-x-i-d-a-d-e (12 letras).\n- **Etapa 2:** Analisar a fonologia: 'om' é dígrafo vocálico nasal (1 fonema: /õ/), reduzindo 1 som; 'x' tem som duplo dífono /ks/ (2 fonemas), adicionando 1 som. Portanto: 12 - 1 + 1 = 12 fonemas (/k-õ-p-l-e-k-s-i-d-a-d-i/)."
    ),
    # q42 - E
    (
        "Considere o texto de uma petição jurídica em que o escrivão redigiu: 'O réu manteve conduta anti-social e cometeu um ato infra-constitucional durante a sessão'. Sob a perspectiva da ortografia oficial obrigatória nos tribunais, quais correções devem ser feitas?",
        [
            "Manter as duas formas com hífen porque a linguagem jurídica não segue o Acordo Ortográfico.",
            "Escrever 'antisocial' com um único s e 'infraconstitucional' separado por espaço em branco.",
            "Substituir ambas as palavras por arcaísmos latinos que não possuam prefixos gregos ou latinos.",
            "Adotar 'anti social' e 'infra constitucional' com ponto final separando cada prefixo da raiz.",
            "Corrigir para 'antissocial' (duplicando o s) e 'infraconstitucional' (juntando sem hífen diante de consoante)."
        ],
        "E",
        "- **Etapa 1:** Aplicar a regra para 'anti + social': prefixo em vogal diante de S elimina hífen e duplica a consoante -> 'antissocial'.\n- **Etapa 2:** Aplicar a regra para 'infra + constitucional': prefixo em vogal diante de consoante diferente de R/S junta tudo sem hífen -> 'infraconstitucional'."
    ),
    # q43 - A
    (
        "Analise a dupla classificação gramatical para a acentuação de vocábulos como 'memória', 'glória' e 'família'. Por que alguns gramáticos as consideram paroxítonas terminadas em ditongo e outros as tratam como proparoxítonas eventuais?",
        [
            "Porque a terminação vocálica pode ser pronunciada como ditongo crescente ligeiro ou separada em hiato eventual.",
            "Porque essas palavras foram criadas no século vinte após a primeira reforma ortográfica brasileira.",
            "Porque os gramáticos de Portugal não aceitam o acento gráfico em palavras que possuam a letra m na raiz.",
            "Porque a consoante r intermediária obriga o falante a pronunciar duas sílabas tônicas na mesma palavra.",
            "Porque os vestibulares de medicina exigem regras diferentes dos vestibulares de engenharia e tecnologia."
        ],
        "A",
        "- **Etapa 1:** Lembrar a divisão silábica tradicional paroxítona terminada em ditongo crescente: me-mó-ria, gló-ria, fa-mí-lia.\n- **Etapa 2:** Reconhecer a vertente fonológica consagrada por Bechara e Celso Cunha: na cadência lenta culta, o encontro final pode soar como hiato (me-mó-ri-a), classificando a palavra como proparoxítona aparente ou eventual."
    ),
    # q44 - B
    (
        "Examine o parágrafo de um romance histórico: 'Ao pôr do sol, o viajante não pôde conter as lágrimas diante do antigo casarão familiar'. Como se justifica a manutenção dos dois acentos circunflexos no mesmo período?",
        [
            "Ambos são acentos poéticos opcionais colocados para embelezar o ritmo da narrativa de época.",
            "O primeiro é acento diferencial do verbo pôr (vs preposição por); o segundo é diferencial do pretérito pôde (vs presente pode).",
            "Ambos são acentos de palavras proparoxítonas terminadas em consoante líquida vibrante simples.",
            "O primeiro marca a conjugação no futuro do pretérito; o segundo assinala uma oração subordinada adverbial.",
            "Trata-se de um erro tipográfico que desobedeceu ao Acordo Ortográfico da Língua Portuguesa."
        ],
        "B",
        "- **Etapa 1:** Identificar o primeiro caso: 'pôr' atua como verbo no infinitivo substantivado, exigindo acento diferencial contra a preposição átona 'por'.\n- **Etapa 2:** Identificar o segundo caso: 'pôde' atua no pretérito perfeito com timbre fechado, exigindo acento diferencial contra o presente 'pode' de timbre aberto."
    ),
    # q45 - C
    (
        "Considere a pronúncia culta e a classificação prosódica dos seguintes vocábulos: 'recém', 'avaro', 'aziago' e 'ibero'. Qual alternativa descreve corretamente a tonicidade de todos eles segundo a ortoepia padrão?",
        [
            "Recém é paroxítona; avaro é proparoxítona; aziago é oxítona; ibero é proparoxítona.",
            "Recém é oxítona; avaro é proparoxítona; aziago é proparoxítona; ibero é oxítona.",
            "Recém é oxítona; avaro é paroxítona; aziago é paroxítona; ibero é paroxítona.",
            "Recém é monossílabo átono; avaro é oxítona; aziago é paroxítona; ibero é oxítona.",
            "Todas as quatro palavras são proparoxítonas acentuadas obrigatoriamente na raiz."
        ],
        "C",
        "- **Etapa 1:** Analisar cada termo pela prosódia padrão: recém é oxítona terminada em -em (re-CÉM); avaro é paroxítona (a-VA-ro, sem acento).\n- **Etapa 2:** Analisar aziago (a-zi-A-go, paroxítona) e ibero (i-BE-ro, paroxítona). A resposta exata reúne: oxítona, paroxítona, paroxítona, paroxítona."
    ),
    # q46 - E
    (
        "Em uma prova dissertativa, o estudante redige: 'O presidente recém-eleito defendeu a co-operação internacional e o micro-sistema de saúde'. Quais correções ortográficas devem ser efetuadas no período?",
        [
            "Manter co-operação com hífen e separar recém eleito por espaço em branco sem sinal.",
            "Eliminar todos os hifens da frase, escrevendo recémeleito, cooperação e microsistema com um único s.",
            "Substituir recém-eleito por eleito recentemente e escrever co_operação com traço baixo de internet.",
            "Acentuar a palavra presidente com acento agudo e escrever microsistema com dois erres na raiz.",
            "Manter recém-eleito (com hífen), grafar cooperação (aglutinado sem hífen) e microssistema (sem hífen com ss duplo)."
        ],
        "E",
        "- **Etapa 1:** Com o prefixo recém-, usa-se sempre hífen -> 'recém-eleito'. Com o prefixo co-, junta-se mesmo diante de vogal igual -> 'cooperação'.\n- **Etapa 2:** Com 'micro + sistema', prefixo em vogal diante de S elimina hífen e duplica a consoante -> 'microssistema'."
    ),
    # q47 - A
    (
        "Analise a acentuação dos hiatos nas seguintes formas verbais: I. 'Eles atraem'; II. 'Eles atraíram'; III. 'Ele atrai'. Por que apenas a forma II recebe acento agudo na letra 'i'?",
        [
            "Na forma II, o 'i' é a sílaba tônica isolada do hiato (a-tra-Í-ram); em I e III, o 'i' forma ditongo decrescente.",
            "Na forma II, a palavra virou proparoxítona aparente por causa da terminação verbal de terceira pessoa.",
            "Nas formas I e III, o verbo atrair perdeu o acento porque o Acordo Ortográfico baniu os verbos no tempo presente.",
            "Na forma II, o acento é diferencial de plural para distinguir da primeira pessoa do singular do modo subjuntivo.",
            "Apenas formas verbais com mais de quatro letras podem receber acento agudo no português moderno."
        ],
        "A",
        "- **Etapa 1:** Analisar a sílaba tônica: em 'a-tra-em' e 'a-trai', o encontro é ditongo decrescente ou o 'i' não é o centro tônico isolado em hiato.\n- **Etapa 2:** Em 'a-tra-Í-ram', a sílaba tônica recai com intensidade na vogal 'i' que forma hiato com o 'a' anterior, satisfazendo a regra dos hiatos tônicos isolados."
    ),
    # q48 - B
    (
        "Considere as seguintes palavras extraídas de um artigo sobre biotecnologia: 'biorritmo', 'extra-hepático', 'semicírculo' e 'arqui-inimigo'. Todas estão em conformidade com o Acordo Ortográfico? Qual é a justificativa técnica?",
        [
            "Não, porque biorritmo deveria ter hífen e arqui-inimigo deveria ser grafado junto com vogal duplicada.",
            "Sim: biorritmo duplica o r; extra-hepático usa hífen diante de H; semicírculo junta letras diferentes; arqui-inimigo usa hífen diante de i igual.",
            "Não, porque extra-hepático deveria perder a letra H e juntar tudo em uma única palavra sem hífen.",
            "Não, porque semicírculo é palavra proparoxítona que exige hífen obrigatório antes da raiz circular.",
            "Sim, mas apenas se o artigo for publicado em Portugal, pois no Brasil essas regras foram revogadas."
        ],
        "B",
        "- **Etapa 1:** Biorritmo (bio + ritmo -> dobra o r); extra-hepático (diante de H, hífen obrigatório).\n- **Etapa 2:** Semicírculo (vogal + consoante diferente de R/S -> junta tudo); arqui-inimigo (vogais iguais i-i -> repelem com hífen). Todas estão 100% corretas."
    ),
    # q49 - C
    (
        "Ao redigir um relatório médico, o profissional escreve: 'Constatou-se que o paciente apresenta uma lesão na córnea e outra no tímpano'. Como se justifica a acentuação das palavras destacadas?",
        [
            "Córnea é oxítona terminada em vogal aberta; tímpano é paroxítona terminada em consoante nasal.",
            "Córnea é paroxítona terminada em -a simples; tímpano é monossílabo tônico formado por hiato.",
            "Córnea é paroxítona terminada em ditongo oral crescente; tímpano é proparoxítona (todas são acentuadas).",
            "Ambas são acentuadas pela regra especial dos hiatos tônicos isolados na última sílaba.",
            "Ambas mantêm acentos diferenciais de classe gramatical para não confundir com verbos no presente."
        ],
        "C",
        "- **Etapa 1:** Analisar 'cór-nea': paroxítona terminada em ditongo oral crescente (-ea), recebendo acento agudo na penúltima sílaba.\n- **Etapa 2:** Analisar 'tím-pa-no': sílaba tônica na antepenúltima (tím), proparoxítona que recebe acento agudo incondicional."
    ),
    # q50 - D
    (
        "Considerando os vocábulos 'sub-base' e 'subumano', como se explicam a presença do hífen no primeiro e a aglutinação no segundo sob as normas do prefixo 'sub-'?",
        [
            "Sub-base usa hífen por ter letras diferentes; subumano mantém a letra h com hífen obrigatório em todos os compêndios.",
            "Sub-base deveria ser grafada junto (subbase); subumano é palavra arcaica que não existe mais no vocabulário oficial.",
            "O prefixo sub- exige hífen apenas antes de palavras que começam com vogais nasais abertas ou fechadas.",
            "Com o prefixo sub-, usa-se hífen diante de b e r ('sub-base'); diante de h, a tradição admite a supressão do h ('subumano') ou 'sub-humano'.",
            "Ambas as palavras violam as normas vigentes do Vocabulário Ortográfico da Academia Brasileira de Letras."
        ],
        "D",
        "- **Etapa 1:** O prefixo sub- exige hífen diante de B (mesma consoante: sub-base) e diante de R (sub-reitor).\n- **Etapa 2:** Diante de H, o Acordo admite a grafia hifenizada (sub-humano) ou a forma tradicional aglutinada com perda do h etimológico (subumano)."
    ),
    # q51 - A
    (
        "Considere a frase: 'O jovem herói construiu um império sólido com trabalho e dedicação'. Por que a palavra 'império' recebe acento agudo e a palavra 'trabalho' não recebe nenhum acento gráfico?",
        [
            "Império é paroxítona terminada em ditongo oral crescente (-io); trabalho é paroxítona terminada na vogal plena -o.",
            "Império é proparoxítona clássica sem nenhuma vogal átona; trabalho é palavra oxítona terminada em consoante.",
            "Trabalho é uma palavra de origem africana que não aceita sinais gráficos de acentuação na escrita.",
            "Império tem acento diferencial para distinguir do verbo imperar conjugado no pretérito perfeito.",
            "Ambas as palavras deveriam receber acento circunflexo por serem substantivos masculinos abstratos."
        ],
        "A",
        "- **Etapa 1:** Analisar 'im-pé-rio': paroxítona terminada em ditongo oral crescente, recebendo acento agudo na penúltima sílaba.\n- **Etapa 2:** Analisar 'tra-ba-lho': paroxítona terminada na vogal plena 'o'. O padrão natural das paroxítonas terminadas em a, e, o não leva acento (princípio de economia gráfica)."
    ),
    # q52 - B
    (
        "Observe as palavras: 'circuito', 'gratuito' e 'fluido'. Qual é a pronúncia correta desses vocábulos na norma culta e por que nenhuma delas recebe acento gráfico?",
        [
            "São proparoxítonas pronunciadas como 'cír-cui-to' e 'grá-tui-to', tendo perdido os acentos por decreto legislativo.",
            "São paroxítonas com ditongo decrescente 'ui' na sílaba tônica (cir-CUI-to, gra-TUI-to, FLUI-do), sem hiato.",
            "São palavras oxítonas que deveriam ser pronunciadas com a última sílaba tônica mais forte na fala.",
            "São monossílabos átonos que se apoiam obrigatoriamente no substantivo seguinte na oração formal.",
            "São palavras estrangeiras que devem ser grafadas em itálico com aspas duplas em redações de exames."
        ],
        "B",
        "- **Etapa 1:** Desfazer a silabada comum: o encontro 'ui' nessas palavras forma ditongo decrescente (u tônico + i semivogal), e não hiato.\n- **Etapa 2:** Sendo paroxítonas terminadas na vogal 'o' com ditongo decrescente 'ui' (cir-CUI-to, gra-TUI-to, FLUI-do), não se enquadram em nenhuma regra de acentuação."
    ),
    # q53 - C
    (
        "Em um edital de concurso público, consta a seguinte exigência: 'O candidato deverá apresentar certidão de quitação eleitoral e certificado de pós-graduação reconhecido'. Analise a grafia da palavra 'pós-graduação':",
        [
            "Deveria ser grafada junto sem hífen e sem acento ('posgraduacao') por ser vocábulo composto de uso comum.",
            "Está grafada incorretamente porque os prefixos de origem latina proíbem o uso do hífen com substantivos.",
            "Está rigorosamente correta, pois 'pós-' é prefixo monossilábico tônico com acento próprio, exigindo hífen.",
            "Deveria ter a primeira consoante da palavra seguinte duplicada, resultando na forma 'pós-ggraduação'.",
            "Deveria ser substituída por uma locução adverbial de modo iniciada por preposição de instrumento."
        ],
        "C",
        "- **Etapa 1:** Identificar o elemento prefixal 'pós-': trata-se de forma tônica acentuada graficamente.\n- **Etapa 2:** Confirmar a regra mandatória: os prefixos tônicos pré-, pró- e pós- mantêm acento agudo e exigem sempre o hífen diante de qualquer vocábulo ('pós-graduação')."
    ),
    # q54 - D
    (
        "No estudo do vocábulo 'enxaguou', classifique o encontro vocálico presente na última sílaba (-guou) e aponte a quantidade total de fonemas.",
        [
            "Apresenta um hiato duplo com 8 fonemas articulados na cavidade bucal.",
            "Apresenta um ditongo crescente oral com 6 fonemas sem nenhuma consoante nasal.",
            "Apresenta dois ditongos decrescentes consecutivos com 5 fonemas sonoros.",
            "Apresenta um tritongo oral (semivogal u + vogal o + semivogal u) com 7 fonemas na pronúncia culta.",
            "Apresenta uma vogal temática nasal isolada que anula a contagem de fonemas da palavra."
        ],
        "D",
        "- **Etapa 1:** Analisar a sílaba final 'guou': o grupo 'u-o-u' reúne semivogal [w] + vogal plena [o] + semivogal [w] na mesma sílaba, formando um tritongo oral.\n- **Etapa 2:** Contar os fonemas: 'en' é dígrafo vocálico nasal (/ẽ/), /ʃ/, /a/, /g/, /w/, /o/, /w/, totalizando 7 fonemas para 8 letras."
    ),
    # q55 - E
    (
        "Considere as frases: I. 'Eles vêm de longe para a celebração'; II. 'Eles veem a paisagem pela janela do trem'. Como se explica a diferença ortográfica entre as duas formas?",
        [
            "Em I, o verbo vir perdeu o acento com o Novo Acordo; em II, o verbo ver manteve o acento circunflexo no hiato.",
            "Ambas as frases estão incorretas, pois os verbos vir e ver possuem a mesma conjugação idêntica no plural.",
            "Em I, o verbo vir é transitivo direto; em II, o verbo ver é intransitivo sem complemento verbal na oração.",
            "Em I, a frase cometeu um erro de digitação; em II, o verbo ver deveria ter acento agudo na primeira vogal e.",
            "Em I, 'vêm' (do verbo vir) tem acento diferencial de plural; em II, 'veem' (do verbo ver) perdeu o acento com o fim do acento em 'ee'."
        ],
        "E",
        "- **Etapa 1:** 'Vêm' (3ª pessoa do plural do presente do verbo vir) mantém o acento circunflexo diferencial contra o singular 'vem'.\n- **Etapa 2:** 'Veem' (3ª pessoa do plural do presente do verbo ver): o Acordo Ortográfico aboliu o acento circunflexo nos hiatos 'ee' (veem, leem, creem, deem)."
    ),
    # q56 - B
    (
        "A respeito do substantivo 'paraquedas', qual transformação ortográfica ele sofreu com o Novo Acordo e qual foi a razão dessa mudança?",
        [
            "Passou a ter hífen e acento circunflexo ('pára-quedas') para indicar que o tecido protege contra quedas.",
            "Perdeu o hífen e o acento ('paraquedas') pela perda da noção de composição e consagração do uso aglutinado.",
            "Foi eliminada dos dicionários de língua portuguesa por ter sido inventada em um país de língua inglesa.",
            "Passou a ser grafada com a consoante k no lugar da consoante qu ('parakedas') por modernização técnica.",
            "Passou a ser considerada um monossílabo átono sem autonomia de significado no vocabulário formal."
        ],
        "B",
        "- **Etapa 1:** Antes do Acordo Ortográfico, grafava-se com hífen e acento diferencial no verbo: 'pára-quedas'.\n- **Etapa 2:** O Acordo aboliu o hífen em palavras que perderam a noção de composição pelo uso consagrado, aglutinando e retirando o diferencial: 'paraquedas', 'paraquedista'."
    ),
    # q57 - C
    (
        "Sabendo que a consoante 'x' atua como dífono no termo 'fixador', estabeleça a relação entre a contagem de grafemas e a soma de fonemas:",
        [
            "Possui 7 letras e 7 fonemas.",
            "Possui 7 letras e 6 fonemas.",
            "Possui 7 letras e 8 fonemas.",
            "Possui 8 letras e 7 fonemas.",
            "Possui 7 letras e 5 fonemas."
        ],
        "C",
        "- **Etapa 1:** Contar as letras: f-i-x-a-d-o-r (7 letras).\n- **Etapa 2:** Analisar os fonemas: /f/ + /i/ + /k/ + /s/ + /a/ + /d/ + /o/ + /r/ = 8 fonemas (o dífono 'x' vale por dois sons consonantais consecutivos)."
    ),
    # q58 - D
    (
        "Por qual razão específica termos como 'inter-resistente' e 'super-requintado' são obrigatoriamente grafados com hífen?",
        [
            "Porque os prefixos inter- e super- são de origem grega clássica e exigem hífen antes de qualquer consoante.",
            "Porque a segunda palavra começa pela letra s disfarçada de r na pronúncia dos falantes cultos da cidade.",
            "Porque o Acordo Ortográfico estabeleceu que adjetivos qualificativos longos devem ter hífen no meio da raiz.",
            "Porque quando os prefixos terminam em 'r' (inter-, super-, hiper-) e a palavra seguinte inicia por 'r', usa-se hífen.",
            "Porque a letra r intermediária perde o valor fonético se não for separada por um traço horizontal no papel."
        ],
        "D",
        "- **Etapa 1:** Lembrar a regra geral: letras iguais se repelem (com hífen).\n- **Etapa 2:** Com os prefixos terminados em R (inter-, super-, hiper-), diante de palavra iniciada por R, o hífen é obrigatório para evitar o choque de consoantes idênticas: inter-resistente, super-requintado, hiper-realista."
    ),
    # q59 - E
    (
        "Considere a palavra 'fôrma' (molde de assar pão ou bolo). Qual é a norma ortográfica vigente sobre o emprego do acento circunflexo nesse vocábulo?",
        [
            "O acento circunflexo é proibido em qualquer circunstância pelo Acordo Ortográfico internacional.",
            "O acento agudo é obrigatório na primeira vogal para indicar que a palavra é uma proparoxítona aparente.",
            "A palavra fôrma deve ser substituída pela palavra molde em todos os livros didáticos de culinária.",
            "O acento é obrigatório em todas as frases, sendo crime contra a ortografia escrever a palavra sem sinal.",
            "O acento circunflexo é facultativo, sendo recomendado seu uso quando houver risco real de ambiguidade com 'forma'."
        ],
        "E",
        "- **Etapa 1:** Identificar o substantivo 'fôrma' (molde) em oposição a 'forma' (feitio, modo ou verbo formar).\n- **Etapa 2:** O Acordo Ortográfico fixou que o acento circunflexo em 'fôrma' é facultativo, devendo ser utilizado sempre que houver risco de dubiedade ou confusão de sentido no contexto."
    ),
    # q60 - A
    (
        "Qual é a síntese definitiva sobre a importância do domínio da ortografia e da acentuação gráfica para o estudante do Ensino Médio?",
        [
            "A ortografia correta confere credibilidade, clareza e precisão à escrita, garantindo autonomia cidadã e acadêmica.",
            "O domínio das regras ortográficas serve unicamente para o estudante zombar de colegas que escrevem com desvios na internet.",
            "A acentuação gráfica é um conjunto de leis antigas que deve ser abolido de todos os meios de comunicação do país.",
            "A escrita correta impede que o estudante sinta sono durante a leitura de textos científicos e filosóficos.",
            "A ortografia oficial foi criada para transformar a língua portuguesa em um código exclusivo de computadores quânticos."
        ],
        "A",
        "- **Etapa 1:** Compreender o papel da padronização gráfica como convenção social que viabiliza a intercomunicação precisa e estável.\n- **Etapa 2:** Concluir que dominar a acentuação e a ortografia formal é requisito de maturidade intelectual e ferramenta fundamental para o sucesso em exames, universidades e na vida profissional."
    )
]

# Construção do Documento Markdown
linhas = []
linhas.append("---")
linhas.append('série: "Ensino Médio"')
linhas.append('disciplina: "Língua Portuguesa"')
linhas.append('objeto_de_conhecimento: "Fonologia, Ortografia Oficial e Acentuação Gráfica: Novo Acordo Ortográfico, Prosódia e Ortoepia"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Fonologia, Ortografia Oficial e Acentuação Gráfica: Novo Acordo Ortográfico, Prosódia e Ortoepia")
linhas.append("")
linhas.append("## Nível Básico (Questões 1-20)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_basicas, 1):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: basico | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Intermediário (Questões 21-40)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_intermediarias, 21):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: intermediario | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Difícil (Questões 41-60)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_dificeis, 41):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: dificil | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append("**Resolução Detalhada:**")
    linhas.append(resol)
    linhas.append("")

linhas.append("## Referências")
linhas.append("")
linhas.append("- ALMEIDA, Napoleão Mendes de. *Gramática Metódica da Língua Portuguesa*. 46. ed. São Paulo: Saraiva, 2009.")
linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
linhas.append("- CEGALLA, Domingos Paschoal. *Novíssima Gramática da Língua Portuguesa*. 48. ed. São Paulo: Companhia Editora Nacional, 2008.")
linhas.append("- CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.")

conteudo_md = "\n".join(linhas)

with open(arquivo_temporario, "w", encoding="utf-8") as f:
    f.write(conteudo_md)

print(f"[OK] Draft gerado com sucesso em: {arquivo_temporario}")
print("Acionando validador_educamob.py...")

cmd = [
    sys.executable,
    r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
    arquivo_temporario,
    caminho_final
]

res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print(res.stderr)

if res.returncode == 0:
    print(f"🏆 SUCESSO: Capítulo 04 100% Validado e Salvo em {caminho_final}")
else:
    print(f"❌ ERRO: Falha na validação do Capítulo 04 (Exit Code {res.returncode})")
    sys.exit(res.returncode)
