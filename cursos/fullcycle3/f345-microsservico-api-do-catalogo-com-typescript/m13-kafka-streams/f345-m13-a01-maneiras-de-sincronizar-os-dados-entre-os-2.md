---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Kafka Streams"
aula: 1
titulo: "Maneiras de sincronizar os dados entre os 2 microsservicos"
duracao: "10:59"
status: transcrita
conteudo_id: 15517
video_id: "890945d7-8e15-4ed2-b987-85583edbbbbb"
temas: []
---

# Maneiras de sincronizar os dados entre os 2 microsservicos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Kafka Streams](f345-m13-kafka-streams.md)

← [Maneiras diferentes de reprocessar mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a07-maneiras-diferentes-de-reprocessar-mensagens.md) · [Anatomia do Kafka Streams](../m13-kafka-streams/f345-m13-a02-anatomia-do-kafka-streams.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos essa saga aqui, a nossa API do catálogo. Agora nós viramos a chave, é um capítulo que interessa muita gente, eu tenho certeza que vocês querem ver aqui o Java no meio do curso com esse Kafka Streams. Mas eu reservei essa aula justamente para que nós façamos a reflexão sobre a sincronia dos eventos que acontecem lá do admin para a nossa aplicação aqui do catálogo. Então, bora aqui para a minha tela. Nós estamos utilizando a estratégia no momento do Kafka Connect. Ele se pluga lá no MySQL e vai mandando os eventos para a catáloga. Então, isso serve para a categoria e para a cast member que não tem relacionados. Mas, e agora que eu tenho gênero e vídeo que tem relacionamento?

**[00:45]** Uma vez que eu faça o cadastro de um gênero, nós vamos ter todas essas carries executadas aqui. Então, eu vou iniciar uma transação, porque eu vou ter mais de um insert acontecendo. Vou ter um insert do gênero e depois um insert para cada relacionado da categoria e aí vem o commit para que eu não tenho mais um gênero aqui. Deixa eu criar mais um. Se eu faço um update, aí vai ser mais complexo ainda.

**[01:37]** Porque ele vai iniciar a transação, aí faz consulta. Ele vai excluir todos os relacionados, aí depois ele faz o update, aí depois ele faz o insert, então tem update, tem insert, tem delete acontecendo, então não é tão linear assim na hora de fazer com Kafka Connect, porque na hora que ele criar os tópicos, ele vai criar um tópico para a tabela de gêneros, então eu vou ter lá microvideos.genres eu vou ter microvideos.category genres, então se eu tenho um genres consumer com método handle e recebo aqui o meu message que é um cdc payload dto, aqui no after eu só recebo os dados do gênero.

**[02:33]** O que ele fizer aqui em category eu não consigo pegar, porque eu estou plugado neste tópico aqui. E aí o que eu vou acabar fazendo? Nessa modelagem que nós estamos trabalhando de forma desnormalizada para usar todo o potencial que está no SQL do Elasticsearch eu vou criar um gênero no estado inválido porque eu teria que ter pelo menos depois um category genre consumer que eu teria que ter pelo menos depois um category genre consumer agora veja que em uma operação de update tem delete tem insert como que eu vou gerenciar tudo isso? fica complicado usando somente o Kafka Connect Kafka Connect só migra de um lado para o outro e eu consigo fazer algumas transformações, mas tem essa limitação de aplicar operações no meio desse processo.

**[03:33]** Então, o Kafka Connect por si só não vai satisfazer a nossa necessidade. Por isso que eu estou trazendo aqui a reflexão que a gente poderia trabalhar com essa sincronização de várias formas. Tá, eu não posso usar diretamente o Kafka Connect, mas uma vez que ele está pegando aqui e me dando o dado do gênero, eu poderia fazer um HTTP POST para a minha API lá, passando o ID do gênero. Então, consulto aqui o gênero, faço HTTP, e aí faço o que eu tenho que fazer. Faço isso para a operação de inserir um gênero e também de atualizar um gênero. Ou seja, pego o gênero completo, então eu já crio ele no estado que tem que ficar, no estado completo, válido no meu banco de dados.

**[04:30]** Ok, isso aqui não estaria errado, mas a questão é que aí eu já estou criando um acoplamento com o meu microserviço anterior, isso aqui acontece, mas a gente tem que ver as consequências. que ver as consequências. Se acontecer mudanças no meu microserviço aqui, eu estou dependendo dele, então eu posso também sofrer com erros, bugs e etc. Qualquer mudança que acontecer lá pode se refletir em alguma coisa aqui. Ele pode estar indisponível, apesar que a gente tenha parte de reprocessamento. Enfim, mas aqui seria aceitável se eu quisesse usar o Kafka Connect. Mas eu quero levantar aqui uma outra solução, que a gente está usando aqui o Kafka Connect para poder mostrar como ele funciona, para poder ver todo o ecossistema dele.

**[05:16]** Mas toda essa sincronização que a gente está fazendo aqui, ela poderia ser feita diretamente com o ReptMQ. Nós não aprendemos a fazer os eventos de integração e os eventos de domínio, então tudo que a minha aplicação administrativa vai fazendo, eu poderia já publicar esse evento completo para que a minha aplicação do catálogo consumisse. Seria uma outra forma também, inclusive seria a forma até mais barata de fazer essa implementação. Nós temos dois modos de trabalhar com os eventos que são produzidos através do EDA, o event-carried-state-transfer que eu coloco todos os dados, que seria esse caso e o event-notification que eu só passo ali um id, alguma coisa assim, que vai permitir que eu consulte depois como esse caso aqui.

**[06:06]** A gente não passaria todos os dados, porque todos os dados não vieram, não vieram os dados dos relacionados. Então, eu só quero levantar toda essa bola, porque para deixar bem claro que outras estratégias também existem. Agora, tome cuidado com uma que as vezes a gente tenta reinventar a roda e por conta de certas limitações a gente acaba justamente essa inventação de roda criando algo mirabolante que você acaba perdendo todo o benefício de tecnologia imagina que eu continuasse não, eu tenho que continuar trabalhando com Kafka Connect não vou usar nada a parte e tudo mais. Você teria aqui esse gênero e esse consumer, mas aí você criaria dois índices lá no Elasticsearch, um de gênero, outro para o relacionado, e assim você acabaria fazendo para cada tipo de documento.

**[07:06]** Então, imaginando que você tem que montar um gênero, você vai ter que consultar dois índices, você no mínimo vai ter que fazer duas chamadas HTTP para o Elasticsearch, e aí você está reinventando a roda, tornando a coisa muito mais ineficiente, porque você está trabalhando normalizado, fazendo várias queries, aumentando latência, perdendo todos os benefícios de uma consulta já rápida com o Elasticsearch. Então cuidado às vezes para poder tomar essas decisões. Veja se você não... Isso às vezes é comum de você querer inventar uma... Porque tecnologia pode tudo. E aí você inventa algo que, na verdade, se você faz algo disso aqui depois pra poder colocar tudo num índice só e etc, vai ser complicado.

**[07:52]** Então tome muito cuidado. Então eu poderia ter essa parte aqui do HTTP. Poderia fazer tudo com o RabbitMQ, utilizando o EventCarrotStateTransfer. Ou no caso que eu não quero mostrar aqui, eu não quero fazer esse acoplamento, não é questão de ser errado nem nada, só porque isso aqui seria simples, diante de tudo que a gente já viu aqui, não seria complicado de fazer isso para o Update e para o Delete. Eu tenho aqui o Kafka Streams, vai ser a outra opção que nós vamos ter. Ele vai trabalhar juntamente com Kafka Connect, permitindo que no meio desse processo, antes de eu receber a informação aqui, eu possa trabalhar com o fluxo do stream, processando, reprocessando, calculando coisas para poder me dar o evento com todos os dados que eu preciso.

**[08:47]** Então, a partir que eu tenho aqui os dois tópicos, a questão de você entender o Kafka Streams é essa. Tem o microvídeo gêneros, tem o microvídeo category genre. Então, nós vamos pegar esses dois tópicos aqui e, no final das contasas produzir o evento com todos os dados do gênero, todos os relacionados. Eu já tenho aqui o meu caso de uso, não tem? Na verdade aqui em cima eu tenho meu caso de uso. Cadê o salvar gênero? Eu tenho que receber todos esses dados. Então nós vamos receber todos esses dados. Então, nós vamos receber todos esses dados. É aí que vai entrar toda a questão de anatomia dele, é uma libjava e tudo mais que a gente vai aprender aqui nesse capítulo.

**[09:36]** Então, espero que essa reflexão tenha ficado clara, que o objetivo é mostrar que existem várias formas, tecnologia, quase sempre a gente pode tudo. E você tem que estar ciente da sua escolha. Ah, você está fazendo acoplamento? Então esteja ciente das consequências disso. Ah, você vai trabalhar com aquela fórmula de múltiplos índices? Entenda que isso vai ter consequências depois. Você está querendo resolver algo urgente? Enfim, não tem nada errado. Errado é quando você não consegue fazer a sua regra de negócio. A questão é que ao longo do tempo isso pode ser ineficiente, caro, essa questão de dividir múltiplos índices aí vai tornar a comunicação muito mais cara, vai usar muito mais rede. Então, pense bem nas vantagens e desvantagens da decisão que você está tomando.

**[10:26]** Eu não estou falando aqui, por exemplo, a questão não é use o Kafka Streams para poder resolver esses problemas. Eu estou trazendo como uma opção que ele pode ajudar quando você está trabalhando com Kafka. Porque num cenário aqui de comunicação entre essas duas aplicações, a gente nem precisaria usar Kafka no final das contas, né, um Reptime Kill da vida seria mais que suficiente, eu acredito que eu já tenha comentado isso aqui durante as outras aulas, maravilha pessoal, então vamos seguir a nossa saga, é isso aí e até a próxima

---

← [Maneiras diferentes de reprocessar mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a07-maneiras-diferentes-de-reprocessar-mensagens.md) · [Anatomia do Kafka Streams](../m13-kafka-streams/f345-m13-a02-anatomia-do-kafka-streams.md) →
