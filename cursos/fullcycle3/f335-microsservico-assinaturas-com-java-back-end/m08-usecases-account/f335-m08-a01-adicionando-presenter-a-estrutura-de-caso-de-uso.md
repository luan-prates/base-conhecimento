---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases account"
aula: 1
titulo: "Adicionando presenter a estrutura de caso de uso"
duracao: "06:47"
status: transcrita
conteudo_id: 13214
video_id: "f0ba9ccb-57ff-4e07-82b6-e27d824dad2b"
temas: []
---

# Adicionando presenter a estrutura de caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases account](f335-m08-usecases-account.md)

← [Criando o gateway de identityprovider](../m07-agregado-user-idp/f335-m07-a02-criando-o-gateway-de-identityprovider.md) · [Implementação e testes do caso de uso de criar user no idp](../m08-usecases-account/f335-m08-a02-implementacao-e-testes-do-caso-de-uso-de-criar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, não estranhe, mas essa aula, ela foi gravada depois, tá? Mas não vai fazer diferença nenhuma no cronograma ou no impacto, na forma como você está lendo, na linha de raciocínio, etc. Foi mais porque eu esqueci de comentar mesmo, de fazer essa nova modificação dentro dos casos de uso, da estrutura de casos de uso que a gente tem, tá bom? Uma das novidades também, que eu comentei pra vocês, dessa nova versão de Clean Architecture Scaffolding que eu criei, é justamente a inserção do conceito de Presenter aqui dentro de Application. Então, a gente vai inserir aqui uma interface chamada Presenter.

**[00:49]** E essa interface, ela basicamente extende uma function, tá bom? Cujos parâmetros são herdados aqui do Presenter, que tem o seu out e a sua função. E ela vai passar aqui então o out e o t, que sendo o t a entrada e o r a resposta. Aqui então é o output, deixa eu até colocar pra não ficar estranho, useCaseOutput e PresenterOutput. Então, useCaseOutput e PresenterOutput.

**[01:37]** Tá bem grandão, mas enfim, é pra não ficar confuso pra vocês. Então, a entrada do Presenter é o output do caso de uso. E a saída do Presenter é uma representação nova daquele cara. Então, por isso que ele é assim, mas se a gente quiser deixar mais sugar, a gente vai colocar o cout e o newout. Então, useCaseOutput e o novo output aqui também, beleza? E aí, como que isso vai entrar dentro do ecossistema que já existe? Bom, basicamente no nosso caso de uso, ele vai continuar tendo o abstrato execute aqui, mas a gente vai inserir uma implementação nova, que é basicamente, a resposta vai ser um genérico, um tipo t, e ele vai continuar tendo aqui o in, mas ele vai receber um segundo parâmetro, que é o presenter, que recebe como entrada o out do caso de uso, que a gente definiu ali em cima, e devolve um t, que é uma nova resposta genérica, e a gente chama ele de Presenter.

**[02:51]** E a implementação desse cara é basicamente, if Presenter == null, se não tiver Presenter, a gente pode retornar uma exception, basicamente, então, a gente vai retornar um true, new, illegalArgumentException, então, useCasePresenterIsRequired, e vamos retornar basicamente o execute, passando o in, só que não dá pra ser isso, então, Presenter.applyExecute aqui.

**[03:38]** Com isso, a gente não precisa mexer em mais nada, que o nosso Presenter já vai estar aplicado ao ecossistema normal, e eu vou até copiar isso aqui, porque no nullary, a gente tem o output, e a gente também vai usar. A diferença é que não vai ter esse output aqui, ele executa um vazio mesmo, e aí eu vou colocar a validação aqui, então, se passar um Presenter, vai ser dessa maneira, e aí assim, a gente consegue utilizar com Presenter ou sem Presenter, e quando tiver o Presenter, a gente não precisa nem mexer no caso de uso, o caso de uso nem sabe da existência do Presenter, a gente faz tudo magicamente como se fosse uma capa em cima dele, bacana? E se a gente, vou rodar aqui todos os testes, clean, test, e a gente vai ver que nenhum teste vai quebrar, justamente porque só tem um teste quebrado aqui, que eu já sabia que ele ia quebrar mesmo, já corrigi ele em outras brands, não tem problema, mas eu vou colocar aqui também, então, é uma questão de ponta de loop, deixar ele lá, vou rodar o teste de novo, mas vocês vão ver que nada vai quebrar, porque justamente ele vai funcionar como uma capa, se você passar um Presenter ou não, ele vai continuar funcionando do mesmo jeito, bacana?

**[05:07]** E dessa forma, a gente consegue seguir o que o Uncle Bob fala tanto no Clean Architecture, sobre o flow of control, então, a gente passa a ter um flow of control adequado, igual o CleanArch, então, essa imagem aqui, por exemplo, deixa eu mostrar pra vocês, essa imagem aqui, por exemplo, deixa eu dar um zoom, tá vendo, a gente tem os external interfaces, os web, wide, etc, depois a gente tem a camada de interface adapters, que são os Gators, os Presenters, os Controllers, depois a gente tem os casos de uso e as entidades, então, o Presenter, ele é um interface adapter, ele tá na camada de interface adapters, na mesma camada que os Controllers e que as implementações de Gateways, a única diferença mesmo é aqui, tá vendo que ele fala sobre o flow of control?

**[06:22]** É justamente isso que a gente tá agora fazendo da maneira correta, porque o Controller, ele chama, ele tá conectado ao use case input port, executa o caso de uso, o output port é quem implementa, é o Presenter, tá vendo? Então, agora a gente segue esse flow of control onde o use case chama o Presenter, mas agora indiretamente. Show de bola?

---

← [Criando o gateway de identityprovider](../m07-agregado-user-idp/f335-m07-a02-criando-o-gateway-de-identityprovider.md) · [Implementação e testes do caso de uso de criar user no idp](../m08-usecases-account/f335-m08-a02-implementacao-e-testes-do-caso-de-uso-de-criar.md) →
