---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 6
titulo: "OpenTelemetry Seja bem vindo"
duracao: "03:59"
status: transcrita
conteudo_id: 9811
video_id: "0d5dc5ec-3a43-45e9-a615-ed098a71aff0"
temas: []
---

# OpenTelemetry Seja bem vindo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Centralização e customização de telemetria](../m01-open-telemetry/f310-m01-a05-centralizacao-e-customizacao-de-telemetria.md) · [Site do OpenTelemetry](../m01-open-telemetry/f310-m01-a07-site-do-opentelemetry.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente falou bastante, né, dando o contexto de tudo que acontece nesse mundo da telemetria, né? Parece que nós desenvolvedores, além de termos que desenvolver o nosso código bem feito, não adianta criar um código que a gente não consegue mensurar, né? Agora, uma coisa bem interessante é que, durante todo esse processo, nós tivemos dois projetos extremamente importantes. Um processo, né, um projeto chamado de Open Tracing. A ideia do Open Tracing, no final das contas, era fazer o quê? Conseguir criar um padrão para que todos os tracings, né, para que todo o nosso mecanismo de rastreabilidade fosse igual.

**[00:48]** Dessa forma, a gente não ia ter que fazer uma implementação de tracing para New Relic, outra para a Datadog, outra para a Elastic Stack, outra para a Splunk, etc, etc, tá? Então nesse momento nasceu esse projeto e ele nos ajudou, tá, a conseguir consolidar um pouco melhor esse mundo para não ficar aquela bagunça de lock-in. Ao mesmo tempo, tá, nós tivemos também um outro projeto chamado de Open Census. Agora, o grande ponto é que, naquele momento, o mercado, de forma geral, ele não estava consolidado com esses projetos, né? Os códigos iam sendo publicados, todo mundo precisava de telemetria, muita gente começava a seguir e utilizar essas especificações, esses SDKs e tudo mais, mas, ainda assim, as pontas não estavam amarradas, legal?

**[01:48]** E é por conta disso, pessoal, que surgiu, adivinha quem? Adivinha quem? O nosso projeto Open Telemetry, tá? O Open Telemetry, ele é um projeto que, obviamente, agrega os projetos anteriores, né, do Open Census e o Open Tracing, trazendo muito mais flexibilidade e muito mais um padrão, inclusive, de processamento de informações de telemetria para que você consiga evitar lock-in, para que você consiga coletar essas informações de forma distribuída ou de forma centralizada também. Além disso, o Open Telemetry, ele possibilita ou possibilitará, você vai entender o porquê que eu estou dizendo isso, uma forma de criar espécies de esteiras, de pipelines de processamento de dados de telemetria para você mandar as informações mais importantes que você queira para os seus vendores.

**[02:54]** E não somente para um vendor, você pode mandar para um ou mais vendores. Eu posso escolher, por exemplo, eu quero mandar logs para o Elastic e eu quero mandar tracing para o Jaeger, por exemplo, né? Então esses tipos de coisas são extremamente importantes e é por isso que nós temos hoje o Open Telemetry, tá? No próximo vídeo, a gente vai começar a falar um pouco mais sobre o Open Telemetry, quais são as grandes vantagens que esse cara tem, qual é o status do projeto, a nossa ideia também é a gente visitar o site para você se acostumar com ele, entender também que isso é um work in progress e que em breve, eu acredito que grandes empresas vão cair de cabeça em cima desse projeto.

**[03:43]** Já existem empresas que tudo que está estável no Open Telemetry já estão utilizando, mas ainda tem um bom chão para tudo isso ser consolidado, beleza? Então essa aqui é a nossa ideia quando a gente fala de Open Telemetry.

---

← [Centralização e customização de telemetria](../m01-open-telemetry/f310-m01-a05-centralizacao-e-customizacao-de-telemetria.md) · [Site do OpenTelemetry](../m01-open-telemetry/f310-m01-a07-site-do-opentelemetry.md) →
