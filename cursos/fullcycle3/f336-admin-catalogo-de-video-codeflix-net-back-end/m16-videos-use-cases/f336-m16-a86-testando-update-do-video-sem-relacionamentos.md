---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 86
titulo: "Testando update do video sem relacionamentos adicionando relacionamentos"
duracao: "10:24"
status: parcial
conteudo_id: 10157
video_id: "84af2635-13f4-4030-9da3-5bebd27d5df6"
temas: []
---

# Testando update do video sem relacionamentos adicionando relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o caso do id de castmember inválido](../m16-videos-use-cases/f336-m16-a85-testando-o-caso-do-id-de-castmember-invalido.md) · [Testando update do video com relacionamentos alterando os relacionamentos](../m16-videos-use-cases/f336-m16-a87-testando-update-do-video-com-relacionamentos.md) →

## Transcrição

> A legenda da plataforma termina em 08:37 de 10:24. O restante está pendente.

**[00:00]** Opa, fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, explicando aí os nossos próximos testes, o primeiro teste que a gente vai fazer é se o nosso vídeo ali, se ele não tiver nenhum relacionamento e eu passei em um payload que tem relacionamentos pra ele quero confirmar que ele criou o relacionamento, esse é o nosso primeiro teste. Claro, a gente já fez basicamente aquilo que a gente fez, já está testando isso também mas agora a gente vai fazer um teste um pouco mais específico, bem específico pra testar isso. Então a gente vai fazer esse, e nesse teste a gente vai pegar todos, tanto categoria, cash member e também o nosso gênero e testar todos de uma vez. Depois na próxima aula, um outro teste que a gente fará vai ser o seguinte se eu já tenho relacionamentos em todos os relacionamentos ali, eu já tenho itens e eu passo itens diferentes, eu quero que substitua, eu quero que o relacionamento antigo não exista mais e que o novo seja ok.

**[00:54]** E um outro teste que a gente vai fazer é se eu já tenho relacionamentos mas eu passo o payload com listas vazias, eu quero que substitua pelos novos relacionamentos. São esses três testes focados em ver o comportamento de, poxa, se eu já tenho um relacionamento e passo um novo, se eu não tenho um relacionamento e passo um novo também e se eu já tenho e passo zerado os novos relacionamentos. A gente vai fazer aí nas próximas aulas esses testes, mas vai ser coisa rápida a gente pode até aproveitar os testes que a gente já tem. Por exemplo, updateVideoThrows, não vai ser o throws, updateVideoThrows, vamos pegar um aqui que a gente tem que não tenha o throws. UpdateVideoWithCastMember, withGeneralId, vamos fazer esse. Vou pegar esse cara aqui. Vou duplicar ele.

**[01:40]** UpdateVideoWithoutRelations, withRelations. Vou atualizar um vídeo que não tinha relacionamentos com relacionamentos. Então, beleza, vou pegar um exemplo do vídeo. Aí eu vou gerar aqui um examplesGeneralsId. Pra ficar legal, eu vou gerar diferente pra cada um, pra não ter confusão. Então, vai ser o GeneralsId. Aí eu também vou gerar o examplesCastMembersId. Também vou pegar um outro aqui, que é o Categories.

**[02:25]** Então, vamos lá. Vou pegar esse cara. ExamplesCategoriesId. Ok. Então, vou gerar esses id, esses randômicos aí. É 5, cada um. Na verdade, de 1 a 5. Randômico mesmo. Então, aqui eu vou pegar o nosso examplesVideoId. E aqui, vamos colocar aqui o GeneralsId. Aqui vai ser o examplesGeneralsId. Aqui vai ser o CategoriesId. CategoriesId. ExamplesCategoriesId. Opa. Só colocar aqui o camelCase certinho. CategoriesId.

**[03:12]** E o próximo é o GeneralsCategoryCastMember. CastMemberId. Vai ser o examplesCastMembersId. Beleza, passamos todos os relacionamentos aí. E vamos confirmar que o nosso examplesVideoId vai vir com esse relacionamento mesmo. Aqui, ele vai pegar somente o que é básico. A gente tem um outro aqui que pegará com relacionamentos, que é esse aqui, que é o WithAllProperties. Que ele já vai gerar com relacionamentos também. Nos próximos aí, a gente usa esse cara. Mas, por enquanto, a gente vai usar somente esse aqui, que ele gera sem relacionamentos. Então, ok. Aí, o vídeoRepositorySetup. Belezinha, vai retornar o vídeo que não tem relacionamentos. Aí, o GeneralRepositorySetup.

**[03:57]** Vai trazer o Generals ali. Vamos também fazer o nosso CastMembersRepositorySetup. E aí, getListById, mesma coisa. idList, idListCount. Aqui vai ser o exampleCastMembersId. Ok. Mesma coisa aqui, exampleCastMembersId. E aí, por fim, a gente retorna o nosso exampleCastMembers. Ok. Fazer a mesma coisa para o nosso Category. Vamos lá. CategoryRepository. Beleza. Tem que bater o list de IDs com exampleCategories. Examples. CategoryIds.

**[04:42]** Beleza. Aqui embaixo também. E aqui, a gente retorna ele. Ok. Então, vai retornar todos esses caras. O nosso VideoOutput aqui. A gente vai chamar ele. E no final, a gente vai ver se chamou todo mundo. Aqui tem que chamar também o nosso General, o nosso CategoryRepository e também o nosso CastMembersRepository. CastMembersRepository. Ok. Teve o VideoRepository. A gente vai verificar se ele chamou o Update. E aí, a gente vai precisar também fazer igual a gente fez aqui com esse carinha. Deixa eu só ver onde está terminando aqui. Esse cara é o parênteses de cima. General. É.

**[05:30]** Acabou que aqui eu acho que ficou um pouco errado. O parênteses... Na verdade, esse parênteses era para fechar aqui e o outro era para fechar aqui. De qualquer forma, vai dar certo ali o check ali. Mas depois dessa aula, eu vou só fazer um double check e um fix nos outros. Porque se eu deixar os dois, também vai dar certo. Mas o ideal é que sejam diferentes. Essa verificação aqui e essa de baixo. O ideal é que elas sejam diferentes. Sejam duas a parte. Então, daqui para baixo mesmo que eu pego. Eu vou só fazer novamente um E aqui. E agora eu vou precisar... Primeiro Category e depois CastMember. Então, vamos lá. Primeiro Category aqui. Categories.

**[06:15]** All. E aí a gente pode pôr... Vamos pôr só a ID aqui mesmo. Example. Categories. Opa. ExampleCategories.ID contém ID. Beleza. E vídeos. Categories.Count. Batendo com ExampleCategories.Count. Categories.Count. Opa. Belezinha. E aqui também eu vou precisar do vídeo. E aí o CastMembers. CastMembers. Cadê a SignatureChangeEtc? Vou só habilitar aqui que algo desligou. Deixa eu ver se eu fiz certinho aqui. Opa.

**[07:00]** Esse parênteses está a mais. Esse aqui está a mais também. Não, esse aqui está certinho. Beleza. Só ver também se esse aqui ficou uma a mais. Não ficou não. E esse daqui ficou uma a mais aqui. Beleza. Então aqui. Esse aqui não é para fechar não. Então vídeo. Opa. Categories. Vídeo. Na verdade Categories não. Categories já foi. Então aqui é CastMembers. Opa. CastMembers. E aí eu dou all. Aqui eu posto a nossa ID. Example. CastMembers. IDs. Contains.

**[07:45]** Aquele ID ali. Ok. Então eu verifico se o nosso CastMembers. Se é contado embaixo também. Example. Genre. IDs. Count. Na verdade é. Example. CastMembers. IDs. Count. Beleza. Então verificando se está batendo tanto se todos os gêneros do vídeo estão contidos ali na nossa listagem de exemplos que a gente passou para o update. Como também se está batendo o número total de itens. E assim a gente consegue ver se realmente está a mesma listagem ali. Perfeito. Aqui eu posso fazer isso aqui. Cancelation token. A gente pode receber qualquer um. Ok. Unchalked works. Verifico se ele foi chamado ao menos uma vez. E no nosso output eu vou verificar também as três listagens. Primeiro Gêneros. Depois Categories. Categories. E aqui eu pego a Categories.

**[08:34]** A Category. Category.

---

← [Testando o caso do id de castmember inválido](../m16-videos-use-cases/f336-m16-a85-testando-o-caso-do-id-de-castmember-invalido.md) · [Testando update do video com relacionamentos alterando os relacionamentos](../m16-videos-use-cases/f336-m16-a87-testando-update-do-video-com-relacionamentos.md) →
