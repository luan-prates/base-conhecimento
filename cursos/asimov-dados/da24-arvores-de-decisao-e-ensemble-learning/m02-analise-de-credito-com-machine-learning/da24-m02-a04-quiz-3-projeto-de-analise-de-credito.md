---
tipo: material
curso: "Analista de Dados"
disciplina: "Árvores de Decisão e Ensemble Learning"
modulo: "Análise de crédito com Machine Learning"
aula: 4
titulo: "Quiz 3 – Projeto de Análise de Crédito"
duracao: ""
status: material
conteudo_id: 70670
video_id: ""
temas: []
---

# Quiz 3 – Projeto de Análise de Crédito

[Analista de Dados](../../00-analista-de-dados.md) › [Árvores de Decisão e Ensemble Learning](../da24-arvores-de-decisao-e-ensemble-learning.md) › [Análise de crédito com Machine Learning](da24-m02-analise-de-credito-com-machine-learning.md)

← [Implementando modelo de árvores](../m02-analise-de-credito-com-machine-learning/da24-m02-a03-implementando-modelo-de-arvores.md) · [Teste Final – Modelos Inteligentes de Árvore](../m03-teste-final/da24-m03-a01-teste-final-modelos-inteligentes-de-arvore.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. O dataset de empréstimos é considerado __________ porque aproximadamente __________% das pessoas pagaram o empréstimo completamente.**

- complexo, 95
- pequeno, 70
- balanceado, 50
- desbalanceado, 85

**2. Qual foi o principal problema encontrado nos resultados do primeiro modelo de árvore de decisão?**

- O dataset tinha muitos valores nulos
- As features não tinham correlação com o target
- O modelo estava muito lento para treinar
- O modelo estava prevendo que quase todo mundo pagaria, errando muitos inadimplentes

**3. O score FICO nos Estados Unidos varia de __________ a __________, sendo que quanto mais alto, __________ é o histórico de crédito.**

- 100, 900, melhor
- 0, 1000, pior
- 300, 850, melhor
- 500, 800, pior

**4. I. A variável ‘dti’ representa o ratio dívida-para-renda do mutuário. II. Pessoas com mais consultas de crédito nos últimos 6 meses (inq_last_6mths) tendem a ser de maior risco.**

- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Falsa
- I – Falsa; II – Falsa

**5. I. No dataset de empréstimos, pessoas com score FICO maior conseguem taxas de juros menores. II. A variável ‘purpose’ precisa ser transformada em variáveis dummy para ser usada no modelo.**

- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa
- I – Falsa; II – Verdadeira
- I – Falsa; II – Falsa

**6. Na análise exploratória, qual insight foi descoberto na relação entre FICO score e taxa de juros?**

- xiste correlação positiva – maior FICO, maior taxa de juros
- Não há correlação entre as duas variáveis
- Existe correlação negativa – maior FICO, menor taxa de juros
- A correlação varia dependendo do tipo de empréstimo

**7. Qual estratégia seria mais adequada para melhorar o modelo considerando o desbalanceamento dos dados?**

- Usar técnicas como SMOTE para balancear as classe
- Aumentar o número de features do dataset
- Usar apenas árvores de decisão mais profundas
- Treinar o modelo por mais tempo

**8. No projeto de análise de crédito peer-to-peer lending, qual é a variável target que queremos prever?**

- credit_policy – se o cliente atende aos critérios de crédito
- int_rate – a taxa de juros do empréstimo
- not_fully_paid – se o empréstimo não foi totalmente pago
- fico – o score de crédito do cliente

**9. No resultado da matriz de confusão, o que representa um “Falso Negativo” no contexto deste projeto?**

- Pessoas que não pagaram, mas o modelo previu que pagariam
- Pessoas que pagaram, mas o modelo previu que não pagariam
- Pessoas que o modelo acertou que pagariam
- Pessoas que o modelo acertou que não pagariam

**10. Observe o código para preparar os dados categóricos: final_data = pd.get_dummies(loans, columns=['purpose'], drop_first=True) Por que usamos drop_first=True?**

- Para acelerar o processamento do modelo
- Para economizar memória do computador
- Para remover a primeira linha do dataset
- Para evitar multicolinearidade entre as variáveis dummy

---

← [Implementando modelo de árvores](../m02-analise-de-credito-com-machine-learning/da24-m02-a03-implementando-modelo-de-arvores.md) · [Teste Final – Modelos Inteligentes de Árvore](../m03-teste-final/da24-m03-a01-teste-final-modelos-inteligentes-de-arvore.md) →
