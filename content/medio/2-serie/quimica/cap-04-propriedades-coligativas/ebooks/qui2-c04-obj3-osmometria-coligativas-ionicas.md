---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Propriedades Coligativas"
objeto_de_conhecimento: "Osmometria e Propriedades Coligativas em Soluções Iônicas"
habilidades: "EM13CNT101, EM13CNT202, EM13CNT301"
pré-requisitos: "Tonoscopia, Ebulioscopia e Crioscopia (qui2-c04-obj2-tonoscopia-ebulioscopia-crioscopia.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "40 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Osmose", "Membrana Semipermeável", "Pressão Osmótica", "Equação de Van't Hoff", "Osmose Reversa", "Dessalinização", "Solução Isotônica", "Solução Hipertônica", "Solução Hipotônica", "Plasmólise", "Turgência", "Fator de Correção de Van't Hoff", "Eletrólitos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Osmometria e Propriedades Coligativas em Soluções Iônicas

## Conceitos

### 1. O Fenômeno Físico da Osmose
A **Osmose** (do grego *osmos*, "impulso" ou "empurrão") é um dos fenômenos biofísicos mais onipresentes e fundamentais da natureza. Ocorre invariavelmente quando dois compartimentos contendo soluções aquosas de concentrações distintas — ou um compartimento com solvente puro e outro com solução — são separados por uma **Membrana Semipermeável (MSP)** (Feltre, 2004, p. 118).

Uma membrana semipermeável (como a membrana celular biológica, o peritônio, o celofane ou membranas poliméricas sintéticas de poliamida) possui microporos com diâmetro calibrado de escala nanométrica:
- Os poros permitem o trânsito livre e desimpedido das pequenas moléculas de água ($< 0,3\,\text{nm}$).
- Por outro lado, bloqueiam completamente a travessia de partículas maiores de solutos hidratados (como sacarose, proteínas, íons $\text{Na}^+, \text{Cl}^-, \text{K}^+$ e sulfato).

#### A Direção Espontânea do Fluxo Osmótico:
> *"O fluxo osmótico líquido espontâneo de solvente processa-se invariavelmente do **meio MENOS concentrado em soluto (meio hipotônico / mais diluído)** para o **meio MAIS concentrado em soluto (meio hipertônico)**, em uma tentativa entrópica contínua de diluir a solução mais concentrada até que se atinja a igualdade dos potenciais químicos da água em ambos os lados."*

```
     [ Solvente Puro ]   | MSP |   [ Solução Concentrada ]
        (Hipotônico)     |     |       (Hipertônico)
              =====================> 
             Fluxo Osmótico Espontâneo de Água
```

---

### 2. Pressão Osmótica ($\pi$) e a Osmometria
A **Osmometria** é o estudo quantitativo e a mensuração da **Pressão Osmótica** (simbolizada pela letra grega $\pi$, *pi*) das soluções (Atkins; Jones, 2018, p. 562).

Imagine um tubo em formato de "U" com solvente puro de um lado e solução do outro, separados por uma membrana semipermeável no fundo. A água migra espontaneamente para o compartimento da solução, elevando o nível líquido naquele braço até que o peso da coluna hidrostática acumulada exerça uma pressão mecânica capaz de barrar o avanço adicional da água.

#### Definição Oficial de Pressão Osmótica ($\pi$):
> *"Pressão Osmótica ($\pi$) é a **pressão mecânica externa exata que deve ser aplicada sobre o compartimento da solução mais concentrada** para impedir completamente a passagem espontânea de solvente através da membrana semipermeável, mantendo o sistema em equilíbrio estático."*

---

### 3. A Equação de Van't Hoff para a Pressão Osmótica
Em 1887, o químico holandês Jacobus Henricus van 't Hoff (laureado com o primeiríssimo Prêmio Nobel de Química da história, em 1901) deduziu que as moléculas de soluto dissolvidas em uma solução diluída comportam-se de forma termodinamicamente análoga às moléculas de um **gás ideal** confinado em um recipiente.

Ele formulou a celebre **Equação de Van't Hoff para a Pressão Osmótica**:

$$\mathbf{\pi \cdot V = n_1 \cdot R \cdot T}$$

Como a Molaridade da solução é $\mathcal{M} = \frac{n_1}{V}$, a equação assume sua forma mais prática e luminosa:

$$\mathbf{\pi = \mathcal{M} \cdot R \cdot T}$$

Onde:
- $\pi$ é a Pressão Osmótica em atmosferas ($\text{atm}$).
- $\mathcal{M}$ é a concentração molar do soluto em $\text{mol/L}$.
- $R$ é a constante universal dos gases perfeitos ($0,082\,\text{atm}\cdot\text{L}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$).
- $T$ é a temperatura absoluta em Kelvin ($T = \theta + 273$).
- *Observação:* A magnitude da pressão osmótica é espantosamente grande em comparação às outras propriedades coligativas! Uma solução aquosa comum de glicose $0,10\,\text{mol/L}$ a $27\,^\circ\text{C}$ gera uma pressão osmótica de:
  $$\pi = 0,10 \times 0,082 \times 300 = \mathbf{2,46\,atm}\quad(\approx 1.870\,\text{mmHg})$$
  Essa pressão descomunal seria capaz de sustentar uma coluna de água de mais de $25\text{ metros}$ de altura! Por essa razão monumental de sensibilidade manométrica, a osmometria é o método supremo da biologia molecular para determinar a massa molar de **macromoléculas gigantes**, como proteínas, polímeros sintéticos e fragmentos de DNA.

---

### 4. Osmose Reversa (Dessalinização da Água)
O que acontece se aplicarmos sobre a solução concentrada uma **pressão mecânica externa superior à sua pressão osmótica natural ($P_{\text{aplicada}} > \pi$)**?
- O equilíbrio é quebrado no sentido oposto: as moléculas de água são forçadas mechanicalmente a atravessar a membrana semipermeável sintética **no sentido inverso**, fluindo da solução concentrada para o compartimento de água pura.
- Este processo tecnológico inovador denomina-se **Osmose Reversa** (ou Osmose Inversa).
- *Aplicação Industrial Vital:* É a tecnologia hegemônica global utilizada nas usinas de **dessalinização da água do mar** (em países do Oriente Médio, como Israel, Emirados Árabes e Arábia Saudita, e no Nordeste brasileiro), convertendo água marinha salobra imprópria em água potável cristalina para milhões de seres humanos.

---

### 5. Tonicidade e Comportamento Osmótico Celular
Conforme a pressão osmótica comparativa entre o meio intracelular e o meio extracelular, classificam-se as soluções biológicas em:
1. **Soluções Isotônicas (ou Isoosmóticas):** Possuem a **mesma pressão osmótica** ($\pi_1 = \pi_2$). A velocidade de entrada de água na célula iguala-se à velocidade de saída. Não há variação no volume celular. O sangue humano é isotônico ao soro fisiológico ($\text{NaCl } 0,9\%\,\text{m/V}$) e ao soro glicosado a $5\%\,\text{m/V}$.
2. **Soluções Hipertônicas:** O meio externo possui **pressão osmótica superior** à da célula ($\pi_{\text{ext}} > \pi_{\text{int}}$, mais concentrado). A célula perde água por osmose para o meio:
   - Em células animais (hemácias): murcham e enrugam, fenômeno denominado **Crenação**.
   - Em células vegetais: o vacúolo perde água e o citoplasma descola-se da parede celular celulósica rígida, fenômeno denominado **Plasmólise**.
3. **Soluções Hipotônicas:** O meio externo possui **pressão osmótica inferior** à da célula ($\pi_{\text{ext}} < \pi_{\text{int}}$, mais diluído). A água entra maciçamente na célula por osmose:
   - Em células animais (hemácias): incham descontroladamente até que a membrana plasmática frágil se rompe (**Lise Celular ou Hemólise**). É por isso que jamais se pode injetar água destilada pura na veia de um paciente!
   - Em células vegetais: a água entra até que a pressão interna de parede celular (pressão de turgor) barre a entrada de água, mantendo a célula túrgida e ereta (**Turgência**), sem sofrer rompimento graças à resistência mecânica da parede de celulose.

---

### 6. Propriedades Coligativas em Soluções Eletrolíticas (Iônicas): O Fator de Van't Hoff ($i$)
Todas as equações clássicas de Raoult vistas para solutos moleculares pressupõem que cada molécula adicionada permanece como uma única partícula autônoma em solução ($\text{glicose} \to 1\,\text{glicose}$).
No entanto, quando dissolvemos um **soluto eletrolítico** (um sal como $\text{NaCl}$ ou um ácido forte como $\text{HCl}$), ele sofre **dissociação iônica ou ionização**, multiplicando o número de partículas dispersas no meio (Feltre, 2004, p. 128):
$$\text{NaCl}_{(s)} \xrightarrow{\text{H}_2\text{O}} \text{Na}^+_{(aq)} + \text{Cl}^-_{(aq)}\quad(1\,\text{mol de sal} \to \mathbf{2\,mols de partículas})$$

Como as propriedades coligativas dependem exclusivamente do **número total de partículas**, uma solução $0,1\,\text{M}$ de $\text{NaCl}$ causará um efeito coligativo aproximadamente **duas vezes mais intenso** do que uma solução $0,1\,\text{M}$ de glicose!

Para corrigir as equações coligativas para eletrólitos reais, Van't Hoff introduziu o **Fator de Correção de Van't Hoff ($i$)**:

$$\mathbf{i = \frac{\text{Número total de partículas reais em solução}}{\text{Número de fórmulas unitárias dissolvidas}}}$$

#### Dedução da Equação de Van't Hoff para Eletrólitos:
Considere a dissolução de $1\,\text{mol}$ de um eletrólito que se dissocia liberando $q$ íons por fórmula unitária (ex: para $\text{NaCl}$, $q = 2$; para $\text{CaCl}_2$, $q = 3$; para $\text{Al}_2(\text{SO}_4)_3$, $q = 2 + 3 = 5$), com grau de dissociação iônica $\alpha$:
- Mols de eletrólito que dissociaram: $\alpha$
- Mols de eletrólito que permaneceram não dissociados: $1 - \alpha$
- Mols de íons produzidos pela dissociação: $q \cdot \alpha$
- Número total de partículas presentes no equilíbrio:
  $$i = (1 - \alpha) + q \cdot \alpha = 1 - \alpha + q\alpha = \mathbf{1 + \alpha(q - 1)}$$

$$\mathbf{i = 1 + \alpha(q - 1)}$$

- **Caso Especial de Eletrólito Forte ($\alpha = 100\% = 1$):**
  $$i = 1 + 1(q - 1) = \mathbf{q}$$
  O fator de Van't Hoff iguala-se simplesmente ao número total de íons gerados na dissociação!
  - Para $\text{NaCl}$ ($\alpha = 1$): $q = 2 \implies \mathbf{i = 2}$.
  - Para $\text{Na}_2\text{SO}_4$ ($\alpha = 1$): $q = 3 \implies \mathbf{i = 3}$.
  - Para $\text{AlCl}_3$ ($\alpha = 1$): $q = 4 \implies \mathbf{i = 4}$.
- **Caso Especial de Soluto Não Eletrólito Molecular ($\alpha = 0\%$):**
  $$i = 1 + 0(q - 1) = \mathbf{1}$$

#### As Quatro Leis Coligativas Corrigidas para Eletrólitos:
1. **Tonoscopia:** $\frac{\Delta p}{p_0} = x_1 \cdot \mathbf{i} \approx K_t \cdot W \cdot \mathbf{i}$
2. **Ebulioscopia:** $\mathbf{\Delta t_e = K_e \cdot W \cdot i}$
3. **Crioscopia:** $\mathbf{\Delta t_c = K_c \cdot W \cdot i}$
4. **Osmometria:** $\mathbf{\pi = \mathcal{M} \cdot R \cdot T \cdot i}$

---

## Exemplos (Na Prática)

### Exemplo 1: Comparação da Intensidade de Efeitos Coligativos
Considere quatro soluções aquosas diluídas de diferentes solutos, preparadas na mesmíssima concentração de $0,10\,\text{mol/L}$:
- Frasco 1: Glicose ($\text{C}_6\text{H}_{12}\text{O}_6$, molecular).
- Frasco 2: Cloreto de sódio ($\text{NaCl}$, iônico, $\alpha = 100\%$).
- Frasco 3: Cloreto de cálcio ($\text{CaCl}_2$, iônico, $\alpha = 100\%$).
- Frasco 4: Sulfato de alumínio [$\text{Al}_2(\text{SO}_4)_3$, iônico, $\alpha = 100\%$].

Ordene as quatro soluções em ordem:
a) Crescente de pressão máxima de vapor na mesma temperatura.
b) Crescente de temperatura de início de ebulição ($T_e$).
c) Decrescente de temperatura de congelamento ($T_c$, da que congela mais quente para a que congela mais frio).
d) Crescente de pressão osmótica ($\pi$).

**Resolução Passo a Passo e Análise de Partículas Efetivas ($\mathcal{M}_{\text{efetiva}} = \mathcal{M} \cdot i$):**
1. **Cálculo do fator $i$ e da concentração efetiva de partículas para cada frasco:**
   - **Frasco 1 (Glicose):** Molecular ($\alpha = 0$) $\implies i = 1$.
     $$\mathcal{M}_{\text{efetiva}} = 0,10 \times 1 = \mathbf{0,10\,mol/L de partículas}$$
   - **Frasco 2 ($\text{NaCl}$):** $\text{NaCl} \to 1\,\text{Na}^+ + 1\,\text{Cl}^- \implies q = 2 \implies i = 2$.
     $$\mathcal{M}_{\text{efetiva}} = 0,10 \times 2 = \mathbf{0,20\,mol/L de partículas}$$
   - **Frasco 3 ($\text{CaCl}_2$):** $\text{CaCl}_2 \to 1\,\text{Ca}^{2+} + 2\,\text{Cl}^- \implies q = 3 \implies i = 3$.
     $$\mathcal{M}_{\text{efetiva}} = 0,10 \times 3 = \mathbf{0,30\,mol/L de partículas}$$
   - **Frasco 4 [$\text{Al}_2(\text{SO}_4)_3$]:** $\text{Al}_2(\text{SO}_4)_3 \to 2\,\text{Al}^{3+} + 3\,\text{SO}_4^{2-} \implies q = 5 \implies i = 5$.
     $$\mathcal{M}_{\text{efetiva}} = 0,10 \times 5 = \mathbf{0,50\,mol/L de partículas}$$

2. **Ordenações:**
   - **Ordem crescente de Pressão de Vapor:** Quanto mais partículas, MAIOR é o abaixamento da pressão de vapor, logo MENOR é a pressão de vapor resultante:
     $$\mathbf{\text{Al}_2(\text{SO}_4)_3 < \text{CaCl}_2 < \text{NaCl} < \text{Glicose}}$$
   - **Ordem crescente de Ponto de Ebulição:** Quanto mais partículas, MAIOR é a elevação ebuliométrica ($T_e$ mais alto):
     $$\mathbf{\text{Glicose} < \text{NaCl} < \text{CaCl}_2 < \text{Al}_2(\text{SO}_4)_3}$$
   - **Ordem decrescente de Ponto de Congelamento:** O ponto mais alto de congelamento (mais perto de zero) pertence à solução com menos partículas; a que tem mais partículas congela em temperatura mais negativa:
     $$\mathbf{\text{Glicose } (T_c \approx -0,19^\circ\text{C}) > \text{NaCl } (-0,37^\circ\text{C}) > \text{CaCl}_2\ (-0,56^\circ\text{C}) > \text{Al}_2(\text{SO}_4)_3\ (-0,93^\circ\text{C})}$$
   - **Ordem crescente de Pressão Osmótica:** Proporcional direta ao número de partículas ($\pi = \mathcal{M}_{\text{ef}} R T$):
     $$\mathbf{\text{Glicose} < \text{NaCl} < \text{CaCl}_2 < \text{Al}_2(\text{SO}_4)_3}$$

---

### Exemplo 2: Determinação do Grau de Dissociação Iônica ($\alpha$) a partir de Dados Crioscópicos
Dissolveu-se $0,10\,\text{mol}$ de um sal genérico binário $\text{AB}$ em $1,0\,\text{kg}$ de água pura ($W = 0,10\,\text{mol/kg}$). O início da solidificação da solução ocorreu a $-0,335\,^\circ\text{C}$.
Dado: $K_c = 1,86\,^\circ\text{C}\cdot\text{kg}\cdot\text{mol}^{-1}$.
Calcule o grau de dissociação iônica ($\alpha$) desse sal em porcentagem.

**Resolução Passo a Passo:**
1. **Determinação de $\Delta t_c$ e do Fator de Van't Hoff ($i$):**
   $$\Delta t_c = 0,000\,^\circ\text{C} - (-0,335\,^\circ\text{C}) = 0,335\,^\circ\text{C}$$
   Pela fórmula corrigida:
   $$\Delta t_c = K_c \cdot W \cdot i \implies i = \frac{\Delta t_c}{K_c \cdot W}$$
   $$i = \frac{0,335}{1,86 \times 0,10} = \frac{0,335}{0,186} \approx \mathbf{1,80}$$
2. **Cálculo de $\alpha$:**
   Para o sal binário $\text{AB} \to \text{A}^+ + \text{B}^- \implies q = 2$.
   $$i = 1 + \alpha(q - 1)$$
   $$1,80 = 1 + \alpha(2 - 1)$$
   $$1,80 = 1 + \alpha \implies \alpha = 1,80 - 1 = \mathbf{0,80}$$
- **Conclusão:** O grau de dissociação iônica do sal nessa solução é de exatamente **$80\%$**.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Esquecer de multiplicar a molaridade pelo fator $i$ ao comparar soluções de eletrólitos com moleculares. | O aluno diz que $\text{NaCl}$ $0,1\,\text{M}$ tem o mesmo ponto de congelamento que glicose $0,1\,\text{M}$. | O $\text{NaCl}$ dissocia-se em dois íons ($\text{Na}^+$ e $\text{Cl}^-$), gerando o **dobro de partículas** em solução ($0,2\,\text{M}$). Seu efeito coligativo é duas vezes maior. |
| Inverter o sentido do fluxo osmótico espontâneo. | O estudante acha que a água vai do meio concentrado para o diluído. | A osmose espontânea da água ocorre sempre do **meio MENOS concentrado (hipotônico)** para o **meio MAIS concentrado (hipertônico)**. A água busca diluir o soluto. |
| Achar que células vegetais sofrem lise (estouro) em meio hipotônico como as hemácias. | O aluno assume que colocar uma alface na água pura fará suas células explodirem. | Células vegetais possuem **parede celular celulósica rígida** que exerce pressão contrária mecânica (pressão de turgor), impedindo o rompimento da célula. |
| Supor que a osmose reversa é um processo espontâneo. | O aluno acha que a dessalinização ocorre sem gasto de energia. | A osmose reversa exige a aplicação forçada de **pressões mecânicas altíssimas ($> 60\,\text{atm}$)** geradas por bombas industriais de alta potência, demandando elevado consumo de eletricidade. |

---

## Conexões Interdisciplinares

- **Fisiologia Renal e Mecanismo de Contracorrente:** Na alça de Henle dos néfrons nos rins humanos, a hipertonicidade extrema da medula renal (mantida por bombeamento de ureia e cloreto de sódio) força a reabsorção osmótica passiva maciça de água do filtrado glomerular de volta aos capilares sanguíneos, concentrando a urina e evitando a desidratação fatal do organismo.
- **Tecnologia de Alimentos e Métodos Antigos de Conservação:** A técnica milenar de conservar carnes por salgação (carne-de-sol, charque, bacalhau) e frutas em calda saturada de açúcar apoia-se inteiramente na pressão osmótica: o meio externo altamente hipertônico desidrata por osmose violenta as bactérias e fungos decompositores que tentem colonizar o alimento, provocando sua plasmólise e morte celular antes que causem putrefação.
- **Botânica e Ascensão da Seiva Bruta:** Em sequoias gigantes que ultrapassam $100\text{ metros}$ de altura, a pressão osmótica radicular atua em sinergia com a Teoria de Tensão-Coesão de Dixon (transpiração estomática nas folhas criando pressão negativa) para puxar continuamente toneladas de seiva mineral das raízes até a copa contra a gravidade terrestre.
- **Hemodiálise e Rim Artificial:** Em pacientes nefropatas, a remoção do excesso de líquido acumulado no organismo durante a sessão de hemodiálise apoia-se no controle da ultrafiltração osmótica e por gradiente de pressão transmembrana nos capilares do dialisador.

---

## Resumo para Revisão

- **Osmose:** Fluxo espontâneo de solvente do meio hipotônico (menos concentrado) para o meio hipertônico (mais concentrado) através de Membrana Semipermeável.
- **Pressão Osmótica ($\pi$):** Pressão mecânica que deve ser aplicada sobre a solução concentrada para impedir a osmose.
  $$\mathbf{\pi = \mathcal{M} \cdot R \cdot T}$$
- **Osmose Reversa:** Aplicação de $P > \pi$ sobre a solução, forçando a água pura a sair de água salobra/marinha (Dessalinização).
- **Tonicidade Celular:** Isotônica (equilíbrio), Hipertônica (crenação em hemácias / plasmólise em vegetais) e Hipotônica (hemólise / turgência).
- **Fator de Van't Hoff ($i$):** Corrige o número de partículas em eletrólitos que sofrem dissociação:
  $$\mathbf{i = 1 + \alpha(q - 1)}$$
  (Para eletrólitos $100\%$ dissociados, $i = q$).
- **Multiplicador Universal Coligativo:** $\Delta p$, $\Delta t_e$, $\Delta t_c$ e $\pi$ devem ser sempre multiplicados por $i$ em soluções iônicas.
- Próximo tópico recomendado na sequência curricular: [Calorimetria Química, Entalpia e Processos Endotérmicos e Exotérmicos](qui2-c05-obj1-calorimetria-entalpia-processos.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c04-obj3-osmometria-coligativas-ionicas-exercicios.md`) utilizando a skill **Exercise Creator**.