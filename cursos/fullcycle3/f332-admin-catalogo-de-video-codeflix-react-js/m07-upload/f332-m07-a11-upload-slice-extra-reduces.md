---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 11
titulo: "Upload Slice Extra Reduces"
duracao: "08:17"
status: transcrita
conteudo_id: 10419
video_id: "291d27f7-296f-4e6a-9c70-8d2b7444f789"
temas: []
---

# Upload Slice Extra Reduces

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload Slice Axios Service](../m07-upload/f332-m07-a10-upload-slice-axios-service.md) · [Upload Middleware](../m07-upload/f332-m07-a12-upload-middleware.md) →

## Transcrição

**[00:00]** Olá galera, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Então, vamos dar continuidade aqui, galera, ao que a gente já tinha feito na aula anterior. A gente criou a nossa camada de service, né, aqui dentro do nosso projeto e agora sim a gente já tem o nosso endpoint sendo requisitado, mas eu preciso jogar ele pra dentro do meu tanque pra que ele saiba como lidar com essas ações. Então, ficou faltando isso na aula passada e a gente vai dar continuidade a essa aula agora, beleza? Então, vem aqui comigo. Olha só, o nosso service está aqui, lindo, maravilhoso, como a gente já tinha criado antes. E aqui, a gente já tem todas as informações sendo chamadas na nossa API.

**[00:45]** E o que eu vou fazer agora, a gente vai voltar aqui pro nosso tanque. Você lembra que eu tinha criado esse unupload progress? Aí você vai me perguntar, Vitor, por que você está criando? Você não tinha feito já essa função lá atrás? Então, eu tinha feito pra que a gente passe aqui pro nosso serviço, mas eu preciso calcular de fato esse progress. Por isso que eu coloquei esse toDo aqui, porque o que a gente vai fazer agora, né, voltando aqui pro nosso service, pro nosso tanque, na verdade, é simplesmente eu vou chamar o nosso upload progress, a função, né, que a gente acabou de criar ali dentro da nossa upload API. A gente tem esse nosso progress event, tá? Esse tipo aqui, ele vai ser agora axios, progress event, a gente vai precisar importar esse tipo também, tá?

**[01:34]** Mais aqui. E aí, esse progress a gente consegue passar ele aqui pra dentro do meu dispatch. Então, aqui agora eu consigo fazer dessa maneira. Agora eu posso sim importar meus refs e passar os parâmetros. E o meu tanque, ele já está agora conectado, ou seja, quando eu ativar esse tanque, quando esse tanque for chamado, ele vai receber esses elementos, tá? A gente vai receber o video ID, o ID do file, o field. E aí a gente vai chamar o nosso serviço passando esses parâmetros. No meio eu vou estar passando uma função, eu compus essa função, né, chamada upload progress, onde eu vou estar fazendo o dispatch do nosso upload progress.

**[02:25]** E aqui a gente consegue pegar daquele helper que nós criamos aqui dentro do nosso serviço, tá? O valor desse progresso e utilizá-lo pra disparar dentro do nosso dispatch aqui, dentro do nosso tanque. Por isso que ele é importante. Por isso que eu gosto de separar as chamadas, tá? Pra não ficar confuso. Então, como vocês podem ver, aqui tá muito simples, tá? Muito bonitinho. O nosso tanque, ele tá contido. Fácil de testar também. A gente pode simplesmente marcar o nosso serviço aqui no final. Eu não preciso implementar o Axios, eu não preciso implementar ninguém. Então fica mais fácil da gente testar também. Só que, por enquanto, não tá terminado, né? Agora a gente precisa trazer o nosso tanque pra dentro do nosso slice. Então, como vocês viram, ele não existe aqui ainda.

**[03:11]** E o que eu preciso fazer é que eu preciso adicionar os cases desse tanque. O que acontece é, esse tanque, pra vir pra dentro do meu slice, eu preciso tratar ele como um reduce extra. E pra isso, olha só, a gente poderia voltar depois ali na documentação do Redux. E a documentação do Redux, ela vai mostrar pra gente que tem um argumento aqui separado, ó. Vou vir aqui. E aqui, ó, quando a gente tá criando um slice, eu posso ter o que eles chamam de extra reducers. Ele recebe uma função, é um builder, e pra cada builder eu posso adicionar um case. Por que que isso é legal? Porque aqui agora, a gente pode ter um extra. Beleza.

**[03:58]** Então aqui a gente pode ter os casos pro nosso upload, tá? Na verdade, a gente poderia adicionar eles aqui mesmo, tá? E aí, por que que é interessante isso? Porque cada builder vai ter acesso ao estado da minha promise. Então vamos começar. Vou ter o extra reducers aqui. Beleza. Vamos adicionar o primeiro, que é quando eu adiciono um elemento na lista, mas ele não foi feito ainda o upload. Então a gente vai ter um caso ali de pending, né? Então aqui agora, eu posso ter o nosso builder.addCase.

**[04:43]** E ele vai receber aqui. Então eu vou ter esse updateVideo.pending. E aí você vai me perguntar. Ele vai receber como primeiro parâmetro. A gente vai ter como segundo parâmetro o state e a action muito parecido com aqui, né? E aqui o que eu vou fazer? Eu vou procurar dentro do meu estado algum upload com o mesmo ID. E aí eu vou dizer que o estado dele vai ser loading. Tá, Victor? E esse upload.pending? De onde é que ele tá vindo? Ele vai vir do meu tank. Exatamente. Então aqui dentro do meu tank, tá vendo que eu tô exportando essa ação aqui? E dentro do meu slice, agora eu vou ter acesso ao meu uploadVideo e ele vai ter três estados.

**[05:28]** Ele vai ter o pending, ele vai ter o fulfilled e ele vai ter o rejected. Que são os estados da minha promise. Então como ele é um tank, ele tá lidando com requisições assíncronas que estão atingindo a minha API. Esses são os estados que eu posso estar mapeando dentro do meu reducer. Tá? Então aqui a gente pode adicionar outro case. Pra adicionar quando for sucesso, tá? Deixa eu chequei. E o último que vai ser o caso quando a promise for rejeitada, a gente pode vir e adicionar. E Victor, e onde é que esse estado vai ser modificado? Você lembra do status aqui? Esse é o status que a gente tá modificando agora dentro do meu extraReducer.

**[06:13]** Porque ele vai depender, ele não vai ser síncrono, né? Esses aqui, esses reducers são síncronos. Esses aqui são síncronos também, mas eles estão respondendo a uma ação assíncrona. Que tá vindo da minha resposta da API. Ou seja, se o meu tank chamar a minha API, enquanto minha API não responder, ele vai ser pending. Se ele responder com 200, vai ser fulfilled. Se ele responder com qualquer erro, vai ser rejected. Então com isso a gente consegue, por exemplo, mudar o ícone de cada upload e mostrar o estado de cada upload quando ele estiver sendo modificado. Beleza? Então agora o nosso tank, ele já está aqui. E a gente já conectou ele com o nosso slice. E a gente já conectou ele com o nosso service.

**[07:00]** A única coisa que tá faltando é como é que a gente vai chamar esse tank. Por exemplo, quando ele tá aqui dentro do nosso slice, eu não vou ter que, eu não vou exportar, não tem nenhuma ação que eu possa exportar aqui que vá ser as ações de update, reject, né? Porque esses reducers são extras. Então eu terei que disparar uma ação com esse nome pra ativar o meu tank. Só que aí na próxima aula a gente vai ver como fazer isso de uma forma inteligente. De uma forma que a gente não vai ficar precisando passar mais e mais informações cada vez mais pra esses elementos. Beleza? Então é isso galera, eu vou ficando por aqui. Espero que você tenha gostado dessa aula. Me manda aí seu feedback, que é extremamente importante pra todos nós, pra mim e pra você.

**[07:46]** A gente tá já se aproximando aqui ao final do nosso módulo de upload, isso é muito legal. Porque a gente conseguiu ver vários elementos aqui, novos né, que não ficaram tão repetitivos. Então sempre é importante você parar, revisar, fazer as aulas de novo, olha no repositório. Se ficar alguma dúvida, manda pra gente, a gente vai ficar muito, mas muito feliz de endereçar todas elas, beleza? Espero que você tenha curtido, eu vou ficando por aqui e a gente se vê no próximo. Até mais.

---

← [Upload Slice Axios Service](../m07-upload/f332-m07-a10-upload-slice-axios-service.md) · [Upload Middleware](../m07-upload/f332-m07-a12-upload-middleware.md) →
