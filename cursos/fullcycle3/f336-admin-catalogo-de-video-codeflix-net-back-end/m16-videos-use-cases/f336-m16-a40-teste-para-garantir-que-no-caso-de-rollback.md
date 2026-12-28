---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 40
titulo: "Teste para garantir que no caso de rollback apague apenas arquivos enviados no momento"
duracao: "12:22"
status: transcrita
conteudo_id: 9977
video_id: "71fb5ef8-3d61-4af0-b2c8-946b4b14621d"
temas: []
---

# Teste para garantir que no caso de rollback apague apenas arquivos enviados no momento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando a limpeza do storage em caso de erro](../m16-videos-use-cases/f336-m16-a39-implementando-a-limpeza-do-storage-em-caso-de-erro.md) · [Setup para os testes do use case DeleteVideo](../m16-videos-use-cases/f336-m16-a41-setup-para-os-testes-do-use-case-deletevideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E conforme a gente falou na última aula, nessa aula aqui a gente vai fazer apenas um teste pra garantir que se der um erro aqui ou aqui, ele chame e execute esses dois caras e limpe os dois caras, ok? E inclusive, também, a gente poderia fazer um teste que se eu passo apenas um desses caras, ele não limpe o outro. E se eu passo apenas o outro, ele não limpa aquele, né? Só pra gente garantir que a gente não vai remover nada que já esteja ali. Mas vamos focar primeiro no teste que se der um erro aqui, vai acabar limpando os dois, sendo que a gente passou os dois. Então, bora lá! A gente já tem aqui o teste, que é isso que a gente fez na última aula. Vou pegar esse cara. E aqui, em Upload Error Case, aqui eu vou pôr ClearStory em Commit Error Case.

**[00:55]** Commit Error Case, ok? Que vai ser os erros lá no Commit, não o erro no Upload. Então aqui, eu deixo esse carinha. Em vez de eu fazer isso aqui, eu vou limpar esse cara. E o Story vai retornar certinho em ambos os casos. Então, eu vou colocar esses dois. E esse cara eu vou pegar, esse é o vídeo, esse é o trailer. Então, quando vier o TrailerFileName, eu retorno o TrailerStoryPath. Então, até aqui tudo certo. Vai rodar certinho. Bom, aqui, something went wrong with Commit. E quem vai dar esse erro no Commit vai ser o nosso UnityOffwork.

**[01:43]** Então, Setup. Aí, a gente faz o quê? X, né? X.Commit. Com qualquer, né? Each. E vem qualquer Cancellation Token. Qualquer Cancellation Token. Ele vai jogar uma exception. ChoseAsync. New. Exception. E essa exception vai ter esse nome aqui, né? Something went wrong with the Commit. Opa! Vamos voltar aqui. Coloca esse cara. Perfeito, então. Então, agora o Will vai acontecer lá no final, né? E eu preciso verificar o quê?

**[02:28]** Se ele executou esse cara duas vezes e se ele executou esse cara apenas duas vezes. E, as duas vezes, aí eu posso até me aproveitar do cara que a gente já criou aqui. Foi o... é, na verdade, isso. FileNames. Na verdade, agora, né? A gente vai precisar de um FilePathNames. Esse FileNames eu tô usando aqui pra baixo? Tô, né? Então, eu vou precisar de um FilePathNames. Vamos lá. FilePathNames. E aí, eu passo esses dois caras. VideoStoragePath. E o nosso TrailerStoragePath. E aí, lá embaixo, eu vou testar se ele bateu com os textos, né? Aqui, ao invés de eu testar direto, eu verifico se o nosso Path.contains esse cara.

**[03:16]** Né? FilePathNames.contains. FileName. Beleza? Aí, depois, eu tenho um StorageServiceMockVerify. Beleza? Verifico se ele chamou duas vezes. Se ele chamou duas vezes com esses caras. O Upload também. Eu verifico se ele chamou o Upload duas vezes. E se ele chamou lá o nosso RepoService certinho, conforme a gente havia colocado ali. Então, é isso o teste, né? Ele precisa executar esses caras duas vezes aqui. Então, vamos lá. Vamos executar aqui. Ver se realmente é o que tá executando, é o que tá acontecendo. Tchã, tchã, tchã. Bom, perfeito.

**[04:02]** Passou aqui realmente, né? E agora, a gente vai fazer um teste, né? Somente de um arquivo, né? Pra gente garantir. ClearStorage. De um arquivo apenas, né? Quando realmente for somente um arquivo que eu passar. Clear. Clear only one file in storage in commit error cases. Isso. Commit error cases, né? Clear only one file in storage in commit error cases. If provided only one file.

**[04:47]** É, como é o grandinho, mas melhor ficar grande, né? E que dê pra entender, né? Limpar somente um arquivo, né? No storage, né? No caso de erro no commit. Se foi, né? Providenciado aí. Se foi, na verdade, né? A... Proviso, eu posso ter a mesma palavra? Se foi fornecido, né? Se foi fornecido somente um arquivo. Então, limpar somente um arquivo se foi fornecido apenas um arquivo. Então, pra isso, eu vou pegar o nosso input. Valid input. E vou criar um carinha nele aqui. Vai ser o seguinte. Eu vou criar um booleano. Que vai ser... With English. Na verdade, with... With video file. Vai ser true.

**[05:34]** E um booleano. With... Tracer... File. Que também vai ser true. Ok? Então, aqui, o que eu farei vai ser o seguinte. Se... With video file for true. Eu esqueci o O, né? With... Video file for true. Retorna esse cara. Se o contrário, retorna o NULL. Perder aqui. É a mesma coisa que o cara de baixo. É só confirmar se esse cara de baixo, ele é o trailer. Isso. Então, de baixo aqui. Se vier um with trailer file. Aí, vai retornar esse cara.

**[06:21]** Caso contrário, vai retornar NULL. Ok? Só pra gente puxar um arquivo apenas ali. Então, eu volto lá no nosso ProMediaTest. Esse teste aqui. O vídeo já passei, né? E eu vou falar pra ele, ó. With... With trailer file. FALSE. Não vai ter, né? Trailer file. E o meu vídeo que veio. Eu vou até fazer aqui, ó. Vídeo.updateTrailer. UpdateTrailer. Porque eu quero que ele tenha, de fato, aqui, né? E aí, eu vou fazer minha fixture. Fixture.get. Valid. MediaFileInput.

**[07:07]** Não, eu queria um valid name. Vamos ver se ele tem alguma coisa. GetValidVideo. Isso. GetValidVideo. Esse GetValidVideo. Ah, tá. Na verdade. Esse é GetValid. Duration. ImageFile. ImagePath. MediaFileInput. Media, não é MediaPath. Isso. GetValidMediaPath. Ok. Só pra gente fazer. Que a gente tem, já. Ambos, né? Tanto o trailer quanto o vídeo. UpdateMedia. A gente já tem tanto o trailer quanto o vídeo, né? Ali. E a gente quer, em caso de erro, ter que limpar, né? Então, vamos lá. Já tem esses dois. Na verdade, o meu input, ele vai trazer somente o vídeo, né?

**[07:54]** A mídia do vídeo. Porque o trailer não vai trazer. Então, eu quero que ele dê erro. Então, ok. Eu posso até... Na verdade, eu vou deixar igualzinho pra o outro, né? Só que aí, ao final... Eu quero que ele chame somente uma vez. Vamos só executar como está. Só pra ver se ele vai dar erro, né? Quem quer é pra ele dar erro. Porque é pra ele executar apenas uma vez. E os testes aqui, eu estou falando que precisa executar duas. Ó. Na verdade, no reference, né? ObjectReferenceNotSetToInstanceObject. Vamos voltar aqui. Onde foi? Foi aqui. TrailerName. Ah, verdade, né? Eu não tenho trailer, então não vai ter esse cara. TrailerName não vai ter. TrailerStoragePath também não vai ter.

**[08:41]** FileNames. FileNames... É, não precisa também. E FilePathNames não precisa também. Vai que eu vou deixar um agora, né? Então, vou precisar apenas fazer algumas alterações aqui. TrailerFileName. Na verdade, esse cara aqui, eu vou colocar ele pra chamar qualquer um. ItIsAny. Ok. Return. E aí, aqui eu vou pôr o GID mesmo. GID.newGID. Eu acho que o de cima, que é mais específico, ele vai acabar subscrevendo. O string. Não sei se eu preciso colocar depois pra ele subscrever, mas a gente já vê. Ok. E aí, vai dar o erro no nosso commit. Belezinha. E aqui, eu preciso verificar, né? Se esse cara, na verdade...

**[09:28]** X. Igual, igual. O cara que vai bater aqui no nosso StorageMop do upload é o nosso File... Na verdade... VideoFileName. Ok. Opa. VideoFileName. E aí, né? Claro que aqui ele vai ser executado apenas uma vez, então. Uma vez. E aí, eu verifico se o delete também. Se o delete também vai ser executado apenas uma vez. FileName. Igual, igual. VideoStoragePack. Também vai ser executado apenas uma vez. E eu verifico se o meu Storage, de fato, vai ser executado apenas uma vez.

**[10:15]** E também tenho que verificar se o meu upload, de fato, vai ser executado apenas uma vez também. Esse upload aqui com isN... Ok. E vamos ver, então. Opa, não passou, porque ele reclamou. Esperava que fosse executado uma vez, mas não foi executado nenhuma vez o nosso delete. Com esse file aqui. Vamos ver se aqui no nosso... Ah, talvez aconteceu que ele não subscreveu. Deixa eu tentar subscrever assim. Colocando depois.

**[11:02]** Para ver se ele subscreve. Ok. Qualquer coisa a gente faz uma negativa aqui no de cima, né? Mas vamos ver. Acabou não. Esperava duas vezes, mas foi só uma. Ah, tá, o delete. Esperava que executasse duas, mas foi só uma. Tá certo. Eu acho que eu que acabei não colocando uma, né? Que bom, é para executar o delete só uma vez mesmo. Somente com um vídeo, né? O trailer é para deixar lá. Vamos executar novamente, ver se deu certinho. E perfeito. Redondo. Então, a gente já viu que ele está deletando, né?

**[11:48]** Está removendo, limpando o storage. E está limpando o storage especialmente para o que a gente mandou, né? Para evitar aquele limpe storage de algo que a gente mandou antes. Que não precisava limpar, né? Já estava ok. Bom, perfeito então. Mais uma aula concluída aí. E mais um use case concluído, né? O nosso upload mídia já está ok. Então, a hora que a gente vai usar o create video para salvar as informações. E o upload mídia para enviar as mídias ali também. A hora lá no front, quando for criar o vídeo, vai usar esses dois endpoints. E perfeito. Na próxima aula a gente parte para o próximo use case e vamos que vamos. Obrigadão pela presença e até a próxima aula. Valeu!

---

← [Implementando a limpeza do storage em caso de erro](../m16-videos-use-cases/f336-m16-a39-implementando-a-limpeza-do-storage-em-caso-de-erro.md) · [Setup para os testes do use case DeleteVideo](../m16-videos-use-cases/f336-m16-a41-setup-para-os-testes-do-use-case-deletevideo.md) →
