---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 18
titulo: "Atualizar o objeto de valor de media na entidade de vídeo"
duracao: "03:58"
status: transcrita
conteudo_id: 8575
video_id: "d12616ea-2010-4c66-8aab-913e17d69b2e"
temas: []
---

# Atualizar o objeto de valor de media na entidade de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Criar os métodos para setar os objetos de valor na entidade de vídeo](../m23-use-cases-video/f338-m23-a17-criar-os-metodos-para-setar-os-objetos-de-valor.md) · [Refactor o processo de upload de arquivos no caso de uso](../m24-use-cases-refactor/f338-m24-a01-refactor-o-processo-de-upload-de-arquivos-no-caso.md) →

## Transcrição

**[00:00]** Continuando então, o que a gente vai fazer agora? Nós vamos justamente fazer o processo que eu falei, que a gente vai adicionar a mídia já na nossa entidade. Então eu tenho a entidade, então perceba, a gente criou a nossa entidade com informações básicas dela. Aqui tudo ok. Coloca aqui na informação básica. E se por acaso, eventualmente, for informado, coloquei store mídia, deixa eu já corrigir isso que nem mata. Mídia. Beleza, e se por acaso, eventualmente, tenha sido informado o nosso videofile, a gente faz o storage desse vídeo, aí eu tenho um pref, aí eu vou pegar esse pref, aí eu preciso atualizar agora essa informação justamente na nossa entidade, para atrasar justamente essa informação. Então perceba que a gente tem um passo, criei nossa entidade, aí eu deixo mais um passo que é justamente colocar a informação da mídia dessa entidade, a mídia do nosso vídeo, que é o vídeo do vídeo. Então aqui eu vou criar nosso mídia, então mídia, recebe new mídia, que é o nosso bio, objeto de valor, e o que eu preciso passar aqui? Informação obrigatória, então file path, e qual que é o file path? Justamente essa informação aqui.

**[01:10]** O que mais que eu preciso passar? Informação obrigatória, eu preciso passar esse mídia status, que é esse com N1, nesse momento, como a gente ainda não mandou isso lá para o nosso ReptMQ, ou seja, eu disparei o nosso evento, ele ainda vai processar essa informação? Você está processando na verdade? Eu mando aqui o nosso mídia status, que é o nosso N1, e qual é o status que eu mando? Completo? Óbvio que não, ainda vai processar esse cara. Eu vou colocar aqui processando, podia até colocar um processing, aí depois lá no próprio evento, a gente mudaria para processando, enfim, mas eu vou deixar com o processing, lá que está processando, porque, eu podia falar que na verdade, lá que está pendente, aí no nosso próprio evento, ele mudaria o status dessa mídia, diretamente para o banco e etc. Mas isso aqui já está ok, eu já indico que aqui já está acontecendo alguma coisa. Então nós já temos aqui a mídia do vídeo, e agora o que a gente faz?

**[01:56]** Nós temos a nossa entidade, aqui em cima, então agora eu faço entity, set video file, e passo a nossa mídia. Então perceba que eu já atualizei a nossa entidade com essa informação que eu preciso. E uma vez que eu fiz isso, agora o que eu tenho que fazer? Atualizar no banco essa informação. Então para isso eu pego aqui o nosso repositório, então diz repositório, e lá nós já temos um método chamado update mídia, que vai justamente comparar a mídia, ver se tem uma informação nova de mídia, vai ver se é a mídia do vídeo, etc. O código é meio genérico, porque eu vou utilizar esse mesmo mídia, tanto para a mídia que vai ser o vídeo, que é justamente o trailer e o vídeo, e eu vou utilizar esse mídia também para as imagens. Talvez eu possa depois criar um, por exemplo, update mídia. Talvez, faz sentido.

**[02:42]** Beleza. E aqui agora eu passo uma entidade que ela vai estar atualizada. Só isso e nada mais. Ele me devolve essa entidade, eu não preciso dela, porque de certa forma ela já está atualizada aqui para mim. E ok, então com isso a gente tem o nosso processo pronto. E só para finalizar aqui, um passo que eu vou mostrar que é opcional. Esse aqui, a gente coloca no esquerdo. Depois que eu vou ao back, posso verificar se existe. If file, se existir, a gente pode utilizar o nosso transept, não transept, o nosso storage, e deletar esse cara, ou seja, você fez o upload do vídeo, e por algum motivo gerou uma rollback, ou seja, gerou uma exceção aqui e teve que cair no nosso cat. Então eu vou deletar esse arquivo, caso ele exista.

**[03:29]** Perfeito. Fiz isso, ele vai deletar. Então esse aqui é só um bônus. Eu vou deixar comentado, porque depois a gente vai fazer de uma maneira diferente. Mas, perceba que nesse momento a gente cria a entidade, ou seja, cria a nossa mídia, que é o objeto de valor. Espeta esse objeto de valor na nossa entidade de vídeo, atualiza no repositório e despacha o evento. Feito isso, nosso fluxo aqui está ok. Obviamente tem muita coisa para melhorar nesse processo aqui, mas de forma geral está ok.

---

← [Criar os métodos para setar os objetos de valor na entidade de vídeo](../m23-use-cases-video/f338-m23-a17-criar-os-metodos-para-setar-os-objetos-de-valor.md) · [Refactor o processo de upload de arquivos no caso de uso](../m24-use-cases-refactor/f338-m24-a01-refactor-o-processo-de-upload-de-arquivos-no-caso.md) →
