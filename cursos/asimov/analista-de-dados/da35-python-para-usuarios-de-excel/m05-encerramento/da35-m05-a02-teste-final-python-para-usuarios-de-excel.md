---
tipo: material
curso: "Analista de Dados"
disciplina: "Python para Usuários de Excel"
modulo: "Encerramento"
aula: 2
titulo: "Teste final – Python para Usuários de Excel"
duracao: ""
status: material
conteudo_id: 62951
video_id: ""
temas: []
---

# Teste final – Python para Usuários de Excel

[Analista de Dados](../../00-analista-de-dados.md) › [Python para Usuários de Excel](../da35-python-para-usuarios-de-excel.md) › [Encerramento](da35-m05-encerramento.md)

← [Finalizando o curso](../m05-encerramento/da35-m05-a01-finalizando-o-curso.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual método do pandas é equivalente ao PROCV do Excel?**

- .map()
- .join()
- .merge()
- .concat()

**2. Qual método do pandas pode ser usado para adicionar uma nova linha a um DataFrame?**

- .append()
- .add_row()
- .insert()
- .concat()

**3. Qual é a diferença entre .loc e .iloc no pandas?**

- .loc é usado para seleção baseada em índices numéricos, enquanto .iloc é usado para seleção baseada em rótulos.
- .loc é usado para filtrar colunas, enquanto .iloc é usado para filtrar linhas.
- .loc e .iloc são equivalentes e podem ser usados indistintamente.
- .loc é usado para seleção baseada em rótulos, enquanto .iloc é usado para seleção baseada em índices numéricos.

**4. Qual método do pandas é usado para ler arquivos CSV?**

- pd.read_excel()
- pd.read_table()
- pd.read_csv()
- pd.read_json()

**5. O que o código abaixo faz? df_vendas['dia_venda'] = df_vendas.index.date**

- Converte a coluna “dia_venda” para o tipo datetime.
- Remove a coluna “dia_venda” do DataFrame.
- Filtra as vendas que ocorreram em um dia específico.
- Cria uma nova coluna “dia_venda” com a data (sem a hora) de cada venda.

**6. Qual é a principal estrutura de dados usada no pandas para representar tabelas?**

- Dicionário
- Lista
- DataFrame
- Tupla

**7. O que o código abaixo faz? df_vendas.groupby('filial')['preco'].sum()**

- Ordena o DataFrame por filial e preço.
- Filtra as vendas onde o valor da coluna “preco” é maior que a média.
- Remove a coluna “filial” do DataFrame.
- Agrupa as vendas por filial e calcula a soma dos valores da coluna “preco” para cada filial.

**8. Qual é a diferença entre .head() e .tail() no pandas?**

- .head() exibe as primeiras linhas do DataFrame, enquanto .tail() exibe as últimas linhas.
- .head() filtra as linhas com base em uma condição, enquanto .tail() remove as linhas duplicadas.
- .head() exibe as últimas linhas do DataFrame, enquanto .tail() exibe as primeiras linhas.
- .head() e .tail() são equivalentes e podem ser usados indistintamente.

**9. Como podemos filtrar linhas de um DataFrame onde a coluna “Idade” é maior que 30?**

- df.filter(df['Idade'] > 30)
- df.select(df['Idade'] > 30)
- df[df['Idade'] > 30]
- df.find(df['Idade'] > 30)

---

← [Finalizando o curso](../m05-encerramento/da35-m05-a01-finalizando-o-curso.md)
