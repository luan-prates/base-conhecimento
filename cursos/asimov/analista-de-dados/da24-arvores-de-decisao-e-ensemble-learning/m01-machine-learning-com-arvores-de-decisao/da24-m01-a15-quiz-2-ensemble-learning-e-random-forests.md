---
tipo: material
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Machine Learning com árvores de decisão"
aula: 15
titulo: "Quiz 2 – Ensemble Learning e Random Forests"
duracao: ""
status: material
conteudo_id: 70669
video_id: ""
temas: []
---

# Quiz 2 – Ensemble Learning e Random Forests

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Machine Learning com árvores de decisão](da24-m01-machine-learning-com-arvores-de-decisao.md)

← [Feature Importance](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a14-feature-importance.md) · [Apresentação – Análise de crédito com Machine Learning](../m02-analise-de-credito-com-machine-learning/da24-m02-a01-apresentacao-analise-de-credito-com-machine.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. No dataset de câncer de mama, quando testamos múltiplos modelos individuais versus ensemble, o modelo de __________ conseguiu atingir __________% de precisão usando todas as features.**

- voting classifier, 88
- bagging, 95
- support vector machine, 88
- árvore individual, 89

**2. Por que Random Forests são chamadas de “florestas aleatórias”?**

- Porque são muitas árvores (floresta) treinadas em subsets aleatórios dos dados
- Porque o resultado final é aleatório
- Porque escolhem features de forma totalmente aleatória
- Porque usam números aleatórios na função de custo

**3. O que o Feature Importance das Random Forests nos indica?**

- A ordem cronológica de importância das features
- O erro médio de cada feature
- O valor exato de como cada feature contribui para o resultado
- Quais features foram mais utilizadas para fazer cortes nas árvores

**4. O que é Ensemble Learning?**

- Um método para criar árvores mais profundas
- Uma forma de visualizar dados em gráficos
- Um algoritmo específico do Scikit-Learn
- A técnica de combinar múltiplos modelos para produzir um resultado melhor

**5. I. Random Forests geralmente têm melhor performance que uma única árvore de decisão profunda. II. O Feature Importance em Random Forests mostra exatamente como cada variável impacta o resultado final.**

- I – Verdadeira; II – Falsa
- I – Falsa; II – Verdadeira
- I – Falsa; II – Falsa
- I – Verdadeira; II – Verdadeira

**6. O conceito de __________ permite que cada modelo se foque em uma pequena especificidade dos dados, criando __________ que aprendem diferentes aspectos do problema.**

- bagging, weak learners
- boosting, strong learners
- stacking, meta learners
- voting, base learners

**7. I. O VotingClassifier permite combinar diferentes tipos de algoritmos (ex: árvore + regressão logística + SVM). II. O BaggingClassifier cria múltiplas instâncias do mesmo algoritmo com dados diferentes.**

- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Falsa

**8. Qual é a principal diferença entre Bagging e Pasting?**

- Não há diferença entre os dois
- Bagging usa bootstrap=True, Pasting usa bootstrap=False
- Pasting só funciona com árvores de decisão
- Bagging é mais rápido que Pasting

---

← [Feature Importance](../m01-machine-learning-com-arvores-de-decisao/da24-m01-a14-feature-importance.md) · [Apresentação – Análise de crédito com Machine Learning](../m02-analise-de-credito-com-machine-learning/da24-m02-a01-apresentacao-analise-de-credito-com-machine.md) →
