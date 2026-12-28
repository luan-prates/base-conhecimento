---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 23
titulo: "Teste do NotFound com GetCastMember"
duracao: "04:01"
status: transcrita
conteudo_id: 8981
video_id: "6b4740bd-cf26-4300-a4f5-34224204be2d"
temas: []
---

# Teste do NotFound com GetCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do GetCastMember](../m13-infra-castmembers/f336-m13-a22-teste-do-getcastmember.md) · [Teste do DeleteCastMember](../m13-infra-castmembers/f336-m13-a24-teste-do-deletecastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, vamos dar o procedimento aí então, né? Eu fiz aqui o nosso GetCachedMember, agora é só fazer um teste rápido, né? Do lançamento da exception, caso não encontre. Então, o que eu farei? Vou fazer exatamente igual. Gerar aqui. Só que dessa vez eu não vou criar nenhum item na persistência, não vou salvar nenhum e vou fazer aqui um git.newgit Ok? E aqui a gente tem a... bom Ele está reclamando aqui, né? Porque a gente tem que mudar o nome, então vai lá. Vai ser, na verdade, true and not found. True and not found, true and not found, ok.

**[00:47]** E o useCase? Na verdade eu precisava do useCase, deixa eu voltar. Pior que foi excluir o useCase também, né? Excluir todos esses carinhas aqui, menos o useCase que a gente vai precisar. Aqui então, ao invés de true, eu posso arrancar. E aqui então true and not found. True and not found. E aqui também, true and not found. E aqui, realmente, vai ser então o nosso git.newgit Vamos lá. Git.newgit Newgit, belezinha. E aqui, na verdade eu não vou precisar mais desses carinhas, aqui vai ser uma action. var action vai ser igual a executar esse cara.

**[01:37]** Async. Ok. Então o que eu faço aqui? Eu falo que esse cara, essa action aqui action.true .truesAsync vai ser not found exception .withMessage E aí eu falo a mensagem aqui, que eu espero que venha. Que vai ser Ah, e pra mensagem eu vou acabar precisando do id então. Então, na verdade eu vou colocar aqui o var randomGid igual, aí eu pego o nosso git aqui.

**[02:30]** Mas eu acabei fazendo invertido, né? Tem que fazer esse cara antes. Acabei fazendo depois. Já passei pra cima. RandomGid aqui, pego ele então e passo aqui. Belezinha. Aqui é só dar o await, por isso que eu estou reclamando. E aí eu espero que cacheMember e aqui o id do cacheMember, né? Vou só colocar uma sinalzinha na interpolation aqui. randomGid notFound Beleza. E é isso o teste. Vamos ver se vai passar, vamos ver se realmente vai rodar esse teste aqui. program notFound execute Vamos ver.

**[03:29]** Esperar, não sei se ele tá tá me odando. Eu não sei, eu perdi um pouco do lado aqui do nome, eu não sei se ele pegou. Ah, parece que pegou sim. Vai rodar, rodando e passou. E é isso aí, então. Então, realmente também a Xrefrom também está chegando aqui pra gente do lado de fora do UseCase, né? Porque o componente cliente do UseCase está chegando na exception. Então tá belezinha, é o que a gente precisava testar, pelo menos aqui no Get. Então tá ok. Na próxima aula a gente vai pro próximo UseCase, então. Obrigado pela presença e até a próxima aula. Abração. Valeu.

---

← [Teste do GetCastMember](../m13-infra-castmembers/f336-m13-a22-teste-do-getcastmember.md) · [Teste do DeleteCastMember](../m13-infra-castmembers/f336-m13-a24-teste-do-deletecastmember.md) →
