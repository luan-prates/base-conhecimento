---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 5
titulo: "Teorema CAP e futuro do RabbitMQ"
duracao: "06:54"
status: transcrita
conteudo_id: 16079
video_id: "fbb26459-3cde-46b2-a406-a3ac4f9ed744"
temas: []
---

# Teorema CAP e futuro do RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [Anatomia das quorum queues](../m07-quorum-queue/f418-m07-a04-anatomia-das-quorum-queues.md) · [Rodando um cluster com RabbitMQ](../m07-quorum-queue/f418-m07-a06-rodando-um-cluster-com-rabbitmq.md) →

## Transcrição

**[00:00]** Nesta aula, eu quero comentar sobre o Teorema CAP, como que ele está sendo utilizado o tempo inteiro no Rapture McHugh, e na verdade é um conceito que nós precisamos entender, porque ele está totalmente ligado a bancos de dados, a sistemas distribuídos, que são escolhas que nós fazemos para poder priorizar alguns pilares nessa arquitetura distribuída, numa arquitetura em que você tem vários nós conversando. Além dessas filas quorum também, nós temos um outro movimento no ReptMQ, que é um outro banco de dados que está sendo acrescentado dentro dele, que é o Capri, que é um DB distribuído.

**[00:51]** Não tem nada a ver com as filas Scrum, mas acaba que tem uma relação indireta. Esse banco de dados aqui está vindo para substituir o Minesia, o Nija. Inclusive na versão 4, o Nija já entrou em depreciamento. E na versão 4.2 do Revit MQ, o Capri vai ser o banco de dados padrão. E quando a gente está falando disso aqui, em relação às informações do cluster, aos metadados da fila, isso não afeta exatamente as filas Curl, mas é interessante observar esse banco de dados, porque é um banco de dados que está aqui no GitHub do Revit MQ.

**[01:48]** Ele é um banco de dados também que utiliza o algoritmo de Revit, que é esse aqui, se você quiser dar uma olhada. É justamente para que a gente tenha um consenso do estado através do quórum. justamente para que a gente tenha um consenso do estado através do quorum. Então, a gente olha que tanto o sistema de filas quanto o armazenamento das informações do RabbitMQ está usando esse algoritmo. E não é à toa, porque antes, quando o RabbitMu não tinha essas filas quorum, ele priorizava estar disponível mesmo que o estado não esteja replicado para todos os nós.

**[02:37]** Isso tem tudo a ver com o teorema de Kapp, que tem esses três pilares, consistência, disponibilidade, ou availability, e tolerância à partição, tolerância à partição de rede, nós podemos chamar isso aqui de várias formas, mas essa parte aqui é justamente porque nós temos vários nós. E esse teorema de CAP diz que nós não podemos podemos escolher, priorizar os três pontos ao mesmo tempo. Seja o RabbitMQ, seja um banco de dados, sempre você vai escolher dois. Não significa que o terceiro você abandonou, mas é que ele não vai ser prioridade. Quando eu tenho a fila clássica, eu tenho a tolerância à partição, porque eu tenho ali o espelhamento dos dados entre os nós, mas o ReptMQ estava priorizando disponibilidade.

**[03:36]** Então, mesmo que eu tenha o nó líder que tem a informação atualizada do hack das mensagens ou das novas mensagens chegando, eu não tenho consistência desse estado em todos os nós, porque ele vai fazer isso de forma assíncrona. Não tem garantia. Quando a gente está fazendo de forma assíncrona, pode demorar um tempo. Então, quando nós estamos priorizando tolerância à partição e disponibilidade, se tem o chamado consistência eventual. Significa, em algum momento, daqui a pouco, todo o sistema estará em um estado sincronizado. Por isso que ele é eventualmente.

**[04:24]** Mas é justamente no caso do RabbitMQ, isso estava causando problemas para poder ter essa consistência eventual que se acontece, na verdade vamos colocar assim, se acontece, se acontecia muitas falhas é porque se você não tem a operação consistente, então significa que algum nó ali não vai ter o estado das mensagens do EC, isso vai causar vários problemas então você vê que quando eu estou trabalhando com o algoritmo de Raft com essa replicação síncrona que vai, quando eu estou fazendo a replicação síncrona, que vai... Quando eu estou fazendo a replicação, eu preciso do quórum. Então, eu estou me afastando da disponibilidade.

**[05:12]** O movimento Crabbit Me que eu estou fazendo é sair da disponibilidade e ir para a consistência. Ele está preferindo priorizar esses dois lados aqui, mesmo que eu me mantenha indisponível durante um tempo, mas eu quero ter as informações consistentes, que as filas estejam em um estado sincronizado, que é isso que o algoritmo está fazendo. Não significa que ele vai estar totalmente indisponível, mas não é essa a priorização. Então, nós podemos ver isso até mesmo no banco de dados sendo trocado do NIGIA para o CAPRI. Então, é um movimento interessante de ver como o ReptMQ está trabalhando nos seus fundamentos.

**[06:02]** Então, se você não conhece o Teorema de Kep, é muito recomendado que você estude mais sobre isso. Tem sempre, quando eu priorizo os dois pontos aqui, tem essas letrinhas. Não precisa decorar, mas se você entender o conceito, você acaba lembrando. Só fazer esses desenhos, você acaba lembrando também. Lembre-se sempre daquele... Eu posso ter o bom, bonito e barato. Eu nunca vou ter os três ao mesmo tempo. Se é bonito e barato, não é bom. Sempre. Eu só vou ter dois desses casos. Mas o ReptimeQ está priorizando isso agora, para poder dar mais confiança na qualidade do serviço que ele provê, que é justamente por essas filas para consumo dos sistemas.

---

← [Anatomia das quorum queues](../m07-quorum-queue/f418-m07-a04-anatomia-das-quorum-queues.md) · [Rodando um cluster com RabbitMQ](../m07-quorum-queue/f418-m07-a06-rodando-um-cluster-com-rabbitmq.md) →
