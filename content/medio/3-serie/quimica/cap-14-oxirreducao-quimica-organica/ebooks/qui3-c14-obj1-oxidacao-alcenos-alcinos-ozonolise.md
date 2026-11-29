---
série: "3ª Série"
disciplina: "Química"
unidade_temática: "Oxi-redução na Química Orgânica"
objeto_de_conhecimento: "Oxidação Branda, Oxidação Enérgica e Ozonólise de Hidrocarbonetos Insaturados"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Alcenos, Alcinos e Cálculo de NOX (qui3-c02-obj2-alcenos-alcadienos-alcinos.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Oxi-redução Orgânica", "Cálculo de NOX do Carbono", "Oxidação Branda de Baeyer", "Oxidação Enérgica", "Ozonólise", "Glicóis Vicinais", "Determinação Estrutural de Insaturações", "Clivagem Oxidativa"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Orgânica (Volume 3). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; SOLOMONS, T. W. Graham; FRYHLE, Craig B. Química Orgânica. LTC, 2012; BRUICE, Paula Y. Química Orgânica. Pearson, 2006."
---

# Oxidação Branda, Oxidação Enérgica e Ozonólise de Hidrocarbonetos Insaturados

## Conceitos

### 1. O Conceito de Oxi-redução e Cálculo do NOX do Carbono Orgânico
Em química orgânica, o estado de oxidação do átomo de carbono é altamente variável, oscilando continuamente de **$-4$** (no metano, $\text{CH}_4$) até **$+4$** (no dióxido de carbono, $\text{CO}_2$). 

Diferentemente da química inorgânica (onde se calcula um NOX médio global para um elemento), na química orgânica **cada átomo de carbono individual da cadeia possui seu próprio Número de Oxidação (NOX)**, determinado pela eletronegatividade dos átomos diretamente a ele conectados:
* Ligação entre átomos de Carbono ($\text{C}-\text{C}, \text{C}=\text{C}, \text{C}\equiv\text{C}$): Como a diferença de eletronegatividade é nula ($\Delta\chi = 0$), a contribuição é **zero ($0$)**.
* Ligação com Hidrogênio ($\text{C}-\text{H}$): O carbono ($\chi = 2,55$) é mais eletronegativo que o hidrogênio ($\chi = 2,20$). Cada ligação com $\text{H}$ atribui a contribuição de **$-1$** para o carbono.
* Ligação com Heteroátomos mais eletronegativos ($\text{C}-\text{O}, \text{C}-\text{N}, \text{C}-\text{Cl}, \text{C}-\text{Br}$): O heteroátomo drena densidade eletrônica. Cada ligação simples com o heteroátomo atribui **$+1$** ao carbono (uma ligação dupla com oxigênio, $\text{C}=\text{O}$, atribui **$+2$**).

#### Definição Operacional Prática em Química Orgânica
* **Oxidação:** Aumento algébrico do NOX do carbono, que macroscòpicamente manifesta-se pelo **ganho de átomos de oxigênio** ou pela **perda de átomos de hidrogênio**.
* **Redução:** Diminuição algébrica do NOX do carbono, manifestando-se pelo **ganho de átomos de hidrogênio** ou pela **perda de átomos de oxigênio**.

---

### 2. Oxidação Branda de Alcenos (Reativo de Baeyer)
A **oxidação branda** realiza-se tratando o alceno com uma solução aquosa diluída de permanganato de potássio ($\text{KMnO}_4 \approx 1\%$) em meio **estritamente neutro ou levemente alcalino (com $\text{Na}_2\text{CO}_3$) e a frio**:
$$\text{Reativo de Baeyer} = \text{KMnO}_{4(aq,\text{ diluído})} + \text{meio neutro/básico a frio}$$

#### Mecanismo e Produtos
Nessas condições brandas, o ânion permanganato ($\text{MnO}_4^-$) atua como agente oxidante suave:
1. Ocorre o rompimento **exclusivo da ligação pi ($\pi$)**, preservando a ligação sigma ($\sigma$) intacta. Não há quebra da cadeia carbônica!
2. Dois grupos hidroxila ($-\text{OH}$) adicionam-se simultaneamente à mesma face da ligação dupla através de um intermediário éster manganato cíclico rígido, configurando uma **adição estereoespecífica *sin* (cis)**.
3. O produto orgânico formado é um **diol vicinal (glicol)**:
$$\text{R}-\text{CH}=\text{CH}_2 + [\text{O}] + \text{H}_2\text{O} \xrightarrow{\text{Baeyer}} \mathbf{\text{R}-\text{CH(OH)}-\text{CH}_2\text{OH}}\text{ (glicol vicinal)}$$
4. *Evidência Visual Clássica:* A solução violeta intensa do íon $\text{MnO}_4^-$ descolore-se rapidamente, ocorrendo a precipitação de um sólido castanho característico de dióxido de manganês:
$$2\,\text{KMnO}_{4\text{ (violeta)}} \to 2\,\text{KOH} + 2\,\mathbf{\text{MnO}_{2(s)}\downarrow\text{ (castanho)}} + 3\,[\text{O}]$$
O Teste de Baeyer é o ensaio analítico qualitativo clássico que confirma visualmente a presença de ligações duplas alifáticas em laboratório.

---

### 3. Oxidação Enérgica de Alcenos (Clivagem Oxidativa)
A **oxidação enérgica** realiza-se tratando o alceno com solução aquosa concentrada de permanganato de potássio ($\text{KMnO}_4$) ou dicromato de potássio ($\text{K}_2\text{Cr}_2\text{O}_7$) em **meio fortemente ácido ($\text{H}_2\text{SO}_4$) e sob aquecimento vigoroso ($\Delta$)**.

Nessas condições drásticas, o oxigênio nascente ($[\text{O}]$) promove a **clivagem total da ligação dupla ($\text{C}=\text{C}$)**, rompendo simultaneamente a ligação $\sigma$ e a ligação $\pi$ e partindo a molécula em dois fragmentos menores.

#### A Regra Invariável dos Produtos da Oxidação Enérgica
O destino químico de cada metade da molécula clivada é estritamente ditado pelo **tipo de carbono que sustentava a ligação dupla original**:
1. **Carbono Terminal Primário ($=\text{CH}_2$):**
   * O carbono terminal sofre oxidação exaustiva. Inicialmente geraria ácido metanoico ($\text{H}-\text{COOH}$), mas este é instável frente ao meio fortemente oxidante, sendo integralmente oxidado a gás carbônico e água:
   $$=\text{CH}_2 + 2\,[\text{O}] \to \mathbf{\text{CO}_{2(g)}}\uparrow + \mathbf{\text{H}_2\text{O}_{(l)}}$$
2. **Carbono Intermediário com Hidrogênio ($=\text{CH}-\text{R}$, carbono secundário da dupla):**
   * O carbono sofre inserção de oxigênio na ligação $\text{C}-\text{H}$, convertendo-se obrigatoriamente em um **ÁCIDO CARBOXÍLICO**:
   $$=\text{CH}-\text{R} + 2\,[\text{O}] \to \mathbf{\text{R}-\text{COOH}}\text{ (ácido carboxílico)}$$
3. **Carbono Ramificado sem Hidrogênio ($=\text{C}(\text{R}_1)(\text{R}_2)$, carbono terciário da dupla):**
   * Como não possui átomo de hidrogênio ligado ao carbono da dupla para ser oxidado a hidroxila, o fragmento oxida-se diretamente a uma **CETONA**:
   $$=\text{C}(\text{R}_1)(\text{R}_2) + [\text{O}] \to \mathbf{\text{R}_1-\text{CO}-\text{R}_2}\text{ (cetona)}$$

Exemplo Canônico de Clivagem Enérgica:
$$\text{CH}_3-\text{C}(\text{CH}_3)=\text{CH}-\text{CH}_3 + 3\,[\text{O}] \xrightarrow[\Delta]{\text{KMnO}_4/\text{H}^+} \mathbf{\text{CH}_3-\text{CO}-\text{CH}_3}\text{ (propanona)} + \mathbf{\text{CH}_3-\text{COOH}}\text{ (ácido etanoico)}$$

---

### 4. Ozonólise de Alcenos
A **ozonólise** é a reação de clivagem oxidativa mais refinada e branda da química orgânica, descoberta por Christian Friedrich Schönbein em meados do século XIX. Consiste no tratamento do alceno com **gás ozônio ($\text{O}_3$)**, seguido imediatamente pela **hidrólise na presença de zinco metálico em pó ($\text{Zn}/\text{H}_2\text{O}$)**:

#### Mecanismo em Duas Etapas
1. **Formação do Ozoneto (Ozônida):** O ozônio adiciona-se à ligação dupla formando inicialmente o molozoneto, que se rearranja rapidamente em um **ozoneto cíclico intermediário**:
   $$\text{R}_1\text{R}_2\text{C}=\text{CR}_3\text{R}_4 + \text{O}_3 \to \text{Ozoneto Cíclico}$$
2. **Hidrólise Redutora com Zinco:** Adiciona-se água e raspas de zinco metálico. O ozoneto cliva-se na linha da antiga dupla ligação.
   * *O Papel Crucial do Zinco:* O zinco consome o peróxido de hidrogênio gerado ($\text{Zn} + \text{H}_2\text{O}_2 \to \text{ZnO} + \text{H}_2\text{O}$), impedindo que o $\text{H}_2\text{O}_2$ oxide os aldeídos formados.
   * **Produtos da Ozonólise com $\text{Zn}/\text{H}_2\text{O}$:**
     * Carbono $=\text{CH}_2$ terminal $\to$ gera **METANAL (formaldeído, $\text{HCHO}$)**.
     * Carbono $=\text{CH}-\text{R}$ intermediário $\to$ gera **ALDEÍDO ($\text{R}-\text{CHO}$)** (não vira ácido carboxílico!).
     * Carbono $=\text{C}(\text{R}_1)(\text{R}_2)$ ramificado $\to$ gera **CETONA ($\text{R}_1-\text{CO}-\text{R}_2$)**.

*Contraste Crítico com a Oxidação Enérgica:*
Enquanto a oxidação enérgica transforma carbonos $=\text{CH}-$ em ácidos carboxílicos e carbonos terminais em $\text{CO}_2$, a **ozonólise preserva os carbonos intermediários na forma de aldeídos**.

---

### 5. Determinação Estrutural Retrossintética de Hidrocarbonetos Desconhecidos
Historicamente, antes do advento da Ressonância Magnética Nuclear ($\text{RMN}$) e da Espectrometria de Massas, a ozonólise e a oxidação enérgica eram as principais ferramentas analíticas utilizadas para **determinar a posição exata da ligação dupla em alcenos desconhecidos**:
* Se conhecemos a identidade dos produtos carbonilados gerados na clivagem, basta **unir mentalmente os átomos de oxigênio carbonílicos face a face e restabelecer a ligação dupla $\text{C}=\text{C}$** para reconstituir a molécula original do alceno!

#### Oxidação de Alcinos e Cadeias Laterais Aromáticas
* **Oxidação de Alcinos:** Clivam-se na tripla ligação $\text{C}\equiv\text{C}$. Cada carbono sp oxida-se a ácido carboxílico ($\text{R}-\text{C}\equiv\text{C}-\text{R}' \to \text{R}-\text{COOH} + \text{R}'-\text{COOH}$); se for hidrogênio terminal, gera $\text{CO}_2 + \text{H}_2\text{O}$.
* **Oxidação da Cadeia Lateral de Aromáticos:** Qualquer grupo alquila ancorado a um anel benzênico que possua **pelo menos um hidrogênio no carbono benzílico ($\text{C}_\alpha$)**, quando submetido a $\text{KMnO}_4/\text{H}^+$ a quente sob refluxo, sofre clivagem exaustiva de toda a cadeia lateral, oxidando-se invariavelmente a **ÁCIDO BENZOICO ($\text{C}_6\text{H}_5\text{COOH}$)**, independentemente do comprimento da cadeia alquila original (seja tolueno, etilbenzeno ou propilbenzeno).

---

## Exemplos (Na Prática)

### Exemplo 1: Determinação Estrutural de Alceno via Produtos de Ozonólise
Um hidrocarboneto insaturado de fórmula molecular $\text{C}_6\text{H}_{12}$ foi submetido à ozonólise redutora com $\text{O}_3$ seguido de $\text{Zn}/\text{H}_2\text{O}$. A análise dos produtos revelou a formação exclusiva de uma mistura equimolar contendo **propanona** e **propanal**. Qual é a fórmula estrutural e o nome oficial segundo a IUPAC desse hidrocarboneto?

*Resolução Passo a Passo:*
1. **Estrutura dos Produtos Formados:**
   * Propanona (uma cetona de 3 carbonos): $\text{CH}_3-\text{C}(=\text{O})-\text{CH}_3$.
   * Propanal (um aldeído de 3 carbonos): $\text{O}=\text{CH}-\text{CH}_2-\text{CH}_3$.
2. **Reconstituição Retrossintética da Molécula:**
   * Posicionam-se os dois grupos carbonila de frente um para o outro:
   $$\text{CH}_3-\text{C}(\text{CH}_3)\mathbf{=\text{O}} \quad + \quad \mathbf{\text{O}=}\text{CH}-\text{CH}_2-\text{CH}_3$$
   * Removem-se os átomos de oxigênio e fundem-se os carbonos carbonílicos por uma ligação dupla $\text{C}=\text{C}$:
   $$\text{CH}_3-\text{C}(\text{CH}_3)\mathbf{=}\text{CH}-\text{CH}_2-\text{CH}_3$$
3. **Nomenclatura do Composto Reconstituído:**
   * Cadeia mais longa contendo a dupla: 5 carbonos (pent-2-eno).
   * Ramificação no carbono 2: metil.
   * Nome IUPAC: **2-metilpent-2-eno**.
4. **Verificação da Fórmula Molecular:**
   * $\text{C}_6\text{H}_{12}$, perfeitamente coincidente com os dados fornecidos.

### Exemplo 2: Previsão de Produtos de Oxidação Enérgica
Escreva as equações químicas completas dos produtos formados pela oxidação enérgica do metilpropeno com $\text{KMnO}_4$ concentrado em meio ácido a quente.

*Resolução Passo a Passo:*
1. **Estrutura do Metilpropeno:**
   $$\text{CH}_2=\text{C}(\text{CH}_3)-\text{CH}_3$$
2. **Análise dos Carbonos da Dupla Ligação:**
   * Carbono 1 (terminal, $=\text{CH}_2$): possui dois hidrogênios diretamente ligados à dupla $\implies$ sofre oxidação total a **dióxido de carbono e água ($\text{CO}_2 + \text{H}_2\text{O}$)**.
   * Carbono 2 (ramificado, $=\text{C}(\text{CH}_3)_2$): ligado a duas metilas $\implies$ sofre clivagem oxidativa gerando a **propanona (acetona)**.
3. **Equação Balanceada:**
   $$\text{CH}_2=\text{C}(\text{CH}_3)_2 + 4\,[\text{O}] \xrightarrow[\Delta]{\text{KMnO}_4/\text{H}^+} \mathbf{\text{CH}_3-\text{CO}-\text{CH}_3}\text{ (propanona)} + \mathbf{\text{CO}_{2(g)}}\uparrow + \mathbf{\text{H}_2\text{O}_{(l)}}$$

---

## Erros Comuns

| Erro Frequente | Causa do Erro | Como Evitar Corretamente |
| :--- | :--- | :--- |
| Supor que a ozonólise com $\text{Zn}/\text{H}_2\text{O}$ forma ácido carboxílico a partir de carbonos $=\text{CH}-$. | Confundir ozonólise com oxidação enérgica de $\text{KMnO}_4$. | A ozonólise na presença de zinco **para no ALDEÍDO**, pois o zinco consome o $\text{H}_2\text{O}_2$. Apenas a oxidação enérgica oxida o carbono $=\text{CH}-$ até **ácido carboxílico**. |
| Achar que a oxidação branda (Baeyer) cliva a cadeia carbônica em dois pedaços. | Tratar todas as oxidações como clivagens oxidativas. | A oxidação branda **rompe apenas a ligação pi ($\pi$)**, mantendo a cadeia intacta e formando **dióis vicinais (glicóis)**. |
| Supor que o carbono $=\text{CH}_2$ terminal na oxidação enérgica gera metanal ou ácido fórmico estável. | Desconsiderar que o formaldeído e ácido fórmico são facilmente oxidados. | Em meio enérgico a quente com $\text{KMnO}_4$, qualquer carbono terminal $=\text{CH}_2$ converte-se compulsoriamente em **$\text{CO}_2 + \text{H}_2\text{O}$**. |
| Tentar oxidar o *terc*-butilbenzeno a ácido benzoico com $\text{KMnO}_4$. | Esquecer a exigência de hidrogênio benzílico ($\text{C}_\alpha$). | O *terc*-butilbenzeno ($\text{C}_6\text{H}_5-\text{C}(\text{CH}_3)_3$) possui carbono benzílico quaternário (zero hidrogênios); logo, **é resistente e NÃO reage com $\text{KMnO}_4$**. |

---

## Conexões Interdisciplinares

### História da Química Estrutural: A Elucidação dos Terpenos por Otto Wallach
No final do século XIX, a indústria de fragrâncias e perfumes encontrava-se em um impasse com a identificação dos óleos essenciais vegetais (terpenos extraídos de cânfora, pinho e lavanda). Compostos com fórmula $\text{C}_{10}\text{H}_{16}$ apresentavam comportamentos semelhantes, porém estruturas espaciais desconhecidas. O químico alemão Otto Wallach (agraciado com o Nobel de Química em 1910) revolucionou a química terpênica ao empregar sistematicamente a **ozonólise e a oxidação enérgica fracionada**. Ao isolar e identificar analiticamente os fragmentos menores de acetona e ácidos dicarboxílicos gerados na clivagem das duplas ligações, Wallach desvendou a arquitetura do pineno e do limoneno, inaugurando a síntese orgânica moderna de aromas.

### Fisiologia Respiratória e Poluição Urbana: O Ozônio Troposférico e o Pulmão
Enquanto o ozônio estratosférico nos protege da radiação ultravioleta, o ozônio presente na troposfera urbana (formado pelo smog fotoquímico pela ação do sol sobre óxidos de nitrogênio de escapamentos) atua como um potente poluente tóxico celular. O mecanismo fisiopatológico primário da toxicidade do ozônio inalado baseia-se na **ozonólise direta das duplas ligações *cis* dos ácidos graxos insaturados** presentes nos surfactantes pulmonares (como a dipalmitoilfosfatidilcolina). A clivagem dos lipídios gera aldeídos e hidroperóxidos reativos que desestabilizam a tensão superficial alveolar e deflagram processo inflamatório agudo com broncoconstrição e hiper-reatividade asmática.

### Biotecnologia e Indústria Oleoquímica: A Síntese do Ácido Azelaico
Na indústria petroquímica e farmacêutica sustentável, o ácido oleico (extraído do óleo vegetal de girassol e canola) é submetido à **ozonólise catalítica industrial** contínua. A clivagem da única ligação dupla central na posição 9 quebra a molécula de 18 carbonos em dois fragmentos valiosos de 9 carbonos: o ácido pelargônico (ácido nonanoico, plastificante) e o **ácido azelaico (ácido nonanodioico)**, um ácido dicarboxílico indispensável na fabricação de náilons especiais e formulações dermatológicas consagradas para tratamento de acne inflamatória e rosácea.

---

## Resumo para Revisão
* **Cálculo de NOX Orgânico:** $\text{C}-\text{C} = 0$; $\text{C}-\text{H} = -1$; $\text{C}-\text{Heteroátomo} = +1$ (ou $+2$ para $=\text{O}$). Oxidação = ganho de $\text{O}$ ou perda de $\text{H}$.
* **Oxidação Branda (Reativo de Baeyer):** $\text{KMnO}_4$ diluído em meio neutro/básico a frio.
  * Rompe apenas a ligação $\pi$.
  * Forma **DIÓIS VICINAIS (glicóis)** por adição *sin*. Descolore a solução violeta e precipita $\text{MnO}_2$ castanho.
* **Oxidação Enérgica:** $\text{KMnO}_4$ concentrado em meio ácido ($\text{H}_2\text{SO}_4$) a quente. Cliva totalmente a ligação dupla:
  * $=\text{CH}_2$ (terminal) $\to \mathbf{\text{CO}_2 + \text{H}_2\text{O}}$.
  * $=\text{CH}-\text{R}$ (secundário) $\to \mathbf{\text{ÁCIDO CARBOXÍLICO } (\text{R}-\text{COOH})}$.
  * $=\text{C}(\text{R}_1)(\text{R}_2)$ (ramificado) $\to \mathbf{\text{CETONA } (\text{R}_1-\text{CO}-\text{R}_2)}$.
* **Ozonólise ($\text{O}_3$ seguido de $\text{Zn}/\text{H}_2\text{O}$):** Clivagem suave com retenção de aldeídos:
  * $=\text{CH}_2 \to \mathbf{\text{METANAL } (\text{HCHO})}$.
  * $=\text{CH}-\text{R} \to \mathbf{\text{ALDEÍDO } (\text{R}-\text{CHO})}$.
  * $=\text{C}(\text{R}_1)(\text{R}_2) \to \mathbf{\text{CETONA } (\text{R}_1-\text{CO}-\text{R}_2)}$.
* **Oxidação em Aromáticos:** Qualquer grupo alquila com hidrogênio benzílico ($\text{C}_\alpha$) oxida-se exclusivamente a **ÁCIDO BENZOICO ($\text{C}_6\text{H}_5\text{COOH}$)**.

---

## Referências
* BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio: Habilidades EM13CNT101, EM13CNT301 e EM13CNT302. Brasília: MEC, 2018.
* FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
* ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.
* SOLOMONS, T. W. Graham; FRYHLE, Craig B.; SNYDER, Scott A. **Química Orgânica**. 12. ed. Rio de Janeiro: LTC, 2018. v. 1.
* BRUICE, Paula Yurkanis. **Química Orgânica**. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1.
