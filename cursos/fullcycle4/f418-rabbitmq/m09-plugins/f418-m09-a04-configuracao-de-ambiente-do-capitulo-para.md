---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Plugins"
aula: 4
titulo: "Configuração de ambiente do capítulo para manipular os plugins"
duracao: "02:22"
status: transcrita
conteudo_id: 16340
video_id: "d5da9ade-2866-4b27-9857-4fa28e3a9e29"
temas: []
---

# Configuração de ambiente do capítulo para manipular os plugins

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Plugins](f418-m09-plugins.md)

← [Plugin Management](../m09-plugins/f418-m09-a03-plugin-management.md) · [Plugin MQTT](../m09-plugins/f418-m09-a05-plugin-mqtt.md) →

## Transcrição

**[00:00]** Nesta aula eu quero mostrar a configuração que nós vamos usar para brincar com os plugins aqui desse capítulo. Então eu voltei a configuração inicial, mas criei um docker composto separado aqui de plugins e emul, que eu tenho um node.js, mas dá para usar o node instalado na máquina também, e um rapttMQ padrão. Eu desativei o Capri, todos os plugins, que na verdade só tínhamos o Forum Management e o Stream, então é uma configuração básica novamente. Mas aqui ela está apontando para a pasta do ReptMQ e aí eu vou usar um Dockerfile separado, porque nós já vamos ir habilitando esses plugins por padrão, porque quando você for testar aí na sua máquina não é necessário fazer os comandos, mas se você quiser fazer os comandos manualmente é só mudar o Dockerfile.plugins e desativar a linha que nós vamos criando aqui durante as próximas aulas.

**[01:09]** Então ele vai subir um container bem simples com a mesma versão do que nós já estamos fazendo. No caso aqui eu vou até fazer o .menos-menos build, porque às vezes eu rodo tantas coisas, pelo nome de pasta, que ele pode pegar uma outra versão antiga, então o "-build", ele vai forçar a criar o container zeradinho. Então aqui, vamos rodar um Web Team Queue, plugins list, ele só tem que ter o padrão aqui que esse web dispatch, o Prometheus, o management não tem, o stream, que nós estávamos utilizando os dois aqui. não está presente. Então fica essa configuração. Para vocês também, nós vamos utilizar aqui bastante no curso, que é bom que fica separado do quorum dos streams para que você possa sempre rodar de forma independente e ir praticando o que foi feito aqui no curso.

---

← [Plugin Management](../m09-plugins/f418-m09-a03-plugin-management.md) · [Plugin MQTT](../m09-plugins/f418-m09-a05-plugin-mqtt.md) →
