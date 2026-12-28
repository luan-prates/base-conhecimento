---
tipo: material
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Índices filtros e groupby"
aula: 6
titulo: "Quiz – Índices, filtros e groupby"
duracao: ""
status: material
conteudo_id: 62054
video_id: ""
temas: []
---

# Quiz – Índices, filtros e groupby

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Índices filtros e groupby](da08-m04-indices-filtros-e-groupby.md)

← [Groupby](../m04-indices-filtros-e-groupby/da08-m04-a05-groupby.md) · [Merge, concat e join](../m05-lendo-e-combinando-tabelas/da08-m05-a01-merge-concat-e-join.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. O que será exibido ao executar o seguinte código? import pandas as pd data = {'A': [1, 2, None, 4], 'B': [None, 5, 6, 7]} df = pd.DataFrame(data) df.fillna(0, inplace=True) print(df)**

- O código retornará um erro, pois o método fillna() exige colunas específicas
- O DataFrame original não será alterado
- Os valores ausentes serão substituídos por 0
- Apenas os valores da coluna ‘A’ serão substituídos por 0

**2. Qual das opções abaixo representa a principal função do método iloc em um DataFrame do Pandas?**

- Remover valores ausentes de um DataFrame
- Filtrar um DataFrame de acordo com condições lógicas
- Selecionar elementos com base em seus rótulos
- Selecionar elementos com base em sua posição numérica

**3. Qual a principal diferença entre os métodos dropna() e fillna() no tratamento de valores ausentes?**

- dropna() substitui valores ausentes por 0, enquanto fillna() remove linhas vazias
- dropna() remove linhas ou colunas com valores ausentes, enquanto fillna() substitui esses valores
- dropna() remove apenas colunas vazias, enquanto fillna() remove apenas linhas vazias
- Ambos os métodos removem linhas com valores ausentes

**4. Para redefinir o índice de um DataFrame, movendo-o para uma coluna comum, utilizamos o método __________.**

- set_index()
- reset_index()
- drop_index()
- rename_index()

**5. I. O método fillna() pode ser usado para substituir valores ausentes por um valor específico. II. O método groupby() permite agrupar dados de um DataFrame e aplicar funções estatísticas, como soma e média.**

- I – Falsa; II – Verdadeira
- I – Falsa; II – Falsa
- I – Verdadeira; II – Falsa
- I – Verdadeira; II – Verdadeira

---

← [Groupby](../m04-indices-filtros-e-groupby/da08-m04-a05-groupby.md) · [Merge, concat e join](../m05-lendo-e-combinando-tabelas/da08-m05-a01-merge-concat-e-join.md) →
