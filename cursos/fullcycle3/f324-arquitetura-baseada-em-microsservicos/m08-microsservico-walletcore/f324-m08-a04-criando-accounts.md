---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 4
titulo: "Criando Accounts"
duracao: "10:20"
status: transcrita
conteudo_id: 9643
video_id: "bdec4c39-a45d-4708-b3e6-7e904614a530"
temas: []
---

# Criando Accounts

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Alterando clientes](../m08-microsservico-walletcore/f324-m08-a03-alterando-clientes.md) · [Criando Transactions](../m08-microsservico-walletcore/f324-m08-a05-criando-transactions.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente conseguiu alterar a cliência, a gente já conseguiu fazer um bocado de coisa, o que a gente vai fazer? Nós vamos criar uma outra entidade aqui, chamado de account. Essa account vai ser como se fosse a conta corrente da nossa wallet, a conta onde o dinheiro é depositado de forma geral, legal? Então vamos criar a estrutura desse cara aqui. Eu vou criar um type account, que vai ter uma string, essa conta vai ter um client aqui pra gente. Wesley, o que é esse asterisco aqui? É porque se a gente tiver uma account e mudar o client a partir da account, o nosso client vai ser mudado de verdade, isso aqui não vai ser uma cópia, ok?

**[00:52]** Somente isso, não fica pensando muito nesse ponto por enquanto não, tá? O balance, ou seja, o saldo, e a gente vai ter um created at, que vai ser time.time, e o updated at aqui também. Outra coisa que a gente vai fazer é criar uma função pra gente criar uma nova conta aqui pra gente, legal? E olha só que muito louco, o Copilot me ajudou, vamos ver se ele fez tudo certo, tá? Então vamos lá, new account, onde ele vai receber um novo client, e o balance, não, ele não vai receber o saldo da conta de cara, então olha só o Copilot fazendo sacanagem já aqui, tem que tomar cuidado com essa parada, galera. E ele pode retornar uma nova account aqui pra gente.

**[01:38]** E ele não tem como retornar um erro, porque se a gente passar um client mesmo, ele sempre vai dar certo aqui de forma geral, legal? Então a gente cria uma nova account, não precisa ter esse tipo de validação aqui de forma geral, tá? A única coisa que eu vou ter que tomar cuidado, aqui, no final das contas, vai ser o seguinte, vamos retornar uma account aqui, opa, vou retornar a account que eu queria. O que eu tenho que tomar cuidado é que o cara pode passar um client vazio aqui, e daí vai dar ruim pra gente. Então a única coisa que eu vou querer verificar, de forma geral, é se o client é vazio. Então eu vou fazer assim ó, if client for igual a new, eu vou retornar a nossa account em branco.

**[02:31]** Ou eu posso simplesmente retornar um erro, posso colocar errors.new client is required. Na realidade, daí eu terei que retornar um erro. Galera, eu vou retornar uma account em branco aqui mesmo, tá? Porque eu não quero retornar um erro, tal. Vamos tentar, tô tentando simplificar aqui pra gente ter um passo mais rápido em todo esse processo. Beleza? Bom, em relação a isso, o que a gente tem que pensar que a nossa account vai ter? Ela vai ter como creditar, um credit. Então eu vou chamar esse cara aqui, credit, onde ele vai passar um amount, legal?

**[03:25]** E aqui eu vou falar assim ó, a.balance é igual ao valor do amount, legal? E eu vou ter um debit, que vai ser exatamente a mesma coisa. Uma coisa que a gente tem que fazer é que o updated at é igual a time now, e aqui também o updated at é time now, legal? Apenas isso galera, eu não vou ficar fazendo as milhares, super, hiper validações, né? Tipo, o crédito, o cara passou um valor zero, né? Então ele vai somar zero e vai alterar. Não, não poderia passar zero, não poderia passar valor negativo, então a gente depois faz algumas validações em relação a isso, mas somente pra gente ter um pouco mais de tranquilidade e entender o que a gente tá fazendo aqui, tá? Bom, a gente tendo isso aqui, o que eu vou fazer é eu vou criar um teste bem simples aqui só pra gente conseguir andar.

**[04:16]** Então eu vou criar aqui ó, account underline test.go, legal? Package aqui, entity, e aqui eu vou criar aqui ó, functest create account, tá? Aqui pra mim. Como que vai ser esse cara aqui? Basicamente eu vou criar um client, vou ignorar o erro, porque a gente tá testando os erros de client lá nos testes de client, legal? Vou criar uma conta passando um novo client aqui pra mim. E agora eu vou verificar aqui ó, vou dar um assert, not new a minha conta, e eu vou dar um assert equal, que o client.id, que eu passei, vai ser o mesmo id da conta que eu acabei passando aqui pra gente.

**[05:12]** Então eu vou dar um enter aqui, passou o nosso teste. Outra coisa que eu vou fazer aqui também, é o que que eu faço caso functest create account with new client, tá? E aqui vamos lá. Então eu vou colocar create account, e a account ela tem que retornar vazia aqui pra mim. Não tem como ter nada aqui. Eu poderia retornar uma exception no final das contas, né? Eu poderia até chegar aqui e fazer um pouco diferente, né? Então, para de ser sem vergonha, né?

**[06:00]** Então eu vou verificar o seguinte, o cara vai criar, se o client for igual a new, eu vou retornar, eu posso retornar um erro aqui pra gente, mas aí a gente tem que fazer uma segunda validação pra retornar o objeto do erro, tá? Por isso que eu não tava querendo fazer esse tipo de coisa, legal? Outra coisa que a gente tem que fazer é um teste depósito, né? Functest credit account, legal? Então adicionei um novo cliente, adicionei o cliente na conta, creditei, né? E o valor tem que bater o valor do balance. Show de bola. Vou fazer a mesma coisa com o debit, né? Então ó, creditei 100, debitei 50, o resultado tem que bater 50 aqui pra gente.

**[06:47]** Show de bola? E agora, por último, e não menos importante, galera, o que que eu vou fazer? Eu vou falar que o meu cliente, tá, ele vai ter, ele pode ter várias accounts, legal? Então o que que eu vou fazer aqui no meu cliente, no final das contas, aqui em cima eu vou colocar assim ó, accounts, e eu vou passar accounts aqui pra mim, legal? Então eu posso ter diversas contas criadas aqui pra mim, dentro do meu próprio cliente que eu posso acessar, legal? E para me ajudar nesse processo, o que que eu ainda vou fazer? Eu vou adicionar uma conta, criar uma função pra eu adicionar uma nova conta, tá?

**[07:35]** Então eu vou fazer assim ó, func cClient aqui, add account, e aqui eu vou passar uma account aqui pra gente, ó, e eu vou falar que tô dando um append, então eu tô adicionando mais contas nesse cara aqui. Agora tem uma coisa, eu quero ter uma certeza de um ponto, tá, se o account que eu tô passando já pertence a outro cliente, eu não quero deixar esse cara funcionar, então eu vou fazer o seguinte ó, if account, vamos lá, if account.client.id for diferente de c.id, eu vou retornar um erro realmente, eu vou colocar errors.new, eu vou falar account doesn't belong to the client, e eu vou retornar um erro nessa minha função aqui pra mim, legal?

**[08:37]** Caso contrário, meu erro é em branco aqui. Show de bola? E agora vamos aqui no nosso client test, tá, para adicionar a conta pra um cliente, né? Então vamos lá, func test add account to client, legal? E aqui eu vou ter o meu cliente que eu tô criando, legal? Vou criar uma nova conta, passando esse cliente aqui também, agora outra coisa que eu vou fazer, tá, deixa eu ver se é melhor eu fazer dessa forma, é, eu posso criar uma conta passando pra esse cliente, ou se eu quisesse eu poderia até criar uma conta vazia e passar pra esse cara, né, de uma forma ou de outra isso aqui funcionaria, né, mas eu quero garantir que quando eu passo esse cara, esse cara vai tá lá naquele meu array da minha conta, então eu vou fazer assim, ó, error, dois pontos, client add account, onde eu vou passar a conta pro cara, meu erro não pode tá em branco, e eu tenho que ter uma conta no meu array de accounts aqui, vou dar um enter, passou aqui pra mim, galera, então já criamos as relações de cliente e conta, tá, então perceba, galera, eu tô criando esse microserviço assim num passo um pouco mais rápido pra que a gente consiga andar com esse projeto porque a gente tem vários microserviços, mas de uma forma geral eu tô dando umas testadinhas só pra gente não ficar com bug aí no meio da história, legal?

**[10:17]** Então vamos nessa, até o nosso próximo vídeo.

---

← [Alterando clientes](../m08-microsservico-walletcore/f324-m08-a03-alterando-clientes.md) · [Criando Transactions](../m08-microsservico-walletcore/f324-m08-a05-criando-transactions.md) →
