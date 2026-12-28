---
tipo: material
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Interagindo com bancos SQL pelo Pandas"
aula: 6
titulo: "Quiz – Interagindo com bancos SQL com Pandas"
duracao: ""
status: material
conteudo_id: 62056
video_id: ""
temas: []
---

# Quiz – Interagindo com bancos SQL com Pandas

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Interagindo com bancos SQL pelo Pandas](da08-m06-interagindo-com-bancos-sql-pelo-pandas.md)

← [UPDATE e DELETE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a05-update-e-delete.md) · [Apresentação dos exercícios](../m07-analise-dos-precos-da-gasolina-no-brasil/da08-m07-a01-apresentacao-dos-exercicios.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. No SQLite, ao criar uma tabela, utilizamos a cláusula __________ para definir um campo como chave primária.**

- PRIMARY KEY
- AUTO_INCREMENT
- FOREIGN KEY
- UNIQUE

**2. I. O comando DROP é usado para excluir registros específicos de uma tabela no SQL. II. Para inserir valores em uma tabela SQL que já existente, podemos utilizar o parâmetro if_exists='append' no método to_sql.**

- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Verdadeira
- I – Falsa; II – Falsa
- I – Verdadeira; II – Falsa

**3. Qual comando usamos no Pandas para exportar um DataFrame para uma base SQL?**

- df.to_database
- df.to_sql
- df.save_sql
- df.export_sql

**4. Qual a principal diferença entre os comandos DELETE e DROP no SQL?**

- DELETE e DROP são sinônimos no SQL
- DELETE remove registros específicos de uma tabela, enquanto DROP remove a tabela inteira
- DROP remove registros de uma tabela sem possibilidade de recuperação
- DELETE remove apenas a estrutura da tabela, mantendo os dados

**5. Qual será o resultado do código abaixo ao ser executado? query = "SELECT product_name FROM products WHERE price > 500" df = pd.read_sql(query, connection) print(df)**

- Um DataFrame contendo todos os produtos da tabela
- Um DataFrame vazio, pois nenhum produto atende ao critério
- Um erro, pois o comando SQL está incorreto
- Um DataFrame contendo os produtos com preço acima de 500

---

← [UPDATE e DELETE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a05-update-e-delete.md) · [Apresentação dos exercícios](../m07-analise-dos-precos-da-gasolina-no-brasil/da08-m07-a01-apresentacao-dos-exercicios.md) →
