---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 20
titulo: "Setup para os testes de integração dos UseCases"
duracao: "08:21"
status: transcrita
conteudo_id: 8978
video_id: "abe0f84f-aa5b-4c87-8418-778f2d91e810"
temas: []
---

# Setup para os testes de integração dos UseCases

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Implementando a busca ordenada](../m13-infra-castmembers/f336-m13-a19-implementando-a-busca-ordenada.md) · [Teste do CreateCastMember simples](../m13-infra-castmembers/f336-m13-a21-teste-do-createcastmember-simples.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai partir, então, para os nossos Use Cases, os testes de integração dos nossos Use Cases, beleza? Então, a gente vai começar pelo Insert. Então, vou vir aqui, né, dos nossos testes mesmo. Ainda estamos nos testes de integração. Aqui a gente tem a Câmara Application, Use Case, né, e já temos a Category e o Genre. Vamos trazer aqui também o nosso Cached Members, né? Add, New Folder, Cached Member. Ok, Cached Member aqui. Então, vamos criar aqui. Agora, a gente sempre fez, né, a gente cria aqui o Column e os demais Use Cases.

**[00:48]** Então, a gente vai criar um Column aqui, uma caixinha Column. Column. E o nosso primeiro Use Case vai ser o Insert. Então, vem aqui, Add, Class, Insert, Cached Member. Ok, Insert Cached Member. Na verdade, Create Cached Member, né? Insert é o método do repositório. Create Cached Member. Ok? E aqui no Column, conforme a gente vem fazendo, a gente vai ter um Cached Member Use Case Base Fixture. Vou até copiar esse nome aqui, para já colar ali certinho. Então, vamos lá. Vem aqui no Column, Add, Class.

**[01:36]** Opa. Vamos lá. Cached Member Use Cases Base Fixture. Use Cases Base Fixture. Isso mesmo que a gente precisa. Então, beleza. Cria essa Class. Ok, está sendo criada. Belezinha, aqui a gente pode tirar tudo que a gente não está usando. Isso aqui, Remove Unused. Ok.

**[02:23]** Removendo. Removeu. Esse carinha aqui, a gente vai herdar do nosso Base Fixture. Base Fixture. Deixa eu apenas fazer aqui o nosso tag aqui na indentação, na verdade. Ok. Base Fixture também, herdou do Base Fixture. Belezinha. E aí, a gente vai trabalhar com o Insert, então. Então, vamos lá agora fazer todo o nosso setup aqui no teste do Insert. Na verdade, o Create Cached Member, né? Então, a gente vai tirar todos os classes. Então, vamos lá. Create Cached Member Test. Ok.

**[03:14]** Vamos lá, Create Cached Member Test Fixture. Então, vamos lá também. Ok. Create Cached Member. Create Cached Member Test Fixture. Test Fixture. Ok. Vou remover todos aqui. E a nossa Fixture, a gente já pode até colocar aqui, né? A gente já sabe que ela vai herdar da nossa Fixture Base, né? Que é a Cached Member Use Cases Base Fixture. Isso mesmo, esse cara aqui.

**[04:00]** A gente vai herdar. Certinho. Aqui também. Posso falar que ela vai ser public mesmo? Opa. Public, beleza. E aí eu crio, né, a nossa Fixture Collection. Então, eu vou fazer aqui. Eu coloquei esse cara. Ele está aí falando porque esse cara eu acho que eu não coloquei como sendo public. Ok, resolvido então. E aqui a gente cria um Public Class. Create Cached Member Test Fixture Collection. Que vai herdar do nosso I. Aqui. E Collection. Fixture.

**[04:48]** Que vai receber aqui. Esse cara. Ok. E aqui a gente marca ela, né, como sendo uma Collection Definition. Name of. O nosso. Create Cached Member Test Fixture. Ok, então até aqui tudo certinho. É tudo o que a gente precisa por aqui. Vamos voltar aqui no nosso Create Cached Member Test, né, fazer o setup desse cara. Bom, ok. Create Cached Member Test. Aqui tudo certinho. A gente vai só marcar aqui a Collection, né, que ele vai pegar. Collection. E eu pego a Name of.

**[05:36]** Ok. Trago aqui o XUnit, né. Eu reparto no XUnit. E aqui eu já sei que eu vou ter um Private. Read Only. Que vai ser o nosso Create Cached Member Test Fixture. Esse é um fixture. Ok. E aí eu vou ter um construtor aqui, né. Também que já vai trazer a nossa fixture. Já vai injetar ela aqui. Belezinha até aqui. É isso mesmo então. Bom, agora então a gente parte aí para escrever os nossos testes, né. Mas bom, para a aula não ficar muito grande também. E também para a gente ter uma aula focada no primeiro teste. Nessa aula aqui a gente vai só fazer o setup. Que a gente fez até aqui, né. A gente fez o setup do... Vamos puxar aqui. A gente fez o com, ok. A gente fez o Create Cached Member Test e o Create Cached Member Test Fixture.

**[06:21]** Só para melhorar um pouco mais o setup. O nosso Cached Member Use Case Base Fixture. Já vamos preencher ele aqui, né. Vamos trazer uns carinhas aqui para ele. Então o que eu farei? Eu vou até pegar aqui o nosso próprio carinha aqui do repositório. Que a gente fez, né. O nosso teste do repositório, o Cached Member. E a gente tem aqui o nosso Cached Member Test Fixture, né. A gente usou algumas coisinhas aqui. Vamos pegar aqui já. GetExampleCachedMember é um cara que com certeza eu vou precisar. GetBirdName, GetRandomMemberType. Também GetExampleCachedMemberList é um cara que eu vou precisar. BuyNames ou CloneOrder são caras que eu ainda não vou precisar. Mas que mais pra frente eu vou acabar precisando. Então eu já vou trazer esses carinhas todos aqui pra gente.

**[07:07]** Então Ctrl-C nesse cara. E já vou colocar aqui no nosso Base, na verdade no nosso Base do Cached Member. Então eu já vou colocar aqui. São carinhas que a gente vai acabar precisando aí no decorrer. Vou só trazer aqui todos os imports. Vamos ver. Ok. Esse Domain aqui acho que ele não vai conseguir encontrar, né. Mas beleza. A gente vem aqui e traz manualmente. Domain igual CodeFlix, Repelig. E aqui a gente vai cair pro Domain.Ent. Beleza, agora...

**[07:52]** Ah tá. Na verdade esse nome ficou muito esquisito aqui. DomainEnt que belezinha. Aí agora ele achou tudo bonitinho. Bom, perfeito então. Nessa aula é isso. Nessa aula era mais um setup. Aqui pra gente partir pros testes de integração dos nossos Use Cases. E na próxima aula adiante a gente parte de fato ali pra testar os Use Cases. Na verdade por enquanto a gente vai testar o nosso Create Cached Member. Mas depois a gente vai pra cada um dos Use Cases, beleza? Bom, muito obrigado por estar comigo nessa aula. E até a próxima. Abração. Valeu, hein.

---

← [Implementando a busca ordenada](../m13-infra-castmembers/f336-m13-a19-implementando-a-busca-ordenada.md) · [Teste do CreateCastMember simples](../m13-infra-castmembers/f336-m13-a21-teste-do-createcastmember-simples.md) →
