---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 10
titulo: "Dead Letter Exchange - Argumentos vs Policies"
duracao: "12:01"
status: transcrita
conteudo_id: 16007
video_id: "02180eb5-e77b-4603-a99e-ba57a549ec2b"
temas: []
---

# Dead Letter Exchange - Argumentos vs Policies

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Retry count e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a09-retry-count-e-dead-letter-exchange.md) · [Exchanges e filas duráveis](../m06-confiabilidade-e-persistencia/f418-m06-a11-exchanges-e-filas-duraveis.md) →

## Transcrição

**[00:00]** Agora que nós já sabemos trabalhar com Deadlier Exchange e Deadlier Queuing, nós vamos discutir sobre esse modo de configuração, que pode não ser eficiente. Até o momento, na verdade, tudo que foi feito aqui na questão de filas e exchanges foi feito via argumentos. em qualquer coisa que a gente acessar aqui, terá os argumentos para poder fazer configuração da exchange e também da fila. Nós já dissemos que a fila é imutável. Uma vez que você fez a criação dela com as configurações, com os argumentos, não tem como mudar. Você vai ter que excluir. E agora a gente já pode, com o conhecimento maior do ReptMq, a gente começa a pensar como fazer isso, mas não é esse momento que a gente vai conversar disso. A questão é que muitas vezes a definição de algumas configurações na fila via argumentos não é eficiente, porque pode mudar.

**[01:06]** E nós podemos pensar justamente nessa questão de dead letter. Nós não conversamos que existem várias abordagens que podem existir, também falamos aqui do tempo de expiração na própria fila de retry aqui, o not that there are kiwi, para poder voltar depois de um tempo, esse valor é aquele x message ttl definido justamente na fila. Então, definir algumas coisas via argumento se torna ineficiente, quando você tem um cenário que pode mudar. Então, nós temos os argumentos que definem essas configurações dos artefatos, do RabbitMQ, mas tem um outro recurso chamado de policies, que são formas dinâmicas de fazerem essas configurações.

**[02:05]** Nós podemos fazer configurações tanto nas filas, nas exchanges e em outras coisas também do Web Team Q. A policy pode ser aplicada ao mesmo tempo a várias exchanges, a várias filas. Não precisa reiniciar o Web Team Q, não precisa excluir a fila nem a exchange para aplicar essas configurações. Você pode mudar a qualquer momento, isso vale aqui para a configuração de Dead Letter Exchange, para a configuração de expiração também. Então isso se torna muito eficiente. É recomendado, inclusive, que você faça essa configuração da dead letter via policies. Às vezes você tem um cenário aí que você sabe que isso aqui não vai mudar, beleza, você usa lá os argumentos como nós usamos diretamente no código.

**[02:53]** Mas a política se torna muito melhor, porque você pode mudar a qualquer momento. Não são todas as configurações, por exemplo, de uma fila que podem ser aplicadas como policy. Configurações como o tipo da fila, nós temos aqui o classic, aqui o x, aqui o type, você tem que definir ali via argumento mesmo. Então, algumas configurações são permitidas em policies, outras não. E tem todas essas configurações do que pode e o que não pode na documentação do RabbitMQ. Nós vamos, nessa aula, fazer a configuração de DLX com policies.

**[03:40]** Então, nesse caso, como foi definido as configurações nessas duas filas aqui de DLX via argumentos, não tem o que fazer. A fila tem que ser excluída e recriada. Se a gente tivesse mensagens aqui, iria perder, mas tem como fazer uma cópia para outra fila, etc. A gente vai ver isso depois, não é o momento de a gente pensar nisso agora. Vou até excluir essa aqui também. A gente vai ver isso depois, não é o momento de a gente pensar nisso agora. Vou até excluir essa aqui também, mas na verdade falha não precisa, né? Então, o que eu faço aqui no meu código? Essas duas configurações que estão aqui, na verdade eu vou até fazer, eu estava até pensando em fazer aqui nesse 13, eu vou colocar aqui 14, com policies, vai ser melhor, para que eu não faça nenhuma mudança.

**[04:31]** Então aqui eu vou remover e aqui eu vou remover também. Essas configurações todas vão ficar dentro das políticas, a fila vai ficar mais livre. E agora nós vamos rodar um comando dentro do Reptmq para poder fazer essa configuração da política. Na verdade, tem várias formas de fazer. Eu posso fazer via comando, dá para fazer até via HTTP. Também tem a parte de policies que fica aqui dentro de admin, porque é somente quem tem permissão que pode definir essa policy. Então, eu posso clicar aqui em policies, não tenho nenhuma. Aí posso dar um nome para ela, tem várias configurações aqui. Então, para deixar isso ciente também.

**[05:17]** Mas vamos entrar aqui no bash do container que está rodando com o dock do ReptMQ. Então, o comando vai ser exatamente esse aqui. Nós vamos usar o ReptMQController, que define, administra várias coisas no ReptMQ, com a instrução setPolicy. Aí aqui vem o nome da policy, pode ser qualquer coisa. Vamos começar aqui pela retry. Na verdade tem que ser a nfq, que é a primeira. Esse outro argumento com ponto asterisco é uma expressão regular. Isso aqui é muito poderoso porque a política ela é aplicada, ela pode ser aplicada a várias filas. Então você pode passar uma expressão regular aqui.

**[06:04]** No caso, eu quero definir aqui somente NFE-Kiwi. Então o que importa na verdade aqui vai ser esse que está entre aspas. Na verdade até aqui eu vou colocar NFE-Kiwi-DLX, não posso deixar o nome dessa forma que estava aqui. Aí o próximo argumento são as configurações que eu quero colocar. Aqui você tem que entender de fato as configurações disponíveis. Então já tenho o DeadlierExchange, que vai ser o DLX exchange. E aí eu faço o apply to, que é a opção para filas, porque se eu estivesse criando a política para exchanges, aí aqui eu aplico para exchanges.

**[06:58]** Então eu tenho o nome dela, com a expressão regular, como já está o nome definitivo, só vai ser para a própria fila. E tem o priority, que às vezes eu posso estar definindo uma política que está em conflito com a outra, então esse número aqui inteiro, quanto mais alto, a política é prioritária. Porque às vezes eu posso estar definindo várias configurações, várias políticas podem ter configurações iguais, então vai prevalecer a que tiver a configuração mais alta. A gente pode deixar um número alto, pode deixar esse 7, enfim. Então, ele vai mostrar que criou a política, então a atualizar aqui, está aqui a nossa política no virtual host bar, com o pattern que é o nome da fila, que é o nome da política e a definição.

**[07:46]** Se eu entrar aqui, eu posso excluir, não tem nenhuma outra opção. Agora, eu vou criar a política para a fila de retry, que é a nossa, entre aspas, dead letter queue. Então, vou mudar aqui para retry o nome. O nome da fila é retryKey. A dead letter exchange vai ser a mqDirect para que a mensagem volte. Então, a mqDirect vai quebrar a linha aqui. E aí tem o TTL. Message aqui. Na verdade, o message é, na verdade o message.ttl. Então eu vou definir ele como abre aspas message.ttl.

**[08:39]** Pronto. Algo também que é interessante em relação a essa definição de policy, apesar de estar aberto aqui que você define o JSON com as configurações, se caso alguma configuração não estiver ok, ele dá um erro ali, tá? A mesma coisa acontece aqui com a interface. E quando eu defino a política, ela aparece aqui do lado, e também tem a linkagem com o ReptMeQ Management, então se torna mais fácil. Então as duas políticas foram aplicadas. Porém eu acho que eu salvei, ele estava com o consumidor rodando. Vou fazer o seguinte aqui, vou matar todas essas filas e vou tirar o consumidor da jogada, só para a gente poder fazer tudo do zero.

**[09:38]** Então, pronto. Pronto. Agora na hora de criar as filas não vai ter mais a configuração. Foi só para certificar porque ele aparece aqui a configuração da LX, mas é por conta da política. É só para ter certeza. Então, quando eu entro na fila, eu tenho a configuração lá e ela está aplicada por conta da policy que está presente aqui também, aí aqui o TTL que nós definimos. Então, vamos fazer aqui um teste de pegar a MQDirect com a launching key order e passa aqui o número 6, ele vai ter que fazer o procedimento ali de retry, processando e depois joga lá para a fila de falha.

**[10:35]** Pronto, é a última retentativa e foi para a fila de falha. Então olha que legal, ela vai estar aqui agora na fila de falha, ao a gente atualizar, está presente ali. Então com essa política, eu defino em tempo de execução, sem reiniciar o AppChameKill, sem excluir filas, se torna muito mais eficiente. Agora, tome cuidado às vezes ao usar um pattern, que permite expressão regular, você pode aplicar a filas que você não espera. Aqui nós temos três filas, mas no ambiente em produção tem até paginação aqui, que ele vai mostrar, se você tiver, por exemplo, mil filas, ele vai mostrar as mil filas aqui só nessa página.

**[11:26]** Então, dependendo de como você aplica a política, você pode não ter controle de quais filas que foi aplicado. Mas é um recurso muito mais poderoso do que os próprios argumentos. A questão de definir certas configurações de filas e exchanges com argumentos pode ser muito eficiente justamente por que a questão da imutabilidade é boa, porque você garante que essa fila não vai mudar, mas aí emperra quando você precisa fazer mudanças.

---

← [Retry count e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a09-retry-count-e-dead-letter-exchange.md) · [Exchanges e filas duráveis](../m06-confiabilidade-e-persistencia/f418-m06-a11-exchanges-e-filas-duraveis.md) →
