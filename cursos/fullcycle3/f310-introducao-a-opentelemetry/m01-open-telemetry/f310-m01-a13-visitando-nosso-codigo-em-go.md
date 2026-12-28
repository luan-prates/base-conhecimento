---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 13
titulo: "Visitando nosso código em Go"
duracao: "10:51"
status: transcrita
conteudo_id: 9817
video_id: "78407fda-7dea-4194-a5c8-569c4cb8d93f"
temas: []
---

# Visitando nosso código em Go

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Instrumentação manual vs automática](../m01-open-telemetry/f310-m01-a12-instrumentacao-manual-vs-automatica.md) · [Tracing na pratica com Zipkin](../m01-open-telemetry/f310-m01-a14-tracing-na-pratica-com-zipkin.md) →

## Transcrição

**[00:00]** Bom, pessoal, chegou a hora de a gente colocar um pouquinho a nossa mão na massa, tá? O nosso objetivo aqui, pessoal, é o seguinte, é mostrar um pouco essa dinâmica da Open Telemetry funcionando, principalmente na parte de tracing, porque log, a maioria das pessoas já estão acostumadas que os dados do log vão, a gente tem muita coisa da Open Telemetry que os logs ainda não estão prontos e tudo mais. Então qual que é o nosso objetivo agora aqui? Nosso objetivo vai ser o seguinte, nós vamos ter duas aplicações, uma aplicação desenvolvida em Go e uma outra aplicação desenvolvida em Node.js. A aplicação em Go, ela vai depender da aplicação em Node.js para poder exibir um JSON, um resultado final.

**[00:55]** Então, basicamente, o que vai acontecer? A aplicação em Go vai fazer uma consulta de API na aplicação em Node.js e depois, a aplicação em Node.js respondendo o que vai acontecer, a gente mostra o resultado. Porém, contudo, todavia, entretanto, nós temos um desafio aí. Esse resultado, para ele aparecer, está demorando um pouco e a gente não sabe se é a API do Node.js que está demorando muito ou se é uma função que está rodando também em conjunto no Go que está fazendo a nossa aplicação ficar lenta. E ambas, né, ambas chamadas de API e a aplicação que faz um processamento no Go estão dentro da mesma função.

**[01:48]** Como que eu vou saber aonde está o meu gargalo? E é por conta disso que a gente tem o que? O nosso famoso Tracing, que é o nosso objetivo final aqui para a gente finalizar esse nosso módulo, como que eu posso dizer, para a gente finalizar esse nosso módulo aí com chave de ouro. Legal? Seguinte, pessoal, vamos aqui somente para você entender. Se você chegar aqui, tem uma pastinha aqui chamada Hotel. Eu fiz uma misturança aqui, mas não se preocupe. A gente tem um arquivo Go aqui, o main.go, e a gente tem uma pastinha do Node.js com a aplicação em Node.

**[02:34]** Não se preocupe com isso por enquanto. Eu tenho também um Docker Compose que ele vai subir para a gente uma aplicação chamada Zipkin. O Zipkin, inclusive, tem um padrão para a parte de Tracing, para a parte de rastreabilidade. Ele é um concorrente do Jaeger para a gente. Então o que a gente vai fazer? Nosso objetivo é que todas as transações que acontecerem no nosso lado do Go e todas as transações que acontecerem no lado do Node.js, elas vão ser enviadas para o Zipkin e o Zipkin tem que ser capaz de mostrar o nosso Tracing aqui para a gente. Legal? Então esse é o nosso objetivo aqui, utilizando, obviamente, OpenTelemetry.

**[03:22]** Então o nosso primeiro passo que eu vou fazer aqui, agora, vai ser o seguinte, eu vou dar um Docker Compose app-d para eu subir o meu Zipkin aqui funcionando. Legal? Vamos esperar só alguns momentos para ver se esse cara está no ar mesmo, vou copiar a porta. Vou acessar aqui, localhost 2.940 e está aqui o nosso Zipkin funcionando. Não tem nada aqui para ele buscar, não tem o ID do Tracing, não tem nada nesse momento aqui. É o que a gente estava esperando mesmo. Agora, eu quero mostrar para você a análise do código em Go e a análise do nosso código em Node.

**[04:07]** Ok? Então vamos lá, galera. Vamos ver o nosso código em Go para você ver aonde vai estar o nosso problema. Eu vou abrir a minha aplicação main.go e eu quero mostrar, deixa eu até apagar isso aqui, e eu quero mostrar para você um pouco a estrutura dessa parada aqui. Se você perceber, eu habilitei uma variável de Tracing, estartei aqui a minha configuração do OpenTelemetry, falando que todas as opções, tudo que acontecer é para ele enviar para o nosso Zipkin naquela porta que a gente já escolheu e eu estou criando uma nova rota aqui para mim, para eu responder no Home Handler, ou seja, quando alguém acessar a home da minha aplicação, a nossa aplicação tem que funcionar.

**[04:54]** Mas eu não sei se você percebeu, eu estou adicionando aqui um middleware do OpenTelemetry. O que isso vai significar para mim? Vai significar que todas as vezes que rodar qualquer requisição HTTP, esse middleware vai interceptar e vai conseguir adicionar dados de contexto e coisas do tipo. E aqui vem a nossa jogada, e aqui vem o nosso grande poder quando nós estamos trabalhando com o OpenTelemetry. Se você olhar aqui, eu tenho essa minha função Home Handler, que é a função que vai responder quando a gente acessar a barra, acessar a nossa aplicação com barra. Então a gente tem aqui o response, a gente tem o request e a nossa primeira linha aqui, se você perceber, nós estamos pegando o contexto da nossa requisição.

**[05:49]** E o porquê que eu estou fazendo isso? Porque são através dos contextos que a gente pode passar, por exemplo, o request ID, que vai identificar dos dois lados que eles fazem parte da mesma request, por exemplo. E agora, galera, vem exatamente aquele problema que eu falei para você. A nossa aplicação vai executar dois processamentos dentro dessa nossa rota. O primeiro processamento, eu o chamei de process file, ou seja, imagina que a gente lê um arquivo gigante aqui e está demorando um tempão. Então, usando o OpenTelemetry, eu criei aqui, se você perceber, uma variável chamada de process file e aqui, se você perceber, eu dei um tracer start, passando o meu contexto e eu dei um nome para essa parte, para essa rotina do meu programa.

**[06:50]** Essa rotina a gente chama de expanse, só para você saber. Então o que está acontecendo? Eu iniciei essa rotina e, obviamente, para eu não ter que ler um arquivo grande, eu fiz o meu programa dormir por 100 milissegundos e depois eu finalizei essa parte. Pessoal, já pensou se para fazer isso com Elastic era uma coisa, com Datadog outra, com Dynatrace outra? Então aqui a gente está utilizando todos os padrões do OpenTelemetry. Então o que acontece? Isso aqui vai poder funcionar com qualquer tipo de vendor, beleza? Então está aqui a nossa primeira rotina complicada, primeira rotina, rotina 1, que é o nosso process file e agora nós temos a nossa rotina 2.

**[07:42]** Olha só a gente inicializando a nossa rotina 2, fazer request HTTP. Então olha só que interessante, para a gente começar essa rotina, eu coloquei aqui, HTTP call, tracer start, igualzinho o que a gente fez aqui, legal? E agora eu chamei ele de request remote json, aqui eu chamei de process file, aqui eu chamei de request remote json. E agora, o que eu vou fazer, deixa eu até colocar aqui localhost, aqui para a gente, o que eu vou fazer? Eu estou fazendo uma requisição para o nosso Node.js, passando inclusive o meu contexto.

**[08:35]** O que significa passar o contexto? Passar inclusive o meu request ID, para garantir que o meu Node.js saiba qual requisição está chegando lá para ele também armazenar, legal? Então eu estou preparando a minha requisição e aqui eu faço o do, ou seja, chamo a requisição, faça o request. Se tiver algum problema, don't fatal, agora eu vou pegar o corpo da requisição, vou esperar 300 milissegundos, porque eu estou preguiçoso, e depois eu vou finalizar esse meu outro spam. Então não sei se você percebeu, aqui eu vou para a rotina número 1 e aqui eu vou para a rotina número 2.

**[09:25]** E agora eu vou para a rotina número 3 ainda aqui com vocês, qual que é? É a nossa render content, o que é o render content? O tempo de ele imprimir na tela o resultado. Então aqui eu vou colocar a rotina 3, que é exibir resultado, legal? E olha só que interessante, essa render content começa aqui, render content start, render content, agora eu vou dormir 200 milissegundos, vou imprimir os headers, o resultado e vou dar um end aqui no meu render content. Então eu não sei se você conseguiu perceber aqui nesse momento, para todo mundo que chamar essa minha função, essa meu HTTP, a gente vai separar por três spans diferentes.

**[10:25]** Diferentemente de quando a gente não tem isso e o sistema só vai ver uma função sendo executada. Aqui eu consigo dar mais granularidade por toda a nossa aplicação. Fechou? No nosso próximo vídeo, o que nós vamos fazer? Nós vamos ver o lado do Node.js aqui para a gente. Maravilha? Então vamos nessa!

---

← [Instrumentação manual vs automática](../m01-open-telemetry/f310-m01-a12-instrumentacao-manual-vs-automatica.md) · [Tracing na pratica com Zipkin](../m01-open-telemetry/f310-m01-a14-tracing-na-pratica-com-zipkin.md) →
