---
tipo: material
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Conceitos Básicos de Pandas"
aula: 6
titulo: "Quiz – Conceitos Básicos de Pandas"
duracao: ""
status: material
conteudo_id: 62057
video_id: ""
temas: []
---

# Quiz – Conceitos Básicos de Pandas

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Conceitos Básicos de Pandas](da08-m03-conceitos-basicos-de-pandas.md)

← [DataFrames e manipulação de colunas](../m03-conceitos-basicos-de-pandas/da08-m03-a05-dataframes-e-manipulacao-de-colunas.md) · [Iloc e Filtros](../m04-indices-filtros-e-groupby/da08-m04-a01-iloc-e-filtros.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual a principal diferença entre os métodos loc e iloc ao selecionar linhas em um DataFrame?**

- Ambos selecionam por rótulo
- Ambos selecionam por posição numérica
- loc seleciona por posição numérica e iloc por rótulo
- loc seleciona por rótulo e iloc por posição numérica

**2. Para calcular o faturamento total por filial em um DataFrame chamado df, utilizamos a função __________ seguida de __________.**

- pivot_table, mean
- filter, count
- groupby, sum
- merge, sum

**3. O que acontece ao executar o código abaixo? import pandas as pd dados = {'produto': ['A', 'B', 'C'], 'preco': [10, 20, 30]} df = pd.DataFrame(dados) df['total'] = df['preco'] * 2 print(df)**

- Uma nova coluna chamada ‘total’ é criada com os valores da coluna ‘preco’ multiplicados por 2
- Nenhuma mudança acontece no DataFrame
- Retorna um erro, pois não é possível criar novas colunas no Pandas
- A coluna ‘preco’ é substituída pelos valores multiplicados por 2

**4. I. O Pandas permite criar Series a partir de listas, dicionários e arrays do NumPy. II. Se um índice não for especificado ao criar uma Series, o Pandas atribui índices numéricos automaticamente.**

- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa

**5. Qual das opções abaixo é uma funcionalidade do Pandas?**

- Construir modelos de machine learning
- Criar interfaces gráficas para aplicativos
- Gerenciar conexões com bancos de dados SQL
- Criar e manipular tabelas de dados

---

← [DataFrames e manipulação de colunas](../m03-conceitos-basicos-de-pandas/da08-m03-a05-dataframes-e-manipulacao-de-colunas.md) · [Iloc e Filtros](../m04-indices-filtros-e-groupby/da08-m04-a01-iloc-e-filtros.md) →
