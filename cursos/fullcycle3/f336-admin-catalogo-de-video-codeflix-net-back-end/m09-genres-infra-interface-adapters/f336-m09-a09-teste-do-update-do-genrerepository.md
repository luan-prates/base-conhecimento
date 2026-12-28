---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 9
titulo: "Teste do update do GenreRepository"
duracao: "10:14"
status: transcrita
conteudo_id: 8478
video_id: "b53af479-0da9-4aff-983d-765df5e91f16"
temas: []
---

# Teste do update do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando o delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a08-implementando-o-delete-do-genrerepository.md) · [Implementando o update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a10-implementando-o-update-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vinda a mais uma aula. Nesta aula aqui a gente vai dar seguimento aos nossos testes integrados do Genre Repository. E bom, aqui então a gente vai seguir com o nosso novo teste, que vai ser o Update. A gente já fez o Delete, a gente já fez também o Get, a gente já fez o Insert e agora a gente vai para o Update. No Update eu vou pegar igual o Get, porque eu preciso que já tenha aquele cara lá. Então eu vou pegar igual o Get aqui. Vou só tirar essa linha aqui que está a mais. Ok. Bom, então vamos lá. Esse cara aqui vai ser o Update.

**[00:47]** Update. Beleza. Update. Certo. Ok, DB Context. Fixer, Create DB Context. Fixer, Get Example. Ok, vou gerar algumas categorias. Vou adicionar as categorias. Vou adicionar as categorias ao DB Context. Vou adicionar o Genre ao DB Context. Vou adicionar os relacionamentos. Ok, eu preciso. DB Context, Save Changes. Certo. Genre Repository. E aí cria aqui o Genre Repository. Beleza, até aqui. Então após a criação do Genre Repository, eu vou precisar desses dados novos. Então o que eu vou fazer aqui. Na verdade, aqui o Update vai receber o próprio Genre.

**[01:33]** Se a gente for lá na definição dele. F12. Nosso Update, ele já está aqui. Ele recebe o próprio Genre. Então, aqui no nosso teste. Se eu voltar aqui. A gente vai precisar dar o Update e passar o próprio Genre. Update. Ok. Passar o próprio Genre que a gente vai alterar aqui. Bom, esse Genre que eu tenho aqui. É o nosso Example Genre. Example Genre. Vou dar um Update nele, para atualizar o nome. Update. E aí o Update que eu darei aqui nele vai para um novo nome.

**[02:21]** Que eu vou pegar na Fixture. Fixture.GetValidGenreName. Isso. GenreName. Também vou alterar o estado dele. ExampleGenre.Activate. Vai depender do estado que ele está agora. If. ExampleGenre.IsActive. Então, eu vou desativá-lo. ExampleGenre.Deactivate. Ok. Agora, caso contrário, caso ele esteja inativo. Se ele não esteja ativo. Eu vou ativá-lo. Então.

**[03:07]** ExampleGenre.Activate. Ok. Ele vai ativar caso ele esteja desativado. Belezinha até aqui. ExampleGenre.IsActive. ExampleGenre.Deactivate. Caso contrário, ExampleGenre.Activate. Beleza. Esse Update aqui, na verdade, eu vou exibir o Example Genre. Eu não vou mexer nas relações por enquanto. Eu vou mexer somente no nome. E ativando ou desativando aqui. Nas relações eu não mexo. Belezinha. Inclusive, isso aqui já é parte do Act. Eu estou atualizando ele. Esse aqui já vai ser parte do Act. Ok. Update.ExampleGenre. O que ele está reclamando? Cannot assign void to this type. Ah, é verdade.

**[03:53]** Aqui ele não tem o Return. Beleza. Aqui eu vou só dar o Update. Então, certinho. Vou até quebrar isso aqui para ficar mais... Na verdade, eu quebrei errado aqui. Ok. Então, aqui no meu... Onde eu estou agindo, no meu Act. São esses carinhas aqui. Eu vou atualizar o nome para um novo nome. Se ele estiver inativo, eu vou ativar. Se já estiver ativo, eu vou desativar. Beleza. Bom, só para ficar... Aqui ficou um pouco ainda. Acho que assim vai ficar mais fácil. Na verdade, vai acabar quebrando aqui. Vai ficar mais fácil de ver mesmo. Eu dou o Update. Ok. E aí, ao final aqui... Eu vou fazer isso. Na verdade, GenreFromRepository vai virar GenreFromDB. Deixa eu só trazer ele para cá. Vou fazer um New Genre aqui.

**[04:43]** Ah, eu acho que ele já entendeu o que eu estou fazendo. Então, eu vou tentar dar uma RR só para ver se eu consigo mudar. GenreFromDB. Ufa. Beleza. E o GenreFromDB, a gente vai precisar de um novo. Caso é um var assertContext vai ser igual a nossa fixture.get tbContext Não é mesmo? fixture.create tbContext Aqui eu coloquei true, que é para não zerar tudo. Aparentemente, a gente vai fazer aqui também. true para não zerar. Beleza. E o GenreFromDB vai ser o nosso assert tbContext .

**[05:35]** Genres . findAsync Pode ser um findAsync mesmo. E aqui eu passo o nosso id, que vai ser o exemplo do Genre. exemplo do Genre.id . E aqui ele vai encontrar o GenreFromDB. GenreFromDB may be null here. Pode ser nulo, mas na verdade should not be null. Aqui realmente ele pode ser nulo. May be null here, mas é justamente o teste que eu estou testando.

**[06:21]** Por que que ele está... May be null here. Ok. Bom, é isso mesmo. Ele pode ser nulo aqui então, por isso eu estou testando. GenreFromDB should not be null. Ok. Estou testando se ele não vai ser nulo. Mas o erro que ele está dando... Ah, na verdade é o ponto e vírgula, né? E lá. Sente. Ponto e vírgula aí. Beleza. Ah, ok. Achei que era aquele aviso de erro. Poxa, pode ser nulo, mas realmente ela pode ser nulo. Ok. Aqui eu vou ver se o passo nenhum mudou. Se o isActive também, né? Se o createdGet se manteve. É, na verdade eu vou continuar testando tudo aqui. isActive é o novo isActive que eu passei. O novo nome. E o categories. GenreFromDB categories should. Na verdade, esse carinha aqui, como ele veio do context direto, ele não tem os categories, né?

**[07:11]** Eu vou ter que fazer um teste novamente aqui das categories dele. Por que? Esse carinha tinha categories porque no teste do get, né? Ele veio do repositório. No repositório eu já coloquei os categories ali. Então, eu vou aproveitar ainda o meu assertContext e pegar as categorias que estão aqui. Então, ele fez GenreFromDB categories var categories e ele verifica lá em cima, né? Então, eu vou pegar as categorias aqui. Na verdade, eu vou pegar primeiro as relações e depois eu pego as categorias. Vamos lá, então. Vai ser, então, o nosso GenreFromDB Ah, na verdade, o nosso insert, a gente fez algo parecido, né? Logo ao final do insert, a gente verificou ali se ele inseriu o belezinha.

**[07:59]** Vamos ver aqui. Eu busquei aqui também as... Tudo belezinha. Na verdade, eu vou pegar eu acho que aqui vai ser exatamente o que a gente precisa no nosso assert aqui. Vamos lá. Vou trazer esse carinha pra cá. var assetsDBContext Beleza. DBGeneral itemAssertsDBContext GeneralsFindAsync. Procuro pelo id. DBGeneralsShouldNotBeNull Name. Tem que bater com o name lá de cima. Executive. Tem que bater com o executive. CreatedAt. Tem que bater com o createdAt. GenreCategories Relations. É aqui que eu pego as relações e Relations tem que ter o mesmo número das relações aqui em cima. Então, eu pego pra cada uma e verifico se cada uma dessas...

**[08:49]** Na verdade, eu pego a que eu espero, que o id bata com o relation categoria id. Na verdade, eu acho que esse cara aqui categoria id, eu peguei do exemplo. Pra cada um existe e não pode ser nulo. Isso. Eu passo na minha lista verificando se está batendo, se é o id do carinha que veio aqui no relations. E bom, é isso então. O nosso primeiro teste está aí. O teste do UpdateGeneral. Deixa eu só puxar ele aqui. IntegrationTests. Beleza. InfraData. UnitOfWorks. GeneralRepository. Vai aparecer aqui o nosso update. Se rodar ele, não vai dar bom. Vai dar do exception, mas vamos lá. Vamos rodar só pra ver o que está rodando. Vamos lá.

**[09:41]** ... E perfeito. Rodou. Não passou. Não passou por quê? NotImplementedException. A gente não implementou ainda. Perfeito. É isso mesmo então. Na próxima aula a gente parte pra implementação do nosso update. E depois a gente faz o update tirando categoria, alterando categoria, zerando as categorias. Também vai ser alguns testes importantes que a gente vai ter que fazer. Beleza? Bom, espero que você tenha gostado dessa aula aí fazendo o teste do nosso update. Na próxima aula a gente vai fazer a implementação e vamos que vamos. Obrigadão pela presença e até a próxima aula. Abraços. Valeu.

---

← [Implementando o delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a08-implementando-o-delete-do-genrerepository.md) · [Implementando o update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a10-implementando-o-update-do-genrerepository.md) →
