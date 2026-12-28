---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 21
titulo: "Usando filter para capturar erros dos consumidores"
duracao: "10:00"
status: transcrita
conteudo_id: 12194
video_id: "87e601db-e61e-46cb-927b-96bdcc063dbb"
temas: []
---

# Usando filter para capturar erros dos consumidores

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Entendendo estratégias de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a20-entendendo-estrategias-de-reprocessamento-de.md) · [Tratamento erros nao reprocessáveis](../m26-rabbitmq/f344-m26-a22-tratamento-erros-nao-reprocessaveis.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos acessando aqui o nosso CodeFlix, a suprimir do catálogo. Depois a gente tem entendido aí as estratégias de reprocessamento de mensagens, tratamento de erros. Agora nós vamos começar a implementar isso ali na nossa aplicação. Vai ser muito legal ver isso funcionando. Vai ser muito top. Então, nessa aula, eu quero mostrar como utilizar aquele exception filter para poder lidar com esses erros. E o bom é que essa lib que a gente tem ali do go-level-up-wmq, quando ela estoura um erro, ela cai lá no exception filter. Aí se torna muito legal trabalhar com esse reprocessamento, porque a gente pode delegar os erros que vão acontecendo nos consumidores para essa camada e não ficar colocando lá um monte de coisas dentro dos consumidores, tornando mais complexo esse código.

**[00:53]** Então, vamos aqui para o VS Code. A primeira coisa que eu quero deixar bem claro aqui no consumidor, nesse consumidor que nós temos, é que quando eu tenho o retorno dessa função, a biblioteca aceita que eu retorne aqui qual é a estratégia ali, se ele vai fazer um EC, que é o padrão. Se eu não retornar nada, como eu não tenho nenhum retorno aqui, ele faz o EC ali por padrão. Mas vamos supor que aconteceu aqui esse erro de validação, aí eu olhasse aqui, ah, eu tenho aqui um erro que é um instance off. Se eu não me engano, aqui ele vai lançar um... Esse carinha aqui, ele acaba lançando um bad request, se eu não estou enganado.

**[01:45]** Vamos simular, um bad request exception. Então, nesse caso aqui, eu já quero jogar ela para a minha fila morta que eu não tenho ainda. Então, eu poderia fazer aqui um retorno de 1.000 NEC. Está vendo ali, da Lib? Aí eu tenho dois parâmetros, mas da de um só aqui, que é o requeue, fazer o requeue falso. É um erro irrecuperável. Então, isso aqui pode ser feito, pode ter os seus consumidores aí tratando os erros conforme eles quiserem, circula aí com o trycatch e vai fazendo as coisas. Mas o que a gente vai fazer é jogar essa responsabilidade para essa camada do exception filter. A ideia é justamente essa. Então, vamos fazer aqui o seguinte.

**[02:32]** Esse tratamento de erro, ele vai ficar aqui no módulo do... do WebTMQ. Então, vamos criar aqui com o nest, vai ficar mais fácil. Vou criar um filter, vou chamar ele de... WebTMQ... ConsumeError. Esse é assim que eu vou chamar. Aí, estou com trocentas coisas aqui abertas na árvore do projeto. Deixa eu reduzir tudo isso aqui. Aí ele vai pegar... Deixa eu reduzir aqui também.

**[03:21]** Eu pego essa partezinha aqui e mando lá para... para dentro aqui do meu módulo. Então, eu tenho o exception filter. Então, eu defini ainda qual erro que eu quero capturar. Se eu deixar dessa forma que ele captura todos os erros... E aqui vem a nossa lógica. Aí, aqui vem o primeiro problema que quando a gente começa a ter vários tipos de contexto para poder lidar. Porque a gente tem a parte de HTTP e tem a parte do WebTMQ agora. E aí, eu posso ter exceptions filters, mas a não ser que você gere um exception filter que vai lidar com múltiplos contextos.

**[04:08]** Esse aqui, ele quer lidar exatamente quando a gente está lidando com consumidores. E só, se acontecer um erro, que às vezes pode ser o mesmo classe de erro que foi lançado lá no HTTP, isso aqui acabaria sendo lançado. Se eu colocar aqui a XPTO error, ele acabaria captando um erro lá, se fosse do HTTP. Então, tem que tomar cuidado. E a gente toma cuidado aqui. Primeira coisa, vou fazer um if. Se o host.getType vai ser igual, ou a gente poderia até inverter a lógica do if. Se ele for diferente de RMQ, que vai ser o valor que vai ser retornado aqui, eu vou descartar.

**[04:58]** Então, tome muito cuidado com isso. Inclusive, aqui eu posso colocar que o tipo... Senão, ele vai ficar cheando comigo por causa do generic. Pronto. Aqui, eu pego o tipo do contexto. Se eu fizer esse getType, quando foi lançado um erro do servidor HTTP, isso aqui seria HTTP. Então, aqui a gente já descarta logo de cara. Então, vamos ver aqui o erro. Dessa forma, eu consigo capturar todos os erros. Aí, eu posso chegar aqui no meu... Cadê o meu global filters? Está dentro aqui de nesta. Ali é o meu global config.

**[05:46]** Agora, eu vou ter aqui mais um filtro, que vai ser o REBT-MQ, consumeErrorFilter. Então, agora, quando eu lançar algum erro aqui, por exemplo, no meu consumidor, a gente vai ver que... vai ser possível fazer essa captura lá. Vamos só fazer um teste. Pronto. Então, agora, vamos pegar aqui a fila em questão. Vou publicar qualquer coisa lá. E aqui, ele está lançando infinitas logs.

**[06:32]** Deixa eu até parar isso aqui, senão, daqui a pouco, sei lá o que pode acontecer, que o meu VSCode explodir. Esse console.log que está sendo lançado é exatamente o que a gente colocou aqui. Então, o consumidor estourou o erro e a gente conseguiu fazer essa captura. Então, agora, eu tenho um lugar centralizado para poder lidar com esses erros. Isso aqui é muito bom. Eu posso fazer o que eu quiser aqui. Eu posso pegar esse erro e fazer um log de cada um desses erros. Pegar esse erro e fazer um log dele. Tendo em mente que agora... tenho várias mensagens chegando, lembre-se que o Nest tem um serviço de logger.

**[07:21]** Posso simplesmente fazer aqui um logger. E aí, você pode estar conectado com qualquer sistema de log. Pode ser o seu console mesmo que está rodando em desenvolvimento ou qualquer outro lugar. Aí, você passa ali a sua exceção e você está logando aquele erro que aconteceu. Então, esse aqui é o primeiro passo que a gente vai lidar. Mas essa configuração aqui, ela acaba pegando todos os erros, mesmo que você esteja no contexto de HTTP. Eu estou rodando ali o HTTP. Como é um filtro global, ele vai cair aqui nesse if e vai ser descartado. Estou executando coisas desnecessárias. Mas eu posso usar esse filtro local.

**[08:07]** A gente não fez essa utilização ainda. Lembrando que essas estruturas aí do Nest, como interceptors, guards, filters, essas estruturas podem ser usadas ali no contexto local. Então, vai ser isso que a gente vai fazer. Então, ao invés de usar isso aqui no contexto global, nós vamos habilitar em cima aqui do consumidor. E eu passo lá o meu new RAPTMQ consumeErrorFilter. A gente instancia ele. Foi de bola. Então, ótimo. Nós temos esse cara ali bonitinho, ali bonitinho.

**[08:59]** E aqui, vamos colocar... Vamos ficar mostrando 500 coisas aqui. Deixa eu colocar um monte de As, para a gente poder ver se ele vai mostrar lá tudo bonitinho. Então, não é global, mas eu vou tirar essa partezinha daqui. Show de bola. Agora, eu tinha uma mensagem que eu tinha publicado ali. Então, olha só. Aí sim, nós temos uma otimização. E mesmo assim, é bom colocar sempre o contexto mesmo, que a gente vai aplicar sempre esse filter em cima de um consumidor. Então, agora eu sei qualquer erro que cair aqui, e no caso, não preciso mais do try-catch. Qualquer erro que estourou vai ser capturado aqui pelo nosso filter, e a gente vai conseguir trabalhar com o erro fazendo lá.

**[09:53]** A gente vai fazer várias coisas aqui. Então, pessoal, vamos seguir na nossa saga. É isso aí, e até a próxima.

---

← [Entendendo estratégias de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a20-entendendo-estrategias-de-reprocessamento-de.md) · [Tratamento erros nao reprocessáveis](../m26-rabbitmq/f344-m26-a22-tratamento-erros-nao-reprocessaveis.md) →
