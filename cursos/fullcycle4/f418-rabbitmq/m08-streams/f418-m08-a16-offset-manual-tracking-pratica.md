---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 16
titulo: "Offset Manual Tracking - Pratica"
duracao: "13:19"
status: transcrita
conteudo_id: 16110
video_id: "8b5bee87-2494-4652-bc28-18472b86c36e"
temas: []
---

# Offset Manual Tracking - Pratica

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Offset Auto Tracking - Pratica](../m08-streams/f418-m08-a15-offset-auto-tracking-pratica.md) · [Pense na idempotência dos consumidores](../m08-streams/f418-m08-a17-pense-na-idempotencia-dos-consumidores.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o rastreamento dos offsets de forma manual, uma vez que nós já vimos de forma automática. E na verdade, esse manual, ele tem duas abordagens quando a gente olha para essas bibliotecas que são mantidas pela equipe do Web Team Q. Vamos fazer aqui o seguinte, vou duplicar esse consumidor e aqui eu vou mudar para Manual Auto Tracking, ou melhor, Manual Auto Tracking, Manual Tracking, controle automático manual, faz as duas coisas ao mesmo tempo. Então temos aqui o nosso consumidor. Nós podemos falar primeiro de um controle manual sem o RabbitMQ.

**[01:12]** Então nós vamos acabar usando um storage externo, arquivo, banco de dados, cache, memória, qualquer coisa que você ache que cabe ao seu contexto. Então, para ter esse comportamento aqui, nós não trabalhamos com esse auto-strategy, colocamos um no-tracking strategy, então ele não tem nenhum tipo de rastreamento, e depois vem o subscription listener. inscrito ali no ReptMQ esse evento que é disparado. Então, eu posso fazer um long offset, aí aqui é só a função fictícia, né?

**[02:00]** Get offset do meu banco de dados. É exatamente isso. Eu poderia colocar aqui o nome do meu consumer. enfim, aí aqui do subscription, na verdade vamos colocar isso aqui igual a nada, porque senão ele não vai me dar o autocomplete, eu vou achar que tem algum problema, aí aqui no offset specification eu posso passar o offset specification offset passando eu poderia colocar uma lógica, se for o primeiro aí vem aqui, offset specification first, ou melhor, se não tem nenhum offset ali no meu storage, caso contrário, coloco aqui o valor que está ali aí dessa, Aí vamos colocar se não tiver offset usar offset specification .first É apenas a nossa lógica.

**[03:23]** E aí aqui dentro do message handler nós vamos fazer o store my database com o nome do consumidor pra gente poder ter um controle e do offset, seria assim mas isso aqui não seria nada legal, porque se eu fizer esse armazenamento, independente seja o meu storage ou o próprio RabbitMQ, a cada leitura estou fazendo um offset. Isso acaba gerando latência, porque se for aqui o meu database, vai ter uma operação em rede também que está acontecendo. Então, o ideal é que a gente delimite uma condição.

**[04:13]** Uma condição qualquer, aí eu faço o meu storage. O que é essa condição? Pode ser... você pode ter aqui um número de... você pode contar condições. Número de offsets lidos, um evento específico, você vê ele que... Ah, se acontecer esse evento eu quero armazenar. Então você otimiza o seu processamento, que só nesses determinados eventos que você vai fazer o seu armazenamento, que a gente está falando por storage externo, mas no ReptMQ também, então a ideia seria assim, fazendo um controle total, então nós temos o controle manual sem o RabbitMQ, mas eu posso ter o meu controle manual com o RabbitMQ.

**[05:25]** aonde que eu estou, pegando aqui esse offset specification getOffset, é onde o consumidor está. E posso colocar aqui no offset specification essa posição. Mas eu não tenho necessidade disso aqui no caso da lib do Java, vou comentar essa parte, porque nós temos o manual tracking. E desse manual tracking, ele está exigindo aqui que eu coloque um .builder nesse caso. É que o builder aqui tem várias formas de lidar, senão ele vai acabar dando erro. O manual tracking, na verdade, ele faz a busca inicial do offset do consumidor no RabbitMQ, então ela não é tão manual assim, e ela deixa que você desenvolvedor delimite a sua condição. Vamos colocar aqui uma condição mais básica, quando o offset, resto da divisão por 2 for igual a 0, apenas para que a gente possa simular aqui um teste. Então eu tenho ali o offset.storeOffset, esse aqui que vai gravar ali no RabbitMQ.

**[06:53]** Então, tem uma condição qualquer. Então, fica mais fácil. Tiro todo esse controle, mas às vezes eu posso querê-lo, dependendo do que eu estiver fazendo. Mesmo assim, eu não tenho tantas linhas assim. Vamos fazer aqui a exclusão do... eu tenho o testString, quero tirá-lo, então primeiro vamos fazer aqui a produção com aquele batch que nós criamos na aula do AutoTracking, que ele vai publicar 10 mensagens e criar o stream. Pronto. Então, agora... Vamos lá rodar o nosso Manual Tracking.

**[07:42]** Pronto. Vamos verificar quantas mensagens tem. Olha só, 14. Então, ele conseguiu armazenar só mais 4, vamos considerar só mais 4 mensagens, além de onde a posição que ele está lendo. Mas vamos fazer aqui um outro teste, olha só. Eu vou tirar essa condição daqui, salvando, e também eu quero excluir o string. Então agora, vamos pegar aqui, vou tirar os dois, porque senão fica ruim. Então primeiro eu vou produzir. E agora eu vou consumir.

**[08:34]** Vamos verificar quantas mensagens tem aqui. Ora, só tem uma mensagem a mais, na verdade até veio agora para 17. Tem que atualizar para que a gente veja o número final. Bom, não era para estar com offset igual a 20, porque eu tenho 10 publicadas mais 10 do store do offset. Tem 17. Por que só tem mais set?

**[09:26]** exatamente porque esse manual tracking strategy ele não é tão manual assim tem aqui o check interval que por padrão é 5 segundos que ele considera de intervalo para ir fazendo esse store do offset. Então isso aqui é uma... vamos colocar assim, um manifesto de armazenar o offset. Então nesse intervalo de 5 segundos, isso depende exatamente da execução que está acontecendo. Então se eu ficar fazendo vários store offsets, sendo que meu processamento é muito rápido, meu processamento é muito rápido, ele só vai pegar o maior.

**[10:32]** Então, imaginando que eu tenha os offsets 0, 2, 3 e 4. Se eu faço o store em sequência e ele é muito rápido, considerando que ele tem o intervalo padrão de 5 segundos, ele só faria um. Tudo depende também de outros fatores que são a execução do seu consumidor, se ele está rodando muito bem. Aqui a gente está rodando com o NodeMOM, aí tem outras influências nesse caso, mas então eu tenho quatro Store Offset em sequência, então ele vai pegar somente o maior naquele intervalo de 5 segundos, então isso evita que a gente fique fludando o Storage do ReptMQ nesse caso, então é um manual com um certo controle automático.

**[11:26]** Aí você pode apenas colocar a sua condição, que seja analisando a mensagem, o tipo do evento e etc. E aí aqui a gente já vê todo o arco do que tem que ser feito em outras stacks. As outras libs da equipe do ReptMQ é mais ou menos essa pegada, claro que as linguagens são diferentes, mas se você pega ali o Node e o Python, elas vão deixar essa questão de fazer o carry da offset, você tem lá a chamada que você faz para buscar o offset e depois para poder colocar na configuração do consumidor, vai ficar muito mais transparente. Mas no final das contas, aqui no handler da vida, você vai ter lá um message.storeofset ou qualquer outra variável que você recebe aqui nesse handler.

**[12:21]** No caso do JavaScript, eu não lembro se é exatamente de mensagem, mas é exatamente assim, você coloca o await. E aí se você quer fazer um controle do tipo do Java, que acaba tantas mensagens, aí você vai ter que fazer o algoritmo disso, criar aqui um count. Vai ter que ter um let count read messages, aí você vai zerando ele, enfim, que é a lógica do que a gente aprende quando nós estamos aprendendo linguagens de programação, mas nós temos esse controle com qualquer tipo de biblioteca. A questão, como eu havia falado lá atrás, é claro que você precisa entender a biblioteca a questão como eu havia falado lá atrás é claro que você precisa entender a biblioteca, mas o mais importante é entender os fundamentos porque aí você sabe como as coisas estão funcionando

---

← [Offset Auto Tracking - Pratica](../m08-streams/f418-m08-a15-offset-auto-tracking-pratica.md) · [Pense na idempotência dos consumidores](../m08-streams/f418-m08-a17-pense-na-idempotencia-dos-consumidores.md) →
