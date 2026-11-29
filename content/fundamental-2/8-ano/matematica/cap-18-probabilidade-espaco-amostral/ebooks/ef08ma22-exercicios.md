---
série: "8º Ano"
disciplina: "Matemática"
unidade_tematica: "Probabilidade e estatística"
objeto_de_conhecimento: "cap-18-probabilidade-espaco-amostral"
habilidades: ["ef08ma22"]
ebook_fonte: "ef08ma22.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Exercícios: Probabilidade no Espaço Amostral

## Nível Básico

<!-- id: q01 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
1. Um experimento aleatório é aquele cujo resultado não pode ser previsto com certeza antes de sua realização. Qual das seguintes situações representa um experimento aleatório?
- (A) Aquecer água pura ao nível do mar até atingir 100 °C para verificar a ebulição.
- (B) Lançar um dado comum de 6 faces e observar o número voltado para cima.
- (C) Calcular a área de um quadrado de lado fixo medindo 5 cm.
- (D) Cronometrar a queda de uma pedra largada do repouso no vácuo de uma altura fixa.
- (E) Somar dois números inteiros fixos como 7 e 15.

**Gabarito:** B
**Resolução Detalhada:** O lançamento de um dado comum é um clássico experimento aleatório, pois mesmo repetido sob as mesmas condições não se pode prever com exatidão qual das faces de 1 a 6 ficará para cima. As demais situações são determinísticas.

<!-- id: q02 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
2. Ao lançar uma moeda honesta uma única vez, qual é o espaço amostral $\Omega$ desse experimento?
- (A) $\Omega = \{\text{Cara}\}$
- (B) $\Omega = \{\text{Cara}, \text{Coroa}\}$
- (C) $\Omega = \{\text{Coroa}\}$
- (D) $\Omega = \{1, 2\}$
- (E) $\Omega = \emptyset$

**Gabarito:** B
**Resolução Detalhada:** O espaço amostral $\Omega$ reúne todos os resultados possíveis do experimento. No lançamento de uma moeda honesta, os resultados possíveis são Cara e Coroa, portanto $\Omega = \{\text{Cara}, \text{Coroa}\}$ com $n(\Omega) = 2$.

<!-- id: q03 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
3. No lançamento de um dado convencional honesto de 6 faces numeradas de 1 a 6, qual é a cardinalidade $n(\Omega)$ do espaço amostral?
- (A) 1
- (B) 2
- (C) 4
- (D) 12
- (E) 6

**Gabarito:** E
**Resolução Detalhada:** As faces possíveis são $\{1, 2, 3, 4, 5, 6\}$. Como há 6 elementos distintos e equiprováveis no conjunto, a cardinalidade é $n(\Omega) = 6$.

<!-- id: q04 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
4. Em um dado de 6 faces honesto, qual é a probabilidade de se obter uma face com número par?
- (A) $1/6$
- (B) $1/3$
- (C) $2/3$
- (D) $1/2$
- (E) $5/6$

**Gabarito:** D
**Resolução Detalhada:** Os números pares possíveis são $\{2, 4, 6\}$, totalizando $n(A) = 3$ casos favoráveis. O total de casos possíveis é $n(\Omega) = 6$. Logo, $P = 3/6 = 1/2$.

<!-- id: q05 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
5. Uma urna contém 4 bolas azuis e 6 bolas vermelhas idênticas em tamanho e peso. Retirando-se uma bola ao acaso, qual é a probabilidade de ela ser azul?
- (A) $10\%$
- (B) $50\%$
- (C) $60\%$
- (D) $20\%$
- (E) $40\%$

**Gabarito:** E
**Resolução Detalhada:** Total de bolas no espaço amostral: $4 + 6 = 10$. Casos favoráveis (azul): 4. A probabilidade é $P = 4/10 = 0,40 = 40\%$.

<!-- id: q06 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
6. Um evento cuja probabilidade de ocorrência é igual a 1 (ou $100\%$) é classificado formalmente como:
- (A) Evento impossível.
- (B) Evento incerto.
- (C) Evento elementar.
- (D) Evento certo.
- (E) Evento complementar.

**Gabarito:** D
**Resolução Detalhada:** Na teoria clássica das probabilidades, um evento com probabilidade igual a 1 coincide com o próprio espaço amostral e é denominado evento certo.

<!-- id: q07 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
7. No lançamento de um dado de 6 faces, qual é a probabilidade de se obter o número 7?
- (A) $6/7$
- (B) $1/6$
- (C) $1/2$
- (D) 0
- (E) 1

**Gabarito:** D
**Resolução Detalhada:** O conjunto de resultados não contém o número 7. Trata-se de um evento impossível, cuja quantidade de casos favoráveis é 0, logo $P = 0/6 = 0$.

<!-- id: q08 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
8. Em uma roleta numerada de 1 a 10 com setores iguais, qual é a probabilidade de sortear um número ímpar?
- (A) $1/10$
- (B) $3/10$
- (C) $4/5$
- (D) $7/10$
- (E) $1/2$

**Gabarito:** E
**Resolução Detalhada:** Os números ímpares entre 1 e 10 são $\{1, 3, 5, 7, 9\}$, totalizando 5 números em 10. Assim, $P = 5/10 = 1/2$.

<!-- id: q09 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
9. Se a probabilidade de chover amanhã é de $35\%$, qual é a probabilidade do evento complementar, ou seja, de não chover amanhã?
- (A) $35\%$
- (B) $65\%$
- (C) $50\%$
- (D) $75\%$
- (E) $100\%$

**Gabarito:** B
**Resolução Detalhada:** A soma da probabilidade de um evento com seu complementar é sempre $100\%$. Portanto, $P(\bar{A}) = 100\% - 35\% = 65\%$.

<!-- id: q10 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
10. Um baralho padrão possui 52 cartas distribuídas igualmente em 4 naipes (ouros, copas, espadas e paus). Retirando uma carta ao acaso, qual é a probabilidade de sair uma carta de copas?
- (A) $1/4$
- (B) $1/13$
- (C) $1/52$
- (D) $1/2$
- (E) $4/13$

**Gabarito:** A
**Resolução Detalhada:** Cada naipe possui 13 cartas em 52 no total. A probabilidade é $13/52 = 1/4$ (ou $25\%$).

<!-- id: q11 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
11. Em uma caixa há fichas numeradas de 1 a 20. Qual é a probabilidade de retirar uma ficha com um múltiplo de 5?
- (A) $1/20$
- (B) $1/10$
- (C) $1/4$
- (D) $1/5$
- (E) $1/2$

**Gabarito:** D
**Resolução Detalhada:** Os múltiplos de 5 entre 1 e 20 são $\{5, 10, 15, 20\}$, totalizando 4 fichas. A probabilidade é $4/20 = 1/5 = 20\%$.

<!-- id: q12 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
12. Ao sortear um dia da semana ao acaso, qual é a probabilidade de o dia escolhido começar com a letra 'S' (Segunda, Sexta, Sábado)?
- (A) $1/7$
- (B) $3/7$
- (C) $2/7$
- (D) $4/7$
- (E) $5/7$

**Gabarito:** B
**Resolução Detalhada:** O espaço amostral possui 7 dias: Domingo, Segunda, Terça, Quarta, Quinta, Sexta, Sábado. Três dias começam com S: Segunda, Sexta e Sábado. Portanto, $P = 3/7$.

<!-- id: q13 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
13. Uma turma possui 12 meninos e 18 meninas. Um estudante será sorteado aleatoriamente para ser o representante. Qual é a probabilidade de ser sorteado um menino?
- (A) $12/18$
- (B) $3/5$
- (C) $2/5$
- (D) $1/2$
- (E) $1/3$

**Gabarito:** C
**Resolução Detalhada:** Total de estudantes: $12 + 18 = 30$. Meninos: 12. A probabilidade é $12/30 = 2/5 = 40\%$.

<!-- id: q14 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
14. Um dado em formato de octaedro regular possui 8 faces numeradas de 1 a 8. Lançando esse dado, qual a probabilidade de obter um número primo?
- (A) $1/8$
- (B) $1/2$
- (C) $3/8$
- (D) $1/4$
- (E) $5/8$

**Gabarito:** B
**Resolução Detalhada:** Os números primos entre 1 e 8 são $\{2, 3, 5, 7\}$. São 4 números primos em 8 possíveis. Logo, $P = 4/8 = 1/2$.

<!-- id: q15 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
15. A probabilidade de um evento elementar ocorrer em um espaço amostral equiprovável com 25 elementos é dada por:
- (A) $0,01$
- (B) $0,02$
- (C) $0,40$
- (D) $0,25$
- (E) $0,04$

**Gabarito:** E
**Resolução Detalhada:** Um evento elementar contém apenas 1 resultado. Em um espaço equiprovável com $n(\Omega) = 25$, $P = 1/25 = 0,04$ ou $4\%$.

<!-- id: q16 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
16. Em um saquinho há 8 balas de morango, 7 de uva e 5 de hortelã. Ao pegar uma bala sem olhar, qual é a probabilidade de pegar uma bala de hortelã?
- (A) $1/5$
- (B) $1/4$
- (C) $5/15$
- (D) $7/20$
- (E) $8/20$

**Gabarito:** B
**Resolução Detalhada:** Total de balas: $8 + 7 + 5 = 20$. Balas de hortelã: 5. A probabilidade é $5/20 = 1/4 = 25\%$.

<!-- id: q17 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
17. Qual dos seguintes valores NÃO pode representar a probabilidade de ocorrência de um evento em hipótese alguma?
- (A) $0$
- (B) $1,25$
- (C) $1$
- (D) $0,75$
- (E) $15\%$

**Gabarito:** B
**Resolução Detalhada:** Pelos axiomas da probabilidade, a probabilidade de qualquer evento $A$ satisfaz sempre $0 \le P(A) \le 1$ (ou $0\% \le P(A) \le 100\%$). O valor 1,25 ultrapassa 1, sendo impossível.

<!-- id: q18 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
18. Em um estojo há 5 canetas azuis, 3 pretas e 2 vermelhas. Sorteando uma caneta, qual a chance de ela NÃO ser vermelha?
- (A) $80\%$
- (B) $30\%$
- (C) $50\%$
- (D) $20\%$
- (E) $90\%$

**Gabarito:** A
**Resolução Detalhada:** Total de canetas: $5 + 3 + 2 = 10$. As canetas que não são vermelhas são azuis ou pretas: $5 + 3 = 8$. A probabilidade é $8/10 = 80\%$.

<!-- id: q19 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
19. Um número natural de 1 a 50 é escolhido aleatoriamente. Qual é a probabilidade de ser sorteado o número 42?
- (A) $1/50$
- (B) $2/50$
- (C) $42/50$
- (D) $1/42$
- (E) $1/2$

**Gabarito:** A
**Resolução Detalhada:** Há apenas 1 número 42 entre os 50 números possíveis equiprováveis. Portanto, $P = 1/50$ (ou $2\%$).

<!-- id: q20 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: basico | objeto: cap-18-probabilidade-espaco-amostral -->
20. No sorteio de uma letra da palavra "MATEMATICA" (desconsiderando acentos), qual é a probabilidade de sortear a letra 'A'?
- (A) $1/10$
- (B) $3/10$
- (C) $2/10$
- (D) $4/10$
- (E) $5/10$

**Gabarito:** B
**Resolução Detalhada:** A palavra possui 10 letras: M, A, T, E, M, A, T, I, C, A. A letra 'A' aparece 3 vezes. Logo, $P = 3/10 = 30\%$.

## Nível Intermediário

<!-- id: q21 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
21. Dois dados comuns de 6 faces são lançados simultaneamente. Quantos elementos possui o espaço amostral $\Omega$ desse experimento?
- (A) 6
- (B) 36
- (C) 18
- (D) 12
- (E) 64

**Gabarito:** B
**Resolução Detalhada:** Pelo Princípio Fundamental da Contagem, o primeiro dado tem 6 resultados possíveis e o segundo também tem 6 resultados possíveis. O número total de pares ordenados $(x, y)$ é $6 \times 6 = 36$.

<!-- id: q22 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
22. Ao lançar dois dados comuns simultaneamente, qual é a probabilidade de que a soma dos números obtidos seja igual a 7?
- (A) $1/36$
- (B) $1/12$
- (C) $1/6$
- (D) $7/36$
- (E) $1/4$

**Gabarito:** C
**Resolução Detalhada:** O espaço amostral possui 36 resultados. Os pares cuja soma é 7 são: $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$, totalizando 6 casos favoráveis. A probabilidade é $6/36 = 1/6$.

<!-- id: q23 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
23. No lançamento simultâneo de três moedas honestas, qual é a probabilidade de se obter exatamente duas Caras e uma Coroa?
- (A) $3/8$
- (B) $2/8$
- (C) $1/8$
- (D) $4/8$
- (E) $5/8$

**Gabarito:** A
**Resolução Detalhada:** O espaço amostral tem $2^3 = 8$ resultados: $\{(C,C,C), (C,C,K), (C,K,C), (K,C,C), (C,K,K), (K,C,K), (K,K,C), (K,K,K)\}$. Os casos com exatamente 2 Caras e 1 Coroa são $(C,C,K), (C,K,C), (K,C,C)$, ou seja, 3 casos. Logo, $P = 3/8$.

<!-- id: q24 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
24. Em uma urna há 15 fichas numeradas de 1 a 15. Uma ficha é retirada ao acaso. Qual é a probabilidade de a ficha sorteada ser múltiplo de 3 OU múltiplo de 5?
- (A) $1/3$
- (B) $2/3$
- (C) $8/15$
- (D) $3/5$
- (E) $7/15$

**Gabarito:** E
**Resolução Detalhada:** Múltiplos de 3: $\{3, 6, 9, 12, 15\}$ (5 elementos). Múltiplos de 5: $\{5, 10, 15\}$ (3 elementos). A intersecção é $\{15\}$ (1 elemento). Pelo princípio da inclusão-exclusão, $n(A \cup B) = 5 + 3 - 1 = 7$. Logo, $P = 7/15$.

<!-- id: q25 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
25. Retira-se uma carta de um baralho convencional de 52 cartas. Qual é a probabilidade de ela ser um Ás OU uma carta de Ouros?
- (A) $4/52$
- (B) $13/52$
- (C) $16/52$
- (D) $17/52$
- (E) $20/52$

**Gabarito:** C
**Resolução Detalhada:** Existem 4 Ases no baralho e 13 cartas de ouros. Dentre eles, há 1 carta que é simultaneamente Ás e de ouros (Ás de ouros). Assim, $n(A \cup B) = 4 + 13 - 1 = 16$. Logo, $P = 16/52 = 4/13$.

<!-- id: q26 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
26. Uma urna contém 5 bolas brancas e 5 bolas pretas. Retira-se uma bola, observa-se a cor e, SEM REPOSIÇÃO, retira-se uma segunda bola. Qual é a probabilidade de ambas serem brancas?
- (A) $1/4$
- (B) $5/18$
- (C) $1/2$
- (D) $2/9$
- (E) $4/9$

**Gabarito:** D
**Resolução Detalhada:** Na primeira retirada, há 5 brancas em 10 bolas: $P_1 = 5/10 = 1/2$. Como não há reposição, restam 9 bolas, sendo 4 brancas: $P_2 = 4/9$. A probabilidade conjunta é $P = (5/10) \times (4/9) = (1/2) \times (4/9) = 2/9$.

<!-- id: q27 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
27. Um casal planeja ter exatamente dois filhos. Supondo que a probabilidade de nascer menino ou menina seja igual a $1/2$ para cada nascimento, qual é a probabilidade de terem pelo menos uma menina?
- (A) $1/4$
- (B) $1/2$
- (C) $2/3$
- (D) $3/4$
- (E) $1$

**Gabarito:** D
**Resolução Detalhada:** O espaço amostral é $\{(H,H), (H,M), (M,H), (M,M)\}$. O evento complementar de "pelo menos uma menina" é "nenhuma menina" (ou seja, dois meninos $(H,H)$), cuja chance é $1/4$. Portanto, a probabilidade é $1 - 1/4 = 3/4$ (ou $75\%$).

<!-- id: q28 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
28. Ao lançar dois dados comuns, qual é a probabilidade de os dois números obtidos serem iguais (sair um número duplo)?
- (A) $1/6$
- (B) $1/12$
- (C) $1/36$
- (D) $1/3$
- (E) $1/2$

**Gabarito:** A
**Resolução Detalhada:** Os pares com números iguais são $\{(1,1), (2,2), (3,3), (4,4), (5,5), (6,6)\}$, totalizando 6 casos favoráveis em 36 possíveis. Logo, $P = 6/36 = 1/6$.

<!-- id: q29 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
29. Em uma gaveta há 6 meias pretas e 4 meias azuis soltas. Retirando duas meias sucessivamente e sem reposição, qual é a probabilidade de a primeira ser preta e a segunda ser azul?
- (A) $6/25$
- (B) $4/15$
- (C) $12/45$
- (D) $24/90$
- (E) $24/100$

**Gabarito:** B
**Resolução Detalhada:** Na primeira retirada: 6 pretas em 10 meias ($6/10$). Na segunda retirada: 4 azuis em 9 meias restantes ($4/9$). Probabilidade: $(6/10) \times (4/9) = 24/90 = 4/15$.

<!-- id: q30 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
30. Um número de dois algarismos é escolhido aleatoriamente entre 10 e 99 (inclusive). Qual é a probabilidade de que os dois algarismos sejam idênticos?
- (A) $1/11$
- (B) $9/89$
- (C) $1/10$
- (D) $9/100$
- (E) $1/9$

**Gabarito:** C
**Resolução Detalhada:** Total de números de dois algarismos de 10 a 99: $99 - 10 + 1 = 90$ números. Os números com algarismos idênticos são $\{11, 22, 33, 44, 55, 66, 77, 88, 99\}$, totalizando 9 números. Logo, $P = 9/90 = 1/10 = 10\%$.

<!-- id: q31 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
31. Um dado comum é lançado duas vezes consecutivas. Qual é a probabilidade de o produto das duas faces ser um número ímpar?
- (A) $5/6$
- (B) $1/3$
- (C) $1/2$
- (D) $3/4$
- (E) $1/4$

**Gabarito:** E
**Resolução Detalhada:** O produto de dois números só é ímpar se ambos os números forem ímpares. A probabilidade de obter ímpar no primeiro dado é $1/2$ e no segundo dado também é $1/2$. Sendo eventos independentes, $P = (1/2) \times (1/2) = 1/4 = 25\%$.

<!-- id: q32 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
32. Em uma pesquisa com 100 estudantes, 60 jogam futebol, 40 jogam voleibol e 20 jogam ambos. Ao sortear um estudante desse grupo, qual é a probabilidade de ele praticar pelo menos uma dessas modalidades?
- (A) $60\%$
- (B) $70\%$
- (C) $80\%$
- (D) $90\%$
- (E) $100\%$

**Gabarito:** C
**Resolução Detalhada:** Pela regra da união: $n(F \cup V) = n(F) + n(V) - n(F \cap V) = 60 + 40 - 20 = 80$. A probabilidade é $80/100 = 80\%$.

<!-- id: q33 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
33. Um dado comum é lançado. Sabendo previamente que o resultado obtido foi um número par, qual é a probabilidade de que esse número seja maior do que 3?
- (A) $2/3$
- (B) $1/3$
- (C) $1/2$
- (D) $1/6$
- (E) $5/6$

**Gabarito:** A
**Resolução Detalhada:** O espaço amostral reduzido pela informação prévia (pares) é $\{2, 4, 6\}$, com 3 elementos. Desses, os números maiores do que 3 são 4 e 6 (2 elementos). Portanto, a probabilidade condicional é $2/3$.

<!-- id: q34 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
34. Uma urna contém fichas numeradas de 1 a 30. Retirando-se uma ficha ao acaso, qual é a probabilidade de ela ser um número primo ou um múltiplo de 10?
- (A) $11/30$
- (B) $1/2$
- (C) $7/15$
- (D) $13/30$
- (E) $17/30$

**Gabarito:** D
**Resolução Detalhada:** Primos de 1 a 30: $\{2, 3, 5, 7, 11, 13, 17, 19, 23, 29\}$ (10 números). Múltiplos de 10 de 1 a 30: $\{10, 20, 30\}$ (3 números). Como nenhum múltiplo de 10 é primo, os conjuntos são disjuntos. Total de casos favoráveis: $10 + 3 = 13$. A probabilidade é $13/30$.

<!-- id: q35 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
35. Lançando-se dois dados comuns, qual é a probabilidade de a soma dos pontos ser menor ou igual a 4?
- (A) $1/12$
- (B) $1/9$
- (C) $5/36$
- (D) $1/6$
- (E) $7/36$

**Gabarito:** D
**Resolução Detalhada:** As somas possíveis $\le 4$ são: soma 2: $(1,1)$ (1 caso); soma 3: $(1,2), (2,1)$ (2 casos); soma 4: $(1,3), (2,2), (3,1)$ (3 casos). Total: $1 + 2 + 3 = 6$ casos favoráveis em 36. Logo, $P = 6/36 = 1/6$.

<!-- id: q36 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
36. Um atirador tem probabilidade de $0,7$ de acertar o alvo a cada disparo independente. Se ele efetuar 2 disparos, qual é a probabilidade de ele errar ambos os disparos?
- (A) $0,09$
- (B) $0,21$
- (C) $0,30$
- (D) $0,49$
- (E) $0,51$

**Gabarito:** A
**Resolução Detalhada:** A probabilidade de errar um tiro é $1 - 0,7 = 0,3$. Sendo disparos independentes, a probabilidade de errar o primeiro e errar o segundo é $0,3 \times 0,3 = 0,09$ (ou $9\%$).

<!-- id: q37 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
37. Em um grupo de 8 pessoas, 3 usam óculos e 5 não usam. Se escolhermos 2 pessoas desse grupo sucessivamente e sem reposição, qual é a probabilidade de ambas usarem óculos?
- (A) $9/64$
- (B) $3/56$
- (C) $1/8$
- (D) $3/28$
- (E) $15/56$

**Gabarito:** D
**Resolução Detalhada:** Na primeira escolha: 3 pessoas em 8 ($3/8$). Na segunda escolha: 2 pessoas com óculos em 7 restantes ($2/7$). A probabilidade conjunta é $(3/8) \times (2/7) = 6/56 = 3/28$.

<!-- id: q38 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
38. Em uma caixa há 3 canetas azuis e 2 pretas. Uma caneta é sorteada, tem sua cor anotada e é REPOSTA na caixa. Em seguida, uma segunda caneta é sorteada. Qual é a probabilidade de ambas serem pretas?
- (A) $1/10$
- (B) $2/25$
- (C) $1/5$
- (D) $4/25$
- (E) $2/5$

**Gabarito:** D
**Resolução Detalhada:** Como há reposição, a composição da caixa permanece idêntica em ambas as retiradas. A chance de sair preta é $2/5$. Portanto, $P = (2/5) \times (2/5) = 4/25 = 16\%$.

<!-- id: q39 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
39. Um dodecaedro regular possui 12 faces numeradas de 1 a 12. Ao rolar esse sólido, qual a probabilidade de obter uma face com número divisível por 4?
- (A) $1/12$
- (B) $1/6$
- (C) $1/4$
- (D) $1/3$
- (E) $5/12$

**Gabarito:** C
**Resolução Detalhada:** Os números divisíveis por 4 entre 1 e 12 são $\{4, 8, 12\}$, totalizando 3 resultados favoráveis. A probabilidade é $3/12 = 1/4 = 25\%$.

<!-- id: q40 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: intermediario | objeto: cap-18-probabilidade-espaco-amostral -->
40. Três moedas justas são lançadas simultaneamente. Qual é a probabilidade de obter pelo menos uma Coroa?
- (A) $1/8$
- (B) $3/8$
- (C) $7/8$
- (D) $5/8$
- (E) $1/2$

**Gabarito:** C
**Resolução Detalhada:** O evento complementar de "obter pelo menos uma Coroa" é "obter zero Coroas" (ou seja, todas Caras: $(C,C,C)$). Como há apenas 1 caso em 8 com todas Caras, a probabilidade desejada é $1 - 1/8 = 7/8$.

## Nível Difícil

<!-- id: q41 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
41. Uma urna A contém 3 bolas brancas e 2 pretas. Uma urna B contém 2 bolas brancas e 4 pretas. Escolhe-se uma urna ao acaso (com probabilidade $1/2$ cada) e retira-se uma única bola. Qual é a probabilidade total de a bola retirada ser branca?
- (A) $13/30$
- (B) $8/15$
- (C) $1/2$
- (D) $7/15$
- (E) $17/30$

**Gabarito:** D
**Resolução Detalhada:**
**Etapa 1:** Calculam-se as probabilidades condicionais de retirar uma bola branca de cada uma das urnas. Na urna A, a probabilidade é $P(B|A) = 3/(3+2) = 3/5$. Na urna B, a probabilidade é $P(B|B) = 2/(2+4) = 2/6 = 1/3$.
**Etapa 2:** Aplica-se o Teorema da Probabilidade Total ponderando pela probabilidade de seleção de cada urna ($1/2$): $P(B) = (1/2) \times (3/5) + (1/2) \times (1/3) = 3/10 + 1/6 = 9/30 + 5/30 = 14/30 = 7/15$.

<!-- id: q42 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
42. Em um lote de 20 peças industriais, sabe-se que exatamente 4 são defeituosas e 16 são perfeitas. Um fiscal retira uma amostra de 2 peças sucessivamente, sem reposição. Qual é a probabilidade de a amostra conter exatamente uma peça defeituosa?
- (A) $32/95$
- (B) $16/95$
- (C) $12/95$
- (D) $48/95$
- (E) $64/95$

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** Identificam-se as ordens possíveis para o evento ocorrer: ou a primeira peça é defeituosa e a segunda é boa $(D, B)$, ou a primeira é boa e a segunda é defeituosa $(B, D)$.
**Etapa 2:** Calcula-se a probabilidade de cada ramo da árvore: $P(D, B) = (4/20) \times (16/19) = 64/380 = 16/95$. Para o segundo ramo: $P(B, D) = (16/20) \times (4/19) = 64/380 = 16/95$. Somando ambos os casos mutuamente exclusivos: $16/95 + 16/95 = 32/95$.

<!-- id: q43 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
43. Dois dados comuns honestos são lançados. Sabendo previamente que o primeiro dado resultou em um número par, qual é a probabilidade de que a soma dos pontos seja maior ou igual a 8?
- (A) $1/6$
- (B) $1/3$
- (C) $5/12$
- (D) $7/18$
- (E) $1/2$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** O espaço amostral condicionado ao fato de o primeiro dado ser par $\{2, 4, 6\}$ possui $3 \times 6 = 18$ resultados possíveis equiprováveis.
**Etapa 2:** Para a soma ser maior ou igual a 8: com primeiro dado 2, serve $(2,6)$ (1 caso); com primeiro dado 4, servem $(4,4), (4,5), (4,6)$ (3 casos); com primeiro dado 6, servem $(6,2), (6,3), (6,4), (6,5), (6,6)$ (5 casos). Total: $1 + 3 + 5 = 9$ casos favoráveis. A probabilidade condicional é $9/18 = 1/2$.

<!-- id: q44 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
44. Em um laboratório, um teste rápido para detectar uma impureza tem $90\%$ de sensibilidade (detecta a impureza se ela estiver presente) e $10\%$ de taxa de falso-positivo (acusa impureza mesmo quando a amostra está pura). Sabendo que $20\%$ das amostras examinadas possuem impureza, qual é a probabilidade de uma amostra escolhida aleatoriamente dar resultado positivo no teste?
- (A) $18\%$
- (B) $24\%$
- (C) $32\%$
- (D) $30\%$
- (E) $26\%$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** Uma amostra pode ser positiva por ser impura e detectada corretamente, ou por ser pura e gerar falso-positivo. Temos $P(\text{Impura}) = 0,20$ e $P(\text{Pura}) = 0,80$.
**Etapa 2:** Para impura e positivo: $0,20 \times 0,90 = 0,18$ ($18\%$). Para pura e falso-positivo: $0,80 \times 0,10 = 0,08$ ($8\%$). A probabilidade total de resultado positivo é $0,18 + 0,08 = 0,26 = 26\%$.

<!-- id: q45 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
45. Três amigos (Ana, Bernardo e Carlos) participam de um sorteio com outros 7 concorrentes, totalizando 10 pessoas. Serão sorteadas 3 viagens distintas (1º, 2º e 3º prêmios) sem repetição de ganhador. Qual é a probabilidade de que os 3 amigos ganhem os 3 prêmios (em qualquer ordem entre eles)?
- (A) $1/720$
- (B) $3/100$
- (C) $1/120$
- (D) $1/24$
- (E) $1/10$

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** O número total de maneiras de escolher 3 pessoas distintas entre as 10 disponíveis é dado pela combinação $C_{10, 3} = (10 \times 9 \times 8) / (3 \times 2 \times 1) = 120$ grupos possíveis.
**Etapa 2:** Como o grupo de ganhadores formado exclusivamente por Ana, Bernardo e Carlos corresponde a apenas 1 subconjunto favorável entre os 120 possíveis, a probabilidade é $1/120$.

<!-- id: q46 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
46. Em uma caixa há 4 lâmpadas boas e 2 queimadas. Um técnico testa as lâmpadas uma a uma, sem reposição, até encontrar a primeira lâmpada boa. Qual é a probabilidade de ele precisar realizar exatamente 3 testes?
- (A) $1/3$
- (B) $2/15$
- (C) $1/5$
- (D) $4/15$
- (E) $1/15$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** Para precisar de exatamente 3 testes, a primeira lâmpada testada deve ser queimada, a segunda também deve ser queimada e a terceira deve ser boa (sequência $Q_1, Q_2, B_3$).
**Etapa 2:** Calcula-se a probabilidade da sequência: na primeira retirada, $2/6$; na segunda retirada (restando 5 lâmpadas sendo 1 queimada), $1/5$; na terceira retirada (restando 4 lâmpadas sendo 4 boas), $4/4 = 1$. Multiplicando: $(2/6) \times (1/5) \times (4/4) = (1/3) \times (1/5) = 1/15$.

<!-- id: q47 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
47. Uma moeda comum é lançada 4 vezes consecutivas. Qual é a probabilidade de sair Cara pelo menos 3 vezes?
- (A) $5/16$
- (B) $1/4$
- (C) $1/16$
- (D) $3/8$
- (E) $7/16$

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** O total de resultados possíveis em 4 lançamentos é $2^4 = 16$. O evento "pelo menos 3 Caras" abrange obter exatamente 3 Caras ou obter exatamente 4 Caras.
**Etapa 2:** Para exatamente 4 Caras: $(C,C,C,C)$, ou seja, 1 caso. Para exatamente 3 Caras: as permutações de $CCK$ dão $C_{4, 3} = 4$ casos ($(C,C,C,K), (C,C,K,C), (C,K,C,C), (K,C,C,C)$). O total de casos favoráveis é $1 + 4 = 5$. Logo, $P = 5/16$.

<!-- id: q48 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
48. Dois dados honestos de 6 faces são jogados. Qual é a probabilidade de que a diferença absoluta entre os pontos obtidos seja igual a 2?
- (A) $1/9$
- (B) $1/4$
- (C) $2/9$
- (D) $5/18$
- (E) $1/3$

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** Queremos pares $(x, y)$ com $|x - y| = 2$. As combinações não ordenadas com diferença 2 são: $\{1,3\}, \{2,4\}, \{3,5\}, \{4,6\}$, totalizando 4 pares não ordenados.
**Etapa 2:** Como a ordem dos dados importa no espaço de 36 elementos, cada par gera 2 pares ordenados: $(1,3), (3,1), (2,4), (4,2), (3,5), (5,3), (4,6), (6,4)$, somando 8 casos favoráveis. A probabilidade é $8/36 = 2/9$.

<!-- id: q49 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
49. Uma urna contém 7 bolas vermelhas e 3 bolas pretas. Três bolas são retiradas sucessivamente e sem reposição. Qual é a probabilidade de retirar exatamente duas bolas vermelhas e uma preta?
- (A) $7/12$
- (B) $7/24$
- (C) $21/80$
- (D) $63/120$
- (E) $21/40$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** A sequência de cores pode ocorrer de 3 formas distintas: $(V, V, P)$, $(V, P, V)$ ou $(P, V, V)$. A probabilidade de cada sequência individual sem reposição é idêntica: $(7/10) \times (6/9) \times (3/8) = 126/720 = 7/40$.
**Etapa 2:** Como há 3 ordens mutuamente exclusivas com a mesma probabilidade, multiplicamos por 3: $3 \times (7/40) = 21/40$ (ou $52,5\%$).

<!-- id: q50 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
50. Em uma escola, $40\%$ dos estudantes são do sexo masculino. Sabe-se que $15\%$ dos meninos e $10\%$ das meninas usam transporte escolar. Escolhendo-se um estudante ao acaso, qual é a probabilidade de ele utilizar transporte escolar?
- (A) $10\%$
- (B) $12\%$
- (C) $14\%$
- (D) $15\%$
- (E) $16\%$

**Gabarito:** B
**Resolução Detalhada:**
**Etapa 1:** Temos as proporções de alunos: $P(\text{Menino}) = 0,40$ e $P(\text{Menina}) = 1 - 0,40 = 0,60$.
**Etapa 2:** Pelo teorema da probabilidade total: $P(\text{Transporte}) = (0,40 \times 0,15) + (0,60 \times 0,10) = 0,06 + 0,06 = 0,12 = 12\%$.

<!-- id: q51 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
51. Um dado honesto é lançado sucessivamente até sair o número 6 pela primeira vez. Qual é a probabilidade de que sejam necessários mais de 2 lançamentos?
- (A) $25/36$
- (B) $5/36$
- (C) $11/36$
- (D) $1/36$
- (E) $5/6$

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** Serem necessários mais de 2 lançamentos significa que o número 6 NÃO saiu no 1º lançamento E também NÃO saiu no 2º lançamento.
**Etapa 2:** A probabilidade de não sair 6 em um lançamento é $5/6$. Sendo lançamentos independentes, a probabilidade conjunta de falhar nas duas primeiras tentativas é $(5/6) \times (5/6) = 25/36$.

<!-- id: q52 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
52. Em uma urna há 10 cartões numerados de 1 a 10. Dois cartões são retirados simultaneamente. Qual é a probabilidade de que a soma dos dois números sorteados seja ímpar?
- (A) $4/9$
- (B) $1/2$
- (C) $5/9$
- (D) $5/18$
- (E) $7/15$

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** O total de pares não ordenados escolhidos entre 10 cartões é $C_{10, 2} = (10 \times 9) / 2 = 45$. Para a soma ser ímpar, um cartão deve ser par e o outro deve ser ímpar.
**Etapa 2:** Há 5 números pares $\{2, 4, 6, 8, 10\}$ e 5 números ímpares $\{1, 3, 5, 7, 9\}$. O número de combinações de um par e um ímpar é $5 \times 5 = 25$. A probabilidade é $25/45 = 5/9$.

<!-- id: q53 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
53. Um atirador dispara 3 vezes contra um alvo. A probabilidade de acerto em cada tiro é $2/3$. Qual é a probabilidade de ele acertar o alvo pelo menos uma vez?
- (A) $1/27$
- (B) $8/27$
- (C) $19/27$
- (D) $1$
- (E) $26/27$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** O evento complementar de "acertar pelo menos uma vez" é "errar todos os 3 disparos". A probabilidade de errar um disparo individual é $1 - 2/3 = 1/3$.
**Etapa 2:** A probabilidade de errar os 3 tiros é $(1/3)^3 = 1/27$. Portanto, a probabilidade de acertar pelo menos uma vez é $1 - 1/27 = 26/27$.

<!-- id: q54 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
54. Uma fábrica possui duas máquinas: a máquina M1 produz $60\%$ das peças e tem taxa de defeito de $2\%$; a máquina M2 produz $40\%$ das peças e tem taxa de defeito de $5\%$. Retirando-se uma peça defeituosa da produção, qual é a probabilidade de ela ter sido produzida pela máquina M1?
- (A) $3/8$
- (B) $3/7$
- (C) $1/2$
- (D) $4/7$
- (E) $5/8$

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** Aplica-se o Teorema de Bayes. A taxa total de peças defeituosas é $P(D) = (0,60 \times 0,02) + (0,40 \times 0,05) = 0,012 + 0,020 = 0,032$.
**Etapa 2:** A probabilidade de ter vindo de M1 dado que é defeituosa é $P(M1|D) = P(M1 \cap D) / P(D) = 0,012 / 0,032 = 12/32 = 3/8$ (ou $37,5\%$).

<!-- id: q55 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
55. Dois dados comuns de 6 faces são jogados. Qual é a probabilidade de que o valor máximo entre as duas faces sorteadas seja igual a 4?
- (A) $1/9$
- (B) $5/36$
- (C) $7/36$
- (D) $1/4$
- (E) $11/36$

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** O valor máximo é 4 se nenhum número for maior que 4 (faces $\{1, 2, 3, 4\}$) e pelo menos um deles for exatamente 4.
**Etapa 2:** O total de pares com faces $\le 4$ é $4 \times 4 = 16$. Desses, os pares onde nenhum é 4 (faces $\{1, 2, 3\}$) somam $3 \times 3 = 9$. Assim, os pares onde o máximo é exatamente 4 são $16 - 9 = 7$. Logo, a probabilidade é $7/36$.

<!-- id: q56 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
56. Uma urna contém 4 bolas azuis, 4 verdes e 4 amarelas. Retirando-se 3 bolas simultaneamente ao acaso, qual é a probabilidade de que todas as 3 bolas sejam de cores diferentes?
- (A) $8/55$
- (B) $32/55$
- (C) $24/55$
- (D) $16/55$
- (E) $36/55$

**Gabarito:** D
**Resolução Detalhada:**
**Etapa 1:** O número total de maneiras de retirar 3 bolas de 12 é $C_{12, 3} = (12 \times 11 \times 10) / (3 \times 2 \times 1) = 220$.
**Etapa 2:** Para termos cores diferentes, devemos retirar 1 azul, 1 verde e 1 amarela. As maneiras de escolher são $4 \times 4 \times 4 = 64$. A probabilidade é $64/220 = 16/55$.

<!-- id: q57 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
57. Em um torneio, a probabilidade de o time Alfa vencer o time Beta em qualquer partida individual é $0,6$. Eles disputam uma série melhor de 3 partidas (quem vencer 2 partidas primeiro é o campeão). Qual é a probabilidade de o time Alfa ser o campeão?
- (A) $0,540$
- (B) $0,600$
- (C) $0,648$
- (D) $0,720$
- (E) $0,744$

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** O time Alfa é campeão se vencer por 2 a 0 ou se vencer por 2 a 1. Na vitória por 2 a 0, Alfa vence a 1ª e a 2ª: $P(V, V) = 0,6 \times 0,6 = 0,36$.
**Etapa 2:** Na vitória por 2 a 1, a 3ª partida é vencida por Alfa e, nas duas primeiras, há uma vitória e uma derrota: $(V, D, V)$ ou $(D, V, V)$. A probabilidade é $2 \times (0,6 \times 0,4 \times 0,6) = 2 \times 0,144 = 0,288$. Somando os dois cenários: $0,36 + 0,288 = 0,648 = 64,8\%$.

<!-- id: q58 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
58. Cinco pessoas, incluindo Pedro e Mariana, sentam-se aleatoriamente em uma fileira de 5 cadeiras numeradas. Qual é a probabilidade de Pedro e Mariana ficarem sentados juntos lado a lado?
- (A) $1/5$
- (B) $2/5$
- (C) $1/2$
- (D) $3/5$
- (E) $2/3$

**Gabarito:** B
**Resolução Detalhada:**
**Etapa 1:** O total de disposições possíveis das 5 pessoas nas 5 cadeiras é $5! = 120$ maneiras.
**Etapa 2:** Para que Pedro e Mariana fiquem juntos, consideramos os dois como um único bloco. Temos então 4 elementos para permutar ($4! = 24$), e dentro do bloco os dois podem permutar entre si de $2! = 2$ formas. O número de casos favoráveis é $24 \times 2 = 48$. A probabilidade é $48/120 = 2/5 = 40\%$.

<!-- id: q59 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
59. Uma urna possui 5 fichas brancas e $n$ fichas pretas. Sabe-se que ao retirar duas fichas sucessivamente sem reposição, a probabilidade de ambas serem brancas é igual a $5/33$. Qual é o número total de fichas pretas $n$ nessa urna?
- (A) 5
- (B) 6
- (C) 9
- (D) 8
- (E) 7

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** O número total de fichas é $5 + n$. A probabilidade de a primeira ser branca é $5/(5+n)$ e de a segunda ser branca é $4/(4+n)$. Igualamos o produto a $5/33$: $[5/(5+n)] \times [4/(4+n)] = 5/33$.
**Etapa 2:** Simplificando o fator 5 em ambos os lados, obtemos $4 / [(5+n)(4+n)] = 1/33$, logo $(5+n)(4+n) = 132$. Como $132 = 12 \times 11$, temos $5+n = 12$, de onde concluímos que $n = 7$.

<!-- id: q60 | tipo: multipla-escolha | habilidade: ef08ma22 | dificuldade: dificil | objeto: cap-18-probabilidade-espaco-amostral -->
60. Um poliedro regular de 20 faces (icosaedro) tem suas faces numeradas de 1 a 20. Três lançamentos independentes são efetuados. Qual é a probabilidade de sair um número estritamente maior que 15 em pelo menos um dos lançamentos?
- (A) $37/64$
- (B) $27/64$
- (C) $1/64$
- (D) $43/64$
- (E) $63/64$

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** Em cada lançamento, os números maiores que 15 são $\{16, 17, 18, 19, 20\}$ (5 números em 20). A probabilidade de obter número maior que 15 é $5/20 = 1/4$, e a probabilidade de NÃO obter (obter $\le 15$) é $1 - 1/4 = 3/4$.
**Etapa 2:** O evento complementar de "obter número maior que 15 em pelo menos um lançamento" é "obter número menor ou igual a 15 em todos os 3 lançamentos". A probabilidade do complementar é $(3/4)^3 = 27/64$. Portanto, a probabilidade desejada é $1 - 27/64 = 37/64$.

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.
- DANTE, Luiz Roberto. Tudo é Matemática - 8º Ano. São Paulo: Ática, 2020.
- IEZZI, Gelson et al. Fundamentos de Matemática Elementar: Volume 5 - Combinatória e Probabilidade. São Paulo: Atual, 2013.
- MORGADO, Augusto César et al. Análise Combinatória e Probabilidade. Rio de Janeiro: SBM, 2006.
