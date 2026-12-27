---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 7
titulo: "Enviando traces para o Jaeger via OTLP"
duracao: "08:20"
status: transcrita
conteudo_id: 18754
video_id: "1f60b28b-b714-4d5c-b01d-e31f297f6f6e"
temas: []
---

# Enviando traces para o Jaeger via OTLP

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [OTEL - Show me the code](../m07-observabilidade/fc11-m07-a06-otel-show-me-the-code.md) · [Enviando traces para o Langfuse via OTLP](../m07-observabilidade/fc11-m07-a08-enviando-traces-para-o-langfuse-via-otlp.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai ver um pouquinho mais na prática, inclusive, sobre o poder que a gente acaba tendo quando a gente utiliza, por exemplo, um OpenTelemetry pelo fato de você poder trabalhar com múltiplos backends ou providers da parte de telemetria, de visualização e etc. Então eu criei um exemplo aqui de forma geral bem interessante. Por quê? Porque existem duas ferramentas famosas, vamos dizer assim, para trabalhar com observabilidade em relação a dashboard, visualização e etc. Uma que é extremamente simples e conhecida no mercado para quem já trabalhava com observabilidade já faz um bom tempo, que é o famoso Jaeger, tá? E um outro cara que é uma stack bem grande, né?

**[00:54]** trabalha com muita coisa e não apenas observabilidade, que é o Langfuse. O Langfuse é uma plataforma focada para a parte de A, onde tem diversos recursos e a parte de observability é apenas mais um desses recursos. Então, qual que foi a ideia aqui? Depois eu vou fazer exatamente como eu fiz com os outros vídeos, de trás para frente. Então, o que acontece? Primeiramente, se você olhar aqui... Eu comentei a parte de public e secret key aqui no LangFuse, tá? E o host, né? Que é o OpenTelemetry Export Endpoint aqui, onde a gente tem. Eu passei o URL, tá? Do Jaeger, tá? E só pra você saber, eu tô trabalhando com Docker.

**[01:41]** Então, quando você sobe o Docker Compose, você pode rodar um --profile Jaeger. E aí, ele vai subir também a stack do Jaeger. Se você fizer com o LangFuse, vai acontecer a mesma coisa. Assim, quando você subir o sistema pela primeira vez, você não vai precisar subir essas stacks de observabilidade para você testar, tá? Mas quando você quiser, você sobe ali com --profile. Vou deixar sempre aí tudo no README do projeto, quando você baixar o repositório, tá? Mas o ponto principal aqui é o seguinte, tá? O OpenTelemetry, basicamente, o que ele vai fazer no meio de toda essa história? Ele vai pegar todas aquelas informações, aqueles spans, o tracing de forma geral, e ele vai mandar, aqui nesse caso, para uma URL num formato, num protocolo já pré-especificado. Então, o Jaeger, aqui, ele consegue receber as informações nesse formato que o OpenTelemetry consegue fazer. Então, o que acontece é o seguinte, se eu chegar aqui na minha aplicação e fizer uma pergunta, qual nível de suporte é melhor?

**[02:58]** Vamos colocar assim, uma pergunta aqui de forma geral. Aqui ele deu ali, qual plano você se refere? Plano Enterprise. Vamos lá. E agora ele está pensando aqui para a gente. Beleza. Ele pensou e provavelmente aqui trouxe a resposta que a gente estava esperando aqui para a gente. Beleza? Agora, o que acontece? Vamos imaginar que eu quero ter mais informações sobre quanto tempo demorou cada etapa. E não só isso. Eu quero conseguir amarrar uma etapa na outra.

**[03:43]** Antes a gente tinha feito isso através de um JSON que você viu, mas... Assim, obviamente, você não tem uma clareza muito grande. As ferramentas que são utilizadas para resolver esse tipo de problema, elas realmente conseguem mostrar para a gente de uma forma muito mais clara. Então, se você for aqui, aqui é a ferramenta, a plataforma do Jaeger. E se eu selecionar aqui, você vai ver que ele já tem aquele meu FC aí, a Reg API, porque é o nome que eu estou dando ali para a minha aplicação. Vou dar aqui um Find Traces e aqui você vai ver que eu tenho alguns Tracings que acabaram aparecendo aqui para mim, tá? A primeira coisa aqui nesse caso, você vai perceber que eu tenho um cara com dois Spans, mas eu tenho um outro cara aqui com cinco Spans.

**[04:31]** Vou clicar nesse cara aqui. Se você olhar aqui nesse momento, a gente tem algo que, de forma geral, ele é bem interessante. Por quê? Porque lembra que eu falei que a gente estava dando um nome do AI Reg Pipeline, que pegava o pipeline como um todo? Então, aqui você consegue ver, na realidade, desde o início até o final, o tempo que demorou essa requisição. Mas o ponto aqui importante é... Quanto tempo demorou cada etapa? E agora aqui que a parte de observabilidade acaba ficando bonita. Por quê? Porque quando eu clico aqui nesse span, eu consigo abri-lo. E se eu clico aqui, por exemplo, em tags, aí eu consigo ver aqui, app docs. usar o termo exato, precisa de clarificação, aqui foi a segunda resposta, na segunda interação, o plano enterprise, o tempo que ele demorou, o escopo que ele estava, o tipo de span, porque é um span interno, porque acontece dentro da própria aplicação.

**[05:29]** Se eu for aqui no retrieval, eu vou ter as informações aqui de retrieval, de como que aconteceram. Se eu for aqui na parte de API, eu consigo também verificar como é que foi essa parte de API. aqui nesse caso por conta do re-ranking que a gente teve, então se você começa a perceber, Agora eu começo a entender cada etapa da minha requisição. E se eu chegar aqui na parte de generation, answer generation, aqui eu vejo o tempo que demorou, se teve resposta, o total de tokens, qual foi o modelo, input, output, o escopo, app.reg, internal aqui para mim. Então quando você começa a olhar as coisas dessa forma, você consegue realmente entender...

**[06:18]** o que está acontecendo com a sua aplicação. E eu acho que esses pontos são um dos pontos mais importantes, porque com isso você consegue medir cada etapa do processo. E novamente o que eu queria trazer, o que a gente está vendo aqui e essas etapas que a gente está mostrando. Isso foi colocado de forma intencional. Então, o que isso significa? Que nós escolhemos quais etapas a gente resolveu colocar a parte de tracing. Então, isso aí é importante. Outra coisa importante também que talvez você deva estar perguntando, se você nunca trabalhou com OpenTelemetry, se você olhar, a minha aplicação está mandando direto as informações para o Jaeger, aqui nesse caso. Porém, o OpenTelemetry possui algo chamado de Collector, que pode ser um serviço do lado da sua aplicação.

**[07:11]** Ele funciona como um sidecar proxy, ou ele pode ser um servidor onde você manda as informações para esse collector, esse collector ele decide, formata e organiza as informações para onde elas vão ser enviadas, em quais casos, se ela vai enviar log, se ela vai enviar tracing, se ela vai enviar as informações que você está querendo. Então, desse jeito que a gente está falando, a gente está falando direto com o backend, nesse caso o Jaeger, mas com OpenTelemetry conforme você... vai querendo avançar daí, é um ponto mais específico, você tem essas outras opções onde você pode escolher. Inclusive, você escolhe o modo sampling. Ou seja, você não precisa necessariamente mandar 100% dos seus tracings, porque você vai ter um overhead. Então, ele vai fazendo por base de amostras para você também ir verificando.

**[08:00]** Então, esse é um ponto importante, mas perceba, tá? Somente pelo fato de eu utilizar o SDK do OpenTelemetry, basicamente, eu não precisei fazer nada ali no Jaeger, a não ser colocar a URL dele. No próximo vídeo, a gente vai fazer a mesma coisa, mas com o LangFuse, beleza? Então, vamos nessa!

---

← [OTEL - Show me the code](../m07-observabilidade/fc11-m07-a06-otel-show-me-the-code.md) · [Enviando traces para o Langfuse via OTLP](../m07-observabilidade/fc11-m07-a08-enviando-traces-para-o-langfuse-via-otlp.md) →
