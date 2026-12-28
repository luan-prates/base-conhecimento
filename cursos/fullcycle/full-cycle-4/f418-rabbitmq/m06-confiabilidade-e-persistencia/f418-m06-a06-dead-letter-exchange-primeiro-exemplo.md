---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 6
titulo: "Dead Letter Exchange - Primeiro exemplo"
duracao: "09:51"
status: transcrita
conteudo_id: 15988
video_id: "779582a1-d377-44cd-8297-228852fb2b0c"
temas: []
---

# Dead Letter Exchange - Primeiro exemplo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Dead Letter Exchange - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a05-dead-letter-exchange-teoria.md) · [Dead Letter Exchange - Fila de retry vs fila de error](../m06-confiabilidade-e-persistencia/f418-m06-a07-dead-letter-exchange-fila-de-retry-vs-fila-de.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver o primeiro exemplo prático de Dead Letter Exchange. Nós teremos uma fila que vai ser consumida por uma aplicação consumidora e quando acontecer o NEC ou REJECT com o RQ e FALSE, tanto faz, então essa mensagem será roteada para a Dead Letter Exchange que vai para a Dead Letter Queue. roteada para a DeadLayerExchange que vai para a DeadLayerQueue. Então, vamos aqui para o código. É como se a gente estivesse consertando o exemplo anterior do 12-consumer-manual-ec, em que nós não fizemos o tratamento de erro. Então, é o mesmo arquivo, porém eu mudei o nome da fila e agora a publicação que nós vamos fazer, ao contrário da aula que nós fizemos com o Manual WEC, será feita diretamente na Exchange. A gente sempre sabe que é diretamente na Exchange, mas nós vamos deixar isso, eu vou deixar isso aqui bem claro, vai ser na Exchange Direct do Reptime Q. A configuração com Dead Layer funciona com qualquer outra Exchange. Então tem o NFA Kiwi, que vai receber ali as mensagens de novas vendas, de uma aplicação de vendas que é a aplicação produtora, que nós vamos consumir e gerar as nossas fiscais.

**[01:15]** É só uma contextualização. Ok, então é o mesmo exemplo daquela aula, que recebe aqui a mensagem, verifica se a mensagem é nulo ou se o conteúdo é nulo, e tem aquele erro lá, que se for maior que 5 o conteúdo, ele vai acabar mostrando aquela mensagem, e aqui embaixo nós temos aquele, né, que tem que, vamos discutir daqui a pouco. Beleza. Nesse primeiro cenário em que é verificado se o conteúdo da mensagem é inválido, que nós estamos usando apenas uma negação para verificar se ele não está vazio, isso aqui já dispara o dead letter, porque eu estou fazendo o reject falso. Então, vamos ver isso funcionando?

**[02:03]** Então, eu tenho a exchange e tenho a fila. As próximas duas coisas que eu tenho que criar é o novo par. Eu tenho que criar a exchange morta, nós criamos uma exchange separada para poder fazer isso. Essa exchange pode ser reusada entre outras filas, ela pode ter ligação com várias filas, como a MQDirect teria. Então, ela aqui vai ser direct. Também a exchange morta pode ter outro tipo, não é porque a gente está publicando numa direct que a exchange morta tem que ser direct. Isso depende de como você quer fazer o roteamento. Mas como nós vamos ter apenas uma fila morta, então eu vou criar aqui essa dead letter que eu vou criar aqui. Simples.

**[02:59]** Igual a gente está criando aqui a fila normal. Mas de onde que vem a configuração em si? Ela vem aqui na fila principal. Então, tem a configuração that letter exchange e eu passo o mesmo nome da exchange aqui debaixo. Ok. Como eu tenho que fazer o bind da exchange com a minha fila principal, eu tenho que fazer o bind da exchange morta com a fila morta também. Então nós vamos fazer aqui o bind da fila com a mkdirect, aqui eu vou colocar a routingKey como order.

**[03:50]** Aí tem que ter o bind também do par de dead letter. E eu vou deixar como order. Depois a gente vai entender exatamente isso aqui, eu volto aqui mais tarde, mas maravilha. Então vamos executar o nosso exemplo. Agora nós teremos aqui a fila anterior que está lá com a mensagem encalhada, a fila de nfe, da nossa aplicação de NFE, e está aqui a DLX. A DLX não tem nenhuma configuração atípica. É só a NFE que tem, está vendo esse DLX? Está um pouco pequeno, dá para ver aqui, está a feature habilitada, o x.letter.exchange tem esse x aqui na frente, que é algo personalizado quando você vê isso é o Reptium que usa bastante esse tipo de prefixo então agora é muito simples quando eu publicar na Exchange Direct...

**[05:12]** Porque a routing key é um dos segredos aqui e eu não vou colocar nada no payload. Vamos ver. Demorou um pouquinho, mas apareceu. Ela chegou na fila, mas acabou sendo publicada aqui. E ao consultar essa mensagem, ela não tem, ela tem zero bytes no payload, porque não tem nada exatamente confirmando aqui o que nós fizemos. Se é vazio, ele vai ser rejeitado. E ela vem com uma série de propriedades.

**[06:15]** aqui abaixo, XFirstDeathExchange, XFirstDeath outras coisas, é tudo em relação ao caminho que ela vai traçando ao longo do tempo de vida dessa mensagem, porque ela pode sair daqui, voltar de novo, ir para uma outra fila. Então, por exemplo, esse XFirstDeathExchange, que é a primeira exchange que ela passou, que é o AMQ Direct. Qual foi a primeira fila que ela passou? O XFirstDeathQI, NFQI. Qual foi a razão dela ter, a primeira razão dela ter caído na deadlier? Ela foi rejeitada. E aí tem a primeira, o x first e o x last, que vão ser iguais aqui porque ela só caiu uma vez.

**[07:02]** Além disso, tem o x death com o número de vezes que ela caiu aqui, nessa dead letter, a iExchange de qual ela veio, a fila de qual ela veio, a razão, qual é a routing key, e aqui o tempo, isso aqui é envolvido se ela tivesse um tempo de duração, dá para a gente poder depois ter uma métrica, que ela veio para cá, mas ela tinha um tempo de duração ainda. Então são muitas informações que quando a gente for consumir essa mensagem, seja diretamente dessa fila ou reprogramar para vir para a NFE, nós podemos usar para fazer o processamento que a gente precisa.

**[07:55]** Mas o segredo dela ter vindo para a fila foi justamente a routing key, porque a mensagem é publicada com a routing keyKeyOrder através do amq direct. Então, como eu não defini aqui uma configuração de dead letter RoutingKey, quando ela é negada aqui, então o RabbitMQ vai fazer um publish em dlx exchange usando a routing key original. Então, se a routing key é order, eu precisava ter aqui o bind da fila morta com a exchange morta, também chamado order.

**[08:43]** Se fosse outra coisa, ela ia bater na exchange, mas não ia chegar na fila. Então com o Exchange morta, também chamado order. Se fosse outra coisa, ela ia bater na Exchange, mas não ia chegar na fila, então isso é importante. Mas aqui na fila principal nós podemos colocar o dead letter routing key. Então você pode colocar aqui xspto. Então quando ele vai publicar, se tiver essa configuração, ele vai usar essa routing key ao invés da routing key original. Agora, se eu passar uma configuração como essa aqui ele vai dar um erro de acessão como nós já vimos aqui no curso, aquele precondition failed, porque a fila ela é imutável. Se eu precisar fazer essas configurações aqui, eu vou ter que reconstruir essa fila, vou ter que copiar essas mensagens para outro lugar. Não é o momento da gente pensar nisso agora. Então, por isso que também definir essas informações, pensar muito bem antes de definir é importante. Mas, simples assim, não tem que fazer nada a não ser negar a mensagem e ela está aqui para ser consumida.

---

← [Dead Letter Exchange - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a05-dead-letter-exchange-teoria.md) · [Dead Letter Exchange - Fila de retry vs fila de error](../m06-confiabilidade-e-persistencia/f418-m06-a07-dead-letter-exchange-fila-de-retry-vs-fila-de.md) →
