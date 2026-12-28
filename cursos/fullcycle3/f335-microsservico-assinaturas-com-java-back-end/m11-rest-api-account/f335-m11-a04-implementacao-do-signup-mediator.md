---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API account"
aula: 4
titulo: "Implementação do signup mediator"
duracao: "20:51"
status: transcrita
conteudo_id: 13228
video_id: "70ba2d07-16f4-4c2d-8c84-55411122f704"
temas: []
---

# Implementação do signup mediator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API account](f335-m11-rest-api-account.md)

← [Validação com jakarta validations](../m11-rest-api-account/f335-m11-a03-validacao-com-jakarta-validations.md) · [Testes do signup mediator](../m11-rest-api-account/f335-m11-a05-testes-do-signup-mediator.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai implementar o Signup Mediator. A gente já falou sobre ele, a gente já criou ele, inclusive. Ele está aqui dentro de Signup Mediator. Mas ainda não codificamos ele, que é o que a gente vai fazer justamente nesta aula. Eu já comentei um pouco por cima, mas estamos utilizando esta estrutura de Mediator justamente porque a gente não quer que um caso de uso conheça o outro. O padrão Mediator é para isso. O mediador é quem conhece os mediados, conhece as partes e faz o meio de campo entre elas para que essas partes não se acoplem entre si.

**[00:48]** Então adiciona uma boa abstração aí em cima, ao invés de você simplesmente acoplar as partes. E é interessante aqui justamente por conta de que a gente está trabalhando com casos de uso. Então temos dois casos de uso aqui, que é o createAccount e o privateFileCreateIdpUser. São dois casos de uso que a gente não quer que um fique acoplado ao outro. E então quem faz esse papel é justamente o Signup Mediator. Ele é o cara que vai poder ficar acoplado aos dois e se tiver alguma mudança que mude no nosso mediator. Então vamos lá. O que a gente vai fazer aqui basicamente?

**[01:35]** Até então a gente tem o nosso SignupRequest, que tem quase todos os dados, menos o UserId. E a gente tem esses dois caras, o createDpUser, que vem primeiro, e depois o createAccount. Por que o createDpUser vem primeiro nesse caso? Porque quem está controlando principalmente a unicidade do nosso e-mail, da nossa tabela de e-mail, por exemplo, é o nosso IdentityProvider. Apesar de a gente armazenar o e-mail internamente, o nosso IdentityProvider está controlando isso pra gente e pra criar um account a gente precisa justamente ter esse UserId retornado pelo IdentityProvider. Então por isso ele vai primeiro. E se você parar pra pensar num índice de disponibilidade, o nosso banco de dados tem uma disponibilidade muito maior do que um serviço externo, um IdentityProvider.

**[02:31]** Então se o IdentityProvider estiver fora, por exemplo, a gente já vai ter pau logo de cara. Agora se ele estiver de pé e receber a nossa request com sucesso, muito provavelmente o nosso banco vai estar de pé porque tem uma disponibilidade maior, querendo ou não. Então vamos lá, o que a gente vai fazer aqui? Basicamente a gente tem que chamar o disso.createDpUser, no nosso caso de uso, .execute, e ele recebe um input e ele pode ter um output, que é um presenter. Então o input do nosso idpUser é o nosso signupRequest. Por quê? Porque nela já tem tudo que o createIdpUser.input precisa.

**[03:16]** Não falta nada, tem o firstname, tem o lastname, tem o e-mail, tem o password. Então eu não preciso criar um pojo extra, eu só faço o signupRequest e implementar essa interface e tá tudo bem. Então vou dar um exemplo aqui, finalvar idpUser e a gente tem aqui o nosso output com o idpUserId. O próximo cara, que é o createAccount, ele recebe, a interface dele demanda tudo que tem no signupRequest, mais o userId, que é uma string.

**[04:01]** Então existem algumas formas de a gente fazer isso aqui. Uma delas, por exemplo, é dentro aqui do nosso RecordClass adicionarmos um string userId. Ah, mentira, o RecordClass não pode definir outras propriedades. Então, por exemplo, se eu declarasse isso aqui, ele vai reclamar que instanceFields não é permitido. Então, na verdade, essa nem é uma abordagem válida. Achei que fosse rolar, mas não dá. Então, o que a gente pode fazer? A gente vai criar aqui fora o createAccountInput.

**[04:49]** Esse nosso createAccountInput, ele sim implementa justamente o createAccount.input. E o createAccount.input tem muitos métodos aqui. Eu vou implementar todos, exceto o de userId. Por quê? Porque o de userId vai estar aqui fora. E além desse userId, ele vai ter também o nosso querido signupRequest. Exatamente. O signupRequest vai estar aqui. E aí, agora a gente consegue fazer um proxy de tudo que vem para o signupRequest, ao invés de ter que ficar declarando tudo de novo.

**[05:40]** Então, basicamente, rec.documentType. Ou seja, o signupRequest tem tudo o que a gente precisa. E aí, aqui, a gente declarou um cara mais, que é o que a gente precisa ali. Então, o que a gente pode fazer? Aqui no presenter desse cara, a gente pode utilizar justamente o nosso querido createAccountInput. Então, por exemplo, a gente poderia ter o out aqui, que vai instanciar esse cara com a rec e o out.idpUser.value.

**[06:25]** Então, aqui a gente agora tem um input, e eu poderia passar esse input aqui. Só que essa é uma das abordagens, mas não vejo muita vantagem a gente utilizar o presenter aqui. Eu acho que a gente pode passar aqui mesmo e utilizar desse output aqui. E esse cara, a gente não precisa também dele, o resultado dele. A gente pode dar um return direto e aqui passar signupResponse2.2.new. E aí, basicamente, o signupResponse2.2.new está funcionando como se fosse um presenter.

**[07:11]** Bacana? Só que, na verdade, ele é um construtor que recebe o output do caso de uso de createAccount. Bacana? E aí, agora, a gente tem o nosso mediator aqui funcionando. Temos dois casos de uso que não estão acoplados entre si, mas que estão funcionando em conjunto. Primeiro, a gente cria o idpUser, então a gente tem o output. A gente pega esse cara e passa pra frente pro createAccount. E aí, tivemos sim que criar um pojo, mas justamente ele funciona bem. A gente poderia, ao invés de criar um pojo, a gente poderia modificar esse cara aqui.

**[07:57]** Ao invés de ser um record class, ele ser uma classe normal. E ter, justamente, declarado dentro dele o userId. A gente fazer uma append extra do userId. Então, exemplo. Converter pra classe aqui. Nossa, olha a conversão como ficou meio porca. Enfim, não vou nem fazer isso, vou deixar assim mesmo. Mas ele seria basicamente uma classe, todos os atributos. Seria um atributo extra, que é o do userId. E um setter pra esse userId. Então, o response.swiftUserId. E o presenter desse cara seria basicamente o swiftUserId. E o output passaria direto aqui pra dentro. Então, vamos fazer pra desambiguar. Talvez até fique bom a gente usar ele.

**[08:44]** Vou colocar aqui, signUpRequest2. O que vai mudar, basicamente? Então, tudo isso aqui sai fora. Isso aqui vira uma classe. Esses carinhas aqui, vou colocar com ponto e vírgula. Private. E isso aqui, ponto e vírgula.

**[09:34]** E a gente teria o userId. E a gente pode ter aqui um cara que devolve o signUpRequest2. swiftUserId. E justamente recebe o createIdp.user.output.return.this. Só que, diz.userId igual a out.idp.user. E, deixa eu ver. Ah, tá ponto valid. Beleza. Aqui a gente vai precisar dos nossos getters.

**[10:19]** Então, deixa eu criar aqui os getters. E a gente pode colocar os setters aqui. Então, é possível a gente utilizar dessa forma. Final. Criar um construtor. Deixa eu só fazer um teste, mas acho que não tem problema. A gente usar esse cara como arroba.json.creator. Esses caras passar pra cá. FirstName.

**[11:06]** Vamos fazer um teste aqui em real time, em tempo real. NotBlank. DocumentType. NotBlank. Password. Email. E, esse cara aqui. Então, deixa eu fazer ele identar. Beleza. Vamos quebrar uma linha aqui. Quebrar uma linha aqui. Beleza. Aqui. Vamos também tirar essas quebras aqui que não precisa mais.

**[11:53]** Esse cara, por exemplo, a gente até pode fazer assim. Se você quiser trabalhar com imutabilidade mesmo. Ele seria isso. E aí, esse cara, na verdade, seria. Return. New. SignupRequest. Pegando. Agora, não lembro qual que é. É documentNumber, documentType, password, email. Então, documentNumber, documentType, password, email. LastName, FirstName. E é isso aqui.

**[12:40]** Porque, é claro, precisaria ter justamente, na verdade, o UserId aqui. E a gente vai utilizar esse cara, só que não vai precisar de nenhuma validação. Vamos fazer o teste aqui. E aí, esse implementa esse cara e também implementa o CreateAccount. Vamos lá no nosso Mediator. A gente precisa receber esse cara. Aí, a gente não precisaria mais desse porque o nosso Request daria conta. Só que, claro, precisa passar o WithUserId aqui. E aí, na verdade, esse Output que seria o novo Request aqui. Dessa forma, abre margem para justamente esses Typos.

**[13:28]** O cara pegar esse Request e passar aqui também. É meio perigoso. Mas, funciona. E aí, lá no nosso AccountRestController, a gente precisaria receber aqui o 2. E precisaríamos mudar aqui para receber o 2 também. Então, vamos lá. Vamos rodar o nosso teste. AccountRestAPIDebug E aqui também precisa mudar para o 2. Então, Signup.

**[14:13]** Colocar o Breakpoint aqui, só para a gente ver se fez o bind corretamente. Recebemos a Request aqui. Fez o bind corretamente. Opa, DocumentNumber e DocumentType não fez o bind correto. Por que que não fez o bind correto? DocumentNumber e DocumentType. Acho que não fez por conta do CamelCase, talvez. Não fez por conta do CamelCase. O que estava fazendo antes? Bom, de qualquer forma, veio para cá.

**[15:24]** E o REST está nulo. O REST está nulo porque agora a gente está trabalhando com o Presenter. Não, o REST está nulo com o Presenter não. Por que? Na verdade, Signup e Retorno Response aqui. É, acho que não fica muito bom mesmo, justamente por conta desses problemas. Então, a gente precisaria colocar aqui no nosso SignupRequest. DocumentNumber, DocumentType.

**[16:17]** Vamos fazer um teste de novo. Agora, mais ou menos, ele vai fazer o bind correto, mas... Agora fez o bind correto, mas fica ruim. Fica ruim no pointer. E não fez a validação. Ele não fez a validação. Talvez porque estava aqui no Controller. Pode ser. Pode ser. Por que você está aqui no Controller? Então, por exemplo, DocumentNumber. LastName.

**[17:06]** Email. Password. DocumentType. FirstName. Ah, ficou ruim. Ele dentou de maneira equivocada. Beleza, agora ficou correto. Vamos ver se ele vai validar assim.

**[18:03]** Agora está declarado nos fields, mesmo que se não imutáveis, não vai fazer diferença. Agora funcionou. Mas aí, para agradar melhor mesmo, a gente teria que colocar tudo aqui. Email. LastName. FirstName. E esse aqui, realmente, ele não tem. Inclusive, pode haver dois construtores aqui. Então, um privado. O privado, que recebe tudo.

**[18:56]** E o público, que só não recebe o UserId. E chama, justamente, DocumentNumber, DocumentType, Password, Email, LastName, FirstName e uma string vazia de User. Vamos rodar o teste de novo. E bom, funcionou. Eu vou deixar assim, agora que já está funcionando, vou deixar com esse cara. Eu vou até deletar esse, apesar que esse fica bem legível também. Fica bem bom com um RecordClass assim, mas tá bom.

**[19:41]** Vou deletar, vou usar esse cara mesmo. Lá no nosso Controller, deixa eu ver, SignUpRequest, DevolveResponse. Dentro da implementação do nosso Mediator, tá da forma correta. E agora a gente não precisa mais desse cara. O importante é sempre ter o REC.ifUserId aqui. E aí, para evitar até Typos, acho que a gente pode até já encalcular a chamada aqui. Execute. Passando esse cara, ficou bem simples na verdade. E aí vamos rodar todos os nossos testes aqui. Build, Clean, Build, Test de novo.

**[20:30]** E todos os testes já passaram. Opa, só alguns de KeyCloak aqui que quebrou. Eu vou no CreateBeamSignUpMediator. Tá, porque a gente ainda não declarou os UseCases, tá tudo bem, faz parte quebrar. Mas vamos declarar já nas próximas aulas e fazer o teste também desse Mediator. Até já.

---

← [Validação com jakarta validations](../m11-rest-api-account/f335-m11-a03-validacao-com-jakarta-validations.md) · [Testes do signup mediator](../m11-rest-api-account/f335-m11-a05-testes-do-signup-mediator.md) →
