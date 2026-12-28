---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 1
titulo: "O que é o Apache Kafka"
duracao: "04:47"
status: transcrita
conteudo_id: 17301
video_id: "d39f1b9e-3145-4460-a08c-f3aab6343031"
temas: []
---

# O que é o Apache Kafka

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Introdução](f419-m02-introducao.md)

← [Código-fonte](../m01-codigo-fonte/f419-m01-a01-codigo-fonte.md) · [História e evolução do Kafka](../m02-introducao/f419-m02-a02-historia-e-evolucao-do-kafka.md) →

## Transcrição

**[00:00]** Pessoal, nós vamos começar aqui, então, trazendo a definição do Apache Kafka. Nada mais é do que uma plataforma distribuída de streaming de eventos. Então, essa é a definição mais objetiva, mais formal que eu encontrei. Caso você não saiba o que são esses termos, caso esses termos aqui para você não signifiquem muita coisa, nós vamos tentar entender o que eles significam, tá? Vamos começar com eventos. Eventos nada mais são do que mensagens trocadas entre aplicações, de uma forma bem simplificada, tá? Então imagine que você tenha uma aplicação de e-commerce que foi modelada, que foi desenvolvida em uma arquitetura de microserviços, e nós temos, por exemplo, um microserviço que realiza o processamento da compra de um determinado item pelo cliente.

**[00:46]** Quando o cliente compra esse item, é preciso que seja gerado uma nota fiscal. Porém, esse microserviço que processou a compra do cliente não é responsável pela geração da nota fiscal. Então, o que ele faz? Ele simplesmente emite um evento. Ele diz, olha, tal cliente executou essa compra desses itens com esse valor. Quem estiver interessado nesse evento pode obter as informações desse evento, pode se inscrever, num broker de mensageria, que seria aqui o papel do Kafka, e então receber essas notificações. Então, do outro lado, eu tenho uma aplicação que vai receber esse evento. Então, observe, eu tenho um produtor de eventos que envia esses eventos ou mensagens, e eu tenho um consumidor de eventos que recebe essas mensagens, caso ele esteja interessado nas mensagens.

**[01:36]** Nós temos também aqui Streaming. O Streaming indica o fluxo contínuo dessas mensagens. Então, eu estou falando aí de mensagens sendo enviadas a todo instante e que provavelmente precisam ser processadas quase que em tempo real. E quando eu digo que é uma plataforma distribuída, eu quero dizer que essas mensagens não estão em um único servidor, não estão em um único nó. Elas, na verdade, estão distribuídas em vários servidores, em vários nós que compõem um cluster, tá? E quando eu digo um cluster, eu não estou falando das aplicações que publicam as mensagens, mas sim desse componente centralizador, porque as aplicações que produzem mensagens, elas, na verdade, enviam para esse componente centralizador e as aplicações que consumem se inscrevem neste componente. E este componente é justamente o Kafka. E o Kafka é uma plataforma distribuída, então é uma plataforma muito poderosa. Nós estamos falando de um cluster com vários servidores. Nós temos ali um fator de replicação de mensagens, o que garante também que nós não iremos perder as mensagens. Enfim, é uma plataforma realmente muito poderosa.

**[02:44]** Bom, com essa explicação você pode já imaginar um sistema de mensageiria do tipo Pub-Sub, como por exemplo o ReptMQ. Eu acredito que você já conheça o ReptMQ, já tenha feito aqui o curso do ReptMQ na plataforma da FullCycle, porém o Kafka vai além disso. Nós vamos entender como ele difere de um sistema Pub-Sub tradicional. É uma ferramenta open source e é por isso que, inclusive, o Kafka se tornou uma ferramenta bastante popular. O Kafka oferece uma baixa latência e um altíssimo throughput. Então, você não vai encontrar uma latência tão baixa, um throughput tão alto como você encontra no Kafka e em outras ferramentas. Então, outras ferramentas não conseguem entregar essa latência tão baixa e esse throughput tão alto como o Kafka consegue entregar, e nós vamos entender um pouco mais a fundo como ele consegue fazer isso. Bom, o Kafka é amplamente utilizado em aplicações orientadas a eventos, como eu já expliquei nesse exemplo que eu dei, por exemplo, de um e-commerce, porém foi um exemplo bem simples, só para nós termos uma ideia inicial do Kafka.

**[03:49]** mas ele é utilizado também em pipelines de dados de alta performance, streaming analytics, integração de dados e aplicações críticas, tá? Nós não estamos falando aqui da utilização de um sistema para... Ou da utilização do Kafka para um sistema simples ali, de uma padaria, de um supermercado. Não, nós estamos falando de fato de uma aplicação realmente crítica, de uma aplicação grande de alta escala. Beleza? É claro que você pode utilizar em qualquer aplicação que você desejar, mas às vezes você está adicionando muita complexidade ou você está querendo ali matar uma formiga com um canhão, tá? Porque realmente o Kafka é para suportar aplicações de alta escala. E hoje o Kafka já é um ecossistema completo. Hoje nós temos, por exemplo, o Kafka Connect, o esquema Registry e o Streams API. Cortou aí o API, mas o que está cortado é simplesmente a palavra API, tá? Nós vamos entender cada um desses componentes também nas próximas sessões.

---

← [Código-fonte](../m01-codigo-fonte/f419-m01-a01-codigo-fonte.md) · [História e evolução do Kafka](../m02-introducao/f419-m02-a02-historia-e-evolucao-do-kafka.md) →
