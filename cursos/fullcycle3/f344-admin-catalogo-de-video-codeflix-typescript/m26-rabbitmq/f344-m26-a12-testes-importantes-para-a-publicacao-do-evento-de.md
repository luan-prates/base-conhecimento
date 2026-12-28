---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 12
titulo: "Testes importantes para a publicação do evento de integração no RabbitMQ"
duracao: "16:13"
status: transcrita
conteudo_id: 12185
video_id: "38802e2b-b529-4616-80f7-9700499b8989"
temas: []
---

# Testes importantes para a publicação do evento de integração no RabbitMQ

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [ApplicationService e Scope Request](../m26-rabbitmq/f344-m26-a11-applicationservice-e-scope-request.md) · [Criando consumidor do video](../m26-rabbitmq/f344-m26-a13-criando-consumidor-do-video.md) →

## Transcrição

**[00:00]** Pessoal, dez belezas. Continuando essa saga aqui do nosso CodeFlix, sejam bem-vindos ao catálogo. Nesta aula, eu quero encerrar essa parte aí de publicação, esse assunto de publicação do evento de integração ali no ReptiumEQ, que vai ser consumido lá pelo outro microserviço, com os testes. Eu vou mostrar aqui alguns testes que poderiam ser feitos, a gente vai conversar sobre isso nesta aula, e depois nós vamos para a parte ali do consumidor, que vai receber o processamento do vídeo. O vídeo vai ser quebrado lá no MP4 com o MPEG-10. Então, bora aqui para o VS Code. Eu acabei criando dois testes dentro do vídeo módulo, eu vou explicar o porquê, porque fica mais fácil, uma vez que eu já tenho tudo montado, porque eu passo aqui os módulos, nós já vamos ter os repositórios, tanto ali de categoria, de gênero, de Cast Member, então, fica mais interessante para a gente poder brincar com o teste.

**[01:06]** E para poder testar todo esse arco ali do lançamento de eventos, é interessante testar com o Nest, porque ele está juntando tudo. Quando eu olho para o caso de uso de Upload aqui, é por isso que é legal trabalhar com eventos. No princípio, aqui não tem nenhuma publicação no ReptMQ, não faz parte do conhecimento desse caso de uso. Eu vou ter uma fragmentação, vou ter esse posicionamento dessa regra de negócio em outro lugar. Então, até poderia simular aqui esse comportamento e tal, colocando ali com o domênio evento imediato, registrando o list, beleza. Posso...

**[01:55]** Uma situação que eu gosto nesse caso, que como eu não tenho tudo isso junto, a gente fez o teste de imagem, que seria basicamente a mesma coisa dos áudios visuais. A gente poderia, aqui no começo, acabar acrescentando aquele In-Memory, nós não criamos um In-Memory Message Broker, poderia colocar esse cara, registrar um ouvinte nele, para ver se está chegando lá bonitinho, está tudo em memória, vai ficar muito simples, inclusive também a gente consegue fazer a publicação e até o consumo. Enfim, tá?

**[02:42]** Mas não é muito bom a gente fazer um teste, eu posso até fazer um teste, mas aí sai um pouco da alçada do que o próprio caso de uso está fazendo. Então, o que eu acabei fazendo? Primeira coisa, criei aqui um teste para verificar os handlers, os ouvintes do vídeo. Então, a ideia desse teste é verificar se esse ouvinte aqui está registrado bonitinho ali no Nest, se ele está recebendo as dependências, a gente acaba testando um monte de coisas de forma implícita.

**[03:33]** Esse cara, ele está lá no Video Providers. Ele está aqui para baixo, ele está na parte de handlers, que acaba sendo um serviço. Mas é muito importante que a gente veja se, de fato, ele está registrado, se ele está ok. Então, uma vez que eu dependo ali do Nest para ver tudo montado, eu criei um teste em que nós vamos montar o módulo de vídeo com as suas dependências. Então, a gente tem que pegar o Config Module, o Shared Module, o Event Module, o Use Case Module, porque tem a parte ali do Application Service, o Database Module, e a parte do ReptMQ.

**[04:22]** Como o nosso objetivo é só ver se esse handler está registrado, apesar da conexão com o ReptMQ ser rápida e tudo mais, a gente pode trabalhar com o conceito de módulos fakes, igual esse que eu acabei fazendo aqui. Porque veja só, o nosso Videos Module vai importar o ReptMQ Firefeature, e ele depende do AMQP Connection, passando para o Message Broker. Mas como tem que ser esse AMQP Connection? Ele não se importa se a gente passar um fake para ele. Então, eu acabei gerando um módulo fake que inclusive pode ficar em um outro arquivo, ele pode ser reusado em outros testes. A gente faz aquela mesma situação ali de exportar um...

**[05:10]** retornar um Dynamic Module. Então, eu falo que eu estou colocando o nome do módulo, ele vai ser global para o AMQP Connection ser global, e no final das contas ali eu tenho um publish com um GST-FM, isso aqui não vai ser utilizado, mas é apenas para poder ter uma instância mock básica. E aí, ele é acessível. Então, no momento que eu fizer isso aqui, vai ser essa instância que vai ser injetada lá no Message Broker, o nosso serviço, não vai ser feito conexão com o ReptMQ, eu reduzo o tempo desse teste, então fique ligado nisso também. Mas como nós temos dois serviços aqui, que inclusive eu acho que no caso agora... Vamos rodar.

**[05:57]** Acho que dá para fazer uma redução. Eu acho que esse Application Service aqui, por enquanto, vou deixar ele comentado, porque como a gente tirou o ScopeQuest, não precisa fazer isso aqui mais. Mas o nosso objetivo aqui... É ver se eu tenho, na verdade, os eventos registrados. Então, o que eu estou fazendo? Estou pegando o Event Emirator 2, que é um serviço global, e eu quero ver se tem um listener registrado para um evento específico.

**[06:50]** Inclusive, ele deu um erro aqui, mas o nosso objetivo é justamente esse. Verificar se o listener... Verificar se eu tenho um evento... Ou melhor, um listener registrado para esse evento, é muito importante para que, quando a gente tem a aplicação rodando, de fato, esse evento aqui vai ser lançado e vai resultar em alguma coisa. Agora... Está acontecendo aqui alguma questão? Eu tenho aqui o meu evento. O meu evento está com o nome correto. Ele está importado aqui bonitinho. Show de bola. Vamos ver se a gente consegue pegar exatamente esse serviço aqui, do Publish Module.

**[07:50]** Eu passo esse cara. O serviço está lá registrado. Então, está correto. Eu só queria ver se ele estava vindo ali. E ele não conseguiu identificar dado o que a gente colocou aqui. Era o Module Init que eu tinha esquecido, porque ele vai fazer o registro de todos os eventos, mas eu não sei se ele vai fazer o registro de todos os eventos. Então, eu vou fazer o registro de todos os eventos. Porque ele vai fazer o registro dos eventos depois que o módulo iniciou. Só compilar o módulo não é suficiente e essa parte aqui não é necessária. Então, fica um teste bem simples, mas muito útil para ver se eu tenho ali o registro.

**[08:39]** Um outro tipo de teste que daria para poder fazer, esse eu posso até mostrar aí no módulo extra, mas também não é um teste complicado. A gente pode pegar a classe do PublishVideoMediaReplacedInKiwiHandler e eu posso fazer com o ReflectionMetadata. Tem até um serviço do Nest que eu consigo extrair as informações de um decorator, por exemplo, para ver se de fato esse cara aqui está ligado com um determinado evento. Porque esse listeners aqui, ele me retorna uma função. Vamos até pegar aqui e fazer um console log desse cara. A gente vai ver que ele retorna ali uma função anônima.

**[09:27]** Então, a gente não consegue saber de fato qual é a instância que tem ali, mas sabendo que nós temos um listener registrado para o product já é suficiente. Aqui a intenção de mostrar para vocês a importância de fazer certas verificações. Agora, um outro teste que eu fiz aqui, que esse é mais complexo, eu quero ver se o meu evento está publicando no ReptMQ e se eu estou consumindo corretamente. É um teste de integração, mas um nível aqui bem mais alto, porque ele vai levantar banco, ele vai usar o ReptMQ e vai acessar ali o UseCase.

**[10:13]** Então, eu monto o meu módulo de vídeos, coloco ali o Unit of Work Coverage Provided by Scope Request e a gente tem que ter uma fila para poder fazer a publicação, senão eu não vou conseguir fazer a verificação depois. E é bom ter uma fila para teste e para esse teste específico que a gente está trabalhando aqui. Não tem a cerimônia em criar fila, o ReptMQ é preparado para criar um monte de filas, ele é feito justamente para isso. Então, o que eu acabo fazendo aqui? Para não esperar o canal do ReptMQ ser criado aqui pela Lib, a Lib do AMQP Connection Manager, pode estar definido lá no módulo do ReptMQ como...

**[11:08]** A gente nem colocou aqui como await falso, então, eu não tenho que esperar as coisas acontecerem para... Ele não espera a conexão com o ReptMQ acontecer para iniciar a aplicação. É bom criar um canal, nós mesmos, nós já fizemos isso, então, pego ali a conexão, faço a criação de um canal e no momento que ele estiver disponível a uso, nós vamos criar uma fila com esse nome, a gente vai colocar aqui tudo durable igual a falso, para não ter nenhuma surpresa. A Exchange e a Routing Key, nós estamos pegando exatamente do evento em questão.

**[11:59]** Eu poderia até verificar se a Exchange existe, mas como a gente vai usar a AMQ Directing, eu não estou nem fazendo a acessão dela, da Exchange. Então, eu crio a fila, faço o bind da fila com a Exchange em questão do evento de integração com a Routing Key em questão do evento de integração e aqui faço um purge. Eu estou colocando tudo isso encadeado para que não aconteça nenhum problema. Por que eu estou colocando esse DEM aqui? Eu não poderia colocar esse purge junto com esse Promise All porque ele executa tudo em paralelo. Então, não tem problema fazer aqui a acessão com o bind, dessa forma.

**[12:48]** O bind pode ser feito se a fila existir, depois que ela existir, vai acabar recebendo as mensagens ali roteadas pela Exchange. Mas o purge precisa ser feito depois que a fila existe. Então, eu sei que depois desse DEM aqui, esses dois já foram executados, no mínimo, o Assert Queue. Então, a gente limpa a fila e depois, aí eu vou criar uma categoria, um gênero, um vídeo, usa-se sempre ali o repositório. Está vendo aqui? Tudo isso aqui para cima é tudo o que nós já fizemos aqui no curso. Aí eu chamo o Use Case de Upload e nós vamos passar o novo upload para ele. Aqui, tanto faz o tamanho do arquivo, ou como o arquivo está, a gente só delimita as informações e depois faz aquela lógica ali de consumo, porque aqui, esperando, fazendo o await, depois que ele executar, ele já vai ter publicado lá na fila.

**[13:45]** Então, quando eu criar o meu consumo e fazer o resolve aqui com a promessa, esperando isso acontecer, vou ter que ter a mensagem e nós fazemos a acessão da mensagem. Então, aquele princípio que a gente fez lá atrás com o serviço de publicação a gente publica e vê se está na fila e aqui fecha o arco, porque aí nós vemos aqui que o Source ID e o File Path está conforme a gente espera, porque o Source ID vai ter que ser o ID do vídeo.video e o File Path é o próprio URL. E no caso aqui, como eu não sei como esse objeto de valor está, eu recupero o vídeo do banco de dados, uma vez que ele sofreu o update aqui com o caso de uso. Então, veja que o teste até ficou bem simples.

**[14:34]** O que ficou ocupando mais linhas são as configurações para que a gente possa rodar esse teste no final das contas. Então, esse aqui é um tipo de teste que nós podemos fazer, ele é importante. A gente tem o ReptMQ rodando localmente, então, acaba sendo um teste de integração com o NEST, o caso de uso, ReptMQ e banco de dados. E aí, com esse teste aqui específico, não precisaria, depois, num caso de um teste de integração com um controller da vida, fazer todo esse teste de novo. Tome cuidado com isso, porque aí eu estaria...

**[15:21]** Não fique fazendo retestes. Ainda mais nesses níveis aqui, porque, senão, vai ter um custo bem alto. Se você já tem esse teste muito bem feito com o render, ele já está ok, então, quando você está lá no controller, você vai só se preocupar com as questões da requisição e se ele está acessando o caso de uso e está passando os dados lá. Você já testou o restante, então, deveria funcionar, a não ser que você tenha um motivo muito específico para isso. Show de bola, pessoal. Então, fechamos essa parte aqui de publicação, agora vem o processo contrário, que o microserviço, quando ele terminar de fazer o processamento do MP4, ele vai republicar de novo a informação e nós vamos consumir e nós já temos um caso de uso ali para poder processar esse processamento do vídeo.

**[16:10]** Então, vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [ApplicationService e Scope Request](../m26-rabbitmq/f344-m26-a11-applicationservice-e-scope-request.md) · [Criando consumidor do video](../m26-rabbitmq/f344-m26-a13-criando-consumidor-do-video.md) →
