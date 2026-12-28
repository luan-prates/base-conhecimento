---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Interagindo com bancos SQL pelo Pandas"
aula: 5
titulo: "UPDATE e DELETE"
duracao: "03:51"
status: transcrita
conteudo_id: 1597
video_id: "c08d84c3-6a9c-480a-b748-758efad82730"
temas: []
---

# UPDATE e DELETE

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Interagindo com bancos SQL pelo Pandas](da08-m06-interagindo-com-bancos-sql-pelo-pandas.md)

← [SELECT, FROM e WHERE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a04-select-from-e-where.md) · [Quiz – Interagindo com bancos SQL com Pandas](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a06-quiz-interagindo-com-bancos-sql-com-pandas.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** E, galera, para fechar agora o nosso curso de SQL, eu quero apresentar outros dois comandos mais simples, que seriam o update e o delete. Esses, eu acho mais relevante serem feitos com comandos SQL, de fato, do que com pandas. Na verdade, o pandas até consegue lidar bem com o update. Então, vamos lá. Vamos colocar aqui um espacinho. Seria o update e delete. O que seria o update? Vamos supor que a gente tem algum conjunto em específico que já esteja guardado e a gente quer trocar alguma informação. Por exemplo, esse cara daqui, o A, eu quero trocar 217. Como é que eu faria isso? Eu vou, de novo, pegar aqui o nosso cursor, vou deletar essa query e eu vou utilizar o update. Então, o que eu digo no update? Eu digo, atualize, passo aqui a tabela.

**[00:47]** Então, atualize a tabela data e eu vou colocar uma palavra chamada set, que eu vou dizer, defina. Então, atualize a tabela e defina. E eu vou dizer o que eu vou definir. Eu quero definir que o A, ou seja, essa informação aqui não é mais 217, ele é 218. E aqui, como é que eu sei que eu quero tratar com a informação do A desse cara em específico? Eu preciso passar alguma lógica condicional para que o SQL entenda, que o banco de dados entenda no fato que é especificamente esse cara daqui. E aí, por isso que eu gosto de manter o index name único, porque eu vou utilizar o index para poder fazer essa associação. E aqui eu vou dizer, where index name for igual a B. Vou executar essa query aqui, vamos ver se vai funcionar. Aqui em tese, ele executou.

**[01:35]** Por se tratar de uma inserção do banco, eu vou usar um commit e eu vou ver se funcionou. Aqui, eu vou atualizar ela, vou dar um show table. Reparem agora que o meu A aqui foi substituído para 218. Eu também poderia substituir simultaneamente o A e o B, os dois valores ali naquele caso. Eu poderia vir aqui, aliás, eu vou colocar embaixo, colocar A igual a 218, B vai ser igual a 228. O A agora vai ser 220. E aqui eu só colocaria uma vírgula para indicar que tem mais uma alteração que seria feita nesse valor aqui, utilizando isso. Então, eu vou executar esses dois caras aqui, executados aqui embaixo, commit e execute. De novo, eu vou visualizar o meu banco de dados.

**[02:24]** E aqui ele foi atualizado para 220 e 228. No Pandas, a gente faria isso, utilizando o nosso toSql e aqui eu faria uma troca por replace, para que ele faça a substituição, a lógica seria essa, mas eu particularmente gosto de fazê-la mais no Sql. Então, não tenho muita experiência, para ser sincero, eu vou ficar fazendo esses comandos de update ali dentro. E o último comando que eu queria passar para vocês é o delete. E o delete é um que eu não encontrei, por enquanto, uma forma de fazer com o Pandas, eu faço bem pouquinho, para ser sincero, e é que quando eu preciso fazer, eu uso mesmo o comando do Sql. Então, a lógica do delete é, delete, quero deletar alguma linha, isso aqui é diferente de drop, drop joga fora a tabela ou o banco de dados, delete joga fora entradas, lembre-se que entradas são as linhas, e eu vou deletar da tabela data, os valores que o índice for igual a 1.

**[03:20]** Então, vamos supor que eu queira jogar fora essa linha aqui, eu jogaria simplesmente assim e daria um commit. Vou executar os dois aqui, vou pedir para o banco de dados atualizar aqui, e reparem que a gente não tem mais essa informação. Então, pessoal, esses são todos os comandos principais com o Sql, e aí utilizando essas duas, vocês vão conseguir resolver, eu acho que praticamente todos os problemas que vão aparecer na vida de vocês, utilizando programação. Espero que tenha ficado claro qualquer uma dessas aulas, qualquer dúvida que tenha ficado por enquanto, deixe nos comentários abaixo.

---

← [SELECT, FROM e WHERE](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a04-select-from-e-where.md) · [Quiz – Interagindo com bancos SQL com Pandas](../m06-interagindo-com-bancos-sql-pelo-pandas/da08-m06-a06-quiz-interagindo-com-bancos-sql-com-pandas.md) →
