---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 23
titulo: "Criando dead letter queue"
duracao: "11:37"
status: transcrita
conteudo_id: 12196
video_id: "112ffee4-f6bf-40d9-bbc7-92dc9270d66e"
temas: []
---

# Criando dead letter queue

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Tratamento erros nao reprocessáveis](../m26-rabbitmq/f344-m26-a22-tratamento-erros-nao-reprocessaveis.md) · [Instalando plugin de delayed messages](../m26-rabbitmq/f344-m26-a24-instalando-plugin-de-delayed-messages.md) →

## Transcrição

**[00:00]** Salve Dez, beleza? Continuando essa saga aqui do nosso CodeFlix, assistindo o catálogo. Agora, vamos trabalhar com a Dead Letter Queue, que é aquela fila morta ali, que a gente já conversou sobre aquele reprocessamento e tratamento das mensagens que vão resultar em erro, que vai ser uma zona morta em que nós não vamos fazer nada. Jogou na fila morta ali, vai ter uma outra área na nossa aplicação, aí já seria um outro assunto para que a gente possa ir vendo ali o que está acontecendo, vendo os problemas, enfim. Então, vamos chegar aqui na nossa aplicação. Como que a gente trabalha com essa fila morta?

**[00:49]** Na hora que vai se criar a fila, isso é muito importante, nós podemos passar várias opções. Aí vem aqui o Queue Options, na hora de fazer a criação, tem a opção de fazer assim, Dead Letter Exchange. Então, lembra lá que eu falei que tem a exchange morta? Então, a gente pode colocar assim, DLX, que é o nome que normalmente é colocado, ponto exchange. A gente teria uma exchange morta, e eu posso passar uma Routing Key, que quando a gente fizer o NEC da mensagem aqui, ela vai ser publicada nessa exchange, por essa Routing Key, e depois a exchange que é responsável por mandar para a fila morta.

**[01:42]** Beleza. Ao salvar isso aqui, vai acontecer um erro que é comum, porque na hora que ele tenta fazer a acertação com a minha fila, ele vai falar aqui que a gente não consegue fazer isso, primeiro que a exchange não existe, e segundo que ela existisse também, a fila já está declarada lá. Então, eu teria que matar a fila, eu não posso mudar, as configurações da fila são imutáveis. As configurações da fila estão lá, eu teria que recriar ela novamente. Tem uma outra configuração que eu poderia passar aqui, que é o Message TTL, que é o tempo que ela seria reentregue à fila original, se a gente fosse trabalhar dessa forma, a gente não vai, porque vai ter outra estratégia lá de retry.

**[02:37]** Então, eu vou deixar essa estratégia aqui. Tempo de vida da mensagem na fila, aí ela vai ser republicada, para ser republicada. Aí, a questão é, a gente está fazendo aqui toda uma configuração para tornar o manuseio do ReptiumQ o mais simples possível, para não ter que ficar fazendo nenhuma criação na mão, tem a parte dos tests também, então como que eu vou fazer aqui a criação dessa exchange? Seria bom que a gente pudesse criar ela de forma automática, a gente consegue fazendo a configuração lá no nosso módulo do ReptiumQ.

**[03:30]** Então, lá na parte do for root, aqui no useFactory, a gente passa aqui exchanges, então vou passar aqui, name vai ser a dlx.exchange, o tipo dela vai ser topic, e eu vou explicar o porquê. A gente tem aí o tipo direct, topic, fanout, nós temos vários tipos, vou colocar como topic. E aqui vem a opção dessa exchange, vou colocar, apesar que vai ser, acho que ele é durable por padrão, não precisa nem passar, isso aqui já está bom, show de bola. Então, beleza, agora na hora que ele recarregar aqui a aplicação, eu não sei se esse erro vai acabar crashando totalmente, que ele não consegue criar a exchange, mas vamos ver.

**[04:23]** Olha lá, a nossa exchange aqui, ele conseguiu criar, mas ainda a aplicação deu erro. Show de bola. Agora nós vamos criar a fila, posso passar aqui o kiwis, então nós vamos criar aqui o nome da fila, então quando a aplicação iniciar, ele já vai tentar fazer a sessão. Então eu vou criar a dlx kiwi, passo qual é a exchange que ele vai estar ligado, que é justamente ali de cima, e a routing key vai ser um hashtag. Eu vou explicar o que significa isso daqui a pouquinho. Vamos salvar aqui, ele vai dar um erro ali, o que interessa é se ele criou a dlx ali.

**[05:14]** Criou a nossa dlx, combined com a exchange certinha. Show de bola. Agora, ele está dando um erro ainda, exatamente por que? Eu tenho que matar a minha fila na verdade. Vamos fazer aqui, pegar essa fila, vou fazer um delete kiwi, aí agora eu salvo a aplicação de volta.

**[06:03]** Agora não deu mais erro e ele vai ter agora a minha fila. Está vendo tanto de tagzinhas, features que ela está habilitada? Quando eu olho para ela aqui, essa questão da dead letter, ela fica toda aqui como se fosse um cabeçalho. Então eu tenho ali a minha exchange, qual é a minha routing key da dead letter. E aí eu tenho então a minha exchange morta, que está ligada às outras filas aqui por conta dos erros que foram criados. Deixa eu tirar isso aqui para não confundir. Maravilha. Então, vamos ver aqui o comportamento.

**[06:48]** Eu não tenho nenhuma mensagem no momento na minha fila. Se eu publicar uma mensagem qualquer, ele vai dar lá o erro de validação, aquele unprocessable entity. E ele vai ter que cair na minha dead letter. Olha só, caiu aqui. Então, ao fazer aqui um get, eu tenho a mensagem que foi publicada originalmente. Qual é a fila que ela estava, a razão foi rejeitada. E tenho também a routing key. Agora vai fazer sentido a configuração que a gente fez. Por que eu estou colocando essa routing key aqui?

**[07:35]** Para exatamente usar a mesma routing key original ao qual a mensagem vai ser publicada. Que aí fica fácil da gente fazer o rastreamento. E essa dead letter, para que ela receba a mensagem da exchange morta. Porque quando a gente está fazendo isso aqui, ela é mandada para a exchange. Ela vai ser mandada com essa routing key. Mas vamos supor que eu queira essa dead letter, ela pode ser usada para zona morta de outras filas também. Então, a gente pode usar essa configuração aqui de routing key, hashtag, desde que a exchange seja topic. E aqui eu estou falando que eu aceito qualquer routing key.

**[08:22]** Então, isso aqui seria uma zona morta genérica. Mas nada impede que eu crie filas mortas específicas para uma fila. Ah, então poderia ter uma fila morta só para a minha fila em questão? Só para o microvideos admin? Sim, eu poderia ter uma fila morta para ela. Aí eu poderia fazer essa especificação aqui ou no módulo do próprio vídeo. Fazer nesse módulo genérico pode fazer ele ficar conhecendo um pouco dos detalhes de cada fila que tem que ser criada.

**[09:11]** Mas eu não vejo problema a princípio. Porque aqui se tornaria bem fácil fazer todas essas declarações. Então, eu criaria ali todas as minhas filas mortas. A exchange pode ser uma só. Mas a fila morta para cada fila ali, eu teria auditoria para cada fila, cada erro que está acontecendo. Ou poderia generalizar, que aí eu vejo de forma geral a zona morta e as mensagens que não foram reprocessadas. Existem várias abordagens. Para o nosso caso aqui, não justifica criar várias filas mortas porque eu tenho apenas uma fila para poder ficar fazendo um processamento só. Mas é bom que você já tenha isso em mente. Se você tiver um cenário bem complexo, é bom que você tenha várias filas mortas para poder fazer essa segregação.

**[10:04]** Mas no caso de generalizar, se não for topic, a gente não consegue ter uma routing key usando esse tipo de notação. Eu posso utilizar aqui até uma expressão regulada para utilizar um wildcard como um asterisco. Ah, eu quero pegar, por exemplo assim, quero fazer um bind aqui, eu quero pegar todo vídeo, asterisco. Aí ele pegaria somente, nessa fila morta, receberia todas as mensagens que teria a routing key vídeo, ponto, qualquer coisa. Se tivesse alguma coisa de categoria, de gênero, a gente não receberia. Então dá para poder fazer esse tipo de situação, mas esse aqui pega tudo. Beleza pessoal, então já temos a nossa configuração.

**[10:49]** E lembrando como que é publicado lá na fila morta. Exatamente com esse comportamento. Quando ele faz o REJECT, REQUEUE, FALSE, ou seja, um NEC, não REQUEUE, ele vê que tem a configuração da DEAD LETTER e manda para lá. A gente vê essa configuração. Aqui tem como você configurar esses argumentos, eles estão presentes aqui. Pelo menos deveriam estar aqui. DEAD LETTER EXCHANGE, DEAD LETTER REQUEUE, pra não ter que digitar com risco de errar. Você pode clicar aí e fazer a configuração da sua fila manualmente. Foi de bola pessoal, então vamos evoluindo a nossa saga.

**[11:36]** É isso aí e até a próxima.

---

← [Tratamento erros nao reprocessáveis](../m26-rabbitmq/f344-m26-a22-tratamento-erros-nao-reprocessaveis.md) · [Instalando plugin de delayed messages](../m26-rabbitmq/f344-m26-a24-instalando-plugin-de-delayed-messages.md) →
