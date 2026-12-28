---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 4
titulo: "Teste do GetGenre do GenreRepository"
duracao: "08:28"
status: transcrita
conteudo_id: 8388
video_id: "25c92956-bcae-4aea-bf2b-209b3398ebcd"
temas: []
---

# Teste do GetGenre do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando o Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a03-implementando-o-insert-do-genrerepository.md) · [Implementando o GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a05-implementando-o-getgenre-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula aqui a gente vai dar para o segmento, né? A nossa implementação aí do nosso General Repository. E vamos começar então o nosso Get, aí, ok? Eu vou aproveitar aqui essa base que a gente já fez, vou dar um ctrl-c nele aqui. E a gente vai fazer o teste do Get, ok? Do Get General. Então, ok, display name, aqui eu ponho Get. Display name vai ser Get também. Ok, ctrl-c reterno do GetDB, crio um database, né? Exemplo General, ainda vou utilizar o Exemplo General. Vou gerar uma categoria de exemplo, três também, igual eu fiz ali no nosso Insert mesmo.

**[00:46]** Vou inserir essas três categorias, na verdade vou adicionar os IDs, né? Vou inserir no nosso DBContext as categorias, ok? Então vou ter o General Repository, New Repository, ok? Na verdade aqui eu já posso cadastrar, né? Eu vou cadastrar o General também, porque nesse teste aqui eu não vou testar o Insert, vou testar o Get, então no Insert eu não tinha cadastrado, mas no Get eu preciso ter cadastrado já. Então, DBContext, ponto, vai ser o nosso General, ponto, Add, vou adicionar esse carinha, Add Async aqui, vou dar um Await, Add Async, ok, Await, e aqui eu adiciono o nosso General.

**[01:37]** Ok, o que ele está reclamando? General Exato Existe, Exemplo General, ok, Exemplo General. E aqui também eu faço um For Each no nosso Exemplo General, Exemplo General, ponto, Categories, Categories, ponto, For Each, vamos só ver se... Ok, acho que não vai ter o For Each, mas eu faço aqui, então For Each, por fora mesmo, For Each, Var, Categories, Id, In, Exemplo General, Categories, para cada uma que eu tiver, eu vou adicionar um carinha novo, na verdade eu vou até abrir aqui um Bob, vou criar uma nova entidade de relacionamento, Relation igual a New Generas Categories, é isso mesmo, só confirmar como a gente chamou, vai estar aqui na Infra Models e Generas Categories, isso, Generas Categories, deixa eu só pegar aqui, Generas Categories, cortar ele aqui, ok, então aqui primeiro o Id da categoria, que é o Category Id que eu trouxe aqui,

**[03:21]** e o segundo carinha é o Id do meu Genera, Exemplo General, na verdade, Exemplo General, ponto, Id. Ok, criei esse carinha, então eu vou no meu DbContext, nos meus Generas Categories, e adiciono esses carinhas também, Add, Async, e adiciono essa relação que eu acabei de criar aqui. Ok, vou dar um Await aqui, só para ele aguardar, e ok, ele vai passar então adicionando também, os relacionamentos que a gente fez. Ok, adicionei o Genera, adicionei os relacionamentos, antes de eu criar o repositório, então eu posso dar um DbContext aqui, Save Changes, Save Changes, ok.

**[04:09]** Já nesse carinha aqui, eu vou até criar um DbContext novo, Pixel, Create DbContext, e vou até criar um novo aqui, DbContext, e vou dar um True, para ele manter o estado que já tinha. Ok, assim, e aqui eu não preciso de Save Changes não, ok, vou dar os Save Changes antes ali, criei o meu General Repository, ok, ok, então agora eu vou dar o Get, na verdade aqui, vou dar o Get, e aí o Get eu vou receber um ID, que vai ser o meu Genera, na verdade, exemplo Genera ID, e a gente criou um novo aqui, criou um novo Contexto, só para evitar qualquer tipo de Get que tenha ficado no outro Contexto, beleza.

**[05:00]** Então ok, aqui a gente deu um Get, passando o nosso Genera ID, esse Get aqui vai retornar um Genera, então eu vou vir aqui, var DbGenera igual ao ID, ok, aqui eu não preciso de Save Changes mais, e depois eu vou verificar o DbGenera, ok, Assert DbContext, é, vou criar um novo DbContext, manter no estado, para fazer as minhas servições, e o DbGenera eu já até tenho ele aqui em cima, então eu não preciso fazer novamente. E aqui eu preciso realmente checar se o DbGenera, o que veio do nosso repositório, na verdade, nem DbGenera, vou chamar ele só de Genera, é só Genera, e aí está o que? Genera from Repository, ok, agora ficou ok.

**[05:53]** Genera from Repository, então eu vou só bater aqui para testar, na verdade, eu nem preciso criar um novo aqui também, porque eu vou testar o que já veio do nosso Genera Repository, então eu verifico se o nome está batendo com o exemplo, as categorias, Assert DbContext, na verdade, eu não preciso DbContext aqui, porque eu já vi, ah tá, só para pegar os relacionamentos, mas nem preciso pegar os relacionamentos, Genera Category Relations should have counts, na verdade, aqui eu preciso verificar somente o que veio, o Genera Repository, Genera Repository, ponto, Categories should have counts, aí as categorias tem que ter o mesmo do exemplo, e 3, ok, aqui também vai ser igual, ponto, Categories, e aí eu vou fazer um for each, e aí já vai ser o id mesmo, ah, na verdade aqui a gente não tem um for each assim, mas eu vou fazer aqui assim, for each var CategoryId em Categories, agora a gente fez ali em cima, e aqui eu vou abrir e fechar, eu boto aqui já, ok, já não vai ser uma função, ok, expectedCategory, ele vai procurar aqui no CategoryId, e eu só preciso verificar se a categoria está batendo com a categoria que já está ali, se a categoria realmente existe ali, e tá tudo certo, vai bater que é 3 e vai procurar as 3 aqui, bom, e é isso então, aí a parte do nosso get,

**[07:33]** pelo menos o teste, é isso mesmo, eu vou só aqui executar a escarinha, só para a gente ver se está rodando bonitinho, vai ser aqui no nosso CategoryIntegration, Infra, GeneralRepository, vai ter um carinha nova aqui o get, vamos rodar, só para ver, tem que rodar, mas não passar, e aí a gente parte para a implementação, mas aí já fica para a próxima aula, beleza, bom, vamos lá, ok, né, aqui ele acabou dando um NotImplementedException, porque realmente a gente implementou a interface ali, mas colocou tudo, jogando exception de NotImplemented, e bom, é isso então, o teste está aí, agora na próxima aula a gente parte para implementar a escarinha e deixar o get no jeito também, beleza, muito obrigado por estar comigo na aula e até a próxima, abração, valeu.

---

← [Implementando o Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a03-implementando-o-insert-do-genrerepository.md) · [Implementando o GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a05-implementando-o-getgenre-do-genrerepository.md) →
