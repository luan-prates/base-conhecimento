---
tipo: material
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Prevendo preços de apartamentos com Machine Learning"
aula: 13
titulo: "Teste final – Fundamentos de AI e Machine Learning"
duracao: ""
status: material
conteudo_id: 62934
video_id: ""
temas: []
---

# Teste final – Fundamentos de AI e Machine Learning

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Prevendo preços de apartamentos com Machine Learning](da20-m02-prevendo-precos-de-apartamentos-com.md)

← [Comparando modelos](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a12-comparando-modelos.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. O que é um Grid Search?**

- É uma forma de testar todas as combinações de hiperparâmetros possíveis, a partir de uma lista de hiperparâmetros, para que os parâmetros inválidos sejam filtrados e excluídos das análises posteriores.
- É uma forma de testar todas as combinações de hiperparâmetros possíveis, a partir de uma lista de hiperparâmetros, para que os parâmetros ótimos para o modelo sejam encontrados.
- É uma forma de testar todas as combinações de modelos possíveis, a partir de uma lista de modelos, para que os melhores modelos sejam encontrados.
- É uma forma de testar todas as combinações de modelos possíveis, de forma que o melhor modelo de cada tipo (regressão linear, árvore de decisão, etc) seja combinado com os demais em um modelo final.

**2. Qual das frases abaixo é verdadeira?**

- Dados de treino são usados para comprovar que o modelo realmente funciona.
- Em um modelo de regressão, para termos uma noção da taxa de acerto de nossas predições, usamos a função mean_squared_error(). Neste caso, o vetor de predições h(X) do treino, e o vetor de labels y do treino, servem como argumentos da função.
- Dados de teste são usados para comprovar que o modelo realmente funciona. Estes dados são ignorados durante o treinamento.
- Em um modelo de regressão, para termos uma noção do erro de nossas predições, usamos a função mean_squared_error(). Neste caso, o vetor de predições h(X) do treino, e o vetor de labels y do teste, servem como argumentos da função.

**3. O que é Cross-Validation?**

- É uma forma de treinar modelos de Machine Learning. É realizado através de treinamentos parciais, em que cada treinamento usa diferentes porções dos dados de treino.
- É uma função de validação de alguns modelos de Machine Learning. Nesses modelos, quanto maior a correlação entre os dados de entrada, maior será seu poder de predição após o treino.
- É um modelo de Machine Learning que tende a errar menos quando treina com muitos dados. Sendo assim, é o mais utilizado no mercado atual.
- É uma forma de treinar modelos de Machine Learning. Funciona através da mistura dos dados de teste e treino que foram previamente separados.

**4. Para que devemos ajustar os parâmetros (hiperparâmetros) do nosso modelo, qual a finalidade?**

- Para que o modelo de classificação seja otimizado verticalmente
- Para que a medida que avançarmos no processo, não tenhamos complicações em relação ao desempenho e execução
- Para diversificar as possibilidades de resultado, com o objetivo de aumentar o Loss do modelo
- Para que cada vez mais o valor previsto se aproxime do valor alvo

**5. Em que situação é conveniente usar o OneHotEncoder?**

- Quando temos poucas classes e elas podem ser segregadas a partir de caracteres simples
- Quando temos muitas classes e queremos separá-las com o output em apenas uma coluna
- Quando o problema é extremamente complexo e o computador não teria a capacidade de processamento visto à quantidade abundante de linhas presentes no Dataset
- Quando temos classes com muitos valores possíveis, mas que ainda assim são categóricas

**6. Partindo de um DataFrame df, o que a execução do código df.corr()["X"] retorna?**

- O cálculo de correlação bruta, que deve ser concluído manualmente, a partir de comandos adicionais pelo programador.
- Um histograma com as informações necessárias para entender os dados.
- A correlação entre todas as colunas do DataFrame.
- A correlação de as todas colunas do DataFrame, em relação à coluna de nome “X”.

**7. Se duas variáveis apresentam correlação positiva, podemos concluir que há causalidade entre elas? Por quê?**

- Sim. A correlação age como prova real da causalidade, auxiliando na extração de insights em modelos de Machine Learning.
- Sim. A correlação age como prova real da causalidade, porém apenas quando a correlação é positiva.
- Não. A causalidade apenas pode ser determinada a partir dos histogramas das variáveis correlacionadas.
- Não. Duas variáveis correlacionadas não implicam, necessariamente, em uma causar a outra.

**8. O que o método .info() retorna, quando aplicado ao nosso DataFrame?**

- Retorna apenas os dados nulos do DataFrame.
- Retorna uma visão geral das colunas do DataFrame, exibindo o número de valores não nulos de cada coluna.
- Retorna uma visão geral das linhas do DataFrame, exibindo o número de valores não nulos de cada linha
- Retorna somente as colunas que são requisitadas através de parâmetros, como df.info([’coluna1’, ‘coluna2’]), por exemplo.

---

← [Comparando modelos](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a12-comparando-modelos.md)
