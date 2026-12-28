---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 14
titulo: "Testando o NotFound do UpdateCastMember"
duracao: "04:40"
status: transcrita
conteudo_id: 8895
video_id: "e8b79290-eb67-4896-b833-667fe4b5587a"
temas: []
---

# Testando o NotFound do UpdateCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [UpdateCastMemberTestFixture](../m12-use-cases-castmembers/f336-m12-a13-updatecastmembertestfixture.md) · [Testando a validação de nome no UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a15-testando-a-validacao-de-nome-no-updatecastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos e muito bem-vindas a mais uma aula. Nesta aula aqui a gente vai dar continuidade aos nossos testes, né? A gente já fez o QPD Hash Member, o teste passou, bonitinho, conforme a gente esperava. Então agora a gente volta lá no teste e vamos fazer os demais testes, né? Esse carinha aqui está passando e tem o teste também do Not Found, que a gente precisa verificar se o Not Found está subindo, né? Até o componente cliente do nosso User Page. Então eu vou puxar esse cara aqui, vou vir aqui, vai ser o Update, na verdade vai ser o Throw, Where Not Found. Ok, Throw Where Not Found. Vou vir aqui, Name Throw Where Not Found. E vamos lá, então nesse cara aqui eu não preciso, na verdade, mocar, na verdade eu preciso mocar sim, vou utilizar esses dois caras.

**[00:52]** Não vou precisar do nosso carinha de exemplo. Esse carinha aqui eu vou fazer, na verdade, um Throws Async. Só ver aqui, por que não está pegando, acho que aqui deu algum erro, né? Aqui eu vou realmente colocar isen, qualquer GID, porque eu não preciso mais saber qual GID vai ser. Beleza. E aqui acho que ele já vai pegar, isso, Throws Async. E aí vai ser New Not Found Exception. Opa. Na verdade esse Not Found Exception vai vir nos nossos Exceptions aqui. Aqui eu ponho em qualquer, eu não vou testar, vou verificar somente o tipo mesmo, somente erro aqui, somente para ele soltar para cima um erro e a gente pegar ali por fora e ver se está chegando até ali certinho.

**[01:44]** Beleza? Bom, então aqui tudo certinho. Input Use Case, aqui no Input eu vou passar qualquer GID. GID.NewGid. Aqui também qualquer nome. Fixture.GetValidName. GetValidName, ok. E aqui um GetRandomType. Fixture.GetRandomCacheMemberType. Beleza. Passando esses dois caras, o meu Use Case vai receber ali os nossos dois mocks aqui de cima também. Vai, na verdade aqui eu vou passar esse cara para um Action, né, porque ele já não vai dar certo então aqui. var Action igual a...

**[02:36]** Isso aqui, opa. Ok. E eu dou um Await aqui. Nesse carinha. Ele vai ser Async, beleza. Eu dou Await, executo o random aqui. Até que eu não preciso de... É, aqui eu consigo colocar tudo mesmo ali. Ok, e aí aqui como vai dar exception eu não preciso testar nada aqui. Eu já posso até testar, né, se ele chamou esse carinha com qualquer... Com qualquer GID aqui, mas bom, se ele dar exception é porque ele chamou, então não precisa. Pode tirar todos esses caras. Beleza, até aqui. Então, aqui o que eu farei vai ser então pegar essa Action.

**[03:21]** Falar que ela deveria soltar uma exception. Shoot. Use Async. E aí eu passo o tipo da exception que eu espero. Que é uma... Not Found Exception. E aqui eu dou um Await porque esse carinha é Async. Beleza, então vamos ver se vai rodar de fato. Peguei esse cara, throw a Not Found. Esse teste é mais pra saber se o Not Found quando ocorrer ali no repositório ele vai chegar até o cliente dessa classe. Porque o meu objetivo é que ele chegue. O comportamento é que ele traga os exceptions que ele dá no repositório. Então realmente ele trouxe, chegou ali, bateu.

**[04:07]** E belezinha então. Ah, acho que pra aula também não ficar grande. Apesar que ela também é um pouco curta. Mas pro próximo teste também pra não ficar muito grande a gente faz na próxima aula. Então o próximo teste vai ser a questão da invariança ali. Que a gente colocou aí no nosso Cache Member. E aí no próximo teste a gente faz esse teste também. Que também vai dar um exception que a gente tem que pegar por fora. E é isso. E aí a gente fecha o nosso Update Cache Member. E parte pra questão da listagem. Beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu. Legendas pela comunidade Amara.org

---

← [UpdateCastMemberTestFixture](../m12-use-cases-castmembers/f336-m12-a13-updatecastmembertestfixture.md) · [Testando a validação de nome no UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a15-testando-a-validacao-de-nome-no-updatecastmember.md) →
