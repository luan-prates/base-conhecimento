---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 19
titulo: "Implementando e testando Transactions"
duracao: "08:51"
status: transcrita
conteudo_id: 9805
video_id: "bf5c35d0-422a-4d22-be7e-5e385b5b90d2"
temas: []
---

# Implementando e testando Transactions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Testando AccountDB](../m08-microsservico-walletcore/f324-m08-a18-testando-accountdb.md) · [Arquitetura baseada em eventos](../m08-microsservico-walletcore/f324-m08-a20-arquitetura-baseada-em-eventos.md) →

## Transcrição

**[00:00]** Bom, meu povo, chegou a hora de a gente criar o nosso Create Transaction, a transação a gente pode criá-la, como que a gente vai fazer? Mesma pegada que nós estamos fazendo aqui, Transaction underline DB.go, Package Database E aqui eu vou criar o meu type, Transaction DB, nessa mesma pegada, e ele vai criar o nosso mini construtor aqui pra gente. O que que nós precisamos fazer agora, pessoal? A gente precisa criar uma nova transação, então a gente vai receber o nosso agregado de transação aqui pra gente. Então eu vou colocar assim, Func T de Transaction e Transaction DB, e aqui vai ser Create, onde a gente vai receber Transaction asterisco ponto Entity, opa, asterisco Entity ponto Transaction.

**[01:12]** E a gente pode ter um erro como retorno. Legal? Com isso agora, nós já temos que fazer o seguinte, a gente vai fazer um insert aqui pra gente. Então eu vou colocar stmt, vírgula error, vamos ver se ele acertou aqui pra gente alguma coisa, galera, stmt, prepare, insert into transactions, onde eu tenho id, account id, aqui ele já começou a errar, account id, underline from, account id, underline to, amount, e created at, então a gente tem 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, então está certinho agora aqui.

**[02:06]** Maravilha? Agora que nós temos tudo isso, eu vou dar um exec, então eu vou passar um transaction ponto id, um transaction ponto account from id, account from ponto id, o transaction aqui é um account to ponto id, maravilha, transaction ponto amount e transaction ponto created at, maravilha. Depois que nós fizermos isso, acabou. Show de bola? Pessoal, como esse vídeo ficou até que meio curto, a gente criou rapidamente esse nosso cara, eu já vou começar a aproveitar nesse vídeo mesmo e criar o teste, transaction dbtest.go, package database, e agora nesse teste o que a gente vai ter que fazer?

**[03:14]** Nós vamos ter que fazer aquela mesma pegada, eu vou colocar aqui um type, transaction dbtest.go, switch, onde eu vou ter o switch ponto switch, vou ter o db, vou ter o client, vou colocar assim, client que eu vou chamar de entity ponto client, porque eu quero fazer algumas outras experiências, vou colocar client2, entity ponto client, aí eu vou ter que ter um account from e um account to, já deu para você perceber, eu quero criar dois clients, cada um com um account para a gente poder fazer, criar a transação, e daí por último a transaction db, que vai ser a nossa transaction db aqui para a gente, acho que já deu para vocês pegarem a manhã o que eu estou querendo fazer.

**[04:16]** E agora o que nós vamos fazer? Nós vamos criar o setup switch aqui para a gente, então vamos lá, ele vai criar a conexão, colocou o db, mas eu preciso criar agora três tabelas de bancos de dados, porque eu tenho os meus clientes, então eu tenho já aqui as nossas tabelas bonitinhas, então eu tenho clients, accounts e transactions aqui para a gente, e por último esse cara aqui, nós vamos ter que fazer algumas brincadeiras somente para você entender, quais vão ser as brincadeiras que nós vamos fazer? Eu vou criar aqui um client, error, dois pontos igual a entity, new client joe, criei um client, esse client não pode ter dado o erro, e eu vou falar que esse client é o client que eu atribuí aqui, beleza?

**[05:23]** Vou fazer a mesma coisa com outro cara aqui, jj arroba j ponto com, não pode dar erro e eu atribuí para o nosso client número dois, agora eu vou ter que colocar aqui, creating accounts, então o que vai acontecer? Eu vou falar que o meu account from é uma conta desse meu cliente, e esse meu account from vai ter um balance, account from ponto balance vai ser igual a mil, e eu vou fazer agora a associação, então quer dizer que esse account from que eu criei é referente esse account from, eu já poderia ter feito direto pessoal, mas vamos que vamos, e agora a gente tem um account to, que tem o balance de mil também, e eu acabei de relacionar esse camarada, beleza?

**[06:24]** Então com isso aqui, somente para você saber, com isso aqui nós já temos o que? Nós já temos todo o serap que a gente precisa para realizar uma transação, ou seja, criar uma nova transação usando o nosso banco de dados, e agora simplesmente o que eu vou precisar fazer vai ser o meu teardown, que nesse caso vai deletar as minhas tabelas, e eu vou precisar criar o meu teste para ele rodar aqui para mim, legal? E agora finalmente eu vou dar um test create a nossa transação, legal? Então vamos lá, eu vou criar um teste simples e vou te convidar a criar todos os outros depois, mas basicamente o nosso teste create, ele tem que ser bem simples aqui para a gente pessoal, o que que a gente vai ter que fazer?

**[07:21]** Eu vou ter que criar uma transaction, um error, e eu vou falar que essa transaction, o que que ela se comporta? Ela tem um F, a account from, o account to, e eu vou criar uma transação de 100 reais. Depois disso eu vou colocar new aqui, não pode ter dado erro, e agora o que eu vou fazer? Eu também vou pegar uma transaction DB e vou criá-la sem nenhum erro aqui para mim. Então eu criei uma transação e depois simplesmente persisti essa transação no meu banco de dados, se tiver algum erro ela vai bater aqui, vou rodar, passou. E agora galera, nós já temos finalmente todos os nossos testes de uma forma bem básica, eu tenho que admitir, mas pelo menos a gente não vai ficar caindo muito em pegadinha de erro bobo, porque minimamente o nosso teste está passando.

**[08:22]** Então com isso nós já temos uma forma de, por exemplo, grudar os nossos use cases com os nossos testes, com os nossos testes não, com o nosso banco de dados, porque até agora a gente está chamando os nossos use cases através de mocs para realizar os testes para garantir que estava tudo ok. Maravilha? Então é isso aí galera, um grande abraço e até o nosso próximo vídeo.

---

← [Testando AccountDB](../m08-microsservico-walletcore/f324-m08-a18-testando-accountdb.md) · [Arquitetura baseada em eventos](../m08-microsservico-walletcore/f324-m08-a20-arquitetura-baseada-em-eventos.md) →
