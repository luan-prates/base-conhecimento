---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 11
titulo: "Tour no prometheus.io"
duracao: "08:06"
status: transcrita
conteudo_id: 7161
video_id: "642af3d8-8217-4f1b-bc8b-2d23ee4bc0f9"
temas: []
---

# Tour no prometheus.io

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [PromQL](../m03-prometheus/f309-m03-a10-promql.md) · [Executando prometheus pela primeira vez](../m03-prometheus/f309-m03-a12-executando-prometheus-pela-primeira-vez.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Nos vídeos anteriores a gente deu aquela teoria basicona sobre o Prometheus, mas agora a gente vai começar a colocar a mão na massa. E pra isso, obviamente, eu tenho que passar uma noção básica de como que você se localiza e o que eu quero também é te apresentar o site aí dessa solução. Então, vamos lá! Seguinte, meu povo, esse aqui é o site do Prometheus, prometheus.io. E aqui tá aquela frase que eu falei logo no início, ali pra gente, né? From Metrics to Insights. Então ele fala, trabalho com datas dimensionais, queries poderosas, consigo visualizar bem bacana, consigo trabalhar com storage eficiente, consigo ter várias integrações, a parte de alerta. Então, tem bastante coisa interessante. Se você clicar aqui em Get Started, aqui ele já vai mostrar pra você como que você já faz pra instalar e sair mexendo e tudo mais.

**[00:59]** Mas, mas, mas, a gente vai utilizar Docker quando a gente for trabalhar. Então vai ficar bem bacana de a gente brincar com esse cara. Outra coisa que a gente vai fazer também, utilizando o Prometheus, é instalar ele no Kubernetes pra gente ver do que esse cara é feito mesmo e quais são as métricas que ele trabalha pra gente no Kubernetes. Uma coisa importante aqui pra você se ligar é o seguinte, quando você vai aqui nos conceitos do Prometheus, ele vai mostrar um pouquinho aqui pra vocês a ideia de como que ele modela os dados. É isso que eu queria que você ficasse se ligando. Por exemplo, como que ele modela? Eu tenho o dado e eu tenho labels. Então eu consigo criar essas labels pra que a gente consiga pegar essas informações.

**[01:51]** Ele utiliza o regex pra gente conseguir trabalhar e aqui a gente consegue basicamente se ligar de como que essas coisas funcionam. Então eu tenho o nome da métrica, entre chaves, eu vou passar a label que eu quero trabalhar. Então aqui ele dá um exemplo pra gente. Eu quero pegar as APIs da HTTP Request, então esse é o nome da métrica e esse aqui são dois labels que ele está trabalhando. O método é igual a post e o handler é igual a barra mensagens aqui pra gente. Então isso era só uma coisa que eu queria mostrar aqui pra vocês, mas tem uma parada muito bacana aqui que eu quero trabalhar. Espera um pouquinho. Uma das coisas são a parte de Client Libraries. Então o que são essas Client Libraries? Quando você quer fazer com que a sua aplicação disponibilize dados pro Prometheus. Então eu tenho uma aplicação, por exemplo, em Go e eu quero todas as vezes que ele roda o webserver em Go, ele pega o tempo de resposta, a quantidade de visitas ou qualquer coisa desse tipo. Então eu consigo trabalhar aqui dessa forma. Ele tem quatro pacotes principais, que é Go, Java, Scala, Python e Ruby.

**[03:05]** E aí são não oficiais para essas outras linguagens. Eu já utilizei, só pra você saber. E eu nunca tive problema a parte com Go, com PHP e com a parte de Node.js. Eu nunca tive problema nenhum aí com essas Libraries. Foram bem tranquilos de se utilizar, são bem fáceis. Eu vou dar alguns exemplos, inclusive, pra vocês aí com o Golang, pra que você consiga se ligar. Então a gente tem essas Libraries, essas Libraries ajudam com que a gente pegue métricas de negócio, métricas da nossa aplicação e disponibilize para que o Prometheus consiga pegar. Por outro lado, por outro lado, a gente tem essa parte aqui de exporters e integrations. E aqui que é o mais bacana, porque a gente consegue monitorar as coisas utilizando o Prometheus com os diversos exporters.

**[04:09]** E olha só que maneiro, galera. Tudo isso aqui é exporter, por exemplo, de banco de dados. Ah, eu quero monitorar o MySQL Server, está aqui. Ah, eu quero monitorar o Memcached, eu quero monitorar o MongoDB, eu quero monitorar o Postgres. Então está aqui os Databases. Ele mostra qual que é o oficial que eles criaram, etc. Mas tem uma porrada de exporters para você conseguir trabalhar. Outra coisa, aí ele trabalha com parte de hardware que ele consegue monitorar, aí também parte de Continuous Integration e até o Jira ele consegue trabalhar. Aí a gente tem sistemas de mensagem, ou seja, Kafka, RabbitMQ, Rocket, o German também. Nossa, o German, faz muito tempo que eu não uso esse cara. Então, esses caras aqui são para sistemas de mensageiria, sistemas de Storage, HTTP. Ah, eu quero monitorar o Apache, o HAProxy, o Nginx, o Passenger, o Squid, o Varnish.

**[05:25]** Tudo isso aqui tem exporter. E aí para a parte de APIs. Então, ele consegue ter, por exemplo, monitorar as APIs do Docker Hub, da DigitalOcean, da Azure, da AWS. Então, isso é muito, mas muito bacana mesmo, galera, porque ele consegue monitorar uma API e a gente fica pegando os dados do exporter e o exporter acessa a API. Aí tem para a parte de Login. Ele tem do FluentD, que é muito legal também para trabalhar, e outros sistemas de monitoramento. Até para o do Akamai aqui, é muito bacana. Influx, show de bola.

**[06:10]** Então, galera, já dá para perceber que tem muito exporter. Tem até para Minecraft. Então, pessoal, é muito bacana mesmo você conseguir trabalhar. Pô, essa era um tour que eu queria dar no site aqui para vocês, para a gente dar uma brincadeira, uma brincadeirinha aqui com o Prometheus, somente para você conseguir ter uma ideia do poder que essa ferramenta tem, da quantidade de integrações. Raramente você vai precisar ter um exporter que não está aqui nessa lista. Eu acho bem difícil, mas, novamente, existe a opção de você fazer um pouquinho diferente. Você mesmo criar o seu próprio exporter e tudo mais, mas essa que é a ideia aqui quando você está trabalhando com o Prometheus.

**[07:03]** Show de bola, meu povo! Show de bola! Então, essa que é a ideia desse cara. Espero que vocês tenham gostado desse tour. Um tour bem simples, mas eu queria mostrar basicamente onde as coisas estão. Na parte de Operating, aqui, não é Operating, é Instrumenting, já mostrei aqui para vocês. Aqui, Visualizações. Olha só que maneiro, galera! Ele mostra que ele tem a integração simplíssima aqui com o Grafana. E essa aqui é uma ideia de como o Grafana funciona. A gente vai utilizar, a gente vai instalar o Grafana para que a gente consiga brincar ali, inclusive, com o Prometheus. Beleza? Então, ele mostra o setup de como você faz a configuração, mas a gente vai ver isso aí com muita calma nessa hora. Maravilha?

**[07:52]** Pessoal, era isso que eu queria fazer. E aí, nos próximos vídeos, a gente vai brincar como que a gente instala esse cara, como que a gente tem os primeiros acessos e tudo mais. Um grande abraço para você e até o nosso próximo vídeo.

---

← [PromQL](../m03-prometheus/f309-m03-a10-promql.md) · [Executando prometheus pela primeira vez](../m03-prometheus/f309-m03-a12-executando-prometheus-pela-primeira-vez.md) →
