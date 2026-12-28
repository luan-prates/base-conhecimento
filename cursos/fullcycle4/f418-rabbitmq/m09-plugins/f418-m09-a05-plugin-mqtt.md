---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Plugins"
aula: 5
titulo: "Plugin MQTT"
duracao: "05:28"
status: transcrita
conteudo_id: 16341
video_id: "ec1de7bf-2294-441a-99ae-4c126f8481fd"
temas: []
---

# Plugin MQTT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Plugins](f418-m09-plugins.md)

← [Configuração de ambiente do capítulo para manipular os plugins](../m09-plugins/f418-m09-a04-configuracao-de-ambiente-do-capitulo-para.md) · [Plugin Shovel](../m09-plugins/f418-m09-a06-plugin-shovel.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ver o funcionamento do protocolo MQTT no Web Team Q através do plugin Web Team Q underscore MQTT. Nós vamos ativá-lo daqui a pouco. Esse protocolo é usado muito na área de IoT para permitir que os dispositivos, quaisquer que sejam, se comuniquem com outros, com servidores, enfim. E é utilizado principalmente o padrão PubSub, que nós vimos lá no começo do curso. Aqui nós não temos esse conceito de fila, toda a arquitetura do AMQP, é um protocolo muito leve. É um protocolo muito leve. Ele utiliza o TCP por debaixo dos panos, mas nos pacotes que são trocados são apenas 2 bytes.

**[00:53]** É muito pequeno. Então é um protocolo preparado para redes instáveis, redes limitadas, e nós podemos usar o App Team Q como ferramenta para poder prover esse protocolo. Então se torna muito legal. Tem outras ferramentas para que a gente possa prover esse MQTT, mas é uma ferramenta já consolidada no mercado, dando esse suporte. Por isso que os plugins são muito importantes. Vamos agora ver isso funcionando no VSCode. Então, eu posso rodar o comando de ReptMQ Plugins Enabled, mais o nome do plugin, mas aqui eu já quero adicioná-lo justamente na imagem, então ele já vai subir com esse plugin devidamente habilitado. E no Docker Compose é necessário habilitar a porta do MQTT, que é 1883.

**[01:44]** Como eu vou rodar no Node da minha máquina e não nesse container aqui, se não tiver essa porta ele não vai funcionar. Então eu fiz um exemplo com o Node.js e para poder trabalhar com esse protocolo no Node é necessário instalar aqui o MQTT. Então você faz npm install mqtt, ele tem suporte também a TypeScript, enfim. E aqui nós temos um exemplo muito simples de publicação e consumo. Então aqui nós nos comunicamos lá com o ReptMQ através do MQTT mais toda a string de conexão, usuário e senha, arroba localhost na porta 1883. E aqui na publicação, nós temos que passar dois parâmetros, tópico e a mensagem.

**[02:37]** O tópico é o que os outros vão ouvir. Então, lembrando que nós temos aqui o padrão PubSub. Nós já falamos dele. O RaptimeQ trabalha com ele usando o AMQP, mas aí numa abordagem bem mais complexa. Aqui nós não temos fila. Os outros se inscrevem, vão publicar, os eventos vão sendo capturados, mas se o consumidor do outro lado não estiver ativo, ele vai perder os eventos que estão sendo publicados. Do outro lado, aqui no consumo, também faz a conexão, faz a inscrição ou nos tópicos que você quer e depois no evento de um message quando é recebida a mensagem, aí tem o tópico e a mensagem.

**[03:33]** Aí você faz alguma coisa. Vamos fazer aqui o início do consumidor não tem nenhuma mensagem, ele já vai mostrar aqui no painel do WrappedMQ a fila do MQTT, não é possível criar nada por aqui, mas quando você cria ele esse canal ela é mostrada, veja que ela está sendo mostrada aqui como Durable e exclusiva, isso significa que caso, quando essa conexão terminar, ela vai ser removida daqui. Em questão de conexão, também nós temos a conexão que foi feita, mostra que é MQTT, isso é importante porque como o ReptMQ é esse coringa você pode ter MQTT, Streams, Quorum, Clássica, um monte de coisas e também ele colhe algumas métricas do MQTT também que é importante para poder analisar e ver o cenário que está acontecendo dentro da ferramenta.

**[04:49]** Vamos fazer aqui então a publicação. Algo bem simples, aqui eu recebi a mensagem, posso fazer o que eu quiser. Enfim, ele não vai mostrar mais nada, então nós não temos aqui um suporte específico para MQTT, pelo menos ainda não no momento, mas já são algumas informações que são relevantes. Então é muito legal ter esse suporte também, o RabbitMQ é muito utilizado com esse plugin. O plugin adiciona, estende qualquer tipo de funcionalidade do RabbitMQ que a gente quiser.

---

← [Configuração de ambiente do capítulo para manipular os plugins](../m09-plugins/f418-m09-a04-configuracao-de-ambiente-do-capitulo-para.md) · [Plugin Shovel](../m09-plugins/f418-m09-a06-plugin-shovel.md) →
