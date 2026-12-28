---
tipo: material
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Regressão Linear em dados de E-commerce"
aula: 4
titulo: "Teste Final – ML"
duracao: ""
status: material
conteudo_id: 85575
video_id: ""
temas: []
---

# Teste Final – ML

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Regressão Linear em dados de E-commerce](da22-m03-regressao-linear-em-dados-de-e-commerce.md)

← [Treinando o modelo de regressão](../m03-regressao-linear-em-dados-de-e-commerce/da22-m03-a03-treinando-o-modelo-de-regressao.md) · [Apresentação do projeto – Regressão Logística](../m04-regressao-logistica-em-dados-de/da22-m04-a01-apresentacao-do-projeto-regressao-logistica.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual modelo seria mais apropriado para um problema onde você precisa prever o preço exato de uma casa (valor contínuo)?**

- Regressão linear
- Classificador binário
- Classificação multiclasse
- Classificação multilabel

**2. Para converter um problema de classificação multiclasse em múltiplos problemas binários, uma estratégia comum é ________, onde treinamos um classificador para cada classe versus todas as outras.**

- multi-vs-single
- one-vs-rest
- all-vs-all
- one-vs-one

**3. Por que a equação normal se torna impraticável para datasets muito grandes, enquanto o gradient descent permanece viável?**

- Gradient descent é sempre mais preciso
- A equação normal requer inversão de matriz, que tem complexidade cúbica; gradient descent é iterativo e linear
- A equação normal não funciona com muitas features
- Gradient descent usa menos memória apenas

**4. Qual é a principal diferença conceitual entre a função de custo MSE (usada em regressão linear) e Cross Entropy (usada em classificação)?**

- MSE é para problemas simples; Cross Entropy para problemas complexos
- MSE mede distância euclidiana; Cross Entropy mede diferença entre distribuições de probabilidade
- Ambas medem exatamente a mesma coisa
- MSE é mais precisa que Cross Entropy

**5. Indique as afirmações como falsas ou verdadeiras I. No dataset MNIST, cada pixel é uma feature, resultando em 784 features por imagem. II. Um modelo que classifica emails como spam/não-spam é um exemplo de classificação multilabel.**

- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira

**6. Considere o seguinte pipeline de machine learning: X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3) model = SGDClassifier() model.fit(X_train, y_train) predictions = model.predict(X_test) Por que é fundamental usar dados de teste separados?**

- Para aumentar a acurácia do modelo
- Para acelerar o treinamento
- Para avaliar a capacidade de generalização do modelo em dados não vistos
- Para reduzir o overfitting durante o treinamento

**7. Quando um modelo simples demais não consegue capturar a complexidade dos dados, dizemos que ele tem alto ________ (underfitting). Quando um modelo complexo demais se ajusta excessivamente aos dados de treino, tem alta ________ (overfitting).**

- viés, variância
- erro, precisão
- custo, acurácia
- tempo, performance

**8. Observe a configuração de um modelo Ridge: ridge_model = Ridge(alpha=10.0) Comparado com Ridge(alpha=0.1), este modelo será:**

- Mais complexo e propenso a overfitting
- Mais rápido para treinar
- Mais simples e menos propenso a overfitting
- Exatamente igual em complexidade

**9. No dataset Iris usado nas aulas, quais características das flores foram medidas para fazer a classificação?**

- Apenas tamanho total da flor
- Altura da planta e número de folhas
- Apenas cor e formato das pétalas
- Comprimento e largura de sépalas e pétalas

**10. No gradient descent, por que utilizamos o sinal negativo na atualização dos parâmetros? theta = theta – eta * gradients**

- Para evitar que o algoritmo pare em mínimos locais
- Para mover na direção oposta ao gradiente, descendo na função de custo
- Para acelerar a convergência
- É uma convenção matemática sem significado prático

**11. Qual afirmação melhor descreve a relação entre precisão, recall e F1-score?**

- F1-score é a média aritmética de precisão e recal
- F1-score é sempre maior que precisão e recall
- Precisão e recall são sempre iguais ao F1-score
- F1-score é a média harmônica de precisão e recall, penalizando modelos muito desbalanceado

**12. Indique as afirmações como falsas ou verdadeiras I. Cross-validation é uma técnica onde dividimos os dados em várias partes, treinamos em algumas e testamos em outras, repetindo o processo. II. A acurácia é sempre a melhor métrica para avaliar modelos de classificação, independentemente do balanceamento das classes.**

- I – Verdadeira; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira

---

← [Treinando o modelo de regressão](../m03-regressao-linear-em-dados-de-e-commerce/da22-m03-a03-treinando-o-modelo-de-regressao.md) · [Apresentação do projeto – Regressão Logística](../m04-regressao-logistica-em-dados-de/da22-m04-a01-apresentacao-do-projeto-regressao-logistica.md) →
