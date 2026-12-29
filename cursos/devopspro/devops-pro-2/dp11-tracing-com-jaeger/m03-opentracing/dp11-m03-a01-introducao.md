---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Tracing com Jaeger"
modulo: "OpenTracing"
aula: 1
titulo: "Introdução"
duracao: "07:50"
status: transcrita
conteudo_id: 233
video_id: "7a6fbf58-a060-42bd-b0fb-f0207a741ab3"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Tracing com Jaeger](../dp11-tracing-com-jaeger.md) › [OpenTracing](dp11-m03-opentracing.md)

← [Instalação no Kubernetes - Ambiente em Produção](../m02-instalacao/dp11-m02-a03-instalacao-no-kubernetes-ambiente-em-producao.md) · [OpenTracing e Jaeger - Exemplo Prático](../m03-opentracing/dp11-m03-a02-opentracing-e-jaeger-exemplo-pratico.md) →

## Transcrição

**[00:00]** Bom, então agora que você já instalou o Jager, sabe como funciona o Jager como ferramenta para armazenar os dados de tracing, nós temos agora que entender como implementar o tracing nas nossas aplicações. E a ferramenta que eu vou utilizar aqui vai ser o Open Tracing. O Open Tracing, como eu falei, é uma padronização, especificação de API, frameworks e bibliotecas para que você implemente nas plataformas, possibilitando a implementação do tracing. O Open Tracing, como é uma especificação, tem ali todos os elementos que precisam ter para tracing, todas as operações e existem as implementações em cada linguagem de programação então eu tenho o open três implementado para gol para javascript para java para python ruby php objetivo e se tem aqui embaixo é o site do penteado como eu Open Tracing, ele foi unificado junto com o OpenCensus criando o OpenTelemetry mas esse cara a gente vai falar futuramente certo? mas aqui embaixo você consegue ver os projetos no GitHub, deixa eu aumentar aqui um pouquinho você consegue ver aqui os projetos com as implementações do OpenTracing então você consegue utilizar o Open três sim em várias linguagens é uma ferramenta muito utilizada para que você implemente o três nas suas aplicações assim como também o Open telemed certo mas é importante saber

**[01:42]** os elementos que formam a especificação do Open Tracing. O que precisa ter, o que você vai trabalhar para ter efetivamente o Tracing. No Open Tracing eu tenho alguns elementos que vão fazer com que eu trabalhe com o Tracing. Esses elementos eu já falei antes que são o Tracing, o Spam e o Spam Context. Agora vamos entender esses caras em mais detalhes. O Tracing, como eu falei, é todo o fluxo de um processo transitando ali pelos microserviços. Então o Tracing representa o início da requisição, quando você faz a requisição, até chegar ao resultado, até chegar ao retorno dessa operação.

**[02:28]** Vai representar todo o fluxo da operação. E dentro do trace, eu vou ter os spans, que representam chave-valor, que eu consigo armazenar dados sobre aquele spam, sobre aquele trecho do fluxo. E também tenho o log, que também são elementos chave-valor, onde eu represento eventos. A diferença da tag e do log é que eu tenho ali no log um tempo. Eu tenho ali um tempo exato que aconteceu aquela operação. Então, o log trabalha baseado em linha do tempo. A tag, ela, na verdade, não funciona com linha do tempo.

**[03:16]** Certo? Então, para você trabalhar com as tags e com os logs, eu tenho uma padronização. Porque quando você trabalha com o uso de tags, você vai ter ali elementos relacionados a algum dado daquele spam. Como por exemplo, qual foi o meio de comunicação? Foi o meio de comunicação HTTP? Isso aqui é um método GET? É um método POST? Eu estou acessando um banco de dados? qual banco de dados que eu estou acessando? Tudo isso você vai colocar ali nas tags e para isso existe uma padronização, até para facilitar a consulta dessas tags, porque você vai utilizar tags para filtrar expand, você vai utilizar tags para filtrar as operações que você quer visualizar e o log você vai visualizar o evento que aconteceu então aqui ó eu tenho essa tabela deixa eu mostrar aqui ó que são alguns padrões que você pode colocar de dados numa tag componentes eu tô utilizando o Django se eu tô utilizando o gRPC a instância no caso de um banco de dados no caso aqui ó tipo do banco eu tô utilizando caçandra rede usuário que tá fazendo a operação se teve erro aqui o http método para colocar o método se eu tô utilizando um guete eu tô utilizando um post um post, o status code, se ele retornou 200, se ele retornou 404, enfim, eu tenho aqui vários dados que eu posso inserir já na minha tag dentro do meu spam, e isso aqui, como falei, vai servir como filtro para você buscar ali algum evento, buscar ali um fluxo

**[05:01]** que aconteceu em algum microserviço, você vai utilizar isso para filtrar no IEG. A gente vai ver isso depois. Certo? E no log, mesma coisa. Eu tenho aqui também a padronização para log. Tem aqui o erro, o tipo de erro, o objeto de erro, o evento, a mensagem, a stack. Certo? Eu vou colocar esses links aí junto na plataforma para você entender esses padrões e implementar também na sua aplicação, certo? Então, o spam representa uma operação específica do fluxo em um serviço. Você vai ter a tag para elementos, chave e valor que não tem base de linha do tempo e o log eventos baseados em linha do tempo naquele determinado spam.

**[05:49]** E você vai utilizar muito a tag para filtrar baseado nessa chave e nesse valor que você insere. Já o spam context ele é diferente, ele carrega as informações referentes ao tracing, referente outros espantes para os pais futuros isso aqui vai me ajudar até a rastreabilidade dos meus espantes formando o meu três então qualquer elemento que eu preciso ter em todos os espantes de um determinado três eu vou armazenar no spam context que elementos são esses o trace id porque eu preciso ter o id desse fluxo inteiro para poder registrar os spans e saber que cada spam é determinado a um trace e qual trace que ele tá vinculado e eu também tenho o spanamID, qual é o Spam que vai gerar origem aos próximos Spams.

**[06:48]** Então, o TraceID e o SpamID você vai ter sempre no SpamContent. O Baggage, que é um outro item que você pode ter, é opcional, são elementos chave valor, em que você vai armazenar algum dado que precisa estar em todos os spans, em tudo relacionado àquele Trace. Então, novamente, eu tenho o span que representa o fluxo de execução de um serviço, onde eu tenho as tags e os logs. Eu tenho o span context, que vai transitar as informações referentes ao Tracing para todos os Spams e todos os serviços. E com isso eu vou ter a rastreabilidade. Então, Trace ID e Spam ID vai estar sempre no SpamContext.

**[07:38]** E eu tenho também o Trace que representa todo o fluxo, certo? Esses são os elementos fundamentais quando se vai trabalhar com Tracing e que o Open Tracing implementa.

---

← [Instalação no Kubernetes - Ambiente em Produção](../m02-instalacao/dp11-m02-a03-instalacao-no-kubernetes-ambiente-em-producao.md) · [OpenTracing e Jaeger - Exemplo Prático](../m03-opentracing/dp11-m03-a02-opentracing-e-jaeger-exemplo-pratico.md) →
