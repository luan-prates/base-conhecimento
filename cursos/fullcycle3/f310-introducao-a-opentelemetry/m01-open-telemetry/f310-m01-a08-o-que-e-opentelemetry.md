---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 8
titulo: "O que é OpenTelemetry"
duracao: "04:35"
status: transcrita
conteudo_id: 9812
video_id: "c94f0da6-1f77-4b9a-ac70-bcfce158c9f1"
temas: []
---

# O que é OpenTelemetry

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Site do OpenTelemetry](../m01-open-telemetry/f310-m01-a07-site-do-opentelemetry.md) · [Componentes principais do OTEL](../m01-open-telemetry/f310-m01-a09-componentes-principais-do-otel.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que vocês entenderam o contexto, por isso que eu tive que dar aquela volta, não adiantava eu já cair aqui e sair falando um monte de coisa, era importante a gente entender esse contexto, mas agora, especificamente, eu quero falar com você sobre OpenTelemetry, ok? Então vamos lá. O que é o OpenTelemetry, afinal de contas? O OpenTelemetry é um framework de observabilidade para softwares cloud native, ou seja, tudo que você precisa para trabalhar com observabilidade, ou seja, log, tracing e métricas, o OpenTelemetry tem o objetivo de cuidar para você, ok?

**[00:48]** Uma outra coisa que o OpenTelemetry é, ele é um conjunto de ferramentas, é isso mesmo, ou seja, ele disponibiliza para a gente APIs e SDKs, ou seja, Software Development Kits, ou seja, diversos pacotes, bibliotecas, para a gente pegar e sair utilizando, trabalhando no padrão da OpenTelemetry para a gente, legal? Uma coisa super interessante também, o que é o OpenTelemetry é o seguinte, o OpenTelemetry trabalha em aspectos interessantes, olha só que interessante, ele trabalha com instrumentação, a gente vai falar o que é instrumentação, geração, coleta e exportação de dados de telemetria.

**[01:38]** Wesley, vamos devagar, o que é instrumentação? Lembra que eu falei para você que eu poderia customizar, por exemplo, os meus spans para eu saber qual pedaço da minha função está performando melhor, ou seja, eu estou adicionando código no meu código, para que eu consiga pegar essas informações do que está sendo executada, para eu ter dados, para eu conseguir metrificar, para eu ter dados, para eu conseguir visualizar o que está acontecendo melhor na minha aplicação, isso é instrumentação. Depois a gente vai falar sobre instrumentação manual, instrumentação automática, mas está tudo bem. O que é geração, galera? A OpenTelemetry, no final das contas, ela ajuda a partir do que está no seu código, ela gerar dados para utilizar como telemetria, legal?

**[02:31]** Agora uma coisa, preste bem atenção, olha só que interessante, uma coisa é a sua aplicação gerar dados, outra coisa é você ter um local que vai coletar os dados dessa aplicação, inclusive a gente vai falar mais sobre isso, que é o famoso Collector, o OpenTelemetry tem um camarada chamado Collector, que ele vai pegar os dados gerados e vai coletar esses dados gerados, e o mais interessante desse momento é que esse Collector vai poder processar essas informações e escolher onde essas informações vão ser exportadas, então o Collector recebe os dados gerados e exporta esses dados para o vendor que vai utilizá-los para mostrar as informações que você está querendo.

**[03:21]** Então olha só que interessante, trabalha com observabilidade para softwares Cloud Native, é um API, tem SDK, trabalha com coleta, exportação de dados, geração de dados de telemetria também para a gente. É um projeto que nasceu e está sob a chancela da CNCF, ou seja, a Cloud Native Computing Foundation. Quando a gente vê que esse projeto está embaixo da CNCF, a gente pode acreditar que provavelmente esse projeto raramente vai morrer facilmente, então isso dá mais tranquilidade para as empresas, inclusive, serem adopters desse projeto.

**[04:08]** Inclusive muitas empresas hoje em dia já estão adotando esse projeto, mesmo com tanta coisa ainda que falta terminar. Eu vou explicar o porquê disso aí logo, logo, tá pessoal? Então essa que é a ideia quando nós estamos falando sobre OpenTelemetry. No próximo vídeo nós vamos falar sobre quais são os componentes principais quando a gente está falando sobre OpenTelemetry. Então vamos lá.

---

← [Site do OpenTelemetry](../m01-open-telemetry/f310-m01-a07-site-do-opentelemetry.md) · [Componentes principais do OTEL](../m01-open-telemetry/f310-m01-a09-componentes-principais-do-otel.md) →
