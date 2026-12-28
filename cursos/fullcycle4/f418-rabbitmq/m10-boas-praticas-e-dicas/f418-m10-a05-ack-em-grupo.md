---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Boas práticas e dicas"
aula: 5
titulo: "Ack em grupo"
duracao: "16:14"
status: transcrita
conteudo_id: 16350
video_id: "2e3816f9-0cd9-45fa-a00c-d554f2fd9954"
temas: []
---

# Ack em grupo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Boas práticas e dicas](f418-m10-boas-praticas-e-dicas.md)

← [Implementação da idempotência](../m10-boas-praticas-e-dicas/f418-m10-a04-implementacao-da-idempotencia.md) · [Deduplication](../m10-boas-praticas-e-dicas/f418-m10-a06-deduplication.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o Acknowledgement em grupo. Isso vai servir tanto para as filas clássicas, quórum e também para os streams. E essa configuração é muito importante para que a gente aumente o throughput de mensagens. de mensagens. Porque se nós estamos fazendo um ECK por mensagem, pode ser que no seu contexto isso não tenha um impacto no seu throughput ou até tenha um impacto no seu Trollpool, ou até mesmo no RabbitMQ.

**[00:50]** Mas nós devemos pensar que num cenário que eu tenha um, dois, três, dezenas de consumidores ativos, se cada um desses consumidores tem que ficar fazendo um hack para cada mensagem disponívelível para cada mensagem lida sendo que eu tenho milhares de mensagens publicadas às vezes por segundo ou por minuto imagina que é todos eles fazendo essas operações em rede e o RabbitMQ tendo que lidar com um hack um por um fazendo movimentações nas filas. É óbvio que isso vai ter um impacto não só na questão de rede, a gente está usando bastante rede, vai ter uma latência maior, mas também vai aumentar o processamento do ReptMQ.

**[01:38]** Então, para que a gente tenha mais velocidade, a ideia e esse é o ponto, você não é obrigado a trabalhar com isso em grupo. Se você precisa de ter mais eficiência e throughput de mensagens, faça o Acne Knowledgement em grupo. Nós vimos esse conceito lá com os streams do Store do Offset, lá com Java, ele faz o Store a cada X mensagens processadas ou depois de um timeout. Isso já está configurado lá, mas dependendo da stack que você está utilizando, a biblioteca não tem esse suporte. Mas nós temos também essa possibilidade com as filas clássicas e column, nós podemos fazer o acknowledgement em grupo.

**[02:30]** Vamos imaginar que nós temos aqui a mensagem 1, 2 e 3. Nós sabemos que a fila vai ser o primeiro que entra e o primeiro que sai, certo? Então, eu recebi essas três mensagens, eu poderia fazer o ECK em cada uma delas. o ECK exatamente só no 3. Faço o ECK aqui. No 3. Eu falo que ele pode fazer o hack para as outras mensagens também. Então eu pego, aqui nós estamos falando do identificador da mensagem que está ali com o consumidor, eu pego o delivery tag maior que eu quiser e falo que é para fazer o hack para trás. Então ele remove o 3, o 2 e o 1. Então funciona exatamente dessa forma.

**[03:48]** É diferente lá do Streams que eu não tenho essa remoção, eu só faço o story de onde eu li. Então eu sei que ali para trás eu já li todas as mensagens. Para que a gente possa fazer esse hack em grupo, vai ser necessário fazer o channel.hack, passando a última mensagem com o true, que aí sim ele vai falar, olha, faz o hack de todas as anteriores, que na verdade alguma anterior pode ter sido feito hack, mas pegue todo mundo, pegue todos os delivery tags dessa mensagem para trás e faça o hack deles. Então essa aqui pode ser a mensagem 3. Mas nós temos que tomar cuidado, vamos supor que nós queremos processar 10 mensagens no EC.

**[04:48]** E o OptimQ vai te entregar 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, as próximas 10 mensagens. Mas no caso ali do Node, como nós estamos trabalhando com promessa, a ordem de processamento não é garantida. Então você pode, às vezes, processar assim. 1, 3, 5, 6, 10, 11, 12, 7, 8. Deu aqui. 1, 2, 3, 4, 5, 6, 7, 8, quanto deu aqui? 1, 2, 3, 4, 5, 6, 7, 8, 9, e aqui está faltando 4, né? Está faltando 4, 9. Vamos supor que eu fiz isso aqui, processei dessa forma, o 9 ainda não foi processado.

**[05:40]** Então se eu quero processar 10, eu não consigo, porque se eu fizer um ECK aqui no 10, tem a mensagem 9 que ainda não foi processada, pode ter acontecido um erro. Então nós temos forma de processar por quantidade, que são 10, e também por timeout. Para não deixar nada sem fazer EC em grupo, qual que é o maior? Está faltando o 2 também, né? Então aqui eu conseguiria fazer o EC apenas do 1 a princípio. Mas vamos supor que viesse o 2 para cá. Então eu posso fazer o EC do 1, 2, 3 e 4.

**[06:31]** Mas aí, se eu já fiz o ECH do 1 nesse timeout, aí eu tenho 2, 3 e 4, eu posso fazer o channel ECH com a mensagem 4 true. Entende? Então, é assim que acontece por debaixo dos panos. E aí, se acontecer de alguma mensagem que está sendo processada, vamos supor que o 9 aqui deu erro, o consumidor falhou, as outras mensagens que já foram processadas vão voltar para esse consumidor, ou para o outro consumidor, ou para outro. Por isso que a indepotência é interessante, principalmente nesse caso, porque aí eu vou descartando essas mensagens. Já vamos fazendo...

**[07:18]** Vou até fazer um hack, juntar essas mensagens e fazer um hack também. Mas o ponto é que tem que tomar cuidado justamente com esse processamento fora de ordem. Aqui eu tenho o código, o exemplo que vai mostrar esse ECK em grupo, eu criei dois arquivos, um de consumer e outro de publisher. É o mesmo arquivo da idpotência, porém acrescentada essa regra de processamento do EC em grupo. Então, essa parte aqui do topo de conexão, de reduce, dos erros, até o process message, o init database process message, é a mesma coisa. Não tem diferença nenhuma. A diferença está apenas no consumer. Logo aqui de cara, nós vamos ter três informações para poder fazer esse rastreamento e cuidar dessa ordem para que a gente faça o WEC de forma correta.

**[08:25]** Então, eu tenho aqui um buffer de mensagens que vai guardar na key, é o mapa do JavaScript, o delivery tag, que é justamente essa informação que é usada para poder fazer o WEC lá no ReptMQ, e a mensagem. Guardamos também qual foi o último acknowledgement no delivery tag. Estou iniciando o programa, agora vou iniciar com zero. E o batch de mensagens, eu quero fazer o hacking grupo de quantos em quantos? 10 em 10, 100 em 100, o que for. Aí tem essa funçãozinha que eu não vou mostrar agora, essa aqui também não. E o método de consumo. Então ele vai processar a mensagem e vai adicionar no mapa o delivery tag e a mensagem. E aí ele vai tentar processar o batch. Então essa função que está aqui, ela cria um array das mensagens prontas para o AEC, e aí ele vai pegar aqui do último AEC feito, do último delivery tag com AEC feito, do último DeliveryTag com Eque feito Vai somar mais um E vai tentando Justamente pra que a gente pegue na ordem Então ele vai olhar assim agora DeliveryTag1 tá presente Lá no meu mapa?

**[09:39]** Ah, está Então ele vai adicionar Aí ele soma no current tag mais mais. Se já o 2 não tiver, aí ele vai sair desse while e vai ver se o tamanho desse ready to hack é maior ou igual ao batch size. Porque se for, ele pega a última mensagem desse grupo, aí faz um echo com true. Caso não seja, é aquela situação que a gente estava falando antes, ele não vai fazer nada. Aí aqui embaixo, se eu fiz o echo, eu guardo esse delivery tag nessa variável e faço para cada mensagem que eu fiz ali daquele grupo do ready to act, eu removo aqui das mensagens processadas.

**[10:39]** Esse flush pending X é justamente para o caso do timeout. Então, é o código parecido, mas aí eu vejo assim, ah, eu tenho aqui mensagens para poder fazer o ECH, então eu pego a última, pode ser uma mensagem, duas, três, o que for, não é, são as 10, mas eu já faço para não ficar ali em off. Então, ele sempre fica analisando. Então, toda vez que eu processo, ele vai fazer isso. Também, quando eu vejo que existem mensagens, ou melhor, a mensagem já foi processada, ele acrescenta também e tenta executar. Se tem aquele cenário que tem alguém processando a mensagem e também não retorna nada, eu comentei disso na última aula, está feito o lock ali, eu vou deixar como está, ele vai acabar voltando aqui se a mensagem for duplicada e tem lá o erro de negócio, você pode fazer o recue, ou melhor, não o recue para poder tratar com dead letter, enfim.

**[11:54]** Aí aqui embaixo, eu tenho um set interval com 5 segundos de timeout, que vai executar aquele flush pending X. Ele até é retornado aqui, porquequele graceful shutdown também eu posso fazer isso. Olha que legal isso, né? Eu posso, no momento que ele vai morrer... Então eu chamo aqui o meu buffer, o meu flush buffer, né? A ideia de limpar tudo isso. Vamos fazer a brincadeira? Deixa eu avaliar aqui se... Estou com a fila sem mensagens? Ótimo. Então eu vou iniciar aqui o meu consumidor. Eu tenho um arquivo de publicação nessa fila.

**[12:47]** Então aqui eu vou publicar 25 mensagens. Então vai ter um grupo final que vai ter 5. O que ele vai acabar fazendo? Ele vai fazer esse E de 5 depois que acontecer o timeout. Então, vamos fazer aqui o publisher.ts. Aí publicou as 25 mensagens. Esse primeiro aqui. Os logs aqui são bem auto-explicativos. Ele está mostrando aqui. Ele está adquirindo log para todo mundo. Vamos ver aqui o hack que ele fez. Eu tenho aqui um hack de 1 até 10.

**[13:52]** Eu tenho aqui um ECK de 1 até 10, e tem o ECK final de 15 restantes, que foi o que ele fez. Então, esse ECK em grupo... Ah, não, na verdade eu estou no... tem que ser no consumer. Na verdade, no consumer,, já tem tanto consumer aqui. O EC em grupo acontece aqui. Já no caso do EC final,, é o PENDEN. Vamos publicar mais mensagens. Publiquei mais 25.

**[14:45]** Aqui o cenário que nós temos tem a publicação e depois tem o consumo. Ele poderia ficar publicando novas mensagens para ver justamente que às vezes ele iria pegar ali as 10 e depois iria pegar somente algumas ou iria mostrar várias vezes o hack em grupo a 10 consecutivas, Ou iria mostrar várias vezes o hack em grupo, ah, 10 consecutivas, 10 consecutivas, 10 consecutivas, depois, sei lá, processou apenas 3 mensagens restantes. Aqui, na verdade, ele nem processa mais, porque quando eu estou publicando, até seria bom fazer o reset do banco, né? Porque os IDs das mensagens aqui estão sendo passados na publicação, até assim que se faz aí no caso com o Node. Aí eu até mostrei na última aula como acessar aqui com o Postgres nós podemos fazer um truncating na tabela de messages pra poder limpar ela como ela não tem chave estrangeira, então dá pra fazer isso e um flush out só por segurança aqui no Redis, aí ao fazer a publicação novamente, ele vai consumir as mensagens, aqui elas já vão ser processadas.

**[16:01]** Enfim, então isso aqui nos garante um throughput muito maior, porque eu evito de fazer comunicações a todo momento com o ReptMQ, que é o mesmo princípio que nós temos lá com os streams.

---

← [Implementação da idempotência](../m10-boas-praticas-e-dicas/f418-m10-a04-implementacao-da-idempotencia.md) · [Deduplication](../m10-boas-praticas-e-dicas/f418-m10-a06-deduplication.md) →
