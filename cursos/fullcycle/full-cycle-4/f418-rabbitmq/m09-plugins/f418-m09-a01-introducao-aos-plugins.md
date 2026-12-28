---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Plugins"
aula: 1
titulo: "Introdução aos plugins"
duracao: "02:45"
status: transcrita
conteudo_id: 16337
video_id: "97138c51-ccc6-4d98-9cb6-ea982192880e"
temas: []
---

# Introdução aos plugins

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Plugins](f418-m09-plugins.md)

← [Casos de uso para streams](../m08-streams/f418-m08-a25-casos-de-uso-para-streams.md) · [Habilitando e desabilitando plugins](../m09-plugins/f418-m09-a02-habilitando-e-desabilitando-plugins.md) →

## Transcrição

**[00:00]** Neste capítulo, nós vamos trabalhar com os plugins do Web Team Q. Plugins são uma forma de estender a funcionalidade da ferramenta, estender comportamentos. Nós podemos adicionar novos protocolos, mudar funcionalidades, nós vamos falando mais sobre isso ao longo das aulas. Mas é uma parte importante da ferramenta, porque outras ferramentas concorrentes do mesmo segmento não permitem isso. Então você tem que usar a ferramenta como ela é. Por exemplo, ferramentas de cloud normalmente já vão te dar essa solução de fila pronta e você vai ter que adequar totalmente a ela. No caso do RabbitMQ, você mesmo pode criar um plugin para poder mudar alguma coisa, adicionar um novo protocolo e você vai mantendo isso. Então, muitas empresas acabam adotando justamente por essa flexibilidade.

**[00:57]** Nós podemos citar como exemplo categórico de plugin no RabbitMQ o próprio RabbitMQ Management, que é essa interface que permite interagir com as filas, com todas as questões do ReptMQ, porque eu posso ter apenas a ferramenta rodando em que a interação com ela é apenas via command line, isso é o padrão. Mas eu tenho uma interface web que permite administrar todo o sistema, depois nós vamos falar um pouco mais dele, mas ele tem também API REST, enfim. Então, os plugins são uma parte essencial desse ecossistema. Então, com os plugins, nós podemos adicionar monitoramento, se eu quiser colher métricas, ver informações do que está acontecendo com as filas fora do que a gente já tem ali no Wrapped MQ Management, eu posso criar um plugin para isso.

**[01:48]** Adicionar ou modificar protocolos. Nós temos protocolos além do MQP dentro do Wrapped MQ, como o MQTT, o STOMP, enfim. o Stomp, enfim. Podemos adicionar recursos e funcionalidades, como é o caso das filas Streams, que no momento não é algo padrão que vem no RAPTMQ, é também um plugin. Tudo isso é muito simples. Você pode habilitar o plugin, desabilitar, e usar plugins da comunidade, criar os seus próprios plugins conforme você precisa. Já adiantando, é necessário saber Erlang para que você desenvolva isso.

**[02:35]** Mas o objetivo no nosso capítulo é ver alguns plugins e entender essa ideia para que a gente consolide essa parte importante do ReptMQ.

---

← [Casos de uso para streams](../m08-streams/f418-m08-a25-casos-de-uso-para-streams.md) · [Habilitando e desabilitando plugins](../m09-plugins/f418-m09-a02-habilitando-e-desabilitando-plugins.md) →
