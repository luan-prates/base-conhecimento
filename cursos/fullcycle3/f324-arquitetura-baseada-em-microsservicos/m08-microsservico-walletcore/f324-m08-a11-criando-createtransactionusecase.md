---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 11
titulo: "Criando CreateTransactionUseCase"
duracao: "06:21"
status: transcrita
conteudo_id: 9650
video_id: "ce2612dc-7e13-4820-80dd-41cb20cd98e8"
temas: []
---

# Criando CreateTransactionUseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando testes do CreateAccountUseCase pt2](../m08-microsservico-walletcore/f324-m08-a10-criando-testes-do-createaccountusecase-pt2.md) · [Testando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a12-testando-createtransactionusecase.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora chegou a hora de a gente criar o nosso caso de uso para criar as nossas transações. E para isso nós vamos criar aqui, não tem como escapar, uma interface transaction.go para nós, para que nós possamos a transaction gateway para que a gente consiga injetar isso no nosso caso de uso. Então esse nosso gateway aqui vai ser uma interface, e esse cara aqui, no final das contas, o que a gente vai ter? A gente vai ter um método que é um create, e esse create aqui, na nossa transação, a gente vai receber a transação em si, né? Vou colocar aqui transaction entity.transaction ou o erro aqui pra gente. Beleza? E agora feito isso, eu vou criar aqui pra gente um create transaction, e vou criar o nosso arquivo create transaction.go as well.

**[01:16]** Legal? E agora que a gente tem isso aqui, nós vamos começar novamente pelos nossos DTOs. Então eu vou colocar aqui, type create transaction input DTO, é uma struct que vai ter o account o account, opa tá difícil em, account id from, e o account id to, e o amount, o valor que a gente vai, que a gente quer fazer a transação. E como resultado, eu quero retornar apenas o meu transaction id, o id da transação que ele vai retornar ali pra gente, tá? Ou não precisava nem nada, na realidade também, caso não quisesse. Não, vamos retornar o id aqui pra gente. Legal? E agora, o que eu vou precisar no final das contas? Eu vou criar agora aqui o meu create transaction use case Estou viajando, é type create transaction use case, tá? Que é uma struct. E esse cara aqui, ele vai receber um transaction gateway e uma account gateway, porque a gente vai precisar consultar a conta no banco de dados, né?

**[02:58]** E aqui, eu vou colocar gateway ponto, e aqui eu também vou colocar gateway ponto aqui pra gente. Legal? E agora, finalmente, primeira coisa, eu vou criar o arquivo de, não quero fazer o execute, eu quero criar um new create transaction use case, legal? Onde ele recebe a transaction gateway e o account gateway e retorna um use case aqui pra gente. Beleza? E agora, eu vou fazer o nosso execute. O nosso execute, de forma geral, ele é o maior até agora, mas ele não é difícil, né? É meio que a regra é meio óbvia, né? A gente tem um execute recebendo um input, né?

**[03:58]** E um output aqui do nosso execute. O que a gente quer fazer primeiro? Eu quero transferir da conta x pra conta y. Então, eu tenho que, eu tenho o id de cada uma dessas contas, né? Então, o que eu vou fazer no final das contas? Eu vou chegar aqui e vou fazer assim, ó. Account from, tá? Account from, vírgula error, é igual a, eu vou mudar aqui pra UC, eu gosto de UC, use case. UC ponto account gateway ponto find by id. Então, agora aqui, eu busquei a minha conta. Se ele não encontrar a minha conta, já retorna um erro lá e acabou. Agora, eu vou ter a mesma coisa aqui pro account to, né? Account to, né? Error. E ele vai dar um find by id e vai buscar a conta de destino, legal? Account to. E agora, a gente vai criar a nossa transação. Como que a gente vai criar a nossa transação?

**[05:05]** Eu vou colocar transaction, account from, na realidade não, né? Transaction, e aqui eu vou dar um entity ponto new transaction, onde eu vou passar account from, account to e o amount, né? O valor que a gente tem que passar. E agora, o que eu vou fazer? Caso não dê erro, eu vou pegar essa transação e vou gravar no banco de dados pra realizar essa transação, tá? Então, pra eu fazer isso, o que que eu vou fazer? Eu vou colocar assim, ó, transaction gateway create transaction, legal? Ou seja, estou salvando no banco. E agora, caso dê algum erro, retorna. Se não, eu vou retornar o nosso output de TO com o id da transação aqui pra gente, legal? Então, com isso, nós temos a transação. A gente busca uma conta, busca outra conta, cria a transação, né? E salva no banco de dados essa transação que acabou de acontecer. Maravilha? Então, próximo vídeo, vamos criar os testezinhos dessa parada aí, só pra garantir que a gente não fez uma besteira, beleza? Até mais!

---

← [Criando testes do CreateAccountUseCase pt2](../m08-microsservico-walletcore/f324-m08-a10-criando-testes-do-createaccountusecase-pt2.md) · [Testando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a12-testando-createtransactionusecase.md) →
