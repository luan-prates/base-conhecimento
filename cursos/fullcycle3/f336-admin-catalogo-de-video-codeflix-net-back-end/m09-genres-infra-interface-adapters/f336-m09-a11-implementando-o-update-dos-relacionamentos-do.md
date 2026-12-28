---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 11
titulo: "Implementando o update dos relacionamentos do GenreRepository"
duracao: "09:28"
status: transcrita
conteudo_id: 8480
video_id: "b8e0fcdd-b109-4a92-aaf8-59af583229ab"
temas: []
---

# Implementando o update dos relacionamentos do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando o update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a10-implementando-o-update-do-genrerepository.md) · [Primeiro teste de Search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a12-primeiro-teste-de-search-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E vamos prosseguir aí então com o update ainda, né? Só que agora a gente vai fazer um update com a... dando update também nas relações ali com as categorias, né? Eu vou copiar esse update que a gente já tem aqui. Update. E eu vou chamar ele de Update Removing Relations. Ele vai ser removendo todos os relacionamentos com categorias, ok? Aqui então, na hora que eu estiver aqui dando update, eu vou fazer o update igual a gente fez. Porém, antes de salvar, eu vou fazer outro ExampleGenera.RemoveAllCategories pra ele zerar todo relacionamento que ele tiver.

**[00:51]** E então eu dou um update. E eu espero que ao final aqui então, já que eu removi todos, quando eu pegar os relacionamentos aqui, eu espero que esse caixa esteja zerado, porque eu removi todos, né? Posso até fazer aqui. ExampleGenera, na verdade. ExampleGenera.Categories.Count, ok? E aqui, bom, nem vou utilizar porque eu não quero. É pra ter zero aqui. Na verdade, eu vou até pra garantir. Vou com um zero aqui. É pra ter zero, ok? Vamos aqui no teste. Vamos rodar esse teste pra ver. Ah, na verdade eu tenho que mudar o nome dele, né? Update.RemoveRelations. Ah, Relations tá bom, né? Será pra gente entender. Então vamos lá.

**[01:38]** Teste Explorer aqui. E vamos rodar esse cara. Bom, vamos lá. É pra ele dar erro, né? Porque em tese as relações continuam aí. Aqui. Bom, eu esperava que o Genera.Categories.Relations tivesse zero item, né? Mas ele tem três, ou seja, não mudou nada nas relações. Ok, vamos ver aqui no repositório. O que a gente vai fazer, então, antes de continuarmos, né? Eu vou utilizar o nosso Genera.Categories. E o que eu farei nele vai ser um remove, na verdade, né? Eu vou remover todas as relações já existentes. RemoveRange. E eu vou remover quais, cara? Vai ser exatamente o nosso Genera.Categories.Where.

**[02:25]** Aonde, né? O nosso Genera.Categories.Id. Na verdade, Genera.Id, né? Aqui. Genera.Id. For igual ao nosso aggregate. Tá vendo aqui, né? Nosso Genera.Aggregate.Id. Aggregate.Id. Ok. Em tese, isso aqui vai ser o suficiente, né? Para remover os relacionamentos. Ok? Então, em tese, deveria passar, né? Deixa eu só ver aqui. Então, vamos ver se vai passar. Eu vou rodar os dois, na verdade. Vou rodar eles. Vamos lá. E ok.

**[03:10]** Agora, o que a gente fez aí, o novo teste, tá passando, né? Porque tá removendo. Porém, o teste antigo não tá passando. Por quê? Porque o teste antigo esperava... Bom, eu não removi. Então, era para continuar com as categorias. Por que tá removendo? Então, vamos só fazer aí, também, a questão de adicionar novamente as categorias. Vai ser aqui, Genera.Categories.EdgeRange. E aqui, na verdade, eu posso pegar uma boa referência no nosso insert. Esse carinha aqui, que vai ser exatamente igual. Ok. Vamos trazer aqui pra baixo. Ok. Então, Genera.Categories.Accounts. Na verdade, aqui vai ser Aggregates.

**[03:56]** Na verdade, eu vou chamar de Genera, aqui. Mais fácil. Genera. E aqui, também, eu vou ter que pegar a mesma coisa. Genera. E aqui, também, Genera. Ok. Daqui, eu pego as relações. Relation vai ser o meu Genera.Categories.Select. Categoria ID. Ok. E eu crio um novo. Um novo Genera.Categories. Com o meu ID do Genera e ID da categoria. Ok. Criei as relações. E eu dou um await aqui. E aqui, eu já posso pôr um async, então. Async. Então, uma vez que eu coloco o async aqui, eu posso tirar esse carinha daqui. E eu adiciono, de maneira assíncrona, esses relacionamentos ao meu Genera.Categories. E é isso mesmo que eu vou fazer. Se eu tiver acima de um, eu vou lá e acendo novamente.

**[04:43]** Vamos rodar os dois testes aqui para ver se vai estar tudo certinho. E passou. Belezinha. Tudo certo aqui. Bom, vamos fazer um último teste, só para garantir. Eu vou, em vez de remover todas as relações, eu vou substituir por novas relações. Então, aqui em cima, Update Removing Relations. Na verdade, Update Replacing Relations. Replacing Relations. E aqui nesse Categories.List.Example, eu vou criar um novo cara. Vai ser o New Categories.List.Example.

**[05:28]** O Update, na verdade. Update Categories.List.Example. Aqui, eu adiciono, já adiciono esses carinhas aqui, mas eu adiciono os atuais mesmo. O New vai ser os próximos. Então, eu não vou adicionar. Categories.Edge Range. Categories.Example. Aqui também eu vou, também, trazendo, na verdade, carastrar também essas categorias aqui, porque eu estou fazendo agora. OK. Já. E aqui, para cada categoria, passa fazendo o Edge Async, só para as categorias antigas. Então, até aí, tudo certo. O nosso carinha novo, a gente mantém. Ele ainda não precisamos usar ele. A gente vai usar ele na hora que a gente for adicionar. Aqui, eu removi as categorias relacionadas já.

**[06:15]** Então, o que eu vou fazer? Eu vou dar o... Na verdade, eu vou pegar essas categorias aqui que eu criei novas. Update Categories.List.Example. Cadê? Update Categories.List.Example. Vou fazer um For Each nelas. For Each. E aqui vai ser Category. Para cada categoria, eu vou... Na verdade, eu vou adicionar no meu Genre. Cada categoria, eu vou fazer aqui o meu Exemple Genre. Edge Category. E aqui, eu recebo o ID. Então, o BID dela. Vai ser aqui. Category.ID. Ok, então.

**[07:05]** Para cada categoria da minha listagem nova, eu vou adicionar. Olha o carinha que eu vou atualizar agora. Belezinha. Vou adicionar todos. E aí, eu dou um Update. Que ele vai relacionar com essas novas. Então, aqui embaixo, quando eu pego os relacionamentos, é para eles baterem, só que baterem com essas novas. Eu vou, inclusive, pegar o exemplo aqui de cima. Esse daqui. Genre Relations. Ok. Vai ser exatamente aqui. Eu vou pegar os relacionamentos. Ok. O Assertive Context. Genre das categorias. Eu pego eles. Ok. Eu verifico aqui. Tem que bater com a nova lista que eu gerei ali.

**[07:52]** Eu vou até pegar essa lista aqui. Eu vou mudar aqui. Eu gerei com 3 também. Eu vou gerar com 2 dessa vez. Ok. E aí, o Count ali tem que bater. O Count tem que bater. Have Count. Ok. E para cada uma. Genre Categories Relation. Faço um For Each. E verifico se no Category Listed, só que agora é no Update. Category Listed, por exemplo. E perfeito. Vamos ver, então, se esse aqui está passando também. Vamos daqui até aqui. E vamos rodar esse carinha aqui. Opa, não deu certo. Vamos ver aqui o que ele falou.

**[08:38]** Esperava que o Genre Categories tivesse 3, mas foram encontrados 2. Bom, sinal de que no teste a gente escreveu errado. Ali deu certo. É porque aqui eu acabei pegando o Category Listed, que é a lista antiga. Não é a lista nova. A lista nova é o Update. Então, vou pegar aqui e colocar o Update. E agora é para dar certo. Vamos lá. Belezinha, passou todos. Beleza. Então, chegamos ao final do nosso Update do Genre Repository. E na próxima aula a gente parte para a parte de listagem. Que é a parte que é um pouquinho mais complexa, porque tem todos aqueles parâmetros de busca, etc. Vai ser bem legal de fazer.

**[09:23]** Beleza? Espero que você tenha gostado da aula. E até a próxima. Abração. Valeu.

---

← [Implementando o update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a10-implementando-o-update-do-genrerepository.md) · [Primeiro teste de Search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a12-primeiro-teste-de-search-do-genrerepository.md) →
