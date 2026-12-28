---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Identity provider gateway"
aula: 2
titulo: "Implementação do createuser"
duracao: "19:25"
status: transcrita
conteudo_id: 13441
video_id: "95b1697a-de2d-4d5e-84cd-c39ff4cc6558"
temas: []
---

# Implementação do createuser

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Identity provider gateway](f335-m18-identity-provider-gateway.md)

← [Configurando restclient do keycloak admin](../m18-identity-provider-gateway/f335-m18-a01-configurando-restclient-do-keycloak-admin.md) · [Testes do createuser](../m18-identity-provider-gateway/f335-m18-a03-testes-do-createuser.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, vamos começar a implementar o nosso Keycloak Identity Provider. Faltou um cara aqui que ia especificar que a gente quer o REST Client Keycloak Admin. E o Properties... não, é só esse cara mesmo que a gente precisa da configuração do Admin aqui. E a gente já pode começar a implementar os nossos métodos. Vamos colocar aqui já os final em tudo. Eu vou começar adicionando aqui um log.

**[00:53]** Isso aqui vai ser bastante útil, principalmente para a gente ganhar observabilidade. Vou colocar aqui como Info. Creating User with Keycloak IDP Provider. E aí passando a Account ID aqui. Então aqui a gente já tem um primeiro log. E o que a gente vai fazer? Se a gente for dar uma olhada lá no Post, eu já até deixei separado aqui.

**[01:38]** Deixa eu fechar esse cara, fechar, fechar, fechar. A gente não vai precisar desses caras por enquanto. A gente tem o nosso login com client, mas eu quero o Create User aqui. O Create User, tá vendo? Ele recebe esses parâmetros aqui. FirstName, LastName, Username, Email, Enabled, Verified, Attributes. Dentro de Attributes a gente vai colocar qualquer coisa, inclusive o User ID não. Inclusive o Account ID, que é o que a gente vai criar. Date of Birth, a gente não vai usar nem endereço. E o Credentials, que são as senhas do nosso usuário. Então com isso a gente consegue brincar de criar o usuário lá no nosso Keycloak automaticamente.

**[02:28]** Então vamos lá, o que a gente precisa fazer aqui? A gente vai usar o bom e velho HashMap. Parece rudimentar, mas ele vai funcionar muito bem para o que a gente precisa. Então vamos lá, mapa.put, e aí a gente vai pegar o primeiro carinha aqui. FirstName, e vai ser alguma coisa aqui. Depois a gente volta aqui para modificar. Então, FirstName, LastName, Username, Email, Enabled. Esse Email Verified não precisa. Attributes, e Credentials.

**[03:16]** Esse é o básico. Então aqui a gente já pode ir substituindo. User.Name.FirstName. User.Name.LastName. User.Username, que é o Email. Aqui a gente vai usar o Email também. Enabled.True. A gente já pode usar aqui o Boolean.True. Uma constante. Atributes, a gente vai passar o mapa.off. E aí vamos passar aqui basicamente. AccountID.

**[04:01]** Underline. User.AccountID.Value. E para Credentials, é uma lista de mapa. Ou seja, é uma lista com um único valor. Uma lista com um mapa, que a gente vai passar isso aqui. Então, Types. Vai ser Password. Hardcoded mesmo. Value. Vai ser Unuser.Password. Temporary. Vai ser Boolean.False.

**[04:47]** Então com isso a gente tem esse mesmo payload que a gente tem aqui. Só que aqui em formato de mapa. E aí o que a gente vai fazer aqui então? A gente vai colocar a rumbela de um Try. Para ajudar a gente um pouco na tratativa de erro. E aí vamos chamar aqui. Dis.RestClient.Post. .Body, passar o mapa. .Uri, URL. A gente vai passar Dis.KeyCloakProperties. .Admin aqui. A gente vai passar que a gente aceita MediaType.JSON.

**[05:38]** E que o nosso ContentType também é MediaType.JSON. A gente vai precisar passar um header de autorização. Então a gente até pode utilizar do HTTP headers aqui. .Autorization. .Beater, espaço. Não esqueça desse espaço. Porque eu já esqueci algumas vezes e não consegui entender porque estava dando pau. .Map, .Retrieve e aí .ToBodylessEntity. Por que Bodyless? Porque não tem resposta. A gente quer só o response aqui, mas ele não tem body de resposta. O Keycloak não devolve body de resposta. Se a gente tentar criar aqui.

**[06:25]** Claro, ele não vai deixar porque a gente não tem autenticação. Agora logamos. Username, então vou colocar qualquer outra coisa aqui. Se a gente tentar criar, ele volta 201 created, mas não volta payload. O que ele volta na verdade dentro dos headers é o location desse cara. E aí se a gente conseguir pegar o ID aqui. Essa é a moterada que a gente vai fazer. Então, if res.getStatusCode diferente de httpStatusCode.created A gente tem um problema. Então vamos lançar um throw. InternalError.ifMessage. UnexpectedKeycloakResponse.

**[07:19]** Status %s. Formatted. res.getStatusCode.value. E aí a gente passa só isso na verdade. E aí a gente deve logar também. Normalmente, res.getBody. Esse cara. Deixa eu fazer um teste aqui. Retrieve.

**[08:07]** Normalmente. Exchange. Pode ser mais fácil a gente usar o Exchange, mas vamos seguir aqui assim. Então se vier, a gente vai logar que foi anesperado. Vai lançar uma exception que foi anesperado. Se não, a gente vai tentar ler. getUserId das headers. E esse cara basicamente, a gente pode até criar aqui um métodozinho helper. Que é. A gente vai pegar aqui. if headers == NULL retorna NULL Ele deveria retornar uma string na verdade.

**[08:59]** headers.getLocation.path.split por barra. Que ele está reclamando aqui. Pode não ter path. Então eu vou fazer o seguinte. optional.of nullable headers. .mapLocation.mapGetPath.mapIt.split por barra.

**[09:46]** .left A gente não tem aqui. Ele é 1. Ele retorna um array. arrays.string. Deixa eu ver se a gente tem um last. Não. Não tem problema. Então a gente faz da maneira rudimentar. last.of.getLast.orElse null E aí beleza. A gente nem precisa mais desse cara. A gente já extrai o valor.

**[10:33]** De maneira bem segura aqui. Nos protegendo de nulos. finalVar.actualUserId E aí a gente pode logar. Info ou debug. UserCreatedSuccessfullyOnKeyCloak AccountId UserId Então. user.account.value actualUserId E aí a gente pode retornar.

**[11:19]** newUserId Passando esse cara aqui. Então com isso a gente já começa a ter uma brincadeira interessante. Aqui a gente vai dar um catch. A gente pode fazer um catch. HttpStatusCode A primeira faz o seguinte. A gente pode pegar um. HttpStatusCode.conflict No http. ClientError.conflict Ex Então conflict é no caso de retornar. Aquela mesma mensagem que a gente teve aqui. Quando a gente tenta criar o mesmo usuário.

**[12:08]** Ele retorna conflito. E retorna esse error message aqui. Usuário. Já existente com esse nome. Então quando eu cair nesse cenário. A gente pode devagar também. Então user. User não né. ConflictResponseObservedFromKeyCloak AccountId Message AccountId Ex.getResponseAsString Esse AccountId. Como a gente está usando em vários lugares.

**[12:54]** Vamos fazer um account. Fazer uma variávelzinha aqui para a gente usar ele. Então. Aqui a gente vai ter o. A resposta né. Response. E. Podemos logar um troll. DomainException.ifMessage InvalidUserName or Password E aí por fim. A gente até pode pegar um catch mais genérico ainda. Então. Ex aqui. Que é. Inclusive quem esteja em gênero. Esse aqui é especifico para 400X.

**[13:39]** Mas a gente pode agora pegar esse mais genéricão. Para qualquer outra resposta. A gente tratar aqui. Então a gente pode colocar aqui. ErrorResponseObservedFromKeyCloak Do mesmo jeitão. E aí aqui a gente pode colocar. Na verdade um troll. InternalError.ifMessage T. Ex.getMessage E boa. Isso aqui eu acho que já é. Já é suficiente para a gente. A gente já consegue criar um usuário.

**[14:25]** Dessa maneira. Vamos fazer um teste aqui. Vamos rodar a nossa aplicação. Vou até pôr o breakpoint aqui. Na verdade. Pôr o breakpoint aqui. E vamos simular o createUser de novo. Então. Cadê. createUser. Não do KeyCloak. Eu quero chamar o signup. Na verdade. Vamos chamar aqui o signup. Bateu aqui. Temos o accountId. Logamos. Que a gente está tentando criar um user com esse cara. Vou pôr um breakpoint aqui. E aqui. Porque deve retornar um conflito. Opa. Retornou 500. Error. UnknownError. Response.

**[15:12]** UnknownError. Interessantíssimo. Aí. A gente pode ver que o nosso retornou 401. Mas. A gente tem que melhorar esse cara. Vamos ver como é que está o nosso GlobalExceptionHandler. A gente tem um handler para Forbidden. Temos um handle para UnprocessableEntity. Mas a gente não tem para DomainException. Então. Vamos criar um para DomainException. Então. DomainException. Handler. Handle. DomainException. Ele também é UnprocessableEntity. .body. Ex.getErrors.

**[15:57]** Aqui. Pode ter uma lista de errors. E. Também para o nosso InternalErrorException. Que é o nosso. Esse aqui. É o nosso. InternalErrorException. InternalError. Infelizmente. Ex.getMessage. A NewError. Opa. NewError. Aqui. Beleza. Assim a gente também já para de ter esse response tosco 401. O ideal é fazer o teste para tudo isso. Mas vamos ver aqui de novo. Vai cair aqui. E aí ele caiu aqui embaixo. No.

**[16:46]** Simplesmente. Detei um message. Simplesmente ele está retornando 500. Aqui. Response. ResponseHeaders. Beleza. A gente retornou aqui o InternalError. Só está errado aqui a parada. Que é o seguinte. Vamos lá mudar. GlobalExceptionRender. Aqui na verdade. O property é vazio. Beleza. Vamos dar uma olhada no log do QCloak.

**[17:31]** O que pode estar acontecendo de erro aqui. CannotDeserializeString. UserRepresentationEmail. Email é o problema. Ah, claro. Pronto. Agora sim. É porque a gente está tratando de objetos de valor. Então, aqui ele está certo. Até apagar o log aqui. Vamos lá de novo. Opa, agora sim. Agora sim. E agora temos o nosso UserID aqui. Retornamos esse UserID. E é sucesso.

**[18:21]** DuplicatedKeyException. Insert. Account. Duplicated. Ah, claro. Porque a gente já tinha esse usuário no nosso banco antes. Antes de... A gente já tinha esse usuário no nosso banco, mas não tinha no QCloak. Agora a gente tem no QCloak e tem na nossa base. Então está com um dado divergente, mas não tem problema. Porque isso não aconteceria em produção. Agora sim. Enviei de novo. E o QCloak retornou nosso 409 Conflict. E aí a gente está devolvendo para o cliente. Invalid Username or Password. 422 Unprocessable Entity.

**[19:10]** O nosso criar já está funcionando. Bacana. Agora a gente tem que fazer, na verdade, os testes desse nosso método que a gente vai fazer na próxima aula. Até já.

---

← [Configurando restclient do keycloak admin](../m18-identity-provider-gateway/f335-m18-a01-configurando-restclient-do-keycloak-admin.md) · [Testes do createuser](../m18-identity-provider-gateway/f335-m18-a03-testes-do-createuser.md) →
