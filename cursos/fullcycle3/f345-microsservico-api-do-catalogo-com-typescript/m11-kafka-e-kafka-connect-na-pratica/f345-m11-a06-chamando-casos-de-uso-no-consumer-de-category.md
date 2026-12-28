---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Kafka e Kafka Connect na prática"
aula: 6
titulo: "Chamando casos de uso no consumer de Category"
duracao: "10:51"
status: transcrita
conteudo_id: 15059
video_id: "32e8bb9a-d2ed-40be-94df-cd6917598e57"
temas: []
---

# Chamando casos de uso no consumer de Category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Kafka e Kafka Connect na prática](f345-m11-kafka-e-kafka-connect-na-pratica.md)

← [Aplicando Schema Registry nas mensagens](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a05-aplicando-schema-registry-nas-mensagens.md) · [Primeiro teste manual do consumidor de categoria](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a07-primeiro-teste-manual-do-consumidor-de-categoria.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando a nossa saga aqui na nossa API do catálogo, agora vamos construir aqui a lógica do nosso consumidor para que a gente possa receber ali as informações da criação, da atualização e da exclusão e conseguir chamar os nossos use cases. Então, bora lá. Primeira coisa que eu vou fazer aqui é limpar esse context que eu não vou precisar. aqui é limpar esse context que eu não vou precisar e esses comentários aqui também não eu sei que eu recebo aqui inclusive eu não sei se eu tenho, vou colocar envelope tem aqui no histórico ainda eu recebo essa mensagem, eu já sei que ela vem nesse formato aqui mas a gente vai ter que ver se ela é uma mensagem de criação, de atualização, de exclusão.

**[00:49]** É bom que a gente trabalhe fortemente tipado. Então, eu já vou começar fazendo uma coisa aqui. Eu vou criar um KafkaMod, que a gente vai ter as coisas do Kafka aqui. Começando por aquele serializador que eu tinha criado na aula passada deixa eu ver se ele atualizou aqui o import dele, beleza então o import está atualizado ali, e aí nós podemos ter um DTO vou criar, deixa eu puxar, ver se eu consigo puxar ele para cá, porque até agora que o VS Code é chato de uma certa forma, eu vou colocar aqui um cdc.dto.ts e eu quero criar aqui um DTO no formato dos dados que eu recebo do Kafka Connect então, usando o class validator nós vamos receber qual é a operação, eu criei aqui um enum para poder ficar fácil, eu posso estar recebendo, foi feita uma operação de leitura, ele também captura essa informação, tem o create, update e delete.

**[01:58]** Então, aqui eu valido, a gente pode fazer essa validação no momento que essa mensagem é recebida. A gente pode fazer essa validação no momento que essa mensagem é recebida. Agora, no caso do after, eu sei que se ela vier aqui diferente de null, ela tem que ser um objeto. E aí eu poderia fazer a validação já nesse DTO, mas tem o useCase que faz a validação para a gente. Então, não é necessário. No caso do before também, se ele for diferente de null, eu quero que ele seja um objeto. Esse cdcmessage aqui não precisa, é só esse aqui que está correto. Então nós já temos um formato que eu posso chegar aqui na minha mensagem e falar que ela é do tipo cdc payload dto. E aí se eu quiser fazer uma validação, eu posso colocar aqui um validation pipe.

**[02:50]** Depois a gente vai falar sobre o tratamento de erros aqui, como que isso funciona, tá? Mas agora, muda totalmente o cenário, né? Porque eu tenho aqui o op, que eu consigo saber exatamente qual é a operação eu tenho as outras informações também então a gente vai fazer agora a construção aqui do handle, a gente vai fazer um switch case porque pode vir aqui coisas que a gente não quer. Então vamos colocar o que pode vir aqui. Eu posso ter um caso para o read, para o U e para o D, que são as operações de CRUD que vão vir.

**[03:47]** Se caso acontecer aqui um read, vamos colocar um logger aqui em cima do nest, então vou criar aqui um private logger, vai ser igual a new logger, aí eu passo aqui a instância da classe, e aqui eu importo o logger do nest. Para eu fazer um console.log e fazer algo mais profissional, eu posso colocar aqui um log de informação, porque isso aqui não vai ser um erro. Se chegar uma mensagem info, essas tagzinhas que o Nest coloca é importante, porque isso depois serve para poder buscar os logs, né? Então aqui eu coloco o nome da...

**[04:41]** Na hora que ele está colocando aqui o log, deixa eu só pensar numa coisa. É interessante depois colocar o nome da classe. Então, vou passar isso aqui para template string. Então, aqui eu passo categories.consumer.name. E aí eu coloco Eu vou descartar DiscardingReadOperation O meu VS Code está com um tab que fica ativando aqui Aí, voltou Pronto Tô de bola Então aqui eu já descartei Um tab que fica ativando aqui. Aí, voltou. Pronto.

**[05:27]** Tô de bola. Então aqui eu já descartei. Agora vem o caso do create, update e o delete. Então nós podemos criar aqui... Dois casos de uso. Vamos colocar aqui o save use case. Que vai ser do tipo save category use case e o private delete use case, certo? Então, vamos fazer a exclusão que é mais fácil. Eu poderia colocar sempre com login, né? Agora que o VS Code viu ali, o Copilot, a gente chama aqui um... Tem que ser com a wait, tá? Cuidado, porque senão a operação, ela inicia, depois ela é quicada.

**[06:19]** A gente tem que esperar ela acontecer aqui no consumidor. Então, aqui eu passo o message.before.id. No caso da exclusão, o before vai vir com as informações e o after vai vir no. Então eu não consigo pegar a informação para poder passar. Aqui a gente na verdade está passando um id, ah, está errado aqui, tem que ser id dessa forma para ficar certinho. Agora, quando eu tenho a operação de create, e aqui é importante colocar um break, né, vou colocar break aqui. Não tá legal.

**[07:08]** Na criação e na atualização, nós vamos chamar o mesmo caso de uso. A primeira coisa que eu vou fazer aqui vai ser... Colocar as informações... Vamos pegar aqui o contexto do caso de uso, porque nós temos aqui as informações já na classe e já um validate para poder fazer a nossa validação se caso necessário. interessante que a gente colocasse essas informações num objeto, vou fazer assim, input before validate. Eu vou colocar o category id é igual a message.after.id.

**[08:06]** Aí depois vem o name, vem a description, o isActive, e o createAdded. Aqui são as informações antes de fazer a validação. A gente fez essa mesma situação lá com o ReptMQ. Então aqui eu chamo um await new validation pipe e aqui eu vou passar aqui, só por conveniência, que o erro é 422, mas a gente não tem contexto de http aqui, e para ele poder fazer o transform das informações, fazer o casting. Então aqui a gente faz um transform passando o nosso input before validation, aí que eu passo para ele que o tipo é BORRY e que o meta type vai ser o saveCategoryInput.

**[09:05]** A gente fez isso lá exatamente com o ReptMq. Então isso aqui nos retorna o input pós-validação. Então eu posso fazer aqui o await passando o meu caso de uso. Pronto. Então essa aqui é a nossa lógica. É porque aqui não... dava até pra gente poder pegar o input direto, porque ele já tem aqui a validação, o erro já bonitinho, a gente consegue pegar essas informações já mastigadas ali no error filter e fica melhor. Então esse aqui é o nosso consumer, vou falar aquela velha situação que se você falar para seus gestores deveria tomar um puxão de orelha eu terminei, só falta testar. A gente terminou aqui isso só falta testar. Com todo oou aqui, isso só falta testar.

**[10:06]** Com todo o conhecimento que a gente já tem no curso, não, é difícil testar. A gente sabe testar isso aqui de forma unitária. Eu posso passar as informações, usar a SPI com o Jest pra saber se chegou aqui no log. Poderia até, se eu quisesse, colocar um mock aqui no use case para não usar ali um Elasticsearch e avaliar, testar essas validações aqui, enfim, né. A gente já tem material para poder fazer todos esses testes, mas a gente vai brincar com algumas coisas legais aqui, mas a toada vai ser justamente essa. Show de bola, pessoal! Então, nas próximas aulas a gente vai ver se aquilo está funcionando, então vamos seguir a nossa saga, é isso aí, e até a próxima!

---

← [Aplicando Schema Registry nas mensagens](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a05-aplicando-schema-registry-nas-mensagens.md) · [Primeiro teste manual do consumidor de categoria](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a07-primeiro-teste-manual-do-consumidor-de-categoria.md) →
