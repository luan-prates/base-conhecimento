---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 4
titulo: "Consumer Manual Acknowledgment - Prática"
duracao: "11:50"
status: transcrita
conteudo_id: 15986
video_id: "515d87a5-c492-40a2-8e9c-433a96b7f472"
temas: []
---

# Consumer Manual Acknowledgment - Prática

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Consumer Manual Acknowledgment - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a03-consumer-manual-acknowledgment-teoria.md) · [Dead Letter Exchange - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a05-dead-letter-exchange-teoria.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver o exemplo do manual Acknowledgement funcionando nesse 12-consumer-manual-ack. Tem um arquivo de consumer que vai levantar um consumidor que vai ouvir dessa fila manual-ack-queue. Então nós vamos ver esse manual-ack funcionando. Aqui está o código do consumo. Então eu já tenho algumas coisas que nós vamos discutindo durante a aula, mas a primeira coisa que precisa ser feita para que esse manual ECHO funcione é colocar, no caso do Node.js, esse noech igual a false. Em outras stacks, são outras configurações, às vezes vai ser um autoecho que você faz a desativação, mas é necessário fazer isso, senão o ReptMeQ vai fazer o auto-eq.

**[00:49]** Quando esse consumidor pega essa mensagem, nós temos que tomar um devido cuidado, além de verificar se a mensagem está no formato que nós esperamos, seja um JSON, seja ele no formato com os dados necessários. Essa mensagem pode vir como nula. Isso pode acontecer por erros de rede ou network do canal. Então, é muito importante que nós verifiquemos se essa mensagem não é nu, além de verificar se ela está sem conteúdo aqui no caso. Eu não estou esperando um JSON. Então, vamos pensar nesse if aqui.

**[01:37]** Esse if é justamente para poder pegar os casos que eu não consigo processar a mensagem. Eu poderia colocar aqui também, depois de ver o conteúdo, alguma validação, se o conteúdo estivesse correto. Então ele vai mostrar essa mensagem, mas eu não posso continuar fazendo o meu processamento, então eu tenho que retornar. E aqui eu já posso tomar a minha primeira decisão de fazer o reject. tomar a minha primeira decisão de fazer o reject. Então eu passo a mensagem e aí tem a opção, como eu falei na última aula, se eu quero que ela seja reposicionada na fila o recue ou não. Nesse caso aqui eu não quero que seja feita o recue dela. Ele vai dar um erro com o JavaScript porque ele vai falar assim, olha, essa mensagem aqui pode ser nula, né?

**[02:28]** Então, o reject aqui não aceita nulo. Então, eu vou passar aqui um message i, que somente se o message existir, que nós vamos fazer esse reject. Ok. Então, aqui embaixo vai mostrar a mensagem recebida se caso tiver conteúdo, passou daquele if ali. E aqui eu vou analisar se o conteúdo é maior que 5. Então o processamento falhou, algo que seria comum aqui para a gente poder simular um erro que seria reprocessado. E vai acabar caindo nesse catch, mas eu não vou chegar nele aqui agora. mas eu não vou chegar nele aqui agora. Mas, se passou desse if e chegou aqui nesse console.log, a ideia é informar ao App Team Queue que a mensagem foi consumida com sucesso. Então, se faz esse hack passando a mensagem nos dois casos aqui, ele vai acabar utilizando lá em fields, tem o delivery tag, que é a informação do ID da mensagem para ele poder rejeitar ou para poder fazer o hack.

**[03:31]** Ok. Vamos fazer um teste nisso aqui e eu acabei colocando um setTimeout apenas para fins didáticos porque aí nós conseguimos ver a mensagem chegando aqui no consumidor e ela vai demorar um pouquinho para ser processada. Isso é muito comum, na verdade. Então, eu vou fazer aqui um npx node-mol contando para o meu arquivo. Pronto. Aí ele vai falar que tem uma pasta que não está sendo utilizada. Pronto. Aí ele vai falar que tem uma pasta que não está sendo utilizada. Pronto. Então, meu consumidor está rodando lá e minha fila está aqui. Então, se eu processar uma mensagem vazia, vou chegar aqui em Publish Message e mandar aqui um Publish Message, vamos voltar aqui para a fila.

**[04:27]** Está vendo que ela está unnecd? Então ela vai demorar aqui com esse SetTimeout 10 segundos para ter algum resultado. Depois vai ficar tudo zero porque ela vai ser rejeitada, nós vamos conseguir ver isso ali nos logs. Nós vamos conseguir ver isso ali nos logs. Então, olha só. Recebemos a mensagem ignorada e não temos mais nenhuma mensagem na fila. Nós sabemos que ela foi rejeitada justamente por conta do reject e ela não é reposicionada novamente. Nós podemos querer essa funcionalidade de colocar novamente na fila. Então, se eu passar agora um conteúdo que é menor que 5, também nós vamos ter o mesmo resultado, mas agora eu quero mostrar aqui a minha tela.

**[05:23]** o mesmo resultado, mas agora eu quero mostrar aqui a minha tela. Olha lá, ela apareceu Received1 e Processing, então significa que ela veio aqui e tem o ACK. Aqui no ReptMQ nós vamos ver que agora a mensagem foi descartada. Então é assim que a gente faz essa confirmação manual. Então lembrando mais uma vez, que enquanto eu não fizer uma confirmação, uma vez que o ECK automático está desativado, de nenhuma forma nós teremos perca dessa mensagem. Ela vai ser entregue aqui quantas vezes forem necessárias. Mas aqui que está o ponto agora de quando acontece um erro que nós estamos considerando naquelas duas categorias de erros, nós temos os erros não reprocessáveis e os erros reprocessáveis.

**[06:28]** Podemos ter qualquer coisa acontecendo aqui na aplicação. Isso é, vamos dizer, inexorável. Então, como que eu vou lidar com isso? E é muito importante o significado da operação, justamente porque depois nós temos estatísticas no ReptMQ. É separado as mensagens que são rejeitadas das que são confirmadas. Isso pode ser muito importante para entender o que está acontecendo no ReptMQ. Então, aqui no caso de uma mensagem que poderia ser reprocessada, o que eu poderia fazer? O channel, reject, passando a mensagem, e aqui vai como true.

**[07:21]** Então, agora, vamos publicar uma mensagem que seja maior que 5. Então eu vou chegar aqui e vou colocar 6. Ele vai demorar lá os 10 segundos porque aí nós vamos conseguir ver o que vai acontecer. Ele vai passar os 10 segundos. Falhou. Então, nós rejeitamos, mas ela vai voltar para a fila. Vamos ver que ela vai continuar sendo reprocessada. Até mesmo se nós comentarmos o setTimeout, vai ter um efeito de loop infinito, isso é muito comum, se você não passou isso com o AppChemQ, ainda você não está mexendo com a ferramenta, isso é muito comum, porque quando eu estou rejeitando, a mensagem logo volta, às vezes pode ter um pequeno delay, ela pode cair em outro consumidor se eu estiver rodando mais de um consumidor.

**[08:22]** rodando mais de um consumidor. Então, eu poderia deixar esse reject aqui, mas o que seria mais adequado, isso é uma visão de significado, é usar o neg, o negative ek, que é a extensão do reject, mas ele permite três parâmetros, ao invés de somente dois. Tem esse up to all, que também está presente aqui no eck, mas ele não é obrigatório. Ele significa que eu posso fazer um eck ou esse negativo em eck em bloco. Vamos supor que o meu consumidor vai lendo mensagens e não tem essa confirmação. Então, se eu fizer aqui um true, ou aqui também, então eu posso fazer um ACK naquele conjunto, ou fazer um negative ACK naquele conjunto, tornando mais efetivo em situações mais extremas, que eu queira mais performance.

**[09:24]** Não é o momento da gente falar sobre isso aqui. Mas eu não quero esse Option, então eu vou colocar False e aqui eu vou colocar um True. Então isso aqui equivale a fazer um Channel, Reject, Message, True. Mas a questão é o significado da operação. Eu estou dizendo aqui que eu estou fazendo esse negativo eec que a recomendação é para esses erros reprocessáveis, depois quando eu posso colher métricas do reptime queue, então tem a separação, não, que eu estou rejeitando mesmo mensagem que eu não consigo processar e aqui eu estou negando porque eu estou negando, porque eu estou querendo que isso seja reposicionado. Estou dizendo aqui a questão de significado do negar.

**[10:19]** Então, eles são a mesma coisa, mas essa separação te ajuda depois a segmentar isso melhor. No final das contas isso aqui não vai ter diferença nenhuma no momento que eu salvei aqui ele vai continuar reprocessando, não é assim que a gente faz reprocessamento é claro que tem estratégias, eu poderia colocar, tem um sleep aqui com o próprio javascript para poder demorar que ele faça esse neck que eu poderia colocar, mas aí eu estou tornando o consumidor mais lento. Aí quando acontece o quê? Ele vai demorar 5 segundos para poder pegar outra mensagem, pode ser a mesma novamente, mas em erros reprocessáveis alguma hora tende a dar certo. Claro que tudo tem que ter um limite. Se o meu banco de dados estiver fora por muito tempo, por exemplo, ou um serviço externo que eu me comunico estiver fora por uma hora, vou ficar reprocessando essa mensagem várias vezes durante a hora?

**[11:17]** Não, tem que ter uma estratégia para poder fazer esse reprocessamento. Mas aqui é só para que a gente entenda o uso desses três caras. Mas se você quiser usar o reject para todos os casos, não tem problema nenhum. A questão é que nós temos essa variedade, isso pode nos ajudar nas métricas ali do ReptMQ. É isso, mas às vezes você não está interessado em fazer essa segmentação ou não faz sentido, você tem que analisar de fato o contexto que você está.

---

← [Consumer Manual Acknowledgment - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a03-consumer-manual-acknowledgment-teoria.md) · [Dead Letter Exchange - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a05-dead-letter-exchange-teoria.md) →
