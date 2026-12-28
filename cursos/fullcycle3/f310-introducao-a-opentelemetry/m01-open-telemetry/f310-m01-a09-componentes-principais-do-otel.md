---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 9
titulo: "Componentes principais do OTEL"
duracao: "09:24"
status: transcrita
conteudo_id: 9813
video_id: "115a8ee2-11f8-473b-a8fb-fa2706d2781c"
temas: []
---

# Componentes principais do OTEL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [O que é OpenTelemetry](../m01-open-telemetry/f310-m01-a08-o-que-e-opentelemetry.md) · [Navegando pelo opentelemetry.io](../m01-open-telemetry/f310-m01-a10-navegando-pelo-opentelemetry-io.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, a gente falou sobre o que é OpenTelemetry. Eu acho que agora ficou um pouco mais claro sobre o que é o OpenTelemetry. Mas não adianta apenas você entender o que é. Como que essa parada é dividida, quais são os principais componentes quando nós estamos falando sobre OpenTelemetry. Vamos lá. Primeira coisa que você tem que entender, que antes de você criar qualquer coisa e principalmente criar algo que vai poder ser implementado em diversos vendors e em diversas tecnologias, o primeiro de tudo é que você tem que ter especificação. Sem especificação, tudo vira uma bagunça e você não tem um padrão. Então antes de você querer adotar e escrever qualquer coisa, você tem que ter especificação.

**[00:50]** E é por isso que um dos principais componentes do OpenTelemetry é a especificação. O outro ponto aí é que você vai perceber que essa especificação pode ser subdividida. Ou seja, os dados, inclusive o formato desses dados de telemetria que a gente vai trabalhar. Também as especificações das SDKs. Ou seja, quando eu for trabalhar com Go, vai ter um pacote de Go para OpenTelemetry. Quando eu for trabalhar com Java, vai ter ali também o pacote de Java para eu trabalhar com OpenTelemetry. Quando eu for trabalhar com .NET, quando eu for trabalhar com JavaScript. Então isso para a gente é muito importante.

**[01:36]** Então o OpenTelemetry não traz apenas uma especificação de como você deve trabalhar, assim ele também traz os pacotes prontos para você poder utilizar. E por outro ponto também são as APIs. Por que eu estou falando em APIs? Porque a gente tem itens ali como coletores e coisas desse tipo que vão ter que ter a mesma usabilidade. Lembrando pessoal que API significa Application Program Interface. Isso não significa que é um Endpoint apenas. Até mesmo a forma de você utilizar, chamar métodos, chamar funções dentro da sua aplicação, isso também são APIs.

**[02:22]** Só para você não esquecer disso. Tem muita gente que nasceu na época que APIs eram algo Endpoints REST, mas as coisas não são apenas isso, beleza? Outro ponto de componentes principais da OpenTelemetry, a gente falou sobre as especificações e agora a gente vai falar sobre os Collectors, tá? O que é o Collector? Vamos lá galera, o Collector é um agente ou ele é um serviço. Como assim galera? Porque o Collector vai ser a peça fundamental para pegar os dados de telemetria que a sua aplicação gerou, pegar para ele, para ele poder processar, para ele poder enviar para outras aplicações, para outros vendores.

**[03:13]** Porém, você vai perceber, a gente já vai falar disso, que ele pode ser um agente que vai ficar rodando ali na sua aplicação, ele vai poder ser um agente que vai ser um Sidecar ali junto com você, ou ele vai poder ser um Service, um serviço separado só de Collector. A gente já vai falar disso, tá? Outra coisa que o Collector é, ele é um Pipeline, como assim? Ele pode receber um dado, pegar esse dado, transformar dessa forma, receber esse dado que foi transformado, mexer com esse dado de novo e ele vai seguindo vários momentos até que os seus dados estejam prontos para ele fazer o envio para o seu vendedor, tá? Vamos imaginar que, por exemplo, você quer exportar dados da sua aplicação com logs e de repente, sei lá, no log caiu o cartão de crédito do cara.

**[04:06]** Eu quero dar um Redacted, eu não quero mandar isso guardar nos meus logs, então eventualmente eu posso fazer isso com Pipeline, tá? Outra coisa, esse Pipeline, ele pode ser no formato de recebimento das informações, quanto no processo de processamento da informação. Então olha só que interessante, o Pipeline, ele tem etapas, tá? E essas etapas são três. Um, como que eu recebo os dados, como eu processo os dados e como que eu exporto os dados, né? Eu tenho os Receivers, os Processors e os Exporters, tá? Então isso pra gente é muito importante você conseguir entender esses camaradas no meio da história. Legal? Um dos pontos importantíssimos aqui é que o nosso Collector, ele é Vendor Agnostic.

**[04:59]** O que que isso significa? Não interessa qual é o Vendor que vai receber as informações, não interessa se é a Datadog, não interessa se é a New Relic, não interessa se é a Elastic, não interessa se vai ser o Splunk, não interessa que vai ser o XPTO, se vai ser o Jaeger, se vai ser o Zupkin, não interessa quem vai ser, porque se todos esses caras seguirem esses padrões da Open Telemetry, a gente vai conseguir inclusive ter a opção de chavear esses nossos Vendors. E isso vai dar um poder muito grande pra gente, porque a gente não vai ter mais aquele lock-in chato no nosso Vendor e a gente vai conseguir usar, às vezes, os Vendors pros trabalhos certos. Eu vou dar um exemplo. Eu conheço muita gente que usa o Datadog, principalmente pra parte de rastreabilidade e métricas.

**[05:49]** Porém, eu conheço pessoas que, além de usarem o Datadog, usam o Elastic pra logs. Então nesse momento, eu consigo fazer coisas semelhantes quando eu estou trabalhando com o Collector aqui no nosso Open Telemetry. Legal? E uma outra coisa aqui que nós temos sobre componentes principais, são bibliotecas. A gente falou de especificação, de Collector, os tipos de Collector e agora a gente vai falar de bibliotecas. Essas bibliotecas, elas também têm que ser Vendor Agnostics. Por quê? Porque ela vai ter que funcionar, de forma geral, independente de qualquer Vendor. E você vai ver que nós vamos ter diversos tipos de adapters que vão nos ajudar no meio desse caminho.

**[06:36]** Nós temos, inclusive, um repositório do Open Telemetry, onde tem as libs padrões, e você tem o Open Telemetry contrib, onde você tem diversos outros Vendors que colocam as informações para serem utilizadas junto com o Open Telemetry. Legal? Outra coisa que você vai perceber é que a gente vai ter tantas bibliotecas de tracing e logs aqui pra gente, e também de auto-tracing. O que isso significa, galera? É o seguinte, pessoal, você vai perceber que existem muitas linguagens de programação, que você consegue injetar coisas no comportamento, em tempo de execução, para ela ter auto-instrumentação.

**[07:23]** A gente vai falar um pouquinho disso depois, mas, basicamente, é como se você não precisasse ficar fazendo coisa manual no seu código para gerar dados de telemetria. O próprio agente, ali naquele momento, e essas bibliotecas vão nos ajudar a gerar essas informações. Legal? E tem uma coisa que é bem interessante, tá? Aqui eu coloquei logs como draft. Por que eu estou dizendo isso, pessoal? O Open Telemetry é um projeto que é um work in progress, ou seja, ele está sendo desenvolvido, e a velocidade que ele é desenvolvido não é necessariamente a mais rápida. Por que eu digo isso? Porque, imagina, um projeto que tem que gerar um padrão para tudo conter tipo de vendor, um projeto que vai ter que gerar especificações, SDKs e APIs para tudo conter linguagem de programação.

**[08:18]** Então, o que vai acontecer? Você vai perceber que, em determinadas linguagens de programação, você vai ver que a parte de tracing está estável, a parte de métricas está em alfa, a parte de logs não foi implementada, ou vice-versa. A gente já vai dar uma navegada no site aqui, e você vai perceber esses tipos de coisas. Então, agora, no nosso próximo vídeo, eu quero dar uma navegada no site do Open Telemetry para que você dê uma olhada, para a gente dar uma, vamos dizer, fuçada lá, para que você veja essas diferenças, vê o que está pronto, o que não está pronto. Provavelmente, inclusive, no momento que você está vendo esse vídeo, algumas outras coisas já estejam prontas, mas é importante você saber que o Open Telemetry é um projeto que está sendo desenvolvido continuamente.

**[09:14]** Maravilha? Então, vamos lá, vamos no site do Open Telemetry para que nós possamos entender direito do que esse projeto é capaz. Vamos nessa!

---

← [O que é OpenTelemetry](../m01-open-telemetry/f310-m01-a08-o-que-e-opentelemetry.md) · [Navegando pelo opentelemetry.io](../m01-open-telemetry/f310-m01-a10-navegando-pelo-opentelemetry-io.md) →
