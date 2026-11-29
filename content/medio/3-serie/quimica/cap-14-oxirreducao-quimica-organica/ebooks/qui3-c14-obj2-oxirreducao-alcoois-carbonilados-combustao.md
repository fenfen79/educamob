---
série: "3ª Série"
disciplina: "Química"
unidade_temática: "Oxi-redução na Química Orgânica"
objeto_de_conhecimento: "Oxi-redução de Álcoois, Fenóis, Aldeídos, Cetonas e Oxidação Extrema (Combustão)"
habilidades: "EM13CNT101, EM13CNT104, EM13CNT301"
pré-requisitos: "Álcoois, Carbonilados e Cálculo de NOX (qui3-c03-obj1-alcoois-fenois-eteres.md a qui3-c14-obj1-oxidacao-alcenos-alcinos-ozonolise.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Oxidação de Álcoois", "Álcool Primário Secundário e Terciário", "Química do Bafômetro", "Diferenciação Analítica Tollens e Fehling", "Oxidação de Fenóis e Quinonas", "Redução de Nitrocompostos", "Combustão Completa e Incompleta"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Orgânica (Volume 3). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; SOLOMONS, T. W. Graham; FRYHLE, Craig B. Química Orgânica. LTC, 2012; VOLLHARDT, K. Peter C.; SCHORE, Neil E. Química Orgânica: Estrutura e Função. Bookman, 2013."
---

# Oxi-redução de Álcoois, Fenóis, Aldeídos, Cetonas e Oxidação Extrema (Combustão)

## Conceitos

### 1. Oxidação Controlada de Álcoois
A oxidação química de álcoois alifáticos processa-se através da perda de átomos de hidrogênio (desidrogenação oxidativa) mediada por agentes oxidantes clássicos, tais como o **dicromato de potássio ($\text{K}_2\text{Cr}_2\text{O}_7$)** ou o **permanganato de potássio ($\text{KMnO}_4$)** em meio aquoso ácido ($\text{H}_2\text{SO}_4$).

O curso reacional e os produtos isolados são rigorosamente governados pela **classe do átomo de carbono que sustenta o grupo hidroxila ($-\text{OH}$)**:

#### A) Oxidação de Álcoois Primários ($\text{R}-\text{CH}_2-\text{OH}$)
O carbono portador da hidroxila possui **dois átomos de hidrogênio ligados diretamente a ele**. A oxidação ocorre em duas etapas estequiométricas consecutivas:
1. **Oxidação Parcial (Brandamente controlada):** Ocorre a remoção de dois hidrogênios (um da hidroxila e outro do carbono), convertendo o álcool primário em um **ALDEÍDO**:
   $$\text{R}-\text{CH}_2-\text{OH} + [\text{O}] \xrightarrow[\text{destilação rápida}]{\text{K}_2\text{Cr}_2\text{O}_7/\text{H}^+} \mathbf{\text{R}-\text{CHO}}\text{ (aldeído)} + \text{H}_2\text{O}$$
   Para interromper a reação no estágio de aldeído, é necessário destilar o produto imediatamente à medida que é formado (visto que o aldeído tem menor ponto de ebulição que o álcool) ou utilizar oxidantes anidros seletivos de bancada, como o clorocromato de piridínio (PCC) em diclorometano.
2. **Oxidação Total (Exaustiva com excesso de oxidante a refluxo):** Como o aldeído retém um átomo de hidrogênio ligado à carbonila, ele sofre rápida oxidação posterior com inserção de oxigênio na ligação $\text{C}-\text{H}$, convertendo-se em um **ÁCIDO CARBOXÍLICO**:
   $$\text{R}-\text{CHO} + [\text{O}] \xrightarrow{\Delta} \mathbf{\text{R}-\text{COOH}}\text{ (ácido carboxílico)}$$
   *Equação Global da Oxidação Total:*
   $$\text{R}-\text{CH}_2-\text{OH} + 2\,[\text{O}] \to \mathbf{\text{R}-\text{COOH}} + \text{H}_2\text{O}$$
   *Exemplo Cotidiano:* O "azedamento" do vinho aberto deixado em contato com o ar resulta da oxidação biológica do etanol a ácido acético por bactérias acéticas (*Acetobacter*).

#### B) Oxidação de Álcoois Secundários ($\text{R}_1-\text{CH(OH)}-\text{R}_2$)
O carbono portador da hidroxila possui **apenas um átomo de hidrogênio ligado a ele**. A oxidação remove os dois hidrogênios disponíveis, convertendo o álcool secundário diretamente em uma **CETONA**:
$$\text{R}_1-\text{CH(OH)}-\text{R}_2 + [\text{O}] \xrightarrow{\text{K}_2\text{Cr}_2\text{O}_7/\text{H}^+} \mathbf{\text{R}_1-\text{CO}-\text{R}_2}\text{ (cetona)} + \text{H}_2\text{O}$$
Como a cetona gerada não possui nenhum átomo de hidrogênio ligado ao carbono carbonílico, a oxidação **estaciona compulsoriamente no estágio de cetona**. Cetonas não sofrem oxidação posterior sem que ocorra a quebra drástica da cadeia carbônica por combustão ou clivagem enérgica extrema.

#### C) Inércia Oxidativa de Álcoois Terciários ($(\text{R})_3\text{C}-\text{OH}$)
Em um álcool terciário, o carbono que sustenta a hidroxila está ligado a três outros átomos de carbono, **não possuindo nenhum átomo de hidrogênio ligado diretamente a ele**:
$$(\text{CH}_3)_3\text{C}-\text{OH} + [\text{O}] \xrightarrow{\text{KMnO}_4/\text{H}^+} \textbf{NÃO OCORRE REAÇÃO (Inerte)}$$
Sob condições oxidantes comuns de laboratório, álcoois terciários **não sofrem oxidação**. Se submetidos a aquecimento prolongado com ácidos concentrados, sofrem preferencialmente desidratação eliminando água e gerando alcenos, e estes sim sofrem clivagem oxidativa com quebra da cadeia.

---

### 2. A Química do Bafômetro Colorimétrico e Eletroquímico
A oxidação seletiva do etanol fundamenta a fiscalização do trânsito:
* **O Bafômetro Químico de Tubo Descartável:** O ar alveolar expirado pelo motorista é insuflado através de um tubo contendo sílica-gel impregnada com solução ácida de **dicromato de potássio ($\text{K}_2\text{Cr}_2\text{O}_7$)** e ácido sulfúrico. O íon dicromato possui coloração **amarelo-alaranjada** brilhante característica do cromo no estado de oxidação $+6$.
* Os vapores de etanol do hálito são oxidados a ácido acético ($\text{NOX}$ do carbono sobe de $-2$ para $+3$), enquanto os íons de cromo(VI) sofrem redução a **sulfato de cromo(III) ($\text{Cr}^{3+}$)**, que exibe coloração **verde esmeralda**:
$$3\,\text{CH}_3\text{CH}_2\text{OH} + 2\,\text{K}_2\text{Cr}_2\text{O}_{7\text{ (alaranjado)}} + 8\,\text{H}_2\text{SO}_4 \to 3\,\text{CH}_3\text{COOH} + 2\,\mathbf{\text{Cr}_2(\text{SO}_4)_{3\text{ (verde)}}} + 2\,\text{K}_2\text{SO}_4 + 11\,\text{H}_2\text{O}$$
A extensão longitudinal da zona esverdeada no tubo indica semi-quantitativamente a concentração alcoólica no sangue.

---

### 3. Oxidação de Fenóis e o Sistema Quinona-Hidroquinona
A oxidação branda de fenóis que possuem hidroxilas em posições *orto* ou *para* gera compostos dicarbonilados conjugados cíclicos denominados **quinonas**:
* O benzeno-1,4-diol (**hidroquinona**) sofre oxidação reversível de dois elétrons e dois prótons convertendo-se em **1,4-benzoquinona**:
$$\mathbf{\text{Hidroquinona (benzeno-1,4-diol)}} \rightleftharpoons \mathbf{\text{1,4-Benzoquinona}} + 2\,\text{H}^+ + 2\,e^- \quad (E^\circ = +0,70\,\text{V})$$
*Relevância Biológica e Bioquímica:* Esse par redox conjugado constitui o princípio de funcionamento da **Ubiquinona (Coenzima Q)**, carreador lipofílico móvel de elétrons e prótons que atua nos complexos I, II e III da cadeia respiratória mitocondrial nas cristas celulares para a síntese bioenergética de ATP. É também o mecanismo defensivo do **besouro-bombardeiro**, que catalisa a oxidação enzimática instantânea e exotérmica de hidroquinona com peróxido de hidrogênio no abdômen, disparando jatos de benzoquinona fervente a $100\,^\circ\text{C}$ contra predadores.

---

### 4. Diferenciação Analítica de Aldeídos e Cetonas
Como os aldeídos contêm o hidrogênio carbonílico redutor ($\text{R}-\text{C}(=\text{O})-\text{H}$), eles atuam como agentes redutores suaves, oxidando-se prontamente a ácidos carboxílicos frente a cátions metálicos de transição:
1. **Reativo de Tollens (Espelho de Prata):**
   * Solução amoniacal de nitrato de prata contendo o cátion diamino-prata(I), $[\text{Ag}(\text{NH}_3)_2]^+$.
   * Aldeídos reduzem a prata oxidada ($\text{Ag}^+$) a **prata metálica elementar ($\text{Ag}^0$)**, que se deposita nas paredes de vidro do frasco gerando um espelho de prata perfeito:
   $$\text{R}-\text{CHO} + 2\,[\text{Ag}(\text{NH}_3)_2]^+ + 3\,\text{OH}^- \xrightarrow{\Delta} \text{R}-\text{COO}^- + 2\,\mathbf{\text{Ag}^0_{(s)}}\downarrow\text{ (espelho)} + 4\,\text{NH}_3 + 2\,\text{H}_2\text{O}$$
   * Cetonas não reagem sob essas condições brandas.
2. **Reativo de Fehling e Benedict:**
   * Solução alcalina aquosa de íons cobre(II) ($\text{Cu}^{2+}$) complexados com tartarato ou citrato de sódio e potássio, de coloração azul brilhante.
   * Aldeídos reduzem o cobre(II) azul a íons cobre(I), precipitando **óxido cuproso insolúvel ($\text{Cu}_2\text{O}$)** de coloração vermelho-tijolo opaca:
   $$\text{R}-\text{CHO} + 2\,\text{Cu}^{2+} + 5\,\text{OH}^- \xrightarrow{\Delta} \text{R}-\text{COO}^- + \mathbf{\text{Cu}_2\text{O}_{(s)}}\downarrow\text{ (vermelho-tijolo)} + 3\,\text{H}_2\text{O}$$
   * Cetonas alifáticas simples não reagem.

---

### 5. Reações de Redução na Química Orgânica
A redução em química orgânica envolve a adição de hidrogênio ou perda de oxigênio, mediada por doadores de hidretos ($\text{H}:^-$) ou hidrogenação catalítica:
* **Redução de Aldeídos e Cetonas:** Reduzem-se a álcoois primários e secundários utilizando $\text{NaBH}_4$ ou $\text{LiAlH}_4$.
* **Redução de Ácidos Carboxílicos:** O redutor potente hidreto de lítio e alumínio ($\text{LiAlH}_4$) reduz ácidos carboxílicos diretamente a **álcoois primários**:
$$\text{R}-\text{COOH} \xrightarrow[\text{2. }\text{H}_2\text{O}]{\text{1. }\text{LiAlH}_4\text{ / éter}} \mathbf{\text{R}-\text{CH}_2-\text{OH}}$$
* **Redução de Nitrocompostos (A Síntese de Zinin para Anilina):** O químico russo Nikolai Zinin descobriu em 1842 que a redução do nitrobenzeno com ferro em pó ou estanho metálico em meio de ácido clorídrico ($\text{Fe}/\text{HCl}$) reduz quantitativamente o grupo nitro a amina primária:
$$\text{C}_6\text{H}_5-\text{NO}_2 + 6\,[\text{H}] \xrightarrow{\text{Fe / HCl}} \mathbf{\text{C}_6\text{H}_5-\text{NH}_2}\text{ (anilina)} + 2\,\text{H}_2\text{O}$$
Esse processo fundou historicamente a indústria petroquímica alemã e global de corantes sintéticos azóicos.

---

### 6. Oxidação Extrema: A Termoquímica da Combustão Orgânica
A combustão é a oxidação exotérmica total e violenta de qualquer molécula orgânica combustível na presença de oxigênio gasoso ($\text{O}_2$) ativada por ignição térmica:
1. **Combustão Completa:** Ocorre com fartura estequiométrica de $\text{O}_2$. Todo o carbono oxida-se ao seu estado máximo ($\text{NOX} = +4$) como **dióxido de carbono ($\text{CO}_2$)** e o hidrogênio como vapor de água ($\text{H}_2\text{O}$), liberando máxima entalpia de combustão ($\Delta H_{\text{comb}}^\circ$):
$$\text{C}_2\text{H}_5\text{OH}_{(l)} + 3\,\text{O}_{2(g)} \to 2\,\mathbf{\text{CO}_{2(g)}} + 3\,\mathbf{\text{H}_2\text{O}_{(g)}} \quad \Delta H^\circ \approx -1367\,\text{kJ/mol}$$
2. **Combustão Incompleta:** Ocorre sob restrição estequiométrica de comburente ($\text{O}_2$ insuficiente). O carbono é oxidado apenas a **monóxido de carbono ($\text{CO}$)** ($\text{NOX} = +2$), gás letal asfixiante, ou a **fuligem sólida de carbono pulverulento ($\text{C}_{(s)}$)** ($\text{NOX} = 0$), liberando menor fração energética térmica:
$$\text{C}_2\text{H}_5\text{OH}_{(l)} + 2\,\text{O}_{2(g)} \to 2\,\mathbf{\text{CO}_{(g)}} + 3\,\text{H}_2\text{O}_{(g)}$$
$$\text{C}_2\text{H}_5\text{OH}_{(l)} + \text{O}_{2(g)} \to 2\,\mathbf{\text{C}_{(s)}}\text{ (fuligem)} + 3\,\text{H}_2\text{O}_{(g)}$$

---

## Exemplos (Na Prática)

### Exemplo 1: Identificação de Álcool Desconhecido por Oxidação
Um químico recebe três frascos transparentes sem rótulo contendo os isômeros de fórmula molecular $\text{C}_4\text{H}_{10}\text{O}$:
* Frasco A: Butan-1-ol
* Frasco B: Butan-2-ol
* Frasco C: 2-Metilpropan-2-ol
Ao adicionar a cada frasco uma alíquota de $\text{K}_2\text{Cr}_2\text{O}_7$ acidificado e submeter os produtos aos ensaios com Reativo de Tollens e fita indicadora de pH, quais serão os resultados analíticos observados?

*Resolução Passo a Passo:*
1. **Frasco C (2-Metilpropan-2-ol):**
   * É um **álcool terciário** ($(\text{CH}_3)_3\text{C}-\text{OH}$).
   * Não possui hidrogênio ligado ao carbono da hidroxila.
   * Resultado: **Não reage**. A solução permanece com a coloração **amarelo-alaranjada** inalterada do dicromato.
2. **Frasco B (Butan-2-ol):**
   * É um **álcool secundário** ($\text{CH}_3\text{CH}_2\text{CH(OH)}\text{CH}_3$).
   * Oxida-se descorando o alaranjado para **verde ($\text{Cr}^{3+}$)**, gerando a **butanona (cetona)**.
   * Ao ser testado com o Reativo de Tollens, a butanona **não reage (não forma espelho de prata)**. O pH permanece neutro.
3. **Frasco A (Butan-1-ol):**
   * É um **álcool primário** ($\text{CH}_3\text{CH}_2\text{CH}_2\text{CH}_2\text{OH}$).
   * Oxida-se mudando a cor para **verde ($\text{Cr}^{3+}$)**, convertendo-se inicialmente em butanal (que dá teste positivo de espelho de prata com Tollens se destilado) e em seguida oxidando-se exaustivamente a **ácido butanoico**.
   * A solução torna-se francamente ácida (fita de pH $< 4,0$) e desprende bolhas de $\text{CO}_2$ ao adicionar $\text{NaHCO}_3$.

### Exemplo 2: Balanço de Oxi-redução Orgânica por Variação do NOX
Determine a variação do NOX do átomo de carbono portador do oxigênio na conversão de etanol em ácido etanoico:
$$\text{CH}_3-\text{CH}_2\text{OH} \to \text{CH}_3-\text{COOH}$$

*Resolução Passo a Passo:*
1. **Cálculo do NOX do Carbono 2 no Etanol ($\text{CH}_3-\mathbf{C}\text{H}_2\text{OH}$):**
   * Ligação com o carbono da metila ($\text{C}-\text{C}$): contribuição $= 0$.
   * Duas ligações com hidrogênios ($\text{C}-\text{H}$): $2 \times (-1) = -2$.
   * Uma ligação com oxigênio da hidroxila ($\text{C}-\text{OH}$): $1 \times (+1) = +1$.
   * $\text{NOX}_{\text{C2}} = 0 - 2 + 1 = \mathbf{-1}$.
2. **Cálculo do NOX do Carbono 1 no Ácido Etanoico ($\text{CH}_3-\mathbf{C}\text{OOH}$):**
   * Ligação com o carbono da metila ($\text{C}-\text{C}$): contribuição $= 0$.
   * Uma ligação dupla com oxigênio carbonílico ($\text{C}=\text{O}$): $+2$.
   * Uma ligação simples com oxigênio hidroxílico ($\text{C}-\text{OH}$): $+1$.
   * $\text{NOX}_{\text{C1}} = 0 + 2 + 1 = \mathbf{+3}$.
3. **Variação Total:**
   O carbono oxidou-se de **$-1$ para $+3$**, sofrendo uma perda formal de **4 elétrons** por molécula oxidada.

---

## Erros Comuns

| Erro Frequente | Causa do Erro | Como Evitar Corretamente |
| :--- | :--- | :--- |
| Supor que álcoois terciários oxidam-se formando cetonas com quebra rápida. | Confundir álcool terciário com secundário. | Álcoois terciários **NÃO sofrem oxidação branda nem enérgica comum** porque não possuem hidrogênio ligado ao carbono que sustenta a hidroxila. |
| Achar que a oxidação de álcool secundário gera ácido carboxílico. | Não atentar que a oxidação para na cetona. | Álcool secundário gera **CETONA**, a qual não possui hidrogênio na carbonila; logo, não oxida a ácido carboxílico. |
| Supor que a combustão incompleta libera apenas monóxido de carbono gasoso. | Esquecer a formação de carbono elementar sólido. | A combustão incompleta pode produzir **monóxido de carbono ($\text{CO}$)** e/ou **fuligem sólida pura ($\text{C}_{(s)}$)** dependendo do grau de asfixia de comburente. |
| Achar que cetonas dão espelho de prata no teste de Tollens. | Confundir aldeídos e cetonas como idênticos em testes analíticos. | Tollens e Fehling reagem **exclusivamente com aldeídos** (compostos redutores). Cetonas permanecem inertes sob essas condições. |

---

## Conexões Interdisciplinares

### Bioquímica Nutricional e Metabolismo: A Oxidação dos Carboidratos no Diabetes
O ensaio colorimétrico clássico com o Reativo de Benedict e Fehling foi introduzido na medicina no final do século XIX como a primeira ferramenta diagnóstica da **glicosúria no diabetes mellitus**. A D-glicose é uma aldo-hexose (poli-hidroxialdeído). Em pacientes diabéticos não compensados com glicemia sérica superior ao limiar renal tubular ($\approx 180\,\text{mg/dL}$), a glicose transborda para a urina. Ao aquecer a urina com o reativo azul de Benedict, a glicose oxida-se a ácido glicônico e reduz o cobre(II), formando o precipitado vermelho-tijolo de óxido cuproso ($\text{Cu}_2\text{O}$), evidenciando a patologia metabólica.

### Engenharia Ambiental e Toxicologia: A Toxicidade Letal do Monóxido de Carbono ($\text{CO}$)
A combustão incompleta de hidrocarbonetos e biomassa em ambientes residenciais fechados desprovidos de ventilação adequada (lareiras, aquecedores a gás com chaminé obstruída, motores veiculares ligados em garagens) emite monóxido de carbono ($\text{CO}$). A molécula de $\text{CO}$ possui uma toxicocinética traiçoeira: é um gás perfeitamente inodoro, incolor e não irritante. Ao ser inalado, liga-se ao átomo de ferro da hemoglobina sanguínea com uma **afinidade química cerca de 250 vezes superior à do oxigênio ($\text{O}_2$)**, formando carboxi-hemoglobina estável ($\text{HbCO}$). Essa ligação desvia a curva de dissociação e paralisa o transporte sistêmico de oxigênio tecidual, induzindo sonolência e asfixia química celular fulminante ("morte doce").

### Fotografia Tradicional e Artes Visuais: A Química da Revelação Fotográfica em Preto e Branco
Na fotografia analógica clássica de película de halogeneto de prata, a exposição da película fotográfica à luz solar ativa grãos microscópicos de brometo de prata ($\text{AgBr}$), gerando uma imagem latente invisível. Na câmara escura, a película é imersa no banho de revelador químico, cuja substância ativa primordial é a **hidroquinona**. A hidroquinona atua como um agente redutor brando: ela doa elétrons seletivamente apenas aos íons $\text{Ag}^+$ dos grãos que foram expostos à luz, convertendo-os em partículas opacas pretas de **prata metálica elementar ($\text{Ag}^0$)**, enquanto a hidroquinona oxida-se a benzoquinona solúvel. Essa reação de oxi-redução controlada revela os contrastes da fotografia em preto e branco.

---

## Resumo para Revisão
* **Oxidação de Álcoois:**
  * **Álcool Primário:** Oxidação parcial $\to$ **ALDEÍDO**; oxidação total $\to$ **ÁCIDO CARBOXÍLICO**.
  * **Álcool Secundário:** Oxidação estaciona na **CETONA**.
  * **Álcool Terciário:** **NÃO sofre oxidação** em condições normais (sem hidrogênio no carbono ligante).
* **Bafômetro Químico:** Etanol é oxidado a ácido acético pelo dicromato de potássio alaranjado ($\text{Cr}^{6+}$), que é reduzido a sulfato de cromo(III) verde ($\text{Cr}^{3+}$).
* **Fenóis e Hidroquinonas:** Oxidação reversível de dois elétrons gerando quinonas (princípio da ubiquinona celular e revelação fotográfica).
* **Testes Analíticos Diferenciais:**
  * **Reativo de Tollens:** Aldeído $\to$ espelho de prata brilhante ($\text{Ag}^0$). Cetonas não reagem.
  * **Reativo de Fehling:** Aldeído $\to$ precipitado vermelho-tijolo de óxido cuproso ($\text{Cu}_2\text{O}$). Cetonas não reagem.
* **Redução Orgânica:** Aldeídos e cetonas reduzem-se a álcoois primários e secundários com hidretos ($\text{LiAlH}_4, \text{NaBH}_4$). Nitrobenzeno reduz-se a anilina com $\text{Fe}/\text{HCl}$ (Síntese de Zinin).
* **Combustão:**
  * Completa ($\text{O}_2$ em excesso): produz $\mathbf{\text{CO}_2 + \text{H}_2\text{O}}$ e calor máximo.
  * Incompleta ($\text{O}_2$ em restrição): produz **$\text{CO}$ (monóxido tóxico)** e/ou **$\text{C}_{(s)}$ (fuligem)**.

---

## Referências
* BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio: Habilidades EM13CNT101, EM13CNT104 e EM13CNT301. Brasília: MEC, 2018.
* FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
* ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.
* SOLOMONS, T. W. Graham; FRYHLE, Craig B.; SNYDER, Scott A. **Química Orgânica**. 12. ed. Rio de Janeiro: LTC, 2018. v. 1.
* VOLLHARDT, K. Peter C.; SCHORE, Neil E. **Química Orgânica: Estrutura e Função**. 6. ed. Porto Alegre: Bookman, 2013.
