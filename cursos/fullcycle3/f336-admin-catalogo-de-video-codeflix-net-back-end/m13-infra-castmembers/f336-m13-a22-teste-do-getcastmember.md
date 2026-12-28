---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 22
titulo: "Teste do GetCastMember"
duracao: "10:43"
status: transcrita
conteudo_id: 8980
video_id: "2399b3e4-9d6f-4f2f-9d3a-a1c073fc88e2"
temas: []
---

# Teste do GetCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do CreateCastMember simples](../m13-infra-castmembers/f336-m13-a21-teste-do-createcastmember-simples.md) · [Teste do NotFound com GetCastMember](../m13-infra-castmembers/f336-m13-a23-teste-do-notfound-com-getcastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui a gente vai dar para o segmento, né? Então a gente vai testar o use case agora do getCachedMember, ok? A gente fez o teste aqui do createCachedMember, agora é o getCachedMember. Vamos criar aqui. Esse aqui eu vou fazer um pouquinho diferente, né? Talvez aí... Para você ver que dá para a gente fazer um pouquinho diferente também. Ufa! Cliquei no painel errado aqui. Deixa eu ver se sabe. Nessa daqui eu não vou criar o nosso fixture. Já que a gente criou aqui no nosso BaseFixture tudo, bastante ali, né? Tudo que a gente vai precisar. A gente cria um específico quando a gente vai ter métodos específicos. Mas como é que a gente pode usar esse genérico aqui para todos os CachedMembers? Então, os próximos eu vou fazer de uma outra maneira que você também pode adotar. E eventualmente se você precisar de algo específico, você vai lá e cria a classe específica, ok?

**[00:48]** Mas vamos lá, você vai entender o que eu estou falando já já. Aqui eu vou criar, então, eu criei o CachedMember, eu vou criar também o nosso getCachedMember. getCachedMember, ok. Vou criar o getCachedMemberTest, nossa classe. getCachedMemberTest. Ok, eu vou remover esses daqui. Ok, esse cara aqui eu vou falar que ele vai receber uma collection. Collection, e nameOf vai ser. Só que aqui eu vou precisar criar uma collection para aquele carinha lá.

**[01:35]** Então, vamos lá de novo, vamos aqui no column, vamos ver esse carinha. CachedMember useCaseBaseFixture, ok. Vou usar ele aqui. public class CachedMember useCaseBaseFixture collection, que vai herdar daqui. CollectionFixture, que recebe aqui em generics esse carinha. Ok, então, belezinha. E aqui eu falo, né, que vai ser uma collection definition. Opa. CollectionDefinition, nameOf, da nossa BaseTestFixture, né.

**[02:28]** Ok, então eu pego esse cara aqui, coloco aqui, nameOf, ok. E aqui, coloco private, readOnly, opa. Private, readOnly, nosso TiveBaseUnderlineFixture. E aí aqui embaixo, né, eu faço um construtor. Que já pega essa fixture aqui pra gente. E beleza, então a gente vai estar usando esse cara agora, né, só pra simplificar um pouco aí nosso setup. E aí eu venho aqui, né, a gente vai ter um Fetch, e esse carinha vai ser o Get mesmo. Então, playName, igual, nameOf, getCastMember.

**[03:22]** Ok, e aí aqui no trade, vai ser a application, na verdade, integration barra application. E aí o segundo carinha que eu passo aqui, vai ser o nosso getCastMember, traço, useCases, ok. E aqui eu faço, então, o nosso carinha, vai ser um public. Ah, e essa classe aqui, né, mudo aqui pra public também, public, opa, public, ok. E aqui, então, vai ser public, né, um test, que a gente já sabe que vai ser asynchronous. Esse cara aqui eu posso até já falar que vai ser asynchronous. Public test, getCastMember, ok, tá tudo certinho até aqui.

**[04:11]** Então, o que eu farei, né, eu vou cadastrar uma lista de CastMembers aí, e depois eu vou buscar, né, através do nosso useCase, buscar um CastMember, e depois eu vou fazer o assert pra ver se realmente tá batendo com um CastMember que eu tinha antes, né. Então eu vou colocar aqui, var, né, examples vai ser igual, aí a gente chama a nossa fixture, var, fixture, getExampleCastMemberList, né, com 10 mesmo, tranquilo. varExample no singular vai ser um carinha desses aqui só, vai ser o index 5, aí tanto faz, mas eu vou pegar o index 5 aqui. Ok, e vou inserir esse cara, né, então eu vou criar aqui um var, arrangeDbContext vai ser igual a nossa fixture.createDbContext, beleza, e o que eu farei aqui nesse cara, né.

**[05:10]** Bom, tendo ele já, eu vou dar um arrangeDbContext.addRangeAsync, e vou adicionar essa galera que eu criei aqui em cima, né, os exemplos. Ok, adicionei os exemplos aqui, vou dar um await nesse cara, ok, adicionou, vou só dar um await de novo, await arrangeDbContext.saveChangeAsync, ok, pronto, salvei aqui, já cadastrei tudo e salvei. Também vou copiar aqui o input, né, e também o useCase, né, var useCase vai ser igual a new getCastMember, e aqui não vai dar pra gente usar, né, ele assim, porque ele vai falar que eu tenho que fazer um tipo, posso dar um import referenceByType, mas ele traz todo mundo aqui, então o que eu falo, eu vou pegar esse carinha todo aqui, chamar esse cara de useCase, vou lá em cima, fazer using, ok, useCase é igual, né, e aqui ele acabou pulando, fc, codefix, e esse cara aqui é somente useCase, useCase, ok.

**[06:29]** Belezinha, então, agora ele já consegue encontrar esse cara, só que ainda, né, a gente precisa passar o repositório aqui, então vou criar um repositório aqui também, var actRepository, na verdade eu posso já, né, como eu não vou precisar usar esse cara de novo, então eu posso vir aqui e dar um new, aqui, já está no repositório, porém o repositório vai precisar de um, ele não sabe identificar, né, então, newCastMemberRepository, né, deixa eu trazer aqui, e aí aqui dentro, né, ele precisa de um dbContext, então eu faço o nosso fixture.createDbContext e passo o true aqui, ok, vou quebrar só pra ficar um pouquinho mais na vertical aqui pra gente, e ok, bom, seguindo aqui então, eu já tenho meu useCase, né, eu vou criar um input também, var input, usar new, getCastMemberInput, getCastMemberInput, ok, e aqui eu só preciso passar um id, que vai ser o id do nosso carinha aqui, o exemplo.id, exemplo.id, certo?

**[07:56]** Então, bom, esse foi o meu arrange, né, ajeitei tudo aí pro nosso teste, e agora o nosso teste de fato vai ser somente o var output igual ao useCase render, né, o input, e aqui ele acabou dando um novo cancellation token, mas a gente nem precisa, a gente pode só pegar o cancellation token.none, e aí eu não passo nenhum. NONE, deixa eu trazer aqui, ok, aqui então o output já está aqui, beleza, agora o que eu vou fazer aqui vai ser o nosso assert aí, né, a gente não precisa verificar nada no banco, a gente só precisa verificar o output mesmo, então vem aqui, output.shouldNotBeNull, né, output.shouldNotBeNull, ok, não sendo nulo, também preciso verificar se o output.name está batendo, shouldBe, o exemplo.name, depois o id também tem que bater, né, id, além disso a gente também vai verificar o type aqui, type, type também, e bom, é, aqui já é o teste suficiente pra gente verificar que ele trouxe o caminho certo, né, que a gente queria que ele trouxesse.

**[09:38]** Então, boa, esse teste aqui já está ok, então vamos partir, né, pra rodar o teste pra verificar. Teste Explorer, vamos ver o Integration Application, esse vai ser o nosso GetCacheMember, esse cara aqui, vamos ver se está ok, vamos lá, vai rodar, show, beleza, trouxe, fez o Get realmente o que a gente precisava, fez o Get certinho, trouxe o GetCacheMember que a gente precisava, perfeito, tudo certinho, ok, então, bom, posso dar esse aí como encerrado, na verdade, pelo menos o cenário, né, o cenário legal está encerrado, na próxima aula a gente vai fazer um cenário aí de Not Found, ver se o Not Found também está funcionando um pouquinho, né, se o Not Found está chegando aqui pra fora do Use Case que a gente precisa segurar, então, tudo certo, a gente parte pro nosso próximo Use Case, beleza?

**[10:38]** Muito obrigado por estar comigo nessa aula e até a próxima, abração, valeu!

---

← [Teste do CreateCastMember simples](../m13-infra-castmembers/f336-m13-a21-teste-do-createcastmember-simples.md) · [Teste do NotFound com GetCastMember](../m13-infra-castmembers/f336-m13-a23-teste-do-notfound-com-getcastmember.md) →
