---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 9
titulo: "Topic Headers - Teoria"
duracao: "07:02"
status: transcrita
conteudo_id: 15918
video_id: "e287e5f5-04ae-49af-ab73-82a1a2eccb5d"
temas: []
---

# Topic Headers - Teoria

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Topic Exchange - Prática](../m05-exchange/f418-m05-a08-topic-exchange-pratica.md) · [Topic Headers - Prática](../m05-exchange/f418-m05-a10-topic-headers-pratica.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver o último tipo de exchanges, que é o tipo headers, que é o tipo mais flexível de todos. Mas como eu fiz lá com o topic, que antes nós vimos que é possível fazer com as outras exchanges, mas não seria muito eficiente, vamos ver esse caso aqui, que é um outro caso que eu peguei para que a gente possa pensar no modelo das filas. Vamos supor que a gente tenha um sistema como um Google Drive, um S3 da vida, em que você sobe os arquivos, tem que fazer o armazenamento deles, mas claro, quando você está subindo esses arquivos, pode ter algum processamento envolvido, verificação de vírus, vai também que é um sistema, às vezes, que faz alguma otimização nos arquivos.

**[00:48]** Então, quando você sobe, essas otimizações podem rodar em background. O usuário vai ficar esperando o upload e não faz sentido nenhum fazer todas essas verificações ali enquanto o usuário está esperando. todas essas verificações ali enquanto o usuário está esperando. O arquivo pode estar disponível para ele, mas a gente pode fazer o processamento e disponibilizar depois uma outra versão do arquivo. Então, nós teremos um processo de upload em que terminou esse upload, vai ter um produtor que vai publicar na fila para que uma outra aplicação faça alguma coisa. A ideia é essa. Então, pensando que eu posso subir PDFs, arquivos de vídeo, enfim, eu posso querer fazer uma separação justamente para poder segmentar melhor esse processamento.

**[01:42]** Vai que eu tenha arquivos de vídeos que tenham um tamanho que eu considero normal e arquivos de vídeo que são muito grandes. Então colocá-los na mesma fila faz com que às vezes, estou com um consumidor processando aquele arquivo de vídeo muito grande, os outros menores vão demorar tempo até serem processados. Depende, obviamente, do número de consumidores que estão atachados aqui na fila. Então, nós podemos ter uma fila para esses vídeos maiores, baseado num tamanho que é conveniente, e outra para normal. E aí eu posso separar filas para PDF, outros tipos de arquivos, a gente pode ter um modelo desse tipo e uma fila de logs para toda vez que acontece uma publicação, ou melhor, um payload, na verdade, a gente log aqui para ter um histórico disso também.

**[02:42]** Isso é muito comum, a gente vem conversando disso durante o curso então daria para poder fazer com o fanout a gente cai naquela mesma situação, porque cada fila que está interessada num tipo de evento, de um contexto, que eu quero pegar pdf, eu quero pegar vídeo eu quero pegar vídeo, que é grande. Então dá para poder fazer com fanout, mas aí você tem que ficar descartando mensagens que você não quer nos consumidores. Então você está fazendo o uso desnecessário. Fazer o uso da direct também funciona, mas aí vai fazer com que a gente tenha que criar muitos bindings e pode ficar difícil de gerenciar.

**[03:30]** Aí cai de novo na topic, que é a mais flexível que a gente tinha visto até o momento, permitindo ali que a parte da routing key mais expressão regular, eu possa fazer um redirecionamento. em key mais expressão regular, eu possa fazer um redirecionamento. Mas no caso do headers, ela chega a ser ainda mais flexível do que a topic. Então, topic e headers são as exchanges que você mais consegue fazer um roteamento específico. Esse RabbitMQ Simulator não permite que a gente faça uma simulação com exchange do tipo headers Que é na época que foi criado aqui, nem tinha essa exchange também Então a gente não vai fazer dessa forma Mas vamos imaginar o header como um header de uma requisição HTTP Eu posso passar ali chave e valor de várias informações, e essas informações podem ser usadas pelo próprio browser, pelo servidor web, pela sua aplicação, e elas podem mudar todo o contexto.

**[04:35]** O header é usado para autenticação, o header é usado para poder falar qual é o tipo do conteúdo, enfim. No ReptMQ, o header tem o mesmo conceito. Você passa ali chave valor, mas o que o ReptMQ vai fazer é rotear a mensagem publicada com base no header. que são passados aqui, e cada fila vai fazer o bind com a Exchange headers, colocando os headers que elas estão interessadas. Então, a gente consegue fazer o roteamento dessa forma. Nesse caso aqui seria interessante trabalhar com a Exchange headers justamente porque, se eu tiver um sistema como esse, que eu tenho que ficar fazendo processamento de arquivos e tudo mais, usar topic caberia, mas acaba que a gente vai ter talvez tantos pontos a serem acrescentados, que daqui a pouco chega um novo e aí a gente tem que ficar refazendo os binds, porque dependendo se você ficar usando muito o asterisco o asterisco você tem que ter uma palavra exatamente quando tem o hash, não, é qualquer coisa.

**[06:07]** Então, você pode ter um XPTO assim. Aí pode ter, na verdade, até melhor, pode ser assim. Tem XPTO, a fila vai acabar recebendo, então isso aqui seria bem genérico mas muitas vezes a gente acaba criando com o asterisco, então nesse caso teria que ter obrigatoriamente uma palavra no começo ou uma palavra no final, enfim, aí pode a routing aqui pode ficar tão grande que fica difícil de gerenciar. Então, a opção seria justamente essa parte de headers.

**[06:54]** Na próxima aula, nós vamos ver o exemplo disso aqui implementado para a gente poder fechar essa parte de exchanges aqui no capítulo.

---

← [Topic Exchange - Prática](../m05-exchange/f418-m05-a08-topic-exchange-pratica.md) · [Topic Headers - Prática](../m05-exchange/f418-m05-a10-topic-headers-pratica.md) →
