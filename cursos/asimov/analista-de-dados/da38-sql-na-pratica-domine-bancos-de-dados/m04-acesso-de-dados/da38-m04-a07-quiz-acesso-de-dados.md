---
tipo: material
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Acesso de dados"
aula: 7
titulo: "Quiz – Acesso de dados"
duracao: ""
status: material
conteudo_id: 62954
video_id: ""
temas: []
---

# Quiz – Acesso de dados

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Acesso de dados](da38-m04-acesso-de-dados.md)

← [Solução de Desafios – Parte 2](../m04-acesso-de-dados/da38-m04-a06-solucao-de-desafios-parte-2.md) · [Um pouco mais sobre LIKE](../m05-acesso-avancado/da38-m05-a01-um-pouco-mais-sobre-like.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Analise o seguinte trecho de código SQL: SELECT DISTINCT Country FROM Customers ORDER BY Country; O que esse comando faz?**

- Retorna o número de clientes por país.
- Retorna uma lista de países únicos, ordenados alfabeticamente.
- Retorna todos os países da tabela, incluindo duplicatas.
- Retorna todos os clientes ordenados por país.

**2. Qual comando SQL seleciona todas as colunas da tabela “Customers”?**

- SELECT ALL FROM Customers;
- SELECT EVERYTHING FROM Customers;
- SELECT * FROM Customers;
- SELECT COLUMNS FROM Customers;

**3. Qual comando SQL seleciona todos os clientes da Alemanha?**

- SELECT * FROM Customers WHERE Country == 'Germany';
- SELECT * FROM Customers WHERE Country = 'Germany';
- SELECT * FROM Customers WHERE Country LIKE 'Germany';
- SELECT * FROM Customers WHERE Country IS 'Germany';

**4. Complete o comando SQL para selecionar todas as cidades distintas da tabela “Customers”: SELECT __________ City FROM Customers;**

- DIFFERENT
- ALL
- UNIQUE
- DISTINCT

**5. Qual comando SQL seleciona apenas as colunas “CustomerName” e “City” da tabela “Customers”?**

- SELECT * FROM Customers WHERE CustomerName, City;
- SELECT ALL CustomerName, City FROM Customers;
- SELECT CustomerName AND City FROM Customers;
- SELECT CustomerName, City FROM Customers;

---

← [Solução de Desafios – Parte 2](../m04-acesso-de-dados/da38-m04-a06-solucao-de-desafios-parte-2.md) · [Um pouco mais sobre LIKE](../m05-acesso-avancado/da38-m05-a01-um-pouco-mais-sobre-like.md) →
