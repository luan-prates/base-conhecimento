---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases account"
aula: 3
titulo: "Implementação e testes do caso de uso de criar account"
duracao: "12:42"
status: transcrita
conteudo_id: 13216
video_id: "83b5caa7-8ca9-4461-8a77-f8c0ad917da0"
temas: []
---

# Implementação e testes do caso de uso de criar account

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases account](f335-m08-usecases-account.md)

← [Implementação e testes do caso de uso de criar user no idp](../m08-usecases-account/f335-m08-a02-implementacao-e-testes-do-caso-de-uso-de-criar.md) · [Implementação e testes do caso de uso de adicionar account ao grupo de subscribers](../m08-usecases-account/f335-m08-a04-implementacao-e-testes-do-caso-de-uso-de.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, dando continuidade aqui, fizemos nosso caso de uso create-idp-user, que mapeia aqui para a nossa única implementação, default create-idp-user. E eu acabei esquecendo aqui de colocar um guard, então if in, igual a nulo, por exemplo, row, domain exception, ponto, ou então, pode ser um domain exception, na verdade eu acho que domain exception nem se aplica muito aqui. New illegal argument exception. Input to default cannot be null. Enfim, qualquer variação pertinente que faça sentido, justamente para não acontecer nenhum null pointer aqui, porque se tivesse para cá um cara nulo, daria null pointer, então a gente já corta a execução de cara. Vamos lá, então, o que a gente vai fazer agora? A gente vai criar uma nova classe aqui, create-accounts, e o nosso create-accounts é abstrato, e ele estende de use case, e ele define uma interface pública de entrada e uma interface pública de saída. E a gente vai usar esses caras aqui como input e output.

**[01:52]** Bacana, e aí o que a gente espera de entrada no create-accounts? A gente espera basicamente um string, user id, a gente espera basicamente o e-mail, a gente espera o firstname, lastname, o document number e o document type. E de output a gente gera justamente o account id.

**[02:41]** Beleza, então vamos criar aqui a nossa implementação, default create-accounts, que implementa, não implementa não, extends create-accounts, e traz o nosso método. Aqui é in, aqui no nosso querido create-accounts a gente vai injetar o account gateway, e apenas ele. E aí por que apenas ele e por que a gente não vai injetar o create-idp-user? Justamente porque um caso de uso não conversa com outro caso de uso, cada caso de uso faz em uma coisa isolada, envolve a integração com um agregado, pode envolver mais de um agregado, pode envolver mais de um agregado, mas é um caso de exceção. Normalmente quando envolve manipulação de mais de um agregado, a gente procura outros meios de fazer com que esses casos de uso não fiquem acoplados uns aos outros, assim como a gente vai fazer nesse cenário, vai ter a integração entre os dois casos de uso, mas não direto.

**[04:08]** Vai ter através de um signup-mediator que a gente vai fazer mais pra frente, que é o signup-mediator que vai estar acoplado aos dois e vai fazer essa comunicação sem manter os dois baixos níveis acoplados. Por enquanto a gente só precisa do account gateway aqui. E o que a gente vai fazer então? Basicamente, dis.newUserWithIn que recebe um account, ou então sei lá, anuser, e aí a gente chama o dis.accountgate.save, anuser, e só pra não ficar estranho, vamos colocar anuserAccount, que no fim é só um account, mas é uma conta de usuário, e a gente vai devolver esse cara.

**[05:04]** Vamos criar aqui então o nosso newUser, user não né, accountWith, newAccountWith, aqui dentro mesmo, que ele retorna um account, e é basicamente, account.newAccount, a gente vai chamar dis.account.nextId, a gente vai passar in.userId, e a gente tem que encapsular né, então newUserId, a gente vai passar basicamente email, name e documento.

**[05:51]** Então, newEmail, in.email, newName, in.firstName e lastName, e por último documento né, document.create, in.documentNumber, in.documentType, deixa eu só ver se essa é a ordem correta, number e type. Beleza, e aqui na verdade não tem esse, beleza. Então, criamos o nosso newAccountWith né, claro, a gente pode utilizar o retorno dele, enfim, dá pra fazer de qualquer forma, e a gente vai criar, vamos devolver na verdade também, um recordStandardStdOutput, que implementa a output, e deixa eu só lembrar o que tem aqui, ah tem só o accountId, então é mais fácil, accountId, e a gente vai retornar basicamente o newStdOutput, passando o id aqui, show de bola. E a gente vai colocar a valização também né, então if in == null, throw newIllegalArgumentException, e deixa eu copiar a mesma frase aqui, inputToDefaultCreateAccountCannotBeNull, show de bola. E aí vamos fazer os testes rapidinho aqui, na verdade eu vou até, eu vou copiar esse cara,

**[07:47]** eu vou duplicar, tem duplicar fácil aqui? Não tem, então deixa eu só fazer isso, e vou mudar aqui pra createAccount, beleza. A gente tem aqui o accountGateway, que é diferente, e o defaultCreateAccount, que é o target. A gente passa o firstName, passa o lastName, passa o email, não passa password, essa é uma grande diferença, mas vamos ter o userId de entrada, e no lugar de password a gente vai ter o documentType e o documentNumber.

**[08:38]** O type vai ser document.cpf.type, e o número pode ser 12312312312. Então, accountGateway, save, then return, na verdade a gente retorna um account, beleza. NewAccount, deixa eu só ver aqui, pronto, save, newAccount, na verdade é thenAnswer, returns firstArg.

**[09:38]** Boa, então vou retornar o primeiro argumento mesmo, target, execute, aqui a gente vai mudar, então é createAccountInput, createAccountTestInput, e ele não tem password, ele tem o documentType e o string documentType. Number, é isso? Ah, e o userId, então tem também o userId, deixa eu só, ah, e ele é uma string né, então deixa eu já aproveitar para modificar aqui, string.

**[10:28]** Beleza, vou colocar aqui a diferença que a gente vai ter expectedUserId.value, firstName, lastName, email, expectedDocumentType, expectedDocumentNumber. E aí, por fim, a gente vai esperar que o accountId de retorno, na verdade, não é nulo, porque a gente não vai saber qual assertNotNull, já que ele vai gerar, ah, na verdade ele está chamando o gateway, o nextId, então a gente tem sim, nextId, expectedAccountId, que é basicamente accountId, e eu vou colocar a seção 2.3, então ele vai retornar, then return isso, e a gente consegue verificar a assertEquals, e isso é igual aquilo, então show de bola, vamos rodar o nosso teste, e, opa, given, aí agora vai, no matchingTestFile, ah, end-to-end, é porque ele tagou como end-to-end, acabei executando errado como end-to-end, deixa eu mudar aqui, editConfiguration, na verdade deixa eu, run, modifyRunConfiguration, runNestTest, deixa eu estar para escolher aqui, apagar, deixa eu, verification, cadê, cadê, cadê, build, clean,

**[12:29]** runTesteNormal, vou rodar a classe inteira, mas acho que isso não vai estar guiado, beleza, e o nosso teste passou com sucesso, então é isso, bora para a próxima.

---

← [Implementação e testes do caso de uso de criar user no idp](../m08-usecases-account/f335-m08-a02-implementacao-e-testes-do-caso-de-uso-de-criar.md) · [Implementação e testes do caso de uso de adicionar account ao grupo de subscribers](../m08-usecases-account/f335-m08-a04-implementacao-e-testes-do-caso-de-uso-de.md) →
