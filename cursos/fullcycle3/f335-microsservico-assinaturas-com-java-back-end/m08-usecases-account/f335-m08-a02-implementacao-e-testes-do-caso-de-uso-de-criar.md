---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases account"
aula: 2
titulo: "Implementação e testes do caso de uso de criar user no idp"
duracao: "16:52"
status: transcrita
conteudo_id: 13215
video_id: "89840201-2907-46c1-8dd7-8a51f126f59c"
temas: []
---

# Implementação e testes do caso de uso de criar user no idp

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases account](f335-m08-usecases-account.md)

← [Adicionando presenter a estrutura de caso de uso](../m08-usecases-account/f335-m08-a01-adicionando-presenter-a-estrutura-de-caso-de-uso.md) · [Implementação e testes do caso de uso de criar account](../m08-usecases-account/f335-m08-a03-implementacao-e-testes-do-caso-de-uso-de-criar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai começar os use cases de todos os agregados. Então a gente vai fazer tudo em um tiro só pra justamente aproveitar, diminuir a carga cognitiva do curso, na verdade. Porque a gente mudou pra falar tudo de agregado, depois a gente passa tudo por casos de uso, depois tudo por REST API, depois tudo por persistência. Acho que fica um pouco mais fácil, ao invés de a gente ter que ficar fazendo context switch toda hora. Ah, agregado, caso de uso, persistência, blá blá blá, agregado, caso de uso. Enfim, é uma nova tática que estamos testando. Então vamos começar com o caso de uso de criar um user no IDP.

**[00:48]** Antes de sair codificando, na verdade assim, eu vou codificar e vou mostrar pra vocês. Eu refleti bastante sobre os últimos módulos que a gente gravou, os últimos cursos, e eu fiz, como vocês puderam perceber, algumas boas modificações na estrutura de CleanArch que a gente está tendo. E uma delas é na forma como a gente declara casos de uso. Pode parecer um pouco estranho no começo, mas vai ficar bastante claro pra vocês depois. Beleza? Então vamos lá, vamos começar com um código que é mais fácil de explicar pra vocês. A gente tem a nossa estrutura base aqui, o caso de uso, um caso de uso que recebe um único parâmetro, que não resolve nada, e um caso de uso que não recebe parâmetro.

**[01:35]** Beleza, eu vou criar um novo pacote aqui chamado account, e dentro dele eu vou criar uma classe chamada createIdpUser. E esse createIdpUser ele stands de useCase, e useCase recebe um parâmetro, um tipo de entrada e um tipo de saída. Só que o nosso carinha aqui, como a gente já acordou em outras classes, ele vai ser do tipo abstrato. Eu estou apenas declarando a, entre aspas, interface do meu caso de uso aqui.

**[02:23]** Então ele é pra ser enxuto, é a interface pública que quando alguém for entrar no caso de uso vai cair aqui. Aqui pode ter a documentação do que esse caso de uso faz, vai ter a entrada, vai ter a saída, e com isso vai ficar claro pra todo mundo sem ter que ver os detalhes da implementação por detrás do caso de uso. Essa é a lógica do porquê esse cara é uma classe abstrata e não direto o caso de uso implementado aqui dentro. Quem que a gente vai receber aqui? Aqui vem a primeira grande mudança. Então a gente vai receber um public interface input e ele vai devolver um public interface output. Por que isso? Eu fiz uma análise dos últimos cursos que a gente gravou e eu achei que estava muito ruim a forma de ter que ficar criando milhares de pojos.

**[03:17]** Ah, era um pojo de entrada e saída pro caso de uso, era um pojo de entrada e saída pro Kafka, era um pojo de entrada e saída pela API do GraphQL ou do REST API. Começa a ficar muita coisa, certo? Modificando a entrada e a saída do caso de uso pra serem interfaces, a gente consegue trabalhar com uma boa camada de indireção. Por quê? Porque tudo que for de entrada vai implementar diretamente com a interface do caso de uso. Fica mais fácil, a gente economiza um pojo e depara do caso de uso. E da saída, a mesma coisa. Da saída a gente não vai ter uma layer de conversão da saída do output pra uma saída do entry point.

**[04:04]** A gente pode ter o pojo de saída do entry point implementando a interface do nosso output do use case e esse método já virar uma espécie de presenter. Pode estar um pouco difícil de pegar ao falar, mas conforme a gente for criando e eu for dando os toques vai ficar bastante claro pra vocês. Voltando agora pro caso de uso, o que o nosso caso de uso vai ter? FirstName, ele vai ter LastName, ele vai ter Email e ele vai ter o Password. E o que ele vai retornar? Ele vai retornar uma String, uma String não, ele vai retornar o UserId direto, que é um objeto de valor aqui mesmo.

**[04:55]** Que vai ser o idp UserId. E aqui ele vai receber o input e vai retornar o output. Beleza, essa é a assinatura base do nosso caso de uso. Agora, vamos fazer a implementação. Então, eu vou criar um pacotezinho aqui chamado inc. E eu vou criar um default.createIdpUser. E esse cara, ele estende de createIdpUser e é basicamente isso por enquanto. Então, ele vai receber aqui um in, eu até vou mudar aqui no caso de uso, só in, só in tá bom.

**[05:48]** Ele recebe um in e ele vai ter um out. O que a gente vai ter de dependência aqui no nosso createIdpUser? Basicamente, o nosso IdentityProviderGated. Então, só isso, infelizmente. Deixa eu só colocar o caralhinho de baixo. Vou marcar esse cara como final e garantir, né, ObjectsRequiresNonNull. Beleza. O que a gente vai ter de lógica aqui então? É bastante simples, na verdade. A gente vai chamar basicamente o IdentityProvider.create E aí a gente pode criar um métodozinho aqui, user.with Passando o in.

**[06:41]** E aí a gente cria esse método aqui dentro mesmo. Final. User.newUser.newEmail. Email é o primeiro parâmetro? A gente vai descobrir já já, acho que não é. É name. Name, email, password. Então, newName.firstName.lastName.email.password. Tá vendo por que é importante você validar objetos? Se eu tivesse só seguido o que o IDE me falou e nem tivesse olhado, eu ia injetar o lastName. Porque é uma string e o password é uma string também. E é por isso que objetos de valor fazem sentido.

**[07:27]** Pra evitar esses typos, né, de todos os tipos genéricos primitivos. Beleza. E aí a gente vai ter aqui o finalVar.unuser. E a gente vai retornar um newOutput.unuser.value. Ou melhor, só o unuser no caso. Só que, tá vendo, o output no caso tem um único método. E aí a gente pode fazer isso aqui. Mas não fica muito legal. Eu particularmente não acho que fica muito legal. Então o que eu gosto de fazer? Eu gosto de criar um record.std de standard.output. Que ele tem basicamente um userId aqui.

**[08:16]** E ele implementa o nosso output. Ah, é idp.userId, né, na verdade. E aí eu vou retornar basicamente esse cara. newStd.output. Tá vendo? E pra ficar ainda mais simples, a gente consegue colocar tudo aqui numa única linha. É isso. Tá pronto o nosso caso de uso e a nova forma de fazer casos de uso. Bom, bastante enxuto, né? E reparem também que o output aqui do caso de uso, ele tá interno. Só que deixar público ou não vai depender se você vai usar um presenter ou não.

**[09:01]** Não é obrigatório deixar público aqui, mas pode facilitar também na hora dos testes. Beleza. Então, vamos agora criar o nosso testezinho do default.create.idp pra ver como é que fica. Então, eu vou criar aqui um teste. default.create.idp, beleza. Então a gente vai ter basicamente... unitTest, public void, givenValidInput, when calls create should return userId.

**[09:57]** testing, given, when, then. E aí, daquele esquema que a gente já sabe, né? Então, var, se não me engano a gente... firstName, vamos colocar aqui, john, lastName, do, vou colocar e-mail, john.gmail.com, do, password, 123456. when, aqui a gente pode ter o nosso private default.create, vou colocar aqui de chamar de target mesmo.

**[10:51]** InjectMox, e a gente pode ter aqui o private identityProviderGateway, identityProviderGateway. Tá muito grande esse nome, mas tá bom. Então, basicamente, aqui, moquito.when identityProviderGateway.create, com aqui, importStatic, aqui vai ser any, then return new user. E aqui, no caso, a gente até pode já colocar aqui, userId, igual a isso aqui. E aí, aqui, qualquer coisa.

**[11:44]** E, carne, expected firstName, expected lastName, expected e-mail, expected password, expected userId, ele vai retornar expected userId aqui. dis.target.execute, vai no caso execute, né, execute, passando. Como a gente não tem aqui, no nosso teste, a gente até pode criar aqui, por exemplo, stdinput, que ele recebe tudo aquilo que tem, implement, input, ele vai receber basicamente, string firstName, string lastName, string e-mail, string password.

**[12:50]** A gente vai repassar o new, não precisa nem ser std, tá, a gente pode até chamar aqui, testeInput, pra ficar super claro, né, esse é o testeInput, é o input do nosso teste, né. Ou então, até, na verdade, a forma como eu estava usando, é mais essa forma aqui, createDpUser, testInput, ou só createDpUser, enfim, que você pode especificar de onde é esse input pra ser montado mais facilmente, por exemplo. expected firstName, expected lastName, expected e-mail, expected password, var actualOutput, e aí assertions.assert equals expectedUserId, actualOutput.idpId.

**[13:50]** Então, vamos rodar o nosso teste, e pra vocês verem aqui, o próprio teste em si, não ficou difícil de testar, não mudou muita coisa, a única coisa que mudou é que agora a gente tem que declarar um output aqui. Deixa eu só ver, cannot invoke because is null. Ah tá, deixa eu ver se, aqui a gente não tá com, vamos fazer o extendWithMokitoExtensions, aqui a gente tira esse import e agora executa de novo. Opa, userId should not be empty, domainException, userId should not be empty, deixa eu ver aonde ele tá lançando essa exception.

**[14:45]** Ah tá, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, óbvio, ó Isso, né. Então, ó, no if, quando receber o value, ele, a gente vai validar esse cara. Ó, pra ficar mais seguro mesmo, vamos fazer o seguinte, ó, vamos converter esse cara. Convert to class.

**[15:32]** É... implement identifier, beleza. Esse construtor, ele vai ser privado. A gente não vai ter essa validação aqui, a gente vai ter essa validação aqui. A gente vai passar o value aí. Ou melhor, a gente pode ter o construtor público que valida. Esse construtor público que valida. Mas a gente vai ter o construtor privado, que não recebe nada, consequentemente, coloca como vazio aqui. E aí a gente nem precisa mais desse if, não quebra a assinatura, e aqui simplesmente a gente não passa nada. Pronto, assim ficou bom pra todo mundo.

**[16:19]** Value, value equals value, beleza, beleza. Então, agora sim. Então o que a gente fez? A gente tirou do record class e colocou pra uma class. Por quê? Porque como ele permite vazio, ele só permite vazio quando usa via empty, então a gente tem que validar aqui no construtor, no caso o empty usa um construtor vazio, que só quem tá aqui dentro pode utilizar, e o construtor público continua ok validando. Então fica mais seguro pra todo mundo, e o nosso teste passou com sucesso. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Adicionando presenter a estrutura de caso de uso](../m08-usecases-account/f335-m08-a01-adicionando-presenter-a-estrutura-de-caso-de-uso.md) · [Implementação e testes do caso de uso de criar account](../m08-usecases-account/f335-m08-a03-implementacao-e-testes-do-caso-de-uso-de-criar.md) →
