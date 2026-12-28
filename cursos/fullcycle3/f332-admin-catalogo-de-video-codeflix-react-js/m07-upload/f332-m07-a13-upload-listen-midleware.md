---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 13
titulo: "Upload listen midleware"
duracao: "10:24"
status: transcrita
conteudo_id: 10510
video_id: "5947bb92-149d-4f50-93d7-f4085536dc2b"
temas: []
---

# Upload listen midleware

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload Middleware](../m07-upload/f332-m07-a12-upload-middleware.md) · [Autth Keycloak server](../m08-keycloak-auth/f332-m08-a01-autth-keycloak-server.md) →

## Transcrição

**[00:00]** Fala pessoal! Beleza? Como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Então galera, agora que a gente sabe o que é um midware, a gente sabe como é que funciona a estrutura de um midware, o que a gente falta fazer aqui é entender como é que ele funciona dentro do Redux Toolkit, porque tem algumas pequenas diferenças, então a gente vai aprender um pouquinho sobre essas diferenças e como implementar esse midware, que na verdade é a parte mais fácil. E aí, com isso, a gente vai deixar a nossa aplicação mais fácil de testar, a gente vai deixar a nossa aplicação limpa e a gente vai conseguir, de fato, finalizar essa conexão entre a nossa página, nosso formulário e a chamada da nossa API, beleza? Então vem aqui comigo, deixa eu mudar aqui minha tela pra vocês verem o que eu quero mostrar e aí a gente pode começar, beleza?

**[00:47]** Então olha só. Muito bom. Então aqui está o nosso querido projeto, onde a gente vai performar as ações. Antes de escrever o nosso midware, eu queria explicar pra vocês algumas das diferenças. Então aqui dentro da página do Redux Toolkit, a gente tem aqui, por sinal, diga-se de passagem, é uma documentação muito boa, a gente tem aqui na área de API Reference, a gente tem o CreateListenerMidware e a diferença desse midware, o midware normal, que a gente utilizaria só com o Redux, sem o Redux Toolkit, é que ele já, como eu mostrei pra vocês, ele aqui, na descrição dele, ele fala que ele vai escutar alguma lógica e ele vai funcionar meio que como, ele vai performar um efeito colateral.

**[01:42]** Olha só que legal. Então ele funciona ali entre um midware, que é meio que o TANK, então a gente pode fazer chamadas da API direto dele e tal, e a razão de ele ser assim é justamente pra suprir a necessidade de fazer sincronização assíncrona com os midwares, tipo o Sagas e o Observable. Então ele é muito similar com o TANK e ele pode simplesmente replicar essa utilização. E como ele funciona é super simples, a diferença é que a gente tem a opção de usar algumas condições, por exemplo, a gente tem o Take, a gente tem o Pause, tem o Fork, tem o Subscribe. Então, como a gente vai fazer isso, é basicamente o seguinte, a gente quer criar um ListenerMidware, a gente cria uma instância dele, a gente declara ele, então a gente dá um StartListening, então ele vai ficar escutando uma ação, e aqui a gente define essa ação, esse ActionCreator aqui é uma ação chamado ToDoEdit, por exemplo, isso aqui tá dentro da documentação, tá bom?

**[02:45]** E aqui a gente diz qual é o efeito que ele vai performar. Isso aqui pode ser um efeito colateral, por exemplo, a chamada assíncrona no produto de dados, a gente pode salvar dados dentro do localStorage, a gente pode fazer muita coisa. A gente pode até cancelar outras instâncias ou simplesmente chamar a API diretamente, tá? E aqui a gente pode já criar outros que eles chamam de Tasks, outras tarefas aqui, filhas. Então, por exemplo, a gente pode simplesmente chamar uma Task ali para fazer esse Fork que eles chamam, na nossa API, pausar por 5 segundos e depois retornar aqui o resultado enquanto eu estou esperando o resultado da minha API. E no final das contas, a única coisa que eu preciso fazer é dar um Pretend nos meus Midwares.

**[03:32]** Os meus Midwares padrões aqui, tá? Dentro do meu Store. Então, vamos lá, vamos criar, tá? E vocês vão ver que, na verdade, é super simples. Porque no final das contas a gente já criou um Tank, então a gente poderia, assim, só fazer a referência dele ou chamar direto no Midware. Mas para exemplificar, para dar mais opções para vocês, eu queria mostrar também a utilização de um Midware para a gente poder utilizar. Lembrando que essa não é a única forma de fazer, é simplesmente mais uma forma de fazer que vai te trazer o mesmo resultado, tá bom? Então, olha só, aqui dentro do nosso projeto, eu criei aqui dentro de src uma pasta chamada Midwares e aqui eu criei um chamado Upload Queue.

**[04:20]** Basicamente, o que eu quero que esse Midware faça? É super simples, eu quero só que ele controle a minha fila de Upload. Então, a primeira coisa que eu vou fazer é importar o nosso CreateListener do Redux Toolkit. E a primeira coisa que a gente tem que fazer é criar uma instância desse Midware. Então, eu vou fazer isso aqui. Olha só, a gente tem o nosso Upload Queue e aqui eu vou chamar essa função CreateListenerMidware. Depois, a gente tem que fazer esse Midware começar a escutar alguma ação. Então, aqui a gente vai fazer UploadQueue.StartListener e aqui dentro desse StartListener a gente passa aqui um objeto que a gente vai ter o nosso ActionCreator.

**[05:10]** Então, aqui a gente tem o nosso ActionCreator, é a ação que vai originar, que vai ser filtrada por esse Midware. No nosso caso aqui, a gente vai ter a nossa ação de AddUpload, então eu vou importar ela aqui, direto do meu Upload Slice. Então, toda vez que eu adicionar meus uploads dentro da fila, eu quero que o meu Midware seja ativado. E aí, aqui a gente vai ter o nosso Effect, que é o que vai ser de fato executado ali quando eu performar essa ação. No nosso caso, está super simples e foi bem intencional, na verdade. Onde a gente vai ter, vou até exportar logo ele aqui, se a gente continuar eu faço assim.

**[06:01]** Como eu falei pra vocês, é mais pra mostrar essa funcionalidade. Então, aqui a gente vai ter o nosso Await, como essa função aqui pode ser Async, eu não vou colocar o Async, aqui eu vou botar Await, e aí eu vou chamar o meu Store.Dispatch E eu vou ter uma Action aqui, vai ser UpdateVideo, e aqui a gente vai ter o nosso Action.Payload. Então, dentro desse Await, eu vou colocar a ação, e eu tenho que exportar aqui o UpdateVideo. E o que vai acontecer? Toda vez que eu der um AddUpload, ou seja, pra adicionar elementos na minha fila, o meu middleware vai dar um foco, ele vai criar um autotest, que vai ser a de pegar todo mundo que tá na fila e jogar eles pro meu servidor, passando eles aqui com o meu payload.

**[07:00]** E aí, uma vez que a gente já adiciona ele aqui, o próximo passo que estiver faltando é só a gente vir aqui no nosso app, e aí como eu falei pra vocês, a gente vai dar um prepend aqui. Então, aqui dentro do... antes do meu concat, eu vou vir aqui, eu vou dar um prepend, e aí eu vou pegar esse meu UploadQueue, primeiro eu tenho que importar ele, e aí com esse import a gente consegue, tá aqui o import, o UploadQueue, vindo de middlewares, escutar isso funcionando. Pra testar, vamos fazer um teste aqui juntos, tá bom? Que é a melhor coisa que a gente pode fazer agora. Então eu vou abrir aqui a nossa aplicação, olha só, nossa aqui aplicação de vídeos. Vou criar um novo vídeo, 1, 2, 3, 1, 2, 3.

**[07:48]** Olha como tá rápido essas nossas chamadas aqui. Vou adicionar algumas... vou começar pelos vídeos, inclusive, que são os que estão demorando mais, tá? E eu vou colocar aqui alguns vídeos de exemplo, tá? E aqui a gente vai colocar algumas imagens, então eu posso vir aqui e selecionar algumas imagens, tá? Então, vou fazer isso aqui de novo. E olha só, eu quando eu clicar em salvar, eu vou abrir aqui até o nosso Redux DevTools. Vocês vão ver como as ações elas estão sendo chamadas, tá bom? Então presta atenção aqui nessa lista, porque a gente vai disparar ela agora. Então, primeira coisa, a gente executa aqui o nosso AddUpload para todo mundo. Olha só, e agora, foi tão rápido aqui, mas a gente pode dar o TimeTram, tá? Então não se preocupe.

**[08:41]** Então, aqui a gente tem várias ações aqui com o SetUploadProgress, tá? Eu vou fazer o seguinte, eu vou forçar aqui uma outra atualização, só pra gente ver, tá bom? E olha só, então a gente manda esse AddUpload, e aí, com isso, o nosso UploadProgress, ele é chamado, mas a ação que nós estamos disparando é justamente essa que a gente colocou aqui dentro do código, que é a ação do nosso tanque que está dentro do nosso Slice. Então, olha só, eu tenho aqui o meu UpdateVideo, ele vai chamar ali a nossa API, então ele vai fazer uma chamada na API, e aqui eu consigo, sim, fazer aqui um dispatch, né?

**[09:27]** Tanto atualizar o progresso do vídeo, quanto também dizer se a resposta foi positiva ou não, beleza? Então, com isso, a nossa conexão com a API, ela está feita, né? Já está completa, e agora a gente vai melhorar essa UI aqui pra contar com casos, né? Como esse daqui que a gente já finalizou todos os uploads, eu posso limpar, eu posso fazer outras coisas, então a gente vai trazer esse aspecto também, beleza? Então é isso, galera, eu espero que você tenha curtido a aula, se ficou alguma dúvida, não esquece de mandar, é muito importante o seu feedback, então fala aí se você está gostando dos vídeos, manda um alô pra gente, me segue em todas as redes sociais, vocês não sabem o quanto isso ajuda pra caramba, que os vídeos continuem, né? Que a gente continue tendo essas aulas, trazendo esse conteúdo bacana pra vocês, então me adiciona lá, é VictorMLK, em todas as redes sociais, eu vou ficar muito feliz de interagir com vocês, manda lá, assim que eu puder eu respondo, tá bom?

**[10:18]** Eu vou ficando por aqui, mas eu vejo você na próxima aula. Até mais.

---

← [Upload Middleware](../m07-upload/f332-m07-a12-upload-middleware.md) · [Autth Keycloak server](../m08-keycloak-auth/f332-m08-a01-autth-keycloak-server.md) →
