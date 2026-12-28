---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 14
titulo: "Tracing na pratica com Zipkin"
duracao: "13:48"
status: transcrita
conteudo_id: 9818
video_id: "825bc94d-de3f-4e71-8fa0-b7d618ca34f4"
temas: []
---

# Tracing na pratica com Zipkin

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Visitando nosso código em Go](../m01-open-telemetry/f310-m01-a13-visitando-nosso-codigo-em-go.md) · [Conheça o Projeto Zipkin](../m01-open-telemetry/f310-m01-a15-conheca-o-projeto-zipkin.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, a gente deu uma passeada para o nosso código Go, que vai fazer uma chamada para o nosso código Node, ok? Agora, o que eu vou fazer? Eu quero passear contigo no código Node, que eu tenho aqui uma pasta Node.js, courses.js. O que nós temos aqui nesse código, tá? Muita parte desse código, pessoal, é referente à importação das bibliotecas da OpenTelemetry. Então a gente pega aqui o TracerProvider do OpenTelemetry, a gente precisa do OpenTelemetry Tracing, e nós precisamos também aqui, ó, Console.SpanExporter e Simple.SpanExporter.

**[00:48]** O que que... Processor. O que isso significa? Um cara processa os dados que vão ser, podem ser enviados para algum lugar, e nesse caso vai ser o Zipkin, tá? E o outro cara, a gente consegue até pegar essas informações no console, tá? Então a gente está registrando esses dois caras aqui. Então a gente inicializou o exporter do Zipkin, a gente criou um provider, e nesse provider é onde a gente vai registrar os caras que a gente vai falar. Então nesse caso, o SpanExporter, então eu vou registrar esse cara aqui, legal? E adicionar ele ao meu provider, legal? E o nosso outro ponto é que nós vamos fazer isso da mesma forma que a gente fez aqui em cima, a gente vai fazer com o Zipkin, tá?

**[01:40]** O Zipkin é a ferramenta de tracing distribuído para a gente conseguir ver os tracings, tá? Então o que que eu fiz? Eu chamei esse serviço de CourseService, passei a URL do Zipkin e estou registrando o Zipkin aqui como um provider. Então ó, esse SpanProcessor que a gente colocou aqui, que a gente está utilizando, a gente utiliza, né, a gente passa por parâmetro qual é o provider que a gente vai trabalhar. Um é o nosso SpanProcessor e o outro é o nosso Zipkin aqui pra gente. E agora a coisa fica fácil de entender, mesmo que você não seja um programador JavaScript, tá? A gente vai subir um web server aqui que é o Express, e aqui vai ser o seguinte, quando alguém acessar a nossa URL barra, vão acontecer algumas coisas aqui.

**[02:34]** Primeira coisa, nós vamos esperar um pouquinho. Nós vamos fazer a conexão com o nosso banco de dados SQLite, que já está pronto. Eu tenho um banco de dados SQLite aqui ó, db.sqlite3, e eu vou fazer um SELECT asterisco aqui pra gente. E o resultado desse SELECT asterisco eu vou retornar como JSON, beleza? E vou colocar aqui pra gente na porta 3000. Essa que é a minha ideia principal aqui nesse momento, tá? Então deixa eu até colocar aqui bonitinho pra gente, só pra não ficar um código peioso, que daí fica melhor aqui pra gente inclusive entender.

**[03:19]** Então basicamente, a grande pegada aqui que a gente vai fazer é o seguinte, a gente vai selecionar tudo que tem no banco de dados e retornar aqui no formato JSON. Aqui a gente abriu a conexão com o banco, eu sei que, galera, isso aqui é um código exemplo, né? Eu sei que você não vai abrir a conexão com o banco dentro do próprio Handler, mas eu tô colocando isso aqui como exemplo pra você. Então a gente vai abrir a conexão aqui com esse cara, a gente vai demorar um pouquinho aqui pra gente, e depois disso nós vamos deixar a porta aberta, legal? Então essa é a pegada que a gente vai fazer. Se você perceber, o nosso ponto principal aqui é a gente conseguir pegar essas informações que estão rodando aqui e jogar pro nosso Zipkin, legal?

**[04:09]** Galera, o que nós vamos fazer agora aqui, somente pra você saber, tá? Eu vou entrar aqui, vou dar um node courses.js pra subir essa minha aplicação, legal? Outra coisa que eu vou fazer é subir a minha aplicação em Go ali pra gente. Então eu vou dar um go run main.go e a minha aplicação também tá no ar. A minha aplicação Go tá rodando na minha porta 8888 e a minha aplicação Node tá rodando na porta 3000. A minha ideia é que a minha aplicação Go acesse a minha aplicação Node, pegue aquele JSON e retorne esse JSON nessa aplicação aqui.

**[04:58]** Então a gente tem uma aplicação que consulta um JSON, recebe o JSON de volta e imprime o JSON na aplicação número 1. Vamos ver o que acontece agora aqui? Então nós vamos fazer o seguinte, pessoal. Eu vou rodar localhost 2.8888, vou dar um enter e tenho aqui o meu resultado. Dá até pra ver o rows ali que a gente colocou no Node.js. E agora Wesley, o que tem isso a ver com o que a gente falou de OpenTelemetry? Aparentemente tá tudo normal, concordam comigo? Só que não. Tanto essa aplicação em Go quanto a aplicação em Node, elas são capazes de jogar essas informações de telemetria no Zipkin.

**[05:45]** Então se eu for agora no Zipkin aqui, deixa eu dar uma atualizadinha nesse cara, o que que vai acontecer? Olha só que interessante, pessoal. A gente vai ver que quando eu chamei full cycle platform, que é o nome que eu dei pro root aqui da nossa aplicação, lá na aplicação Go, você vai perceber o que? Que existem 9 spans. O course service aqui é quando a gente chamou individualmente a nossa aplicação em Node.js, só pra você saber. Nós vamos olhar aqui, o tempo de duração dessa minha chamada que eu fiz da minha aplicação em Go foi de 750 milissegundos, quase um segundo, com 9 spans aqui pra gente.

**[06:35]** O que que isso significa? Significa que quando eu der um show aqui, olha só que espetáculo, galera. Deixa eu esconder um pouquinho isso aqui. Olha aqui, a minha aplicação em Go, que eu chamei de full cycle platform, ela gastou aqui, aparentemente, 101 milissegundos para processar o file. Depois disso, ela demorou aproximadamente, nesse span aqui, pra chamar o nosso JSON. Wesley, por que que ela demorou tanto pra esse JSON? Porque a gente botou um sleep lá. Legal? E, quando isso aconteceu, a gente finalmente chamou o método get pra chamar a nossa aplicação Node.

**[07:30]** A aplicação Node, a gente usou o midor lá do Node, pra ele pegar tudo que está sendo chamado e jogar no zipkin. Então, o que que aconteceu? A gente fez uma query, executou o nosso handler aqui pra gente, retornou os dados e depois a gente teve, no outro microserviço em Go novamente, o nosso render content. Olha só que espetáculo, galera. Agora, a gente consegue ver passo a passo de tudo que aconteceu com a nossa requisição. Esse tipo de informação, galera, de telemetria, isso aqui a gente chama de tracing distribuído. Ou seja, eu poderia ter um monte de microserviços, chamando um monte, eu conseguiria ver todo o caminho desses caras.

**[08:21]** Wesley, por que 100 milissegundos aqui? Vamos voltar aqui no VS Code, no meu main.go, eu criei aqui, process file 100 milissegundos. Então, eu criei o nome desse span de process file. Agora, request remote json, 448 milissegundos. Vamos aqui. Request remote json. Eu faço toda chamada e aqui no final eu ainda espero 300 milissegundos. Legal? Porém, quando eu estou esperando 300 milissegundos, tem o tempo da chamada aqui e o Node também está dando uma dormidinha. Então, por isso, que essa chamada inteira aqui está demorando 448 milissegundos.

**[09:09]** Quando a gente chamou o Node, a gente ainda esperou 126 milissegundos, por quê? Porque quando a gente foi no Node, a gente também deu uma esperadinha aqui para a gente. Então galera, se você olhar isso aqui, para quem vai trabalhar com aplicações distribuídas, muda o jogo. Normalmente a gente utiliza sistemas de APM, Application Performance Monitoring, e normalmente os APMs a gente tem esses tracings. Qual que é a grande vantagem dos nossos tracings agora? Eu consigo fazer que no meu único método aqui, na minha única função, eu consiga separar o processamento delas para eu saber qual está demorando mais.

**[10:00]** E aí eu consigo otimizar. Eu sei que essa é 100 milissegundos, eu sei que essa é 300 mais o tempo que ele vai chamar no outro sistema, e eu sei que essa aqui vai demorar mais 200 milissegundos. Então com isso, eu consigo ver o sistema batendo no outro sistema, retornando a requisição e o tempo ainda que ele vai demorar para terminar o restante aqui para a gente, legal? Então pense bem, aqui está 200 milissegundos, se eu chegar agora aqui, por exemplo, na minha aplicação Go, e mudar isso aqui para 100 milissegundos, vou rodar aqui novamente, vou chamar minha aplicação, e agora eu vou buscar no Zipkin de novo aqui, Find a Trace, legal?

**[10:56]** Olha só aqui esse camarada. Aqui agora eu estou batendo 100 milissegundos ao invés daqueles 200 milissegundos. Por que é 101 milissegundos, Wesley? Porque obviamente eu esperei 100 milissegundos, mas tenho tempo de Write to Header, imprimir isso na tela aqui para a gente. Então demorou aqui um milissegundo, meio milissegundo, que é o tempo que a gente teve. Mas de uma forma ou de outra, se você perceber, agora a gente está num outro nível de comunicação entre sistemas. E é isso que eu quero te provocar nesse módulo de OpenTelemetry. Você é totalmente capaz de utilizar esses tipos de resultado para você conseguir trabalhar na sua empresa nos processos que estão trabalhando com o microserviço.

**[11:53]** Pessoal, OpenTelemetry é um sistema que tem muito a crescer ainda. Dá para perceber que muitas linguagens de programação, que são muito utilizadas, ainda não tem todo o suporte. Se você olhar de forma geral, no mínimo todas as linguagens têm a parte de Tracing. Por isso que eu estou mostrando apenas Tracing hoje aqui para vocês, legal? Conforme o tempo for passando, daqui meses e tudo mais, se a gente for tendo mais mudanças fortes na OpenTelemetry, eu vou ter um prazer de mostrar esses outros pontos para vocês. Mas de forma geral, eu queria dar essa palhinha. Não queria ficar apenas num PowerPoint ou mostrando uma tela para você.

**[12:39]** Eu queria poder realmente mostrar como que o OpenTelemetry é capaz de fazer com que você consiga trabalhar. Uma coisa interessante aqui é que da forma como a gente está trabalhando, a gente está trabalhando mandando os dados direto para o Zipkin. Mas eu poderia pegar e mudar o padrão para o Jaeger, eu poderia pegar o padrão e botar um padrão para o Elastic. Então dá para a gente fazer essas brincadeiras aqui também. O nosso principal ponto que eu quero que você entenda é que todas essas bibliotecas que a gente está utilizando nesse momento são bibliotecas open source, bibliotecas num projeto que está em uma alta popularidade pela CNCF e que eu não tenho dúvidas que vai ser questão de tempo para ele se consolidar.

**[13:28]** Maravilha? Pessoal, no nosso último vídeo, que eu vou gravar em seguida agora, eu quero mostrar para vocês as iniciativas e as bibliotecas prontas que a gente tem em relação à parte do OpenTelemetry. Beleza? Então um grande abraço e até o nosso próximo vídeo.

---

← [Visitando nosso código em Go](../m01-open-telemetry/f310-m01-a13-visitando-nosso-codigo-em-go.md) · [Conheça o Projeto Zipkin](../m01-open-telemetry/f310-m01-a15-conheca-o-projeto-zipkin.md) →
