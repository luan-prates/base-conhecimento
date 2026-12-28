---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 4
titulo: "Criando interface de transactions de banco de dados"
duracao: "04:08"
status: transcrita
conteudo_id: 7940
video_id: "df2b441b-bd65-4cca-a837-6d2c786c782e"
temas: []
---

# Criando interface de transactions de banco de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [TDD usecase de listagem de genre](../m11-usecase-de-generos/f338-m11-a03-tdd-usecase-de-listagem-de-genre.md) · [TDD usecase de cadastro de genre](../m11-usecase-de-generos/f338-m11-a05-tdd-usecase-de-cadastro-de-genre.md) →

## Transcrição

**[00:00]** Agora nós entramos em um ponto bem sensível no nosso projeto, que é o seguinte, esse ponto agora ele é bem marcante porque a gente tem que trabalhar com Transactions, e como a gente está trabalhando com Larvel que utiliza o Eloquent ORM, que por sua vez também utiliza o Active Record, então para a gente trabalhar com isso, lá no background ele utiliza o PDO, e o PDO trabalha com Transactions, se a gente estivesse trabalhando por exemplo com um banco de dados que trabalha com o Context Map, seria diferente, se ali você quisesse mas enfim, então o que a gente tem que fazer resumidamente, eu tenho que de alguma forma no meu Use Case, garantir que se por exemplo eu estou tentando inserir um Genre, e quando eu insiro um Genre, eu vou inserir também as categorias desse Genre, ou seja, a gente vai ter dois insertes no banco em um momento diferente, então eu vou inserir o Genre certinho, e no momento que eu for relacionar os IDs das categorias com o Genre de algum erro, o que eu tenho que fazer?

**[00:53]** Tenho que fazer um rollback, caso eu tenha um except, se deu certo eu faço um commit, e como que eu garanto isso sem ter acesso a nossa camada de infra? Novamente lembra, interface, então eu vou criar uma interface para garantir esse tipo de comportamento, então vamos fazer isso, vou abrir o nosso projeto, onde vai ficar essa interface? Ela faz parte do nosso Use Case agora, então vamos em Source, Core, Use Case, aqui dentro eu vou criar um novo diretório, chamado interface, ou seja, interfaces que são respectivas a nossa camada de application que fica aqui dentro, e eu vou chamar esse cara de por exemplo Transactions, DB Transactions, Database Transactions, o nome que você quiser, Transactions Interface, aí você pode deixar um DB Transactions para indicar que é uma utilização de banco de dados em específico, aí fica até o seu critério.

**[01:53]** Vamos implementar essa interface. E o que que a gente vai ter aqui? Se você olhava mais para o Largo, por exemplo, lá utilizando o Eloquent ORM, o que que nós temos de operações quando você trabalha com Transact? Você tem ali o Begin Commit, que é quando você começa, Begin Start, se não me engano, temos o Commit, para confirmar que pode realmente salvar os dados do banco, pode fazer o Commit certinho, e temos o Rowback, para fazer o Rowback.

**[02:45]** O Begin Commit a gente tem que fazer de alguma forma ser automático, então a gente vai injetar isso, fazer o Begin Commit diretamente no construtor de quem implementar essa interface, relaxa que depois a gente vai ver isso para ficar mais claro, mas quem implementar essa interface precisa ter o Commit para salvar, para confirmar que deu tudo certo, e precisa ter também o Rowback, para fazer o Rowback caso em algum momento tenha alguma exception ali. Então vamos fazer a assinatura dos métodos, Public Func Commit, não precisa salvar nada, e o outro é o Rowback, perfeito. Então quem implementar essa interface precisa ter esses dois métodos aqui, e basicamente o que a gente vai precisar, na nossa camada de User Case, eu vou injetar isso aqui, e com este cara, quem estiver na camada de infra, vai implementar isso, vai ter lá o Begin Transact, vai ter o Commit, vai ter o Rowback, a implementação desses métodos aqui, e com isso a gente vai conseguir transacionar o banco, ou seja, vou Commitar caso deu tudo certo, ou seja, se a gente fizer várias operações de banco, a partir de um User Case, e vou fazer o Rowback caso em algum momento tenha alguma exception, isso vai ser um ponto extremamente importante, e isso aqui vai fazer a total diferença para garantir a integridade dos nossos dados no banco.

**[04:05]** É isso aí, e bora para a próxima aula.

---

← [TDD usecase de listagem de genre](../m11-usecase-de-generos/f338-m11-a03-tdd-usecase-de-listagem-de-genre.md) · [TDD usecase de cadastro de genre](../m11-usecase-de-generos/f338-m11-a05-tdd-usecase-de-cadastro-de-genre.md) →
