---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 26
titulo: "Implementando o GetIdsListByIds no castMemberrepository"
duracao: "07:36"
status: transcrita
conteudo_id: 10389
video_id: "30cd23b4-404c-4cab-ab35-05ed9c440d2d"
temas: []
---

# Implementando o GetIdsListByIds no castMemberrepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o GetListByIds no GenreRepository](../m17-videos-repository/f336-m17-a25-implementando-o-getlistbyids-no-genrerepository.md) · [Testando corner cases do GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a27-testando-corner-cases-do-getidslistbyids-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Na última aula eu falei que na próxima a gente ia partir para as consultas, para as discutagens, porém, tem um carinha que a gente ainda não fez aqui no Java, se eu não me engano. Ah não, mentira, o Java é o que a gente fez agora. Lá no Cache Member, tem um carinha que na verdade ainda falta implementar, que é esse aqui, né? Nosso GetIdsListByIds, a gente não colocou ainda esse cara, né? Então, vamos aí partir para fazer ele. Mas claro, né? Vamos lá no teste primeiro, o nosso teste do CacheMembers. Vamos lá no CacheMembers, tchã tchã tchã tchã, aqui nos testes, integration, né? CacheMembers, deixa eu só pegar ele aqui, CacheMembers, CacheMembersImpositorTest, e a gente provavelmente não tem aqui o teste ainda, né? Já era esperado.

**[00:49]** E a gente vai fazer ele. Fazer esse teste, a gente pode pegar um bom exemplo lá no teste que a gente fez do nosso Genra, né? E o carinha que a gente tem lá no CacheMembers é o GetIdsListByIds, né? Então, vamos pegar esse cara aqui também. O último que a gente tem aqui é o GetListByIds, e o GetListByIds, ah, beleza, mas antes a gente vai ter o GetIdsListByIds, beleza, são os dois testes, né? Primeiro a gente pode fazer esse primeiro, GetIdsListByIds, então vamos lá.

**[01:36]** Vou até pegar esse carinha aqui só para a gente usar de exemplo lá. Vamos lá, é o nosso CacheMembers, né? Então aqui, na verdade é CacheMembers, na verdade é CacheMembersPositor, né? E aí, GetIdsListByIds, belezinha, GetIdsListByIds, a gente prepara ali uma range, e aí GetExampleList, GetExampleCacheMembersList, pegar 10 ali, então aqui a gente vai chamar só de GetExampleList, beleza, e aí a gente tem uma range, ok, a gente salva, aí a gente cria um novo ali para o X, cria o repositório, porém aqui, claro, não vai ser o CacheMembers, vai ser o nosso repositório CacheMembers, na verdade, não vai ser o original que a gente já tinha.

**[02:34]** XdbContext, ok, aí a gente pega os ids ali que a gente quer buscar, né? O 2 e o 3, belezinha, bom, perfeito o resultado, né? A gente passa ele ali, então GetIdsListByIds, que é o nosso cara lá que está sem a implementação, na verdade aqui, CacheMembersPositor, né? GetIdsListByIds, belezinha, passando ele, né, a gente vai pegar os caras, passando o CacheMembersToken qualquer também, e a gente verifica, haveCount, né, tem que bater com o count que a gente passou, porque todos estão, e toList, né, should be equivalente to IdsToGet, então ele tem que atornar esses ids mesmo, tem que bater, vamos ver se vai bater, ok, já até tem, ah não, mas aqui é o Entity, Entity, está certinho, vamos ver esse carinha que a gente fez agora, ele está lá no nosso Repository, Repository, CacheMember, beleza, tem um carinha aqui que não vai estar testado, é ele que a gente quer, e isso aqui, vamos rodar, ver como vai ser?

**[03:42]** Boa, não passou, né, não passou por quê? Porque está dando a exception, nós implementarmos a id, e é isso mesmo, né, a gente realmente implementou, bora então para a implementação desse cara, a gente vai lá no nosso CacheMember Repository então, né, e aqui eu tenho que buscar os ids e, né, eu vou inserir os ids e tenho que buscar os ids por ele, eu nem preciso desse cara, né, posso vir aqui, ó, beleza, na verdade eu acabei quebrando aqui a mais, vamos lá, e aí o que eu vou fazer? Ah, é, na verdade o Copilot já gerou um código aqui para a gente, vamos ver se esse cara faz sentido, pegou os CacheMembers, ok, até aí, né, aonde? Os ids, contém aquele id, até aí tudo certo, select apenas o id e passando com a SelectionToken, ok, né, esse cara aqui eu posso já retornar a task direto, né, vou também poder dar o await, ele está reclamando, o que ele está reclamando?

**[04:46]** Crash no TextConvert, ah, System, SystemGuide, Tool, Collection, SystemGuide, ReadOnly, né, acho que no fim, mas ele está com o ToDistOnly, acho que é só dar um AsReadOnly, As, na verdade ele parou, ok, ele está reclamando que esse cara aqui, né, um ReadOnlyListDeGuides, e aqui ele está retornando, na verdade, um, ok, CanalTemplistConvert, Task, ListaDeGuide para TrailingTask, CollectionGeneric, ReadOnlyList, ok, então na hora que eu dou um ToList, na sequência eu deveria poder dar um AsReadOnly, né, ToReadOnly, na verdade talvez eu nem precisaria, mas esse ToList ele retorna uma lista, né, ToListAsync, ah, entendi, na verdade o que eu falei, né, que eu não precisava, na verdade eu vou precisar sim, vou acabar tendo que fazer o await aqui, e aí aqui eu boto o Async esse cara, e, é, ele boa, engraçado, né, porque ele, aqui ele retorna uma Task, agora ele soube, né, alterar, porém se eu faço assim ele não sabe, né, se ele já vai retornar a Task direto ele fica perdido, acho que eu deveria botar aqui então ReadOnlyList,

**[06:26]** ReadOnlyCollection, na verdade, ReadOnlyCollection, não, ReadOnlyList mesmo, ReadOnlyList, se eu fizesse isso talvez ele até conseguiria, Ah, IsThisNerd? Ah, ok, aí eu passo o vídeo aqui, talvez ele conseguiria, né, com esse carinha explicitando, é, mesmo assim não, acho que tem algo a ver com passar para Task, mas então a gente manda Async aqui, dá um await, e aqui também, né, a gente vai pegar esses carinhas aí, a gente pode dar um, dar um AsNoTracking aqui, né, de qualquer forma ele já não vai trackear, porque a gente tem um tracking depois, mas só para ele já desativar o tracking, AsNoTracking, pego aqueles IDs, seleciono, dou um TreeListAsync e retorno, na hora que a gente precisa, é isso que a gente vai ver se vai dar certo aqui, vamos lá, rodar esse carinha, e belezinha, passando o bonitinho que a gente precisava, e na próxima aula a gente faz aquele outro teste, né, passando um item a mais e é para ele retornar somente esses dois, beleza? Bom, obrigado por estar comigo e até a próxima aula, valeu!

---

← [Implementando o GetListByIds no GenreRepository](../m17-videos-repository/f336-m17-a25-implementando-o-getlistbyids-no-genrerepository.md) · [Testando corner cases do GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a27-testando-corner-cases-do-getidslistbyids-no.md) →
