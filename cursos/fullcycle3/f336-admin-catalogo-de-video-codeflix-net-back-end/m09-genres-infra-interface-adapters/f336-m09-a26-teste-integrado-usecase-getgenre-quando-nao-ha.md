---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 26
titulo: "Teste integrado UseCase GetGenre quando não há items"
duracao: "05:06"
status: transcrita
conteudo_id: 8597
video_id: "8bb599fa-aeee-48b4-b03e-225ce5d7c5b1"
temas: []
---

# Teste integrado UseCase GetGenre quando não há items

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado do use case GetGenre quando há o item](../m09-genres-infra-interface-adapters/f336-m09-a25-teste-integrado-do-use-case-getgenre-quando-ha-o.md) · [Teste integrado do UseCase GetGenre testando as relações](../m09-genres-infra-interface-adapters/f336-m09-a27-teste-integrado-do-usecase-getgenre-testando-as.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula a gente vai dar para o seguimento, na aula de User Case, a nossa agregação e, na verdade, raiz de agregação e entidade de gênero, né? Todos os User Cases que estão relacionados a ela. Na última aula a gente fez o nosso getGeneral, né? Quando o gênero existe, está tudo ok, a gente cadastrou um gênero, foi lá, ele deu o handle no User Case e ele trouxe o gênero certinho conforme a gente precisava. Agora a gente vai fazer um outro carinha e esse carinha vai ser, poxa, é quando não encontrar, né? Então, getGeneral, notFound, throw, throws, when, notFound. Ok. Claro que eles vão ser exception quando não encontrar. Então, até aqui pode ser tudo igual, né?

**[00:47]** Aqui eu peguei um gênero específico, foi o meu expectedGeneral, né? Em vez disso eu vou gerar, na verdade, um guide aleatório, né? randomGuide, aqui, randomGuide, que vai ser igual a guideNewGuide, guide, opa, .newGuide. Guide, ok, aqui eu vou trazer do system, né? .newGuide, ok. Então, aqui eu vou gerar um randomGuide só pra ser, aqui eu já dei uma lista de gêneros, né? Então, aqui eu vou gerar um guide random, que é um guide que não vai estar nessa lista de gêneros. Vou adicionar aqui a lista de gêneros, ok. Dei um save changes e gerei o repositório também, o useCase e o input. Só que no input eu vou usar esse randomGuide no lugar de usar o nosso, aquele guide que seria o id, que eu já sabia o que seria, né? Que seria o expectedGeneral.id, né?

**[01:43]** Que existiria, de fato, ali na nossa persistência. Então, agora eu vou colocar um aleatório que não vai existir. Esse cara, como vai na UXF, eu já não posso fazer assim. Vai ser então var action igual a, esse carinha aqui, async, ok, vai fazer isso, beleza. Aqui, então, eu vou tirar todo esse output e agora eu quero que o action, então, action.should, né? Ele precisa, should throwAsync, uma exception. E qual exception é essa? É a notFoundException, notFoundException, notFoundException.

**[02:30]** Vou só deixar ele pegar certinho lá do nosso application mesmo, isso aí, ok. Esse cara aqui vai ser async, então eu vou dar um async também, meu teste já é assíncrono, ok. E aqui eu ponho um if, um ifMessage, vai falar a mensagem que precisa voltar aqui. E a mensagem vai ser o general, então, general, aqui o id, né? O id deles, notFound. Vamos ver se está assim mesmo. E aqui eu coloco a nossa mensagem, na verdade o nosso id que a gente gerou, que é o que ele não encontrou, ok. E bom, então é isso, vamos rodar aí o nosso teste para ver se vai passar.

**[03:15]** Vamos rodar aqui no nosso integration, application, update, list, getGenerals. E vamos rodar esse carinha para ver se vai dar tudo certo. Acredito que sim, a não ser que a mensagem esteja errada, ele tem tese, a gente já havia testado esse carinha de outras maneiras. Bom, ok, bateu, bateu até a mensagem, só para a gente garantir que está tudo certinho, eu vou tirar um ponto aqui e ver se agora não deve bater. Vamos lá, e isso aí, então com um ponto, ok. Então, o nosso use case, realmente quando não existe aquele general, está dando um exception e esse exception teve origem lá na nossa infra, lá no nosso repositório, que a gente acabou testando também ali no teste de integração do próprio repositório, ok.

**[04:04]** Aqui ficou um pouco, talvez, redundante, né, mas é porque lá a gente testava o repositório. Aqui eu preciso garantir, né, que a exception que saiu do repositório vai chegar até aqui e eu pegue ela, né, porque se amanhã alguém mudar o meu use case, pode ser que lá o repositório continue funcionando, continue funcionando a exception. Mas alguém alterou o use case, alterou o comportamento e algo foi esperar para acontecer, se não aconteceu mais, que é trazer até aqui a exception e aí esse teste já vai pegar aí, né, esse teste de regressão já vai pegar essa alteração que quebrou um comportamento que era esperado antes, ok, que é o intuito do teste de regressão. Beleza? E, bom, nessa aula é isso, então, a gente fica aí com esse teste, ele apenas dá do exception quando não existe. Na próxima aula a gente parte ali para os testes referentes ao relacionamento, ok, e vai ter uma pequena alteraçãozinha no relacionamento que a gente já, na verdade não no relacionamento, vai ter uma pequena alteraçãozinha no BTO de saída, né, referente ao relacionamento aí do nosso use case, mas vocês vão ver aí na próxima aula, beleza?

**[05:01]** Bom, espero que vocês tenham gostado, muito obrigado e até a próxima aula, hein? Abração, valeu!

---

← [Teste integrado do use case GetGenre quando há o item](../m09-genres-infra-interface-adapters/f336-m09-a25-teste-integrado-do-use-case-getgenre-quando-ha-o.md) · [Teste integrado do UseCase GetGenre testando as relações](../m09-genres-infra-interface-adapters/f336-m09-a27-teste-integrado-do-usecase-getgenre-testando-as.md) →
