---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 11
titulo: "Criando transação"
duracao: "06:37"
status: transcrita
conteudo_id: 10551
video_id: "7042e84f-0ca0-4772-93c6-0ac6b8d108a4"
temas: []
---

# Criando transação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Criando registros iniciais](../m04-ajustando-arquitetura/f325-m04-a10-criando-registros-iniciais.md) · [Entendendo problema](../m05-unity-of-work/f325-m05-a01-entendendo-problema.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora o lance é o seguinte, no nosso último vídeo a gente estava enfrentando um erro aqui, a gente passa o client ID e daí ele estava dando um erro 500. O grande ponto aqui, que eu já vou adiantar para você, é o seguinte, se você for para o nosso createaccount.go, você vai perceber que o nosso input de TO é client ID, e aqui dentro está como client underline ID. Então eu preciso fazer com que o Go reconheça esse client ID para conseguir datar o meu handler aqui. Então o que eu vou fazer aqui?

**[00:46]** Eu vou simplesmente colocar um backtick aqui, dessa forma, e agora toda vez que ele receber via JSON dessa forma, ele sabe que é para preencher esse dado aqui. Então agora eu simplesmente vou cancelar esse cara, vou rodar o meu programa e em tese esse cara tem que funcionar, a gente precisa criar duas contas, um para o John e outro para a Jane. Então essa aqui é do John, vou dar um send, e criou aqui a conta do John, show de bola, e agora eu preciso pegar a conta da Jane, que a Jane é essa conta aqui. Vamos lá, vou criar uma conta da Jane aqui para a gente, e prontinho, criamos.

**[01:37]** Então eu vou dar um select, asterisco from accounts, e a gente tem aqui criado essas duas contas aqui, uma é do John e a outra é da Jane, agora a gente tem os nossos clientes. Por último, e não menos importante, muito longe de ser menos importante, a gente tem as nossas transações. As nossas transações são importantes por quê? Porque eu vou mandar os dados de uma conta para uma outra conta, legal? Para nos ajudar nesse nosso caso aqui, o que eu já vou fazer? Então eu vou dar um update accounts, set balance é igual a 100, where id é igual a a nossa conta do John provavelmente, beleza?

**[02:36]** Então eu vou dar um select, asterisco from accounts, e a gente tem uma conta aqui com balance de 100, então a gente já consegue começar a fazer as nossas transações. Então o que eu vou fazer agora aqui, galera? Eu vou duplicar essa parada aqui, e a gente vai começar a realizar as nossas transações, legal? Como é que vai funcionar as nossas transações aqui, galera? Simples, né? Eu vou colocar aqui, transactions, legal? E aqui eu vou colocar o seguinte, account id from, e a gente vai acertar um valor, e o account id to, um outro valor, e o amount de outro valor aqui para a gente, legal?

**[03:30]** Basicamente é isso que vai acontecer. Por outro lado, eu novamente já não estou gostando muito de ficar escrevendo isso dessa forma, tá? Então eu vou colocar assim, account id from, o nosso to vai ser minúsculo, o nosso id minúsculo, e o account id to, legal? Então o que eu vou fazer? Eu quero mandar dessa conta, para essa conta aqui, o valor de cinquentinha, legal?

**[04:28]** Porém, eu vou ter que fazer aquele ajuste que a gente acabou de fazer, né? Então eu vou fazer o seguinte, eu vou no meu transactions, create transaction, e se você for olhar o nosso input, eu vou colocar daquele jeito que a gente estava colocando, que agora fica mais fácil ele retornar. E depois que ele criou, ele vai passar o id da nossa transação com o id minúsculo, legal? Com isso aqui, galera, o que vai acontecer, a gente pode fazer o nosso teste e ver se vai funcionar. Legal? Deixa eu subir de novo o nosso programa, vamos aqui passar o nosso client, e Deus que ajude, vamos nessa. Duzentos, ok, e ele passou o id da nossa transação.

**[05:18]** Então agora, o que a gente tem que fazer? Vamos ver o nosso banco de dados, select, asterisco from account, opa, ele não mudou aqui o nosso balance, temos um problema, e um select, asterisco from transactions, ele criou aqui uma transaction, aqui pra gente de 50. Beleza, então aqui nós chegamos num momento importante, por quê? Porque a gente conseguiu criar a nossa transaction, falta a gente ajustar alguma coisa ali pra ele fazer o débito e salvar no banco de dados, provavelmente a gente comeu bola nisso aí depois a gente ajusta os nossos testes, mas a gente conseguiu fazer de forma geral, botar o nosso programa pra rodar.

**[06:09]** Por outro lado, por outro lado, tem a parada do evento, lembra? A gente tem que lançar os nossos eventos e a gente não criou ainda, a gente não registrou nenhum handler. Então qual que vai ser os nossos dois passos daqui pra frente? Primeiro passo, ajustar esse balance que não foi ajustado. Segundo passo, publicar esse evento num Apache Kafka da vida, beleza? Então vamos nessa, meu povo!

---

← [Criando registros iniciais](../m04-ajustando-arquitetura/f325-m04-a10-criando-registros-iniciais.md) · [Entendendo problema](../m05-unity-of-work/f325-m05-a01-entendendo-problema.md) →
