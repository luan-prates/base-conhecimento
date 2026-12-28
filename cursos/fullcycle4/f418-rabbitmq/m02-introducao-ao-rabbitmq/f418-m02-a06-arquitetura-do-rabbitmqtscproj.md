---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Introdução ao RabbitMQ"
aula: 6
titulo: "Arquitetura do RabbitMQtscproj"
duracao: "05:09"
status: transcrita
conteudo_id: 15874
video_id: "a14900f6-f0e1-4835-8eaf-824e0995a12c"
temas: []
---

# Arquitetura do RabbitMQtscproj

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Introdução ao RabbitMQ](f418-m02-introducao-ao-rabbitmq.md)

← [Casos de uso comuns do RabbitMQ](../m02-introducao-ao-rabbitmq/f418-m02-a05-casos-de-uso-comuns-do-rabbitmq.md) · [Dinâmica do fluxo de mensagens](../m02-introducao-ao-rabbitmq/f418-m02-a07-dinamica-do-fluxo-de-mensagens.md) →

## Transcrição

**[00:00]** Nesta aula, vamos explorar a arquitetura do ReptMQ e entender como seus componentes trabalham juntos para fornecer um sistema de mensageria robusto e flexível. O ReptMQ é implementado como um broker de mensagens, um intermediário que recebe mensagens de produtores ou producers, e as encaminha para consumidores ou consumers. No centro dessa arquitetura está a linguagem Erlang, ao qual o RabbitMQ é construído, e também o Erlang OTP, que é um set de libraries e princípios para desenvolvimento de sistemas utilizando a linguagem Erlang, que melhora ainda mais a experiência com construção de sistemas distribuídos de alta disponibilidade.

**[00:48]** O ReptMQ pode ser visualizado como um roteador de mensagens. Ele mantém as mensagens em trânsito e as direciona para os destinos corretos com base em regras que você define. Essa arquitetura permite desacoplar completamente produtores dos consumidores. Vamos conhecer agora os principais componentes do ReptMQ e o primeiro será o vHosts ou Virtual Hosts. Eles são essencialmente instâncias lógicas do ReptMQ dentro de um único servidor ou cluster. Eles oferecem isolamento entre diferentes aplicações. Cada vhost tem suas próprias filas, exchanges e bindings. Usuários podem ter permissões diferentes em diferentes vhosts.

**[01:40]** Por padrão, o ReptMQ vem com um vhost chamado de barra. Pense nos vhosts como namespaces ou bancos de dados separados de um sistema de bancos de dados. Agora vamos para as exchanges. As exchanges são pontos de entrada para as mensagens no ReptMQ. Quando um produtor envia uma mensagem, ele envia para uma Exchange. A Exchange é o responsável por determinar para quais filas a mensagem deve ser encaminhada ou se deve ser descartada também. Existem quatro tipos principais de Exchanges. também. Existem quatro tipos principais de exchanges. Direct, que roteia as mensagens para a fila baseado em uma correspondência exata da routing key. A fanout, que distribui mensagens para todas as filas vinculadas ignorando routing keys. Topic, que roteia mensagens baseada em padrões de correspondências da Routing Key e Headers que utiliza atributos do cabeçalho da mensagem para roteamento em vez da Routing Key.

**[02:57]** Nós vamos ver isso com mais detalhes mais para frente. mais para frente. Vamos agora para as filas ou queues. As filas são onde as mensagens residem até serem consumidas. Elas são os buffers que armazenam as mensagens na ordem FIFO, First In, First Out, ou seja, o primeiro que entra é o primeiro a sair, ou o primeiro que será consumido. Dentre as principais propriedades das filas, podemos dizer que elas são duráveis, porque independente do ReptimeQ falhar ou se reinicializar, essas mensagens continuam sendo armazenadas, a não ser que as filas são definidas como temporárias. Elas também são exclusivas, elas podem ser usadas por apenas uma conexão e são automaticamente excluídas quando a conexão é fechada.

**[03:51]** Elas também são auto excluídas, elas podem ser auto excluídas quando o último consumidor se desconecta e também permite argumentos. e também permite argumentos, propriedades adicionais como time to leave, limites de comprimento e outras configurações permitindo uma configuração ampla dessas filas. Vamos agora para os bindings. Eles são regras que definem como as mensagens fluem das exchanges para as filas. Um Biden é essencialmente uma relação entre uma exchange e uma fila, que diz assim, essa fila está interessada em mensagens desta exchange de acordo com essa regra, que aí nós podemos definir com headers ou com a famosa routing key.

**[04:45]** Para exchanges, direct e topic, o Biden inclui esta routing key, que é comparada com a routing key da mensagem que foi publicada para determinar se a mensagem deve ser encaminhada para a fila vinculada. Nós vamos ver também esses detalhes mais para frente quando tiver codificação.

---

← [Casos de uso comuns do RabbitMQ](../m02-introducao-ao-rabbitmq/f418-m02-a05-casos-de-uso-comuns-do-rabbitmq.md) · [Dinâmica do fluxo de mensagens](../m02-introducao-ao-rabbitmq/f418-m02-a07-dinamica-do-fluxo-de-mensagens.md) →
