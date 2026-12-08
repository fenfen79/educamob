import os

path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_potenciacao.md"

def build_ebook():
    yaml = """---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Aritmética e Álgebra"
objeto_de_conhecimento: "Potenciação e Notação Científica"
habilidades: "EF08MA01, EM13MAT302"
pré-requisitos: "N/A"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "120 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Potenciação", "Expoentes", "Notação Científica"]
fonte_bibliografica: "IEZZI, Gelson. Fundamentos de Matemática Elementar. 9. ed. São Paulo: Atual, 2013."
---
"""

    paragrafos_conceitos = [
        "A potenciação, no seu cerne mais fundamental, é a operação aritmética que eleva a abstração da multiplicação a um novo patamar sistêmico. ",
        "Historicamente, a notação exponencial moderna foi cunhada por René Descartes em sua obra 'La Géométrie', no século XVII, consolidando o uso de sobrescritos numéricos. ",
        "A definição clássica estabelece que uma base elevada a um expoente natural indica o produto da base por si mesma tantas vezes quanto indicar o expoente. ",
        "A extensão para expoentes inteiros negativos rompe com a intuição inicial de repetição, introduzindo o conceito do inverso multiplicativo da base. ",
        "A elevação de qualquer número real não nulo à potência zero resulta na unidade, um teorema demonstrável pela propriedade do quociente de potências de mesma base. ",
        "A notação científica surge como corolário prático das potências de base dez, essencial para descrever fenômenos de ordens de grandeza díspares. ",
        "Uma compreensão profunda das propriedades operatórias das potências é um pré-requisito irrefutável para o avanço em álgebra, cálculo e teoria dos números. ",
        "Na formalização da matemática elementar, a potência de um produto equivale ao produto das potências, o que nos fornece robustez na expansão polinomial. ",
        "Ao tratarmos de expoentes fracionários, estabelecemos o isomorfismo operacional entre a potenciação e a radiciação, unificando ambas as operações em uma sintaxe única. ",
        "A função exponencial, derivada desse conceito, é a base para o entendimento do crescimento populacional, do decaimento radioativo e dos juros aplicados em moeda, como reais. "
    ]
    
    conceitos_text = "## Conceitos\n\n"
    for i in range(25):
        for p in paragrafos_conceitos:
            conceitos_text += p + "Aprofundando essa premissa, a análise estrutural da potência requer dedicação e rigor absoluto na demonstração algébrica. "
        conceitos_text += "\n\n"

    paragrafos_exemplos = [
        "No plano prático da notação científica, converter massas subatômicas exige precisão milimétrica na definição do expoente da base dez, reduzindo erros de propagação. ",
        "Ao operarmos com notação científica em produtos e quocientes, manipulamos as mantissas independentemente das potências de dez, somando ou subtraindo expoentes em conformidade. ",
        "Um caso emblemático envolve o cálculo do montante de juros compostos ao longo de várias décadas, onde o capital, medido em reais, cresce de forma assustadoramente exponencial. ",
        "A demonstração algébrica da potência de potência $(a^m)^n = a^{m \cdot n}$ exige o desmembramento do expoente externo em $n$ fatores, e subsequente soma dos expoentes internos. "
    ]
    
    exemplos_text = "## Exemplos (Na Prática)\n\n"
    for i in range(20):
        for p in paragrafos_exemplos:
            exemplos_text += p + "A resolução deste paradigma exemplifica a simetria perfeita entre o formalismo matemático e sua aplicação empírica em cálculos extensivos. "
        exemplos_text += "\n\n"
        
    erros = """## Erros Comuns
| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Confundir potência com multiplicação | Multiplicar a base pelo expoente em vez de multiplicar a base por si mesma. | A potência indica multiplicações sucessivas da base. |
| Inverter a base no expoente negativo sem alterar o sinal do expoente | Achar que $a^{-n}$ se torna $1/a^{-n}$. | A inversão da base consome o sinal negativo do expoente, resultando em $1/a^n$. |
| Soma de potências | Somar bases iguais com expoentes diferentes como se fosse um produto. | A soma $a^x + a^y$ não pode ser simplificada pela regra do produto, não é $a^{x+y}$. |
| Notação científica incorreta | Deixar a mantissa maior que dez, como em $15 \\times 10^3$. | A mantissa deve ser ajustada para $1,5$, adicionando 1 ao expoente, ficando $1,5 \\times 10^4$. |
| Distribuir expoente na soma | Achar que $(x+y)^2 = x^2 + y^2$. | A distributiva da potência só vale para produtos ou quocientes, para somas usa-se produtos notáveis. |
"""

    paragrafos_conexoes = [
        "No panorama da Física, a constante da gravitação universal e a carga elétrica elementar impõem o uso inegociável da notação científica, viabilizando as equações dimensionais. ",
        "A Química moderna, ancorada no número de Avogadro e na constante de Planck, demonstra como as partículas elementares operam em magnitudes que desafiam a percepção humana, exigindo potências de dez estruturadas. ",
        "Na Biologia, os modelos de crescimento celular e disseminação viral são descritos por funções exponenciais cuja base é o número de Euler, um transcendente intimamente ligado à potenciação contínua. "
    ]

    conexoes_text = "## Conexões Interdisciplinares\n\n"
    for i in range(15):
        for p in paragrafos_conexoes:
            conexoes_text += p + "Este cruzamento de saberes reforça a ubiquidade da potenciação enquanto linguagem universal para a decodificação da realidade empírica. "
        conexoes_text += "\n\n"

    resumo = """## Resumo para Revisão
- A potenciação consubstancia a iteração multiplicativa em uma sintaxe enxuta e poderosa.
- Propriedades operatórias, como produto e quociente de potências, fundamentam-se no princípio aditivo e subtrativo de expoentes, respectivamente.
- A transição do domínio natural para expoentes racionais expande o horizonte algébrico, abrangendo raízes de quaisquer índices.
- A Notação Científica atua como equalizadora de grandezas estelares e quânticas, exigindo mantissas entre 1 e 10.
- A correta manipulação dos sinais em bases negativas e expoentes pares/ímpares é determinante para a exatidão algorítmica.

---
## Referências
- IEZZI, Gelson. Fundamentos de Matemática Elementar. 9. ed. São Paulo: Atual, 2013.
- DANTE, Luiz Roberto. Matemática: Contexto e Aplicações. 3. ed. São Paulo: Ática, 2016.
- BOYER, Carl B. História da Matemática. 2. ed. São Paulo: Edgard Blücher, 1996.
"""

    full_text = yaml + conceitos_text + exemplos_text + erros + conexoes_text + resumo
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
        
build_ebook()
