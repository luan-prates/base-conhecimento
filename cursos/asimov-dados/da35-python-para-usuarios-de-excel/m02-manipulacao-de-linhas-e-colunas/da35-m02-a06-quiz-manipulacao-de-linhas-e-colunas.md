---
tipo: material
curso: "Analista de Dados"
disciplina: "Python para Usuários de Excel"
modulo: "Manipulação de linhas e colunas"
aula: 6
titulo: "Quiz – Manipulação de linhas e colunas"
duracao: ""
status: material
conteudo_id: 62948
video_id: ""
temas: []
---

# Quiz – Manipulação de linhas e colunas

[Analista de Dados](../../00-analista-de-dados.md) › [Python para Usuários de Excel](../da35-python-para-usuarios-de-excel.md) › [Manipulação de linhas e colunas](da35-m02-manipulacao-de-linhas-e-colunas.md)

← [Miniprojeto 03 – Adição de linhas à tabela](../m02-manipulacao-de-linhas-e-colunas/da35-m02-a05-miniprojeto-03-adicao-de-linhas-a-tabela.md) · [Mesclando tabelas – o PROCV no Python](../m03-procv-e-operacoes-em-tabelas/da35-m03-a01-mesclando-tabelas-o-procv-no-python.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Como podemos criar uma nova coluna em um DataFrame que seja a metade dos valores de uma coluna numérica existente?**

- df['Nova Coluna'] = df['Coluna Numérica'] - 2.
- df['Nova Coluna'] = df['Coluna Numérica'] / 2.
- df['Nova Coluna'] = df['Coluna Numérica'] * 2.
- df['Nova Coluna'] = df['Coluna Numérica'] + 2.

**2. Qual é a diferença entre adicionar uma nova linha usando .loc e usando pd.concat?**

- .loc remove linhas, enquanto pd.concat adiciona linhas.
- .loc adiciona uma linha especificando o índice, enquanto pd.concat concatena DataFrames e pode redefinir os índices.
- .loc e pd.concat são equivalentes e podem ser usados indistintamente.
- .loc só funciona para adicionar colunas, enquanto pd.concat só funciona para adicionar linhas.

**3. O que o código df_vendas[df_vendas[coluna_filtro].isin(opcoes_filtro_selecionadas)] faz?**

- Remove as colunas do DataFrame df_vendas que não estão na lista opcoes_filtro_selecionadas.
- Adiciona novas linhas ao DataFrame df_vendas com base na lista opcoes_filtro_selecionadas.
- Ordena o DataFrame df_vendas com base na coluna coluna_filtro.
- Filtra as linhas do DataFrame df_vendas onde os valores da coluna coluna_filtro estão presentes na lista opcoes_filtro_selecionadas.

**4. Qual é a finalidade do método .isin() no contexto de filtragem de linhas em um DataFrame?**

- Ordenar os valores de uma coluna em ordem crescente.
- Remover valores duplicados de uma coluna.
- Somar os valores de uma coluna.
- Verificar se os valores de uma coluna estão presentes em uma lista específica.

**5. Qual é a finalidade do método .to_csv()?**

- Carregar um arquivo CSV em um DataFrame.
- Salvar o DataFrame em um arquivo CSV.
- Filtrar o DataFrame com base em uma condição.
- Exibir o DataFrame no console.

---

← [Miniprojeto 03 – Adição de linhas à tabela](../m02-manipulacao-de-linhas-e-colunas/da35-m02-a05-miniprojeto-03-adicao-de-linhas-a-tabela.md) · [Mesclando tabelas – o PROCV no Python](../m03-procv-e-operacoes-em-tabelas/da35-m03-a01-mesclando-tabelas-o-procv-no-python.md) →
