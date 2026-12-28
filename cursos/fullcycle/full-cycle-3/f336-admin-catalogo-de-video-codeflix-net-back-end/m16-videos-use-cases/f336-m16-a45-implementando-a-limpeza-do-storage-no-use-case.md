---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 45
titulo: "Implementando a limpeza do storage no use case DeleteVideo"
duracao: "11:13"
status: transcrita
conteudo_id: 9982
video_id: "38ee9a32-dcab-4c6f-9a2e-2af1e912796d"
temas: []
---

# Implementando a limpeza do storage no use case DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a44-testando-a-limpeza-do-storage-no-use-case.md) · [Testando o caso de exception de not found do video no DeleteVideo](../m16-videos-use-cases/f336-m16-a46-testando-o-caso-de-exception-de-not-found-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E essa aula que a gente vai partir, então, para implementar aquela questão de storage, né? De limpar e também, né, de alterar o ViewConstructor do nosso UseCase e, né, a gente limpar o storage, né, dos vídeos que a gente já falou antes. Então, vamos lá. A gente vai vir aqui. Nosso UseCase está reclamando, né? Que, poxa, o... Na verdade, o teste está reclamando, né, que o UseCase não recebe os três parâmetros. É o que a gente vai fazer. A primeira coisa que a gente vai fazer é adicionar o terceiro parâmetro que é o nosso serviço de storage que a gente criou. Então, vai ser o i storageService, i storageService. E a gente coloca esse cara aqui, i storageService, ok? StorageService, perfeito.

**[00:52]** StorageService vai ser igual ao nosso storageService. É, na verdade, tem que receber ele aqui, né? Vou quebrar aqui também para dar uma lista um pouquinho maior de parâmetros. E, perfeito. StorageService, storageService. Ah, bom. Tendo sequência aqui, então. Bom, dado aqui que ele deletou e comitou, aí a gente atua removendo esses caras, né? E aí, a remoção, a gente faz o seguinte. A gente verifica primeiro, né, se... Vamos quebrar aqui para quebrar alguns blocos aí de raciocínio, digamos assim. A gente vai primeiro verificar se tem ali if video.trailer. Na verdade, se o trailer is not null, então já é que vai ter algo ali.

**[01:42]** Então, ok. Se o trailer is not null, a gente vai lá e chama o service. StorageService.delete. E aí vai ser o video.trailer.filepath. A gente tem ali o encodedFilePath, mas esse cara vai ser quando a gente for trabalhar com os eventos. Porque aí é o Microsoft Machine Coding que cuida lá dos arquivos dele que vai deletar esse cara. Beleza? Então, por enquanto, a gente vai deletar apenas o arquivo bruto, né, que é o filepath. Então, beleza? FilePath aqui, o delete. E preciso passar o nosso conciliation token também. Esse cara vai ser um await aqui, né, porque é assíncrono. E, belezinha. Mesmo caso, faremos aqui para o nosso segundo cara. Se o video.media is not null.

**[02:29]** Se esse cara não é nulo. Opa, is not null. Então, eu vou chamar ali também o nosso StorageService. StorageService.delete. E vai ter esse cara. Video.media.FilePath. E aí a gente passa o conciliation token aqui também. Porque aí quem pede isso aqui, ele vai deletar os dois, né, caso eles existam ali. Vamos ver então se é isso mesmo que vai acontecer. Vem aqui. Ah, acabou ficando com o mesmo nome, né. A gente já altera isso. Mas vamos ver aqui se o delete vai realmente executar bonitinho.

**[03:17]** Deu algum erro? Vamos lá primeiro mudar esse nome, para não esquecer aqui. Ok, mudamos o nome. Mas aqui ele está reclamando, né. Ele está falando isso. DeleteVideoteste. Aqui. Ah, boa, perfeito, né. Também a gente precisava ter criado esse cara aqui. Então, o nosso StorageService, ele vai ter que ser um noque, né, do StorageService. StorageService. Ok. Vamos rodar novamente, ver se agora vai. Na verdade agora é até para ele mudar o nome aqui. Olha aqui no Buildar. A gente mudou ali.

**[04:05]** Mudou o nome e passou. Se passou aqui, né, é porque ele chamou as duas vezes mesmo, né. Então, perfeito. A gente vai apenas criar mais dois carinhas aqui para garantir que ele vai, né. Ele chamou duas vezes, mas eu preciso quando eu tenho só um, ele chame somente uma vez. E quando eu tenho somente o outro também, chame somente uma vez. E quando eu não tenho nenhum, que ele não chame nenhuma vez, né. Então, eu vou só garantir isso aqui. Vou criar um novo teste. Vai ser DeleteVideo. WithOnlyTrailer. And clearStorageOnlyPerTrailer.

**[04:51]** Bom, vou deletar apenas, né. Vou enviar um vídeo que tem apenas o trailer e quero que ele delete apenas o trailer, né. Não execute duas vezes. Então aqui, vou aprender de mídia. Descarre o tiro. Vou somente atualizar o trailer. Já nem preciso desse cara aqui. Aí lá embaixo, na hora que ele chamar, eu quero garantir que ele vai chamar somente, né. FilePath igual, igual. E aí a gente passa o nosso vídeo. Na verdade é vídeoExample, né. VideoExample.trailer.filePath. FilePath. Ok, eu quero que o filePath esteja ali, né. Bom, como eu coloquei aqui, no teste aqui eu posso garantir que tem, porque eu acabei de colocar.

**[05:37]** Ok, e que ele chame uma vez só. E no geral também, eu espero que ele chame uma vez só. Vamos ver se isso mesmo vai acontecer. Se é isso mesmo que a gente está esperando que vai acontecer de fato. Perfeito, chamou uma vez só. Também preciso garantir que se for vídeo, né. Ah, esse cara só tem vídeo. E por que é um teste pequeno, talvez meio louco. Por que a gente está fazendo duas vezes? Porque é importante, né. Porque vai que ele deleta o cara errado ou vai que ele não deleta. Enfim, um vídeo ali tem, dependendo do vídeo, né. Dependendo se é um filme, alguém mandar um filme. A versão original que vem de estúdios tem quase teras, né. Porque é uma qualidade muito, muito alta. Então, a gente tem que testar tudo ali.

**[06:22]** Pelo menos pensando assim, no nosso contexto ali de negócio, que seria uma Netflix. Seria muito ruim deixar lá ou até deletar o errado, né. Então, a gente tem que garantir isso. Então, delete video with only media, né. Para não ficar arredondando. Delete video with only video. With only media and clear storage only for media. Se vier apenas mídia, eu preciso deletar somente a mídia. Então, ok. Aqui eu vou dar o update mídia, na verdade. Update mídia. Que beleza, vai retornar. Vai verificar todos. Verifica se ele chamou delete. Belezinha. Aqui no file path, vai ser o file path da mídia. Mídia. Que beleza. E aqui vai chamar uma vez só.

**[07:08]** Com o file path da mídia. Então, vamos ver se isso aqui também vai acontecer certinho, como a gente espera. Aconteceu, exatamente como a gente espera aqui. E um último teste também. É. Eu quero testar também, né. Se delete video without mídia. Without any mídia. And don't clear storage. Ok. Bom, se não tem nenhuma mídia, não é para impar storage. Eu acho que eu fiz confusão aqui nos nomes acima. Deixa eu ver. Esse cara aqui. Esse cara eu acho que está certinho.

**[07:55]** Esse cara está certinho. Beleza. Só esse último teste aqui então. Bom, se não chama storage, não impa nada. Se meu vídeo não tem nada, né. Então, eu vou arrancar esse cara. Vou fazer o setup aqui do mock. Belezinha. Verifica se ele chamou, né. Deixa aqui as verificações normais que ele já faz. E onde eu for. Beleza. E aí o storage, eu posso apagar esse cara. E eu preciso aqui garantir que ele não chamou, né. Never. Ué, never é anônimo. Sempre me esqueço. Never. Preciso garantir que ele nunca chamou esse cara. Vamos ver aqui se dá para gente... Eu acho que não vai ficar muito legal não, né. Vamos voltar ali. Como está. Perfeito, então. Só para garantir que ele nunca vai chamar esse cara, né. Nos casos de não ter mídia.

**[08:40]** Que é um negócio bem importante também. Para ele não ficar tentando apagar coisa em branco, né. Vai que ele passa... Só o espaço vazio para o delete. E aí deleta tudo. É algo assim. Ou passa uma barra. Ou deleta a pasta, a raiz. Enfim. Só para garantir que ele nem chame o delete. Quando não tiver. E ok. Acho que aí para garantir ali que o nosso delete está rolando. A gente tem o delete com todas as mídias, né. Delete somente com uma. E o delete com nenhuma. Ah, já está faltando um cara aqui, não é. Faltando o nosso delete somente com vídeo. Delete only trailer. Vamos voltar aqui. Esse daqui é o que só tem o trailer. Esse daqui é o que tem os dois. Ih, acho que eu acabei, né. Deu até feito por cima.

**[09:25]** Delete without. Mas bom, vamos só copiar aqui novamente justamente com a mídia. Ok. Delete video with only media. And clear stories only for media. E aqui vai ser então o nosso video update mídia. Que eu apaguei esse cara sem querer, por algum motivo. E eu preciso verificar que o storage ele executou na mídia de fato. Mídia de fato. E que ele chamou somente uma vez. Perfeito. Então aqui é o nosso delete somente para mídia. Ok. Delete somente para o trailer. Ok.

**[10:10]** Delete com todos. Belezinha. E o delete vídeo normal. Ali o primeiro teste a gente tem que se preocupar com o storage, né, só. Mandando dos outros. Então, tudo certinho. Delete without any media. Any media no celular. Any media. E dá um clear storage. Belezinha. Vamos rodar novamente aqui tudo para ver se está tudo ok. Agora a nossa mídia está aqui. Temos somente para mídia, somente para o trailer. Quando não tem nada. E beleza. Tudo passando certinho aqui. Bom, então é a parte de storage dele deleito. A gente fechou. Na próxima aula a gente só vai fazer aquela validação, né. Bom, na hora que der algum ruim, ele tem que dar um exception e não tem que chamar nada, né. E a gente só vai verificar.

**[10:55]** Por exemplo, na hora que ele não encontrar, né, aquele vídeo específico. Espero que ele jogue um exception e não chame nada. É isso que a gente vai verificar. Então, vamos lá. Beleza? Bom, muito obrigado por estar comigo em mais uma aula. Até a próxima. Abração.

---

← [Testando a limpeza do storage no use case DeleteVideo](../m16-videos-use-cases/f336-m16-a44-testando-a-limpeza-do-storage-no-use-case.md) · [Testando o caso de exception de not found do video no DeleteVideo](../m16-videos-use-cases/f336-m16-a46-testando-o-caso-de-exception-de-not-found-do.md) →
