---
tipo: material
curso: "Analista de Dados"
disciplina: "Python para Usuários de Excel"
modulo: "PROCV e operações em tabelas"
aula: 6
titulo: "Quiz – PROCV e operações em tabelas"
duracao: ""
status: material
conteudo_id: 62949
video_id: ""
temas: []
---

# Quiz – PROCV e operações em tabelas

[Analista de Dados](../../00-analista-de-dados.md) › [Python para Usuários de Excel](../da35-python-para-usuarios-de-excel.md) › [PROCV e operações em tabelas](da35-m03-procv-e-operacoes-em-tabelas.md)

← [Miniprojeto 05 – Tabela dinâmica](../m03-procv-e-operacoes-em-tabelas/da35-m03-a05-miniprojeto-05-tabela-dinamica.md) · [Criando gráficos com Plotly](../m04-criando-graficos-interativos/da35-m04-a01-criando-graficos-com-plotly.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual método do pandas é utilizado para contar a frequência de valores únicos em uma coluna?**

- df['coluna'].sum()
- df['coluna'].mean()
- df['coluna'].unique()
- df['coluna'].value_counts()

**2. No código abaixo, qual é o propósito do método .merge()? df_vendas = pd.merge(df_vendas.reset_index(), df_produtos[['produto', 'preco']], on='produto')**

- Adicionar uma nova coluna ao DataFrame df_vendas com base nos valores de df_produtos.
- Remover duplicatas de df_vendas com base na coluna produto.
- Filtrar as linhas de df_vendas que têm correspondência em df_produtos.
- Combinar df_vendas e df_produtos com base na coluna produto.

**3. Como podemos adicionar uma coluna de “TOTAL GERAL” em uma tabela dinâmica criada com pivot_table?**

- vendas_pivotada['TOTAL GERAL'] = vendas_pivotada.mean(axis=1)
- vendas_pivotada['TOTAL GERAL'] = vendas_pivotada.max(axis=1)
- endas_pivotada['TOTAL GERAL'] = vendas_pivotada.count(axis=1)
- vendas_pivotada['TOTAL GERAL'] = vendas_pivotada.sum(axis=1)

**4. Qual é a função do parâmetro aggfunc no método pivot_table?**

- Especificar a coluna que será usada como coluna no DataFrame final.
- Especificar o cálculo que será realizado nos valores da tabela resultante.
- Especificar o número de linhas a serem exibidas.
- Especificar a coluna que será usada como índice.

**5. Qual é a principal diferença entre .merge() e .map() no pandas?**

- .merge() filtra linhas, enquanto .map() ordena colunas.
- .merge() e .map() são equivalentes e podem ser usados indistintamente.
- .merge() remove duplicatas, enquanto .map() adiciona novas colunas.
- .merge() combina DataFrames, enquanto .map() transforma valores de uma coluna.

---

← [Miniprojeto 05 – Tabela dinâmica](../m03-procv-e-operacoes-em-tabelas/da35-m03-a05-miniprojeto-05-tabela-dinamica.md) · [Criando gráficos com Plotly](../m04-criando-graficos-interativos/da35-m04-a01-criando-graficos-com-plotly.md) →
