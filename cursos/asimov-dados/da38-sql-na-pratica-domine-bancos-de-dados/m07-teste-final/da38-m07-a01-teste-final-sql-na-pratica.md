---
tipo: material
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Teste final"
aula: 1
titulo: "Teste final – SQL na prática"
duracao: ""
status: material
conteudo_id: 62958
video_id: ""
temas: []
---

# Teste final – SQL na prática

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Teste final](da38-m07-teste-final.md)

← [Quiz – Joins e Aliases](../m06-joins-e-aliases/da38-m06-a08-quiz-joins-e-aliases.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual tipo de JOIN retorna todos os registros da tabela à esquerda e os registros correspondentes da tabela à direita?**

- RIGHT JOIN
- INNER JOIN
- FULL JOIN
- LEFT JOIN

**2. Analise o seguinte trecho de código SQL: SELECT AVG(UnitPrice) AS PrecoMedio FROM Products;**

- Retorna o preço mais alto dos produtos.
- Retorna a soma dos preços dos produtos.
- Retorna o preço mais baixo dos produtos.
- Retorna a média de preço dos produtos.

**3. Qual é a principal diferença entre o uso de GROUP BY em SQL e groupby() em Python (Pandas)?**

- Em SQL, GROUP BY agrupa registros para aplicar funções de agregação, enquanto em Python, groupby() faz o mesmo, mas retorna um objeto que precisa ser combinado com funções como sum() ou count().
- Em SQL, GROUP BY é usado para filtrar registros, enquanto em Python, groupby() é usado para criar novas colunas.
- Em SQL, GROUP BY ordena os registros, enquanto em Python, groupby() remove duplicatas.
- Em SQL, GROUP BY e groupby() em Python têm exatamente a mesma funcionalidade.

**4. Qual é a principal diferença entre INSERT INTO e UPDATE?**

- INSERT INTO adiciona novos registros, enquanto UPDATE modifica registros existentes.
- INSERT INTO modifica registros existentes, enquanto UPDATE adiciona novos registros.
- Ambos são usados para adicionar novos registros.
- Ambos são usados para modificar registros existentes.

**5. Qual é a sintaxe correta para atribuir um alias à coluna “Nome” em uma consulta SQL?**

- SELECT Nome NomeCliente FROM Clientes;
- SELECT Nome = NomeCliente FROM Clientes;
- SELECT Nome -> NomeCliente FROM Clientes;
- SELECT Nome AS NomeCliente FROM Clientes;

**6. Qual é a principal diferença entre SELECT e DISTINCT?**

- SELECT retorna apenas linhas únicas, enquanto DISTINCT retorna todas as linhas.
- Ambos retornam todas as linhas.
- SELECT retorna todas as linhas, enquanto DISTINCT retorna apenas linhas únicas.
- Ambos retornam apenas linhas únicas.

**7. Analise o seguinte trecho de código SQL: SELECT DISTINCT City FROM Customers ORDER BY City; O que esse comando faz?**

- Retorna uma lista de cidades únicas, ordenadas alfabeticamente.
- Retorna apenas a primeira cidade da tabela.
- Retorna todas as cidades em ordem decrescente.
- Retorna todas as cidades da tabela, incluindo duplicatas.

**8. Qual comando SQL retorna todos os clientes da tabela “Clientes” que estão no país “Brasil”?**

- SELECT * FROM Clientes WHERE Country IS 'Brasil';
- SELECT * FROM Clientes WHERE Country LIKE 'Brasil';
- SELECT * FROM Clientes WHERE Country == 'Brasil';
- SELECT * FROM Clientes WHERE Country = 'Brasil';

**9. Qual comando SQL retorna os países que têm mais de 5 clientes na tabela “Clientes”?**

- SELECT Country FROM Clientes HAVING COUNT(*) > 5;
- SELECT Country FROM Clientes GROUP BY Country HAVING COUNT(*) > 5;
- SELECT Country FROM Clientes GROUP BY Country WHERE COUNT(*) > 5;
- SELECT Country FROM Clientes WHERE COUNT(*) > 5 GROUP BY Country;

**10. Qual comando SQL é usado para selecionar todas as colunas de uma tabela chamada “Clientes”?**

- SELECT EVERYTHING FROM Clientes;
- SELECT COLUMNS FROM Clientes;
- SELECT ALL FROM Clientes;
- SELECT * FROM Clientes;

---

← [Quiz – Joins e Aliases](../m06-joins-e-aliases/da38-m06-a08-quiz-joins-e-aliases.md)
