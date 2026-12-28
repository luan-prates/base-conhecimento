---
tipo: material
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 10
titulo: "Quiz – Regressão Linear e Fundamentos"
duracao: ""
status: material
conteudo_id: 85550
video_id: ""
temas: []
---

# Quiz – Regressão Linear e Fundamentos

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Regressões Polinomiais 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a09-regressoes-polinomiais-2.md) · [Balanço Viés-Variância](../m02-como-os-modelos-de-machine-learning/da22-m02-a11-balanco-vies-variancia.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual é a principal diferença entre a equação normal e o gradient descent para resolver regressão linear?**

- Ambos produzem sempre o mesmo resultado
- A equação normal só funciona para problemas pequenos; gradient descent para grandes
- A equação normal é iterativa; gradient descent é direto
- A equação normal fornece solução exata mas é computacionalmente cara; gradient descent é aproximado mas mais eficiente

**2. Observe o código usado para adicionar o termo de intercepção (bias): x_b = np.c_[np.ones((100, 1)), x] Por que é necessário adicionar uma coluna de uns?**

- Para facilitar a visualização
- Para aumentar a dimensionalidade do problema
- Para normalizar os dados
- Para permitir que o modelo aprenda o parâmetro 00 (intercepção)

**3. No código de implementação do gradient descent: gradients = 2/m * X_b.T.dot(X_b.dot(theta) - y) theta = theta - eta * gradients O que representa X_b.dot(theta) - y?**

- A derivada dos parâmetros
- A predição do modelo menos os valores reais (erros)
- A função de custo completa
- O gradiente da função de custo

**4. Na equação de atualização do gradient descent: 0_next = 0 – η × ________, o termo subtraído representa o ________ da função de custo.**

- valor, mínimo
- resultado, ótimo
- erro, máximo
- derivada, gradiente

**5. Qual é a estrutura geral de um modelo de Machine Learning?**

- Dataset → Algoritmo → Resultado final
- Features → Validação → Teste
- Dados → Preprocessamento → Visualização
- Input → Modelo → Output, onde o modelo aprende a relação entre features e target

**6. Na regressão linear simples, a equação do modelo é y = ________ + ________ × x, onde os parâmetros que precisam ser otimizados são chamados de ________.**

- a, b, constante
- α, β, coeficientes
- m, n, variáveis
- 00, 01, theta

**7. O que acontece quando o learning rate (η) é muito alto no gradient descent?**

- A precisão do modelo aumenta
- O que acontece quando o learning rate (η) é muito alto no gradient descent?
- O tempo de treinamento diminui sempre
- O algoritmo pode divergir ou oscilar sem convergir

**8. Indique as afirmações como falsas ou verdadeiras I. A função PolynomialFeatures do scikit-learn adiciona automaticamente termos de maior ordem (x², x³, etc.) aos dados. II. Modelos polinomiais de ordem muito alta sempre produzem melhores resultados.**

- I – Verdadeira; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira

**9. Por que utilizamos regressões polinomiais em vez de apenas lineares?**

- Porque são mais rápidas de treinar
- Para reduzir a complexidade do modelo
- Porque são sempre mais precisas
- Para capturar relações não-lineares entre as variáveis

**10. Indique as afirmações como falsas ou verdadeiras I. O Mean Square Error (MSE) mede a média dos quadrados das diferenças entre valores preditos e reais. II. No gradient descent, utilizamos a derivada da função de custo para determinar a direção dos próximos passos.**

- I – Verdadeira; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Verdadeira
- I – Falsa; II – Falsa

---

← [Regressões Polinomiais 2](../m02-como-os-modelos-de-machine-learning/da22-m02-a09-regressoes-polinomiais-2.md) · [Balanço Viés-Variância](../m02-como-os-modelos-de-machine-learning/da22-m02-a11-balanco-vies-variancia.md) →
