---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Introdução ao RabbitMQ"
aula: 5
titulo: "Casos de uso comuns do RabbitMQ"
duracao: "03:51"
status: transcrita
conteudo_id: 15873
video_id: "37711c70-1066-414c-9bde-d74a42f706e3"
temas: []
---

# Casos de uso comuns do RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Introdução ao RabbitMQ](f418-m02-introducao-ao-rabbitmq.md)

← [Comparação do RabbitMQ com outras ferramentas](../m02-introducao-ao-rabbitmq/f418-m02-a04-comparacao-do-rabbitmq-com-outras-ferramentas.md) · [Arquitetura do RabbitMQtscproj](../m02-introducao-ao-rabbitmq/f418-m02-a06-arquitetura-do-rabbitmqtscproj.md) →

## Transcrição

**[00:00]** Vamos falar sobre casos de uso comuns do ReptMQ. Ele pode ser usado em processamento assíncrono de tarefas. Imagine tarefas como fazer análise em grandes arquivos que acabaram de ser subidos para o servidor, ou geração de relatórios pesados, ou envio massivo de e-mails. Todas essas tarefas requerem mais tempo e nós não podemos deixar o usuário esperando. Então podemos fazer essa distribuição dessas tarefas entre o workers ou consumidores. Ele cai muito bem em ambientes de microserviços e integração de sistemas. Ele permite essa comunicação assíncrona entre aplicações, permitindo até a integração com sistemas legados com novas aplicações.

**[01:07]** Então imagine situações que você possa estar criando pedidos de venda, não é necessário realizar todas as regras de negócio ali na hora, geração de NFE, pagamento e outras tarefas. Então, posso registrar apenas o pedido de venda e as outras tarefas são executadas de forma assíncrona à medida que as aplicações são notificadas pelas mensagens que são roteadas pelo próprio RabbitMQ. Ele é muito bom em situações que é necessário fazer balanceamento de carga e redundância, porque uma vez que nós temos vários consumidores, pode ser necessário distribuir de forma igualitária as mensagens entre eles para poder balancear a carga de trabalho. Outro caso de uso interessante é o uso do ReptMQ em sistemas de IoT e telemetria, que permite a coleta e processamento de dados de sensores e dispositivos, e também gerenciamento de fluxo de dados em aplicações IoT.

**[01:54]** Ele permite também trabalhar com streaming de eventos e logs. Na verdade, essa é uma característica comum do Apache Kafka, mas a partir da versão 3 do Web Team Q foi acrescentado esse modo de manipular as mensagens, diferente de se trabalhar com o protocolo AMQP. Então podemos trabalhar de modo semelhante ao Apache Kafka e dessa forma podemos receber os eventos em tempo real, processando e gerando insights em tempo real também. O ReptMQ também é muito utilizado em arquiteturas de e-commerce, para processamentos de pedidos, inventários, sistemas de notificação. Exatamente por ser essa ferramenta robusta que garante a entrega de mensagens e tem essa comunicação assíncrona.

**[02:46]** Dentre os pontos fortes do WebGemQ, podemos dizer que ele é flexível, pois ele suporta múltiplos protocolos e padrões de mensageria. Também é muito confiável, pois permite confirmação de entrega das mensagens e garantia de persistência sem perda, além de clustering para alta disponibilidade. Também possui uma administração web própria, que nós vamos conhecer mais para frente, que permite o gerenciamento e o monitoramento completo da ferramenta. Também possui plugins. Ele tem um ecossistema de mais de 100 plugins, estendendo funcionalidades da própria ferramenta. E claro, uma comunidade ativa, com uma documentação extensa e suporte da comunidade.

**[03:39]** O ReptMQ representa uma solução madura e confiável para problemas complexos de comunicação entre sistemas. Na próxima aula, vamos explorar a arquitetura interna do ReptMQ e entender como seus componentes trabalham juntos para fornecer essa solução robusta de mensageria.

---

← [Comparação do RabbitMQ com outras ferramentas](../m02-introducao-ao-rabbitmq/f418-m02-a04-comparacao-do-rabbitmq-com-outras-ferramentas.md) · [Arquitetura do RabbitMQtscproj](../m02-introducao-ao-rabbitmq/f418-m02-a06-arquitetura-do-rabbitmqtscproj.md) →
