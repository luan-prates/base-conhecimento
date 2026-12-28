---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 6
titulo: "Fanout exchange"
duracao: "09:59"
status: transcrita
conteudo_id: 15915
video_id: "036eb483-d483-42b3-aec3-1f3fdb258b9a"
temas: []
---

# Fanout exchange

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Método sendToQueue e exchange default](../m05-exchange/f418-m05-a05-metodo-sendtoqueue-e-exchange-default.md) · [Topic Exchange - Teoria](../m05-exchange/f418-m05-a07-topic-exchange-teoria.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar da Exchange Fanout. Imaginando um cenário de e-commerce em que eu tenho uma aplicação que vai registrar as vendas do usuário. Então eu tenho ali as orders registradas. No processo de cadastrar essa order no banco de dados vai envolver várias outras coisas também, como enviar e-mail, fazer pagamento, estoque, NFE e várias outras coisas. Fazer tudo isso de uma vez só, de forma síncrona, vai fazer com que a nossa aplicação demore muito mais tempo para poder responder os usuários, fora a possibilidade de gargalos e erros, de ainda eu nem conseguir registrar esse pedido que é feito, e às vezes eu posso até registrar o pedido, mas eu tenho que terminar de fazer as outras tarefas, notificá-lo, fazer o pagamento com cartão de crédito, debitar em estoque, etc.

**[00:54]** Então eu posso delegar essa tarefa para outras aplicações, de forma assíncrona. Não é necessário enviar o e-mail ali exatamente naquele momento, fazer o pagamento ali naquele momento. Eu tenho que registrar a compra. Registrei a compra, depois nós vamos fazendo as outras tarefas necessárias. Isso faz com que desafogue a minha aplicação, ela consiga atender a muito mais solicitações e também eu me torno mais resiliente a erros, porque se eu não conseguir enviar um e-mail agora, porque eu estou usando um serviço externo de e-mail, aí eu posso retentar várias e várias vezes a mesma coisa para o pagamento, a mesma coisa para o estoque. Então, pensando no modelo Direct, que nós já vimos aqui no curso, nós poderíamos fazer a ligação aqui com a Exchange Direct e fazer o bind com cada uma das filas.

**[01:48]** Então, quando esse producer da order que aconteceu fizer a publicação, ele vai ter que publicar em uma routing key única para que chegue em todas as filas. Nós já vimos isso. Então, isso aqui pode ser ruim porque a gente tem um emaranhado de filas, aí tem que ficar fazendo os binds com ela, e aqui a gente está olhando um cenário que tem apenas três filas, mas nós vamos ter cenários que vão ter dezenas ou centenas de filas interessadas naquela mensagem, então pode ficar difícil de manter isso. Aí que entra a Exchange Fanout. Inclusive nós já vimos ela aqui quando, se eu não me engano, a primeira publicação que nós fizemos, nós trabalhamos com esse modelo. Então vamos supor que a gente tem aqui o AMQ Fanout, aí nós vamos fazer a ligação do produtor aqui com a fanout e os bindings com cada fila.

**[03:01]** Vamos fazer um binder aqui, aqui e aqui. Vamos pegar esse primeiro. Eu preciso de alguma coisa na routing key? Não, em nenhuma, tá? Porque quando eu publicar nessa exchange, todo mundo que está ligado com ela não interessa, você não coloca a routing key. Todo mundo vai receber a mensagem. Então, vamos supor que eu tenha aqui os dados da ordem de pagamento, Não interessa, você não coloca a routing key. Todo mundo vai receber a mensagem. Então, vamos supor que eu tenha aqui os dados da ordem de pagamento, não precisa de routing key, vou colocar de um em um segundo. Está vendo que todo mundo vai receber e vai consumindo as informações. Assim funciona. Então, se eu adicionar novas filas, basta que seja feito o bind e não é necessário mudar nada em producer, fazer nenhum apanhado com nenhuma outra...

**[03:51]** porque o binding pode ser desfeito e refeito a qualquer momento, ao contrário das exchanges e filas, que são imutáveis. Então, isso aqui torna muito mais simples a comunicação com as aplicações interessadas na mensagem. Agora vamos ver o exemplo via código. Nós vamos usar esse 09-Fanout-Exchange para poder simular esse exemplo da Fanout. Então, é aquele mesmo cenário que nós estávamos utilizando ali no WebChemQ, na verdade, Simulator, no Exchange. Nós vamos simular a criação de um pedido, acabei de fazer uma venda. Então vamos imaginar que teria na aplicação algum serviço ou algo assim, que faria a criação da order e a publicação.

**[04:38]** Coloquei o método exatamente com esse nome apenas para uma questão didática, mas poderia ser apenas o CreateOrder, ou createApenas, se você estivesse dentro de uma classe orderService, ou algo assim. Receberíamos os dados da order, criaríamos ela, e tem banco de dados, outras coisas que podem acontecer, depois que garantimos que ela está no banco de dados, aí sim vem a publicação, que está sendo feita aqui com o await. Então, esse método aqui de cima é o que publica recebendo a order. Criamos a conexão e o canal, o AppChameQueue. É feita a acessão com o Exchange, eu vou utilizar a padrão, mas nós já vimos que se não existir, ele acaba criando, e se caso existir divergente com o que está sendo passado aqui também vai dar erro. Então mesmo que é uma exchange padrão sempre é importante fazer a acerção. Aí depois nós vamos publicar nessa exchange, não tem routing key nenhuma e como é um objeto JavaScript que está sendo passado é importante fazer um JSONStringWiFi.

**[05:46]** Aí, order publicada, depois a conexão vai ser fechada. Seria assim que a gente acabaria fazendo. Então, aqui embaixo, estou fazendo a chamada de como que isso aconteceria, seria chamada para um controller da aplicação ou algo assim. Ok. Aí tem os consumidores que que a princípio eu não quero fazer o WEC nenhum, só para que a gente possa ver as mensagens nas filas. Então tem a fila de e-mail, a fila de pagamento e a fila de estoque. Todas com, eu comentei aqui o WEC, depois eu vou descomentar. Porque aí quando nós publicarmos a mensagem, ela vai estar lá na fila. É importante ver a mensagem aqui na aula do que consumi-la.

**[06:36]** Outro detalhe também que precisa ser acrescentado, isso por causa do JavaScript, é esse trecho que nós estávamos utilizando na última aula, apenas o await connection close não vai ser suficiente, porque quando o publish roda, ele vai rodar aqui tão rápido que ele pode fechar a conexão antes da mensagem de fato chegar ali no RabbitMQ. Web Team Queue. Então, esse set timeout com esses 500 milissegundos atrasa um pouquinho o fechamento e também o exit é importante aqui só para poder fechar o processo. Então, não se esqueça, se você estiver fazendo os exemplos, de acrescentar algo desse tipo aqui para não ter surpresas. Então, a gente vai fazer o seguinte. Primeira coisa, eu vou rodar cada consumidor, então e-mail consumer, depois payment consumer e depois stock consumer.

**[07:41]** stock consuma. Então, ele vai criar todas essas filas aqui. E nós teremos o bind default e o amq-fanout. Vamos confirmar se todas têm. Ótimo. Então, agora, com isso aqui feito, nós vamos fazer a publicação da mensagem. Então, order producer, aí ele vai publicar lá o pedido e nós teremos aqui uma mensagem. E aqui é o comportamento interessante com esse anécdota, a gente fala que a mensagem está no limbo ali, porque não sabe se ela vai ser consumida, ou melhor, consumida ela até está sendo meio que consumida, mas ela ainda está naquela situação que a gente não sabe se ela vai ser de fato totalmente processada ou não. E como o ECH manual, ela está presa lá com os consumidores, mas o ponto é que isso foi devidamente publicado.

**[08:51]** Então, replicou para todas essas filas. Aí eu posso, quando eu voltar o AQ, ele vai reiniciar cada consumidor, e aí a mensagem vai ser lida novamente. Aí nós vamos ver que a mensagem foi recebida, aqui também foi recebida, e aqui também foi recebida. Então o status agora das nossas filas é zero. Se eu receber tudo no console ali, foi tudo consumido. Então o fanout tem essa flexibilidade. Quando você vê que tem muitas filas ali que vão receber aquela mensagem, depois a gente vai conversar sobre uma outra exchange que é o topic, que talvez ela possa servir melhor em casos que eu possa ter uma variação do evento.

**[09:48]** Mas se você tem ali uma mensagem específica, ela vai para um monte de filas, não tem que ter um roteamento específico, pode usar a fanout que vai ser mais fácil que a direct.

---

← [Método sendToQueue e exchange default](../m05-exchange/f418-m05-a05-metodo-sendtoqueue-e-exchange-default.md) · [Topic Exchange - Teoria](../m05-exchange/f418-m05-a07-topic-exchange-teoria.md) →
