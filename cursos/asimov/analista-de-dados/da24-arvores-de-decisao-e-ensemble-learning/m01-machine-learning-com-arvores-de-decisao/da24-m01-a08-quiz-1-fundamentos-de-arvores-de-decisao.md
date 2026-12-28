---
tipo: material
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 8
titulo: "Quiz 1 – Fundamentos de Árvores de Decisão"
duracao: ""
status: material
conteudo_id: 70668
video_id: ""
temas: []
---

# Quiz 1 – Fundamentos de Árvores de Decisão

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Decision Trees em problemas de regressão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a07-decision-trees-em-problemas-de-regressao.md) · [Função custo dos modelos de regressão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a09-funcao-custo-dos-modelos-de-regressao.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Observe o código abaixo para criar uma árvore de decisão: from sklearn.tree import DecisionTreeClassifier dtree = DecisionTreeClassifier(max_depth=2) dtree.fit(X, y) Qual é o propósito do parâmetro max_depth=2?**

- Criar 2 árvores diferentes
- Limitar a árvore a descer até a segunda camada
- Definir que a árvore terá exatamente 2 folhas
- Dividir os dados em 2 partes iguais

**2. O algoritmo CART usado pelo Scikit-Learn sempre faz cortes __________, dividindo os dados em __________ grupos a cada nó da árvore.**

- unilaterais, três
- multilaterais, múltiplos
- circulares, quatro
- bilaterais, dois

**3. I. O overfitting em árvores de decisão ocorre quando o modelo cresce muito profundo. II. Uma árvore com max_depth=50 geralmente generaliza melhor que uma com max_depth=5.**

- I – Verdadeira; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira

**4. Complete a equação da impureza de Gini: Gini = 1 – __________**

- somatório das proporções das classes
- produto das proporções das classes
- média das proporções das classes
- somatório das proporções ao quadrado de todas as classes

**5. I. A impureza de Gini de um conjunto com apenas uma classe é igual a zero. II. Quanto maior o valor do Gini, mais pura está a classificação das classes.**

- I – Falsa; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Falsa

**6. Quando uma árvore de decisão em regressão chega a um nó final, ela outputa __________ para todas as predições daquele nó, criando um modelo em formato de __________.**

- múltiplos valores, círculo
- um valor único, linha reta
- uma média, escada
- uma mediana, curva

**7. Qual é a principal diferença entre Decision Tree Classifier e Decision Tree Regressor?**

- Não há diferença, são sinônimos
- O Classifier usa Gini e o Regressor usa Entropia
- O Classifier prediz classes discretas e o Regressor prediz valores contínuos
- O Classifier é mais rápido que o Regressor

**8. Na função de custo para árvores de decisão, o que estamos tentando minimizar ao escolher o melhor ponto de corte?**

- A média ponderada dos Ginis dos lados esquerdo e direito
- A profundidade máxima da árvore
- A quantidade total de dados
- O número de features utilizadas

**9. No conjunto de dados Iris, quando uma árvore de decisão faz o primeiro teste “x coluna 0 é menor do que 2.45”, ela está analisando qual característica da planta?**

- Comprimento da sépala
- Largura da pétala
- Comprimento da pétala
- Largura da sépala

---

← [Decision Trees em problemas de regressão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a07-decision-trees-em-problemas-de-regressao.md) · [Função custo dos modelos de regressão](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a09-funcao-custo-dos-modelos-de-regressao.md) →
