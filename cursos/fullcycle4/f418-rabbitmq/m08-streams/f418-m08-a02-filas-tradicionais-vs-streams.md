---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 2
titulo: "Filas Tradicionais vs Streams"
duracao: "07:56"
status: transcrita
conteudo_id: 16096
video_id: "74d8c499-4440-4179-8bea-b5196d82f089"
temas: []
---

# Filas Tradicionais vs Streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Introdução aos streams](../m08-streams/f418-m08-a01-introducao-aos-streams.md) · [Anatomia dos streams](../m08-streams/f418-m08-a03-anatomia-dos-streams.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos fazer uma comparação entre o modelo tradicional de filas, apesar que as filas quorum são mais novas, mas nós estamos falando desse modelo que é publicado na fila, o consumidor consome e remove a mensagem, então é implementado pelas filas clássicas e quorum, fazendo a comparação com os streams. Então, num modelo como esse, se eu tiver vários tipos de consumidores diferentes, por que a gente tem ali NFE, sempre estamos usando NFE aqui no curso, tem ali a aplicação de logística e tem a aplicação XPTO qualquer. Então, são aplicações diferentes, nós não vamos poder plugar esses consumidores na mesma fila, porque o ReptMeQ não vai entregar a mensagem duplicada para cada um deles. Se eu tiver 10 mensagens, ele vai entregar 3 para cada um, ele vai diluir as mensagens. Então é necessário usar as exchanges de qualquer forma, não tem que fazer, para poder fazer o roteamento para várias filas diferentes.

**[01:10]** E aí esse grupo de consumidores, quando a gente fala grupo é para a aplicação em si, para cada aplicação, pode ter vários consumidores naquela fila para que eu aumente o throughput. A jogada é justamente essa. E também quando é consumida a mensagem, ela vai sendo descartada da fila. Esse é o nosso modelo. Quais são as limitações em relação a essa situação? Primeiro, o ReptMQ é preparado para poder fazer esse roteamento, tem todas as exchanges, fanout, topic, headers, enfim, ele faz esse roteamento para milhares de filas, muitas pessoas têm dúvidas se isso degrada a performance, a princípio não, ele é preparado para isso. Mas eu posso ter um volume muito grande de mensagens, e aqui nós estamos falando de milhões de mensagens sendo publicadas ali por segundo, e dependendo do tamanho desse roteamento, isso pode ter um impacto nas exchanges para que essas mensagens cheguem na fila e que sejam entregues para os consumidores.

**[02:16]** Então nós podemos ter um maior atraso que vai atrasar o consumo dos consumidores. Isso pode ser um problema. Também essa situação de perder a mensagem na fila, que você consumiu e você perdeu, e se for necessário depois fazer uma auditoria, um estado vazio, é esvaziar as filas. Se nós temos uma carga absurda, nós estamos falando sempre de milhões de mensagens, e você não esvazia, isso acaba degradando performance. O objetivo é chegar a esse estado vazio, não que você vai esvaziar a fila, às vezes não é possível, mas é ir consumindo, consumindo, consumindo rapidamente.

**[03:07]** Então, isso pode fazer também com que os consumidores não tenham acesso às mensagens da forma que se esperava então essas situações fazem com que a gente não tenha um modelo preparado para situações que se publiquem essas milhões de mensagens e que vários consumidores diferentes acessem essas mensagens muito rapidamente. Inclusive, nós temos benchmarks realizados pela própria equipe da Kymalteca Web Team Q, nós temos aí na média um throughput desse modelo Quorum de 40 mil mensagens por segundo, que é um throughput alto, 40 mil mensagens por segundo. Mas nós temos outras ferramentas que conseguem entregar um modelo com um throughput maior.

**[04:01]** Então foi por isso que foi criado esse modelo de streams, para que nós tenhamos um modelo que se adeque a essa situação mais intensa. Inclusive, a título de curiosidade, já para fazer a comparação direto, no modelo de streams nós podemos ter 100 mil mensagens por segundo, que é muita coisa, ou 1 milhão, vamos colocar esse até 1 milhão, porque depende de como você tem ali o seu cluster montado. A equipe já conseguiu o cenário de 1 milhão de mensagens. Logo de cara, aqui nós já vemos uma exchange com stream e os consumidores.

**[04:51]** No princípio, eu nem preciso de exchange, porque o stream não apaga as mensagens ao consumir. As mensagens continuam lá. Nós temos uma política de retenção dessas mensagens que você configura da forma que você quiser, que ela pode ser por dias, semanas ou até meses. O App Team Queer não é um banco de dados, né? Mas você pode manter as mensagens ali num stream, por exemplo, de vendas, durante seis meses, e não interessa quantos consumidores estão plugados ali. Todos eles vão consumir as mesmas mensagens. Então, nós podemos fazer reprocessamentos, auditorias. Imagina você pegar o histórico de tudo que aconteceu para atender a relatórios e várias coisas interessantes das aplicações e necessidades de negócio.

**[05:43]** interessantes das aplicações e necessidades de negócio. Então não interessa se eu tenho 3 consumidores, 100 consumidores, 1.000 consumidores. Somente aquele stream atende a todo mundo. Então se torna muito mais simples até, você não precisa ficar fazendo esse roteamento muitas vezes tão complexo. Em situações específicas, pode sim se ter exchange. Nós temos um conceito que vai ser visto depois, que é o super streams, que eu não vou falar agora, porque é muito cedo para isso, mas se torna bem mais simples. Então, quando o consumidor consome, na verdade, ele vai usar um conceito que nós vamos ver depois, chamado de offset apenas, que é o índice ali de qual lugar que ele está consumindo ou de qual lugar que ele parou para ele continuar de onde que ele parou. Mas o que torna esse stream tão rápido não é somente isso que a gente está falando, é na verdade o consumidor sendo mais protagonista do que o broker lá naquele modelo tradicional que é ele que fica controlando, fica ali controlando o ritmo do consumidor de processamento e também da forma que é armazenado os dados aqui por debaixo dos panos desse stream nós temos uma arquitetura que permite que publicações sejam feitas muito rapidamente, elas não vão ter um impacto de armazenamento, armazenamento é muito rápido.

**[07:17]** E também, essa situação de consumir e não ter que remover a mensagem da fila, acaba melhorando a performance, você não precisa ficar fazendo um monte de reindexações e um monte de coisas ali, até mesmo ter que remover a mensagem do disco. Ela continua ali, vai ser apenas esse controle do índice onde o consumidor está. Então, isso aqui já dá um cenário já prévio de como que as coisas funcionam. Eu quero que a gente avance aqui pouco a pouco para que você entenda muito bem esse conceito e esse funcionamento das filas Stream.

---

← [Introdução aos streams](../m08-streams/f418-m08-a01-introducao-aos-streams.md) · [Anatomia dos streams](../m08-streams/f418-m08-a03-anatomia-dos-streams.md) →
