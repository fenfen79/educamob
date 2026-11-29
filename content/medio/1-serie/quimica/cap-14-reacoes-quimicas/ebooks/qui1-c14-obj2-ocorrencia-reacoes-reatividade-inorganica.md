---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Reações Químicas e Equações"
objeto_de_conhecimento: "Condições de Ocorrência e Reatividade nas Reações Inorgânicas"
habilidades: "EM13CNT101, EM13CNT104, EM13CNT301"
pré-requisitos: "Equações Químicas, Balanceamento e Classificação (qui1-c14-obj1-equacoes-balanceamento-classificacao.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Condições de Ocorrência", "Reações de Simples Troca", "Fila de Reatividade dos Metais", "Fila de Reatividade dos Ametais", "Condições de Berthollet", "Reações de Dupla Troca", "Precipitação", "Eletrólito Fraco"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Condições de Ocorrência e Reatividade nas Reações Inorgânicas

## Conceitos

### 1. A Questão Termodinâmica: Toda Mistura Reage?
Na prática de laboratório, não basta misturar duas substâncias em um tubo de ensaio para que uma transformação química ocorra espontaneamente. Se colocarmos uma moeda de ouro dentro de uma solução de ácido clorídrico, ou se misturarmos uma solução de cloreto de sódio com uma de nitrato de potássio, nada acontece: não há formação de precipitado, desprendimento de gás, mudança de cor ou liberação de calor (Atkins; Jones, 2018, p. 126).

Para prever teoricamente **se uma reação química ocorre ou não**, a química inorgânica estabelece critérios rigorosos baseados na **termodinâmica de reatividade eletroquímica** (para reações de simples troca) e no **equilíbrio de fases e ionização** (para reações de dupla troca).

---

### 2. Condições de Ocorrência das Reações de Simples Troca (Deslocamento)
Uma reação de simples troca ($A + BC \to AC + B$) envolve a transferência de elétrons (oxirredução). A regra termodinâmica fundamental é universal e absoluta:
> *"Uma reação de simples troca só ocorre espontaneamente se a substância simples reagente ($A$) for **mais reativa** do que o elemento ($B$) que ela pretende deslocar da substância composta."*

#### A) A Fila de Reatividade Eletroquímica dos Metais
A reatividade de um metal mede a sua **facilidade em oxidar-se**, ou seja, em perder elétrons, formar cátions e atuar como agente redutor. Organizando os metais em ordem decrescente de seu potencial de oxidação padrão ($E^\circ_{\text{ox}}$), obtém-se a célebre **Fila de Reatividade dos Metais**:

```
+ REATIVOS (Oxidam-se mais fácil)  --------------------------------------------------->  - REATIVOS (Metais Nobres)
Metais Alcalinos > Metais Alcalinoterrosos > Alumínio (Al) > Metais Comuns (Zn, Fe, Ni, Pb...) > HIDROGÊNIO (H) > Metais Nobres (Cu, Hg, Ag, Pt, Au)
```

Fila completa detalhada em ordem estritamente decrescente de reatividade:
$$\mathbf{Li > K > Ba > Sr > Ca > Na > Mg > Al > Mn > Zn > Cr > Fe > Ni > Sn > Pb > [H] > Cu > Hg > Ag > Pt > Au}$$

*Consequências Práticas Cruciais da Fila dos Metais:*
1. **Reação com Ácidos Diluídos ($\text{H}^+$):** Apenas os metais situados **antes do Hidrogênio** na fila (como $\text{Na, Mg, Zn, Fe}$) têm potencial eletroquímico suficiente para deslocar o $\text{H}^+$ de ácidos diluídos, oxidando-se e liberando bolhas do gás hidrogênio ($\text{H}_2\uparrow$):
   $$\text{Zn}_{(s)} + 2\,\text{HCl}_{(aq)} \to \mathbf{ZnCl_{2(aq)} + H_{2(g)}\uparrow}\quad\mathbf{(OCORRE!)}$$
2. **Metais Nobres ($\text{Cu, Hg, Ag, Pt, Au}$):** Estão posicionados **depois do Hidrogênio**. Portanto, **NÃO REAGEM com ácidos comuns** como $\text{HCl}$ diluído:
   $$\text{Cu}_{(s)} + \text{HCl}_{(aq)} \to \mathbf{N\tilde{A}O\ OCORRE!}$$
   (Metais nobres reagem apenas com ácidos fortemente oxidantes, como $\text{HNO}_3$ ou água régia, por mecanismos redox mais complexos).
3. **Deslocamento Mútuo entre Metais em Solução:**
   - O ferro é mais reativo que o cobre ($\text{Fe} > \text{Cu}$):
     $$\text{Fe}_{(s)} + \text{CuSO}_{4(aq)} \to \mathbf{FeSO_{4(aq)} + Cu_{(s)}}\quad\mathbf{(OCORRE!)}$$
     O prego de ferro recobre-se de uma camada avermelhada de cobre metálico reduzido.
   - O inverso é impossível:
     $$\text{Cu}_{(s)} + \text{FeSO}_{4(aq)} \to \mathbf{N\tilde{A}O\ OCORRE!}$$

#### B) A Fila de Reatividade dos Ametais
A reatividade de um ametal mede a sua **facilidade em reduzir-se**, ou seja, em receber elétrons, formar ânions e atuar como agente oxidante. Como a capacidade de atrair elétrons depende diretamente da **eletronegatividade**, a fila decrescente de reatividade dos ametais coincide rigorosamente com a clássica fila decrescente de eletronegatividade de Pauling (Feltre, 2004, p. 202):

$$\mathbf{F > O > Cl > Br > I > S > C > P}$$

- O gás cloro ($\text{Cl}_2$) é mais reativo que o bromo ($\text{Cl} > \text{Br}$), conseguindo deslocá-lo de seus haletos:
  $$\text{Cl}_{2(g)} + 2\,\text{KBr}_{(aq)} \to \mathbf{2\,KCl_{(aq)} + Br_{2(l)}}\quad\mathbf{(OCORRE!)}$$
- O iodo não consegue deslocar o cloro ($\text{I} < \text{Cl}$):
  $$\text{I}_{2(s)} + \text{NaCl}_{(aq)} \to \mathbf{N\tilde{A}O\ OCORRE!}$$

---

### 3. Condições de Ocorrência das Reações de Dupla Troca (As Regras de Berthollet)
Em uma reação de dupla troca entre eletrólitos em solução aquosa ($AB + CD \to AD + CB$), os íons estão inicialmente todos livres e dispersos na água. Para que a reação ocorra de fato e não seja meramente uma mistura estéril de íons espectadores, é imperativo que o equilíbrio seja deslocado no sentido direto.

O químico francês Claude Louis Berthollet estabeleceu as **Três Condições Mandatórias de Ocorrência**. Uma reação de dupla troca só ocorre se **pelo menos um dos produtos formados for**:

#### Condição 1: Formação de um Precipitado (Composto Insolúvel $\downarrow$)
Se a combinação de um cátion com um ânion formar um sal, hidróxido ou óxido insolúvel segundo as regras de solubilidade, esses íons empacotam-se na rede cristalina e abandonam a fase aquosa, forçando a ocorrência da reação:
$$\text{AgNO}_{3(aq)} + \text{NaCl}_{(aq)} \to \mathbf{AgCl_{(s)}\downarrow}\text{ (precipitado branco insolúvel)} + \text{NaNO}_{3(aq)}\quad\mathbf{(OCORRE!)}$$
$$\text{Na}_2\text{SO}_{4(aq)} + \text{BaCl}_{2(aq)} \to \mathbf{BaSO_{4(s)}\downarrow}\text{ (precipitado branco)} + 2\,\text{NaCl}_{(aq)}\quad\mathbf{(OCORRE!)}$$

#### Condição 2: Formação de uma Substância Volátil ou Gás ($\uparrow$)
Se um dos produtos gerados possuir ponto de ebulição baixo ou for instável, escapando da solução líquida na forma gasosa para a atmosfera, o equilíbrio é deslocado irreversivelmente:
1. **Formação de Ácidos Gasosos Voláteis:**
   $$\text{NaCl}_{(s)} + \text{H}_2\text{SO}_{4(\text{conc})} \to \text{NaHSO}_{4(s)} + \mathbf{HCl_{(g)}\uparrow}\text{ (gás volátil)}\quad\mathbf{(OCORRE!)}$$
   $$\text{FeS}_{(s)} + 2\,\text{HCl}_{(aq)} \to \text{FeCl}_{2(aq)} + \mathbf{H_2S_{(g)}\uparrow}\text{ (gás sulfídrico com cheiro de ovo podre)}\quad\mathbf{(OCORRE!)}$$
2. **Reação com Carbonatos (Decomposição do $\text{H}_2\text{CO}_3$):**
   Ao atacar qualquer carbonato ou bicarbonato com um ácido forte, forma-se ácido carbônico instável que se decompõe em água e efervesce gás carbônico:
   $$\text{CaCO}_{3(s)} + 2\,\text{HCl}_{(aq)} \to \text{CaCl}_{2(aq)} + \mathbf{H_2O_{(l)} + CO_{2(g)}\uparrow}\quad\mathbf{(OCORRE!)}$$
3. **Reação com Sais de Amônio e Bases Fortes (Liberação de Amônia):**
   Ao aquecer sais de amônio com bases fortes, forma-se hidróxido de amônio que se decompõe liberando gás amônia:
   $$\text{NH}_4\text{Cl}_{(aq)} + \text{NaOH}_{(aq)} \to \text{NaCl}_{(aq)} + \mathbf{H_2O_{(l)} + NH_{3(g)}\uparrow}\quad\mathbf{(OCORRE!)}$$

#### Condição 3: Formação de um Eletrólito Fraco (Menos Ionizado que os Reagentes)
Se um dos produtos for uma substância molecular fracamente ionizada (baixo $\alpha$), os íons combinam-se para formar moléculas neutras estáveis, reduzindo a concentração de íons livres na solução:
- O caso supremo é a **formação de Água Líquida ($\text{H}_2\text{O}$)** nas reações clássicas de neutralização entre ácidos e bases:
  $$\text{HCl}_{(aq)} + \text{NaOH}_{(aq)} \to \text{NaCl}_{(aq)} + \mathbf{H_2O_{(l)}}\quad(\alpha_{\text{água}} \approx 10^{-7}\%)\quad\mathbf{(OCORRE!)}$$
- Outro exemplo: Formação de um ácido fraco a partir de um sal e um ácido mais forte:
  $$\text{NaC}_2\text{H}_3\text{O}_{2(aq)} + \text{HCl}_{(aq)} \to \text{NaCl}_{(aq)} + \mathbf{HC_2H_3O_{2(aq)}}\text{ (ácido acético fraco, }\alpha \approx 1,3\%)\quad\mathbf{(OCORRE!)}$$

---

### 4. Quando a Reação de Dupla Troca NÃO OCORRE
Se misturarmos duas soluções aquosas de eletrólitos solúveis e fortes em que **todos os possíveis produtos também forem eletrólitos fortes e solúveis** (sem precipitado, sem gás e sem eletrólito fraco), **NÃO OCORRE NENHUMA REAÇÃO QUÍMICA**.
- Considere a mistura de nitrato de sódio com cloreto de potássio:
  $$\text{NaNO}_{3(aq)} + \text{KCl}_{(aq)} \to \text{NaCl}_{(aq)} + \text{KNO}_{3(aq)}$$
- Escrevendo a equação na forma iônica real:
  $$\text{Na}^+ + \text{NO}_3^- + \text{K}^+ + \text{Cl}^- \to \text{Na}^+ + \text{Cl}^- + \text{K}^+ + \text{NO}_3^-$$
  Todos os íons permanecem exatamente nos mesmos estados termodinâmicos dispersos antes e depois da mistura. O resultado é meramente uma solução física mista contendo quatro íons espectadores inertes. **Reação Nula!**

---

## Exemplos (Na Prática)

### Exemplo 1: Diagnóstico de Ocorrência em Três Ensaios de Simples Troca
Analise se ocorrem ou não as transformações químicas abaixo e justifique com base na fila de reatividade:
1. $\text{Mg}_{(s)} + \text{ZnSO}_{4(aq)} \to$ ?
2. $\text{Cu}_{(s)} + 2\,\text{AgNO}_{3(aq)} \to$ ?
3. $\text{Ag}_{(s)} + \text{HCl}_{(aq)} \to$ ?

**Resolução Passo a Passo:**
1. **$\text{Mg}$ frente ao $\text{ZnSO}_4$:**
   Na fila dos metais: $\text{Mg} > \text{Zn}$. O magnésio é mais eletropositivo e possui maior potencial de oxidação do que o zinco. Logo, o magnésio oxida-se a $\text{Mg}^{2+}$ e reduz o zinco a $\text{Zn}^0$.
   - **Resultado: OCORRE!**
     $$\mathbf{Mg_{(s)} + ZnSO_{4(aq)} \to MgSO_{4(aq)} + Zn_{(s)}}$$
2. **$\text{Cu}$ frente ao $\text{AgNO}_3$:**
   Na fila dos metais: $\text{Cu} > \text{Ag}$. O cobre metálico é mais reativo que a prata. Logo, o cobre desloca a prata da solução aquosa:
   - **Resultado: OCORRE!**
     $$\mathbf{Cu_{(s)} + 2\,AgNO_{3(aq)} \to Cu(NO_3)_{2(aq)} + 2\,Ag_{(s)}}$$
     A solução adquire cor azulada típica do íon $\text{Cu}^{2+}$ e formam-se agulhas brilhantes de prata metálica sobre o cobre.
3. **$\text{Ag}$ frente ao $\text{HCl}$:**
   Na fila dos metais: o hidrogênio é mais reativo que a prata ($\text{H} > \text{Ag}$). A prata é um metal nobre e não possui força redutora suficiente para ceder elétrons para o próton $\text{H}^+$.
   - **Resultado: NÃO OCORRE!**

---

### Exemplo 2: O Teste de Efervescência de Bicarbonato com Vinagre
Quando se adiciona vinagre (ácido acético aquoso) sobre uma colher de bicarbonato de sódio $(\text{NaHCO}_3)$, ocorre uma intensa e instantânea efervescência espumosa com liberação de gás. Explique por que essa reação de dupla troca ocorre segundo os critérios de Berthollet.

**Resolução Físico-Química:**
1. A equação de dupla troca entre o ácido acético e o sal é:
   $$\text{CH}_3\text{COOH}_{(aq)} + \text{NaHCO}_{3(s)} \to \text{CH}_3\text{COONa}_{(aq)} + \text{H}_2\text{CO}_{3(aq)}$$
2. O ácido formado é o ácido carbônico $(\text{H}_2\text{CO}_3)$.
3. O ácido carbônico é termodinamicamente instável em condições ambientes e sofre pirólise/decomposição espontânea imediata:
   $$\text{H}_2\text{CO}_{3(aq)} \to \mathbf{H_2O_{(l)} + CO_{2(g)}\uparrow}$$
4. Equação global:
   $$\mathbf{CH_3COOH_{(aq)} + NaHCO_{3(s)} \to CH_3COONa_{(aq)} + H_2O_{(l)} + CO_{2(g)}\uparrow}$$
5. **Conclusão:** A reação é plenamente favorecida e ocorre vigorosamente porque atende simultaneamente a **duas condições de Berthollet**: a formação de uma espécie volátil gasosa que escapa do sistema ($\text{CO}_2\uparrow$) e a formação de um eletrólito muito fraco ($\text{H}_2\text{O}$).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que o ouro ou a prata reagem com ácido clorídrico comum liberando gás hidrogênio. | O aluno deduz que todo metal reage com todo ácido. | Metais nobres ($\text{Cu, Hg, Ag, Pt, Au}$) estão situados **depois do hidrogênio** na fila de reatividade. Eles **não conseguem deslocar o $\text{H}_2$ de ácidos comuns**. |
| Acreditar que a mistura de $\text{NaCl}_{(aq)}$ com $\text{KNO}_{3(aq)}$ produz uma reação química real. | O estudante apenas troca as letras no papel e escreve uma equação falsa. | Na água, todos os quatro íons ($\text{Na}^+, \text{Cl}^-, \text{K}^+, \text{NO}_3^-$) permanecem solúveis e dissociados. Não há precipitado, gás ou água formada; portanto, a **reação é nula (não ocorre)**. |
| Inverter a fila de reatividade dos ametais. | O aluno acha que o iodo é mais reativo que o flúor porque o iodo tem maior massa atômica. | Em ametais, maior reatividade significa **maior facilidade de receber elétrons (eletronegatividade)**. A ordem correta é decrescente: $\mathbf{F > O > Cl > Br > I > S}$. O Flúor é o mais reativo de todos. |
| Ignorar a decomposição do $\text{H}_2\text{CO}_3$ ao balancear reações de carbonatos. | O estudante escreve o $\text{H}_2\text{CO}_3$ como produto final estável. | O ácido carbônico em solução livre decompõe-se quase que instantaneamente em **$\text{H}_2\text{O} + \text{CO}_2\uparrow$**. Deve-se sempre registrar os produtos decompostos na equação final. |

---

## Conexões Interdisciplinares

- **Engenharia de Dutos e Proteção Catódica:** Oleodutos de ferro enterrados são conectados por cabos a blocos de magnésio ou zinco colocados no solo. Como $\text{Mg} > \text{Fe}$ e $\text{Zn} > \text{Fe}$ na fila de reatividade, o magnésio oxida-se prioritariamente (ânodo de sacrifício), fornecendo elétrons que mantêm o ferro em estado reduzido, impedindo vazamentos ecológicos de óleo.
- **Metalurgia Extrativa e Cimentação:** O método hidrometalúrgico de cimentação do cobre utiliza sucatas de ferro trituradas imersas em lixiviados de sulfato de cobre ($\text{Fe} + \text{Cu}^{2+} \to \text{Fe}^{2+} + \text{Cu}\downarrow$) para precipitar toneladas de cobre metálico puro com baixo custo energético.
- **Tratamento de Água e Abrandamento:** Águas duras ricas em íons $\text{Ca}^{2+}$ e $\text{Mg}^{2+}$ provocam incrustações calcárias em caldeiras industriais. O tratamento de abrandamento químico adiciona barrilha ($\text{Na}_2\text{CO}_3$) e cal hidratada para forçar a precipitação por dupla troca de carbonato de cálcio insolúvel ($\text{CaCO}_3\downarrow$).
- **Gastroenterologia e Diagnóstico de Refluxo:** O teste respiratório da urease para diagnóstico da bactéria gástrica *Helicobacter pylori* detecta a produção de gás carbônico marcado isotopicamente ($\text{CO}_2\uparrow$) liberado no hálito do paciente pela hidrólise da ureia na mucosa estomacal.

---

## Resumo para Revisão

- **Simples Troca ($A + BC \to AC + B$):** Ocorre apenas se $A$ for mais reativo que $B$.
- **Fila dos Metais:** $\text{Metais Alcalinos} > \text{Alcalinoterrosos} > \text{Al} > \text{Metais Comuns (Zn, Fe...)} > \mathbf{H} > \text{Metais Nobres (Cu, Hg, Ag, Pt, Au)}$. Metais antes do $\text{H}$ reagem com ácidos liberando $\text{H}_2\uparrow$; metais nobres não reagem com ácidos simples.
- **Fila dos Ametais:** $\mathbf{F > O > Cl > Br > I > S}$ (ordem de eletronegatividade decrescente).
- **Dupla Troca ($AB + CD \to AD + CB$):** Critérios de Berthollet. Ocorre se formar pelo menos um produto:
  1. *Insolúvel:* Precipitado sólido ($\text{AgCl}, \text{BaSO}_4$).
  2. *Volátil / Gás:* Ácidos voláteis ou gases instáveis ($\text{CO}_2\uparrow, \text{SO}_2\uparrow, \text{H}_2\text{S}\uparrow, \text{NH}_3\uparrow$).
  3. *Eletrólito Fraco:* Água ($\text{H}_2\text{O}$) em neutralizações, ou ácidos fracos.
- Se todos os reagentes e produtos forem solúveis e fortes: **A reação não ocorre (mistura inerte)**.
- Próximo tópico recomendado na sequência curricular: [Unidade de Massa Atômica ($u$), Massa Atômica e Massa Molecular](qui1-c15-obj1-massa-atomica-massa-molecular.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c14-obj2-ocorrencia-reacoes-reatividade-inorganica-exercicios.md`) utilizando a skill **Exercise Creator**.
