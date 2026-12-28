---
tipo: material
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Teste final"
aula: 1
titulo: "Teste Final – Modelos Inteligentes de Árvore"
duracao: ""
status: material
conteudo_id: 70671
video_id: ""
temas: []
---

# Teste Final – Modelos Inteligentes de Árvore

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Teste final](da24-m03-teste-final.md)

← [Quiz 3 – Projeto de Análise de Crédito](../m02-analise-de-credito-com-machine-learning/da24-m02-a04-quiz-3-projeto-de-analise-de-credito.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Quando visualizamos as fronteiras de decisão de uma Random Forest comparada a uma árvore individual, observamos que a Random Forest produz fronteiras mais __________ e menos __________.**

- suaves, variáveis
- complexas, precisas
- rígidas, flexíveis
- lineares, curvas

**2. Qual é a principal vantagem dos modelos de Random Forest em relação a uma única árvore de decisão profunda?**

- Reduzem o overfitting combinando múltiplas árvores simples
- Conseguem trabalhar apenas com variáveis categóricas
- Usam menos memória computacional
- São mais rápidos para treinar

**3. Por que as variáveis categóricas como ‘purpose’ no dataset de empréstimos precisam ser transformadas antes do treinamento?**

- Porque os algoritmos de ML não conseguem processar strings diretamente
- Para melhorar a velocidade de processamento apenas
- Para reduzir o número total de variáveis
- Para economizar espaço de armazenamento

**4. No contexto de ensemble learning, analise este código: voting_clf = VotingClassifier( estimators=[('lr', LogisticRegression()), ('tree', DecisionTreeClassifier()), ('svm', SVC())], voting='hard' ) O que significa voting='hard'?**

- A decisão final será baseada na maioria dos votos das predições
- Todos os modelos devem concordar para fazer uma predição
- O modelo usará apenas o classificador com melhor performance
- O modelo será mais rigoroso na classificação

**5. Qual estratégia NÃO foi mencionada como forma de melhorar modelos em datasets desbalanceados?**

- Undersampling da classe majoritária
- SMOTE (Synthetic Minority Oversampling Technique)
- Ajuste de pesos nas classes
- Aumentar a profundidade máxima das árvores

**6. I. Em datasets desbalanceados, modelos tendem a favorecer a classe majoritária. II. O recall mede quantos casos positivos reais o modelo conseguiu identificar corretamente.**

- I – Verdadeira; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa

**7. Considere este código para feature importance: rf_model = RandomForestClassifier(n_estimators=1000, max_depth=16) rf_model.fit(X_train, y_train) importance = rf_model.feature_importances_ O que a variável importance representa?**

- A correlação de cada feature com o target
- O valor médio de cada feature no dataset
- A frequência com que cada feature foi usada para fazer cortes ponderada pela qualidade dos cortes
- O erro de cada feature individualmente

**8. Na função de custo para regressão com árvores, qual métrica substitui o Gini Impurity usado em classificação?**

- Mean Square Error (MSE)
- Accuracy Score
- Log Loss
- F1-Score

**9. Na técnica de __________, diferentes subconjuntos dos dados de treinamento são apresentados para cada __________ individual, permitindo que cada um aprenda aspectos específicos do problema.**

- voting, estimador base
- boosting, classificador forte
- bagging, weak learner
- stacking, meta-modelo

**10. No projeto de peer-to-peer lending, qual foi a principal conclusão sobre a dificuldade de prever inadimplência?**

- As variáveis disponíveis são completamente inúteis para predição
- Só é possível prever com dados de pelo menos 10 anos
- Mesmo com variáveis ricas (FICO, renda, histórico), ainda é muito difícil prever com alta precisão
- O modelo sempre consegue 100% de acurácia

---

← [Quiz 3 – Projeto de Análise de Crédito](../m02-analise-de-credito-com-machine-learning/da24-m02-a04-quiz-3-projeto-de-analise-de-credito.md)
