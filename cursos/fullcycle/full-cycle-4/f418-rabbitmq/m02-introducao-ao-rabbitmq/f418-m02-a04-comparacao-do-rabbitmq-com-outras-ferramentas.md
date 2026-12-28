---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Introdução ao RabbitMQ"
aula: 4
titulo: "Comparação do RabbitMQ com outras ferramentas"
duracao: "03:16"
status: transcrita
conteudo_id: 15872
video_id: "1e9f5e6d-2cbb-4179-afef-d43cb49b14a1"
temas: []
---

# Comparação do RabbitMQ com outras ferramentas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Introdução ao RabbitMQ](f418-m02-introducao-ao-rabbitmq.md)

← [O protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a03-o-protocolo-amqp.md) · [Casos de uso comuns do RabbitMQ](../m02-introducao-ao-rabbitmq/f418-m02-a05-casos-de-uso-comuns-do-rabbitmq.md) →

## Transcrição

**[00:00]** O ReptMQ não é a única ferramenta message broker para a troca eficiente e confiável de mensagens entre aplicações. Nessa aula, eu vou apresentar a comparação do ReptMQ com outras ferramentas do mercado. O ReptMQ é um broker tradicional para roteamento flexível das mensagens, permitindo-se trabalhar com padrões complexos de integração. Dentre os seus principais pontos está o protocolo AMQP que nós conversamos na última aula, mas também ele suporta múltiplos protocolos. Ele garante uma entrega robusta das mensagens. Já o Apache Kafka trabalha num modelo diferente. Chamamos esse modelo de streaming de dados.

**[00:47]** Essa ferramenta foi projetada para ter um throughput extremamente alto. Isso significa que ele trabalha com um volume absurdo de mensagens por segundo e também com uma retenção de longo prazo, permitindo que as mensagens sejam armazenadas durante dias, meses ou até anos, o que não é muito comum. O ReptMQ já é mais flexível em padrões de roteamento, enquanto o Apache Kafka não. O ReptMQ geralmente é mais simples de configurar e operar para casos mais comuns. Já o Apache Kafka é recomendado para situações que você tem uma volumetria muito grande de dados, é normalmente usado também para BI e tem um custo muito mais elevado que o RabbitMQ.

**[01:39]** Permite também que você faça uma análise de dados em tempo real, porque ele traz consigo uma série de outras ferramentas que não é somente o Message Broker em si. O NATIS também é um sistema de Message Broker, mas ele é muito leve e implementa um protocolo próprio. Ele tem um foco extremo em performance e baixa latência para o consumo e publicação de mensagens. Tem um design minimalista quando comparado ao RabbitMQ. Ele tem menos recursos e tem muita velocidade. Ele é muito adotado em ambientes cloud native e Kubernetes. Ele foi criado já com esse pensamento. Tem uma versão core para PubSub básico e o JetStream para persistência.

**[02:29]** Permite escalabilidade horizontal simplificada com autodescoberta. E por último, o Redis, é isso mesmo. Essa ferramenta que estamos acostumados a trabalhar como cache também pode ser um message broker. Obviamente, ele é um recurso de armazenamento de dados em memória que permite-se trabalhar com PubSub, enquanto o ReptMQ é um message broker de mensagens completo. ReptMQ oferece garantias de entregas mais robustas e persistências de mensagens, algo que o Redis não vai conseguir oferecer. O Redis tem um modelo muito mais simples e muito menos recursos para roteamento complexo dessas mensagens.

---

← [O protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a03-o-protocolo-amqp.md) · [Casos de uso comuns do RabbitMQ](../m02-introducao-ao-rabbitmq/f418-m02-a05-casos-de-uso-comuns-do-rabbitmq.md) →
