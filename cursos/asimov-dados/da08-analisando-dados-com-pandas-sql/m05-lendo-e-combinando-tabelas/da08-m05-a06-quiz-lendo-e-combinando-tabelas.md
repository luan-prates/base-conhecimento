---
tipo: material
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Lendo e combinando tabelas"
aula: 6
titulo: "Quiz – Lendo e combinando tabelas"
duracao: ""
status: material
conteudo_id: 62055
video_id: ""
temas: []
---

# Quiz – Lendo e combinando tabelas

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Lendo e combinando tabelas](da08-m05-lendo-e-combinando-tabelas.md)

← [Encerramento](../m05-lendo-e-combinando-tabelas/da08-m05-a05-encerramento.md) · [Inserindo dados em uma BD](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a01-inserindo-dados-em-uma-bd.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Para realizar uma junção de DataFrames onde todas as linhas dos dois conjuntos sejam mantidas, usamos o tipo de merge chamado __________.**

- Outer
- Left
- Right
- Inner

**2. I. O método sort_values() pode ser utilizado para ordenar os dados de um DataFrame com base em uma coluna específica. II. O método apply() permite aplicar uma função a cada elemento de uma coluna do DataFrame.**

- I – Verdadeira; II – Falsa
- I – Falsa; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Verdadeira

**3. Qual dos métodos abaixo é utilizado para combinar DataFrames com base nos índices em vez das colunas?**

- merge
- join
- concat
- append

**4. O que será exibido ao executar o seguinte código? import pandas as pd df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]}) df['C'] = df['A'].map(lambda x: x * 2) print(df)**

- A coluna “C” conterá os valores da coluna “A” multiplicados por 2
- O código retornará um erro, pois map() só pode ser usado em DataFrames completos
- O método map() não permite operações matemáticas dentro da função lambda
- A coluna “C” conterá os valores da coluna “B” multiplicados por 2

**5. Qual a principal diferença entre os métodos pd.read_csv() e pd.read_json()?**

- pd.read_csv() é utilizado para ler arquivos estruturados em colunas separadas por delimitadores, enquanto pd.read_json() lê arquivos no formato de dicionários estruturados em JSON
- pd.read_json() é mais rápido e eficiente para qualquer tipo de arquivo
- Ambos os métodos realizam a mesma função e podem ser usados de forma intercambiável
- pd.read_csv() lê arquivos em formato JSON, enquanto pd.read_json() lê arquivos CSV

---

← [Encerramento](../m05-lendo-e-combinando-tabelas/da08-m05-a05-encerramento.md) · [Inserindo dados em uma BD](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a01-inserindo-dados-em-uma-bd.md) →
