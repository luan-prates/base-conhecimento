---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DDL"
aula: 3
titulo: "Criando e Deletando Tabelas"
duracao: "02:50"
status: transcrita
conteudo_id: 19053
video_id: "1d8c6734-dee1-4800-8a12-8df53fb42a66"
temas: []
---

# Criando e Deletando Tabelas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DDL](f427-m03-ddl.md)

← [DDL Criando Databases e Tabelas](../m03-ddl/f427-m03-a02-ddl-criando-databases-e-tabelas.md) · [Constraints](../m03-ddl/f427-m03-a04-constraints.md) →

## Transcrição

**[00:00]** Continuando, vamos criar agora uma outra tabela, por exemplo, essa mesma tabela, mas eu vou criá-la de propósito, de forma intencional, com o nome errado. Chamada, por exemplo, Client. Não que esteja errado, mas o nome em português. Beleza? Primeira coisa que eu vou fazer, eu vou mostrar que isso aqui funciona. Obviamente, a gente já viu que isso aqui funciona, não tem segredo. Então, se eu ver aqui, ele roda. Rodei. Minha tabela foi criada. Está aqui. A tabela Client. E o que eu posso fazer? Primeiramente, eu vou mostrar que eu posso alterar a estrutura dessa tabela, seja adicionando colunas, mudando o tipo, enfim. Então, como que eu mudo a estrutura? Lembrando que aqui eu estou utilizando CREATE TABLE em minúsculo, mas tanto faz você fazer CREATE TABLE maiúsculo. Aqui a mesma coisa.

**[00:53]** CREATE TABLE. Agora, eu não vou criar TABLE, eu vou alterar a estrutura dessa tabela de clientes, vou adicionar uma nova coluna. Então, eu vou fazer aqui, ALTER TABLE, pegar a nossa tabela de clients. Vou adicionar, então, vou adicionar, eu posso adicionar o que eu quiser, então, vou adicionar uma coluna nova chamada, por exemplo, então, ADD COLUMN, você especifica o que você vai adicionar, e ele já completou para mim, então estou adicionando a coluna e-mail, ela vai ser do tipo VARCHAR, você só vai aceitar uma string com até 100 caracteres, se eu quiser aumentar aqui para 150, tanto faz, eu também posso modificar uma coluna, se eu quiser. Beleza.

**[01:44]** Se eu quiser ver aqui, pelo próprio que ele me mostra. Então, tá aqui, eu vejo que adicionou o nosso e-mail. Obviamente, eu podia dar um DESCRIBE nela também, aí fica a teu critério. Beleza. Então, a gente imagina que eu criei essa tabela errada. Criei, alterei, enfim. O que eu posso fazer então? Eu posso remover. Então, eu faço um DROP TABLE e, com muito cuidado, para rodar isso aqui, DROP TABLE clients, que isso aqui é irreversível. Ele vai deletar toda essa tabela e tudo que estiver dentro dela. Então, removeu. Pode ver que não existe mais nossa tabela de clients aqui. Então, muito cuidado ao utilizar ela. Esse comandinho aqui, porque o DROP é realmente devastador. Ele não tem cura, não tem volta. Uma vez que você deletou, você tem um backup do banco, você tem habilitado uma política ali no teu próprio gerenciador do banco para, por exemplo, fazer uma recuperação pontual.

**[02:39]** Se não tiver isso, você simplesmente perde esse dado. Então, tem que tomar muito cuidado ao utilizar o DROP. Com muito cuidado. Você define ele aqui e utiliza se realmente for necessário.

---

← [DDL Criando Databases e Tabelas](../m03-ddl/f427-m03-a02-ddl-criando-databases-e-tabelas.md) · [Constraints](../m03-ddl/f427-m03-a04-constraints.md) →
