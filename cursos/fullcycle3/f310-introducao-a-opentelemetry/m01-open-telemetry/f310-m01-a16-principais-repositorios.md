---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 16
titulo: "Principais repositórios"
duracao: "05:58"
status: transcrita
conteudo_id: 9819
video_id: "9ff31f13-1f3d-459b-804f-d5ba1843a0b6"
temas: []
---

# Principais repositórios

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Conheça o Projeto Zipkin](../m01-open-telemetry/f310-m01-a15-conheca-o-projeto-zipkin.md) · [Collector-Contrib](../m01-open-telemetry/f310-m01-a17-collector-contrib.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, para a gente finalizar aqui, eu quero te mostrar aqui o repositório da OpenTelemetry, mas eu quero fazer um adendo muito importante para você. Se você acessar aqui o github.com barra orgs barra OpenTelemetry, o barra OpenTelemetry, você vai ver aqui os principais repositórios que eles acabam trabalhando, que é a parte de comunidade, a especificação, os prototypes aqui, porque ele utiliza também protocol buffers e tudo mais, com protocolo otlp, porém, o que acontece também? Quando você for buscar e você quer ver, poxa, a OpenTelemetry ele tem um colector para eu mandar os dados para o Elastic?

**[00:51]** Será que ele tem os dados para o Datadog? Será que ele tem para o AWS Kinesis? Será que ele tem para o CloudWatch? Então como que eu consigo saber? Então aqui está a dica para você. Quando você for aqui em repositórios, você vai ver que vai ter repositório para caramba, instrumentação de .NET, OpenTelemetry.js, etc, mas você vai procurar aqui o OpenTelemetry colector, esse é um cara, e esse cara aqui, vamos dizer, ele é o oficial do OpenTelemetry. Então quando você for olhar aqui e quer ver se os dados que você vai mandar vai poder ser enviado para algum exporter, você vai aqui nessa pasta de exporters e aqui você vai ver os exporters que eles têm.

**[01:41]** Você vai ver que ele está criando o login exporter, o otlp exporter e o exporter helper aqui para ele, que basicamente são os padrões que ele vai trabalhar com exporters. Porém o que acontece? Ao mesmo tempo, se você for olhar aqui no site da OpenTelemetry, você vai ver um OpenTelemetry colector contrib, e esse contrib, ele muda completamente, por quê? Porque eles são as contribuições dos vendors que querem fazer parte do projeto, porque afinal de contas, você vai trabalhar na AWS, a AWS não vai ter nada de OpenTelemetry para você mandar os dados para ela não, então a galera da AWS vai, cria conteúdo, cria código para fazer exporters para que você consiga falar com a AWS, por exemplo, legal?

**[02:37]** Então se você olhar aqui, o OpenTelemetry collector contrib, e se você for agora no nosso exemplo aqui, exporters, olha só a quantidade de exporters e olha só como que a parada muda, olha só, 16 horas, 20 horas, então está tendo alterações constantes. E agora sim você vai ver, ele tem aqui a Alibaba Cloud Log Service Exporter, a AWS CloudWatch, a AWS Kinesis, a Azure, ele tem aqui Carbon Exporter, ele tem aqui o Dynatrace Datadog, o Google Cloud Exporter, você vai ver, tem o InfluxDB, o Jaeger Exporter, o Kafka Exporter, o Locke, que trabalha lá com o Grafana e tudo mais, Exporter, então se você for ver, tem o Prometheus Exporter, o Apache Pulsar, que é um sistema também de string de dados, Exporter, tem o Sentry, então tem um monte de cara aqui, tem o Splunk ali embaixo também, então se você olhar, tem um monte de caras aqui, prontos ou pelo menos semi prontos, para que você consiga utilizar OpenTelemetry neles, então ao invés de você criar implementações, ah não, agora eu vou utilizar o CloudWatch da Amazon, então o que eu vou fazer?

**[04:11]** Eu vou configurar aqui, por exemplo, estou dando um exemplo, tá pessoal? Aqui no meu código Google, ao invés de eu mandar esse camarada para o Zipkin, eu vou mandar para o CloudWatch e aí o que vai acontecer? Os dados já vão cair lá nesse mesmo padrão. Então isso para a gente é muito importante mesmo, vocês conseguirem se ligar, acompanhem o projeto de perto, façam as suas provas de conceito. Esse módulo aqui de OpenTelemetry, ele é um módulo de provocação, ele é um módulo que vai te mostrar como que está o andamento do projeto, como que está o potencial que o projeto em algum momento vai ficar. Obviamente tem muita coisa crua ainda, acredito que deu para você perceber, mas de um jeito ou de outro, é questão de tempo para tudo isso se tornar realidade e você ter uma única forma de trabalhar com telemetria aí nas suas aplicações.

**[05:08]** Beleza? Pessoal, de forma geral era isso que eu queria trazer para você sobre OpenTelemetry. Eu espero que eu tenha pelo menos introduzido a OpenTelemetry na sua mente, para que você consiga de fato entender o que esse cara faz, o que você pode fazer hoje com ele, o caminho das pedras para você começar a brincar e também ter visto na prática um pouco como é que funciona nesse caso, tracing distribuído, os principais repositórios e tudo mais. Beleza? Pessoal, um grande abraço, foi um prazer enorme poder contar com você em mais um módulo aqui para que você pelo menos tivesse essa introdução ao OpenTelemetry.

**[05:53]** Um grande abraço e até o nosso próximo módulo.

---

← [Conheça o Projeto Zipkin](../m01-open-telemetry/f310-m01-a15-conheca-o-projeto-zipkin.md) · [Collector-Contrib](../m01-open-telemetry/f310-m01-a17-collector-contrib.md) →
