---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 9
titulo: "Validar o retorno do repositório de video"
duracao: "06:58"
status: transcrita
conteudo_id: 8915
video_id: "d34bc3f4-3be6-4a1f-92c8-915e6cbadba2"
temas: []
---

# Validar o retorno do repositório de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Validar que realmente está atualizando a media do video](../m29-medias-do-video/f338-m29-a08-validar-que-realmente-esta-atualizando-a-media-do.md) · [Teste de integração e atualizar o banner do video](../m29-medias-do-video/f338-m29-a10-teste-de-integracao-e-atualizar-o-banner-do-video.md) →

## Transcrição

**[00:00]** Algo que é super importante a gente validar aqui, e não está validando ainda, é exatamente o que o nosso repositório está retornando, por que? Perceba que aqui, na implementação do nosso UpdateMedia, a gente realmente está retornando a entidade, o próprio assinaturador do método garante isso, aqui está ok, tudo certo, mas essa entidade não está completa, ou seja, ela está incoerente com aquilo que eu tenho no banco. Eu posso retornar assim? Posso, mas é interessante retornar com aquilo que eu tenho no banco, se eu retornar assim já vai estar ok, desde que eu considere que o meu banco persistiu os dados exatamente como eu quero. O que eu poderia fazer também, seria uma alternativa, a partir do momento que eu inserir os dados no banco, eu ia lá, pegava essa entidade, os seus dados estão no banco, transformaria isso em entidade e retornaria de acordo com o que está no banco, e aqui no nosso teste de integração aí sim eu garantiria esse comportamento.

**[00:51]** Como a gente faria isso? Aqui ao invés de simplesmente retornar a entidade exatamente como eu recebi, agora eu chamo o nosso método convert, já temos o nosso convert e o Entity, agora eu pego a Entity que está no banco, ou seja, a entidade que está no banco aqui, e retorno os dados. Ao fazer isso aqui, diferente do que eu ia fazer antes, agora, se a gente pegar o nosso response, isso é um updateMedia, eu pego o nosso response, então esse response eu tenho a entidade que está no banco, então vou chamar de EntityDB também. Então se eu fizer isso aqui, EntityDB, e pego, por exemplo, o nosso próprio TriggerFile, isso daqui não pode ser NULL mais, diferente de antes que era NULL, agora não pode ser NULL.

**[01:45]** Se esse aqui está NULL, está errado. Então o que eu vou fazer? Eu vou fazer uma inserção para verificar se realmente retornou o Trigger, então se eu fizer aqui um Disasset, Disasset is not NULL, Disasset is not NULL, Disasset is not NULL. Então esse aqui não pode ser NULL mais, que é o valor default, nesse caso aqui, que no caso vai estar retornando o valor NULL, então esse aqui já vai falhar, e tem que falhar mesmo. Veja que falhou, porque a gente está esperando o valor não NULL e ele retornou um NULL, então ele está dando aqui TriggerFileNotFound, vou ver se é o seu nome mesmo, deixa eu ver aqui, vou pegar aqui a nossa entidade de vídeo, vou ver se o nome da propriedade é esse mesmo, TriggerFile, está ok, vou tentar fazer GetTriggerFile, retornar para mim, vou rodar aqui de novo para ver se tem erro de implementação ou erro de inserção, agora sim, não pode ser NULL e retornou NULL.

**[03:04]** Se eu tivesse feito isso aqui, simplesmente retornado a entidade, ele ia passar mais de forma fake, não de forma fake, porque teoricamente eu persistia se a entidade chegou para mim no banco da forma que ela chegou, mas é interessante retornar os dados, ou seja, retornar algo que realmente está no banco, para verificar se teve alguma inconsistência nesse processo de como eu recebi, de como eu persisti e de como eu retornei. Ok, agora eu faço um return só para mostrar teoricamente o que vai passar, retorno a entidade, vou só dar um teste de novo, passou, porém, como eu disse, tem inconsistência, não tem inconsistência, os dados estão corretos, eu estou persistindo direitinho, mas é interessante a gente retornar aquilo que realmente está no banco, para ver se nesse meio tempo, ou seja, nesses processos, teve alguma falha.

**[03:56]** Então, agora eu chamo o nosso ConvertToEntity, e lá nele eu tenho que criar essa lógica para setar a entidade, vou deixar o link do nosso ConvertToEntity aqui, depois eu posso criar um Builder para fazer isso e cada daqui, para não ter que ficar criando esses nil ou objetos de valor aqui, porque fica bem estranho, então o que eu vou fazer, vou verificar se, vou ver só o que eu passei para cá, para o nosso ConvertToEntity, se eu passei o que realmente está no banco, o UpdateMedia, está saindo do banco, perfeito, agora eu vou pegar aqui o nosso Model, que é o que eu comecei a comprar antes aqui, ele tem um Trailer, se tiver um Trailer, olha só o Palette comprando para mim aqui certinho, o ModelTrailer, só que eu vou chamar isso aqui de Trailer, aí eu estou criando aqui um novo objeto de valor, então estou passando aqui o nosso SetTrailerFile, onde eu passo, no nosso SetTrailerFile, eu passo um objeto de valor do tipo Media, então aqui no caso está passando um parâmetro, não ajudou tanto assim não, então aqui eu vou passar um nil, esse que é a parte ruim da gente não utilizar um Builder, que eu estou mandando um nil diretamente aqui, então aqui eu vou passar o nosso Media, que é o nosso objeto de valor, eu só renomei lá para objeto de valor, para ficar mais didático, agora eu volto para cá, estou criando uma

**[05:39]** nova Media, um novo objeto de valor, para retornar isso, e agora é que eu passo as informações, então aí, agora o Palette me ajudou de verdade, eu passo o Path, certo? Ficou tudo certo, o MediaStatus vem com o Path, justamente com os valores que tem no banco, então atualizei agora a nossa entidade com os valores corretos, e retorno a entidade correta, vamos ver se agora a entidade correta, volte R e olha só, tem um erro aqui, a questão de enum aqui, aqui que eu estou passando o valor, tem que passar o enum real, ele aqui, que não é MediaTypes, que é MediaStatus, volto aqui, volto de novo, e está passando, então agora veja que a gente teve esse processo, peguei a entidade, mandei ela para a camada de Influx, que é o repositório, repositório persistiu isso no banco, e ele recriou a entidade com os dados que realmente tem no banco, então com isso você pode ter um risco de ter incoerência, caso você esteja devolvendo aquilo que realmente existe no banco, em meio termos, é isso aí e bora para a nossa próxima aula.

---

← [Validar que realmente está atualizando a media do video](../m29-medias-do-video/f338-m29-a08-validar-que-realmente-esta-atualizando-a-media-do.md) · [Teste de integração e atualizar o banner do video](../m29-medias-do-video/f338-m29-a10-teste-de-integracao-e-atualizar-o-banner-do-video.md) →
