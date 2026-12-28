---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 5
titulo: "Criando Transactions"
duracao: "07:52"
status: transcrita
conteudo_id: 9644
video_id: "6eec7362-0134-48d4-9989-4852180119f9"
temas: []
---

# Criando Transactions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando Accounts](../m08-microsservico-walletcore/f324-m08-a04-criando-accounts.md) · [Criando UseCase CreateClient](../m08-microsservico-walletcore/f324-m08-a06-criando-usecase-createclient.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente já criou o nosso cliente, a gente já criou a nossa conta, o que a gente vai fazer? Nós vamos criar a nossa transação, então vamos lá, vou chamar aqui, transaction né, a transaction é quando a gente faz a transferência de uma conta para outra, ou alguma coisa desse tipo tá, então vou chamar isso de transaction, então vou colocar package entity e vou criar o nosso tipo aqui de transaction tá, que é uma struct que vai ter o id da transaction e aqui eu vou colocar account from, eu vou colocar account to, para onde vai, o valor e quando que foi criada a minha transação, a transação ela não pode ser alterada, então não vai ter updated yet, legal?

**[00:48]** E agora, o que nós vamos fazer galera, a parada vai ser o seguinte, eu quero criar uma nova transação, então vou dar um func new transaction tá, onde eu vou passar esse valor, account from, account to e o amount que eu vou passar, que é o valor, e eu vou retornar uma transaction ou posso retornar um erro também aqui para mim, porque eu quero fazer algumas validações né, bom, primeira validação que eu quero fazer aqui de cara é o seguinte, toda hora que eu criar a transação, eu já vou fazer o débito e o crédito já numa tacada só aqui, para não ter erro aqui para mim tá, então o que eu vou fazer, eu vou criar um validate aqui para mim tá, então vamos lá, func validate e a minha validação vai ser o seguinte, if t.amount for menor ou igual a zero, o valor tem que ser maior que zero, e se o account da onde que tá indo né, if t.account from, opa, account from.balance valor menor que o valor que ele for mandar, ele quer dizer que ele não tem saldo na conta para mandar essa transação né, eu não posso transferir um valor que eu não tenho na minha conta, então eu tô verificando o balance né, o saldo que eu tenho antes de fazer a minha transação, legal, então esse é o meu validate, então o que eu vou fazer aqui,

**[02:30]** eu vou colocar assim, error transaction.validate e a gente vai ver, se tiver encontrar um erro ele vai retornar a transação em branco né, e o erro aqui para a gente, legal, agora o que que eu quero fazer, eu quero fazer o débito e o crédito desse processo, então como que eu vou fazer aqui, eu vou fazer o seguinte, eu vou criar uma função chamada de commit, poderia ser transfer né, o nome que a gente quiser, eu vou chamar de commit só para ficar um pouco mais claro aqui, vou chamar aqui, commit tá, o que que o commit vai fazer, ele vai pegar o t.account from.debito e vai debitar e ele vai acreditar na account to aqui que a gente tem que fazer, não precisa nem de erro aqui para a gente, porque a gente acabou de validar, legal, então agora aqui eu vou dar um transaction.commit e agora eu vou retornar a transação e sem erro aqui para a gente, então numa tacada só galera, olha só o que a gente fez né, a gente criou a transação, a gente comitou aqui para debitar e acreditar e a gente validou antes de a gente fazer esse processo aqui também, vamos criar um testezinho né, porque aí também já é tentar muito a sorte né, transaction test.go e nesse nosso transaction test, vamos ver, a gente vai ter que esses testes vão

**[04:10]** ser um pouquinho mais chatos, porque tem mais escrita na realidade né, eu vou criar um teste create transaction tá, e esse create transaction não tem jeito, eu vou ter que criar o cliente 1 tá, vou ter que criar um cliente 2, beleza, agora eu vou ter que criar uma conta 1 tá, meu account com cliente 1, eu vou ter que criar uma conta 2 passando meu cliente 2, agora o que eu vou fazer, na conta 1 eu vou acreditar mil reais e na conta 2 eu vou acreditar também mil reais, agora eu vou criar uma transação mandando 100 reais da conta 1 para a conta 2, então vamos lá, agora eu vou fazer transaction new transaction, transaction e erro né, new transaction, aí eu vou verificar que não tem erro, a minha transação não está em branco e agora eu vou verificar que o saldo da conta 1 tá, eu vou verificar, eu tô esperando na realidade, vamos lá, eu tô esperando que o saldo da conta 2 vai ser 1.100 tá, account 2 ponto balance vai ser 1.100 e eu tô esperando que o saldo da conta 1 seja 900, legal, é basicamente isso que eu quero,

**[05:52]** então vamos lá, vou rodar, passou, quer dizer que tá certinho o que a gente fez, e agora eu quero fazer um teste quando o cara que vai transferir não tem saldo suficiente, eu vou colocar aqui ó, Func test create transaction, transaction with insuficiente balance, legal, vamos ver se ele me ajuda agora aqui, ele copiou, o que ele tá tentando fazer agora aqui né, com o Copilot me ajudou, eu acreditei mil nas duas contas e tô transferindo dois mil da conta 1 para a conta 2 e eu não tenho, eu só tenho mil, então o erro não pode estar em branco, a minha transação tem que tá vazia e o saldo das minhas duas contas tem que tá igual e eu quero pegar mensagem de erro ainda aqui tá, assert.error, eu vou passar o erro como insuficiente balance, é esse o erro que a gente tá dando, insuficiente balance, insuficiente balance, legal, vou rodar, beleza, aqui pra gente, show de bola, eu poderia fazer alguns outros testes tipo, tô mandando um valor negativo, todas aquelas coisas tá, eu vou até deixar aqui de sugestão pra você fazer esses outros testes, mas de

**[07:36]** forma geral galera, a gente conseguiu já matar as nossas entidades, então a gente criou transaction, account e client, próximo vídeo a gente vai andar e a gente vai começar a criar casos de uso para nos ajudar, braço e vamos nessa!

---

← [Criando Accounts](../m08-microsservico-walletcore/f324-m08-a04-criando-accounts.md) · [Criando UseCase CreateClient](../m08-microsservico-walletcore/f324-m08-a06-criando-usecase-createclient.md) →
