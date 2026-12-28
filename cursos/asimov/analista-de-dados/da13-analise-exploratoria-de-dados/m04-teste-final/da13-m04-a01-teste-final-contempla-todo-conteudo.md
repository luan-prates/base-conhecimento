---
tipo: material
curso: "Analista de Dados"
disciplina: "Análise Exploratória de Dados"
modulo: "Teste Final"
aula: 1
titulo: "Teste Final – Contempla todo conteúdo"
duracao: ""
status: material
conteudo_id: 65005
video_id: ""
temas: []
---

# Teste Final – Contempla todo conteúdo

[Analista de Dados](../../00-analista-de-dados.md) › [Análise Exploratória de Dados](../da13-analise-exploratoria-de-dados.md) › [Teste Final](da13-m04-teste-final.md)

← [Quiz 3 – Correlação e regressão linear](../m03-correlacao-e-regressao-linear/da13-m03-a06-quiz-3-correlacao-e-regressao-linear.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual afirmação sobre o tipo object no Pandas é falsa?**

- Pode conter valores mistos (números, strings, etc.).
- É ideal para operações matemáticas como soma e média.
- Pode armazenar strings e outros tipos de dados.
- É o tipo padrão para colunas com texto em versões antigas do Pandas.

**2. Qual afirmação sobre regressão linear é verdadeira?**

- O coeficiente angular (slope) indica a mudança em y para cada unidade de x
- Requer que os dados sigam distribuição normal para ser aplicada
- Outliers não afetam os resultados da regressão
- O R² sempre aumenta ao adicionar mais variáveis

**3. O que o código abaixo faz? df['AgeRange'] = df['Age'].map({'Under 18': '[00-18]', '18-24': '[18-24]'})**

- Filtra linhas com base na idade.
- Remove valores nulos da coluna Age.
- Calcula a média de idade por grupo.
- Categoriza idades em intervalos personalizados.

**4. Complete o código para adicionar uma curva KDE ao histograma: sns.histplot(data=df, x='WorkExp', ________=True)**

- kde
- curve
- density
- line

**5. Qual vantagem o gráfico de violino tem sobre o boxplot?**

- Combina a distribuição de densidade com quartis.
- É mais simples de interpretar.
- Ignora outliers automaticamente.
- Mostra apenas valores médios.

**6. O que o código abaixo faz? df[['WorkExp', 'ConvertedCompYearly']].describe().round(2)**

- Ordena o DataFrame pelos valores das colunas.
- Filtra linhas com valores nulos nas colunas selecionadas.
- Gera estatísticas descritivas (média, mediana, etc.) para as colunas e arredonda os resultados.
- Remove outliers das colunas especificadas.

**7. Qual é a principal diferença entre sns.regplot() e sns.lmplot()?**

- lmplot permite usar o parâmetro hue para múltiplas retas de regressão
- regplot só funciona com variáveis categóricas
- lmplot não aceita dados em DataFrames
- regplot não mostra intervalos de confiança

**8. Qual afirmação sobre a correlação de Pearson é verdadeira?**

- Ignora outliers automaticamente.
- Mede relações não lineares.
- Varia de -1 (correlação negativa) a +1 (correlação positiva).
- É equivalente ao coeficiente de determinação (R²).

---

← [Quiz 3 – Correlação e regressão linear](../m03-correlacao-e-regressao-linear/da13-m03-a06-quiz-3-correlacao-e-regressao-linear.md)
