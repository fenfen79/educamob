---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Soluções e Dispersões"
objeto_de_conhecimento: "Mistura de Soluções Com Reação e Análise Volumétrica (Titulação)"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Diluição e Misturas de Soluções Sem Reação Química (qui2-c03-obj1-diluicao-mistura-solucoes-sem-reacao.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "40 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Reações em Solução Aquosa", "Reação de Neutralização", "Reagente em Excesso em Solução", "Análise Volumétrica", "Volumetria", "Titulação Ácido-Base", "Bureta", "Titulante", "Titulado", "Ponto de Equivalência", "Ponto de Viragem", "Indicadores Ácido-Base"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Mistura de Soluções Com Reação e Análise Volumétrica (Titulação)

## Conceitos

### 1. O Encontro Químico em Meio Aquoso
Quando se misturam duas soluções aquosas contendo solutos diferentes que possuem **afinidade química mútua**, os íons e moléculas dispersos colidem e processam uma **transformação química quantitativa** (Feltre, 2004, p. 64).

Os três tipos preponderantes de reações em meio aquoso compreendem:
1. **Reações de Neutralização Ácido-Base:** Ocorre transferência de prótons $\text{H}^+$ entre um ácido e uma base, gerando sal e água líquida ($\text{H}^+_{(aq)} + \text{OH}^-_{(aq)} \to \text{H}_2\text{O}_{(l)}$).
2. **Reações de Precipitação:** O encontro de cátions e ânions específicos gera um sal pouco solúvel que excede o produto de solubilidade e precipita como sólido cristalino no fundo do béquer (ex: $\text{Ag}^+_{(aq)} + \text{Cl}^-_{(aq)} \to \text{AgCl}_{(s)} \downarrow$).
3. **Reações de Oxirredução (Redox):** Ocorre transferência direta de elétrons entre um agente redutor e um agente oxidante em solução.

Nessas misturas, a concentração final das espécies não depende apenas da diluição, mas é regida com precisão draconiana pelo **Cálculo Estequiométrico acoplado à Molaridade**.

---

### 2. O Roteiro Algorítmico da Mistura com Reação
Para resolver qualquer problema envolvendo mistura de soluções que reagem entre si, segue-se um método analítico de quatro etapas infalíveis:

```
[Passo 1] Escrever a equação balanceada da reação química entre os dois solutos.
               ↓
[Passo 2] Calcular a quantidade de matéria inicial (em mols) de cada soluto:
          n_A = M_A · V_A   e   n_B = M_B · V_B
               ↓
[Passo 3] Comparar as proporções molares para diagnosticar:
          - Houve reação em proporção estequiométrica exata?
          - Ou existe um Reagente Limitante e um Reagente em Excesso?
               ↓
[Passo 4] Determinar os produtos formados (a partir do limitante) e calcular
          a concentração molar do reagente em excesso que sobrou no volume total:
          M_excesso(final) = n_sobrante / V_f
```

---

### 3. Análise Volumétrica (Volumetria ou Titulação)
A **Análise Volumétrica** (ou **Titulação**) é uma das técnicas quantitativas experimentais mais clássicas e precisas da Química Analítica, criada historicamente por Gay-Lussac e Mohr no século XIX. Ela tem como objetivo **determinar a concentração desconhecida de uma solução** medindo com exatidão rigorosa o volume de outra solução de concentração perfeitamente conhecida necessária para reagir integralmente com ela (Brown et al., 2016, p. 550).

#### A) O Aparato Experimental da Titulação
1. **Bureta:** Tubo de vidro vertical de alta precisão volumétrica, provido de escala graduada milimétrica e torneira reguladora de teflon na ponta inferior. É preenchida com a solução de concentração rigorosamente conhecida, denominada **Titulante** (ou solução-padrão).
2. **Frasco Erlenmeyer:** Recipiente de boca estreita colocado logo abaixo da bureta, no qual se introduz uma alíquota precisamente medida (via pipeta volumétrica) da solução cuja concentração se deseja descobrir, denominada **Titulado** (ou solução problema / analito).
3. **Indicador Físico-Químico:** Substância orgânica adicionada em poucas gotas (duas ou três gotas) ao titulado no erlenmeyer, cuja cor sofre alteração abrupta quando a reação atinge o término exato (ponto de viragem).

---

### 4. Ponto de Equivalência versus Ponto Final (Ponto de Viragem)
A distinção epistemológica entre essas duas definições é o pilar da metrologia analítica:

#### A) Ponto de Equivalência (Ponto Estequiométrico)
É o ponto **teórico e ideal** no qual a quantidade de matéria em mols de titulante gotejada da bureta é **estequiometricamente equivalente e exata** à quantidade de matéria de titulado presente no erlenmeyer.
- Em uma neutralização de ácido forte com base forte monovalentes ($\text{HCl} + \text{NaOH} \to \text{NaCl} + \text{H}_2\text{O}$):
  $$\mathbf{n_{\text{ácido}} = n_{\text{base}} \iff \mathcal{M}_{\text{ácido}} \cdot V_{\text{ácido}} = \mathcal{M}_{\text{base}} \cdot V_{\text{base}}}$$
- No ponto de equivalência de ácidos e bases fortes a $25\,^\circ\text{C}$, todo o $\text{H}^+$ reagiu com todo o $\text{OH}^-$, resultando em uma solução de sal neutro com $\text{pH} = 7,0$.

#### B) Ponto Final (Ponto de Viragem)
É o instante **experimental e visual** em que o operador percebe a mudança de cor nítida do indicador ácido-base (ou a inflexão abrupta em um pHmetro digital), momento no qual a torneira da bureta deve ser fechada imediatamente.
- O segredo da titulação analítica consiste em selecionar um indicador cujo intervalo de transição cromática coincida o mais próximo possível com o pH do ponto de equivalência, minimizando o chamado **erro de titulação**.
- *A Fenolftaleína:* Permanece incolor em meio ácido e neutro ($\text{pH} < 8,2$) e desenvolve uma coloração rosa/carmim intensa em meio alcalino ($\text{pH} > 10,0$). Ao titular ácido com soda cáustica, o ponto final é atingido na primeira gota excedente que deixa a solução persistentemente com coloração rosa pálido por mais de 30 segundos.

---

### 5. Equação Geral da Neutralização para Ácidos e Bases Polipróticos
Quando o ácido ou a base possuem mais de um hidrogênio ionizável ou mais de uma oxidrila (ácidos polipróticos como $\text{H}_2\text{SO}_4, \text{H}_3\text{PO}_4$ ou bases poliácidas como $\text{Ca(OH)}_2, \text{Al(OH)}_3$), a relação estequiométrica incorpora o número de hidrogênios ($x$) e hidroxilas ($y$):

$$\mathbf{y\,\text{Ácido} + x\,\text{Base} \to \text{Sal} + \text{Água}}$$

No Ponto de Equivalência estequiométrico:
$$\mathbf{x \cdot \mathcal{M}_{\text{ácido}} \cdot V_{\text{ácido}} = y \cdot \mathcal{M}_{\text{base}} \cdot V_{\text{base}}}$$
Onde:
- $x$ é a quantidade de hidrogênios ionizáveis por molécula do ácido.
- $y$ é a quantidade de hidroxilas ($\text{OH}^-$) liberadas por fórmula unitária da base.
- *Interpretação:* Esta equação iguala a quantidade total de mols de prótons $[\text{H}^+]$ consumidos à quantidade total de mols de íons hidróxido $[\text{OH}^-]$ adicionados ($n_{\text{H}^+} = n_{\text{OH}^-}$).

---

## Exemplos (Na Prática)

### Exemplo 1: Mistura com Reação e Reagente em Excesso
Em um experimento de termoquímica, misturaram-se:
- Solução 1: $400\,\text{mL}$ de ácido sulfúrico ($\text{H}_2\text{SO}_4$) de concentração $0,10\,\text{mol/L}$.
- Solução 2: $600\,\text{mL}$ de hidróxido de sódio ($\text{NaOH}$) de concentração $0,10\,\text{mol/L}$.

Considerando que a reação de neutralização é total:
$$\text{H}_2\text{SO}_{4(aq)} + 2\,\text{NaOH}_{(aq)} \to \text{Na}_2\text{SO}_{4(aq)} + 2\,\text{H}_2\text{O}_{(l)}$$
Determine:
a) Qual reagente é o limitante e qual está em excesso.
b) A quantidade de matéria em mols do reagente em excesso que sobrou na mistura.
c) O caráter ácido, básico ou neutro da solução final resultante.
d) A concentração molar ($\text{mol/L}$) do reagente remanescente na solução final de volume $1.000\,\text{mL}$.

**Resolução Passo a Passo:**

**Passo 1 — Cálculo dos mols iniciais de cada espécie:**
- Quantidade de $\text{H}_2\text{SO}_4$:
  $$n_{\text{ácido}} = \mathcal{M} \cdot V = 0,10\,\text{mol/L} \times 0,400\,\text{L} = \mathbf{0,040\,mol de H_2SO_4}$$
- Quantidade de $\text{NaOH}$:
  $$n_{\text{base}} = \mathcal{M} \cdot V = 0,10\,\text{mol/L} \times 0,600\,\text{L} = \mathbf{0,060\,mol de NaOH}$$

**Passo 2 — Análise da Proporção Estequiométrica ($1\,\text{mol de ácido} : 2\,\text{mols de base}$):**
- Pela reação balanceada, para neutralizar $1\,\text{mol}$ de $\text{H}_2\text{SO}_4$ são necessários $2\,\text{mols}$ de $\text{NaOH}$.
- Logo, para reagir com todos os $0,040\,\text{mol}$ de ácido, seriam necessários:
  $$n_{\text{base necessária}} = 2 \times 0,040\,\text{mol} = 0,080\,\text{mol de NaOH}$$
- Contudo, dispomos de apenas $0,060\,\text{mol}$ de $\text{NaOH}$!
- **Diagnóstico:**
  - O **$\text{NaOH}$ (hidróxido de sódio)** é o **REAGENTE LIMITANTE** (acaba primeiro).
  - O **$\text{H}_2\text{SO}_4$ (ácido sulfúrico)** é o **REAGENTE EM EXCESSO**.

**Passo 3 — Cálculo do consumo e da sobra de ácido:**
Como o $\text{NaOH}$ é o limitante, ele dita o consumo:
$$1\,\text{mol de H}_2\text{SO}_4 \longleftrightarrow 2\,\text{mols de NaOH}$$
$$n_{\text{ácido consumido}} = \frac{0,060\,\text{mol de base}}{2} = \mathbf{0,030\,mol de H_2SO_4 consumidos}$$
Mols de ácido que sobram intactos sem reagir:
$$n_{\text{ácido sobrante}} = n_{\text{ácido inicial}} - n_{\text{ácido consumido}} = 0,040\,\text{mol} - 0,030\,\text{mol} = \mathbf{0,010\,mol de H_2SO_4}$$

**Passo 4 — Caráter final e Concentração residual:**
- Como sobrou ácido sulfúrico em solução aquosa, a solução final resultante é incontestavelmente **ÁCIDA** ($\text{pH} < 7$).
- Volume total final da mistura: $V_f = 400\,\text{mL} + 600\,\text{mL} = 1.000\,\text{mL} = 1,0\,\text{L}$.
- A concentração molar de ácido sulfúrico residual na solução final é:
  $$\mathcal{M}_{\text{residual}} = \frac{n_{\text{sobrante}}}{V_f} = \frac{0,010\,\text{mol}}{1,0\,\text{L}} = \mathbf{0,010\,mol/L}\quad(1,0 \times 10^{-2}\,\text{M})$$

---

### Exemplo 2: Determinação Volumétrica do Teor de Ácido Acético no Vinagre Comercial
Para verificar se um lote de vinagre comercial atende ao padrão do Ministério da Agricultura (que exige teor mínimo de $4,0\%\,\text{m/V}$ de ácido acético, $\text{CH}_3\text{COOH}$, massa molar $= 60,0\,\text{g/mol}$), uma perita química pipetou uma alíquota de $20,0\,\text{mL}$ do vinagre, transferiu para um erlenmeyer, diluiu com um pouco de água destilada e adicionou três gotas de fenolftaleína.

A titulação foi conduzida gotejando-se da bureta uma solução padronizada de hidróxido de sódio ($\text{NaOH}$) $0,50\,\text{mol/L}$. O ponto de viragem (mudança persistente para rosa pálido) ocorreu quando a bureta acusou o consumo exato de $32,0\,\text{mL}$ de solução de $\text{NaOH}$.
A reação que ocorre é:
$$\text{CH}_3\text{COOH}_{(aq)} + \text{NaOH}_{(aq)} \to \text{CH}_3\text{COONa}_{(aq)} + \text{H}_2\text{O}_{(l)}$$
Determine:
a) A Molaridade ($\text{mol/L}$) de ácido acético presente no vinagre analisado.
b) A concentração comum em gramas por litro ($\text{g/L}$).
c) A porcentagem em massa/volume ($\%\,\text{m/V}$) e emita o parecer sobre a conformidade legal do produto.

**Resolução Passo a Passo:**

**Parte a) Molaridade do ácido no vinagre:**
A proporção estequiométrica entre o ácido monoácido e a base monobásica é de $1 : 1$.
No Ponto de Equivalência:
$$\mathcal{M}_{\text{ácido}} \cdot V_{\text{ácido}} = \mathcal{M}_{\text{base}} \cdot V_{\text{base}}$$
$$\mathcal{M}_{\text{ácido}} \times 20,0\,\text{mL} = 0,50\,\text{mol/L} \times 32,0\,\text{mL}$$
$$\mathcal{M}_{\text{ácido}} \times 20,0 = 16,0$$
$$\mathcal{M}_{\text{ácido}} = \frac{16,0}{20,0} = \mathbf{0,80\,mol/L}$$

**Parte b) Concentração comum em $\text{g/L}$:**
$$C = \mathcal{M} \cdot M_1 = 0,80\,\text{mol/L} \times 60,0\,\text{g/mol} = \mathbf{48,0\,g/L}$$

**Parte c) Porcentagem em massa/volume ($\%\,\text{m/V}$):**
Como temos $48,0\,\text{g}$ de ácido acético em $1.000\,\text{mL}$ ($1\,\text{L}$) de vinagre:
- Em $100\,\text{mL}$ de vinagre teremos:
  $$\%_{\text{m/V}} = \frac{48,0\,\text{g}}{1.000\,\text{mL}} \times 100\% = \mathbf{4,8\%\,m/V}$$
- **Parecer Pericial Legal:** O lote de vinagre analisado apresenta $4,8\%\,\text{m/V}$ de acidez acética, atendendo plenamente à exigência regulamentar do Ministério da Agricultura (mínimo de $4,0\%$), sendo liberado para comercialização e consumo humano.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Esquecer de balancear a equação química na neutralização. | O aluno aplica $\mathcal{M}_A V_A = \mathcal{M}_B V_B$ diretamente para $\text{H}_2\text{SO}_4$ e $\text{NaOH}$ sem considerar o coeficiente $2$ da base. | Lembre-se da proporção estequiométrica: cada mol de $\text{H}_2\text{SO}_4$ exige **dois mols de $\text{NaOH}$**. Multiplique $\mathcal{M}_A V_A$ pelo número de $\text{H}^+$ ou use a equação balanceada. |
| Calcular a concentração do excesso dividindo apenas pelo volume da solução que continha o reagente. | O aluno calcula $n_{\text{sobrante}} = 0,01\,\text{mol}$ e divide apenas pelos $400\,\text{mL}$ do ácido inicial. | A reação ocorreu na **mistura final total**. O reagente que sobrou está espalhado no volume combinado: $V_f = V_1 + V_2 = 1.000\,\text{mL}$. |
| Confundir o Titulante com o Titulado. | O aluno inverte as posições e coloca a solução desconhecida na bureta e a conhecida no erlenmeyer. | O **Titulante** (na bureta) é a solução-padrão de concentração rigorosamente conhecida. O **Titulado** (no erlenmeyer) é a amostra problema com concentração desconhecida. |
| Achar que a água destilada adicionada ao erlenmeyer antes de titular altera o resultado. | O aluno acha que ao adicionar água destilada para enxaguar a parede do erlenmeyer o cálculo da titulação será invalidado. | A adição de água ao erlenmeyer **não altera a quantidade de matéria em mols ($n_1$) de soluto** que foi pipetada originalmente. O número de gotas de titulante necessárias da bureta será rigorosamente o mesmo. |

---

## Conexões Interdisciplinares

- **Controle de Qualidade em Indústria de Laticínios:** A acidez do leite cru entregue pelas fazendas cooperadas é avaliada diariamente por titulação volumétrica com $\text{NaOH} \approx 0,11\,\text{M}$ (Graus Dornic, $^\circ\text{D}$). Leites com acidez acima de $18^\circ\text{D}$ indicam proliferação bacteriana de fermentação lática e são descartados por risco à saúde pública.
- **Engenharia Metalúrgica e Banhos Galvânicos:** O teor de cianeto e de íons de cromo hexavalente em banhos de cromação automotiva é auditado por titulação redox por permanganometria e iodometria para prevenir defeitos estruturais nas peças e intoxicações ocupacionais.
- **Oceanografia e Alcalinidade Marinha:** A titulação potencimétrica da alcalinidade total da água do mar permite monitorar a acidificação oceânica induzida pela absorção massiva de $\text{CO}_2$ atmosférico antropogênico, avaliando o risco de dissolução das conchas de carbonato de cálcio dos recifes de corais e plâncton calcário.
- **Farmácia Magistral e Ensaio de Pureza:** A pureza percentual de lotes de insumos farmacêuticos ativos (IFAs, como carbonato de cálcio, citrato de sódio e bicarbonato de sódio) exige titulação ácido-base ou complexométrica com EDTA em conformidade com as monografias oficiais da Farmacopeia Brasileira.

---

## Resumo para Revisão

- **Mistura com Reação:** Requer equação química balanceada $\to$ cálculo de mols iniciais ($n = \mathcal{M} \cdot V$) $\to$ identificação de reagente limitante e excesso.
- **Concentração Residual do Excesso:**
  $$\mathbf{\mathcal{M}_{\text{residual}} = \frac{n_{\text{sobrante}}}{V_f}}\quad(\text{onde } V_f = V_A + V_B)$$
- **Titulação Ácido-Base:** Técnica de análise quantitativa volumétrica.
  - *Bureta:* Titulante (concentração conhecida).
  - *Erlenmeyer:* Titulado (alíquota medida de concentração desconhecida).
  - *Indicador:* Revela o Ponto Final de viragem cromática.
- **Ponto de Equivalência Estequiométrico:**
  $$\mathbf{x \cdot \mathcal{M}_{\text{ácido}} \cdot V_{\text{ácido}} = y \cdot \mathcal{M}_{\text{base}} \cdot V_{\text{base}}}$$
- Próximo tópico recomendado na sequência curricular: [Pressão Máxima de Vapor e Diagramas de Fases](qui2-c04-obj1-pressao-vapor-diagrama-fases.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c03-obj2-mistura-com-reacao-titulacao-volumetria-exercicios.md`) utilizando a skill **Exercise Creator**.