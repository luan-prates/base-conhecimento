---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 12
titulo: "Testando CreateTransactionUseCase"
duracao: "08:17"
status: transcrita
conteudo_id: 9651
video_id: "418b99f2-0653-4b77-98f8-78103d910d39"
temas: []
---

# Testando CreateTransactionUseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a11-criando-createtransactionusecase.md) · [Criando ClientDB](../m08-microsservico-walletcore/f324-m08-a13-criando-clientdb.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente criou o nosso use case e agora vamos criar só um testezinho aqui, só para garantir que não tem nada muito errado transaction, createTransaction, underlineTest.go e tamo aqui junto galera, então vamos lá. Como é que vai ser esse nosso createTransactionTest? A gente também vai precisar do mock, a gente vai precisar do mock do que? Da nossa account e o mock de transaction. Então vamos criar o mock de transaction primeiro, type transaction, type transaction, gateway, mock que vai ser mock.mock aqui pra gente Beleza? Esse nosso gateway aqui, que a gente precisa implementar, é esse método create, onde ele recebe um argumento de transaction e retorna um erro.

**[01:07]** Então vamos lá, a gente recebe um transaction e retorna um erro aqui e aqui é um entity.transaction. Legal? Então esse aqui é o nosso mock, a gente consegue receber uma transação e a gente retorna um erro como argumento e esse erro a gente manipula se a gente vai retornar ele ou não. E a gente vai precisar implementar o mock da nossa account. Como eu já tenho o mock da account que a gente criou aqui, eu vou duplicar, mas você fica na liberdade de não duplicar e reaproveitar de uma forma mais decente essa parada. Legal? E agora que a gente tem isso, o que eu quero fazer? Eu vou fazer o seguinte, eu acho que esse vai ser o nosso maior teste até agora, eu vou criar um func, teste, create, transaction, use case, execute, legal?

**[02:19]** E agora a gente vai ter que fazer todo aquele processo, a gente precisa criar um client para poder criar uma account. Começa por aí né? Então vamos lá, eu vou criar um client1, erro, que vai ser, opa, client1, new client, j.com, beleza? Aí eu preciso criar um account1 que vai receber o meu client, legal? E esse account1.credit, eu vou depositar mil reais aqui, beleza? Show de bola, estamos felizes e contentes. A gente vai fazer agora a mesma coisa com account2, então vou pegar aqui tudo que é 1 e mudar para 2, legal? E o e-mail é j2 aqui também, então beleza, tenho client1, account2, account2, beleza? E vou acreditar aqui mil reais.

**[03:39]** Agora o que eu vou fazer, eu tenho que criar um mock da minha account, né? Então vamos lá, mock account, dois pontos igual a account mock, e agora tem que prestar bem atenção, porque a gente vai ter dois comportamentos, porque a gente faz duas vezes o find, e o find ele recebe 1 da conta 1 e o find a conta 2, então o que que a gente vai fazer? A gente vai fazer um mock account, find by id, recebendo o id da conta 1, retornando a conta 1, e a gente vai fazer o outro comportamento da conta 2, retornando a conta 2 aqui pra gente. E agora sim, eu vou criar também o mock da transaction, onde quando eu der um create passando qualquer coisa, ela vai retornar nula aqui, ou seja, não deu erro. Então quando ela rodar aqui, transaction create, não vai retornar erro pra mim, é isso que eu quero.

**[04:42]** Legal? E agora eu vou trabalhar com o meu input, né? Então aqui, input dto, dois pontos igual a create transaction input dto, onde account defraud vai ser o id da conta 1, e account defraud vai ser a conta 2, e o amount vai ser 100 reais aqui pra gente. Beleza? E agora a gente vai criar o que no final das contas? Nós vamos criar o nosso use case, né? A gente precisa criar o nosso use case. Então vamos lá, use case é new transaction create aqui pra mim, e agora a gente vai precisar fazer o que? Dar um execute aqui pra mim. O execute, no final das contas, ele retorna uma output e um erro aqui pra mim. De forma geral, eu nem preciso muito desse output, até preciso, vamos lá. Então vamos lá, output, vou colocar output, vírgula, erro, dois pontos igual execute input dto. Nesse ponto eu não vou ter erro, tá? Meu erro tem que ser em branco, e o meu output não pode ser em branco, ok? Aqui pra mim. E o que mais que eu preciso saber? Ah, outra coisa que eu preciso saber. Eu preciso saber que o meu mock account, ponto a 7 expectations funcionou, eu preciso saber que o meu mock transactions, a 7 expectations

**[06:26]** funcionou, mas eu preciso também colocar que o meu mock account, que o number of calls dele, do find by id, foi duas vezes agora, né? E eu preciso colocar que o mock transaction, o create, foi uma vez apenas aqui pra gente. Com isso aqui, galera, eu acho que tá de boas. Perceba, tá? Perceba que eu não tô preocupado com o valor se debitou, se creditou. Por que que eu não tô preocupado com isso? Porque eu já testei isso aqui no coração do meu software, eu não quero testar isso, eu quero testar o comportamento desse meu programa, eu não quero testar o resultadinho que deu agora aqui, porque isso que a gente está fazendo a teste de unidade, a gente não está fazendo o teste de integração. E como a gente está fazendo o teste de unidade, eu não preciso me preocupar com os resultados se debitou, se creditou, porque isso eu sei que está funcionando porque eu testei aqui em cima, legal? Então agora que a gente fez isso, vamos rodar pra ver se funciona. Rodou! E agora, galera, nós criamos os nossos três casos de uso que a gente queria. A gente vai voltar aqui ainda, tá?

**[07:43]** Um pouco mais no futuro. Por quê? Porque além de criar a transação, a gente vai ter que provavelmente fazer uma publicação numa fila, né? Ou chamar uma API para alimentar os outros micro serviços de que uma transação foi criada ou de que um balance foi alterado, entendeu? Então acho que isso aí é a grande sacada que a gente tem que se ligar, fechou? Mas por hora, né? Um pouquinho de cada vez a gente está chegando lá. Um grande abraço, até o nosso próximo vídeo.

---

← [Criando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a11-criando-createtransactionusecase.md) · [Criando ClientDB](../m08-microsservico-walletcore/f324-m08-a13-criando-clientdb.md) →
