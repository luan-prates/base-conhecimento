---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Upload Manager"
aula: 2
titulo: "Fazendo upload de 1 objeto"
duracao: "10:32"
status: transcrita
conteudo_id: 6218
video_id: "217af200-11c5-46b4-8a6b-acbfe639a05b"
temas: []
---

# Fazendo upload de 1 objeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Upload Manager](f333-m07-upload-manager.md)

← [Introdução ao upload manager](../m07-upload-manager/f333-m07-a01-introducao-ao-upload-manager.md) · [Carregando vídeos a serem upados](../m07-upload-manager/f333-m07-a03-carregando-videos-a-serem-upados.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Então vamos lá trabalhar com o nosso Upload Manager, tá? O camarada que vai resolver a vida ali pra gente. Então vamos lá. Uma coisa que é extremamente importante você se ligar é que a gente vai criar um outro arquivinho aqui na parte de serviços chamado de upload Manager tá então vamos lá upload Manager aqui criado para mim nesse upload Manager eu vou criar aqui uma struct chamado vídeo upload porque baseado nela eu consigo me organizar e saber quais vídeos a gente vai conseguir trabalhar, qual é o caminho, qual é o bucket que esse cara vai trabalhar e também caso a gente tenha algum erro. Então aqui eu vou falar paths, que são os caminhos e eu posso ter diversos porque são vários vídeos aqui é o video path que é o caminho que a gente vai trabalhar da onde que o vídeo vai aqui tem o output bucket qual é o caminho que a gente vai trabalhar da onde que o vídeo vai.

**[01:06]** Aqui tem o output bucket. Qual é o bucket, né? Que a gente vai guardar esse vídeo, que a gente vai fazer o upload. Output bucket. E erros, né? A gente pode ter diversos erros. Então, eu vou colocar errors. São várias strings aqui, um slide de string. Então, esse é o nosso primeiro passo. A gente consegue trabalhar dessa forma. E eu vou fazer, obviamente, aquela funçãozinha marota, vídeo upload, que retorna pra mim um vídeo upload aqui pra mim, que retorna aqui vídeo upload, né? Dessa forma aqui, tudo bonitão, então agora eu consegui criar essa strategy.

**[01:54]** Então o primeiro passo, na minha opinião, que a gente tem que pensar, tá? É como que eu consigo fazer o upload de um vídeo, tá? Lembra que eu falei pra vocês na hora que a gente estava fazendo o download? A gente utilizou um client, esse client ele conseguiu configurar lá o bucket e qual era o objeto que a gente quer fazer o download. Dessa vez é um pouquinho diferente. O que a gente vai fazer? A gente vai abrir um arquivo que está no nosso computador, a gente vai pegar um client, mas esse client ele vai ser um writer client, ou seja, um client que a gente vai abrir para a gente falar que a gente vai subir esse arquivo lá. Então na hora que eu fizer isso aí, a gente vai dar um copy do meu arquivo para o arquivo desse writer e ele vai gravar lá no nosso client. Então vai ficar um pouco claro agora aqui para a gente.

**[02:42]** Então vamos fazer o seguinte, eu vou criar aqui um método, tá? eu vou chamar aqui de VU, de Video Upload tá? Video Upload e eu vou falar que eu quero fazer um Upload Object, tá? lembra, eu não quero subir tudo eu quero subir um único objeto e daí a gente vai usar essa função múltiplas vezes tá? então eu vou colocar aqui dentro do vídeo, do Upload Object eu vou colocar aqui dentro do vídeo do upload object eu vou querer passar aqui o object path que é ou seja, qual é o caminho do vídeo, né? Que eu quero passar, que eu quero subir e eu quero ter um client então eu vou colocar aqui storage.client, que é aqui do Google tá? Deixa eu fazer assim pra ficar melhor e eu vou também ter que passar um context, tá? Deixa eu fazer assim pra ficar melhor. E eu vou também ter que passar um context, tá?

**[03:27]** Context.context. Legal? Então é isso que eu preciso pra subir um arquivo. Legal? E caso dê alguma zica, retorna um erro aqui pra mim na hora. Então o que eu vou fazer? Uma vez que eu tenho o path do objeto, e lembrando que ele é um caminho completo, eu quero saber apenas o nome do arquivo que eu vou trabalhar. Então uma das formas, eu posso separar o nome para o path. Então o que eu posso fazer para separar o arquivo do caminho aonde ele está? Eu posso criar aqui um path, umaável e eu falar que é uma string a strings.split e olha só que maneiro que eu vou fazer eu vou passar aqui um object path o as getenvy local storage path env local storage path barra aqui.

**[04:26]** O que eu estou dizendo aqui, pessoal? Ele vai pegar o caminho completo. Vamos imaginar o seguinte, tá? Somente para você se ligar. Imagina que eu tenho um arquivo assim, ó. É... Caminho barra x barra v barra v barra arquivo.mp4 tá? e vamos imaginar que eu quero pegar apenas o arquivo.mp4 então o que eu faço? eu vou dar um split no nesse cara aqui e aí eu vou ter o que no final das contas? uma posição aqui Nesse cara aqui. E aí eu vou ter o que no final das contas? Uma posição aqui.

**[05:15]** Eu vou ter uma posição, vamos dizer... Que tem essa camarada inteira. E eu vou ter uma posição que eu vou ter apenas o arquivo legal somente para você se ligar o que a gente consegue fazer com isso e agora uma vez que eu tenho o nome do arquivo inclusive também é eu quero abrir também o arquivo inteiro. Então eu vou colocar f,error, dois pontos igual s, ponto open, e aqui eu vou colocar o object path inteiro. E agora eu vou fazer if error, diferente de new. Eu não sei porque até hoje eu não criei uma macrozinha aqui na minha IDE que digita isso para mim.

**[06:07]** Return error aqui para mim. Beleza? Então, o que eu tenho aqui? Eu abri esse arquivo todo bonitão. E agora, esse arquivo vai ser fechado automaticamente. O Go vai cuidar disso para mim. E agora, a gente chega numa outra parte, tá? E essa parte aqui é a parte específica sobre o Writer Client. É o client que a gente vai se conectar lá no Google Cloud Storage e esse camarada ali a gente vai conseguir gravar. Então eu vou colocar wc, que é o Writer Client é o Writer Client eu vou colocar client.bucket aí eu vou colocar o nomebucket aí eu vou colocar o nome do meu bucket, então eu sei que é vu.outputbucket lembra que eu tenho aqui vídeo upload, eu tenho o output bucket, legal .object e aqui eu tenho que saber o nome do meu object, e qual que é o nome do meu object lembra que eu dei um split aqui pra mim baseado no object path?

**[07:08]** Então nesse meu caso aqui eu simplesmente vou passar path 1, porque eu sei que o meu arquivo está aqui. Beleza? E agora eu vou criar um new writer e vou passar o meu contexto. Igualzinho como a gente fez com o new reader, agora é new writer, porque agora tudo que eu mandar ele gravar, ele vai gravar lá na minha conexão do Amazon. No Amazon não, no Google Cloud Storage. É muito louco como o Go implementou essa história de reader, writer, você tem apenas um adaptador basicamente que você coloca e ele trabalha com a mesma interface. Agora eu vou fazer aqui writerclient.acl tá? Isso aqui é uma parada do Google, tá pessoal?

**[07:55]** storage.acl rule aí eu tenho dentro dessa rule eu tenho uma entity essa entity é um storage.allusers que tem Aí eu tenho, dentro dessa rule, eu tenho uma entity. Essa entity é um storage.allusers, que tem a row storage.rowreader. Basicamente, eu estou falando que a permissão que eu vou dar é para todos os usuários que têm a permissão de ler, né? Que tem a row de leitura de arquivos, vai poder acessar esse arquivo. Legal? E agora eu vou fazer o seguinte, agora eu vou fazer a mágica, eu vou dar um copy desse arquivo que eu abri pro meu writer. Legal? Então eu vou fazer o seguinte, if isso aqui é muito louco do Google, olha só que maneiro, if error é igual a io.copy e aí eu vou colocar o writer, onde eu quero copiar do arquivo que eu tenho.

**[08:51]** Então olha só que muito louco. Eu estou criando uma variável com o BlanchIdentifier e com o error aqui. Legal? Isso dentro de um if. Olha só que louco. E aí, o que acontece? Caso o error que eu tiver aqui for diferente de new eu retorno o error, então eu não preciso escrever uma linha pra copiar e depois fazer o if eu posso fazer tudo numa só somente pra você se ligar que dá pra gente trabalhar dessa forma aqui também tá? então, se ele não conseguir ele vai dar esse erro pra mim, tá? e agora eu vou fazer if error dois pontos igual wc ponto close error é diferente de new o que que ele vai fazer? return error, tá? se ele tiver um problema aqui pra conseguir fechar essa conexão diferente de new o que ele vai fazer o return error tá se ele tiver um problema aqui pra conseguir fechar essa conexão coisa e agora eu vou dar um return new legal então pessoal essa parte aqui vai ser a parte responsável por fazer o upload de um único arquivinho lá e dá pra perceber que a gente vai chamar essa função um monte de vez pra gente conseguir fazer o upload dos arquivos que a gente precisa.

**[10:10]** Legal? Então essa que é a nossa ideia básica aqui do nosso upload object. Bacana? No nosso próximo vídeo a gente vai conseguir pegar a lista de todos os vídeos que a gente quer trabalhar pra gente fazer o upload. Então, bora lá!

---

← [Introdução ao upload manager](../m07-upload-manager/f333-m07-a01-introducao-ao-upload-manager.md) · [Carregando vídeos a serem upados](../m07-upload-manager/f333-m07-a03-carregando-videos-a-serem-upados.md) →
