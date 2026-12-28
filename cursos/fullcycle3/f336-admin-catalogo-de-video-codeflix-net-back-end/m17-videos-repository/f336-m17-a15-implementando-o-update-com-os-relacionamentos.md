---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 15
titulo: "Implementando o Update com os relacionamentos"
duracao: "16:04"
status: transcrita
conteudo_id: 10352
video_id: "5d0b29e7-8994-463d-960f-8fbc40fd01e8"
temas: []
---

# Implementando o Update com os relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Finalizando o teste do update com os value objects e entidades](../m17-videos-repository/f336-m17-a14-finalizando-o-teste-do-update-com-os-value.md) · [Implementando o Delete simples no repositório](../m17-videos-repository/f336-m17-a16-implementando-o-delete-simples-no-repositorio.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula a gente fechou então o nosso teste ali do update com... Opa! Na verdade é um update, né? Update quantidade de valuables. E agora a gente vai fazer um update com relacionamentos, né? E aí a gente pode voltar aqui no nosso insert com relacionamentos, só pra gente ver como que a gente fez. Insert with relations, aí a gente criou primeiro os relacionamentos, inseriu naquele cara, e depois a gente foi lá e fez o insert dele, né? A diferença é que dessa vez a gente vai fazer um update dele e verificar os relacionamentos ali, ok? Então vamos... A gente pode copiar esse cara aqui, a gente pode startar igual a gente fez no nosso insert. Vamos só colocar aqui.

**[00:48]** Então vamos chamar esse cara de update with relations. Update with relations, ok. Update with relations, beleza. Primeiro a gente pega o dbContext, né? E mais ou menos parecido com o que a gente fez aqui no início, a gente vai precisar de um exemplo vídeo e vai precisar cadastrar ele. Aqui a gente tem um exemplo vídeo, mas a gente vai precisar cadastrar esse cara. Então esse dbContext aqui que a gente tem, lá no final a gente vai adicionar o nosso cara aqui, que vai ser então... É assim, só que eu já estou dando o edge range aqui, né? Esses caras aqui vão ter que ser lá no edge que a gente vai fazer.

**[01:34]** Vamos só preparar aqui então. Então o que eu faria aqui, né? Eu já vou adicionar esse cara, que vai ser dbContext.videos.edge, vou dar o edge async, adiciono o nosso exemplo vídeo. Também posso adicionar todo o restante da galera. Esse cara aqui, eu gerei aqui um cache member de exemplo, né? E aí eu vou adicionar esses caras lá no banco. Esse cara aqui eu vou fazer ele depois, lá embaixo, antes de dar o meu update. Que é o caminho que eu vou inserir os relacionamentos.

**[02:20]** Então cache members eu vou lá adicionar no banco. Categories eu vou gerar junto aqui. Colocar o nosso agregado vai ser embaixo, porque vai ser na hora que a gente estiver atuando ali, né? Eu também vou adicionar esse cara e o gemmas eu vou gerar aqui em cima também. E aqui embaixo eu vou pegar esses caras. Aí gemmas edge async, tá beleza, né? Salvei aqui o nosso vídeo. Gerei ali as entidades relacionadas. Salvei todos, mandei um save change. Ok, salvei o nosso agregado aqui. Salvei ele sem nenhum relacionamento. Deu um save change, então quando ele foi salvo aqui ele não tinha nenhum relacionamento.

**[03:07]** E agora a gente vai adicionar os relacionamentos. Igual a gente fez ali no último, a gente já deve ter o nosso dbContext aqui. A gente acaba usando o mesmo, né? Mas aqui na verdade a gente deveria ter gerado um outro. Vou acabar gerando um novo, né? Vai ser var act dbContext igual a nossa fixture, né? Fixture, ponto. Create dbContext, vou passar true pra manter o que está persistido. E eu vou buscar o nosso agregado aqui primeiro, né? Então vai ser saveCastMember, opa, na verdade saveVideo, vai ser igual.

**[03:56]** E aí a gente dá o dbRect, dbContext, né? Act dbContext, ponto. Videos, ponto. First, e aí a gente seleciona o cara, né? Video.id é igual ao nosso exampleVideo.id. Beleza. Eu quebro aqui só pra ficar fácil aqui de ver. Deixa eu tirar aqui também esse cara. Belezinha. Aí instancia o repositório. Aqui esses carinhas, na verdade eu já vou usar o saveVideo, né? SaveVideo pra adicionar esses caras, saveVideo pra adicionar esses caras, saveVideo pra adicionar esses caras.

**[04:46]** E aí eu vou adicionar esses relacionamentos, né? Ao final eu vou dar um update. Update. Um saveChangesAsync e beleza. E aí no nosso assertion dbContext a gente tem que criar, tem que bater lá nos vídeos, né? E trazer eles. Só que aí, novamente, né? A gente, acho até que nem precisava desse cara, né? Porque a gente não vai... A gente não quer testar esse cara. A gente, na verdade, quer testar se ele inseriu nas classes, né? Um showNotNull aqui só pra gente ver se ele realmente cadastrou. E aí a gente vai bater lá, na verdade, nas entidades relacionadas, né? dbVideCategories e a gente vê se ele cadastrou um relacionamento com esse cara. E aí tem que bater. Enfim, essa parte aqui vai ser exatamente igual, né?

**[05:33]** Ele, ao final, tem que ter cadastrado os relacionamentos. Então vamos ver aqui, né? Vamos rodar esse teste e ver como vai rolar. Run. E boa, né? Não passou aqui o que ele tá falando, né? Poxa, o dbVide era pra conter 3, né? Mas contém 0. E por que contém 0? Porque realmente ele não cadastrou. Se a gente for lá no nosso repositório, a gente não implementou, né? Então agora é a hora de implementar. A gente já fez o read, agora vamos implementar esse cara. Vamos ver esse cara aqui. Então a gente já tem o insert no j. E aí a gente vai fazer com o update, né? Então a gente vai fazer o update.

**[06:18]** Logo aqui na sequência, pode ser antes ou depois do update, a gente vai fazer na sequência, né? Depois que eu fiz o update, eu vou passar e, na verdade, esse cara aqui chama aggregation, né? Então eu vou... Na verdade, é mais fácil eu chamar ele de vídeo, né? Já é um vídeo mesmo, então aqui eu posso chamar de vídeo. Então eu vou passar. E aí a gente vai fazer o update. Então a gente vai fazer o update, né? Depois que eu fiz o update, eu vou passar e, na verdade, esse cara aqui chama aggregation, né? Então eu vou... Já é um vídeo mesmo, então aqui eu posso chamar de vídeo. Vídeo. E mudar aqui pra vídeo também. Vídeo. Beleza. Bom, dei o update. E aí eu vou passar no videocategories ali, né? E pra cada item, eu vou fazer um headrange. Tá certo esse cara aqui? Eu acho que só faltou o nosso facing.

**[07:04]** Belezinha. Acho que é o final aqui, então eu nem preciso mais desse cara. Então, boa. Ele vai passar cadastrando, né? Só que um ponto aí é que os relacionamentos que já existiam, a gente tem que acabar excluindo, né? Porque eu posso ter, enfim, criado outros relacionamentos, etc. Então é melhor que a gente exclua e recrie todos. Então, o que que vai acontecer aqui? A gente vai acabar fazendo o seguinte. Vídeo. Categories. Ponto. Aí aqui, a gente pode... Deixa eu só confirmar como que a gente fez lá no nosso castmember. Na verdade, era o genre, né? O genre que tinha os relacionamentos. Então aqui no genre, no nosso update, no nosso update, a gente pegava esse cara e dava um removeRange, né?

**[07:59]** Então vai ser exatamente isso que a gente vai ter que fazer também. Vai ter que remover os relacionamentos que a gente já tem e cadastrar um dos novos, né? Então vamos lá. O primeiro relacionamento vai ser underline. Vídeos. Categories. Também vai ter o relacionamento underline. Vídeos. Castmembers. E o vídeos. Genre. Vídeos. Genre. Ok. E aí aqui, a gente faz só... Na verdade, relation, né? Relation. Ah, na verdade, a gente precisa dar o mesmo cara, né?

**[08:53]** Isso aqui, na verdade. Aonde o nosso videoID bata com o nosso video.id. Aonde o nosso videoID bata com o nosso video.id. Aqui a mesma coisa. E beleza. E por fim, aqui a gente tem vídeos. Categories. Esse cara acabou sobrando, né? Que eu tava fazendo, mas ok. Vídeos. Categories. Aí select. Ele vai adicionar e vai criar o relacionamento. Então primeiro a gente vai acabar limpando, fazendo um limpo aqui nos relacionamentos. É, vamos deixar aqui direito.

**[09:39]** Fazendo um limpo nos relacionamentos, né? A gente vai fazer o update. Dando search, a gente vai remover os relacionamentos. E vai adicionar os outros. E lembrando que esse cara, ele vai ser enviado pro banco tudo de uma vez, né? Então não vai ter várias conexões rolando com o banco. Vai ter algumas queries sendo executadas, né? Mas na hora que a gente der o saveChanger ele vai enviar tudo de uma vez pro banco. Então vai acabar aqui. Beleza. A gente tem algumas queries, né? É um downside, mas pra gente respeitar certinho a questão dos agregados não serem vinculados diretamente ali com... Sendo N pra N, né? Não ser vinculado diretamente com propriedade de navegação, mas sim com o ID, a gente tem esse downside, mas lembrando que vai ser enviado tudo ao mesmo tempo, então vai ser executado bem rápido ali.

**[10:25]** Vai ser uma conexão só. Não vai ter tanto problema, ok? Não vai ter muito problema, na verdade. Então, beleza. A gente arrancou os relacionamentos que a gente tinha, recriou com as novas configurações, e em tese agora vamos ver se o nosso teste vai passar. Olha lá. Opa. Não era debug não, mas, mas bom, deixa aí o debug. Acho que não vai ter nenhum breakpoint. Opa. Pior que tinha um breakpoint aqui, sim. Deixa eu arrumar... ... É, parece que ele acabou aqui, novamente.

**[11:11]** Vamos ver o que houve aqui. DBVIDEOS CONTAINED 3, BUT FOUND 0. Bom, vamos novamente aqui ver o nosso update, o que aconteceu. Vamos aqui no video repository. Esse aqui é o nosso update. Então, vamos lá. O que a gente fez aqui? A gente deu remove, deu remove, belezinha. Depois disso, a gente veio e deu o add range com relations. Esse relations, a gente pegou categoria ID, vídeo, .id, então ok, categoria e vídeo, né. Aqui também, e aqui também. A gente deu add.

**[11:59]** Depois, a gente foi lá e comitou esse cara. Então, era pra ele, de fato, ser cadastrado. Vamos passar aqui e a gente vai ver certinho o que está rolando. Na verdade, vamos ver aqui também o nosso teste. Vídeo repository teste, porque pode ser que eu acabe dando o update no outro cara, né. Só confirmar aqui. O saved video foi o carinha que... opa. Na verdade é o cara de baixo. Saved video foi o carinha que a gente adicionou de fato. É, mas aqui no update eu acabei atualizando esse cara. Na verdade é o saved video que a gente vai atualizar. Belezinha. E usando o repository. Beleza, então era isso aqui que estava o problema. Vamos lá rodar de novo. Ok, value declaration. The instance of entity type video cannot be tracked because another instance with the same key value for ID is already being tracked.

**[12:55]** Ah, ok. Na verdade eu não deveria ter esses dois caras vivendo ao mesmo tempo aqui. Quando eu trouxe esse video repository aqui, quando eu trouxe esse saved video aqui, a gente ainda tem esse example video vivendo aqui, né. Acho que ele acaba aquele... Esse cara está... Ah, ok. Na verdade vamos fazer o seguinte então. Vou dar o using nesse cara aqui. No nosso primeiro dbContext. E aí aqui dentro eu vou fazer tudo isso aqui que a gente precisa. Usar ele e etc, né.

**[13:45]** Beleza. Aí fora eu crio esse act. E o saved video eu vou colocar lá usando o ID. E aí aqui dentro eu vou lá e pego esse ID. ID igual a example video.id Pegando esse cara a gente usa ele aqui pra retornar o nosso cara. Aí esse saved video aqui. Na verdade esses carinhas todos aqui vão pra fora. Ok.

**[14:37]** Vamos ver. DbContext. Ah, também acabou que foi o dbContext ali, né, que acabou tentando salvar. E não o act dbContext. E esse cara aqui na verdade tem que ser o act dbContext. Poxa, estava com algumas coisinhas trocadas aqui. Vamos lá, vamos ver como que esse cara vai rolar agora. Example video. Aí aqui a gente pode pegar o ID então. Aqui a gente pode pegar o ID.

**[15:23]** Aqui também. E aqui também. E agora vamos ver se vai rolar certinho. E boa, passou realmente. Acho que era aquele dbContext que eu inverti. Mas beleza. Então o update também aí com os nossos relacionamentos. Está rolando bonitinho o nosso repositório. Então show. E o próximo passo então é a gente partir pras outras operações. Pro delete, pro get e assim por diante. Então, perfeito. Obrigadão pessoal que me enviou mais uma aula e até a próxima. Valeu, abração.

---

← [Finalizando o teste do update com os value objects e entidades](../m17-videos-repository/f336-m17-a14-finalizando-o-teste-do-update-com-os-value.md) · [Implementando o Delete simples no repositório](../m17-videos-repository/f336-m17-a16-implementando-o-delete-simples-no-repositorio.md) →
