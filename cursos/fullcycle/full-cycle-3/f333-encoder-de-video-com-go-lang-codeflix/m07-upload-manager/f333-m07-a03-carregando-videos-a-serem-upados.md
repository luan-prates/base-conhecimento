---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Upload Manager"
aula: 3
titulo: "Carregando vídeos a serem upados"
duracao: "06:46"
status: transcrita
conteudo_id: 6219
video_id: "3b71d24c-45b4-4650-98d5-38228a30ccc1"
temas: []
---

# Carregando vídeos a serem upados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Upload Manager](f333-m07-upload-manager.md)

← [Fazendo upload de 1 objeto](../m07-upload-manager/f333-m07-a02-fazendo-upload-de-1-objeto.md) · [Implementando gerenciador de workers](../m07-upload-manager/f333-m07-a04-implementando-gerenciador-de-workers.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai evoluir, dar mais um passo, porque a gente precisa saber quais são os arquivos que a gente precisa fazer o upload. A gente também precisa dar um jeito de ter um client para que o processo de upload sempre use esse mesmo client para fazer a conexão lá com o Google Cloud Storage. Legal? Então, o que a gente vai fazer aqui nesse momento? Vamos criar, primeiramente, uma função extremamente simples, mas ela vai ajudar bastante a gente a trabalhar. É loadPaths, ou seja, ela vai carregar todos os caminhos que a gente precisa, então eu vou colocar a função vu, video upload, load paths, e ela vai retornar um erro, caso a gente tenha.

**[01:03]** Agora, o interessante dessa função é que ela vai usar, tá? Um outro camarada chamado o filepath.walk, que é do próprio Golang. Então olha só o que vamos fazer. Preste bem atenção, galera. Preste muito bem atenção agora. Eu vou colar aqui, error é igual a filepath.walk. Essa é uma função da golang. E perceba que a segunda, o segundo parâmetro aqui dele é uma própria, é uma outra função. Então tem uma função dentro de uma outra função. Tá? Então aqui eu tenho que passar qual é o caminho que tá o meu vídeo. Legal? Lembra? O meu vídeo tem um caminho e dentro desse caminho tem um monte de videozinho pequenininho lá. Então eu vou colocar aqui vu.videopath. Esse é o caminho do meu vídeo, lembra?

**[01:51]** Videopath tá aqui no meu camarada. E agora eu vou ter uma função. Então eu vou colocar uma função aqui dentro. E dentro dessa função, ele vai perguntar aqui pra mim alguns pontos que eu preciso saber. Eu quero saber qual é o path, que vai ser uma string. Ele quer saber a informação do arquivo, tá? Que é o s.fileinfo. E ele, caso tenha algum erro, é um erro. E essa função aqui, essa função tem um erro, tá? E essa função aqui, essa função tem um erro, ela tem que retornar um erro pra ela mesmo, será? É, eu acho que é um erro pra ela mesmo. É isso! Aqui mesmo. Aqui.

**[02:39]** É isso que essa função faz. Ela retorna um erro pra ela mesma. E agora aqui eu vou fazer o seguinte, ele vai entrar nesse diretório e pra cada arquivo desse diretório ele vai ficar rodando essa função. Legal? E olha só o que eu vou fazer. Preste bem atenção, olha que louco. Eu vou fazer if info ponto isdir info.isdir, ou seja, se for um diretório, opa, se não for um diretório, ou seja, se for um arquivo, eu quero guardar isso aqui. Então eu vou fazer vu.paths é igual a append vu.paths e o caminho que está aqui.

**[03:30]** Lembra que eu tenho aqui paths, que é um slice de string, ou seja, eu posso ter vários paths aqui dentro? Então, o que acontece? Olha o que eu estou fazendo. Se não for um diretório, eu vou ficar carregando nesse camarada aqui todos os caminhos que eu preciso. Basicamente é isso, tá? E depois que ele fizer isso que eu preciso, eu vou retornar em branco. Legal? Aí o que que vai acontecer? Caso essa função walk não retorne um erro, né? Então eu vou fazer if error for diferente de new, return error. Caso contrário, return new aqui pra mim.

**[04:18]** Legal? Então, olha que maneiro, galera, que ficou. Na hora que eu dou um load paths, eu pego o caminho que é e aqui ele chama uma função que ele vai ficar rodando essa função o tempo inteiro se for diferente de diretório né o caminho porque vem diretório junto ele vai pegar todos esses caminhos e fazer um append para esse camarada aqui pra gente então era isso que a gente precisava para a gente conseguir pegar a lista do que a gente quer. Eu vou fazer agora aqui também o seguinte. Eu vou criar uma função chamada getClientUpload. Esse camarada aqui, ele vai retornar para a gente um storage.client, um context, ponto context, e um storage.client, um context, ponto context e um erro.

**[05:12]** E por que que eu preciso disso? Porque direto eu vou precisar pegar esse client pra fazer a comunicação lá com o bucket. Então eu já tô deixando uma função pra não ter que ficar digitando toda hora a mesma coisa. com o bucket, então eu já estou deixando uma função para não ter que ficar digitando toda hora a mesma coisa, então eu vou fazer aqui o context, tá? é igual a context.background e aqui eu vou fazer client, a gente já fez isso inclusive uma vez, né? acho que é para a parte de download é, então eu vou colocar storage.newclient onde eu passo o contexto, e aqui eu vou colocar storage.newClient, onde eu passo o contexto. E aqui eu vou falar ifError, por diferente de vazio, eu vou dar um return new, new, e error.

**[05:58]** Por que eu estou retornando? Porque eu tenho três retornos aqui. Se eu tiver algum erro, isso aqui tudo vai retornar em branco e o erro vai voltar. Caso contrário, eu vou retornar o meu client, eu vou retornar o meu contexto e eu vou retornar em branco para o meu erro. Então agora, que maravilha, eu já tenho também o meu getClientUpload, eu tenho como conseguir fazer o load do path e agora no próximo vídeo a gente vai cair no ponto mais importante que é a parte do gerenciador de uploads legal? então presta muito atenção, a gente vai chegar lá

---

← [Fazendo upload de 1 objeto](../m07-upload-manager/f333-m07-a02-fazendo-upload-de-1-objeto.md) · [Implementando gerenciador de workers](../m07-upload-manager/f333-m07-a04-implementando-gerenciador-de-workers.md) →
