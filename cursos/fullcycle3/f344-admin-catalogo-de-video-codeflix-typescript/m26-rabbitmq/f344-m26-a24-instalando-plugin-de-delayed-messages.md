---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 24
titulo: "Instalando plugin de delayed messages"
duracao: "13:48"
status: transcrita
conteudo_id: 12197
video_id: "6eeed110-4590-4fd9-8397-f524cd8812f7"
temas: []
---

# Instalando plugin de delayed messages

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Criando dead letter queue](../m26-rabbitmq/f344-m26-a23-criando-dead-letter-queue.md) · [Criando reprocessamento de mensagens com erro parte 1](../m26-rabbitmq/f344-m26-a25-criando-reprocessamento-de-mensagens-com-erro.md) →

## Transcrição

**[00:00]** Salve das belezas! Continuamos aqui no nosso CodeFlix, ou seja, diminuindo o catálogo. Vamos agora falar sobre o retry que nós vamos implementar aqui, ou seja, para poder reprocessar mensagens que falharam, que a gente não conseguiu processar. A questão, como eu falei, não é se vai falhar. Vai falhar, não tem como. A gente trabalha com mensageria, tem rede envolvida, tem um monte de outros fatores, a gente vai ter erros. E nós precisamos saber muito bem reprocessar esses erros. Eu quero voltar lá para aquele... para aquele diagrama que a gente tinha criado. Nós falamos aqui de duas estratégias. Nós vamos utilizar um plugin para poder fazer o retry, um plugin oficial da galera que mantém o RAPTMQ, mas nós podemos também usar as dead letters como estratégia de retry.

**[00:55]** Os plugins, eles simplificam... a estratégia de retry, porque quando você consome a mensagem e tem um erro, você republica ela com um tempo para ela poder chegar na fila novamente. Inclusive, você pode até atrasar a primeira publicação dela ali uns segundos, 20, 30 minutos, etc. Então, a gente acaba tendo essa delayed exchange, ela vai ter uma tabela com essas mensagens, com o tempo ali, e ela vai controlando quando ela vai mandando para Kiwi. Esse aqui é o link da Libia, que é oficial aqui do RAPTMQ, que tem toda a documentação dela e etc.

**[01:49]** E como a gente está lidando aqui sempre com recomendações e pensamentos de arquitetura com grandes aplicações, recomendo também que você leia esse link que eu vou deixar aqui, ele está logo aqui no começo, que são as limitações desse plugin. Nada é perfeito, dead letter não é perfeito, o plugin também não é perfeito. O pessoal está pensando no novo redesign para poder melhorar o desempenho, adicionar métricas ali no momento que essa exchange delayed acaba recebendo as informações, e também para poder otimizar a replicação e etc. Então, dê uma lida aqui. Então, podem ter cenários, principalmente se você está usando o novo modo do RAPTMQ com streams, pode não ser recomendado você usar esse plugin.

**[02:46]** A gente pode ter cenários que você utiliza uma escala grande de mensagens para poder fazer agendamento delas, e aí você quer ter controle sobre o que está acontecendo. Então, você pode ter que ratear um pouco para poder trabalhar com esse cara, mas para poder fazer retry, ele é excelente. O volume de mensagens vai ser bem menor, a gente não vai precisar ter o controle de métricas em cima disso, enfim. Então, fica aí o overview sobre a biblioteca, deixando sempre claro que nada é perfeito. A Deadlier também tem os seus devidos problemas com sua fila original, ela pode mudar, ela vai armazenando ali um monte de mensagens, aí você tem que fazer mudanças, e aí vai quebrar o comportamento, mas se não der para você poder usar um retry, se você não quiser usar também um retry com o plugin, você pode usar com o próprio Deadletter.

**[03:47]** Vai ser muito do que eu vou passar da lógica com esse retry aqui. A gente acaba publicando aí na Deadletter Queue, aí ela vai com o tempo aqui para a nossa fila original, e aí no header dela sempre vai ter um contador de quantas vezes ela está passando, aí você define o número de vezes máximas que você vai tentar reprocessar, enfim. Se quiser, a gente pode até fazer um módulo extra com técnicas mais apuradas e avançadas ali com o NERSC. Mas vamos dar uma brincada aqui com o próprio ReptMQ, eu vou entrar aqui no docker, compose, exec, ReptMQ, bash, mas eu não vou fazer isso diretamente porque tem o DevContainer, então eu posso chegar aqui no container do ReptMQ, é só a gente achar esse cara, né?

**[04:48]** Cadê? ReptMQ, esse aqui é o ReptMQ. Então, vou fazer uma teste em New Window, ele já vai me dar aqui o console. Ele está instalando aqui pela primeira vez, né? Foi aqui, ó. Vamos abrir um terminal. A gente vai rodar um comandinho, e a gente vai ver aqui, a gente vai rodar um comandinho que vai ser justamente para poder listar os diretórios dos plugins.

**[05:34]** Eu quero mostrar para vocês como se instala plugins aqui. Então, se eu rodar esse diretório, ele vai dar a resposta ali aonde que ele está armazenando os plugins do ReptMQ, e tem uma outra pasta que são os plugins que estão habilitados. Na verdade, isso aqui não é uma pasta, é um arquivo. Se eu fizer um catch nela, ele tem ali como se fosse um array dos plugins habilitados. Então, tem o plugin do Management e do Prometheus, se eu quiser fazer a integração aí com o Prometheus. Então, para poder fazer a instalação de um plugin, pode ser um plugin que já a gente consiga fazer habilitação. Ele está offline, eu consigo fazer a habilitação dele, é só rodar um comandinho como o ReptMQ Plugins Enable, mas esse plugin não está presente, tem que fazer o download dele.

**[06:29]** Então, o que a gente acaba fazendo aqui? Vem em GitHub Releases, que ele vai mostrar aqui todas as tags, como a gente está usando a versão 3.8. Aí eu pegaria aqui, por exemplo, a 3.8.17, tem os assets, e aí tem o plugin aqui construído aí com o Erlang. Então, eu baixo esse plugin exatamente para a pasta de plugins aqui, e aí roda aquele comando que está presente aqui. Ele sabe lá que vai procurar o plugin na pasta e faz a habilitação dele e fica disponível. Sem esse plugin, não tem como a gente fazer essa estratégia aí do delete message.

**[07:18]** Mas a gente não vai ficar fazendo isso de forma manual, porque senão, toda vez que eu reinicio esse container, eu vou perder essas configurações. Então, a gente vai fazer o seguinte, eu vou chegar aqui na minha aplicação, eu vou criar uma pasta ReptMQ, e a gente vai criar um Dockerfile. Eu já tenho esse Dockerfile pronto aqui, na verdade, muito simples, apenas mastigando tudo isso que deve ser feito. Então, vamos criar aqui um Dockerfile, que é justamente pegando a mesma imagem do ReptMQ 3.8 Management Alpine, está lá no nosso próprio Docker Compose.

**[08:08]** Então, com o wget, que já vem nessa imagem, nós vamos puxar a versão do plugin lá 3.8.17, copiei aquele endereço, e depois, uma vez que eu fiz o download, eu vou mover esse arquivo para a pasta de plugins. Estou movendo até com o nome, tirando ali a questão da versão. E aí se roda o ReptMQPluginsEnabled mais o nome do plugin. Então, agora fica fácil que a gente vai chegar aqui, não vou usar mais imagem, vou usar build.barra.docker.reptmq. E aqui no dev também, a gente vai colocar essa mesma configuração, show de bola.

**[08:56]** ReptMQ bonitinho ali, agora eu tenho que matar tudo. Então, faz aí o rebuild, e deixa ele subindo, e a gente já vai ter essa possibilidade de criar essas filas, as exchanges delayed. A questão é que o delayed é aplicado na exchange. Deixa ele fazer aqui o processo novamente. Acredito que não deve ser difícil. Ah, tocou outro VS Code, deixa eu fechar o outro do ReptMQ, por isso que ele deu o erro ali. E agora, vamos fazer aqui o attach new window novamente, mais fácil para poder entrar lá no ReptMQ.

**[09:51]** Aí eu faço o comando, deixa eu pegar o comando aqui para não errar. Então, vou fazer aqui um catch. Então, está aqui o nosso plugin. Agora, vamos relogar no ReptMQ. Ele está totalmente zerado. E aí, nós podemos adicionar aqui a nossa nova exchange, e olha só o que a gente vai ter aqui. Para poder habilitar essa nova exchange, eu coloco o xDelayedMessage. Então, eu tenho o tipo direct, fanout, headers, topic e o delayedMessage. Aí que eu vou colocar o nome dela, por exemplo, de testDelayed.

**[10:48]** Na verdade, eu preciso colocar aqui o type dela, que vai ser direct. Na verdade, é esse nomezinho aqui. Porque, no final das contas, ela se comporta como um desses tipos. Então, olha só a diferença que ela ficou. Eu coloquei o nome errado, mas tudo bem. Não importa. Vamos criar uma fila de testes aqui. testQueue, testDelayed. Meu dedo está escrevendo errado.

**[11:35]** A gente vai fazer aqui um bind qualquer. Só que tem que pegar o nome da... Deixa eu criar essa fila, senão depois isso vai ficar até na memória do meu browser. Vou matar essa exchange aqui. Então, testDelayed. Agora está certinho. Aí aqui o tipo dela. Aí aqui vem o direct. Pronto. Aí eu vou fazer o bind. Pode ser o tanto lá quanto aqui. Tanto faz. Aí teste. Deixa eu copiar certo aqui. Pronto.

**[12:21]** Então, aqui vem a nossa fila. Vou colocar aqui, por exemplo, teste, né? Beleza. Então, nós temos o nosso bind feito. Agora, na hora que a gente vai fazer aqui a publicação, vou publicar através da exchange. Publicar na fila, eu não consigo fazer... Está vendo que ele mostra aqui as mensagens delayed, quantas que estão atrasadas? Aí eu vou publicar na routing key test. Aí aqui em headers eu coloco o xdelay. E aí vai ser em milissegundos o quanto que eu quero atrasar.

**[13:08]** Então, olha só. Vou colocar 5 segundos. E aqui o payload. Publico. A mensagem foi publicada, mas não foi roteada. Então, ela não está aqui na fila. Vamos esperar os 5 segundos que ela tem que vir para cá. Pronto. Chegou. Então, posso definir aqui um tempo grande. Ele tem uma tabela que ele vai administrar ali por trás. Então, isso aqui serve também como um agendamento de mensagens. Bem simples, né? Desde que você tem o plugin. Então, nós já conseguimos fazer esse retry. E é isso que a gente vai implementar a partir da próxima aula, pessoal. Vamos evoluindo na nossa saga. É isso aí. E até a próxima.

---

← [Criando dead letter queue](../m26-rabbitmq/f344-m26-a23-criando-dead-letter-queue.md) · [Criando reprocessamento de mensagens com erro parte 1](../m26-rabbitmq/f344-m26-a25-criando-reprocessamento-de-mensagens-com-erro.md) →
