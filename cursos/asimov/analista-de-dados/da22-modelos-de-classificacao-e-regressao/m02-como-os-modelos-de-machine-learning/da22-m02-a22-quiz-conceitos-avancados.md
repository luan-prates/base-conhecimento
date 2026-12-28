---
tipo: material
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 22
titulo: "Quiz – Conceitos Avançados"
duracao: ""
status: material
conteudo_id: 85560
video_id: ""
temas: []
---

# Quiz – Conceitos Avançados

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Treinando Modelo de Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a21-treinando-modelo-de-cross-entropy.md) · [Apresentação do projeto – Regressão linear](../m03-regressao-linear-em-dados-de-e-commerce/da22-m03-a01-apresentacao-do-projeto-regressao-linear.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Como o parâmetro α (alpha) na Ridge Regression afeta o modelo?**

- α alto: mais regularização, modelo mais simples; α baixo: menos regularização, modelo mais complexo
- α apenas controla a velocidade de treinamento
- α não afeta o comportamento do modelo
- α alto: menos regularização, modelo mais complexo; α baixo: mais regularização, modelo mais simples

**2. No treinamento de regressão logística com scikit-learn: from sklearn.linear_model import LogisticRegression log_reg = LogisticRegression() log_reg.fit(X, y) Para problemas multiclasse, o que o scikit-learn faz internamente por padrão?**

- Treina múltiplos modelos binários usando estratégia one-vs-rest
- Converte automaticamente para regressão linear
- Treina um único modelo que classifica todas as classes simultaneamente
- Não consegue lidar com problemas multiclasse

**3. Para usar Softmax Regression explicitamente no scikit-learn: LogisticRegression(multi_class='multinomial') Por que especificamos multi_class='multinomial'?**

- Para melhorar a performance
- Para forçar o uso da função softmax em vez de múltiplos classificadores binários
- Para usar estratégia one-vs-rest
- É obrigatório em todos os casos

**4. No contexto da entropia, qual caixa teria maior entropia: uma com 90% bolas azuis e 10% vermelhas, ou uma com 50% de cada cor?**

- A primeira (90%-10%) tem maior entropia
- Ambas têm a mesma entropia
- Não é possível determinar sem mais informações
- A segunda (50%-50%) tem maior entropia

**5. Qual é a diferença entre underfitting (viés alto) e overfitting (variância alta)?**

- Underfitting: modelo simples demais que não captura padrões; Overfitting: modelo complexo demais que memoriza ruído
- Underfitting ocorre apenas em dados de teste; Overfitting apenas em dados de treino
- Ambos são o mesmo problema
- Underfitting: modelo complexo demais; Overfitting: modelo simples demais

**6. A função logística tem a forma 1/(1 + e^(-t)) e produz valores sempre no intervalo ________ a ________, sendo útil para representar ________.**

- -∞, +∞, qualquer valor
- -1, 1, distâncias
- 0, 100, percentuais
- 0, 1, probabilidades

**7. Qual é a principal vantagem da Regressão Softmax sobre múltiplos classificadores binários?**

- Produz uma distribuição de probabilidade normalizada para todas as classes
- Requer menos dados de treinamento
- Funciona apenas para problemas binários
- É sempre mais rápida

**8. Na Ridge Regression, o que faz o termo de regularização α∑0²?**

- Penaliza parâmetros muito grandes para reduzir overfitting
- Aumenta a complexidade do modelo
- Melhora sempre a acurácia
- Acelera o treinamento

**9. Indique as afirmações como falsas ou verdadeiras I. A entropia mede a “surpresa média” ou desordem em uma distribuição de probabilidade. II. Uma distribuição uniforme tem maior entropia que uma distribuição concentrada.**

- I – Verdadeira; II – Falsa
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira

**10. A Cross Entropy é usada como função de ________ em problemas de classificação e mede a diferença entre duas distribuições de ________.**

- erro, features
- custo, probabilidade
- otimização, dados
- validação, classes

---

← [Treinando Modelo de Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a21-treinando-modelo-de-cross-entropy.md) · [Apresentação do projeto – Regressão linear](../m03-regressao-linear-em-dados-de-e-commerce/da22-m03-a01-apresentacao-do-projeto-regressao-linear.md) →
