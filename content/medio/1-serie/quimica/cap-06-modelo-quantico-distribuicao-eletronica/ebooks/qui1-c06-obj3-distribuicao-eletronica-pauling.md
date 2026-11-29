---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Estrutura Atômica Moderna"
objeto_de_conhecimento: "Distribuição Eletrônica: Diagrama de Linus Pauling"
habilidades: "EM13CNT201, EM13CNT302"
pré-requisitos: "Modelo dos Orbitais Atômicos e Números Quânticos (qui1-c06-obj2-orbitais-atomicos-numeros-quanticos.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Distribuição Eletrônica", "Linus Pauling", "Princípio de Aufbau", "Princípio da Exclusão de Pauli", "Regra de Hund", "Camada de Valência", "Subnível Mais Energético", "Íons", "Anomalias de Estabilidade"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Distribuição Eletrônica: Diagrama de Linus Pauling

## Conceitos

### 1. A Estrutura Energética da Eletrosfera
A compreensão moderna do átomo estabelece que os elétrons não orbitam o núcleo em posições aleatórias, mas organizam-se em uma hierarquia estrita de níveis principais de energia (camadas quânticas $n = 1$ a $7$) e subníveis energéticos associados ($s, p, d, f$). A distribuição espacial e energética dos elétrons em torno do núcleo atômico é denominada **Configuração Eletrônica** ou **Distribuição Eletrônica** (Atkins; Jones, 2018, p. 38).

Conhecer a distribuição eletrônica exata de um átomo é a chave mestra de toda a Química, pois a disposição dos elétrons mais externos determina diretamente a posição do elemento na Tabela Periódica, seus raios atômicos e iônicos, seus estados de oxidação (NOX), suas energias de ionização e todas as suas ligações químicas (covalentes, iônicas ou metálicas).

---

### 2. Os Três Princípios Fundamentais do Preenchimento Eletrônico
Para construir a configuração eletrônica de qualquer átomo em seu estado fundamental de menor energia, a mecânica quântica estabelece três regras inegociáveis:

#### A) O Princípio da Construção ou da Energia Mínima (Princípio de Aufbau)
Do alemão *Aufbauprinzip* ("princípio da construção progressiva"), postula que:
> *"No estado fundamental, os elétrons devem preencher os orbitais atômicos na ordem estrita e crescente de suas energias relativas, ocupando prioritariamente os subníveis de menor energia disponível."*

A energia relativa de qualquer subnível atômico é governada teoricamente pela **Regra de Madelung** ou **Regra $(n + l)$**:
1. Quanto menor o valor da soma $(n + l)$, mais próximo do núcleo e menos energético é o subnível.
2. Em caso de empate no valor de $(n + l)$, o subnível que possui o menor valor de número quântico principal $n$ é o de menor energia.
- *Exemplo de desempate:* Comparando os subníveis $4s$ e $3d$:
  - Para $4s$: $n = 4$ e $l = 0 \implies (n + l) = 4 + 0 = 4$.
  - Para $3d$: $n = 3$ e $l = 2 \implies (n + l) = 3 + 2 = 5$.
  - Como $4 < 5$, o subnível $4s$ possui menor energia do que o subnível $3d$, devendo ser preenchido antes dele.

#### B) O Princípio da Exclusão de Pauli (Wolfgang Pauli, 1925)
Formulado pelo físico austríaco Wolfgang Pauli, este princípio fundamental dita que:
> *"Em um mesmo átomo, não podem coexistir dois elétrons que compartilhem rigorosamente os mesmos quatro números quânticos ($n, l, m_l, m_s)$."*

Como um determinado orbital atômico é completamente caracterizado pelos três primeiros números quânticos $(n, l, m_l)$ e como o número de spin só pode assumir dois valores permitidos ($m_s = +1/2$ e $-1/2$), a consequência física direta do Princípio de Pauli é que:
- **Cada orbital atômico comporta no máximo dois elétrons.**
- Se dois elétrons ocuparem o mesmo orbital, eles devem obrigatoriamente possuir **spins opostos (antiparalelos)**: $\uparrow\downarrow$.

#### C) A Regra da Máxima Multiplicidade de Hund (Friedrich Hund, 1927)
Ao preencher orbitais de mesma energia (orbitais degenerados, como os três orbitais $p$, os cinco orbitais $d$ ou os sete orbitais $f$ de um mesmo subnível):
> *"O estado de menor energia de um subnível degenerado é aquele que maximiza o número de elétrons desemparelhados com spins paralelos."*

Na prática: deve-se distribuir primeiro um elétron com spin para cima ($\uparrow$) em **cada um** dos orbitais vazios daquele subnível. Somente após todos os orbitais conterem um elétron desemparelhado é que se inicia o emparelhamento com o segundo elétron de spin oposto ($\downarrow$). Esse processo minimiza a repulsão eletrostática intereletrônica média, mantendo os elétrons em regiões espaciais distintas.

---

### 3. O Diagrama de Linus Pauling
Para facilitar a aplicação do Princípio de Aufbau sem a necessidade de calcular a soma $(n + l)$ repetidamente, o químico norte-americano **Linus Pauling** (1901–1994) popularizou o diagrama das diagonais.

```
Nível 1 (K):  1s
Nível 2 (L):  2s   2p
Nível 3 (M):  3s   3p   3d
Nível 4 (N):  4s   4p   4d   4f
Nível 5 (O):  5s   5p   5d   5f
Nível 6 (P):  6s   6p   6d
Nível 7 (Q):  7s   7p
```

As diagonais decrescentes orientadas de cima para baixo e da direita para a esquerda fornecem a **ordem energética estrita e crescente** de preenchimento dos subníveis:
$$1s^2 \to 2s^2 \to 2p^6 \to 3s^2 \to 3p^6 \to 4s^2 \to 3d^{10} \to 4p^6 \to 5s^2 \to 4d^{10} \to 5p^6 \to 6s^2 \to 4f^{14} \to 5d^{10} \to 6p^6 \to 7s^2 \to 5f^{14} \to 6d^{10} \to 7p^6$$

Capacidades máximas de elétrons por subnível:
- Subnível $s$: comporta no máximo $2$ elétrons ($1$ orbital).
- Subnível $p$: comporta no máximo $6$ elétrons ($3$ orbitais).
- Subnível $d$: comporta no máximo $10$ elétrons ($5$ orbitais).
- Subnível $f$: comporta no máximo $14$ elétrons ($7$ orbitais).

---

### 4. Camada de Valência versus Subnível Mais Energético
A distinção entre essas duas grandezas é fundamental:
1. **Subnível Mais Energético:** É o **último subnível escrito** ao seguir a ordem das diagonais de energia crescente de Linus Pauling. É o elétron de maior conteúdo de energia termodinâmica do átomo.
2. **Camada de Valência (Nível Mais Externo):** É o **nível de maior número quântico principal $n$** que contém elétrons no átomo. Representa a "casca" superficial do átomo, responsável direta pelas interações com outros átomos vizinhos.

*Exemplo Ilustrativo — Átomo de Ferro Neutro ($Z = 26$):*
- Ordem Energética de Pauling: $1s^2\quad 2s^2\quad 2p^6\quad 3s^2\quad 3p^6\quad 4s^2\quad 3d^6$
- Ordem Geométrica por Camadas: $1s^2\quad 2s^2\,2p^6\quad 3s^2\,3p^6\,3d^6\quad 4s^2$
- **Subnível mais energético:** $3d^6$ (contém 6 elétrons).
- **Camada de valência:** 4ª camada ($n = 4$, camada $N$), contendo o subnível $4s^2$ (2 elétrons de valência).

---

### 5. Distribuição Eletrônica em Íons (Cátions e Ânions)

#### A) Distribuição Eletrônica em Ânions (Ganho de Elétrons)
Nos ânions, os elétrons adicionais entram naturalmente no subnível incompleto de menor energia disponível:
- Átomo neutro de Oxigênio ($Z = 8$): $1s^2\quad 2s^2\quad 2p^4$
- Ânion Óxido ($\text{O}^{2-}$, total de $10$ elétrons): $1s^2\quad 2s^2\quad 2p^6$ (adquiriu a configuração do gás nobre neônio).

#### B) Distribuição Eletrônica em Cátions (A Regra Crítica da Camada de Valência)
Nos cátions, a perda de elétrons obedece a uma regra inegociável da física química:
> *"Os elétrons são sempre retirados prioritariamente da **camada de valência** (camada mais externa, maior valor de $n$), e JAMAIS diretamente do subnível mais energético se este pertencer a uma camada mais interna."*

Consideremos os cátions de ferro a partir do átomo neutro ($Z=26$):
$$\text{Fe}^0: 1s^2\quad 2s^2\quad 2p^6\quad 3s^2\quad 3p^6\quad 3d^6\quad \mathbf{4s^2}$$
1. **Formação do Cátion Ferroso ($\text{Fe}^{2+}$):**
   Deve-se retirar $2$ elétrons. O maior valor de $n$ é $4$. Retiram-se os dois elétrons do subnível $4s$:
   $$\text{Fe}^{2+}: 1s^2\quad 2s^2\quad 2p^6\quad 3s^2\quad 3p^6\quad 3d^6$$
2. **Formação do Cátion Férrico ($\text{Fe}^{3+}$):**
   Deve-se retirar mais $1$ elétron. Como a camada $4$ foi completamente esvaziada, retira-se o próximo elétron do subnível mais externo remanescente, que é o $3d$:
   $$\text{Fe}^{3+}: 1s^2\quad 2s^2\quad 2p^6\quad 3s^2\quad 3p^6\quad 3d^5$$

---

### 6. Anomalias de Estabilidade: As Configurações $d^4 \to d^5$ e $d^9 \to d^{10}$
Em certos elementos de transição externa, a mecânica quântica revela que subníveis $d$ exatamente semipreenchidos ($d^5$) ou totalmente preenchidos ($d^{10}$) adquirem uma simetria esférica quântica e uma energia de troca de spin extraordinariamente estáveis. Para atingir essa configuração de menor energia global, ocorre a promoção espontânea de um elétron do subnível $s$ da camada de valência para o subnível $d$ incompleto vizinho:

1. **Família do Cromo ($d^4 \to d^5$):**
   - Cromo ($Z = 24$):
     - Esperado teoricamente: $[Ar]\,4s^2\,3d^4$
     - **Configuração Real Observada:** $[Ar]\,\mathbf{4s^1\,3d^5}$
   - O mesmo ocorre com o Molibdênio ($Z = 42$): $[\text{Kr}]\,5s^1\,4d^5$.
2. **Família do Cobre ($d^9 \to d^{10}$):**
   - Cobre ($Z = 29$):
     - Esperado teoricamente: $[Ar]\,4s^2\,3d^9$
     - **Configuração Real Observada:** $[Ar]\,\mathbf{4s^1\,3d^{10}}$
   - O mesmo ocorre com a Prata ($Z = 47$): $[\text{Kr}]\,5s^1\,4d^{10}$ e com o Ouro ($Z = 79$): $[\text{Xe}]\,6s^1\,4f^{14}\,5d^{10}$.

---

## Exemplos (Na Prática)

### Exemplo 1: Distribuição com Notação de Gás Nobre (Cerco Quântico)
Represente a configuração eletrônica completa e simplificada por gás nobre (núcleo inerte) para o átomo de bromo no estado fundamental ($Z = 35$), identificando sua camada de valência e o número de elétrons desemparelhados.

**Resolução Passo a Passo:**
1. Distribuição pela ordem de Linus Pauling para $35$ elétrons:
   $$1s^2\quad 2s^2\quad 2p^6\quad 3s^2\quad 3p^6\quad 4s^2\quad 3d^{10}\quad 4p^5$$
2. O gás nobre imediatamente anterior ao bromo é o Argônio ($_{18}\text{Ar}$), cuja configuração corresponde a $1s^2\,2s^2\,2p^6\,3s^2\,3p^6$.
3. Substituindo os primeiros $18$ elétrons pela notação de cerco de gás nobre:
   $$_{35}\text{Br} = [\text{Ar}]\,4s^2\,3d^{10}\,4p^5$$
4. **Camada de Valência:** A camada mais externa é $n = 4$, contendo os subníveis $4s^2$ e $4p^5$. O bromo possui **$7$ elétrons de valência** (pertencendo à família dos halogênios, Grupo 17 da Tabela Periódica).
5. **Elétrons Desemparelhados:** Aplicando a Regra de Hund nos três orbitais do subnível $4p^5$:
   - Orbital $p_x$: $\uparrow\downarrow$ (2 elétrons).
   - Orbital $p_y$: $\uparrow\downarrow$ (2 elétrons).
   - Orbital $p_z$: $\uparrow$ (1 elétron).
   - O átomo de bromo possui exatamente **$1$ elétron desemparelhado**, o que explica sua capacidade de formar uma ligação covalente simples compartilhada.

---

### Exemplo 2: O Paramagnetismo do Titânio vs Diamagnetismo do Zinco
Explique com base nas distribuições eletrônicas por orbitais por que o titânio metálico ($Z = 22$) é atraído por campos magnéticos externos (paramagnético), enquanto o íon zinco ($\text{Zn}^{2+}$, $Z = 30$) é ligeiramente repelido por ímãs (diamagnético).

**Resolução e Justificativa Quântica:**
1. **Titânio Neutro ($Z = 22$):**
   - Configuração: $1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^2 = [\text{Ar}]\,4s^2\,3d^2$.
   - No subnível $3d^2$, aplicando a Regra de Hund nos $5$ orbitais $d$, temos dois orbitais contendo $1$ elétron desemparelhado cada ($\uparrow$ e $\uparrow$) e três orbitais vazios.
   - Espécies que possuem elétrons desemparelhados geram momentos dipolares magnéticos líquidos que se alinham na direção de campos magnéticos externos, caracterizando o **Paramagnetismo**.
2. **Íon Zinco ($\text{Zn}^{2+}$, $Z = 30$):**
   - Átomo neutro de $\text{Zn}^0$: $[\text{Ar}]\,4s^2\,3d^{10}$.
   - Cátion $\text{Zn}^{2+}$: perde os dois elétrons da camada de valência ($4s^2$), restando $[\text{Ar}]\,3d^{10}$.
   - O subnível $3d^{10}$ possui todos os seus $5$ orbitais completamente preenchidos com pares de elétrons com spins opostos ($\uparrow\downarrow$ em todos).
   - Como todos os spins estão perfeitamente emparelhados, os campos magnéticos individuais anulam-se mutuamente. O íon é **Diamagnético**.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Retirar elétrons do subnível $3d$ antes do $4s$ na formação de cátions de metais de transição. | O estudante retira o elétron do último termo escrito no diagrama de Linus Pauling. | A perda de elétrons ocorre sempre na **camada mais externa (maior valor de $n$)**. Para o $\text{Fe}^0\,([Ar]\,4s^2\,3d^6)$, os dois elétrons perdidos saem do $4s$, gerando $\text{Fe}^{2+}\,([Ar]\,3d^6)$. |
| Emparelhar elétrons em orbitais $p$ antes de distribuir um em cada orbital vazio. | Desrespeito à Regra de Hund por conveniência visual de desenho. | A repulsão eletrônica mínima exige colocar primeiro um elétron desemparelhado com o mesmo spin em **todos os orbitais degenerados** antes de iniciar o pareamento com spin oposto. |
| Colocar dois elétrons com o mesmo spin ($\uparrow\uparrow$) em um mesmo orbital. | Violação direta do Princípio da Exclusão de Pauli. | Dois elétrons no mesmo orbital atômico compartilham os mesmos valores de $n, l$ e $m_l$. Para não violar Pauli, seus spins devem ser obrigatoriamente **antiparalelos** ($\uparrow\downarrow$). |
| Esquecer a anomalia de distribuição no Cromo e no Cobre. | O estudante escreve mecanicamente $4s^2\,3d^4$ e $4s^2\,3d^9$. | A estabilidade quântica de subníveis semipreenchidos ou totalmente preenchidos faz com que o Cromo adote $\mathbf{4s^1\,3d^5}$ e o Cobre adote $\mathbf{4s^1\,3d^{10}}$. |

---

## Conexões Interdisciplinares

- **Física do Estado Sólido e Magnetismo:** O ferromagnetismo de materiais como o ferro, cobalto e níquel decorre do alinhamento coletivo espontâneo de elétrons desemparelhados em domínios magnéticos de Weiss sob a ação do campo cristalino.
- **Química de Coordenação e Cores em Pedras Preciosas:** As cores deslumbrantes do rubi (óxido de alumínio dopado com íons $\text{Cr}^{3+}$) e da esmeralda decorrem da absorção de luz visível por transições eletrônicas entre orbitais $d$ desdobrados pelo campo ligante dos ânions vizinhos.
- **Engenharia Metalúrgica:** As propriedades de ligas de aço inoxidável e a resistência mecânica de ferramentas de corte dependem do empacotamento eletrônico dos elétrons $d$ em metais refratários como tungstênio e molibdênio.
- **Bioinorgânica:** A capacidade da hemoglobina do sangue de transportar oxigênio molecular ($\text{O}_2$) sem oxidar irreversivelmente depende do estado de spin e da distribuição eletrônica do íon central $\text{Fe}^{2+}$ no grupo heme.

---

## Resumo para Revisão

- **Princípio de Aufbau:** Preenchimento dos orbitais na ordem crescente de energia dada pela regra $(n + l)$, expressa visualmente pelo Diagrama de Linus Pauling.
- **Princípio de Pauli:** No mesmo átomo não existem dois elétrons com os mesmos quatro números quânticos; cada orbital comporta no máximo dois elétrons com spins antiparalelos ($\uparrow\downarrow$).
- **Regra de Hund:** Ao preencher orbitais degenerados, distribui-se primeiro um elétron desemparelhado em cada orbital antes de iniciar o pareamento.
- **Camada de Valência:** Nível de maior $n$ (mais externo), enquanto o subnível mais energético é o último preenchido pela diagonal.
- **Formação de Cátions:** A remoção de elétrons ocorre sempre na camada de valência (maior $n$), nunca no subnível $d$ mais interno.
- **Anomalias:** Migração de um elétron $s \to d$ no Cromo ($4s^1\,3d^5$) e no Cobre ($4s^1\,3d^{10}$) para maximizar a estabilidade quântica.
- Próximo tópico recomendado na sequência curricular: [Histórico, Estrutura da Tabela Periódica e Configuração Eletrônica](qui1-c07-obj1-historico-estrutura-tabela-periodica.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c06-obj3-distribuicao-eletronica-pauling-exercicios.md`) utilizando a skill **Exercise Creator**.
