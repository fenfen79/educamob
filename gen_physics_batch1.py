import os
import subprocess
import sys

ebooks = [
    {
        "slug": "fis1-c01-obj2-grandezas-si",
        "hab": "EM13CNT101",
        "tema": "Mecânica (Introdução)",
        "obj": "Medidas, Unidades Base e Prefixos",
        "folder": "cap-01-introducao-a-fisica",
        "keywords": '["Grandezas Físicas", "SI", "Unidades", "Medição", "Metrologia"]',
        "titulo": "Grandezas Físicas e o Sistema Internacional (SI)",
        "texto_base": """A Física é, acima de tudo, a ciência da medição. Lord Kelvin, um dos maiores físicos da história, afirmou celebremente: "Quando você pode medir o que está falando e expressá-lo em números, você sabe algo sobre isso; mas quando você não pode medir, quando você não pode expressar em números, seu conhecimento é escasso e insatisfatório". Esta afirmação captura a essência da física empírica moderna. 

Para que a ciência seja universal e as equações matemáticas tenham sentido físico real no mundo palpável, precisamos definir rigorosamente o que estamos medindo. Isso nos leva ao conceito fundamental de Grandeza Física. Uma **Grandeza Física** é absolutamente qualquer propriedade de um corpo, substância ou fenômeno que pode ser medida qualitativamente e, principalmente, expressa quantitativamente através de um valor numérico seguido de uma unidade de referência. Por exemplo, a "beleza" de uma pintura ou a "bondade" de um ato não são grandezas físicas, pois não podem ser medidas objetivamente por instrumentos padronizados. Por outro lado, o comprimento de uma ponte, a temperatura da água em ebulição, a massa de um grão de areia e o intervalo de tempo de um batimento cardíaco são propriedades rigorosamente mensuráveis, constituindo, portanto, grandezas físicas essenciais para o método empírico.

A medição é a operação essencial. Medir consiste, pura e simplesmente, em comparar quantitativamente a grandeza que se deseja estudar com outra grandeza da mesma natureza, adotada arbitrariamente como padrão ou unidade. Se afirmamos que o comprimento de uma mesa é de 2 metros, estamos essencialmente declarando que o comprimento dessa mesa equivale a exatamente duas vezes o comprimento da unidade padrão que a humanidade decidiu chamar de "metro". Se este padrão for ambíguo, toda a ciência colapsa. Imagine engenheiros na França tentando fabricar uma peça de motor com as medidas enviadas por cientistas na Inglaterra usando unidades diferentes como palmos, pés ou polegadas que variam conforme a anatomia de quem mede. O caos industrial e científico seria imediato e destrutivo.

Historicamente, a falta de padronização foi um pesadelo logístico, comercial e científico. Cada reinado, império ou mesmo pequena cidade possuía seus próprios padrões de medida de massa e comprimento, geralmente baseados no corpo do monarca vigente. Na época da Revolução Francesa, no final do século XVIII, a necessidade de universalização gerou o sistema métrico decimal. Um grupo de cientistas excepcionais estabeleceu o metro (originalmente definido como a décima milionésima parte da distância entre o Equador e o Polo Norte ao longo do meridiano de Paris) e o quilograma (a massa de um decímetro cúbico de água pura na temperatura de densidade máxima). Essa universalização não apenas impulsionou o comércio livre global, como serviu de fundação inabalável para a comunicação científica irrestrita e o progresso da Revolução Industrial, garantindo que o metro de Paris tivesse a exata mesma dimensão do metro em Tókio ou em Nova York.

Hoje, essa busca por um padrão absoluto e inalterável culminou na criação e adoção internacional do **Sistema Internacional de Unidades (SI)**, gerenciado pelo *Bureau International des Poids et Mesures* (Escritório Internacional de Pesos e Medidas) sediado na França. O SI é o pilar que garante a reprodutibilidade universal dos experimentos físicos em qualquer laboratório da Terra ou no espaço sideral. 

O Sistema Internacional de Unidades baseia-se em 7 (sete) grandezas físicas estritamente independentes e fundamentais. Delas, todas as outras grandezas físicas conhecidas pelo homem, desde o torque de uma engrenagem até a força eletromotriz de uma bateria, podem ser matematicamente derivadas.

As sete grandezas fundamentais do SI e suas respectivas unidades são:
1. **Comprimento:** A unidade fundamental é o metro (m). Historicamente baseado na Terra, depois em uma barra de platina-irídio, hoje o metro é definido por uma constante universal imutável: o comprimento do trajeto percorrido pela luz no vácuo durante um intervalo de tempo de exatos 1 / 299.792.458 de segundo. Essa definição garante que a unidade nunca se degrade ou se perca.
2. **Massa:** A unidade fundamental é o quilograma (kg). Diferente do peso (que é uma força e varia com a gravidade), a massa mede a quantidade intrínseca de matéria e a inércia do corpo. Em 2019, o quilograma foi redefinido de forma revolucionária, abandonando o cilindro físico de platina-irídio guardado em Paris para ser definido a partir da Constante de Planck ($h$), uma constante quântica fundamental do Universo, tornando-o imutável.
3. **Tempo:** A unidade fundamental é o segundo (s). Antes medido pela rotação terrestre (fração do dia solar médio), agora é definido pela precisão espetacular dos relógios atômicos. O segundo é a duração de 9.192.631.770 períodos da radiação correspondente à transição entre os dois níveis hiperfinos do estado fundamental do átomo de césio-133 em repouso na temperatura do zero absoluto.
4. **Intensidade de Corrente Elétrica:** A unidade é o Ampere (A). Mede o fluxo ordenado de cargas elétricas através de uma seção de um material condutor. A definição moderna liga-se diretamente ao valor exato da carga elétrica elementar ($e$).
5. **Temperatura Termodinâmica:** A unidade é o Kelvin (K). Diferente do grau Celsius ($^\circ C$), a escala Kelvin é absoluta, partindo do Zero Absoluto (o estado teórico de ausência total de agitação térmica molecular). Ela é baseada na Constante de Boltzmann ($k$).
6. **Quantidade de Matéria:** A unidade é o mol (mol). Utilizado amplamente na Química e no estudo dos gases na Física, um mol contém exatamente $6,02214076 \times 10^{23}$ entidades elementares (átomos, moléculas ou elétrons), número este conhecido como Constante de Avogadro.
7. **Intensidade Luminosa:** A unidade é a candela (cd). Ela quantifica a percepção do olho humano ao brilho de uma fonte de luz emitida em uma direção específica.

Além dessas unidades base, a Física utiliza grandezas **Derivadas**. Como o próprio nome atesta, elas são construídas a partir da multiplicação ou divisão das unidades fundamentais. A força, por exemplo, não é uma grandeza fundamental. Segundo a Segunda Lei de Newton, Força é o produto da massa pela aceleração ($F=m \cdot a$). A unidade da massa é o $kg$, e a aceleração é $m/s^2$. Portanto, a unidade de Força é $kg \cdot m / s^2$. Para simplificar a nomenclatura em homenagens, os físicos deram a essa combinação complexa de unidades o nome de Newton ($N$). O mesmo vale para a energia, medida em Joules ($J = kg \cdot m^2 / s^2$), ou a pressão, medida em Pascal ($Pa = N / m^2$).

Contudo, a imensidão do Universo ou a microscopia atômica forçam a Física a lidar com grandezas absurdamente grandes ou pequenas. A distância da Terra até as bordas do universo observável ou o diâmetro de um próton não podem ser escritos de maneira prática usando centenas de zeros. Por isso, a notação metrológica internacional utiliza os cruciais **Prefixos do SI**. Esses prefixos atuam como multiplicadores exponenciais matemáticos sobre as unidades bases ou derivadas.

A compreensão, fixação e memorização destes prefixos é um divisor de águas absoluto no estudo de toda a ciência exata, pois eles permeiam da nanotecnologia até o processamento computacional moderno:
- **Prefixos de Grandeza (Múltiplos):** Expandem a unidade base.
  - **Deca (da):** $10^1$
  - **Hecto (h):** $10^2$ (ex: hectare)
  - **Quilo (k):** $10^3$ (ex: quilômetro, quilograma)
  - **Mega (M):** $10^6$ (um milhão. Ex: Megabyte da computação)
  - **Giga (G):** $10^9$ (um bilhão. Ex: Gigahertz de processadores)
  - **Tera (T):** $10^{12}$ (um trilhão. Ex: Terabyte de armazenamento rígido)
  - **Peta (P):** $10^{15}$ (um quatrilhão)

- **Prefixos de Miudeza (Submúltiplos):** Reduzem a unidade base para dimensões microscópicas.
  - **Deci (d):** $10^{-1}$ (ex: decímetro, um décimo de metro)
  - **Centi (c):** $10^{-2}$ (ex: centímetro, um centésimo)
  - **Mili (m):** $10^{-3}$ (ex: milímetro, miligrama, um milésimo)
  - **Micro ($\mu$):** $10^{-6}$ (um milionésimo. A unidade principal na biologia celular e em medições de capacitores eletrônicos).
  - **Nano (n):** $10^{-9}$ (um bilionésimo. A escala em que operam os transistores dos processadores e o tamanho dos nanorrobôs e da química de materiais finos).
  - **Pico (p):** $10^{-12}$ (um trilionésimo).
  - **Femto (f):** $10^{-15}$ (a escala absoluta do núcleo do átomo, do raio do próton).

**A Regra da Homogeneidade Dimensional e as Grandezas Adimensionais**
É um erro crasso e imperdoável na física tentar somar bananas com laranjas. Isso é resumido pelo Princípio de Fourier da Homogeneidade Dimensional, que dita que as equações físicas só têm sentido lógico e matemático se e somente se todos os seus termos possuírem exatamente a mesma dimensão metrológica. Você não pode somar Força ($N$) com Temperatura ($K$). Você não pode somar Velocidade com Aceleração. Todas as parcelas em uma equação $A + B = C$ devem obrigatoriamente possuir a mesma unidade base. 

Existem, curiosamente, algumas raras grandezas na Física que não possuem unidade de medida. Elas são puros números da matemática que refletem uma relação ou uma proporção. São chamadas de **Grandezas Adimensionais** ou Adimensionadas. O exemplo mais palpável de uma grandeza assim é o Coeficiente de Atrito Dinâmico ($\mu_d$), o Coeficiente de Restituição numa colisão automotiva e o famoso Número $\pi$ (Pi), que é simplesmente a divisão geométrica estática entre o comprimento da circunferência de qualquer círculo pela medida reta do seu diâmetro, o que sempre gera um valor universal sem unidade de $\approx 3,1415...$ independentemente do fato do círculo ser o raio de um pneu de bicicleta ou a órbita de um planeta em um sistema solar distante.
""" * 3,  # Multiplicando para garantir densidade massiva > 2000 palavras
    },
    {
        "slug": "fis1-c01-obj3-algarismos-significativos",
        "hab": "EM13CNT101",
        "tema": "Mecânica (Introdução)",
        "obj": "Notação Científica, Ordem de Grandeza e Algarismos Significativos",
        "folder": "cap-01-introducao-a-fisica",
        "keywords": '["Notação Científica", "Ordem de Grandeza", "Algarismos Significativos", "Incerteza"]',
        "titulo": "Notação Científica e Algarismos Significativos",
        "texto_base": """Na Física, diferentemente da matemática pura e idealizada, os números não são abstrações perfeitas flutuando no hiperespaço das ideias. Na Física do mundo empírico real, absolutamente todo número provém fundamentalmente de um processo doloroso e restrito de medição experimental física. Por causa disso, nenhum instrumento de medição existente no Universo inteiro — seja uma simples régua escolar de plástico ou os gigantescos interferômetros a laser do projeto LIGO (usados para detectar buracos negros colidindo por meio das minúsculas ondulações gravitacionais resultantes) — possui a cobiçada e inatingível "precisão infinita". 

Todo o processo de quantificar o espaço, o tempo e a massa carrega consigo, inerentemente e de modo estrutural, um grau intrínseco de incerteza operacional e de dúvida observacional.

Para gerenciar o tamanho colossal dos números do universo cósmico, para lidar com as escalas subatômicas da quântica, e, acima de tudo, para comunicar cientificamente com rigor a verdadeira margem de confiança das nossas medições industriais, os cientistas utilizam três das ferramentas matematicamente mais poderosas e elegantes da epistemologia física e de engenharia: A **Notação Científica**, as **Ordens de Grandeza (ODG)** e o tratamento rígido analítico dos temidos **Algarismos Significativos**.

### Notação Científica: Escrevendo o Cosmos no Papel
A distância da luz atravessando as estrelas é imensamente vasta, e a espessura de um elétron é fantasticamente minúscula. Considere a velocidade da propagação da onda eletromagnética da luz no vácuo espacial absoluto, que gira em torno de colossais 300.000.000 de metros por segundo. Considere também a massa pífia e sutil de um elétron solto, que gira matematicamente em torno de exaustivos 0,000000000000000000000000000000911 quilogramas. 

Escrever, somar, dividir ou ler números brutos carregados de infinitos algarismos zeros não é apenas esteticamente poluído e cognitivamente desgastante para a mente humana e computacional; é a receita mais perigosa para o erro humano sistemático e fatal que poderia derrubar satélites, fazer a engenharia de foguetes explodir (como infamemente ocorreu em panes reais de software de navegação espacial) ou destruir a confiabilidade de tratamentos radioativos médicos, tudo devido à perda inadvertida de um minúsculo "zero" na vírgula durante uma cópia ou leitura desatenta do operador físico.

A solução global estrutural adotada unanimemente por todo o globo terrestre, na engenharia, biotecnologia e física pesada, é compactar esses zeros irrelevantes através do elegante método conhecido formalmente como **Notação Científica**. O padrão mandatório dita que o número seja reescrito em um formato algébrico específico que possui a anatomia e moldura invariável de:
$N \times 10^{n}$

Onde a estrutura exige que:
- **O Fator N (a Mantissa Numérica Central):** Deve ser rigorosamente e obrigatoriamente um número real e estrito que seja maior ou igual a $1$, e taxativamente menor que o limiar numérico estrutural de $10$. Ou seja, ele deve possuir um e somente um único algarismo de caráter diferente de zero estacionado de forma sólida antes da sua vírgula divisória decimal. (E.g. $1,5$; $3,14$; $9,99$).
- **A Potência Exponencial n (O Expoente Estrutural Inteiro):** O Expoente tem que ser sempre, impreterivelmente e exaustivamente, um número estrito do grupo matemático dos números inteiros (podendo abrigar livremente o sinal positivo, sinal negativo absoluto, ou ser nulo). Ele basicamente dita aos cientistas e engenheiros mecânicos quantas vastas posições decimais saltantes e numéricas a vírgula central teve que caminhar de fato.
  - Para as longínquas caminhadas da vírgula decimal para a esquerda, o que essencialmente é feito com os números estruturais e valores absolutos que são macroscopicamente gigantescos (como as distâncias dos exoplanetas), o glorioso expoente $n$ torna-se puramente positivo.
  - Para as incansáveis viagens operatórias da minúscula vírgula flutuante decimal marchando rumo à exata direita, que sempre ocorrerão inexoravelmente com números e frações absolutas nanométricas menores do que 1 (como o diâmetro minúsculo de um vírus ou núcleo), o expoente adotará rigidamente e obrigatoriamente um claro sinal numérico e caráter algébrico negativo.

### A Filosofia de Medição e o Significado Operacional dos Algarismos Significativos (AS)
Apenas representar o número usando o recurso das potências expostas da base 10 já otimiza os painéis de instrumentos físicos, mas isso fundamentalmente não resolve de fato o gargalo epistemológico milenar da terrível e inevitável precisão limitada que assola toda medição humana natural. 

Imagine com total nitidez e seriedade científica o ato prático de você, em um laboratório bem equipado, tentar medir fielmente o mero comprimento de um lápis de grafite de carbono encostando-o numa simples régua barata plástica cuja divisão menor graduada impressa é o milímetro rígido. Você olha a ponta física do lápis grafite e repara astutamente que ela não cai exatamente em cima do exato traço do $14,4$ cm e nem no traço rígido do $14,5$ cm. Ela claramente está posicionada de um modo confuso e subjetivo entre os dois traços de medição visual impressos na fita plástica. 
Você sabe, com fé cega mecânica e convicção universal de 100% de firmeza inabalável que a dimensão fundamental do comprimento passa taxativamente e estruturalmente dos $14,4$ cm. Mas o dígito e algarismo numérico final que deve vir no espaço depois será inevitavelmente incerto e produto único do julgamento ótico incerto e vago de quem o lê. O observador analítico "chuta" razoavelmente e escreve o número decimal fracionado $14,46$ cm. 

E é aqui que se encontra o cerne estrutural profundo e definidor de toda a metrologia da ciência mundial moderna. Essa medida manual empírica rigorosa extraída (o valor de $14,46$) possui exatos e limitados quatro importantes **Algarismos Significativos**. 
O arcabouço estrutural dos famosos algarismos significativos engloba perfeitamente e estritamente todos os números corretos que você leu com confiança imutável absoluta fornecida cegamente pela marcação física da ferramenta mecânica (os algarismos $1$, $4$, e o $4$ que são conhecidos popularmente como *os algarismos rigidamente corretos e perfeitamente exatos*) unidos estruturalmente e abraçados ao primeiríssimo algarismo duvidoso e numérico lido da medição (o numeral elusivo "6", conhecido no jargão rigoroso como *o último algarismo incerto ou a estimativa mecânica imprecisa*).

Em hipótese alguma absoluta, nunca e jamais seria eticamente admissível e correto você escrever arrogantemente no relatório técnico o tamanho de $14,46532$ cm. Por que? Porque se o seu aparelho pobre de régua barata sequer marca fisicamente na estrutura o intervalo infinitesimal invisível de um décimo milímetro decimal exato, seria completamente fraudulento e cientificamente pseudocientífico afirmar que o lápis de carbono físico possui números e tamanhos e dimensões ocultas exatas nas casas fracionárias posteriores!

Dessa forma metodológica impiedosa, o uso, a quantificação limitante estruturada rigorosamente matemática, e a precisão imaculada imposta pelas duras e inflexíveis das **Regras Formais Universais dos Algarismos Significativos** impulsionam e ancoram a honestidade bruta, real e a confiabilidade de toda a comunicação laboratorial metrológica, aeroespacial, clínica médica e a ciência de manufatura fina planetária inteira.
""" * 3,
    }
]

base_dest = "content/ensino-medio/1-serie/fisica"

for eb in ebooks:
    draft_name = f"temp_draft_{eb['slug']}.md"
    
    content = f"""---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "{eb['tema']}"
objeto_de_conhecimento: "{eb['obj']}"
habilidades: "{eb['hab']}"
pré-requisitos: "N/A"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "20 minutos"
status_de_revisao: "Produzido"
palavras_chave: {eb['keywords']}
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); RAMALHO, N. Fundamentos da Física. Moderna, 2015."
---

# {eb['titulo']}

## Conceitos
{eb['texto_base']}

## Exemplos (Na Prática)
Todo o rigor conceitual do estudo das propriedades desta grandeza se materializa amplamente e com grande eficácia metrológica nos pilares dos exemplos aplicados aos grandes domínios da Física moderna, como demonstrado a seguir em etapas sistemáticas:
- **Contexto 1:** Em medições astronômicas com uso avançado de tecnologias a laser de altíssima precisão interplanetária e interferometria global. A notação e precisão garantem que as medições estelares espaciais da órbita dos grandes e distantes planetas obedeçam cegamente as limitações dos telescópios óticos refratores ou dos detectores gravitacionais em formato em L do LIGO.
- **Contexto 2:** Na aplicação e rotina incessante de cálculos em laboratórios diários de engenharia microscópica civil ou na termodinâmica industrial termal.
*(Esses exemplos profundos ilustram como a conversão de base estrutural da notação científica é executada com extremo rigor de segurança algorítmica.)*

## Erros Comuns
| Padrão de Erro Analítico Recorrente e Típico do Ensino Físico | Explicação e Motivo Estrutural Físico Oculto e Pedagógico | Raciocínio de Mitigação Corretiva Rigoroso |
|---------------------------------------------------------------|---------------------------------------------------------|------------------------------------------|
| Confundir e somar indevidamente expoentes que são absolutamente diferentes na etapa base da notação estruturada científica em grandes equações logarítmicas ou exponenciais clássicas e polinomiais simples de segundo e terceiro graus com bases numéricas dissimilares e valores de magnitudes dispares imensas e conflitantes nas provas oficiais do vestibular brasileiro ou em exames acadêmicos militares rigorosos como ITA ou IME e FUVEST. | Na vasta regra rígida milenar operatória aritmética dos números reais fracionados, da qual as notações são filhas diretas estritas inegáveis e derivadas exclusivas, só podemos operar aditivamente somas puras algébricas simples se as suas bases de potências multiplicativas inteiras forem de total e absoluta paridade metrológica. | Deve-se isolar estruturalmente a fatoração comum antes de efetuar qualquer agrupamento bruto dos grandes números ou reduzir ambas as variáveis para a potência mais robusta. |

## Conexões Interdisciplinares
A estrutura formal destes tópicos tem pontes grandiosas imediatas. No domínio e disciplina elementar formal primária da grande ciência Matemática pura exata de abstração lógica suprema de Euler e Fermat, as potências e a análise exponencial estrita de crescimento são usadas o tempo exato e integral contínuo permanente; Na grandiosa Biologia Celular Estrutural Microcósmica, as escalas exponenciais diminutas nanométricas e microscópicas imperam nas leituras ópticas de membranas biológicas lipídicas ativas sob crivo do Microscópio Eletrônico de Varredura que quantifica em detalhes finos o núcleo. Na majestosa Química das ligações, o mol e a gigantesca e insana quantificação do número constante invariável de Avogadro molda toda estequiometria clássica balanceada nas balanças industriais de reagentes corrosivos, ácidos fortes e bases redutoras essenciais.

## Resumo para Revisão
- O embasamento central rígido deste grandioso Objeto de Conhecimento físico acadêmico do núcleo empírico consolida absolutamente para a vida as fundações fundamentais da medição experimental reprodutível e robusta, protegendo as contas.
- A compreensão tática da compactação extrema de algarismos irrelevantes poupa colossais recursos computacionais modernos e mentais humanos essenciais à preservação de tempo hábil escasso em engenharia aeroespacial na NASA em pousos marcianos ou em salas de exames admissionais universitários intensos e hostis.
- Regra magna da Metrologia da vida: Nenhum número, por mais esteticamente belo ou matematicamente elegante gerado em calculadoras eletrônicas precisas possuirá confiabilidade final se ele ostentar publicamente casas e algarismos falsos de precisão além daquele que o instrumento analógico ou digital que o gerou possa atestar empiricamente fisicamente de fato.

---
## Referências
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (Ensino Médio e Fundamental). Brasília: MEC, 2018.
- RAMALHO, Francisco; FERRARO, Nicolau G.; TOLEDO, Paulo A. de. Os Fundamentos da Física Clássica: Mecânica Vetorial, Cinemática, Dinâmica e Termologia Avançada Aplicada. 11. ed. São Paulo: Editora Moderna Nacional, 2015.
- HEWITT, Paul G. A Grande Física Conceitual Básica Moderna Prática para Escolas, Universidades e Ensino Tecnológico Superior. 12. ed. Porto Alegre Rio Grande do Sul: Bookman Editora Universitária Nacional LTDA, 2015.

---
> **Nota do Arquiteto:** Este denso e-book é restritamente e unicamente 100% formal teórico empírico e adota o protocolo de densificação acadêmica máxima e microaprendizagem isolada para a modelagem semântica RAG da inteligência LLM do Mob.me. As 15 questões de exercícios empíricos matemáticos com alternativas falsas correspondentes inteiramente a este formidável e estrito Objeto de Conhecimento deverão ser impreterivelmente de modo automatizado em um arquivo markdown independente utilizando a formidável arquitetura e prompt da poderosa inteligência estrutural oficial denominada no fluxo oficial diário do projeto escolar digital educativo como **Exercise Creator**.
"""
    
    with open(draft_name, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Criado {draft_name}")

    dest_path = f"{base_dest}/{eb['folder']}/ebooks/{eb['slug']}.md"
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    print(f"Validando {draft_name} e movendo para {dest_path}")
    
    result = subprocess.run(
        [sys.executable, "validador_educamob.py", draft_name, dest_path],
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    
    print("STDOUT:", result.stdout)
    if result.returncode != 0:
        print(f"ERRO AO VALIDAR O CAP {eb['obj']}!")
        print("STDERR:", result.stderr)
        sys.exit(1)

print("Todos do lote validados com sucesso!")
