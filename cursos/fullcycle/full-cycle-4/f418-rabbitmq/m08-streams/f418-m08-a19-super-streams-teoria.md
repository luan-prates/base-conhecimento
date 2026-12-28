---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 19
titulo: "Super Streams - Teoria"
duracao: "13:43"
status: transcrita
conteudo_id: 16353
video_id: "1a804aea-30f5-4855-aea1-60aaa9ed1491"
temas: []
---

# Super Streams - Teoria

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Single Active Consumer](../m08-streams/f418-m08-a18-single-active-consumer.md) · [Declaração do Super Streams](../m08-streams/f418-m08-a20-declaracao-do-super-streams.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos conhecer uma outra variação dos streams, que são os super streams. A ideia desse recurso é ser superior aos streams convencionais, permitindo que nós tenhamos uma horizontal scale, ou uma escala horizontal. horizontal. Nós vimos na última aula que nós podemos ter múltiplos consumidores com single active consumer, alguns consumidores em stand-by, mas somente um ativo, porque se eu tiver vários ativos para um contexto do meu NFE, os consumidores vão receber as mensagens duplicadas. E aí não é o que a gente quer nesse caso. Se eu tiver vários consumidores que eu quero que consumam ao mesmo tempo, é para aumentar o throughput e que eles recebam mensagens distintas. Então a ideia desse recurso é prover essa funcionalidade no cluster do ReptMQ. Vamos imaginar a necessidade de ter um stream de vendas com essa escala horizontal.

**[01:09]** Nós estamos falando justamente de diluir isso através de nós para permitir um consumo com múltiplos consumidores. Então nós vamos criar o stream, super stream de vendas. Ao criar esse super stream é necessário informar o número de réplicas. E o número de réplicas não é necessariamente o número de nós existentes. Aqui nessa representação eu tenho três nós, mas às vezes o meu cluster pode ter cinco nós e eu quero apenas duas réplicas. O número de réplicas vai determinar o número de consumidores do mesmo grupo para poder diluir o consumo de mensagens.

**[02:02]** Essa é a questão. Obviamente, é diluindo também a carga de processamento. Então, se eu colocar três réplicas, eu posso ter três consumidores simultâneos recebendo as mensagens diluídas. Mas vamos colocar então esse número de três, aproveitando que nós temos 3 nós. Então o que ele vai acabar fazendo? Na verdade ele vai criar 3 streams convencionais, como nós já brincamos bastante aqui nesse capítulo. Mas o ReptMQ vai entender que esses Então, as três réplicas vão estar presentes em todos esses nós, porque bateu o número de nós com o número de réplicas. Então, nós teremos a réplica um, dois e três.

**[03:17]** E aqui nós temos aqueles mesmos fundamentos que nós já conversamos de quórum, algoritmo de REFT. Vai ter algum nó que a réplica 1 vai ser a líder. Então, no caso, eu coloquei sempre a estrelinha para poder representar isso. Então, para a réplica 1, o nó 1 é líder dela. dela. As outras duas vão ser os followers, ou os membros, como é descrito lá no Reptime Q Management. Já para a réplica 2, o nó líder é o nó 2. Os outros dois são followers. Já para a réplica 3, o nó 3 é o líder e os outros dois são followers.

**[04:08]** Vamos entender agora como é a dinâmica de publicar e consumir mensagens, começando pela publicação. Em um stream convencional, nós vamos acabar publicando em um nó, aí ele faz a questão do quórum e replica lá para os membros que estão nos outros nós. Mas aqui eu tenho três réplicas desse stream, então onde que eu vou publicar? Na réplica 1, 2 ou 3? É necessário escolher para onde que essa mensagem vai. E aí nós temos um velho amigo que nós já aprendemos aqui durante o curso que vai estar presente, que é a nossa famosa Exchange. Então nós teremos aqui uma Exchange, que é do tipo direct, isso é criado de forma automática no momento que é criado o SuperStream, o WebStream que o gerencia isso.

**[05:16]** Então quando vai se publicar a mensagem? Se publica na Exchange. No caso do SuperStream, nós não vemos isso, não é necessário ficar fazendo criação de Exchange ou algo do tipo, mas é o que acontece por debaixo dos panos. Então, se eu publico na Exchange, ela vai acabar redirecionando para cada réplica. E como que isso acontece? E como que isso acontece? Nós temos uma routing key que vai ligar a exchange com as réplicas. Por padrão, nós podemos usar um algoritmo, não quero explicar isso exatamente agora, mas nós podemos pegar um ID ali para a mensagem com o UID ou alguma outra forma e aí se calcula, por exemplo, um número aleatório a partir do ID da mensagem geramos um hash, que é esse número, e se divide pelo número de réplicas, ou podemos chamar também de partições, como é que é um homônimo a esse conceito.

**[06:31]** Então, se eu usar o resto da divisão, nós vamos ter aqui 0, 1 ou 2. Então, se for 0, por exemplo, poderia ir aqui para a réplica 1. Se for 1, poderia ir para a réplica 2. Vamos supor que isso aqui está nomeado até de 0 a 2. Enfim, como também nós podemos ter um roteamento mais inteligente? Imaginando que eu estou lidando com dados que faça sentido eu processá-los numa ordem, vamos supor que sejam algumas coisas focadas a eventos que estão sendo gerados de uma empresa ou de um cliente, então nós podemos ter aqui a routing key igual ao ID da empresa.

**[07:30]** Então, dessa forma, eu peço para o publicador usar o ID da empresa na publicação, o ID da empresa está ligado com cada uma das réplicas aqui. Por exemplo, eu posso ter às vezes, uma das réplicas aqui. Por exemplo, eu posso ter às vezes, essa empresa aqui eu quero que caia na réplica 1, o restante pode cair nas outras. Não tem problema, daria para poder fazer algo nesse sentido. Então, todas as mensagens relativas a essa empresa cairia aqui, fazendo com que depois um consumidor que ficasse conectado recebesse as mensagens na ordem que elas forem publicadas. Então isso é muito legal, eu tenho esse particionamento das mensagens entre as réplicas, mas consigo manter a ordem ali dentro daquela réplica.

**[08:22]** Nós vamos conversar sobre essa questão desses algoritmos, da forma que ele funciona, mas na prática vai ser interessante. Agora, como que funciona o consumo? Nós podemos ter aqui um consumidor conectado em cada uma das réplicas, em qualquer um dos nós. Inclusive é recomendado para que a gente tenha uma diluição dessa carga de trabalho. Mas se nós conectarmos esses consumidores de uma forma comum, vai acontecer aquele mesmo problema que aconteceu na última aula, quando nós usamos o SAC, que não é o Serviço de Atendimento ao Consumidor. Na verdade, é a abreviação de Single Active Consumer.

**[09:13]** Vai acontecer a mesma coisa. Os consumidores vão receber mensagens duplicadas. A gente está falando assim, temos ali três consumidores para o projeto de NFE. Posso ter outros três consumidores para outro contexto. Então, o que é feito para que a gente tenha essa diluição das mensagens entre os consumidores é justamente aplicar o saque. Por quê? entre os consumidores é justamente aplicar o saque porque quando eu fizer a conexão ele vai pegar ali a primeira réplica. Beleza, vamos supor que venha para cá. Aí o próximo consumer vai se conectar, eu não posso ter mais nenhum outro consumidor plugado aqui de forma ativa.

**[10:07]** Posso ter em Standby para ele poder assumir o controle caso o atual caia. Então, o ReptimeQ vai lá e conecta o outro aqui também e a gente ativa o single active consumer. E o outro, a mesma coisa. Então, eu tenho consumidores exclusivos para a minha aplicação de NFE, permitindo que eles consumam mensagens distintas, aumentando o meu throughput. E eu posso ter consumidores isolados? Com certeza nós podemos. Eu posso colocar aqui outros consumidores que vão estar conectados também nessas réplicas e vão estar no modo Standby.

**[11:04]** nessas réplicas e vão estar no modo Standby. A qualquer momento que algum desses aqui cair, aí outro pode assumir o lugar. Mas vamos supor que eu não tenha nenhum desses consumidores aqui em modo Standby. Na verdade, cada consumidor aqui não fica conectado somente em uma réplica, ele se conecta em todas. Isso é interessante de observar. Na verdade, esse consumidor 1 está ativo na réplica 1, mas também ele está conectado na réplica 2 e 3 como stand-by. Então, olhando sempre para o escopo do consumidor, o consumidor 2 está ativo na réplica 2, mas está conectado em stand-by na réplica 1 e 3.

**[11:56]** Da mesma forma, o mesmo comportamento aqui para o 3. Ele está ativo na réplica 3, mas está em stand-by nas outras. Então, se eu tiver somente esses três consumidores e acontecer desse consumidor cair, o que é algo muito comum, então ele pode pegar tanto esse consumidor 2 e ele consumir da réplica 2 e 1, ou pegar o consumidor 3 e ele assume aqui também o que está aqui nessa outra réplica. Porque, pensem, a gente está diluindo as mensagens entre essas repartições. Então, posso ter esses três consumidores, mas posso deixar a linha stand-by para que eles já assumam. Então, é uma arquitetura bem mais complexa que os swims convencionais e permite esse escalonamento.

**[12:50]** Isso para deixar claro, eu posso a qualquer momento adicionar novos nós no meu cluster do ReptMQ, adicionar novas réplicas também. Ah, estou com três réplicas, daqui a pouco eu quiser aumentar para 5, tem problema? Não. Nós podemos até aumentar para 5 tendo 3 nós. Então, algum nó aqui vai ter mais réplicas que o outro. Então, ele vai tender a ter uma carga maior. Em algum momento eu posso regredir, estou com 5 réplicas do meu superior string, posso regredir para 3? Sim. Você pode fazer esse escalonamento a qualquer momento que você quiser. O ReptMQ já faz todo o processo de fazer as cópias, quando você tem um novo nó, tem novas réplicas e etc.

**[13:38]** Então aqui nós temos a anatomia do nosso SuperStream.

---

← [Single Active Consumer](../m08-streams/f418-m08-a18-single-active-consumer.md) · [Declaração do Super Streams](../m08-streams/f418-m08-a20-declaracao-do-super-streams.md) →
