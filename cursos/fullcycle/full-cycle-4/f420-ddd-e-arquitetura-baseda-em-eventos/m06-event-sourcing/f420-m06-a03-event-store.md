---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Event Sourcing"
aula: 3
titulo: "Event Store"
duracao: "07:20"
status: transcrita
conteudo_id: 17863
video_id: "c4e00d63-4a50-4877-b4c8-d146005fabf1"
temas: []
---

# Event Store

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Event Sourcing](f420-m06-event-sourcing.md)

← [Por que adotar Event Sourcing_](../m06-event-sourcing/f420-m06-a02-por-que-adotar-event-sourcing.md) · [Preparando o domínio para aplicar event sourcing](../m06-event-sourcing/f420-m06-a04-preparando-o-dominio-para-aplicar-event-sourcing.md) →

## Transcrição

**[00:00]** Pessoal, nós veremos agora a estrutura mais comum de nós encontrarmos em um Event Store, inclusive é a estrutura que nós adotaremos no nosso projeto. Nós temos aqui a primeira informação, que é a informação de ID do evento, então agora todo evento que nós emitirmos será emitido com um ID único que identifica aquele evento. Nós temos aqui também o ID do agregado, ou seja, aquele... Aquele campo, aquela propriedade de ID que nós temos em cada um dos nossos agregados. O ID da reserva, o ID do hóspede, o ID do tipo do quarto e assim por diante. Então, nós salvamos aqui também. Um outro campo essencial é a versão do agregado. Então, essa daqui é a versão do agregado e não dos eventos de uma forma geral. Ele é específico para cada agregado.

**[00:47]** E ele geralmente começa com zero. A versão inicial aqui é zero porque... Esse campo de versão também serve para nós sabermos quantas alterações aconteceram em um determinado agregado. Então, quando nós olhamos aqui para esse segundo evento, que está na versão 5, nós sabemos que o agregado que emitiu aquele evento, ou esse evento aqui de versão 5, ele foi alterado 5 vezes desde que ele foi criado. Por isso que, geralmente, nós começamos aqui com a versão 0. Observe que em event type nós temos o nome do evento que foi emitido. No primeiro exemplo nós temos reservation created, o que faz sentido com o número da versão, porque reservation created nós sabemos que é o primeiro evento emitido por uma reserva, portanto a versão aqui é zero e faz total sentido.

**[01:37]** Nós salvamos o payload, ou seja, todas as informações que estão ali na nossa classe de evento, elas precisam ser serializadas e salvas. Aqui também no nosso Event Store, você pode utilizar o formato que você preferir. Aqui no nosso exemplo, nós utilizaremos JSON porque é o mais simples. Nós temos um outro campo muito importante que é a data, o timestamp em que ocorreu aquele evento. Observe que eu estou salvando aqui como timestamp. É essencial porque se nós precisarmos de fazer uma simulação ou de carregar ali eventos que aconteceram em vários agregados, nós precisamos reaplicá-los, quando nós estivermos reconstruindo aqueles agregados, nós precisamos reaplicá-los na ordem em que eles aconteciam.

**[02:24]** Nós poderíamos pensar em utilizar o campo versão, porém, isso se aplicaria somente para eventos de um mesmo agregado, e não de vários agregados. Bom, observe o seguinte, nós não temos aqui uma coluna para identificar qual é o agregado que emitiu aquele evento. Então, nós poderíamos aqui dar uma olhada em event type, nós veríamos que, por exemplo, esse evento aqui, ele foi emitido por uma reserva. Por quê? Porque ele é reservation created. Esse outro, rooms reserved, foi emitido pelo agregado room type inventory, que é disponibilidade por tipo de quarto. Nós sabemos que ele foi emitido por esse agregado por causa do tipo do evento. Porém, nós não precisamos ter uma coluna para identificar mais especificamente, porque...

**[03:12]** O ID ele já identifica. Ele já identifica porque nós estamos utilizando um ID que ele é único no sistema inteiro. Ou seja, esse agregado aqui, 1A, 2B, 3C, ele identifica essa reserva específica. Nós nunca teremos um agregado do tipo RunTypeInventory com esse mesmo ID. Nós nunca teremos um hóspede com esse mesmo ID. Então nós já criamos o sistema já pensando nisso. Porém, nós sabemos que existem casos, né? em sistemas mais antigos em que o ID do agregado é gerado pelo banco de dados. Ele é um ID autoincremental gerado pelo banco de dados, então nós temos conflitos. Então pode acontecer de eu ter ali a entidade hóspede que vai ter o ID 1 e eu ter uma reserva que ela tem o ID 1 também.

**[03:57]** Nesse caso aí sim nós teríamos que trabalhar com um campo identificador do agregado, porém em sistemas que nós trabalhamos com event sourcing, Geralmente o nosso domínio gera esses IDs aleatórios. Por isso que é comum nós trabalharmos com... E o ID tem vários benefícios em trabalhar com esses IDs gerados pela nossa aplicação ao invés de utilizar um componente externo para gerar esses IDs e que possa ainda gerar conflito. Beleza? Então é muito importante nós notarmos isso. Agora eu quero que você pense o seguinte. Observe que eu tenho aqui dois eventos que eles se referem ao mesmo agregado, tá? Nós sabemos disso por causa do ID. O ID aqui é o mesmo, 1A2B3C.

**[04:44]** Então primeiro nós temos o evento de Reservation Creator e depois de Reserva Paga, beleza. Primeira versão é 0, segunda versão é 1. Mas o que acontece se eu tiver um problema de concorrência? Ou seja... Se eu receber duas requisições, uma de pagamento e uma de cancelamento por um bug aqui no meu sistema. Primeiro realizou o pagamento, mas logo em seguida eu emiti um comando de Reservation Cancelled, um evento de cancelamento de reserva. Bom, nesse caso pode acontecer de esses dois processos eles lerem a reserva na versão 0 e ambos os processos eles podem tentar salvar aqui esse evento, adicionar esse evento com a versão 1. Claro. Esse evento aqui será Reservation Paid, o outro será Reservation Cancelled. Porém, eu teria aqui eventos duplicados para a mesma versão do meu agregado.

**[05:36]** Isso não pode acontecer. Então, é aqui que nós aplicamos o nosso controle de concorrência, é aqui que nós aplicamos o nosso lock otimista. Nós não precisamos trabalhar, não devemos trabalhar agora com lock pessimista, porque nós não queremos bloquear os registros e bloquear os registros não vai resolver aqui. Trabalhando com event sourcing. Então nós aplicamos o lock otimista. Trabalhando com o ID do agregado e a versão. O que eu quero dizer é o seguinte. Nós agora vamos criar aqui um índice ou uma constraint unique. Nós diremos que nós não podemos ter registros duplicados. Que tenham aqui o mesmo ID de agregado e versão. Ou seja, naquele exemplo que eu falei para vocês e que eu tenho. Dois processos, uma de reservation page e uma de reservation canceled, rodando em paralelo, de forma simultânea e concorrente, quando eu tentar salvar este evento de reservation canceled, com a versão 1 também, eu vou ter um problema, porque eu vou violar aqui o meu índice e a constraint.

**[06:39]** Então nesse ponto aqui eu lanço uma exceção, e eu sei que essa exceção, gerada aqui por essa violação dessa constraint, ela significa um problema de concorrência, então eu posso... tratar aí a minha aplicação sabendo que esse é um problema de concorrência, beleza? Então somente através desse índice aqui, algo simples, eu já resolvo os meus problemas de concorrência. Então é muito importante nós termos esse campo de versão, na verdade é essencial, e a cada evento que nós emitimos, a cada alteração que é emitida ou que é realizada em um agregado, o agregado vai lá e incrementa a sua versão.

---

← [Por que adotar Event Sourcing_](../m06-event-sourcing/f420-m06-a02-por-que-adotar-event-sourcing.md) · [Preparando o domínio para aplicar event sourcing](../m06-event-sourcing/f420-m06-a04-preparando-o-dominio-para-aplicar-event-sourcing.md) →
