---
tipo: material
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Joins e Aliases"
aula: 8
titulo: "Quiz – Joins e Aliases"
duracao: ""
status: material
conteudo_id: 62957
video_id: ""
temas: []
---

# Quiz – Joins e Aliases

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Joins e Aliases](da38-m06-joins-e-aliases.md)

← [Resolução de Joins – Parte 2](../m06-joins-e-aliases/da38-m06-a07-resolucao-de-joins-parte-2.md) · [Teste final – SQL na prática](../m07-teste-final/da38-m07-a01-teste-final-sql-na-pratica.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual é a principal diferença entre INNER JOIN e LEFT JOIN?**

- Ambos retornam todos os registros de ambas as tabelas.
- INNER JOIN retorna apenas os registros correspondentes, enquanto LEFT JOIN retorna todos os registros da tabela à esquerda e os correspondentes da tabela à direita.
- Ambos retornam apenas os registros correspondentes.
- INNER JOIN retorna todos os registros de ambas as tabelas, enquanto LEFT JOIN retorna apenas os registros correspondentes.

**2. Complete o comando SQL para listar todos os clientes e os pedidos associados, incluindo clientes que não fizeram nenhum pedido: SELECT c."CustomerName", o."OrderID" FROM "Customers" c __________ JOIN "Orders" o ON o."CustomerID" = c."CustomerID";**

- RIGHT
- INNER
- LEFT
- FULL

**3. Qual tipo de JOIN retorna todos os registros de ambas as tabelas, com correspondências onde disponíveis?**

- FULL JOIN
- INNER JOIN
- LEFT JOIN
- RIGHT JOIN

**4. Qual é o propósito de usar aliases em consultas SQL?**

- Para criptografar os dados.
- Para criar novas tabelas temporárias.
- Para deletar dados desnecessários.
- Para melhorar a legibilidade e concisão das consultas.

**5. Analise o seguinte trecho de código SQL: SELECT f.nome AS Funcionario, d.nome AS Departamento FROM funcionarios f INNER JOIN departamentos d ON f.departamento_id = d.id; O que esse comando faz?**

- Retorna todos os departamentos, incluindo aqueles sem funcionários.
- Retorna apenas os funcionários que têm um departamento associado.
- Retorna todos os funcionários, independentemente de terem um departamento associado.
- Retorna todos os funcionários e seus departamentos, incluindo funcionários sem departamento.

---

← [Resolução de Joins – Parte 2](../m06-joins-e-aliases/da38-m06-a07-resolucao-de-joins-parte-2.md) · [Teste final – SQL na prática](../m07-teste-final/da38-m07-a01-teste-final-sql-na-pratica.md) →
