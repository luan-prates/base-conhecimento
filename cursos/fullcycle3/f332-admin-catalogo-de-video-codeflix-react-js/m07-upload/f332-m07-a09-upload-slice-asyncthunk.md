---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 9
titulo: "Upload Slice AsyncThunk"
duracao: "08:40"
status: transcrita
conteudo_id: 10417
video_id: "c529a3ec-821b-4bdd-98cf-ec5e7f7a1784"
temas: []
---

# Upload Slice AsyncThunk

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload Slice Handle Uploads](../m07-upload/f332-m07-a08-upload-slice-handle-uploads.md) · [Upload Slice Axios Service](../m07-upload/f332-m07-a10-upload-slice-axios-service.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Vamos dar continuidade aqui ao nosso upload e o objetivo é que, como agora a gente já tem todo esse mecanismo de adicionar, remover os elementos, de conectar ali já com a criação do nosso formulário, o que está faltando é a gente conectar aqui ali com o nosso back-end. Então, como eu falei pra vocês, a gente já tem acesso a essas variáveis dentro da nossa Store e o objetivo agora é entender como é que eu vou passar esses uploads para o back-end. Então, vem aqui comigo que a gente vai explicar vários conceitos mega interessantes, inclusive sobre Midwards e nas próximas aulas a gente vai ter a oportunidade de implementá-los, tá bom? Então, vamos lá. Deixa eu mudar aqui a minha tela.

**[00:46]** Então, beleza. A gente veio aqui, galera, nos nossos uploads e agora o que a gente vai fazer é entender como é que a gente vai conectar isso com o nosso back-end. Então, a primeira coisa que eu vou fazer aqui pra vocês, a gente vai abrir aqui na documentação do readups. Então, vamos ver aqui. Readups to Kit. E aqui dentro das... a gente vai ver sobre o nosso AsyncTank. AsyncTank é justamente a camada de CSS que a gente vai criar. É uma delas, né? Que ele é o meio inteiro, né? Então, se você já trabalhou com o Redux no passado, você sabe que o Redux, ele evita efeitos colaterais, né?

**[01:32]** Os side effects e conexão ali com a API, né? Quando a API traz dados, quando a gente envia dados, é considerado um side effect. E por isso, a gente tem que ter uma camada externa que vai pegar o nosso CSS e ele vai servir como o meio inteiro entre o nosso CSS e o nosso Redux. Então, pra isso, a gente tem os famosos tanks que o objetivo deles é super simples, né? A interface deles é super simples, que é uma ação que ela pode ser disparada de forma assíncrona. Ah, Victor, por que a gente não tá utilizando o Saga? O Saga, ele utiliza dentro dele vários conceitos ali que não estão nem muito bem homologados dentro do JavaScript. Ele usa generators, ele usa essas generator functions.

**[02:17]** Então, raramente a gente precisa de um Saga, na verdade. E dá pra gente criar isso de uma forma super simples, né? Menos complexa e que vai trazer o mesmo efeito no final das contas. Então, olha só, aqui a gente tá tendo um exemplo de um fat user by id. Então, a gente dá um create async func, passa o nome da action e aqui dentro a gente consegue performar a nossa chamada em si, né? O nosso tank. Então, vamos aqui agora e a gente vai implementar um, porque a gente vai pegar esses elementos que estão na nossa lista e a gente vai adicioná-los pra nossa API, beleza? Então, eu criei aqui um arquivo chamado uploadTank. Ele vai guardar toda a lógica que a gente vai aplicar dentro do nosso tank.

**[03:06]** Eu já criei um arquivo separado só mesmo pra ficar mais fácil da gente mostrar na aula. Você pode adicionar ele dentro do slice. Eu prefiro separar por questão que deixa o código mais organizado, fica mais fácil de testar. Mas não é imperativo, tá? Se você quiser deixar dentro do slice, você pode também. Então, a primeira coisa que eu vou importar aqui, eu vou dar um encosto no create asyncTank do Redux Toolkit, tá? E aqui a gente vai utilizar também o Axios, né? Pra fazer ali o gerenciamento do progresso do upload. Mas isso a gente vê um pouco mais na frente. Então, aqui a gente tem que ter, a gente vai ter uma chamada da API daqui a pouco e a gente vai ter as nossas ações. Então, eu vou dar um import aqui no setUploadProgress e no UploadState.

**[04:02]** Então, a gente tem aqui nosso UploadState, nosso UploadProgress. Eu vou aqui criar um const. Vou dar um export aqui, const uploadVideo. E ele vai ser do tipo createAsyncTank. A gente vai ter aqui a nossa ação que vai ser disparada, beleza? E aí, aqui a gente vai ter acesso, né? A função assíncrona que vai ser disparada pra conectar com a API. Então, aqui a gente vai ter, eu vou já desconstruir o video.id, o id, o file e o field. O segundo parâmetro, isso aqui é bem importante saber também, a gente tem um parâmetro chamado tanque API, que é basicamente toda a nossa store. Então, a gente tem acesso ao dispatch, a gente tem acesso ao getState, a gente tem vários acessos aqui dentro.

**[04:51]** E aqui, a gente vai performar a nossa função. Uma coisa que eu gosto de fazer já na questão de arquitetura, é que eu não gosto de misturar muito os tanques com os services, né? Eles só chamam o meu service se ele não é o meu service. Então, como é muito simples, a gente poderia sim colocar aqui dentro, mas como eu quero já deixar pra vocês uma aplicação robusta, a gente vai simplesmente criar a chamada pro service e a gente vai criar o service nessa aula também. Então, vamos lá. O que esse tanque vai fazer? A gente vai ter um try cat, então vou ter aqui um try. E aqui a gente vai ter um cat.

**[05:39]** E uma das coisas que eu já vou fazer, eu já vou retornar aqui o nosso reject with value. Eu vou passar só erro, tá? Eu não sei se esse tipo de erro tem uma mensagem ou não. E aqui dentro é onde a gente vai chamar, de fato, a ação de conectar com a API. E pra isso a gente precisa criar um service, tá? Dentro desse service aqui a gente vai, de fato, chamar a nossa API, mas aqui a gente poderia disparar uma ação e a gente poderia fazer uma conexão com a storage e ter todo o acesso. Então, o que eu vou fazer aqui? A gente vai ter o nosso params. E o nosso params aqui é simplesmente o objeto em si, né?

**[06:26]** A gente vai ter build, build.id, né? E eu vou passar um aqui, que é o nosso .uploadProgress. Esse carinha aqui a gente vai criar uma função. Vou passar um agente de progresso aqui. Por que que ele é interessante? Porque eu quero passar ele no meu service depois, pra que ele faça um dispatch do progress, né? Do progress ali do meu upload. Então vai ser essa função que a gente vai estar criando aqui pra lidar com a nossa storage diretamente. Porque dentro do tanque eu tenho acesso à storage, né? Então aqui dentro eu poderia simplesmente dar um dispatch, né? Eu poderia dar um tanque API.dispatch. E aqui dentro desse dispatch a gente poderia chamar o nosso set.loadProgress.

**[07:18]** E a gente passar ali o id e o progresso, né? Então o retorno aqui desse progresso. Então cada vez que cada parte desse meu arquivo for sendo feito upload, eu consigo ali já dizer pra minha storage qual é a porcentagem de progresso baseado no retorno API. Aqui a gente vai ter um todo, que a gente vai ver na próxima aula, que vai ser o cálculo do progresso. E por último eu poderia chamar aqui uma função, né? Eu vou chamar até de responsa. Então a gente vai ter um upload.src passando esses parâmetros e aqui a gente vai retornar essa responsa, tá? Show de bola. Então esse aqui seria o nosso primeiro tanque. Tá certo? Eu vou salvar ele aqui.

**[08:04]** Na próxima aula a gente vai conectar ele de fato ali com o servidor pra que a gente possa já separar o que é a camada de serviço, né? O serviço e o que é o meu tanque que ainda tá disparando ações pra dentro da minha store. E aí com o cálculo do progresso a gente consegue limpar as duas pontas, beleza? Então é isso pessoal. Espero que você tenha gostado dessa aula. Me fala aí se ficou alguma dúvida, tá bom? Me mandem ela porque essas dúvidas são mega importantes pra mim e pra você também. Eu vou ficando por aqui e eu vejo você na próxima. Até mais.

---

← [Upload Slice Handle Uploads](../m07-upload/f332-m07-a08-upload-slice-handle-uploads.md) · [Upload Slice Axios Service](../m07-upload/f332-m07-a10-upload-slice-axios-service.md) →
