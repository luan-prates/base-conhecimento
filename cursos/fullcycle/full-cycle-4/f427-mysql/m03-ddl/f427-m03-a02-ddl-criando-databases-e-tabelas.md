---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DDL"
aula: 2
titulo: "DDL Criando Databases e Tabelas"
duracao: "06:24"
status: transcrita
conteudo_id: 19052
video_id: "8f054c29-a030-43f7-9445-755529720d1c"
temas: []
---

# DDL Criando Databases e Tabelas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DDL](f427-m03-ddl.md)

← [DDL vs DML](../m03-ddl/f427-m03-a01-ddl-vs-dml.md) · [Criando e Deletando Tabelas](../m03-ddl/f427-m03-a03-criando-e-deletando-tabelas.md) →

## Transcrição

**[00:00]** Então vamos agora de forma bem prática já fazer um exemplo aqui, onde nós vamos, por exemplo, utilizando o DDL para criar, por exemplo, um database, para criar, por exemplo, uma tabela, para remover uma tabela, para alterar dados dela. Alterar dados é no sentido de alterar o valor de uma coluna, seja adicionando uma nova, mudando o tipo, enfim. Então vou criar aqui um exemplo bem básico, só para ficar esse exemplo claro aqui. Então, DDL, não precisa necessariamente ser esse nome, normalmente você pode chamar, por exemplo, example.sql, tanto faz. Vou colocar SQL só para ficar mais fácil aqui também de identificar. Como que a gente cria um database? Como a gente já viu, nós temos o database, e dentro do database vai ter várias tabelas, entre outras coisas.

**[00:46]** Mas, de forma geral, você tem um database e tabelas. Então, a gente entra em um projeto chamado loja, então eu posso criar um database para ele. Então, CREATE DATABASE, bem simples. E o nome. Por exemplo, loja. Pode ser o nome que você quiser. O nome do projeto específico que você estiver trabalhando. FC loja. Beleza. Então nós temos aqui a nossa loja. Chamada store. Beleza. Então nós temos a nossa loja. Eu posso condicionar, por exemplo, fazer um CREATE DATABASE IF NOT EXISTS, para verificar se existe ou não. Essa aqui é a forma mais purista de criar um banco de dados. Bem simples mesmo, simplesmente ele vai criar esse banco de dados, ele vai desistir, obviamente você roda esse comando de novo, e ele vai dar um erro falando que esse banco já existe.

**[01:33]** Tem outras coisas que a gente pode colocar aqui também, como COLLECTION, não é assunto dessa aula, COLLECTION é um assunto particular. De forma geral, a gente tem o utf8mb4, que é um formato de armazenamento, entra toda a parte de charset, caracteres, de codificação, que é assunto específico que a gente pode discutir depois, mas por ora, o comando mais purista possível para criar um database novo, é assim. Simplesmente posso vir aqui. E isso aqui vai funcionar independente da ferramenta que você estiver utilizando. Se você quiser criar o database, vou criar aqui no meu MySQL Arch Linux. Obviamente você utiliza a ferramenta que quiser. Eu já mostrei algumas opções. Atualiza aqui. Teremos aqui o nosso Full Cycle Store. Se eu quiser selecionar ele, vamos de USE aqui. Lembrando aqui.

**[02:22]** Posso declarar meus comandos aqui. USE, Full Cycle Store. Eu poderia clicar aqui em cima também, pela interface. Beleza, então estou selecionado ele aqui. Como que eu crio uma tabela? Vou criar aqui para ficar bem fácil da gente entender. Vou criar uma tabela bem simples. Então, CREATE, TABLE, customers. E aqui eu vou colocar a estrutura da minha tabela, ou seja, quais colunas que terão nela. Eu vou criar primeiramente uma coluna ID, ela vai ser do tipo INT, por hora apenas isso. E o NAME vai ser do tipo VARCHAR. Esse VARCHAR aqui, depois eu vou explicar mais sobre esses tipos.

**[03:09]** Quando eu coloco um VARCHAR, nesse caso aqui, eu estou falando que a quantidade máxima de caracteres que Esse nome vai ter até 100 caracteres. Se eu tentar colocar mais de 100 caracteres, ele não vai aceitar. Ponto importante aqui, veja que se eu coloco uma vírgula aqui no final, ele vai dar um erro. Minha linguagem aqui está errada. Ou seja, esse formato aqui está errado. Então, a última coluna que eu estou declarando aqui, eu não posso de forma alguma colocar essa vírgula. Então, bem simples. Aqui estamos sugerindo que eu coloque uma primary key para definir que esse valor é minha chave primária. Eu já falei sobre isso. Então, posso deixar aqui. Se não, eu terei que depois alterar essa tabela para colocar essa informação. Então, se eu estou criando essa tabela também. Obviamente, existem outras coisas que eu posso colocar. Posso colocar uma collection específica para ela. Posso definir um modelo de armazenamento.

**[03:56]** Posso fazer um CREATE TABLE IF NOT EXISTS para verificar se essa tabela existe ou não. Então, tem algumas... Coisas que a gente pode fazer aqui para tornar o processo de criação menos verboso no sentido de ter erros. Então, beleza. Vamos ver se isso aqui está certo. Posso vir aqui. E, olha lá. Deu tudo certo aqui. Se eu atualizo aqui, tem aqui nossas tabelas e tem aqui nossas customers. Um comando interessante que você tem aqui, vou até fazer direto aqui. Você pode fazer aqui um SHOW CREATE. Uma vez que eu já selecionei o banco, já está no meu banco, no meu database, SHOW CREATE TABLE, e eu vou pegar a nossa tabela, customers. Ele vai mostrar exatamente qual é o comando que eu vou utilizar para criar essa tabela. Então, veja aí atrás aqui, o comando exato para criar essa tabela.

**[04:46]** Veja que ele colocou as informações default que eu poderia ter personalizado, como, por exemplo, a engine do nosso banco e no DB, vou falar depois sobre isso, e o nosso charset, o UTF8MB4 e a collation, o UTF8MB4, E já colocou essa aqui como default. Essa aqui é excelente. Vou utilizá-la em muitos projetos e realmente ela atende até projetos legados. Enfim. Então tem esse comandinho aqui. E outro comandinho que tem que ser interessante também é o DESCRIBE. DESCRIBE. Que você pode pegar o nome da tabela. Lembrando, como eu já estou com esse banco selecionado aqui, dessa forma funciona. Mas se eu quiser especificar o banco, por exemplo, full_cycle, store, ponto, o nome da tabela também funciona. Caso você queira ver se eu vou de um outro banco que você não deu USE nele.

**[05:33]** Olha essa opção aqui, que eu vejo só ela. Veja que o DESCRIBE, ele descreve para mim a estrutura da tabela, então ele vai mostrar aqui quais são as colunas que eu tenho, quais são os tipos, se o valor é NULL ou não, se é uma Primary Key, se tem algum valor Default pré-definido, e essas são outras informações que eu posso colocar nessa tabela, como comentários, etc. Beleza? Então veja que nessa tabela eu tenho essas duas colunas, Conforme eu vejo aqui. Esses dois comandos aqui são bem úteis, SHOW, CREATE TABLE, especialmente esse da Squadron, que é basicamente a Squadron e o nome da tua tabela. Então basicamente é assim que você cria uma tabela. E obviamente essa tabela você pode enriquecer nela com o tempo, colocando outras colunas, mudando as configurações, adicionando, removendo, enfim, tudo isso aí é algo que você vai trabalhando de acordo com o teu projeto.

---

← [DDL vs DML](../m03-ddl/f427-m03-a01-ddl-vs-dml.md) · [Criando e Deletando Tabelas](../m03-ddl/f427-m03-a03-criando-e-deletando-tabelas.md) →
