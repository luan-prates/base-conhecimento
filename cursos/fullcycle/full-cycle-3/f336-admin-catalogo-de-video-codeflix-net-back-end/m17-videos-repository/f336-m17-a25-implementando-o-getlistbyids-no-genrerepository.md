---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 25
titulo: "Implementando o GetListByIds no GenreRepository"
duracao: "08:27"
status: transcrita
conteudo_id: 10362
video_id: "c2d5d2bc-f940-4db6-9057-614c15eb8a52"
temas: []
---

# Implementando o GetListByIds no GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o GetListByIds do GenreRepository](../m17-videos-repository/f336-m17-a24-implementando-o-getlistbyids-do-genrerepository.md) · [Implementando o GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a26-implementando-o-getidslistbyids-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E, bom, nessa aula aqui, então, a gente vai fazer o nosso próximo método, o getListById. Voltei para getId, listById, que a gente trazia somente os IDs. Agora a gente vai, de fato, trazer os carinhas inteiros pelos IDs. Então, vamos lá. Vamos criar esse cara aqui, lá no nosso getRepository. Na verdade, é o gênero, né? GêneroRepository. Vamos criar aqui um novo teste. E aí a gente pode duplicar esse cara. Vamos lá. Duplicando esse cara aqui. Belezinha. Vamos colocar esse nome novo aqui. getListByIds e getListByIds.

**[00:48]** E eu acho que no de cima, eu acabei não atualizando o nome aqui. Perdão. Agora sim, atualizado. Vamos lá, então. O que a gente vai precisar? A gente vai, de fato, continuar precisando aqui gerar os nossos 10 gêneros de exemplo. A gente continua precisando salvar eles. Aí a gente cria aqui o XDBContext, o repositório. E, dessa vez, a gente... É, a gente manda ainda o IdsToGet. E aí a gente manda esses três caras aqui. Não precisa desse cara, não. E boa. Vamos lá. O result, agora, a gente tem que pegar o nosso getListByIds. Então, o nosso result, agora, ele vai ter os itens, né? De fato, vai ser uma lista com gêneros, ok?

**[01:35]** E aí a gente, primeiro, aqui... Vamos fazer só o result. ShouldNotBeNull, que é o... Só para encher. Should. But. É, a gente não precisa testar se ele não ser nulo, né? Está tranquilo. Então, ele tem que ter a contagem do IdsToGet. IdsToGet, ok? E aí a gente vai acabar fazendo um for ali, né? Só para passar testando se está trazendo certinho esses caras, né? Vamos ver o que ele fez aqui. ResultToListShould be equivalent to example.generals.list.for. Na verdade, é. Acabarão sendo assim, não, né? A gente vai acabar fazendo um for aqui, então vamos lá. Vamos passar aqui nos IdsToGet.

**[02:22]** A gente já viu que a contagem bateu, então está ok. A gente vai passar nesse carinha aqui. IdsToGet.for. For each. E aí, para cada um, a gente vai fazer o seguinte, né? Vou colocar o id aqui. Esse carinha vai ter bastante coisinha para a gente fazer, né? Primeiro, a gente vai pegar o item de fato, né? Então, vamos ver aqui, var. A gente vai pegar o example. E aí, esse example vai ser igual o nosso... É, example.list, né? Não first or default e pegar esse cara. Na verdade, não first. Pode ser um first or default, sim. Perfeito. E aí, eu vou pegar o result também, né? Result. Result.item.

**[03:07]** E aí, eu vou pegar no result esse cara. E aí, o que eu espero? Eu espero que o example chute.binu e eu espero que o result.item chute.binu. Result.item chute.binu também. E agora, eu vou bater esses dois caras. Eles têm que bater, né? Então, eu vejo aqui se o result.item name should be... Ah, até aqui ele está ok. Vamos ver se ele pega também o... Result.item.id. Aqui, ok. Eu precisava fazer isso, né? id.shouldbe... Vamos ver se ele completa. shouldbe.exampleid. Ok. Vamos ver se ele consegue completar o restante. IsActive tem que ser também. CreatedAt. Vamos ver se ele consegue. Vamos pegar aqui e ver o que mais a gente tem.

**[03:53]** Ou até não tem muito mais que isso, né? Eu acho. Vamos lá. Vamos lá, lá em cima. Tchá, tchá, tchá. ExampleVirginha. fixture.getExampleVirginha. Category.example. Ok. Aí aqui embaixo. Passa um teste rápido. É, acho que era isso mesmo. Aí tem um relacionamento com categorias, mas isso a gente não precisa testar. Não aqui. É ok. E é isso. Então ele vai ter que passar os 3 vizos ali, dos 3 IDs, e fazer todo esse teste aqui e verificar se está tudo certinho. Vamos ver se está acontecendo. getListByIds.

**[04:39]** A gente roda esse cara. E não. Não é o que está acontecendo, o que ele fala. Bom, nós implementamos o exception. É o que a gente esperava. Vamos novamente aqui na categoria. Uma base, na verdade. Um ctrl-c aqui na categoria. E vamos a nossa gema utilizar da mesma maneira. Aqui. Ok. Vou chamar esse cara de gema. E esse carinha aqui também, na verdade. Vai ter que pegar a gema. Ok. AsNoTracking. Está certinho. Esse carinha vai ter que ser async. Beleza. AsNoTracking. var gemaId. Perfeito.

**[05:25]** toListAsync. Perfeito. Esse carinha aqui está falando que a gente pode simplificar. Ah, verdade. O cancellationToken também. Acho que eu não passei aqui. toListAsync. E aí a gente passa o cancellationToken. Será que ele já aceita o cancellationToken? Acho que sim. Deixa eu só ver. Se é isso mesmo que ele está esperando. O cancellationToken. Ok. Só quebrar aqui. E esse carinha aqui? Acho que a gente pode fazer a mesma coisa ali. Isso. Depois fazer isso. Depois isso aqui. E trazer esses carinhas. Perfeito. Vamos ver agora se esse cara vai passar.

**[06:17]** E belezinha. De fato, pegou os IDs que a gente esperava. Agora a gente vai fazer um teste exatamente igual o de cima ali. E se eu passar alguns IDs a mais que eu nem tenha? Ele tem que não me retornar todos. Retornar apenas alguns. Vamos lá. Pega esses caras aqui. Vamos aqui. getListByIds when only three IDs match. Então somente 3 vão dar match. Normalmente igual da outra vez ali. Vou passar uns carinhas aqui meio nada a ver. Vai ser um grid.newGrid outro grid.newGrid E aí a gente pega os IDs aqui que a gente vai manter.

**[07:11]** A gente vai testar se tem que retornar mesmo. Vamos ver esses dois. A gente podia aqui também dar algum tipo de write aqui na lista mas só para ficar mais simples. IDs expected to get. Beleza. Na verdade aqui vai ter que bater agora com IDs expected to get. E aqui também vai ser o IDs expected to get. Ok. Os outros dois realmente é para ele só ignorar. Vamos ver se esse carinha também vai passar. E... Belezinha. Passando. E agora vamos rodar a galera toda aqui do nosso general repositor para ver se não quebramos nada.

**[08:01]** Perfeito. Tudo passou. Belezinha. Bom. Então chegamos ao final de mais uma aula e nessa aula aqui a gente fechou a questão da lista que recebe os IDs e retorna a lista com os agregados ali. Belezinha. Dois gêneros. E... Perfeito. Agora acredito eu ali que na próxima aula a gente já pode estartar então a parte da listagem lá no nosso vídeo repositório. Belezinha. Obrigado por estar comigo mais uma aula e até a próxima. Valeu.

---

← [Implementando o GetListByIds do GenreRepository](../m17-videos-repository/f336-m17-a24-implementando-o-getlistbyids-do-genrerepository.md) · [Implementando o GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a26-implementando-o-getidslistbyids-no.md) →
