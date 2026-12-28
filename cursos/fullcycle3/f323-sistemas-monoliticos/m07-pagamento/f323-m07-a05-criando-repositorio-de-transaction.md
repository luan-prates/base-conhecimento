---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Pagamento"
aula: 5
titulo: "Criando repositório de Transaction"
duracao: "10:57"
status: transcrita
conteudo_id: 8747
video_id: "7ef45112-a411-43de-aeb8-546b01129f93"
temas: []
---

# Criando repositório de Transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Pagamento](f323-m07-pagamento.md)

← [Finalizando testes do caso de uso](../m07-pagamento/f323-m07-a04-finalizando-testes-do-caso-de-uso.md) · [Implementando PaymentFacade](../m07-pagamento/f323-m07-a06-implementando-paymentfacade.md) →

## Transcrição

**[00:00]** Bom pessoal, temos o nosso caso de uso feito, tá tudo bonitinho aqui pra gente, funcionando, testado e tudo mais. Agora a gente vai ter que avançar para um outro ponto, caso de uso, gateway e tudo mais. Para onde que nós vamos agora? Nós vamos para o nosso repositório. Então vamos lá galera, a gente já está acostumado aí com repositório, então vamos lá, galera esse barulho que fez aqui é o meu suporte do microfone, se você escutou alguma coisa. Então vamos lá, repository, vou colocar o meu repository aqui e no meu repository eu vou ter três arquivinhos que a gente vai ter que trabalhar, o nosso model, o repositório e o nosso teste do repositório, legal?

**[00:46]** Vamos começar pelo nosso model aqui, transaction.model.ts, esse model obviamente é o camarada lá do SQLizer que a gente está acostumado a trabalhar, export, default, class, transaction, model, extend, model aqui pra gente, sendo que esse model aqui é o model do SQLizer, legal? Agora a gente vai ter quem? A gente vai ter o id, o orderId, a gente vai ter o amount, a gente vai ter o status, nós vamos ter o createdAt e o updatedAt e obviamente a gente tem que colocar aqui as nossas annotations aqui, os nossos decorators pra dizer que esse aqui é primary key e pra dizer que esse aqui é um column, onde ele não permite allow new, é falso.

**[01:56]** E aqui todos esses caras viram column aqui pra gente e eu estou feliz e contente aqui pra mim. Inclusive, se eu quiser, tá, se você não é um grande conhecedor do SQLizer, você pode colocar o field aqui como createdAt e o updatedAt dessa forma aqui também, tá? Então dá pra fazer assim, não tem nenhum erro e o order também se eu quiser colocar dessa forma, eu posso colocar aqui field orderId dessa forma também, legal? Bom, de forma geral, nós já temos o nosso model agora, tendo o nosso model, a gente vai precisar criar o nosso transaction.repository.ts e a gente vai precisar criar também o nosso transaction.repository.spec.ts pra gente trabalhar com os nossos queridos testes, tá?

**[03:06]** De forma geral, tá galera, o repositório aqui ele é extremamente simples, eu vou até criar ele e depois a gente cria os testes mesmo porque a gente não tem muitos métodos, a gente tem apenas um método mesmo, né, que é o nosso transaction.repository, aqui implementPaymentGateway aqui pra gente e quando ele implementa esse cara, ele vai ter que ter um método save pra gente trabalhar. No método save, né, ele vai ser um async e agora aqui eu vou dar um await transaction, o nosso transactionModel.create, a gente já fez isso bastante vezes, né, e aqui eu vou passar os caras, né, que é o input.id.id, a gente vai ter que passar o amount, a gente vai passar, vamos passar o orderId, vai, orderId desse cara, a gente vai ter que passar o amount, o status, o createdAt e o updatedAt aqui pra esse cara.

**[04:15]** Feito isso, nós vamos retornar uma nova transação, return newTransaction, onde o property desse cara é o input, que é o newId, aqui pra gente, tá, inclusive tá até meio estranho isso aqui, né. Bom, depois a gente olha aqui, o orderId, o amount e o status e a gente também passa o createdAt e o updatedAt, esse cara aqui é o nosso velho object aqui pra gente, né. Por que que eu disse que isso aqui tá estranho?

**[05:03]** Porque o input.id já é o nosso próprio velho object, né, então desse jeito aqui já vai funcionar. E tá feito aqui o nosso repositório, vamos testar essa parada aqui, ixi, eu criei o arquivo no lugar errado, né, não tem problema, vou copiar e colar aqui. E agora, vamos testar esse camarada só pra garantir que ele tá funcionando, como sempre pessoal, eu vou copiar uma parada aqui dos nossos testes, pra gente não perder tempo, né. PaymentModule, opa, deixa eu só colocar esse cara aqui, como que ficou aqui, eu chamei de TransactionModule, show de bola, eita, chamei errado cara, TransactionModule, legal?

**[06:10]** Com isso aqui a gente consegue falar já com o nosso querido banco de dados e agora eu vou criar apenas um método aqui mesmo, it should save a transaction, legal? E aqui pra gente fazer isso, a gente vai fazer o seguinte, né, eu vou criar uma transaction, transaction é igual a new transaction aqui pra gente, essa nova transação ela vai ter um id, ela vai ter um amount e ela vai ter um orderId, esse cara aqui é dessa forma, show?

**[06:55]** Eu agora nessa transação eu vou aprovar, então eu vou dar um transaction.approve pra deixar essa transação aprovadinha aqui pra gente, e agora eu vou fazer o seguinte, eu vou dar um const repository é igual a new transaction repository, não recebe esse colize, a gente tá chamando esse cara de forma estática, e o transaction repository não tá certo galera, tá certo? Vou dar um repository aqui pra gente, tá certo, por que ele não tá achando esse nosso cara galera?

**[07:42]** Eu tô achando que ele só não tá achando o nosso cara por conta do VSCode dando ruim, tá? Então a gente arruma esse cara, eu vou colocar const result repository save, e agora eu vou dar um expect, que vai ser o nosso transactionId, o status, o orderId, expect result.id, tem que ser esse cara, to be, vou colocar to be defined, e vou colocar também, eu tenho esse, eu tenho o orderId também que eu quero, expect, amount, e o meu orderId aqui pra mim.

**[08:42]** Legal? Então acho que tá certo, deixa eu fechar esse arquivo, tentar abrir de novo e ver se ele reconhece o meu repositório, agora ele reconheceu, esse meu transactionId na realidade, é o meu ID né, é esse cara aqui, eu não preciso desse to be defined, vamos ver se esse cara vai rolar galera, não funcionou porque o meu edmodels, a table annotation tá missing, vamos ver, tá missing mesmo galera, esqueci a nossa table, então vamos lá, arroba table, onde nessa minha table eu vou colocar table name transactions, timestamps eu vou colocar falso, esse cara aqui eu não preciso, e vamos botar pra rodar agora pra ver se vai, não foi, ele tava esperando o ID, faltou o id.id né, que era um objeto de valor.

**[09:56]** Show de bola galera, nosso repositório está funcionando, está testado aqui, tá rolando galera, então a gente conseguiu fazer pelo menos esse teste básico aqui pra testar esse método, obviamente a gente não tá testando exceção, esses tipos de coisa, mas dá pra garantir somente que a gente tem uma mínima consistência aí de testes no nosso sistema. Maravilha? Próximo vídeo a gente vai ter que juntar essas peças, então como que a gente vai juntar essas peças? Através de façades, a gente vai criar factor, igualzinho que a gente tá fazendo os outros métodos pessoal, se vocês perceberem, é um belo de um repeteco quando você já tem uma estrutura consolidada ali pra trabalhar com clean architecture e etc, mas novamente falando aqui pra vocês galera, importante é o conceito, o fundamento, e estando claro pra vocês, é independente da linguagem de programação.

**[10:54]** Maravilha? Um grande abraço e vamos nessa!

---

← [Finalizando testes do caso de uso](../m07-pagamento/f323-m07-a04-finalizando-testes-do-caso-de-uso.md) · [Implementando PaymentFacade](../m07-pagamento/f323-m07-a06-implementando-paymentfacade.md) →
