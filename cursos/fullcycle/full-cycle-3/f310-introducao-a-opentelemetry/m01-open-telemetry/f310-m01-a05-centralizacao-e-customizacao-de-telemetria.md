---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 5
titulo: "Centralização e customização de telemetria"
duracao: "10:04"
status: transcrita
conteudo_id: 9810
video_id: "9c940ac3-1f0f-4900-83c8-b2f683c6cd50"
temas: []
---

# Centralização e customização de telemetria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Revisitando observabilidade](../m01-open-telemetry/f310-m01-a04-revisitando-observabilidade.md) · [OpenTelemetry Seja bem vindo](../m01-open-telemetry/f310-m01-a06-opentelemetry-seja-bem-vindo.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, a gente falou bastante sobre observabilidade e como esses três elementos acabam se cruzando invariavelmente. Agora, o que a gente vai fazer? Nós vamos falar sobre um outro ponto importante, que existe uma forma, e que é a forma que nós estamos pensando, hoje em dia, em observabilidade, em tornar esses três pontos, utilizando, vamos dizer assim, o conceito de Cloud Native. O que isso significa? Significa que, independente da linguagem de programação, independente do seu provider, ou seja, pode ser um Datadog, pode ser um Elastic Stack, pode ser um New Relic, pode ser o que for, Splunk, não interessa, tá?

**[00:59]** O grande ponto é que a nossa aplicação tem que nascer para a nuvem e, ao mesmo tempo, ela possa ter uma grande flexibilidade de utilizar diversas linguagens, com diversos vendors, para que nós possamos ter e trabalhar com telemetria. Então, a ideia aqui hoje, no final das contas, é pensar em Cloud Native Telemetry. Basicamente, o que eu estou dizendo é que esses dados aqui, eles têm que ser de fácil captura e de fácil utilização, com ferramentas que já estão totalmente prontas para uso. Independente se essas ferramentas são pagas ou se essas ferramentas são open source.

**[01:46]** Inclusive, nesse módulo onde a gente vai falar sobre Open Telemetry, a gente vai conseguir ver exemplos, por exemplo, de ferramentas gratuitas para que nós possamos utilizar Tracing, que eu acho que é aquilo que acaba mais chamando a atenção de muitas pessoas. Legal? Então, vamos lá, galera. Bom, eu acho que o maior desafio que a gente acaba tendo no meio de toda essa história é como que eu consigo centralizar essa informação. Se você pensa bem, aquele exercício mental que a gente acabou fazendo aqui é a minha aplicação deu um problema, então eu tenho que fazer um Tracing e saber aonde deu o problema. Aí eu olho para o log daquele problema e daí no log fala que eu tive problema com banco de dados.

**[02:37]** Daí eu vejo as métricas do banco de dados. Para facilitar todo esse ponto, nós temos que pensar em como que a gente consegue centralizar essas informações. Como que a gente consegue normalizar essas informações. Então, o que acontece? A gente sempre vai precisar, de uma forma ou de outra, customizá-las. E o porquê que eu estou dizendo isso? Porque não adianta. Cada servidor web tem um padrão de log. Cada aplicação que você desenvolve tem um padrão de Stack Tracing diferente. Então, de uma forma ou de outra, a gente tem a necessidade, de alguma forma, de conseguir normalizar essas informações para que essas informações possam ser enviadas, para que elas possam ser parciadas em diferentes lugares e, preferencialmente, de softwares cloud native que vão nos ajudar com toda essa parte de telemetria.

**[03:37]** Maravilha? Então, o que acontece, galera? Como que a gente consegue, por exemplo, customizar essas informações? Hoje em dia, a gente sabe que CPU, memória, rede, esses tipos de coisa, são métricas básicas que a gente acaba tendo e que, inclusive, os cloud providers trazem para a gente. A gente consegue chegar lá, olhar os relatórios, ver como está a CPU, ver como está a memória e tudo mais. Mas, e se eu precisar customizar minha métrica? Quantidade de vendas por minuto, quantidade de cheques por minuto, a quantidade de atendimentos via ticket que eu acabei de realizar por dia, quantas requisições eu estou recebendo por segundo.

**[04:24]** Então, todos esses tipos de informação são métricas que, eventualmente, vão precisar ser customizadas. Não são aquelas métricas que um New Relic ou um Datadog vão trazer prontas para você, porque eles não conhecem o seu negócio. Então, a gente vai precisar, sim, conseguir gerar métricas de negócio de forma intencional e não somente aquelas métricas que a gente recebe das aplicações. Da mesma forma, olha só que interessante, galera. Eu quero poder ter um tracing mais customizado de blocos internos da minha aplicação para garantir que, internamente, a minha aplicação está com performance e garantir que, dentro da minha aplicação, ela está se comportando como eu queria.

**[05:16]** Como assim, Wesley? Como assim? Vamos imaginar o seguinte. Imagina que você tem uma função na nossa aplicação que é retornar uma taxa de juros calculada. Para que nós possamos retornar essa taxa de juros calculada, a gente precisa realizar duas operações na mesma função. Uma, fazer a consulta de uma alíquota, e essa é uma request HTTP, e a segunda, uma vez que nós temos essa alíquota, a gente aplica uma fórmula complexa, e daí a gente retorna essa taxa de juros. Agora vamos imaginar, galera, que você está querendo verificar porque o seu sistema está cada vez mais lento para gerar essas taxas de juros.

**[06:03]** E aí você vai fazer o tracing, usando um Datadog, um New Relic, e ele vai falar o seguinte para você, ó, essa função está lenta, e daí o que você vai fazer, você vai olhar assim para você e vai falar, puxa vida, essa função chama uma API, e essa função realiza um cálculo de juros pesado. Qual desses caras é o que está deixando a minha aplicação lenta, se elas estão dentro do mesmo bloco de execução? Então eu não consigo saber. Então nesse momento, eu tenho a capacidade de conseguir criar blocos de telemetria, falando olha, essa operação para consultar a API começa e termina aqui, e para gerar a taxa de juros começa e termina aqui.

**[06:58]** Isso aí a gente chama de expanse, ou seja, são tempos, blocos de execução que tem começo, meio e fim, legal? Então, se eu tiver isso já no meu código, o que vai acontecer? Eu já estou trazendo dados de telemetria, para que quando eu for analisar o meu tracing, ele vai mostrar de forma separada para mim, o que foi a chamada de API e o que foi o cálculo de juros, ao invés de mostrar uma única coisa, que era informação que a gente não tinha antes. Então, quando a gente consegue gerar tracing de rotinas e blocos internos da aplicação, sua cabeça explode, porque você consegue ter muito mais dados ali para te ajudar.

**[07:45]** Agora, o grande problema de você fazer isso é o seguinte, imagina que você está trabalhando com o Elastic APM, ou seja, um sistema de tracing da Elastic, e a Elastic tem a API dela. Para você colocar esse tracing ali, você vai ter que usar as APIs do Elastic. Amanhã, você conseguiu um novo deal com a Datadog, e a Datadog tem o padrão dela, e aí você vai ter que mudar todo o seu programa para aqueles blocos funcionarem com a Datadog. Isso não está cheirando legal, porque você vai ter esses blocos espalhados no seu código inteiro para você conseguir ter essas informações metrificadas. Como que você vai fazer? Esses são pontos importantes.

**[08:31]** Então, uma vez que a gente tem esse tipo de coisa, a gente vai falar que isso são lock-ins, ou seja, a gente tem vendas de ferramentas no mercado, e essas ferramentas têm a sua própria forma de trabalhar. E hoje em dia, você sendo Cloud Native, no principal, na raiz do negócio, você não pode ter lock-in, ou você não deveria, ou você tem que minimizar ter esse processo de lock-in. E daí, nesse ponto é, como que eu consigo ainda assim colocar todos esses blocos sem depender da Elastic, sem depender da New Relic, sem depender do Datadog, sem depender do Splunk, sem depender de ninguém.

**[09:22]** Onde eu posso trocar, intercambiar quais vendas eu quero trabalhar. Então o OpenTelemetry, você vai ver que daqui pra frente, ele vai te ajudar exatamente nesses pontos. Legal? Então, vamos lá galera, vamos continuar seguindo, tem bastante conteúdo aqui pra você saber. Obviamente, tem muita parte teórica, mas galera, é aquilo que eu digo. Se você não entender conceito, não adianta ver código. Tem gente que já quer chegar vendo código, mas vai ficar boiando. Então é importante você entender esses tipos de coisa. Maravilha? Então é isso aí galera, um grande abraço e até o nosso próximo vídeo.

---

← [Revisitando observabilidade](../m01-open-telemetry/f310-m01-a04-revisitando-observabilidade.md) · [OpenTelemetry Seja bem vindo](../m01-open-telemetry/f310-m01-a06-opentelemetry-seja-bem-vindo.md) →
