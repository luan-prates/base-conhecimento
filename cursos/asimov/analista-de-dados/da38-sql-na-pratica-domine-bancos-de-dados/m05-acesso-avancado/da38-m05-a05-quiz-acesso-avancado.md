---
tipo: material
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Acesso Avançado"
aula: 5
titulo: "Quiz – Acesso avançado"
duracao: ""
status: material
conteudo_id: 62955
video_id: ""
temas: []
---

# Quiz – Acesso avançado

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Acesso Avançado](da38-m05-acesso-avancado.md)

← [Testando novas tabelas – Exploratória](../m05-acesso-avancado/da38-m05-a04-testando-novas-tabelas-exploratoria.md) · [SQL Joins](../m06-joins-e-aliases/da38-m06-a01-sql-joins.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual comando SQL retorna todos os clientes cujos nomes começam com ‘A’ ou ‘B’?**

- SELECT * FROM Customers WHERE CustomerName LIKE 'A%' WITH CustomerName LIKE 'B%';
- SELECT * FROM Customers WHERE CustomerName LIKE '[A-B]%';
- SELECT * FROM Customers WHERE CustomerName LIKE 'A%' OR CustomerName LIKE 'B%';
- SELECT * FROM Customers WHERE CustomerName LIKE 'A%' AND CustomerName LIKE 'B%';

**2. Qual é a principal diferença entre WHERE e HAVING?**

- WHERE filtra grupos, enquanto HAVING filtra registros.
- Ambos são usados para filtrar grupos.
- WHERE filtra registros, enquanto HAVING filtra grupos.
- Ambos são usados para filtrar registros.

**3. Complete o comando SQL para contar o número de clientes por país: SELECT Country, COUNT(*) FROM Customers __________ BY Country;**

- ORDER
- GROUP
- FILTER
- SORT

**4. Complete o comando SQL para retornar países com mais de 5 clientes: SELECT Country, COUNT(*) FROM Customers GROUP BY Country __________ COUNT(*) > 5;**

- HAVING
- WITH
- FILTER
- WHERE

**5. Qual é a principal diferença entre GROUP BY e ORDER BY?**

- Ambos são usados para ordenar registros.
- Ambos são usados para agrupar registros.
- GROUP BY ordena registros, enquanto ORDER BY agrupa registros.
- GROUP BY agrupa registros, enquanto ORDER BY ordena registros.

---

← [Testando novas tabelas – Exploratória](../m05-acesso-avancado/da38-m05-a04-testando-novas-tabelas-exploratoria.md) · [SQL Joins](../m06-joins-e-aliases/da38-m06-a01-sql-joins.md) →
