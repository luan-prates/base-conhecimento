---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 9
titulo: "Teste do Update"
duracao: "03:54"
status: transcrita
conteudo_id: 8956
video_id: "592c3675-c4e2-44c5-b6b7-afa5303f20b5"
temas: []
---

# Teste do Update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Implementando o Delete](../m13-infra-castmembers/f336-m13-a08-implementando-o-delete.md) · [Implementando o Update](../m13-infra-castmembers/f336-m13-a10-implementando-o-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai partir para implementar então o nosso update. A gente pode pegar aqui o exemplo que já está aqui no nosso delete, pegar ele como base, né, porque a gente vai precisar de exatamente igual isso que está aqui. A gente vai precisar de uma lista, vai pegar uma lista específica para a gente fazer a alteração, vai fazer a alteração e depois vai checar essa alteração, realmente refletindo a persistência, ok? Então vamos lá. Esse carinha vai chamar o update. Update. Opa! Update. Beleza. A gente chama esse cara de update também. Ok. Recache memory list. Beleza. Uma lista. Aqui a gente vai pegar um item específico. Pegamos esse item específico. Então a gente vai no arrange context. Ok. Salvamos esse cara. Aí vai ter um xdb context. Porém aqui a gente vai precisar de dois carinhas também, né?

**[00:49]** Um var newName, que vai ser igual a nossa fixture, né? Fixture.getValidName. Beleza. E também um var newType. NewType, que vai ser igual a nossa fixture. Fixture.getValidType. Ah, apesar de a gente não ter um getValidType. Então a gente tem um getRandomCacheMemberType. Isso. Ok. Esses carinhas são os que a gente vai usar na hora do action aqui. Então, ok. Viemos até aqui embaixo. Repositório. NewRepositório. CacheMember. Criei um repositório. Aí aqui, então, antes de eu atualizar, né?

**[01:35]** Eu vou fazer o nosso carinha aqui. O cacheMemberExample.update. Pro novo nome e pro novo tipo. Ok? Então eu vou vir aqui e dar um update. Update. Nesse carinha, né? Com o novo nome e com o novo tipo. Vou dar um SaveChanges. Então, no assertion.dbContext dessa vez, em vez de dar um toList, eu vou dar aqui um find, né? Vou dar um first. First certificate. E aqui eu vou passar o que eu estou procurando. RespontoId igual a cacheMemberId. Só para eu buscar o item que está com aquele id no cacheMember.

**[02:23]** Aqui eu vou pôr o nosso cacheMemberDB, né? O cacheMember do database. Ok? Buscando aqui o cacheMember do database, o que eu preciso fazer? Primeiramente, verificar se ele não é NULL. Should.notBeNULL. Ok? Bom, a segunda coisinha que eu preciso fazer aí é fazer o should. Ah, na verdade aqui eu tenho que dar o Outreach, né? É que eu deveria ter dado o Outreach. E aqui também eu posso pegar o tipo dele.

**[03:08]** Bom, o nome primeiro então, já que o Outreach fez o nome primeiro aqui. E depois a gente faz também o tipo. Ok. E aqui a gente já pode confirmar que ele não vai ser NULL, porque a gente fez um assertion de NULL logo acima. Então, ok. Vamos rodar aqui só para a gente ver o que acontece. O nosso update. Só que não vai dar a exception aí, e é realmente o que a gente espera. Ok, deu a exception. A gente vê aqui, notImplementedException. Ok. Então, agora a gente vai partir para, de fato, implementar lá no nosso repositório. Esse carinha aí que é o Update. Beleza? E na próxima aula a gente parte para esse ponto aí. Obrigadão e até a próxima. Valeu!

---

← [Implementando o Delete](../m13-infra-castmembers/f336-m13-a08-implementando-o-delete.md) · [Implementando o Update](../m13-infra-castmembers/f336-m13-a10-implementando-o-update.md) →
